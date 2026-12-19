# Presentation prep (running notes)

Deck (built week by week): https://claude.ai/artifact/5pAztahoTtGhptmrfTEDRP. The older full draft is https://claude.ai/artifact/A7Tsri53bwrARTtcuMvyGB, kept for reference.

**Slides in the new deck:** cover · team (week 3) · idea (week 3) · research (week 4). Slide-by-slide plan: `defense-deck-plan.md`. This file collects, week by week, what is worth saying on a slide and what proves it. Only items with a file in the Evidence column go on a slide.

| Week | Point to make | Slide (id) | Evidence | Ready? |
|---|---|---|---|---|
| 1–2 | We started on another idea; feedback showed no real problem, so we changed | history | decisions-log.md Oct 7 | Yes (one line) |
| 3 | The idea came from the lead: what problems do blind students face? | history | Needs a dated trace | No |
| 3 | Team: lead + two team players + coordinator / vice lead; roles added as the project grew | (new) team | Needs team-charter.md | No |
| 4 | Deep dive: Monarch, AI read-aloud tools, dependence on SAS | problem / sysmap | assistive-tech-and-scope.md (sources to add) | Partly |
| 4 | Hypotheses W4-H1 to H4 before building anything | method | week-04.md; hypotheses-final.md (to write) | No |
| 4 | Scope we saw and didn't take (video, exams, instructor training…) | whynot | assistive-tech-and-scope.md §2 | Partly |
| 4 | Changed goal: not saving instructors time (that is a training problem), but student access | history | Needs the date and evidence of the change | No |

| 7 | Problem statement | problem | week-07.md §1 | Draft |
| 7 | Design decisions with mechanism and evidence | design | week-07.md §2 | Yes |
| 8–9 | Four prototypes, one per risk | prototypes | week-08-09.md | Yes |
| 8–9 | Accuracy loop result 9/9, 0 false alarms | accuracy | PD-accuracy-loop/ | Yes |
| 8–9 | Cost per input (page, video hour, voice) | costs | week-08-09.md | Yes |
| 10 | How Lectern works (flow) | arch | week-10.md | Yes |
| 10 | Accuracy loop algorithm | algo | prototype/check.py | Yes |
| 10 | Vercel now, AWS to scale | deploy | docs/deployment-architecture.md | Yes |
| 10 | Test bed design | testbed | prototypes/testbed/ | Results pending |
| 10 | User test plan | usertest | docs/user-test-plan.md | Plan only |

## Slides to add or change
- A **team** slide: roles, why each person, how roles changed. Needs team-charter.md.
- On **history**: add "week 4 hypotheses" and "instructor time → student access".

## Added Dec 19 (lead's answers)
- **Survey slide:** show the survey questions and the real answers. The lead supplies the answers and the HTML form that was sent. No mock answers.
- **Takeaway slide (rubric reflection):** "We did good for the community while working under pressure, with limited time and resources, and still performed well." This is what the team takes from the project.
- **What makes Lectern good (team rubric draft):** simple but powerful design; room to scale and deploy to other uses; flexible, adjusts to an institution's needs.
- **What we'd do differently:** pick a problem whose users we could reach (reaching blind people was the hardest and most painful part); learn from the engineering-process mistakes and not repeat them.
- **Who pays:** the university, once Lectern is shown reliable and accurate; it can be adjusted to their specifications.
- **Compliance slide/Q&A:** see docs/compliance-notes.md.
