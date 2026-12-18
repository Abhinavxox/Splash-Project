# Pending design: what the requirements ask for that Lectern doesn't do yet

Started Dec 18, 2026, from the week 6 scope. **These are requirements, not features.** Each one needs a design (week 7+), a build, and a test before it can be claimed in the defense. If one can't be done in time, record a dated decision to drop it.

| ID | Requirement | Lectern today | What must be designed | Open questions | Status |
|---|---|---|---|---|---|
| PD-1 | **SAS staff as primary users**: a workflow to process, check and release material for a student | Built for a single reader; no review step | Upload a course's files → see which pages have visuals → read and correct the descriptions → release to the student | Does SAS want to edit descriptions? How do they send them today? | Designing in week 10: SAS review view (flagged slides, edit, approve) |
| PD-2 | **YouTube / lecture videos** | Not supported | Get the transcript and frames at slide changes, describe the frames, align them with the speech | Captions available? Copyright on downloading? | Prototyped (P-B, weeks 8–9): frames + captions, ~$0.08 per video hour; going into the app in week 10 |
| PD-3 | **Research papers** | Runs (PDF) but untested; the prompt is tuned for slides | A prompt and layout for figures, tables and equations in papers; skip pages that are only text | Which papers to test on? | Prototyped (P-B): figure pages only; known miss on equations in body text, fix in week 10 |
| PD-4 | **Voice tutor (R4)**: a natural, human-like voice that explains like a tutor | None; relies on the student's screen reader | Text-to-speech choice (browser voices vs a TTS service), tutor-style script, play and pause controls that work with screen readers | Does a second voice clash with the screen reader? Cost per minute? | Prototyped (P-C): Gemini TTS calm tutor, $1.17 per 50 slides; going into the app in week 10 |
| PD-5 | **Braille for embossers and the Monarch (R3)** | BRF at 32 cells; tactile PNGs | Embosser page size option (e.g. 40 cells × 25 lines); test on a real embosser and a Monarch | Access to a device? A braille reader to check? | Partly built |
| PD-6 | **Accuracy first (N1)** | AI2D 90%, ChartQA 88%, Ask 14/15 | M1 test on 20 real slides with key facts; a "check this" flag on low-confidence answers | Who writes the answer keys? | Prototyped (P-D): 9/9 planted errors caught, 0 false alarms; 100-input test bed in week 10 |
| PD-7 | **Parents and independent use** | Web app works for anyone | Plain-language mode? No accounts needed | Is school-age material in scope? | Pending |
| PD-8 | **Privacy (N2)** | Files are sent to Google Gemini | Data-flow statement; option for an on-campus model | What SAS and the privacy office will accept | Pending |
