# Prototype engineering approach

Written Dec 16, 2026 by Abhinav Pandey. The prototype code is Abhinav's work: `git log` shows 42 of 43 commits from his account. This file describes what exists in `prototype/` today, how it was built, and the plan to have two prototypes ready for the Dec 21 demo.

## 1. What exists today (checked against the code on Dec 16)

| Part | File | Status |
|---|---|---|
| Lecture PDF to accessible HTML, one command | `run.py` | **Works.** Renders each page (`pdftoppm`), reads its text layer (`pdftotext`), describes each slide, builds one HTML page, logs the run |
| Slide describer | `describe.py` | **Works.** One vision-model call per slide (Gemini 3.6 Flash by default, Claude with `SPLASH_BACKEND=claude`). Fixed prompt and JSON schema: overview, parts, relationships, math as LaTeX, tables. Cached per page |
| HTML builder | `build_html.py` | **Works.** A heading per slide, layered description, MathML from LaTeX (through pandoc), real tables, original image kept, reading settings panel (detail level, text size, contrast) |
| Accuracy test | `evaluate.py`, `results/eval/summary.md` | **Ran once, Nov 26.** AI2D 45/50 (90%), ChartQA 44/50 (88%) |
| Run log | `runs.csv` | 4 live runs, Nov 25. CS231n lecture 2: 98 slides in 49.1 s and 115.6 s. Georgia Tech CV lecture: 15 slides in 20.1 s. **Cost column is "n/a"** because the Gemini price is not set |
| Simulated pre-test | `simulate.py`, `results/sim/` | Ran Nov 25, 60 trials with **AI personas. Not user evidence.** |
| Follow-up questions (R2) | inside `simulate.py` only (variant P3) | **Not in the product.** The answer-from-the-slide call exists only in the simulation script |
| Braille output (R3) | none | **Not built.** ERQ12 in `docs/design-rationale.md` put it out of scope. liblouis is not installed on the dev machine |
| Old sketch | `make_accessible.py`, `slides.json` | Superseded Oct 25 version with hand-written descriptions for 3 slides |

**About "voice explanation".** Prototype 1 does not have its own speech engine. The student hears the description through their own screen reader (VoiceOver, NVDA) reading the HTML. This is a deliberate choice: blind students already use a screen reader at the speed and voice they set. If the demo needs sound without a screen reader, section 6 adds a small "read aloud" button that uses the browser's built-in speech.

## 2. Engineering approach: spiral model with incremental prototypes

**Note for honesty.** The repo did not name the process "spiral" at the time. The steps below are what the commit history and dated files show. We call it spiral now because each round started from the biggest open risk, built the smallest thing to test it, and decided the next round from the result.

| Round | Date | Biggest risk at the time | What was built | Result and decision |
|---|---|---|---|---|
| 0 | Oct 25 | Can an accessible HTML page carry a diagram's meaning at all? | `make_accessible.py`: 3 CS231n slides with hand-written descriptions, MathML, tables | Format works with a screen reader. But the descriptions were written by us, so it says nothing about automation. Decision: automate the descriptions |
| 1 | Nov 25 | Can the description step run with no person in the loop, on any PDF, fast enough? | `run.py`, `describe.py`, `build_html.py` | 98 slides in under 2 minutes, 0 failed pages. Decision: measure accuracy next |
| 2 | Nov 25 | Do the variants differ, and are our test questions broken? | `simulate.py` with 5 AI personas | Used only to compare variants and fix questions. Not impact evidence |
| 3 | Nov 26 | Are the descriptions correct? | `evaluate.py` on public labelled sets | AI2D 90%, ChartQA 88%. Main failure: the order of stages in life-cycle diagrams. Decision: strengthen the "relationships" layer |
| 4 (planned) | Dec 17–20 | Can students ask follow-ups (R2)? Can we produce braille at all (R3)? | Prototype 1 adds "ask about this slide"; prototype 2 makes braille files | See section 6 |

**Why spiral and not waterfall.** The requirements were not stable (R2 and R3 came from the Expert Review 3 work, and R3 is still not confirmed by a braille user). The biggest risks were technical (can a model describe a diagram correctly?) and user-related (do students want this?). Building small and testing each risk first was cheaper than building everything and finding out at the end.

## 3. Architecture

```
lecture.pdf
  → run.py: page images (pdftoppm) + slide text (pdftotext)
  → describe.py: 1 vision-model call per slide → JSON {overview, parts, relationships, math[LaTeX], tables}
       (cached in out/<pdf>/descriptions/)
  → build_html.py: one accessible HTML page (headings, MathML, tables, settings)
  → runs.csv: time, tokens, cost
Planned:
  → ask.py (P1): question about slide N → answer from that slide's image and description only
  → braille.py (P2): description text → liblouis → .brf braille file per lecture
```

It is a fixed pipeline with one model call per slide. It is not an agent.

## 4. Requirement to feature mapping

