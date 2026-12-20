---
title: "Lectern: everything we did"
subtitle: "COMP 8117 · SPLASH · Project overview, December 20, 2026"
---

**Team:** Abhinav Pandey (lead), Shrijana Karki, Aakriti Mainali, Khemraj Adhikari
**Live site:** lectern-abhinavxoxs-projects.vercel.app · **Repository:** github.com/Abhinavxox/Splash-Project

This document walks through the whole project in order: the problem, how we found it, what we built, how we tested it, what it costs, what went wrong, and where it stands. It is the long version of the defense; every number in it has a file in the repository behind it.

# 1. Lectern in one paragraph

Blind and low vision students use screen readers, which read text aloud. In technical courses, much of what a lecture teaches sits in diagrams, charts and formulas, and a screen reader skips those or just says "image". Today, staff at Student Accessibility Services (SAS) write descriptions by hand. AI can describe images, but it can be wrong, and a blind student can't see the slide to notice. **Lectern** takes a lecture, explains every visual in words (the values, relationships and steps, not what it looks like), checks every claim in that explanation against the slide, and sends anything uncertain to SAS before a student sees it. Students get the explanation, an optional calm narration, and a braille file.

# 2. How we found the problem (weeks 1–5)

**Weeks 1–2.** We started on a different idea (GPU scaling for a fictional startup). The professor and GA pointed out there was no real, documented problem behind it, so we dropped it.

**Week 3.** Abhinav asked the team: what problems do blind students face in their courses? We spent a week on research and ideas, and the team chose this one.

**Week 4.** We worked two ways at once:

- **Reading.** 116 research papers, about 29 per person, on AI image descriptions, students' experiences, math and braille. Each member kept reading notes (`docs/research/reading-notes/`).
- **Talking to people.** About 14 emails to SAS offices, organisations in Windsor, Canada and North America, and blind students; an accessible survey page whose answers went to a Google Sheet; an open offer to meet.

**Week 5.** Expert Review 1; an interview with the UWindsor SAS accessibility advisor; a reply from the ACB Students president; survey responses.

**What we learned:**

- The barrier is the picture, not the text, and students depend on support staff to get past it.
- The SAS advisor: text is easy now; math, science and formulas are the hard part. Every student is different. Don't build without the people who will use it, and don't rebuild what already exists.
- The ACB Students president: graphs and spatial math are hard; video-only coding material shuts students out; AI has started to help.
- A blind student (P1): usually SAS gives the description; if there's a description field below the image, the screen reader reads that.
- The reading: course visuals are often not accessible, in several countries; AI helps but is over-trusted, makes things up, and is weakest at math; and no study has tested braille, narration or lecture slides with blind students.

**Two changes in direction came from this.** We stopped framing the problem as instructors' time (training instructors isn't a software problem) and made it about student access. And we made SAS the first user, because they already do this work and can check AI output before release.

# 3. Who it is for

| Who | Role | What they need |
|---|---|---|
| SAS staff | Primary user | Explain visuals; review only what's uncertain; release to the student |
| Blind and low vision students | The reason it exists | The correct meaning, with their own screen reader or braille |
| Parents and helpers | Secondary user | Go through a lecture with the student at home |
| Instructors | Supply the material | No extra work |
| The university | Would pay | Accurate, reliable, meets its accessibility duty |
| Our team | Builders | Something we can build and prove in the time we had |

# 4. Requirements (week 6)

| ID | Requirement | How we test it |
|---|---|---|
| R1 | Explain visuals accurately | Test bed of 100 questions; coverage on 20 slides |
| R2 | Braille for embossers and the APH Monarch | Translate back to print and compare |
| R3 | A calm voice that explains like a tutor | Every narration line checked |
| R4 | Lecture PDFs, research papers, YouTube | Prototype P-B |
| N1 | No wrong information | Accuracy loop plus SAS review |

Left out on purpose: books, exams, whiteboards, lab tools, and extra features the SAS advisor suggested. A follow-up questions feature ("Ask") was built in week 10 and removed on December 20.

# 5. Design (week 7)

| We chose | Instead of | Because |
|---|---|---|
| Short iterative loops | One big build | Accuracy was unknown until measured |
| A web app | An installed app | A link works on any device, with the student's own screen reader |
| AI writes, SAS checks | Fully manual or fully automatic | Removes the manual step, keeps a person to catch errors |
| A separate checker | Trusting one AI pass | A blind user can't see a wrong description |
| Braille as BRF files | Our own format | Embossers and the Monarch read BRF directly |
| Video as frames + captions | Sending the whole video | About 4× fewer tokens |

