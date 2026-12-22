"""Optional spoken narration of a slide (week 10, from prototypes/PC-voice-tutor).

Description -> short tutor-style script -> claim check of every line -> speech (cached).

Fix for the week 9 bug: the script writer used to add position words ("on the left") and
comparisons that the description does not state. Now:
  1. the prompt says: only positions and facts stated in the description, no comparisons;
  2. every script line goes through a claim check against the description (a cheap word check
     first, then a model check). Wrong lines are rewritten (at most 2 rounds);
  3. a line that is still wrong is dropped, never spoken, and the slide is flagged for a person.

Files, per lecture folder: narration/page-NNN.json (script, check result, audio list) and
narration/<hash>.wav (one clip per line, cached by model, voice, style and text).
The key for speech is read by describe.py from the environment or prototype/.env and never printed.
"""
import hashlib
import io
import json
import os
import pathlib
import re
import time
import wave

import check
import describe

SCRIPT_MODEL = describe.MODELS["gemini"]
TTS_MODEL = "gemini-3.8-flash-tts"
VOICE = "Sulafat"  # Google labels it "warm"; chosen from its description, not yet listened to by a blind user
STYLE = "calm, warm, unhurried, patient tutor speaking slowly and clearly"
MAX_ROUNDS = 2

SCRIPT_SYS = """You are a calm, warm, patient tutor speaking to a student who is blind and may never have seen a diagram. Write a spoken narration of the slide from the description below.
Structure, in this order: (1) overview: what this slide is, in one or two lines; (2) parts: each labelled part; (3) how the parts connect; (4) why it matters for learning.
Rules:
- One idea per line. Each line is one or two short sentences. 6 to 10 lines.
- Use ONLY facts, numbers, labels and relationships that are stated in the description. Add nothing.
- Positions: say a position (left, right, top, bottom, above, below, next to, inside) ONLY if the description states that position in those words. If the description gives no position, do not invent one; say what connects to what, or list the parts in the order the description gives them.
- No comparisons or analogies of any kind. No "think of it like". Never compare to how something looks.
- Never say "as you can see", "look at", "shown here" or any phrase that assumes sight.
- No colour words unless the description says the colour carries meaning.
- Say formulas in words, not LaTeX or symbols.
- Plain spoken English, no markdown, no lists, no stage directions, no greetings."""
SCRIPT_SCHEMA = {"type": "object", "properties": {"lines": {"type": "array", "items": {"type": "string"}}},
                 "required": ["lines"]}

LINE_CHECK_SYS = """You are an independent fact checker for a spoken narration of a lecture slide. You get the slide description (the ONLY allowed source) and ONE narration line. You did not write either.
supported = every fact, number, label, position (left, right, top, bottom, above, below, next to, inside) and relationship in the line is stated in the description or follows from it directly (saying a formula in words is fine; a plain summary of the description is fine).
wrong = the line states or implies anything the description does not say: an added position, an added number or label, an added comparison, a changed relationship, an extra fact.
Evidence: one sentence naming the unsupported part, or quoting the description that supports the line."""
LINE_SCHEMA = {"type": "object", "properties": {
    "verdict": {"type": "string", "enum": ["supported", "wrong"]}, "evidence": {"type": "string"}},
    "required": ["verdict", "evidence"]}

FIX_SYS = """You correct a spoken narration of a lecture slide. You get the slide description (the only allowed source), the narration lines, and the numbers of the lines a checker found unsupported, with the reason. For each of those lines write a replacement that uses only what the description states: no added positions, numbers, labels, comparisons or facts. Keep it one or two short spoken sentences. If nothing in the description supports the line, return an empty text for it. Reply with only the lines you were asked to fix."""
FIX_SCHEMA = {"type": "object", "properties": {"lines": {"type": "array", "items": {"type": "object", "properties": {
    "i": {"type": "integer"}, "text": {"type": "string"}}, "required": ["i", "text"]}}}, "required": ["lines"]}

POSITION_WORDS = ["left", "right", "top", "bottom", "above", "below", "beside", "underneath", "upper", "lower",
                  "next to", "in front", "behind", "middle", "center", "centre", "corner"]


