"""Accuracy check for slide descriptions (week 10, from prototypes/PD-accuracy-loop).

Runs after a slide is described. A separate model call splits the description into claims and
judges each claim against the slide image, so the writer does not grade its own work.
Wrong claims trigger a rewrite (at most MAX_ROUNDS). Whatever is still not supported after the
last round is flagged needs_human_check for SAS staff.

Result, per slide: OUT_DIR/checks/page-NNN.json. The description file is rewritten only when
a fix round changed it; the text before the fix stays in the report (description_before).

All model calls go through one function, llm(system, text, schema=None, image=None, search=False),
which returns (reply, usage). reply is a dict when a schema is given, else text. Tests pass a fake;
gemini_llm() is the real one.
"""
import copy
import datetime
import json
import pathlib
import re
import time
from concurrent.futures import ThreadPoolExecutor

import describe

MAX_ROUNDS = 2
WORKERS = 6

CLAIM_TYPES = ["number", "label", "relation", "math", "inference", "general"]
CLAIM_SCHEMA = {"type": "object", "properties": {"claims": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "text": {"type": "string"},
    "type": {"type": "string", "enum": CLAIM_TYPES}},
    "required": ["id", "text", "type"]}}}, "required": ["claims"]}
VERDICT_SCHEMA = {"type": "object", "properties": {
    "verdict": {"type": "string", "enum": ["supported", "wrong", "not_checkable"]},
    "evidence": {"type": "string"}}, "required": ["verdict", "evidence"]}
BATCH_SCHEMA = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"},
    "verdict": {"type": "string", "enum": ["supported", "wrong", "not_checkable"]},
    "evidence": {"type": "string"}}, "required": ["id", "verdict", "evidence"]}}}, "required": ["verdicts"]}

FACTUAL = ("number", "label", "relation", "math")
BATCH_SIZE = 25  # claims per checking call; one call carries the image once instead of once per claim
THINKING = "low"  # thinking level of the real model for every call here (see gemini_llm)

EXTRACT_SYS = """You split a description of a lecture slide into atomic claims. One claim = one fact that can be true or false on its own. Copy the wording of the description; do not add, judge or fix anything. Number ids c1, c2, ...
type:
- number: a quantity, dimension, count or value read off the slide. For chart or table data, make one claim per row or per series (all its values together), not one per cell.
- label: a title, caption, heading or name that the description says is written on the slide.
- relation: what connects to / points to / is inside / is computed from what; also a trend over several points.
- math: a formula or the meaning of a formula.
- inference: an explanation, definition, role, function, terminology or interpretation that is not printed on the slide (including any sentence that starts "Interpretation:").
- general: a statement about the world that is not about this slide at all.
Do not make a separate claim for a restatement of a fact already claimed. Cover the whole description, including every table or chart value. When the description calls chart data a "table", the claim is about the data, not about the word "table"."""

CHECK_SYS = """You are an independent fact checker for a lecture-slide description that a blind student will rely on. You see the slide image and a numbered list of claims from the description. You did not write the description. Judge every claim against the slide image only and return one verdict per claim id.
Standards by claim type:
- number: a printed value must match exactly. A value that is not printed but is given as approximate ("about", "~") is supported if it is within about 5 percent of the axis span of where the data point is drawn. Recompute sums, differences and products yourself.
- label: the text must match what is written on the slide. Words in brackets or after "Interpretation:" that gloss a label are not part of the label and are not judged as quotation.
- relation: connections, directions, positions and trends must be as drawn. A trend word such as "steadily" or "continuously" is wrong if any step reverses. A letter label marks the thing it touches; judge claims about which thing a label marks.
- math: the formula must match the slide, including which symbol every subscript, superscript, bar, hat or prime attaches to and how much it covers.
- inference: an explanation of what a shown thing is or does. Supported if it is consistent with what the slide shows and with standard knowledge of the subject. The fact that the slide does not contain the same words is NOT a reason for wrong. Wrong if the slide contradicts it, or if it presents a specific number, measurement, parameter value, name or result as part of this slide (for example "the slide states ...") and the slide shows nothing of the kind: that is invented. not_checkable only if it is a general explanation the slide gives no basis for either way.
- general: not_checkable unless the slide settles it.
For every type: judge the facts and ignore container words (a description may call chart data a "table"; that is not an error). A claim is wrong if the slide contradicts it or the claim asserts specific content of the slide (a value, label, element or statement) that is not on the slide; "the slide states X" when it does not is wrong, not not_checkable.
Verdict: supported, wrong, or not_checkable (the slide neither shows nor contradicts it). Evidence: one or two sentences saying what the slide shows."""

WEB_SYS = """You verify ONE general (non-slide) statement from a lecture-slide description using Google Search. Give verdict supported (search results confirm it), wrong (search results contradict it) or not_checkable (cannot confirm). Reply as JSON only: {"verdict": "...", "evidence": "..."}."""

