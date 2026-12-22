"""Web app backend: a small JSON API over the prototype, plus the built React app.

Usage:
  python3 server.py [--port 8000] [--out out]

Then open http://127.0.0.1:8000. Build the front end first: cd ../webapp && npm run build.

API (all JSON, 127.0.0.1 only):
  GET  /api/lectures                          lectures in OUT (folders with descriptions/)
  GET  /api/lectures/<name>                   slides: title, text, description, MathML, image URL
  POST /api/lectures/<name>/braille           {width} -> BRF, preview, tactile images, check
  POST /api/lectures/<name>/check             {page} -> accuracy check of that slide's description (model calls)
  POST /api/lectures/<name>/narrate           {page} -> checked script + speech for that slide (model calls)
  POST /api/lectures/<name>/review            {page, status?, description?} -> SAS review: edit, approve
  GET  /api/review                            every slide with its check state, for the SAS review view
  GET  /api/config                            {mode: "full"}; the Vercel copy says "demo"
  POST /api/upload?filename=x.pdf&kind=pdf|paper   body: the PDF bytes -> runs run.py (with the accuracy check)
  POST /api/plan?filename=x.pdf&kind=pdf|paper     body: the PDF -> chapters and batches, nothing described yet
  POST /api/jobs/<name>                       {pages, narrate} -> start the batches in the background
  GET  /api/jobs/<name>                       progress: slides done, each batch's status
  POST /api/upload-url                        {url} a YouTube address -> frames + captions -> lecture
  GET  /files/<name>/<path>                   images and braille files of a lecture
  GET  /                                      the React app (webapp/dist)

Uses the same code as the command line: describe.py, braille.py, build_html.py.
"""
import argparse
import csv
import http.server
import hmac
import json
import os
import pathlib
import re
import subprocess
import jobs
import sys
import tempfile
import urllib.parse

import braille
import build_html
import check
import describe
import inputs
import narrate
import review

HERE = pathlib.Path(__file__).parent
DIST = HERE.parent / "webapp" / "dist"
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,80}$")
MAX_UPLOAD = 200 * 1000 * 1000  # 200 MB: a large textbook; each batch is still only 8 pages


