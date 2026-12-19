**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

# Reflective report: Aakriti Mainali, ER1, ER2, ER3 and Final (one combined document)

Draft built on Dec 19, 2026 from the repo logs and the four papers that were available as PDFs. Every `[confirm: ...]` marker needs a true answer from Aakriti. Nothing here is a quote from her, and no hours are logged. Hours point to `docs/MOCKUP-hours-and-cost-register.md`, whose numbers are estimates.

## My role (team-charter.md, confirmed by the lead)

- Research with all four of us, including the paper reading split.
- Finding and trying existing tools, companies and models built for blind students, together with Khemraj.
- Solely responsible for testing and reviewing the pipeline and its numbers (the test bed and its accuracy results).

[confirm: which tools and companies I personally tried, and what I recorded; the logs name the APH Monarch and AI read-aloud tools but do not say who tried what.]

## Part 1. My reading: 30 assigned papers (`docs/paper-reading-division.md`)

Theme: accessible math, braille codes, translation and displays, tactile graphics (R3 and R1). Four PDFs were in my folder and I could read them. The other 26 were not downloaded and are listed with "not read in this draft: [member to add]". The draft says only what each paper says; it makes no claim about the 26.

### Papers read (4 of 30)

**#62 Nougat: Neural Optical Understanding for Academic Documents (2023).** Blecher et al., Meta AI. A Visual Transformer reads an image of a page and writes markup, so equations survive. The paper says PDFs lose the meaning of math, and that line-by-line OCR such as Tesseract treats superscripts and subscripts like ordinary text. Its own limits: the model sometimes falls into a repeating loop, it was trained mostly on English, and it skipped or hallucinated numbers in bibliographies. Bearing on us: it shows both why math is hard for screen readers and that a model reading math can invent text, which is the reason we tested accuracy rather than trusting the output. No blind users were involved. [confirm: whether I judged it relevant to R3 or R1.]

**#63 Image-to-Markup Generation with Coarse-to-Fine Attention (2016).** Deng et al. An attention model converts an image of an equation to LaTeX, trained on the im2latex-100k dataset they released. They judge output by rendering the LaTeX and comparing it with the original image, and report more than 75% exact image match on their real-world test set. They say the older InftyReader did well on text accuracy but poorly on exact image match. Bearing on us: our test bed uses im2latex-100k equations (`prototypes/testbed/RESULTS.md`), and our string-based LaTeX rule matched 0 of 20 equations because the answers differed only in markup. This paper's render-and-compare idea is the fix we listed for a v2 test bed. No blind users involved.

**#73 Pixelated Interactions: Pixel Art for Graphical Primitives on a Tactile Display (2023).** Bhatnagar et al. Eight braille-literate adults with visual impairments (all new to pin-array displays) read basic shapes made with Pixel Art guidelines on a pin-array prototype called Tacilia. Shapes were comprehensible and read with accuracy comparable to raised-line graphics, but reading took longer; curves were harder. Bearing on us: our braille output is a BRF file plus plain tactile PNGs for the Monarch's Tactile Viewer, and this paper supports keeping tactile images to simple shapes. Eight people and a research prototype is a small base, so it is medium evidence.

**#74 Refreshable Tactile Displays for Accessible Data Visualisation (2024).** Holloway et al. A short perspective paper that collects the views of four groups: blind touch readers, vision specialist teachers, accessible-format producers and assistive technology providers. A teacher says delays in producing hard-copy tactile graphics keep students from reading at the same time as peers; producers say simplifying a diagram for touch is the hard part; the authors say refreshable displays (such as the DotPad and the Monarch, 2,400 to 3,840 pins) are heavy and expensive, so school and workplace use will come first. Bearing on us: it supports H2 (material arrives late) and our choice of the Monarch as a target. It is stakeholder opinion, not a measured study.

### Papers not read in this draft: [member to add]

Accessible math (R1, R3):
- #58 MathPlayer (2005)
- #59 Towards making mathematics a first class citizen in general screen readers (2014)
- #60 Spoken Mathematics Using Prosody, Earcons and Spearcons (2010)
- #61 Access to Mathematics for Visually Disabled Students Through Multimodal Interaction (1997)
- #64 Evaluation of the Effectiveness of a Tablet Computer Application (App) in Helping Students with Visual Impairments Solve Mathematics Problems (2018)
- #65 An Examination of 40 Years of Mathematics Education among Norwegian Braille-Reading Students (2012)

