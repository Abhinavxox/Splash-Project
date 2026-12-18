# P-C: Voice tutor (spoken narration of a slide)

Written Dec 18, 2026.

## Purpose
Give a blind or low-vision student an optional spoken walk through a slide: what it is, where things sit, how they connect, why it matters. The screen reader and the text description stay the main route. The narration is an extra.

## Requirement
R4 voice: the student can hear the slide explained in a calm voice, with a transcript, in their own time.

## Flow
```mermaid
flowchart LR
  A[Slide description JSON from P1] --> B[script.py: gemini-3.6-flash, thinking low]
  B --> C[script.json: 9 lines]
  C --> D[narrate.py: gemini-3.8-flash-tts, voice Sulafat]
  D -->|cache by sha256 of model, voice, style, text| E[WAV per line + manifest.json]
  E --> F[player.html: Play, Pause, speed, transcript]
```
Pattern copied from `concept-movie-web/tools/bake-narration.mjs` and `tts.mjs`: one synthesis per line, cached by hash, manifest of lines, player with captions. We swapped the voice engine for Gemini TTS.

## Decisions and why
- Optional, never auto-plays. Audio would talk over a screen reader. The student chooses.
- Screen reader stays primary. The transcript is always on the page as plain text. The caption highlight uses `aria-current`, with no live region, so it does not fight the screen reader.
- Cached audio. Each line is synthesized once. A re-run costs nothing (the second run was not needed here, so the saving is by design, not measured).
- One idea per line, two sentences at most. The player can step by line and the student can click a line to jump.
- Speed control 0.75x to 3x. Our voice runs slow (about 108 words per minute, see table), and the sources below say blind listeners often prefer faster speech.
- Script prompt: overview, then parts, then how they connect, then why it matters; spatial words; no "as you can see"; no colour words without meaning; at most one "Think of it like" everyday comparison per slide.
- Models: script `gemini-3.6-flash` (multimodal Flash, same as `prototype/describe.py`), `thinking_level="low"`. The usage data reported no thinking tokens at low. The first run, with the default level, reported 1178 to 1999 thinking tokens per slide. TTS `gemini-3.8-flash-tts`, voice `Sulafat` (Google labels it warm), style "calm, warm, unhurried, patient tutor". Docs: https://aistudio.google.com/docs/speech-generation (redirect of ai.google.dev), read Dec 18, 2026.

## Numbers (files: `out/page-NNN/script_usage.json`, `manifest.json`, `out/measurements.json`)
| | Slide 22 | Slide 23 | Slide 52 |
|---|---|---|---|
| Script lines / words | 9 / 174 | 9 / 188 | 9 / 165 |
| Script tokens in / out | 593 / 236 | 999 / 267 | 624 / 230 |
| Script time (s) | 2.54 | 3.82 | 1.97 |
| TTS characters | 1017 | 1143 | 936 |
| TTS text tokens in | 206 | 237 | 200 |
| TTS audio tokens out | 2430 | 2652 | 2216 |
| Audio seconds | 97.0 | 106.0 | 88.5 |
| TTS generation time (s, 9 calls in sequence) | 34.3 | 37.2 | 33.7 |

Audio tokens divided by audio seconds is 25 per second, which matches the pricing page note. Audio is 24 kHz mono WAV, about 14 MB for the 27 clips.

## Cost
Prices read from https://aistudio.google.com/docs/pricing on Dec 18, 2026, per 1M tokens. Both models have a price change on Jan 1, 2027.

| Item | Through Dec 31, 2026 | From Jan 1, 2027 |
|---|---|---|
| gemini-3.6-flash input / output | $0.75 / $3.75 | $1.50 / $7.50 |
| gemini-3.8-flash-tts text in / audio out | $0.50 / $9.00 | $1.00 / $18.00 |

| Result (average of 3 slides) | Through Dec 31, 2026 | From Jan 1, 2027 |
|---|---|---|
| Script cost per slide | $0.0015 | $0.0029 |
| TTS cost per slide | $0.0220 | $0.0440 |
| Total per slide | $0.0235 | $0.0469 |
| Per minute of audio (97 s per slide) | $0.0145 | $0.0290 |
| Per 50-slide lecture (about 81 min audio) | $1.17 | $2.35 |

Per slide: 22 = $0.0233 / $0.0466, 23 = $0.0257 / $0.0515, 52 = $0.0214 / $0.0428. The cost excludes the slide description step (P1). A 50-slide lecture assumes every slide gets narration; slides with no visual would not.

## Why this should help (sources read; the rest is an assumption to test)
- University of Washington DO-IT, https://doit.uw.edu/blindness (read Dec 18): students blind from birth "have difficulty understanding verbal descriptions of visual materials and concepts"; the page uses a tree-like diagram as an example where the comparison fails for someone who has never seen a tree; it asks for "clear, concise narration". So: no look-based comparisons, short clear lines. Our one comparison per slide uses handling objects (cards, game boards), which is our choice, not from this page.
- DCMP Description Key (via search results, https://dcmp.org/descriptionkey/print and https://dcmp.org/learn/227-audio-description-tip-sheet; I read the search summary, not the full pages): use direction and position words (front, behind, left, right), go from general to specific, describe the elements essential to the curriculum, present tense and active voice. Our script order follows this.
- Frontiers in Education 2023, doi 10.3389/feduc.2023.1071759 (https://www.frontiersin.org/articles/10.3389/feduc.2023.1071759/full; I read a summary of the first part of the page): 29 adults (9 legally blind) learned diagrams with a multimodal audio and vibration system and reached post-test accuracy similar to sighted peers (96.1% vs 92.0%). It was a diagram system, not narration. The claim that long verbal descriptions add cognitive load comes from the paper's background section, which I did not read directly. It is only weak support for us.
- Speech rate: a search found studies saying blind listeners often follow much faster synthetic speech than sighted listeners (for example https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3847124/ and the ACM large listening-rate study https://dl.acm.org/doi/fullHtml/10.1145/3461700). I read only the search summaries. Findings differ between studies and samples are small. This is why we added the speed control.
- Calm voice helps blind students: no source found. Assumption to test.
- Narration helps students learn the slide more than the text description alone: no source found for our setup. Assumption to test.

## Limits
- No blind or low-vision user has listened yet. The voice choice (Sulafat) and the style instruction were not tested with anyone, and nobody on the team has listened to all the audio. We checked that the files are not silent (one clip: mean volume -19.6 dB) and that their length matches the text.
- The voice speaks slowly (about 108 words per minute). Whether that is "calm" or "too slow" is untested.
- The script writer added position words ("on the left", "on the right", "at the top") that the slide description does not state. This breaks the rule "nothing not in the description" and needs a fix: either the description step must record positions, or the script must not state them. The "Think of it like" comparisons are also added content, and are untested with blind students.
- No accuracy check ran on the narration (that is the job of the accuracy prototype).
- Only 3 slides, one voice, one run. Generation time (about 35 s per slide) was measured sequentially. The player was checked by screenshot in headless Chrome, not with a screen reader.

## What it proves
That the chain works end to end for 3 slides: description to a 9-line script to cached audio to an accessible player, at about 2.4 cents per slide in December 2026 and 4.7 cents from January 2027. It does not yet prove that students learn more from it.
