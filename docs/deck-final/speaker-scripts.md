# Lectern final defense: speaker scripts

One section per person. Each slide has **what to say** (read it or put it in your own words) and **if asked** (short answers for Q&A). Say numbers exactly as written: every number here has a file behind it.

Order: Abhinav (1–2) → Shrijana (3–9) → Aakriti (10) → Khemraj (11) → Abhinav (12) → Shrijana (13) → Abhinav (14–18) → Aakriti (19–22) → Khemraj (23–25) → Aakriti (26) → Shrijana (27) → Khemraj, then Abhinav (28).

---

## Abhinav Pandey (lead)

### Slide 1 · Cover
> Good morning. We are Lectern: Abhinav, Shrijana, Aakriti and Khemraj. Our project is about accessibility of learning materials: the diagrams, charts and formulas in lectures, explained for blind and low vision students, and explained accurately. Today we'll show how we found the problem, how we engineered the solution, what evidence we have, and what we learned.

### Slide 2 · The problem
> Here is the whole project in three sentences. *(Read the statement on the slide slowly.)*
> Four things make this hard. First, a screen reader reads text only: a diagram with no description is skipped or read as "image". Second, in technical courses the key information, the values, steps and formulas, is often only in the visual. Third, today support staff write those descriptions by hand. Fourth, AI can describe images, but it can get details wrong, and a blind student can't see the slide to catch it. That last point is why Lectern is accuracy first.
> Shrijana will now tell you how we found this problem.

**If asked "the visuals are no use to someone who has never seen them":** Lectern doesn't describe what it looks like; it gives the information the visual carries: the values, relationships and steps. The exam still tests what that diagram taught.
**If asked "AI can already describe images":** Yes, and Lectern uses AI. But a blind student can't tell when it's wrong. We built the part that checks it, and we measured it.

### Slide 12 · Engineering process
> We worked iteratively, not as one big build, because accuracy was the unknown: we couldn't know if it worked until we measured it. So every loop ended with evidence and a decision. Weeks 3 to 5 we discovered the problem. Week 6 we set requirements with the SAS advisor. Week 7 design. Weeks 8 and 9, four prototypes. Week 10 the full app and our test bed. Week 11 we fixed the root causes the test bed showed us. The expert reviews were our gates between phases.

**If asked about the weekly log:** It was reconstructed in the last week from git history, emails and review feedback. We say that openly.

### Slide 14 · Design decisions
> Every design choice has a reason and a rejected alternative. A web app, because a link works on any device with the student's own screen reader; we rejected an installed app. AI writes and SAS checks, because that removes the manual step but keeps a person to catch errors; we rejected both fully manual and fully automatic. A separate checker, because blind users can't see a wrong description. Braille as BRF, because embossers and the Monarch read it directly. And for video, frames plus captions, about four times cheaper than sending the whole video.

### Slide 15 · System design
> This is how Lectern works, left to right. A lecture comes in as a PDF, a paper or a YouTube link. We split it into pages. Gemini describes each visual as structured text. Then the important step: every claim is checked against the slide, fixed and rechecked, and anything still unsure is flagged. SAS staff only review the flagged slides. The student gets three things: Explain, Listen and Braille.

### Slide 16 · Prototypes
> In weeks 8 and 9 we built one prototype per risk, and measured each one. P-A turns a PDF into all outputs: every number survived the braille round trip. P-B handles papers, YouTube and math. P-C is the calm voice. P-D is the accuracy loop: it caught 9 of 9 errors we planted on purpose, with no false alarms. The prototypes also showed problems, for example the narration added positions that weren't in the description, and we fixed that.

### Slide 17 · The core algorithm
> This is the core algorithm. One: split the description into single claims: numbers, labels, relations, math. Two: a separate call looks at the slide image and judges each claim: supported, wrong, or can't tell. Three: rewrite only the wrong claims and check again, at most two rounds. Four: anything still unsure goes to SAS before a student sees it. In week 11 we made the checker stricter and cheaper: it caught 25 of 27 planted errors, with no false alarms, at half the cost.

### Slide 18 · Demo
> Let me show it live on the example lecture. *(Open the live site.)*
> 1. **Explain:** slide 23. First the check badge, "27 claims, all supported". Then the overview, and the parts by heading.
> 2. **Listen:** press play. It never starts by itself. Change the speed.
> 3. **Braille:** download the BRF file.
> 4. **Review:** this is the SAS view. Check a slide and approve it.
> That's the student's side and the support staff's side. Aakriti will now show how we tested whether it's right.

