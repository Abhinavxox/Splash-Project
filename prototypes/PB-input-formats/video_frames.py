"""P-B part 2a: approach A = scene-change frames + captions. Max 6 frames."""
import json, re, subprocess, time
import common
from common import HERE, describe, types
vid = HERE / "samples/video/lecture.mp4"; vtt = HERE / "samples/video/lecture.en.vtt"
out = HERE / "out/video"; (out / "frames").mkdir(parents=True, exist_ok=True)
MAXF = 6
def ts(s):
    h, m, x = s.split(":"); return int(h) * 3600 + int(m) * 60 + float(x)
t0 = time.time()
log = subprocess.run(["ffmpeg", "-v", "info", "-i", str(vid), "-vf", "select='gt(scene,0.1)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
times = [float(x) for x in re.findall(r"pts_time:([\d.]+)", log)]
clusters = []                       # merge bursts of cuts within 5 s (animations) into one scene
for t in times:
    if clusters and t - clusters[-1][-1] < 5: clusters[-1].append(t)
    else: clusters.append([t])
starts = [c[0] for c in clusters]
if len(starts) > MAXF:             # evenly spaced pick down to the cap
    starts = [starts[round(i * (len(starts) - 1) / (MAXF - 1))] for i in range(MAXF)]
detect_s = time.time() - t0
# captions
cues = []
for blk in re.split(r"\n\n+", vtt.read_text()):
    m = re.match(r"([\d:.]+) --> ([\d:.]+)\n(.*)", blk, re.S)
    if m and "criblate" not in m.group(3): cues.append((ts(m.group(1)), ts(m.group(2)), " ".join(m.group(3).split())))
def near(t, w=12): return " ".join(c[2] for c in cues if c[0] >= t - w and c[0] <= t + w)
SCHEMA = {"type": "object", "properties": {"overview": {"type": "string"}, "parts": {"type": "array", "items": {"type": "string"}},
    "relationships": {"type": "string"}, "adds_to_captions": {"type": "string"}},
    "required": ["overview", "parts", "relationships", "adds_to_captions"]}
SYS = describe.PROMPT.split("Rules:")[0].replace("one lecture slide", "one frame of a lecture video") + """Rules:
- You get the frame and the captions spoken around it. Describe only what is VISIBLE and what the captions do not already say.
- Never rely on visual comparison or colour alone. State structure, position and relationships explicitly. Read every label exactly.
- overview: 1-3 sentences. parts: each labelled element. relationships: how they connect.
- adds_to_captions: the information a listener of the captions alone would miss."""
cl = common.client(); frames = []
for i, t in enumerate(starts):
    f = out / "frames" / f"frame-{i+1}-{int(t):04d}s.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t + 0.3), "-i", str(vid), "-frames:v", "1", "-q:v", "3", str(f)], check=True)
    cap = near(t)
    r, rec = common.call(cl, f"video_A_frame_{i+1}_at_{int(t)}s", [types.Part.from_bytes(data=f.read_bytes(), mime_type="image/jpeg"),
        f"Captions around {int(t//60)}:{int(t%60):02d}:\n{cap}"], SYS, SCHEMA, "low")
    d = json.loads(r.text); d.update(t=t, frame=f.name, captions=cap, tokens=rec["input"], out_tokens=rec["output"])
    frames.append(d)
json.dump({"duration_s": 477.47, "scene_cuts_found": len(times), "scene_clusters": len(clusters), "detect_seconds": round(detect_s, 1), "frames": frames},
          open(out / "approach_A.json", "w"), indent=1)
