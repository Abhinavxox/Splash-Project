"""P-D agentic accuracy loop: extract claims -> check against slide -> fix -> re-check -> flag.
Reads the Gemini key from prototype/.env the same way prototype/describe.py does; never prints it."""
import json, os, pathlib, re, sys, time, copy
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).parent
PROTO = HERE.parent.parent / "prototype"
sys.path.insert(0, str(PROTO))
import describe as D  # read-only import: SCHEMA, MODELS, key loader
from google.genai import types

D._load_dotenv()
from google import genai
CLIENT = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = D.MODELS["gemini"]
MAX_ROUNDS = 2
USAGE = {"calls": 0, "in": 0, "out": 0, "search_calls": 0}

CLAIM_SCHEMA = {"type": "object", "properties": {"claims": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "text": {"type": "string"},
    "type": {"type": "string", "enum": ["number", "label", "relation", "math", "general"]}},
    "required": ["id", "text", "type"]}}}, "required": ["claims"]}
VERDICT_SCHEMA = {"type": "object", "properties": {
    "verdict": {"type": "string", "enum": ["supported", "wrong", "not_checkable"]},
    "evidence": {"type": "string"}}, "required": ["verdict", "evidence"]}

EXTRACT_SYS = """You split a description of a lecture slide into atomic claims. One claim = one fact that can be true or false on its own (one number, one label, one relationship, one formula, one general statement). Copy the wording of the description; do not add, judge or fix anything. type: number (a quantity, dimension, count, value), label (a title, caption, or name written on the slide), relation (what connects to / points to / is inside / is computed from what), math (a formula or the meaning of a formula), general (a statement about the world or about a concept that is not read directly off the slide). Number ids c1, c2, ... Cover the whole description, including every table cell value as part of a table claim."""

CHECK_SYS = """You are an independent fact checker for a lecture-slide description that a blind student will rely on. You see the slide image and ONE claim from the description. You did not write the description. Judge the claim against the slide image only.
Checklist: (1) numbers match the slide exactly; (2) labels and titles match the text on the slide exactly; (3) relationships (what connects to / points to / is computed from what) are as drawn; (4) math is correct (recompute sums and products yourself, formula matches); (5) nothing is invented: the claim must not state anything absent from the slide; (6) a colour word that carries no meaning on the slide is meaningless, but a claim that only reports a colour that is visibly true is not wrong.
Verdict: supported = the slide shows it; wrong = the slide contradicts it OR the claim states something that is not on the slide (invented); not_checkable = the slide neither shows nor contradicts it (for example a general fact about the world). Evidence: one or two sentences quoting what the slide shows."""

WEB_SYS = """You verify ONE general (non-slide) statement from a lecture-slide description using Google Search. Give verdict supported (search results confirm it), wrong (search results contradict it) or not_checkable (cannot confirm). Reply as JSON only: {"verdict": "...", "evidence": "..."}."""

REWRITE_SYS = D.PROMPT + """

You are now CORRECTING an existing description. You get the slide image, the current description (JSON) and a list of claims an independent checker found wrong, with evidence. Produce the corrected description in the same JSON structure. Rules: use only what the slide shows; fix each wrong claim to match the slide; delete anything that is not on the slide; keep everything that was correct unchanged; do not add new content."""


def _usage(r):
    u = r.usage_metadata
    if u:
        USAGE["in"] += u.prompt_token_count or 0
        USAGE["out"] += (u.candidates_token_count or 0) + (getattr(u, "thoughts_token_count", 0) or 0)
    USAGE["calls"] += 1


def call(parts, system, schema=None, tools=None, retries=3):
    for a in range(retries):
        try:
            cfg = dict(system_instruction=system)
            if schema:
                cfg.update(response_mime_type="application/json", response_json_schema=schema)
            if tools:
                cfg.update(tools=tools)
            r = CLIENT.models.generate_content(model=MODEL, contents=parts, config=types.GenerateContentConfig(**cfg))
            _usage(r)
            if r.text:
                return r
        except Exception as e:  # retry transient API errors
            err = str(e)[:200]
            time.sleep(2 * (a + 1))
    raise RuntimeError("Gemini call failed after retries: " + err if 'err' in dir() else "empty")