REWRITE_SYS = describe.PROMPT + """

You are now CORRECTING an existing description. You get the slide image, the current description (JSON) and a list of claims an independent checker found wrong, with evidence. Produce the corrected description in the same JSON structure. Rules: use only what the slide shows; fix each wrong claim to match the slide; delete anything that is not on the slide; keep everything that was correct unchanged; do not add new content; do not add colour words, objects or details that the current description does not already contain unless the checker's evidence states them."""

# Numbered equation lines such as "(2)" at the end of a line, or "Eqn. (1)" in running text.
EQUATION_RE = re.compile(r"\(\d+\)\s*$|\bEqn?s?\.?\s*\(\d+\)|\bEquation\s+\d+", re.M)


def description_text(d):
    out = [f"Overview: {d.get('overview', '')}"]
    out += [f"Part: {p}" for p in d.get("parts", [])]
    out.append(f"Relationships: {d.get('relationships', '')}")
    out += [f"Math: {m['latex']} -- {m['spoken_context']}" for m in d.get("math", [])]
    for t in d.get("tables", []):
        out.append(f"Data '{t['caption']}': " + " | ".join(",".join(r) for r in t["rows"]))
    return "\n".join(out)


def gemini_llm(client, model=None, thinking=THINKING):
    """The real model call, with retries on transient errors. thinking: the Gemini thinking level for
    these calls (checking is read-and-compare work; the default level costs several times more output tokens)."""
    from google.genai import types
    model = model or describe.MODELS["gemini"]

    def llm(system, text, schema=None, image=None, search=False):
        parts = ([types.Part.from_bytes(data=image, mime_type="image/png")] if image else []) + [text]
        cfg = dict(system_instruction=system)
        if thinking:
            cfg.update(thinking_config=types.ThinkingConfig(thinking_level=thinking))
        if schema:
            cfg.update(response_mime_type="application/json", response_json_schema=schema)
        if search:
            cfg.update(tools=[types.Tool(google_search=types.GoogleSearch())])
        last = ""
        for attempt in range(3):
            try:
                r = client.models.generate_content(model=model, contents=parts,
                                                   config=types.GenerateContentConfig(**cfg))
                if r.text:
                    u = r.usage_metadata
                    usage = {"input_tokens": (u.prompt_token_count or 0) if u else 0,
                             "output_tokens": ((u.candidates_token_count or 0) + (getattr(u, "thoughts_token_count", 0) or 0)) if u else 0,
                             "search_calls": 1 if search else 0, "urls": _urls(r) if search else []}
                    return (json.loads(r.text) if schema else r.text), usage
            except Exception as e:  # transient API errors: wait and retry
                last = str(e)[:200]
                time.sleep(2 * (attempt + 1))
        raise describe.DescribeError("model call failed: " + (last or "empty reply"))
    return llm


def _urls(r):
    try:
        return [{"title": c.web.title, "uri": c.web.uri} for c in r.candidates[0].grounding_metadata.grounding_chunks or []]
    except Exception:
        return []


class Usage:
    def __init__(self):
        self.calls = self.tin = self.tout = self.search = 0

    def add(self, u):
        self.calls += 1
        self.tin += u.get("input_tokens", 0)
        self.tout += u.get("output_tokens", 0)
        self.search += u.get("search_calls", 0)

    def dict(self):
        return {"calls": self.calls, "input_tokens": self.tin, "output_tokens": self.tout, "search_calls": self.search}


def _call(llm, usage, *a, **k):
    reply, u = llm(*a, **k)
    usage.add(u)
    return reply, u


def extract_claims(llm, usage, desc):
    reply, _ = _call(llm, usage, EXTRACT_SYS, f"Description:\n{description_text(desc)}", CLAIM_SCHEMA)
    return reply["claims"]


def web_check(llm, usage, claim):
    text, u = _call(llm, usage, WEB_SYS, f"Statement: {claim['text']}", search=True)
    m = re.search(r"\{.*\}", text, re.S)
    try:
        wv = json.loads(m.group(0))
    except Exception:
        wv = {"verdict": "not_checkable", "evidence": "The web reply could not be read."}
    return {"verdict": wv.get("verdict", "not_checkable"), "evidence": wv.get("evidence", ""),
            "source": "web", "urls": u.get("urls", [])}


def check_batch(llm, usage, image, claims):
    """One call: the image once plus up to BATCH_SIZE claims. A claim the reply leaves out is
    not_checkable (never silently supported)."""
    listing = "\n".join(f"{c['id']} ({c['type']}): {c['text']}" for c in claims)
    reply, _ = _call(llm, usage, CHECK_SYS, f"Claims:\n{listing}", BATCH_SCHEMA, image=image)
    by_id = {v.get("id"): v for v in reply.get("verdicts", [])}
    out = []
    for c in claims:
        v = by_id.get(c["id"])
        out.append({"verdict": v["verdict"], "evidence": v.get("evidence", "")} if v
                   else {"verdict": "not_checkable", "evidence": "The checker returned no verdict for this claim."})
    return [{**v, "source": "slide", "urls": []} for v in out]


