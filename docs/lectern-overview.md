# Lectern: one-page overview

Lectern is the SPLASH team's prototype. It helps blind and low vision university students understand the diagrams, charts and formulas in lecture slides.

## 1. Method

- **Spiral model with prototypes.** We build in small loops. Each loop has four steps:
  1. Set a goal.
  2. Name the biggest risk.
  3. Build and test.
  4. Write down the decision in `docs/decisions-log.md`.
- **Two prototypes so far:**
  - P1 Explain and Ask (R1, R2).
  - P2 Braille (R3).
- **Each prototype has:**
  - a design file (`prototypes/*/DESIGN.md`)
  - a test report (`TEST-REPORT.md`)
  - automated tests

## 2. Input and output

| Input | Output |
|---|---|
| A lecture as a PDF | One accessible page per slide: overview, parts, how the parts relate, formulas (MathML), tables |
| A question about one slide | A short answer based only on that slide. If the slide doesn't show it, the answer says so |
| A processed lecture | A braille file (BRF, UEB grade 2, 32 cells per line for the APH Monarch), a braille preview, tactile images |

Not supported yet: PowerPoint files (export them to PDF first), videos, web links.

## 3. Features

- **Explain:** each slide in words, from a short overview to full detail. Students can choose Brief or Full.
- **Ask:** a conversation about one slide. Follow-up questions use the earlier answers.
- **Braille:** a download for braille displays, the Monarch and embossers. The braille is checked by translating it back to print.
- **Reading settings:** text up to 200%, high contrast, slide text and image on or off.
- **Works with screen readers:** headings, landmarks, a skip link, announced answers. It is used with the student's own screen reader (VoiceOver, NVDA, JAWS).

## 4. Engineering practice

- **Version control:** Git and GitHub, small commits with clear messages.
- **Requirements:** each feature maps to R1, R2 or R3.
- **Testing:**
  - 44 back-end unit tests (Python unittest)
  - 9 front-end tests (Vitest)
  - accessibility scans with axe-core: 0 problems on all screens
  - live acceptance test of Ask: 14 of 15 correct
  - braille back-translation check: 136 of 136 numbers survived
- **Bugs:** each bug found in testing is written down with its fix.
- **Honest limits:** no blind users have tested Lectern yet, and no braille reader has checked the braille.

## 5. Languages and tools

| Part | Language / tool |
|---|---|
| Processing pipeline | Python 3 |
| Slide images and text | poppler (`pdftoppm`, `pdftotext`) |
| Slide descriptions and answers | Google Gemini (vision model) through `google-genai` |
| Formulas | LaTeX to MathML with pandoc |
| Braille | liblouis (UEB grade 2), Pillow for the tactile images |
| Web app | React 19 + TypeScript, built with Vite |
| Back end (laptop) | Python standard-library HTTP server (`prototype/server.py`) |
| Website | Vercel: static site and one Python function for Ask |

## 6. System design

```
PDF ──► run.py ──► images + slide text ──► describe.py (Gemini) ──► descriptions (JSON)
                                                                      │
                     ┌────────────────────────────────────────────────┤
                     ▼                         ▼                      ▼
              server.py (API)            ask.py (Gemini)        braille.py (liblouis)
                     │                         │                      │
                     └──────────► React app (Lectern) ◄───────────────┘
                                 Explain · Ask · Braille
```

- **Describe once, reuse many times:** each slide is described one time and saved as JSON. Explain, Ask and Braille all read that file.
- **Ask stays on the slide:** the model gets only that slide's image and its description.
- **Website vs laptop:** the website has the lectures already processed, plus live Ask. Uploading new PDFs and remaking braille need the laptop version.
