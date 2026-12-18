# Week 6: scope and requirements

## In the lead's words, Dec 18 (verbatim)
> and week 6 we got the requiement san dscope check the checlist too
> And then what is the scope of the things that is needed
> only accessiblity to students of any kind of material youtube video research papers math eheavy lecture pdfs and books too but books will ave to go
> the scope is accuracy we will make of the accuracy most of aanything
> and the ouputput in fomrat diredtly that can be used by a braile printer and monarch and then
> a simple feature that explains visual stuff w a nice voice as a learning tutor would in a human like voice, this was it the scope of the problem and we do nothing else apart from it.
> and we will do ti
> this was all decided and mocked in week 6. and team inovoments all done waht were they predict and decide okay who gets what part in ths. and till that. as well

## Summary
Week 6 fixed the scope and the requirements. David (SAS) was consulted and suggested more; the team kept only what is below.

**In scope:**
- **Material types:** lecture PDFs (including math-heavy ones), research papers, YouTube videos. **Books were dropped.**
- **Main quality: accuracy.** Accuracy comes before anything else.
- **Braille output** that a braille printer (embosser) and the APH Monarch can use directly.
- **An explanation feature:** it explains the visual content in a natural, human-like voice, the way a tutor would.

**Out of scope:** everything else, including books and David's other suggestions [list them].

The requirements were decided and mocked up in week 6 [attach the mockups].

## Requirements (week 6, draft wording for the team to confirm)
| ID | Requirement | How it will be checked |
|---|---|---|
| R1 | Explain the visual content of course material (lecture PDFs, research papers, YouTube videos) accurately | Accuracy against answer keys (later: M1) |
| R2 | Answer follow-up questions about a slide or figure *(confirm: was this decided in week 6?)* | Answer keys |
| R3 | Output braille ready for a braille embosser and the APH Monarch | Back-translation check; opens on the device |
| R4 | Speak the explanation in a natural, tutor-like voice | [criterion to decide] |
| Q | Accuracy first: no wrong values in an explanation | Critical-error rate |

## In the lead's words, Dec 18, part 2 (verbatim)
> we are making this for our sas grousp and people involved but it can be also indepntly used by parents to help their kinds but it will affect them directly right
> they will be the users
> stakeholders and etc define
> we are also a stakeholders in this project
> and what ever is missing in lectern we have to design this. [...] keep that separte in the doc this is the requiement i want and this willb e it and we will design this add this as pedngin

## Users and stakeholders (decided week 6)
**Primary users:** SAS staff and the people who support blind students. They use Lectern to find and explain what is in course material quickly.
**Secondary users (independent use):** blind students themselves, and parents or family helping their children.
**Directly affected:** blind and low vision students. Every output reaches them, whoever runs the tool.

