# Prototypes

Written Dec 16, 2026 by Abhinav Pandey. This folder is the design record for each prototype. The code stays in `prototype/` (one codebase); each prototype here says which files it uses.

## What a prototype is, for us

A prototype is the smallest working version of the system that tests **one requirement** and **one risk**, with a **measurement** and a **written decision** at the end. If it has no test and no decision, it is a demo, not a prototype.

## Method: spiral model, one loop per prototype

Each loop has four steps. Every prototype file below is written in this order.

1. **Objective:** which requirement (R1, R2, R3).
2. **Risk:** the biggest unknown right now.
3. **Build and test:** the smallest build that tests that risk, and its measurement.
4. **Decision:** what we decided from the result, copied into `docs/decisions-log.md`.

## Requirements (from Expert Review 03)

- **R1:** understand the information in any visual material.
- **R2:** ask follow-up questions back and forth.
- **R3:** correct braille output, including math. Least confirmed.

## Prototypes

| # | Folder | Requirements | Status on Dec 16 |
|---|---|---|---|
| P1 | [`P1-explain-and-ask/`](P1-explain-and-ask/DESIGN.md) | R1, R2 | R1 built and measured. R2 built and tested Dec 16 ([test report](P1-explain-and-ask/TEST-REPORT.md)) |
| P2 | [`P2-braille/`](P2-braille/DESIGN.md) | R3 | Built Dec 16 ([test report](P2-braille/TEST-REPORT.md)). BRF + tactile PNG for the Monarch. Not checked by a braille reader |
| App | [`WEB-APP.md`](WEB-APP.md) | R1, R2, R3 | React web app over P1 and P2, built Dec 16. 0 axe violations; 44 back-end and 8 front-end tests pass |

## History of loops so far

| Loop | Date | Risk tested | Result | Decision logged? |
|---|---|---|---|---|
| 0 | Oct 25 | Can an HTML page carry a diagram's meaning? | Hand-written for 3 slides. Format works with a screen reader | Partly |
| 1 | Nov 25 | Can descriptions be made with no person in the loop? | 98 slides in under 2 minutes, 0 failed (`prototype/runs.csv`) | No |
| 2 | Nov 25 | Are our test questions broken? | AI personas only, not users (`results/sim/`) | No |
| 3 | Nov 26 | Are the descriptions correct? | AI2D 90%, ChartQA 88% (`results/eval/summary.md`) | No |
| 4 | Dec 16 | Do follow-up answers make things up? (R2) | 14/15 on a fixed set; 3/3 off-slide questions refused (`results/p1-ask/`) | Yes, Dec 16 |
| 5 | Dec 16 | Can braille be made automatically without losing content? (R3) | 136/136 numbers, 719/720 words survive back-translation; 1 tool bug fixed | Yes, Dec 16 |

The missing step 4 decisions are the main gap. The professor asked "what was decided?" in ER02.
