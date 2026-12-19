# Reflective report: Abhinav Pandey (ER1, ER2, ER3 and Final)

**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

Built from the weekly log (`docs/weekly-log/`), `docs/decisions-log.md`, `docs/team-charter.md` and my reading notes (`docs/research/reading-notes/abhinav.md`). Checked line by line against those files on Dec 19. A bare `week-NN.md` means `docs/weekly-log/week-NN.md`. Every `[confirm: ...]` is something the repo does not show. Remove each by writing what is true. This document replaces the four separate scaffolds (`abhinav-er1.md` to `abhinav-final.md`) for one combined submission.

## My roles (from `docs/team-charter.md`)
- Team lead and idea owner: I proposed the problem (blind students and their course material).
- Outreach and the survey, together with Shrijana.
- Main prototype: PDF to explanation, Ask, and braille.
- I decided which prototypes to build, and I made the scheduling decisions (who does what and when).

The charter was reconstructed on Dec 19, not signed at the start.

---

## ER1 (weeks 1-4)

**1. What I believed.** I believed the GPU scaling plan was a strong project because it was technical and I liked it (commit Sep 30 "Add initial project plan and option B ideas"; `docs/decisions-log.md`, Oct 7; `docs/weekly-log/week-01-02.md`). [confirm: what I actually believed then]

**2. Alternatives and my choice.** Keep the GPU plan with a narrower scope and a real stakeholder, or find a new problem (decisions-log.md, Oct 7). During reading week we compared border wait times, bus arrivals, flaky tests and a food bank system, and most were already solved by existing apps (decisions-log.md, Oct 10 to 18). The idea of asking what problems blind students face came from me (week-03.md), because it started from people with a problem, not from a solution I liked. [confirm: why]

**3. Expected vs what happened.** I expected the idea to be easy to confirm. The reading showed real barriers, with graphics the main one, and a dependence on SAS and tools such as the APH Monarch (week-04.md). But the ER1 feedback, dated Nov 7, said our report was solution-oriented and in the future tense (`docs/feedback/feedback-nov-2026.md`). What we submitted on Oct 9 is not in the repo. [confirm: what we submitted]

**4. What changed.** A problem has to be shown before a product is named. I led direct outreach to the people in the system (about 14 emails to SAS offices, organisations and students, week-04.md and the charter; the outreach log with dates and replies is still to be written) while the team split the reading equally. Replies came in week 5.

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| Blind students face barriers in visual course material | Supported by literature, not yet by anyone local | week-04.md H1 |
| Braille hardware is the main tool | Modified: screen readers lead | week-04.md |
| The tool should save instructors time | Modified: framing moved to student access [confirm when] | week-04.md |

**6. Trade-off.** Time on cold outreach versus time reading my own share. Replies take days, so I sent emails first and read after. [confirm: cost to my reading]

**7. Earlier corrective actions.** Dropping the GPU plan on Oct 7 made the first weeks sunk work. The Nov 7 feedback asked for the problem as for whom, objectives, difficulties, why, consequences; the problem statement in week-07.md follows that form [confirm that I wrote it in response].

---

## ER2 (weeks 5-6)

**1. What I believed.** The product was for blind students first. [confirm]

**2. Alternatives and choice.** Student-first, SAS-first, or both. After the SAS interview with an advisor, the reply from the ACB Students president and two survey responses (week-05.md), I chose SAS staff and supporters as primary users, students and parents on their own as secondary, blind and low vision students as the people affected.

**3. Expected vs what happened.** I expected students to be the main user. The evidence said SAS describes material by hand, one request at a time. I changed the user definition and scope: lecture PDFs, papers, YouTube; books dropped (week-06.md). The draft requirements are R1 to R5 and N1 (explain visuals accurately, follow-up questions, braille, calm voice, PDFs/papers/video, no wrong information; week-06.md). The week 6 notes mark R2 as unconfirmed for that week, and `docs/decisions-log.md` (Dec 16) says R2 and R3 came from ER03 [confirm when each was added].

**4. What changed.** Accuracy had to come before features.

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| Students are the main user | Modified: SAS and supporters first | week-05.md |
| Books can be in scope | Rejected, dropped in week 6 | week-06.md |
| Instructor time is the problem | Rejected: mostly a training problem [confirm] | week-04.md (critic notes) |

**6. Trade-off.** Wide scope against the guide's rule to demonstrate what you claim. I kept the scope and planned prototypes for each part. [confirm]

**7. Earlier corrective actions.** ER1 feedback pushed me to write user and problem first. ER2 feedback (Nov 7) said responsibilities were not set. The charter that gives one area per member was written down on Dec 19 and is a reconstruction, so I cannot show it was done in response to that feedback [confirm what I actually did then].

