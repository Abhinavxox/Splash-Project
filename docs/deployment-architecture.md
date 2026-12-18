# Lectern deployment architecture

Written Dec 18, 2026 (week 10).

## 1. What runs on Vercel now

Live site: https://lectern-abhinavxoxs-projects.vercel.app. One Vercel project, root `deploy/vercel-build/` (made by `deploy/build_vercel.py`). Vercel redeploys on each push to `main`.

| Feature | On Vercel | How |
|---|---|---|
| Explain, Ask, Listen, accuracy badge and report, Review, Braille download | Works, for the example lecture (CS231n lecture 2, slides 22, 23, 52) | Results made on a laptop are bundled as static files: `public/data/*.json` (descriptions, MathML, check reports, narration transcripts, review list) and `public/files/` (slide images, braille, narration MP3) |
| Live Ask | Works | Python function `api/ask.py`, `GEMINI_API_KEY` as a Sensitive environment variable; 20 questions per visitor per 10 minutes |
| Review edits and approval | Works in this browser only | `/api/config` says "demo"; edits are kept in localStorage, not on a server |
| New checks, new narration, new braille | Off, plain message | Need long model calls (see below) |
| Upload a PDF, a research paper, a YouTube address | Off, plain message | Need poppler, pandoc, liblouis, ffmpeg, yt-dlp, which Vercel functions do not have |

Why a check or narration function was not added to Vercel: measured time is 17 to 30 s for one slide's check (`prototype/out/lecture2/checks/*.json`, 3 slides, `seconds` field) and about 35 s of speech generation per slide (P-C, 9 clips in sequence). Vercel's function time limit depends on plan and settings; we did not confirm the limit for this project, so we did not rely on it. A video or paper job runs minutes, not seconds. These belong in a worker (section 2).

The same code runs on a laptop: `prototype/server.py` serves everything (full mode) with the tools installed.

## 2. AWS design for scale (not built)

```mermaid
flowchart LR
  U[Student or SAS staff browser] --> CF[CloudFront]
  CF --> S3W[S3: React app]
  CF --> API[API Gateway + Lambda: list, read, ask, review, presigned upload]
  U -- presigned PUT --> S3U[S3: uploads]
  API --> DDB[(DynamoDB: lectures, jobs, reviews)]
  S3U -- event --> SQS[SQS: job queue]
  SQS --> W[ECS Fargate worker container: poppler, liblouis, pandoc, ffmpeg, yt-dlp]
  W --> G[Gemini API: describe, check, script, speech]
  W --> S3R[S3: images, braille, narration audio]
  W --> DDB
  CF --> S3R
  API --> G
```

- **S3** holds the app, uploads, and results (images, BRF, audio). Uploads go straight from the browser with a presigned URL, so files do not pass through a function.
- **SQS + Fargate workers** run `run.py`, `check.py`, `narrate.py`, `inputs.py` unchanged in one container image that has the command-line tools. A queue lets many lectures process at once and retry. Lambda container images (up to 15 minutes) would also work for short jobs; Fargate was chosen because a video or a long lecture can exceed that. The time limit and image size limit of Lambda were not re-checked for this document.
- **DynamoDB** keeps a job record (status, pages done), the review state (the files `review/page-NNN.json` today) and the per-slide check flag. RDS is the alternative if SAS needs reports across many courses.
- **CloudFront** serves the app and audio. Audio needs range requests (Safari); CloudFront supports them but we did not test it.
- Not designed yet: user accounts and login for SAS staff, which the review needs before it can say who approved a slide; data-flow approval for privacy (PD-8).

## 3. Cost

### Model cost per lecture (from our own measurements)

Prices: Google Gemini `gemini-3.6-flash` $0.75 per 1M input / $3.75 per 1M output tokens through 2026-12-31, doubling on 2027-01-01; `gemini-3.8-flash-tts` $0.50 text in / $9 audio out per 1M, doubling in 2027. Source: https://aistudio.google.com/docs/pricing, read 2026-12-18 (see `docs/weekly-log/week-08-09.md`).

