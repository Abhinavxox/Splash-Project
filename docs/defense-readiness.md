# Defense readiness (Dec 19, 2026)

One place to see whether we are ready. The full checklist is `splash-guide-checklist.md` (153 guide items + FP-01..FP-19 from the instructor's email). This page groups what is still open into what we can do, who does it, and what it unlocks.

**Where we stand:** 18 Done, 89 Partial, 46 Missing (master table). Most "Missing" items are one of four things: the 16 reflections, the team rubric, real-user evidence, and a few one-slide answers.

## 1. Evidence that Lectern helps (FP-11, P2-06, P4-05, P4-12, M2)

Two tracks, rules fixed in advance in `test-protocol.md`:

| Track | Status | Next step | Who |
|---|---|---|---|
| A. Test bed re-run (week 11) | Rules fixed; v1 = 93%; checker fix partly tested | Run on the lead's go (≈$3–8) | Lead says when |
| B. A real person | Rules fixed; session plan in `user-test-plan.md` | Lead adds the person; write answer keys first | Lead + Shrijana |

Until either runs, the deck says plainly: accuracy measured, comprehension not yet.

## 2. Open items by owner

### Everyone (each for themselves)
- [ ] Read `weekly-report-weeks1-11.md`; fix your own rows (P3-05, FP-03)
- [ ] Replace your MOCKUP hours with real estimates (P2-17, P2-19)
- [ ] Write your own reflections, ER1, ER2, ER3, Final, and commit them from your own GitHub account (P3-58..73, P4-21, P4-22). 10% of the grade.
- [ ] Add your row to the AI-use disclosure (P4-24)

### Team (one meeting, about 1 hour)
- [ ] Team rubric: our criteria, why, quality model, evidence, limits (P3-11..15)
- [ ] Compare it with the course rubric: agree / disagree / keep / revise (P3-18..20)
- [ ] Competency map: each of the 15 competencies → one artifact + one sentence (P3-22..38, FP-06)
- [ ] Team charter: roles, how we decided, how we communicated (P3-06, P3-07, P3-10)
- [ ] Hourly rate decision with a source (cost register)
- [ ] Collaboration with other teams: none or list (P4-25)

### Owners named in the plan
| Item | Checklist | Owner |
|---|---|---|
| Scaling strategy: organisation, privacy and people, not just AWS | P4-15 | Khemraj |
| Hypotheses: final status of H1–H4 with evidence | P4-16, P1-06 | Khemraj |
| Hand-check 10 test bed items (critic calibration) | P3-17 | Aakriti |
| Final team report | P3-55 | Aakriti, with all |
| Screen reader walk-through (VoiceOver/NVDA) | Q1, P4-09 | Khemraj |
| Demo rehearsal + backup video | FP-10 | Abhinav |

## 3. The 15-minute deck (FP-19)

The instructor wants learning and evidence, not a chronology. 13 slides, about 1 minute each, plus a 3-minute demo. The current 25-slide deck becomes the appendix for Q&A.

| # | Slide | What it shows | Evidence on screen | FP items | Time |
|---|---|---|---|---|---|
| 1 | Lectern in one line | Problem → who → what we built | Live site | — | 0:30 |
| 2 | How we found the problem | GPU idea dropped; blind students; desk research + outreach; SAS interview | Feedback, interview, sources | FP-05, FP-14 | 1:00 |
| 3 | Who it's for | Users, stakeholders, us as stakeholders | Stakeholder table | FP-05 | 0:45 |
| 4 | Requirements and scope | R1–R5, N1; what we left out and why | Requirements table, scope decision | FP-07, FP-17 | 1:00 |
| 5 | Our process, as it really happened | Iterative loops with dates; reconstructed log said openly | Git history, test bed versions | FP-02, FP-04, FP-08 | 1:00 |
| 6 | Design decisions and trade-offs | 4 choices: web app, AI + SAS check, frames+captions, Vercel now / AWS later | Week 7 table, cost numbers | FP-17 | 1:00 |
| 7 | **Demo** | Explain → Ask → Listen → Braille → SAS review | Live | FP-10 | 3:00 |
| 8 | Validation | Test bed 93%; loop barely helped (and what we did); user evidence or "not yet" | RESULTS.md, test-protocol.md | FP-11 | 1:15 |
| 9 | Cost and impact | Cost per lecture, per month; hours | Cost register | FP-12 | 0:45 |
| 10 | Challenges, what worked, what didn't | 3 real ones: GPU pivot, braille backslash bug, accuracy loop cost 15× for +1 item | Bug report, test bed | FP-09, FP-18 | 1:00 |
| 11 | Course concepts → artifacts | 5 concepts, each one artifact | Competency map | FP-06, FP-01 | 0:45 |
| 12 | What changed in our thinking | Assumptions reconsidered; what we'd do differently | Reflections | FP-13, FP-14, FP-15 | 1:00 |
| 13 | Met, unmet, limits | Honest two-column slide | Checklist | FP-16 | 0:30 |
| | | | | **Total** | **14:30** |

**Rules for the deck:** every number has its file; no MOCKUP content; failures stay in; say "reconstructed" where it was.

## 4. Order of work

1. Today: everyone reads the report and fixes their rows; team meeting for rubric, competency map, charter.
2. Lead decides when to run Track A and adds the Track B person.
3. Build the 13-slide deck from section 3; fill slide 8 with whatever evidence exists.
4. Two timed rehearsals, backup video.

## Final deck as built (Dec 19)

Deck: https://claude.ai/artifact/6bfWpJKU17NZeZmAspQQ9i (21 slides, detailed; speak fast). The 25-slide week-by-week deck stays as the Q&A appendix.

| Part | Slides | Presenter |
|---|---|---|
| Intro and problem statement | 1 cover, 2 problem statement | Abhinav |
| How we found the problem, reading, what we heard, process | 3–5, 7 | Shrijana |
| Requirements | 6 | Aakriti |
| Design, system, prototypes, algorithm, demo | 8–12 | Abhinav |
| Test bed design and results, validation with people, concepts | 13–15, 19 | Aakriti |
| Cost, deployment, trade-offs | 16–18 | Khemraj |
| What changed; met and unmet | 20, 21 | Shrijana; Khemraj then Abhinav |

Presenter split is a proposal; team to confirm. Placeholders on the slides (red): survey answers, user-session results, team hours, "no blind student has tested it" line.
