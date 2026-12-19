"""Week 11: re-run the identical frozen testbed-v1 set with pipeline v2 (prototype/describe.py v2 prompt,
prototype/check.py v2 loop). Same 100 items (../manifest.csv), same keys, same answer prompt and scoring rules
(imported unchanged from ../run_eval.py), same critic (../critic.py). Only the pipeline under test changed.
Cache: data/cache/<id>.json (re-running pays only for missing parts). The Gemini key is read by describe.py and never printed.
Usage: ../../../prototype/.venv/bin/python run_v2.py [--ids a,b] [--workers 6] [--no-loop]
"""
import argparse, csv, json, pathlib, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
TB = HERE.parent
sys.path.insert(0, str(TB))
import run_eval as R           # frozen v1: answer(), score(), as_text(), retry(), CLIENT (module also loads the v1 loop; unused here)
import describe as D           # prototype/describe.py (v2 prompt)
import check                   # prototype/check.py (v2)

CACHE = HERE / "data" / "cache"
ANSWER_MODEL = "gemini-3.5-flash-lite"  # lead's week 11 instruction: the conclusions step (answer from description) uses flash-lite
R.MODEL = ANSWER_MODEL                  # run_eval.answer() reads this global; prompt and scoring are unchanged
LLM = check.gemini_llm(R.CLIENT, thinking=check.THINKING)


def run_item(item, do_loop=True):
    f = CACHE / f"{item['id']}.json"
    rec = json.loads(f.read_text()) if f.exists() else {"id": item["id"]}
    img_path = TB / item["image"]
    if "desc" not in rec:
        t0 = time.time()
        text, u = R.retry(lambda: D._gemini(R.CLIENT, img_path.read_bytes(), ""))
        rec["desc"] = {"json": json.loads(text), "in": u["input_tokens"], "out": u["output_tokens"], "seconds": round(time.time() - t0, 1)}
        f.write_text(json.dumps(rec))
    base_text = R.as_text(rec["desc"]["json"])
    if "ans_base" not in rec:
        pred, u = R.answer(base_text, item)
        s, note = R.score(item, pred)
        rec["ans_base"] = {"pred": pred, "score": s, "note": note, **u}
        f.write_text(json.dumps(rec))
    if not do_loop:
        return rec
    if "loop" not in rec:
        rep = check.check_slide(LLM, img_path, rec["desc"]["json"], "")
        rec["loop"] = {k: rep[k] for k in ("rounds_used", "rounds", "claims", "n_claims", "n_wrong", "n_unsure", "needs_human_check", "reasons",
                                          "changed", "final_description", "usage", "seconds")}
        f.write_text(json.dumps(rec))
    loop_text = R.as_text(rec["loop"]["final_description"])
    if "ans_loop" not in rec:
        pred, u = R.answer(loop_text, item)
        s, note = R.score(item, pred)
        rec["ans_loop"] = {"pred": pred, "score": s, "note": note, **u, "desc_changed": loop_text != base_text}
        f.write_text(json.dumps(rec))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids"); ap.add_argument("--workers", type=int, default=6); ap.add_argument("--no-loop", action="store_true")
    ap.add_argument("--cache", default="cache", help="folder under data/ (use cache_rep2 for a repeat run to measure run-to-run noise)")
    a = ap.parse_args()
    global CACHE
    CACHE = HERE / "data" / a.cache
    CACHE.mkdir(parents=True, exist_ok=True)
    items = list(csv.DictReader(open(TB / "manifest.csv")))
    if a.ids:
        items = [i for i in items if i["id"] in a.ids.split(",")]

    def one(it):
        try:
            r = run_item(it, not a.no_loop)
            print(it["id"], "base", r["ans_base"]["score"], "loop", r.get("ans_loop", {}).get("score"), flush=True)
        except Exception as e:
            print(it["id"], "ERROR", str(e)[:150], flush=True)
    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(one, items))


if __name__ == "__main__":
    main()
