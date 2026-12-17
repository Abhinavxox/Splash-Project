# SPLASH guide gap audit

Checked on Dec 16, 2026: every requirement in the course guide (`docs/course/splash-guide.html`, all 1,226 lines) against what is actually in this repo.

**Status key:**
- ✅ done, with a file as evidence
- ⚠️ partly done
- ❌ missing

"Owner" follows `docs/final-plan-to-defense.md` where that file already assigns the work. Otherwise it says **TBD**: the team has to decide.

## Files started on Dec 16 (gaps stay open until they are filled with real data)

| Gap | File | State |
|---|---|---|
| System map, four roles, "why not done before", UML, evidence plan (C, D, E8, N2) | `docs/system-analysis.md` | Written; evidence rows still open |
| AI-use and collaboration disclosure (O) | `docs/ai-use-disclosure.md` | Written; each member confirms their row |
| Costs and resources (H) | `docs/resource-and-cost-register.md` | Template; **rate decision and hours still empty** |
| Reflective reports (M) | `docs/reflections/README.md` | Template + hints; **no reports yet** |
| Each person's deliverables | `docs/team-work-packs-MOCKUP.md` | Mockup only; placeholders, no data |
| Everything above in one visual page | `docs/project-pack.html` | |

## The five biggest gaps

1. **No cost or resource record.** Not one hour is logged: `docs/daily-log.md` has only a header row. The cost per lecture is "n/a" because the price was never set. The guide says you **must** identify, quantify and monitor resources (lines 557–594).
2. **No individual reflective reports for SPLASH.**
   - The guide asks each student for one at every milestone (lines 996–1018; ER3 guide, "Individual Reflection").
   - The only file in `investigation-dossier/reflections/` is Abhinav's report for a **different project** ("engineers vs managers").
   - The other file there is a MOCK example.
   - Shrijana, Aakriti and Khemraj have no reflection in the repo.
3. **There is no evidence of who did what.**
   - The git history shows 54 commits by Abhinavxox and 1 by Shrijana Karki.
   - The professor's email: grades go down "when the available evidence is insufficient to verify a student's actual contribution".
