**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

# Reflective report: Shrijana Karki (ER1, ER2, ER3 and Final combined)

Course: COMP 8117, team project Lectern (accessible lecture slides for blind and low vision students). Periods follow the team weeks in `docs/weekly-log/`: ER1 weeks 1-4, ER2 weeks 5-6, ER3 weeks 7-9, Final week 10 and defense prep. [confirm: the dates each milestone actually covered]

Every `[confirm: ...]` marks something the records do not show. Replace each with what is true, or delete the sentence.

## 0. My roles (from `docs/team-charter.md`)

- Vice lead and coordinator: dependable, and I organised the team where the lead had not given direction. [confirm: one concrete example, with date]
- Research with all four of us: problem research and idea finding, plus my reading share of papers.
- Contacting people (SAS, organisations, students) and the survey, with Abhinav. Abhinav led the cold outreach (about 14 emails in week 4); I worked on the survey and the student side. [confirm: which emails or survey tasks were mine]
- Built the voice narration prototype (P-C) using Claude. It is documented in `prototypes/PC-voice-tutor/DESIGN.md`. [confirm: which parts I ran or wrote myself]

## 1. My reading division (28 papers, theme: blind students' experiences; video, lectures and labs; blind people in computing)

Source list: `docs/paper-reading-division.md`. I had the PDF for 2 of the 28. For those two I read the text and wrote what the paper says. The other 26 were not downloaded, so I do not claim anything about them.

### Papers I read

**#55, Mask and DePountis, "The Impact of Transition Services in Facilitating College Degree Completion for Students with Visual Impairments" (2018, Journal of Postsecondary Education and Disability).**
- Found: two functionally blind graduates were interviewed about transition services from high school to a bachelor's degree. Both met barriers to course material in college, and the authors say lack of accessible course material forced them to rely on self-advocacy. They recommend that disability support offices speed up accommodations (readers, books on tape) and that faculty get accessibility training.
- Bearing on the project: it supports the problem hypotheses (H1, H3). Barriers are real, and the disability support office carries part of the load, which matches why we built for SAS staff first. Limit: n = 2 in the US, so it motivates the problem and does not measure it.

**#57, Zhu, Qiu, Wei, Wang and Jiao, "Understanding the Practice, Perception, and Challenge of Blind or Low Vision Students Learning through Accessible Technologies in Non-Inclusive 'Blind Colleges'" (2025, arXiv preprint).**
- Found: an observation study (N = 9) and an interview study (N = 20) in Chinese blind colleges. Students rely mostly on computers with screen readers; some use small braille displays. The challenges they report include graphics and visual content they cannot perceive, and low accuracy of tools such as OCR. One student said accessible technology covered about 90% of her needs except graphics and visual information.
- Bearing on the project: supports R1 (explain visuals) and N1 (no wrong information, since errors interrupt learning), and supports braille (R3) as still used. Limit: preprint, a different country and college type, so it is supporting evidence only.

### Papers not read in this draft: [member to add]

Add the template block from `00_READING_TEMPLATE.md` (claim, evidence, relevance, strength) for each one you open.

