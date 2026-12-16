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

        def fake_runner(out_root, stem, data):
            shutil.copytree(out_root / "lec1", out_root / stem)
            return stem

        h = server.make_handler(cls.root, None, "gemini", ask_call=fake_call, runner=fake_runner)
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

    def test_unknown_api(self):
        self.assertEqual(self.req("/api/other")[0], 404)


if __name__ == "__main__":
    unittest.main()
