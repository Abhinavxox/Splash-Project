# Final demo plan, Monday Dec 21, 2026

Written Wed Dec 16, 2026 by Abhinav Pandey (lead), from the team's paper sketch of the presentation flow. Each claim below was checked against the repo on Dec 16.

**Legend.** ✅ backed by a file in the repo. ⚠️ partly backed, or the wording must be careful. ❌ not backed by any file: do not say it unless we add the evidence.

Related files: `docs/paper-reading-division.md` (papers per member), `docs/prototype-engineering-approach.md` (prototypes and demo script).

---

## Slide-by-slide outline

### Slide 1. Team formation (presenter: Abhinav)

The sketch says: first the problem, then the team. Why this team: **skill** and **reliability**.

- One line on the problem first: blind and low vision university students could not get the information in visual learning material (diagrams, charts, math, labelled pictures, video, lab visuals) on their own.
- Then the team and what each person owned (from `docs/HANDOFF.md`, ER03): Abhinav outreach, decisions log and prototype; Shrijana students, survey and interviews; Aakriti requirements; Khemraj hypotheses, scope and risks.

| Claim | Check |
|---|---|
| Roles per person | ✅ `docs/HANDOFF.md` "Team and roles" |
| "Chosen for skill and reliability" | ❌ No file says why the team was formed this way. Write 2 lines in `docs/decisions-log.md` (date, reason) before using it |
| Each member's contribution | ⚠️ `git log`: 42 commits by Abhinav, 1 by Shrijana. `docs/daily-log.md` is mostly empty. The professor said grades drop without proof of contribution. The paper reading (`research/papers/<name>.md`, committed from each person's account) fixes part of this |

### Slide 2. Finding the problem (presenter: Shrijana)

The sketch asks: was this step "find if the problem is real" (about 1 week) or "find what the problem is" (2 to 3 weeks)? **Our answer:** we did the second one. We read widely to define the problem first, then checked whether it was real (slide 3).

What we read led to knowledge and a problem definition:

| Claim | Check |
|---|---|
| 116 sources read | ✅ `research/reading-list.md` (numbered 1 to 116) |
| 60 rated for strength | ✅ `research/evidence-register.md` (rows 1 to 60) |
| About 23 research papers | ✅ reading list: 13 studies of blind students' experiences + 9 papers on PDF and STEM accessibility + 1 Minkara paper. **Say "about 23 research papers", not "116 papers"** |
| Our own scan: 27 lecture PDFs, 1,852 pages, 12 untagged, about 3% of figures described, 0 of 6 formulas described | ✅ `research/pdf-scan/README.md`, evidence register row 1 |
| Laws and cases (AODA s.15, ADA Title II, WVU lawsuit, Oregon State $475k) | ✅ evidence register rows 16–20, 38, 39 |
| Statistics (StatCan 27% with a disability, WHO 2.2 billion with vision impairment) | ✅ rows 21, 24. These are general, not blind students: do not present them as the size of our user group |
| "115 + 25 extra, 5–7" in the notes | ❓ unclear. If it means more papers, the new reading list is 116 papers (`docs/paper-reading-division.md`), to be read by Sat Dec 19. **Confirm with the team** |

### Slide 3. Is the problem real? (presenter: Abhinav, Shrijana for the survey)

| Claim | Check |
|---|---|
| Cold emails to about 8 organizations and about 10 individuals | ⚠️ `outreach/emails.md` has the email texts for SAS, CNIB Windsor, St Clair College, NEADS and UWindsor instructors. **No log of who was sent what and when is in the repo.** The counts 8 and 10 cannot be checked. Add a sent-email log (date, organization, reply yes/no) or say "we emailed several organizations" |
| SAS interview, Nov 24 | ✅ `research/interviews/README.md`; transcript and video in `research/interviews/raw/` (git-ignored, not public). **The anonymized summary file is still not written** |
| What SAS said: text is mostly solved; math, formulas, charts, graphs and pictures are the hardest; relying on people causes the bottleneck; he warned against building without blind users | ✅ transcript, summarized in `docs/HANDOFF.md` |
| SAS forwarded our study to students | ⚠️ The transcript has the advisor offering to **"resend"** the email in **January**, because students were in finals. That suggests one email went out before, but the repo does not show when or to how many. **"10 students" is not in the transcript or any file.** Safe wording: "SAS shared our study with students it supports and offered to resend it in January" |
| One blind student leader replied by email | ✅ `research/interviews/2026-11-30-acb-students-reply.md` (president of a US national blind students organization, Nov 30). A second reply (`2026-11-30-nabs-reply.md`) only redirected us to a research protocol, so it is not a user voice |
| Survey page saves answers to a Google Sheet, 0 responses so far | ⚠️ The page and script exist (`outreach/study.html`, `outreach/save-responses.gs`). **The response count is not in the repo.** Check the Sheet on Sunday and say the real number |
| Interviews with students | ❌ None. Say so plainly: "We have not yet spoken with a blind student in a session. Our one student voice is an email reply." |

