# P-D: agentic accuracy loop (N1)

## Purpose
Built a loop that checks every claim in a slide description against the slide image before a blind student reads it. Requirement N1 (accuracy): no wrong data reaches the student.

## Flow
```mermaid
flowchart TD
  D[Description JSON] --> E[1 Extract atomic claims]
  E --> C[2 Check each claim: separate call, slide image first]
  C -->|general claim, not checkable| W[Google Search grounding, URLs logged]
  C --> V{Any wrong?}
  W --> V
  V -->|no| F[5 Flag remaining unsure as needs_human_check]
  V -->|yes, rounds < 2| R[3 Rewrite using only the slide]
  R --> E
  V -->|yes, rounds = 2| F
  F --> O[check-report.json + report.html]
```

## Decisions and why
- Separate checker call: the checker sees only the image and one claim, not the writer's reasoning, so it does not just agree with it.
- Source first: the slide image is always judged first. A slide can contradict a claim; the web cannot override the slide.
- Web only for general facts: Google Search grounding is used only for claims of type "general" that the slide could not settle. Slide-specific claims never go to the web. No search call was needed in this test (0 calls).
- Max 2 fix rounds: bounds cost and time. Round 1 fixed everything in all 3 injected runs.
- Human flag: anything not "supported" after the last round is marked needs_human_check for SAS staff. None remained in this test.

## Results (all files in this folder)
Test: the 3 existing descriptions (pages 22, 23, 52 of lecture 2) and a copy of each with 3 injected errors (wrong number, wrong label, invented claim), logged in `injected-errors.json`. Model gemini-3.6-flash for every call.

| Measure | Result | Source |
|---|---|---|
| Injected errors caught in round 0 | 9 / 9 | `out/injected/page-*/check-report.json` (`injection_results`) |
| Injected errors gone after fix (re-check found 0 wrong) | 9 / 9 | same |
| False alarms on originals | 0 wrong claims out of 59 | `out/original/page-*/check-report.json` |
| Extra wrong claims on injected copies, not matching an injection | 2 (slide 52: "32x32 colour image with 3 channels" and "flattened into a column vector"; the slide says "Array of 32x32x3 numbers") | `out/injected/page-052` |
| Fix rounds | originals 0; injected 1 each | reports |
| Tokens in / out, originals (3 slides) | 81,664 / 24,568 | reports |
| Tokens in / out, injected (3 slides) | 275,540 / 75,005 | reports |
| Seconds, originals / injected (3 slides) | 128.7 / 248.9 | reports |

Notes on the measurement: "caught" and "gone" were decided by keyword matching (needles in `injected-errors.json`). For slide 22 the label "ship" was reported as not gone only because "ship" matches inside "relationships"; the final description still has 'plane' and no 'ship' (checked by hand). Output tokens include thinking tokens. Slide 52's rewrite also added colour words ("blue text", "red text") and "a photograph of a cat"; these were not checked by hand against the slide and are a possible risk of the rewrite step.

## Cost
Price source: https://aistudio.google.com/docs/pricing (redirect from ai.google.dev/gemini-api/docs/pricing), read 2026-12-18, gemini-3.6-flash standard tier, per 1M tokens: input $0.75 and output $3.75 through 2026-12-31; input $1.50 and output $7.50 from 2027-01-01. Google Search grounding: 5,000 free requests per month shared across Gemini 3 and newer, then $14 per 1,000 requests (not used here). The page text was read through a summarising fetch; the image-input rate was taken as the page's single input price, not confirmed separately.

| Case | Per slide (to 2026-12-31) | Per 50-slide lecture (to 2026-12-31) | Per slide (from 2027) | Per 50 slides (from 2027) |
|---|---|---|---|---|
| Loop on a clean description (originals) | $0.051 | $2.56 | $0.102 | $5.11 |
| Loop on a description with errors (injected, 1 fix round) | $0.163 | $8.13 | $0.325 | $16.26 |

Costs are averages of 3 slides, computed from the measured tokens. A real lecture's mix of clean and wrong slides is unknown, so its cost is between the two rows.

## Limits
- The same model family writes, checks and fixes, so a shared blind spot would pass unnoticed. A different model or human spot-check is needed to measure that.
- Only 3 slides, all from one lecture; the figures are small-sample.
- Injected errors are synthetic and blunt (one changed digit, one swapped word, one made-up sentence). Real errors may be subtler.
- Checker output varies between runs; each case was run once.

## What it proves
On these 3 slides the loop found every injected error, corrected them in one round, raised no false alarm on the 59 original claims, and cost about $0.05 to $0.16 per slide at today's price. It does not prove real-world accuracy.

## Files
`loop.py` (loop), `inject.py` (errors), `run_all.py` (test), `make_reports.py`, `injected-errors.json`, `injected-page-*.json`, `out/{original,injected}/page-*/{check-report.json,report.html}`, `demo.html`, `demo.pdf`.
