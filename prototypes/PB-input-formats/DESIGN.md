# P-B: different input formats

## Purpose
Test whether the Lectern pipeline (lecture PDF -> Gemini description -> accessible HTML) also works for the other file types in R5, and what each type costs in tokens and money.

## Requirement
R5 (docs/weekly-log/week-06.md): "Accept lecture PDFs, research papers, YouTube videos". Must for PDF, Should for papers and video. Done when one file of each type works end to end.

## Inputs used
- Paper: arXiv 1512.03385 (ResNet), 12 pages, `samples/resnet.pdf`.
- Math: lecture2 slide 52 (`prototype/out/lecture2/images/page-052.png`) and ResNet page 3.
- Video: YouTube LPZh9BOjkQs "Large Language Models explained briefly", 7:57, English captions. Downloaded with yt-dlp (not blocked). `samples/video/`.
- Model: `gemini-3.6-flash` (from `prototype/describe.py`). Thinking level `low` unless stated. Prompt and schema reused from `describe.py`.

## Design per format

### Research paper
```mermaid
flowchart LR
  A[PDF] --> B[Render each page at 50 dpi, white out word boxes from pdftotext -bbox]
  B --> C[Score = non-text ink % + caption lines + equation-number lines]
  C --> D[Top 3 pages]
  D --> E[Gemini: describe.PROMPT + page image + text layer]
  E --> F{has_visual?}
  F -- yes --> G[JSON + HTML]
  F -- no --> H[skip]
```
Pages with embedded raster images could not be used as the signal: `pdfimages -list` found none (figures are vector).

### YouTube video, approach A (frames + captions)
```mermaid
flowchart LR
  A[mp4 + en.vtt via yt-dlp] --> B[ffmpeg scene score > 0.1]
  B --> C[merge cuts within 5 s, evenly pick max 6]
  C --> D[Gemini: frame + captions within 12 s]
  D --> E[at mm:ss the screen shows ... + what captions miss]
```

### YouTube video, approach B (whole video to the model)
```mermaid
flowchart LR
  A[mp4 upload, or YouTube URL] --> B[Gemini: video, up to 10 timed sections]
  B --> C[at mm:ss the video shows ...]
```
Compared: media_resolution low vs default (config level and per part), thinking low vs default, and the YouTube URL.

### Math
Describe the page, then check every LaTeX string: pandoc converts it to MathML without error, braces balance, a spoken context sentence exists.

## Decisions and why
| Decision | Why |
|---|---|
| Ink heuristic to pick paper pages | Free, no API call. Weakness: page 11 (table rules) was picked and the model returned no visual. |
| Cap 3 pages / 6 frames | Keep API use small. |
| Cluster scene cuts within 5 s | The video is animated: one animation gave about 20 cuts in 3 seconds. |
| Send only captions near each frame in A | Full transcript adds tokens; the captions are only context. |
| thinking_level low | Default thinking added 2223-3020 thinking tokens and both runs returned 10 sections (quality not compared). |
| Same prompt as PDF path | Keeps ERQ rules (no visual analogies, read labels exactly). |

## Measured numbers
Source: `metrics.jsonl` (one row per API call, usage_metadata), `costs.json`. Tokens are input / output (+ thinking).

| Item | Input | Output+think | Seconds | File |
|---|---|---|---|---|
| Paper page 6 | 3022 | 1319 | 7.2 | metrics.jsonl |
| Paper page 8 | 3057 | 881 | 4.4 | metrics.jsonl |
| Paper page 11 (no visual) | 3368 | 42 | 5.3 | metrics.jsonl |
| Math slide 52 | 1388 | 463 | 6.0 | metrics.jsonl |
| ResNet page 3 (math missed) | 1390 | 73 | 1.7 | metrics.jsonl |
| Video A, 6 frames total | 7916 | 1161 | 16.6 incl. 1.5 s scene detection | metrics.jsonl |
| Video B, config res low, think low | 31603 | 986 | 9.9 | metrics.jsonl |
| Video B, config res default, think low | 31603 | 1327 | 12.8 | metrics.jsonl |
| Video B, res low, think default | 31603 | 1183+2223 | 15.4 | metrics.jsonl |
| Video B, res default, think default | 31603 | 1298+3020 | 20.7 | metrics.jsonl |
| Video B, per-part LOW, think low | 31603 | 1023 | 10.0 | metrics.jsonl |
| Video B, per-part HIGH, think low | 126049 | 1455 | 19.9 | metrics.jsonl |
| Video B, YouTube URL, think low | 43543 | 940 | 11.4 | metrics.jsonl |

