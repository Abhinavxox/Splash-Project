# Lectern: web app for P1 and P2

Name: **Lectern** (Dec 16, 2026; the team project is still SPLASH).

Owner: Abhinav Pandey. Built Dec 16, 2026. Code: `webapp/` (React 19, TypeScript, Vite) and `prototype/server.py` (Python JSON API).

## Why a web app

P1 and P2 worked from the command line, and P1's output was a static HTML file. A student cannot upload a lecture, keep a conversation about a slide, or get braille without a terminal. The app puts the same tested code (`describe.py`, `ask.py`, `braille.py`) behind one accessible interface. It does **not** change what the prototypes do, so the P1 and P2 test results still apply.

## What it does

| Screen | Features | Requirement |
|---|---|---|
| Library | List of processed lectures; upload a PDF to process it (runs `run.py`) | Release item 1 (any PDF) |
| Slide | Overview → parts → how parts relate → formulas (MathML + LaTeX) → real tables; slide text and original image on request; previous/next | R1 |
| Ask (on every slide) | A conversation: each answer is announced, kept as a list, and sent back as history so follow-ups like "how was that calculated?" work | R2 |
| Braille | Make braille at 32 (Monarch), 40 or 20 cells; download BRF; braille preview; tactile images; back-translation check | R3 |
| Reading settings | Detail (full or brief), text size up to 200%, high contrast (yellow on black), show or hide slide text and images; saved in the browser | ERQ10 |

## Navigation: one job per screen

To avoid cognitive overload, the app never shows everything at once.

- **Top bar:** Lectures · Settings · Help. Settings is its own page, not a pop-up.
- **Lecture bar:** Explain (what the slide teaches) · Ask (questions about this slide) · Braille (the whole lecture). Each has its own address, so it can be bookmarked or opened in a new tab.
- Explain and Ask share the slide list and previous/next; the Ask screen starts with a one-line recap of the slide. A conversation is kept when switching between Explain and Ask, and the slide list shows "· 2 asked".
- Help explains the three tools and screen reader keys in plain words.

## Examples and onboarding

- **Welcome guide** on first visit: four numbered steps (open, Explain, Ask, Braille) and a "Try the example lecture" button that opens slide 23. Focus moves to its heading. It is remembered in the browser; Help has "Show the welcome guide again".
- **Example lecture** (CS231n lecture 2, slides 22, 23, 52) is marked "Example" and listed first.
- **Ready-made questions** on the Ask screen, asked with one click. For the example lecture they come from the P1 test set; the third one on each slide is deliberately not on the slide, to show that Lectern says so. Other lectures get three general questions.

## Accessibility design

- Landmarks (header, nav "Slides", main, footer) and a skip link.
- One `h2` per slide; when the student picks another slide, focus moves to its heading so the screen reader starts reading it.
- The current slide is marked with `aria-current="page"` and the visible word "(current)", not colour alone.
- Ask answers go to a polite live region once, and stay readable as a list.
- Errors use `role="alert"` and plain words.
- Real `<table>` with row and column headers; MathML from pandoc.
- Visible 4 px focus ring; buttons at least 44 px tall; layout becomes one column on narrow screens and at large text sizes.
- Plain design: one reading column, thin dividers, one accent colour, no boxes or decoration. Light, dark (follows the system) and high-contrast themes.

## Tests (Dec 16, 2026)

| Level | What | Result |
|---|---|---|
| API (Python) | `tests/test_server.py`: lecture list, slide data with MathML, ask with history, plain-word errors, braille make and download, bad widths, path escapes, upload checks | 11 / 11 |
| Whole back end | `python3 -m unittest discover -s tests` in `prototype/` | **44 / 44** |
| Components | `npm test` in `webapp/`: routing (incl. round trip), full vs brief detail, focus on navigation, ask history sent, empty question, server error, axe-core structure rules | **12 / 12** |
| Static checks | `npm run lint` (oxlint), `npm run build` (TypeScript) | Clean |
| Accessibility scan, live app | axe-core 4.14 in the browser, WCAG 2.0/2.1 A and AA plus best practices, all `<details>` opened: library, settings, help, slide 23 (Explain), slide 23 (Ask), braille | **0 violations** on all 6 |
| High contrast | same 6 screens with high contrast on | **0 violations** |
| End to end, live model | Slide 23: "What is the top left value of the difference grid?" → 46; then "How was that number calculated?" → \|56 − 10\| = 46 (used the first answer) | Pass |
| Screen reader | VoiceOver / NVDA walk-through | **Not done** |
| Blind or low vision users | | **Not done: 0** |

### Bugs found while testing the app

| Bug | Fix |
|---|---|
| On narrow screens the slide list stayed "sticky" and covered the slide | Sticky only in the two-column layout |
| Lecture titles were raw URLs or wrongly capitalised ("Cs231n") | Clean names on the server; no forced capitals |
| Component tests leaked between tests | Cleanup after each test |
| Lint: state reset inside an effect; mixed exports | Remount per lecture with `key`; routes moved to `routes.ts` |

## Limits

- Runs on one machine (127.0.0.1). Not hosted.
- Uploading a PDF calls the Gemini API and costs money; the price is not set yet (M4).
- Automated accessibility checks find only part of the problems; a screen reader walk-through and real users are still needed.
