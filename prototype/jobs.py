"""Batch processing for big lectures and books.

1. plan():  one cheap text-only model call reads the first line of every page and proposes the
            chapters (sections). Pages are then cut into small batches. Nothing is described yet.
2. The user picks all chapters or some, and whether to make narration.
3. Job:     runs the batches one at a time in the background (run.py --pages ...), then narration
            slide by slide if asked. Progress is saved to <lecture>/job.json after every step, so the
            page can show "12 of 98 slides" and a failed batch can be retried without starting over.
"""
import json
import os
import pathlib
import subprocess
import sys
import threading
import time

HERE = pathlib.Path(__file__).parent
BATCH_SIZE = 8          # pages per batch: small enough that one failure loses little
MAX_PLAN_PAGES = 400    # first lines sent to the planning call
# Measured on our runs (docs/Final Report.md): a 50-page lecture costs $2.76–2.85 described and
# checked, $4.88–4.97 with narration. Per page, rounded up.
COST_PER_PAGE = 0.058
NARRATION_PER_PAGE = 0.043

PLAN_SYSTEM = ("You group the pages of a lecture or book into its chapters or sections. You get one line per "
               "page: the page number and the first words on it. Use the real chapter or section titles when you "
               "can see them; otherwise group pages that share a topic. Every page must be in exactly one "
               "section, sections are in page order and do not overlap. Use 1 to 30 sections. Do not invent "
               "content: a title must come from the page text or be a short plain summary of it.")
PLAN_SCHEMA = {"type": "object", "properties": {"sections": {"type": "array", "items": {
    "type": "object", "properties": {"title": {"type": "string"}, "first": {"type": "integer"},
                                     "last": {"type": "integer"}},
    "required": ["title", "first", "last"]}}}, "required": ["sections"]}


def first_line(text, n=80):
    for line in text.splitlines():
        s = " ".join(line.split())
        if len(s) > 2:
            return s[:n]
    return ""


def fixed_sections(pages, size=10):
    """Fallback when there is no model: groups of 10 pages."""
    out = []
    for i in range(0, len(pages), size):
        chunk = pages[i:i + size]
        out.append({"title": f"Pages {chunk[0]}–{chunk[-1]}", "pages": chunk})
    return out


def clean_sections(raw, pages):
    """Make the model's answer safe: in order, no gaps, no overlaps, only real pages."""
    valid = set(pages)
    raw = sorted((s for s in raw if isinstance(s.get("first"), int) and isinstance(s.get("last"), int)),
                 key=lambda s: s["first"])
    out, seen = [], set()
    for i, s in enumerate(raw):
        last = s["last"]
        if i + 1 < len(raw):
            last = min(last, raw[i + 1]["first"] - 1)
        ps = [p for p in pages if s["first"] <= p <= last and p not in seen]
        if ps:
            seen.update(ps)
            out.append({"title": (s.get("title") or "").strip()[:90] or f"Pages {ps[0]}–{ps[-1]}", "pages": ps})
    missing = [p for p in pages if p not in seen]
    if missing:  # pages the model skipped go into the section before them, or a new first section
        if not out:
            return fixed_sections(pages)
        for p in missing:
            before = [sec for sec in out if sec["pages"][0] < p]
            (before[-1] if before else out[0])["pages"].append(p)
        for sec in out:
            sec["pages"].sort()
    return [s for s in out if s["pages"] and set(s["pages"]) <= valid]


def make_batches(pages, size=BATCH_SIZE):
    return [pages[i:i + size] for i in range(0, len(pages), size)]


def plan(texts, llm=None):
    """texts: {page: text}. Returns sections (chapters), and how the model call went."""
    pages = sorted(texts)
    usage, source = {"input_tokens": 0, "output_tokens": 0}, "fixed"
    sections = None
    if llm is not None and len(pages) > 1:
        lines = "\n".join(f"{p}: {first_line(texts[p]) or '(no text)'}" for p in pages[:MAX_PLAN_PAGES])
        try:
            ans, usage = llm(PLAN_SYSTEM, lines, schema=PLAN_SCHEMA)
            sections = clean_sections(ans.get("sections", []), pages[:MAX_PLAN_PAGES])
            if pages[MAX_PLAN_PAGES:]:
                sections += fixed_sections(pages[MAX_PLAN_PAGES:])
            source = "ai"
        except Exception as e:  # any failure: fall back to fixed groups, never block the upload
            print(f"plan: model call failed, using fixed groups ({e})", file=sys.stderr)
            sections = None
    if not sections:
        sections, source = fixed_sections(pages), "fixed"
    return {"pages": len(pages), "sections": sections, "source": source,
            "cost_per_page": COST_PER_PAGE, "narration_per_page": NARRATION_PER_PAGE,
            "batch_size": BATCH_SIZE, "plan_usage": usage}


# ---------------------------------------------------------------- jobs

