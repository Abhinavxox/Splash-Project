"""Tests for inputs.py: paper page choice (incl. the equations-in-text fix) and the YouTube path."""
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import describe  # noqa: E402
import inputs  # noqa: E402
from PIL import Image  # noqa: E402

VTT = """WEBVTT

00:00:01.000 --> 00:00:03.000
<c>Hello</c> everyone

00:00:03.000 --> 00:00:05.000
Hello everyone

00:00:30.000 --> 00:00:33.500
Now the diagram.
"""


class Paper(unittest.TestCase):
    def test_equation_signals(self):
        t = "We define the block as\n    y = F(x, {Wi}) + x.    (1)\nwhere F is the residual. See Eqn. (2)."
        self.assertEqual(inputs.text_signals(t)["equations"], 2)
        self.assertEqual(inputs.text_signals("Figure 3. Training curves.\nTable 1. Errors.")["captions"], 2)
        self.assertEqual(inputs.text_signals("plain prose only, nothing else here.")["equations"], 0)
        self.assertGreaterEqual(inputs.text_signals("E = ∑ x ≤ y")["equations"], 1)  # symbol-dense line, no number

    def test_page_with_only_body_text_equations_is_selected(self):  # the week 9 miss (ResNet page 3)
        texts = {1: "Abstract. We present.", 2: "Intro text only.", 3: "Residual learning.\n H(x) = F(x) + x.   (1)\n"}
        pages, scores = inputs.select_paper_pages("x.pdf", 3, text_of=texts.get, ink_of=lambda p: 0.1)
        self.assertEqual(pages, [3])
        self.assertTrue(scores[3]["qualifies"])
        self.assertFalse(scores[1]["qualifies"])

    def test_figure_pages_and_cap(self):
        texts = {p: f"Figure {p}. A plot." for p in range(1, 6)}
        pages, _ = inputs.select_paper_pages("x.pdf", 5, max_pages=2, text_of=texts.get, ink_of=lambda p: p)
        self.assertEqual(pages, [4, 5])  # highest scores, returned in page order

    def test_paper_prompt_says_equations_in_text_are_math(self):
        self.assertIn("Equations count as math even when they sit inside running text", describe.EXTRA["paper"])
        self.assertEqual(describe.EXTRA["slide"], "")


class Video(unittest.TestCase):
    def test_url_check(self):
        self.assertEqual(inputs.check_youtube_url("https://youtu.be/LPZh9BOjkQs?t=5")[1], "LPZh9BOjkQs")
        self.assertEqual(inputs.check_youtube_url("https://www.youtube.com/watch?v=LPZh9BOjkQs&list=x")[0],
                         "https://www.youtube.com/watch?v=LPZh9BOjkQs")
        for bad in ("", "ftp://youtu.be/abcdefg", "https://evil.example/watch?v=LPZh9BOjkQs",
                    "https://www.youtube.com/watch", "https://youtube.com.evil.example/watch?v=LPZh9BOjkQs", "file:///etc/passwd"):
            with self.assertRaises(inputs.InputError, msg=bad):
                inputs.check_youtube_url(bad)

    def test_captions(self):
        cues = inputs.parse_vtt(VTT)
        self.assertEqual([c[2] for c in cues], ["Hello everyone", "Now the diagram."])  # tags stripped, repeat dropped
        self.assertEqual(inputs.captions_near(cues, 2.0), "Hello everyone")
        self.assertEqual(inputs.captions_near(cues, 31.0), "Now the diagram.")

    def test_pick_frames_merges_bursts_and_caps(self):
        self.assertEqual(inputs.pick_frames([1, 2, 3, 20, 21, 50]), [1, 20, 50])
        self.assertEqual(len(inputs.pick_frames(list(range(0, 1000, 10)), max_frames=6)), 6)
        self.assertEqual(inputs.pick_frames([]), [0.0])

    def test_video_to_lecture_builds_a_lecture_folder(self):
        out = pathlib.Path(tempfile.mkdtemp()) / "yt"
        seen = []

        def fetch(url, tmp):
            v = pathlib.Path(tmp) / "video.mp4"
            v.write_bytes(b"x")
            vt = pathlib.Path(tmp) / "video.en.vtt"
            vt.write_text(VTT)
            return v, vt, "A talk"

        def grab(video, t, dest):
            Image.new("RGB", (8, 8), "white").save(dest)

        def fake_gemini(client, image, text, kind="slide"):
            seen.append((kind, text))
            return json.dumps({"has_visual": True, "overview": "A diagram.", "parts": [], "relationships": "", "math": [], "tables": []}), {"input_tokens": 1, "output_tokens": 1}

        with mock.patch.object(describe, "_gemini", fake_gemini), mock.patch.object(describe, "BACKEND", "gemini"):
            times = inputs.video_to_lecture("https://youtu.be/LPZh9BOjkQs", out, None, fetch=fetch, scenes=lambda v: [2.0, 31.0], grab=grab, log=lambda m: None)
        self.assertEqual(times, [2.0, 31.0])
        self.assertEqual([k for k, _ in seen], ["video", "video"])
        self.assertEqual(seen[1][1], "Now the diagram.")
        slides = json.loads((out / "slides.json").read_text())
        self.assertEqual([s["title"] for s in slides], ["At 0:02", "At 0:31"])
        self.assertTrue((out / "descriptions" / "page-002.json").exists())
        src = json.loads((out / "source.json").read_text())
        self.assertEqual((src["kind"], src["title"], src["captions"]), ("youtube", "A talk", True))


if __name__ == "__main__":
    unittest.main()
