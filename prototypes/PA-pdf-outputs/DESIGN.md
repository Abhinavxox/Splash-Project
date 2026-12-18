# P-A: PDF in, designed outputs

Written Dec 18, 2026.

## Purpose

We tested whether one PDF can be turned into two outputs a blind student can use: a written explanation of each slide (R1) and braille (R3). We reused the code in `prototype/` and did not change it.

## Requirements covered

- R1: explain the information in visual material.
- R3: braille output, including math.

## Input

One PDF. The example was CS231n lecture 2, pages 22, 23 and 52 (`prototype/out/lecture2`).

## Steps

```mermaid
flowchart LR
  A[PDF] --> B[poppler: page images]
  B --> C[Gemini: describe each slide]
  C --> D[descriptions JSON + slides.json]
  D --> E[accessible HTML]
  D --> F[liblouis: BRF braille]
  B --> G[tactile PNG]
  F --> H[back-translation check]
  D --> I[output-sheet.html / .pdf]
  E --> I
  F --> I
  G --> I
```

## Output formats

- Accessible HTML: overview, parts, relations, math, tables per slide.
- BRF file (ASCII braille) and a Unicode braille preview for sighted checkers.
- Tactile PNG: black and white, 800x450, for the APH Monarch.
- `output-sheet.html` and `output-sheet.pdf`: a side-by-side sheet per slide (original, explanation, Unicode braille, BRF ASCII, tactile PNG). Built by `build_sheet.py` from the existing outputs. No model call was made for this sheet.

## Design decisions and why

| Decision | Why |
|---|---|
| Describe each slide as overview, parts, relations, math | A screen reader user gets the big idea first, then detail. |
| Math kept as LaTeX plus a spoken sentence | The sentence can be read aloud; the LaTeX keeps every symbol. |
| liblouis for braille, UEB grade 2 | We did not write our own translator; UEB is used in Canada and the US. |
| Math in braille as UEB grade 1 of the LaTeX | Keeps every symbol. It is not Nemeth or UEB technical math. |
| 32 cells per line, 25 lines | One APH Monarch line. |
| Back-translation check per slide | Catches lost numbers or words in the tool chain. |

## Measured numbers

Source: `prototype/runs.csv` (model `gemini-3.6-flash` in every row). Per-page values are the row totals divided by the pages column.

| Run (timestamp) | Pages | Seconds | Input tokens | Output tokens | Input/page | Output/page | Sec/page |
|---|---|---|---|---|---|---|---|
| 2026-11-25T10:26:22 (the 3 slides above) | 3 | 32.8 | 4407 | 5976 | 1469 | 1992 | 10.93 |
| 2026-11-25T10:44:28 | 98 | 49.1 | 34847 | 44675 | 356 | 456 | 0.50 |
| 2026-11-25T10:46:29 | 98 | 115.6 | 146334 | 149065 | 1493 | 1521 | 1.18 |
| 2026-11-25T10:47:41 (Georgia Tech lecture) | 15 | 20.1 | 21436 | 21309 | 1429 | 1421 | 1.34 |

The rows differ a lot, especially seconds per page. We did not find out why from the file. The first row is the run for the three slides in this sheet. We treat it as the only run tied to this output.

Braille back-translation check: `prototype/out/lecture2/braille/check.csv`. Pages 22 and 52 lost 0 numbers and 0 words. Page 23 lost 0 numbers and 1 word (the word "d").

## Cost

Price source: https://aistudio.google.com/docs/pricing (the old address https://ai.google.dev/gemini-api/docs/pricing redirects there), read Dec 18, 2026. Listed for `gemini-3.6-flash`, per 1M tokens: input $0.75 and output $3.75 through Dec 31, 2026; input $1.50 and output $7.50 from Jan 1, 2027. The page shows no "last updated" date. Cost is our calculation: tokens / 1,000,000 x price. Output tokens include thinking, as the page states.

| Token rate used | Price period | Cost per page | Cost per 50-page lecture |
|---|---|---|---|
| Row 1 (1469 in, 1992 out) | through Dec 31, 2026 | $0.0086 | $0.43 |
| Row 1 | from Jan 1, 2027 | $0.0171 | $0.86 |
| Row 3 (1493 in, 1521 out) | through Dec 31, 2026 | $0.0068 | $0.34 |
| Row 3 | from Jan 1, 2027 | $0.0137 | $0.68 |

The 50-page figure is per-page cost times 50 on the same token rate. We did not run a 50-page lecture. Rows 2 and 4 give lower or similar numbers ($0.10 to $0.32 per 50 pages at the 2026 price) and are in the same range.

## Limits

- No braille reader has checked the braille. The back-translation check only tests the tool chain.
- Math braille is UEB grade 1 of LaTeX, not Nemeth or UEB technical.
- The embosser page size (40 cells x 25 lines) is not yet a setting. The `--width` option exists in `braille.py` (32 default, 40 allowed) but we did not produce or check a 40-cell file here.
- Only 3 slides were used for the sheet. Token rows vary a lot, so the cost is a range, not one number.
- The tactile PNG was not checked on a Monarch.
- Slide 23 does not fit one sheet page, so its section runs onto a second PDF page.

## What it proves and does not prove

It proves that a PDF can go in and the explanation, BRF, Unicode braille and tactile PNG can come out in one run, and that the measured cost is about one to two cents per page at the listed price. It does not prove the explanations are correct (that is a separate accuracy check), that braille readers find the braille good, or that the Monarch opens the tactile image well.
