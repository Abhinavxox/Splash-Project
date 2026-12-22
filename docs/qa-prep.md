# Lectern · Q&A preparation

SPLASH Group 5 · COMP 8117 final defense · 5 minutes of Q&A after the talk.

**How to use this.** Each question has an owner who answers first. Answer in two or three sentences, then name the evidence. If you don't know, say so and say how we would find out. The professor grades what we can show, not what we claim, so never round a number up and never invent one.

**Three rules for every answer**
1. **Lead with the answer**, then the reason, then the evidence ("it's in the decisions log").
2. **Admit the weak spot first** when there is one. "We didn't, and here's what we did instead" beats a defensive answer.
3. **Use our real numbers.** The numbers sheet is at the end.

Owners: **Ab** = Abhinav · **Sh** = Shrijana · **Aa** = Aakriti · **Kh** = Khemraj

---

## 1. Process: agile, iteration, artifacts

**1.1 Did you follow agile? (Ab)**
Not strictly, and we say so on the slide. Our work was iterative, but it was paced by the three expert reviews, not by fixed weekly sprints. The commit history shows bursts before each review (Oct 25–29, Nov 13–16) and 57 of our last 100 commits in Dec 16–20. We had no fixed sprint or daily log until week 10. If we started again we would run one-week sprints with a shared backlog from week 3.
*Evidence:* `git log` commit dates · `docs/decisions-log.md` · lifecycle slide.

**1.2 Then why do you call it iterative? (Ab)**
Because each requirement went through try, measure, keep the best, repeat. Examples: the checker went from checking one claim at a time, to checking each item by id, to two parallel calls. The explain prompt went from Layout (where things are) to Understand (what it means). Each change was measured on the same frozen 100-item test set.
*Evidence:* `prototypes/testbed/` (v1, week 11, v3) · `docs/decisions-log.md`.

**1.3 Why iterative instead of designing everything up front? (Ab)**
Accuracy was the unknown. No published study gave AI accuracy on lecture diagrams, so we could not design the right answer on paper. Short loops let us find errors early, for example the braille check found a bug that dropped LaTeX backslashes on its first run.
*Evidence:* `docs/decisions-log.md` (Dec 16, braille) · design slide.

**1.4 Were your artifacts made at the end? (Ab)**
Most were not: the decisions log, progress reports, expert reviews, prototype DESIGN files and the frozen test set were written as we went, and their git dates show it. One was not: the weekly log was rebuilt in December from git and emails, and we say so openly. We would log daily from day one next time.
*Evidence:* git dates on `docs/decisions-log.md`, `docs/Progress Report 01.md`, `prototypes/*/DESIGN.md` · `docs/weekly-log/` (marked rebuilt).

**1.5 Why a requirements table and not a full SRS? (Aa)**
Four people, and requirements that changed after each review. A short table with an ID, a source and a test for every requirement was enough to check against, and cheap to change. A full SRS would have been out of date after each review.
*Evidence:* requirements slide · `docs/design-rationale.md`.

**1.6 How did your project change direction? (Ab)**
In early October we dropped a GPU-scaling idea because we couldn't show real evidence or a real stakeholder. We compared six ideas during reading week and dropped those that existing apps already solve. We chose accessible lecture slides after a real Stanford lecture gave a screen reader almost nothing from its formula and diagram slides.
*Evidence:* `docs/decisions-log.md` (Oct 7 – Oct 25).

**1.7 How did you manage the team? (Ab)**
The lead decided who does what and when, after a group brainstorm. Each person owned one area: research and outreach, other inputs, testing. We used soft deadlines with a meeting right after, and if someone was late we covered and kept going. We communicated on WhatsApp, in person and on Google Meet.
*Evidence:* `docs/team-charter.md` · team slide.

**1.8 What went wrong in the team? (any)**
We were rarely all free at once because of other courses, electives and workshops. Integration came late: four prototypes were merged at the end instead of one app growing. Hours were not logged on the day.
*Evidence:* constraints and limitations slides.

---

## 2. Problem and research

**2.1 How did you find the problem? (Sh)**
We started from people, not a product: what problems do blind students face in their courses? Then we did two things at once. We read 116 papers, about 29 each, and contacted about 14 support offices, organisations and students, and ran a survey.
*Evidence:* `docs/paper-reading-division.md` · `docs/research/reading-notes/` · `docs/weekly-log/week-03.md`–`week-05.md`.

