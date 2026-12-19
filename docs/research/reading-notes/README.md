# Research summary: what the team read and heard

Prepared Dec 19, 2026 with Claude (AI) from four reading-note files, one per member. **Every entry must be checked by its member against the paper before it is quoted.**

## 1. Our sources at a glance

| Kind of evidence | Count | Where |
|---|---|---|
| Published papers in the reading division | 116 | `docs/paper-reading-division.md`, notes below |
| Our own interview (SAS advisor, UWindsor) | 1 | week 5 |
| Written reply from an organisation (ACB Students president) | 1 | week 5 |
| Survey responses | 2 | week 5 (real answers to be added by the lead) |
| Outreach emails sent | about 14 | week 4, lead's account (log to be added) |

## 2. How the 116 papers were read

| Member | Papers | Read from PDF (abstract, introduction, conclusion) | Abstract only | No access |
|---|---|---|---|---|
| Abhinav Pandey | 29 (#1–29) | 15 | 14 | 0 |
| Shrijana Karki | 28 (#30–57) | 2 | 26 | 0 |
| Aakriti Mainali | 30 (#58–87) | 4 | 20 | 6 |
| Khemraj Adhikari | 29 (#88–116) | 9 | 19 | 1 |
| **Total** | **116** | **30** | **79** | **7** |

No paper was read in full. PDFs were read line by line for the abstract, introduction and conclusion; the rest came from the public abstract (publisher page, Crossref, OpenAlex, Semantic Scholar, ERIC, Europe PMC). Paywalled papers need the Leddy Library login.

## 3. What kind of studies they are

| Type | Abhinav | Shrijana | Aakriti | Khemraj | **Total** |
|---|---|---|---|---|---|
| User study (people used something) | 11 | 8 | 8 | 17 | **44** |
| Interview study | 6 | 9 | 0 | 2 | **17** |
| Benchmark / dataset | 10 | 0 | 1 | 2 | **13** |
| Survey study | 0 | 1 | 2 | 4 | **7** |
| System paper (no users) | 1 | 0 | 6 | 0 | **7** |
| Case study | 0 | 2 | 3 | 1 | **6** |
| Thesis | 0 | 6 | 0 | 0 | **6** |
| Literature review | 1 | 0 | 2 | 2 | **5** |
| Position paper | 0 | 1 | 1 | 1 | **3** |
| Preprint (typed as such) | 0 | 1 | 1 | 0 | **2** |
| Not rated (no access) | 0 | 0 | 6 | 0 | **6** |

**Strength:** 43 strong, 51 medium, 16 weak, 6 not rated. (Each member's notes state the rule used; they differ slightly, so check before comparing.)

**People studied:** roughly 1,100–1,200 blind or low vision participants across the studies that state a number (Abhinav's papers about 284–312, Shrijana's about 221, Aakriti's 102, Khemraj's about 547 including screen-reader users). Some groups may be counted twice. This is approximate, from abstracts.

## 4. Key findings, by who read them

| Finding | Papers | Reader |
|---|---|---|
| Scientific PDFs are almost never accessible: 2.4% (2010–19) and under 3.2% (2014–23) | #110, #109 | Khemraj |
| 72% of 610 visual elements in 90 presentation videos were not described well enough | #33 | Shrijana |
| Visual information without an accessible equivalent is the first barrier for blind programmers | #41 | Shrijana |
| Inaccessible course material recurs across the UK, US, Saudi Arabia, Nigeria and Canada | #45, #48, #50, #53–55 | Shrijana |
| Support offices carry the load of making material accessible | #44, #53, #55 | Shrijana |
| AI descriptions help but are not trusted enough; people may believe wrong captions | #3, #7, #8 | Abhinav |
| Models hallucinate, and chart summaries contain factual errors | #14, #15, #23 | Abhinav |
| People want specific values, not just a summary (supports Ask) | #19, #97 | Abhinav, Khemraj |
| Math is the weakest area for AI (MathVista 49.9%; Nougat math far below text) | #26, #62 | Abhinav, Aakriti |
| Automation works best with a human checking (supports SAS review) | #35, #76, #77, #80 | Shrijana, Aakriti |
| Answering "not in the slide" instead of guessing matters | #89, #106 | Khemraj |

## 5. Findings against our project

- **Ask design:** an image-only model did much worse than a pipeline using structured chart data (#95); a wrong caption was not fixed by conversation (#91); users preferred correct template summaries to neural ones (#96).
- **Braille (R3):** no paper tests braille output; one study found braille displays falling out of use (#57). R3 rests on SAS and the Monarch, not on our reading.
- **Narration (R4):** no paper tests narration.
- **One frozen prompt:** descriptions should vary with the user's goal (#1, #2).
- **Small test plan:** the median disability study has 13 participants (#108), against our 3–5.
- **No paper tests lecture slides with blind students.**

## 6. To do before citing anything
- Each member opens their papers and checks the notes; adds full-text detail where possible.
- Confirm venues for arXiv papers and the years flagged in the notes (#104, #111, #116).
- The 7 no-access papers need the library login.
