"""Week 11: compute the v1 vs pipeline-v2 comparison on the identical frozen set. Reads v1 (../results.csv, ../data/cache) and
v2 (data/cache, data/critic[, data/cache_rep2, data/critic_rep2]); writes results_v2.csv and comparison.json.
Grading = frozen v1 two-layer grading (rule from ../run_eval.py, else critic from ../critic.py). The v2 grader (separately
reported) is defined below and never replaces the v1 numbers.
Run: ../../../prototype/.venv/bin/python compare.py"""
import csv, json, math, pathlib, re, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent
TB = HERE.parent
PRICE_IN, PRICE_OUT = 0.75, 3.75
TYPES = ["ai2d", "chartqa", "math", "slide"]
NAMES = {"ai2d": "Science diagrams (AI2D)", "chartqa": "Charts (ChartQA)", "math": "Equations (im2latex)", "slide": "Lecture slides", "all": "Overall"}
cost = lambda i, o: i / 1e6 * PRICE_IN + o / 1e6 * PRICE_OUT


def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


def sign_p(a, b):  # exact two-sided sign test on discordant pairs (a fixed, b broke)
    n = a + b
    if n == 0: return 1.0
    k = min(a, b)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


# ---- v2 grader (separately reported metric) ----
def norm_latex_v2(s):
    s = s.strip().strip("$").strip()
    s = re.sub(r"^\\\[|\\\]$|^\\begin\{(equation\*?|align\*?)\}|\\end\{(equation\*?|align\*?)\}", "", s).strip()
    s = re.sub(r"\\(left|right|displaystyle|bigl|bigr|big|Bigl|Bigr|Big|biggl|biggr|bigg|Bigg)(?![a-zA-Z])", "", s)
    s = re.sub(r"\\[,;:! ]|\\quad|\\qquad", "", s)
    s = re.sub(r"\\(mathcal|mathscr)\b", r"\\cal", s)
    s = re.sub(r"\\(mathrm|mathit|rm|it)\b", "", s)
    s = re.sub(r"\\operatorname\*?\{([^}]*)\}", lambda m: "\\" + m.group(1).replace(" ", ""), s)
    s = re.sub(r"\\(dots|cdots)\b", r"\\ldots", s)
    s = re.sub(r"\\mathbf\b|\\bf\b|\\boldsymbol\b", "", s)
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"[,.;]+$", "", s)
    prev = None
    while prev != s:  # braces around a single token or command carry no meaning: {x} -> x
        prev = s
        s = re.sub(r"(?<![\\_^}a-zA-Z0-9])\{(\\[a-zA-Z]+|[^{}\\])\}", r"\1", s)
        s = re.sub(r"([_^])\{(\\[a-zA-Z]+|[^{}\\])\}", r"\1\2", s)
    return s


def num(s):
    m = re.search(r"-?\d[\d,]*\.?\d*", s.replace("%", ""))
    return float(m.group(0).replace(",", "")) if m else None


def det_v2(item, pred, v1_det):
    t, key = item["type"], item["key"]
    if t == "chartqa":
        if not re.fullmatch(r"[\s\d.,%$-]+", key):  # text key: substring only (v1 also tried the numbers inside the text, e.g. years)
            return float(key.strip().lower() in pred.strip().lower())
        return v1_det
    if t == "math":
        return float(norm_latex_v2(pred) == norm_latex_v2(key))
    return v1_det


# ---- claim-category heuristic (keyword based; for the false-alarm breakdown only) ----
def cat(w):
    c = w.lower()
    if ("table" in c) and re.search(r"chart|graph|rather than a table|not a table|not a data table", c): return "form"
    if re.search(r"does not (contain|include|state|display|show|explicitly|define|mention|specify|label)|not (explicitly )?(stated|written|labeled|labelled|shown|present)|no text|only (displays|uses|shows|contains|has)|does not have|absent|not (printed|labelled)|does not appear", c): return "absent-words"
    return "other"