**How Lectern works:** upload (PDF, paper or YouTube link) → split into pages (poppler; frames and captions for video) → describe (Gemini, structured JSON: overview, parts, relationships, math, tables) → **check every claim against the slide, fix, recheck, flag** → SAS reviews flagged slides → the student gets **Explain**, **Listen** and **Braille**.

# 6. Prototypes (weeks 8–9): one per risk

| Prototype | Risk it tested | Result |
|---|---|---|
| P-A · PDF to outputs (Abhinav) | Can we turn a real lecture into all outputs? | Every number survived the braille round trip; $0.34–0.43 per 50 pages |
| P-B · Other inputs (Khemraj) | Papers, YouTube, math | Works; a video hour costs about $0.08 |
| P-C · Voice tutor (Shrijana) | A calm, accurate narration | About 1.5 minutes of audio per slide |
| P-D · Accuracy loop | Can a checker catch errors? | 9 of 9 planted errors caught, no false alarms |

The prototypes also exposed problems: narration added positions ("on the left") that the description never stated; equations inside paper text were missed; and nobody blind had tried any of it yet.

# 7. The app (week 10)

- **Explain:** a check badge ("27 claims, all supported"), then an overview, the parts, how they relate, spoken math (MathML) and real tables. Works with NVDA, JAWS and VoiceOver.
- **Listen:** an optional calm narration with a transcript; never starts by itself; speed 0.75× to 3×.
- **Braille:** a BRF file (Unified English Braille, grade 2, 32 cells) for a braille display, the Monarch or an embosser; tactile images.
- **Review:** the SAS view; lists slides that need a person, lets staff correct and approve.
- **Settings:** brief or full detail; light, dark and high contrast.

The live site runs on Vercel with the example lecture bundled. Uploading a new lecture runs on our laptop server, because it needs PDF and braille tools that Vercel can't run. An accessibility checker found 0 problems on 10 screens in light, dark, high contrast and 200% text. There are 97 automated tests.

# 8. The core algorithm: the accuracy loop

1. **Extract.** Split the explanation into single claims: numbers, labels, relationships, math.
2. **Check.** A separate call sees the slide image and each claim: supported, wrong, or can't tell.
3. **Fix and recheck.** Rewrite only the wrong claims, then check again; at most two rounds.
4. **Flag.** Anything still uncertain goes to SAS before a student sees it. Narration lines go through the same check.

**Week 11 fix.** The test bed showed the first loop barely helped (it fixed 1 of 7 failures at 15× the cost). Instead of patching it, we fixed the cause: the checker now judges factual claims only, with less model "thinking". It caught 25 of 27 planted errors, with no false alarms in 5 runs, at half the cost.

# 9. How we tested it

## 9.1 Accuracy: the test bed

100 questions with known answers: 30 science diagrams (AI2D), 30 charts (ChartQA), 20 equations with LaTeX answers, and 20 real lecture slides. Lectern explains each visual; a separate step answers the question **from Lectern's explanation only**. If the explanation is wrong or incomplete, the answer is wrong.

Grading: exact rules first, then a **strict critic**, a different AI model that sees only the question, the answer key and the answer. Its seven rules: every part of the key must be there; numbers and formulas must match exactly (only formatting may differ); units, labels and names must match; one wrong detail makes the answer wrong; hedging is wrong; no credit for sounding right; if in doubt, wrong.

| Type | Correct |
|---|---|
| Science diagrams | 28 of 30 |
| Charts | 26 of 30 |
| Equations | 19 of 20 |
| Real lecture slides | 20 of 20 |
| **Overall** | **93 of 100** |

The strict critic gave the same result as the original critic. On its first run it failed 7 formulas only for a missing trailing comma, which the rules already called formatting; we made that explicit and re-ran all 100. Both runs are kept.

## 9.2 Coverage

Accuracy asks whether what Lectern says is right. Coverage asks whether it says everything. On 20 real lecture slides, one model listed the facts each slide teaches from the image alone, and a second checked each fact against Lectern's explanation: **165 of 183 facts covered (90%)**, and 14 of 20 slides fully covered. The misses were mostly on two dense slides (a table of contents and a perspective diagram).

## 9.3 Narration

The script is written only from the checked explanation and explains what the data means; for slide 23 it walks through how each cell is subtracted and how the 16 values add up to 456. Every line is checked again, and unconfirmed lines are dropped. **25 of 25 lines** were confirmed on the three example slides.

## 9.4 Braille