| Step | Measured on lecture2 (3 slides) | Cost per slide, to 2026-12-31 | From 2027-01-01 |
|---|---|---|---|
| Describe (week 8-9, P-A, `runs.csv`) | 1,469 to 1,493 in / 1,521 to 1,992 out tokens per page | $0.0068 to $0.0086 | $0.0137 to $0.0171 |
| Accuracy check (`checks/*.json`) | 79,073 in / 22,864 out total, 57 claims, 0 flagged | $0.0483 | $0.0967 |
| Narration script and line check | 17,515 in / 10,763 out total | $0.0178 | $0.0357 |
| Speech | 731 text / 8,181 audio tokens total, 326.7 s audio | $0.0247 | $0.0493 |

Our computation: tokens / 1,000,000 x price. Output tokens include thinking. These checks ran at the model's default thinking level; a lower level might be cheaper, not tested. Only 3 slides, one run each, so these are small-sample numbers. A fix round (rewrite) adds cost: P-D measured $0.163 per slide for a description with errors.

Per 50-slide lecture, every slide described and checked, narration for every slide (an upper bound; narration is optional):

| | To 2026-12-31 | From 2027-01-01 |
|---|---|---|
| Describe + check + narration | $4.88 to $4.97 | $9.76 to $9.94 |
| Describe + check only | $2.76 to $2.85 | $5.51 to $5.69 |

### AWS infrastructure (list prices)

Read 2026-12-18 from the AWS pricing pages. The pages' tables did not load in our fetch tool, so rates come from the pages' worked examples; confirm on the live page or the AWS Pricing Calculator before budgeting. Region US East (N. Virginia).

| Service | Price found | Source |
|---|---|---|
| Fargate, Linux/x86 | $0.000011244 per vCPU-second, $0.000001235 per GB-second (our conversion: $0.0405 per vCPU-hour, $0.00445 per GB-hour) | https://aws.amazon.com/fargate/pricing/ |
| Lambda | $0.0000166667 per GB-second (x86), $0.20 per 1M requests; free 1M requests and 400,000 GB-seconds a month | https://aws.amazon.com/lambda/pricing/ |
| DynamoDB on-demand | $0.625 per 1M writes, $0.125 per 1M reads, $0.25 per GB-month after 25 GB free | https://aws.amazon.com/dynamodb/pricing/on-demand/ |
| CloudFront free plan | 100 GB and 1M requests a month at $0 | https://aws.amazon.com/cloudfront/pricing/ |
| SQS | 1M requests a month free; per-request rate after that not confirmed | https://aws.amazon.com/sqs/pricing/ |
| S3 | GET $0.0004 per 1,000 requests; storage and PUT rates not confirmed | https://aws.amazon.com/s3/pricing/ |

Worker time is an assumption, not measured: 10 minutes of Fargate at 1 vCPU and 2 GB per lecture, which is 1 x 0.0405/6 + 2 x 0.00445/6 = about $0.008 per lecture. Most of the 10 minutes would be waiting for the Gemini API. We have not run the container on AWS.

### Monthly total (rough)

| Lectures per month | Gemini, describe + check + narration (to 2026-12-31) | Gemini, same (from 2027) | Gemini, no narration (2026 / 2027) | Fargate workers | S3, SQS, DynamoDB, Lambda, CloudFront |
|---|---|---|---|---|---|
| 50 | $244 to $249 | $488 to $497 | $138 to $142 / $276 to $285 | about $0.41 | Inside the free amounts above for this volume; S3 storage not confirmed (audio for 50 slides is about 40 MB as MP3, 233 MB as WAV; we store MP3 on the demo) |
| 500 | $2,441 to $2,486 | $4,882 to $4,972 | $1,379 to $1,424 / $2,757 to $2,847 | about $4.10 | Likely above the SQS and DynamoDB free amounts only slightly; not confirmed |

The model API is over 99% of the cost. AWS is small at this scale; the reason to move is capacity (tools, long jobs, accounts), not price. Vercel plan prices were not checked. Cheapest levers: skip narration unless asked (saves about 43%), narrate only slides with visuals, and cache (already done).