| Stakeholder | Role (the guide's four roles) | What they want | What they risk |
|---|---|---|---|
| Blind and low vision students | Experience the problem; directly affected | The same information as classmates, on time, without waiting | A wrong explanation teaches something false |
| SAS staff | Own the problem on the university's behalf; **primary user** | Accessible material faster, less manual describing | Workload; liability if output is wrong |
| Parents and family | Secondary user | Help their child understand material | No training in accessibility |
| Instructors | Can change the situation at the source | Little extra work | Being asked to change their slides |
| University of Windsor | Owns the problem (AODA duty) | Compliance, student success | Privacy of course files; cost |
| **Our team** | Builder; stakeholder | A working release, evidence, a grade, learning | Time, reputation, wrong claims |
| Teaching team (professor, GA) | Reviewers | Engineering reasoning shown with evidence | — |
| Google (Gemini), Vercel, liblouis maintainers | Suppliers | Usage under their terms | — |
| Device makers (APH / HumanWare: Monarch) and embosser makers | Output targets | Files in standard formats (BRF) | — |

**Open point to check (critic):** "parents helping their kids" fits younger students. Lectern is scoped to university course material. Either keep parents as an occasional user of university material, or note that school-age use is out of scope.

## Rough cost estimate (requirements stage)
Reconstructed Dec 18 as a planning estimate. It is a forecast, not a measured cost. The detailed estimate comes in week 7, with the architecture. The real figures go in `resource-and-cost-register.md`.

**Team labour (forecast)**
| Assumption | Low | High |
|---|---|---|
| Hours per person per week | 8 | 12 |
| People × production weeks (weeks 3–12) | 4 × 10 | 4 × 10 |
| Total hours | 320 | 480 |
| × rate CAD $25/h (placeholder until the team decides the rate) | **$8,000** | **$12,000** |

**Running cost per lecture (from our own token logs)**
- A 98-slide full run used 146,334 input and 149,065 output tokens (`prototype/runs.csv`, Nov 25). That is about 1,500 of each per slide.
- **A 50-slide lecture ≈ 75,000 input + 76,000 output tokens.**
- Cost per lecture = 0.075 × (input price per 1M) + 0.076 × (output price per 1M). The Gemini price must be looked up and dated before this becomes a number (it is threshold M4: ≤ CAD $2).
- Voice (R4) and video (R1 for YouTube) will add cost. Estimate them once the design is chosen.

**Other resources:** Vercel hosting and GitHub on free plans ($0 cash; the providers bear it). Open-source tools: liblouis, poppler, pandoc, React. The Claude subscription: [plan, who pays]. SAS and interviewee time: the university and volunteers bear it.

## Requirements gaps, defined (for the lead to review)
| Gap | What it means | What "done" looks like | Proposed answer (review) |
|---|---|---|---|
| Who the main user is | One user group drives the design and the tests | One sentence used everywhere | "SAS staff and supporters first; students and parents can use it on their own; students are always the ones affected" |
| Scope vs product | The guide says to demonstrate what you claim | Every scope item is built and tested, or dropped with a dated reason | See `pending-design.md` |
| Requirements file | Each requirement traced to a source and a test | `docs/requirements.md`: ID, text, source (who asked), priority, test, status | Draft below |
| "Accuracy" as a number | Success must be defined before results | A threshold and how it is measured | M1 already defines it: ≥80% of key facts recalled, ≥90% of slides with no critical error. Confirm it was chosen in week 6 |
| Non-functional requirements | The qualities that aren't features | Each with a target | Privacy: no student data stored; course files go only to the model. Cost ≤ CAD $2 per lecture. Speed ≤ 10 min per lecture. Lectern itself passes WCAG checks (axe 0) |

**Draft requirements file (to confirm):**
| ID | Requirement | Source | Priority | Test |
|---|---|---|---|---|
| R1 | Explain the visuals in course material accurately | SAS interview; literature (graphics are the main barrier) | Must | M1 accuracy |
| R2 | Answer follow-up questions about one slide or figure | [who asked: confirm] | Should | Answer keys |
| R3 | Braille ready for embossers and the Monarch (BRF) | Lead + SAS; students use printed braille | Must | Back-translation; opens on device |
| R4 | Natural tutor-like voice explaining the visual | Lead (week 6) | Should | [criterion] |
| R5 | Accept lecture PDFs, research papers, YouTube videos | Week 6 scope | Must (PDF) / Should (papers, video) | One file of each type end to end |
| N1 | Accuracy first: no wrong values | Team | Must | Critical-error rate |
| N2 | Privacy | University, SAS | Must | Data-flow check |
| N3 | Cost ≤ CAD $2 per 50-slide lecture | Team | Should | M4 |
| N4 | ≤ 10 min per lecture | SAS (speed) | Should | M3 |

## Roles this week (Claude's proposal, from the later owner split in final-plan-to-defense.md; the team confirms or corrects)
| Member | Proposed week 6 part |
|---|---|
| Abhinav | Scope decisions with David; technical feasibility and mockups; braille output (R3) |
| Aakriti | Requirements list and accuracy criteria (R1, Q) |
| Khemraj | Scope limits and risks: what is out and why; cost of each option |
| Shrijana | User side: the voice tutor feature (R4) and what students and SAS need from it |

## Checklist mapping
| Item | Requirement | Covered? | Status |
|---|---|---|---|
| P2-11 | Define an appropriate software scope | Yes | Done (impact-criteria file); week 6 is where it was set |
| P1-11, P4-04 | Declare scope; problem bounded | Yes | Done |
| P2-22 | Narrow scope, but demonstrate everything you claim | **At risk:** see notes | Partial |
| P2-21, P4-08 | Working release runs under real conditions | **At risk:** see notes | Partial |
| P4-06 | Scope follows from system analysis, not a fixed idea | Yes: from SAS and the research | Partial: link David's input |
| P2-15, P3-16 | Success defined before claiming it | Accuracy chosen; thresholds came later | Partial |
| P3-24, D.1 | Specifications turned into requirements | Yes | Partial: needs the requirements file with sources |
| P3-05 | Roles this week | Proposed above | Partial: team confirms |

## Claude's notes (critic)
1. **The scope claims more than the product does.**
   - Lectern today handles **lecture PDFs**.
   - **YouTube videos are not supported** and **research papers are untested**.
   - The guide says to reduce scope rather than promise, and to demonstrate everything you claim.

   Before the defense, either build and test these, or say that week 6 planned them and that a later week narrowed the scope to lecture PDFs. The second needs a dated decision in the decisions log.
2. **The voice feature (R4) isn't built.** Lectern relies on the student's own screen reader for speech. Either add a voice (browser text-to-speech or a TTS service) or record the decision to use the screen reader instead.
3. **Follow-up questions (Ask) aren't in your week 6 list,** but they're in the product. Confirm when Ask was added to the scope.
4. **Who the product is for.** Week 5 said "support groups first"; week 6 says "accessibility to students". Agree one sentence for both.
5. **Mockups.** If week 6 mockups exist (sketches, Figma, the Oct 25 HTML prototype), attach them. They prove this week.

## Gaps
| Gap | Smallest action now | Owner |
|---|---|---|
| David's other suggestions not listed | List them, with why each was left out | Abhinav |
| Week 6 mockups not attached | Add the files or screenshots | Abhinav |
| Scope vs product (YouTube, papers, voice) | Decide: build, or log the narrowing with its date | Team |
| Roles proposal unconfirmed | Each member confirms their row | Each member |
