---
title: "Lectern — weekly decisions and contributions, weeks 1–11"
---

**COMP 8117 · Team: Abhinav Pandey (lead), Shrijana Karki, Aakriti Mainali, Khemraj Adhikari · Dec 19, 2026**

## Read this first

This report says what the team decided and did each week, and what each person did. It was **reconstructed on Dec 16–19** from git history, emails, expert review feedback and the lead's account. It is not a set of notes kept at the time, and we must say so if asked.

**Every member must:**

1. Read the whole report before the defense.
2. Correct anything wrong in the weekly sections.
3. Check your own rows in every "What each person did" table. **Status** says how sure we are: *Stated by lead* = the lead said it; *Proposed* = a planned split never confirmed; *To confirm* = a guess. Fix your rows and remove the guess.
4. Commit corrections, your real hours and your own reflection from your own GitHub account.

Full detail: `docs/weekly-log/` in the repo. Live product: lectern-abhinavxoxs-projects.vercel.app.

# Weeks 1–2 — team formed, earlier idea dropped

**Decided:** form a team of four with Abhinav as lead; drop the first (GPU) idea.

**What we did**

- The team formed and worked on an earlier GPU scaling idea (initial plan and "option B" ideas, git commit Sep 30).
- Professor and GA feedback showed the idea had no real, documented problem behind it, so it was dropped (decisions log, Oct 7).
- Team composition: two women and two men; two experienced and two junior. Abhinav looked for two reliable team players with strong research skills, punctual and disciplined, and one coordinator to act as vice lead. Other roles were assigned week by week as the project went on.

**What we need to know:** the GPU weeks count as sunk work. In the defense, say it in one line: we started on another idea, feedback showed it lacked a real problem, we changed.

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Team lead | GPU scaling plan: initial plan and option B ideas. Sunk work. | git commit Sep 30; decisions-log.md (Oct 7). | Stated by lead |
| Shrijana Karki | Member | GPU plan: reading and meetings. Sunk. | git history [confirm]. | To confirm |
| Aakriti Mainali | Member | GPU plan: reading and design notes. Sunk. | git history [confirm]. | To confirm |
| Khemraj Adhikari | Member | GPU plan: reading and meetings. Sunk. | git history [confirm]. | To confirm |


# Week 3 — the idea

