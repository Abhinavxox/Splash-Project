"""Other inputs (week 10, from prototypes/PB-input-formats): research papers and YouTube videos.

Paper: pick the pages that have figures, tables or equations (a free text and ink heuristic),
then run the normal pipeline on those pages with describe kind "paper". Fix for the week 9 miss:
equations written inside body text now count as a reason to describe a page, and the paper
prompt says they are math even when the rest of the page is text.

Video: download the video and its English captions with yt-dlp, find scene changes with ffmpeg,
turn up to MAX_FRAMES frames into "slides" (image + the captions spoken around it), and describe
each frame with describe kind "video". The result is a normal lecture folder, so Explain, Ask,
Listen, accuracy check and review all work on it.

Needs: pdftotext/pdftoppm (poppler), ffmpeg, yt-dlp. None of these exist on Vercel.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

import describe

MAX_FRAMES = 12
CAPTION_WINDOW = 12  # seconds either side of a frame
YOUTUBE_HOSTS = {"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be", "music.youtube.com"}


class InputError(Exception):
    """A problem to tell the user in plain words."""


# ---------------------------------------------------------------- research papers

# Display equation lines: an equation number at the end of a line, or a short line with several math symbols.
EQ_NUMBER_RE = re.compile(r"\(\d+\)\s*$", re.M)
EQ_MENTION_RE = re.compile(r"\bEqns?\.?\s*\(\d+\)|\bEquations?\s+\(?\d+\)?")
MATH_CHARS = set("=∑∫≤≥≈≠∈∂√×∞∇±→⊙")
CAPTION_RE = re.compile(r"^(Figure|Fig\.|Table)\s*\d+", re.M)


def text_signals(text):
    """Counts that suggest a page needs describing: captions and equations (numbered, mentioned, or symbol-dense lines)."""
    caps = len(CAPTION_RE.findall(text))
    eq_lines = len(EQ_NUMBER_RE.findall(text)) + len(EQ_MENTION_RE.findall(text))
    for line in text.splitlines():
        s = line.strip()
        if 3 <= len(s) <= 80 and sum(c in MATH_CHARS for c in s) >= 2:
            eq_lines += 1
    return {"captions": caps, "equations": eq_lines}


def ink_percent(pdf, page):
    """Share of dark pixels left after whiting out every word box: figures, plots, rules. Needs Pillow."""
    from PIL import Image, ImageDraw
    with tempfile.TemporaryDirectory() as tmp:
        prefix = pathlib.Path(tmp) / "p"
        subprocess.run(["pdftoppm", "-gray", "-r", "50", "-singlefile", "-f", str(page), "-l", str(page), str(pdf), str(prefix)],
                       check=True, capture_output=True)
        im = Image.open(next(pathlib.Path(tmp).glob("p.*"))).convert("L")
    bb = subprocess.run(["pdftotext", "-bbox", "-f", str(page), "-l", str(page), str(pdf), "-"],
                        capture_output=True, text=True, check=True).stdout
    m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', bb)
    if not m:
        return 0.0
    sx, sy = im.width / float(m.group(1)), im.height / float(m.group(2))
    dr = ImageDraw.Draw(im)
    for w in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"', bb):
        x0, y0, x1, y1 = (float(v) for v in w.groups())
        dr.rectangle([x0 * sx - 1, y0 * sy - 1, x1 * sx + 1, y1 * sy + 1], fill=255)
    px = list(im.getdata())
    return 100 * sum(1 for v in px if v < 200) / len(px)


def select_paper_pages(pdf, n_pages, max_pages=10, text_of=None, ink_of=None):
    """Pages worth describing, in page order. A page qualifies with a caption, an equation, or more than 1% non-text ink.
    If more than max_pages qualify, the highest scores win. Returns (pages, scores)."""
    text_of = text_of or (lambda p: subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"],
                                                   capture_output=True, text=True).stdout)
    ink_of = ink_of or (lambda p: ink_percent(pdf, p))
    scores = {}
    for p in range(1, n_pages + 1):
        s = text_signals(text_of(p))
        ink = ink_of(p)
        qualifies = s["captions"] > 0 or s["equations"] > 0 or ink > 1.0
        scores[p] = {"score": round(ink + s["captions"] + s["equations"], 2), "qualifies": qualifies, **s, "ink": round(ink, 2)}
    best = sorted((p for p in scores if scores[p]["qualifies"]), key=lambda p: (-scores[p]["score"], p))[:max_pages]
    return sorted(best), scores


# ---------------------------------------------------------------- YouTube

def check_youtube_url(url):
    """Return the cleaned URL or raise InputError. Only YouTube addresses are accepted."""
    u = urllib.parse.urlparse((url or "").strip())
    if u.scheme not in ("http", "https") or (u.hostname or "").lower() not in YOUTUBE_HOSTS:
        raise InputError("Please paste a YouTube address (youtube.com or youtu.be).")
    if u.hostname.lower() == "youtu.be":
        vid = u.path.strip("/")
    else:
        vid = urllib.parse.parse_qs(u.query).get("v", [""])[0] or (u.path.split("/")[-1] if "/shorts/" in u.path else "")
    if not re.fullmatch(r"[A-Za-z0-9_-]{6,20}", vid or ""):
        raise InputError("That YouTube address has no video in it.")
    return f"https://www.youtube.com/watch?v={vid}", vid


def _ts(s):
    h, m, x = s.split(":") if s.count(":") == 2 else ("0", *s.split(":"))
    return int(h) * 3600 + int(m) * 60 + float(x)


def parse_vtt(text):
    """[(start, end, text)] from a WebVTT file. Duplicate roll-up lines (auto captions) are collapsed."""
    cues = []
    for blk in re.split(r"\n\n+", text.replace("\r", "")):
        m = re.search(r"([\d:.]+) --> ([\d:.]+)[^\n]*\n(.*)", blk, re.S)
        if not m:
            continue
        t = " ".join(re.sub(r"<[^>]+>", "", m.group(3)).split())
        if t and (not cues or cues[-1][2] != t):
            cues.append((_ts(m.group(1)), _ts(m.group(2)), t))
    return cues


def captions_near(cues, t, window=CAPTION_WINDOW):
    return " ".join(c[2] for c in cues if t - window <= c[0] <= t + window)


def pick_frames(times, max_frames=MAX_FRAMES, merge_within=5.0):
    """Scene-cut times -> frame times. Cuts closer than merge_within seconds are one scene (animations
    produce many cuts); more than max_frames scenes are thinned evenly. Always at least frame 0:00 if empty."""
    clusters = []
    for t in sorted(times):
        if clusters and t - clusters[-1][-1] < merge_within:
            clusters[-1].append(t)
        else:
            clusters.append([t])
    starts = [c[0] for c in clusters] or [0.0]
    if len(starts) > max_frames:
        starts = [starts[round(i * (len(starts) - 1) / (max_frames - 1))] for i in range(max_frames)] if max_frames > 1 else starts[:1]
    return starts


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def _tool(name):
    """yt-dlp lives next to this Python in a virtualenv; fall back to PATH."""
    exe = pathlib.Path(sys.executable).parent / name
    return str(exe) if exe.exists() else (shutil.which(name) or name)


def download(url, tmp):
    """yt-dlp: a small mp4 and English captions. Returns (video path, vtt path or None, title)."""
    tmp = pathlib.Path(tmp)
    r = subprocess.run([_tool("yt-dlp"), "--no-playlist", "-f", "worstvideo[height>=360][ext=mp4]/best[height<=480][ext=mp4]/worst[ext=mp4]/worst",
                        "--write-subs", "--write-auto-subs", "--sub-langs", "en,en-US,en-GB,en-orig", "--sub-format", "vtt",
                        "--print", "title", "--no-simulate", "-o", str(tmp / "video.%(ext)s"), url],
                       capture_output=True, text=True, timeout=600)
    video = next((p for p in tmp.glob("video.*") if p.suffix in (".mp4", ".webm", ".mkv")), None)
    # yt-dlp exits with an error when only the captions fail (for example HTTP 429); the video is still usable.
    if not video:
        raise InputError("Could not download that video. It may be private, age-restricted, or YouTube may be blocking downloads.")
    vtt = next(tmp.glob("video*.vtt"), None)
    return video, vtt, (r.stdout.strip().splitlines() or ["YouTube video"])[0]


def scene_times(video, threshold=0.1):
    log = subprocess.run(["ffmpeg", "-v", "info", "-i", str(video), "-vf", f"select='gt(scene,{threshold})',showinfo", "-an", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return [float(x) for x in re.findall(r"pts_time:([\d.]+)", log)]


def grab_frame(video, t, dest):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t + 0.3), "-i", str(video), "-frames:v", "1", str(dest)],
                   check=True, capture_output=True)


def video_to_lecture(url, out, client, max_frames=MAX_FRAMES, fetch=None, scenes=None, grab=None, log=print):
    """Build a lecture folder (images/, descriptions/, slides.json, source.json) from a YouTube URL.
    fetch, scenes and grab can be replaced in tests. Returns the list of frame times."""
    clean, vid = check_youtube_url(url)
    out = pathlib.Path(out)
    (out / "images").mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        video, vtt, title = (fetch or download)(clean, tmp)
        cues = parse_vtt(pathlib.Path(vtt).read_text(errors="replace")) if vtt else []
        times = pick_frames((scenes or scene_times)(video), max_frames)
        slides = []
        for n, t in enumerate(times, 1):
            img = out / "images" / f"page-{n:03d}.png"
            (grab or grab_frame)(video, t, img)
            caps = captions_near(cues, t)
            d, _ = describe.describe(client, img, caps or "(no captions)", out / "descriptions" / f"page-{n:03d}.json", kind="video")
            slides.append({"page": n, "title": f"At {mmss(t)}", "text": caps, "image": f"images/page-{n:03d}.png", "time_s": round(t, 1)})
            log(f"frame {n} at {mmss(t)} done")
    (out / "slides.json").write_text(json.dumps(slides, indent=2))
    (out / "source.json").write_text(json.dumps({"kind": "youtube", "url": clean, "video_id": vid, "title": title,
                                                  "captions": bool(cues), "frames": len(slides)}, indent=2))
    return times