**If the network fails:** play the backup video.
**If asked about uploads:** Uploading a new lecture works on our laptop server, not the live site, because it needs braille and PDF tools that Vercel can't run.

### Slide 28 · Close (after Khemraj)
> Our takeaway: we did good for the community under pressure, with limited time and resources. A blind student shouldn't have to wait for someone else to tell them what the lecture shows. Thank you. We're happy to take questions.

---

## Shrijana Karki

### Slide 3 · How we found the problem
> We started from people, not from a product. In week 3, Abhinav asked: what problems do blind students face in their courses? We spent a week researching, and the team chose it. In week 4 we worked two ways at once: we split the research four ways, and we contacted the people involved. In week 5 we had our expert review, the SAS advisor interview, a reply from the ACB Students president, and our survey responses.

### Slide 4 · What our reading showed
> We read 116 papers, about 29 each. Four things stood out. Course visuals are often not made accessible, in several countries. Students rely on screen readers, braille displays and the support office. AI helps, but people trust it too much, it makes things up, and math is its weakest area. And one finding is against us: no paper has tested braille, narration or lecture slides with blind students. So nobody has proven this works yet, including us.

**If asked about a number:** Each finding has a paper number; the notes are in docs/research/reading-notes/.

### Slide 5 · What we heard
> We heard the same thing from three sources. The SAS advisor told us visuals are described by hand, one request at a time, and that math, science and formulas are the hardest part. The ACB Students president told us graphs and spatial math are hard. And a blind student told us that usually SAS gives the description, and if there's a description field under the image, the screen reader reads that. The pattern: the barrier is the picture, and students rely on support staff to get past it. That's why SAS became our first user.

### Slide 6 · The SAS advisor interview
> The advisor's points shaped our design. He said math is the hard part, so our math is spoken properly and tested on 20 equations. He said every student is different, so Lectern works with the student's own screen reader or braille; nothing new to learn. He warned us: don't build without the people who will use it, and don't rebuild what already exists. We took both seriously: we reviewed existing tools first, and we tested with a blind student.

### Slide 7 · Our survey
> Our survey page was built to work with screen readers, and answers went to a Google Sheet, with consent for using and quoting answers. We got few responses, and that is itself a finding: reaching blind users and support staff was our hardest constraint.

### Slide 8 · Stakeholders
> SAS staff are our primary user: they adopt it. Blind and low vision students are the reason it exists. Parents and helpers can use it at home. Instructors supply the material, and we deliberately don't ask them to change anything. The university would pay. We also count ourselves as stakeholders, because our time and budget shaped the scope.

### Slide 9 · Who uses it, and how
> SAS staff upload a lecture, see only the slides flagged "needs a person", correct and approve them, and send the student the link or the braille file. The student opens the link with their own screen reader, reads the explanation, listens, or reads the braille on the Monarch. A parent or helper can open the same link and go through it together.

### Slide 13 · Managing people, time and money
> Roles: Abhinav led the idea and decisions and built the main prototype. I kept the team moving, ran outreach and the survey, and built the voice prototype. Aakriti reviewed existing tools and owned the test numbers. Khemraj reviewed existing tools and built the YouTube and other-inputs prototype. We decided direction together, and the lead decided who did what and when. We used soft deadlines with a meeting right after, and if someone was late, we covered for each other.

### Slide 27 · What changed in our thinking
> Four assumptions changed. We thought this was about saving instructors' time; it's about student access. We thought students were the main user; it's SAS first. We thought an AI checker would fix accuracy; it barely did, so we fixed the cause instead. And we thought blind users would be easy to reach; that was the hardest part. Next time: pick a problem whose users we can reach, log decisions every week from day one, and test with real users earlier.

---

## Aakriti Mainali

### Slide 10 · Requirements and scope
> Our requirements are short on purpose: accuracy first. R1, explain visuals accurately. R2, braille for embossers and the Monarch. R3, a calm voice that explains like a tutor. R4, lecture PDFs, papers and YouTube. And N1: no wrong information. Look at the Test column: every requirement has a way to prove it. We left out books, exams and whiteboards on purpose. And we changed our goal from saving instructors' time to student access.

