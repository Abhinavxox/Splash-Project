"""Vercel function: POST /api/lectures/<name>/ask -> {answer, found_on_slide}.

Copied into the bundle as api/ask.py by build_vercel.py. It reuses prototype/ask.py
unchanged. Lectures are read-only here (no upload, no new braille, no log file).
Abuse limits: 20 questions per visitor per 10 minutes per instance, 500 characters
per question (ask.py), at most 6 earlier turns (ask.py).
"""
import json
import pathlib
import sys
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE / "_lib"))
import ask  # noqa: E402
import describe  # noqa: E402

DATA = HERE / "_data"
LIMIT, WINDOW = 20, 600
_hits: dict[str, list[float]] = {}
_client = None


def _allowed(ip):
    now = time.time()
    hits = [t for t in _hits.get(ip, []) if now - t < WINDOW]
    _hits[ip] = hits + [now]
    return len(hits) < LIMIT


class handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        global _client
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        name = q.get("name", [""])[0]
        d = (DATA / name).resolve()
        if not name or DATA not in d.parents or not d.is_dir():
            return self._json(404, {"error": "That lecture is not on this site."})
        ip = (self.headers.get("x-forwarded-for") or "?").split(",")[0].strip()
        if not _allowed(ip):
            return self._json(429, {"error": "Too many questions in a short time. Please wait a few minutes."})
        try:
            b = json.loads(self.rfile.read(min(int(self.headers.get("content-length") or 0), 20_000)) or b"{}")
        except json.JSONDecodeError:
            return self._json(400, {"error": "The request was not valid."})
        try:
            if _client is None:
                backend, _, _client = describe.load_backend()
            r = ask.answer(_client, "gemini", b.get("question"), b.get("page"), d, history=b.get("history"))
        except ask.AskError as e:
            return self._json(400, {"error": str(e)})
        except SystemExit:
            return self._json(503, {"error": "Asking is not set up on this site."})
        return self._json(200, {"answer": r["answer"], "found_on_slide": r["found_on_slide"]})

    def do_GET(self):
        self._json(405, {"error": "Use POST."})
