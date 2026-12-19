"""Fake model and speech for tests: no network."""
import io
import json
import wave

import check
import narrate

DESC = {"has_visual": True, "overview": "A grid of 4 numbers is compared.", "parts": ["cell 56", "cell 32"],
        "relationships": "Each cell is subtracted.", "math": [], "tables": []}


def wav_bytes(seconds=0.1):
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(8000)
        w.writeframes(b"\x00\x00" * int(8000 * seconds))
    return buf.getvalue()


class FakeLlm:
    """Dispatches on the system prompt. `bad` is a word that makes a claim or line wrong;
    `fixable` says whether the rewrite removes it."""

    def __init__(self, bad="invented", fixable=True, script=None):
        self.bad, self.fixable, self.calls = bad, fixable, []
        self.script = script or ["A grid of 4 numbers is compared.", "The first cell is 56.", "Each cell is subtracted."]

    def __call__(self, system, text, schema=None, image=None, search=False):
        self.calls.append(system[:30])
        u = {"input_tokens": 10, "output_tokens": 5, "search_calls": 0, "urls": []}
        if system is check.EXTRACT_SYS:
            claims = [{"id": "c1", "text": "The grid has 56.", "type": "number"}]
            if self.bad in text:
                claims.append({"id": "c2", "text": f"There is an {self.bad} arrow.", "type": "relation"})
            return {"claims": claims}, u
        if system is check.CHECK_SYS:
            verdicts = []
            for line in text.split("Claims:\n")[1].splitlines():
                cid, claim = line.split(" (", 1)
                wrong = self.bad in claim
                verdicts.append({"id": cid, "verdict": "wrong" if wrong else "supported",
                                 "evidence": "slide says otherwise" if wrong else "on the slide"})
            return {"verdicts": verdicts}, u
        if system is check.REWRITE_SYS:
            d = json.loads(text.split("Current description JSON:\n")[1].split("\n\nWrong claims")[0])
            if self.fixable:
                d["parts"] = [p for p in d["parts"] if self.bad not in p]
                d["overview"] = d["overview"].replace(self.bad, "").strip()
            return d, u
        if system is narrate.SCRIPT_SYS:
            return {"lines": list(self.script)}, u
        if system is narrate.LINE_CHECK_SYS:
            line = text.split("NARRATION LINE:\n")[1]
            wrong = self.bad in line
            return {"verdict": "wrong" if wrong else "supported", "evidence": "not in description" if wrong else "ok"}, u
        if system is narrate.FIX_SYS:
            ids = [int(l.split(":")[0]) for l in text.split("UNSUPPORTED LINES:\n")[1].splitlines()]
            return {"lines": [{"i": i, "text": "The cells are subtracted." if self.fixable else ""} for i in ids]}, u
        raise AssertionError("unexpected prompt")


def fake_tts(text):
    return wav_bytes(), {"text_tokens": 3, "audio_tokens": 20}
