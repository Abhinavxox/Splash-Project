"""Braille output for a processed lecture (P2, requirement R3).

Usage:
  python3 braille.py OUT_DIR [--width 32] [--lines 25] [--no-graphics]

OUT_DIR is a folder made by run.py (descriptions/ and images/). Writes OUT_DIR/braille/:
  <name>.brf               Braille Ready File (North American ASCII braille, UEB grade 2).
                           Opens on refreshable displays, the APH Monarch and embossers.
  <name>-preview.txt       The same braille as Unicode braille cells, for sighted checkers.
  graphics/page-NNN.png    Simplified black-and-white slide image for the Monarch's
                           Tactile Viewer (it opens PNG). Not checked by a braille reader.
  check.csv                Back-translation check per slide (see below).

Design (prototypes/P2-braille/DESIGN.md):
  - liblouis does the translation (lou_translate). We do not write our own translator.
  - Text: UEB grade 2 (en-ueb-g2.ctb), the code used in Canada and the US for literary braille.
  - Math: the LaTeX source in UEB grade 1 (no contractions), so every symbol is kept.
    This is NOT UEB technical or Nemeth math. That needs MathCAT and a braille reader to check.
  - Width 32 cells: one Monarch line. Use --width 40 for most 40-cell displays and embossers.
  - Check: every slide is translated back to print and we test that its numbers and
    labels survive. This checks the tool chain, not whether braille readers find it good.
"""
import argparse
import csv
import json
import pathlib
import re
import shutil
import subprocess
import sys

TEXT_TABLE = "en-us-brf.dis,en-ueb-g2.ctb"
MATH_TABLE = "en-us-brf.dis,en-ueb-g1.ctb"
# North American ASCII braille, in Unicode braille order U+2800..U+283F.
ASCII_BRAILLE = " A1B'K2L@CIF/MSP\"E3H9O6R^DJG>NTQ,*5<-U8V.%[$+X!&;:4\\0Z7(_?W]#Y)="
FORM_FEED = "\f"


class BrailleError(Exception):
    pass


def require_liblouis():
    if not shutil.which("lou_translate"):
        raise BrailleError("liblouis is not installed (brew install liblouis)")


def lou(text, table, backward=False):
    """Translate one string with liblouis. Newlines are handled line by line."""
    args = ["lou_translate", "--backward" if backward else "--forward", table]
    # lou_translate reads backslash escapes in its input ("\s", "\x41"), so a literal
    # backslash (LaTeX commands; the braille sign for "ou") must be doubled.
    r = subprocess.run(args, input=text.replace("\\", "\\\\"), capture_output=True, text=True)
    if r.returncode != 0:
        raise BrailleError(f"lou_translate failed: {r.stderr.strip()}")
    return r.stdout.rstrip("\n")


def to_unicode(ascii_braille):
    """ASCII braille (BRF) to Unicode braille cells, for on-screen preview."""
    out = []
    for ch in ascii_braille:
        i = ASCII_BRAILLE.find(ch.upper())
        out.append(chr(0x2800 + i) if i >= 0 else ch)
    return "".join(out)


def wrap(braille, width):
    """Wrap one braille paragraph at spaces into lines of at most `width` cells."""
    lines, cur = [], ""
    for word in braille.split(" "):
        while len(word) > width:  # very long word: hard split
            if cur:
                lines.append(cur)
                cur = ""
            lines.append(word[:width])
            word = word[width:]
        if not cur:
            cur = word
        elif len(cur) + 1 + len(word) <= width:
            cur += " " + word
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def paginate(lines, per_page):
    """Insert a form feed every `per_page` lines, as BRF files do."""
    pages = [lines[i:i + per_page] for i in range(0, len(lines), per_page)] or [[]]
    return (FORM_FEED).join("\r\n".join(p) + "\r\n" for p in pages)


def slide_paragraphs(page, d):
    """The print text for one slide, in the same order as the HTML page."""
    if d.get("items"):  # structured pipeline: the page in reading order, Lectern's words marked
        paras, in_lectern = [("text", f"Slide {page}.")], False
        for it in d["items"]:
            if it.get("kind") == "figure_label":
                continue
            if it["source"] == "lectern" and not in_lectern:
                paras.append(("text", "Enhanced by Lectern:"))
            in_lectern = it["source"] == "lectern"
            if it.get("kind") == "equation":
                paras.append(("math", it.get("latex") or it["text"]))
            elif it.get("rows"):
                for i, row in enumerate(it["rows"], 1):
                    paras.append(("text", f"Row {i}: " + ", ".join(str(v) for v in row)))
            else:
                paras.append(("text", it["text"]))
        return [(k, x.strip()) for k, x in paras if x and x.strip()]
    paras = [("text", f"Slide {page}."), ("text", d.get("overview", ""))]
    for p in d.get("parts", []):
        paras.append(("text", f"Part: {p}"))
    if d.get("relationships"):
        paras.append(("text", f"How the parts relate: {d['relationships']}"))
    for m in d.get("math", []):
        paras.append(("text", f"Formula: {m.get('spoken_context', '')}"))
        paras.append(("math", m.get("latex", "")))
    for t in d.get("tables", []):
        paras.append(("text", f"Table: {t.get('caption', '')}"))
        for i, row in enumerate(t.get("rows", []), 1):
            paras.append(("text", f"Row {i}: " + ", ".join(str(v) for v in row)))
    return [(k, s.strip()) for k, s in paras if s and s.strip()]


