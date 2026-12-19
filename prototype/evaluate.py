"""Automated accuracy check on public, human-labelled datasets (tier A).

No hand-written answers: the questions and answers come from published datasets.

  ai2d     science diagrams, multiple choice  (lmms-lab-encoder/ai2d, test split)
  chartqa  charts, short answers, human-written questions only (HuggingFaceM4/ChartQA, test, GPL-3.0)

Method ("describe, then answer blind"):
  1. describe.py describes the image, exactly as it would a slide.
  2. A separate text-only call answers the dataset question from the description alone,
     without the image. If it gets it right, the description carried the information a
     blind reader would need.
  3. Scored automatically: AI2D exact option; ChartQA relaxed match (numbers within 5%,
     the standard ChartQA rule).

Usage:
  python3 evaluate.py ai2d --n 50 [--offset 0] [--workers 16]
Writes ../results/eval/<dataset>-<timestamp>.json and appends a row to ../results/eval/runs.csv.
Images and descriptions are cached in out/eval/, so a re-run only pays for new items.
"""
import argparse
import csv
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import describe

HERE = pathlib.Path(__file__).parent
CACHE = HERE / "out" / "eval"
RESULTS = HERE.parent / "results" / "eval"
SETS = {
    "ai2d": ("lmms-lab-encoder/ai2d", "test"),
    "chartqa": ("HuggingFaceM4/ChartQA", "test"),
}
ANSWER_MODEL = os.environ.get("SPLASH_ANSWER_MODEL", "gemini-3.6-flash")


def fetch_rows(name, offset, n):
    ds, split = SETS[name]
    rows, i = [], offset
    while len(rows) < n:
        q = urllib.parse.urlencode({"dataset": ds, "config": "default", "split": split,
                                    "offset": i, "length": 100})
        with urllib.request.urlopen(f"https://datasets-server.huggingface.co/rows?{q}") as r:
            batch = json.load(r)["rows"]
        if not batch:
            break
        for b in batch:
            row = b["row"]
            if name == "chartqa" and row.get("human_or_machine") != 0:  # 0 = human-written
                continue
            rows.append((b["row_idx"], row))
        i += 100
    return rows[:n]


def get_image(name, idx, row):
    png = CACHE / name / "images" / f"{idx:05d}.png"
    if not png.exists():
        png.parent.mkdir(parents=True, exist_ok=True)
        raw = png.with_suffix(".src")
        urllib.request.urlretrieve(row["image"]["src"], raw)
        subprocess.run(["sips", "-s", "format", "png", str(raw), "--out", str(png)],
                       capture_output=True, check=True)
        raw.unlink()
    return png


def as_text(d):
    out = [d["overview"]]
    out += [f"- {p}" for p in d["parts"]]
    if d["relationships"]:
        out.append(d["relationships"])
    out += [f"{m['spoken_context']} {m['latex']}" for m in d["math"]]
    for t in d["tables"]:
        out.append(t["caption"])
        out += [" | ".join(map(str, r)) for r in t["rows"]]
    return "\n".join(out)


def answer_blind(client, description, question, options):
    from google.genai import types
    if options:
        opts = "\n".join(f"{i}. {o}" for i, o in enumerate(options))
        task = f"{question}\nOptions:\n{opts}\nReply with only the option number."
    else:
        task = f"{question}\nReply with only the answer (a number or a few words)."
    prompt = ("You cannot see the image. Answer only from this description of it. "
              "If the description does not contain the answer, give your best guess.\n\n"
              f"Description:\n{description}\n\nQuestion: {task}")
    r = client.models.generate_content(
        model=ANSWER_MODEL, contents=prompt,
        config=types.GenerateContentConfig(thinking_config=types.ThinkingConfig(thinking_budget=0)))
    return (r.text or "").strip()


def num(s):
    m = re.search(r"-?\d[\d,]*\.?\d*", s.replace("%", ""))
    return float(m.group(0).replace(",", "")) if m else None


def score(name, pred, row):
    if name == "ai2d":
        m = re.search(r"\d+", pred)
        return float(bool(m) and m.group(0) == str(row["answer"]).strip())
    gold = row["label"][0]
    g, p = num(gold), num(pred)
    if g is not None and p is not None:
        cands = [p]
        if "%" in pred:
            cands.append(p / 100)  # "60%" vs gold 0.6
        r = re.search(r"(-?\d[\d.]*)\s*(?::|to)\s*(-?\d[\d.]*)", pred)
        if r and float(r.group(2)):
            cands.append(float(r.group(1)) / float(r.group(2)))  # "62:29" vs gold 2.13
        return float(any(abs(c - g) <= 0.05 * abs(g) if g else c == 0 for c in cands))
    return float(gold.strip().lower() in pred.strip().lower())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset", choices=SETS)
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--workers", type=int, default=16)
    args = ap.parse_args()

    backend, model, client = describe.load_backend()
    from google import genai
    answer_client = client if backend == "gemini" else genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    rows = fetch_rows(args.dataset, args.offset, args.n)
    print(f"{len(rows)} items from {SETS[args.dataset][0]}, describer {model}", file=sys.stderr)

    def one(item):
        idx, row = item
        t0 = time.time()
        try:
            img = get_image(args.dataset, idx, row)
            d, usage = describe.describe(client, img, "", CACHE / args.dataset / model / f"{idx:05d}.json")
            q = row.get("question") or row.get("query")
            pred = answer_blind(answer_client, as_text(d), q, row.get("options"))
            s = score(args.dataset, pred, row)
            err = None
        except Exception as e:  # keep going, record the failure
            q, pred, s, usage, err = row.get("question") or row.get("query"), "", 0.0, {}, str(e)[:200]
        gold = row.get("answer") if args.dataset == "ai2d" else row["label"][0]
        print(f"{idx}: {'ok' if s else 'MISS'}" + (f" ({err})" if err else ""), file=sys.stderr)
        return {"idx": idx, "question": q, "options": row.get("options"), "gold": gold, "pred": pred,
                "correct": s, "seconds": round(time.time() - t0, 1), "usage": usage, "error": err}

    start = time.time()
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        items = list(ex.map(one, rows))
    secs = round(time.time() - start, 1)
    acc = sum(i["correct"] for i in items) / max(len(items), 1)
    errors = sum(1 for i in items if i["error"])

    RESULTS.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    (RESULTS / f"{args.dataset}-{stamp}.json").write_text(json.dumps(
        {"dataset": SETS[args.dataset][0], "describer": model, "answerer": ANSWER_MODEL,
         "accuracy": acc, "seconds": secs, "items": items}, indent=1))
    log = RESULTS / "runs.csv"
    new = not log.exists()
    with log.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp", "dataset", "offset", "n", "describer", "answerer", "accuracy",
                        "seconds", "errors", "note"])
        w.writerow([stamp, args.dataset, args.offset, len(items), model, ANSWER_MODEL,
                    f"{acc:.3f}", secs, errors, os.environ.get("SPLASH_NOTE", "")])
    print(f"\n{args.dataset}: {acc:.1%} correct on {len(items)} items, {secs}s, {errors} errors")


if __name__ == "__main__":
    main()
