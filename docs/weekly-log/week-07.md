# Week 7: engineering design (written, no code)

## In the lead's words, Dec 18 (verbatim)
> we will use an iterative method for prototype
> and engineering method
> what is our problem statedment estimated sots
> we decided on a web app
> so that everyone use ti and our hosted backend too for our servies
> we also costs how much would it take per upload how big the load is that all is also there, which we need to know
> givena pdf or video how many otkens how mcuh there would be a number which will come from the prototype and the design as well which will come in week 8
> but define these anything i have to mention as well and backed up by which mchanism how did we know tha twould help
> [...] basic ithout any coding if we have. to write downt eh engineering design that is don in week 7 right.

## Summary
Week 7 was the written engineering design, with no code. The team chose:
- an **iterative method** for both the prototype and the engineering work
- a **web app with a hosted back end**, so anyone (SAS, students, parents) can use it from a browser

It also defined how cost and load will be measured. The actual numbers (tokens per page or per minute of video, time per upload) come from the week 8 prototype, along with the UML diagrams.

## 1. Problem statement (draft for review)
> Blind and low vision students at the University of Windsor cannot get, on their own, the information carried by the visual parts of their course material: diagrams, charts, formulas, and video shown on screen. SAS staff and family who support them have to describe these visuals by hand, one request at a time. So students wait, depend on others, and sometimes miss the content.

| Part | Answer | Evidence |
|---|---|---|
| What is happening | Visual content reaches the student as "image" or nothing | PDF scan: 3% of figures described, 0 formulas |
| Who is affected | Blind and low vision students (directly); SAS and family (who carry the work) | SAS interview; literature |
| Where in the system | Material is made visually by instructors; nothing adds the meaning before it reaches the student | System map (system-analysis.md §2) |
| What keeps it going | Describing takes time and skill; SAS works per request; tools tag PDFs but don't describe | SAS interview; current-solutions research |
| How we know it is real | Literature, our scan, the SAS interview, replies from student organisations | research/ |

## 2. Design decisions, with the mechanism and the evidence
| Decision | Mechanism: why it should help | How we knew | Alternative rejected |
|---|---|---|---|
| **Iterative method** (build small, test, decide, repeat) | The biggest unknown was accuracy. Short loops show errors early and cheaply | AI accuracy on technical diagrams wasn't known (literature; tools don't publish it) | Plan everything first (waterfall): too risky with an unknown model |
| **Web app** | Opens with a link on any computer or phone. Works with the screen reader the user already has. Nothing to install. SAS, students and parents all reach it the same way | Screen readers are the main tool (AFB survey; arXiv study); course material already lives on the web (Brightspace) | Desktop app: install barriers. Phone-only app: SAS works on computers |
| **Hosted back end** | The model key and the heavy tools (PDF reading, braille translation) run on our server, not the user's device. Users need nothing but a browser | Tools like poppler and liblouis can't run in a browser | Everything on the user's device: install burden, key exposed |
| **AI vision model writes the descriptions** | Removes the manual describing step, which is the bottleneck | SAS describes by hand, per request (interview); 3% of figures described (scan) | Human-only describing: today's slow path |
| **Structured description (overview first, then parts, relations, math, tables)** | A screen-reader user can stop after the gist or jump to details by heading | Screen readers navigate by headings; long single alt texts are hard to follow [source to add] | One alt-text paragraph |
| **Braille as BRF** | The standard file embossers and the Monarch read directly | APH Monarch documentation lists BRF | Our own braille format: no device reads it |
| **SAS check step before release** (PD-1) | AI can be wrong, and accuracy comes first. A person checks before the student gets it | Accuracy priority (week 6); AI errors seen in tests | Send AI output straight to students |
| **Voice tutor** (PD-4) | A natural voice explaining like a tutor, for students who prefer listening | Lead's requirement (week 6) | **Pending:** browser voices (free, robotic) vs a TTS service (natural, costs per character) |

## 3. Cost and load model (formulas now, numbers in week 8)
| Quantity | Formula | Number |
|---|---|---|
| Model tokens per PDF | pages × (input tokens/page, output tokens/page) | **Week 8.** Existing runs show about 1,500 + 1,500 per slide |
| Model tokens per video | minutes × tokens per minute (frames + audio) | **Week 8** |
| Cost per upload | input tokens × input price + output tokens × output price (+ voice: characters × TTS price) | **Week 8**, with the dated price |
| Time per upload | pages × seconds per page (pages run in parallel) | **Week 8** |
| Load | uploads per day × size (MB, pages, minutes); max file size | **Week 8**; SAS to say expected volume |
| Hosting | free plan limits (function time, bandwidth) | Check against the load in week 8 |

**Rough budget, carried from week 6:** team labour CAD $8,000–12,000 (forecast, $25/h placeholder); hosting $0 cash.

## 4. What goes to week 8 (prototype)
- Measure every number in §3 on real files: one lecture PDF, one research paper, one YouTube video.
- UML diagrams from the prototype: use case, components, sequence, deployment.
- Decide the voice option, with its cost.

## Roles this week
| Member | Part |
|---|---|
| Abhinav | [confirm: architecture and web app / back end] |
| Aakriti | [confirm: problem statement, requirements] |
| Khemraj | [confirm: cost and load model, risks] |
| Shrijana | [confirm: user needs for SAS and the voice] |

## Checklist mapping
| Item | Covered | Status |
|---|---|---|
| P4-10 / A.1: method chosen and justified | Iterative, with the reason | Partial (needs a decisions-log entry) |
| P1-23: where computation acts, and what evidence would show it worked | Decisions table | Partial |
| P1-17, P4-03: problem well defined | Problem statement draft | Partial (team confirms wording) |
| P4-07: feasible under intended conditions | Web app + back end | Partial (proven by the week 8 prototype) |
| P4-11: resources and cost shape decisions | Cost model defined | Partial (numbers in week 8) |
| P3-38 / C.1: formal design | Written design | Partial (UML in week 8) |

## Claude's notes (critic)
- "Structured description helps" needs a source, or a test result from week 8.
- The voice decision is still open. It changes cost, and possibly how it works alongside the screen reader.
- The SAS check step is a design decision that follows from "SAS is the main user". Confirm the team agreed to it.