The sketch's flow "interview → transcript, video recording" ✅ matches the SAS interview. The "survey → sheets, 1 to 5 scale" ⚠️ matches the study page design, but there is no data yet.

### Slide 4. Requirements (presenter: Aakriti)

| Requirement | Where it comes from | Confidence |
|---|---|---|
| **R1** understand the information in any visual material | SAS interview (math, charts, pictures hardest), PDF scan, student accounts in `research/block2/` | Best supported |
| **R2** back-and-forth follow-up questions | ER03; the student leader's email reply; `docs/design-rationale.md` D6 (one fixed description is too long or too short) | Medium |
| **R3** correct braille output, including math | ER03; SAS on LaTeX and math | **Least confirmed.** No braille display or Monarch user found |

Checks: ✅ R1–R3 are written in `docs/HANDOFF.md` and `docs/design-rationale.md`.

**Two items from the notes need the team to confirm what they mean** (beside "Requirements" the sketch has "1) professor trained, 2) accessibility"):

- "Professor trained" could mean (a) the professor taught us the method we used to get requirements (for whom, objectives, difficulties, why, consequences, how), or (b) a requirement that instructors need training, or (c) the model is trained or tuned on a professor's material. Note that (b) would make instructors users, which goes against our decision that **the users are students** (ER03). **Do not put it on a slide until the team confirms.**
- "Accessibility" could mean the WCAG/screen-reader quality of our own output (that is Q1 in `docs/impact-criteria-and-release.md`), or the law (AODA). Confirm.

The bar-chart doodle on that page suggests a chart ranking the three requirements by evidence. That works if each bar is a count of evidence-register rows, which we can compute.

### Slide 5. Prototypes (presenter: Abhinav, demo)

Prototype 1 is the system and points toward a final product. Both prototypes must be shown.

| Prototype | Requirement | What it shows | Check |
|---|---|---|---|
| **P1** voice explanation | R1, R2 | Lecture PDF → layered description read by the screen reader; then a follow-up question about one slide | R1 ✅ `prototype/run.py`, `describe.py`, `build_html.py`, `runs.csv`. R2 ⚠️ exists only inside `simulate.py`; to be built by Thu Dec 17 |
| **P2** braille output | R3 | Description → liblouis → braille file | ❌ not built. Plan for Sat Dec 19 |

"Voice" means the student's own screen reader reads our page. P1 has no speech engine of its own (see the engineering file, section 1). Full demo script: `docs/prototype-engineering-approach.md`, section 7.

### Slide 6. Results and next steps (presenter: Khemraj)

| Claim | Check |
|---|---|
| AI2D 90% (45/50), ChartQA 88% (44/50) | ✅ `results/eval/summary.md`. Always say: 50 items each, one run, textbook diagrams and web charts (not lecture slides), same model family describes and answers. ChartQA was 82% before a scorer fix, 88% after |
| Where it fails: order of stages in life-cycle diagrams, colour questions, exact values on dense charts | ✅ same file |
| 98 slides described in under 2 minutes | ✅ `prototype/runs.csv` (49.1 s and 115.6 s) |
| Cost per lecture | ❌ cost column is "n/a". Do not quote a cost until the price is set |
| Persona simulation results | ⚠️ `results/sim/` are **AI personas, not users**. If shown at all, label them "pre-test with AI personas, not user evidence" |
| Impact on students (M2) | ❌ 0 participants. Per our own rule in `docs/impact-criteria-and-release.md`, M2 is **not met** |
| Impact criteria | ⚠️ file is still marked DRAFT. Either freeze it with today's date or say it is a draft |
| Next steps | SAS resends the study in early January; first M2 sessions; CNIB; M1 on 20 real lecture slides, 10 from UWindsor; braille check by a braille reader |