**Decided:** work on the question "what problems do blind students face in their courses?" (Abhinav's idea).

**What we did**

- Research and hearing out ideas from everyone, then a team decision to take this problem.
- Started from the problem, not a product (as the course guide asks).

**What we need to know:** we have no dated note from this week; it is reconstructed from the lead's account. If anyone has a WhatsApp message or doc from week 3, add it as evidence.

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Team lead; proposed the idea | Proposed the blind-students idea; team meetings to decide. | weekly-log/week-03.md. | Stated by lead |
| Shrijana Karki | Member; research and idea discussion | Idea discussion, own view on the blind-students idea. | week-03.md [confirm her notes]. | Stated by lead |
| Aakriti Mainali | Member; research and idea discussion | Idea discussion. | week-03.md [confirm her notes]. | Stated by lead |
| Khemraj Adhikari | Member; research and idea discussion | Idea discussion. | week-03.md [confirm his notes]. | Stated by lead |


# Week 4 — is the problem real?

**Decided:** prove the problem with two approaches and test four hypotheses.

**What we did**

1. **Desk research.** Papers, articles and documents split equally between the four of us, due at the end of the week.
2. **Talking to the actors.** Cold emails to SAS offices and to people in Windsor, across Canada and North America, and to blind students directly (Abhinav led this). A survey form feeding a Google Sheet. An open offer to meet.

**What we learned**

- Blind students mainly use screen readers (JAWS, NVDA, VoiceOver); fewer use braille displays such as the APH Monarch (10 lines × 32 cells, tactile graphics); braille is also printed on embossers; AI read-aloud apps help with photos.
- They depend on SAS to get material they can use.
- Diagrams, charts and formulas are where course material breaks down (Frontiers 2023, Stanford, ASEE sources in the repo).

**Hypotheses**

| ID | Hypothesis |
|---|---|
| H1 | Blind students face course barriers sighted students don't |
| H2 | Their assistive tools don't cover visual content |
| H3 | SAS is part of the system, not just the student |
| H4 | The problem can be narrowed to something we can build and prove |

Our first framing, saving instructors' preparation time, gave way to student access.

**What we need to know:** we still need an outreach log (date, organisation type, channel, reply; names kept out of the repo) and the survey's consent wording.

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Outreach lead; research share | Led cold outreach (SAS, Windsor, Canada, students); own reading share; survey form drafted. | week-04.md; research/study/questions-draft.json; outreach log [to create]. | Stated by lead |
| Shrijana Karki | Research share; further role to confirm | Reading share; helped draft survey questions. | research/summaries/ [confirm]; week-04.md. | To confirm |
| Aakriti Mainali | Research share; interview guide (member brief, to confirm) | Reading share; interview guide draft. | research/summaries/ [confirm]; member-briefs/aakriti.md. | To confirm |
| Khemraj Adhikari | Research share; contacts list (member brief, to confirm) | Reading share; contacts list. | research/summaries/ [confirm]; member-briefs/khemraj.md. | To confirm |


# Week 5 — what we heard, who we build for

**Decided:** build mainly for the support groups (SAS staff and people who help blind students); students and parents can also use it on their own.

**What we did**

- Expert review.
- Interview with David, an SAS advisor at UWindsor: SAS describes visuals by hand, one request at a time.
- Reply from the president of ACB Students (not blind himself, per the team), listing difficulties students report with Python videos, graphs and math.
- 2 survey responses received.

**What we need to know:** the interview summary should be written up (anonymised), and the real survey answers exported from the Sheet.

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Lead; SAS interview and user decision | Follow-ups, set up the SAS interview, expert review prep, user-definition decision. | week-05.md; decisions-log.md. | Stated by lead |
| Shrijana Karki | Survey and student side | Survey responses (2 received); student-side needs. | research/study/responses/ [to create]; week-05.md. | To confirm |
| Aakriti Mainali | SAS comparison with evidence (member brief, to confirm) | Comparing SAS answers with published evidence. | week-05.md; member-briefs/aakriti.md. | To confirm |
| Khemraj Adhikari | Replies log; SAS interview summary | Replies log; SAS interview summary (questions A-K). | research/interviews/2026-11-24-sas.md (anonymised); week-05.md. | To confirm |


# Week 6 — scope and requirements

**Decided:** accessibility of course material for students, accuracy first, and nothing else. David suggested more features; we kept the scope limited.

**What we did**

- Set the material in scope: lecture PDFs (including math-heavy), research papers, YouTube lectures. Books dropped.
- Defined users: primary = SAS staff and supporters; secondary = students and parents on their own; directly affected = blind and low vision students. Our team is a stakeholder too.
- Wrote the requirements and a rough cost forecast (320–480 hours, about CAD $8,000–12,000 at a placeholder $25/h).

| ID | Requirement |
|---|---|
| R1 | Explain visuals accurately |
| R2 | Answer follow-up questions |
| R3 | Braille for embossers and the Monarch |
| R4 | A calm, human-like voice that explains like a tutor |
| R5 | Handle PDFs, papers and video |
| N1 | No wrong information in an explanation |

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Scope with SAS; feasibility, mockups, braille | Scope decisions with SAS, feasibility and mockups, braille output idea. | week-06.md; impact-criteria-and-release.md. | Proposed |
| Shrijana Karki | User side and voice feature R4 | User side: what students and SAS need from the voice feature (R4). | week-06.md (proposed role, confirm). | Proposed |
| Aakriti Mainali | Requirements and accuracy criteria | Requirements list and accuracy criteria (R1, Q). | week-06.md (proposed role); impact-criteria-and-release.md. | Proposed |
| Khemraj Adhikari | Scope limits, risks, option costs | Scope limits and risks: what is out and why; cost of options. | week-06.md (proposed role). | Proposed |


# Week 7 — engineering design

**Decided:** iterative method; web app with our own hosted back end; AI descriptions checked before release. Design written before new code.

**What we did**

- Drafted the problem statement: blind and low vision students at UWindsor can't get the meaning of diagrams, charts, formulas and on-screen video on their own; supporters describe it by hand, one request at a time, so students wait, depend on others and sometimes miss content.
- Recorded each design decision with its reason and the rejected alternative.
- Set cost and load formulas (tokens per page and per minute of video, cost per upload); numbers came from week 8.

| Decision | Why | Rejected |
|---|---|---|
| Iterative method | Accuracy was the biggest unknown | One big build |
| Web app | Any device, works with the user's own screen reader | Installed app |
| Hosted back end | Model key and braille tools run on our server | All in the browser |
| AI writes, SAS checks | Removes manual describing; a person catches errors | Fully manual / fully automatic |
| BRF braille | Embossers and the Monarch read it directly | Custom format |

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Architecture and web app / back end | Architecture: web app plus hosted back end, iterative method. | week-07.md; system-analysis.md. | To confirm |
| Shrijana Karki | User needs for SAS and voice | User needs for SAS and the voice decision (PD-4). | week-07.md (role to confirm). | To confirm |
| Aakriti Mainali | Problem statement, requirements | Problem statement and requirements traced to sources. | week-07.md (role to confirm). | To confirm |
| Khemraj Adhikari | Cost and load model, risks | Cost and load model (formulas). | week-07.md section 3 (role to confirm). | To confirm |


# Weeks 8–9 — four prototypes

**Decided:** one prototype per open risk, each measured for tokens, time and cost. Model gemini-3.6-flash; voice gemini-3.8-flash-tts. Prices are Google's until Dec 31, 2026; they double from Jan 1.

**What we did**

| Prototype | Result | Cost |
|---|---|---|
| P-A: PDF → explanation page, braille, tactile image | All numbers survived the braille round trip; 1 word lost | $0.34–0.43 per 50-page lecture |
| P-B: research papers, YouTube, math pages | Frames + captions used about 4× fewer tokens than the whole video | $0.08 per hour of video |
| P-C: calm voice tutor | 9 lines and about 1.5 minutes of audio per slide | $1.17 per 50 slides |
| P-D: accuracy loop | 9 of 9 planted errors caught, 0 false alarms on 59 correct claims | $2.56–8.13 per 50 slides |


**What the prototypes looked like**

![P-A: one slide shown as original, explanation, braille (Unicode and BRF) and tactile image](../prototypes/WEEK10-screens/report-img/pa.png){width=100%}


![P-B: a research paper page described with its tables and figure](../prototypes/WEEK10-screens/report-img/pb.png){width=100%}


![P-C: the narration player with play, speed and transcript](../prototypes/WEEK10-screens/report-img/pc.png){width=100%}


![P-D: the accuracy loop and a slide with three planted errors flagged](../prototypes/WEEK10-screens/report-img/pd.png){width=100%}

**Problems found:** narration added positions not in the description; equations inside paper text were missed; no blind person had used any prototype.

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Prototypes P-A, P-C; measurements | Built and ran P-A (PDF, BRF braille) and P-C (voice) pipelines; measured tokens and cost. | prototypes/PA-pdf-outputs, PC-voice-tutor; week-08-09.md. | To confirm |
| Shrijana Karki | Voice prototype review | Listened to and checked P-C narration; reviewed script wording. | prototypes/PC-voice-tutor; week-08-09.md (role to confirm). | To confirm |
| Aakriti Mainali | Accuracy loop review | Reviewed P-D injected-error results; started the key-facts method. | prototypes/PD-accuracy-loop; week-08-09.md (role to confirm). | To confirm |
| Khemraj Adhikari | Cost tables check | Checked cost tables against P-A..P-D measurements and the dated price. | week-08-09.md; resource-and-cost-register.md (role to confirm). | To confirm |


# Week 10 — Lectern complete

**Decided:** put all four prototypes into Lectern, deploy on Vercel, design AWS for scale, build our own accuracy test bed, plan real user tests.

**What we did**

- **Product:** every slide has Explain, Ask, Listen (optional narration, never autoplays), Braille, an accuracy badge with its report, and an SAS review screen. Uploads take a PDF, a research paper or a YouTube link. Both prototype bugs fixed.
- **Quality:** 80 back-end and 36 front-end tests pass; accessibility checker 0 problems on 10 screens in light, dark, high contrast and 200% text. Design pass done.
- **Deployment:** live site shows every feature on the example lecture; uploads run on a laptop. AWS designed and costed, not built; at 500 lectures a month the AI model is over 99% of the cost.
- **Test bed v1 (100 items):** 93% correct without the loop, 94% with it. Diagrams 93%, charts 87–90%, equations 95%, our slides 100%. The loop barely helped and cost about 15× more. Every item is reported individually.
- **User test plan:** 3–5 blind or low vision students and 1–2 SAS staff, 30 minutes, consent read aloud. Not run yet.

**Cost per 50-slide lecture:** $2.76–2.85 with the accuracy check; $4.88–4.97 with narration (until Dec 31).

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Release, run and cost log | Prototype pipeline to release; run/cost log; Gemini runs. | prototype/runs.csv; final-plan-to-defense.md. | Proposed |
| Shrijana Karki | Consent, script, participants | Consent and session script; recruiting participants for M2. | research/study/consent.md, session-script.md (planned). | Proposed |
| Aakriti Mainali | Test bed and M1 key facts | Accuracy test bed: 100 inputs with answer keys, scoring. | prototypes/testbed/manifest.csv, slides_keys.csv. | Proposed |
| Khemraj Adhikari | M3, M4, cost register | M3 time and M4 cost measurements; cost register. | prototype/runs.csv; resource-and-cost-register.md. | Proposed |


# Week 11 — fixing root causes (in progress)

**Decided:** use the test bed to find root causes and fix them in general ways (prompts, pipeline), never one-off patches; re-run the same frozen 100 items.

**What we did**

- Built a stricter, cheaper checker. On the 9 planted errors it raised 0 false alarms in 5 runs; at low thinking it caught 25 of 27 at half the cost.
- The full 100-item re-run was stopped to save cost; these changes are not yet in the live product.
- API spend for the whole project so far: about $14.40, mostly the test bed.

**What each person did:** not recorded yet; each member adds their week 11 work.


# Defense preparation (planned split)

**What each person did**

| Member | Role | What they did | Evidence | Status |
|---|---|---|---|---|
| Abhinav Pandey | Web app, deploy, deck, demo | Web app, deploy to Vercel, demo script, deck, decisions log. | prototypes/WEB-APP.md; decisions-log.md (Dec 16); defense-deck-plan.md. | Proposed |
| Shrijana Karki | M2 sessions, student voice | M2 sessions and student-voice summary; defense point 5. | results/m2-comprehension.md (planned). | Proposed |
| Aakriti Mainali | M1 results, traceability, rubric | M1 results, traceability, results summary, team rubric. | results/m1-accuracy.md, results/summary.md (planned). | Proposed |
| Khemraj Adhikari | Hypotheses, risks, Q1, scaling | Hypotheses final, risks, Q1 checks, scaling strategy. | docs/hypotheses-final.md, scaling section (planned). | Proposed |


# Demo: how Lectern works, step by step

Live at lectern-abhinavxoxs-projects.vercel.app. This is the flow we show in the defense.

**1. Open a lecture.** The library lists lectures; the example lecture is marked. Uploads (PDF, paper, YouTube link) run on our laptop server.

![Library: lectures and Add a lecture](../prototypes/WEEK10-screens/report-img/library-returning.png){width=100%}

**2. Explain.** Each slide opens with the accuracy badge ("Checked: 27 claims, all supported"), then an overview, the parts, how they relate, spoken math and real tables a screen reader can move through.

![Explain tab for slide 23](../prototypes/WEEK10-screens/report-img/explain.png){width=100%}

**3. Ask.** The student asks a follow-up question; the answer comes only from that slide and says so when the slide doesn't have it. Example: "What is the final L1 distance?" → "456".

![Ask tab with ready-made questions](../prototypes/WEEK10-screens/report-img/ask.png){width=100%}

**4. Listen.** Optional calm narration with transcript and speed control; it never starts by itself, so the screen reader stays in charge.

![Listen tab](../prototypes/WEEK10-screens/report-img/listen.png){width=100%}

**5. Braille.** Download the BRF file for the Monarch or an embosser, plus tactile images.

![Braille tab](../prototypes/WEEK10-screens/report-img/braille.png){width=100%}

**6. SAS review.** Slides the checker could not confirm are listed for SAS staff to correct and approve before a student sees them.

![SAS review editor](../prototypes/WEEK10-screens/report-img/review-editor.png){width=100%}


# Still to do before the defense

| Task | Who |
|---|---|
| One real user session (SAS staff or a blind student, 20 min) | Abhinav recruits, Shrijana runs |
| Correct your rows in this report; real hours | Everyone |
| Rewrite your reflection in your own words and commit it | Everyone |
| Hand-check 10 test bed items | Aakriti |
| Build the 15-minute deck from checklist items FP-01 to FP-19 | Team |
| Two timed rehearsals; backup demo video | Team |
