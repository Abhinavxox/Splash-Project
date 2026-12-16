# P2 test report: braille output (R3)

| | |
|---|---|
| Date | Wed Dec 16, 2026 |
| Tester | Abhinav Pandey (with an AI coding assistant) |
| Build | `prototype/braille.py`, liblouis 3.40.0 (Homebrew) |
| Test file | `test-data/cs231n_lecture2.pdf`, slides 22, 23, 52 (descriptions from the Nov 25 live run) |
| Raw results | `results/p2-braille/ (check-2026-12-16.csv, sample .brf, preview, graphics)` |

## Test levels

| Level | What | Result |
|---|---|---|
| Unit | ASCII-to-Unicode braille table (64 cells), line wrapping, long words, page breaks, paragraph order | Pass |
| liblouis | Known UEB output (`The cat sat.` → `,! CAT SAT4`; `3072` → `#CJGB`), backslash regression, round trip | Pass |
| End to end | Build from a description folder: line width ≤ 32, only braille characters, preview, graphic, check file | Pass |
| Whole suite (P1 + P2) | `python3 -m unittest discover -s tests` in `prototype/` | **32 / 32 pass** |
| Back-translation on real slides | 3 slides | 136 / 136 numbers, 719 / 720 words |
| Braille reader | A person who reads braille checks the BRF | **Not done** |
| Monarch | Open the BRF and PNGs on a Monarch | **Not done; no device** |

## Bugs found

| # | Bug | Found by | Fix |
|---|---|---|---|
| 1 | `lou_translate` read `\s` in `\sum` as an escape, so LaTeX lost characters; back-translation of lines with `\` returned nothing | Back-translation check (26 / 136 numbers "lost" in the first run) | Double backslashes before calling liblouis; regression test `test_backslash_regression` |
| 2 | Test read the BRF with Python's default newline handling, which hid the `\r\n` line ends | Failing end-to-end test | Test reads with `newline=""` (test bug, not app bug) |

## Decision

See `DESIGN.md` section 7 and `docs/decisions-log.md` (Dec 16).

## Later the same day: browser check

Opening `braille/<name>-preview.txt` through `ask.py serve` showed garbled characters: the server sent `text/plain` with no charset, so the browser did not read the file as UTF-8. Fixed in `ask.py` (`.txt` served as UTF-8, `.brf` as ASCII) with a test (`test_braille_preview_is_utf8`). Suite now 33 / 33. After the fix the preview shows real braille cells, 32 per line.
