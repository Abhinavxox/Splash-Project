"""Shared helpers for P-B. Reuses prompt/schema from ../../prototype/describe.py.
The API key is read by describe.load_backend() from prototype/.env and is never printed."""
import json, pathlib, sys, time, subprocess
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "prototype"))
import describe  # noqa: E402
from google.genai import types  # noqa: E402

MODEL = describe.MODELS["gemini"]
PRICE_IN, PRICE_OUT = 0.75, 3.75      # USD per 1M, introductory, through 2026-12-31
STD_IN, STD_OUT = 1.50, 7.50          # from 2027-01-01
METRICS = HERE / "metrics.jsonl"

def client():
    return describe.load_backend()[2]

def usage_dict(r):
    u = r.usage_metadata
    mods = {}
    for d in (u.prompt_tokens_details or []):
        mods[str(d.modality).split(".")[-1]] = d.token_count
    return {"input": u.prompt_token_count or 0, "output": u.candidates_token_count or 0,
            "thoughts": getattr(u, "thoughts_token_count", 0) or 0, "input_by_modality": mods}

def cost(u, pin=PRICE_IN, pout=PRICE_OUT):
    return u["input"] / 1e6 * pin + (u["output"] + u["thoughts"]) / 1e6 * pout

def call(cl, label, contents, system, schema=None, thinking="low", media_res=None):
    cfg = dict(system_instruction=system)
    if schema:
        cfg.update(response_mime_type="application/json", response_json_schema=schema)
    if thinking:
        cfg["thinking_config"] = types.ThinkingConfig(thinking_level=thinking)
    if media_res:
        cfg["media_resolution"] = media_res
    t = time.time()
    r = cl.models.generate_content(model=MODEL, contents=contents, config=types.GenerateContentConfig(**cfg))
    sec = time.time() - t
    u = usage_dict(r)
    rec = {"label": label, "model": MODEL, "thinking_level": thinking or "default(unset)",
           "media_resolution": str(media_res).split(".")[-1] if media_res else "default(unset)",
           "seconds": round(sec, 1), **u,
           "usd_intro": round(cost(u), 6), "usd_standard": round(cost(u, STD_IN, STD_OUT), 6)}
    with METRICS.open("a") as f:
        f.write(json.dumps(rec) + "\n")
    print(rec["label"], rec["input"], rec["output"], rec["thoughts"], rec["seconds"], file=sys.stderr)
    return r, rec
