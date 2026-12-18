# Lectern: web app for P1 and P2

Name: **Lectern** (Dec 16, 2026; the team project is still SPLASH).

Owner: Abhinav Pandey. Built Dec 16, 2026. Code: `webapp/` (React 19, TypeScript, Vite) and `prototype/server.py` (Python JSON API).

## Week 10 update (Dec 18, 2026): the prototypes are now in the app

| Added | What | Code |
|---|---|---|
| Accuracy check (from P-D) | After describing, each description is split into claims and each claim is judged against the slide by a separate model call; wrong claims get up to 2 rewrite rounds; what is still unconfirmed sets `needs_human_check`. Report per slide in `checks/page-NNN.json`. Badge: "Checked: n claims, all supported" or "Needs a person to check", report on demand | `prototype/check.py`, `webapp/.../CheckBadge.tsx` |
| Listen (from P-C) | Optional narration: play/pause, previous/next line, speed 0.75x to 3x, transcript, never autoplays, no live region. Script rule fixed: only positions and facts stated in the description, no comparisons; every line is checked (word check, then model check) and rewritten; a line that still fails is dropped and the slide flagged. Speech `gemini-3.8-flash-tts`, cached by text | `prototype/narrate.py`, `ListenPanel.tsx` |
| Research papers (from P-B) | Upload kind "Research paper": only pages with captions, equations or non-text ink are described. Fix: equations in body text now qualify a page, the paper prompt says they are math, and a numbered equation with no formula in the description flags the slide | `prototype/inputs.py`, `describe.EXTRA` |
| YouTube (from P-B) | Paste an address: yt-dlp video and English captions, ffmpeg scene changes, up to 12 frames, each described with the captions around it; the result is a normal lecture ("At 4:37") | `prototype/inputs.py` |
| SAS review (PD-1) | Review page lists slides that need a person (or all slides), shows why, lets staff edit overview, parts and relationships, and approve. Original text kept in `review/`. No login yet | `prototype/review.py`, `ReviewView.tsx` |
| API | `POST .../check`, `.../narrate`, `.../review`, `GET /api/review`, `GET /api/config`, `POST /api/upload?kind=paper`, `POST /api/upload-url`; audio served with range requests | `prototype/server.py` |

Vercel copy: precomputed checks, narration and review list for the example lecture; Ask is live; everything that needs poppler, ffmpeg or long model calls is off with a plain message. Details and AWS design: `docs/deployment-architecture.md`.

### Week 10 tests

| Level | Result |
|---|---|
| Python `python -m unittest discover -s tests` in `prototype/` (new: check, narrate, inputs, review, new endpoints; fake model, no network) | 80 / 80 (was 44) |
| `npm test` (new: badge, Listen no-autoplay and speed, review view, upload kinds, demo mode, routes, axe) | 36 / 36 (was 12) |
| `npm run lint`, `tsc -b`, `npm run build` | Clean |
| axe-core in Chrome, WCAG 2.0/2.1 A and AA plus best practices, details opened: library, settings, help, review list, review editor, Explain, Ask, Listen, braille (demo build) | 0 violations on all 9; 0 on 5 screens in high contrast |
| Live model, lecture2 slides 22, 23, 52 | 57 claims, all supported, 0 flagged; 25 narration lines, 0 wrong on first pass (the old prompt added position words); 326.7 s audio. Audio plays in Chrome |
| Live YouTube (LPZh9BOjkQs, 3 frames) | Works end to end; frame at 4:37 was left flagged after 2 rewrite rounds (token labels), shown in `WEEK10-screens/05-...` |
| Screen reader, blind or low vision users | **Not done** |

### Week 10 limits
- Review has no login or "who approved". On Vercel, edits stay in the browser.
- The check uses the same model family that wrote the description; accuracy on a larger set is not measured (the test bed is another task).
- The YouTube step needs captions to work well; yt-dlp was rate limited on captions once and the video was still used. Frames without captions were not tested. Paper upload was tested only on page selection (unit tests), not a live full paper run.
- Narration voice and speed were never tried by a blind listener. Review edits do not edit formulas or tables.
- Check and narration cost about $0.09 per slide together at the 2026 price; see the deployment document.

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

- The full app runs on one machine (127.0.0.1). A read-mostly demo is hosted on Vercel.
- Uploading a PDF calls the Gemini API and costs money; the price is not set yet (M4).
- Automated accessibility checks find only part of the problems; a screen reader walk-through and real users are still needed.
