"""Tests for check.py (accuracy check) and review.py, with a fake model."""
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check  # noqa: E402
import review  # noqa: E402
from fakes import DESC, FakeLlm  # noqa: E402
from PIL import Image  # noqa: E402


def make_lecture(desc=DESC, text=""):
    root = pathlib.Path(tempfile.mkdtemp())
    (root / "descriptions").mkdir()
    (root / "images").mkdir()
    (root / "descriptions" / "page-001.json").write_text(json.dumps(desc))
    Image.new("RGB", (20, 10), "white").save(root / "images" / "page-001.png")
    (root / "slides.json").write_text(json.dumps([{"page": 1, "title": "T", "text": text, "image": "images/page-001.png"}]))
    return root


class CheckSlide(unittest.TestCase):
    def test_clean_description_all_supported(self):
        d = make_lecture()
        rep = check.check_slide(FakeLlm(), d / "images/page-001.png", DESC)
        self.assertEqual((rep["n_claims"], rep["n_supported"], rep["n_wrong"]), (1, 1, 0))
        self.assertFalse(rep["needs_human_check"])
        self.assertEqual(rep["rounds_used"], 0)
        self.assertFalse(rep["changed"])

    def test_wrong_claim_is_fixed_in_one_round(self):
        bad = {**DESC, "parts": ["cell 56", "an invented arrow"]}
        d = make_lecture(bad)
        rep = check.check_slide(FakeLlm(), d / "images/page-001.png", bad)
        self.assertEqual(rep["rounds_used"], 1)
        self.assertEqual(rep["rounds"][0]["n_wrong"], 1)
        self.assertTrue(rep["changed"])
        self.assertEqual(rep["description_before"], bad)
        self.assertNotIn("invented", json.dumps(rep["final_description"]))
        self.assertFalse(rep["needs_human_check"])

    def test_still_wrong_after_two_rounds_is_flagged_for_a_person(self):
        bad = {**DESC, "parts": ["an invented arrow"]}
        d = make_lecture(bad)
        rep = check.check_slide(FakeLlm(fixable=False), d / "images/page-001.png", bad)
        self.assertEqual(rep["rounds_used"], 2)
        self.assertTrue(rep["needs_human_check"])
        self.assertEqual(rep["n_wrong"], 1)
        self.assertIn("could not confirm", rep["reasons"][0])

    def test_equations_in_text_but_no_math_is_flagged(self):  # the week 9 miss
        d = make_lecture()
        rep = check.check_slide(FakeLlm(), d / "images/page-001.png", DESC, "so that H(x) = F(x) + x.   (1)\n")
        self.assertTrue(rep["needs_human_check"])
        self.assertIn("numbered equations", rep["reasons"][0])
        with_math = {**DESC, "math": [{"latex": "H=F+x", "spoken_context": "Sum."}]}
        rep = check.check_slide(FakeLlm(), d / "images/page-001.png", with_math, "H(x) = F(x) + x.   (1)")
        self.assertFalse(rep["needs_human_check"])

    def test_general_claim_goes_to_the_web_only_when_the_slide_cannot_settle_it(self):
        calls = []

        def llm(system, text, schema=None, image=None, search=False):
            u = {"input_tokens": 1, "output_tokens": 1, "search_calls": int(search), "urls": [{"title": "t", "uri": "https://x"}] if search else []}
            if system is check.EXTRACT_SYS:
                return {"claims": [{"id": "c1", "text": "CIFAR-10 has 10 classes.", "type": "general"}]}, u
            if system is check.CHECK_SYS:
                return {"verdicts": [{"id": "c1", "verdict": "not_checkable", "evidence": "not on the slide"}]}, u
            calls.append("web")
            return '{"verdict": "supported", "evidence": "confirmed"}', u
        d = make_lecture()
        rep = check.check_slide(llm, d / "images/page-001.png", DESC)
        self.assertEqual(calls, ["web"])
        self.assertEqual(rep["claims"][0]["source"], "web")
        self.assertEqual(rep["claims"][0]["urls"][0]["uri"], "https://x")
        self.assertEqual(rep["usage"]["search_calls"], 1)


