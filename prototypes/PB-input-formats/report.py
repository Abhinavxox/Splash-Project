"""Compute cost tables from metrics.jsonl and build outputs.html."""
import html, json, re, subprocess
from pathlib import Path
H = Path(__file__).parent; e = html.escape
M = [json.loads(l) for l in (H / "metrics.jsonl").read_text().splitlines()]
PI, PO, SI, SO = 0.75, 3.75, 1.50, 7.50
def usd(i, o, a=PI, b=PO): return i / 1e6 * a + o / 1e6 * b
def grp(prefix): return [m for m in M if m["label"].startswith(prefix)]
DUR = 477.47; MIN = DUR / 60
paper = grp("paper_page_")
pi = sum(m["input"] for m in paper) / 3; po = sum(m["output"] + m["thoughts"] for m in paper) / 3
vis = [m for m in paper if m["output"] > 100]
A = grp("video_A_"); Ai = sum(m["input"] for m in A); Ao = sum(m["output"] + m["thoughts"] for m in A)
def B(label): m = next(x for x in M if x["label"] == label); return m["input"], m["output"] + m["thoughts"], m["seconds"]
vid = {
 "A frames+captions (6 frames, think low)": (Ai, Ao, sum(m["seconds"] for m in A) + 1.5),
 "B file, config media_res low, think low": B("video_B_file_res-low_think-low"),
 "B file, config media_res default, think low": B("video_B_file_res-default_think-low"),
 "B file, media_res low, think default": B("video_B_file_res-low_think-default"),
 "B file, media_res default, think default": B("video_B_file_res-default_think-default"),
 "B file, per-part media_res LOW, think low": B("video_B_file_perpart-MEDIA_RESOLUTION_LOW_think-low"),
 "B file, per-part media_res HIGH, think low": B("video_B_file_perpart-MEDIA_RESOLUTION_HIGH_think-low"),
 "B YouTube URL, think low": B("video_B_youtube_url_think-low"),
}
cost = {"duration_s": DUR, "pages": {}, "video": {}}
cost["pages"]["figure_page_avg"] = dict(input=pi, output=po, usd_intro=usd(pi, po), usd_std=usd(pi, po, SI, SO))
cost["pages"]["paper_3_pages_total"] = dict(input=pi*3, output=po*3, usd_intro=usd(pi*3, po*3), usd_std=usd(pi*3, po*3, SI, SO))
for k, (i, o, s) in vid.items():
    mult = 3600 / DUR
    cost["video"][k] = dict(input=i, output=o, seconds=round(s, 1), in_per_min=i / MIN, out_per_min=o / MIN,
        usd_video_intro=usd(i, o), usd_per_min_intro=usd(i, o) / MIN, usd_hour_intro=usd(i, o) * mult,
        usd_hour_std=usd(i, o, SI, SO) * mult, in_hour=i * mult, out_hour=o * mult)
(H / "costs.json").write_text(json.dumps(cost, indent=1))
for k, v in cost["video"].items(): print(k, round(v["in_per_min"]), round(v["out_per_min"]), round(v["usd_per_min_intro"], 5), round(v["usd_hour_intro"], 3), round(v["usd_hour_std"], 3), v["seconds"])
print(cost["pages"])

# ---------- HTML ----------
def mathml(l):
    o = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--math-method=mathml"], input=f"$${l}$$", capture_output=True, text=True).stdout
    m = re.search(r"<math.*</math>", o, re.S); return m.group(0) if m else e(l)
def slide(title, d, img=None):
    s = f"<section><h3>{e(title)}</h3>"
    if img: s += f'<img src="{img}" alt="Rendered page for the sighted reader" class="thumb">'
    if not d.get("has_visual", True): return s + f"<p><em>Skipped: model reported no visual or equation content ({e(d['overview'])})</em></p></section>"
    s += f"<p>{e(d['overview'])}</p><ul>" + "".join(f"<li>{e(p)}</li>" for p in d["parts"]) + f"</ul><p>{e(d['relationships'])}</p>"
    for m in d["math"]: s += f"<p>{mathml(m['latex'])} <br><small>LaTeX: <code>{e(m['latex'])}</code>. {e(m['spoken_context'])}</small></p>"
    for t in d["tables"]:
        s += f"<table><caption>{e(t['caption'])}</caption>" + "".join("<tr>" + "".join(f"<td>{e(str(c))}</td>" for c in r) + "</tr>" for r in t["rows"][:6]) + "</table>"
    return s + "</section>"
