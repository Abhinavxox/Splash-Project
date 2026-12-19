---
title: "Reflective report DRAFT: Khemraj Adhikari (ER1, ER2, ER3, Final)"
---

**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

Every `[confirm: ...]` must be resolved by Khemraj. Anything that is not true for him must be changed. Sources are repo files; hours are not included because the register's numbers are estimates (`docs/MOCKUP-hours-and-cost-register.md`): [member to enter real hours, same as the cost register]. The reading section was rebuilt from `docs/research/reading-notes/khemraj.md`, which was prepared with Claude from abstracts and introductions and which Khemraj must check against each paper.

# 1. My roles (from `docs/team-charter.md`)

- Research with all four members ("thinking caps on" throughout), and reading papers, split equally.
- Finding and trying existing tools, companies and models built for blind students (with Aakriti).
- Built the YouTube / input-formats prototype (P-B) using Claude (`prototypes/PB-input-formats/`).
- Not mine per the charter: contacting people and the survey (Abhinav, Shrijana). Earlier scaffolds gave me a contacts list and outreach log; the charter does not, so [confirm: whether I did any of it].
- Other tasks named for me in other files are marked "proposed" or "to confirm" there: SAS interview summary (`week-05.md` gap table), scope limits and risks (`week-06.md`), cost and load model (`week-07.md`), measuring M1, M3, M4 and Q1 by Nov 30 (`docs/impact-criteria-and-release.md`), scaling strategy. [confirm: which I actually did]

# 2. My reading division: 29 papers (`docs/paper-reading-division.md`, #88-116)

