# Decisions log

## October 7. Move away from the GPU scaling project

Decision. Stop working on the GPU scaling plan for a fictional startup.
Options. Keep it with a narrower scope and a real stakeholder, or find a new problem.
Evidence. Feedback from the professor and GA that we could not show real evidence, the scope mixed business, DevOps and model optimization, and optimization was too big for the time left.
Would change if. We found a real team with real traffic willing to work with us.

## October 10 to 18. Look at other problems during reading week

Decision. Compare other ideas before committing.
Options. A narrower GPU project, border wait times, bus arrival predictions, flaky tests, a food bank system, accessible course material.
Evidence. Most ideas were already solved by existing apps such as Google Maps, the Transit app and Umo.

## October 24 and 25. Work on accessible lecture slides

Decision. Focus on lecture slides that screen reader users cannot understand.
Evidence. A real Stanford lecture gave a screen reader almost nothing from formula, table and diagram slides. Existing tools solve pieces separately and mostly for papers or charts.
Would change if. Adobe or other tools turn out to handle slides well in our own test.

## October 25. Do not build braille output

Decision. Leave braille translation to existing tools.
Evidence. Liblouis and MathCAT already produce braille from structured content.

## October 25. Use HTML as the main output instead of tagged PDF

Decision. Produce accessible HTML first.
Evidence. When our prototype exported a tagged PDF, headings and tables kept their tags but formulas lost their meaning.
Would change if. The accessibility office requires PDF and we find a way to keep math tags.

## December 16. Build follow-up questions (R2) into prototype 1

Decision. Add an "Ask about this slide" box to the accessible page, answered by `prototype/ask.py` from that slide's image and description only.
Options. Leave R2 as a stretch goal (as in the Nov 26 release plan), answer from general knowledge, or answer from the slide only.
Evidence. R2 came from ER03 and the student leader's reply. Test on Dec 16 (`prototypes/P1-explain-and-ask/TEST-REPORT.md`): 14 of 15 correct, and 3 of 3 questions whose answer was not on the slide were refused instead of made up.
Would change if. Blind students in the January study prefer answers that use outside knowledge, or the refusals block them too often.

## December 16. Fix two answer problems found in testing

Decision. Tell the model to leave out colour unless it carries meaning, and to allow inferences the slide's own description already states.
Evidence. One answer mentioned "a purple box" with no meaning (breaks ERQ2). One answer refused a rule the description already gave.
Would change if. The re-test shows more made-up answers after the change.

## December 16. Revisit braille output (R3) as prototype 2

Decision. Reopen the Oct 25 decision "Do not build braille output". Build a minimal braille file with liblouis as prototype 2, as a test of R3, not a feature promise.
Evidence. R3 was added in ER03. We still have no braille display user to confirm it, so P2 tests feasibility only.
Would change if. Braille users tell us their screen reader's braille (for example NVDA with MathCAT) is already enough.

## December 16. Keep the fixed follow-up prompt

Decision. Keep the new ask prompt (no styling colours, allowed inferences). Same 14 of 15 score, and no answer mentioned colour.
Evidence. Re-test in `prototypes/P1-explain-and-ask/TEST-REPORT.md` section 7. The colour problem also comes from the slide description, so the describe prompt needs the same fix and a new accuracy run.
Would change if. The re-run of `evaluate.py` after a describe-prompt fix scores lower than 90% / 88%.

## December 16. Build braille output (R3) as a feasibility prototype

Decision. Build `prototype/braille.py`: liblouis UEB grade 2 BRF files (32 cells, for the APH Monarch), a Unicode preview, tactile PNGs for the Monarch's Tactile Viewer, and an automatic back-translation check.
Options. Rely only on the screen reader's braille from the HTML (Oct 25 decision), build our own translator, or use liblouis.
Evidence. Back-translation kept 136 of 136 numbers and 719 of 720 words on 3 slides. The check found a real tool-chain bug (LaTeX backslashes eaten) on its first run, now fixed and tested. APH lists BRF and PNG among the files the Monarch opens.
Would change if. A braille reader finds the BRF hard to read, or braille users say the screen reader's braille from the HTML is enough.

## December 16. Put P1 and P2 behind one accessible web app

Decision. Build a React web app (`webapp/`) with a small Python API (`prototype/server.py`) that reuses the tested prototype code, and make follow-up questions a real conversation (earlier answers are sent as history).
Options. Keep the static HTML page and the command line, or build an app.
Evidence. Students could not upload, keep a conversation, or get braille without a terminal. After building: axe-core found 0 WCAG A/AA violations on all pages, including high contrast; 44 back-end and 8 front-end tests pass; a two-step conversation worked with the live model.
Would change if. A screen reader walk-through or blind users find the app harder to use than the plain HTML page.