class BatchingAndStandards(unittest.TestCase):
    """Week 11: claims are checked in batches, inferences are not penalised for missing words, and the
    standards are written into the prompts (a prompt test cannot prove model behaviour; the testbed does)."""

    def test_all_claims_of_a_slide_go_in_one_checking_call(self):
        seen = []

        def llm(system, text, schema=None, image=None, search=False):
            u = {"input_tokens": 1, "output_tokens": 1, "search_calls": 0, "urls": []}
            if system is check.EXTRACT_SYS:
                return {"claims": [{"id": f"c{i}", "text": f"fact {i}", "type": "number"} for i in range(1, 31)]}, u
            seen.append(text.count("\n") )
            ids = [l.split(" (")[0] for l in text.split("Claims:\n")[1].splitlines()]
            return {"verdicts": [{"id": i, "verdict": "supported", "evidence": "ok"} for i in ids]}, u
        d = make_lecture()
        rep = check.check_slide(llm, d / "images/page-001.png", DESC)
        self.assertEqual(rep["n_claims"], 30)
        self.assertEqual(len(seen), 2)  # 30 claims, BATCH_SIZE 25 -> two calls, not thirty
        self.assertEqual(rep["usage"]["calls"], 3)

    def test_claim_missing_from_the_reply_is_not_silently_supported(self):
        def llm(system, text, schema=None, image=None, search=False):
            u = {"input_tokens": 1, "output_tokens": 1, "search_calls": 0, "urls": []}
            if system is check.EXTRACT_SYS:
                return {"claims": [{"id": "c1", "text": "a", "type": "number"}, {"id": "c2", "text": "b", "type": "number"}]}, u
            return {"verdicts": [{"id": "c1", "verdict": "supported", "evidence": "ok"}]}, u
        d = make_lecture()
        rep = check.check_slide(llm, d / "images/page-001.png", DESC)
        self.assertEqual([c["verdict"] for c in rep["claims"]], ["supported", "not_checkable"])
        self.assertTrue(rep["needs_human_check"])  # an unconfirmed factual claim still reaches a person

    def test_unsettled_inference_does_not_call_a_person_but_unsettled_number_does(self):
        def make(kind):
            def llm(system, text, schema=None, image=None, search=False):
                u = {"input_tokens": 1, "output_tokens": 1, "search_calls": 0, "urls": []}
                if system is check.EXTRACT_SYS:
                    return {"claims": [{"id": "c1", "text": "x", "type": kind}]}, u
                return {"verdicts": [{"id": "c1", "verdict": "not_checkable", "evidence": "no basis"}]}, u
            return llm
        d = make_lecture()
        self.assertFalse(check.check_slide(make("inference"), d / "images/page-001.png", DESC)["needs_human_check"])
        self.assertTrue(check.check_slide(make("number"), d / "images/page-001.png", DESC)["needs_human_check"])

    def test_prompt_standards_are_present(self):
        for phrase in ("ignore container words", "NOT a reason for wrong", "within about 5 percent", "steadily"):
            self.assertIn(phrase, check.CHECK_SYS)
        self.assertIn("inference", check.EXTRACT_SYS)
        self.assertIn("one claim per row or per series", check.EXTRACT_SYS)

    def test_real_model_uses_low_thinking_level(self):
        captured = {}

        class FakeModels:
            def generate_content(self, model, contents, config):
                captured["level"] = config.thinking_config.thinking_level

                class R:
                    text = "{}"
                    usage_metadata = None
                return R()

        class FakeClient:
            models = FakeModels()
        check.gemini_llm(FakeClient())("sys", "text", schema={"type": "object"})
        self.assertEqual(str(captured["level"]).split(".")[-1].lower(), "low")


class RunChecks(unittest.TestCase):
    def test_writes_report_and_is_cached(self):
        bad = {**DESC, "parts": ["an invented arrow"]}
        d = make_lecture(bad)
        llm = FakeLlm()
        out = check.run_checks(llm, d)
        self.assertEqual(list(out), [1])
        self.assertTrue((d / "checks" / "page-001.json").exists())
        self.assertNotIn("invented", (d / "descriptions" / "page-001.json").read_text())  # fixed description written back
        n = len(llm.calls)
        self.assertEqual(check.run_checks(llm, d), {})  # second run: nothing to do, no model calls
        self.assertEqual(len(llm.calls), n)
        self.assertEqual(check.summary(check.load_report(d, 1))["n_claims"], 1)


class Review(unittest.TestCase):
    def test_edit_keeps_original_and_approves(self):
        d = make_lecture()
        rec = review.save(d, 1, status="approved", description={"overview": "Better overview.", "parts": ["a", " ", "b"], "relationships": "r"})
        self.assertEqual((rec["status"], rec["edited"]), ("approved", True))
        new = json.loads((d / "descriptions/page-001.json").read_text())
        self.assertEqual((new["overview"], new["parts"]), ("Better overview.", ["a", "b"]))
        self.assertEqual(json.loads((d / "review/page-001.original.json").read_text())["overview"], DESC["overview"])
        review.save(d, 1, description={"overview": "Third."})  # original is never overwritten
        self.assertEqual(json.loads((d / "review/page-001.original.json").read_text())["overview"], DESC["overview"])

    def test_rejects_bad_input(self):
        d = make_lecture()
        for kw in ({"description": {"overview": "  "}}, {"description": {"overview": "x", "parts": "no"}}, {"status": "maybe"}):
            with self.assertRaises(review.ReviewError):
                review.save(d, 1, **kw)
        with self.assertRaises(review.ReviewError):
            review.save(d, 9, status="approved")

    def test_status_only_does_not_touch_description(self):
        d = make_lecture()
        before = (d / "descriptions/page-001.json").read_text()
        rec = review.save(d, 1, status="approved")
        self.assertFalse(rec["edited"])
        self.assertEqual((d / "descriptions/page-001.json").read_text(), before)


if __name__ == "__main__":
    unittest.main()
