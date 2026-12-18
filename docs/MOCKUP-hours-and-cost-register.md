# MOCKUP: estimated hours, not logged. Replace with each member's real numbers before submission.


This file is a TEMPLATE filled with plausible placeholder numbers so the team can see what the finished cost record looks like (guide, Engineering Under Resource Constraints). It is **not evidence**. Never cite it. Every hour figure is a guess built from the weekly logs in `docs/weekly-log/` (the team's timeline is the truth). Each member must replace their own rows with their real numbers, mark each as `logged` or `reconstructed`, and commit from their own GitHub account. It supports `docs/resource-and-cost-register.md` (Steps 2 to 6) and does not replace it.

**Rate.** CAD $25/h is a placeholder (team to confirm, cite source: Ontario minimum wage, UWindsor GA rate, or Job Bank wage data; see Step 1 of the register). One rate for everyone.

**Periods.** Team weeks, as in the weekly log: weeks 1-2 (GPU plan, later dropped), 3, 4, 5, 6, 7, 8-9 (two weeks combined), 10, and defense prep (after week 10 to the demo). Activity columns: Research/reading, Outreach, Meetings, Design, Build, Testing, Docs/slides.

**Roles.** Where the logs do not say who did what, the role is marked *to confirm*. Role names come from `weekly-log/week-04.md`, `week-06.md` (Claude's proposal), `final-plan-to-defense.md` and `member-briefs/`.

## 1. Summary

| Person | Total hours | Labour cost at CAD $25/h | Biggest activity |
|---|---|---|---|
| Abhinav Pandey | 252 | $6,300 | Build (53 h) |
| Shrijana Karki | 153 | $3,825 | Research/reading (37 h) |
| Aakriti Mainali | 167 | $4,175 | Research/reading (36 h) |
| Khemraj Adhikari | 157 | $3,925 | Docs/slides (45 h) |
| **Team** | **729** | **$18,225** | |

Compare with the week 6 forecast (`weekly-log/week-06.md`): 320 to 480 hours, CAD $8,000 to $12,000 for weeks 3 to 12. This mock gives 558 h for weeks 3 to 10 alone, and 729 h in all. If the real numbers also run above the forecast, say so in the cost section: the forecast was low, and the reason (the prototypes and the web app) is a finding.

Uneven by role is expected and fine: the lead carried outreach and the build; the others carried reading, requirements, users, cost and testing.

## 2. Hours per person per week, by activity

### Abhinav Pandey

| Period | Res | Out | Meet | Des | Build | Test | Docs | Total | Work (one line) | Evidence file |
|---|---|---|---|---|---|---|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | 4 | 0 | 5 | 6 | 4 | 0 | 3 | **22** | GPU scaling plan: initial plan and option B ideas. Sunk work. | git commit Sep 30; decisions-log.md (Oct 7). |
| Week 3 | 5 | 2 | 3 | 2 | 0 | 0 | 2 | **14** | Proposed the blind-students idea; team meetings to decide. | weekly-log/week-03.md. |
| Week 4 | 6 | 10 | 3 | 1 | 0 | 0 | 3 | **23** | Led cold outreach (SAS, Windsor, Canada, students); own reading share; survey form drafted. | week-04.md; research/study/questions-draft.json; outreach log [to create]. |
| Week 5 | 3 | 6 | 5 | 1 | 0 | 0 | 4 | **19** | Follow-ups, set up the SAS interview, expert review prep, user-definition decision. | week-05.md; decisions-log.md. |
| Week 6 | 3 | 2 | 4 | 6 | 3 | 0 | 3 | **21** | Scope decisions with SAS, feasibility and mockups, braille output idea. | week-06.md; impact-criteria-and-release.md. |
| Week 7 | 3 | 0 | 3 | 10 | 2 | 0 | 3 | **21** | Architecture: web app plus hosted back end, iterative method. | week-07.md; system-analysis.md. |
| Weeks 8-9 | 4 | 2 | 5 | 6 | 18 | 6 | 5 | **46** | Built and ran P-A (PDF, BRF braille) and P-C (voice) pipelines; measured tokens and cost. | prototypes/PA-pdf-outputs, PC-voice-tutor; week-08-09.md. |
| Week 10 | 2 | 5 | 4 | 5 | 18 | 8 | 6 | **48** | Prototype pipeline to release; run/cost log; Gemini runs. | prototype/runs.csv; final-plan-to-defense.md. |
| Defense prep | 1 | 2 | 5 | 3 | 8 | 5 | 14 | **38** | Web app, deploy to Vercel, demo script, deck, decisions log. | prototypes/WEB-APP.md; decisions-log.md (Dec 16); defense-deck-plan.md. |
| **Total** | **31** | **29** | **37** | **40** | **53** | **19** | **43** | **252** | Labour: 252 h x $25 = **$6,300** | |

### Shrijana Karki

| Period | Res | Out | Meet | Des | Build | Test | Docs | Total | Work (one line) | Evidence file |
|---|---|---|---|---|---|---|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | 6 | 0 | 4 | 1 | 0 | 0 | 2 | **13** | GPU plan: reading and meetings. Sunk. | git history [confirm]. |
| Week 3 | 5 | 0 | 3 | 0 | 0 | 0 | 1 | **9** | Idea discussion, own view on the blind-students idea. | week-03.md [confirm her notes]. |
| Week 4 | 8 | 3 | 3 | 0 | 0 | 0 | 2 | **16** | Reading share; helped draft survey questions. | research/summaries/ [confirm]; week-04.md. |
| Week 5 | 4 | 3 | 4 | 0 | 0 | 0 | 3 | **14** | Survey responses (2 received); student-side needs. | research/study/responses/ [to create]; week-05.md. |
| Week 6 | 3 | 0 | 3 | 4 | 0 | 0 | 4 | **14** | User side: what students and SAS need from the voice feature (R4). | week-06.md (proposed role, confirm). |
| Week 7 | 3 | 0 | 3 | 5 | 0 | 0 | 3 | **14** | User needs for SAS and the voice decision (PD-4). | week-07.md (role to confirm). |
| Weeks 8-9 | 4 | 1 | 4 | 5 | 3 | 6 | 3 | **26** | Listened to and checked P-C narration; reviewed script wording. | prototypes/PC-voice-tutor; week-08-09.md (role to confirm). |
| Week 10 | 3 | 3 | 4 | 2 | 2 | 6 | 3 | **23** | Consent and session script; recruiting participants for M2. | research/study/consent.md, session-script.md (planned). |
| Defense prep | 1 | 3 | 5 | 1 | 0 | 6 | 8 | **24** | M2 sessions and student-voice summary; defense point 5. | results/m2-comprehension.md (planned). |
| **Total** | **37** | **13** | **33** | **18** | **5** | **18** | **29** | **153** | Labour: 153 h x $25 = **$3,825** | |

### Aakriti Mainali

| Period | Res | Out | Meet | Des | Build | Test | Docs | Total | Work (one line) | Evidence file |
|---|---|---|---|---|---|---|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | 6 | 0 | 4 | 2 | 0 | 0 | 2 | **14** | GPU plan: reading and design notes. Sunk. | git history [confirm]. |
| Week 3 | 5 | 0 | 3 | 0 | 0 | 0 | 1 | **9** | Idea discussion. | week-03.md [confirm her notes]. |
| Week 4 | 8 | 1 | 3 | 0 | 0 | 0 | 2 | **14** | Reading share; interview guide draft. | research/summaries/ [confirm]; member-briefs/aakriti.md. |
| Week 5 | 4 | 0 | 4 | 0 | 0 | 0 | 3 | **11** | Comparing SAS answers with published evidence. | week-05.md; member-briefs/aakriti.md. |
| Week 6 | 4 | 0 | 3 | 6 | 0 | 0 | 5 | **18** | Requirements list and accuracy criteria (R1, Q). | week-06.md (proposed role); impact-criteria-and-release.md. |
| Week 7 | 3 | 0 | 3 | 6 | 0 | 0 | 4 | **16** | Problem statement and requirements traced to sources. | week-07.md (role to confirm). |
| Weeks 8-9 | 3 | 0 | 4 | 3 | 4 | 10 | 4 | **28** | Reviewed P-D injected-error results; started the key-facts method. | prototypes/PD-accuracy-loop; week-08-09.md (role to confirm). |
| Week 10 | 2 | 0 | 4 | 1 | 3 | 16 | 5 | **31** | Accuracy test bed: 100 inputs with answer keys, scoring. | prototypes/testbed/manifest.csv, slides_keys.csv. |
| Defense prep | 1 | 0 | 5 | 0 | 1 | 10 | 9 | **26** | M1 results, traceability, results summary, team rubric. | results/m1-accuracy.md, results/summary.md (planned). |
| **Total** | **36** | **1** | **33** | **18** | **8** | **36** | **35** | **167** | Labour: 167 h x $25 = **$4,175** | |

### Khemraj Adhikari

| Period | Res | Out | Meet | Des | Build | Test | Docs | Total | Work (one line) | Evidence file |
|---|---|---|---|---|---|---|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | 6 | 0 | 4 | 1 | 0 | 0 | 2 | **13** | GPU plan: reading and meetings. Sunk. | git history [confirm]. |
| Week 3 | 5 | 0 | 3 | 0 | 0 | 0 | 1 | **9** | Idea discussion. | week-03.md [confirm his notes]. |
| Week 4 | 8 | 2 | 3 | 0 | 0 | 0 | 3 | **16** | Reading share; contacts list. | research/summaries/ [confirm]; member-briefs/khemraj.md. |
| Week 5 | 4 | 2 | 5 | 0 | 0 | 0 | 6 | **17** | Replies log; SAS interview summary (questions A-K). | research/interviews/2026-11-24-sas.md (anonymised); week-05.md. |
| Week 6 | 4 | 0 | 3 | 3 | 0 | 0 | 5 | **15** | Scope limits and risks: what is out and why; cost of options. | week-06.md (proposed role). |
| Week 7 | 3 | 0 | 3 | 6 | 0 | 0 | 5 | **17** | Cost and load model (formulas). | week-07.md section 3 (role to confirm). |
| Weeks 8-9 | 3 | 0 | 4 | 3 | 2 | 6 | 6 | **24** | Checked cost tables against P-A..P-D measurements and the dated price. | week-08-09.md; resource-and-cost-register.md (role to confirm). |
| Week 10 | 2 | 0 | 4 | 2 | 2 | 8 | 7 | **25** | M3 time and M4 cost measurements; cost register. | prototype/runs.csv; resource-and-cost-register.md. |
| Defense prep | 1 | 0 | 5 | 1 | 0 | 4 | 10 | **21** | Hypotheses final, risks, Q1 checks, scaling strategy. | docs/hypotheses-final.md, scaling section (planned). |
| **Total** | **36** | **4** | **34** | **16** | **4** | **18** | **45** | **157** | Labour: 157 h x $25 = **$3,925** | |

Column key: Res = research/reading, Out = outreach, Meet = meetings, Des = design, Test = testing.

## 3. Team totals

### Per week

| Period | Abhinav | Shrijana | Aakriti | Khemraj | Team hours | Labour (CAD $25/h) |
|---|---|---|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | 22 | 13 | 14 | 13 | 62 | $1,550 |
| Week 3 | 14 | 9 | 9 | 9 | 41 | $1,025 |
| Week 4 | 23 | 16 | 14 | 16 | 69 | $1,725 |
| Week 5 | 19 | 14 | 11 | 17 | 61 | $1,525 |
| Week 6 | 21 | 14 | 18 | 15 | 68 | $1,700 |
| Week 7 | 21 | 14 | 16 | 17 | 68 | $1,700 |
| Weeks 8-9 | 46 | 26 | 28 | 24 | 124 | $3,100 |
| Week 10 | 48 | 23 | 31 | 25 | 127 | $3,175 |
| Defense prep | 38 | 24 | 26 | 21 | 109 | $2,725 |
| **Total** | **252** | **153** | **167** | **157** | **729** | **$18,225** |

### Per activity

| Activity | Abhinav | Shrijana | Aakriti | Khemraj | Team hours | Share |
|---|---|---|---|---|---|---|
| Research/reading | 31 | 37 | 36 | 36 | 140 | 19% |
| Outreach | 29 | 13 | 1 | 4 | 47 | 6% |
| Meetings | 37 | 33 | 33 | 34 | 137 | 18% |
| Design | 40 | 18 | 18 | 16 | 92 | 12% |
| Build | 53 | 5 | 8 | 4 | 70 | 9% |
| Testing | 19 | 18 | 36 | 18 | 91 | 12% |
| Docs/slides | 43 | 29 | 35 | 45 | 152 | 20% |

### Sunk and abandoned work (register Step 5)

The GPU scaling plan (weeks 1-2) took an estimated 62 h, CAD $1,550. It stopped on Oct 7 because the professor and GA found no real evidence and the scope was too big (`decisions-log.md`). It bought us the lesson to start from a real problem. The estimate for each person is `confirm`.

## 4. Non-labour resources

Gemini prices are in USD (Google AI pricing page, read 2026-12-18: Flash $0.75 in / $3.75 out per 1M tokens through 2026-12-31, then $1.50 / $7.50; TTS $0.50 text in / $9 audio out). CAD conversion at 1.37 is a placeholder.

| Resource | Usage | USD | Basis | Who bears it |
|---|---|---|---|---|
| Gemini: P-A: 98-slide full run (measured tokens 146,334 in / 149,065 out, Nov 25, prototype/runs.csv) | | 0.67 | measured tokens, price from week-08-09.md | Abhinav's Google account |
| Gemini: P-A: other describe and braille runs (about 18 pages at $0.008) | | 0.14 | assumed count | Abhinav's Google account |
| Gemini: P-B: paper pages (about 10 at $0.005) and YouTube modes on an 8-minute video | | 0.22 | unit costs measured, counts assumed | Abhinav's Google account |
| Gemini: P-C: voice tutor (about 40 slides at $0.023) | | 0.92 | unit cost measured, count assumed | Abhinav's Google account |
| Gemini: P-D: accuracy loop (about 20 slide-runs at $0.16 with errors) | | 3.20 | unit cost measured, count assumed | Abhinav's Google account |
| Gemini: Accuracy test bed, 100 inputs (about $0.008 each) | | 0.80 | assumed count; Aakriti to confirm | Abhinav's Google account |
| Gemini: AI2D and ChartQA evaluation, Ask tests (about 15 questions, several runs) | | 1.50 | assumed lump; Abhinav to confirm from Google AI console | Abhinav's Google account |
| **Gemini subtotal** | | **7.46** | CAD about **10.22** | |
| Claude subscription (Claude Code, development only; `ai-use-disclosure.md`) | assumed 1 paid plan, 3 months | 60.00 | placeholder USD 20/month, Abhinav to confirm plan and who pays | Abhinav [confirm] |
| Vercel hosting | Hobby (free) plan | 0 | vercel.com/pricing | Vercel (free tier) |
| GitHub, public repo | free | 0 | | GitHub |
| Google Sheets and Forms | free | 0 | | Google |
| liblouis, poppler, pandoc, React, Vite, Python | open source | 0 | licences | Maintainers (volunteer labour) |
| Laptops, home internet, university Wi-Fi | not costed | n/a | state this as a limit | Members, university |
| **Non-labour cash-like cost** | | **67.46** | CAD about **92.42** | |

Cost to run one lecture (measured, 2026 price; doubles from Jan 2027): describe about $0.34-0.43 per 50 pages; plus voice $1.17; plus accuracy loop $2.56-8.13. Describe alone meets M4 (CAD $2 per 50-slide lecture); describe + voice + loop may not. State this in the value judgment.

## 5. Other people's time (cost borne by others)

Valued at the same CAD $25/h placeholder only so it can be compared; a staff advisor's real rate differs.

| Person or group | What | Hours (assumed) | Value at $25 | Who bears it |
|---|---|---|---|---|
| Professor and GA | Oct 7 review meeting (2 people x 0.5 h) | 1.0 | $25 | University |
| Reviewers | Expert Reviews 1-3 (about 2 reviewers x 0.5 h x 3) | 3.0 | $75 | University |
| SAS accessibility advisor | Interview plus preparation (about 1.5 h) | 1.5 | $38 | University (SAS) |
| Survey respondents | 2 responses x about 12 min | 0.4 | $10 | Volunteers |
| Student organisation leader | One email reply (about 15 min) | 0.25 | $6 | Volunteer |
| **Total** | | **6.15** | **$154** | |

Not counted: planned M2 sessions with student participants (3-5 people x about 0.5 h). They have not happened in the logs; add them when they do.

## 6. Total project cost (mock)

| Category | CAD | Who bears it |
|---|---|---|
| Team labour (729 h x $25) | 18,225 | Students |
| Teaching team, SAS, volunteers (6.15 h x $25) | 154 | University, volunteers |
| Gemini API | 10 | Abhinav |
| Claude subscription | 82 | Abhinav [confirm] |
| Hosting and free tools | 0 cash | Providers |
| **Total** | **18,471** | |

**Value judgment (to rewrite by the team).** Labour is over 95% of the cost; the API and hosting are small. Where cost was not justified: no fine-tuning, no Nemeth math braille, no Brightspace plug-in, books dropped in week 6, and the voice and loop options cost more per lecture than describing alone. Weeks 1-2 were sunk.

## 7. What I did, per person per week

Roles marked *to confirm* are not stated in the logs. *Stated* = the lead said it (`weekly-log/`). *Proposed* = Claude's proposal from `week-06.md` or `final-plan-to-defense.md`.

### Abhinav Pandey

| Period | Role that week | What I did | Evidence |
|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | Team lead (stated) | GPU scaling plan: initial plan and option B ideas. Sunk work. | git commit Sep 30; decisions-log.md (Oct 7). |
| Week 3 | Team lead; proposed the idea (stated) | Proposed the blind-students idea; team meetings to decide. | weekly-log/week-03.md. |
| Week 4 | Outreach lead; research share (stated) | Led cold outreach (SAS, Windsor, Canada, students); own reading share; survey form drafted. | week-04.md; research/study/questions-draft.json; outreach log [to create]. |
| Week 5 | Lead; SAS interview and user decision (stated for the events) | Follow-ups, set up the SAS interview, expert review prep, user-definition decision. | week-05.md; decisions-log.md. |
| Week 6 | Scope with SAS; feasibility, mockups, braille (proposed) | Scope decisions with SAS, feasibility and mockups, braille output idea. | week-06.md; impact-criteria-and-release.md. |
| Week 7 | Architecture and web app / back end (to confirm) | Architecture: web app plus hosted back end, iterative method. | week-07.md; system-analysis.md. |
| Weeks 8-9 | Prototypes P-A, P-C; measurements (stated: built prototypes; split to confirm) | Built and ran P-A (PDF, BRF braille) and P-C (voice) pipelines; measured tokens and cost. | prototypes/PA-pdf-outputs, PC-voice-tutor; week-08-09.md. |
| Week 10 | Release, run and cost log (proposed, final plan) | Prototype pipeline to release; run/cost log; Gemini runs. | prototype/runs.csv; final-plan-to-defense.md. |
| Defense prep | Web app, deploy, deck, demo (proposed, final plan) | Web app, deploy to Vercel, demo script, deck, decisions log. | prototypes/WEB-APP.md; decisions-log.md (Dec 16); defense-deck-plan.md. |

### Shrijana Karki

| Period | Role that week | What I did | Evidence |
|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | Member (to confirm) | GPU plan: reading and meetings. Sunk. | git history [confirm]. |
| Week 3 | Member; research and idea discussion (stated) | Idea discussion, own view on the blind-students idea. | week-03.md [confirm her notes]. |
| Week 4 | Research share (stated); further role to confirm | Reading share; helped draft survey questions. | research/summaries/ [confirm]; week-04.md. |
| Week 5 | Survey and student side (to confirm) | Survey responses (2 received); student-side needs. | research/study/responses/ [to create]; week-05.md. |
| Week 6 | User side and voice feature R4 (proposed) | User side: what students and SAS need from the voice feature (R4). | week-06.md (proposed role, confirm). |
| Week 7 | User needs for SAS and voice (to confirm) | User needs for SAS and the voice decision (PD-4). | week-07.md (role to confirm). |
| Weeks 8-9 | Voice prototype review (to confirm) | Listened to and checked P-C narration; reviewed script wording. | prototypes/PC-voice-tutor; week-08-09.md (role to confirm). |
| Week 10 | Consent, script, participants (proposed, final plan) | Consent and session script; recruiting participants for M2. | research/study/consent.md, session-script.md (planned). |
| Defense prep | M2 sessions, student voice (proposed, final plan) | M2 sessions and student-voice summary; defense point 5. | results/m2-comprehension.md (planned). |

### Aakriti Mainali

| Period | Role that week | What I did | Evidence |
|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | Member (to confirm) | GPU plan: reading and design notes. Sunk. | git history [confirm]. |
| Week 3 | Member; research and idea discussion (stated) | Idea discussion. | week-03.md [confirm her notes]. |
| Week 4 | Research share (stated); interview guide (member brief, to confirm) | Reading share; interview guide draft. | research/summaries/ [confirm]; member-briefs/aakriti.md. |
| Week 5 | SAS comparison with evidence (member brief, to confirm) | Comparing SAS answers with published evidence. | week-05.md; member-briefs/aakriti.md. |
| Week 6 | Requirements and accuracy criteria (proposed) | Requirements list and accuracy criteria (R1, Q). | week-06.md (proposed role); impact-criteria-and-release.md. |
| Week 7 | Problem statement, requirements (to confirm) | Problem statement and requirements traced to sources. | week-07.md (role to confirm). |
| Weeks 8-9 | Accuracy loop review (to confirm) | Reviewed P-D injected-error results; started the key-facts method. | prototypes/PD-accuracy-loop; week-08-09.md (role to confirm). |
| Week 10 | Test bed and M1 key facts (proposed, final plan) | Accuracy test bed: 100 inputs with answer keys, scoring. | prototypes/testbed/manifest.csv, slides_keys.csv. |
| Defense prep | M1 results, traceability, rubric (proposed, final plan) | M1 results, traceability, results summary, team rubric. | results/m1-accuracy.md, results/summary.md (planned). |

### Khemraj Adhikari

| Period | Role that week | What I did | Evidence |
|---|---|---|---|
| Weeks 1-2 (Sep 17-30) | Member (to confirm) | GPU plan: reading and meetings. Sunk. | git history [confirm]. |
| Week 3 | Member; research and idea discussion (stated) | Idea discussion. | week-03.md [confirm his notes]. |
| Week 4 | Research share (stated); contacts list (member brief, to confirm) | Reading share; contacts list. | research/summaries/ [confirm]; member-briefs/khemraj.md. |
| Week 5 | Replies log; SAS interview summary (to confirm; week-05 gap names Khemraj) | Replies log; SAS interview summary (questions A-K). | research/interviews/2026-11-24-sas.md (anonymised); week-05.md. |
| Week 6 | Scope limits, risks, option costs (proposed) | Scope limits and risks: what is out and why; cost of options. | week-06.md (proposed role). |
| Week 7 | Cost and load model, risks (to confirm) | Cost and load model (formulas). | week-07.md section 3 (role to confirm). |
| Weeks 8-9 | Cost tables check (to confirm) | Checked cost tables against P-A..P-D measurements and the dated price. | week-08-09.md; resource-and-cost-register.md (role to confirm). |
| Week 10 | M3, M4, cost register (proposed, final plan) | M3 time and M4 cost measurements; cost register. | prototype/runs.csv; resource-and-cost-register.md. |
| Defense prep | Hypotheses, risks, Q1, scaling (proposed, final plan) | Hypotheses final, risks, Q1 checks, scaling strategy. | docs/hypotheses-final.md, scaling section (planned). |

## 8. To do before submission

- Each member replaces their rows with real hours and marks each `logged` or `reconstructed`, with the source (git log, chat, calendar).
- Team decides the rate and cites its source; add a row to `decisions-log.md`.
- Abhinav replaces the Gemini and Claude lines with the Google AI console and subscription figures.
- Delete or clearly label this file MOCKUP so it is never read as evidence.
