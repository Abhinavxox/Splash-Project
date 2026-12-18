"""Tests for server.py, the web app API. No network, fake model and fake PDF runner."""
import http.server
import json
import pathlib
import shutil
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import server  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fakes import FakeLlm, fake_tts  # noqa: E402

DESC = {"has_visual": True, "overview": "A grid.", "parts": ["cell 56"], "relationships": "",
        "math": [{"latex": "a+b", "spoken_context": "Sum."}], "tables": []}


def make_root():
    from PIL import Image
    root = pathlib.Path(tempfile.mkdtemp())
    d = root / "lec1"
    (d / "descriptions").mkdir(parents=True)
    (d / "images").mkdir()
    (d / "descriptions" / "page-023.json").write_text(json.dumps(DESC))
    Image.new("RGB", (40, 20), "white").save(d / "images" / "page-023.png")
    (d / "slides.json").write_text(json.dumps([{"page": 23, "title": "Distance", "text": "56 32",
                                                "image": "images/page-023.png"}]))
    (d / "lec1-accessible.html").write_text("<html></html>")
    (root / "junk").mkdir()  # no descriptions: must not be listed
    return root


class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = make_root()
        cls.seen = []

        def fake_call(client, image_bytes, text):
            cls.seen.append(text)
            return json.dumps({"answer": "It is 56.", "found_on_slide": True}), {"input_tokens": 1, "output_tokens": 1}

        def fake_runner(out_root, stem, data, kind="pdf"):
            shutil.copytree(out_root / "lec1", out_root / stem)
            return stem

        cls.runs = []

        def fake_video(out_root, url, client, backend):
            cls.runs.append(url)
            shutil.copytree(out_root / "lec1", out_root / "youtube-abc")
            return "youtube-abc"

        cls.llm = FakeLlm(bad="invented")
        h = server.make_handler(cls.root, None, "gemini", ask_call=fake_call, runner=fake_runner,
                                llm=cls.llm, tts=fake_tts, video_runner=fake_video)
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
        cls.url = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def req(self, path, body=None, raw=None, method=None):
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        r = urllib.request.Request(self.url + path, data=data, method=method)
        try:
            with urllib.request.urlopen(r) as resp:
                ct = resp.headers["Content-Type"]
                b = resp.read()
                return resp.status, (json.loads(b) if "json" in ct else b), resp.headers
        except urllib.error.HTTPError as e:
            b = e.read()
            e.close()
            return e.code, json.loads(b), e.headers

    def test_list_only_real_lectures(self):
        code, body, _ = self.req("/api/lectures")
        self.assertEqual(code, 200)
        names = [x["name"] for x in body]
        self.assertIn("lec1", names)
        self.assertNotIn("junk", names)

    def test_lecture_has_title_text_mathml_image(self):
        code, body, _ = self.req("/api/lectures/lec1")
        s = body["slides"][0]
        self.assertEqual((code, s["page"], s["title"], s["text"]), (200, 23, "Distance", "56 32"))
        self.assertEqual(s["image"], "/files/lec1/images/page-023.png")
        self.assertIn("<math", s["description"]["math"][0]["mathml"] or "<math")  # None if pandoc absent

    def test_unknown_and_bad_names(self):
        for name in ("nope", "..", "lec1%2F..%2F..", "junk"):
            self.assertEqual(self.req(f"/api/lectures/{name}")[0], 404, name)

    def test_ask_with_history(self):
        hist = [{"question": "What grid?", "answer": "The test image."}]
        code, body, _ = self.req("/api/lectures/lec1/ask", {"page": 23, "question": "Top left?", "history": hist})
        self.assertEqual((code, body["answer"]), (200, "It is 56."))
        self.assertIn("Student: What grid?\nYou: The test image.", self.seen[-1])

    def test_ask_errors_in_plain_words(self):
        code, body, _ = self.req("/api/lectures/lec1/ask", {"page": 23, "question": ""})
        self.assertEqual((code, body["error"]), (400, "Please type a question first."))

    def test_braille_build_and_download(self):
        if not shutil.which("lou_translate"):
            self.skipTest("liblouis not installed")
        code, body, _ = self.req("/api/lectures/lec1/braille", {"width": 32})
        self.assertEqual(code, 200)
        self.assertTrue(body["preview"])
        self.assertEqual(body["check"][0]["numbers_lost"], "0")
        code, data, headers = self.req(body["brf"])
        self.assertEqual(code, 200)
        self.assertIn("attachment", headers["Content-Disposition"])

    def test_braille_bad_width(self):
        self.assertEqual(self.req("/api/lectures/lec1/braille", {"width": 7})[0], 400)

    def test_files_cannot_escape(self):
        self.assertEqual(self.req("/files/lec1/descriptions/page-023.json")[0], 404)  # not an allowed type
        self.assertEqual(self.req("/files/lec1/..%2F..%2Fetc%2Fpasswd")[0], 404)

    def test_upload_rejects_non_pdf(self):
        code, body, _ = self.req("/api/upload?filename=x.pdf", raw=b"hello")
        self.assertEqual((code, body["error"]), (400, "That file is not a PDF."))

    def test_upload_pdf(self):
        code, body, _ = self.req("/api/upload?filename=My%20Lecture%203.pdf", raw=b"%PDF-1.4 fake")
        self.assertEqual((code, body["name"]), (200, "My_Lecture_3"))

    def test_slide_starts_without_check_or_narration(self):
        s = server.lecture(make_root(), "lec1", mathml=lambda _: None)["slides"][0]
        self.assertEqual((s["check"], s["narration"], s["needs_review"]), (None, None, False))
        self.assertEqual(s["review"]["status"], "pending")

    def test_check_then_narrate_then_review_flow(self):
        code, s, _ = self.req("/api/lectures/lec1/check", {"page": 23})
        self.assertEqual((code, s["check"]["n_claims"], s["check"]["needs_human_check"]), (200, 1, False))
        self.assertEqual(s["check"]["claims"][0]["verdict"], "supported")
        code, s, _ = self.req("/api/lectures/lec1/narrate", {"page": 23})
        self.assertEqual(code, 200)
        self.assertEqual(len(s["narration"]["lines"]), 3)
        url = s["narration"]["lines"][0]["audio"]
        code, data, headers = self.req(url)
        self.assertEqual((code, headers["Content-Type"], data[:4]), (200, "audio/wav", b"RIFF"))
        # the library list counts checked and narrated slides
        item = next(x for x in self.req("/api/lectures")[1] if x["name"] == "lec1")
        self.assertEqual((item["checked"], item["narrated"], item["needs_review"]), (1, 1, 0))

    def test_audio_range_request(self):
        s = self.req("/api/lectures/lec1/narrate", {"page": 23})[1]
        url = self.url + s["narration"]["lines"][0]["audio"]
        r = urllib.request.Request(url, headers={"Range": "bytes=0-9"})
        with urllib.request.urlopen(r) as resp:
            self.assertEqual((resp.status, len(resp.read())), (206, 10))
            self.assertTrue(resp.headers["Content-Range"].startswith("bytes 0-9/"))

    def test_review_edit_and_approve_clears_the_flag(self):
        # a slide that the check cannot fix is flagged, then a person edits and approves it
        root = make_root()
        d = root / "lec1" / "descriptions" / "page-023.json"
        bad = {**DESC, "parts": ["an invented arrow"]}
        d.write_text(json.dumps(bad))
        h = server.make_handler(root, None, "gemini", llm=FakeLlm(fixable=False))
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{srv.server_address[1]}"

        def post(path, body):
            r = urllib.request.Request(url + path, data=json.dumps(body).encode(), method="POST")
            with urllib.request.urlopen(r) as resp:
                return json.loads(resp.read())
        try:
            s = post("/api/lectures/lec1/check", {"page": 23})
            self.assertTrue(s["needs_review"])
            self.assertTrue(s["check"]["needs_human_check"])
            with urllib.request.urlopen(url + "/api/review") as resp:
                rows = json.loads(resp.read())
            self.assertEqual([(r["page"], r["needs_review"]) for r in rows], [(23, True)])
            s = post("/api/lectures/lec1/review", {"page": 23, "status": "approved",
                                                   "description": {"overview": "Fixed.", "parts": ["cell 56"], "relationships": ""}})
            self.assertEqual((s["needs_review"], s["review"]["status"], s["review"]["edited"]), (False, "approved", True))
            self.assertEqual(s["description"]["overview"], "Fixed.")
        finally:
            srv.shutdown()
            srv.server_close()

    def test_review_errors(self):
        self.assertEqual(self.req("/api/lectures/lec1/review", {"page": 23, "description": {"overview": ""}})[0], 400)
        self.assertEqual(self.req("/api/lectures/lec1/review", {"page": 99, "status": "approved"})[0], 404)
        self.assertEqual(self.req("/api/lectures/lec1/check", {})[0], 400)

    def test_config_says_full(self):
        self.assertEqual(self.req("/api/config")[1], {"mode": "full"})

    def test_upload_paper_and_bad_kind(self):
        code, body, _ = self.req("/api/upload?filename=p.pdf&kind=paper", raw=b"%PDF-1.4 fake")
        self.assertEqual(code, 200)
        self.assertEqual(self.req("/api/upload?filename=p.pdf&kind=zip", raw=b"%PDF-1.4 fake")[0], 400)

    def test_upload_youtube_url(self):
        code, body, _ = self.req("/api/upload-url", {"url": "https://youtu.be/LPZh9BOjkQs"})
        self.assertEqual((code, body["name"]), (200, "youtube-abc"))

    def test_upload_url_rejects_non_youtube_with_real_runner(self):
        h = server.make_handler(self.root, None, "gemini")
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            r = urllib.request.Request(f"http://127.0.0.1:{srv.server_address[1]}/api/upload-url",
                                       data=json.dumps({"url": "https://example.com/x"}).encode(), method="POST")
            with self.assertRaises(urllib.error.HTTPError) as cm:
                urllib.request.urlopen(r)
            body = json.loads(cm.exception.read())
            cm.exception.close()
            self.assertEqual((cm.exception.code, body["error"]), (400, "Please paste a YouTube address (youtube.com or youtu.be)."))
        finally:
            srv.shutdown()
            srv.server_close()

    def test_unknown_api(self):
        self.assertEqual(self.req("/api/other")[0], 404)


if __name__ == "__main__":
    unittest.main()