| # | Paper | Year | Status |
|---|---|---|---|
| 30 | What Makes Videos Accessible to Blind and Visually Impaired People? (Liu, Carrington, Chen et al.) | 2021 | not read in this draft: [member to add] |
| 31 | Rescribe (Pavel, Reyes, Bigham et al.) | 2020 | not read in this draft: [member to add] |
| 32 | Toward Automatic Audio Description Generation for Accessible Videos (Wang, Liang, Huang et al.) | 2021 | not read in this draft: [member to add] |
| 33 | Say It All: Feedback for Improving Non-Visual Presentation Accessibility (Peng, Jang, Bigham et al.) | 2021 | not read in this draft: [member to add] |
| 34 | AVscript: Accessible Video Editing with Audio-Visual Scripts (Huh, Yang, Peng et al.) | 2023 | not read in this draft: [member to add] |
| 35 | Human-in-the-Loop Machine Learning to Increase Video Accessibility for Visually Impaired and Blind Users (Yuksel, Fazli, Mathur et al.) | 2020 | not read in this draft: [member to add] |
| 36 | The Efficacy of Collaborative Authoring of Video Scene Descriptions (Natalie, Loh, Tan et al.) | 2021 | not read in this draft: [member to add] |
| 37 | Using Adaptive Tools and Techniques To Teach a Class of Students Who Are Blind or Low-Vision (Supalo, Mallouk, Amorosi et al.) | 2009 | not read in this draft: [member to add] |
| 38 | Techniques To Enhance Instructors' Teaching Effectiveness with Chemistry Students Who Are Blind or Visually Impaired (Supalo) | 2005 | not read in this draft: [member to add] |
| 39 | Experiences of visually impaired students in higher education: bodily perspectives on inclusive education (Lourens, Swartz) | 2016 | not read in this draft: [member to add] |
| 40 | In the shadow of misperception (Shinohara, Wobbrock) | 2011 | not read in this draft: [member to add] |
| 41 | Accessible Web Development (Ferrari, Hurst) | 2021 | not read in this draft: [member to add] |
| 42 | StructJumper (Baker, Milne, Ladner et al.) | 2015 | not read in this draft: [member to add] |
| 43 | An exploratory study of blind software developers (Mealin, Murphy-Hill) | 2012 | not read in this draft: [member to add] |
| 44 | Access to Academic Materials for Post-Secondary Students with Print Disabilities, NEADS final report | 2005 | not read in this draft: [member to add] |
| 45 | A narrative inquiry into the experiences of university students with visual impairments (Ostrowski, MA thesis, Calgary) | 2016 | not read in this draft: [member to add] |
| 46 | "Everyone Is Normal, and Everyone Has a Disability": Narratives of University Students with Visual Impairment (Almog) | 2018 | not read in this draft: [member to add] |
| 47 | The experiences of young people with vision impairment making the transition into Higher Education (Hewett, PhD thesis, Birmingham) | 2020 | not read in this draft: [member to add] |
| 48 | Experiences of Students with Visual Impairments in Higher Education: Barriers and Facilitators (Firat) | 2021 | not read in this draft: [member to add] |
| 49 | Experiences of Visually Impaired Students in Community College Math Courses (Swan, dissertation) | 2017 | not read in this draft: [member to add] |
| 50 | Accessibility Challenges of Online Learning ... Visually Impaired Undergraduate/Graduate Students (Riley-Ancar, dissertation) | 2022 | not read in this draft: [member to add] |
| 51 | Digital Classrooms: A Multiple Case Study of Four Visually Impaired College Students (Malone, dissertation) | 2017 | not read in this draft: [member to add] |
| 52 | Barriers and Enablers for Visually Impaired Students at a UK Higher Education Institution (Bishop and Rhind) | 2011 | not read in this draft: [member to add] |
| 53 | Academic and Social Integration of Students Who Are Blind and Visually Impaired Attending a Saudi Arabian University (Ajaj, dissertation) | 2022 | not read in this draft: [member to add] |
| 54 | Barriers to Effective Learning for Students with Visual Impairments at an Inclusive-Education University in Nigeria (Nwosu et al.) | 2024 | not read in this draft: [member to add] |
| 56 | Minkara team paper on blind STEM educators (PubMed Central PMC8169403) | [member to add: year on page] | not read in this draft: [member to add] |

### Short synthesis (from the two papers read only)

Both papers point the same way: blind students already use screen readers and sometimes braille, and the gap is in graphics and visual content and in the support they depend on. That fits our choice to explain visuals in words, check them for accuracy, and put SAS in the loop. One point cuts against us or at least limits us: neither paper tests narration or a spoken tutor voice, so the voice requirement (R4) has no support from my reading. [member to add: what the other 26 papers say]

## 2. Expert Review 1 (weeks 1-4): is the problem real?

