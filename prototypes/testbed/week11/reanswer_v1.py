"""Week 11: re-answer the cached v1 descriptions (base: ../data/cache desc; loop: v1 loop final_description) with the same
flash-lite answer model used for pipeline v2, so before/after are compared with one answer model. No re-describing, no
re-looping. Frozen answer prompt/scoring from ../run_eval.py. Output: data/cache_v1fl/<id>.json. Then: critic_v2.py cache_v1fl critic_v1fl"""
import csv, json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent; TB = HERE.parent
sys.path.insert(0, str(TB))
import run_eval as R
R.MODEL = "gemini-3.5-flash-lite"
OUT = HERE / "data" / "cache_v1fl"; OUT.mkdir(parents=True, exist_ok=True)


def one(it):
    f = OUT / f"{it['id']}.json"
    rec = json.loads(f.read_text()) if f.exists() else {"id": it["id"]}
    v1 = json.load(open(TB / "data" / "cache" / f"{it['id']}.json"))
    for cond, d in (("base", v1["desc"]["json"]), ("loop", v1["loop"]["final_description"])):
        if "ans_" + cond in rec: continue
        pred, u = R.answer(R.as_text(d), it)
        s, note = R.score(it, pred)
        rec["ans_" + cond] = {"pred": pred, "score": s, "note": note, **u}
        f.write_text(json.dumps(rec))


if __name__ == "__main__":
    items = list(csv.DictReader(open(TB / "manifest.csv")))
    with ThreadPoolExecutor(6) as ex: list(ex.map(one, items))
    print("done", len(list(OUT.glob("*.json"))))
