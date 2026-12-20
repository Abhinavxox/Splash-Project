# Strict critic and coverage (Dec 20, 2026)

Both run on the frozen test bed v1 (same 100 items, same answers). Nothing was re-described or re-answered.

## Strict critic (`critic_strict.py`, output `data/critic_strict/`, summary `strict_summary.json`)

Same model (gemini-3.8-flash) and same inputs as the v1 critic: question, key and answer only. Seven strict rules (in the script and on the deck). Layer 1 exact rules still decide first; AI2D is decided by the rule alone, as in v1.

| Type | Items | v1 critic | Strict critic |
|---|---|---|---|
| Science diagrams | 30 | 28 | 28 |
| Charts | 30 | 26 | 26 |
| Equations | 20 | 19 | 19 |
| Lecture slides | 20 | 20 | 20 |
| **Overall, without loop** | 100 | **93** | **93** (95% range 86–97) |
| Overall, with loop | 100 | 94 | 94 |

No item changed verdict.

**Rule change, stated openly.** The first strict run (`data/critic_strict_try1/`) failed 7 equation answers only for a missing trailing comma or period, or italic vs roman font, which rule 2 already called formatting. We made rule 2 explicit ("trailing punctuation, spacing and font style in LaTeX do not count") and re-ran all 100 items. Both runs are kept.

## Coverage (`coverage.py`, output `coverage.json`)

For the 20 real lecture slides: one call sees only the slide image and lists the facts a student needs (max 15, no visual styling); a second call sees only that list and Lectern's v1 explanation and marks each fact covered or missing (strict: implied counts as missing). Model gemini-3.8-flash for both.

- **165 of 183 facts covered (90%)**; 14 of 20 slides fully covered.
- Most missing facts were on two dense slides: gatech p002 (a table of contents, 4 of 13) and gatech p005 (a perspective diagram, 7 of 11).
- Limits: one run; the fact list is made by a model, not a person; at most 15 facts per slide.

Cost of both: about 94,000 input and 16,000 output tokens, well under $0.10.