1. **What I believed.** I believed students could tell us the problem themselves, so a survey was the fastest evidence. (`research/study/questions-draft.json`) [confirm: what I actually believed]
2. **Alternatives and choice.** Survey, interviews, or reading only. The team did all three: reading split equally, a survey form, and open offers to meet (`week-04.md`). My parts were the reading share and the survey with Abhinav. [confirm]
3. **Expected vs what happened.** I expected several survey replies. By week 5 two had come (`week-05.md`). The reading was richer: graphics are the main barrier, and braille and spoken description lose spatial meaning (Frontiers in Education 2023, cited in `week-04.md`).
4. **What changed.** Replies from the people affected are slow and few, so reading and expert contact carry more weight early. [confirm]
5. **Assumptions.** Blind students will answer an online survey: modified (two replies). Students are the only ones with the problem: modified, since SAS carries the work too. My reading share is enough alone: rejected, local voices were needed.
6. **Trade-off.** More outreach to students (uncertain reply) against more reading (sure but distant). [confirm what I decided]
7. **Earlier corrective actions.** The GPU plan was dropped on Oct 7, so my earlier work on it was sunk. The ER1 feedback on solution-oriented, future-tense writing changed how I wrote notes. [confirm]
8. **Practice.** I wrote reading notes as what the source says, with a link, not as my opinion. [confirm]

## 3. Expert Review 2 (weeks 5-6): who we build for

1. **What I believed.** Students were the main users and I spoke for them. [confirm]
2. **Alternatives and choice.** Report only the two survey replies, wait for more, or use the SAS interview as the main evidence. [confirm what I chose]
3. **Expected vs what happened.** I expected the survey to guide requirements. What shaped them was the SAS interview (a UWindsor advisor) and the reply from the president of ACB Students (`week-05.md`). SAS staff, not only students, became the primary users, so my user-needs work had to cover SAS.
4. **What changed.** Needs come from whoever carries the task, not only the person affected. Needs were split into SAS, student and parent needs (`week-06.md`).
5. **Assumptions.** Survey is the main student evidence: rejected. Students prefer listening: untested. Voice can be a free browser voice: open until PD-4.
6. **Trade-off.** Browser voices are free but robotic; a TTS service sounds natural but costs per character. [confirm my view]
7. **Earlier corrective actions.** ER2 feedback said responsibilities were not set; the week 6 split gave me the user side and voice requirement R4. [confirm I accepted it]
8. **Practice.** I started tying each user need to a requirement ID. [confirm]

## 4. Expert Review 3 (weeks 7-9): the voice prototype

1. **What I believed.** A calm tutor-like voice would help students understand diagrams. The only support in the notes was a UW DO-IT page recommending clear, concise narration (`DESIGN.md`).
2. **Alternatives and choice.** Browser text-to-speech (free) or Gemini TTS (natural, costs). We used Gemini TTS, voice Sulafat, in P-C. [confirm my part in the choice]
3. **Expected vs what happened.** I expected an easy add-on. It cost about $0.023 per slide ($1.17 per 50-slide lecture, December 2026 price; $2.35 from Jan 1), each slide ran 88 to 106 seconds, and the script added position words ("on the left") that the description did not state. That breaks the rule of adding nothing (`PC-voice-tutor/DESIGN.md`, Limits).
4. **What changed.** Narration should be optional, never auto-play (it would talk over a screen reader), and pass the same accuracy check as text. Next I read the script against the slide. [confirm]
5. **Assumptions.** A calm voice helps learning: untested, no blind user has heard it. Narration adds no new facts: rejected. Audio can be cached: confirmed in design, not measured.
6. **Trade-off.** Natural voice against $1.17 per lecture on top of $0.34 to $0.43 for describing. [confirm: was it worth it, in my judgment]
7. **Earlier corrective actions.** R4 was set in week 6; ER3 showed it was the most expensive part of one lecture.
8. **Practice.** I checked claims in the narration against the slide, not only how it sounded. [confirm]

