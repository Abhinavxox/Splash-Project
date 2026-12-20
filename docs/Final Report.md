# Lectern: Final Team Report

**COMP 8117 · SPLASH · Final milestone**
**Team:** Abhinav Pandey (lead), Shrijana Karki, Aakriti Mainali, Khemraj Adhikari
**Date:** December 20, 2026
**Live site:** https://lectern-abhinavxoxs-projects.vercel.app · **Repository:** https://github.com/Abhinavxox/Splash-Project
**Defense deck:** `docs/deck-final/` (28 slides) · **Speaker scripts:** `docs/deck-final/speaker-scripts.md`

---

## How to read this report

This is the team report for the final milestone. It traces how the project evolved: what we believed, what we found, what we changed and why. Each section points to the file that backs it. Each member's own reflective report is separate and individual (section 11).

---

## 1. The problem, as we now understand it

Blind and low vision students often can't get the meaning of diagrams, charts, formulas and on-screen video in their course material on their own. A screen reader reads text only; a visual with no written description is skipped or read as "image". In technical courses the key information (values, relationships, steps, formulas) is often only in the visual. Today, support staff (Student Accessibility Services, SAS) write those descriptions by hand. AI can describe images, but it can get details wrong, and a blind student cannot see the slide to catch the error.

**Lectern** explains each visual in words, makes braille, and can narrate. Every claim is checked against the slide before a student sees it, and anything uncertain goes to a person.

**How this understanding changed**

| When | We believed | What changed it | Now |
|---|---|---|---|
| Weeks 1–2 | A GPU-scaling project for a fictional startup | Professor and GA feedback: no real, documented problem | Dropped (`decisions-log.md`, Oct 7) |
| Week 3–4 | The problem is instructors' time | Reading and the SAS interview: training instructors is not a software problem | Student access |
| ER2 | Students wait a long time | Published turnaround is days, not weeks (`Progress Report 02.md`) | The problem is quality and completeness, not delay |
| Week 5–6 | Students are the main user | SAS advisor interview; P1 later said they'd rather get it from SAS after checking | SAS first, students directly affected |

## 2. Scope

| In scope | Left out on purpose |
|---|---|
| Lecture slide PDFs, research papers, YouTube lectures (frames + captions) | Books, exams, whiteboards, lab tools |
| Diagrams, charts, formulas, tables | Extra features the SAS advisor suggested |
| Output: explanation (HTML), narration, braille (BRF) | Follow-up questions (Ask, R2): built, then removed Dec 20 (section 4) |

## 3. Stakeholders and users

SAS staff are the primary user: they upload, review only flagged slides, approve, and send the student a link or braille file. Blind and low vision students use it with their own screen reader or braille display. Parents and helpers are secondary users. Instructors supply material and are deliberately not asked to change anything. The university would pay. We count ourselves as stakeholders: our time and budget shaped the scope. (Deck slides 8–9; `weekly-log/week-06.md`.)

**Evidence from people:** SAS accessibility advisor interview (Nov 24, `research/interviews/`); ACB Students president (email); one blind student test session, P1 (`results/user-tests/P1-session.md`). About 14 outreach emails brought few replies: reaching users was our hardest constraint.

## 4. Requirements

| ID | Requirement | How it is tested |
|---|---|---|
| R1 | Explain visuals accurately | Test bed, 100 items; coverage on 20 lecture slides |
| R2 | Braille for embossers and the APH Monarch | Round trip back to print |
| R3 | Calm voice that explains like a tutor | Every narration line checked against the explanation |
| R4 | Lecture PDFs, papers, YouTube | Prototype P-B |
| N1 | No wrong information | Accuracy loop + SAS review |

**Change on Dec 20: follow-up questions removed.** The original R2, "Answer follow-up questions" (built Dec 16, 14 of 15 correct in testing), was removed from the app, server, website and deck by the lead's decision. Requirements were renumbered R1–R4. *Reason: [lead to state; also to add in `decisions-log.md`].*

## 5. Process

We worked iteratively, because accuracy was unknown until measured: each loop ended with evidence and a decision, and the expert reviews were our gates.

