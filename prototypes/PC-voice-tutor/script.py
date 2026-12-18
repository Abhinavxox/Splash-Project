"""Step 1: slide description -> short tutor-style narration, one or two sentences per line."""
import json, sys, time
from common import client, DESC, OUT

MODEL = "gemini-3.6-flash"  # same model as prototype/describe.py
PROMPT = """You are a calm, warm, patient tutor speaking to a student who is blind and may never have seen a diagram. Write a spoken narration of the slide from the description below.
Structure, in this order: (1) overview: what this slide is, in one or two lines; (2) parts: where each thing sits, using spatial words (at the top, on the left, inside, below, connected to, an arrow from X to Y); (3) how the parts connect; (4) why it matters for learning.
Rules:
- One idea per line. Each line is one or two short sentences. 6 to 10 lines.
- Never say "as you can see", "look at", "shown here" or any phrase that assumes sight.
- Use only facts in the description. Add no new facts, numbers or labels.
- You may add one short everyday or touch-based comparison (like laying cards in a row on a table) only to explain an idea already in the description. Begin it with "Think of it like". Never compare to how something looks.
- No colour words unless the description says the colour carries meaning.
- Say formulas in words, not LaTeX or symbols.
- Plain spoken English, no markdown, no lists, no stage directions, no greetings."""
SCHEMA = {"type": "object", "properties": {"lines": {"type": "array", "items": {"type": "string"}}}, "required": ["lines"]}

def main(pages):
    from google.genai import types
    c = client()
    for p in pages:
        d = json.loads((DESC / f"page-{p:03d}.json").read_text())
        t = time.time()
        r = c.models.generate_content(
            model=MODEL, contents=PROMPT + "\n\nDESCRIPTION (JSON):\n" + json.dumps(d),
            config=types.GenerateContentConfig(response_mime_type="application/json", response_json_schema=SCHEMA,
                thinking_config=types.ThinkingConfig(thinking_level="low")))
        lines = json.loads(r.text)["lines"]
        u = r.usage_metadata
        out = OUT / f"page-{p:03d}"; out.mkdir(parents=True, exist_ok=True)
        (out / "script.json").write_text(json.dumps({"page": p, "model": MODEL, "lines": lines}, indent=1))
        (out / "script_usage.json").write_text(json.dumps({
            "prompt_tokens": u.prompt_token_count, "output_tokens": u.candidates_token_count,
            "thinking_level": "low", "thinking_tokens": getattr(u, "thoughts_token_count", None), "seconds": round(time.time() - t, 2)}, indent=1))
        print(p, len(lines), "lines", u.prompt_token_count, u.candidates_token_count, getattr(u, "thoughts_token_count", None))

if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or [22, 23, 52])
