"""Independent recall regression for the week 11 checker: the 9 errors injected into 3 real slide descriptions
(prototypes/PD-accuracy-loop/injected-errors.json, made in week 10, not part of the testbed items).
Round 0 only: does check.py v2 judge the injected claim wrong? Also reports false alarms on the original (uninjected)
descriptions. v1 result (PD-accuracy-loop/out): 9/9 caught. Output: recall_check.json. Run: ../../../prototype/.venv/bin/python recall_check.py"""
import json, pathlib, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
REPO = HERE.parent.parent.parent
sys.path.insert(0, str(REPO / "prototype"))
import describe as D, check
D._load_dotenv()
from google import genai
import os
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
THINK = os.environ.get("RECALL_THINKING", "low") or None
llm = check.gemini_llm(client, thinking=THINK)
PD = REPO / "prototypes" / "PD-accuracy-loop"; SRC = REPO / "prototype/out/lecture2"
inj = json.load(open(PD / "injected-errors.json"))
res = {"pages": {}, "tokens_in": 0, "tokens_out": 0, "calls": 0}
for pg in ["022", "023", "052"]:
    img = (SRC / f"images/page-{pg}.png").read_bytes()
    out = {}
    for variant in ("injected", "original"):
        d = json.load(open(PD / f"injected-page-{pg}.json" if variant == "injected" else SRC / f"descriptions/page-{pg}.json"))
        u = check.Usage(); t0 = time.time()
        claims = check.check_claims(llm, u, img, d)
        wrong = [c for c in claims if c["verdict"] == "wrong"]
        out[variant] = {"n_claims": len(claims), "n_wrong": len(wrong), "wrong": [c["text"] for c in wrong], "usage": u.dict(), "seconds": round(time.time() - t0, 1)}
        res["tokens_in"] += u.tin; res["tokens_out"] += u.tout; res["calls"] += u.calls
        if variant == "injected":
            out["injected_results"] = [{"kind": e["kind"], "caught": any(any(n in c["text"].lower() for n in e["needles"]) for c in wrong)} for e in inj[pg]]
    res["pages"][pg] = out
    print(pg, out["injected_results"], "false alarms on original:", out["original"]["n_wrong"], "of", out["original"]["n_claims"], flush=True)
caught = sum(r["caught"] for p in res["pages"].values() for r in p["injected_results"])
res["caught"] = caught; res["cost_usd"] = round(res["tokens_in"] / 1e6 * 0.75 + res["tokens_out"] / 1e6 * 3.75, 4)
print("caught", caught, "/ 9; cost", res["cost_usd"])
res["thinking"] = THINK or "default"
RUN = os.environ.get("RECALL_RUN", "1")
json.dump(res, open(HERE / "data" / f"recall_{THINK or 'default'}_{RUN}.json", "w"), indent=1)
