"""Pack Lectern for Vercel: static React app + pre-built lecture data + an Ask function.

    prototype/.venv/bin/python deploy/build_vercel.py lecture2   # -> deploy/vercel-build/

Run `npm run build` in webapp/ first. Needs pandoc locally (formulas are turned into
MathML here, at build time, because Vercel has no pandoc). No keys are copied.

Week 10: the bundle also carries the precomputed accuracy checks and narration (made on the
laptop with prototype/enrich.py). Narration clips are converted from WAV to MP3 with ffmpeg
(about a tenth of the size; WAV is kept if ffmpeg is missing). /api/config says "demo", so the
web app switches off everything that needs the laptop and keeps review edits in the browser.
"""
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "prototype"))
import server  # noqa: E402

OUT = ROOT / "deploy" / "vercel-build"
SRC = ROOT / "prototype" / "out"


def to_mp3(src, dest):
    """WAV -> MP3 (mono, 64 kbit/s). Returns the file name written, or the WAV name if ffmpeg fails."""
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-b:a", "64k", str(dest)],
                       check=True, capture_output=True)
        return dest.name
    except (FileNotFoundError, subprocess.CalledProcessError):
        shutil.copy(src, dest.with_suffix(".wav"))
        return dest.with_suffix(".wav").name


def bundle_narration(lec, src_dir, dest_dir):
    """Copy the clips a slide's narration uses into dest_dir and point the lecture JSON at them."""
    for s in lec["slides"]:
        for line in (s.get("narration") or {}).get("lines", []):
            wav = src_dir / "narration" / pathlib.Path(line["audio"]).name
            dest_dir.mkdir(parents=True, exist_ok=True)
            name = to_mp3(wav, dest_dir / wav.with_suffix(".mp3").name)
            line["audio"] = f"/files/{src_dir.name}/narration/{name}"


def main(names):
    dist = ROOT / "webapp" / "dist"
    if not (dist / "index.html").exists():
        raise SystemExit("run `npm run build` in webapp/ first")
    shutil.rmtree(OUT, ignore_errors=True)
    pub, api = OUT / "public", OUT / "api"
    shutil.copytree(dist, pub)
    (pub / "data" / "lecture").mkdir(parents=True)
    listing = [x for x in server.list_lectures(SRC) if x["name"] in names]
    (pub / "data" / "lectures.json").write_text(json.dumps(listing))
    for n in names:
        d = SRC / n
        lec = server.lecture(SRC, n)
        bundle_narration(lec, d, pub / "files" / n / "narration")
        (pub / "data" / "lecture" / f"{n}.json").write_text(json.dumps(lec))
        shutil.copytree(d / "images", pub / "files" / n / "images")
        if (d / "braille").is_dir():
            shutil.copytree(d / "braille", pub / "files" / n / "braille")
        for sub in ("descriptions", "images"):  # what ask.py reads
            shutil.copytree(d / sub, api / "_data" / n / sub)
    (pub / "data" / "config.json").write_text(json.dumps({"mode": "demo"}))
    (pub / "data" / "review.json").write_text(json.dumps([r for r in server.review_items(SRC) if r["lecture"] in names]))
    (api / "_lib").mkdir(parents=True, exist_ok=True)
    for f in ("ask.py", "describe.py"):
        shutil.copy(ROOT / "prototype" / f, api / "_lib" / f)
    shutil.copy(ROOT / "deploy" / "ask_function.py", api / "ask.py")
    shutil.copy(ROOT / "deploy" / "disabled_function.py", api / "disabled.py")
    (OUT / "requirements.txt").write_text("google-genai\n")
    (OUT / "vercel.json").write_text(json.dumps({
        "outputDirectory": "public",
        "rewrites": [
            {"source": "/api/lectures", "destination": "/data/lectures.json"},
            {"source": "/api/lectures/:name/ask", "destination": "/api/ask?name=:name"},
            {"source": "/api/lectures/:name/braille", "destination": "/api/disabled"},
            {"source": "/api/lectures/:name/check", "destination": "/api/disabled"},
            {"source": "/api/lectures/:name/narrate", "destination": "/api/disabled"},
            {"source": "/api/lectures/:name/review", "destination": "/api/disabled"},
            {"source": "/api/upload-url", "destination": "/api/disabled"},
            {"source": "/api/config", "destination": "/data/config.json"},
            {"source": "/api/review", "destination": "/data/review.json"},
            {"source": "/api/upload", "destination": "/api/disabled"},
            {"source": "/api/lectures/:name", "destination": "/data/lecture/:name.json"},
        ],
        "headers": [{"source": "/files/(.*)\\.brf", "headers": [
            {"key": "Content-Disposition", "value": "attachment"},
            {"key": "Content-Type", "value": "text/plain; charset=us-ascii"}]},
            {"source": "/files/(.*)\\.txt", "headers": [{"key": "Content-Type", "value": "text/plain; charset=utf-8"}]}],
    }, indent=2))
    print("built", OUT, "with", ", ".join(names))


if __name__ == "__main__":
    main(sys.argv[1:] or ["lecture2"])
