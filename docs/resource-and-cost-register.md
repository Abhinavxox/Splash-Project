# Resource and cost register

Required by the guide (lines 555–594): identify every resource, quantify its cost (even when it is "free"), record who bears it, and judge it against the value created.

**How to fill this in:**
- Each member fills in **their own** rows and commits from **their own** GitHub account.
- Hours reconstructed after the fact are marked `reconstructed`, with the source (git log, chat, calendar). Hours logged on the day are marked `logged`.
- **Don't guess numbers.** Leave a cell empty rather than inventing it.

---

## Step 1. Team decision: the hourly rate (decide once, write the reason)

The guide's example: an unpaid student's hours still have an economic value. We must pick a rate and justify it.

| Option | Rate (CAD/h) | Reasoning | Source to cite |
|---|---|---|---|
| A. Ontario minimum wage | *(look up the current figure)* | Floor: the lowest legal value of the time | Ontario.ca |
| B. UWindsor graduate assistant (GA) rate | *(look up)* | What the university pays a grad student for academic work | UWindsor GA collective agreement |
| C. Junior software developer, Windsor/Ontario | *(look up)* | Market value of this kind of work | Job Bank Canada (wage data for NOC 21232) |
| D. One rate per role | Lead / developer / researcher | If the work really differed by role | Same sources |

**Decision:** we use option ___ at CAD $___/h because ___. Decided on ___ by ___ (add a row to `docs/decisions-log.md`).

> The earlier plan used CAD $25/h as an example (`impact-criteria-and-release.md` §7). The team must confirm or replace it with a cited rate.

Use **one rate for everyone** unless you can justify option D. Different "salaries" per person invite questions you can't defend.

## Step 2. Team hours (each member, Sep 17 to the defense)

| Week | Dates | Abhinav h | Shrijana h | Aakriti h | Khemraj h | Main work that week | Source |
|---|---|---|---|---|---|---|---|
| 1 | Sep 17–23 | | | | | | |
| 2 | Sep 24–30 | | | | | GPU scaling plan | |
| 3 | Oct 1–7 | | | | | Pivot after the Oct 7 meeting | |
| 4 | Oct 8–14 | | | | | ER1 | |
| 5 | Oct 15–21 | | | | | | |
| 6 | Oct 22–28 | | | | | ER2, PDF scan | |
| 7 | Oct 29–Nov 4 | | | | | | |
| 8 | Nov 5–11 | | | | | | |
| 9 | Nov 12–18 | | | | | ER3 | |
| 10 | Nov 19–25 | | | | | SAS interview, prototype pipeline | |
| 11 | Nov 26–Dec 2 | | | | | | |
| 12+ | Dec 3–21 | | | | | Lectern, P1/P2, web app, demo | |
| **Total** | | | | | | | |

**Labour cost = total hours × rate.** Add one row per person to Step 6.

## How to estimate past hours (when nothing was logged)

Count the things you can prove, then multiply by a time each, agreed by the team. Mark the row "estimated" and keep the counts as the source.

| Activity | Count from evidence | Time each (team agrees) | Hours |
|---|---|---|---|
| Papers read and summarised | number of summaries in `investigation-dossier/` or `research/summaries/` | e.g. [ ] h | |
| Outreach emails written | rows in the outreach log | e.g. [ ] min | |
| Interviews | from the recordings | recording length + preparation | |
| Meetings | calendar or chat | duration × attendees | |
| Code and docs | commits and files per person | not reliable alone; use only to cross-check | |

The work differs by person, so the hours will too. That is fine as long as each number traces back to counts.

## Step 3. Meetings and other people's time

| Meeting | Date | Our attendees | Duration | Their side (who bears the cost) |
|---|---|---|---|---|
| Professor + GA review | Oct 7 | | | Professor, GA (university) |
| SAS interview | Nov 24 | | | SAS advisor (university) |
| Students who replied (ACB, NABS) | Nov 30 | — | | Volunteers |
| Team stand-ups | | 4 | | Team |

## Step 4. Computing and services

| Resource | Usage (from logs) | Unit price | Cost | Who bears it | Source |
|---|---|---|---|---|---|
| Gemini, describing slides | Input / output tokens per run in `prototype/runs.csv` (e.g. 3 slides: 4,407 in / 5,976 out) | *(Google AI price for gemini-3.6-flash, per 1M tokens, on date ___)* | | Abhinav's Google account | runs.csv |
| Gemini, AI2D + ChartQA evaluation | `results/eval/runs.csv` | same | | same | |
| Gemini, Ask (local tests + live website) | `ask-log.csv`; Google AI console | same | | same | |
| Claude Code (Anthropic subscription) | Months used | *(plan price)* | | *(whoever pays)* | |
| Vercel hosting | Hobby plan | $0 | $0 | Vercel (free tier) | vercel.com/pricing |
| GitHub | Public repo | $0 | $0 | GitHub | |
| Google Sheets / Forms (study page) | | $0 | $0 | Google / university account | |
| Open-source tools: liblouis, poppler, pandoc, React, Vite, Python | — | $0 | $0 | Their maintainers (volunteer labour) | licences |
| Laptops, internet, university Wi-Fi and labs | | | | Members / university | |

**M4 (cost per lecture):** (input tokens × input price + output tokens × output price) ÷ slides × 50. Threshold: ≤ CAD $2 per 50-slide lecture. *(Compute once the price is filled in.)*

## Step 5. Sunk and abandoned work

| Work | Hours | Why it stopped | What it bought us |
|---|---|---|---|
| GPU scaling plan (Sep 30–Oct 7) | | Fictional startup, no real evidence (Oct 7 feedback) | Learned to start from a real problem |
| First paper reading | | | |

## Step 6. Totals and value judgment

| Category | Cost (CAD) | Who bears it |
|---|---|---|
| Team labour (4 × hours × rate) | | Students |
| Teaching team, SAS, volunteers | | University, volunteers |
| API (Gemini) | | |
| Subscriptions (Claude) | | |
| Hosting and free tools | 0 cash | Providers |
| **Total project cost** | | |

**Value vs cost (write after the totals):**
- What did the money and time buy?
- Where did we stop because the cost wasn't justified? Examples: no fine-tuning, no Nemeth math braille, no Brightspace plug-in, the website can't upload new lectures.
- Cost to run at UWindsor: cost per lecture × lectures per term with blind students, compared with SAS staff time per manual description.
