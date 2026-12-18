# Lectern accuracy testbed v1: results

Run date 2026-12-18. Describe, PD loop and answer model: gemini-3.6-flash. Critic: gemini-3.8-flash. One run, 100 items. All numbers below are produced by `aggregate.py` from `data/cache/` and `data/critic/`; per-item detail is in `results.csv` and `results.html`.

## Evaluation design

Method ("describe, then answer blind"): (1) the Lectern describe step writes the description from the image; (2) a separate text-only call answers the key question using only that description, so a correct answer means the description carried the fact; (3) the answer is graded in two layers. The test is run twice on the same descriptions: without the PD accuracy loop, and with it (the loop checks every claim against the image, rewrites wrong claims, up to 2 rounds, and the answer step then reads the corrected description).

**Grading layer 1, deterministic rules.** AI2D: exact option index. ChartQA: numeric match within 5% (the ChartQA relaxed rule; % and ratio forms accepted) or case-insensitive substring for text answers. Math: LaTeX equal after normalisation (spaces, \left/\right, spacing commands, display wrappers removed). Slides: normalised substring or exact number, with `;;` meaning all parts needed and `||` alternatives.

**Grading layer 2, independent critic.** Used for answers the rules do not accept (ChartQA, math, slides). The critic sees only the question, the key and the answer (never the image, the description or our pipeline) and returns correct, partial or incorrect with a reason. Only `correct` counts as a pass; `partial` counts as a miss and is listed. AI2D is closed-choice, so the rule decides it alone (the critic still ran on it for the agreement figure). The critic is gemini-3.8-flash, a different model from the tested gemini-3.6-flash. No Anthropic key was available in this setup, so a Claude critic was not used; both models are from Google, so a shared blind spot is possible. The layer that decided each item is logged in `results.csv` (`layer_base`, `layer_loop`).

**Calibration.** The critic has not yet been checked against a person. `results.csv` has an empty `hand_check` column; after a team member fills it for 10 random items (see README.md), run `calibrate.py` for critic-human agreement and Cohen's kappa. Until then the only calibration figure is critic vs rule agreement, below.

**Frozen set.** The 100 items, keys, prompts, models and price are frozen as `testbed-v1` (see `FREEZE.json`, with SHA-256 of the manifest, images and prompts). Week 11 re-runs the identical set after prompt fixes and compares against this table.

## Headline accuracy (two-layer grading, 95% Wilson confidence intervals)

| Type | n | Without loop | With loop | Loop fixed / broke |
|---|---|---|---|---|
| Science diagrams (AI2D) | 30 | 93% (28/30), CI 79-98% | 93% (28/30), CI 79-98% | +0 / -0 |
| Charts (ChartQA) | 30 | 87% (26/30), CI 70-95% | 90% (27/30), CI 74-97% | +1 / -0 |
| Equations (im2latex-100k) | 20 | 95% (19/20), CI 76-99% | 95% (19/20), CI 76-99% | +0 / -0 |
| Lecture slides (CS231n / Georgia Tech) | 20 | 100% (20/20), CI 84-100% | 100% (20/20), CI 84-100% | +0 / -0 |
| Overall | 100 | 93% (93/100), CI 86-97% | 94% (94/100), CI 88-97% | +1 / -0 |

Rules-only accuracy (layer 1 alone, no critic), for comparison:

| Type | Without loop | With loop |
|---|---|---|
| Science diagrams (AI2D) | 28/30 (93%) | 28/30 (93%) |
| Charts (ChartQA) | 25/30 (83%) | 25/30 (83%) |
| Equations (im2latex-100k) | 0/20 (0%) | 0/20 (0%) |
| Lecture slides (CS231n / Georgia Tech) | 20/20 (100%) | 20/20 (100%) |
| Overall | 73/100 (73%) | 73/100 (73%) |

Items decided by rules / by critic: without loop 75 / 25; with loop 75 / 25. Critic `partial` verdicts (all item x condition pairs): 2.

