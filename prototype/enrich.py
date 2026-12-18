"""Add the accuracy check and the narration to a lecture folder that run.py already made.

Usage:
  python3 enrich.py out/lecture2 [--pages 22,23,52] [--no-narrate] [--force]

Calls the Gemini API (description checks, script, speech). Results are cached in the folder
(checks/, narration/), so a second run costs nothing. Prints token use per step.
"""
import argparse
import pathlib
import sys

import check
import describe
import narrate


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--pages", default="", help="comma list, default all described pages")
    ap.add_argument("--no-narrate", action="store_true")
    ap.add_argument("--force", action="store_true", help="redo even if a result is cached")
    a = ap.parse_args()
    out = pathlib.Path(a.folder).resolve()
    pages = {int(x) for x in a.pages.split(",") if x} or None
    backend, model, client = describe.load_backend()
    if backend != "gemini":
        raise SystemExit("enrich.py needs SPLASH_BACKEND=gemini")
    llm = check.gemini_llm(client)
    reps = check.run_checks(llm, out, pages=pages, force=a.force, log=lambda m: print(m, file=sys.stderr))
    tin = sum(r["usage"]["input_tokens"] for r in reps.values())
    tout = sum(r["usage"]["output_tokens"] for r in reps.values())
    print(f"check: {len(reps)} slides, {tin} tokens in, {tout} out, {sum(r['needs_human_check'] for r in reps.values())} flagged")
    if a.no_narrate:
        return
    synth = narrate.gemini_tts()
    for f in sorted((out / "descriptions").glob("page-*.json")):
        p = int(f.stem.split("-")[1])
        if pages and p not in pages:
            continue
        m = narrate.narrate_slide(llm, synth, out, p, force=a.force)
        s, u, c = m["stats"], m["script_usage"], m["check"]
        print(f"narrate page {p}: {len(m['lines'])} lines, {s['audio_seconds']} s audio, {s['clips_made']} clips made, "
              f"script+check {u['input_tokens']} in / {u['output_tokens']} out, first pass wrong {c['first_pass_wrong']}, "
              f"dropped {len(c['dropped'])}, tts text/audio tokens {s['text_tokens']}/{s['audio_tokens']}")


if __name__ == "__main__":
    main()
