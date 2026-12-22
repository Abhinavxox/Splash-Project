# Speaker scripts · SPLASH Group 5 · Lectern

Target: about 14 min 20 s of talking, inside 15 minutes. Read the line in quotes; stage directions are in brackets. The last word of each part names the next speaker.

| # | Slide | Speaker | Time |
|---|---|---|---|
| 1 | Lectern | Abhinav | 15 s |
| 2 | The problem | Abhinav | 35 s |
| 3 | How we found the problem | Shrijana | 30 s |
| 4 | What our reading showed | Shrijana | 30 s |
| 5 | What already exists | Shrijana | 35 s |
| 6 | What we heard | Shrijana | 30 s |
| 7 | The SAS advisor interview | Shrijana | 30 s |
| 8 | Stakeholders | Aakriti | 25 s |
| 9 | Who uses it | Aakriti | 30 s |
| 10 | Requirements and scope | Aakriti | 30 s |
| 11 | Constraints | Khemraj | 25 s |
| 12 | Engineering process | Abhinav | 35 s |
| 13 | Team | Abhinav | 15 s |
| 14 | Design choices | Khemraj | 30 s |
| 15 | Prototypes | Khemraj | 30 s |
| 16 | System design | Abhinav | 50 s |
| 17 | How we keep it accurate | Abhinav | 35 s |
| 18 | Demo | Abhinav | 150 s |
| 19 | Results | Aakriti | 40 s |
| 20 | Team test | Aakriti | 55 s |
| 21 | Cost | Khemraj | 30 s |
| 22 | Met and unmet | Khemraj | 30 s |
| 23 | Limitations and lessons | Khemraj | 35 s |
| 24 | Questions | Abhinav | 10 s |

## Abhinav · 345 s, 8 slides

### Slide 1 · Lectern (15 s)
> Hi, we're SPLASH Group 5, and this is Lectern. I'm Abhinav, with Shrijana, Aakriti and Khemraj.

### Slide 2 · The problem (35 s)
> Blind and low vision students can't get the meaning of diagrams, charts and formulas on their own. A screen reader skips a picture, or just says "image". In technical courses, the key information is often only in that picture. Today support staff describe each one by hand, and AI can help but gets details wrong. Lectern explains every visual and checks it, so staff can work faster and students get accurate access. Shrijana.

### Slide 12 · Engineering process (35 s)
> Our process was iterative, paced by the expert reviews. We researched, planned, and finalized the requirements. Then we took them one at a time: inputs, narration, the models, and last the checker. For each one we tried options, measured them and kept the best.

### Slide 13 · Team (15 s)
> Quickly, who did what: I led and built the main pipeline, Shrijana led research and outreach, Khemraj the other inputs, and Aakriti the testing. Khemraj.

### Slide 16 · System design (50 s)
> Here's the final system. A lecture is split into chapters. Then two things run at the same time: MinerU reads everything printed, with its position, and Gemini explains each visual. We merge them by position into one ordered list per page, each item with an id. A checker then lists every fact on the page, finds the item that covers it, and fixes wrong items by id. Narration and braille are made from that same checked list. MinerU runs on our GPU server and handles five documents at once.

### Slide 17 · How we keep it accurate (35 s)
> Four rules keep it accurate. Printed text is copied, never rewritten. Every sentence Lectern adds is labelled "Enhanced by Lectern", so the student knows what we added. The checker works by item id. And if two checks disagree, a person decides; on this mosquito page they disagreed on four or five photos, so it went to SAS. Braille is made by liblouis, not AI.

