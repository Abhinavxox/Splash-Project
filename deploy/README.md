# Deploying Lectern to Vercel

The website is a read-mostly copy of the laptop app: one Vercel project, root folder `deploy/vercel-build/`.

| Part | On Vercel | Why |
|---|---|---|
| React app | static files in `public/` | |
| Lecture list and slides | pre-built JSON in `public/data/` | formulas need pandoc, which Vercel lacks, so they are converted at build time |
| Slide images, braille file, preview, tactile images | static files in `public/files/` | made on the laptop with poppler and liblouis |
| Ask (R2) | Python function `api/ask.py`, reusing `prototype/ask.py` | needs `GEMINI_API_KEY` set in Vercel (Settings → Environment Variables, type Sensitive) |
| Accuracy check, narration (Listen), SAS review | precomputed for the example lecture, bundled as JSON and MP3 | made by `prototype/enrich.py` on the laptop; review edits stay in the visitor's browser (`/api/config` says demo) |
| Upload a PDF, paper or YouTube address, remake braille, new check or narration | `api/disabled.py` returns a plain message | needs poppler, pandoc, liblouis, ffmpeg, yt-dlp and long model calls |

AWS design for scale and costs: `docs/deployment-architecture.md`.

Limits on Ask: 20 questions per visitor per 10 minutes (per function instance), 500 characters, 6 earlier turns.

## Update the site

```bash
cd webapp && npm run build && cd ..
(cd prototype && .venv/bin/python enrich.py out/lecture2 --pages 22,23,52)   # only if checks/narration need remaking
prototype/.venv/bin/python deploy/build_vercel.py lecture2
git add deploy/vercel-build && git commit -m "Rebuild website bundle" && git push
```
Vercel deploys each push to `main`.
