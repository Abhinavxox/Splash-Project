"""Structured pipeline: merge by position, fixes by id, coverage, narration and braille marking. No network."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import braille  # noqa: E402
import structured as S  # noqa: E402

PAGE = {"page_size": [1000, 1000], "para_blocks": [
    {"type": "title", "index": 0, "bbox": [100, 50, 900, 100], "lines": [{"spans": [{"content": "Ticket prices"}]}]},
    {"type": "chart", "index": 1, "bbox": [100, 150, 900, 800], "blocks": [
        {"type": "chart_body", "bbox": [100, 150, 900, 800]},
        {"type": "chart_footnote", "bbox": [100, 810, 900, 830], "lines": [{"spans": [{"content": "Source: survey"}]}]}]},
    {"type": "interline_equation", "index": 2, "bbox": [300, 850, 700, 900], "lines": [{"spans": [{"content": "a^2+b^2=c^2"}]}]},
    {"type": "page_number", "index": 3, "bbox": [950, 950, 990, 990], "lines": [{"spans": [{"content": "7"}]}]},
]}
VISUALS = [{"box_2d": [150, 100, 800, 900], "kind": "chart", "overview": "A bar chart of prices.", "details": ["NFL: 92.98"],
            "relationships": "NFL is highest.", "latex": "", "spoken": ""},
           {"box_2d": [850, 300, 900, 700], "kind": "equation_image", "overview": "Pythagoras.", "details": [],
            "relationships": "", "latex": "a^2+b^2=c^2", "spoken": "a squared plus b squared equals c squared"}]


def fake_llm(replies):
    calls = []

    def llm(system, text, schema=None, image=None):
        calls.append(text)
        r = replies[0] if len(calls) <= 2 else replies[1]  # first pass is two calls (coverage, accuracy)
        return r, {"input_tokens": 1, "output_tokens": 1}
    llm.calls = calls
    return llm


class TestStructured(unittest.TestCase):
    def test_mineru_items_keep_print_and_drop_page_numbers(self):
        items = S.mineru_items(7, PAGE)
        self.assertEqual([i["kind"] for i in items], ["title", "figure", "caption", "equation"])
        self.assertEqual(items[0]["text"], "Ticket prices")
        self.assertTrue(all(i["source"] == "slide" for i in items))
        self.assertNotIn("7", [i["text"] for i in items])

    def test_merge_puts_explanations_after_their_figure(self):
        merged = S.merge(7, S.mineru_items(7, PAGE), VISUALS)
        kinds = [(i["source"], i["kind"]) for i in merged]
        # figure anchor is dropped; its explanation follows the title, then the caption, equation and its words
        self.assertEqual(merged[0]["text"], "Ticket prices")
        self.assertEqual([i["text"] for i in merged if i["source"] == "lectern"][:3],
                         ["A bar chart of prices.", "NFL: 92.98", "NFL is highest."])
        eq = next(k for k, i in enumerate(merged) if i["kind"] == "equation")
        self.assertEqual(merged[eq + 1]["text"], "A squared plus b squared equals c squared.")
        self.assertNotIn(("slide", "figure"), kinds)

    def test_checker_fixes_by_id_and_adds_missing(self):
        merged = S.merge(7, S.mineru_items(7, PAGE), VISUALS)
        target = next(i for i in merged if i["text"] == "NFL: 92.98")
        llm = fake_llm([
            {"facts": [{"fact": "MLB: 31", "covered_by": "none", "after_id": target["id"], "source": "lectern", "add": "MLB: 31"}],
             "verdicts": [{"id": target["id"], "verdict": "wrong", "reason": "value", "fix": "NFL: 92.98 dollars"}]},
            {"facts": [], "verdicts": []}])
        final, rep = S.check_page(llm, b"", 7, merged)
        texts = [i["text"] for i in final]
        self.assertIn("NFL: 92.98 dollars", texts)
        self.assertEqual(texts[texts.index("NFL: 92.98 dollars") + 1], "MLB: 31")
        self.assertEqual(rep["still_wrong"], [])
        self.assertEqual(len(llm.calls), 3)  # coverage + accuracy, then a second pass on the two changed items

    def test_coverage_flags_a_lost_printed_line(self):
        printed = S.mineru_items(7, PAGE)
        final = [i for i in printed if i["kind"] != "caption"]
        self.assertEqual(len(S.coverage(printed, final)["printed_lost"]), 1)
        self.assertEqual(S.coverage(printed, printed)["printed_lost"], [])

    def test_narration_and_braille_mark_lecterns_words(self):
        merged = S.merge(7, S.mineru_items(7, PAGE), VISUALS)
        lines = S.narration_lines(merged)
        self.assertEqual(lines[0], "Ticket prices")
        self.assertTrue(lines[1].startswith("Enhanced by Lectern. "))
        self.assertFalse(any("Enhanced by Lectern" in x for x in lines[2:4]))
        desc = S.description_for_app(merged, True)
        paras = [t for _, t in braille.slide_paragraphs(7, desc)]
        self.assertIn("Enhanced by Lectern:", paras)


    def test_labels_inside_a_chart_are_not_read_on_their_own(self):
        page = {"page_size": [1000, 1000], "para_blocks": PAGE["para_blocks"][:1] + [
            {"type": "text", "index": 1, "bbox": [150, 300, 200, 320], "lines": [{"spans": [{"content": "80%"}]}]}]}
        merged = S.merge(7, S.mineru_items(7, page), VISUALS[:1])
        self.assertEqual([i["kind"] for i in merged if i["text"] == "80%"], ["figure_label"])
        self.assertNotIn("80%", S.narration_lines(merged))
        self.assertNotIn("80%", [t for _, t in braille.slide_paragraphs(7, S.description_for_app(merged, True))])


if __name__ == "__main__":
    unittest.main()
