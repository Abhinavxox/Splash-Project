"""P-B part 3: math-heavy pages. Describe, then run LaTeX checks (pandoc MathML conversion + brace balance + KaTeX-style sanity)."""
import json, subprocess, re
import common
from common import HERE, describe, types
out = HERE / "out" / "math"; out.mkdir(parents=True, exist_ok=True)
cl = common.client()
src = {"lecture2_slide52": HERE.parent.parent / "prototype/out/lecture2/images/page-052.png"}
pdf = HERE / "samples/resnet.pdf"
png = out / "resnet_p3.png"
subprocess.run(["pdftoppm", "-png", "-r", "110", "-singlefile", "-f", "3", "-l", "3", str(pdf), str(png.with_suffix(""))], check=True)
src["resnet_page3_equations"] = png
res = {}
for name, path in src.items():
    r, rec = common.call(cl, f"math_{name}", [types.Part.from_bytes(data=path.read_bytes(), mime_type="image/png"),
        "Text layer of this slide (may be empty or incomplete):\n"], describe.PROMPT, describe.SCHEMA, "low")
    d = json.loads(r.text)
    checks = []
    for m in d["math"]:
        L = m["latex"]
        p = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--math-method=mathml"], input=f"$${L}$$", capture_output=True, text=True)
        ok_pandoc = p.returncode == 0 and "<math" in p.stdout and "merror" not in p.stdout and "texerror" not in p.stdout
        checks.append({"latex": L, "pandoc_mathml_ok": ok_pandoc, "braces_balanced": L.count("{") == L.count("}"),
                       "has_spoken_context": bool(m["spoken_context"].strip())})
    d["latex_checks"] = checks
    res[name] = d
json.dump(res, open(out / "descriptions.json", "w"), indent=1)
for n, d in res.items():
    print(n, [(c["latex"][:50], c["pandoc_mathml_ok"], c["braces_balanced"]) for c in d["latex_checks"]])
