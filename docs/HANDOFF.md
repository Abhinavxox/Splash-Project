# SPLASH handoff

State of the project on November 25, 2026, the last production week. Read this first, then the files it points to.

## In one paragraph

We are a COMP 8117 SPLASH team (Abhinav Pandey as lead, Shrijana Karki, Aakriti Mainali and Khemraj Adhikari). After dropping a GPU scaling project in October, we now work on one problem: blind and low vision university students cannot get the information held in visual learning material on their own. That material includes diagrams, charts, math and image-only slides. Screen readers read text, and the visual information is rarely described, so students depend on a sighted person. We have strong evidence that the files are inaccessible. Since November 24 we also have first-hand confirmation from UWindsor Student Accessibility Services. We still have no direct student voice, and the prototype is early.

## Timeline of decisions

Full entries with evidence are in `docs/decisions-log.md`. Decisions made after October 25 are not in that log yet. See "Open gaps" below.

| Date | Decision | Why |
|---|---|---|
| Sep 30 | Plan a GPU scaling platform for a fictional startup ("LaunchCo") | Team experience with AWS and RunPod. Plan in `ideas/01-gpu-scaling-plan.pdf` |
| Oct 7 | Drop the GPU project | Professor and GA: no real evidence was possible (fictional company, simulated traffic), the scope mixed business, DevOps and optimization, and it was too big for the time |
| Oct 10–18 | Compare other problems | Border wait times, bus arrivals, flaky tests, food bank, accessible materials. Most were already solved by Google Maps, the Transit app, Umo and similar tools |
| Oct 24–25 | Choose accessible lecture material | A real Stanford lecture (CS231n) gave a screen reader almost nothing from formula, table and diagram slides. Existing tools each solve only one piece |
| Oct 25 | No braille output | Liblouis and MathCAT already produce braille from structured content |
| Oct 25 | HTML as the main output, not tagged PDF | The prototype's tagged PDF lost the meaning of formulas |
| Oct 29 | Evidence before building, and reframe claim 3 | Our scan and sources showed files lose meaning. Published waits were 2–10 business days, not weeks, so "long waits" became "quality and completeness" |
| Nov 13 | Two-week plan, problem first, no solution before Nov 19 | Professor feedback on Expert Reviews 01 and 02 (see below) |
| Nov 13 | Give each member an owned area | ER02 feedback called out unset responsibilities |
| ER03 | Users are the students, not instructors or SAS | Professor's "for whom" method |
| ER03 | The problem is access to the information in visual material, not staff conversion time | Evidence supported the first framing more than the second |
| ER03 | 11 hypotheses, including H11 "already solved by SAS", so the problem can be proven wrong | Falsifiability |
| ER03 | Contact blind students and advocates directly, not only staff | Lack of user voices was our biggest risk |
| ER03 | Spiral model with incremental prototyping, riskiest part first | Requirements are uncertain. Round order: labelled diagrams, charts, math, then video, lab and textbook visuals |

## Current problem statement (from ER03)

- **For whom:** blind and low vision university students using screen readers or braille displays.
- **Objective:** learn the same information as classmates from the same material.
- **Difficulty:** much of that information is visual and is not described.
- **Why:** material is made by and for sighted people. Describing visuals takes time and skill. Tools handle pieces such as plain text or math that is already coded, but not ordinary diagrams.
- **Consequence:** dependence on a sighted person, loss of independence and privacy, missed learning, and lawsuits in the US.

**Draft requirements**
- R1: learn the information in any visual material.
- R2: ask follow-up questions back and forth until it's understood.
- R3: correct braille on the student's device, including math. Least confirmed, because we have found no Monarch user.

## Evidence we have

- **Our own scan** of 27 public lecture PDFs (1,852 pages):
  - 12 files untagged
  - 376 pages mostly images
  - 3% of tagged images described
  - 0 formulas described

  Scripts are in `research/pdf-scan/`.
- **Sources:**
  - 116 sources read, and 60 rated in `research/evidence-register.md`
  - PDF studies: under 3.2% of ~20,000 PDFs pass, and 2.4% of 11,397
  - Lawsuits: WVU, and Oregon State's $475k settlement
  - Ontario law: AODA s.15
