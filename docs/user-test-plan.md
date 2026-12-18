# Lectern user test plan

**Status:** plan, not yet run. Results go in `results/user-tests/` (names never committed; use P1, P2…).
**Covers:** defense point 5 (evidence the problem is reduced), M2 (comprehension), Q1 (works with screen readers), requirements R1–R5 and N1.

## 1. What we want to learn

| # | Question | Requirement | Pass if |
|---|---|---|---|
| T1 | Can a blind student understand a lecture visual from Lectern alone? | R1 | ≥ 70% correct on comprehension questions (vs the same questions with the original PDF) |
| T2 | Can they find out what they still don't know by asking? | R2 | Gets a correct answer to a follow-up in ≤ 2 tries |
| T3 | Does it work with their own screen reader? | Q1 | Completes all tasks with NVDA, JAWS or VoiceOver, no sighted help |
| T4 | Is the narration helpful and calm, or in the way? | R4 | Median rating ≥ 4/5; says when they'd use it |
| T5 | Is the braille file usable on their device? | R3 | Opens on the Monarch / display; numbers and labels read correctly |
| T6 | Can SAS staff review and release a lecture faster than by hand? | PD-1 | Time to release one lecture vs their current method |
| T7 | Do they trust it? Do they notice the accuracy flags? | N1 | Can say what "Needs a person to check" means |

## 2. Who

| Group | How many | How we reach them |
|---|---|---|
| Blind or low vision students (primary benefit) | 3–5 | SAS advisor, ACB Students, NABS contacts from outreach |
| SAS staff (primary users) | 1–2 | SAS advisor from our interview |
| Parents / independent users (secondary) | 1 if possible | Personal contacts |

Five participants find most usability problems (Nielsen, *Why you only need to test with 5 users*, nngroup.com, 2000). We say clearly that this is a small study.

## 3. Setup
- Remote (Zoom/Teams with screen share off for the participant's privacy) or in person at SAS.
- Their own device and screen reader. Live site: https://lectern-abhinavxoxs-projects.vercel.app
- Material: two slides they have not seen (one chart, one diagram with math), chosen in advance, with an answer key written before the test.
- One facilitator (reads tasks), one note-taker. 30–40 minutes.

## 4. Consent (read aloud, record "yes")
"We are students in COMP 8117 testing a tool called Lectern that explains lecture images. We are testing the tool, not you. It takes about 30 minutes. You can stop at any time without giving a reason. We will take notes but not record your voice or screen unless you agree. We will not use your name; you will be called P1, P2 and so on. Your answers will be used only in our course report and presentation. Do you agree to take part?"
Ask separately: "May we audio-record to check our notes? The recording is deleted after the course."

## 5. Tasks (same order for everyone)
1. Open the example lecture and go to slide 23. *(T3)*
2. Listen to or read the explanation. Then answer: "What two images are being compared?" "What number does the slide end with?" *(T1)*
3. Ask one question of your own about the slide in the Ask tab. *(T2)*
4. Open Listen and play the narration for 30 seconds; change the speed. *(T4)*
5. Download the braille file (braille users only) and open it on your device. *(T5)*
6. Find a slide that is marked "Needs a person to check". What does that mean to you? *(T7)*
7. SAS staff only: upload a lecture, review a flagged slide, approve it; time it. *(T6)*
8. Baseline (counterbalanced, half do it first): answer the same type of questions for a second slide using only the original PDF with their screen reader. *(T1 comparison)*

## 6. What we measure

| Metric | How |
|---|---|
| Comprehension score | Correct answers / questions, against the key written before the test |
| Task success | Done without help / with a hint / failed, per task |
| Time on task | Stopwatch per task |
| Errors | Wrong information they took from Lectern (should be 0) |
| Narration rating | 1–5: helpful, calm, right speed |
| SUS | System Usability Scale, 10 items, read aloud (Brooke, 1996) |
| SAS time | Minutes to release one lecture vs their own estimate today |
| Quotes | Short, with permission, by participant code |

## 7. After each session
- Write up within 24 h in `results/user-tests/P<n>.md` (no names).
- Every problem goes into the issue list with severity (blocks task / slows / cosmetic).
- Fixes follow the week 11 rule: find the root cause and fix it in a general way (prompt, pipeline or UI), never a one-off patch for one slide.

## 8. Risks
- **Few participants.** Report counts, not percentages, below 5.
- **Exam season.** Offer 20-minute short version (tasks 1–4).
- **Our bias.** The facilitator doesn't help; note-taker records hints given.
- **Privacy.** Uploaded slides go to Google Gemini; use only the example lecture or slides SAS approves.

## 9. Owners (to confirm)
| Role | Who |
|---|---|
| Recruiting through SAS and outreach | Abhinav |
| Facilitator | Shrijana |
| Note-taker and write-up | Aakriti |
| Screen reader setup and SUS scoring | Khemraj |
