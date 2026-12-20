"""Coverage (Dec 20): how much of what a slide teaches does Lectern's explanation contain?
For each of the 20 real lecture slides in the frozen test bed:
  1. Inventory: a model sees ONLY the slide image and lists the facts a student needs (values, labels, steps,
     relationships, formulas, the conclusion), not how it looks (colours, layout, fonts).
  2. Match: a separate call sees ONLY that fact list and Lectern's explanation (v1, before the accuracy loop),
     and marks each fact covered or missing. Strict: a fact is covered only if the explanation states it.
Coverage = covered facts / all facts. Model: gemini-3.8-flash for both calls (not the model that wrote the explanations).
Run: ../../prototype/.venv/bin/python coverage.py   Output: coverage.json
"""
import csv, json, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
import critic as C
from google.genai import types

MODEL = C.CRITIC_MODEL
INV_SYS = ("List the facts a blind student needs from this lecture slide to learn what it teaches: values, labels, "
           "steps, relationships, formulas and the conclusion. Do not list visual styling (colours, layout, fonts, "
           "arrows as shapes). One short fact per line, atomic, at most 15. Reply as JSON {\"facts\": [..]}.")
INV_SCHEMA = {"type": "object", "properties": {"facts": {"type": "array", "items": {"type": "string"}}}, "required": ["facts"]}
MATCH_SYS = ("For each fact, say whether the explanation states it. Be strict: covered only if the explanation says it "
             "(same value, label or relationship); implied or vague is missing. Reply as JSON {\"results\": [{\"fact\": .., \"covered\": true|false}]}.")
MATCH_SCHEMA = {"type": "object", "properties": {"results": {"type": "array", "items": {"type": "object", "properties": {
    "fact": {"type": "string"}, "covered": {"type": "boolean"}}, "required": ["fact", "covered"]}}}, "required": ["results"]}


def call(contents, system, schema):
    r = C.CLIENT.models.generate_content(model=MODEL, contents=contents, config=types.GenerateContentConfig(
        system_instruction=system, response_mime_type="application/json", response_json_schema=schema, temperature=0,
        thinking_config=types.ThinkingConfig(thinking_budget=0)))
    u = r.usage_metadata
    return json.loads(r.text), (u.prompt_token_count or 0), (u.candidates_token_count or 0)


def one(it):
    img = (C.HERE / it["image"]).read_bytes()
    desc = json.loads((C.HERE / "data" / "cache" / f"{it['id']}.json").read_text())["desc"]["json"]
    expl = json.dumps({k: desc.get(k) for k in ("overview", "parts", "relationships", "math", "tables")}, ensure_ascii=False)
    inv, i1, o1 = call([types.Part.from_bytes(data=img, mime_type="image/png"), "List the facts."], INV_SYS, INV_SCHEMA)
    facts = inv["facts"]
    m, i2, o2 = call(f"Facts:\n" + "\n".join(f"- {f}" for f in facts) + f"\n\nExplanation:\n{expl}", MATCH_SYS, MATCH_SCHEMA)
    res = m["results"]
    return {"id": it["id"], "facts": len(res), "covered": sum(r["covered"] for r in res),
            "missing": [r["fact"] for r in res if not r["covered"]], "tokens": [i1 + i2, o1 + o2]}


if __name__ == "__main__":
    items = [x for x in csv.DictReader(open(C.HERE / "manifest.csv")) if x["type"] == "slide"]
    with ThreadPoolExecutor(8) as ex:
        out = list(ex.map(one, items))
    tot_f = sum(o["facts"] for o in out); tot_c = sum(o["covered"] for o in out)
    summary = {"model": MODEL, "slides": len(out), "facts": tot_f, "covered": tot_c,
               "coverage": round(tot_c / tot_f, 3), "full_coverage_slides": sum(o["covered"] == o["facts"] for o in out),
               "tokens": [sum(o["tokens"][0] for o in out), sum(o["tokens"][1] for o in out)], "per_slide": out}
    (C.HERE / "coverage.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    print(f"coverage {tot_c}/{tot_f} = {tot_c/tot_f:.1%}; slides fully covered {summary['full_coverage_slides']}/{len(out)}")