4. **The impact has not been shown.** M2 (blind students' comprehension) is the measure that proves the problem was reduced, and it has **0 participants**. The guide requires observed evidence that the problem disappeared or reached the threshold (line 1050).
5. **No team rubric, and no comparison with the teaching team's rubric.** This is required (lines 717–753). `docs/team-rubric.md` was planned and never written.

---

## A. What SPLASH expects the team to do (guide lines 290–337)

| # | Responsibility | What we have | Status | What is missing |
|---|---|---|---|---|
| A1 | Build a working software product | Lectern: `prototype/`, `webapp/`, live site on Vercel | ✅ | — |
| A2 | Define and justify a scientific method of investigation and an engineering approach | `prototypes/README.md` (spiral loops), `docs/design-rationale.md`, `research/research-questions.md` | ⚠️ | No single document says *why* spiral and not the alternatives, and links it to our uncertainty. Lines 942–946 ask: what alternatives we considered, what information informed the choice, and how the approach changed |
| A3 | Control resources and costs | Token counts in `prototype/runs.csv`; a plan in `docs/impact-criteria-and-release.md` §7 | ❌ | See section **H**: no hours, no rates, no API dollars, no list of free resources |
| A4 | Solve a real, documented problem | `research/evidence-register.md` (60 sources), PDF scan of 27 files, SAS interview | ⚠️ | No first-hand blind student voice yet: the two Nov 30 replies (ACB students, NABS) are untracked and not summarized in a report |
| A5 | Demonstrate impact (criteria, baseline, evidence) | Criteria fixed in `docs/impact-criteria-and-release.md` | ❌ | M2 has 0 participants, so there is no observed change in the real context |
| A6 | Assure quality (criteria, evidence, continuous judgment) | Tests: 44 back end, 12 front end; axe-core: 0 violations; Ask 14/15; braille check | ⚠️ | No VoiceOver or NVDA walk-through (part of Q1). No quality model or rubric that says what "good enough" means |

## B. Start from the problem (lines 340–370)

| # | Requirement | What we have | Status | What is missing |
|---|---|---|---|---|
| B1 | What is happening | `docs/Expert Review 03.md` "Our problem" | ✅ | — |
| B2 | Who is affected | Same | ✅ | — |
| B3 | Where in the larger system | Partly ("made by sighted people") | ⚠️ | No system or actor map: instructor → LMS → SAS → student → screen reader |
| B4 | What conditions sustain it | "Describing takes time and knowledge" | ⚠️ | Thin. Why don't instructors or SAS describe the visuals? Workload, tooling, policy? Use the SAS interview as evidence |
| B5 | How we know it is real | Evidence register, PDF scan, SAS interview | ✅ | Add the student replies once summarized |
| B6 | Problem-first, not solution-first (feedback on ER1 and ER2) | ER3 is structured as for whom / objective / difficulty / why / consequences | ✅ | Keep this order in the final report |

## C. Software inside a larger system and the value chain (lines 373–439)

| # | Requirement | Status | What is missing |
|---|---|---|---|
| C1 | Observe the system: actors, processes, dependencies, information flows | ❌ | A one-page system diagram of how a lecture becomes material a student can access, with each actor and each place it breaks |
| C2 | Locate the mechanism, not just the symptom | ⚠️ | Write down where the meaning is lost: the slide author never encodes the visual meaning; tagging tools cannot add it; SAS works per request |
| C3 | Design the intervention at that point, and say what evidence would show it worked | ⚠️ | Explain why the intervention is at the *student's* end and not at the instructor or SAS end, and what we gave up by choosing that |
| C4 | Four roles that may differ: who has the problem, who owns it, who can change it, who uses the software | ❌ | Fill in all four explicitly: student / SAS and the university / instructor and SAS / student, with a "maybe SAS" option |

## D. Computing as an instrument (lines 442–476)

| # | Requirement | Status | What is missing |
|---|---|---|---|
| D1 | Observe → model → represent → compute → intervene → measure effect | ⚠️ | Map Lectern onto this chain: the layered description is the *model*, the JSON and MathML are the *representation*, Gemini is the *compute*. We have no *measure effect* step with users |

## E. Mission requirements (lines 479–526)

| # | Requirement | Status | Notes |
|---|---|---|---|
| E1 | Real, documented problem | ⚠️ | See A4 |
| E2 | Real users or stakeholders | ⚠️ | SAS is real. Blind students: their replies came in but nobody has tested Lectern yet |
| E3 | Impact defined and how it is observed | ✅ | `impact-criteria-and-release.md` |
| E4 | Software is the main intervention | ✅ | |
| E5 | Scope defined | ✅ | §1 of the impact file. PDFs only |
| E6 | Limited time and resources, managed | ❌ | See section H |
| E7 | Software engineering practice throughout the lifecycle | ⚠️ | Strong since Nov 25 (tests, decisions log, design files). Weak before that: no logs and no ownership. Say so honestly |
| E8 | "Why hasn't this been done by professional engineers?" | ⚠️ | Answer it in writing: Be My AI, Seeing AI, Microsoft and Adobe tools already describe images. What is different and hard here: accuracy on technical diagrams, math, braille, no sighted helper. The guide warns that "packaging an existing solution" is not enough (lines 506–526) |
| E9 | Don't push the hard part onto another organization | ⚠️ | We use Gemini for the core step. We have to show the engineering we did around it: the layered prompt, the accuracy tests, staying on the slide, the braille check |

## F. Define and measure impact (lines 529–552)

| # | Requirement | What we have | Status |
|---|---|---|---|
| F1 | Who or what is affected | Defined | ✅ |
| F2 | What observable change | Defined (M1–M4, Q1) | ✅ |
| F3 | How it is measured | Defined | ✅ |
| F4 | Baseline | Defined. M3 and M4 baselines need numbers | ⚠️ |
| F5 | Threshold set *before* testing | Frozen in the impact file | ✅ |
| F6 | **Results against each threshold** | — | ❌ `results/summary.md` was planned and does not exist |

What the results file must say:

| Measure | Threshold | Current evidence | Verdict today |
|---|---|---|---|
| M1 accuracy | Recall ≥ 80% on **20 slides**, ≥ 10 of them UWindsor | AI2D 90% and ChartQA 88% (public benchmarks); 3 CS231n slides | **Not measured as defined**: no 20-slide UWindsor set, no independent key-fact lists |
| M2 comprehension | ≥ 70% and +30 points, no sighted help | 0 participants | **Not measured** |
| M3 time | ≤ 10 min per lecture | 98 slides in under 2 minutes (`runs.csv`) | **Met** |
| M4 cost | ≤ CAD $2 per 50 slides | Tokens logged, price "n/a" | **Not measured**: set the price and compute it |
| Q1 quality | axe 0 serious + VoiceOver and NVDA pass | axe 0 on all screens | **Half**: no screen-reader walk-through |

## G. Working release (lines 597–626)

| # | Requirement | Status | Notes |
|---|---|---|---|
| G1 | Operationally complete within the claimed scope | ✅ | Laptop: everything. Website: no upload and no braille remake. Claim only that |
| G2 | Runs with real data, integrations and conditions | ⚠️ | Runs on real public lectures. Not yet on UWindsor course slides, not yet used by a real blind student |
| G3 | No "will work once…" claims | ⚠️ | Remove future-tense claims (braille checked by a reader, Brightspace plug-in). Say "not done" instead |

## H. Engineering under resource constraints: COSTS (lines 555–594) ❌

The guide's own example: even unpaid student hours and a university licence **have a cost and someone bears it**. We have no record at all. What must exist (planned in `impact-criteria-and-release.md` §7, never done):

| # | Resource to record | What to record | Where it comes from | Status |
|---|---|---|---|---|
| H1 | **Team hours**, per person, per week, Sep 17 to the defense | Hours × a stated rate (e.g. CAD $25/h, with the reason for that rate) | Each member reconstructs theirs from git, WhatsApp, calendars and meeting notes. **Mark reconstructed vs logged** | ❌ |
| H2 | Meetings (team, professor, GA, SAS interview) | Hours × number of attendees | Calendar, transcripts | ❌ |
| H3 | Gemini API | Tokens × price per token, per run (describe, AI2D and ChartQA evaluation, Ask tests) | `prototype/runs.csv`, `results/eval/runs.csv`, `ask-log.csv` + the published Gemini price | ❌ (tokens yes, $ no) |
| H4 | Live website Ask | Questions × tokens × price | Vercel logs, Gemini console | ❌ (new since today) |
| H5 | Claude / AI assistants | Subscription share or "university/personal plan, cost borne by X" | Account | ❌ |
| H6 | Hosting | Vercel Hobby = $0, but say who bears the cost (Vercel) and what the limits are | Vercel | ❌ |
| H7 | Free tools and licences | GitHub, liblouis, poppler, pandoc, React (open source); university Wi-Fi and labs; Google Sheets/Forms | List, with who bears the cost | ❌ |
| H8 | Other people's time | SAS advisor's interview time, time of the students who replied, GA and professor review time | Estimate, borne by the university and volunteers | ❌ |
| H9 | Abandoned work | GPU scaling plan (Sep 30–Oct 7), first paper-reading work | Hours spent before the pivot = sunk cost; say what it bought us | ❌ |
| H10 | Value vs cost judgment | Is the cost justified by the value? Where did we stop because the cost was too high? Examples: no fine-tuning, no Nemeth, no Brightspace plug-in | Decisions log | ❌ |
| H11 | Cost to scale | Cost per lecture × lectures per term at UWindsor vs SAS staff time | M4 + SAS interview | ❌ |

**Deliverable:** `docs/resource-and-cost-register.md` (tables H1–H11 plus a totals row and a "who bears it" column). Each member fills in their own H1 row; commits from their own account also give contribution evidence (gap 3).

## I. Two outcomes (lines 629–671)

| # | Requirement | Status | What is missing |
|---|---|---|---|
| I1 | Engineering outcome: change the real situation | ❌ | Depends on M2 |
| I2 | Learning outcome: each student shows competence | ❌ | Depends on the reflections and the evidence map (K, M) |
| I3 | Limitations investigated and used in later decisions | ⚠️ | The pivots are logged (Oct 7, Nov 25). Connect each one to what was learned |

## J. Team (lines 674–703)

| # | Requirement | Status | What is missing |
|---|---|---|---|
| J1 | 4 members, one leader | ✅ | Abhinav is the lead |
| J2 | Composition justified by the project's needs | ❌ | A paragraph: who brings what skill, why |
| J3 | Roles, governance, working agreements, decision process, documentation strategy, coordination | ⚠️ | Member briefs and the task sheet exist. Missing: a short **team charter** (how we decide, how we communicate, what happens when a task slips). ER2 feedback said "responsibilities are not set… there is no action" |
| J4 | Mixity and parity where possible | ⚠️ | Note the composition |

## K. Competencies: you are the judge (lines 706–790)

| # | Requirement | Status | What is missing |
|---|---|---|---|
| K1 | **Our own rubrics** for the parts we evaluate | ❌ | `docs/team-rubric.md`: weak / acceptable / strong for product, method and impact |
| K2 | Validation criteria defined before the result | ⚠️ | Done for impact (M1–Q1). Not done for process or code quality |
| K3 | Why those criteria, what quality model they embody, their trade-offs | ❌ | Part of the rubric file |
| K4 | **Compare with the teaching team's rubric**: where we agree or differ, keep or revise or reject | ❌ | Use the guide's table: Product 15%, Methodology 15%, Reflection 10% |
| K5 | Judge from evidence, not opinion | ⚠️ | Test reports do this. The earlier progress reports were narrative |
| K6 | **Competency evidence map**: for each competency, which LO, which artifact, which reasoning | ❌ | See section M |

## L. Autonomy, teaching team, milestones (lines 896–991)

| # | Requirement | Status | What is missing |
|---|---|---|---|
| L1 | We approached the teaching team ourselves and exposed our uncertainties | ⚠️ | ER1 and ER2 feedback was recorded. Show what we did with it: a feedback → action table |
| L2 | "No objection is not validation" | ⚠️ | Don't cite instructor feedback as proof that a decision was right |
| L3 | Our own internal milestones besides the 3 reviews | ⚠️ | Two-week plan, final plan. Record which ones we met or missed |
| L4 | ER3 progress report (closure readiness) | ⚠️ | `docs/Expert Review 03.md` is a draft and untracked. The ER3 guide asks about drift, maturity, residual risk, impact readiness and closure |

## M. Reports at each milestone (lines 994–1027) — REFLECTIVE REPORTS ❌

Each milestone needs a **team progress report** and an **individual reflective report** from every student.

| Milestone | Team progress report | Abhinav | Shrijana | Aakriti | Khemraj |
|---|---|---|---|---|---|
| ER1 | ✅ `Progress Report 01` | ❌ | ❌ | ❌ | ❌ |
| ER2 | ✅ `Progress Report 02` (feedback: "this is a reflective report, not a progress report") | ❌ | ❌ | ❌ | ❌ |
| ER3 | ⚠️ draft, untracked | ❌ | ❌ | ❌ | ❌ |
| Final | ❌ | ❌ | ❌ | ❌ | ❌ |

`investigation-dossier/reflections/abhinav-pandey.txt` is about another course project, so it **does not count**. If any of these were submitted on Brightspace, put copies in the repo.

**What a reflective report must contain** (guide lines 1013–1018 and the ER3 prompts). It is not a diary or a task list:

1. What I believed at the start, and what evidence supported it.
2. The alternatives I considered, and why I chose one.
3. What I expected to happen, and what actually happened.
4. How that changed my understanding or my next decision.
5. Which assumptions were confirmed, modified or rejected.
6. A trade-off I reasoned through. Example: build first vs prove the problem first (Oct–Nov); Gemini vs a local model; the student's end vs the SAS end.
7. What I learned from the consequences of earlier corrective actions (the GPU pivot, the ER1/ER2 feedback, the cohort email).
8. How my working practice and collaboration changed.
9. **Which competencies I can now show**, each with an artifact (file or commit) and the LO code.
10. What I still don't understand.
11. AI use: tool, purpose, how I checked its output.

**Competencies to cover** (matrix, lines 866–880): scientific method · reasoning across disciplines · arbitrating under constraints · evaluating technical consequences · producing added value · human-centred design · advising other fields · organizing teams · justifying through literature · judging literature critically · adapting knowledge · learning autonomously · professionalism · engineering vs development · formal modelling. Learning Outcomes: A.1, B.1, C.1, D.1, F.1, G.1, I.1.

Some ready evidence each member can point to (only if it is really theirs):

| Competency | Artifact |
|---|---|
| Scientific method | Impact criteria frozen before testing; accuracy test; Ask acceptance test 14/15 |
| Judging literature critically | Evidence register strength ratings; 116-paper reading division and templates |
| Arbitrating under constraints | Decisions log (GPU pivot, describing the description prompt as frozen to protect the AI2D/ChartQA results) |
| Human-centred design | Design rationale (every student is different), accessibility tests |
| Formal modelling | Layered description schema (overview / parts / relationships / math / tables) |
| Engineering vs development | Feedback → problem-first rewrite in ER3 |

## N. Final defense, 7 points (lines 1030–1053)

| # | Point | Status | Gap |
|---|---|---|---|
| N1 | The problem is real, bounded and documented | ⚠️ | Student voice |
| N2 | The intervention is appropriate and feasible, and follows from the system analysis | ⚠️ | System map (C1–C4), "why not done before" (E8) |
| N3 | The product works with the real data and users | ⚠️ | Real UWindsor slides, a real student session |
| N4 | The method protects quality while managing resources | ❌ | Cost register (H), rubric (K) |
| N5 | The solution removes the problem (observed) | ❌ | M2 |
| N6 | The impact is real, plus a **credible scaling strategy** (technical, organizational, human, data, regulatory, financial) | ❌ | Scaling strategy was planned (Khemraj) and is not written. Cover: SAS/CTL adoption, cost per term, privacy of student files sent to Gemini, AODA, model accuracy drift |
| N7 | All reasoning is evidence-based | ⚠️ | Results summary (F6) |
| — | **Not** a product pitch, **no** business model (line 1040) | ✅ | Keep it that way: no pricing or market slides |

## O. AI use and collaboration (lines 1164–1172)

| # | Requirement | Status | What is missing |
|---|---|---|---|
| O1 | Disclose generative AI: tool, purpose, how outputs were checked | ❌ | `docs/ai-use-disclosure.md`. Cover Claude (code, docs, drafting), Gemini (the product itself) and any other tools, with how each was verified (tests, manual answer keys, reading every doc) |
| O2 | Disclose collaboration between teams | ❌ | State it, or state that there was none |
| O3 | Originality, and accountability for every claim | ⚠️ | Each member should be able to explain any file they claim |

---

## To-do list in priority order

| # | Deliverable | File | Owner |
|---|---|---|---|
| 1 | Resource and cost register (H1–H11) | `docs/resource-and-cost-register.md` | All fill in their own hours; **TBD** compiles it |
| 2 | Individual reflective report, ER3/final, 11 parts above | `reflections/<name>-final.md` | Each member writes their own |
| 3 | Results against thresholds | `results/summary.md` | Aakriti (per the final plan) |
| 4 | Team rubric + comparison with the course rubric | `docs/team-rubric.md` | Aakriti leads, all |
| 5 | Scaling strategy | `docs/scaling-strategy.md` | Khemraj (per the final plan) |
| 6 | System map + four roles + "why not done before" | `docs/system-analysis.md` | **TBD** |
| 7 | AI use and collaboration disclosure | `docs/ai-use-disclosure.md` | **TBD** |
| 8 | Team charter + composition justification | `docs/team-charter.md` | **TBD** |
| 9 | Feedback → action table (ER1, ER2, cohort email) | Add to `docs/decisions-log.md` | **TBD** |
| 10 | Competency evidence map (person × competency × artifact × LO) | `docs/competency-evidence.md` | Each fills in their own rows |
| 11 | Set the Gemini price, compute M4 | `prototype/runs.csv` cost column | **TBD** |
| 12 | VoiceOver and NVDA walk-through (Q1) | `prototypes/WEB-APP.md` | **TBD** |
| 13 | Commit the untracked ER3 draft, student replies and evaluation results | git | Abhinav |
| 14 | Each member commits their own work from their own GitHub account | — | All |
