"""Structured pipeline (week 12): MinerU for what is printed, Gemini for what is drawn, one checker per page.

    python3 structured.py LECTURE.pdf --out out/NAME [--pages 1-20] [--workers 6] [--no-narrate]

Steps, per run:
  1. MinerU (a self-hosted MinerU 3.4 service) parses the PDF once: every printed title, paragraph, list item,
     table and equation (LaTeX), with its box on the page and its reading order. Long PDFs go in parts.
  2. At the same time, Gemini looks at each page image (pages in parallel) and explains every visual:
     figures, charts, diagrams, photos, drawn tables. It also says where each visual is (a box).
  3. Merge, without another model call: each Gemini explanation goes right after the MinerU block whose box
     it overlaps most. The result is one ordered list of items per page. Every item has an id and a source:
     "slide" (printed, copied as MinerU read it) or "lectern" (written by Lectern, shown as "Enhanced by Lectern").
  4. Checker, one call per page: it sees the page image and the numbered items and returns, by id, what is
     wrong and the replacement, and anything on the page that no item covers (with the id it belongs after).
     Fixes are applied by id. A second pass checks only the items that changed.
  5. Coverage, without a model: every printed MinerU block must still be in the final list.
     If one is missing, or the checker still finds a problem, the page is flagged for a person.
  6. Narration is read from the same item list: printed items as they are, Lectern's items after the words
     "Enhanced by Lectern.". Each line is spoken by the Gemini voice.

Output (same folder layout the app already reads): images/, slides.json, descriptions/page-NNN.json (with the
item list in "items"), checks/page-NNN.json, narration/. Keys: GEMINI_API_KEY, MINERU_API_TOKEN, MINERU_BASE_URL.
"""
import argparse
import datetime
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import time
import urllib.request
import uuid
from concurrent.futures import ThreadPoolExecutor

import check
import describe
import narrate
import run as runmod

MINERU_CHUNK = 40          # pages per MinerU task; long PDFs go in parts
LECTERN_LABEL = "Enhanced by Lectern"
SKIP_TYPES = {"discarded", "header", "footer", "page_number", "page_header", "page_footer"}
VISUAL_TYPES = {"image", "image_body", "chart", "chart_body", "header_image", "footer_image"}
EQUATION_TYPES = {"equation", "interline_equation"}


# ---------------------------------------------------------------- 1. MinerU

def _mineru_cfg():
    describe._load_dotenv()
    base = os.environ.get("MINERU_BASE_URL", "").rstrip("/")
    token = os.environ.get("MINERU_API_TOKEN", "")
    if not base or not token:
        raise SystemExit("MINERU_BASE_URL and MINERU_API_TOKEN must be set (environment or prototype/.env)")
    return base, {"Authorization": f"Bearer {token}"}


def _multipart(fields, file_field, filename, data):
    b = uuid.uuid4().hex
    out = []
    for k, v in fields.items():
        out.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    out.append(f'--{b}\r\nContent-Disposition: form-data; name="{file_field}"; filename="{filename}"\r\n'
               f'Content-Type: application/pdf\r\n\r\n'.encode() + data + b"\r\n")
    out.append(f"--{b}--\r\n".encode())
    return b"".join(out), f"multipart/form-data; boundary={b}"


def _get(url, headers, timeout=60):
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as r:
        return json.loads(r.read())