Braille: math codes, translation, displays (R3):
- #66 Canonical MathML to Simplify Conversion of MathML to Braille Mathematical Notations (2006)
- #67 SBT: A Translator from Spanish Mathematical Braille to MathML (2006)
- #68 math2braille: Opening Access to Mathematics (2004)
- #69 Refreshing Refreshable Braille Displays (2015)
- #70 Designing Media for Visually-Impaired Users of Refreshable Touch Displays: Possibilities and Pitfalls (2015)
- #71 The Impact of Braille Reading Skills on Employment, Income, Education, and Reading Habits (1996)
- #72 Preferences and Opinions of Braille Users on the Development of a Multiline Braille Display (2025)
- #75 Braille and Tactile Graphics: Youths with Visual Impairments Share Their Experiences (2015)

Tactile graphics (R1, R3):
- #76 Automating tactile graphics translation (2005)
- #77 Automated tactile graphics translation (2007)
- #78 A Systematic Literature Review on the Automatic Creation of Tactile Graphics for the Blind and Visually Impaired (2021)
- #79 Consistency of a Tactile Pattern Set (2017)
- #80 Collaborative Creation of Digital Tactile Graphics (2015)
- #81 Analysis of Tactile Chart Design (2017)
- #82 VizTouch (2012)
- #83 GraVVITAS: Generic Multi-touch Presentation of Accessible Graphics (2011)
- #84 Accessible Maps for the Blind (2018)
- #85 Tickers and Talker (2016)
- #86 LucentMaps (2016)
- #87 Quality, Importance, and Instruction: The Perspectives of Teachers of Students with Visual Impairments on Graphics Use by Students (2014)

Links for all 26 are in the zip's `00_NOT_DOWNLOADED_open_these_links.txt` (Leddy Library login). [member to add: a template block for each in `research/papers/aakriti.md`, committed from my own account, saying "full text", "abstract only" or "no access".]

### Synthesis (from the four read only)