### Timing

The sketch has "40, 30 + 10, 5". **This might be 40 minutes in total = 30 talk + 10 Q&A, and 5 minutes per person or for the demo. Please confirm.** A draft split for 30 minutes:

| Slide | Minutes |
|---|---|
| 1 Team | 3 |
| 2 Finding the problem | 6 |
| 3 Is it real | 6 |
| 4 Requirements | 5 |
| 5 Prototypes (live demo) | 7 |
| 6 Results and next steps | 3 |

---

## Schedule to Monday

Availability as given. Evening hours are pm. "Sat/Sun free" means all day.

| | Abhinav | Shrijana | Khemraj | Aakriti |
|---|---|---|---|---|
| Wed 16 | free | from 4 | 3–11 | 6–10 |
| Thu 17 | 11–6, flexible | from 4 | 3–11 | 6–10 |
| Fri 18 | 11–6, flexible | 5–12 | 3–11 | 6–10 |
| Sat 19 | free | 5–12 | free | free |
| Sun 20 | free | 4–8 | free | free |
| Mon 21 | free | from 10 AM | free | free |

**The 9 AM team meeting:** Shrijana is not free at 9 AM on any day listed (Monday she starts at 10 AM). So a 9 AM meeting with all four does not fit. Please confirm the day, or move it to 10 AM Monday.

| Day | Time | Who | What | Output |
|---|---|---|---|---|
| **Wed 16** | 7–8 pm call | All | Paper and work division. Agree the slide owners. Send the 4 messages | Everyone has their paper list |
| Wed 16 | after | Each | Start reading | |
| **Thu 17** | 11–6 | Abhinav | Build P1 R2 ("ask about this slide") | Working follow-up on slide 22 |
| Thu 17 | 6–10 | Shrijana, Khemraj, Aakriti | Read papers. Draft own slide text | |
| Thu 17 | ? | ? | **"Yacoob" in the notes: unclear. Who or what is it?** | |
| **Fri 18** | 11–6 | Abhinav | Prompt fix, re-run `evaluate.py`, set price (M4) | New results file |
| Fri 18 | 6–8 pm call | All | **PPT day.** Build the deck together from this outline. Each person brings their slide | Draft deck |
| Fri 18 | 8–10 | Khemraj, Aakriti | Slide 6 and slide 4 visuals | |
| **Sat 19** | day | Abhinav | Build P2 (liblouis braille file) | `.brf` for 3 slides |
| Sat 19 | day | Khemraj, Aakriti | Finish papers. Aakriti: R3 evidence for slide 4. Khemraj: R2 evidence | `research/papers/*.md` committed |
| Sat 19 | by 11:59 pm | All | **Paper deadline** | |
| Sat 19 | 6–9 pm | All | **Rehearsal 1**, full run with timer, demo included | List of fixes |
| **Sun 20** | day | Abhinav | Freeze prototypes by 6 pm. Record backup demo video. Check the Sheet's real response count | Backup video |
| Sun 20 | day | Khemraj, Aakriti | Apply rehearsal fixes. Write the Q&A answers from `docs/defense-stress-test.md` | |
| Sun 20 | 4–7 pm | All | **Rehearsal 2**, timed, practice the 20 hard questions | Final deck |
| **Mon 21** | 10–11 AM | All | Final run-through, test the projector and VoiceOver audio | |
| Mon 21 | demo time | All | Demo | |

---

## Open questions for the team

1. "40, 30 + 10, 5": is it 40 minutes total (30 talk + 10 Q&A), and what is the 5?
2. "115 + 25 extra, 5–7": what does it count?
3. "Yacoob" on Thursday: who or what?
4. Which day is the 9 AM meeting? Shrijana is not free at 9 AM on any listed day.
5. "Professor trained" and "accessibility" next to Requirements: what do they mean?
6. "10 students" next to SAS Windsor: where does the number come from? It is not in the transcript.
7. The 8 organizations and 10 individuals emailed: is there a sent log (Gmail, Notion)? It is not in the repo.
8. How many responses does the Google Sheet have today?
9. Why was the team formed for "skill and reliability"? Write the reason in the decisions log.
10. What time on Monday is the demo?
