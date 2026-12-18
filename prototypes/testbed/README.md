# Lectern accuracy testbed (v1)

100 inputs with answer keys, used to measure whether the Lectern description carries the facts a blind student needs (requirement N1), with and without the PD accuracy loop. Results: `RESULTS.md`, `results.csv`, `results.html`, `results.pdf`.

| Type | n | Source of the key |
|---|---|---|
| Science diagrams | 30 | AI2D questions and answers (HF `lmms-lab-encoder/ai2d`, test split rows 100-599; seed 8117) |
| Charts | 30 | ChartQA human-written questions and answers (HF `HuggingFaceM4/ChartQA`, test, GPL-3.0) |
| Equations | 20 | im2latex-100k LaTeX ground truth (HF `yuntian-deng/im2latex-100k`, test, CC0) |
| Lecture slides | 20 | CS231n lecture 2 (10) and Georgia Tech CV lecture 2 (10); keys in `slides_keys.csv`, written by the testbed author from text readable on the slide, "to be checked by a team member" |

`manifest.csv` lists every item: id, type, source, license, question, options, key, who wrote the key, image path.

## Evaluation design (short)
1. Describe the image with `prototype/describe.py` (gemini-3.6-flash).
2. With loop: run `prototypes/PD-accuracy-loop/loop.py` on that description (check each claim against the image, rewrite wrong ones, max 2 rounds).
3. A separate text-only call answers the key question from the description alone (no image).
4. Grade in two layers: (a) rules (exact, numeric tolerance, normalised string, normalised LaTeX); (b) an independent critic (`critic.py`, gemini-3.8-flash) that sees only question, key and answer. Rules decide AI2D and any rule pass; the critic decides the rest. `results.csv` records the layer per item.
5. `aggregate.py` computes accuracy with 95% Wilson intervals, hallucination rate, PD-loop precision/recall/false-alarm, fix rate, cost and latency (mean, p95).

Frozen as `testbed-v1` (`VERSION`, `FREEZE.json`: hashes of manifest, images, prompts, code; models; price). Week 11 re-runs the identical set after prompt fixes; keep `results-v1/` copies of v1 outputs for comparison (copy `results.csv`, `RESULTS.md` before re-running).

## Re-run
From this folder (needs `prototype/.env` with `GEMINI_API_KEY`; the key is never printed or written):
```
PY=../../prototype/.venv/bin/python
$PY build_manifest.py          # downloads images + keys into data/ (gitignored), writes manifest.csv
for i in 0 1 2 3 4 5; do $PY run_eval.py --shard $i/6 > data/run-$i.log & done; wait   # ~1 hour, ~$1-2
$PY critic.py                  # layer-2 grader (about $0.05)
$PY freeze.py                  # fingerprints (only for a new tag: $PY freeze.py testbed-v2)
$PY aggregate.py               # results.csv, RESULTS.md, results.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --print-to-pdf=results.pdf results.html
```
Everything is cached per item in `data/cache/` and `data/critic/`; re-running only pays for missing items. To re-test after a prompt change, delete `data/cache/` (and `data/critic/`) first, or write to a new folder.

## How a team member hand-checks 10 random items
1. Pick 10 random rows: `python3 -c "import random;print(sorted(random.sample(range(2,102),10)))"` gives spreadsheet row numbers of `results.csv`; or filter `results.html` and take items at random across types.
2. For each, open the image (`data/images/<id>.png`, or the thumbnail in `results.html`), read the question, and decide what the right answer is from the image yourself. Compare with `key`. For the 20 slide items you are also checking the key itself: if the key is wrong or ambiguous, write that in a note.
3. Compare the `answer_loop` with the key. In the `hand_check` column write `correct` or `incorrect` (is the answer with the loop right?). Optionally add a note after a space-free marker, e.g. in the HTML card the checkboxes: key correct / answer correct / auto-score right.
4. Also look at `critic_loop` and `layer_loop`: if the automatic score disagrees with you, that is the most useful case; say so.
5. Run `$PY calibrate.py` for critic-human and rule-human agreement and Cohen's kappa. With only 10 items the kappa is rough; 30 or more is better.
