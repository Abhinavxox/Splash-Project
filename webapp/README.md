# SPLASH Lecture Access (web app)

React + TypeScript front end for prototypes P1 (explain and ask, R1/R2) and P2 (braille, R3).
Design and test record: `prototypes/WEB-APP.md`.

## Run it

```bash
# 1. back end (from prototype/; needs the venv, a Gemini key in prototype/.env, pandoc, poppler, liblouis)
cd prototype && .venv/bin/python server.py --port 8000

# 2a. production: build once, then open http://127.0.0.1:8000
cd webapp && npm install && npm run build

# 2b. or development with hot reload: open http://localhost:5173 (API proxied to :8000)
cd webapp && npm run dev
```

## Check it

```bash
npm test        # 8 component tests (Vitest, Testing Library, axe-core)
npm run lint    # oxlint
npm run build   # type-check + production build
```

## Structure

| File | Role |
|---|---|
| `src/api.ts` | Typed client for `prototype/server.py` |
| `src/routes.ts` | Hash routes: `#/`, `#/lecture/<name>/<page>`, `#/lecture/<name>/braille` |
| `src/settings.ts` | Reading settings saved in the browser |
| `src/components/Library.tsx` | Lecture list and PDF upload |
| `src/components/LectureView.tsx` | Slide list, previous/next, braille tab |
| `src/components/SlideView.tsx` | One slide: overview, parts, relationships, MathML, tables, original text and image |
| `src/components/AskPanel.tsx` | R2 conversation about one slide |
| `src/components/BraillePanel.tsx` | R3 braille: make, download BRF, preview, tactile images, check |
