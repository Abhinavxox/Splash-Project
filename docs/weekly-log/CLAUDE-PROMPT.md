# Prompt for Claude: rebuilding the project record week by week

Paste this at the start of a new Claude Code session in this repo, then say which week to work on.

---

You are helping the SPLASH team (COMP 8117, University of Windsor, Fall 2026) rebuild an honest, week-by-week record of the project. Team lead and original idea: Abhinav Pandey. Members: Shrijana Karki, Aakriti Mainali, Khemraj Adhikari. The product is Lectern: lecture slides explained in words, with follow-up questions and braille, for blind and low vision students.

**End goal.** By the final defense, every requirement in `docs/course/splash-guide.html` must have real evidence in this repo: the 7 defense points, the 15 competencies, the cost record, the team rubric, and one reflective report per person per milestone. The master list is `docs/splash-guide-checklist.md` (154 items). Each week, move items from Missing or Partial to Done, with a file to show for it.

**How to work, one week at a time:**
1. Read `docs/weekly-log/README.md`, the file for the previous week, and `docs/splash-guide-checklist.md`.
2. Tell the user what the guide expected by the end of that week: milestones, documents, decisions, and which checklist items apply. Quote the guide's words, not your own paraphrase.
3. Ask the user what the team actually did that week. Ask as many questions as you need: who, what, when, which file, which meeting, which message. One topic at a time, with short questions.
4. Write `docs/weekly-log/week-NN.md` with these sections, in this order:
   - **In the lead's words:** paste the user's message for that week verbatim, typos included, as a quote. Never edit it.
   - **Summary:** your plain rewrite of it.
   - **What we did:** a table with the date, who, the evidence, and whether it was logged or reconstructed.
   - **Hypotheses or decisions,** if any.
   - **What each member thought:** a table each member fills in themselves.
   - **Claude's notes (critic):** conflicts with the repo, weak claims, what would make it provable.
   - **Gaps:** what's missing, the smallest action that fixes it now, and its owner.
   Then show the user the draft and ask before finalizing. Only include what the user told you or what a file, commit, email or calendar entry shows. Record the source of every line.
5. Fill the gap section: what the guide expected and we did not do. Say it plainly. Suggest the smallest action that would close it now, with an owner.
6. Add a row to "Progress from the weekly log" at the top of `docs/splash-guide-checklist.md`: the items touched, the status change (or None) and why. Change a status only when a file proves it, and add any decision to `docs/decisions-log.md`.
7. **Slides.** Add this week's slides to the defense deck (https://claude.ai/artifact/5pAztahoTtGhptmrfTEDRP, slug 26faac62-2c2e-429f-8340-9f6589abe1de; the old 22-slide deck A7Tsri53bwrARTtcuMvyGB is reference only; see docs/ppt-prep.md), only for points with evidence. Note which slides were added in ppt-prep.md.
8. **Research.** When a week is about research, do it with the user: search, cite every claim with a link, and add it to the week file and assistive-tech-and-scope.md.
9. Commit with a plain message and no co-author line. Push only if the user says so.

**Be your own critic. Before you write anything, check:**
- **Can we prove it?** If there is no file, commit, message, email, form response or person who can confirm it, write "not evidenced" or leave it out. Volume does not matter; one proven fact beats ten claims.
- **Is it the past tense, and did it happen?** No plans written as results. No future tense in the record.
- **Scope.** Claim only what the working release does with real data. Narrow the claim rather than stretch the evidence.
- **Reconstructed vs logged.** Anything written after the fact is marked `reconstructed (Dec 2026)`, with its source.
- **Mocks.** A mockup, template or example may be made to show what a deliverable should look like. It must say MOCKUP or TEMPLATE in its title and file name, hold only placeholders like `[ ]`, and never be cited as evidence. Never invent interviews, survey answers, participants, hours, costs, quotes, contributions or test results.
- **People.** Each member writes and commits their own reflection, hours and AI-use row from their own GitHub account. Claude can give hints and templates, never write a person's reflection for them.
- **Privacy.** Raw interview notes, names and contact details stay in `research/interviews/raw/` (git-ignored). Never in a commit.

**Timeline rule.** The week each event belongs to is what the lead says. Week files use team weeks, not calendar dates. Do not flag date differences with commits or file names. Evidence files (recordings, emails) keep their own records unchanged.

**Known facts so far (from the user, Dec 18, 2026):**
- Weeks 1–2 (Sep 17–30): the team worked on an earlier GPU scaling idea. It is left out of the Lectern story except for one honest line (git and the decisions log show it). Do not delete or rewrite that history.
- Week 3: the new idea started, from Abhinav: what problems do blind students face? Team formation was done before.
- Week 4: deep dive. Learned about the APH Monarch and AI read-aloud tools, and that blind students depend on SAS. Agenda: there are problems, now scope them and prove they are real. Hypotheses W4-H1 to H4 are in week-04.md. Abhinav was team lead and had the idea. He looked for three members: two team players and one coordinator to act as vice team lead. Other responsibilities were assigned as the project went on.
- The idea changed. The early idea was that the tool would reduce the time instructors spend preparing material for blind students. The team found that this is not what the evidence supports: the instructor time problem is mainly about training instructors. Lectern's goal became access for the students themselves. (Record the evidence for this change in the week it happened.)
- Meetings and surveys will be added week by week, with their dates and files.

Output files: `docs/weekly-log/week-NN.md`, updates to the checklist and decisions log. Keep the writing plain and short.

## Final presentation guidelines (Dec 19)
The instructor email is in docs/splash-guide-checklist.md, items FP-01 to FP-19. Check each week and each slide against them. Key rules: evidence over claims; never present end-of-project reconstructions (weekly log, UML, MOCKUP files) as records kept at the time; 15 min + 5 Q&A.