Across these four, the math side says conversion from page images to math markup is possible but can invent or drop content, so it needs checking (Nougat, Deng). The tactile side says simple shapes work on pin-array displays and that late tactile graphics are a real problem (Bhatnagar, Holloway). Evidence against our hypothesis: none of the four tested an AI describing slides, and the two tactile papers worked with small samples or stakeholder opinion, so they do not show that our BRF and tactile output helps a student. [confirm: a finding from the 26 unread papers that goes against R3, per the reading template's last instruction.]

## Part 2. Reflection by milestone

The ER periods follow team weeks (ER1 weeks 1-4, ER2 weeks 5-6, ER3 weeks 7-9, Final week 10 and defense prep). [confirm: the exact periods I reported on.]

### ER1 (weeks 1-4)

- **Believed:** the problem was real because published studies said so, but nobody local had confirmed it (member-briefs/aakriti.md; week-04.md). [confirm]
- **Evidence:** week 4 found that most blind and low vision adults use screen readers while far fewer use braille hardware: refreshable display 23.1%, notetaker 17.8% (AFB survey, week-04.md). The team also learned about the APH Monarch and AI read-aloud tools.
- **Alternatives and choice:** read my share of the sources only, or also draft interview questions early. [confirm: which I did.]
- **Expected vs outcome:** I expected the sources to agree; they agreed that graphics are the main barrier, but low braille hardware use pointed attention to screen-reader text. [confirm]
- **What changed:** one source is a claim, two that agree are a pattern, none local is still a hypothesis. Next decision: record which hypothesis (H1 to H11) each source supports or opposes.
- **Competencies:** judging literature critically (B.1), justifying through literature. Artifact: `research/summaries/aakriti-hypotheses.md` [confirm it exists and is committed by me; the register marks it as unconfirmed].

### ER2 (weeks 5-6)

- **Believed:** accuracy was the main quality, because a wrong explanation teaches something false (week-06.md). [confirm]
- **Evidence:** week 6 requirements R1 to R5, and the stakeholder table; the thresholds were at least 80% of key facts and at least 90% of slides with no critical error (impact-criteria-and-release.md, M1).
- **Alternatives and choice:** accuracy as a benchmark score, as key facts recalled from real slides, or as no critical error. The team kept key facts plus critical errors. [confirm: my part in that choice; the week 6 file lists my role as "proposed".]
- **Expected vs outcome:** I expected one number to be enough. It was not: accuracy needed a threshold and a way to measure it before any result was claimed.
- **What changed:** a requirement without a test is a wish. Next decision: give every R and N item a check.
- **Competencies:** reasoning across disciplines (D.1), formal modelling (C.1). Artifacts: week-06.md requirements table, impact-criteria-and-release.md. `docs/requirements.md` is planned, not yet in the repo.

### ER3 (weeks 7-9)

- **Believed:** the accuracy loop might agree with itself, since the checker is from the same model family (week-08-09.md critic note 2). [confirm]
- **Evidence:** the P-D prototype injected 3 errors per slide (a wrong number, a wrong label, an invented claim). It caught 9 of 9, had 0 false alarms on 59 original claims, and the rewrite fixed all after one round. Limits recorded: blunt synthetic errors, one run, and a rewrite on slide 52 that added colour words nobody checked.
- **Alternatives and choice:** test with real slide errors or inject known ones. The team injected known ones, because they give controls. [confirm my part.]
- **Expected vs outcome:** I expected the checker to miss some; it missed none on this easy case, which proves little.
- **What changed:** synthetic errors prove the loop works only in the easy case; the real test needs real slides with key facts written by a person.
- **Trade-off:** the loop added $2.56 to $8.13 per 50 slides on top of $0.34 to $0.43, against accuracy first. [confirm what I argued.]
- **Competencies:** scientific method (A.1), evaluating technical consequences (C.1). Artifacts: `prototypes/PD-accuracy-loop/` injected-errors.json, week-08-09.md critic notes.

### Final (week 10 and defense prep)

- **Believed:** a 100-item test with answer keys would give one honest accuracy number. [confirm]
- **Evidence (test bed v1, run Dec 18, `prototypes/testbed/RESULTS.md`):** 93% overall without the loop (93/100, interval 86-97%) and 94% with it (94/100). The loop fixed 1 of 7 failed items and broke 0 of 93. By type without the loop: AI2D 93%, ChartQA 87%, equations 95%, slides 100%.
- **What the numbers did not show:** as a detector the loop had precision 6% and recall 57%, with 66% false alarms; with-loop cost was about 15 times the plain path ($0.1085 versus $0.0071 per item); critic and rules agreed on 79% of pairs, Cohen's kappa 0.31. No UWindsor slide is in the set, the 20 slide keys were written by the test bed author and not independently, one run was done, and checker, writer and critic are all Google models.
- **Alternatives and choice:** published sets only, add UWindsor slides, or both. The set is published sets plus public CS231n and Georgia Tech slides. [confirm who chose this.]
- **Expected vs outcome:** I expected published benchmarks to predict real slides. They give a floor, not a claim for UWindsor material, and the loop "barely helped".
- **What changed:** a number needs its denominator, source and limits next to it; report each measure as met, not met or not measured. Open item assigned to me: hand-check 10 test bed items and run `calibrate.py`. [confirm: done or not done; the results file says not yet.]
- **Competencies:** scientific method (A.1), judging literature critically (B.1), professionalism (G.1, licence column in manifest.csv). Artifacts: `prototypes/testbed/` (manifest.csv, slides_keys.csv, RESULTS.md, FREEZE.json).

## If I were an employee: the salary I would ask

Proposed figure: **CAD $95,000 a year** for a junior-to-mid QA and evaluation role at an AI or accessibility company. [member to set her own figure; this is a placeholder, not advice, and the market range should be checked before using it.]

Why this is defensible, each tied to an artifact:

1. **Test design.** Frozen 100-item test bed with keys and licences, checksums in FREEZE.json (`prototypes/testbed/`).
2. **Evaluation metrics.** Confidence intervals, precision and recall of the checker, critic-versus-rule agreement and kappa, and cost per item (RESULTS.md).
3. **Critical review.** I look for how a check can be fooled: same-family checker, blunt injected errors, authored keys, a LaTeX rule that matched 0 of 20 (RESULTS.md Limits; week-08-09.md critic notes).
4. **Tool and literature research.** Existing assistive tools and the four papers above, with limits stated.
5. **Honest reporting.** Saying "not measured" for blind-student testing rather than rounding it up.

What I would not claim: no blind student or SAS staff member has used the tool, no real hours are logged, and the hand-check was still pending. A reviewer would pay for the method, not for results the evidence does not show.

## What I still don't understand

Whether 100 items say anything about all UWindsor material; whether a Google critic checking Google output has blind spots our injected errors cannot show.

## AI use

[confirm: tool (the charter lists Claude and Gemini), purpose, and how I checked it. The first draft of this document was generated by an AI tool from repo files and must be rewritten by me.]

## Hours and cost

My estimated hours are in `docs/MOCKUP-hours-and-cost-register.md` (167 h, CAD $4,175 at the $25 placeholder; research and reading 36 h). They are estimates, not logged. Replace with my real hours. One place I judged something not worth its cost: [confirm: write my own].
