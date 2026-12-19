"""Week 11: layer-2 critic for pipeline v2 answers. Uses the frozen v1 critic unchanged (../critic.py: same model
gemini-3.8-flash, same prompt, same option-index-to-text step); only the input cache and output folder differ.
Usage: ../../../prototype/.venv/bin/python critic_v2.py"""
import csv, json, pathlib, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import critic as C
OUT = HERE / "data" / "critic"
CACHE = HERE / "data" / "cache"


def one(it):
    f = CACHE / f"{it['id']}.json"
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
        res[cond] = C.grade(it["question"], it["key"], ans)
    outf.write_text(json.dumps(res))


if __name__ == "__main__":
    if len(sys.argv) > 1:  # e.g. critic_v2.py cache_rep2 critic_rep2
        CACHE, OUT = HERE / "data" / sys.argv[1], HERE / "data" / sys.argv[2]
    OUT.mkdir(parents=True, exist_ok=True)
    items = list(csv.DictReader(open(HERE.parent / "manifest.csv")))
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(one, items))
    print("critic done", len(list(OUT.glob("*.json"))))
