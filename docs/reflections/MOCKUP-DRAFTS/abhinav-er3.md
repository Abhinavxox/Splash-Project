DRAFT SCAFFOLD — not this person's reflection. Abhinav Pandey must rewrite it in their own words, change anything untrue, and commit it from their own GitHub account.

# Reflective report — Abhinav Pandey, Expert Review 3, [date: confirm]

Period covered: weeks 7-9 (team weeks, `docs/weekly-log/`). [confirm: the exact period the milestone asked for]

## 1. What I believed
I believed the biggest unknown was whether AI could describe technical slides accurately, so we should build small and test (iterative method), not plan everything first (week-07.md).

## 2. Alternatives and my choice
Waterfall or iterative; desktop, phone or web; everything on the user's device or a hosted back end. I chose iterative, a web app and a hosted back end because the model key and tools such as poppler and liblouis cannot run in a browser. Each choice has its mechanism and source in week-07.md.

## 3. Expected vs what happened
I expected the cost to be small and one prototype to be enough. Measured: $0.34 to $0.43 per 50-page lecture in P-A, 0 numbers lost in back-translation. The accuracy loop (P-D) caught 9 of 9 injected errors with 0 false alarms on 59 original claims. But P-C invented position words ("on the left") that were not in the description, and P-B missed equations inside paper text (week-08-09.md).

## 4. What changed in my understanding
A writer should not grade itself, so the checker became a separate call that sees the slide image. My next decision was to run narration through the same check. [confirm]

## 5. Assumptions: confirmed / modified / rejected
| Assumption | Status | Evidence |
|---|---|---|
| AI vision describes slides well enough | Modified: good on 3 slides; errors found by the checker | prototypes/PD-accuracy-loop |
| A calm AI voice helps learning | Untested: no source found | week-08-09.md |
| The checker needs web search | Rejected: not needed in the run | PD-accuracy-loop out/ |

## 6. A trade-off I reasoned through
Default thinking added 2,200 to 3,000 tokens per call compared with low. I kept the main pipeline at default for now and tested low in two prototypes. For video, frames plus captions was about four times cheaper than the whole video. [confirm which I chose]

## 7. Consequences of earlier corrective actions
The Oct 25 decision "do not build braille" was reopened once R3 appeared (decisions-log.md). Costs double on Jan 1, 2027, so every cost is quoted at both prices.

## 8. How my practice and collaboration changed
I began putting a number and a folder next to every claim. [confirm]

## 9. Competencies I can now demonstrate
| Competency | Learning Outcome | Artifact (file / commit) | Why it shows this |
|---|---|---|---|
| Engineering vs development | A.1 | week-07.md decisions table | Each design choice has a mechanism and a rejected option |
| Evaluating technical consequences | C.1 | week-08-09.md measured results | Cost, time and accuracy measured per prototype |
| Formal modelling | C.1 | system-analysis.md | UML is still a gap [confirm] |

## 10. What I still don't understand
Why seconds per page varied from 0.5 to 10.9 between runs. Nobody blind has heard the narration or used a prototype.

## 11. AI use
[confirm: Claude Code wrote part of the prototype code; I checked with the tests and by running them. Gemini is part of the product.]

## Hours and cost
My hours for this period are in `docs/MOCKUP-hours-and-cost-register.md` (periods W7, W8-9). The mock shows 67 h (CAD $1,675 at the $25 placeholder). These are estimates, not logged. Replace them with my real hours, the same numbers as the cost register. One place where I judged something was not worth its cost: [confirm: write your own].