def word_check(line, desc_text):
    """Cheap first pass: a position word or a number in the line that the description never uses.
    Returns a reason string, or None."""
    low, dlow = line.lower(), desc_text.lower()
    for w in POSITION_WORDS:
        if re.search(rf"\b{re.escape(w)}\b", low) and not re.search(rf"\b{re.escape(w)}\b", dlow):
            return f'the line says "{w}", which the description never says'
    dnums = set(re.findall(r"\d+(?:\.\d+)?", desc_text))
    for n in re.findall(r"\d+(?:\.\d+)?", line):
        if n not in dnums:
            return f'the line says the number {n}, which the description does not contain'
    return None


def description_sha(desc):
    return hashlib.sha256(json.dumps(desc, sort_keys=True).encode()).hexdigest()[:16]


def write_script(llm, usage, desc):
    reply, _ = check._call(llm, usage, SCRIPT_SYS, "DESCRIPTION (JSON):\n" + json.dumps(desc), SCRIPT_SCHEMA)
    return [l.strip() for l in reply["lines"] if l.strip()]


def check_lines(llm, usage, desc_text, lines):
    """Verdict for each line: [{i, text, verdict, evidence}]."""
    out = []
    for i, text in enumerate(lines):
        if not text:
            out.append({"i": i, "text": text, "verdict": "wrong", "evidence": "nothing in the description supports this line", "by": "fix step"})
            continue
        reason = word_check(text, desc_text)
        if reason:
            out.append({"i": i, "text": text, "verdict": "wrong", "evidence": reason, "by": "word check"})
            continue
        v, _ = check._call(llm, usage, LINE_CHECK_SYS, f"DESCRIPTION:\n{desc_text}\n\nNARRATION LINE:\n{text}", LINE_SCHEMA)
        out.append({"i": i, "text": text, **v, "by": "model check"})
    return out


def checked_script(llm, desc):
    """Write the script, check it, fix it. Returns (lines to speak, check dict, usage dict)."""
    usage = check.Usage()
    desc_text = check.description_text(desc)
    lines = write_script(llm, usage, desc)
    results = check_lines(llm, usage, desc_text, lines)
    first_wrong = sum(r["verdict"] == "wrong" for r in results)
    rounds = 0
    while rounds < MAX_ROUNDS and any(r["verdict"] == "wrong" for r in results):
        rounds += 1
        bad = [r for r in results if r["verdict"] == "wrong"]
        prompt = (f"DESCRIPTION:\n{desc_text}\n\nNARRATION LINES:\n"
                  + "\n".join(f"{r['i']}: {r['text']}" for r in results)
                  + "\n\nUNSUPPORTED LINES:\n" + "\n".join(f"{r['i']}: {r['evidence']}" for r in bad))
        fix, _ = check._call(llm, usage, FIX_SYS, prompt, FIX_SCHEMA)
        for f in fix["lines"]:
            if 0 <= f["i"] < len(lines) and any(b["i"] == f["i"] for b in bad):
                lines[f["i"]] = f["text"].strip()
        # re-check only the lines that were fixed; the rest keep their verdict
        fixed_idx = {b["i"] for b in bad}
        redo = check_lines(llm, usage, desc_text, [lines[i] for i in sorted(fixed_idx)])
        by_i = dict(zip(sorted(fixed_idx), redo))
        results = [({**by_i[r["i"]], "i": r["i"]} if r["i"] in by_i else r) for r in results]
    dropped = [{"text": r["text"], "evidence": r["evidence"]} for r in results if r["verdict"] == "wrong" or not r["text"]]
    spoken = [r["text"] for r in results if r["verdict"] == "supported" and r["text"]]
    info = {"n_lines": len(results), "n_supported": len(spoken), "first_pass_wrong": first_wrong,
            "rounds_used": rounds, "dropped": dropped, "needs_human_check": bool(dropped), "lines": results}
    return spoken, info, usage.dict()