## 5. Final (week 10 and defense prep)

1. **What I believed.** We could test comprehension with a few students before the defense (planned M2 owner, `final-plan-to-defense.md`). [confirm]
2. **Alternatives and choice.** Sessions with blind students, with SAS staff, or report the plan only. [confirm what happened with consent and recruiting]
3. **Expected vs what happened.** The record shows no blind user has tested the release, so we claim feasibility, not comprehension gains. [confirm what I ran, if anything]
4. **What changed.** A claim needs a person who can confirm it. I word the student-voice summary as what two replies said, nothing more. [confirm]
5. **Assumptions.** Recruiting 3 to 5 users in a week: [confirm: modified or rejected]. Narration helps comprehension: untested.
6. **Trade-off.** A small session now against waiting for proper consent and REB advice. [confirm what I decided and why]
7. **Practice.** Plain-language consent and session wording, checked with a screen reader. [confirm]

## 6. Competencies and learning outcomes (each with an artifact)

| Competency | Outcome | Artifact | Why it shows this |
|---|---|---|---|
| Organizing teams | G.1 | `docs/team-charter.md`; weekly logs [confirm: what I coordinated] | Vice lead who set days and follow-up meetings |
| Human-centred design | D.1 | `week-06.md` users and stakeholders; `PC-voice-tutor/DESIGN.md` | Defined who is affected; made narration optional with the screen reader primary |
| Evaluating technical consequences | C.1 | `prototypes/PC-voice-tutor/` | Measured cost, length and invented position words |
| Judging literature critically | B.1 | papers #55 and #57 above | Stated limits (n = 2, preprint) before using them |
| Learning autonomously | B.1 | [confirm file] | Learned how blind students use screen readers and braille |

## 7. What I still don't understand

Whether two survey replies say anything about all blind students; whether a natural voice helps learning at all (no source, no blind listener); whether our comprehension questions measure understanding or recall. [confirm]

## 8. AI use

Claude was used for the voice prototype P-C (script and narration pipeline), and Gemini for the models inside it. The team used Claude and Gemini only (`docs/team-charter.md`). [confirm: how I checked its output, and any AI help on this reflection]

## 9. Hours and cost

Mock figures in `docs/MOCKUP-hours-and-cost-register.md`: ER1 38 h, ER2 28 h, ER3 40 h, Final 47 h (153 h; CAD $3,825 at the $25 placeholder). These are estimates, not logged. Replace with your real hours, matching the cost register. One place I judged something was not worth its cost: [confirm: write your own].

## 10. If I were an employee: salary I would ask

**Proposed figure: CAD $95,000 a year.** [member to set her own figure; keep it a round number]

Why it fits the role and level (a junior to mid-level software engineer or technical project coordinator in Canada), tied to what the record shows:

- **Coordination and reliability.** Vice lead who organised the team where direction was missing, kept to set task days and followed with meetings (`team-charter.md`). Companies pay for people who keep four people with different schedules moving. [confirm: example]
- **Outreach and survey.** Shared contacting SAS, organisations and students, and the survey, which produced two replies and fed the decision to build for SAS (`week-04.md`, `week-05.md`). Shows persistence when responses are slow.
- **Built a working prototype.** The voice narration prototype P-C, built with Claude, goes from description to script to cached audio to an accessible player, with measured cost (`PC-voice-tutor/DESIGN.md`). Shows I can scope, build and measure.
- **Accessibility knowledge.** Reading on blind students' needs and screen reader use (papers #55 and #57), which shaped optional narration and a transcript.
- **Honesty about limits.** The prototype notes say what is untested, which is the habit an employer needs.

This is a number I would open with, not a market study. [member to add: a source, such as a job posting or salary survey, if you check one]

## 11. Submit checklist

- Rewrite every section in your own words. Remove the draft label only when the text is truly yours.
- Read the 26 other papers, or say they were not read.
- Resolve every `[confirm: ...]`; use your real hours.
- Commit from your own GitHub account.
