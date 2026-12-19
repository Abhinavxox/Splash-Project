# SPLASH project status and final week plan

COMP 8117. Team: Abhinav Pandey (lead), Shrijana Karki, Aakriti Mainali, Khemraj Adhikari.
Written December 13, 2026. Final presentation: **Monday December 21, 2026**.

Sources checked: the SPLASH Overview, Expert Reviews 01 to 03 instructions, the course syllabus, the GitHub repository and its history, and the team Notion workspace.

**Short answer.** The problem research and the product accuracy test are strong. The two biggest gaps are (1) no test with a real blind or low vision user and (2) almost no visible evidence of contribution from three of the four members. These are where marks are most at risk.

---

## Question 1. Did we do everything the course and the project require?

The SPLASH Overview asks the team to show six things by the final defense.

| Course requirement | Status | What we have |
|---|---|---|
| A real, documented problem | Strong | 60 rated sources, our scan of 27 lecture PDFs, the SAS advisor interview (Nov 24), a blind student leader's email (Nov 30), US court cases, Ontario's AODA |
| A working software release | Mostly done | `prototype/run.py` turns any lecture PDF into accessible HTML using Gemini. Ran on 2 real lectures (98 pages and 15 pages) |
| A scientific method and engineering approach | Partly done | Spiral model, 11 hypotheses and a design rationale exist. **The decisions log stops at Oct 25.** **The impact criteria are still marked DRAFT**, not frozen |
| Control of resources and costs | Missing | No cost sheet. No hours recorded. API cost is "n/a" in `prototype/runs.csv` |
| Impact shown with real users | Missing | **No session with a blind or low vision person.** The persona test used AI playing students, and our own file says it is not impact evidence |
| Quality, with our own rubric compared to the course rubric | Missing | No team rubric, no VoiceOver or NVDA check, no accuracy score on lecture slides |

Also required and not yet done:
- Individual reflective report for each member
- Final team report
- Presentation slides
- AI-use disclosure (required by the syllabus)

---

## Question 2. Is our evidence backed by surveys and research papers?

### The problem: yes, well backed

- **Research papers:** two studies of about 31,000 research PDFs found that fewer than 3.2% and 2.4% passed basic accessibility checks.
- **Surveys:** the WebAIM screen reader user survey (1,539 respondents, US) and the NEADS student survey (Canada).
- **Institutions and law:** published university policies, court cases at WVU, Oregon State and others, and AODA section 15 in Ontario.
- **Our own measurement:** 27 lecture PDFs, 1,852 pages. 12 files untagged, 376 pages mostly pictures, 3% of figures described, no formula described.
- **First-hand:**
  - The UWindsor SAS advisor said text is mostly solved, and that math, formulas, charts, graphs and pictures are the hardest part. Relying on people is where bottlenecks come from.
  - A blind US student leader confirmed graphs, math and video as real barriers.

### The product: partly backed

On public datasets written by people, an answer model working only from our descriptions got:
- **90%** right on science diagrams (AI2D, 50 items)
- **88%** right on charts (ChartQA, 50 items)

This is real evidence, but it is not lecture slides and not real users.

### Weak or risky points

1. **No real student has used the tool.** This is the core claim the course asks for.
2. **Our own survey has no answers yet.** Do not say requirements came from it.
3. **The blind student leader said AI already helps him** with slides and graphs, and he prefers tactile graphs. Expect: "Then why is your tool needed?"
4. **"You just wrapped Gemini."** The Overview warns that packaging an existing tool is not enough. Our answer is the engineering around it: the description structure, the accessible HTML with MathML, the measured accuracy, and the honest list of failures (life-cycle diagrams, colour questions, dense charts).
5. **The persona test is not evidence.** AI wrote, played and graded it. Use it only as a pre-test.

---

## Question 3. Did every team member contribute? What is the team division?

### What the records show

| Where | What it shows |
|---|---|
| GitHub | 42 commits by Abhinav. 1 by Shrijana (a file upload on Nov 18). None by Aakriti or Khemraj |
| Notion tasks | All 43 tasks still marked "Not started" |
| Notion daily log | 1 entry (Shrijana, hypothesis review, partly done) |
| Repo daily log | Empty |

The cohort email warned that grades drop when individual contribution cannot be seen. Right now the records show one person doing the project. This hurts the other members' individual marks, and it reflects on the lead.

### Stated roles

| Person | Owns |
|---|---|
| Abhinav | Outreach and contacts, working release (code), decisions log, integration, slides |
| Shrijana | Students, survey, consent, user sessions |
| Aakriti | Requirements, impact criteria, accuracy scoring, team rubric |
| Khemraj | Hypotheses, scope, risks, quality checks, cost sheet, scaling plan |

### What to do so the division is real and provable

- Each person lists what they **actually** did (reading, the survey, hypothesis reviews, meetings), with a date and proof: a file, a message or a Notion row.
- Each person commits it **from their own GitHub account**, marked "backfilled".
- Each person finishes at least one deliverable in the plan below, committed by them.
- The division presented on Dec 21 must match what their own logs show. Do not claim work that cannot be shown.

---

## Question 4. What did we do, week by week?

