# Lectern: guide for a test session and an expert review

For the team member running it. Print this or keep it open. Rules behind it: `docs/test-protocol.md` (Track B). Full plan: `docs/user-test-plan.md`.

There are two ways a person gives us evidence:

| | **Part A: Test session** | **Part B: Expert review** |
|---|---|---|
| Who | A blind or low vision student, or SAS staff | Someone who knows accessibility: SAS staff, an accessibility specialist, a braille user, an instructor |
| What they do | Use Lectern on a slide and answer questions | Check Lectern's output against the original slides and rate it |
| Time | 30–40 minutes | 30–45 minutes |
| Proves | A real person can understand and use it | The output is correct and fit for students |

---

# Before either one (do this first)

- [ ] **Pick the slides** and write the **answer keys now**, before you meet anyone. Commit them to `results/user-tests/keys.md`. Never change a key afterwards.
- [ ] Open the live site and check it works: https://lectern-abhinavxoxs-projects.vercel.app
- [ ] Know the limits: uploading a new lecture only works on the laptop server; the example lecture has **no** slide marked "Needs a person to check" (use Review → "show every slide" instead, or prepare a lecture with a flagged slide on the laptop).
- [ ] Give the person a code: P1, P2… (test sessions) or R1, R2… (reviewers). **Never** write their name in the repo.
- [ ] Two people: one reads the tasks (facilitator), one writes notes.

---

# Part A: Test session with a person

## A1. Read this consent aloud, and record their "yes"

> "We are students in COMP 8117 testing a tool called Lectern that explains lecture images. We are testing the tool, not you. It takes about 30 minutes. You can stop at any time without giving a reason. We will take notes but not record your voice or screen unless you agree. We will not use your name; you will be called P1, P2 and so on. Your answers will be used only in our course report and presentation. Do you agree to take part?"

Then, separately: *"May we audio-record to check our notes? The recording is deleted after the course."*

## A2. About them (write down, no names)

1. Are you a student, SAS staff, or a parent or helper?
2. Are you blind, low vision, or sighted?
3. Which screen reader and device do you use? (NVDA, JAWS, VoiceOver; laptop or phone)
4. Do you use braille? Which device? (e.g. Monarch, a braille display, printed braille)
5. Today, how do you get the meaning of a chart or diagram in your course material?

## A3. Tasks (same order for everyone; don't help)

Read each task, then stay quiet. If you give any hint, write it down: the task counts as "done with a hint".

| # | Task | Write down |
|---|---|---|
| 1 | Open the example lecture and go to slide 23. | Done / hint / failed; time |
| 2 | Read or listen to the explanation. Then: "What two images are being compared?" and "What number does the slide end with?" | Their answers word for word |
| 3 | Ask one question of your own in the Ask tab. | The question, the answer, was it correct |
| 4 | Open Listen, play 30 seconds, change the speed. | Done / hint / failed |
| 5 | *(Braille users)* Download the braille file and open it on your device. | Opened? Numbers and labels read correctly? |
| 6 | Find where Lectern says how sure it is (the check badge). What does it mean to you? | Their words |
| 7 | *(SAS staff, laptop only)* Upload a lecture, review a slide, approve it. | Minutes taken |
| 8 | Baseline: answer the same kind of questions for a second slide **using only the original PDF**. (Do this first for P2, P4…; last for P1, P3…) | Their answers |

## A4. Questions after the tasks

1. On a scale of 1 to 5, how well did you understand the slide with Lectern? And with the original PDF?
2. Was anything in Lectern's explanation wrong or confusing? What?
3. Did you trust what it said? Why or why not?
4. The narration: was it helpful (1–5), calm (1–5), the right speed (1–5)? When would you use it?
5. What was missing that you needed?
6. Would you use this for your courses? What would stop you?
7. *(SAS staff)* How long does it take you today to make one lecture's visuals accessible? Would this change that?
8. *(Students)* Would you rather get this from SAS after they check it, or use it yourself right away?
9. Anything else you want to tell us?
10. May we quote something you said, using only your code (P1)?

## A5. Usability score (SUS): read aloud, answer 1 (strongly disagree) to 5 (strongly agree)

1. I think I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

(Brooke, 1996.)

---

# Part B: Expert review

## B1. What to tell the reviewer

> "Lectern turns lecture slides into explanations a blind student can read with a screen reader, plus braille and an optional spoken narration. We'd like you to check whether what it says is correct and useful. Please be critical: problems are what we need. Your name won't appear anywhere; we'll call you R1. Is that OK?"

## B2. What the reviewer does

Give them the original slides (PDF) and the live site side by side. Use the same 3–5 slides for every reviewer.

For **each slide**, they:

1. Look at the original slide first.
2. Read Lectern's **Explain** tab for that slide.
3. Mark every statement that is **wrong**, **missing** something important, or **misleading**. Write the exact words.
4. Rate the slide (form below).
5. Ask one question in the **Ask** tab and judge the answer.
6. *(Braille users)* Check the braille file for that slide: are numbers and labels right?
7. *(Optional)* Listen to 30 seconds of narration.

## B3. Review form (one per slide)

| Question | Answer |
|---|---|
| Slide number | |
| Errors found (exact words, and what is actually true) | |
| Important things missing | |
| Accuracy: 1 (many errors) – 5 (no errors) | |
| Completeness: 1 – 5 | |
| Clear for someone who has never seen the slide: 1 – 5 | |
| Ask answer: correct / partly / wrong | |
| Braille correct? yes / no / not checked | |
| Would you give this to a student as is? yes / after fixes / no | |
| Comment | |

## B4. Overall questions

1. What is the most serious problem you saw?
2. What does it do well?
3. Would SAS (or you) use this as a first draft? What would you still have to do by hand?
4. Is the "checked / needs a person to check" badge useful? Would you trust it?
5. What should we change first?
6. May we quote you, using only your code (R1)?

---

# After either one (same day)

- [ ] Write it up within 24 hours: `results/user-tests/P1.md` or `results/user-tests/R1.md`.
- [ ] Score answers against the keys written before. Count every error Lectern made.
- [ ] Put every problem in `results/user-tests/issues.md` with how serious it is.
- [ ] Report counts, not percentages, with fewer than 5 people ("2 of 3 answered correctly").
- [ ] Report sessions that went badly too.
- [ ] No names, emails or recordings in the repo.

---

# Survey

The team already has the survey and its answers. For the deck: one slide with the survey questions and the real answers (no mock answers), and the date it was sent.