| Requirement | Engineering requirement (`docs/design-rationale.md`) | Feature | Status |
|---|---|---|---|
| R1 understand the visual | ERQ1 three layers; ERQ2 no colour-only meaning; ERQ3 formulas as LaTeX/MathML; ERQ4 table values | Layered description, MathML, tables, settings | Built, measured on AI2D and ChartQA |
| R2 follow-up questions | ERQ11 (was stretch only) | "Ask about this slide" box | Only in the simulation. To build for P1 |
| R3 correct braille | ERQ12 (was out of scope) | Braille file (.brf) from the description, via liblouis | To build a minimum for P2 |

## 5. Test method and metrics

Fixed before testing in `docs/impact-criteria-and-release.md` (still marked DRAFT):

- **M1 accuracy** on 20 lecture slides with reference key facts. **Not done yet.** What exists instead is the AI2D/ChartQA check (50 items each, one run, same model family describes and answers, which may flatter the result).
- **M2 comprehension** with blind or low vision participants. **Not done. 0 participants.** The file's own rule says M2 is "not met" and the January SAS study is the plan.
- **M3 time:** ≤ 10 minutes per lecture. Met on the logged runs (under 2 minutes for 98 slides).
- **M4 cost:** ≤ CAD $2 per 50-slide lecture. **Not reported**, because the Gemini price is unset. Token counts are logged. To fix: set `SPLASH_PRICE_IN/OUT` from Google's price page and recompute from `runs.csv`.
- **Q1 quality** (axe-core, VoiceOver/NVDA manual run). Not recorded in the repo.
- **For P2 (new):** translate a set of descriptions with liblouis and back-translate them. Check that numbers and labels survive. This checks the tool, not whether braille readers find it correct. No braille reader has checked it.

## 6. Build plan to Sunday Dec 20, night

| When | What | Done when |
|---|---|---|
| Thu Dec 17, 11–6 | **P1 R2:** `ask.py`, a small local server (Python standard library). The HTML gets one labelled text box and button per slide: "Ask about this slide". The answer call reuses the prompt already in `simulate.py`: answer only from this slide, plain words, no colour-only meaning. The answer is put in an `aria-live` region so the screen reader reads it | One question on CS231n slide 22 answered, and read out by VoiceOver |
| Thu Dec 17 | Optional "Read aloud" button using the browser's `speechSynthesis`, for the room demo only | Works in Chrome |
| Fri Dec 18, 11–6 | Fix the known R1 weakness: add to the prompt "state the order of stages" and "name colours as well as meaning". Re-run `evaluate.py` on the same 50+50 items | New numbers saved next to the old ones. Report both, even if worse |
| Fri Dec 18 | Set the Gemini price and fill the cost column (M4) | Cost per lecture in `runs.csv` |
| Sat Dec 19 | **P2 R3:** `brew install liblouis`. `braille.py` takes the descriptions JSON and writes one `.brf` file per lecture using `lou_translate` with the UEB grade 2 table (`en-ueb-g2.ctb`). Math: LaTeX is kept as text in this minimum version. Nemeth or UEB math through MathCAT is a stretch goal only if time allows | `.brf` file for CS231n slides 22, 23, 52, and a back-translation check |
| Sat Dec 19 | Check P2 with a braille viewer (show the braille as Unicode braille on screen for the room) | Readable on screen |
| Sun Dec 20 | Freeze. Record a backup video of both demos. No new features after 6 pm | Video saved, demo runs from cached descriptions offline |

Risks: the API is down or slow in the room → run from cached descriptions (`out/`), which costs nothing and needs no network. liblouis install fails → show the P2 design and a hand-run `lou_translate` example, and say plainly it is not integrated.

## 7. Demo script (about 6 minutes, Abhinav drives)

1. Open a real lecture PDF (CS231n lecture 2). Turn on VoiceOver. Show that slide 22's diagram reads as "image" or nothing. (30 s)
2. Run `python3 run.py lecture.pdf --pages 20-25`. Show the time it took. (60 s)
3. Open the HTML. Navigate by heading to slide 22 with VoiceOver. Let it read the overview, parts and relationships. (90 s)
4. **P1 R2:** type a follow-up question, for example "What comes after the first layer?" Let VoiceOver read the answer. (60 s)
5. **P2 R3:** run `braille.py` on the same slides. Show the `.brf` file as braille cells on screen. Say clearly that no braille reader has checked it yet. (60 s)
6. Show `results/eval/summary.md`: 90% and 88%, and the 3 failure types. (30 s)

## 8. Cost

- **API:** token counts logged in `runs.csv`; price not set, so the dollar cost is not known yet. Do not quote a number until it is.
- **People:** hours should come from `docs/daily-log.md` at the stated student rate (CAD $25/h). The log is mostly empty, so there is no cost sheet yet.
- **Free resources:** pandoc, poppler, liblouis (LGPL), the SAS advisor's time for the interview.

## 9. Limits (say these out loud)

- No blind or low vision person has used the prototype. Nothing here shows impact (M2).
- The 90% and 88% are on textbook diagrams and web charts, 50 items each, one run, same model family on both sides.
- R2 and R3 are new in this round and untested with users.
- R3 is the least confirmed requirement. We have not found a Monarch or braille display user to check the output.
- The persona simulation is AI playing students. It is not user evidence.
