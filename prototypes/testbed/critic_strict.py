"""Strict critic (Dec 20): re-grades the frozen v1 answers with stricter rules. Same model (gemini-3.8-flash) and same
inputs as critic.py: the critic sees ONLY the question, the key and the answer. The v1 critic and its results are kept.
Layer 1 (exact rules) is unchanged and still decides first; this replaces only layer 2.
Run: ../../prototype/.venv/bin/python critic_strict.py   Output: data/critic_strict/<id>.json
"""
import csv, json, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
import critic as C
from google.genai import types

OUT = C.HERE / "data" / "critic_strict"

# The rules, in plain words. These same seven lines go on the test bed slide.
RULES = [
    "Every part the key asks for must be in the answer. Anything missing means wrong.",
    "Numbers and formulas must match the key exactly. Only formatting may differ: 1,000 = 1000; 0.5 = 1/2; trailing punctuation, spacing and font style in LaTeX do not count.",
    "Units, labels and names must match the key.",
    "One wrong detail makes the whole answer wrong, even if the rest is right.",
    "Hedging or giving several answers (\"maybe A or B\") is wrong.",
    "No credit for sounding plausible; outside knowledge cannot override the key.",
    "If in doubt, it is wrong.",
]
SYSTEM = ("You grade one answer to a question about a lecture visual against an answer key from a trusted source. "
          "You cannot see the visual. Be very strict. Rules:\n" + "\n".join(f"{i+1}. {r}" for i, r in enumerate(RULES)) +
          '\nVerdicts: correct (meets every rule), partial (some of the key but not all), incorrect (anything else). '
          'Only correct counts as a pass. Reply as JSON: {"verdict": "correct|partial|incorrect", "reason": "one sentence"}.')


def grade(question, key, answer):
    prompt = f"Question: {question}\nAnswer key: {key}\nAnswer to grade: {answer}"
    for a in range(4):
        try:
            r = C.CLIENT.models.generate_content(model=C.CRITIC_MODEL, contents=prompt, config=types.GenerateContentConfig(
                system_instruction=SYSTEM, response_mime_type="application/json", response_json_schema=C.SCHEMA,
                thinking_config=types.ThinkingConfig(thinking_budget=0), temperature=0))
            v = json.loads(r.text); u = r.usage_metadata
            v["in"] = u.prompt_token_count or 0; v["out"] = u.candidates_token_count or 0
            return v
        except Exception:
            import time; time.sleep(3 * (a + 1))
    return {"verdict": "error", "reason": "critic call failed", "in": 0, "out": 0}


def one(it):
    f = C.HERE / "data" / "cache" / f"{it['id']}.json"
    if not f.exists():
        return
    rec = json.loads(f.read_text())
    outf = OUT / f"{it['id']}.json"
    res = json.loads(outf.read_text()) if outf.exists() else {}
    opts = json.loads(it["options"]) if it["options"] else None
    for cond in ("base", "loop"):
        a = rec.get("ans_" + cond)
        if not a or cond in res:
            continue
        ans = a["pred"]
        if opts:
            m = re.search(r"\d+", ans)
            ans = opts[int(m.group(0))] if m and int(m.group(0)) < len(opts) else ans
        res[cond] = grade(it["question"], it["key"], ans)
    outf.write_text(json.dumps(res))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    items = list(csv.DictReader(open(C.HERE / "manifest.csv")))
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(one, items))
    print("strict critic done", len(list(OUT.glob("*.json"))))