def load_v1(man):
    rows = {r["id"]: r for r in csv.DictReader(open(TB / "results.csv"))}
    out = {}
    for it in man:
        r = rows[it["id"]]; rec = json.load(open(TB / "data" / "cache" / f"{it['id']}.json"))
        lp = rec["loop"]
        out[it["id"]] = dict(
            base=dict(pred=r["answer_base"], det=int(r["det_base"]), critic=r["critic_base"], final=int(r["score_base"])),
            loop=dict(pred=r["answer_loop"], det=int(r["det_loop"]), critic=r["critic_loop"], final=int(r["score_loop"])),
            claims0=lp["n_claims"], wrong0=lp["wrong_found_round0"], rounds=lp["rounds_used"], calls=lp["calls"],
            cost_base=float(r["base_cost_usd"]), cost_loop=float(r["loop_cost_usd"]), sec_base=float(r["base_seconds"]), sec_loop=float(r["loop_seconds"]),
            loop_only_cost=cost(lp["in"], lp["out"]), loop_only_sec=lp["seconds"], desc_out=rec["desc"]["out"], desc_in=rec["desc"]["in"],
            changed=rec["ans_loop"]["desc_changed"], human=len(lp["needs_human_check"]), critic_cost=float(r["critic_cost_usd"]))
    return out


def load_v2(man, cache="cache", critic="critic"):
    out = {}
    for it in man:
        f = HERE / "data" / cache / f"{it['id']}.json"
        if not f.exists(): continue
        rec = json.load(open(f))
        if not all(k in rec for k in ("desc", "ans_base")): continue
        cr = json.load(open(HERE / "data" / critic / f"{it['id']}.json")) if (HERE / "data" / critic / f"{it['id']}.json").exists() else {}
        d = {}
        for cond in ("base", "loop"):
            a = rec.get("ans_" + cond)
            if not a: continue
            cv = cr.get(cond, {}).get("verdict", "none")
            if a["score"]: fin = 1
            elif it["type"] == "ai2d": fin = 0
            else: fin = int(cv == "correct")
            d[cond] = dict(pred=a["pred"], det=int(a["score"]), critic=cv if cv != "none" else "", final=fin, reason=cr.get(cond, {}).get("reason", ""))
        lp = rec.get("loop")
        d["critic_cost"] = sum(cr.get(c, {}).get("in", 0) / 1e6 * PRICE_IN + cr.get(c, {}).get("out", 0) / 1e6 * PRICE_OUT for c in ("base", "loop"))
        d["desc_in"], d["desc_out"] = rec["desc"]["in"], rec["desc"]["out"]
        ab = rec["ans_base"]
        d["cost_base"] = cost(rec["desc"]["in"] + ab["in"], rec["desc"]["out"] + ab["out"]); d["sec_base"] = rec["desc"]["seconds"] + ab["seconds"]
        if lp and "ans_loop" in rec:
            al = rec["ans_loop"]; u = lp["usage"]
            r0 = lp["rounds"][0]
            d.update(claims0=r0["n_claims"], wrong0=[w["text"] + "  [checker: " + w["evidence"] + "]" for w in r0["wrong_detail"]], rounds=lp["rounds_used"], calls=u["calls"],
                     cost_loop=cost(rec["desc"]["in"] + u["input_tokens"] + al["in"], rec["desc"]["out"] + u["output_tokens"] + al["out"]),
                     sec_loop=rec["desc"]["seconds"] + lp["seconds"] + al["seconds"],
                     loop_only_cost=cost(u["input_tokens"], u["output_tokens"]), loop_only_sec=lp["seconds"],
                     changed=al["desc_changed"], human=int(lp["needs_human_check"]))
        out[it["id"]] = d
    return out


def stats(rows_by_id, man, cond, key="final", types=None):
    res = {}
    for t in TYPES + ["all"]:
        ids = [i["id"] for i in man if (t == "all" or i["type"] == t) and i["id"] in rows_by_id and cond in rows_by_id[i["id"]]]
        k = sum(rows_by_id[i][cond][key] for i in ids); n = len(ids); lo, hi = wilson(k, n)
        res[t] = dict(k=k, n=n, p=k / n if n else 0, lo=lo, hi=hi)
    return res


def detector(rows_by_id, man):
    tp = fp = fn = tn = 0
    for it in man:
        r = rows_by_id.get(it["id"])
        if not r or "wrong0" not in r: continue
        flag = len(r["wrong0"]) > 0; bad = not r["base"]["final"]
        tp += flag and bad; fp += flag and not bad; fn += (not flag) and bad; tn += (not flag) and (not bad)
    f = lambda a, b: a / b if b else float("nan")
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, precision=f(tp, tp + fp), recall=f(tp, tp + fn), false_alarm=f(fp, fp + tn))