### Slide 18 · Demo (150 s)
> Let me show it live. (Open Examples.) Here's one picture explained two ways: Layout says what's drawn where, Understand says what it means; on the food web, trout eat shrimp. (Play the narration: Lectern's own words start with "Enhanced by Lectern".) (Open the braille.) (Open the 53-slide lecture: it was split into five chapters.) (Show one slide flagged for a person.) Aakriti.

### Slide 24 · Questions (10 s)
> Thank you. We're happy to take questions.


## Shrijana · 155 s, 5 slides

### Slide 3 · How we found the problem (30 s)
> We started from people, not a product. We asked what problems blind students face in their courses, then went two ways at once: we read 116 papers, about 29 each, and we wrote to about 14 support offices, organisations and students, and ran a survey.

### Slide 4 · What our reading showed (30 s)
> The reading told us one thing clearly: the tools read text, but the lesson is often a picture. Students depend on support staff. AI helps, but people trust it even when it's wrong, and maths is its weakest area. And we found no study that tested this with blind students, so nobody has proven it yet, including us.

### Slide 5 · What already exists (35 s)
> Turning text into braille is solved: tools like Duxbury and liblouis do it, and we use liblouis. Document readers like Datalab and MinerU read what's printed, and we use MinerU. What none of them do is explain a visual and check it. That's Lectern's place: explain each visual, check it against the page, then hand it to braille, narration and support staff.

### Slide 6 · What we heard (30 s)
> Three sources gave one pattern. The SAS advisor said visuals are described by hand, one at a time, and maths is the hardest part. The ACB Students president said graphs and spatial maths are hard. Our survey student said it works only when the material is well prepared. So the barrier is the picture, and SAS became our first user.

### Slide 7 · The SAS advisor interview (30 s)
> The advisor's points shaped the design. He said maths is the hard part, so formulas are kept exactly and read aloud properly. He said every student is different, so Lectern works with their own screen reader or braille. And he said don't rebuild what exists, so we reviewed existing tools first. Aakriti.


## Khemraj · 180 s, 6 slides

### Slide 11 · Constraints (25 s)
> Our constraints: about nine weeks, four students with other courses, almost no budget, and no braille hardware, so we check braille by translating it back to print. The biggest one was reaching blind users. Abhinav.

### Slide 14 · Design choices (30 s)
> Before coding we made five choices. A web app, so it works with the student's own screen reader. MinerU for printed text and Gemini only for visuals, instead of one model. A separate checker, because a blind student can't catch a wrong fact. AI writes and SAS checks. And braille as a standard BRF file.

### Slide 15 · Prototypes (30 s)
> We built one prototype per risk, and measured each one. PDF to braille kept every number. Other inputs: papers and YouTube, about 8 cents for an hour of video. The voice tutor. And the accuracy loop, which caught 9 of 9 planted errors, built by Aakriti. Abhinav.

### Slide 21 · Cost (30 s)
> Time was our biggest cost: about 150 to 300 hours, roughly 4 to 7 thousand dollars at 25 dollars an hour. AI cost about 14 dollars in total. One 50-page lecture costs under 3 dollars to explain and check, about 5 with narration, and the university would pay.

### Slide 22 · Met and unmet (30 s)
> Here's where we stand against our requirements. Accuracy is met at 93 percent and coverage at 98 percent; the few misses are mostly diagrams. "Nothing wrong or missing" is partly met: we're not at 100 percent, so SAS review stays in the loop. Braille, voice and other inputs are partly met: braille wasn't tested on a device, the voice hasn't been evaluated with users, and papers and YouTube are only in a prototype.

### Slide 23 · Limitations and lessons (35 s)
> Our limits: we haven't tested with a large group of blind students, it's a tool to help SAS, not the whole solution, and maths braille is UEB, not Nemeth. What we'd do differently: recruit users in week one, log hours daily, use fixed sprints, set the test set first, and integrate early. Abhinav.


## Aakriti · 180 s, 5 slides

### Slide 8 · Stakeholders (25 s)
> SAS staff are our main user, because they adopt it. Blind and low vision students are the reason it exists. The university would pay, since it already has to provide accessible material. Instructors supply the slides and should have no extra work.

### Slide 9 · Who uses it (30 s)
> Three users, three paths. SAS staff upload a lecture, see only the slides flagged for a person, approve them, and send the student a link or a braille file. The student opens it with their own screen reader, listens to the narration, or reads the braille on a Monarch. A parent or helper can open the same link.

### Slide 10 · Requirements and scope (30 s)
> Our requirements are short on purpose: full coverage and accuracy. Every fact on the page must be said, and every fact must be right. Then braille, a calm tutor voice, and lecture PDFs, papers and YouTube. Every requirement has a test. We left out books, exams and whiteboards on purpose. Khemraj.

### Slide 19 · Results (40 s)
> We test on 100 questions with known answers, and a separate step answers them using only Lectern's explanation. We report accuracy and coverage separately. v3 kept accuracy steady and raised coverage, and the final version reached 98 percent coverage and 93 percent accuracy. Printed text improved a lot: the table-of-contents slide went from 4 of 13 facts to all of them. Diagrams didn't improve, and that's our weak spot.

### Slide 20 · Team test (55 s)
> And our team test on the same 100 cases, measured separately: 98 percent coverage, 93 percent accuracy, 95 percent on maths explanations and 90 percent on images, still the lowest. We also planted errors on 15 pages: the checker found all 15 wrong values and fixed 14. Last, we sent a review document and examples to four people in the SAS department, and two replied that it is very interesting and useful, and we meet in January, when they will connect us with CNIB to work on it together. Khemraj.

## If asked (not read aloud)

**System design:** Here's the final system. A lecture is split into chapters. Then two things run at the same time: MinerU reads everything printed, with its position, and Gemini explains each visual. We merge them by position into one ordered list per page, each item with an id. A checker then lists every fact on the page, finds the item that covers it, and fixes wrong items by id. Narration and braille are made from that same checked list. MinerU runs on our GPU server and handles five documents at once.

**Accuracy rules:** Four rules keep it accurate. Printed text is copied, never rewritten. Every sentence Lectern adds is labelled "Enhanced by Lectern", so the student knows what we added. The checker works by item id. And if two checks disagree, a person decides; on this mosquito page they disagreed on four or five photos, so it went to SAS. Braille is made by liblouis, not AI.

**Results slide: how we tested and narration:** We test on 100 questions with known answers, and a separate step answers them using only Lectern's explanation. We report accuracy and coverage separately. v3 kept accuracy steady and raised coverage, and the final version reached 98 percent coverage and 93 percent accuracy. Printed text improved a lot: the table-of-contents slide went from 4 of 13 facts to all of them. Diagrams didn't improve, and that's our weak spot.

**Team test:** And our team test on the same 100 cases, measured separately: 98 percent coverage, 93 percent accuracy, 95 percent on maths explanations and 90 percent on images, still the lowest. We also planted errors on 15 pages: the checker found all 15 wrong values and fixed 14. Last, we sent a review document and examples to four people in the SAS department, and two replied that it is very interesting and useful, and we meet in January, when they will connect us with CNIB to work on it together. Khemraj.

**What we met and didn't:** Thank you. We're happy to take questions.
