# Reflective report: Abhinav Pandey (ER1, ER2, ER3 and Final)

**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

Built from the weekly log, decisions log, team charter and the papers in my reading division. Every `[confirm: ...]` is something the repo does not show. Remove each by writing what is true. This document replaces the four separate scaffolds (`abhinav-er1.md` to `abhinav-final.md`) for one combined submission.

## My roles (from `docs/team-charter.md`)
- Team lead and idea owner: I proposed the problem (blind students and their course material).
- Outreach and the survey, together with Shrijana.
- Main prototype: PDF to explanation, Ask, and braille.
- I decided which prototypes to build, and I made the scheduling decisions (who does what and when).

The charter was reconstructed on Dec 19, not signed at the start.

---

## ER1 (weeks 1-4)

**1. What I believed.** I believed the GPU scaling plan was a strong project because it was technical and I liked it (commit Sep 30; decisions-log.md, Oct 7). [confirm: what I actually believed then]

**2. Alternatives and my choice.** Keep the GPU plan with a narrower scope, compare other ideas, or ask what problems blind students face. I proposed the last one (week-03.md) because it started from people with a problem, not from a solution I liked. [confirm: why]

**3. Expected vs what happened.** I expected the idea to be easy to confirm. The reading showed real barriers, with graphics the main one, and a dependence on SAS and tools such as the APH Monarch (week-04.md). But the ER1 feedback said our report was solution-oriented and in the future tense (feedback-nov-2026.md). [confirm: what we submitted]

**4. What changed.** A problem has to be shown before a product is named. I led direct outreach to the people in the system (about 14 emails to SAS offices, organisations and students; the outreach log with dates and replies is still to be written) while the team split the reading equally.

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| Blind students face barriers in visual course material | Supported by literature, not yet by anyone local | week-04.md H1 |
| Braille hardware is the main tool | Modified: screen readers lead | week-04.md |
| The tool should save instructors time | Modified: framing moved to student access [confirm when] | week-04.md |

**6. Trade-off.** Time on cold outreach versus time reading my own share. Replies take days, so I sent emails first and read after. [confirm: cost to my reading]

**7. Earlier corrective actions.** Dropping the GPU plan on Oct 7 made the first weeks sunk work. I rewrote the problem as for whom, objectives, difficulties, why, consequences.

---

## ER2 (weeks 5-6)

**1. What I believed.** The product was for blind students first. [confirm]

**2. Alternatives and choice.** Student-first, SAS-first, or both. After the SAS interview with an advisor, the reply from the ACB Students president and two survey responses (week-05.md), I chose SAS staff and supporters as primary users, students and parents on their own as secondary, blind and low vision students as the people affected.

**3. Expected vs what happened.** I expected students to be the main user. The evidence said SAS describes material by hand, one request at a time. I changed the user definition and scope: lecture PDFs, papers, YouTube; books dropped (week-06.md). I wrote requirements R1 to R5 and N1 (explain visuals accurately, follow-up questions, braille, calm voice, PDFs/papers/video, no wrong information).

**4. What changed.** Accuracy had to come before features.

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| Students are the main user | Modified: SAS and supporters first | week-05.md |
| Books can be in scope | Rejected, dropped in week 6 | week-06.md |
| Instructor time is the problem | Rejected: mostly a training problem [confirm] | week-04.md, week-06.md |

**6. Trade-off.** Wide scope against the guide's rule to demonstrate what you claim. I kept the scope and planned prototypes for each part. [confirm]

**7. Earlier corrective actions.** ER1 feedback pushed me to write user and problem first. ER2 feedback said responsibilities were not set, so I assigned one area per member (the charter), still to be confirmed by each.

---

## ER3 (weeks 7-9)

**1. What I believed.** The biggest unknown was whether AI could describe technical slides accurately, so we should build small and test rather than plan everything (week-07.md).

**2. Alternatives and choice.** Waterfall or iterative; phone, desktop or web; everything in the browser or a hosted back end. I chose iterative, a web app and a hosted back end, because the model key and tools such as poppler and liblouis cannot run in a browser. I also decided which four prototypes to build, one per open risk.

**3. Expected vs what happened.** Measured: $0.34 to $0.43 per 50-page lecture (P-A), no numbers lost in the braille round trip; the accuracy loop (P-D) caught 9 of 9 planted errors with 0 false alarms on 59 correct claims. But the voice prototype (P-C) added position words not in the description, and P-B missed equations inside paper text (week-08-09.md).

**4. What changed.** A writer should not grade itself, so the checker became a separate call that sees the slide image.

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| AI vision describes slides well enough | Modified: errors exist; the checker catches planted ones | prototypes/PD-accuracy-loop |
| A calm voice helps learning | Untested | week-08-09.md |
| Braille is not needed | Reopened when R3 appeared | decisions-log.md |

**6. Trade-off.** Frames plus captions for video used about four times fewer tokens than the whole video. [confirm which I chose and why]

**7. Earlier corrective actions.** The Oct 25 decision not to build braille was reopened. Prices double on Jan 1, 2027, so costs are quoted at both prices.

