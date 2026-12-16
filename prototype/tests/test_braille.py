"""Tests for braille.py (P2, R3).

Run from prototype/:  python3 -m unittest discover -s tests -v
Tests marked "liblouis" are skipped if lou_translate is not installed.
"""
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import braille  # noqa: E402

HAS_LOU = shutil.which("lou_translate") is not None
DESC = {"has_visual": True, "overview": "The cat sat.", "parts": ["input x of 3072 numbers"],
        "relationships": "W is 10 by 3072.",
        "math": [{"latex": r"f(x, W) = \sum_i W x_i + b", "spoken_context": "The classifier."}],
        "tables": [{"caption": "Grid", "rows": [["56", "32"], ["10", "20"]]}]}


class Pure(unittest.TestCase):
    def test_unicode_mapping(self):
        self.assertEqual(braille.to_unicode("A"), "⠁")      # dot 1
        self.assertEqual(braille.to_unicode(" "), "⠀")      # blank cell
        self.assertEqual(braille.to_unicode("#"), "⠼")      # number sign, dots 3456
        self.assertEqual(braille.to_unicode("="), "⠿")      # all six dots
        self.assertEqual(braille.to_unicode("\n"), "\n")          # layout kept

    def test_ascii_table_has_64_cells(self):
        self.assertEqual(len(braille.ASCII_BRAILLE), 64)
        self.assertEqual(len(set(braille.ASCII_BRAILLE)), 64)

    def test_wrap_respects_width(self):
        lines = braille.wrap("AAA BBBB CC DDDDDDDD E", 8)
        self.assertTrue(all(len(l) <= 8 for l in lines))
        self.assertEqual(" ".join(lines), "AAA BBBB CC DDDDDDDD E")

    def test_wrap_splits_very_long_word(self):
        lines = braille.wrap("X" * 70, 32)
        self.assertEqual([len(l) for l in lines], [32, 32, 6])

    def test_paginate(self):
        brf = braille.paginate([str(i) for i in range(5)], 2)
        self.assertEqual(brf.count(braille.FORM_FEED), 2)  # 3 pages
        self.assertIn("\r\n", brf)

    def test_paragraph_order_matches_html(self):
        kinds = [k for k, _ in braille.slide_paragraphs(7, DESC)]
        texts = [s for _, s in braille.slide_paragraphs(7, DESC)]
        self.assertEqual(texts[0], "Slide 7.")
        self.assertEqual(texts[1], "The cat sat.")
        self.assertIn("math", kinds)
        self.assertTrue(texts[-1].startswith("Row 2:"))


@unittest.skipUnless(HAS_LOU, "liblouis not installed")
class Liblouis(unittest.TestCase):
    def test_ueb_grade2_known_output(self):
        # "the" is a wordsign (!), capital sign is ",", period is "4" in UEB ASCII braille.
        self.assertEqual(braille.lou("The cat sat.", braille.TEXT_TABLE), ",! CAT SAT4")

    def test_numbers_use_number_sign(self):
        self.assertEqual(braille.lou("3072", braille.TEXT_TABLE), "#CJGB")

    def test_backslash_regression(self):
        # Bug found Dec 16: lou_translate ate "\s" in "\sum" as an escape.
        brf = braille.lou(r"\sum", braille.MATH_TABLE)
        back = braille.lou(brf, braille.MATH_TABLE, backward=True)
        self.assertEqual(back, r"\sum")

    def test_round_trip_keeps_numbers_and_words(self):
        c = braille.check_slide(1, braille.slide_paragraphs(1, DESC))
        self.assertEqual(c["numbers_lost"], 0, c)
        self.assertEqual(c["words_lost"], 0, c)

    def test_build_end_to_end(self):
        from PIL import Image
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "descriptions").mkdir()
        (d / "images").mkdir()
        (d / "descriptions" / "page-007.json").write_text(json.dumps(DESC))
        Image.new("RGB", (200, 100), "white").save(d / "images" / "page-007.png")
        (d / "demo-accessible.html").write_text("<html></html>")
        bdir, name, checks = braille.build(d, width=32, per_page=25)
        brf = (bdir / "demo.brf").open(encoding="ascii", newline="").read()  # keep \r\n
        self.assertEqual(name, "demo")
        for line in brf.replace("\f", "").split("\r\n"):
            self.assertLessEqual(len(line), 32)
            self.assertTrue(all(ch in braille.ASCII_BRAILLE or ch.lower() in braille.ASCII_BRAILLE.lower()
                                for ch in line), line)
        self.assertTrue((bdir / "demo-preview.txt").read_text().startswith("⠠"))  # capital sign
        self.assertTrue((bdir / "graphics" / "page-007.png").exists())
        self.assertTrue((bdir / "check.csv").exists())

    def test_no_descriptions_is_a_clear_error(self):
        with self.assertRaisesRegex(braille.BrailleError, "run run.py first"):
            braille.build(tempfile.mkdtemp())


if __name__ == "__main__":
    unittest.main()