---

## ER3 (weeks 7-9)

**1. What I believed.** The biggest unknown was whether AI could describe technical slides accurately, so we should build small and test rather than plan everything (week-07.md).

**2. Alternatives and choice.** Waterfall or iterative; phone, desktop or web; everything in the browser or a hosted back end. I chose iterative, a web app and a hosted back end, because the model key and tools such as poppler and liblouis cannot run in a browser. I also decided which four prototypes to build, one per open risk.

**3. Expected vs what happened.** Measured: $0.34 to $0.43 per 50-page lecture (P-A), 0 numbers lost in the braille round trip (1 word lost); the accuracy loop (P-D) caught 9 of 9 planted errors with 0 false alarms on 59 correct claims. But the voice prototype (P-C) added position words not in the description, and P-B missed equations inside paper text (week-08-09.md).

**4. What changed.** A writer should not grade itself, so the checker became a separate call that sees the slide image.

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| AI vision describes slides well enough | Modified: errors exist; the checker catches planted ones | prototypes/PD-accuracy-loop |
| A calm voice helps learning | Untested | week-08-09.md |
| Braille is not needed | Reopened when R3 appeared | decisions-log.md |

**6. Trade-off.** Frames plus captions for video used about four times fewer tokens than the whole video. [confirm which I chose and why]

**7. Earlier corrective actions.** The Oct 25 decision not to build braille was reopened on Dec 16, after R3 came from ER03 (decisions-log.md); that is later than the ER3 weeks. Prices double on Jan 1, 2027, so costs are quoted at both prices.

---

## Final (week 10 and defense prep)

**1. What I believed.** The release was good because the tests passed. [confirm]

**2. Alternatives and choice.** Freeze the describe prompt so the AI2D (90%) and ChartQA (88%) results stay valid, or fix the colour problem now. The describe prompt is frozen (`docs/ai-use-disclosure.md`); only the Ask prompt was fixed and re-tested (decisions-log.md, Dec 16). The same colour fix is still pending for the describe prompt.

**3. Expected vs what happened.** The Ask box refused the 3 off-slide questions and got 14 of 15 right, but once refused something the description already stated (`prototypes/P1-explain-and-ask/TEST-REPORT.md`; those answers were graded by the AI assistant and a second team member must re-grade). The braille check found a real bug on its first run: LaTeX backslashes were being eaten by the tool chain, and 26 of 136 numbers looked lost (`prototypes/P2-braille/TEST-REPORT.md`). Test bed v1 (100 items): 93% without the loop, 94% with it; the loop cost about 15 times more per item ($0.1085 against $0.0071), and it fixed 1 of 7 failed items. The two 95% intervals (86 to 97 and 88 to 97) overlap, so this is not evidence the loop helps (`prototypes/testbed/RESULTS.md`).

**4. What changed.** Automated checks catch what reading does not. Benchmark numbers say little about real UWindsor files. I put the prototypes behind one web app (axe-core: 0 violations on 10 screens, `prototypes/WEB-APP.md`; not yet tested with a screen reader or a blind user).

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| Describing figures is the bottleneck | Supported by our scan of 27 lecture PDFs: 376 of 1,852 pages mostly picture, 3% of figures described, 0 formulas | `docs/system-analysis.md` |
| Braille output is useful on a Monarch | Untested: no braille user yet | decisions-log.md |
| Only public slides were sent to Google | Confirmed; real student files not cleared with SAS or the privacy office | `docs/ai-use-disclosure.md` |

**6. Trade-off.** Quality versus comparability: a better describe prompt could change the benchmark, so I kept comparability and logged the fix as pending.

**7. Earlier corrective actions.** There is now a decisions log, daily log and test report. The weakness left: no blind user has tested it.

---

## What I would do differently
In my own words: "I would take up a different problem to solve given the constraints that it is very hard to contact someone who is blind itself that was a very painful task." I also want to learn from the wrong engineering-process decisions we made and not repeat them. [confirm: which decisions I mean; name two]

**Team takeaway:** we did good for the community while working under pressure, with limited time and resources, and still performed well.

## What I still don't understand
How the product behaves on real SAS files; whether the BRF is easy to read on a Monarch; whether a blind student at Windsor has the problem as the papers describe it. No blind user has tested Lectern.

## AI use
Claude and Gemini only (`docs/team-charter.md`): Claude Code for code, tests, deployment and drafting logs; Gemini is inside the product. Checked by tests, the accessibility checker, answer keys and reading each file. [confirm and complete]

