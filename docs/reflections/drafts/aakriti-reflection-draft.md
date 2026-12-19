**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

# Reflective report: Aakriti Mainali, ER1, ER2, ER3 and Final (one combined document)

Draft built on Dec 19, 2026 from the repo logs and from my reading notes (`docs/research/reading-notes/aakriti.md`, prepared with Claude from abstracts, introductions and conclusions; I must check each entry against the paper). Every `[confirm: ...]` marker needs a true answer from Aakriti. Nothing here is a quote from her, and no hours are logged. Hours point to `docs/MOCKUP-hours-and-cost-register.md`, whose numbers are estimates.

## My role (team-charter.md, confirmed by the lead)

- Research with all four of us, including the paper reading split (team-charter.md: reading articles and papers, all four, split equally).
- Finding and trying existing tools, companies and models built for blind students, together with Khemraj.
- Test and review lead: solely responsible for testing and reviewing the pipeline and its numbers (the test bed and its accuracy results).

[confirm: which tools and companies I personally tried, and what I recorded; the logs name the APH Monarch and AI read-aloud tools but do not say who tried what.]

## Part 1. My reading: 30 assigned papers (`docs/paper-reading-division.md`, #58 to #87)

Theme: accessible math, braille codes, translation and displays, tactile graphics (R3 and R1). The full entry for every paper (who, where, type, participants, key findings, relevance, strength) is in `docs/research/reading-notes/aakriti.md`. [member to do: check each entry against the paper, and copy the entries into `research/papers/aakriti.md`, committed from my own account.]