Intervals are wide with n = 20 to 30 per type (roughly plus or minus 10 to 20 points); a difference between the two columns smaller than the interval overlap is not evidence of a real effect.

## Metrics

- Critic vs rule agreement: 79% on 200 item x condition pairs where both graded, Cohen's kappa 0.31, 42 disagreements (inspect these first; each is either a rule error or a critic error).
- Hallucination rate (the PD checker's round-0 verdict on the first-written description; the checker is the same model family, so it is a measure, not ground truth):
  - Science diagrams (AI2D): 98 of 695 claims judged wrong (14.1%); 25 of 30 descriptions with at least one.
  - Charts (ChartQA): 94 of 855 claims judged wrong (11.0%); 24 of 30 descriptions with at least one.
  - Equations (im2latex-100k): 10 of 107 claims judged wrong (9.3%); 3 of 20 descriptions with at least one.
  - Lecture slides (CS231n / Georgia Tech): 20 of 423 claims judged wrong (4.7%); 13 of 20 descriptions with at least one.
  - Overall: 222 of 2080 claims judged wrong (10.7%); 65 of 100 descriptions with at least one.
- PD loop as a detector (item level; positive = loop found at least one wrong claim in round 0; truth = the key question was answered wrongly without the loop): precision 6%, recall 57%, false-alarm rate 66% (TP 4, FP 61, FN 3, TN 32). Only the key fact has ground truth, so a flag on a different, truly wrong claim counts as a false positive here; the figure understates precision.
- Fix rate: the loop turned 1 of 7 failed items into passes; it broke 0 of 93 passing items.
- Cost per item, mean / p95: $0.0071 / $0.0101 without loop, $0.1085 / $0.2330 with loop. Run total $0.71 without, $10.85 with (the with-loop total includes the shared describe and answer calls), plus critic $0.051. Both conditions share one description per item, so the actual API spend of the run is the with-loop total (already containing the shared calls) plus the without-loop answer calls plus the critic. This is above the $5 target: the loop costs about 15 times the plain describe-and-answer path.
- Latency per item, mean / p95 seconds: 11 / 17 without loop, 62 / 128 with loop (6 items ran in parallel, so API queueing inflates these).
- Price used: gemini-3.6-flash $0.75 in / $3.75 out per 1M tokens through 2026-12-31 ($1.50 / $7.50 from 2027-01-01), read from https://ai.google.dev/gemini-api/docs/pricing on 2026-12-18. The critic gemini-3.8-flash is listed at the same rates and is priced the same. Output tokens include thinking tokens. At the 2027 price every figure doubles.

## Failure examples

**ai2d-00550** (ai2d). Question: What stage represents the death of the host? Key: `A`. Answer without loop: `0` (fail); with loop: `3` (fail). Loop: 3 claim(s) flagged wrong in round 0, 1 fix round(s); description rewritten. Description excerpt: "A schematic circular diagram with letter labels A through K showing a multi-step cyclical process with structural transformations connected by directional arrows.". Auto note: description contains the key option text but the answer picked another option (reasoning or ambiguity in the question) Critic: incorrect The answer provides stage C, which does not match the correct stage A specified in the answer key.

**chartqa-00168** (chartqa). Question: What's the color of largest segment? Key: `Blue`. Answer without loop: `Not specified in the description` (fail); with loop: `Not specified in the description` (fail). Loop: no wrong claims found; description unchanged. Description excerpt: "A pie chart from the Pew Research Center illustrating AAAS scientists' views on their role in public policy debates. It shows that a large majority of scientists favor active participation.". Auto note: key facts not found in the description: description omitted or misread it Critic: incorrect The answer fails to state that the color is blue, instead claiming it is not specified.

**math-00019** (math). Question: Write the LaTeX source of the formula in the image. Key: `\left\{ \Psi \circ \mu , f \right\} = ( \overline { X } _ { i } f ) \, ( Y ^ { i } \Psi ) \circ \mu \, ,`. Answer without loop: `\{\Psi \circ \mu, f\} = (\overline{X_i} f) (Y^i \Psi) \circ \mu` (fail); with loop: `\{\Psi \circ \mu, f\} = (\overline{X_i} f) (Y^i \Psi) \circ \mu` (fail). Loop: no wrong claims found; description unchanged. Description excerpt: "- Left-hand side bracket expression: {\Psi \circ \mu, f} / - Right-hand side product and composition: (\overline{X_i} f) (Y^i \Psi) \circ \mu / The equation equates the bracket of the composite map \P". Auto note: LaTeX differs from key after normalisation (similarity=0.95); may be equivalent markup or a real misread (needs hand check) Critic: partial The answer places the index $i$ inside the overline $(\overline{X_i})$ instead of subscripting the overline $(\overline{X}_i)$ as given in the key.

**ai2d-00269** (ai2d). Question: Who is the top predator in the food web shown? Key: `Hawk`. Answer without loop: `3` (fail); with loop: `3` (fail). Loop: 5 claim(s) flagged wrong in round 0, 1 fix round(s); description rewritten. Description excerpt: "A linear food chain diagram consisting of five unlabeled illustrations connected by rightward-pointing arrows, starting with grass on the left and ending with an eagle on the right.". Auto note: key option text not found in the description: the fact was probably not carried Critic: incorrect The answer provides 'None of the above' instead of the correct top predator identified in the key as 'Hawk'.

**chartqa-00337** (chartqa). Question: What is the ratio of Grey and Orange bar? Key: `1.015645372`. Answer without loop: `Not specified in description` (fail); with loop: `Not mentioned in the description` (fail). Loop: 2 claim(s) flagged wrong in round 0, 1 fix round(s); description rewritten. Description excerpt: "A horizontal bar chart showing the average usual weekly hours worked on the main job by women aged 15 and older in four countries in 2010. Poland reports the highest average weekly hours among the lis". Auto note: key facts not found in the description: description omitted or misread it Critic: incorrect The answer fails to provide the requested numerical ratio specified in the answer key.

The "why failed" notes are automatic checks (is the key text in the description or not), not a person's diagnosis. A team member should confirm them for the items they hand-check.

## Limits

- Public datasets are not UWindsor material. AI2D, ChartQA and im2latex are cleaner and more standard than real course slides; 20 of 100 items are CS231n and Georgia Tech slides, and no UWindsor slide is in the set.
- The 20 slide keys were written by the testbed author from facts readable on the slide, and are labelled "testbed author, to be checked by a team member". They are the least independent keys.
- The LaTeX rule layer is too strict to be useful: it matched 0 of 20 equations because the answers differ from the dataset key only in markup (braces, `\cal` vs `\mathcal`, `\operatorname{e x p}` vs `\exp`). All 20 math results are therefore decided by the critic. The rule was left as written before the run rather than loosened after seeing results; a better LaTeX normaliser (or rendering both and comparing images) is a testbed v2 item.
- Auto-grading errors: substring and normalised-LaTeX rules can mark equivalent answers wrong (the critic is meant to catch those) and the critic can itself err; neither is calibrated against a person yet.
- The question measures one fact per image. A description can pass its key question and still contain other errors (the hallucination figures try to show those), and a miss can be the answering step rather than the description.
- Same model family describes, checks, fixes and answers; the critic is a different model but also from Google. Shared blind spots would not show up.
- Single run, temperature as the API default, 20 to 30 items per type: results will move by a few points on a re-run. No run-to-run variance was measured.
- AI2D and ChartQA are public and may be in the model's training data; scores may be higher than on unseen material. im2latex images are small (about 64 pixels high), which makes the LaTeX task harder than a lecture-sized equation.
- No screen-reader or student testing is part of this; it measures whether the description carries the fact, not whether a blind student finds it usable.
