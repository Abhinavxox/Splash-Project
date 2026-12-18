import json, pathlib, loop
HERE = pathlib.Path(__file__).parent
SRC = HERE.parent.parent / "prototype/out/lecture2"
inj = json.load(open(HERE / "injected-errors.json"))
for pg in ["022", "023", "052"]:
    img = SRC / f"images/page-{pg}.png"
    for variant in ["original", "injected"]:
        d = json.load(open(SRC / f"descriptions/page-{pg}.json" if variant == "original" else HERE / f"injected-page-{pg}.json"))
        out = HERE / f"out/{variant}/page-{pg}"; out.mkdir(parents=True, exist_ok=True)
        rep = loop.run_loop(img, d)
        rep.update(page=pg, variant=variant, model=loop.MODEL)
        if variant == "injected":
            r0 = rep["rounds"][0]["claims"]; fin = json.dumps(rep["final_description"]).lower()
            res = []
            for e in inj[pg]:
                hit = [c["id"] for c in r0 if c["verdict"] == "wrong" and any(n in c["text"].lower() for n in e["needles"])]
                res.append({"kind": e["kind"], "caught_round0": bool(hit), "claim_ids": hit,
                            "gone_from_final": not any(n in fin for n in e["needles"]),
                            "still_flagged_final": any(any(n in c["text"].lower() for n in e["needles"]) for c in rep["needs_human_check"])})
            rep["injection_results"] = res
        json.dump(rep, open(out / "check-report.json", "w"), indent=2)
        print(pg, variant, rep["rounds_used"], rep["tokens_in"], rep["tokens_out"], rep["seconds"], len(rep["needs_human_check"]), flush=True)
