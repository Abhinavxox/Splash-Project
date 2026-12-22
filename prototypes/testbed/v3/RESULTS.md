# Structured pipeline (v3) on the frozen test bed (Dec 22, 2026)

Pipeline: `prototype/structured.py`. MinerU (a self-hosted MinerU 3.4 service) reads the printed text, tables and
equations; Gemini explains the visuals, page by page in parallel; explanations are merged after the MinerU block they
overlap; one checker per page lists every fact on the page, maps each to an item id, and returns fixes by id.

Same 100 items, same answer model and prompt, same exact rules, same strict critic, same coverage judge as v1.
Only the explanation changed. One run each.

| Measure | v1 (Dec 20) | v3 structured |
|---|---|---|
| Accuracy, all 100 | 93 | 92 |
| Science diagrams (30) | 28 | 27 |
| Charts (30) | 26 | 27 |
| Equations (20) | 19 | 19 |
| Lecture slides (20) | 20 | 19 |
| Coverage, 20 lecture slides | 165 / 183 (90.2%) | 165 / 180 (91.7%) |
| Slides fully covered | 14 | 11 |
| Time for 100 pages | (page by page) | 228 s; MinerU and Gemini ran at the same time (128 s) |

What changed:
- Printed text is now copied as MinerU read it. The table-of-contents slide (gatech p002) went from 4 of 13 facts to fully covered.
- Diagrams did not improve. The perspective diagram (gatech p005) went from 7 of 11 to 4 of 10.
- The checker fixed 16 items and added 9 missing facts across 100 pages; 1 page was flagged for a person.
- 3 of the 8 accuracy misses are the same answering-step failures as v1 (the right fact is in the explanation).

Caveats: five of the 100 images were used while building v3 (`TUNED_ON` in `run_v3.py`); without them, 87 of 95.
The fact lists and grading are made by models, not people.
