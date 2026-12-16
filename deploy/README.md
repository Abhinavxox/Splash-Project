# Deploying Lectern to Vercel

The website is a read-mostly copy of the laptop app: one Vercel project, root folder `deploy/vercel-build/`.

| Part | On Vercel | Why |
|---|---|---|
| React app | static files in `public/` | |
| Lecture list and slides | pre-built JSON in `public/data/` | formulas need pandoc, which Vercel lacks, so they are converted at build time |
| Slide images, braille file, preview, tactile images | static files in `public/files/` | made on the laptop with poppler and liblouis |
| Ask (R2) | Python function `api/ask.py`, reusing `prototype/ask.py` | needs `GEMINI_API_KEY` set in Vercel (Settings → Environment Variables, type Sensitive) |
| Upload a PDF, remake braille | `api/disabled.py` returns a plain message | needs poppler, pandoc, liblouis |

Limits on Ask: 20 questions per visitor per 10 minutes (per function instance), 500 characters, 6 earlier turns.

## Update the site

```bash
cd webapp && npm run build && cd ..
prototype/.venv/bin/python deploy/build_vercel.py lecture2
git add deploy/vercel-build && git commit -m "Rebuild website bundle" && git push
```
Vercel deploys each push to `main`.
