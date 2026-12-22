"""Week 12: the structured pipeline (prototype/structured.py: MinerU + Gemini in parallel + checker by id) on the
frozen test bed v1. Same 100 items, same answer model and prompt (run_eval.answer), same exact rules (run_eval.score),
same strict critic (critic_strict.grade), same coverage judge (coverage.py prompts) on the same 20 lecture slides.
Only the explanation changes.

Note: five of the 100 images (ai2d-00350, ai2d-00192, chartqa-00744, chartqa-00310, math-00770) were used while
building the pipeline (the app's Examples page and the planted-error test). They are reported, not removed.

Run: ../../../prototype/.venv/bin/python run_v3.py     Output: ../data/v3/ (summary.json, items/<id>.json)
"""
import csv, json, pathlib, re, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
TB = HERE.parent
sys.path.insert(0, str(TB))
sys.path.insert(0, str(TB.parent.parent / "prototype"))
import run_eval as R          # noqa: E402  answer + score (frozen)
import critic_strict as CS    # noqa: E402  strict critic (frozen)
import coverage as CV         # noqa: E402  coverage judge (frozen prompts)
import structured             # noqa: E402
from google.genai import types  # noqa: E402
from PIL import Image  # noqa: E402

OUT = TB / "data" / "v3"
ITEMS = OUT / "items"
TUNED_ON = {"ai2d-00350", "ai2d-00192", "chartqa-00744", "chartqa-00310", "math-00770"}


def build_pdf(items):
    pdf = OUT / "input.pdf"
    if pdf.exists():
        return pdf
    pages = [Image.open(TB / it["image"]).convert("RGB") for it in items]
    pages[0].save(pdf, save_all=True, append_images=pages[1:], resolution=100)
    return pdf


def grade(it, desc):
    f = ITEMS / f"{it['id']}.json"
    if f.exists():
        return json.loads(f.read_text())
    pred, u = R.answer(R.as_text(desc), it)
    s, note = R.score(it, pred)
    rec = {"id": it["id"], "type": it["type"], "pred": pred, "rule": s, "note": note}
    if s == 1.0:
        rec["final"] = "correct"
        rec["layer"] = "rule"
    elif it["type"] == "ai2d":  # as in v1: AI2D is decided by the rule alone
        rec["final"] = "incorrect"
        rec["layer"] = "rule"
    else:
        opts = json.loads(it["options"]) if it["options"] else None
        ans = pred
        if opts:
            m = re.search(r"\d+", ans)
            ans = opts[int(m.group(0))] if m and int(m.group(0)) < len(opts) else ans
        g = CS.grade(it["question"], it["key"], ans)
        rec["final"] = g["verdict"]
        rec["critic"] = g
        rec["layer"] = "strict critic"
    rec["tuned_on"] = it["id"] in TUNED_ON
    f.write_text(json.dumps(rec, indent=1))
    return rec


def cover(it, desc):
    img = (TB / it["image"]).read_bytes()
    expl = json.dumps({k: desc.get(k) for k in ("overview", "parts", "relationships", "math", "tables")}, ensure_ascii=False)
    inv, i1, o1 = CV.call([types.Part.from_bytes(data=img, mime_type="image/png"), "List the facts."], CV.INV_SYS, CV.INV_SCHEMA)
    facts = inv["facts"]
    m, i2, o2 = CV.call([f"Facts:\n" + "\n".join(f"- {x}" for x in facts) + f"\n\nExplanation:\n{expl}"], CV.MATCH_SYS, CV.MATCH_SCHEMA)
    res = m["results"]
    return {"id": it["id"], "facts": len(res), "covered": sum(r["covered"] for r in res),
            "missing": [r["fact"] for r in res if not r["covered"]], "tokens": [i1 + i2, o1 + o2]}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ITEMS.mkdir(exist_ok=True)
    items = list(csv.DictReader(open(TB / "manifest.csv")))
    pdf = build_pdf(items)
    lec = OUT / "lecture"
    t0 = time.time()
    if not (lec / "structured-run.json").exists():
        run = structured.process(pdf, lec, list(range(1, len(items) + 1)), workers=8, do_narrate=False)
    else:
        run = json.loads((lec / "structured-run.json").read_text())
    descs = {it["id"]: json.loads((lec / "descriptions" / f"page-{k + 1:03d}.json").read_text()) for k, it in enumerate(items)}
    with ThreadPoolExecutor(8) as ex:
        graded = list(ex.map(lambda it: grade(it, descs[it["id"]]), items))
    slides = [it for it in items if it["type"] == "slide"]
    covf = OUT / "coverage.json"
    if covf.exists():
        cov = json.loads(covf.read_text())
    else:
        with ThreadPoolExecutor(8) as ex:
            per = list(ex.map(lambda it: cover(it, descs[it["id"]]), slides))
        cov = {"slides": len(per), "facts": sum(p["facts"] for p in per), "covered": sum(p["covered"] for p in per),
               "full_coverage_slides": sum(p["facts"] == p["covered"] for p in per), "per_slide": per}
        cov["coverage"] = round(cov["covered"] / cov["facts"], 3)
        covf.write_text(json.dumps(cov, indent=1, ensure_ascii=False))
    by_type = {}
    for g in graded:
        t = by_type.setdefault(g["type"], {"items": 0, "correct": 0})
        t["items"] += 1
        t["correct"] += g["final"] == "correct"
    checks = [json.loads(f.read_text()) for f in sorted((lec / "checks").glob("page-*.json"))]
    summary = {"by_type": by_type, "correct": sum(t["correct"] for t in by_type.values()), "items": len(graded),
               "correct_excluding_tuned": sum(g["final"] == "correct" for g in graded if not g["tuned_on"]),
               "items_excluding_tuned": sum(not g["tuned_on"] for g in graded),
               "wrong": [g["id"] for g in graded if g["final"] != "correct"],
               "coverage": {k: cov[k] for k in ("slides", "facts", "covered", "coverage", "full_coverage_slides")},
               "pipeline": {"pages": run["pages"], "seconds": run["seconds"], "parallel_seconds": run["parallel_seconds"],
                            "mineru_seconds": run["mineru_seconds"], "tokens_in": run["tokens_in"], "tokens_out": run["tokens_out"],
                            "checker_fixed": sum(c.get("n_fixed", 0) for c in checks),
                            "checker_added": sum(c.get("n_added", 0) for c in checks),
                            "needs_person": run["needs_person"]},
               "seconds": round(time.time() - t0, 1)}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
