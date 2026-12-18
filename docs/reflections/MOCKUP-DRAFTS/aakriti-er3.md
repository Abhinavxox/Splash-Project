DRAFT SCAFFOLD — not this person's reflection. Aakriti Mainali must rewrite it in their own words, change anything untrue, and commit it from their own GitHub account.

# Reflective report — Aakriti Mainali, Expert Review 3, [date: confirm]

Period covered: weeks 7-9 (team weeks, `docs/weekly-log/`). [confirm: the exact period the milestone asked for]

## 1. What I believed
I believed the accuracy loop might just agree with itself, since the checker is from the same model family (week-08-09.md critic note 2). [confirm]

## 2. Alternatives and my choice
Test with real errors from slides, or inject known errors. The team injected 3 per slide: a wrong number, a wrong label and an invented claim (P-D). [confirm my part]

## 3. Expected vs what happened
I expected the checker to miss some. It caught 9 of 9 injected errors with 0 false alarms on 59 original claims, and the rewrite fixed all after one round. But the injected errors were blunt, the run was single, and the rewrite on slide 52 added colour words nobody checked.

## 4. What changed in my understanding
Synthetic errors prove the loop works in the easy case only. The real test is 20 real slides with key facts written by a person, which became the M1 method. [confirm]

## 5. Assumptions: confirmed / modified / rejected
| Assumption | Status | Evidence |
|---|---|---|
| The checker catches errors | Confirmed on injected errors only | prototypes/PD-accuracy-loop |
| Checker and writer need to be separate | Confirmed in design | week-08-09.md |
| The loop never needs a person | Rejected: max 2 rounds then SAS checks | week-08-09.md |

## 6. A trade-off I reasoned through
Added cost of the loop ($2.56 to $8.13 per 50 slides) versus accuracy first. The accuracy-first rule won, but it exceeds the CAD $2 cost threshold. [confirm]

## 7. Consequences of earlier corrective actions
ER2's requirement that accuracy has a threshold now had a first measured result (P-D).

## 8. How my practice and collaboration changed
I looked for the way my own check could be fooled. [confirm]

## 9. Competencies I can now demonstrate
| Competency | Learning Outcome | Artifact (file / commit) | Why it shows this |
|---|---|---|---|
| Scientific method | A.1 | PD-accuracy-loop injected-errors.json | Known errors as controls |
| Judging literature critically | B.1 | week-08-09.md critic notes | Questioned own evidence |
| Evaluating technical consequences | C.1 | week-08-09.md P-D costs | Added cost per slide |

## 10. What I still don't understand
Whether a checker from the same model family has blind spots that injected errors do not show.

## 11. AI use
[confirm: tool, purpose, how I checked it.]

## Hours and cost
My hours for this period are in `docs/MOCKUP-hours-and-cost-register.md` (periods W7, W8-9). The mock shows 44 h (CAD $1,100 at the $25 placeholder). These are estimates, not logged. Replace them with my real hours, the same numbers as the cost register. One place where I judged something was not worth its cost: [confirm: write your own].