**2.2 Screen readers already read PDFs. What's the problem? (Sh)**
They read text. A diagram, chart or formula without a written description is skipped or read as "image". Our own scan of 27 course files: 12 untagged, 376 of 1852 pages mostly pictures, 3 percent of figures described, 0 formulas described.
*Evidence:* `docs/defense-stress-test.md` (Q1) · `research/pdf-scan/` · `research/evidence-register.md` (#1).

**2.3 Is this a real problem at UWindsor, or only in papers? (Sh)**
The SAS accessibility advisor told us visuals are described by hand, one request at a time, and that maths and formulas are the hardest part. One blind student (P1) could not get the pictures from the original PDF and had to guess. We have not measured how many UWindsor students are affected, and we don't invent a number.
*Evidence:* `research/interviews/2026-11-24-sas-advisor-summary.md` (recording in `research/interviews/raw/`) · `results/user-tests/P1-session.md`.

**2.4 What did the research tell you? (Sh)**
Three things. Course visuals are often not accessible, in studies from several countries. Students rely on support staff. AI helps, but users trust it even when it is wrong, and maths is its weakest area. And against us: we found no study that tested braille, narration or lecture slides with blind students, so it isn't proven, including by us.
*Evidence:* research slide · `docs/research/reading-notes/README.md`.

**2.5 Isn't your research biased toward people who complain? (Sh)**
Yes, there is complaint and survivorship bias in forums and lawsuits. That's why we also used measurements of real files and institution policies, which don't depend on who complains.
*Evidence:* `docs/defense-stress-test.md` (Q10).

**2.6 Don't existing tools already do this? (Sh)**
Pieces exist, but not this. Duxbury and liblouis turn text into braille, and we use liblouis. MathCAT reads maths only if it's already coded. Datalab and MinerU read printed text, and we use MinerU. Seeing AI gives one or two unchecked sentences. Adobe auto-tag adds structure but no meaningful alt text. None explains a visual and checks it against the page.
*Evidence:* existing-tools slide · `research/candidates/07-current-solutions.md` · `docs/assistive-tech-and-scope.md`.

**2.7 Why not just train professors to make accessible slides? (Sh)**
That's a fair alternative, and we say so. Guides already tell professors what to do, and files are still inaccessible. That's why we changed our goal from "save instructors' time" to "student access": training instructors isn't a software problem.
*Evidence:* requirements slide ("Changed") · `docs/defense-stress-test.md` (Q18).

**2.8 What did the SAS advisor change in your design? (Sh)**
He said maths is the hard part, so formulas are kept exactly and read properly. He said every student is different, so Lectern works with the student's own screen reader or braille. He said don't rebuild what exists, so we reviewed existing tools first. He also suggested more features, and we kept our scope.
*Evidence:* advisor slide · interview summary.

**2.9 Who did you actually talk to? (Sh)**
The UWindsor SAS accessibility advisor (recorded interview, Nov 24). The ACB Students president, by email. Two survey responses, including P1, a blind student who also did a test session. And four people in the SAS department, who received our review document and examples in December.
*Evidence:* `research/interviews/` · `results/user-tests/P1-session.md`.

---

## 3. Stakeholders, users and requirements

**3.1 Who is your main user, and why not the student? (Aa)**
SAS staff, because they adopt it: they upload the lecture, check the flagged slides and send the result. Students are the reason it exists and can use it directly, but our interview and survey both said students rely on SAS today, and P1 said they'd rather get it "from SAS after they check it".
*Evidence:* stakeholders and users slides · P1 session.

**3.2 Who pays? (Aa)**
The university, which already has a legal duty to provide accessible material under AODA. About $3 per 50-page lecture to explain and check is far less than a staff member's hours.
*Evidence:* cost slide · `docs/compliance-notes.md`.

**3.3 What are your requirements? (Aa)**
R1 explain visuals accurately. R2 full coverage: every printed and visual fact on the page is said. R3 braille for embossers and the Monarch. R4 a calm voice that explains like a tutor. R5 lecture PDFs, papers and YouTube. N1 no wrong or missing information. Every one has a test.
*Evidence:* requirements slide.

**3.4 How do you test each requirement? (Aa)**
R1: 100 questions with known answers. R2: a fact-by-fact coverage check on 20 lecture slides. R3: braille is translated back to print and every number and word compared. R4: narration reads only the checked text. R5: prototype P-B. N1: the checker, plus SAS review of flagged pages.
*Evidence:* `prototypes/testbed/` · `prototype/braille.py` · `prototypes/PB-input-formats/`.

**3.5 What did you leave out, and why? (Aa)**
Books, exams, whiteboards, lab tools and extra features the SAS advisor suggested. Four people in nine weeks had to do one thing properly. Accuracy first.
*Evidence:* requirements slide.

**3.6 Your scope changed. Is that a failure? (Aa)**
No. Changing "save instructors' time" to "student access" came from evidence, and we recorded why. We also removed the "ask a question" feature (R2 in an earlier version) to focus on accuracy and coverage.
*Evidence:* `docs/decisions-log.md`.

---

## 4. Constraints, design choices and prototypes

**4.1 What constrained you most? (Kh)**
Reaching blind users: few replies, one user test. Then time (about nine weeks after the pivot), four students with other courses, almost no budget, and no braille hardware. For each one we have a response on the constraints slide.
*Evidence:* constraints slide.

**4.2 Why a web app and not an installed app? (Kh)**
A link works on any device with the screen reader the student already uses. Nothing new to install or learn, which the SAS advisor stressed.
*Evidence:* design slide.

**4.3 Why two tools, MinerU and Gemini, instead of one model? (Kh)**
Printed text should never be paraphrased. MinerU copies it exactly with its position, and AI is used only where words don't exist yet: explaining the visuals. On our test set this fixed printed text (a table-of-contents slide went from 4 of 13 facts to all of them).
*Evidence:* `prototypes/testbed/v3/RESULTS.md`.

**4.4 Why MinerU and not Datalab? (Kh)**
MinerU is open source and self-hosted on our GPU server, so there's no per-page fee and the files stay on our server. Datalab is a commercial service, which means a fee and sending files out.
*Evidence:* existing-tools slide · system design slide.

**4.5 Why BRF for braille? (Kh)**
It's the standard file that embossers and the APH Monarch open directly, so we didn't invent a format.
*Evidence:* `docs/decisions-log.md` (Dec 16, braille).

**4.6 What were the four prototypes, and why four? (Kh)**
One per risk, each measured. P-A, PDF to braille: every number survived the braille round trip, $0.34–0.43 per 50 pages. P-B, other inputs: papers and YouTube, about $0.08 per hour of video. P-C, a voice tutor: about 1.5 minutes of calm audio per slide. P-D, an accuracy loop: caught 9 of 9 planted errors with 0 false alarms on 59 claims.
*Evidence:* `prototypes/PA-*`, `PB-*`, `PC-*`, `PD-*` (each has DESIGN.md and an output PDF).

**4.7 What did you reject, and why? (Kh)**
An installed app, because students already have screen readers. One model for everything, because it rewrites printed text. Trusting one pass, because a blind student can't catch a wrong fact. Fully manual, because it's too slow. Our own braille format, because devices read BRF.
*Evidence:* design slide.

---

## 5. Accuracy and hallucination (expect several of these)

**5.1 How can you guarantee it's accurate? (Ab)**
We can't guarantee it, and we don't claim to. We reduce errors in layers and send what we can't confirm to a person:
1. Printed text is copied by MinerU, never rewritten by a model.
2. AI only explains visuals, and every sentence it adds is labelled "Enhanced by Lectern".
3. A separate checker reads the page image and every item. It lists every fact on the page, finds the item that states it, and fixes wrong items by id.
4. If two checker passes disagree, the page goes to SAS instead of guessing.
5. Braille is checked by translating it back to print.
And we measure the result on a frozen test set instead of trusting it.
*Evidence:* "How we keep it accurate" slide · `prototype/structured.py`.

**5.2 A prompt can't stop a model from hallucinating. Why trust it? (Ab)**
Agreed: the prompt alone doesn't. That's why accuracy doesn't rest on the prompt. The facts most likely to be made up (printed text and numbers) come from MinerU, not the model. Everything the model writes is checked by a separate call that compares it with the image. And unresolved disagreements go to a person.
*Evidence:* system design slide · planted-error test.

**5.3 Isn't the checker the same kind of model? It can be wrong too. (Ab)**
Yes, it uses the same model family, so errors can be shared. Three things reduce that: it is a separate call that sees only the image and the items, not the original reasoning. A second pass checks only what changed. And when passes disagree, a person decides. We tested it with planted errors: it found 15 of 15 wrong values and labels and fixed 14. It is weaker at noticing deleted lines: one deleted chart value stayed lost. We also found a real miss: it accepted "n sub a" where the slide had "n superscript a".
*Evidence:* `prototypes/testbed/v3/planted-after.json`.

**5.4 How does the student know what came from the slide and what came from AI? (Ab)**
Every item carries its source. Lectern's own sentences are shown and read after "Enhanced by Lectern", on screen, in braille and in the voice. Printed text is read as printed.
*Evidence:* Examples page in the app · `prototype/structured.py`.

**5.5 What happens when the checker isn't sure? (Ab)**
The page is marked "needs a person", and SAS reviews it before the student gets it. Example: on a mosquito life-cycle page, one pass said 4 photos and the other said 5, so it went to a person. On the 53-slide demo lecture, 15 slides were flagged.
*Evidence:* `prototype/out/examples-v2/checks/page-002.json` · live 53-slide lecture.

**5.6 What about maths specifically? (Ab)**
Printed equations keep MinerU's LaTeX and are shown as MathML. They're spoken as plain sentences, symbol by symbol. Maths braille is UEB, not Nemeth, and that's a stated limitation.
*Evidence:* maths items in the examples · limitations slide.

---

## 6. Evidence and testing (Aakriti leads, everyone should know this)

**6.1 How did you test accuracy? (Aa)**
On 100 questions with known answers: 30 science diagrams (AI2D), 30 charts (ChartQA), 20 equations and 20 real lecture slides. Lectern explains each image, then a separate step answers the question using only Lectern's explanation, so if a fact is wrong or missing, the answer is wrong. Grading uses exact rules first, then a strict critic: a different model that sees only the question, the key and the answer, and marks anything in doubt as wrong. The test set was frozen before we changed the pipeline.
*Evidence:* `prototypes/testbed/` (FREEZE.json, manifest.csv, critic_strict.py).

**6.2 What were the results? (Aa)**
First version: 93 of 100 accurate, 90.2% coverage. New pipeline: 92 of 100, 91.7% coverage. Printed text improved a lot, diagrams didn't. In our team test of the final version: 98% coverage, 93% accuracy, 95% maths, 90% images.
*Evidence:* `prototypes/testbed/v3/RESULTS.md`, `summary.json` · team test slide.

**6.3 Why measure accuracy and coverage separately? (Aa)**
Because they fail differently. An explanation can be 100% accurate and still leave out half the page. A blended score would hide the weak spots, which are diagrams and missing facts.
*Evidence:* results slide.

**6.4 The two results slides show different numbers for the same 100 cases. Why? (Aa)**
**Team to confirm before the defense.** Say clearly which version each tested and how it was graded. The automated run (92 and 91.7%) tested the structured pipeline in Layout mode and was graded by models. Our separate evaluation module scored that same Layout run lower on maths (53%) and images (57%), because it also demands a plain-language meaning and no position words. Explain how the team test was run and graded.
*Evidence:* `prototypes/testbed/v3/` · `prototypes/testbed/eval/REPORT.md`.

**6.5 Your grader is a model. Isn't that circular? (Aa)**
Partly, and we say so. We reduce it three ways: exact rules come first, the critic is strict and sees only the question, the key and the answer, and the answer keys come from public datasets, not from us. The strict critic changed nothing: all 93 correct answers stayed correct. Coverage fact lists are model-made, which is a stated caveat.
*Evidence:* `prototypes/testbed/STRICT-AND-COVERAGE.md`.

**6.6 Did you tune on your test set? (Aa)**
Five of the 100 images were used while building the new pipeline, for the Examples page and the planted-error test. We report it: without them, 87 of 95.
*Evidence:* `TUNED_ON` in `prototypes/testbed/v3/run_v3.py`.

**6.7 How do you know it actually helps a blind student? (Aa)**
One session with one blind student (P1). With Lectern, P1 answered the image question correctly and asked a follow-up that was answered correctly. With the original PDF alone, P1 couldn't get the pictures and guessed. Self-rated understanding: 4 of 5 with Lectern, 1 of 5 with the PDF. SUS score 75, above the usual average of 68. One person is not proof, and we say so.
*Evidence:* `results/user-tests/P1-session.md`.

**6.8 Was that user test run properly? (Aa)**
Mostly, with one deviation we state openly. Our protocol says to write the answer keys before the session, and we didn't. The keys came from Lectern's checked description, which existed before the session. One question was ambiguous: P1 read "what number does the slide end with" as the slide number. We reworded it for next time.
*Evidence:* `results/user-tests/P1-session.md` · `docs/test-protocol.md`.

**6.9 What did SAS say? (Aa)**
We sent a review document and example set to four people in the SAS department. We couldn't meet before the new year. Two replied that it seems very interesting and useful, and we meet in January, when they'll connect us with CNIB to work on it together. That's interest, not yet validation.
*Evidence:* the email thread.

**6.10 How did you test braille without a Monarch? (Kh)**
Every BRF file is translated back to print by liblouis and compared with the original: on the examples, 832 of 832 words and 90 of 90 numbers survived. This check found a real bug on its first run (LaTeX backslashes dropped), which we fixed. It hasn't been tried on a real device.
*Evidence:* `prototype/braille.py` · `docs/decisions-log.md`.

**6.11 How did you test the narration? (Aa)**
Narration reads exactly the checked items, so it inherits the same coverage and accuracy. P1 rated it helpful 4, calm 4, speed 3 of 5. An early version added position words like "on the left", and reading only from the checked text fixed that.
*Evidence:* P1 session · `prototype/structured.py`.

**6.12 What software tests do you have? (Ab)**
Automated back-end tests on the pipeline, including merge by position, fixes by id, coverage and braille marking, and front-end tests on the app, including that narration moves to the next line on its own. Accessibility scans with axe-core found 0 violations.
*Evidence:* `prototype/tests/` · `webapp/src/*.test.tsx`.

---

## 7. Cost, deployment, privacy

**7.1 What did the project cost? (Kh)**
Mostly time: about 150 to 300 team hours, roughly $3,750 to $7,500 at $25 an hour. AI cost about $14.40 in total, mostly the test set. Hosting and tools were nearly free.
*Evidence:* cost slide.

**7.2 What does one lecture cost? (Kh)**
A 50-page lecture costs $0.34–0.43 to describe, about $2.80 explained and checked, and about $4.90 with narration. A one-hour YouTube lecture is about $0.08. The checker is the biggest cost: that's the price of accuracy first.
*Evidence:* cost slide · `docs/resource-and-cost-register.md`.

**7.3 Where does it run? Can it scale? (Ab)**
The demo site is on Vercel. Uploads run on a small AWS server behind an access code, so only our team can spend AI credits. MinerU runs on a GPU server with 24 GB of memory. It handles up to 5 documents at once and queues the rest. A 53-slide lecture took a few minutes to explain, split into 5 chapters and 7 batches.
*Evidence:* `docs/deployment-architecture.md` · the live site.

**7.4 What about privacy and the law? (Kh)**
Files are sent to Google for the AI step. On the free tier Google may use that data, so real use needs a paid key. We store no student identity. AODA requires accessible course material, and FIPPA governs the data. This hasn't been cleared with the privacy office yet.
*Evidence:* `docs/compliance-notes.md`.

---

## 8. Learning, limitations and trade-offs

**8.1 What assumptions did you change? (all; Ab leads)**
1. "AI describes it, done" became "AI explains, a separate checker verifies, a person decides when unsure".
2. "Save instructors' time" became "student access".
3. "Describe what it looks like" became "explain what it means" (the Understand mode).
4. "We won't build braille" (Oct 25) was reopened on Dec 16 because experts asked for it.
5. "One model reads everything" became "copy printed text, explain only visuals".
*Evidence:* `docs/decisions-log.md` records each reversal and why.

**8.2 What would you do differently? (Kh)**
Recruit users in week 1 through SAS, log hours and decisions daily from day one, use fixed one-week sprints with a shared backlog from week 3, freeze the test set and pass marks before building, and integrate early: one app instead of four prototypes merged late.
*Evidence:* limitations slide.

**8.3 What didn't you achieve, and why? (Kh)**
- **Only one blind student tested it.** Few replies came in before the term ended, and SAS will help in January.
- **Not tried on a real Monarch.** We have no hardware.
- **Maths braille is UEB, not Nemeth.** liblouis's maths support for our LaTeX input is UEB.
- **Diagrams are the weakest measure.** Explaining drawings is harder than copying text.
*Evidence:* limitations and close notes.

**8.4 Justify your biggest trade-off. (Ab)**
Accuracy over speed and cost. Checking costs several times more than explaining, and pages that can't be confirmed wait for a person. For a blind student who can't see the slide, one wrong fact is worse than waiting.
*Evidence:* cost slide · design slide.

**8.5 Another trade-off: why limit scope so much? (Aa)**
To do one thing properly and prove it. Every extra feature would have taken time from accuracy and testing.

**8.6 What did you learn as software engineers? (each person, one sentence)**
Prepare your own line. Examples:
- Measure before you claim.
- Write the test before the change.
- Integrate early.
- Record decisions when you make them, not later.
- A requirement without a test isn't a requirement.

---

## 9. AI use (be ready, the course requires disclosure)

**9.1 Did you use AI to build this? (Ab)**
Yes, and we disclose it. Claude was our engineering assistant for code, tests and document drafts. Gemini is part of the product. Every AI output was checked by tests, by reading it against the repo, or against answer keys. AI produced no evidence: no interview data, survey answers, user results or hours.
*Evidence:* `docs/ai-use-disclosure.md`.

**9.2 Then what did you engineer? (Ab)**
The problem framing, research, requirements, design decisions, test design, outreach and every judgement about what to keep or drop. The decisions log shows each choice, the options and the evidence behind it.

---

## 10. Quick-fire answers

| Question | One-line answer |
|---|---|
| What is Lectern? | It explains every visual on a lecture page in words, checks it against the page, and makes narration and braille from that checked text. |
| Who is it for? | SAS staff first; blind and low-vision students directly. |
| How accurate? | 92–93 of 100 on our frozen test; diagrams are the weak spot. |
| Coverage? | 91.7% in the automated run; 98% in our team test. |
| Braille? | liblouis, UEB grade 2, checked by translating it back to print. |
| Does Gemini make the braille? | No, liblouis does. Gemini only writes explanations. |
| Biggest risk? | A wrong fact the student can't see; that's why there's a checker and a person. |
| Biggest lesson? | Measure, don't claim. |
| What's next? | January meeting with SAS and CNIB, and more user sessions. |

---

## Numbers sheet (memorise)

| What | Number | Where from |
|---|---|---|
| Papers read | 116 (about 29 each) | `docs/paper-reading-division.md` |
| Outreach emails | about 14 | weekly log, weeks 4–5 |
| Course files scanned | 27; 12 untagged; 3% of figures described | `research/pdf-scan/` |
| Test set | 100 items: 30 diagrams, 30 charts, 20 equations, 20 slides | `prototypes/testbed/` |
| Accuracy, v1 → new | 93 → 92 of 100 (87 of 95 without tuned images) | `v3/RESULTS.md` |
| Coverage, v1 → new | 90.2% → 91.7% | `v3/RESULTS.md` |
| Team test | 98% coverage · 93% accuracy · 95% maths · 90% images | team test slide |
| Planted errors | 15 of 15 found, 14 fixed; 1 deleted value stayed lost | `v3/planted-after.json` |
| Prototype D | 9 of 9 planted errors, 0 false alarms on 59 claims | `prototypes/PD-accuracy-loop/` |
| Braille round trip | 832 of 832 words, 90 of 90 numbers | `prototype/braille.py` |
| P1 | understanding 4 vs 1; SUS 75 | `results/user-tests/P1-session.md` |
| SAS review | 4 staff; 2 replies; January meeting, CNIB | email |
| AI spend | about $14.40 total | cost slide |
| Per 50-page lecture | $0.34–0.43 described; ~$2.80 checked; ~$4.90 with narration | cost slide |
| Team time | about 150–300 h | cost slide |
| Demo lecture | 53 slides, 5 chapters, 7 batches, 15 flagged for a person | live server |
| MinerU server | 24 GB GPU, 5 documents at once | system design slide |
