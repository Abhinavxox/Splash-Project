---
title: "Reflective report DRAFT: Khemraj Adhikari (ER1, ER2, ER3, Final)"
---

**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

Every `[confirm: ...]` must be resolved by Khemraj. Anything that is not true for him must be changed. Sources are repo files; hours are not included because the register's numbers are estimates (`docs/MOCKUP-hours-and-cost-register.md`): [member to enter real hours, same as the cost register].

# 1. My roles (from `docs/team-charter.md`)

- Research with all four members ("thinking caps on" throughout), and reading papers, split equally.
- Finding and trying existing tools, companies and models built for blind students (with Aakriti).
- Built the YouTube / input-formats prototype (P-B) using Claude (`prototypes/PB-input-formats/`).
- Not mine per the charter: contacting people and the survey (Abhinav, Shrijana). Earlier scaffolds gave me a contacts list and outreach log; the charter does not, so [confirm: whether I did any of it].
- Other tasks named for me in other files (SAS interview summary, scope limits and risks, cost and load model, M3/M4, scaling strategy) are marked "proposed" or "to confirm" there: [confirm: which I actually did].

# 2. My reading division: 29 papers (`docs/paper-reading-division.md`, #88-116)

Read here means I opened the PDF and read its abstract, method summary and conclusion. "Bearing on us" is my inference, not the paper's claim.

## Read (9 of 29)

**88. TADA: Making Node-link Diagrams Accessible to Blind and Low-Vision People (2023).** The authors interviewed 15 people about diagram challenges, then built a tablet system that uses touch, musical tones and speech, and evaluated it with 25 participants. They describe a "ladder of diagram access", from not knowing a diagram exists to using it better than text. Bearing on us: diagrams need their own treatment, and not knowing a diagram is there is a barrier before description quality.

**89. VizWiz Grand Challenge: Answering Visual Questions from Blind People (2018).** A dataset of over 31,000 questions, each a photo plus a spoken question from a blind person, with 10 crowd answers. Images are often poor quality, questions are conversational, and 28.63% of questions were not answerable. Bearing on us: real follow-up questions are conversational and some cannot be answered, which fits our Ask feature refusing when the slide lacks the answer (R2).

**95. VizAbility: Enhancing Chart Accessibility with LLM-based Conversational Interaction (2023, UIST 2024).** Keyboard chart navigation plus natural-language questions, answered by a language-model pipeline using chart data, navigation context and web knowledge. Query classification accuracy was 87.39%; human raters scored 82.50% of responses Good or Very Good, against much lower for GPT-4V on the same data. A usability study had six blind or low-vision participants. Bearing on us: supports answering follow-ups from the chart's own data (R2), and shows accuracy must be reported openly.

**96. SeeChart (2023).** Interviewed 15 blind users, then built a tool that turns web charts into summaries plus keyboard and voice exploration; 14 blind participants evaluated it. Participants were more accurate with its template-based summaries (94.79%) than with human-written ones (88.54%). The authors chose templates over neural text generation because neural models can hallucinate and participants preferred factually correct insights. Bearing on us: the same trade-off as our accuracy-first requirement (N1).

**98. When Refreshable Tactile Displays Meet Conversational Agents (2024).** A Wizard-of-Oz study with 11 blind or low-vision participants using line charts, bar charts and maps. They identified nine interaction patterns, and participants strongly preferred touch plus speech over either alone. Bearing on us: supports pairing braille or tactile output with questions and answers (R2, R3).

**103. Umwelt (2024).** An authoring environment where visualisation, sonification and text description are equal views of one data model; tested with five blind or low-vision expert users, who found the views gave complementary overview and detail. Bearing on us: one source feeding several outputs resembles our one description feeding HTML, braille and narration.

**109. Uncovering the New Accessibility Crisis in Scholarly PDFs (2024).** Analysed 20,000 PDFs (2014-2023) on six criteria: under 3.2% met all, 74.9% met none, and compliance dropped after 2019, mainly in open-access papers. Bearing on us: matches our own PDF scan; the problem for research papers is getting worse, not better.

**110. Improving the Accessibility of Scientific Documents (2021).** Assessed 11,397 PDFs (2010-2019): only 2.4% met all criteria. Built SciA11y, which turns PDFs into accessible HTML; 87% of renders had no or minor readability issues, and every user in a qualitative study said they would likely use it. Bearing on us: an existing tool for papers, and evidence that accessible HTML is a sound output (our Oct 25 decision).

**112. Towards More Accessible Scientific PDFs (2025).** An eight-step remediation process (PAVE 2.0) with alt text for formulas, tested with 19 people against Adobe Acrobat Pro: tag scores rose from 42.0% to 80.1% (experienced) and 39.2% to 75.2% (novice). Bearing on us: formulas are the hard part of papers; relevant to P-B missing equations written inside paper text.