def pct(xs, q):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(math.ceil(q * len(xs))) - 1)]


def perf(rows_by_id, man):
    ids = [i["id"] for i in man if i["id"] in rows_by_id and "cost_loop" in rows_by_id[i["id"]]]
    R = [rows_by_id[i] for i in ids]; n = len(R)
    g = lambda k: [r[k] for r in R]
    return dict(n=n, cost_base_total=sum(g("cost_base")), cost_loop_total=sum(g("cost_loop")), cost_base_mean=sum(g("cost_base")) / n, cost_loop_mean=sum(g("cost_loop")) / n,
                cost_base_p95=pct(g("cost_base"), .95), cost_loop_p95=pct(g("cost_loop"), .95),
                loop_only_mean=sum(g("loop_only_cost")) / n, loop_only_total=sum(g("loop_only_cost")),
                sec_base_mean=sum(g("sec_base")) / n, sec_loop_mean=sum(g("sec_loop")) / n, sec_base_p95=pct(g("sec_base"), .95), sec_loop_p95=pct(g("sec_loop"), .95),
                loop_only_sec_mean=sum(g("loop_only_sec")) / n, calls_mean=sum(g("calls")) / n, claims_mean=sum(g("claims0")) / n,
                rounds_mean=sum(g("rounds")) / n, rewritten=sum(1 for r in R if r["changed"]), critic_cost=sum(g("critic_cost")),
                desc_out_mean=sum(g("desc_out")) / n, desc_in_mean=sum(g("desc_in")) / n)


def halluc(rows_by_id, man):
    out = {}
    for t in TYPES + ["all"]:
        R = [rows_by_id[i["id"]] for i in man if (t == "all" or i["type"] == t) and i["id"] in rows_by_id and "wrong0" in rows_by_id[i["id"]]]
        out[t] = dict(wrong=sum(len(r["wrong0"]) for r in R), total=sum(r["claims0"] for r in R), items_with=sum(1 for r in R if r["wrong0"]), n=len(R))
    cats = {"form": 0, "absent-words": 0, "other": 0}
    for r in rows_by_id.values():
        for w in r.get("wrong0", []): cats[cat(w)] += 1
    out["cats"] = cats
    return out


