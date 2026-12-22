# Lectern · Q&A preparation

SPLASH Group 5 · COMP 8117 · 5 minutes of Q&A. Owner answers first: **Ab** Abhinav · **Sh** Shrijana · **Aa** Aakriti · **Kh** Khemraj.

Answer in one or two sentences. If you don't know, say so and say how we'd find out. Use only the numbers on the last page.

---

## Process

**Did you follow agile? (Ab)**
Yes, agile principles: short iterations, each one ending in something working, with feedback from the expert reviews and from users, and we re-prioritised after each review. Our cadence followed the review cycle rather than fixed weekly sprints; next time we'd add fixed sprints from the start.

**Why iterative? (Ab)**
Accuracy was the unknown, so we couldn't design the right answer on paper. Each loop was: try, measure on the same test set, keep the best.

**Give an example of an iteration. (Ab)**
The checker. It started by checking claim by claim, then checked each item by its id, then split into two parallel checks. Each version was measured, and we kept what scored better.

**Were your artifacts made at the end? (Ab)**
No. The decisions log, progress reports, expert reviews, prototype designs and the frozen test set were written as we went, because each one fed the next decision.

**Why a requirements table, not a full SRS? (Aa)**
Our requirements changed after each review, so we kept a short table where every requirement has a source and a test. It was easy to update and easy to test against.

**How did you organise the team? (Ab)**
Each person owned an area, the lead set priorities after a group discussion, and we used soft deadlines with a check-in after each.

**What was your biggest team challenge? (any)**
Finding time together with four different schedules. We kept each person's work independent so nobody was blocked, and we covered for each other when needed.

---

## Problem and research

**How did you find the problem? (Sh)**
We started from people: what problems do blind students face in courses? We read 116 papers and contacted support offices, organisations and students.

**Screen readers already read PDFs. What's the problem? (Sh)**
They read text. A diagram, chart or formula is skipped or read as "image", and in technical courses that's often where the key information is.

**Is it a real problem here? (Sh)**
Yes. The UWindsor SAS advisor told us visuals are described by hand, one at a time, and maths is the hardest part. A blind student we tested with couldn't get the pictures from the original PDF.

**Don't existing tools do this? (Sh)**
They do parts. Braille translators turn text into braille, and document readers like MinerU and Datalab read printed text. None explains a visual and checks it against the page. That's our gap.

**Why not just train professors? (Sh)**
Guides already exist and files are still inaccessible. That's why we focused on student access instead of instructors' time.

**What did the SAS advisor change? (Sh)**
He said maths is hardest, so formulas are kept exact and read properly. He said every student is different, so Lectern works with their own screen reader or braille.

---

## Users and requirements

**Who is your main user? (Aa)**
SAS staff: they upload, check flagged slides and send the result. Students are the reason it exists and can use it directly.

**Who pays? (Aa)**
The university. It already has a legal duty to provide accessible material, and about $3 per lecture is far cheaper than staff hours.

**What are your requirements? (Aa)**
Explain visuals accurately, cover every fact on the page, braille, a calm tutor voice, and support for PDFs, papers and YouTube. Above all: no wrong or missing information.

**What did you leave out? (Aa)**
Books, exams, whiteboards and extra features. We chose to do one thing properly.

---

## Design

**Why a web app? (Kh)**
It works on any device with the screen reader the student already uses. There's nothing new to learn.

**Why MinerU and Gemini, not one model? (Kh)**
Printed text should never be reworded, so MinerU copies it exactly. AI is used only to explain the visuals.

**Why MinerU over Datalab? (Kh)**
It's open source and runs on our own GPU server: no per-page fee, and files stay with us.

**What were your prototypes? (Kh)**
We built one per risk: braille output, other inputs like YouTube, the voice tutor, and the accuracy checker. Each was measured before we merged them.

**What did you reject? (Kh)**
- An installed app.
- One model for everything.
- Trusting a single AI pass.
- A fully manual process.

---

## Accuracy (expect these)

**How can you guarantee accuracy? (Ab)**
No AI system can promise zero errors, so we built layers:
1. Printed text is copied, not generated.
2. AI's own sentences are labelled "Enhanced by Lectern".
3. A separate checker compares every item with the page and fixes it by id.
4. Anything it can't confirm goes to a person.