def describe_text(d):
    out = [f"Overview: {d['overview']}"]
    out += [f"Part: {p}" for p in d["parts"]]
    out.append(f"Relationships: {d['relationships']}")
    out += [f"Math: {m['latex']} -- {m['spoken_context']}" for m in d["math"]]
    for t in d["tables"]:
        out.append(f"Table '{t['caption']}': " + " | ".join(",".join(r) for r in t["rows"]))
    return "\n".join(out)


def img_part(path):
    return types.Part.from_bytes(data=pathlib.Path(path).read_bytes(), mime_type="image/png")


def extract(d):
    r = call([f"Description:\n{describe_text(d)}"], EXTRACT_SYS, CLAIM_SCHEMA)
    return json.loads(r.text)["claims"]


def check_claim(img, c):
    r = call([img, f"Claim ({c['type']}): {c['text']}"], CHECK_SYS, VERDICT_SCHEMA)
    v = json.loads(r.text)
    v.update(source="slide", urls=[])
    if c["type"] == "general" and v["verdict"] == "not_checkable":
        w = call([f"Statement: {c['text']}"], WEB_SYS, tools=[types.Tool(google_search=types.GoogleSearch())])
        USAGE["search_calls"] += 1
        m = re.search(r"\{.*\}", w.text, re.S)
        try:
            wv = json.loads(m.group(0))
        except Exception:
            wv = {"verdict": "not_checkable", "evidence": "web reply not parseable: " + w.text[:150]}
        urls = []
        try:
            for ch in w.candidates[0].grounding_metadata.grounding_chunks or []:
                urls.append({"title": ch.web.title, "uri": ch.web.uri})
        except Exception:
            pass
        v = {"verdict": wv.get("verdict", "not_checkable"), "evidence": wv.get("evidence", ""), "source": "web", "urls": urls}
    return v


def check_all(img, d):
    claims = extract(d)
    with ThreadPoolExecutor(6) as ex:
        verdicts = list(ex.map(lambda c: check_claim(img, c), claims))
    return [{**c, **v} for c, v in zip(claims, verdicts)]


def rewrite(img, d, wrong):
    lst = "\n".join(f"- {c['text']}  (checker: {c['evidence']})" for c in wrong)
    r = call([img, f"Current description JSON:\n{json.dumps(d)}\n\nWrong claims:\n{lst}"], REWRITE_SYS, D.SCHEMA)
    return json.loads(r.text)


def run_loop(img_path, desc):
    img = img_part(img_path)
    snap0 = dict(USAGE); t0 = time.time()
    rounds, cur = [], copy.deepcopy(desc)
    for rnd in range(MAX_ROUNDS + 1):
        claims = check_all(img, cur)
        wrong = [c for c in claims if c["verdict"] == "wrong"]
        rounds.append({"round": rnd, "description": cur, "claims": claims, "n_wrong": len(wrong)})
        if not wrong or rnd == MAX_ROUNDS:
            break
        cur = rewrite(img, cur, wrong)
    final = rounds[-1]["claims"]
    flagged = [dict(c, needs_human_check=True) for c in final if c["verdict"] != "supported"]
    return {"rounds_used": len(rounds) - 1, "rounds": rounds, "final_description": cur,
            "needs_human_check": flagged,
            "tokens_in": USAGE["in"] - snap0["in"], "tokens_out": USAGE["out"] - snap0["out"],
            "calls": USAGE["calls"] - snap0["calls"], "search_calls": USAGE["search_calls"] - snap0["search_calls"],
            "seconds": round(time.time() - t0, 1)}
