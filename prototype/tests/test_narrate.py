"""Tests for narrate.py: the claim check on narration lines, dropped lines, cached speech."""
import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check  # noqa: E402
import narrate  # noqa: E402
from fakes import DESC, FakeLlm, fake_tts  # noqa: E402
from test_check import make_lecture  # noqa: E402

DTEXT = check.description_text(DESC)


class WordCheck(unittest.TestCase):
    def test_position_word_not_in_description_is_caught(self):  # the week 9 bug
        self.assertIn("left", narrate.word_check("On the left is a grid of 4 numbers.", DTEXT))

    def test_position_word_in_description_is_fine(self):
        d = {**DESC, "parts": ["the top left cell is 56"]}
        self.assertIsNone(narrate.word_check("The top left cell is 56.", check.description_text(d)))

    def test_number_not_in_description_is_caught(self):
        self.assertIn("99", narrate.word_check("The value is 99.", DTEXT))
        self.assertIsNone(narrate.word_check("The first cell is 56.", DTEXT))

    def test_prompt_forbids_positions_and_comparisons(self):
        self.assertIn("ONLY if the description states that position", narrate.SCRIPT_SYS)
        self.assertIn("No comparisons or analogies", narrate.SCRIPT_SYS)
        self.assertNotIn("Begin it with", narrate.SCRIPT_SYS)


class CheckedScript(unittest.TestCase):
    def test_clean_script_passes_without_fix_calls(self):
        lines, info, _ = narrate.checked_script(FakeLlm(), DESC)
        self.assertEqual((len(lines), info["n_supported"], info["rounds_used"], info["needs_human_check"]), (3, 3, 0, False))

    def test_added_position_is_rewritten(self):
        llm = FakeLlm(script=["On the left sits a grid.", "The first cell is 56."])
        lines, info, _ = narrate.checked_script(llm, DESC)
        self.assertEqual(info["first_pass_wrong"], 1)
        self.assertEqual(info["rounds_used"], 1)
        self.assertNotIn("left", " ".join(lines))
        self.assertFalse(info["needs_human_check"])

    def test_unfixable_line_is_dropped_and_flagged(self):
        llm = FakeLlm(fixable=False, script=["This is an invented fact.", "The first cell is 56."])
        lines, info, _ = narrate.checked_script(llm, DESC)
        self.assertEqual(lines, ["The first cell is 56."])
        self.assertTrue(info["needs_human_check"])
        self.assertEqual(len(info["dropped"]), 1)
        self.assertEqual(info["rounds_used"], 2)


class NarrateSlide(unittest.TestCase):
    def test_makes_audio_once_and_reuses_it(self):
        d = make_lecture()
        made = []

        def tts(text):
            made.append(text)
            return fake_tts(text)
        llm = FakeLlm()
        m = narrate.narrate_slide(llm, tts, d, 1)
        self.assertEqual(len(m["lines"]), 3)
        self.assertEqual(len(made), 3)
        for c in m["lines"]:
            self.assertTrue((d / "narration" / c["file"]).exists())
        n = len(llm.calls)
        again = narrate.narrate_slide(llm, tts, d, 1)  # same description: nothing is called
        self.assertEqual((again["description_sha"], len(llm.calls), len(made)), (m["description_sha"], n, 3))
        narrate.narrate_slide(llm, tts, d, 1, force=True)  # clips are cached by text: no new speech
        self.assertEqual(len(made), 3)

    def test_public_form_has_urls_and_transcript(self):
        d = make_lecture()
        m = narrate.narrate_slide(FakeLlm(), fake_tts, d, 1)
        p = narrate.public(m, "lec")
        self.assertTrue(p["lines"][0]["audio"].startswith("/files/lec/narration/"))
        self.assertEqual(p["lines"][1]["text"], "The first cell is 56.")
        self.assertIsNone(narrate.public(None, "lec"))

    def test_edited_description_changes_the_hash(self):
        self.assertNotEqual(narrate.description_sha(DESC), narrate.description_sha({**DESC, "overview": "x"}))


if __name__ == "__main__":
    unittest.main()
