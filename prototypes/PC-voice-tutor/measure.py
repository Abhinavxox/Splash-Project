"""Step 4: numbers + cost from out/*/script_usage.json and manifest.json. Prices: aistudio.google.com/docs/pricing, read 2026-12-18."""
import json
from common import OUT
PR = {"now": dict(s_in=.75, s_out=3.75, t_in=.5, t_out=9.0), "2027": dict(s_in=1.5, s_out=7.5, t_in=1.0, t_out=18.0)}
rows = []
for p in (22, 23, 52):
    u = json.loads((OUT / f"page-{p:03d}/script_usage.json").read_text())
    m = json.loads((OUT / f"page-{p:03d}/manifest.json").read_text()); s = m["stats"]
    r = dict(page=p, lines=len(m["lines"]), words=sum(l["words"] for l in m["lines"]), script_in=u["prompt_tokens"], script_out=u["output_tokens"],
             script_sec=u["seconds"], chars=s["chars"], tts_text_tokens=s["text_tokens"], tts_audio_tokens=s["audio_tokens"],
             audio_sec=s["audio_seconds"], tts_gen_sec=s["gen_seconds"])
    for k, pr in PR.items():
        sc = (r["script_in"] * pr["s_in"] + r["script_out"] * pr["s_out"]) / 1e6
        tc = (r["tts_text_tokens"] * pr["t_in"] + r["tts_audio_tokens"] * pr["t_out"]) / 1e6
        r["cost_script_" + k] = sc; r["cost_tts_" + k] = tc; r["cost_total_" + k] = sc + tc
    rows.append(r)
n = len(rows); avg = {k: sum(r[k] for r in rows) / n for k in rows[0] if k != "page"}
avg["cost_per_audio_min_now"] = avg["cost_total_now"] / (avg["audio_sec"] / 60)
avg["cost_per_audio_min_2027"] = avg["cost_total_2027"] / (avg["audio_sec"] / 60)
avg["lecture50_now"] = avg["cost_total_now"] * 50; avg["lecture50_2027"] = avg["cost_total_2027"] * 50
avg["lecture50_audio_min"] = avg["audio_sec"] * 50 / 60
out = {"slides": rows, "average": avg}
(OUT / "measurements.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