## Hours and cost
My hours are in `docs/MOCKUP-hours-and-cost-register.md` (estimates, not logged). Replace them with real ones. [confirm: one place I judged something was not worth its cost]

---

## Reading I did: my 29-paper division (themes: AI image descriptions and accuracy; chart and diagram description and question answering; R1, R2)

Full entries, one per paper, are in `docs/research/reading-notes/abhinav.md`. The notes were prepared with Claude from abstracts and introductions, and I must check each against the paper.

**What I read.** 29 papers by the Dec 19 deadline: 15 from the PDF (abstract, introduction and conclusion) and 14 as abstract only, because they are paywalled and need the Leddy Library login. None is "no access".

**By type.** 11 user studies, 6 interview studies, 10 benchmarks or datasets, 1 literature review, 1 system paper without users. No survey studies, case studies or theses. Studies with blind or low vision people with a stated number add up to 312 participants (28 and 28 in #1 and #2, which may be the same group), plus about 9,000 VoiceOver users in the field study of #4. Only #8 (16 people) and #16 (12 people) test an AI description tool with BLV users.

**Key findings.**
- AI descriptions help but are not trusted enough: satisfaction 2.76 of 5 and trust 2.43 of 4 (#8); blind people over-trust captions unless errors are stressed (#3, #7). This is the basis of R1, N1 and the separate accuracy checker.
- Models invent content (#14, #15) and chart summaries contain factual errors (#23).
- Context improves descriptions (#16, #12, #13), and what people want depends on the scenario (#1, #2). So a slide is described with its lecture text.
- People want to ask for specific values (#19, 22 interviews), which supports the Ask box (R2).
- Math in figures is the weakest area: best model 49.9% on MathVista, 10.4 points below humans (#26).
- Benchmark numbers do not carry over to real files (#17, #20); our ChartQA and AI2D scores (88% and 90%) come from the benchmarks in #21 and #22.

**Against our project.** Human-written alt text is also scarce and incomplete (50% mention extrema, 31% mention trends in #29), so AI is not the only weak link. Descriptions should change with the user's goal (#1, #2), but our describe prompt is one frozen prompt. No paper I read tested lecture slides with blind students.

**To do (member).** Check each entry against the paper, fill in affiliations for the 14 abstract-only papers, and confirm the published venue of the arXiv papers before citing them.

---

## Competencies and Learning Outcomes
| Competency | LO | Artifact | Why it shows this |
|---|---|---|---|
| Scientific method | A.1 | week-04.md hypotheses H1-H4 | Hypotheses written before testing |
| Justifying through literature | B.1 | `docs/research/reading-notes/abhinav.md`; week-04.md | Claims tied to papers |
| Human-centred design | D.1 | week-05.md, week-06.md | Primary and secondary users, scope cut |
| Engineering vs development | A.1 | week-07.md decisions table | Each choice has a rejected option |
| Evaluating technical consequences | C.1 | week-08-09.md; decisions-log.md Dec 16 | Cost, time and accuracy measured |
| Producing added value | D.1 | `prototypes/WEB-APP.md` | Upload, ask, download braille |
| Organizing teams | G.1 | team-charter.md | Roles, deadlines, how we decided |
| Professionalism | G.1 | ai-use-disclosure.md | AI use and privacy limit disclosed |

---

## If I were an employee: salary I would ask
**CAD $150,000 per year.** This is my own figure. I would ask for it because of what I did and can show:

- **Requirements and problem framing:** moved from a solution I liked to a documented problem, then to R1-R5 and N1 (week-04 to week-06.md).
- **Stakeholder outreach and survey:** led about 14 cold emails, an SAS interview and a survey; reached people who are hard to reach (week-04.md, week-05.md).
- **System design:** iterative method, web app, hosted back end, each with a rejected option (week-07.md, system-analysis.md).
- **AI pipeline:** PDF to explanation, Ask, braille, with a separate accuracy check; cost measured per lecture ($0.34 to $0.43 per 50 pages in P-A).
- **Accessibility:** a web app with 0 axe-core violations on 10 screens (not yet tried with a screen reader or a blind user), and braille files for the Monarch.
- **Testing:** test bed of 100 items with answer keys (93% without the loop, 94% with it); a braille bug found by a check, not by reading.
- **Deployment:** live example on Vercel (uploads run only on our own server); AWS designed and costed, not built (`docs/deployment-architecture.md`).
- **Leading a team:** four people, soft deadlines, a lead who decided scope and prototypes.

The value is that I can take an unclear problem to a working, measured, documented product with a small team and a tight budget. [confirm: this is the lead's figure; change it if the lead chooses]
