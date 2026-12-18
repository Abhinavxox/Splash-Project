"""P-B part 2c: per-part media_resolution (low/high) and YouTube-URL input. thinking=low throughout."""
import json, sys, time
import common
from common import HERE, describe, types
src = (HERE / "video_direct.py").read_text()
SCHEMA = eval(src.split("SCHEMA = ")[1].split("\nSYS")[0])
SYS = describe.PROMPT.split("Rules:")[0].replace("one lecture slide", "a lecture video") + """Rules:
- Produce at most 10 sections in time order. Each: start time (mm:ss), what is visible on screen described by structure and relationships (never by visual comparison or colour alone, read every label exactly), and what the visuals add that the speech alone does not say.
- Do not invent anything you cannot see."""
cl = common.client()
f = cl.files.upload(file=str(HERE / "samples/video/lecture.mp4"))
while f.state.name == "PROCESSING":
    time.sleep(3); f = cl.files.get(name=f.name)
L = types.PartMediaResolutionLevel
res = []
for lvl in (L.MEDIA_RESOLUTION_LOW, L.MEDIA_RESOLUTION_HIGH):
    part = types.Part(file_data=types.FileData(file_uri=f.uri, mime_type=f.mime_type), media_resolution=types.PartMediaResolution(level=lvl))
    try:
        r, rec = common.call(cl, f"video_B_file_perpart-{lvl.name}_think-low", [part, "Describe this video for a blind student."], SYS, SCHEMA, "low")
        res.append(json.loads(r.text) | {"_run": rec})
    except Exception as e:
        print("perpart", lvl.name, "failed:", str(e)[:200], file=sys.stderr)
try:
    yt = types.Part(file_data=types.FileData(file_uri="https://www.youtube.com/watch?v=LPZh9BOjkQs"))
    r, rec = common.call(cl, "video_B_youtube_url_think-low", [yt, "Describe this video for a blind student."], SYS, SCHEMA, "low")
    res.append(json.loads(r.text) | {"_run": rec})
except Exception as e:
    print("youtube url failed:", str(e)[:300], file=sys.stderr)
json.dump(res, open(HERE / "out/video/approach_B_extra.json", "w"), indent=1)
cl.files.delete(name=f.name)
