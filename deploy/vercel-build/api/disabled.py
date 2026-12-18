"""Vercel function for features that only work on the laptop version."""
import json
from http.server import BaseHTTPRequestHandler

MSG = ("This works only on the laptop version of Lectern: it needs liblouis, poppler, pandoc, ffmpeg and "
       "long-running model calls, which this website does not have. The braille file, checks and narration "
       "already made are available here.")


class handler(BaseHTTPRequestHandler):
    def _send(self):
        body = json.dumps({"error": MSG}).encode()
        self.send_response(503)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = _send
