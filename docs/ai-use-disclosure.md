# AI use and collaboration disclosure

The course guide (lines 1164–1172) requires us to disclose generative AI use (the tool, its purpose and how we verified its outputs) and any collaboration between teams. We remain responsible for every claim, decision and artifact.

**Each member must read this file and add or correct their own row before the defense.** Rows marked *(to confirm)* were written from the repo history and need the member's own confirmation.

## 1. Tools

| Tool | Provider | Role in the project | Part of the product? |
|---|---|---|---|
| **Gemini** (`gemini-3.6-flash`, through `google-genai`) | Google | Describes each slide image as structured JSON (`describe.py`). Answers follow-up questions about one slide (`ask.py`). Was the model in the AI2D and ChartQA accuracy runs | **Yes**: the product's core step |
| **Claude** (Claude Code, Opus) | Anthropic | Engineering assistant: wrote and refactored code, tests, docs, plans and diagrams; drafted report text from our notes; ran the tests and accessibility scans; deployed the website | No |
| **Claude** (`claude-opus-5-5`, optional back end) | Anthropic | A second description back end in `describe.py`/`ask.py` (`SPLASH_BACKEND=claude`). Not used for the reported results | Optional |

## 2. What Claude was used for, and how we verified it

| Use | Examples (files) | How it was verified |
|---|---|---|
| Code for the prototype and the web app | `prototype/*.py`, `webapp/`, `deploy/` | 44 back-end and 12 front-end automated tests; axe-core accessibility scans (0 violations); manual runs in the browser; the live Ask acceptance test against answer keys (14/15) |
| Planning and process documents | `docs/final-plan-to-defense.md`, `docs/demo-dec21-plan.md`, `docs/splash-guide-gap-audit.md`, this file | Read by the lead; every claim checked against a file in the repo; claims without evidence are marked unbacked |
| Literature search support | `docs/paper-reading-division.md` (116 papers) | Every DOI checked against Crossref or arXiv; wrong DOIs removed. Each member reads and summarizes their own papers |
| Report drafting | Progress reports, ER3 draft | Drafted from team notes; rewritten and checked by the team *(to confirm per report)* |
| Diagrams | `docs/system-analysis.md` | Checked against the code |

**What Claude did not do:**
- It did not produce evidence. It made no interview data, survey answers, user results or hours.
- Where data is missing, the documents say "not done" or leave a placeholder.

## 3. What Gemini was used for, and how we verified it

| Use | How it was verified | Known problems |
|---|---|---|
| Slide descriptions (R1) | AI2D 90%, ChartQA 88% (`results/eval/`); M1 key-fact test planned on 20 slides | Mentions colours that carry no meaning ("purple box"); the description prompt is frozen so the benchmark results stay valid |
| Follow-up answers (R2) | 15 questions with answer keys, incl. 3 not on the slide: 14/15 (`results/p1-ask/`) | Once refused something the description already stated; fixed in the prompt, re-tested |
| Privacy | Only public lecture slides were sent | Real student files would be sent to Google. Not yet cleared with SAS or the privacy office |

## 4. Per member *(each member fills in their own row)*

| Member | AI tools used | For what | How I checked the output |
|---|---|---|---|
| Abhinav Pandey | Claude Code, Gemini | Code, docs, plans, deployment *(to confirm and complete)* | Tests, reading every file, answer keys |
| Shrijana Karki | | | |
| Aakriti Mainali | | | |
| Khemraj Adhikari | | | |

## 5. Collaboration between teams

| With | What | When |
|---|---|---|
| *(fill in, or write "None")* | | |

## 6. Who is accountable

Every engineering claim, decision and result in this repo belongs to the four team members. AI output was a draft or a tool, never evidence.