We have no Monarch or embosser, so we translate the braille back to print and compare. A bug was dropping backslashes in formulas; the round-trip check found it, and now **136 of 136** numbers survive.

## 9.5 With people

- **P1, a blind student using VoiceOver.** With Lectern, P1 answered the image question correctly. With the PDF alone, P1 "couldn't get the pictures" and guessed. Understanding: 4 of 5 with Lectern, 1 of 5 with the PDF. P1 found the check badge unclear and said they'd rather get material from SAS after it is checked.
- **An AI reviewer** (a lighter model) compared Lectern's explanations with three slides and found no wrong statements, but it rated slide 23 5 of 5 where P1 found it confusing ("didn't say which pixels"). That is why a person still reviews before release.

# 10. Cost

| Input | Cost now |
|---|---|
| 50-page lecture, described | $0.34–0.43 |
| Same, explained and checked | $2.76–2.85 |
| Plus narration | $4.88–4.97 |
| 1-hour YouTube lecture | $0.08 |
| Research paper page with figures | $0.005 |

All AI use for the whole project: about $14.40, mostly the test bed. The check is the largest cost: that is the price of accuracy first. Who pays: the university, which already has to provide accessible material.

# 11. Deployment and scaling

**Today:** Vercel, with the example lecture bundled (checks, narration and braille included); redeploys on every push. **To scale:** an AWS design (CloudFront and S3; API Gateway and Lambda; an SQS queue; Fargate workers; DynamoDB). For 500 lectures a month, AWS compute is about $4; the AI model is over 99% of the cost. The real blockers are not compute: a paid model key for privacy, provincial privacy and accessibility law (FIPPA, AODA), SAS adopting the review step, and reaching more blind students.

# 12. How we worked

| Person | Owned |
|---|---|
| Abhinav (lead) | The idea; decisions on what and when; main prototype and app; outreach |
| Shrijana | Keeping the team moving; outreach and the survey; voice prototype |
| Aakriti | Existing-tools review; testing the pipeline and owning its numbers |
| Khemraj | Existing-tools review; YouTube and other-inputs prototype |
| All four | Reading 116 papers, about 29 each |

Decisions: brainstorm for direction; the lead decided who did what and when. Communication: WhatsApp, in person, Google Meet. Working rules: soft deadlines with a meeting right after; if someone was late, the others covered. Tools: Claude to build; Gemini inside the product; spending capped per run. The weekly log was reconstructed at the end from git history, emails and review feedback, and we say so.

# 13. What went wrong, and what we did

| Challenge | What we did | Result |
|---|---|---|
| Reaching blind people | 14 emails, SAS, ACB Students, survey | Partly: few replies; hardest part of the project |
| Braille dropped backslashes | The round-trip check found it | Fixed: 136 of 136 numbers survive |
| The accuracy loop barely helped | Found the root cause instead of patching | Fixed: stricter checker, half the cost |
| Narration added positions | Narrate only from the checked text | Fixed: 25 of 25 lines confirmed |
| Vercel can't run braille tools | Demo on Vercel; uploads on the laptop; AWS designed | Trade-off: AWS not built |

# 14. What changed in our thinking

- "Saving instructors' time" became **student access**.
- "Students are the main user" became **SAS first**.
- "An AI checker fixes accuracy" became **it barely did; fix the cause**.
- "Blind users will be easy to reach" became **the hardest part**.

**Next time:** pick a problem whose users we can reach; log decisions every week from day one; test with real users earlier.

**Our takeaway:** we did good for the community, under pressure, with limited time and resources.

# 15. Where it stands

**Done:** all four requirements built and working; accuracy measured on 100 items; coverage measured; braille checked by round trip; narration checked line by line; cost measured per lecture; a blind student understood a slide with Lectern that the PDF alone didn't give.

**Not yet:** only one blind student has tested it; not tried on a real Monarch; math braille is not yet proper math braille code; uploads run on our laptop only; cost with the accuracy check is above the CAD $2 per lecture target we set at the start.

# 16. Where to find things

| What | Where |
|---|---|
| Final team report | `docs/Final Report.md` |
| Defense deck and speaker scripts | `docs/deck-final/` |
| Decisions | `docs/decisions-log.md` |
| Reading notes | `docs/research/reading-notes/` |
| Interviews, user session | `research/interviews/`, `results/user-tests/` |
| Prototypes | `prototypes/` |
| Test bed, strict critic, coverage | `prototypes/testbed/` |
| App and server | `webapp/`, `prototype/` |
| Deployment and AWS design | `deploy/`, `docs/deployment-architecture.md` |