## Not read in this draft: [member to add] (20 of 29)

Not downloaded; links in the reading folder. Template per paper: claim, evidence, relevance.

| # | Paper | Year |
|---|---|---|
| 90 | VizWiz (Bigham et al.) | 2010 |
| 91 | Toward Scalable Social Alt Text | 2017 |
| 92 | "Siri Talks at You" | 2018 |
| 93 | "Accessibility Came by Accident" | 2018 |
| 94 | Reading Between the Guidelines | 2019 |
| 97 | Exploring Chart Question Answering for Blind and Low Vision Users | 2023 |
| 99 | Rich Screen Reader Experiences for Accessible Data Visualization | 2022 |
| 100 | Accessible Visualization: Design Space, Opportunities, and Challenges | 2021 |
| 101 | Understanding Screen-Reader Users' Experiences with Online Data Visualizations | 2021 |
| 102 | VoxLens | 2022 |
| 104 | Accessibility of Data Visualizations on the Web for Screen Reader Users (COVID-19) | 2023 |
| 105 | What Frustrates Screen Reader Users on the Web | 2007 |
| 106 | The Effects of "Not Knowing What You Don't Know" on Web Accessibility | 2017 |
| 107 | Guidelines are only half of the story | 2012 |
| 108 | What Do We Mean by "Accessibility Research"? | 2021 |
| 111 | Mathematical Content Browsing for Print-disabled Readers | 2023 |
| 113 | Access8Math-NavMatBR (Guedes et al.) | [year: check on page] |
| 114 | Students with disabilities in higher education: tactile solutions (Petrie, Power, Swallow) | 2009 |
| 115 | Alternate Format Production Service in Nova Scotia (Stenstrom) | 2007 |
| 116 | Access to Academic Materials for Post-Secondary Students with Print Disabilities (NEADS) | [year not stated] |

## Synthesis (from the nine read)

Three things recur. First, the inaccessibility of scientific PDFs is measured and large (2.4% in 2010-2019, under 3.2% in 2014-2023), which supports R5 (papers). Second, systems that let blind users ask questions or explore charts (VizAbility, SeeChart, the tactile study) found value in combining modes, but also reported hallucination and accuracy limits, which supports putting accuracy first. Third, the studies used 5 to 25 blind or low-vision participants, so evidence is small-scale; none of our prototypes had a blind user either. [confirm: what I would add after reading the other 20.]

# 3. Per milestone

Periods follow the team weeks in the README of this folder (ER1 weeks 1-4, ER2 weeks 5-6, ER3 weeks 7-9, Final week 10 and defense prep). [confirm: the exact period each report covered]

## ER1 (weeks 1-4): which problem is real

- **Assumption before.** The GPU scaling idea had a real problem behind it. Evidence against: professor and GA feedback, `decisions-log.md` Oct 7. [confirm: my own view then]
- **Evidence.** Reading share split four ways (`weekly-log/week-04.md`); existing-tools notes (`research/candidates/07-current-solutions.md`, covering Adobe Auto-Tag, Equidox, CommonLook, Mathpix, MathCAT, liblouis, Olli, NVDA and others). [confirm: which entries I wrote]
- **Alternatives and choice.** Keep a narrowed GPU idea, or pick a new problem; the team compared six ideas and most were already solved by existing apps (`decisions-log.md`, Oct 10-18). I [confirm: what I argued for].
- **Expected vs outcome.** I expected existing tools to cover the gap [confirm]. The log says they "solve pieces separately and mostly for papers or charts" (Oct 24-25). Tools tested left manual work: alt text, complex tables, reading order.
- **What changed.** A tool landscape is evidence for a gap only when each tool's limit is stated with a source. [confirm]
- **Competency.** Judging literature critically (B.1) and finding technical information: `research/candidates/07-current-solutions.md`, the 9 papers above.

## ER2 (weeks 5-6): who we build for and what is out

- **Assumption before.** The SAS interview would settle the design. Instead the main users became SAS staff and supporters, with students secondary (`week-05.md`). [confirm: my part, including any interview summary]
- **Evidence.** The scope in `week-06.md`: PDFs, papers, YouTube; books dropped.
- **Alternatives and choice.** More input types versus doing PDFs well. We kept papers and YouTube as "Should", which is why I built P-B later. [confirm: my view then]
- **Expected vs outcome.** The week 6 log itself says YouTube was not supported and papers were untested at that point (week-06.md note), a risk of overclaiming.
- **What changed.** Scope is claimed only as far as a prototype proves it, which set up P-B.
- **Competency.** Arbitrating under constraints (D.1): `week-06.md` scope, R5.

