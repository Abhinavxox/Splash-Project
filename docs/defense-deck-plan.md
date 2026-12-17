# Defense deck plan (slide by slide)

Deck: https://claude.ai/artifact/A7Tsri53bwrARTtcuMvyGB (private to Abhinav until shared). Values in [brackets] must be replaced with real numbers before the defense, or the slide is cut.

| # | Slide | Says | Evidence file | Presenter notes |
|---|---|---|---|---|
| 1 | cover | Lectern |  | Presenter: Abhinav. 0:00–1:00. Introduce the team and say the problem in one sentence (next slide). Live site: lectern-abhinavxoxs-projects.vercel.app. Repo: github.com/Abhinavxox/Splash-Project. |
| 2 | problem | A screen reader says “image”. The lesson is in the image. | Source: our PDF scan, Oct 2026 (research/evidence-register.md) | Presenter: Aakriti (point 1). Numbers come from our own scan of 27 public lecture PDFs. Say clearly: these are public CS lectures, not yet UWindsor files — the UWindsor scan is in progress. |
| 3 | fivew | For whom, and what goes wrong | Source: docs/system-analysis.md §1 | Presenter: Aakriti. Problem before solution — this is the order the ER1 feedback asked for. |
| 4 | evidence | Evidence we have, and what we don’t | Source: research/evidence-register.md, docs/splash-guide-gap-audit.md | Presenter: Aakriti. Be honest: this slide protects us in Q&A. Do not quote outreach counts that have no file behind them. |
| 5 | sysmap | Where the meaning is lost | Source: docs/system-analysis.md §2 | Presenter: Abhinav (point 2). The meaning is never written as text at the source and nothing adds it automatically. SAS does it by hand per request. Lectern acts exactly there. |
| 6 | roles | The four roles | Source: docs/system-analysis.md §3 | Presenter: Abhinav. Student-first was a logged decision. SAS review before release is a scaling option, not built. |
| 7 | whynot | Parts exist. The hard part is accuracy on technical visuals. | Source: docs/system-analysis.md §4 | Presenter: Abhinav. Don't claim "nobody has done this". The guide warns that wrapping an existing AI isn't enough — our value is the engineering around the model and the tests. |
| 8 | history | We dropped our first idea | Source: docs/decisions-log.md | Presenter: Khemraj. This is the "consequences of corrective action" story. Keep it short: what changed and why. |
| 9 | method | Spiral loops: goal, risk, build and test, decision | Source: prototypes/README.md, docs/decisions-log.md | Presenter: Khemraj (point 4). Admit the gap: step 4 decisions were not written for the early loops; we fixed that on Dec 16. |
| 10 | reqs | Three requirements, three features | Live: lectern-abhinavxoxs-projects.vercel.app | Presenter: Abhinav (point 3). Requirements came from the SAS interview and literature. Then switch to the live demo. |
| 11 | arch | One pipeline, one web app | Source: docs/system-analysis.md §5 (UML diagrams) | Presenter: Abhinav. Full UML (use case, component, sequence, class, deployment, activity) is in the project pack; show only if asked. |
| 12 | demo | Slide 23, with VoiceOver on. |  | Presenter: Abhinav. Script in docs/team-work-packs-MOCKUP.md. 1) Welcome → example lecture. 2) Slide 23 Explain. 3) Ask chip "How is each cell of the third grid computed?". 4) Off-slide chip → "The slide does not show that". 5) Braille tab → download BRF. 6) If time: laptop upload of a new PDF. |
| 13 | ask | 14 of 15 answers correct against answer keys | Source: prototypes/P1-explain-and-ask/TEST-REPORT.md · graded by one member, second grader pending | Presenter: Abhinav. Say plainly: AI graded by us, not by users. |
| 14 | braille | Every number survived the round trip | Source: prototypes/P2-braille/TEST-REPORT.md · no braille reader has checked it yet | Presenter: Abhinav. Limits: math is letter-by-letter LaTeX, not Nemeth/UEB technical; tactile images still contain print. |
| 15 | quality | How we know it works | Source: prototypes/WEB-APP.md, results/eval/ | Presenter: Khemraj (point 4). If the VoiceOver walk-through is done before Monday, change the last row. |
| 16 | impact | One measure met. The one that matters most is open. | Source: docs/impact-criteria-and-release.md | Presenter: Khemraj (point 6). Update from results/summary.md when Aakriti and Shrijana fill it. Never round "not measured" up. |
| 17 | costs | Everything costs something, even “free” | Source: docs/resource-and-cost-register.md (team fills in) | Presenter: Khemraj. Rate decision first (min wage / GA rate / Job Bank junior dev). Do not present until the brackets are filled with real numbers. |
| 18 | scale | What it would take | Source: docs/team-work-packs-MOCKUP.md (Khemraj) | Presenter: Khemraj. These are conditions, not claims. Privacy is the biggest blocker. |
| 19 | limits | What we can’t claim yet | Source: docs/splash-guide-gap-audit.md | Presenter: Aakriti (point 7). Saying this ourselves is stronger than being asked. |
| 20 | rubric | Our rubric vs the course rubric | Source: docs/team-rubric.md (Aakriti, to write) | Presenter: Aakriti. Fill from the team rubric. Keep only if it is real by Monday. |
| 21 | ai | How we used AI | Source: docs/ai-use-disclosure.md | Any member. Each member confirms their own row in the disclosure file before the defense. |
| 22 | close | A student shouldn’t have to wait for someone to describe the lecture. |  | Abhinav closes. Hand to Q&A; each owner answers their point. |