- **16 tools reviewed:** Adobe, CommonLook, Equidox, Mathpix, MathCAT and others. Every one still needs a person for descriptions, tables or math.
- **SAS interview, Nov 24.** Accessibility advisor and learning strategist, at UWindsor since 2007 and in the field since 2001. Key points:
  - Text is mostly solved. **Math, formulas, charts, graphs and pictures are the hardest part.**
  - Relying on people (scribes, often GAs) is where bottlenecks and barriers come from: "anything we can do to get rid of relying on people is good."
  - LaTeX matters for blind students' math. SAS used to have EquatIO.
  - SAS has two assistive technologists and works with CTL.
  - Every student is different. He recommends universal design.
  - **He warned against building without consulting blind users.**
  - He'll resend our study to UWindsor students with visual impairments **in early January**.
  - He suggested contacting **an assistive-technology specialist at CTL** (on sabbatical until January) and **CNIB**.

  The raw transcript and video are in `research/interviews/raw/`, which git ignores because the repo is public. **An anonymized summary still needs to be written.**
- **What this means for H11 ("SAS already handles it"):** partly rejected. SAS handles text well but relies on people for math and visuals.

## Feedback from the professor (`docs/feedback/feedback-nov-2026.md`)

- **ER01:**
  - Still solution-oriented.
  - Use the method: for whom, objectives, difficulties, why, consequences, then how.
  - Write in past tense about what was done.
- **ER02:**
  - Good that we ran tests.
  - But what was decided?
  - Responsibilities unset, tasks not done, no action.
  - It read as a reflective report, not a progress report.
- **Cohort emails:**
  - Grades drop when evidence of each student's contribution is missing.
  - Act as engineers, not checklist-fillers.
  - "Software engineering is not software development."

## Team and roles (from ER03)

| Person | Owns |
|---|---|
| Abhinav | Outreach and contacts, decisions log |
| Shrijana | Students, survey, student interviews |
| Aakriti | Requirements |
| Khemraj | Hypotheses, scope, risks |

Individual briefs are in `docs/member-briefs/`.

## Where things are

| Need | File |
|---|---|
| Reports | `docs/Progress Report 01.md`, `docs/Progress Report 02.md`, `docs/Expert Review 03.md` |
| Decisions | `docs/decisions-log.md` |
| Hard questions and weak spots | `docs/defense-stress-test.md` |
| Plan and tasks | `docs/two-week-plan.md`, `docs/team-task-sheet.md` |
| Research questions A–K | `research/research-questions.md` |
| Evidence | `research/evidence-register.md`, `research/pdf-scan/`, `research/candidates/`, `research/block2/` |
| Outreach | `outreach/emails.md`, plus the accessible study page `outreach/study.html` connected to a Google Sheet |
| Prototype | `prototype/make_accessible.py` rebuilds CS231n slides as accessible HTML, with hand-written descriptions |
| Old ideas | `ideas/` |
| Investigation Dossier (separate assignment, 5 members including Nishan Giri) | `investigation-dossier/` |

## Open gaps, by priority

1. **The daily log is empty.** The professor grades evidence of each person's contribution. Each member should add their rows and commit from their own account.
2. **The decisions log stops on Oct 25.** Add the Nov 13 and ER03 decisions, plus the Nov 24 SAS findings and their effect on H11.
3. **Write the anonymized SAS interview file** in `research/interviews/`, and update question table A–K (A confirmed, K partly rejected).
4. **No student voice yet.** Check study page responses. Follow up with SAS in early January. Call CNIB.
5. **No UWindsor files scanned** (stress test question 9). Run `research/pdf-scan/` on 3–5 local course PDFs.
6. **No evidence on AI description accuracy** (stress test question 12). Test a few diagrams or drop the claim.
7. **The prototype uses hand-written descriptions.** Round 1 (labelled diagrams) isn't finished or measured.
8. **Local repo is one commit behind origin.** Shrijana's hypothesis review PDF. Pull before working.

## Rules we follow

- Problem first, then the solution.
- Past tense in reports.
- Every task leaves a file and a log row.
- Every decision is logged with its evidence.
- No real names of outside people in the repo without consent.
- AI use is disclosed in each report.
