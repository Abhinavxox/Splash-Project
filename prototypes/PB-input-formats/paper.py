"""P-B part 1: research paper. Pick pages with figures/equations by a free text heuristic,
describe at most 3 of them with Gemini."""
import json, pathlib, re, subprocess, sys
import common
from common import HERE, describe, types
pdf = HERE / "samples" / "resnet.pdf"
out = HERE / "out" / "paper"; out.mkdir(parents=True, exist_ok=True)
n = 12
scores = {}
for p in range(1, n + 1):
    t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True, text=True).stdout
    caps = len(re.findall(r"^(Figure|Table) \d+", t, re.M))
    eqs = len(re.findall(r"\(\d+\)\s*$", t, re.M))
    # non-text ink: render page, white-out every word box, count what dark pixels remain (figures, plots, diagrams)
    from PIL import Image, ImageDraw
    prefix = out / f"_t{p}"
    subprocess.run(["pdftoppm", "-gray", "-r", "50", "-singlefile", "-f", str(p), "-l", str(p), str(pdf), str(prefix)], check=True)
    im = Image.open(str(prefix) + ".pgm" if (out / f"_t{p}.pgm").exists() else str(prefix) + ".png").convert("L")
    bb = subprocess.run(["pdftotext", "-bbox", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True, text=True).stdout
    pw, ph = [float(x) for x in re.search(r'<page width="([\d.]+)" height="([\d.]+)"', bb).groups()]
    sx, sy = im.width / pw, im.height / ph
    dr = ImageDraw.Draw(im)
    for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"', bb):
        x0, y0, x1, y1 = [float(v) for v in m.groups()]
        dr.rectangle([x0*sx-1, y0*sy-1, x1*sx+1, y1*sy+1], fill=255)
    px = list(im.getdata()); ink = sum(1 for v in px if v < 200) / len(px)
    pathlib.Path(str(prefix) + ".pgm").unlink(missing_ok=True); pathlib.Path(str(prefix) + ".png").unlink(missing_ok=True)
    scores[p] = round(ink * 100 + caps + eqs, 2)  # ink percent + caption/equation line counts
chosen = sorted(sorted(scores, key=lambda p: (-scores[p], p))[:3])
json.dump({"scores": scores, "chosen": chosen}, open(out / "page_scores.json", "w"), indent=1)
cl = common.client(); res = {}
for p in chosen:
    png = out / f"page-{p:03d}.png"
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-singlefile", "-f", str(p), "-l", str(p), str(pdf), str(png.with_suffix(""))], check=True)
    txt = subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True, text=True).stdout.strip()
    r, rec = common.call(cl, f"paper_page_{p}", [types.Part.from_bytes(data=png.read_bytes(), mime_type="image/png"),
        f"Text layer of this slide (may be empty or incomplete):\n{txt}"], describe.PROMPT, describe.SCHEMA, "low")
    d = json.loads(r.text); d["page"] = p
    res[p] = d
json.dump(res, open(out / "descriptions.json", "w"), indent=1)
