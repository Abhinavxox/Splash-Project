"""Unit and integration tests for ask.py and the Ask box in build_html.py (P1, R2).

Run from prototype/:  python3 -m unittest discover -s tests -v
No network and no API key needed: the model call is replaced by a fake.
"""
import csv
import http.server
import json
import pathlib
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import ask  # noqa: E402
import build_html  # noqa: E402

DESC = {"has_visual": True, "overview": "A two-layer neural network diagram.",
        "parts": ["input x", "hidden layer h", "output s"],
        "relationships": "x connects to h through W1; h connects to s through W2.",
        "math": [], "tables": []}


def make_out_dir():
    d = pathlib.Path(tempfile.mkdtemp())
    (d / "descriptions").mkdir()
    (d / "images").mkdir()
    (d / "descriptions" / "page-022.json").write_text(json.dumps(DESC))
    (d / "images" / "page-022.png").write_bytes(b"\x89PNG fake")
    return d


def fake_call(reply, seen=None):
    def call(client, image_bytes, text):
        if seen is not None:
            seen.append((image_bytes, text))
        return json.dumps(reply), {"input_tokens": 10, "output_tokens": 5}
    return call


class Validate(unittest.TestCase):
    def setUp(self):
        self.d = make_out_dir()

    def test_empty_question(self):
        with self.assertRaisesRegex(ask.AskError, "type a question"):
            ask.validate("   ", 22, self.d)

    def test_too_long(self):
        with self.assertRaisesRegex(ask.AskError, "under 500"):
            ask.validate("x" * 501, 22, self.d)

    def test_bad_page_number(self):
        with self.assertRaisesRegex(ask.AskError, "Unknown slide"):
            ask.validate("why?", "abc", self.d)

    def test_unprocessed_slide(self):
        with self.assertRaisesRegex(ask.AskError, "not been processed"):
            ask.validate("why?", 99, self.d)

    def test_path_traversal_is_not_possible(self):
        # page must be an int, so "../" can never reach the file path
        with self.assertRaises(ask.AskError):
            ask.validate("why?", "../../etc/passwd", self.d)

    def test_ok(self):
        q, desc, img = ask.validate("  What is W1? ", "22", self.d)
        self.assertEqual(q, "What is W1?")
        self.assertEqual(desc["overview"], DESC["overview"])
        self.assertTrue(img.name.endswith("page-022.png"))


class Answer(unittest.TestCase):
    def setUp(self):
        self.d = make_out_dir()

    def test_grounding_rules_in_prompt(self):
        self.assertIn("Answer only from this slide", ask.ASK_PROMPT)
        self.assertIn("The slide does not show that.", ask.ASK_PROMPT)
        self.assertIn("colour", ask.ASK_PROMPT)

    def test_sends_image_and_description(self):
        seen = []
        r = ask.answer(None, "gemini", "What is W1?", 22, self.d,
                       call=fake_call({"answer": "The weights from x to h.", "found_on_slide": True}, seen))
        self.assertEqual(r["answer"], "The weights from x to h.")
        self.assertTrue(r["found_on_slide"])
        image_bytes, text = seen[0]
        self.assertEqual(image_bytes, b"\x89PNG fake")
        self.assertIn("A two-layer neural network diagram.", text)
        self.assertIn("What is W1?", text)

    def test_broken_json_from_model(self):
        def call(*a):
            return "not json", {}
        with self.assertRaisesRegex(ask.AskError, "broken format"):
            ask.answer(None, "gemini", "q", 22, self.d, call=call)

    def test_empty_answer(self):
        with self.assertRaisesRegex(ask.AskError, "empty"):
            ask.answer(None, "gemini", "q", 22, self.d, call=fake_call({"answer": " ", "found_on_slide": False}))

    def test_log_does_not_store_question_text(self):
        r = ask.answer(None, "gemini", "my private question", 22, self.d,
                       call=fake_call({"answer": "ok", "found_on_slide": True}))
        ask.log(self.d, 22, "my private question", r)
        text = (self.d / "ask-log.csv").read_text()
        self.assertNotIn("my private question", text)
        rows = list(csv.DictReader(text.splitlines()))
        self.assertEqual(rows[0]["question_chars"], str(len("my private question")))


class Server(unittest.TestCase):
    """Integration: real HTTP server on 127.0.0.1, fake model."""

    @classmethod
    def setUpClass(cls):
        cls.d = make_out_dir()
        (cls.d / "lecture-accessible.html").write_text("<html>ok</html>")
        handler = ask.make_handler(cls.d, None, "gemini",
                                   call=fake_call({"answer": "W1 links x to h.", "found_on_slide": True}))
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.url = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def post(self, body, path="/ask"):
        req = urllib.request.Request(self.url + path, data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.load(r)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)

    def test_answer(self):
        self.assertEqual(self.post({"page": 22, "question": "What is W1?"}),
                         (200, {"answer": "W1 links x to h.", "found_on_slide": True}))

    def test_error_is_plain_words(self):
        code, body = self.post({"page": 22, "question": ""})
        self.assertEqual(code, 400)
        self.assertEqual(body["error"], "Please type a question first.")

    def test_unknown_endpoint(self):
        self.assertEqual(self.post({}, path="/other")[0], 404)

    def test_serves_page(self):
        with urllib.request.urlopen(self.url + "/lecture-accessible.html") as r:
            self.assertEqual(r.read(), b"<html>ok</html>")

    def test_braille_preview_is_utf8(self):
        (self.d / "p.txt").write_text("\u2801", encoding="utf-8")
        with urllib.request.urlopen(self.url + "/p.txt") as r:
            self.assertIn("charset=utf-8", r.headers["Content-Type"])

    def test_listens_on_localhost_only(self):
        self.assertEqual(self.srv.server_address[0], "127.0.0.1")


class AskBoxHtml(unittest.TestCase):
    def setUp(self):
        out = pathlib.Path(tempfile.mkdtemp()) / "x-accessible.html"
        build_html.build("Test", [{"page": 22, "title": "Net", "text": "", "description": DESC,
                                   "image": "images/page-022.png"}], out)
        self.html = out.read_text()

    def test_labelled_input(self):
        self.assertIn('<label for="ask-q-22">', self.html)
        self.assertIn('id="ask-q-22"', self.html)

    def test_answer_region_is_announced(self):
        self.assertIn('id="ask-a-22" aria-live="polite"', self.html)

    def test_heading_for_navigation(self):
        self.assertIn('<h3 id="ask-h-22">Ask about slide 22</h3>', self.html)

    def test_file_mode_explains_itself(self):
        self.assertIn("needs the local server", self.html)


if __name__ == "__main__":
    unittest.main()