Then we measure the result on a fixed test set.

**A prompt can't stop hallucination. (Ab)**
Right. That's why we don't rely on the prompt. The facts most at risk come from the document itself, the AI's sentences are independently checked against the image, and unresolved cases go to SAS.

**The checker is also AI. Can't it be wrong? (Ab)**
It can, so we tested it. We planted wrong values and labels on 15 pages: it found all 15 and fixed 14. When it's unsure, a person decides.

**How does a student know what came from the slide? (Ab)**
Everything Lectern adds starts with "Enhanced by Lectern", on screen, in braille and in the voice.

**What happens when it's unsure? (Ab)**
The page is flagged and SAS reviews it before the student gets it.

---

## Testing and evidence

**How did you test it? (Aa)**
On 100 questions with known answers: diagrams, charts, equations and real lecture slides. A separate step answers each question using only Lectern's explanation, so a missing or wrong fact gives a wrong answer.

**Results? (Aa)**
About 92–93% accuracy and over 90% coverage in our automated runs. Our team test of the final version scored 98% coverage, 93% accuracy, 95% on maths and 90% on images.

**Why are the two results slides different? (Aa)**
They measure different versions: the automated run tested an earlier build, and the team test the final version. Images are the lowest score in both, and that's our focus next.

**The grader is a model. Isn't that circular? (Aa)**
We reduce that: exact-match rules come first, the answer keys come from public datasets, and the strict grader only sees the question, the key and the answer.

**Did it help a real student? (Aa)**
Yes. With Lectern, our blind tester answered correctly and rated understanding 4 of 5. With the original PDF they had to guess and rated it 1 of 5. That's one person, so January testing with SAS is the next step.

**What did SAS say? (Aa)**
We sent them a review document and examples. They found it very interesting and useful, and we're meeting in January, when they'll connect us with CNIB.

**How did you test braille without a device? (Kh)**
Every braille file is translated back to print and compared with the original. All words and numbers survived, and this check caught a real bug early.

---

## Cost, deployment, privacy

**What did it cost? (Kh)**
Mostly time: about 150–300 team hours. AI cost about $14 in total.

**Cost per lecture? (Kh)**
About $3 for a 50-page lecture explained and checked, and about $5 with narration. Checking is the biggest cost: that's the price of accuracy.

**Does it scale? (Ab)**
Yes. The demo is on Vercel, uploads run on an AWS server, and MinerU runs on a GPU server that handles five documents at once and queues the rest.

**Privacy? (Kh)**
We store no student identity. Real use would need a paid AI key, so data isn't used for training, and sign-off from the privacy office.

---

## Learning and limits

**What assumptions changed? (Ab)**
- "AI describes it" became "AI explains, a checker verifies, a person decides".
- "Describe how it looks" became "explain what it means".
- "Save instructors' time" became "student access".

**What would you do differently? (Kh)**
Recruit users from week one, use fixed sprints and daily logs from the start, set the test set before building, and integrate early.

**What's not achieved? (Kh)**
- Testing with more blind students (planned with SAS in January).
- A real braille device.
- Nemeth maths braille.
- Stronger diagram explanations.

**Biggest trade-off? (Ab)**
Accuracy over speed and cost. One wrong fact is worse than a short wait for review.

**What did you learn as engineers? (each, one line)**
Measure before you claim; a requirement needs a test; integrate early; record decisions when you make them.

**Did you use AI to build it? (Ab)**
Yes, as a coding assistant, and we disclosed it. Every output was checked by tests. Gemini is part of the product.

---

## Numbers to remember

| | |
|---|---|
| Papers read | 116 |
| Test set | 100 questions (30 diagrams, 30 charts, 20 equations, 20 slides) |
| Automated run | 92–93% accuracy · ~91% coverage |
| Team test | 98% coverage · 93% accuracy · 95% maths · 90% images |
| Planted errors | 15 of 15 found, 14 fixed |
| Blind tester | understanding 4 of 5 with Lectern vs 1 of 5 without |
| SAS | 4 staff reviewed; meeting in January with CNIB |
| Cost | ~$3 per lecture checked · ~$14 AI total · 150–300 team hours |