def gemini_tts(model=TTS_MODEL, voice=VOICE, style=STYLE):
    """The real speech call. Returns synth(text) -> (wav bytes, usage dict)."""
    from google import genai
    describe._load_dotenv()
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options={"api_version": "v1beta"})

    def synth(text):
        r = client.models.generate_content(
            model=model,
            contents=[{"role": "user", "parts": [{"text": text, "speech_metadata": {"style": style}}]}],
            config={"response_modalities": ["AUDIO"], "speech_config": {"voice_config": {"voice": voice}}})
        part = r.candidates[0].content.parts[0].inline_data
        data = part.data
        if data[:4] != b"RIFF":  # raw 16-bit PCM at 24 kHz: wrap it
            buf = io.BytesIO()
            with wave.open(buf, "wb") as w:
                w.setnchannels(1), w.setsampwidth(2), w.setframerate(24000)
                w.writeframes(data)
            data = buf.getvalue()
        u = r.usage_metadata
        return data, {"text_tokens": u.prompt_token_count or 0, "audio_tokens": u.candidates_token_count or 0}
    return synth


def wav_seconds(b):
    with wave.open(io.BytesIO(b)) as w:
        return w.getnframes() / w.getframerate()


def clip_name(text):
    return hashlib.sha256(f"{TTS_MODEL}\n{VOICE}\n{STYLE}\n{text}".encode()).hexdigest()[:32] + ".wav"


def manifest_path(out_dir, page):
    return pathlib.Path(out_dir) / "narration" / f"page-{page:03d}.json"


def load_manifest(out_dir, page):
    f = manifest_path(out_dir, page)
    return json.loads(f.read_text()) if f.exists() else None


def narrate_slide(llm, synth, out_dir, page, force=False):
    """Make (or reuse) the narration of one slide. Returns the manifest."""
    out = pathlib.Path(out_dir)
    desc = json.loads((out / "descriptions" / f"page-{page:03d}.json").read_text())
    if desc.get("items"):  # structured pipeline: read the checked items as they are
        old = load_manifest(out, page)
        if old and old.get("description_sha") == description_sha(desc) and not force:
            return old
        import structured
        return structured.narrate_items(synth, out, page, desc)
    sha = description_sha(desc)
    old = load_manifest(out, page)
    if old and old.get("description_sha") == sha and not force:
        return old
    t0 = time.time()
    lines, line_check, usage = checked_script(llm, desc)
    nar = out / "narration"
    nar.mkdir(parents=True, exist_ok=True)
    clips, stats = [], {"clips_made": 0, "clips_cached": 0, "chars": 0, "text_tokens": 0, "audio_tokens": 0}
    for i, text in enumerate(lines):
        f = nar / clip_name(text)
        meta = f.with_suffix(".json")
        if f.exists() and meta.exists():
            stats["clips_cached"] += 1
            m = json.loads(meta.read_text())
        else:
            data, u = synth(text)
            f.write_bytes(data)
            m = dict(u)
            meta.write_text(json.dumps(m))
            stats["clips_made"] += 1
        stats["chars"] += len(text)
        stats["text_tokens"] += m.get("text_tokens", 0)
        stats["audio_tokens"] += m.get("audio_tokens", 0)
        clips.append({"i": i, "text": text, "file": f.name, "seconds": round(wav_seconds(f.read_bytes()), 2)})
    stats["audio_seconds"] = round(sum(c["seconds"] for c in clips), 1)
    man = {"page": page, "script_model": SCRIPT_MODEL, "tts_model": TTS_MODEL, "voice": VOICE, "style": STYLE,
           "description_sha": sha, "check": line_check, "needs_human_check": line_check["needs_human_check"],
           "lines": clips, "stats": stats, "script_usage": usage, "seconds": round(time.time() - t0, 1)}
    manifest_path(out, page).write_text(json.dumps(man, indent=2))
    return man


def public(man, lecture):
    """What the web app gets: audio URLs, the transcript, and the check in short form."""
    if not man:
        return None
    return {"page": man["page"], "voice": man["voice"], "needs_human_check": man["needs_human_check"],
            "check": {k: man["check"][k] for k in ("n_lines", "n_supported", "first_pass_wrong", "rounds_used", "dropped")},
            "lines": [{"i": c["i"], "text": c["text"], "seconds": c["seconds"],
                       "audio": f"/files/{lecture}/narration/{c['file']}"} for c in man["lines"]],
            "audio_seconds": man["stats"]["audio_seconds"], "description_sha": man["description_sha"]}
