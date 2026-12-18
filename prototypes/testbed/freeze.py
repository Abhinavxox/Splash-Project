"""Write FREEZE.json: fingerprints of everything that defines testbed v1 (items, keys, images, prompts, models, price).
Week 11 re-runs the identical set; if FREEZE.json's manifest/image hashes still match, the items are unchanged and only the prompts differ.
Run: ../../prototype/.venv/bin/python freeze.py [tag]"""
import hashlib, json, pathlib, sys, datetime
HERE = pathlib.Path(__file__).parent; REPO = HERE.parent.parent
h = lambda b: hashlib.sha256(b).hexdigest()
fh = lambda p: h(pathlib.Path(p).read_bytes())
imgs = sorted((HERE / "data" / "images").glob("*.png"))
out = {"tag": sys.argv[1] if len(sys.argv) > 1 else "testbed-v1", "frozen": datetime.date.today().isoformat(), "items": len(imgs),
       "manifest_sha256": fh(HERE / "manifest.csv"), "slides_keys_sha256": fh(HERE / "slides_keys.csv"),
       "images_sha256": h(b"".join(h(p.read_bytes()).encode() for p in imgs)),
       "prompts_and_code_sha256": {n: fh(p) for n, p in {"describe.py (describe prompt + schema)": REPO / "prototype/describe.py",
            "loop.py (PD loop prompts)": REPO / "prototypes/PD-accuracy-loop/loop.py", "run_eval.py (answer prompt + scoring rules)": HERE / "run_eval.py",
            "critic.py (critic prompt)": HERE / "critic.py"}.items()},
       "models": {"describe_loop_answer": "gemini-3.6-flash", "critic": "gemini-3.8-flash"},
       "price_usd_per_1M": {"in": 0.75, "out": 3.75, "valid_through": "2026-12-31", "from_2027": {"in": 1.5, "out": 7.5}, "read": "2026-12-18 https://ai.google.dev/gemini-api/docs/pricing"}}
(HERE / "FREEZE.json").write_text(json.dumps(out, indent=1)); (HERE / "VERSION").write_text(out["tag"] + "\n"); print(out["tag"], out["items"])
