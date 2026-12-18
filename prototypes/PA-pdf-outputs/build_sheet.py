"""Builds output-sheet.html from prototype/out/lecture2 (existing outputs, no model calls)."""
import json, html, pathlib
R = pathlib.Path(__file__).parent
S = R.parent.parent / "prototype/out/lecture2"
pre = (S/"braille/cs231n_lecture2-preview.txt").read_text().split("\f")
brf = (S/"braille/cs231n_lecture2.brf").read_text().split("\f")
e = html.escape
# group braille pages by slide: a new slide starts at a page whose ASCII text begins with ",SLIDE #"
ul = [l for x in pre for l in x.split("\n")]; al = [l for x in brf for l in x.split("\n")]
assert len(ul) == len(al)
groups = []
for u, a in zip(ul, al):
    if a.startswith(",SLIDE #"): groups.append([])
    if groups: groups[-1].append((u, a))
slides = [22, 23, 52]
out = ["""<!doctype html><html lang="en"><meta charset="utf-8"><title>P-A output sheet</title><style>
@page{size:A4 landscape;margin:8mm}body{font:11px/1.35 Helvetica,Arial,sans-serif;margin:0;color:#111}
h1{font-size:15px;margin:0 0 4px}.sec{page-break-after:always}.sec:last-child{page-break-after:auto}
.grid{display:grid;grid-template-columns:1fr 1.25fr 1.1fr 0.9fr;gap:8px}
.col{border:1px solid #bbb;padding:5px;}.col h2{font-size:11px;margin:0 0 4px;background:#eee;padding:2px}
img{width:100%;border:1px solid #888}.tac{background:#fff}
pre{font:7.5px/1.15 'Apple Braille','Menlo',monospace;white-space:pre;margin:0}
.a{font-size:7px}.m{background:#f6f6f6;padding:2px;margin:2px 0}ul{margin:2px 0;padding-left:14px}
</style><body>
<p style="margin:0 0 4px">Prototype P-A output sheet. Source: prototype/out/lecture2 (CS231n lecture 2, pages 22, 23, 52). Braille: UEB grade 2, 32 cells per line, 25 lines per page.</p>"""]
for n, g in zip(slides, groups):
    d = json.load(open(S/f"descriptions/page-{n:03d}.json"))
    parts = d["parts"] if isinstance(d["parts"], list) else [d["parts"]]
    math = "".join(f'<div class="m">{e(m["latex"])}<br><i>{e(m["spoken_context"])}</i></div>' for m in d.get("math", []))
    tabs = "".join(f'<div class="m"><b>{e(t.get("caption",""))}</b><br>' + "<br>".join(" ".join(r) for r in t["rows"]) + "</div>" for t in d.get("tables", []))
    uni = "\n".join(u for u, _ in g); asc = "\n".join(a for _, a in g)
    out.append(f'''<div class="sec"><h1>Slide {n}</h1><div class="grid">
<div class="col"><h2>Original slide</h2><img src="assets/slide-{n:03d}.png" alt="Slide {n}"></div>
<div class="col"><h2>Accessible explanation</h2><b>Overview.</b> {e(d["overview"])}<br><b>Parts.</b><ul>{"".join(f"<li>{e(p)}</li>" for p in parts)}</ul>
<b>Relations.</b> {e(d["relationships"])}<br><b>Math.</b>{math or " none"}{('<b>Tables.</b>'+tabs) if tabs else ""}</div>
<div class="col"><h2>Braille, Unicode preview ({len(g)} lines)</h2><pre>{e(uni)}</pre></div>
<div class="col"><h2>Braille, BRF ASCII</h2><pre class="a">{e(asc)}</pre><h2 style="margin-top:6px">Tactile PNG (Monarch)</h2><img class="tac" src="assets/tactile-{n:03d}.png" alt="Tactile image"></div>
</div></div>''')
out.append("</body></html>")
(R/"output-sheet.html").write_text("\n".join(out))