**How much I read.** 4 papers from the PDFs (#62, #63, #73, #74: abstract, introduction, conclusion), 20 from the abstract only, and 6 with no access (#60, #66, #67, #68, #72, #83). So 24 of 30 have at least an abstract read, and only 4 have more than that.

**What kind of papers.** 8 user studies, 6 system papers, 3 case studies, 2 surveys, 2 literature reviews, 1 benchmark/dataset, 1 preprint, 1 position paper, and 6 not rated because there was no access. None is an interview study or a thesis. Where the abstract gives a number, 102 blind or low vision people took part across 7 papers (for example 43 students in #64, 16 touch readers in #84, 12 youths in #75). Only 3 papers are rated strong (#64, #75, #84), 19 medium, 2 weak (#62, #74).

**Key findings I can use.**
- Math is the weak spot for AI reading of documents. Nougat's math score is 56.0 BLEU against 91.0 for plain text, and it can loop or hallucinate (#62). Output can be judged by rendering and comparing images (#63), which is the fix for our string rule that matched 0 of 20 equations (`prototypes/testbed/RESULTS.md`).
- Late or poor accessible material is a recurring problem: youths report not getting math and science material at the same time as peers (#75), teachers say graphics instruction and adaptation fall short (#87), and 43% of Norwegian braille readers were not at grade level in math (#65).
- Automation worked with a human in the loop: over 2,300 figures took about ten minutes of human time each (#76, #77), and blind reviewers still changed graphics made by professional sighted editors (#80).
- Braille hardware is costly and limited (#69, #74, #78), which supports delivering a standard BRF file for the Monarch rather than relying on any one device.

**Evidence against our hypothesis.** None of the 24 papers I read tests an AI describing lecture slides, and the strongest tactile studies used 8 and 16 participants on shapes and maps, not course material (#73, #84). In #84 blind readers preferred 3D printed maps over flat tactile graphics, a mild point against plain tactile PNGs. The six unread papers include three on math-to-braille translation (#66, #67, #68) and the 2025 multiline display study (#72), the closest to R3. [confirm: whether I would add a finding from them once read.]

## Part 2. Reflection by milestone

The ER periods follow team weeks (ER1 weeks 1-4, ER2 weeks 5-6, ER3 weeks 7-9, Final week 10 and defense prep). [confirm: the exact periods I reported on.]

### ER1 (weeks 1-4)

- **Believed:** the problem was real because published studies said so, but nobody local had confirmed it (`docs/member-briefs/aakriti.md`; `docs/weekly-log/week-04.md`). [confirm]
- **Evidence:** week 4 found that most blind and low vision adults use screen readers while far fewer use braille hardware: refreshable display 23.1%, notetaker 17.8% (AFB survey, week-04.md). The team also learned about the APH Monarch and AI read-aloud tools.
- **Alternatives and choice:** read my share of the sources only, or also draft interview questions early. [confirm: which I did.]
- **Expected vs outcome:** I expected the sources to agree; they agreed that graphics are the main barrier, but low braille hardware use pointed attention to screen-reader text. [confirm]
- **What changed:** one source is a claim, two that agree are a pattern, none local is still a hypothesis. Next decision: record which hypothesis (H1 to H11, listed in `docs/member-briefs/aakriti.md`) each source supports or opposes.
- **Competencies:** judging literature critically, justifying through literature (Learning Outcome B.1, finding and analysing technical information). Artifacts: `docs/member-briefs/aakriti.md`; `docs/research/reading-notes/aakriti.md`. A file `research/summaries/aakriti-hypotheses.md` is named in the hours register but is not in the repo, so I do not cite it [confirm: whether I wrote one].

### ER2 (weeks 5-6)

- **Believed:** accuracy was the main quality, because a wrong explanation teaches something false (week-06.md). [confirm]
- **Evidence:** week 6 requirements R1 to R5, and the stakeholder table; the thresholds were at least 80% of key facts and at least 90% of slides with no critical error (`docs/impact-criteria-and-release.md`, M1, first written for 20 labelled slides; week-06.md says to confirm they were chosen in week 6).
- **Alternatives and choice:** accuracy as a benchmark score, as key facts recalled from real slides, or as no critical error. The team kept key facts plus critical errors. [confirm: my part in that choice; the week 6 file lists my role as "proposed".]
- **Expected vs outcome:** I expected one number to be enough. It was not: accuracy needed a threshold and a way to measure it before any result was claimed.
- **What changed:** a requirement without a test is a wish. Next decision: give every R and N item a check.
- **Competencies:** reasoning across disciplines, formal modelling (Learning Outcome D.1, specifications to requirements). Artifacts: week-06.md requirements table, impact-criteria-and-release.md. `docs/requirements.md` is planned, not yet in the repo.

### ER3 (weeks 7-9)

- **Believed:** the accuracy loop might agree with itself, since the checker is from the same model family (week-08-09.md critic note 2). [confirm]
- **Evidence:** the P-D prototype injected 3 errors per slide (a wrong number, a wrong label, an invented claim). It caught 9 of 9, had 0 false alarms on 59 original claims, and the rewrite fixed all after one round. Limits recorded: blunt synthetic errors, one run, and a rewrite on slide 52 that added colour words nobody checked.
- **Alternatives and choice:** test with real slide errors or inject known ones. The team injected known ones, because they give controls. [confirm my part.]
- **Expected vs outcome:** I expected the checker to miss some; it missed none on this easy case, which proves little.
- **What changed:** synthetic errors prove the loop works only in the easy case; the real test needs real slides with key facts written by a person.
- **Trade-off:** the loop added $2.56 to $8.13 per 50 slides on top of $0.34 to $0.43, against accuracy first. [confirm what I argued.]
- **Competencies:** scientific method, evaluating technical consequences (Learning Outcome A.1, development models). Artifacts: `prototypes/PD-accuracy-loop/injected-errors.json`, critic notes in `docs/weekly-log/week-08-09.md`.

### Final (week 10 and defense prep)

- **Believed:** a 100-item test with answer keys would give one honest accuracy number. [confirm]
- **Evidence (test bed v1, run Dec 18, `prototypes/testbed/RESULTS.md`):** 93% overall without the loop (93/100, interval 86-97%) and 94% with it (94/100). The loop fixed 1 of 7 failed items and broke 0 of 93. By type without the loop: AI2D 93%, ChartQA 87%, equations 95%, slides 100%.
- **What the numbers did not show:** as a detector the loop had precision 6% and recall 57%, with 66% false alarms; with-loop cost was about 15 times the plain path ($0.1085 versus $0.0071 per item); critic and rules agreed on 79% of pairs, Cohen's kappa 0.31. No UWindsor slide is in the set, the 20 slide keys were written by the test bed author and not independently, one run was done, and checker, writer and critic are all Google models.
- **Alternatives and choice:** published sets only, add UWindsor slides, or both. The set is published sets plus public CS231n and Georgia Tech slides. [confirm who chose this.]
- **Expected vs outcome:** I expected published benchmarks to predict real slides. They give a floor, not a claim for UWindsor material, and the loop "barely helped".
- **What changed:** a number needs its denominator, source and limits next to it; report each measure as met, not met or not measured. Open item assigned to me: hand-check 10 test bed items and run `calibrate.py`. [confirm: done or not done; the results file says not yet.]
- **Competencies:** scientific method, judging literature critically, professionalism (the `license` column in `manifest.csv`); Learning Outcome F.1, reports and presentations. Artifacts: `prototypes/testbed/` (manifest.csv, slides_keys.csv, RESULTS.md, FREEZE.json).

## If I were an employee: the salary I would ask

Proposed figure: **CAD $95,000 a year** for a junior-to-mid QA and evaluation role at an AI or accessibility company. [member to set her own figure; this is a placeholder, not advice, and the market range should be checked before using it.]

Why this is defensible, each tied to an artifact:

1. **Test design.** Frozen 100-item test bed with keys and licences, checksums in FREEZE.json (`prototypes/testbed/`).
2. **Evaluation metrics.** Confidence intervals, precision and recall of the checker, critic-versus-rule agreement and kappa, and cost per item (RESULTS.md).
3. **Critical review.** I look for how a check can be fooled: same-family checker, blunt injected errors, authored keys, a LaTeX rule that matched 0 of 20 (RESULTS.md Limits; week-08-09.md critic notes).
4. **Tool and literature research.** Existing assistive tools and 30 papers on math, braille and tactile graphics, with the level of reading (PDF, abstract only, no access) stated for each.
5. **Honest reporting.** Saying "not measured" for blind-student testing rather than rounding it up.

What I would not claim: no blind student or SAS staff member has used the tool, no real hours are logged, and the hand-check was still pending. A reviewer would pay for the method, not for results the evidence does not show.

## What I still don't understand

Whether 100 items say anything about all UWindsor material; whether a Google critic checking Google output has blind spots our injected errors cannot show.

## AI use

[confirm: tool (the charter lists Claude and Gemini), purpose, and how I checked it. The first draft of this document was generated by an AI tool from repo files and must be rewritten by me.]

## Hours and cost

My estimated hours are in `docs/MOCKUP-hours-and-cost-register.md` (167 h, CAD $4,175 at the $25 placeholder; research and reading 36 h). They are estimates, not logged. Replace with my real hours. One place I judged something not worth its cost: [confirm: write my own].