| Phase | Weeks | Outcome |
|---|---|---|
| Problem discovery | 3–5 | 116 papers, outreach, SAS interview, ER1 |
| Requirements | 6 | R1–R4, N1 with tests, ER2 |
| Design | 7 | Design decisions table, architecture, cost model, ER3 |
| Prototypes | 8–9 | P-A to P-D, one per risk, each measured |
| Integrate, deploy, test | 10 | Full app, Vercel, test bed v1 |
| Fix root causes | 11 | Stricter, cheaper checker on the same frozen test set |
| Final evidence | 12 | Strict re-grade, coverage, narration check, AI reviewer, user session P1 |

**Honest note:** the weekly log (`weekly-log/`) was reconstructed on Dec 16–19 from git history, emails and review feedback. We say so wherever it is used.

**Team and roles** (`team-charter.md`): Abhinav led the idea and decisions and built the main prototype and outreach; Shrijana kept the team moving, ran outreach and the survey, and built the voice prototype; Aakriti reviewed existing tools and owned the test numbers; Khemraj reviewed existing tools and built the YouTube and other-inputs prototype. All four read about 29 papers each.

## 6. Design and architecture

Upload → split pages (poppler; frames + captions for video) → describe (gemini-3.6-flash, structured JSON) → **check every claim against the slide, fix, recheck, flag** → SAS reviews flagged slides → Explain / Listen / Braille. (Deck slides 14–17; `system-analysis.md`; `deployment-architecture.md`.)

| Choice | Rejected | Why |
|---|---|---|
| Web app + hosted back end | Installed app | Works on any device with the student's own screen reader |
| AI writes, SAS checks | Fully manual / fully automatic | Removes the manual step; a person catches AI errors |
| Separate checker | Trust one pass | Blind users can't see a wrong description |
| Braille as BRF | Own format | Embossers and the Monarch read it directly |
| Video as frames + captions | Whole video | About 4× fewer tokens (measured in P-B) |
| Vercel now, AWS to scale | AWS now | No budget; AWS designed and costed, not built |

## 7. Evidence

### 7.1 Accuracy (R1) · `prototypes/testbed/`
100 questions with known answers (30 science diagrams, 30 charts, 20 equations, 20 real lecture slides). Lectern explains each visual; a separate step answers from the explanation only. Grading: exact rules first, then a **strict critic** (a different model that sees only question, key and answer; seven rules, e.g. anything missing or one wrong detail is wrong).

| Type | Correct |
|---|---|
| Science diagrams | 28 of 30 |
| Charts | 26 of 30 |
| Equations | 19 of 20 |
| Real lecture slides | 20 of 20 |
| **Overall** | **93 of 100** (95% range 86–97) |

The strict critic gave the same result as the original critic; no item changed. The first strict run failed 7 formulas only for trailing punctuation; we made the formatting rule explicit and re-ran all 100. Both runs are kept (`STRICT-AND-COVERAGE.md`).

### 7.2 Coverage · `prototypes/testbed/coverage.json`
One model listed the facts on each of 20 real lecture slides from the image alone; a second checked each against Lectern's explanation. **165 of 183 facts covered (90%)**; 14 of 20 slides fully covered. Limits: model-made fact lists, one run.

### 7.3 Accuracy loop and checker · `prototypes/PD-accuracy-loop/`, `testbed/week11/`
v1 loop: 9 of 9 planted errors caught, but on the test bed it fixed only 1 of 7 failures at 15× the cost. Week 11 root-cause fix: 25 of 27 planted errors caught, 0 false alarms in 5 runs, half the cost.

### 7.4 Braille (R2) · `results/p2-braille/`
Round trip back to print: 136 of 136 numbers survive (after fixing a bug where braille translation dropped backslashes).

### 7.5 Narration (R3) · `prototype/out/lecture2/narration/`
The script is written only from the checked explanation and explains what the data means; every line is re-checked. 25 of 25 lines confirmed on the 3 example slides.

### 7.6 Validation with people · `results/user-tests/`
- **P1** (blind student, VoiceOver): with Lectern, answered the image question correctly; with the PDF alone, "couldn't get the pictures" and guessed. Understanding 4 of 5 vs 1 of 5. Taught us the check badge isn't understood and that P1 prefers SAS-checked material. *Protocol deviation stated in the file: answer keys were not committed before the session.*
- **AI reviewer** (gemini-3.5-flash-lite, `ai-review/`): no wrong statements on 3 slides, but it rated slide 23 5 of 5 where P1 found it confusing. An AI check is not enough alone; SAS review stays.