## ER3 (weeks 7-9): P-B, measured

- **Assumption before.** Video would be too expensive and papers would work like slides. Week 7 gave formulas only; numbers were due in week 8 (`week-07.md`).
- **Evidence (`prototypes/PB-input-formats/DESIGN.md`, `metrics.jsonl`, `costs.json`).** Model gemini-3.6-flash, one 12-page paper, one math slide and one 7:57 YouTube video, one run per setting. Frames plus captions used about 995 input tokens per minute (about $0.08 per hour at the 2026 price); the whole video at low resolution about 3,971 per minute ($0.21); by YouTube URL 5,472 ($0.27); per-part high resolution 15,840 ($0.75). Hour figures are projections from one video.
- **Alternatives and choice.** Four video methods; I picked frames plus captions as cheapest, with the caveat that quality between methods was compared only by reading a few sections. Paper pages were picked by an ink heuristic that needs no API call.
- **Expected vs outcome.** A heuristic false positive (page 11) and a defect: ResNet page 3 equations in text were missed (has_visual false). The config-level resolution setting did not change tokens; only the per-part setting did. Measured 66 tokens per second against about 100 in Google's docs; we did not find out why. Prices double on Jan 1, 2027.
- **What changed.** One cost number is really a menu, so I quoted both prices and marked projections as projections.
- **Competency.** Evaluating technical consequences (C.1): `DESIGN.md` cost table, `metrics.jsonl`.

## Final (week 10 and defense prep)

- **Assumption before.** Papers and YouTube would work in the product. The week 10 log says paper pages with figures or equations (fixing the miss) and YouTube frames plus captions went into `prototype/inputs.py`, and a live YouTube run worked end to end with one frame left flagged after two rounds. [confirm: who built this and my part]
- **Alternatives and choice.** Report each option's cost against the CAD $2 target. Whole-lecture cost with checking was $2.76-2.85 per 50 slides, above it (`weekly-report-weeks1-11.md`).
- **Expected vs outcome.** No blind user had used any prototype or the product (week-08-09 critic notes), so I cannot claim it helps students, only that it ran and what it cost.
- **What changed.** A threshold is met or missed per option, so state both. [confirm: M3/M4 or other final tasks I did]
- **Competency.** Professionalism (G.1): limits stated beside results in `DESIGN.md` ("What it proves and does not").

# 4. Competencies with artifacts

| Competency | LO | Artifact | Why it shows this |
|---|---|---|---|
| Judging literature critically | B.1 | 9 papers read above; `research/candidates/07-current-solutions.md` [confirm] | Read for claims and limits |
| Evaluating technical consequences | C.1 | `prototypes/PB-input-formats/DESIGN.md`, `costs.json` | Tokens and cost per input type |
| Arbitrating under constraints | D.1 | P-B method choice; week-06.md scope | Chose cheapest method, stated the risk |
| Learning autonomously | B.1 | P-B built with Claude, checked against `metrics.jsonl` | New API features learned from docs and runs |
| Professionalism | G.1 | `DESIGN.md` limits section | Said what was not proven |

# 5. If I were an employee: salary I would ask

**Proposed ask: CAD $95,000 per year** [member to set his own figure]. A round number, set against a junior-to-mid role in multimodal AI or accessibility engineering; [confirm: a source, such as Job Bank wage data, before quoting it].

Why, tied to what I actually did:

- **Multimodal pipeline work.** I built P-B, which takes a paper, a math page and a video to structured descriptions and accessible HTML (`prototypes/PB-input-formats/`).
- **Token and cost measurement.** I measured tokens per page and per minute across four video methods and turned them into dated prices, noting what was a projection (`metrics.jsonl`, `costs.json`).
- **Tool and market research.** I surveyed existing tools and their limits with sources (`research/candidates/07-current-solutions.md`) [confirm my share], and read nine papers closely.
- **Honest reporting.** I stated defects (missed equations, false-positive page) and what the work does not prove.

Not claimed: user testing with blind users, production deployment, or lead responsibility. A raise above this would need those.

# 6. AI use

Claude was used to build and run P-B and to draft this scaffold. I checked P-B against `metrics.jsonl` and `costs.json`; this document I must check against the PDFs and files myself. Team disclosure: `docs/ai-use-disclosure.md` (my row is empty): [confirm: tools, purpose, how I checked].

# 7. What I still do not understand

Why the measured tokens per second of video (66) were below the stated 100. Whether frames plus captions loses information that the whole video keeps. How the other 20 papers change any of the above. [confirm]
