"""Run the testbed: describe -> (optionally PD loop) -> answer from description only -> score.
Usage: ../../prototype/.venv/bin/python run_eval.py [--shard i/n] [--limit N] [--ids a,b]
Results are cached per item in data/cache/<id>.json, so re-running only pays for missing items.
The Gemini key is read by prototype/describe.py from prototype/.env and is never printed.
"""
import argparse, csv, difflib, importlib.util, json, os, pathlib, re, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO / "prototype"))
import describe as D
spec = importlib.util.spec_from_file_location("pd_loop", REPO / "prototypes" / "PD-accuracy-loop" / "loop.py")
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
from google.genai import types

CACHE = HERE / "data" / "cache"
PRICE_IN, PRICE_OUT = 0.75, 3.75   # USD per 1M tokens, gemini-3.6-flash, through 2026-12-31 (ai.google.dev pricing, read 2026-12-18)
MODEL = D.MODELS["gemini"]
CLIENT = L.CLIENT


def cost(tin, tout):
    return tin / 1e6 * PRICE_IN + tout / 1e6 * PRICE_OUT


def as_text(d):
    out = [d["overview"]] + [f"- {p}" for p in d["parts"]]
    if d["relationships"]:
        out.append(d["relationships"])
    out += [f"{m['spoken_context']} {m['latex']}" for m in d["math"]]
    for t in d["tables"]:
        out.append(t["caption"]); out += [" | ".join(map(str, r)) for r in t["rows"]]
    return "\n".join(out)


def retry(fn, n=4):
    for a in range(n):
        try:
            return fn()
        except Exception as e:
            err = e; time.sleep(3 * (a + 1))
    raise err


def answer(desc_text, item):
    opts = json.loads(item["options"]) if item["options"] else None
    if opts:
        task = f"{item['question']}\nOptions:\n" + "\n".join(f"{i}. {o}" for i, o in enumerate(opts)) + "\nReply with only the option number."
    elif item["type"] == "math":
        task = "Write the LaTeX source of the formula described. Reply with only the LaTeX, no $ signs and no explanation."
    else:
        task = f"{item['question']}\nReply with only the answer (a number or a few words)."
    prompt = ("You cannot see the image. Answer only from this description of it. "
              "If the description does not contain the answer, give your best guess.\n\n"
              f"Description:\n{desc_text}\n\nQuestion: {task}")
    t0 = time.time()
    r = retry(lambda: CLIENT.models.generate_content(model=MODEL, contents=prompt, config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=0))))
    u = r.usage_metadata
    return (r.text or "").strip(), {"in": u.prompt_token_count or 0, "out": (u.candidates_token_count or 0) + (getattr(u, "thoughts_token_count", 0) or 0),
                                    "seconds": round(time.time() - t0, 1)}


# ---------- scoring ----------
def num(s):
    m = re.search(r"-?\d[\d,]*\.?\d*", s.replace("%", ""))
    return float(m.group(0).replace(",", "")) if m else None


def norm_text(s):
    s = s.lower().replace("×", "x").replace("’", "'").replace("−", "-")
    return re.sub(r"\s+", "", s)


def norm_latex(s):
    s = s.strip().strip("$").strip()
    s = re.sub(r"^\\\[|\\\]$|^\\begin\{(equation\*?|align\*?)\}|\\end\{(equation\*?|align\*?)\}", "", s).strip()
    s = re.sub(r"\\(left|right|displaystyle|big|Big|bigg|Bigg)(?![a-zA-Z])", "", s)
    s = re.sub(r"\\[,;:!]|\\ |\\quad|\\qquad", "", s)
    return re.sub(r"\s+", "", s)