paper_d = json.load(open(H / "out/paper/descriptions.json")); math_d = json.load(open(H / "out/math/descriptions.json"))
a = json.load(open(H / "out/video/approach_A.json")); b = json.load(open(H / "out/video/approach_B.json"))
mmss = lambda t: f"{int(t//60):02d}:{int(t%60):02d}"
h = ["<!doctype html><html lang='en'><head><meta charset='utf-8'><title>Lectern P-B: sample outputs per input format</title><style>body{font:15px/1.5 system-ui;max-width:900px;margin:2em auto;padding:0 1em;color:#111}section{border:1px solid #bbb;padding:.6em 1em;margin:1em 0;break-inside:avoid}img.thumb{float:right;width:180px;margin:0 0 .5em 1em;border:1px solid #888}table{border-collapse:collapse;font-size:13px;margin:.5em 0}td,th{border:1px solid #999;padding:2px 6px}code{background:#eee}h2{border-bottom:2px solid #333;margin-top:1.5em}.note{background:#fff4d6;border-left:4px solid #b80;padding:.4em .8em}</style></head><body>",
     "<h1>Lectern prototype P-B: different input formats</h1><p>Real model output from gemini-3.6-flash, thinking level low. Nothing here is hand-edited.</p>"]
h.append("<h2>1. Research paper (arXiv 1512.03385, ResNet, 12 pages; 3 pages sent)</h2>")
for p, d in paper_d.items(): h.append(slide(f"Page {p}", d, f"out/paper/page-{int(p):03d}.png"))
h.append("<p class='note'>Page 11 was flagged by the ink heuristic but the model found no figure: a false positive that cost one call.</p>")
h.append("<h2>2. Math-heavy pages</h2>")
h.append(slide("Lecture 2, slide 52 (linear classifier)", math_d["lecture2_slide52"], "../../prototype/out/lecture2/images/page-052.png"))
h.append(f"<p>LaTeX checks on slide 52: {json.dumps(math_d['lecture2_slide52']['latex_checks'])}</p>")
h.append("<p class='note'><b>Miss found:</b> ResNet page 3 carries Eqn.(1) and Eqn.(2) in its text, yet the model returned has_visual=false and no math. The text-only rule in the prompt dropped the equations. This must be fixed by sending text-layer equations through the math path.</p>")
h.append(f"<h2>3a. YouTube video, approach A: scene-change frames + captions ('Large Language Models explained briefly', 7:57)</h2><p>ffmpeg found {a['scene_cuts_found']} cuts in {a['scene_clusters']} clusters; {len(a['frames'])} frames kept (cap 6).</p>")
for f in a["frames"]:
    h.append(f"<section><h3>At {mmss(f['t'])} the screen shows</h3><img class='thumb' src='out/video/frames/{f['frame']}' alt='frame'><p>{e(f['overview'])}</p><ul>" + "".join(f"<li>{e(x)}</li>" for x in f["parts"]) + f"</ul><p>{e(f['relationships'])}</p><p><b>Adds to the captions:</b> {e(f['adds_to_captions'])}</p><p><small>Caption nearby: {e(f['captions'][:220])}</small></p></section>")
h.append("<h2>3b. Approach B: whole video sent to the model (media_resolution low, thinking low; first 5 of 10 sections)</h2>")
for s in b[0]["sections"][:5]:
    h.append(f"<section><h3>At {e(s['start'])} the video shows</h3><p>{e(s['visual_description'])}</p><p><b>Adds to speech:</b> {e(s['adds_to_speech'])}</p></section>")
h.append("<h2>4. Measured cost</h2><table><tr><th>Run</th><th>Input tok</th><th>Output+think tok</th><th>Seconds</th><th>In tok/min</th><th>USD/min (intro)</th><th>USD/1h (intro)</th><th>USD/1h (standard)</th></tr>")
for k, v in cost["video"].items():
    h.append(f"<tr><td>{e(k)}</td><td>{v['input']}</td><td>{v['output']}</td><td>{v['seconds']}</td><td>{v['in_per_min']:.0f}</td><td>{v['usd_per_min_intro']:.4f}</td><td>{v['usd_hour_intro']:.2f}</td><td>{v['usd_hour_std']:.2f}</td></tr>")
h.append("</table><p>Prices: ai.google.dev/gemini-api/docs/pricing, read 2026-12-18: $0.75 in / $3.75 out per 1M through 2026-12-31, $1.50 / $7.50 from 2027-01-01. Hour figures are linear projections of one 8-minute video.</p></body></html>")
(H / "outputs.html").write_text("\n".join(h))
