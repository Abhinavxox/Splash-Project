"""Tests for jobs.py (planning chapters, batches, background jobs) and the server's plan/job endpoints.
No network: the model, the batch runner and narration are fakes."""
import http.server
import json
import pathlib
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import jobs  # noqa: E402
import server  # noqa: E402


def fake_plan_llm(sections):
    calls = []

    def llm(system, text, schema=None, image=None, search=False):
        calls.append(text)
        return {"sections": sections}, {"input_tokens": 10, "output_tokens": 5}
    llm.calls = calls
    return llm


class Plan(unittest.TestCase):
    def test_fixed_groups_without_a_model(self):
        p = jobs.plan({i: f"page {i}" for i in range(1, 24)})
        self.assertEqual(p["source"], "fixed")
        self.assertEqual([s["pages"][0] for s in p["sections"]], [1, 11, 21])
        self.assertEqual(sum(len(s["pages"]) for s in p["sections"]), 23)

    def test_one_call_with_one_line_per_page(self):
        llm = fake_plan_llm([{"title": "Intro", "first": 1, "last": 3}, {"title": "Sorting", "first": 4, "last": 6}])
        p = jobs.plan({i: f"Title {i}\nbody" for i in range(1, 7)}, llm)
        self.assertEqual(len(llm.calls), 1)
        self.assertIn("4: Title 4", llm.calls[0])
        self.assertNotIn("body", llm.calls[0])
        self.assertEqual(p["source"], "ai")
        self.assertEqual([(s["title"], s["pages"]) for s in p["sections"]], [("Intro", [1, 2, 3]), ("Sorting", [4, 5, 6])])

    def test_bad_answer_is_made_safe(self):
        # overlapping, out of order, a page skipped, a page that does not exist
        raw = [{"title": "B", "first": 4, "last": 99}, {"title": "A", "first": 1, "last": 5}]
        s = jobs.clean_sections(raw, [1, 2, 3, 4, 5, 6])
        self.assertEqual([x["pages"] for x in s], [[1, 2, 3], [4, 5, 6]])
        s = jobs.clean_sections([{"title": "Late", "first": 3, "last": 4}], [1, 2, 3, 4])
        self.assertEqual(sorted(p for x in s for p in x["pages"]), [1, 2, 3, 4])

    def test_model_failure_falls_back(self):
        def broken(*a, **k):
            raise RuntimeError("quota")
        p = jobs.plan({1: "a", 2: "b"}, broken)
        self.assertEqual(p["source"], "fixed")

    def test_batches(self):
        self.assertEqual(jobs.make_batches(list(range(1, 20)), 8), [list(range(1, 9)), list(range(9, 17)), [17, 18, 19]])


class RunJob(unittest.TestCase):
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp())

    def test_batches_one_at_a_time_and_a_failure_is_kept_apart(self):
        seen = []

        def run_batch(pages):
            seen.append(pages)
            if 9 in pages:
                raise RuntimeError("model call failed")
        job = jobs.Job(self.d, self.d / "x.pdf", list(range(1, 20)), run_batch=run_batch)
        job.start(background=False)
        st = jobs.load_job(self.d)
        self.assertEqual(seen, [list(range(1, 9)), list(range(9, 17)), [17, 18, 19]])
        self.assertEqual([b["status"] for b in st["batches"]], ["done", "failed", "done"])
        self.assertEqual(st["status"], "partly")
        pub = jobs.public(st, False)
        self.assertEqual((pub["done"], pub["total"]), (11, 19))

        # retry: only the failed batch runs again
        seen.clear()
        jobs.Job(self.d, self.d / "x.pdf", list(range(1, 20)), run_batch=lambda p: seen.append(p)).start(background=False)
        self.assertEqual(seen, [list(range(9, 17))])
        self.assertEqual(jobs.load_job(self.d)["status"], "done")

    def test_narration_after_the_batches(self):
        narrated = []
        job = jobs.Job(self.d, self.d / "x.pdf", [1, 2, 3], narrate=True, run_batch=lambda p: None,
                       narrate_page=narrated.append)
        job.start(background=False)
        st = jobs.load_job(self.d)
        self.assertEqual(narrated, [1, 2, 3])
        pub = jobs.public(st, False)
        self.assertEqual((pub["narrated"], pub["progress"], pub["status"]), (3, 1.0, "done"))


def tiny_pdf(n):
    from PIL import Image
    f = pathlib.Path(tempfile.mkdtemp()) / "t.pdf"
    pages = [Image.new("RGB", (200, 100), "white") for _ in range(n)]
    pages[0].save(f, save_all=True, append_images=pages[1:])
    return f.read_bytes()


class Endpoints(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = pathlib.Path(tempfile.mkdtemp())
        cls.batches = []

        def batch(pages):
            cls.batches.append(pages)
            time.sleep(0.05)
        h = server.make_handler(cls.root, None, "gemini", llm=fake_plan_llm(
            [{"title": "Part one", "first": 1, "last": 5}, {"title": "Part two", "first": 6, "last": 12}]),
            batch_runner=batch)
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
        cls.url = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def req(self, path, body=None, ctype="application/json"):
        data = body if isinstance(body, bytes) or body is None else json.dumps(body).encode()
        r = urllib.request.Request(self.url + path, data=data, headers={"Content-Type": ctype},
                                   method="POST" if data is not None else "GET")
        try:
            with urllib.request.urlopen(r) as resp:
                return resp.status, json.loads(resp.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_plan_pick_one_chapter_and_watch_it(self):
        code, plan = self.req("/api/plan?filename=book.pdf&kind=pdf", tiny_pdf(12), "application/pdf")
        self.assertEqual(code, 200)
        self.assertEqual(plan["name"], "book")
        self.assertEqual([s["title"] for s in plan["sections"]], ["Part one", "Part two"])
        self.assertEqual(self.req("/api/jobs/book", {"pages": [99]})[0], 400)
        code, st = self.req("/api/jobs/book", {"pages": plan["sections"][1]["pages"]})
        self.assertEqual(code, 202)
        for _ in range(100):
            code, st = self.req("/api/jobs/book")
            if st["status"] != "running":
                break
            time.sleep(0.05)
        self.assertEqual(st["status"], "done")
        self.assertEqual((st["done"], st["total"]), (7, 7))
        self.assertEqual(self.batches, [[6, 7, 8, 9, 10, 11, 12]])

    def test_not_a_pdf(self):
        self.assertEqual(self.req("/api/plan?filename=x.pdf", b"hello", "application/pdf")[0], 400)

    def test_unknown_job(self):
        self.assertEqual(self.req("/api/jobs/nothing")[0], 404)


if __name__ == "__main__":
    unittest.main()