def main():
    man = list(csv.DictReader(open(TB / "manifest.csv")))
    v1, v2 = load_v1(man), load_v2(man)
    C = dict(n_v2=len(v2))
    C["acc"] = {"v1_base": stats(v1, man, "base"), "v1_loop": stats(v1, man, "loop"), "v2_base": stats(v2, man, "base"), "v2_loop": stats(v2, man, "loop")}
    C["rules_only"] = {k: stats(d, man, c, "det") for k, d, c in (("v1_base", v1, "base"), ("v1_loop", v1, "loop"), ("v2_base", v2, "base"), ("v2_loop", v2, "loop"))}
    # v2 grader (separately reported): rule v2 and final under rule v2 for both versions
    by_id = {i["id"]: i for i in man}
    for name, d in (("v1", v1), ("v2", v2)):
        for cond in ("base", "loop"):
            for iid, r in d.items():
                if cond not in r: continue
                a = r[cond]; it = by_id[iid]
                a["det_v2g"] = det_v2(it, a["pred"], a["det"])
                a["final_v2g"] = 1 if a["det_v2g"] else (0 if it["type"] == "ai2d" else int(a["critic"] == "correct"))
    C["grader_v2"] = {f"{n}_{c}": {"rules": stats(d, man, c, "det_v2g"), "final": stats(d, man, c, "final_v2g")} for n, d in (("v1", v1), ("v2", v2)) for c in ("base", "loop")}
    # per item changes
    ch = []
    for it in man:
        i = it["id"]
        if i not in v2: continue
        a, b = v1[i], v2[i]
        row = dict(id=i, type=it["type"], question=it["question"], key=it["key"],
                   v1_base=a["base"]["final"], v2_base=b["base"]["final"], v1_loop=a["loop"]["final"], v2_loop=b.get("loop", {}).get("final"),
                   v1_base_pred=a["base"]["pred"], v2_base_pred=b["base"]["pred"], v1_loop_pred=a["loop"]["pred"], v2_loop_pred=b.get("loop", {}).get("pred"),
                   v2_base_critic=b["base"]["critic"], v2_base_reason=b["base"].get("reason", ""))
        ch.append(row)
    C["items"] = ch
    for cond in ("base", "loop"):
        fx = [r["id"] for r in ch if r.get(f"v2_{cond}") is not None and r[f"v1_{cond}"] == 0 and r[f"v2_{cond}"] == 1]
        br = [r["id"] for r in ch if r.get(f"v2_{cond}") is not None and r[f"v1_{cond}"] == 1 and r[f"v2_{cond}"] == 0]
        un_ok = sum(1 for r in ch if r.get(f"v2_{cond}") is not None and r[f"v1_{cond}"] == 1 and r[f"v2_{cond}"] == 1)
        un_bad = [r["id"] for r in ch if r.get(f"v2_{cond}") is not None and r[f"v1_{cond}"] == 0 and r[f"v2_{cond}"] == 0]
        C[f"changes_{cond}"] = dict(fixed=fx, broke=br, same_pass=un_ok, same_fail=un_bad, p=sign_p(len(fx), len(br)))
    C["det"] = {"v1": detector(v1, man), "v2": detector(v2, man)}
    C["halluc"] = {"v1": halluc(v1, man), "v2": halluc(v2, man)}
    C["perf"] = {"v1": perf(v1, man), "v2": perf(v2, man)}
    C["perf_base_only"] = {k: dict(cost=sum(r["cost_base"] for r in d.values()) / max(1, len(d)), sec=sum(r["sec_base"] for r in d.values()) / max(1, len(d)),
                                   desc_out=sum(r["desc_out"] for r in d.values()) / max(1, len(d))) for k, d in (("v1", v1), ("v2", v2))}
    # loop fix/break within version
    for k, d in (("v1", v1), ("v2", v2)):
        ids = [i for i in d if "loop" in d[i]]
        C[f"loopfx_{k}"] = dict(fixed=[i for i in ids if not d[i]["base"]["final"] and d[i]["loop"]["final"]], broke=[i for i in ids if d[i]["base"]["final"] and not d[i]["loop"]["final"]],
                                failed_base=sum(1 for i in ids if not d[i]["base"]["final"]), passed_base=sum(1 for i in ids if d[i]["base"]["final"]))
    # v2 failures list
    C["v2_failures"] = [dict(id=r["id"], type=r["type"], question=r["question"], key=r["key"], base=r["v2_base_pred"], loop=r["v2_loop_pred"], v2_base=r["v2_base"], v2_loop=r["v2_loop"]) for r in ch if not r["v2_base"] or r["v2_loop"] == 0]
    # replicate (run-to-run noise on the no-loop condition)
    rep = load_v2(man, "cache_rep2", "critic_rep2")
    if rep:
        both = [i for i in v2 if i in rep and "base" in rep[i] and "base" in v2[i]]
        flips = [i for i in both if rep[i]["base"]["final"] != v2[i]["base"]["final"]]
        C["replicate"] = dict(n=len(both), rep_acc=stats(rep, man, "base"), flips=flips, flips_detail=[dict(id=i, run1=v2[i]["base"]["final"], run2=rep[i]["base"]["final"]) for i in flips])
    json.dump(C, open(HERE / "comparison.json", "w"), indent=1, default=str)
    cols = ["id", "type", "question", "key", "v1_base", "v2_base", "v1_loop", "v2_loop", "v1_base_pred", "v2_base_pred", "v1_loop_pred", "v2_loop_pred", "v2_base_critic", "v2_base_reason"]
    with open(HERE / "results_v2.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(ch)
    f = lambda s: f"{s['p']*100:.0f}% ({s['k']}/{s['n']}) CI {s['lo']*100:.0f}-{s['hi']*100:.0f}"
    for t in TYPES + ["all"]:
        print(f"{NAMES[t]:26s} v1 base {f(C['acc']['v1_base'][t])} | v2 base {f(C['acc']['v2_base'][t])} || v1 loop {f(C['acc']['v1_loop'][t])} | v2 loop {f(C['acc']['v2_loop'][t])}")
    print("det", C["det"]); print("perf", json.dumps(C["perf"], indent=0)[:1500])


if __name__ == "__main__":
    main()
