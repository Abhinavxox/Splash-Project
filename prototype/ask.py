"""Answer a student's follow-up question about one slide (P1, requirement R2).

Usage:
  python3 ask.py serve OUT_DIR [--port 8000]      serve the accessible page with a working "Ask" box
  python3 ask.py once OUT_DIR PAGE "question"      answer one question in the terminal (testing)

OUT_DIR is a folder made by run.py (it has descriptions/ and images/).

Design (prototypes/P1-explain-and-ask/DESIGN.md):
  - The answer is based only on that slide's image and its saved description.
    If the slide does not show the answer, the model must say so.
  - Plain words, no colour-only or "looks like" answers (ERQ2).
  - The server listens on 127.0.0.1 only. It never serves files outside OUT_DIR.
  - Every question is logged to OUT_DIR/ask-log.csv (time, page, question length,
    answer length, tokens, seconds, error) for the test report. The question text
    itself is not logged, so a student's words are not stored.
"""
import argparse
import csv
import datetime
import http.server
import json
import pathlib
import sys
import time

import describe

MAX_QUESTION = 500  # characters

ASK_PROMPT = """You answer a blind or low vision university student's follow-up question about ONE lecture slide.

Rules:
- Answer only from this slide: its image and the description below. Do not use outside knowledge to add facts the slide does not show.
- A plain inference that the slide or its description already states counts as on the slide (for example, if the description says the classifier finds the closest neighbour, you may say it uses the closest neighbour's label).
- If the slide does not contain the answer, say "The slide does not show that." and, if useful, say what it does show.
- Plain words, short (at most 4 sentences). Never rely on visual comparison ("looks like"). Do not mention colours, boxes or other styling unless they carry meaning; if they do, say what they encode instead of the colour.
- Read labels and numbers exactly as written. If something is unreadable, say so.
- Math: say it in words; you may add LaTeX in brackets."""

ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "found_on_slide": {"type": "boolean"},
    },
    "required": ["answer", "found_on_slide"],
    "additionalProperties": False,
}


class AskError(Exception):
    """A problem the student should be told about in plain words."""


def validate(question, page, out_dir):
    """Return (clean question, description dict, image path) or raise AskError."""
    question = (question or "").strip()
    if not question:
        raise AskError("Please type a question first.")
    if len(question) > MAX_QUESTION:
        raise AskError(f"Please keep the question under {MAX_QUESTION} characters.")
    try:
        page = int(page)
    except (TypeError, ValueError):
        raise AskError("Unknown slide number.")
    out_dir = pathlib.Path(out_dir)
    desc = out_dir / "descriptions" / f"page-{page:03d}.json"
    image = out_dir / "images" / f"page-{page:03d}.png"
    if not desc.exists() or not image.exists():
        raise AskError(f"Slide {page} has not been processed.")
    return question, json.loads(desc.read_text()), image


MAX_HISTORY = 6  # earlier question/answer pairs kept for back-and-forth (R2)


def build_prompt(question, description, history=None):
    convo = ""
    for turn in (history or [])[-MAX_HISTORY:]:
        q, a = str(turn.get("question", ""))[:MAX_QUESTION], str(turn.get("answer", ""))[:2000]
        if q and a:
            convo += f"Student: {q}\nYou: {a}\n"
    if convo:
        convo = f"Earlier in this conversation about the same slide:\n{convo}\n"
    return (f"Saved description of this slide (JSON):\n{json.dumps(description, ensure_ascii=False)}\n\n"
            f"{convo}Student's question: {question}")


def _gemini(client, image_bytes, text):
    from google.genai import errors, types
    try:
        r = client.models.generate_content(
            model=describe.MODELS["gemini"],
            contents=[types.Part.from_bytes(data=image_bytes, mime_type="image/png"), text],
            config=types.GenerateContentConfig(system_instruction=ASK_PROMPT,
                                               response_mime_type="application/json",
                                               response_json_schema=ANSWER_SCHEMA))
    except errors.APIError as e:
        raise AskError(f"The answer service failed ({e.code}). Please try again.") from e
    if not r.text:
        raise AskError("No answer came back. Please try again.")
    u = r.usage_metadata
    return r.text, {"input_tokens": u.prompt_token_count or 0,
                    "output_tokens": (u.candidates_token_count or 0) + (getattr(u, "thoughts_token_count", 0) or 0)}