def mineru_parse(pdf_bytes, name="doc", timeout=900):
    """One MinerU task. Returns pdf_info (a list of pages with para_blocks)."""
    base, auth = _mineru_cfg()
    body, ctype = _multipart({"backend": "vlm-auto-engine", "table_enable": "true", "return_middle_json": "true",
                              "return_md": "false", "formula_enable": "true", "lang_list": "en"},
                             "files", f"{name}.pdf", pdf_bytes)
    req = urllib.request.Request(f"{base}/tasks", data=body, headers={**auth, "Content-Type": ctype}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        task = json.loads(r.read())
    t0 = time.time()
    while True:
        st = _get(task["status_url"], auth)
        if st["status"] == "completed":
            break
        if st["status"] == "failed":
            raise RuntimeError(f"MinerU failed: {st.get('error')}")
        if time.time() - t0 > timeout:
            raise RuntimeError("MinerU timed out")
        time.sleep(2)
    res = _get(task["result_url"], auth, timeout=300)
    return next(iter(res["results"].values()))["middle_json"]["pdf_info"]


def pdf_part(pdf, first, last):
    """Pages first..last of a PDF as bytes (poppler: pdfseparate + pdfunite)."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdfseparate", "-f", str(first), "-l", str(last), str(pdf), f"{tmp}/p-%d.pdf"], check=True)
        parts = [f"{tmp}/p-{i}.pdf" for i in range(first, last + 1)]
        if len(parts) == 1:
            return pathlib.Path(parts[0]).read_bytes()
        subprocess.run(["pdfunite", *parts, f"{tmp}/out.pdf"], check=True)
        return pathlib.Path(f"{tmp}/out.pdf").read_bytes()


def mineru_pages(pdf, pages):
    """{page number: MinerU page} for the wanted pages, sending the PDF in parts of MINERU_CHUNK pages."""
    pages = sorted(pages)
    out, runs = {}, []
    for p in pages:  # contiguous runs, cut at MINERU_CHUNK
        if runs and p == runs[-1][1] + 1 and p - runs[-1][0] < MINERU_CHUNK:
            runs[-1][1] = p
        else:
            runs.append([p, p])
    for first, last in runs:
        info = mineru_parse(pdf_part(pdf, first, last), name=f"pages-{first}-{last}")
        for i, pg in enumerate(info):
            out[first + i] = pg
    return out


def _span_text(block):
    return "".join(str(s.get("content") or "") for line in block.get("lines") or [] for s in line.get("spans") or [])


def _table_rows(block):
    """Rows of a MinerU table from its HTML (cells in order)."""
    import html as h
    import re
    for line in [ln for b in block.get("blocks") or [block] for ln in b.get("lines") or []]:
        for s in line.get("spans") or []:
            if s.get("type") == "table" and s.get("html"):
                rows = re.findall(r"<tr[^>]*>(.*?)</tr>", s["html"], re.S)
                return [[h.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)]
                        for r in rows]
    return []


def mineru_items(page_no, mpage):
    """MinerU page -> ordered printed items. Visual blocks become empty 'figure' anchors."""
    w, h = mpage.get("page_size") or [1, 1]
    items, n = [], 0

    def box(b):
        x0, y0, x1, y1 = (b.get("bbox") or [0, 0, 0, 0])[:4]
        return [round(1000 * y0 / h), round(1000 * x0 / w), round(1000 * y1 / h), round(1000 * x1 / w)]

    def add(kind, text, b, **extra):
        nonlocal n
        n += 1
        items.append({"id": f"p{page_no}-m{n}", "source": "slide", "kind": kind, "text": text.strip(),
                      "box": box(b), "from": "mineru", **extra})

    blocks = sorted((b for b in mpage.get("para_blocks") or [] if b.get("type") not in SKIP_TYPES),
                    key=lambda b: (b.get("index", 1e6), (b.get("bbox") or [0, 0])[1]))
    for b in blocks:
        t = b.get("type")
        if t in ("image", "chart"):
            add("figure", "", b)
            for c in b.get("blocks") or []:
                if c.get("type") not in VISUAL_TYPES and _span_text(c).strip():
                    add("caption", _span_text(c), c)
        elif t == "table":
            rows = _table_rows(b)
            add("table", "; ".join(" | ".join(r) for r in rows), b, rows=rows)
            for c in b.get("blocks") or []:
                if c.get("type") in ("table_caption", "table_footnote") and _span_text(c).strip():
                    add("caption", _span_text(c), c)
        elif t in EQUATION_TYPES:
            add("equation", _span_text(b), b, latex=_span_text(b))
        elif t == "list":
            for c in b.get("blocks") or []:
                if _span_text(c).strip():
                    add("list_item", _span_text(c), c)
        else:
            txt = _span_text(b) or " ".join(_span_text(c) for c in b.get("blocks") or [])
            if txt.strip():
                add("title" if "title" in (t or "") else "text", txt, b)
    return items


# ---------------------------------------------------------------- 2. Gemini, in parallel

EXPLAIN_SYS = """You explain the visuals on one page of course material for a university student who is blind and uses a screen reader. The printed text of the page is read separately and exactly, so do NOT repeat paragraphs or titles; explain only what is drawn.
For every visual on the page (figure, chart, graph, diagram, photo, drawing, a table that is an image, a formula that is an image), return one entry:
- box_2d: [ymin, xmin, ymax, xmax] of the visual, scaled 0-1000 to the page image.
- kind: chart, diagram, photo, table_image, equation_image or other.
- overview: 1-2 sentences, what it is and its main point.
- details: one short sentence per fact: every label, every value (copy printed numbers exactly; if read off an axis, say "about"), every bar, slice, point, node or arrow with what it connects; for charts give each series with its colour if colour identifies it, and the first, last, highest and lowest values.
- relationships: how the parts work together: the idea the visual teaches. Include the worked example if one is shown.
- latex: for a formula, the LaTeX exactly as typeset; else empty.
- spoken: for a formula, the whole formula read aloud in plain words, symbol by symbol, the way a teacher would say it (for example "H sub c equals capital Pi sub a squared, minus one quarter times ..."); else empty.
Rules: describe what it teaches, not how it looks; never invent anything you cannot see; if something is unreadable say so; if the page has no visual, return an empty list."""

EXPLAIN_SCHEMA = {"type": "object", "properties": {"visuals": {"type": "array", "items": {"type": "object", "properties": {
    "box_2d": {"type": "array", "items": {"type": "integer"}}, "kind": {"type": "string"},
    "overview": {"type": "string"}, "details": {"type": "array", "items": {"type": "string"}},
    "relationships": {"type": "string"}, "latex": {"type": "string"}, "spoken": {"type": "string"}},
    "required": ["box_2d", "kind", "overview", "details", "relationships", "latex", "spoken"]}}}, "required": ["visuals"]}


def explain_page(llm, image):
    out, usage = llm(EXPLAIN_SYS, "Explain every visual on this page.", schema=EXPLAIN_SCHEMA, image=image)
    return out.get("visuals", []), usage


# ---------------------------------------------------------------- 3. Merge by position

def _iou(a, b):
    y0, x0, y1, x1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    inter = max(0, y1 - y0) * max(0, x1 - x0)
    area = lambda r: max(0, r[2] - r[0]) * max(0, r[3] - r[1])
    u = area(a) + area(b) - inter
    return inter / u if u else 0.0


def _sentence(t):
    """A spoken formula as a plain sentence: capital first letter, full stop. No labels such as "In words:"."""
    t = t.strip()
    return (t[0].upper() + t[1:] + ("" if t.endswith((".", "?", "!")) else ".")) if t else t


def _visual_text(v):
    parts = [v.get("overview", "")] + list(v.get("details") or []) + [v.get("relationships", "")]
    return " ".join(p.strip() for p in parts if p and p.strip())


def merge(page_no, printed, visuals):
    """Put each Gemini explanation right after the MinerU block it overlaps most (a figure, else any block),
    or by its vertical position if it overlaps nothing. Equations MinerU already read keep MinerU's LaTeX."""
    items = [dict(i) for i in printed]
    used = set()
    out_after = {}   # MinerU id -> list of lectern items
    loose = []
    for k, v in enumerate(visuals):
        vb = v.get("box_2d") or [0, 0, 0, 0]
        best, score = None, 0.0
        for it in items:
            s = _iou(vb, it["box"]) * (2 if it["kind"] in ("figure", "equation", "table") else 1)
            if s > score:
                best, score = it, s
        is_eq = best is not None and best["kind"] == "equation" and score > 0.1
        texts = ([_sentence(v['spoken'])] if v.get("spoken") else []) if is_eq else \
            [v.get("overview", "")] + list(v.get("details") or []) + [v.get("relationships", "")] + \
            ([_sentence(v['spoken'])] if v.get("spoken") else [])
        lec = [{"id": f"p{page_no}-g{k + 1}-{j + 1}", "source": "lectern", "kind": "explanation", "visual": v.get("kind", ""),
                "text": t.strip(), "box": vb, "from": "gemini"} for j, t in enumerate(x for x in texts if x and x.strip())]
        if best is not None and score > 0.05:
            out_after.setdefault(best["id"], []).extend(lec)
            used.add(best["id"])
        else:
            loose.extend(lec)
    merged = []
    for it in items:
        merged.append(it)
        merged.extend(out_after.get(it["id"], []))
    for lec in loose:  # by vertical position
        pos = next((i for i, it in enumerate(merged) if it["box"][0] > lec["box"][0]), len(merged))
        merged.insert(pos, lec)
    return [m for m in merged if not (m["kind"] == "figure" and not m["text"])] if visuals else merged


# ---------------------------------------------------------------- 4. Checker, by id

CHECK_SYS = """You are an independent checker for the accessible version of one page of course material. A blind student will rely on it. You see the page image and the numbered items of the accessible version, in reading order. Items with source "slide" are the printed text as read by a text reader; items with source "lectern" explain the visuals.
Do two jobs.
1. Coverage. First, from the IMAGE alone, list every fact a sighted student learns from this page, one per entry: every printed line, every axis and its range or tick values, every label, every value, every series, bar, slice, node, arrow and what it connects, every step, and the main point of each visual. Then, for each fact, give covered_by: the id of the item that states it, or "none". For "none", also give after_id (the item it belongs after, or "start"), source ("slide" if printed text, "lectern" if it explains a visual) and add: the text to add. Ignore page numbers, logos, decoration and website controls (buttons and links such as "Show source").
2. Accuracy. For every item, compare it with the page. verdict "ok" or "wrong". It is wrong if any word, number, label, symbol or relationship differs from the page, or if it states something the page does not show. For "wrong", give fix: the full corrected text of that item (empty fix = delete the item).
Do not report style or wording preferences."""

CHECK_SCHEMA = {"type": "object", "properties": {
    "facts": {"type": "array", "items": {"type": "object", "properties": {
        "fact": {"type": "string"}, "covered_by": {"type": "string"}, "after_id": {"type": "string"},
        "source": {"type": "string", "enum": ["slide", "lectern"]}, "add": {"type": "string"}},
        "required": ["fact", "covered_by", "after_id", "source", "add"]}},
    "verdicts": {"type": "array", "items": {"type": "object", "properties": {
        "id": {"type": "string"}, "verdict": {"type": "string", "enum": ["ok", "wrong"]},
        "reason": {"type": "string"}, "fix": {"type": "string"}}, "required": ["id", "verdict", "reason", "fix"]}}},
    "required": ["facts", "verdicts"]}


def _numbered(items):
    return json.dumps([{"id": i["id"], "source": i["source"], "kind": i["kind"], "text": i["text"]} for i in items],
                      ensure_ascii=False, indent=0)


def check_page(llm, image, page_no, items):
    """Two passes at most. Returns (items, report)."""
    items = [dict(i) for i in items]
    passes, usage = [], []
    todo = items
    for rnd in range(2):
        out, u = llm(CHECK_SYS, "Items:\n" + _numbered(items if rnd == 0 else todo), schema=CHECK_SCHEMA, image=image)
        usage.append(u)
        wrong = [v for v in out["verdicts"] if v["verdict"] == "wrong"]
        ids = {i["id"] for i in items}
        missing = [{"after_id": f["after_id"], "source": f["source"], "text": f["add"] or f["fact"]}
                   for f in out.get("facts", []) if rnd == 0 and (f["covered_by"] in ("", "none") or f["covered_by"] not in ids)]
        if rnd == 0:
            facts = out.get("facts", [])
        passes.append({"round": rnd, "n_items": len(items if rnd == 0 else todo), "wrong": wrong, "missing": missing,
                       **({"n_facts": len(facts), "n_facts_covered": len(facts) - len(missing)} if rnd == 0 else {})})
        if not wrong and not missing:
            break
        if rnd == 1:
            break
        changed = []
        by_id = {i["id"]: i for i in items}
        for v in wrong:
            it = by_id.get(v["id"])
            if not it:
                continue
            it["before"] = it["text"]
            it["text"] = v["fix"].strip()
            it["fixed_by_check"] = True
            changed.append(it)
        items = [i for i in items if i["text"]]
        for k, m in enumerate(missing):
            new = {"id": f"p{page_no}-c{k + 1}", "source": m["source"], "kind": "added_by_check", "text": m["text"].strip(),
                   "from": "check", "box": None}
            pos = 0 if m["after_id"] == "start" else next(
                (i + 1 for i, it in enumerate(items) if it["id"] == m["after_id"]), len(items))
            items.insert(pos, new)
            changed.append(new)
        todo = [c for c in changed if c["text"]]
        if not todo:
            break
    last = passes[-1]
    still_wrong = last["wrong"] if len(passes) > 1 else []
    return items, {"passes": passes, "still_wrong": still_wrong, "usage": usage, "facts": facts}


# ---------------------------------------------------------------- 5. Coverage (no model) and the page record

def coverage(printed, final):
    """Every printed MinerU block must still be present (as itself or as its checked fix)."""
    ids = {i["id"] for i in final}
    lost = [p for p in printed if p["kind"] != "figure" and p["text"] and p["id"] not in ids]
    return {"printed_blocks": sum(1 for p in printed if p["kind"] != "figure" and p["text"]), "printed_lost": lost}


def description_for_app(items, has_visual):
    """The item list plus the older fields, so braille, the HTML page and the review screen keep working."""
    lec = [i for i in items if i["source"] == "lectern"]
    return {"has_visual": has_visual,
            "overview": lec[0]["text"] if lec else next((i["text"] for i in items if i["kind"] == "title"), ""),
            "parts": [i["text"] for i in items if i["source"] == "slide"],
            "relationships": " ".join(i["text"] for i in lec[1:]),
            "math": [{"latex": i.get("latex") or i["text"], "spoken_context": "From the page."} for i in items if i["kind"] == "equation"],
            "tables": [{"caption": "Table from the page", "rows": i["rows"]} for i in items if i.get("rows")],
            "items": items, "pipeline": "structured-v1"}


def report_for_app(page_no, chk, cov, n_items):
    """Check report in the shape the app's badge reads (one claim per item)."""
    first = chk["passes"][0]
    wrong_ids = {v["id"] for v in chk["still_wrong"]}
    claims = []
    for v in first["wrong"]:
        claims.append({"id": v["id"], "text": v.get("reason", ""), "type": "item", "verdict": "wrong" if v["id"] in wrong_ids else "supported",
                       "evidence": ("still wrong after the fix: " if v["id"] in wrong_ids else "fixed by the checker: ") + v.get("reason", ""),
                       "source": "check"})
    reasons = []
    if chk["still_wrong"]:
        reasons.append(f"{len(chk['still_wrong'])} item(s) still wrong after the fix")
    if cov["printed_lost"]:
        reasons.append(f"{len(cov['printed_lost'])} printed line(s) are missing")
    fixed = len(first["wrong"]) - len(chk["still_wrong"])
    return {"checked_at": datetime.datetime.now().isoformat(timespec="seconds"), "pipeline": "structured-v1",
            "rounds_used": len(chk["passes"]) - 1, "rounds": chk["passes"], "claims": claims,
            "n_claims": n_items, "n_supported": n_items - len(chk["still_wrong"]), "n_wrong": len(chk["still_wrong"]), "n_unsure": 0,
            "n_fixed": fixed, "n_added": len(first["missing"]),
            "n_facts": first.get("n_facts", 0), "n_facts_covered_first_pass": first.get("n_facts_covered", 0), "coverage": {k: (len(v) if isinstance(v, list) else v) for k, v in cov.items()},
            "needs_human_check": bool(reasons), "reasons": reasons, "changed": bool(first["wrong"] or first["missing"]),
            "usage": chk["usage"]}


# ---------------------------------------------------------------- 6. Narration from the same items

def narration_lines(items):
    lines, in_lectern = [], False
    for it in items:
        t = it["text"].strip()
        if not t:
            continue
        if it["kind"] == "equation":
            continue  # read by the explanation in words; LaTeX is not speakable
        if it["source"] == "lectern":
            lines.append(("Enhanced by Lectern. " if not in_lectern else "") + t)
            in_lectern = True
        else:
            lines.append(t)
            in_lectern = False
    return lines


def narrate_items(synth, out, page, desc):
    nar = out / "narration"
    nar.mkdir(parents=True, exist_ok=True)
    clips, stats = [], {"clips_made": 0, "clips_cached": 0, "chars": 0, "text_tokens": 0, "audio_tokens": 0}
    lines = narration_lines(desc["items"])
    for i, text in enumerate(lines):
        f = nar / narrate.clip_name(text)
        meta = f.with_suffix(".json")
        if f.exists() and meta.exists():
            stats["clips_cached"] += 1
            m = json.loads(meta.read_text())
        else:
            data, u = synth(text)
            f.write_bytes(data)
            m = dict(u)
            meta.write_text(json.dumps(m))
            stats["clips_made"] += 1
        stats["chars"] += len(text)
        stats["text_tokens"] += m.get("text_tokens", 0)
        stats["audio_tokens"] += m.get("audio_tokens", 0)
        clips.append({"i": i, "text": text, "file": f.name, "seconds": round(narrate.wav_seconds(f.read_bytes()), 2)})
    stats["audio_seconds"] = round(sum(c["seconds"] for c in clips), 1)
    line_check = {"n_lines": len(lines), "n_supported": len(lines), "first_pass_wrong": 0, "rounds_used": 0, "dropped": [],
                  "needs_human_check": False, "note": "lines are the checked items, read as they are"}
    man = {"page": page, "script_model": "items", "tts_model": narrate.TTS_MODEL, "voice": narrate.VOICE, "style": narrate.STYLE,
           "description_sha": narrate.description_sha(desc), "check": line_check, "needs_human_check": False,
           "lines": clips, "stats": stats, "script_usage": {}, "seconds": 0}
    narrate.manifest_path(out, page).write_text(json.dumps(man, indent=2))
    return man


# ---------------------------------------------------------------- run

def process(pdf, out, pages, workers=6, do_narrate=True, log=print):
    pdf, out = pathlib.Path(pdf), pathlib.Path(out)
    (out / "images").mkdir(parents=True, exist_ok=True)
    (out / "descriptions").mkdir(exist_ok=True)
    (out / "checks").mkdir(exist_ok=True)
    backend, model, client = describe.load_backend()
    llm = check.gemini_llm(client)
    t0 = time.time()

    # MinerU (whole PDF, in parts) and page images at the same time
    with ThreadPoolExecutor(1 + workers) as ex:
        mfut = ex.submit(mineru_pages, pdf, pages)
        imgs = dict(zip(pages, ex.map(lambda p: runmod.render(pdf, p, out / "images"), pages)))
        # Gemini on every page in parallel while MinerU runs
        gfut = {p: ex.submit(explain_page, llm, pathlib.Path(imgs[p]).read_bytes()) for p in pages}
        mpages = mfut.result()
        t_mineru = round(time.time() - t0, 1)
        visuals = {p: f.result() for p, f in gfut.items()}
    t_parallel = round(time.time() - t0, 1)
    log(f"MinerU and Gemini done in {t_parallel}s (MinerU alone {t_mineru}s)")

    def finish(p):
        printed = mineru_items(p, mpages.get(p, {}))
        vis, vu = visuals[p]
        merged = merge(p, printed, vis)
        image = pathlib.Path(imgs[p]).read_bytes()
        final, chk = check_page(llm, image, p, merged)
        cov = coverage(printed, final)
        desc = description_for_app(final, bool(vis))
        rep = report_for_app(p, chk, cov, len(final))
        rep["usage"] = [vu] + rep["usage"]
        (out / "descriptions" / f"page-{p:03d}.json").write_text(json.dumps(desc, indent=2, ensure_ascii=False))
        check.report_path(out, p).write_text(json.dumps(rep, indent=2, ensure_ascii=False))
        log(f"page {p}: {len(printed)} printed, {len(vis)} visuals, {len(final)} items; "
            f"check fixed {rep['n_fixed']}, added {rep['n_added']}" + (" · needs a person" if rep["needs_human_check"] else ""))
        return p, desc, rep

    with ThreadPoolExecutor(workers) as ex:
        done = list(ex.map(finish, pages))
    slides = [{"page": p, "title": next((i["text"] for i in d["items"] if i["kind"] == "title"), f"Page {p}")[:120],
               "text": runmod.page_text(pdf, p), "image": f"images/page-{p:03d}.png"} for p, d, _ in done]
    old = json.loads((out / "slides.json").read_text()) if (out / "slides.json").exists() else []
    keep = [s for s in old if s["page"] not in set(pages)]
    (out / "slides.json").write_text(json.dumps(sorted(keep + slides, key=lambda s: s["page"]), indent=2))

    if do_narrate:
        synth = narrate.gemini_tts()
        with ThreadPoolExecutor(3) as ex:
            list(ex.map(lambda t: narrate_items(synth, out, t[0], t[1]), done))
        log("narration done")

    tok_in = sum(u.get("input_tokens", 0) for _, _, r in done for u in r["usage"])
    tok_out = sum(u.get("output_tokens", 0) for _, _, r in done for u in r["usage"])
    summary = {"pages": len(pages), "seconds": round(time.time() - t0, 1), "parallel_seconds": t_parallel,
               "mineru_seconds": t_mineru, "tokens_in": tok_in, "tokens_out": tok_out,
               "fixed": sum(r["n_fixed"] for _, _, r in done), "added": sum(r["n_added"] for _, _, r in done),
               "needs_person": [p for p, _, r in done if r["needs_human_check"]]}
    (out / "structured-run.json").write_text(json.dumps(summary, indent=2))
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--out", required=True)
    ap.add_argument("--pages", default="")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--no-narrate", action="store_true")
    a = ap.parse_args()
    n = runmod.page_count(a.pdf)
    pages = runmod.parse_pages(a.pages, n) if a.pages else list(range(1, n + 1))
    s = process(a.pdf, a.out, pages, a.workers, not a.no_narrate)
    print(json.dumps(s, indent=2))


if __name__ == "__main__":
    sys.exit(main())
