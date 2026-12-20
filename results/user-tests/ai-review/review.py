"""AI reviewer (Part B of docs/session-and-review-guide.md, done by a model, not a person).
The reviewer model sees the ORIGINAL slide image and Lectern's explanation for that slide, and fills the B3 review form.
Reviewer: gemini-3.5-flash-lite, a different model from the one that wrote the explanations (gemini-3.6-flash).
Run: ../../../prototype/.venv/bin/python review.py
"""
import json, os, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "prototype"))
import describe as D
D._load_dotenv()
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"
CLIENT = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
LECT = ROOT / "prototype" / "out" / "lecture2"
PAGES = [22, 23, 52]

SYSTEM = """You are a strict accessibility reviewer. You are shown an original lecture slide (image) and a written explanation of it,
meant for a blind student who will never see the slide. Compare them carefully. Be critical: problems are what we need.
List only errors you can confirm from the image. Quote the exact words of any wrong statement."""
SCHEMA = {"type": "object", "properties": {
    "errors": {"type": "array", "items": {"type": "object", "properties": {
        "quote": {"type": "string"}, "actually": {"type": "string"}}, "required": ["quote", "actually"]}},
    "missing": {"type": "array", "items": {"type": "string"}},
    "accuracy_1_5": {"type": "integer"}, "completeness_1_5": {"type": "integer"}, "clarity_1_5": {"type": "integer"},
    "give_to_student": {"type": "string", "enum": ["yes", "after fixes", "no"]},
    "comment": {"type": "string"}},
    "required": ["errors", "missing", "accuracy_1_5", "completeness_1_5", "clarity_1_5", "give_to_student", "comment"]}


def explanation(page):
    d = json.loads((LECT / "descriptions" / f"page-{page:03d}.json").read_text())
    return json.dumps({k: d[k] for k in ("overview", "parts", "relationships", "math", "tables") if k in d}, ensure_ascii=False)


results = []
for page in PAGES:
    img = (LECT / "images" / f"page-{page:03d}.png").read_bytes()
    r = CLIENT.models.generate_content(
        model=MODEL,
        contents=[types.Part.from_bytes(data=img, mime_type="image/png"),
                  f"Slide {page}. Lectern's explanation:\n{explanation(page)}\n\nFill the review form."],
        config=types.GenerateContentConfig(system_instruction=SYSTEM, response_mime_type="application/json",
                                           response_json_schema=SCHEMA, temperature=0))
    v = json.loads(r.text); v["slide"] = page
    u = r.usage_metadata; v["tokens_in"] = u.prompt_token_count; v["tokens_out"] = u.candidates_token_count
    results.append(v)
    print(page, v["accuracy_1_5"], v["completeness_1_5"], v["clarity_1_5"], v["give_to_student"], len(v["errors"]), "errors")

(HERE / "results.json").write_text(json.dumps({"reviewer_model": MODEL, "slides": results}, indent=1, ensure_ascii=False))