def score(item, pred):
    t, key = item["type"], item["key"]
    if t == "ai2d":
        m = re.search(r"\d+", pred)
        return float(bool(m) and m.group(0) == item["key_index"]), ""
    if t == "chartqa":
        g, p = num(key), num(pred)
        if g is not None and p is not None:
            cands = [p]
            if "%" in pred: cands.append(p / 100)
            r = re.search(r"(-?\d[\d.]*)\s*(?::|to)\s*(-?\d[\d.]*)", pred)
            if r and float(r.group(2)): cands.append(float(r.group(1)) / float(r.group(2)))
            return float(any(abs(c - g) <= 0.05 * abs(g) if g else c == 0 for c in cands)), ""
        return float(key.strip().lower() in pred.strip().lower()), ""
    if t == "math":
        a, b = norm_latex(pred), norm_latex(key)
        sim = difflib.SequenceMatcher(None, a, b).ratio()
        return float(a == b), f"similarity={sim:.2f}"
    # slide: key = all of a;;b;;c, alternatives with ||
    for alt in key.split("||"):
        parts = alt.split(";;")
        ok = True
        for part in parts:
            if re.fullmatch(r"-?\d+(\.\d+)?", part):
                nums = [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", pred)]
                ok = ok and any(abs(n - float(part)) < 1e-9 for n in nums)
            else:
                ok = ok and norm_text(part) in norm_text(pred)
        if ok:
            return 1.0, ""
    return 0.0, ""


def run_item(item):
    f = CACHE / f"{item['id']}.json"
    rec = json.loads(f.read_text()) if f.exists() else {"id": item["id"]}
    img = (HERE / item["image"]).read_bytes()
    slide_text = ""
    if "desc" not in rec:
        t0 = time.time()
        text, u = retry(lambda: D._gemini(CLIENT, img, slide_text))
        rec["desc"] = {"json": json.loads(text), "in": u["input_tokens"], "out": u["output_tokens"], "seconds": round(time.time() - t0, 1)}
        f.write_text(json.dumps(rec))
    base_text = as_text(rec["desc"]["json"])
    if "ans_base" not in rec:
        pred, u = answer(base_text, item)
        s, note = score(item, pred)
        rec["ans_base"] = {"pred": pred, "score": s, "note": note, **u}
        f.write_text(json.dumps(rec))
    if "loop" not in rec:
        res = L.run_loop(str(HERE / item["image"]), rec["desc"]["json"])
        wrong0 = [c["text"] + "  [checker: " + c["evidence"] + "]" for c in res["rounds"][0]["claims"] if c["verdict"] == "wrong"]
        rec["loop"] = {"rounds_used": res["rounds_used"], "n_claims": len(res["rounds"][0]["claims"]), "wrong_found_round0": wrong0,
                       "needs_human_check": [c["text"] for c in res["needs_human_check"]], "final_description": res["final_description"],
                       "in": res["tokens_in"], "out": res["tokens_out"], "calls": res["calls"], "search_calls": res["search_calls"],
                       "seconds": res["seconds"]}
        f.write_text(json.dumps(rec))
    loop_text = as_text(rec["loop"]["final_description"])
    if "ans_loop" not in rec:
        pred, u = answer(loop_text, item)
        s, note = score(item, pred)
        rec["ans_loop"] = {"pred": pred, "score": s, "note": note, **u, "desc_changed": loop_text != base_text}
        f.write_text(json.dumps(rec))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", default="0/1"); ap.add_argument("--limit", type=int); ap.add_argument("--ids")
    a = ap.parse_args()
    CACHE.mkdir(parents=True, exist_ok=True)
    items = list(csv.DictReader(open(HERE / "manifest.csv")))
    if a.ids:
        items = [i for i in items if i["id"] in a.ids.split(",")]
    i, n = map(int, a.shard.split("/"))
    items = items[i::n][: a.limit]
    for it in items:
        try:
            r = run_item(it)
            print(it["id"], "base", r["ans_base"]["score"], "loop", r["ans_loop"]["score"], flush=True)
        except Exception as e:
            print(it["id"], "ERROR", str(e)[:150], flush=True)


if __name__ == "__main__":
    main()
