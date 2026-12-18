"""Step 2: each script line -> Gemini TTS -> WAV, cached by sha256(model+voice+style+text). Writes manifest.json per slide."""
import hashlib, json, sys, time, wave, io
from common import client, OUT

MODEL = "gemini-3.8-flash-tts"
VOICE = "Sulafat"  # Google labels it "Warm"; chosen by description only, not listened to by a blind user
STYLE = "calm, warm, unhurried, patient tutor speaking slowly and clearly"
CACHE = OUT / "cache"

def key(text):
    return hashlib.sha256(f"{MODEL}\n{VOICE}\n{STYLE}\n{text}".encode()).hexdigest()[:32]

def synth(c, text):
    r = c.models.generate_content(
        model=MODEL,
        contents=[{"role": "user", "parts": [{"text": text, "speech_metadata": {"style": STYLE}}]}],
        config={"response_modalities": ["AUDIO"], "speech_config": {"voice_config": {"voice": VOICE}}})
    part = r.candidates[0].content.parts[0].inline_data
    return part.data, part.mime_type, r.usage_metadata

def wav_seconds(b):
    with wave.open(io.BytesIO(b)) as w:
        return w.getnframes() / w.getframerate()

def main(pages):
    c = client(); CACHE.mkdir(parents=True, exist_ok=True)
    for p in pages:
        d = OUT / f"page-{p:03d}"
        lines = json.loads((d / "script.json").read_text())["lines"]
        man, stats = [], {"calls": 0, "cached": 0, "chars": 0, "text_tokens": 0, "audio_tokens": 0, "gen_seconds": 0.0}
        for i, text in enumerate(lines):
            f = CACHE / f"{key(text)}.wav"
            meta = f.with_suffix(".json")
            if f.exists() and meta.exists():
                stats["cached"] += 1; m = json.loads(meta.read_text())
            else:
                t = time.time(); data, mime, u = synth(c, text); dt = time.time() - t
                if data[:4] != b"RIFF":
                    raise SystemExit(f"unexpected audio format {mime}")
                f.write_bytes(data)
                m = {"gen_seconds": round(dt, 2), "prompt_tokens": u.prompt_token_count,
                     "output_tokens": u.candidates_token_count, "mime": mime}
                meta.write_text(json.dumps(m)); stats["calls"] += 1
            sec = wav_seconds(f.read_bytes())
            stats["chars"] += len(text); stats["text_tokens"] += m["prompt_tokens"] or 0
            stats["audio_tokens"] += m["output_tokens"] or 0; stats["gen_seconds"] += m["gen_seconds"]
            man.append({"i": i, "text": text, "file": f"../cache/{f.name}", "seconds": round(sec, 2), "words": len(text.split())})
        stats["audio_seconds"] = round(sum(x["seconds"] for x in man), 2); stats["gen_seconds"] = round(stats["gen_seconds"], 2)
        (d / "manifest.json").write_text(json.dumps({"voice": VOICE, "model": MODEL, "style": STYLE, "page": p, "lines": man, "stats": stats}, indent=1))
        print(p, stats)

if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or [22, 23, 52])
