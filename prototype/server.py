"""Web app backend: a small JSON API over the prototype, plus the built React app.

Usage:
  python3 server.py [--port 8000] [--out out]

Then open http://127.0.0.1:8000. Build the front end first: cd ../webapp && npm run build.

API (all JSON, 127.0.0.1 only):
  GET  /api/lectures                          lectures in OUT (folders with descriptions/)
  GET  /api/lectures/<name>                   slides: title, text, description, MathML, image URL
  POST /api/lectures/<name>/ask               {page, question, history:[{question, answer}]} -> {answer}
  POST /api/lectures/<name>/braille           {width} -> BRF, preview, tactile images, check
  POST /api/upload?filename=x.pdf             body: the PDF bytes -> runs run.py, returns the lecture
  GET  /files/<name>/<path>                   images and braille files of a lecture
  GET  /                                      the React app (webapp/dist)

Uses the same code as the command line: describe.py, ask.py, braille.py, build_html.py.
"""
import argparse
import csv
import http.server
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.parse

import ask
import braille
import build_html
import describe

HERE = pathlib.Path(__file__).parent
DIST = HERE.parent / "webapp" / "dist"
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,80}$")
MAX_UPLOAD = 60 * 1024 * 1024  # 60 MB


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
            items.append({"name": d.name, "title": pretty(d), "slides": n,
                          "braille": (d / "braille").is_dir()})
    return items


def pretty(d):
    html = next(d.glob("*-accessible.html"), None)
    base = html.name.replace("-accessible.html", "") if html else d.name
    if base.startswith("http"):  # PDFs downloaded from a URL: keep the file name only
        base = base.split("__")[-1].removesuffix(".pdf")
    return base.replace("_", " ").replace("-", " ").strip()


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
        info = manifest.get(page, {})
        slides.append({"page": page, "title": info.get("title") or f"Slide {page}",
                       "text": info.get("text", ""), "description": desc,
                       "image": f"/files/{name}/images/page-{page:03d}.png"})
    return {"name": name, "title": pretty(d), "slides": slides, "braille": braille_info(d, name)}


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


def make_handler(out_root, client=None, backend=None, ask_call=None, runner=None):
    out_root = pathlib.Path(out_root).resolve()

    class Handler(http.server.SimpleHTTPRequestHandler):
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                          ".txt": "text/plain; charset=utf-8", ".brf": "text/plain; charset=us-ascii",
                          ".js": "text/javascript", ".svg": "image/svg+xml"}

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
                if method == "POST" and len(parts) == 4 and parts[3] == "ask":
                    d = lecture_dir(out_root, parts[2])
                    b = json.loads(self._body() or b"{}")
                    try:
                        r = ask.answer(client, backend, b.get("question"), b.get("page"), d,
                                       call=ask_call, history=b.get("history"))
                    except ask.AskError as e:
                        ask.log(d, b.get("page"), b.get("question"), error=str(e))
                        raise ApiError(400, str(e))
                    ask.log(d, b.get("page"), b.get("question"), r)
                    return self._json(200, {"answer": r["answer"], "found_on_slide": r["found_on_slide"]})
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
            if method == "POST" and parts == ["api", "upload"]:
                q = urllib.parse.parse_qs(url.query)
                fname = pathlib.Path(q.get("filename", ["lecture.pdf"])[0]).name
                stem = re.sub(r"[^A-Za-z0-9_.-]", "_", pathlib.Path(fname).stem)[:60] or "lecture"
                data = self._body(MAX_UPLOAD)
                if data[:4] != b"%PDF":
                    raise ApiError(400, "That file is not a PDF.")
                name = (runner or run_pdf)(out_root, stem, data)
                return self._json(200, {"name": name})
            if method == "GET" and parts[0] == "files" and len(parts) >= 3:
                d = lecture_dir(out_root, parts[1])
                f = (d / "/".join(parts[2:])).resolve()
                if d not in f.parents or not f.is_file() or f.suffix not in (".png", ".brf", ".txt", ".csv"):
                    raise ApiError(404, "Not found.")
                ctype = self.extensions_map.get(f.suffix, "application/octet-stream")
                data = f.read_bytes()
                self.send_response(200)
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


def run_pdf(out_root, stem, data):
    """Run the release pipeline on an uploaded PDF. Returns the lecture folder name."""
    with tempfile.TemporaryDirectory() as tmp:
        pdf = pathlib.Path(tmp) / f"{stem}.pdf"
        pdf.write_bytes(data)
        r = subprocess.run([sys.executable, str(HERE / "run.py"), str(pdf), "--out", str(out_root / stem)],
                           capture_output=True, text=True, timeout=900)
        if r.returncode != 0:
            raise ApiError(500, "Processing failed: " + (r.stderr.strip().splitlines() or ["unknown error"])[-1])
    return stem


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--out", default=str(HERE / "out"))
    args = ap.parse_args()
    backend, model, client = describe.load_backend()
    if not DIST.is_dir():
        print("note: webapp/dist not found; run `npm run build` in webapp/ (the API still works)", file=sys.stderr)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(args.out, client, backend))
    print(f"backend {backend}, model {model}\nopen http://127.0.0.1:{args.port}  (Ctrl+C to stop)", file=sys.stderr)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
