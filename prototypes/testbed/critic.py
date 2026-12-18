"""Layer-2 grader: an independent critic (LLM judge). It sees ONLY the question, the key and the answer
(not the image, not the description, not our pipeline) and returns correct / partial / incorrect + reason.
Critic model: gemini-3.8-flash (a different model from the tested gemini-3.6-flash; no Anthropic key was available).
Run after run_eval.py: ../../prototype/.venv/bin/python critic.py
"""
import csv, json, os, pathlib, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "prototype"))
import describe as D
D._load_dotenv()
from google import genai
from google.genai import types
CLIENT = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
CRITIC_MODEL = "gemini-3.8-flash"
OUT = HERE / "data" / "critic"
SYSTEM = """You grade one answer to a question about a lecture visual against an answer key written from a trusted source. You cannot see the visual. Judge only whether the answer states the same fact as the key.
- correct: same value or meaning as the key (equivalent wording, units, number formats, or mathematically equivalent LaTeX such as different but equivalent markup).
- partial: contains some but not all of what the key requires, or the right idea with a wrong detail.
- incorrect: different value or meaning, or no real answer.
Do not reward an answer for being plausible. Do not use outside knowledge to override the key. Reply as JSON: {"verdict": "correct|partial|incorrect", "reason": "one sentence"}."""
SCHEMA = {"type": "object", "properties": {"verdict": {"type": "string", "enum": ["correct", "partial", "incorrect"]}, "reason": {"type": "string"}},
          "required": ["verdict", "reason"]}


def grade(question, key, answer):
    prompt = f"Question: {question}\nAnswer key: {key}\nAnswer to grade: {answer}"
    for a in range(4):
        try:
            r = CLIENT.models.generate_content(model=CRITIC_MODEL, contents=prompt, config=types.GenerateContentConfig(
                system_instruction=SYSTEM, response_mime_type="application/json", response_json_schema=SCHEMA,
                thinking_config=types.ThinkingConfig(thinking_budget=0)))
            v = json.loads(r.text); u = r.usage_metadata
            v["in"] = u.prompt_token_count or 0; v["out"] = (u.candidates_token_count or 0) + (getattr(u, "thoughts_token_count", 0) or 0)
            return v
        except Exception as e:
            time.sleep(3 * (a + 1))
    return {"verdict": "error", "reason": "critic call failed", "in": 0, "out": 0}


def one(it):
    f = HERE / "data" / "cache" / f"{it['id']}.json"
    if not f.exists(): return
    rec = json.loads(f.read_text())
    outf = OUT / f"{it['id']}.json"
    res = json.loads(outf.read_text()) if outf.exists() else {}
    opts = json.loads(it["options"]) if it["options"] else None
    for cond in ("base", "loop"):
        a = rec.get("ans_" + cond)
        if not a or cond in res: continue
        ans = a["pred"]
        if opts:  # turn the option number into its text so the critic can compare with the key
            import re
            m = re.search(r"\d+", ans)
            ans = opts[int(m.group(0))] if m and int(m.group(0)) < len(opts) else ans
        res[cond] = grade(it["question"], it["key"], ans)
    outf.write_text(json.dumps(res))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    items = list(csv.DictReader(open(HERE / "manifest.csv")))
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(one, items))
    print("critic done", len(list(OUT.glob("*.json"))))