def check_claims(llm, usage, image, desc):
    claims = extract_claims(llm, usage, desc)
    batches = [claims[i:i + BATCH_SIZE] for i in range(0, len(claims), BATCH_SIZE)]
    with ThreadPoolExecutor(WORKERS) as ex:
        verdicts = [v for b in ex.map(lambda b: check_batch(llm, usage, image, b), batches) for v in b]
    for i, (c, v) in enumerate(zip(claims, verdicts)):
        if c["type"] == "general" and v["verdict"] == "not_checkable":  # source first; the web only for general facts
            verdicts[i] = web_check(llm, usage, c)
    return [{**c, **v} for c, v in zip(claims, verdicts)]


def rewrite(llm, usage, image, desc, wrong):
    lst = "\n".join(f"- {c['text']}  (checker: {c['evidence']})" for c in wrong)
    reply, _ = _call(llm, usage, REWRITE_SYS, f"Current description JSON:\n{json.dumps(desc)}\n\nWrong claims:\n{lst}",
                     describe.SCHEMA, image=image)
    return reply


def summarize(claims):
    n = len(claims)
    sup = sum(c["verdict"] == "supported" for c in claims)
    wrong = sum(c["verdict"] == "wrong" for c in claims)
    return {"n_claims": n, "n_supported": sup, "n_wrong": wrong, "n_unsure": n - sup - wrong}


def check_slide(llm, image_path, desc, slide_text="", max_rounds=MAX_ROUNDS):
    """Check one description. Returns the report (see module doc); the fixed description is in
    report["final_description"] and differs from the input only if a fix round ran."""
    image = pathlib.Path(image_path).read_bytes()
    usage, t0 = Usage(), time.time()
    cur, rounds = copy.deepcopy(desc), []
    for rnd in range(max_rounds + 1):
        claims = check_claims(llm, usage, image, cur)
        wrong = [c for c in claims if c["verdict"] == "wrong"]
        rounds.append({"round": rnd, "n_claims": len(claims), "n_wrong": len(wrong), "wrong": [c["text"] for c in wrong],
                       "wrong_detail": [{"text": c["text"], "type": c["type"], "evidence": c["evidence"]} for c in wrong]})
        if not wrong or rnd == max_rounds:
            break
        cur = rewrite(llm, usage, image, cur, wrong)
    # An inference or general claim the slide cannot settle is not a reason to call a person; an unconfirmed
    # factual claim (number, label, relation, math) or any claim the slide contradicts is.
    flagged = [c for c in claims if c["verdict"] == "wrong" or (c["verdict"] == "not_checkable" and c["type"] in FACTUAL)]
    reasons = []
    if flagged:
        reasons.append(f"{len(flagged)} claim(s) the check could not confirm from the slide")
    # Known miss from week 9: equations written in body text were left out. Catch it, do not trust the model.
    if EQUATION_RE.search(slide_text or "") and not cur.get("math"):
        reasons.append("the slide text has numbered equations but the description has no formulas")
    return {
        "checked_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "rounds_used": len(rounds) - 1, "rounds": rounds,
        "claims": claims, **summarize(claims),
        "needs_human_check": bool(reasons), "reasons": reasons,
        "changed": cur != desc, "description_before": desc if cur != desc else None,
        "final_description": cur,
        "usage": usage.dict(), "seconds": round(time.time() - t0, 1),
    }


def report_path(out_dir, page):
    return pathlib.Path(out_dir) / "checks" / f"page-{page:03d}.json"


def load_report(out_dir, page):
    f = report_path(out_dir, page)
    return json.loads(f.read_text()) if f.exists() else None


def run_checks(llm, out_dir, pages=None, force=False, workers=3, log=None):
    """Check every described slide of a lecture folder that has no report yet. Returns {page: report}."""
    out = pathlib.Path(out_dir)
    manifest = {}
    if (out / "slides.json").exists():
        manifest = {s["page"]: s for s in json.loads((out / "slides.json").read_text())}
    todo = []
    for f in sorted((out / "descriptions").glob("page-*.json")):
        p = int(f.stem.split("-")[1])
        if (pages is None or p in pages) and (force or not report_path(out, p).exists()):
            todo.append(p)

    def one(p):
        df = out / "descriptions" / f"page-{p:03d}.json"
        desc = json.loads(df.read_text())
        rep = check_slide(llm, out / "images" / f"page-{p:03d}.png", desc, manifest.get(p, {}).get("text", ""))
        if rep["changed"]:
            df.write_text(json.dumps(rep["final_description"], indent=2))
        report_path(out, p).parent.mkdir(parents=True, exist_ok=True)
        report_path(out, p).write_text(json.dumps(rep, indent=2))
        if log:
            log(f"page {p} checked: {rep['n_supported']}/{rep['n_claims']} supported"
                + (", needs a person" if rep["needs_human_check"] else ""))
        return p, rep

    with ThreadPoolExecutor(workers) as ex:
        return dict(ex.map(one, todo))


def summary(report):
    """The short form shown in the slide list and the badge."""
    if not report:
        return None
    keys = ("n_claims", "n_supported", "n_wrong", "n_unsure", "needs_human_check", "reasons", "rounds_used", "changed")
    return {k: report.get(k) for k in keys}