Full entries for every paper (authors, venue, participants, findings, strength) are in `docs/research/reading-notes/khemraj.md`. Depth of reading: 9 papers from the PDF (abstract, introduction, conclusion), 19 from the abstract only, 1 (#116) with no abstract available and one web section read. I must read the 19 abstract-only papers in full before quoting numbers from them.

**What kinds of papers.** 17 user studies, 2 interview studies, 4 survey studies, 2 benchmark or dataset papers, 2 literature reviews, 1 case study, 1 position paper. 20 of them report people: 646 participants in total, 547 of them blind, low vision or screen-reader users. 14 are strong, 13 medium, 2 weak by the team's definitions.

**Findings I can use (with paper numbers).**
- The problem is measured: 2.4% of scientific PDFs fully accessible in 2010-2019 (#110) and under 3.2% in 2014-2023, getting worse since 2019 (#109); screen-reader users extract 61.48% less accurately and take 210.96% longer on web charts (#101); WCAG covers only 50.4% of the problems blind users meet (#107).
- For R2, what BLV users ask about charts is documented (#97, 24 users, 979 queries), and a question-answering pipeline answered 82.50% of queries well (#95).
- Against our current Ask: in #95 a vision model alone scored far lower (27.96% "Very Good") than a pipeline using the chart's structured data; our Ask uses the slide image and description only. Also #91 (a wrong AI caption was not fixed by conversation) and #96 (blind users preferred factually correct summaries).
- Ask should say "not in the slide" instead of guessing (#89, #106).
- None of my 29 papers tests braille output (R3), and none tests lecture slides; the median group of participants with disabilities in the field is 13 (#108), against 3 to 5 in our plan.

Bearing on us is my inference, not the papers' claim. [confirm: what I would add after reading the other 19 in full.]

# 3. Per milestone

Periods follow the team weeks in the README of this folder (ER1 weeks 1-4, ER2 weeks 5-6, ER3 weeks 7-9, Final week 10 and defense prep). [confirm: the exact period each report covered]

## ER1 (weeks 1-4): which problem is real

- **Assumption before.** The GPU scaling idea had a real problem behind it. Evidence against: professor and GA feedback, `decisions-log.md` Oct 7. [confirm: my own view then]
- **Evidence.** Reading share split equally four ways (`weekly-log/week-04.md`, `docs/team-charter.md`); existing-tools notes (`research/candidates/07-current-solutions.md`, covering Adobe Auto-Tag, Equidox, CommonLook, Mathpix, MathCAT, liblouis, Olli, NVDA and others). [confirm: which entries I wrote]
- **Alternatives and choice.** Keep a narrowed GPU idea, or pick a new problem; the team compared six ideas and most were already solved by existing apps (`decisions-log.md`, Oct 10-18). I [confirm: what I argued for].
- **Expected vs outcome.** I expected existing tools to cover the gap [confirm]. The log says they "solve pieces separately and mostly for papers or charts" (Oct 24-25). Tools tested left manual work: alt text, complex tables, reading order.
- **What changed.** A tool landscape is evidence for a gap only when each tool's limit is stated with a source. [confirm]
- **Competency.** Finding and analysing technical information (B.1): `research/candidates/07-current-solutions.md` and `docs/research/reading-notes/khemraj.md`.

## ER2 (weeks 5-6): who we build for and what is out

- **Assumption before.** [confirm: what I expected from the SAS interview; the log does not record it.] What the log shows: the main users became SAS staff and supporters, with independent students secondary (`week-05.md`). The interview summary was listed as a gap with me as owner [confirm: whether I wrote it].
- **Evidence.** The scope in `week-06.md`: PDFs, papers, YouTube; books dropped.
- **Alternatives and choice.** More input types versus doing PDFs well. We kept papers and YouTube as "Should", which is why I built P-B later. [confirm: my view then]
- **Expected vs outcome.** A critic note in `week-06.md` says YouTube was not supported and papers were untested at that point, a risk of overclaiming.
- **What changed.** Scope is claimed only as far as a prototype proves it, which set up P-B.
- **Competency.** Arbitrating under constraints (D.1): `week-06.md` scope, R5.

## ER3 (weeks 7-9): P-B, measured

- **Assumption before.** Video would be too expensive and papers would work like slides. Week 7 gave formulas only; numbers were due in week 8 (`week-07.md`).
- **Evidence (`prototypes/PB-input-formats/DESIGN.md`, `metrics.jsonl`, `costs.json`).** Model gemini-3.6-flash, one 12-page paper, one math slide and one 7:57 YouTube video, one run per setting. Frames plus captions used about 995 input tokens per minute (about $0.08 per hour at the 2026 price); the whole video at low resolution about 3,971 per minute ($0.21); by YouTube URL 5,472 ($0.27); per-part high resolution 15,840 ($0.75). Hour figures are projections from one video.
- **Alternatives and choice.** Four video methods; frames plus captions came out cheapest (`week-08-09.md`: about 4 times cheaper than the whole video), with the caveat that quality between methods was compared only by reading a few sections. Paper pages were picked by an ink heuristic that needs no API call. [confirm: that I made this choice; `DESIGN.md` records the numbers, not a named decision.]
- **Expected vs outcome.** A heuristic false positive (page 11) and a defect: ResNet page 3 equations in text were missed (has_visual false). The config-level resolution setting did not change tokens; only the per-part setting did. Measured 66 tokens per second against about 100 in Google's docs; we did not find out why. Prices double on Jan 1, 2027.
- **What changed.** One cost number is really a menu, so I quoted both prices and marked projections as projections.
- **Competency.** Evaluating technical consequences (C.1): `DESIGN.md` cost table, `metrics.jsonl`.

## Final (week 10 and defense prep)

- **Assumption before.** Papers and YouTube would work in the product. The week 10 log says paper pages with figures or equations (fixing the miss) and YouTube frames plus captions went into `prototype/inputs.py`, and a live YouTube run worked end to end with one frame left flagged after two rounds. [confirm: who built this and my part]
- **Alternatives and choice.** Report each option's cost against M4, at most CAD $2 per 50-slide lecture (`docs/impact-criteria-and-release.md`). Whole-lecture cost with checking was $2.76-2.85 per 50 slides (`weekly-report-weeks1-11.md`), above it; that report does not state the currency, so [confirm: whether it is CAD or USD before comparing].
- **Expected vs outcome.** No blind user had used any prototype or the product (week-08-09 critic notes), so I cannot claim it helps students, only that it ran and what it cost.
- **What changed.** A threshold is met or missed per option, so state both. [confirm: M3/M4 or other final tasks I did]
- **Competency.** Reports and presentations (F.1): limits stated beside results in `DESIGN.md` ("What it proves and does not").

# 4. Competencies with artifacts

| Competency | LO | Artifact | Why it shows this |
|---|---|---|---|
| Finding and analysing technical information | B.1 | `docs/research/reading-notes/khemraj.md` (29 papers); `research/candidates/07-current-solutions.md` [confirm my share] | Read for claims, numbers and limits; marked what was only an abstract |
| Design and analysis of a pipeline | C.1 | `prototypes/PB-input-formats/DESIGN.md` (flow per format, cost table) | Designed three input paths and measured tokens and cost for each |
| Specifications to requirements | D.1 | R5 in `week-06.md`; "Done when" line in `DESIGN.md` | Turned "accept papers and YouTube" into a testable done condition |
| Reports and presentations | F.1 | `DESIGN.md` limits section | Said what was not proven, beside the results |
| Recent developments | I.1 | P-B built with Claude and Gemini, checked against `metrics.jsonl`; reading notes on 2023-2025 papers | New API features and recent research learned from docs and runs |

# 5. If I were an employee: salary I would ask

**Proposed ask: CAD $95,000 per year** [member to set his own figure]. A round number, set against a junior-to-mid role in multimodal AI or accessibility engineering; [confirm: a source, such as Job Bank wage data, before quoting it].

Why, tied to what I actually did:

- **Multimodal pipeline work.** I built P-B, which takes a paper, a math page and a video to structured descriptions and accessible HTML (`prototypes/PB-input-formats/`).
- **Token and cost measurement.** I measured tokens per page and per minute across four video methods and turned them into dated prices, noting what was a projection (`metrics.jsonl`, `costs.json`).
- **Tool and market research.** I surveyed existing tools and their limits with sources (`research/candidates/07-current-solutions.md`) [confirm my share], and read 29 papers (9 from the full PDF, 19 as abstracts, 1 partly) into structured notes (`docs/research/reading-notes/khemraj.md`).
- **Honest reporting.** I stated defects (missed equations, false-positive page) and what the work does not prove.

Not claimed: user testing with blind users, production deployment, or lead responsibility. A raise above this would need those.

# 6. AI use

Claude was used to build and run P-B and to draft this scaffold. I checked P-B against `metrics.jsonl` and `costs.json`; this document I must check against the PDFs and files myself. Team disclosure: `docs/ai-use-disclosure.md` (my row is empty): [confirm: tools, purpose, how I checked].

# 7. What I still do not understand

Why the measured tokens per second of video (66) were below the stated 100. Whether frames plus captions loses information that the whole video keeps. What the 19 papers I read only as abstracts say in full, and why a vision model alone did so much worse than structured data in #95. [confirm]