### Slide 19 · How we tested accuracy
> We never grade Lectern by eye. We used 100 questions with known answers: 30 science diagrams, 30 charts, 20 equations and 20 real lecture slides. Lectern explains each visual, and a separate step answers the question using only Lectern's explanation. So if the explanation is wrong or missing something, the answer is wrong.
> Grading has two steps: exact rules first, then a strict critic, a different AI model that sees only the question, the key and the answer. Its rules are on the slide: anything missing is wrong, one wrong detail is wrong, hedging is wrong, and if in doubt, it's wrong.

**If asked whether the rules were changed after seeing results:** Yes, once, and we say so. The first strict run failed formulas for a missing comma at the end, which our rule already called formatting. We made that explicit and re-ran all 100. Both runs are in the repo.

### Slide 20 · Results
> Under strict grading, Lectern was right 93 times out of 100. Most misses were on charts. Accuracy is whether what it says is right. Coverage is whether it says everything. On 20 real lecture slides, one model listed the facts on each slide from the image alone, and a second checked each one against Lectern's explanation: 165 of 183 facts were covered, and 14 slides were fully covered. The misses were on dense slides like a table of contents.

**If asked who judged coverage:** A model, not a person, in one run. That's a limit, and we say it.

### Slide 21 · How we tested the narration
> The narration explains the data, not the picture. On slide 23 it says each cell is subtracted from the matching cell, and all 16 values add up to 456. That's what the numbers mean, not where things sit on the slide. To keep it honest, the script is written only from the checked explanation, every line is checked again, and any line that can't be confirmed is dropped. All 25 lines on the example slides were confirmed.

### Slide 22 · Validation
> We tested with one blind student, P1, using VoiceOver. With Lectern, P1 answered the image question correctly. With the PDF alone, P1 couldn't get the pictures and guessed. P1 rated understanding 4 out of 5 with Lectern, and 1 out of 5 with the PDF. P1 also taught us that the check badge isn't understood, and that they'd rather get it from SAS after it's checked.
> We also ran an AI reviewer that compared the explanations with the slides. It found no wrong statements, but it missed what P1 noticed: slide 23 didn't say which pixels. That's why an AI check isn't enough on its own, and a person still reviews before release.

**If asked "is one student enough?":** No. It's one session, so we report what happened, not percentages.

### Slide 26 · Course concepts
> Each course concept has an artifact. Problem and stakeholder analysis: the interview and reading notes. Requirements: R1 to R4, traced to tests. Iterative prototyping: four prototypes. Design: the decisions table. Verification and validation: the test bed and 97 automated tests. Cost estimation: cost per lecture. *(If time: explain the test bed in more depth.)*

---

## Khemraj Adhikari

### Slide 11 · Constraints
> These are the constraints we worked under. About nine weeks after we changed our idea, so we used short loops. Four students with other courses, so soft deadlines and covering for each other. No budget, so free hosting and capped AI spend: about $14.40 in total. No Monarch or embosser, so we check braille by translating it back to print. And privacy: a real deployment needs a paid key, and we store no student identity. The biggest constraint was reaching blind users, and that's the one we'd change if we started again.

### Slide 23 · Cost
> A 50-page lecture costs about 34 to 43 cents to describe. With the accuracy check, about $2.80, and with narration about $4.90. A one-hour YouTube lecture is about 8 cents. The check is the biggest cost: that is the price of accuracy first. The university would pay, because it already has to provide accessible material.

### Slide 24 · Deployment
> Today the live site runs on Vercel, with the example lecture bundled, including its checks, narration and braille. It redeploys on every push. Uploads run on our laptop, because they need PDF and braille tools Vercel can't run. To scale, we designed an AWS setup: storage, a queue and workers. For 500 lectures a month that's about $4 of AWS compute: the AI model is over 99% of the cost.

### Slide 25 · Trade-offs and challenges
> These are real challenges, and we kept them in. Reaching blind people: hardest part, only partly solved. Braille was dropping backslashes in formulas; our round-trip check found it and now 136 of 136 numbers survive. The accuracy loop barely helped, so we fixed the root cause instead of patching it. The narration added positions; now it narrates only from the checked text. And Vercel can't run braille tools, so uploads stay on the laptop for now.

### Slide 28 · Met and unmet
> What we met: all four requirements built, accuracy measured on 100 items, braille checked by round trip, cost measured per lecture, and a blind student understood a slide with Lectern that the PDF alone didn't give.
> What we didn't: only one blind student has tested it, it hasn't been tried on a real Monarch, math braille isn't proper math braille code yet, and uploads run on our laptop only.
> *(Hand to Abhinav.)*