def _claude(client, image_bytes, text):
    import base64
    import anthropic
    try:
        r = client.messages.create(
            model=describe.MODELS["claude"], max_tokens=2000, system=ASK_PROMPT,
            output_config={"format": {"type": "json_schema", "schema": ANSWER_SCHEMA}},
            messages=[{"role": "user", "content": [
                {"type": "image", "source": {"type": "base64", "media_type": "image/png",
                                             "data": base64.standard_b64encode(image_bytes).decode()}},
                {"type": "text", "text": text}]}])
    except anthropic.APIError as e:
        raise AskError("The answer service failed. Please try again.") from e
    if r.stop_reason == "refusal":
        raise AskError("The model declined to answer this question.")
    return (next(b.text for b in r.content if b.type == "text"),
            {"input_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens})


def answer(client, backend, question, page, out_dir, call=None, history=None):
    """Return a dict {answer, found_on_slide, usage, seconds}. Raises AskError."""
    question, description, image = validate(question, page, out_dir)
    call = call or (_gemini if backend == "gemini" else _claude)
    t0 = time.time()
    raw, usage = call(client, image.read_bytes(), build_prompt(question, description, history))
    try:
        result = json.loads(raw)
        text = str(result["answer"]).strip()
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        raise AskError("The answer came back in a broken format. Please try again.") from e
    if not text:
        raise AskError("The answer was empty. Please try again.")
    return {"answer": text, "found_on_slide": bool(result.get("found_on_slide")),
            "usage": usage, "seconds": round(time.time() - t0, 2)}


def log(out_dir, page, question, result=None, error=None):
    path = pathlib.Path(out_dir) / "ask-log.csv"
    new = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp", "page", "question_chars", "answer_chars", "found_on_slide",
                        "input_tokens", "output_tokens", "seconds", "error"])
        r = result or {}
        u = r.get("usage", {})
        w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), page, len(question or ""),
                    len(r.get("answer", "")), r.get("found_on_slide", ""), u.get("input_tokens", ""),
                    u.get("output_tokens", ""), r.get("seconds", ""), error or ""])


def make_handler(out_dir, client, backend, call=None):
    out_dir = pathlib.Path(out_dir).resolve()

    class Handler(http.server.SimpleHTTPRequestHandler):
        # Unicode braille previews need an explicit charset; BRF is plain ASCII braille.
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                          ".txt": "text/plain; charset=utf-8", ".brf": "text/plain; charset=us-ascii"}

        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(out_dir), **k)

        def log_message(self, *a):  # keep the terminal quiet; ask-log.csv is the record
            pass

        def _json(self, code, obj):
            data = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self):
            if self.path != "/ask":
                return self._json(404, {"error": "Not found."})
            try:
                n = int(self.headers.get("Content-Length", 0))
                if n > 10_000:
                    raise AskError("The request is too large.")
                body = json.loads(self.rfile.read(n) or b"{}")
            except (ValueError, json.JSONDecodeError):
                return self._json(400, {"error": "Bad request."})
            except AskError as e:
                return self._json(400, {"error": str(e)})
            q, page = body.get("question"), body.get("page")
            try:
                result = answer(client, backend, q, page, out_dir, call=call)
            except AskError as e:
                log(out_dir, page, q, error=str(e))
                return self._json(400, {"error": str(e)})
            log(out_dir, page, q, result)
            return self._json(200, {"answer": result["answer"], "found_on_slide": result["found_on_slide"]})

    return Handler


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve")
    s.add_argument("out_dir")
    s.add_argument("--port", type=int, default=8000)
    o = sub.add_parser("once")
    o.add_argument("out_dir")
    o.add_argument("page", type=int)
    o.add_argument("question")
    args = ap.parse_args()

    backend, model, client = describe.load_backend()
    if args.cmd == "once":
        try:
            r = answer(client, backend, args.question, args.page, args.out_dir)
        except AskError as e:
            log(args.out_dir, args.page, args.question, error=str(e))
            sys.exit(f"error: {e}")
        log(args.out_dir, args.page, args.question, r)
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    html = next(pathlib.Path(args.out_dir).glob("*-accessible.html"), None)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", args.port),
                                          make_handler(args.out_dir, client, backend))
    print(f"backend {backend}, model {model}", file=sys.stderr)
    print(f"open http://127.0.0.1:{args.port}/{html.name if html else ''}  (Ctrl+C to stop)", file=sys.stderr)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