---

## Final (week 10 and defense prep)

**1. What I believed.** The release was good because the tests passed. [confirm]

**2. Alternatives and choice.** Freeze the describe prompt so the AI2D and ChartQA results stay valid, or fix the colour problem now. I froze the describe prompt and fixed only the Ask prompt, then re-tested (decisions-log.md, Dec 16).

**3. Expected vs what happened.** The Ask box refused the 3 off-slide questions and got 14 of 15 right, but once refused something the description already stated. The braille check found a real bug on its first run: LaTeX backslashes were being eaten by the tool chain. Reading would not have caught it (TEST-REPORT.md). Test bed v1 (100 items): 93% without the loop, 94% with it; the loop cost about 15 times more.

**4. What changed.** Automated checks catch what reading does not. Benchmark numbers say little about real UWindsor files. I put the prototypes behind one web app (accessibility checker: 0 problems on 10 screens).

**5. Assumptions.**
| Assumption | Status | Evidence |
|---|---|---|
| Describing figures is the bottleneck | Supported by the PDF scan [confirm figures and path] | docs/ evidence |
| Braille output is useful on a Monarch | Untested: no braille user yet | decisions-log.md |
| Only public slides were sent to Google | Confirmed; real student files not cleared | ai-use-disclosure.md |

**6. Trade-off.** Quality versus comparability: a better describe prompt could change the benchmark, so I kept comparability and logged the fix as pending.

**7. Earlier corrective actions.** There is now a decisions log, daily log and test report. The weakness left: no blind user has tested it.

---

## What I would do differently
In my own words: "I would take up a different problem to solve given the constraints that it is very hard to contact someone who is blind itself that was a very painful task." I also want to learn from the wrong engineering-process decisions we made and not repeat them. [confirm: which decisions I mean; name two]

**Team takeaway:** we did good for the community while working under pressure, with limited time and resources, and still performed well.

## What I still don't understand
How the product behaves on real SAS files; whether the BRF is easy to read on a Monarch; whether a blind student at Windsor has the problem as the papers describe it. No blind user has tested Lectern.

## AI use
Claude Code for code, tests, deployment and drafting logs; Gemini is inside the product. Checked by tests, the accessibility checker, answer keys and reading each file. [confirm and complete]

## Hours and cost
My hours are in `docs/MOCKUP-hours-and-cost-register.md` (estimates, not logged). Replace them with real ones. [confirm: one place I judged something was not worth its cost]

---

## Reading I did: my 29-paper division (themes: AI image descriptions and accuracy; chart and diagram description and question answering; R1, R2)

Deadline was Dec 19. I could open 15 of 29 as PDF. Notes below are from the abstract and introduction of each; [member to add: deeper details from the full text].

**Read (PDF available)**
- **#8 Investigating Use Cases of AI-Powered Scene Description Applications for BLV People (2024).** Two-week diary study, 16 BLV participants, an AI description app. Users scored descriptions 2.76 of 5 for satisfaction and 2.43 of 4 for trust. Bore on us: AI descriptions are useful but not trusted enough, so we added a checker and an accuracy badge.
- **#12 Context Matters for Image Descriptions for Accessibility (2022).** Study with BLV raters; argues referenceless metrics ignore context, which BLV users value. Bore on us: a description should depend on where the figure sits in the lecture, so Lectern reads each slide with its context. [confirm]
- **#13 Concadia (2021).** 96,918 Wikipedia images with descriptions, captions and context; descriptions replace an image, captions add to it; adding the surrounding text helps generation. Bore on us: we need descriptions that stand in for the figure, not captions.
- **#14 A Survey on Hallucination in Large Vision-Language Models (2024).** Defines hallucination (text that disagrees with the image), its causes and ways to reduce it. Bore on us: the reason for requirement N1 and the separate checker.
- **#15 Evaluating Object Hallucination in Large Vision-Language Models (2023).** Finds the models mostly suffer from severe object hallucination and proposes POPE, a polling-based test. Bore on us: our planted-error test (P-D) follows the same idea of probing for invented content.
- **#16 Context-Aware Image Descriptions for Web Accessibility (2024).** Chrome extension feeding page context to GPT-4V; 12 BLV participants preferred context-aware descriptions. Bore on us: supports describing a slide with its surrounding text.
- **#17 Captioning Images Taken by People Who Are Blind (2020).** VizWiz-Captions: over 39,000 images from blind users, five captions each; algorithms perform poorly on such real-world images. Bore on us: benchmark scores will not transfer to real files, so we test on real UWindsor PDFs.
- **#20 Chart-Text (2018).** Automated chart description; 99.72% chart-type accuracy, 78.9% data extraction accuracy, five chart types. Bore on us: older pipelines lose a fifth of the data; a vision model avoids the extraction step.
- **#21 ChartQA (2022).** Benchmark of 9.6K human-written and 23.1K generated chart questions; models still struggle with complex reasoning. Bore on us: our reported ChartQA number (88%) comes from this benchmark.
- **#22 A Diagram Is Worth A Dozen Images (2016).** AI2D: over 5,000 diagrams and 15,000 questions. Bore on us: the source of our diagram benchmark (90%).
- **#23 Chart-to-Text (2022).** 44,096 charts; models write fluent summaries but hallucinate and make factual errors. Bore on us: confirms that chart summaries need checking.
- **#24 VisText (2023).** 12,441 chart-caption pairs; captions with perceptual and cognitive content; six categories of model error. Bore on us: shows what a useful chart description should contain.
- **#25 SciCap (2021).** Over two million figures from 290,000 arXiv papers; graph plots are the main type (19.2%); the captioning task is hard. Bore on us: scientific figures are a harder case than photos.
- **#26 MathVista (2023).** 6,141 visual math examples; best model (GPT-4V) 49.9%, 10.4 points below humans. Bore on us: formulas and math figures are our weakest area and need a check before braille.
- **#29 A Dataset of Alt Texts from HCI Publications (2022).** Only 50% of author-written alt texts mention extrema and 31% mention trends. Bore on us: human-written alt text is also incomplete, so "AI writes, SAS checks" is not worse than the status quo.

