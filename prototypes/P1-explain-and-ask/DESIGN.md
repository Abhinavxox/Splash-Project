# P1: Explain and ask (R1, R2)

Owner: Abhinav Pandey. Code: `prototype/run.py`, `describe.py`, `build_html.py`, `ask.py`. Tests: `prototype/tests/`. Test report: [TEST-REPORT.md](TEST-REPORT.md).

## 1. Objective

A blind or low vision student opens a lecture PDF and learns what each visual teaches (R1), then asks follow-up questions about a slide until it is clear (R2). No sighted helper, no waiting days for SAS.

## 2. Risk

- **R1 risk (tested):** the model describes a diagram wrongly and teaches something false.
- **R2 risk (tested Dec 16, see TEST-REPORT.md):** answers to follow-ups make things up, or are not read by the screen reader.

## 3. Design

### How it works

```
lecture.pdf
 1. run.py        each page → image (pdftoppm) + slide text (pdftotext)
 2. describe.py   1 vision-model call per slide → JSON:
                  overview · parts · relationships · math (LaTeX) · tables
                  cached per page, so re-running costs nothing
 3. build_html.py one HTML page: heading per slide, layered description,
                  MathML, real tables, original image, reading settings
 4. runs.csv      time, tokens, cost per run
 5. ask.py (new)  question about slide N → answer from that slide's image
                  and description only → read out by the screen reader
```

A fixed pipeline, one model call per slide. Not an agent.

### Design decisions and why

| Decision | Why | Source |
|---|---|---|
| Three layers: overview, then parts, then how parts relate | Students want the gist first, details on demand. One fixed length is too long or too short | `docs/design-rationale.md` ERQ1, D6 |
| Never rely on colour or "looks like" | Meaningless to someone born blind | ERQ2 |
| Math as MathML with LaTeX source | Screen readers speak MathML; SAS said LaTeX matters to blind students | ERQ3, SAS interview Nov 24 |
| Real HTML tables | Screen readers navigate tables cell by cell | ERQ4 |
| Keep the original image | Low vision readers zoom it | ERQ6 |
| Speech comes from the student's own screen reader, not ours | They already set its voice and speed. We add no new tool to learn | Design choice |
| Follow-up answers come only from that slide | Limits made-up answers; the student knows what the answer is based on | `simulate.py` prompt, reused |
| Answer goes in an `aria-live` region | The screen reader reads it as soon as it arrives, without moving focus | WAI-ARIA standard |

## 4. What it did (results so far)

| Test | Result | Limits |
|---|---|---|
| Speed | 98 slides in 49 s and 116 s; 15 slides in 20 s | One machine, 4 runs |
| Accuracy | AI2D 45/50 (90%), ChartQA 44/50 (88%) | Not lecture slides. 50 items each, one run. The same model family describes and answers |
| Failures | Order of stages in life-cycle diagrams; colour questions; exact values on dense charts | Fix planned: prompt says "state the order" and "name colours as well as meaning" |
| Cost | Not known. The Gemini price is unset, so the cost column says "n/a" | Must be set before quoting |
| R2 follow-ups (Dec 16) | 14/15 on a fixed test set: 11/12 on-slide, 3/3 off-slide questions correctly refused. Median 2.3 s per answer. 20/20 automated tests pass | 3 slides, one run, graded by an AI assistant; second grader needed |
| Real users | **None yet** | January study through SAS |

## 5. What it supports today, and what it does not

| Input | Today | How it could be added |
|---|---|---|
| Lecture slides as PDF | ✅ yes, this is what it is built for | |
| PowerPoint (.pptx) | ⚠️ only after exporting to PDF | Convert with LibreOffice first, automatically |
| Research papers (PDF) | ⚠️ runs, but **untested**. The prompt is written for slides; pages that are mostly text are marked "no visual" | Describe each figure instead of each page; reuse the text layer |
| Scanned PDFs, photos of the board | ⚠️ the image part works; the text layer is empty | Add OCR |
| Web page or PDF link | ❌ no, local files only | Download first |
| YouTube and lecture videos | ❌ **no** | Take frames at slide changes, use the captions as text, describe the frames. This is a separate prototype, not a small change |
| Lab visuals (live) | ❌ no | Out of scope |

Say clearly in the demo: today it is **lecture PDFs**. Papers and videos are expansion, not features.

## 6. How it fits the tools students already use

The rule: the student should not need a new tool. Our output is a plain HTML page, which every tool below already handles.

| Tool students use | How P1 fits | Status |
|---|---|---|
| Screen readers: NVDA, JAWS, VoiceOver, TalkBack | Headings per slide (jump with H), MathML, tables, labelled controls | Built. Manual check with VoiceOver; NVDA and JAWS not yet recorded |
| Braille display | The screen reader sends the same HTML text to the display. Math braille depends on the screen reader (NVDA with MathCAT does Nemeth/UEB) | Works through the screen reader; P2 makes braille files directly |
| Phone | The page is responsive, readable in mobile browsers | Not tested |
| Brightspace (UWindsor LMS) | Instructor or SAS uploads the HTML next to the PDF | Not tested. A Brightspace plug-in (LTI) is a later expansion |
| SAS workflow | SAS runs it on a course PDF and checks it, instead of writing descriptions by hand | Idea only; must be discussed with SAS in January |
| Browser extension | Open any PDF in the browser and get the accessible version | Expansion, not built |

## 7. Expansion path (in order of risk, not ambition)

1. R2 ask box (this week).
2. M1 on 20 real lecture slides, 10 from UWindsor.
3. Sessions with blind students (M2), January with SAS.
4. Research paper figures.
5. Brightspace upload / plug-in.
6. Videos (own prototype loop).

## 8. Decision (fill in after the test)

- Date: Dec 16, 2026
- Result of the R2 test: 14/15 (TEST-REPORT.md)
- Decided: keep strict answer-from-the-slide grounding; fix the prompt for colour and for inferences the description already states; VoiceOver test and second grader before the demo
- Copied to `docs/decisions-log.md`: yes
