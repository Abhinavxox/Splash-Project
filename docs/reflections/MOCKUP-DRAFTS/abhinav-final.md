DRAFT SCAFFOLD — not this person's reflection. Abhinav Pandey must rewrite it in their own words, change anything untrue, and commit it from their own GitHub account.

# Reflective report — Abhinav Pandey, Final defense, [date: confirm]

Period covered: week 10 and defense prep (team weeks, `docs/weekly-log/`). [confirm: the exact period the milestone asked for]

## 1. What I believed
I believed the working release was good because the tests passed. [confirm]

## 2. Alternatives and my choice
Freeze the description prompt so the AI2D and ChartQA results stay valid, or fix the colour problem (the "purple box" answer) at once. I froze the describe prompt and fixed only the Ask prompt, then re-tested (decisions-log.md, Dec 16).

## 3. Expected vs what happened
I expected the Ask box to refuse questions it could not answer. It did refuse the 3 off-slide questions and got 14 of 15 correct, but it once refused something the description already stated and once mentioned a meaningless colour. The braille check also found a real bug on its first run: LaTeX backslashes were being eaten by the tool chain. Reading would not have caught it (TEST-REPORT.md).

## 4. What changed in my understanding
Automated checks catch what reading does not, and benchmark numbers (AI2D 90%, ChartQA 88%) say little about real UWindsor PDFs. I put P1 and P2 behind one web app (axe: 0 violations) so students did not need a terminal.

## 5. Assumptions: confirmed / modified / rejected
| Assumption | Status | Evidence |
|---|---|---|
| Describing slides is the bottleneck | Supported by the PDF scan: 3% of figures described, 0 formulas | docs/ evidence [confirm path] |
| Screen-reader braille is not enough | Untested: no braille user yet | decisions-log.md Dec 16 |
| Only public slides were sent to Google | Confirmed; real student files not cleared | ai-use-disclosure.md |

## 6. A trade-off I reasoned through
Quality versus comparability: a better describe prompt could change the benchmark results. I kept comparability for the reported numbers and logged the colour fix as pending. Cost versus value: voice and the accuracy loop cost more than describing alone.

## 7. Consequences of earlier corrective actions
After the Oct 7 pivot and the ER feedback, the project now has a decisions log, a daily log and a test report. The weakness left is that no blind user has tested it.

## 8. How my practice and collaboration changed
I stopped trusting my own reading of output and wrote checks. [confirm]

## 9. Competencies I can now demonstrate
| Competency | Learning Outcome | Artifact (file / commit) | Why it shows this |
|---|---|---|---|
| Producing added value | D.1 | prototypes/WEB-APP.md | A student can upload, ask and download braille |
| Evaluating technical consequences | C.1 | decisions-log.md Dec 16 | Costs, risks and test results sit beside each decision |
| Professionalism | G.1 | ai-use-disclosure.md | AI use and privacy limit disclosed |

## 10. What I still don't understand
How the product behaves on real SAS files, and whether the BRF is easy to read on a Monarch. I have not seen either.

## 11. AI use
Claude Code for code, tests and deployment; Gemini in the product. [confirm and complete]. Checked by tests, axe-core, answer keys and reading each file.

## Hours and cost
My hours for this period are in `docs/MOCKUP-hours-and-cost-register.md` (periods W10, Defense prep). The mock shows 86 h (CAD $2,150 at the $25 placeholder). These are estimates, not logged. Replace them with my real hours, the same numbers as the cost register. One place where I judged something was not worth its cost: [confirm: write your own].