### 7.7 Engineering quality
97 automated tests (66 back end, 31 front end) after the Ask removal; accessibility checker 0 problems on 10 screens in light, dark, high contrast and 200% text.

## 8. Success criteria: met and unmet

Criteria were fixed in advance in `impact-criteria-and-release.md`.

| # | Criterion | Threshold | Result | Status |
|---|---|---|---|---|
| M1 | Accuracy: key-fact recall | ≥ 80% | 90% coverage (model-judged, not the two-person reference lists planned); 93/100 test bed | Met in substance; method differs from plan |
| M2 | Comprehension with real users | ≥ 70% and +30 points vs PDF, per participant | One participant: image question right with Lectern, guessed with PDF; understanding 4 vs 1 | **Not established** (one person) |
| M3 | Time without a person | ≤ 10 min per lecture | Pipeline runs in minutes; SAS review adds a person by design | Partly; design changed to keep a person |
| M4 | Cost | ≤ CAD $2 per 50-slide lecture | $0.34–0.43 described; **$2.76–2.85 USD** with the accuracy check | Met without the check; **not met with it** |
| Q1 | Screen-reader quality | All checks pass | 0 automated problems; VoiceOver used by P1 | Met (automated); manual NVDA run not done |

**Not yet:** only one blind student has tested it; not tried on a real Monarch; math braille is not proper math braille code; uploads run on our laptop only.

## 9. Cost and resources

All AI use so far: about $14.40, mostly the test bed. Per input (deck slide 23): 50-page lecture described $0.34–0.43; explained and checked $2.76–2.85; with narration $4.88–4.97; 1-hour YouTube lecture $0.08. The check is the largest cost: the price of accuracy first. Team hours: `MOCKUP-hours-and-cost-register.md` still holds **mock** hours; each member must replace their own before this report is final.

## 10. Scaling

Vercel today; AWS designed (CloudFront + S3, API Gateway + Lambda, SQS, Fargate workers, DynamoDB): about $4 of compute for 500 lectures a month, with the AI model over 99% of cost. The real blockers are not compute: a paid model key for privacy (free-tier data may be used by Google), FIPPA/AODA compliance (`compliance-notes.md`), SAS adopting the review step, and reaching more blind students (the SAS advisor offered to resend our study in January).

## 11. Reflection

**What changed in our thinking.** Saving instructors' time became student access. Students as main user became SAS first. "An AI checker fixes accuracy" became "it barely did; fix the cause". "Blind users will be easy to reach" became the hardest part of the project.

**What we would do differently.** Pick a problem whose users we can reach; log decisions every week from day one; test with real users earlier.

**Team takeaway.** We did good for the community, under pressure, with limited time and resources.

**Individual reflective reports.** Each member writes their own, in their own words, and commits it from their own GitHub account (`docs/reflections/`). Drafts prepared as scaffolds are in `docs/reflections/drafts/`; they are not the submitted reflections.

| Member | Final reflection |
|---|---|
| Abhinav Pandey | `docs/reflections/abhinav-final.md` *(to commit)* |
| Shrijana Karki | `docs/reflections/shrijana-final.md` *(to commit)* |
| Aakriti Mainali | `docs/reflections/aakriti-final.md` *(to commit)* |
| Khemraj Adhikari | `docs/reflections/khemraj-final.md` *(to commit)* |

## 12. AI use

Gemini is part of the product (describe, check, narrate). Claude was used as an engineering assistant for code, tests, documents and analysis; it produced no evidence (no interview, survey, user or hours data). Full disclosure, with how outputs were verified: `ai-use-disclosure.md`. Each member confirms their own row.

## 13. Artifact index

| What | Where |
|---|---|
| Defense deck and speaker scripts | `docs/deck-final/`, `docs/deck-final/speaker-scripts.md` |
| Decisions | `docs/decisions-log.md` |
| Weekly log (reconstructed) | `docs/weekly-log/` |
| Reading notes (116 papers) | `docs/research/reading-notes/` |
| Interviews and user session | `research/interviews/`, `results/user-tests/` |
| Prototypes P-A to P-D | `prototypes/` |
| Test bed, strict critic, coverage | `prototypes/testbed/` |
| App and server | `webapp/`, `prototype/` |
| Deployment and AWS design | `deploy/`, `docs/deployment-architecture.md` |
| Compliance | `docs/compliance-notes.md` |