class ApiError(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code = code


def lecture_dir(out_root, name):
    if not NAME_RE.match(name or ""):
        raise ApiError(404, "Unknown lecture.")
    d = (out_root / name).resolve()
    if d.parent != out_root.resolve() or not (d / "descriptions").is_dir():
        raise ApiError(404, "Unknown lecture.")
    return d


def list_lectures(out_root):
    items = []
    for d in sorted(p for p in out_root.iterdir() if p.is_dir() and NAME_RE.match(p.name)):
        n = len(list((d / "descriptions").glob("page-*.json"))) if (d / "descriptions").is_dir() else 0
        if n:
            states = [slide_state(d, int(f.stem.split("-")[1]), d.name) for f in sorted((d / "descriptions").glob("page-*.json"))]
            items.append({"name": d.name, "title": pretty(d), "slides": n,
                          "braille": (d / "braille").is_dir(), "kind": source_info(d).get("kind", "pdf"),
                          "checked": sum(x["check"] is not None for x in states),
                          "narrated": sum(x["narration"] is not None for x in states),
                          "needs_review": sum(x["needs_review"] for x in states)})
    return items


def source_info(d):
    f = d / "source.json"
    try:
        return json.loads(f.read_text()) if f.exists() else {"kind": "pdf"}
    except json.JSONDecodeError:
        return {"kind": "pdf"}


def pretty(d):
    src = source_info(d)
    if src.get("kind") == "youtube" and src.get("title"):
        return src["title"]
    html = next(d.glob("*-accessible.html"), None)
    base = html.name.replace("-accessible.html", "") if html else d.name
    if base.startswith("http"):  # PDFs downloaded from a URL: keep the file name only
        base = base.split("__")[-1].removesuffix(".pdf")
    return base.replace("_", " ").replace("-", " ").strip()


def slide_state(d, page, name):
    """Check report, narration and review state of one slide, as the web app needs them."""
    rep = check.load_report(d, page)
    man = narrate.load_manifest(d, page)
    rev = review.load(d, page)
    desc_file = d / "descriptions" / f"page-{page:03d}.json"
    stale = bool(man) and man.get("description_sha") != narrate.description_sha(json.loads(desc_file.read_text()))
    reasons = list(rep["reasons"]) if rep and rep.get("needs_human_check") else []
    if man and man.get("needs_human_check"):
        reasons.append(f"{len(man['check']['dropped'])} narration line(s) could not be confirmed and were left out")
    return {
        "check": ({**check.summary(rep), "claims": [{k: c.get(k) for k in ("id", "text", "type", "verdict", "evidence", "source")}
                                                  for c in rep["claims"]]} if rep else None),
        "narration": narrate.public(man, name) if man and not stale else None,
        "narration_stale": stale,
        "review": rev,
        "reasons": reasons,
        "needs_review": bool(reasons) and rev["status"] != "approved",
    }


def lecture(out_root, name, mathml=build_html.latex_to_mathml):
    d = lecture_dir(out_root, name)
    manifest = {}
    if (d / "slides.json").exists():
        manifest = {s["page"]: s for s in json.loads((d / "slides.json").read_text())}
    slides = []
    for f in sorted((d / "descriptions").glob("page-*.json")):
        page = int(f.stem.split("-")[1])
        desc = json.loads(f.read_text())
        for m in desc.get("math", []):
            try:
                m["mathml"] = mathml(m.get("latex", ""))
            except Exception:  # pandoc missing or bad LaTeX: the client shows the LaTeX
                m["mathml"] = None
        for it in desc.get("items") or []:
            if it.get("kind") == "equation":
                try:
                    it["mathml"] = mathml(it.get("latex") or it.get("text", ""))
                except Exception:
                    it["mathml"] = None
        info = manifest.get(page, {})
        slides.append({"page": page, "title": info.get("title") or f"Slide {page}",
                       "text": info.get("text", ""), "description": desc,
                       "image": f"/files/{name}/images/page-{page:03d}.png", **slide_state(d, page, name)})
    chapters = []
    if (d / "plan.json").exists():  # the chapters the upload was split into, for the slide list
        try:
            done = {s["page"] for s in slides}
            for sec in json.loads((d / "plan.json").read_text()).get("sections", []):
                pages = [p for p in sec.get("pages", []) if p in done]
                if pages:
                    chapters.append({"title": sec.get("title", ""), "pages": pages})
        except (json.JSONDecodeError, KeyError, TypeError):
            chapters = []
    return {"name": name, "title": pretty(d), "slides": slides, "braille": braille_info(d, name),
            "source": source_info(d), "chapters": chapters}


def review_items(out_root):
    """One row per slide of every lecture, for the SAS review view (the page filters and sorts)."""
    rows = []
    for l in list_lectures(out_root):
        lec = lecture(out_root, l["name"], mathml=lambda _: None)
        for s in lec["slides"]:
            rows.append({"lecture": l["name"], "lecture_title": l["title"], "page": s["page"], "title": s["title"],
                         "overview": s["description"]["overview"], "reasons": s["reasons"],
                         "needs_review": s["needs_review"], "status": s["review"]["status"],
                         "edited": s["review"]["edited"], "checked": s["check"] is not None})
    return rows


def braille_info(d, name):
    b = d / "braille"
    brf = next(b.glob("*.brf"), None) if b.is_dir() else None
    if not brf:
        return None
    preview = b / f"{brf.stem}-preview.txt"
    checks = list(csv.DictReader((b / "check.csv").open())) if (b / "check.csv").exists() else []
    return {"brf": f"/files/{name}/braille/{brf.name}",
            "preview": preview.read_text(encoding="utf-8") if preview.exists() else "",
            "graphics": [f"/files/{name}/braille/graphics/{g.name}" for g in sorted((b / "graphics").glob("*.png"))],
            "check": checks}


def pdf_texts(pdf):
    """Text of every page in one pdftotext call (pages are separated by form feeds)."""
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return {i + 1: t for i, t in enumerate(out.split("\f")) if i < page_total(pdf)}


def page_total(pdf):
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(next(l.split()[-1] for l in info.splitlines() if l.startswith("Pages:")))


def make_handler(out_root, client=None, backend=None, runner=None, llm=None, tts=None, video_runner=None,
                 batch_runner=None):
    out_root = pathlib.Path(out_root).resolve()
    speech = {}

    def get_llm():
        if llm is not None:
            return llm
        if backend != "gemini" or client is None:
            raise ApiError(503, "Checking and narration need the Gemini backend, which is not set up.")
        return check.gemini_llm(client)

    def get_tts():
        if tts is not None:
            return tts
        if "f" not in speech:
            try:
                speech["f"] = narrate.gemini_tts()
            except (KeyError, SystemExit):
                raise ApiError(503, "Speech is not set up: GEMINI_API_KEY is missing.")
        return speech["f"]

    def page_of(b, d):
        try:
            page = int(b.get("page"))
        except (TypeError, ValueError):
            raise ApiError(400, "Say which slide.")
        if not (d / "descriptions" / f"page-{page:03d}.json").exists():
            raise ApiError(404, f"Slide {page} has not been processed.")
        return page

    class Handler(http.server.SimpleHTTPRequestHandler):
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                          ".txt": "text/plain; charset=utf-8", ".brf": "text/plain; charset=us-ascii",
                          ".js": "text/javascript", ".svg": "image/svg+xml", ".wav": "audio/wav"}

        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(DIST), **k)

        def log_message(self, *a):
            pass

        def _json(self, code, obj):
            data = json.dumps(obj, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _body(self, limit=20_000):
            n = int(self.headers.get("Content-Length", 0))
            if n > limit:
                raise ApiError(413, "The request is too large.")
            return self.rfile.read(n)

        def _route(self, method):
            url = urllib.parse.urlparse(self.path)
            parts = [urllib.parse.unquote(p) for p in url.path.strip("/").split("/")]
            if parts[:2] == ["api", "lectures"]:
                if method == "GET" and len(parts) == 2:
                    return self._json(200, list_lectures(out_root))
                if method == "GET" and len(parts) == 3:
                    return self._json(200, lecture(out_root, parts[2]))
                if method == "POST" and len(parts) == 4 and parts[3] in ("check", "narrate", "review"):
                    d = lecture_dir(out_root, parts[2])
                    b = json.loads(self._body(200_000) or b"{}")
                    page = page_of(b, d)
                    try:
                        if parts[3] == "check":
                            if b.get("force") or not check.load_report(d, page):
                                manifest = {x["page"]: x for x in json.loads((d / "slides.json").read_text())} if (d / "slides.json").exists() else {}
                                desc = json.loads((d / "descriptions" / f"page-{page:03d}.json").read_text())
                                rep = check.check_slide(get_llm(), d / "images" / f"page-{page:03d}.png", desc, manifest.get(page, {}).get("text", ""))
                                if rep["changed"]:
                                    (d / "descriptions" / f"page-{page:03d}.json").write_text(json.dumps(rep["final_description"], indent=2))
                                check.report_path(d, page).parent.mkdir(exist_ok=True)
                                check.report_path(d, page).write_text(json.dumps(rep, indent=2))
                        elif parts[3] == "narrate":
                            narrate.narrate_slide(get_llm(), get_tts(), d, page, force=bool(b.get("force")))
                        else:
                            review.save(d, page, status=b.get("status"), description=b.get("description"), note=b.get("note"))
                    except (review.ReviewError, describe.DescribeError) as e:
                        raise ApiError(400 if isinstance(e, review.ReviewError) else 502, str(e))
                    return self._json(200, next(s for s in lecture(out_root, parts[2], mathml=lambda _: None)["slides"] if s["page"] == page))
                if method == "POST" and len(parts) == 4 and parts[3] == "braille":
                    d = lecture_dir(out_root, parts[2])
                    b = json.loads(self._body() or b"{}")
                    width = int(b.get("width", 32))
                    if width not in (20, 32, 40):
                        raise ApiError(400, "Width must be 20, 32 or 40 cells.")
                    try:
                        braille.build(d, width=width)
                    except braille.BrailleError as e:
                        raise ApiError(500, str(e))
                    return self._json(200, braille_info(d, parts[2]))
            if method == "GET" and parts == ["api", "config"]:
                return self._json(200, {"mode": "full"})
            if method == "GET" and parts == ["api", "review"]:
                return self._json(200, review_items(out_root))
            if method == "POST" and parts == ["api", "plan"]:
                q = urllib.parse.parse_qs(url.query)
                fname = pathlib.Path(q.get("filename", ["lecture.pdf"])[0]).name
                stem = re.sub(r"[^A-Za-z0-9_.-]", "_", pathlib.Path(fname).stem)[:60] or "lecture"
                data = self._body(MAX_UPLOAD)
                if data[:4] != b"%PDF":
                    raise ApiError(400, "That file is not a PDF.")
                kind = q.get("kind", ["pdf"])[0]
                if kind not in ("pdf", "paper"):
                    raise ApiError(400, "Kind must be pdf or paper.")
                d = out_root / stem
                if jobs.Job.is_running(d):
                    raise ApiError(409, "A file with this name is being processed right now. Wait for it, or rename the file.")
                d.mkdir(parents=True, exist_ok=True)
                (d / f"{stem}.pdf").write_bytes(data)
                try:
                    texts = pdf_texts(d / f"{stem}.pdf")
                except (subprocess.SubprocessError, StopIteration, ValueError):
                    raise ApiError(400, "This PDF could not be read.")
                if kind == "paper":
                    keep, _ = inputs.select_paper_pages(str(d / f"{stem}.pdf"), len(texts), max_pages=10**6)
                    if not keep:
                        raise ApiError(400, "No page of this paper has a figure, table or equation to describe.")
                    texts = {p: texts[p] for p in keep}
                try:
                    model = get_llm()
                except ApiError:
                    model = None
                p = jobs.plan(texts, model)
                p.update(name=stem, kind=kind, total_pages=page_total(d / f"{stem}.pdf"))
                (d / "plan.json").write_text(json.dumps(p, indent=2))
                return self._json(200, p)
            if parts[:2] == ["api", "jobs"] and len(parts) == 3:
                d = (out_root / parts[2]).resolve()
                if not NAME_RE.match(parts[2]) or d.parent != out_root or not (d / f"{parts[2]}.pdf").exists():
                    raise ApiError(404, "No uploaded file with that name.")
                if method == "GET":
                    st = jobs.load_job(d)
                    if st is None:
                        raise ApiError(404, "Nothing has been started for this file.")
                    return self._json(200, jobs.public(st, jobs.Job.is_running(d)))
                if method == "POST":
                    b = json.loads(self._body() or b"{}")
                    plan_ = json.loads((d / "plan.json").read_text()) if (d / "plan.json").exists() else {}
                    allowed = {p for s in plan_.get("sections", []) for p in s["pages"]}
                    pages = [int(x) for x in b.get("pages", [])]
                    if not pages or not set(pages) <= allowed:
                        raise ApiError(400, "Choose at least one chapter.")
                    narrate_page = None
                    if b.get("narrate"):
                        llm_, tts_ = get_llm(), get_tts()
                        narrate_page = lambda pg: narrate.narrate_slide(llm_, tts_, d, pg)
                    job = jobs.Job(d, d / f"{parts[2]}.pdf", pages, kind=plan_.get("kind", "pdf"),
                                   narrate=bool(b.get("narrate")), narrate_page=narrate_page,
                                   run_batch=batch_runner)
                    try:
                        job.start()
                    except RuntimeError as e:
                        raise ApiError(409, str(e))
                    return self._json(202, jobs.public(job.state, True))
            if method == "POST" and parts == ["api", "upload-url"]:
                b = json.loads(self._body() or b"{}")
                try:
                    name = (video_runner or run_video)(out_root, b.get("url"), client, backend)
                except inputs.InputError as e:
                    raise ApiError(400, str(e))
                return self._json(200, {"name": name})
            if method == "POST" and parts == ["api", "upload"]:
                q = urllib.parse.parse_qs(url.query)
                fname = pathlib.Path(q.get("filename", ["lecture.pdf"])[0]).name
                stem = re.sub(r"[^A-Za-z0-9_.-]", "_", pathlib.Path(fname).stem)[:60] or "lecture"
                data = self._body(MAX_UPLOAD)
                if data[:4] != b"%PDF":
                    raise ApiError(400, "That file is not a PDF.")
                kind = q.get("kind", ["pdf"])[0]
                if kind not in ("pdf", "paper"):
                    raise ApiError(400, "Kind must be pdf or paper.")
                name = (runner or run_pdf)(out_root, stem, data, kind)
                return self._json(200, {"name": name})
            if method == "GET" and parts[0] == "files" and len(parts) >= 3:
                d = lecture_dir(out_root, parts[1])
                f = (d / "/".join(parts[2:])).resolve()
                if d not in f.parents or not f.is_file() or f.suffix not in (".png", ".brf", ".txt", ".csv", ".wav"):
                    raise ApiError(404, "Not found.")
                ctype = self.extensions_map.get(f.suffix, "application/octet-stream")
                data = f.read_bytes()
                status, total = 200, len(data)
                rng = re.match(r"bytes=(\d*)-(\d*)$", self.headers.get("Range", ""))
                if rng and f.suffix == ".wav" and (rng.group(1) or rng.group(2)):  # Safari needs ranges to play audio
                    a = int(rng.group(1)) if rng.group(1) else max(total - int(rng.group(2)), 0)
                    z = min(int(rng.group(2)), total - 1) if rng.group(1) and rng.group(2) else total - 1
                    if a > z:
                        raise ApiError(416, "Bad range.")
                    data, status = data[a:z + 1], 206
                self.send_response(status)
                if status == 206:
                    self.send_header("Content-Range", f"bytes {a}-{z}/{total}")
                if f.suffix == ".wav":
                    self.send_header("Accept-Ranges", "bytes")
                self.send_header("Content-Type", ctype)
                if f.suffix == ".brf":
                    self.send_header("Content-Disposition", f'attachment; filename="{f.name}"')
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return None
            if parts[0] == "api":
                raise ApiError(404, "Not found.")
            if method == "GET":  # the React app; unknown paths fall back to index.html
                if not (DIST / url.path.lstrip("/")).is_file():
                    self.path = "/index.html"
                return super().do_GET()
            raise ApiError(404, "Not found.")

        def _safe(self, method):
            try:
                code = os.environ.get("LECTERN_ACCESS_CODE")
                if method == "POST" and code and not hmac.compare_digest(self.headers.get("X-Access-Code", ""), code):
                    raise ApiError(401, "Enter the access code to make changes.")
                self._route(method)
            except ApiError as e:
                self._json(e.code, {"error": str(e)})
            except (ValueError, json.JSONDecodeError):
                self._json(400, {"error": "Bad request."})

        def do_GET(self):
            self._safe("GET")

        def do_POST(self):
            self._safe("POST")

    return Handler


def run_video(out_root, url, client, backend):
    """YouTube address -> lecture folder (frames + captions), then the accuracy check."""
    _, vid = inputs.check_youtube_url(url)
    if backend != "gemini" or client is None:
        raise ApiError(503, "Video needs the Gemini backend, which is not set up.")
    name = f"youtube-{vid}"
    out = out_root / name
    try:
        inputs.video_to_lecture(url, out, client, log=lambda m: print(m, file=sys.stderr))
        check.run_checks(check.gemini_llm(client), out)
    except (describe.DescribeError, subprocess.SubprocessError, FileNotFoundError) as e:
        raise ApiError(500, "Processing the video failed: " + (str(e).splitlines() or ["unknown error"])[-1])
    return name


def run_pdf(out_root, stem, data, kind="pdf"):
    """Run the release pipeline on an uploaded PDF. Returns the lecture folder name."""
    with tempfile.TemporaryDirectory() as tmp:
        pdf = pathlib.Path(tmp) / f"{stem}.pdf"
        pdf.write_bytes(data)
        cmd = [sys.executable, str(HERE / "run.py"), str(pdf), "--out", str(out_root / stem)]
        if kind == "paper":
            cmd.append("--paper")
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
        if r.returncode != 0:
            raise ApiError(500, "Processing failed: " + (r.stderr.strip().splitlines() or ["unknown error"])[-1])
    return stem


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--out", default=str(HERE / "out"))
    args = ap.parse_args()
    backend, model, client = describe.load_backend()
    if not DIST.is_dir():
        print("note: webapp/dist not found; run `npm run build` in webapp/ (the API still works)", file=sys.stderr)
    srv = http.server.ThreadingHTTPServer((args.host, args.port), make_handler(args.out, client, backend))
    print(f"backend {backend}, model {model}\nopen http://127.0.0.1:{args.port}  (Ctrl+C to stop)", file=sys.stderr)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