def key_tokens(text):
    """Numbers and capitalised labels that must survive translation."""
    nums = re.findall(r"\d+(?:\.\d+)?", text)
    return nums


def words(text):
    return re.findall(r"[a-z]+", text.lower())


def check_slide(page, paras):
    """Back-translate each paragraph; report numbers and words that did not survive."""
    lost, total, w_total, w_lost = [], 0, 0, []
    for kind, s in paras:
        table = MATH_TABLE if kind == "math" else TEXT_TABLE
        back = lou(lou(s, table), table, backward=True)
        for tok in key_tokens(s):
            total += 1
            if tok not in back:
                lost.append(tok)
        back_words = set(words(back))
        for w in words(s):
            w_total += 1
            if w not in back_words:
                w_lost.append(w)
    return {"page": page, "numbers": total, "numbers_lost": len(lost), "lost": " ".join(lost),
            "words": w_total, "words_lost": len(w_lost), "words_lost_list": " ".join(w_lost)}


def tactile_png(src, dst, max_side=800):
    """Simplified black-and-white slide image for a tactile viewer.

    We reduce the slide to strong black and white, which a tactile viewer turns into
    raised and flat pins. The pin count of the target display is not assumed here.
    """
    from PIL import Image, ImageOps
    img = Image.open(src).convert("L")
    img = ImageOps.autocontrast(img)
    img.thumbnail((max_side, max_side))
    bw = img.point(lambda v: 0 if v < 128 else 255, mode="1")
    bw.save(dst)


def build(out_dir, width=32, per_page=25, graphics=True):
    require_liblouis()
    out_dir = pathlib.Path(out_dir)
    descs = sorted((out_dir / "descriptions").glob("page-*.json"))
    if not descs:
        raise BrailleError(f"no descriptions in {out_dir}/descriptions (run run.py first)")
    html = next(out_dir.glob("*-accessible.html"), None)
    name = html.name.replace("-accessible.html", "") if html else out_dir.name
    bdir = out_dir / "braille"
    (bdir / "graphics").mkdir(parents=True, exist_ok=True)

    lines, checks = [], []
    for f in descs:
        page = int(f.stem.split("-")[1])
        d = json.loads(f.read_text())
        paras = slide_paragraphs(page, d)
        for kind, s in paras:
            braille = lou(s, MATH_TABLE if kind == "math" else TEXT_TABLE)
            lines.extend(wrap(braille, width))
        lines.append("")  # blank line between slides
        checks.append(check_slide(page, paras))
        img = out_dir / "images" / f"page-{page:03d}.png"
        if graphics and img.exists() and d.get("has_visual"):
            tactile_png(img, bdir / "graphics" / f"page-{page:03d}.png")

    brf = paginate(lines, per_page)
    (bdir / f"{name}.brf").write_text(brf, encoding="ascii", newline="")
    (bdir / f"{name}-preview.txt").write_text(to_unicode(brf.replace("\r\n", "\n")), encoding="utf-8")
    with (bdir / "check.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["page", "numbers", "numbers_lost", "lost", "words", "words_lost", "words_lost_list"])
        w.writeheader()
        w.writerows(checks)
    return bdir, name, checks


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out_dir")
    ap.add_argument("--width", type=int, default=32, help="cells per line (Monarch 32, most displays 40)")
    ap.add_argument("--lines", type=int, default=25, help="lines per braille page")
    ap.add_argument("--no-graphics", action="store_true", help="skip tactile PNGs")
    args = ap.parse_args()
    try:
        bdir, name, checks = build(args.out_dir, args.width, args.lines, not args.no_graphics)
    except BrailleError as e:
        sys.exit(f"error: {e}")
    nums = sum(c["numbers"] for c in checks)
    lost = sum(c["numbers_lost"] for c in checks)
    wt = sum(c["words"] for c in checks)
    wl = sum(c["words_lost"] for c in checks)
    print(f"Wrote {bdir}/{name}.brf ({len(checks)} slides). Back-translation: "
          f"{nums - lost}/{nums} numbers and {wt - wl}/{wt} words kept.")


if __name__ == "__main__":
    main()
