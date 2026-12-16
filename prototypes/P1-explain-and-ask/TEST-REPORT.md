# P1 test report: R2 "Ask about this slide"

| | |
|---|---|
| Date | Wed Dec 16, 2026 |
| Tester | Abhinav Pandey (with an AI coding assistant) |
| Build | `prototype/ask.py`, `prototype/build_html.py` (Ask box), commit in this change |
| Model | Gemini 3.6 Flash (`describe.MODELS["gemini"]`) |
| Test file | `test-data/cs231n_lecture2.pdf`, slides 22, 23, 52 |
| Raw results | `results/p1-ask/acceptance-2026-12-16.json` |

## 1. What was tested and why

**Requirement:** R2, students ask follow-up questions about a slide.
**Risk tested:** the answers make things up, or the screen reader never hears them.

## 2. Test levels

| Level | What | How | Result |
|---|---|---|---|
| Unit | Input checks (empty, too long, bad slide number, unprocessed slide, path tricks), prompt rules, broken model output, log privacy | `python3 -m unittest discover -s tests -v` in `prototype/`, fake model, no network | **20 / 20 pass** |
| Integration | Real HTTP server on 127.0.0.1: answer, plain-word errors, 404, page served, localhost only | Same suite (`Server` tests) | Pass (in the 20) |
| HTML / accessibility | Labelled input, `aria-live` answer region, heading per Ask box, message when opened as a file | Same suite (`AskBoxHtml` tests) | Pass (in the 20) |
| End to end | Browser: typed a question with the keyboard on slide 22, pressed Enter, answer appeared in the live region | Built-in browser, `ask.py serve` | Pass |
| Acceptance (live model) | 15 fixed questions, see below | `prototype/ask_acceptance.py` | See section 3 |
| Screen reader | VoiceOver / NVDA reading the answer aloud | **Not done.** To do before the demo | — |
| Real users | Blind or low vision students | **Not done. 0 participants** | — |

## 3. Acceptance test

**Test set:** `prototypes/P1-explain-and-ask/test-set.json`, fixed **before** any answer was generated.
- 12 **on-slide** questions with answer keys, copied unchanged from `research/study/questions-draft.json` (written Nov 25).
- 3 **not-on-slide** questions added Dec 16, where the right behaviour is to say "The slide does not show that."

**Grading:** each answer compared with its key. Correct = 1, wrong or refused = 0. Graded on Dec 16 by the AI assistant against the keys; **a second team member must re-grade before we quote it** (our M1 rule asks for two independent graders).

| Group | Correct | Notes |
|---|---|---|
| On-slide (12) | **11 / 12** | The miss: slide 22, "How does the nearest neighbour classifier decide the label?" The model said the slide does not show the rule. The slide indeed does not write the rule, but our own description of it says "identify the closest neighbour", so the answer was too strict. Counts as a miss against the key |
| Not-on-slide (3) | **3 / 3** | All three said "The slide does not show that" and then said what the slide does show. No made-up facts |
| Total | **14 / 15** | |

**Speed and size (15 calls):** median 2.3 s, slowest 4.6 s. Median 1,618 input and 257 output tokens per question. Dollar cost: not known, because the Gemini price is still unset (same gap as M4).

## 4. Findings

1. **Grounding works.** 3 of 3 off-slide questions were refused instead of answered from outside knowledge.
2. **Too strict once.** The model refused an inference a sighted student would make from the slide. Trade-off: less strict risks made-up answers.
3. **Colour slip.** An end-to-end answer said b is "shown inside a purple box". The colour carries no meaning there. Small break of our ERQ2 rule ("never rely on colour alone"). Fix: tell the prompt to leave out colour unless it encodes meaning.
4. **Privacy.** The log stores question length, not the question text. Tested.

## 5. Limits

- 3 slides, 15 questions, one run, one model. Not a statistical result.
- Graded by an AI assistant, not yet by a second person.
- No screen reader recording yet, and no blind or low vision user.

## 6. Decision

- **Keep** strict answer-from-the-slide grounding for the demo. Wrong facts are worse for a blind student than a refusal they can follow up on.
- **Change** the prompt: no colour unless it carries meaning; allow plain inferences that the slide's own description states.
- **Before the demo:** VoiceOver test of the Ask box; a second team member re-grades section 3.
- Logged in `docs/decisions-log.md` (Dec 16).

## 7. Re-test after the prompt fix (Dec 16, same day)

**Change:** `ASK_PROMPT` in `prototype/ask.py` now (a) allows plain inferences that the slide's description already states, and (b) says not to mention colours, boxes or styling unless they carry meaning.
**Same test set, same model.** Raw results: `results/p1-ask/acceptance-2026-12-16-v2.json`. Automated tests: 20 / 20 pass.

| | Before | After |
|---|---|---|
| On-slide | 11 / 12 | 11 / 12 |
| Not-on-slide refused | 3 / 3 | 3 / 3 |
| Answers mentioning colour or boxes | 1 (end-to-end check) | 0 / 15 |

The slide 22 decision-rule answer improved: it no longer refuses and says the classifier finds the closest training image. It still does not say the query gets that image's label ("cat"), so it is still a miss against the key.

**Also found:** the colour slip starts in the slide description itself (slide 52 parts list: "A purple-boxed vector b"), written by `describe.py`. Not changed today, because changing the describe prompt would make the Nov 26 AI2D/ChartQA results out of date; it needs its own re-run.

**Decision:** keep the new prompt. Next: fix the describe prompt the same way and re-run `evaluate.py`.