Findings:
- Video B tokens per minute of video: 3971 at low, 15840 at per-part high, 5472 via YouTube URL. Of the 31603 tokens, 31482 were VIDEO and 121 TEXT. That is 66 tokens per second, below the roughly 100 per second stated in Google's video docs (read 2026-12-18, ai.google.dev/gemini-api/docs/video-understanding); we did not find out why.
- The config-level `media_resolution` setting (low or default) did not change input tokens. Only the per-part setting did (low 31603, high 126049).
- Approach A: 995 input tokens per minute at the capped 6 frames; each frame call was 1295-1340 input tokens.

## Cost
Price source: https://ai.google.dev/gemini-api/docs/pricing, read 2026-12-18, `gemini-3.6-flash` paid tier, per 1M tokens: input $0.75 and output (including thinking) $3.75 through 2026-12-31; $1.50 and $7.50 from 2027-01-01. The page calls this "our previous generation Flash model"; we did not check whether a newer model is better for this job. No separate audio or video price was listed in the text we read. Cost = input x price_in + (output + thinking) x price_out. Hour figures are linear projections from one 7:57 video; A assumes the same frame density (about 45 frames per hour), which was not run.

| Item | Intro (to 2026-12-31) | Standard (from 2027-01-01) |
|---|---|---|
| PDF page with figures (avg of 3, 3149 in / 747 out) | $0.0052 | $0.0103 |
| Paper, the 3 pages we sent | $0.0155 | $0.0310 |
| Full paper (12 pages) | not confirmed (only 3 pages run) | not confirmed |
| Video A per minute | $0.0013 | $0.0026 |
| Video A, 1 hour (projection) | $0.078 | $0.155 |
| Video B low res, think low, per minute | $0.0034 | $0.0069 |
| Video B low res, think low, 1 hour | $0.21 | $0.41 |
| Video B default think, 1 hour | $0.30 | $0.60 |
| Video B per-part high, 1 hour | $0.75 | $1.51 |
| Video B YouTube URL, 1 hour | $0.27 | $0.55 |

Per-run detail: `costs.json`.

## Risks
- No captions: approach A then has no speech text; B hears the audio itself. Not tested.
- Long videos: B on a 1-hour video is about 238,000 input tokens projected (3971 x 60), single call; context limit not checked. 10 sections for 8 minutes is coarse; section count would need scaling.
- Dense text and equations: ResNet page 3 had Eqn.(1) and (2) in its text, but the model returned has_visual=false and no math. The "text only" rule in the prompt drops equations in prose.
- Heuristic false positive (page 11) and unknown false negatives (pages not scored high were never described).
- Scene detection: frames capture where visuals change, not whether the narration refers to them; A showed 6 frames for 17 scene clusters.
- Price changes on 2027-01-01 (doubles).
- YouTube download relies on yt-dlp, which warned about a missing JavaScript runtime; it worked here but may break.

## What it proves and does not
Proves: one paper, one math slide and one captioned video can each go through the pipeline and produce structured descriptions that render as HTML/PDF (`outputs.html`, `outputs.pdf`), and the token use per page and per minute was measured.
Does not prove: the descriptions are correct (not checked against the source; that is the accuracy prototype), that they help blind students (no user testing), that results hold for other papers, longer videos or videos without captions, or that A and B give equal quality (only compared by reading a few sections). One run per setting, so timing differences are not statistically meaningful.
