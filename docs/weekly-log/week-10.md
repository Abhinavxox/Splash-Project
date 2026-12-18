# Week 10: Lectern complete, deployment, test bed, user test plan

## Your words (verbatim)
> and then the final thigns deploying this as a backend if in vercel itself we can do but mention aws there. and then veercel app that support everything creating a ui and all all take thorugh week 10 ... and we can pass this to test to people too right and we willc reate an accuracy test bed of our own f 100 inptus and get eha ccuracy number too on eahnd then finally for all of this costs would be there.

## Summary
The four prototypes went into the product. Lectern now has, per slide: Explain, Ask, **Listen** (optional calm narration), **Braille**, an **accuracy badge** with the check report, and an **SAS review** screen (flagged slides, edit, approve). Uploads take a lecture PDF, a research paper, or a YouTube link. The live Vercel site shows every feature on the example lecture; uploads run on a laptop. AWS was designed and costed for scale. We built a 100-item accuracy test bed and wrote the user test plan.

## What we did

| Work | Evidence |
|---|---|
| Accuracy check in the pipeline (`check.py`): every claim checked against the slide, fixed, rechecked, flagged | prototype/check.py, tests/test_check.py |
| Narration (`narrate.py`): script may only use facts and positions in the checked description; every line checked | prototype/narrate.py, tests/test_narrate.py |
| Inputs (`inputs.py`): paper pages with figures or equations (fixes the week 8–9 miss), YouTube frames + captions | prototype/inputs.py, tests/test_inputs.py |
| SAS review (`review.py`, Review page) | prototype/review.py, webapp ReviewView |
| Web app: Listen, badge, Review, upload by PDF/paper/URL; design pass | webapp/src, prototypes/WEB-APP.md, prototypes/WEEK10-screens/ |
| Tests: Python 80/80, web 36/36, axe-core 0 violations on 9 screens (+5 high contrast) | prototypes/WEB-APP.md |
| Example lecture: 57 claims, all supported, none flagged; 25 narration lines, 0 wrong | deploy/vercel-build |
| Live YouTube run: worked end to end; one frame left flagged after 2 rounds (the review screen shows it) | prototypes/WEEK10-screens/05-review-flagged-slide-and-editor.png |
| Deployment: Vercel now, AWS design with cost | docs/deployment-architecture.md |
| 100-item test bed (diagrams, charts, equations, our slides), rule grading + independent critic | prototypes/testbed/ |
| User test plan | docs/user-test-plan.md |

## Cost (per 50-slide lecture, Google price read Dec 18, 2026)
| | To Dec 31, 2026 | From Jan 1, 2027 |
|---|---|---|
| Describe + check | $2.76–2.85 | $5.51–5.69 |
| Describe + check + narration | $4.88–4.97 | $9.76–9.94 |
At 500 lectures a month, Gemini is $1,379–2,486 (2026 price) and AWS compute about $4; the model is over 99% of the cost. AWS compute time is assumed, not measured.

## Critic notes
1. Still no blind user or SAS staff has used it. The user test plan is written, not run.
2. The checker is the same model family as the writer; the test bed's independent critic and human hand-check address this.
3. Review has no login, so it cannot record who approved a slide.
4. Uploads don't run on Vercel; say "the live site shows the example; uploads run on our server" in the demo.
5. AWS is designed and costed, not built.

## Roles (to confirm)
| Member | Week 10 |
|---|---|
| Abhinav | |
| Shrijana | |
| Aakriti | |
| Khemraj | |

## Checklist items moved
- P2-21, P2-22, P4-08 (working release does what we claim): Partial, stronger: every scope item is in the product; uploads local only.
- P1-13 (quality criteria and evidence): test bed + user test plan.
- P4-11, P1-23 (cost): full per-lecture and monthly cost with AWS.
