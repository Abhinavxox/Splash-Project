"""describe.py prompt and schema: week 11 accuracy rules are present and the schema (used by every consumer) is unchanged."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import describe  # noqa: E402


class PromptRules(unittest.TestCase):
    def test_schema_keys_unchanged(self):
        self.assertEqual(list(describe.SCHEMA["properties"]), ["has_visual", "overview", "parts", "relationships", "math", "tables"])

    def test_week10_rules_kept(self):
        for phrase in ("Never rely on visual comparison", "Read every label, number and axis exactly", "set has_visual to false"):
            self.assertIn(phrase, describe.PROMPT)

    def test_week11_accuracy_rules(self):
        p = describe.PROMPT
        for phrase in ("Interpretation:", "colour or pattern", "write \"about\"", "a chart is not a table",
                       "count them one by one", "Use \"steadily\"", "which symbol it attaches to", "Never write a title that is not printed"):
            self.assertIn(phrase, p)

    def test_paper_and_video_extras_still_append(self):
        self.assertIn("research paper", describe.EXTRA["paper"])
        self.assertEqual(describe.EXTRA["slide"], "")


if __name__ == "__main__":
    unittest.main()
