**DRAFT SCAFFOLD: the member must rewrite this in their own words before submitting. Reflection is individual and graded; submitting this as written is not acceptable.**

# Reflective report: Shrijana Karki (ER1, ER2, ER3 and Final combined)

Course: COMP 8117, team project Lectern (accessible lecture slides for blind and low vision students). Periods follow the team weeks in `docs/weekly-log/`: ER1 weeks 1-4, ER2 weeks 5-6, ER3 weeks 7-9, Final week 10 and defense prep. [confirm: the dates each milestone actually covered]

Every `[confirm: ...]` marks something the records do not show. Replace each with what is true, or delete the sentence.

## 0. My roles (from `docs/team-charter.md`)

- Vice lead and coordinator: dependable, and I organised the team where the lead had not given direction. [confirm: one concrete example, with date]
- Research with all four of us: problem research and idea finding, plus my reading share of papers.
- Contacting people (SAS, organisations, students) and the survey, shared with Abhinav (`docs/team-charter.md`). About 14 emails went out in week 4 (lead's account, Dec 19; outreach log with dates still to be added). [confirm: which contacts and survey tasks were mine]
- Voice narration prototype (P-C): I built it, using Claude (lead's account in `docs/team-charter.md`; design in `prototypes/PC-voice-tutor/DESIGN.md`). [confirm: which parts I wrote myself and how I checked the narration]

## 1. My reading division (28 papers, theme: blind students' experiences; video, lectures and labs; blind people in computing)

Full notes, one block per paper: `docs/research/reading-notes/shrijana.md` (prepared with Claude from abstracts and introductions; I must check each entry against the paper). Source list: `docs/paper-reading-division.md`.

**How much I read.** Of the 28 papers, 2 were read from the PDF (abstract, introduction, methods, discussion): #55 and #57. The other 26 were read at abstract level only (publisher, ERIC or repository abstract), and none were fully read. No paper was left unread.

**What kinds of papers.** 8 peer-reviewed user studies, 9 interview studies, 1 survey report, 2 case studies, 6 theses, 1 position paper, 1 preprint. They cover about 221 blind or low vision participants at most (#57 may overlap between its two groups), mostly in groups of fewer than 20.

**Key findings (paper numbers in brackets).**
- Visuals are left undescribed: 72% of 610 visual elements in 90 presentation videos were insufficiently described (#33); one student said accessible technology met about 90% of her needs except graphics and visual information (#57).
- Inaccessible or late course material recurs in the US, Canada, UK, Saudi Arabia and Nigeria (#45, #48, #50, #53, #54, #55).
- Support offices carry much of the load, which fits our choice to build for SAS first (#44, #53, #55).
- AI drafts reviewed by a person worked better than either alone (#35), and cheap descriptions missed the message (#36), which fits our accuracy checks.

**Against us.** Participants in #57 said braille displays are gradually falling out of use, so my reading gives R3 no support. #40 argues accessibility should be built into mainstream technology, not added as a separate tool. No paper in my set tests follow-up question answering (R2) or spoken narration (R4).

**The two papers I read from the PDF.**
- #55, Mask and DePountis (2018, Journal of Postsecondary Education and Disability): two functionally blind graduates were interviewed about transition services. Both met inaccessible online assignments and printed handouts, which forced self-advocacy with the disability support office; the authors recommend faster readers and books on tape and faculty accessibility training. N = 2 in Texas, so it motivates the problem and does not measure it.
- #57, Zhu, Qiu, Wei, Wang and Jiao (2025, arXiv preprint): an observation study (N = 9) and an interview study (N = 20) in Chinese blind colleges. Students mostly use screen readers on computers and smartphones, plus small braille displays, though participants said braille displays are falling out of use. Graphics and OCR errors were the main challenges. A preprint from another country and college type, so supporting evidence only.

## 2. Expert Review 1 (weeks 1-4): is the problem real?

1. **What I believed.** I believed students could tell us the problem themselves, so a survey was the fastest evidence. (`research/study/questions-draft.json`) [confirm: what I actually believed]
2. **Alternatives and choice.** Survey, interviews, or reading only. The team did all three: reading split equally, a survey form, and open offers to meet (`week-04.md`). My parts were the reading share and the survey with Abhinav. [confirm]
3. **Expected vs what happened.** I expected several survey replies. By week 5 two had come (`week-05.md`). The reading gave more: `week-04.md` records that diagrams and graphics are the main barrier, and that braille and spoken description carry spatial information poorly (Frontiers in Education 2023, cited there).
4. **What changed.** Replies from the people affected are slow and few, so reading and expert contact carry more weight early. [confirm]
5. **Assumptions.** Blind students will answer an online survey: modified (two replies). Students are the only ones with the problem: modified, since SAS carries the work too. My reading share is enough alone: rejected, local voices were needed.
6. **Trade-off.** More outreach to students (uncertain reply) against more reading (sure but distant). [confirm what I decided]
7. **Earlier corrective actions.** The GPU plan was dropped on Oct 7, so my earlier work on it was sunk. The ER1 feedback on solution-oriented, future-tense writing changed how I wrote notes. [confirm]
8. **Practice.** I wrote reading notes as what the source says, with a link, not as my opinion. [confirm]

## 3. Expert Review 2 (weeks 5-6): who we build for

1. **What I believed.** Students were the main users and I spoke for them. [confirm]
2. **Alternatives and choice.** Report only the two survey replies, wait for more, or use the SAS interview as the main evidence. [confirm what I chose]
3. **Expected vs what happened.** I expected the survey to guide requirements. What shaped them was the SAS interview (a UWindsor advisor) and the reply from the president of ACB Students (`week-05.md`). SAS staff, not only students, became the primary users, so my user-needs work had to cover SAS.
4. **What changed.** Needs come from whoever carries the task, not only the person affected. Week 6 listed SAS and support groups as primary users and blind students and parents or family as secondary users (`week-06.md`).
5. **Assumptions.** Survey is the main student evidence: rejected. Students prefer listening: untested. Voice can be a free browser voice: open until PD-4.
6. **Trade-off.** Browser voices are free but robotic; a TTS service sounds natural but costs per character. [confirm my view]
7. **Earlier corrective actions.** ER2 feedback said responsibilities were not set; the week 6 split gave me the user side and voice requirement R4. [confirm I accepted it]
8. **Practice.** I started tying each user need to a requirement ID. [confirm]

## 4. Expert Review 3 (weeks 7-9): the voice prototype

1. **What I believed.** A calm tutor-like voice would help students understand diagrams. `DESIGN.md` found only weak support (a UW DO-IT page asking for clear, concise narration, a diagram-system study, and speech-rate studies read as summaries) and no source that a calm voice helps.
2. **Alternatives and choice.** Browser text-to-speech (free) or Gemini TTS (natural, costs). We used Gemini TTS, voice Sulafat, in P-C. [confirm my part in the choice]
3. **Expected vs what happened.** I expected an easy add-on. It cost about $0.0235 per slide ($1.17 per 50-slide lecture at the December 2026 price; $2.35 from Jan 1), each slide ran 88 to 106 seconds, and the script added position words ("on the left") that the description did not state. That breaks the rule of adding nothing (`PC-voice-tutor/DESIGN.md`, Limits).
4. **What changed.** Narration should be optional, never auto-play (it would talk over a screen reader), and pass the same accuracy check as text. Next I read the script against the slide. [confirm]
5. **Assumptions.** A calm voice helps learning: untested, no blind user has heard it. Narration adds no new facts: rejected. Audio can be cached: confirmed in design, not measured.
6. **Trade-off.** Natural voice against $1.17 per 50-slide lecture on top of $0.34 to $0.43 for describing (the cost register adds an accuracy loop at $2.56 to $8.13, which is larger than the voice). [confirm: was it worth it, in my judgment]
7. **Earlier corrective actions.** R4 was set in week 6 (`week-06.md`); ER3 showed the voice adds $1.17 to a lecture that describes for $0.34 to $0.43.
8. **Practice.** [confirm: whether I checked the narration against the slide. The hours register says I listened and reviewed the script wording, but `DESIGN.md` says nobody on the team had listened to all the audio and that no accuracy check ran on the narration. Write only what is true.]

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
| Human-centred design | D.1 (specifications to requirements) | `week-06.md` users and stakeholders; `PC-voice-tutor/DESIGN.md` | Defined who is affected; made narration optional with the screen reader primary |
| Evaluating technical consequences | [confirm code: C.1 is OO design in `docs/reflections/README.md` and does not fit; B.1 or D.1 may] | `prototypes/PC-voice-tutor/` | Measured cost, length and invented position words |
| Judging literature critically | B.1 | `docs/research/reading-notes/shrijana.md` (28 papers, strength rated) | Rated each paper by method and sample, and listed findings against our project |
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
- **Accessibility knowledge.** Reading notes on 28 papers about blind students and video description (`docs/research/reading-notes/shrijana.md`); the optional narration and always-on transcript in `DESIGN.md` follow the screen reader first rule.
- **Honesty about limits.** The prototype notes say what is untested, which is the habit an employer needs.

This is a number I would open with, not a market study. [member to add: a source, such as a job posting or salary survey, if you check one]

## 11. Submit checklist

- Rewrite every section in your own words. Remove the draft label only when the text is truly yours.
- Open the 26 papers read at abstract level, check my reading notes against them, and keep the "abstract only" label for any you do not open.
- Resolve every `[confirm: ...]`; use your real hours.
- Commit from your own GitHub account.
