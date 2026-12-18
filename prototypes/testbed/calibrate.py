"""Critic calibration against a person. After a team member fills the `hand_check` column of results.csv
(values: correct / incorrect = whether the answer WITH the loop is right per the key; leave blank for unchecked), run:
  ../../prototype/.venv/bin/python calibrate.py
Prints critic-human and rule-human agreement (%) and Cohen's kappa on the checked items."""
import csv, pathlib
rows = [r for r in csv.DictReader(open(pathlib.Path(__file__).parent / "results.csv")) if r["hand_check"].strip().lower() in ("correct", "incorrect")]
def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n; pa, pb = sum(a) / n, sum(b) / n; pe = pa * pb + (1 - pa) * (1 - pb)
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")
if not rows: raise SystemExit("hand_check column is empty")
h = [int(r["hand_check"].strip().lower() == "correct") for r in rows]
for name, col in (("critic (correct only)", lambda r: int(r["critic_loop"] == "correct")), ("rules", lambda r: int(r["det_loop"])), ("final two-layer", lambda r: int(r["score_loop"]))):
    po, k = kappa([col(r) for r in rows], h); print(f"{name} vs human: agreement {po*100:.0f}% on {len(rows)} items, Cohen's kappa {k:.2f}")