| Weeks | Dates | What happened |
|---|---|---|
| 1 to 3 | Sep 17 to Oct 7 | GPU scaling plan for a fictional startup. Dropped Oct 7 after professor and GA feedback: no real evidence possible |
| 4 to 5 | Oct 10 to 25 | Compared 5 problems. Chose accessible lecture material after a CS231n screen reader test. Ruled out braille output and tagged PDF |
| 6 | Oct 26 to 28 | Expert Reviews 01 and 02. Feedback: solution-first, responsibilities unclear |
| 7 to 8 | Oct 29 to Nov 12 | Evidence first. 27-PDF scan, 116 sources read, evidence register, 16 tools reviewed |
| 9 | Nov 13 to 18 | Hypotheses H1 to H11, member areas, accessible study page, outreach to 15+ groups, Expert Review 03 |
| 10 | Nov 19 to 25 | SAS interview (Nov 24), H11 partly rejected. Working release built. Accuracy test on public datasets. Persona pre-test. Impact criteria drafted |
| 11 to 12 | Nov 26 to Dec 12 | Replies from two US blind student organizations (Nov 30). **Then no commits for about two weeks.** None of the Nov 25 final plan was done |

---

## Question 5. What is remaining? The plan to December 21

| Day | Task | Output | Owner |
|---|---|---|---|
| **Mon Dec 14** | Team call. Read the impact criteria, freeze them, commit | `docs/impact-criteria-and-release.md` marked FROZEN | All |
| | Everyone backfills their daily log from their own account | `docs/daily-log.md` | Each person |
| | Email CNIB, the SAS advisor and the blind student leader who offered a Zoom call. Ask for 2 or 3 people for a 30 minute test this week | `outreach/emails.md` | Abhinav |
| | Commit the local files not yet pushed (Expert Review 03, stress test, reply notes, `evaluate.py`, references) | Commit | Abhinav |
| **Tue Dec 15** | Pick 10 lecture slides with diagrams, at least 5 from UWindsor courses. Two people write the key facts independently, before seeing AI output | `research/test-set/` | Aakriti, Khemraj |
| | Anonymized SAS interview summary. Decisions log brought up to date | `research/interviews/2026-11-24-sas.md`, `docs/decisions-log.md` | Khemraj |
| | Consent form and session script | `research/study/consent.md`, `session-script.md` | Shrijana |
| **Wed Dec 16** | Run the release on the 10 slides. Score accuracy against the key facts | `results/m1-accuracy.md` | Abhinav, Aakriti |
| | VoiceOver and NVDA check of the output. Cost sheet: hours times rate plus API cost | `results/q1-quality.md`, `docs/cost-tracking.md` | Khemraj |
| **Thu Dec 17** | Real user sessions with whoever agreed. Each person's result reported against the threshold | `results/m2-comprehension.md` | Shrijana, Abhinav |
| | Team rubric compared with the course rubric | `docs/team-rubric.md` | Aakriti |
| **Fri Dec 18** | Final report in past tense, built on the defense points. Each person writes their own sections | `docs/Final Report.md` | All |
| | Hypotheses final status, risks and limits, scaling plan | `docs/hypotheses-final.md`, `docs/risks-and-limits.md` | Khemraj |
| **Sat Dec 19** | Slides, demo script, recorded backup demo video | `docs/defense/` | Abhinav |
| | Individual reflective reports and AI-use disclosure | `docs/reflections/<name>.md` | Each person |
| **Sun Dec 20** | Two timed rehearsals. Practise answers from `docs/defense-stress-test.md` | Notes in log | All |
| **Mon Dec 21** | **Presentation** | | All |

**If no blind user can test by Thursday:** say so plainly. Claim only what was measured (accuracy, time, cost, quality). Present the user test with SAS in January as the next step. Do not present the AI personas as user evidence. Our impact criteria file already set this rule in advance, and following it is itself good engineering.

---

## Question 6. All things considered, what are we lacking?

In order of risk:

1. **No real user test.** This is the course's main demand.
2. **No visible contribution from three members.**
3. **Impact criteria not frozen.** The course requires success criteria fixed before results.
4. **No cost sheet.**
5. **No team rubric and no quality check with a real screen reader.**
6. **Decisions log stops at Oct 25.** Everything after it is undocumented.
7. **No final report, slides or reflective reports.**
8. **Local files not pushed to GitHub:** Expert Review 03, the stress test, the blind student leader's reply notes, `evaluate.py` and the references.

---

## Questions to expect on December 21

| Question | Answer |
|---|---|
| Is the problem real? | Yes. Published PDF studies, our 27-PDF scan, the SAS advisor and a blind student leader all point to the same thing: visual information is not reachable with a screen reader |
| Who is it for? | Blind and low vision university students who use screen readers or braille displays. Not instructors, not SAS |
| Did real users test it? | Answer honestly with whatever happened by Dec 17. If no one: "Not yet. Here is what we measured instead and the January plan with SAS" |
| Didn't you just wrap Gemini? | The engineering is the description structure, accessible HTML with MathML, the measured accuracy (90% diagrams, 88% charts) and the known failure cases we documented |
| AI already helps blind students. Why you? | The student leader said so, and also said graphs and spatial math remain hard. Our tool targets lecture visuals specifically, with checked accuracy and structure a screen reader can navigate |
| Who did what? | Point to each person's commits and daily log rows. Only claim what the records show |
| What did it cost? | Point to the cost sheet: hours times rate, API cost per lecture, and free resources with who bears their cost |
| What would you do differently? | Get user sessions booked earlier, log contributions from day one, freeze criteria before building |
