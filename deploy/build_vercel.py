"""Pack Lectern for Vercel: static React app + pre-built lecture data + an Ask function.

    prototype/.venv/bin/python deploy/build_vercel.py lecture2   # -> deploy/vercel-build/

Run `npm run build` in webapp/ first. Needs pandoc locally (formulas are turned into
MathML here, at build time, because Vercel has no pandoc). No keys are copied.
"""
import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "prototype"))
import server  # noqa: E402

OUT = ROOT / "deploy" / "vercel-build"
SRC = ROOT / "prototype" / "out"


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
        (pub / "data" / "lecture" / f"{n}.json").write_text(json.dumps(server.lecture(SRC, n)))
        shutil.copytree(d / "images", pub / "files" / n / "images")
        if (d / "braille").is_dir():
            shutil.copytree(d / "braille", pub / "files" / n / "braille")
        for sub in ("descriptions", "images"):  # what ask.py reads
            shutil.copytree(d / sub, api / "_data" / n / sub)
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