def job_path(d):
    return pathlib.Path(d) / "job.json"


def load_job(d):
    f = job_path(d)
    return json.loads(f.read_text()) if f.exists() else None


class Job:
    """One lecture's background run. Batches go one at a time; narration slide by slide."""
    _running = {}
    _lock = threading.Lock()

    def __init__(self, d, pdf, pages, kind="pdf", narrate=False, run_batch=None, narrate_page=None):
        self.d = pathlib.Path(d)
        self.pdf = pathlib.Path(pdf)
        self.kind = kind
        self.run_batch = run_batch or self._run_batch
        self.narrate_page = narrate_page
        old = load_job(self.d) or {}
        done = set(old.get("done_pages", []))
        self.state = {
            "status": "running", "kind": kind, "narrate": bool(narrate),
            "pages": sorted(set(pages)),
            "batches": [{"pages": b, "status": "done" if set(b) <= done else "waiting", "error": ""}
                        for b in make_batches(sorted(set(pages)))],
            "done_pages": sorted(done & set(pages)),
            "narrated_pages": sorted(set(old.get("narrated_pages", [])) & set(pages)),
            "narration_failed": [], "current": "", "started": time.time(), "finished": None,
        }
        self.save()

    def save(self):
        job_path(self.d).write_text(json.dumps(self.state, indent=2))

    def _run_batch(self, pages):
        # Week 12: the structured pipeline (MinerU + Gemini + checker by id) is the default; LECTERN_PIPELINE=classic
        # goes back to run.py. Narration runs later, page by page, from the same items.
        if os.environ.get("LECTERN_PIPELINE", "structured") == "structured":
            cmd = [sys.executable, str(HERE / "structured.py"), str(self.pdf), "--out", str(self.d),
                   "--pages", ",".join(map(str, pages)), "--no-narrate"]
        else:
            cmd = [sys.executable, str(HERE / "run.py"), str(self.pdf), "--out", str(self.d),
                   "--pages", ",".join(map(str, pages)), "--merge"]
            if self.kind == "paper":
                cmd.append("--paper")
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
        if r.returncode != 0:
            raise RuntimeError((r.stderr.strip().splitlines() or ["unknown error"])[-1])

    def run(self):
        st = self.state
        n = len(st["batches"])
        for i, b in enumerate(st["batches"]):
            if b["status"] == "done":
                continue
            b["status"], b["error"] = "running", ""
            st["current"] = f"Batch {i + 1} of {n}: describing and checking pages {b['pages'][0]}–{b['pages'][-1]}"
            self.save()
            try:
                self.run_batch(b["pages"])
                b["status"] = "done"
                st["done_pages"] = sorted(set(st["done_pages"]) | set(b["pages"]))
            except Exception as e:
                b["status"], b["error"] = "failed", str(e)[:300]
            self.save()
        if st["narrate"] and self.narrate_page:
            todo = [p for p in st["done_pages"] if p not in st["narrated_pages"]]
            for k, p in enumerate(todo):
                st["current"] = f"Narration: slide {p} ({k + 1} of {len(todo)})"
                self.save()
                try:
                    self.narrate_page(p)
                    st["narrated_pages"] = sorted(set(st["narrated_pages"]) | {p})
                except Exception as e:
                    st["narration_failed"].append({"page": p, "error": str(e)[:200]})
                self.save()
        failed = [b for b in st["batches"] if b["status"] == "failed"]
        st["status"] = "failed" if failed and not st["done_pages"] else ("partly" if failed or st["narration_failed"] else "done")
        st["current"], st["finished"] = "", time.time()
        self.save()

    def start(self, background=True):
        key = str(self.d)
        with Job._lock:
            t = Job._running.get(key)
            if t and t.is_alive():
                raise RuntimeError("This lecture is already being processed.")
            t = threading.Thread(target=self.run, daemon=True)
            Job._running[key] = t
        if background:
            t.start()
        else:
            t.run()
        return self.state

    @staticmethod
    def is_running(d):
        t = Job._running.get(str(pathlib.Path(d)))
        return bool(t and t.is_alive())


def public(state, running):
    """What the page needs: counts, a bar value, and each batch's status."""
    if state is None:
        return None
    total = len(state["pages"])
    done = len(state["done_pages"])
    nar_total = done if state["narrate"] else 0
    steps = total + (len(state["pages"]) if state["narrate"] else 0)
    progress = (done + len(state["narrated_pages"])) / steps if steps else 1
    status = state["status"]
    if status == "running" and not running:  # server restarted mid-job
        status = "stopped"
    return {**{k: state[k] for k in ("kind", "narrate", "batches", "current", "narration_failed")},
            "status": status, "total": total, "done": done, "narrated": len(state["narrated_pages"]),
            "narrate_total": nar_total, "progress": round(progress, 3),
            "seconds": round((state["finished"] or time.time()) - state["started"])}
