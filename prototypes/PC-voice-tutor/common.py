"""Shared helpers: load the Gemini client the same way prototype/describe.py does (key never printed)."""
import os, pathlib
HERE = pathlib.Path(__file__).parent
PROTO = HERE.parent.parent / "prototype"
DESC = PROTO / "out" / "lecture2" / "descriptions"
OUT = HERE / "out"

def client():
    env = PROTO / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    from google import genai
    return genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options={"api_version": "v1beta"})
