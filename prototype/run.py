"""Turn any lecture PDF into one accessible HTML page.

Usage:
  python3 run.py LECTURE.pdf [--out DIR] [--pages 3-10] [--offline DESCRIPTIONS.json]

Steps (docs/impact-criteria-and-release.md, section 2):
  1. Render each page to an image and read its text layer (pdftoppm, pdftotext).
  2. Describe each slide with a vision model (describe.py), cached per page.
  3. Build one accessible HTML page (build_html.py).
  3b. With --check (default for live runs), check every description against its slide and flag
      what a person must review (check.py). --no-check skips it.
  4. Append one row per run to runs.csv: time, pages, tokens, cost (M3, M4).

--offline takes descriptions from a JSON file ({"slides": [{"page": N, ...}]})
instead of calling the API. Use it only for testing the pipeline. Runs made
with it are marked "offline" in runs.csv and do not count as release runs.
"""
import argparse
import csv
import datetime
import json
import pathlib
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import build_html
import check
import describe
import inputs

HERE = pathlib.Path(__file__).parent


def page_count(pdf):
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    return int(next(l.split()[-1] for l in info.splitlines() if l.startswith("Pages:")))


def page_text(pdf, page):
    return subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), pdf, "-"],
                          capture_output=True, text=True, check=True).stdout.strip()


def render(pdf, page, out_dir):
    prefix = out_dir / f"page-{page:03d}"
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-singlefile", "-f", str(page), "-l", str(page),
                    pdf, str(prefix)], check=True)
    return prefix.with_suffix(".png")