**Not read in this draft: [member to add].** These need the Leddy Library login:
- #1 Going Beyond One-Size-Fits-All Image Descriptions (2021)
- #2 "Person, Shoes, Tree. Is the Person Naked?" (2020)
- #3 Understanding Blind People's Experiences with Computer-Generated Captions (2017)
- #4 Automatic Alt-text (2017)
- #5 Twitter A11y (2020)
- #6 Caption Crawler (2018)
- #7 ImageExplorer (2022)
- #9 "It's Complicated": (Mis)Representation in Image Descriptions (2021)
- #10 Rich Representations of Visual Content for Screen Reader Users (2018)
- #11 Effect of Computer-Generated Descriptions on Photo-Sharing (2017)
- #18 Accessible Visualization via Natural Language Descriptions (2022)
- #19 Communicating Visualizations without Visuals (2022)
- #27 FigurA11y (2024)
- #28 Toward supporting quality alt text in computing publications (2022)

Several unread ones are the user-study papers with BLV participants (#1, #2, #18, #19); read them first, since the ones I read are mostly benchmarks and system papers.

**Synthesis.** My reading established three things for the project. (1) AI descriptions of figures are useful but not reliable: they hallucinate (#14, #15, #23) and BLV users trust them only partly (#8). That is the basis of R1, N1 and the separate accuracy checker. (2) Context matters (#12, #13, #16), so a slide is described as part of a lecture. (3) Benchmarks (ChartQA, AI2D, MathVista) are a place to measure, but real-user images behave differently (#17), and math figures are hardest (#26). One finding that goes against our hypothesis: human-written alt text is also often incomplete (#29), so we cannot say AI is the only weak link, and of the papers I read, none tested lecture-slide description with BLV students.

---

## Competencies and Learning Outcomes
| Competency | LO | Artifact | Why it shows this |
|---|---|---|---|
| Scientific method | A.1 | week-04.md hypotheses H1-H4 | Hypotheses written before testing |
| Justifying through literature | B.1 | paper reading (above); week-04.md | Claims tied to papers |
| Human-centred design | D.1 | week-05.md, week-06.md | Primary and secondary users, scope cut |
| Engineering vs development | A.1 | week-07.md decisions table | Each choice has a rejected option |
| Evaluating technical consequences | C.1 | week-08-09.md; decisions-log.md Dec 16 | Cost, time and accuracy measured |
| Producing added value | D.1 | prototypes/WEB-APP.md | Upload, ask, download braille |
| Organizing teams | G.1 | team-charter.md | Roles, deadlines, how we decided |
| Professionalism | G.1 | ai-use-disclosure.md | AI use and privacy limit disclosed |

---

## If I were an employee: salary I would ask
**CAD $150,000 per year.** This is my own figure. I would ask for it because of what I did and can show:

- **Requirements and problem framing:** moved from a solution I liked to a documented problem, then to R1-R5 and N1 (week-04 to week-06.md).
- **Stakeholder outreach and survey:** led about 14 cold emails, an SAS interview and a survey; reached people who are hard to reach (week-04.md, week-05.md).
- **System design:** iterative method, web app, hosted back end, each with a rejected option (week-07.md, system-analysis.md).
- **AI pipeline:** PDF to explanation, Ask, braille, with a separate accuracy check; cost measured per lecture ($0.34 to $0.43 per 50 pages in P-A).
- **Accessibility:** a web app with 0 problems on 10 screens, built for screen readers and the Monarch.
- **Testing:** test bed of 100 items with answer keys; bugs found by checks, not by reading.
- **Deployment:** live on Vercel; AWS design and cost worked out.
- **Leading a team:** four people, soft deadlines, a lead who decided scope and prototypes.

The value is that I can take an unclear problem to a working, measured, documented product with a small team and a tight budget. [confirm: this is the lead's figure; change it if the lead chooses]
