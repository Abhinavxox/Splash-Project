# Defense stress test

Hard questions about our problem, the answer, the evidence (numbers refer to `research/evidence-register.md`), and how strong it is.
Strong = we can defend it now. Partial = backed elsewhere, not yet at UWindsor. Weak = we must fix or scope down before the defense.

## A. Is it a real problem?

**1. Screen readers already read PDFs. What problem?**
They read text. They do not read untagged files, pictures, scanned pages or formulas. Our scan: 12 of 27 files untagged, 376 of 1852 pages mostly picture, 3 percent of figures described, 0 formulas described (#1). Scholarly PDF studies found the same at scale (#28, ~20,000 PDFs; #29, 11,397 PDFs).
Strength: strong for files. Partial for "students are harmed", see 4.

**2. Blind people don't care what a diagram looks like.**
It is not about looks, it is about information that is assessed: a graph's trend, a tree's structure, labelled parts. APH and teaching guides tell profs "don't use images, use words" because the content is lost (#6). DIAGRAM Center has existed since 2010 to describe STEM images for blind readers (#51).
Strength: partial. Ask SAS Tuesday what blind students get for diagram exam questions.

**3. Maybe blind students are simply excused from visual content.**
Then they learn less than classmates for the same degree. AODA s.15 requires course resources in an accessible format, not exemption (#16).
Strength: partial. Confirm locally with SAS.

**4. Show me a student who was actually harmed.**
LA Tech student could not get course materials for nearly a month and dropped the class (#42). Two blind WVU grad students sued because readings could not be read by screen readers (#37, #39). Oregon State paid $475k after a blind student's claim (#38).
Strength: strong that harm exists. Weak at UWindsor: no local student yet.

**5. Those are lawsuits in the US. Is it true in Canada?**
NEADS surveyed Canadian post-secondary students with print disabilities on access to materials (#26) and Canadian service providers (#36). AODA applies in Ontario (#16, #17).
Strength: partial. Read the NEADS numbers before citing them.

**6. How many blind students are at UWindsor? Is it worth it?**
We don't know yet. Ask SAS for a rough count. Canada: 27 percent of people 15+ have a disability (#21), Ontario universities accommodated thousands of students (#27, old data). Law makes it required regardless of size (#16, #18).
Strength: weak locally. Do not invent a number.

**7. SAS already handles it. Why you?**
That is our null hypothesis H11. Elsewhere conversion takes 2 to 10 business days (#7 Stanford 2 days for slides, #8 McGraw Hill 2 to 10, #9 Maryland 10, #10 UFV 5). Universities hire full-time staff to convert files (#14, #15). 77 percent of Canadian offices produce alternate format in house (#36).
Strength: partial. Tuesday meeting with SAS decides this. If SAS is fast and students are satisfied, we say H11 held.

**8. The professor makes the same material for everyone. Isn't that fair?**
Same file is not same access. Sighted students use it on day one. Blind students get the text but not the visuals, and wait for a converted copy (#1, #7 to #10).
Strength: strong as an argument. Partial locally.

**9. Your scan used other universities' CS courses. Biased.**
Yes. 27 files, 7 CS courses, not random, and we did not judge alt text quality (scan README limits). Fix: run the same scan on 3 to 5 UWindsor course PDFs before the defense.
Strength: weak until we scan local files. Highest priority fix.

**10. Your sources are blind people who succeeded, or people who complain. Biased.**
Yes, survivorship bias (scientists) and complaint bias (forums, lawsuits). That is why we also use measurements (#1, #28, #29) and institution policies (#7 to #10), which do not depend on who complains.
Strength: strong, if we say the bias out loud.

## B. Do existing tools already solve it?

**11. Adobe Acrobat auto-tags PDFs.**
It builds structure but cannot write meaningful descriptions, and multi-page tables still need hand fixing (#45, #46). Checkers cannot verify reading order or alt text accuracy, a person must (#60).
Strength: strong.

**12. AI can describe images now.**
It describes a picture generally, can misread numbers, labels and math, and a blind student cannot check if it is right. We have no source yet measuring AI accuracy on lecture diagrams.
Strength: weak. Find one study or test a few ourselves before claiming.

**13. Mathpix and MathCAT handle math.**
MathCAT reads math only if it is already coded as MathML (#56). Mathpix converts but exports big tables as images (#50) and needs someone to run it (#49).
Strength: strong.

**14. Bookshare has 1.3 million books.**
Textbooks, not this professor's slides from this week (#53). APH won't braille books older than 5 years (#52).
Strength: strong.

**15. If nobody built it, maybe it is not needed.**
Many pieces exist (#45 to #60) and universities still pay staff to convert by hand (#14, #15) and get sued (#37 to #44). The gap is the step from an ordinary lecture file to an accessible one without a person.
Strength: strong.

## C. Scope and method

**16. Who exactly are you helping?**
Blind and low vision post-secondary students using screen readers or braille displays, reading lecture slides and PDFs. Not teachers, not SAS.

**17. What exactly will you not do?**
Not videos, not live lectures, not textbooks from publishers, not every disability. Only course PDFs and slides, and within them the content screen readers lose.

**18. Why do you need a solution at all? Maybe training professors is enough.**
Possible, and we will say it. Guides already tell profs what to do (#6) and files are still inaccessible (#1, #28). Training alone has not closed the gap. Decision depends on what SAS says.

**19. How will you know your solution worked?**
Blind or low vision users complete a task on a real lecture file (find a value in a graph, read an equation) without help, compared with the original file. Measured, not opinion.

**20. What did your team actually decide, and who did what?**
Point to Notion Decisions and the daily log. Each claim has an owner and a source.

## Weak spots to fix before the defense
1. Scan 3 to 5 UWindsor course PDFs with `research/pdf-scan/` (question 9).
2. SAS meeting Tue Nov 24: turnaround time, manual steps, what blind students get for diagram questions, rough number of students (questions 2, 3, 6, 7).
3. At least one UWindsor student voice through David or the study page (question 4).
4. One source on AI image description accuracy, or drop that claim (question 12).
5. Read the NEADS student numbers before citing them (question 5).