def parse_pages(spec, n):
    if not spec:
        return list(range(1, n + 1))
    pages = set()
    for part in spec.split(","):
        a, _, b = part.partition("-")
        pages.update(range(int(a), int(b or a) + 1))
    return sorted(p for p in pages if 1 <= p <= n)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--out", default=None, help="output folder (default: out/<pdf name>)")
    ap.add_argument("--pages", default=None, help="e.g. 1-5,9 (default: all)")
    ap.add_argument("--workers", type=int, default=8, help="slides described in parallel (default 8)")
    ap.add_argument("--paper", action="store_true",
                    help="research paper: describe only pages with figures, tables or equations (inputs.py)")
    ap.add_argument("--no-check", action="store_true", help="skip the accuracy check (check.py)")
    ap.add_argument("--merge", action="store_true",
                    help="batch mode: add these pages to the lecture already in --out instead of replacing it")
    ap.add_argument("--offline", default=None, help="descriptions JSON, skips the API (testing only)")
    args = ap.parse_args()

    pdf = pathlib.Path(args.pdf).resolve()
    name = pdf.stem
    out = pathlib.Path(args.out or HERE / "out" / name)
    (out / "images").mkdir(parents=True, exist_ok=True)

    offline = None
    client = None
    if args.offline:
        offline = {s["page"]: s for s in json.loads(pathlib.Path(args.offline).read_text())["slides"]}
    else:
        backend, model, client = describe.load_backend()
        print(f"backend {backend}, model {model}", file=sys.stderr)

    n_pages = page_count(str(pdf))
    pages = parse_pages(args.pages, n_pages)
    if args.merge and not args.pages:
        raise SystemExit("--merge needs --pages.")
    if args.paper and not args.pages:
        pages, scores = inputs.select_paper_pages(str(pdf), n_pages)
        print(f"paper: describing pages {pages} of {n_pages}", file=sys.stderr)
        if not pages:
            raise SystemExit("No page of this paper has a figure, table or equation to describe.")
    start = time.time()
    slides, errors = [], []
    tokens_in = tokens_out = 0
    def one(p):
        """Render, read and describe one page. Pages run in parallel (I/O bound)."""
        text = page_text(str(pdf), p)
        image = render(str(pdf), p, out / "images")
        title = next((l.strip() for l in text.splitlines() if l.strip()), f"Slide {p}")
        usage, err = {"input_tokens": 0, "output_tokens": 0}, None
        if offline is not None:
            d = offline.get(p)
            if d is None:
                return None
            d = {"has_visual": True, **d}
        else:
            try:
                d, usage = describe.describe(client, image, text, out / "descriptions" / f"page-{p:03d}.json",
                                           kind="paper" if args.paper else "slide")
            except describe.DescribeError as e:
                err = str(e)
                d = {"has_visual": False, "overview": f"This slide could not be described automatically ({err}).",
                     "parts": [], "relationships": "", "math": [], "tables": []}
        print(f"page {p} done" + (f" (failed: {err})" if err else ""), file=sys.stderr)
        return {"page": p, "title": title, "text": text, "description": d, "image": image}, usage, err

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        for res in ex.map(one, pages):  # map keeps page order
            if res is None:
                continue
            slide, usage, err = res
            slides.append(slide)
            tokens_in += usage["input_tokens"]
            tokens_out += usage["output_tokens"]
            if err:
                errors.append((slide["page"], err))

    # Slide manifest for the web app (server.py): title, text and image per slide.
    # With --merge, slides from earlier batches stay; these pages replace their old entries.
    rows = {s["page"]: {"page": s["page"], "title": s["title"], "text": s["text"],
                        "image": f"images/{pathlib.Path(s['image']).name}"} for s in slides}
    if args.merge and (out / "slides.json").exists():
        old = {s["page"]: s for s in json.loads((out / "slides.json").read_text())}
        rows = {**old, **rows}
    (out / "slides.json").write_text(json.dumps([rows[p] for p in sorted(rows)], indent=2))

    if offline is None and not args.no_check and describe.BACKEND == "gemini":
        reports = check.run_checks(check.gemini_llm(client), out, pages=set(pages), log=lambda m: print(m, file=sys.stderr))
        n_flag = sum(r["needs_human_check"] for r in reports.values())
        print(f"checked {len(reports)} slides, {n_flag} need a person", file=sys.stderr)
        for sl in slides:  # a fix round may have rewritten a description on disk
            f = out / "descriptions" / f"page-{sl['page']:03d}.json"
            if f.exists():
                sl["description"] = json.loads(f.read_text())
    if args.paper:
        described = [s["page"] for s in slides]
        if args.merge and (out / "source.json").exists():
            described = sorted(set(described) | set(json.loads((out / "source.json").read_text()).get("pages_described", [])))
        (out / "source.json").write_text(json.dumps({"kind": "paper", "pages_described": described,
                                                      "pages_total": n_pages}, indent=2))
    n_run = len(slides)  # pages described in this run (a batch, with --merge)
    if args.merge:  # the HTML page covers every slide done so far, not only this batch
        slides = []
        for row in json.loads((out / "slides.json").read_text()):
            f = out / "descriptions" / f"page-{row['page']:03d}.json"
            if f.exists():
                slides.append({**row, "image": str(out / row["image"]), "description": json.loads(f.read_text())})
    html_path = out / f"{name}-accessible.html"
    display = name.split("_")[-1] if name.startswith("http") else name
    build_html.build(display.replace("_", " ").replace("-", " "), slides, html_path)
    seconds = round(time.time() - start, 1)
    cost = None if offline is not None else describe.cost_usd({"input_tokens": tokens_in, "output_tokens": tokens_out})
    cost_s = "n/a" if cost is None else f"{cost:.4f}"

    log = HERE / "runs.csv"
    new = not log.exists()
    with log.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp", "pdf", "pages", "mode", "model", "seconds",
                        "input_tokens", "output_tokens", "cost_usd", "failed_pages"])
        w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), pdf.name, n_run,
                    "offline" if offline is not None else "live",
                    "-" if offline is not None else describe.MODELS[describe.BACKEND], seconds,
                    tokens_in, tokens_out, cost_s, ";".join(str(p) for p, _ in errors)])

    print(f"\nWrote {html_path}\n{n_run} slides, {seconds}s, cost USD {cost_s}, {len(errors)} failed")


if __name__ == "__main__":
    main()
