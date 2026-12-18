"""P-B part 2b: approach B = send the whole video to gemini-3.6-flash. Compare media_resolution and thinking level."""
import json, sys, time
import common
from common import HERE, describe, types
out = HERE / "out/video"
cl = common.client()
f = cl.files.upload(file=str(HERE / "samples/video/lecture.mp4"))
while f.state.name == "PROCESSING":
    time.sleep(3); f = cl.files.get(name=f.name)
print("file state", f.state.name, file=sys.stderr)
SCHEMA = {"type": "object", "properties": {"sections": {"type": "array", "items": {"type": "object", "properties": {
    "start": {"type": "string", "description": "mm:ss"}, "visual_description": {"type": "string"}, "adds_to_speech": {"type": "string"}},
    "required": ["start", "visual_description", "adds_to_speech"]}}}, "required": ["sections"]}
SYS = describe.PROMPT.split("Rules:")[0].replace("one lecture slide", "a lecture video") + """Rules:
- Produce at most 10 sections in time order. Each: start time (mm:ss), what is visible on screen described by structure and relationships (never by visual comparison or colour alone, read every label exactly), and what the visuals add that the speech alone does not say.
- Do not invent anything you cannot see."""
MR = types.MediaResolution
runs = [("low", MR.MEDIA_RESOLUTION_LOW, "low"), ("default", None, "low"), ("low", MR.MEDIA_RESOLUTION_LOW, None), ("default", None, None)]
results = []
for name, mr, th in runs:
    r, rec = common.call(cl, f"video_B_file_res-{name}_think-{th or 'default'}", [f, "Describe this video for a blind student."], SYS, SCHEMA, th, mr)
    d = json.loads(r.text); d["_run"] = rec; results.append(d)
json.dump(results, open(out / "approach_B.json", "w"), indent=1)
cl.files.delete(name=f.name)
