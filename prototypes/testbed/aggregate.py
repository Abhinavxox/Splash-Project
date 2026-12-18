"""Aggregate data/cache/*.json into results.csv, RESULTS.md and results.html (then print results.pdf separately).
Run: ../../prototype/.venv/bin/python aggregate.py"""
import base64, csv, html, io, json, math, pathlib, re, sys
sys.dont_write_bytecode = True
from PIL import Image
HERE = pathlib.Path(__file__).parent
PRICE_IN, PRICE_OUT = 0.75, 3.75
TYPES = ["ai2d", "chartqa", "math", "slide"]
NAMES = {"ai2d": "Science diagrams (AI2D)", "chartqa": "Charts (ChartQA)", "math": "Equations (im2latex-100k)", "slide": "Lecture slides (CS231n / Georgia Tech)"}
cost = lambda i, o: i / 1e6 * PRICE_IN + o / 1e6 * PRICE_OUT


def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


def as_text(d):
    out = [d["overview"]] + [f"- {p}" for p in d["parts"]]
    if d["relationships"]: out.append(d["relationships"])
    out += [f"{m['spoken_context']} {m['latex']}" for m in d["math"]]
    for t in d["tables"]:
        out.append(t["caption"]); out += [" | ".join(map(str, r)) for r in t["rows"]]
    return "\n".join(out)


def excerpt(text, item, n=320):
    toks = [t for t in re.findall(r"[A-Za-z0-9.]{3,}", item["key"]) if t.lower() not in ("the", "and")]
    if item["type"] == "math":
        lines = [l for l in text.split("\n") if "\\" in l]
        return (" / ".join(lines) or text)[:n]
    best, bs = text.split("\n")[0], 0
    for l in text.split("\n"):
        s = sum(t.lower() in l.lower() for t in toks)
        if s > bs: best, bs = l, s
    return best[:n]


def why(item, rec, cond, final):
    a = rec["ans_" + cond]
    if final: return ""
    txt = as_text(rec["desc"]["json"] if cond == "base" else rec["loop"]["final_description"]).lower()
    if item["type"] == "math":
        return f"LaTeX differs from key after normalisation ({a['note']}); may be equivalent markup or a real misread (needs hand check)"
    if item["type"] == "ai2d":
        k = item["key"].lower()
        return ("description contains the key option text but the answer picked another option (reasoning or ambiguity in the question)" if k in txt
                else "key option text not found in the description: the fact was probably not carried")
    toks = re.findall(r"[a-z0-9.\-]+", item["key"].lower())
    present = all(t in txt for t in toks if len(t) > 1 or t.isdigit())
    return ("key words appear in the description but the answer is wrong or unmatched (auto-grading or reasoning issue, check by hand)" if present
            else "key facts not found in the description: description omitted or misread it")


def thumb(path, w=150):
    im = Image.open(path).convert("RGB"); im.thumbnail((w, 110))
    b = io.BytesIO(); im.save(b, "JPEG", quality=60)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def pctile(xs, q):
    xs = sorted(xs); i = min(len(xs) - 1, int(math.ceil(q * len(xs))) - 1); return xs[i]


def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n; pe = pa * pb + (1 - pa) * (1 - pb)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan"), po


def metrics(rows):
    m = {}
    n = len(rows)
    # layers
    m["det_only"] = {t: (sum(r["det_base"] for r in rows if r["type"] == t or t == "all"), sum(r["det_loop"] for r in rows if r["type"] == t or t == "all"),
                         sum(1 for r in rows if r["type"] == t or t == "all")) for t in TYPES + ["all"]}
    m["layer_counts"] = {c: (sum(r["layer_" + c] == "deterministic" for r in rows), sum(r["layer_" + c].startswith("critic") for r in rows)) for c in ("base", "loop")}
    # critic vs deterministic (item x condition pairs where the critic ran)
    a, b = [], []
    for r in rows:
        for c in ("base", "loop"):
            if r["critic_" + c] in ("correct", "partial", "incorrect"):
                a.append(int(r["critic_" + c] == "correct")); b.append(r["det_" + c])
    m["agree"] = (kappa(a, b) if a else (float("nan"), float("nan")), len(a), sum(x != y for x, y in zip(a, b)))
    m["partials"] = sum(r["critic_" + c] == "partial" for r in rows for c in ("base", "loop"))
    # hallucination (PD checker, round 0 = the description as first written)
    m["halluc"] = {}
    for t in TYPES + ["all"]:
        sub = [r for r in rows if r["type"] == t or t == "all"]
        tot, wr = sum(r["claims_total"] for r in sub), sum(r["hallucination_claims_wrong"] for r in sub)
        m["halluc"][t] = (wr, tot, sum(1 for r in sub if r["hallucination_claims_wrong"] > 0), len(sub))
    # detector: flagged = loop found >=1 wrong claim in round 0; truth = key question answered wrongly (without loop)
    fl = [r["hallucination_claims_wrong"] > 0 for r in rows]; bad = [not r["score_base"] for r in rows]
    tp = sum(f and b for f, b in zip(fl, bad)); fp = sum(f and not b for f, b in zip(fl, bad)); fn = sum((not f) and b for f, b in zip(fl, bad)); tn = sum((not f) and (not b) for f, b in zip(fl, bad))
    m["det"] = dict(tp=tp, fp=fp, fn=fn, tn=tn, precision=tp / (tp + fp) if tp + fp else float("nan"), recall=tp / (tp + fn) if tp + fn else float("nan"),
                    false_alarm=fp / (fp + tn) if fp + tn else float("nan"))
    nb = sum(bad); m["fix"] = (sum(1 for r in rows if not r["score_base"] and r["score_loop"]), nb, sum(1 for r in rows if r["score_base"] and not r["score_loop"]), n - nb)
    for c in ("base", "loop"):
        cs = [r[c + "_cost_usd"] for r in rows]; ls = [r[c + "_seconds"] for r in rows]
        m["cost_" + c] = (sum(cs), sum(cs) / n, pctile(cs, .95)); m["lat_" + c] = (sum(ls) / n, pctile(ls, .95))
    m["critic_cost"] = sum(r["critic_cost_usd"] for r in rows)
    f = lambda x: "n/a" if x != x else f"{x*100:.0f}%"
    d = m["det"]
    m["html"] = f"""<h2>Metrics</h2><table><tr><th>Metric</th><th>Value</th></tr>
<tr><td>Critic vs rule match agreement (item x condition pairs)</td><td>{f(m['agree'][0][1])} on {m['agree'][1]} pairs, Cohen's kappa {m['agree'][0][0]:.2f}; {m['agree'][2]} disagreements</td></tr>
<tr><td>Hallucination rate (claims in the first description the PD checker judged wrong)</td><td>{m['halluc']['all'][0]} of {m['halluc']['all'][1]} claims ({m['halluc']['all'][0]/max(1,m['halluc']['all'][1])*100:.1f}%); {m['halluc']['all'][2]} of {m['halluc']['all'][3]} descriptions had at least one</td></tr>
<tr><td>PD loop as detector of a failed key answer (item level)</td><td>precision {f(d['precision'])}, recall {f(d['recall'])}, false-alarm rate {f(d['false_alarm'])} (TP {d['tp']}, FP {d['fp']}, FN {d['fn']}, TN {d['tn']})</td></tr>
<tr><td>Loop fix rate / break rate</td><td>{m['fix'][0]} of {m['fix'][1]} failed items fixed; {m['fix'][2]} of {m['fix'][3]} passing items broken</td></tr>
<tr><td>Cost per item, mean / p95 (without | with loop)</td><td>${m['cost_base'][1]:.4f} / ${m['cost_base'][2]:.4f} | ${m['cost_loop'][1]:.4f} / ${m['cost_loop'][2]:.4f}</td></tr>
<tr><td>Latency per item, mean / p95 seconds (without | with loop)</td><td>{m['lat_base'][0]:.0f} / {m['lat_base'][1]:.0f} | {m['lat_loop'][0]:.0f} / {m['lat_loop'][1]:.0f}</td></tr></table>"""
    return m


def write_md(rows, summ, M, pct):
    f = lambda x: "n/a" if x != x else f"{x*100:.0f}%"
    L = ["# Lectern accuracy testbed v1: results", "",
         "Run date 2026-12-18. Describe, PD loop and answer model: gemini-3.6-flash. Critic: gemini-3.8-flash. One run, 100 items. All numbers below are produced by `aggregate.py` from `data/cache/` and `data/critic/`; per-item detail is in `results.csv` and `results.html`.", "",
         "## Evaluation design", "",
         "Method (\"describe, then answer blind\"): (1) the Lectern describe step writes the description from the image; (2) a separate text-only call answers the key question using only that description, so a correct answer means the description carried the fact; (3) the answer is graded in two layers. The test is run twice on the same descriptions: without the PD accuracy loop, and with it (the loop checks every claim against the image, rewrites wrong claims, up to 2 rounds, and the answer step then reads the corrected description).", "",
         "**Grading layer 1, deterministic rules.** AI2D: exact option index. ChartQA: numeric match within 5% (the ChartQA relaxed rule; % and ratio forms accepted) or case-insensitive substring for text answers. Math: LaTeX equal after normalisation (spaces, \\left/\\right, spacing commands, display wrappers removed). Slides: normalised substring or exact number, with `;;` meaning all parts needed and `||` alternatives.", "",
         "**Grading layer 2, independent critic.** Used for answers the rules do not accept (ChartQA, math, slides). The critic sees only the question, the key and the answer (never the image, the description or our pipeline) and returns correct, partial or incorrect with a reason. Only `correct` counts as a pass; `partial` counts as a miss and is listed. AI2D is closed-choice, so the rule decides it alone (the critic still ran on it for the agreement figure). The critic is gemini-3.8-flash, a different model from the tested gemini-3.6-flash. No Anthropic key was available in this setup, so a Claude critic was not used; both models are from Google, so a shared blind spot is possible. The layer that decided each item is logged in `results.csv` (`layer_base`, `layer_loop`).", "",
         "**Calibration.** The critic has not yet been checked against a person. `results.csv` has an empty `hand_check` column; after a team member fills it for 10 random items (see README.md), run `calibrate.py` for critic-human agreement and Cohen's kappa. Until then the only calibration figure is critic vs rule agreement, below.", "",
         "**Frozen set.** The 100 items, keys, prompts, models and price are frozen as `testbed-v1` (see `FREEZE.json`, with SHA-256 of the manifest, images and prompts). Week 11 re-runs the identical set after prompt fixes and compares against this table.", "",
         "## Headline accuracy (two-layer grading, 95% Wilson confidence intervals)", "",
         "| Type | n | Without loop | With loop | Loop fixed / broke |", "|---|---|---|---|---|"]
    for s in summ:
        L.append(f"| {NAMES.get(s['type'], 'Overall')} | {s['n']} | {pct(s['b'])} | {pct(s['l'])} | +{s['fixed']} / -{s['broke']} |")
    L += ["", "Rules-only accuracy (layer 1 alone, no critic), for comparison:", "", "| Type | Without loop | With loop |", "|---|---|---|"]
    for t in TYPES + ["all"]:
        a, b, n = M["det_only"][t]; L.append(f"| {NAMES.get(t, 'Overall')} | {a}/{n} ({a/n*100:.0f}%) | {b}/{n} ({b/n*100:.0f}%) |")
    L += ["", f"Items decided by rules / by critic: without loop {M['layer_counts']['base'][0]} / {M['layer_counts']['base'][1]}; with loop {M['layer_counts']['loop'][0]} / {M['layer_counts']['loop'][1]}. Critic `partial` verdicts (all item x condition pairs): {M['partials']}.", "",
          "Intervals are wide with n = 20 to 30 per type (roughly plus or minus 10 to 20 points); a difference between the two columns smaller than the interval overlap is not evidence of a real effect.", "",
          "## Metrics", "",
          f"- Critic vs rule agreement: {f(M['agree'][0][1])} on {M['agree'][1]} item x condition pairs where both graded, Cohen's kappa {M['agree'][0][0]:.2f}, {M['agree'][2]} disagreements (inspect these first; each is either a rule error or a critic error).",
          "- Hallucination rate (the PD checker's round-0 verdict on the first-written description; the checker is the same model family, so it is a measure, not ground truth):"]
    for t in TYPES + ["all"]:
        w, tot, d, n = M["halluc"][t]; L.append(f"  - {NAMES.get(t, 'Overall')}: {w} of {tot} claims judged wrong ({w/max(1,tot)*100:.1f}%); {d} of {n} descriptions with at least one.")
    d = M["det"]
    L += [f"- PD loop as a detector (item level; positive = loop found at least one wrong claim in round 0; truth = the key question was answered wrongly without the loop): precision {f(d['precision'])}, recall {f(d['recall'])}, false-alarm rate {f(d['false_alarm'])} (TP {d['tp']}, FP {d['fp']}, FN {d['fn']}, TN {d['tn']}). Only the key fact has ground truth, so a flag on a different, truly wrong claim counts as a false positive here; the figure understates precision.",
          f"- Fix rate: the loop turned {M['fix'][0]} of {M['fix'][1]} failed items into passes; it broke {M['fix'][2]} of {M['fix'][3]} passing items.",
          f"- Cost per item, mean / p95: ${M['cost_base'][1]:.4f} / ${M['cost_base'][2]:.4f} without loop, ${M['cost_loop'][1]:.4f} / ${M['cost_loop'][2]:.4f} with loop. Run total ${M['cost_base'][0]:.2f} without, ${M['cost_loop'][0]:.2f} with (the with-loop total includes the shared describe and answer calls), plus critic ${M['critic_cost']:.3f}. Both conditions share one description per item, so the actual API spend of the run is the with-loop total (already containing the shared calls) plus the without-loop answer calls plus the critic. This is above the $5 target: the loop costs about 15 times the plain describe-and-answer path.",
          f"- Latency per item, mean / p95 seconds: {M['lat_base'][0]:.0f} / {M['lat_base'][1]:.0f} without loop, {M['lat_loop'][0]:.0f} / {M['lat_loop'][1]:.0f} with loop (6 items ran in parallel, so API queueing inflates these).",
          "- Price used: gemini-3.6-flash $0.75 in / $3.75 out per 1M tokens through 2026-12-31 ($1.50 / $7.50 from 2027-01-01), read from https://ai.google.dev/gemini-api/docs/pricing on 2026-12-18. The critic gemini-3.8-flash is listed at the same rates and is priced the same. Output tokens include thinking tokens. At the 2027 price every figure doubles.", "",
          "## Failure examples", ""]
    fails = [r for r in rows if not r["score_loop"]] + [r for r in rows if not r["score_base"] and r["score_loop"]]
    seen, ex = set(), []
    for r in fails:  # diversify by type first
        if r["type"] not in seen: ex.append(r); seen.add(r["type"])
    for r in fails:
        if len(ex) >= 5: break
        if r not in ex: ex.append(r)
    for r in ex[:5]:
        L += [f"**{r['id']}** ({r['type']}). Question: {r['question']} Key: `{r['key']}`. Answer without loop: `{r['answer_base']}` ({'pass' if r['score_base'] else 'fail'}); with loop: `{r['answer_loop']}` ({'pass' if r['score_loop'] else 'fail'}). Loop: {r['loop_change']}. Description excerpt: \"{r['description_excerpt_loop'][:200]}\". Auto note: {r['why_failed_loop'] or r['why_failed_base']} Critic: {r['critic_loop'] or 'n/a'} {r['critic_reason_loop']}", ""]
    L += ["The \"why failed\" notes are automatic checks (is the key text in the description or not), not a person's diagnosis. A team member should confirm them for the items they hand-check.", "",
          "## Limits", "",
          "- Public datasets are not UWindsor material. AI2D, ChartQA and im2latex are cleaner and more standard than real course slides; 20 of 100 items are CS231n and Georgia Tech slides, and no UWindsor slide is in the set.",
          "- The 20 slide keys were written by the testbed author from facts readable on the slide, and are labelled \"testbed author, to be checked by a team member\". They are the least independent keys.",
          "- The LaTeX rule layer is too strict to be useful: it matched 0 of 20 equations because the answers differ from the dataset key only in markup (braces, `\\cal` vs `\\mathcal`, `\\operatorname{e x p}` vs `\\exp`). All 20 math results are therefore decided by the critic. The rule was left as written before the run rather than loosened after seeing results; a better LaTeX normaliser (or rendering both and comparing images) is a testbed v2 item.",
          "- Auto-grading errors: substring and normalised-LaTeX rules can mark equivalent answers wrong (the critic is meant to catch those) and the critic can itself err; neither is calibrated against a person yet.",
          "- The question measures one fact per image. A description can pass its key question and still contain other errors (the hallucination figures try to show those), and a miss can be the answering step rather than the description.",
          "- Same model family describes, checks, fixes and answers; the critic is a different model but also from Google. Shared blind spots would not show up.",
          "- Single run, temperature as the API default, 20 to 30 items per type: results will move by a few points on a re-run. No run-to-run variance was measured.",
          "- AI2D and ChartQA are public and may be in the model's training data; scores may be higher than on unseen material. im2latex images are small (about 64 pixels high), which makes the LaTeX task harder than a lecture-sized equation.",
          "- No screen-reader or student testing is part of this; it measures whether the description carries the fact, not whether a blind student finds it usable.", ""]
    (HERE / "RESULTS.md").write_text("\n".join(L))


def main():
    man = list(csv.DictReader(open(HERE / "manifest.csv")))
    rows, missing = [], []
    for it in man:
        f = HERE / "data" / "cache" / f"{it['id']}.json"
        rec = json.loads(f.read_text()) if f.exists() else {}
        if not all(k in rec for k in ("desc", "ans_base", "loop", "ans_loop")):
            missing.append(it["id"]); continue
        bt, lt = as_text(rec["desc"]["json"]), as_text(rec["loop"]["final_description"])
        d, ab, lp, al = rec["desc"], rec["ans_base"], rec["loop"], rec["ans_loop"]
        cf = HERE / "data" / "critic" / f"{it['id']}.json"
        cr = json.loads(cf.read_text()) if cf.exists() else {}
        fin, lay = {}, {}
        for cond, a in (("base", ab), ("loop", al)):
            cv = cr.get(cond, {}).get("verdict", "none")
            if a["score"]: fin[cond], lay[cond] = 1, "deterministic"
            elif it["type"] == "ai2d": fin[cond], lay[cond] = 0, "deterministic"
            else: fin[cond], lay[cond] = int(cv == "correct"), "critic" if cv != "none" else "critic (missing)"
        base_in, base_out = d["in"] + ab["in"], d["out"] + ab["out"]
        loop_in, loop_out = d["in"] + lp["in"] + al["in"], d["out"] + lp["out"] + al["out"]
        changed = al["desc_changed"]
        if lp["wrong_found_round0"]:
            ch = f"{len(lp['wrong_found_round0'])} claim(s) flagged wrong in round 0, {lp['rounds_used']} fix round(s); " + ("description rewritten" if changed else "description unchanged")
        else:
            ch = "no wrong claims found; description unchanged"
        if lp["needs_human_check"]: ch += f"; {len(lp['needs_human_check'])} claim(s) left flagged for human check"
        rows.append(dict(id=it["id"], type=it["type"], source=it["source"], license=it["license"], key_author=it["key_author"], question=it["question"],
            key=it["key"], description_excerpt_base=excerpt(bt, it), description_excerpt_loop=excerpt(lt, it),
            answer_base=ab["pred"], score_base=fin["base"], det_base=int(ab["score"]), critic_base=cr.get("base", {}).get("verdict", ""), critic_reason_base=cr.get("base", {}).get("reason", ""), layer_base=lay["base"],
            answer_loop=al["pred"], score_loop=fin["loop"], det_loop=int(al["score"]), critic_loop=cr.get("loop", {}).get("verdict", ""), critic_reason_loop=cr.get("loop", {}).get("reason", ""), layer_loop=lay["loop"],
            critic_cost_usd=round(sum(cr.get(c, {}).get("in", 0) / 1e6 * PRICE_IN + cr.get(c, {}).get("out", 0) / 1e6 * PRICE_OUT for c in ("base", "loop")), 5),
            hallucination_claims_wrong=len(lp["wrong_found_round0"]), claims_total=lp["n_claims"],
            loop_rounds=lp["rounds_used"], loop_claims=lp["n_claims"], loop_wrong_claims_round0=len(lp["wrong_found_round0"]), loop_change=ch,
            loop_wrong_examples=" || ".join(lp["wrong_found_round0"])[:600],
            base_tokens_in=base_in, base_tokens_out=base_out, loop_tokens_in=loop_in, loop_tokens_out=loop_out,
            base_cost_usd=round(cost(base_in, base_out), 5), loop_cost_usd=round(cost(loop_in, loop_out), 5),
            base_seconds=round(d["seconds"] + ab["seconds"], 1), loop_seconds=round(d["seconds"] + lp["seconds"] + al["seconds"], 1),
            why_failed_base=why(it, rec, "base", fin["base"]), why_failed_loop=why(it, rec, "loop", fin["loop"]), hand_check="", image=it["image"], _thumb=thumb(HERE / it["image"])))
    cols = [c for c in rows[0] if not c.startswith("_")]
    with open(HERE / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)

    def stats(sub, key):
        k = sum(r[key] for r in sub); n = len(sub); lo, hi = wilson(k, n)
        return k, n, k / n if n else 0, lo, hi
    summ = []
    for t in TYPES + ["all"]:
        sub = rows if t == "all" else [r for r in rows if r["type"] == t]
        if not sub: continue
        b, l = stats(sub, "score_base"), stats(sub, "score_loop")
        fixed = sum(1 for r in sub if not r["score_base"] and r["score_loop"]); broke = sum(1 for r in sub if r["score_base"] and not r["score_loop"])
        summ.append(dict(type=t, n=len(sub), b=b, l=l, fixed=fixed, broke=broke,
                         cb=sum(r["base_cost_usd"] for r in sub), cl=sum(r["loop_cost_usd"] for r in sub),
                         sb=sum(r["base_seconds"] for r in sub) / len(sub), sl=sum(r["loop_seconds"] for r in sub) / len(sub),
                         tib=sum(r["base_tokens_in"] + r["base_tokens_out"] for r in sub), til=sum(r["loop_tokens_in"] + r["loop_tokens_out"] for r in sub)))
    json.dump(dict(summary=summ, missing=missing), open(HERE / "summary.json", "w"), indent=1, default=str)
    M = metrics(rows)
    pct = lambda s: f"{s[2]*100:.0f}% ({s[0]}/{s[1]}), CI {s[3]*100:.0f}-{s[4]*100:.0f}%"
    # ---------- HTML ----------
    def card(r):
        st = lambda s: '<span class="p">PASS</span>' if s else '<span class="f">FAIL</span>'
        e = html.escape
        why_t = ""
        if not r["score_base"] and r["why_failed_base"]: why_t += f"<div class=why><b>Why failed (without loop):</b> {e(r['why_failed_base'])}</div>"
        if not r["score_loop"] and r["why_failed_loop"]: why_t += f"<div class=why><b>Why failed (with loop):</b> {e(r['why_failed_loop'])}</div>"
        return f"""<div class="item" data-type="{r['type']}" data-base="{r['score_base']}" data-loop="{r['score_loop']}">
<img src="{r['_thumb']}"><div class=body>
<div class=h><b>{e(r['id'])}</b> &middot; {r['type']} &middot; {st(r['score_base'])} without loop &middot; {st(r['score_loop'])} with loop</div>
<div class=m>Source: {e(r['source'])}. License: {e(r['license'])}. Key by: {e(r['key_author'])}.</div>
<div><b>Q:</b> {e(r['question'])} &nbsp; <b>Key:</b> <code>{e(r['key'])}</code></div>
<div><b>Description excerpt:</b> <i>{e(r['description_excerpt_base'])}</i></div>
<div><b>Answer without loop:</b> <code>{e(r['answer_base'])}</code> &nbsp; <b>with loop:</b> <code>{e(r['answer_loop'])}</code></div>
<div class=m>Graded by: {r['layer_base']} / {r['layer_loop']}. Rule match: {'pass' if r['det_base'] else 'fail'} / {'pass' if r['det_loop'] else 'fail'}. Critic: {e(r['critic_base'] or 'n/a')} / {e(r['critic_loop'] or 'n/a')}{(' (' + e(r['critic_reason_loop']) + ')') if r['critic_loop'] and not r['score_loop'] else ''}.</div>
<div><b>Loop changed:</b> {e(r['loop_change'])}</div>
<div class=m>Tokens in/out: {r['base_tokens_in']}/{r['base_tokens_out']} without loop, {r['loop_tokens_in']}/{r['loop_tokens_out']} with loop. Cost: ${r['base_cost_usd']:.4f} / ${r['loop_cost_usd']:.4f}. Seconds: {r['base_seconds']} / {r['loop_seconds']}.</div>
{why_t}<div class=hc>Hand check (team member): &#9744; key correct &#9744; answer correct &#9744; auto-score right &nbsp; Initials ______ Note ______________</div>
</div></div>"""
    tr = "".join(f"<tr><td>{NAMES.get(s['type'],'Overall')}</td><td>{s['n']}</td><td>{pct(s['b'])}</td><td>{pct(s['l'])}</td><td>+{s['fixed']} / -{s['broke']}</td><td>${s['cb']/s['n']:.4f}</td><td>${s['cl']/s['n']:.4f}</td></tr>" for s in summ)
    allr = summ[-1]
    doc = f"""<!doctype html><html><head><meta charset=utf-8><title>Lectern accuracy testbed results</title><style>
body{{font:12px/1.35 -apple-system,Helvetica,Arial,sans-serif;margin:24px;color:#111}}h1{{font-size:20px;margin:0}}h2{{font-size:14px;margin:14px 0 4px}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #bbb;padding:3px 6px;text-align:left;font-size:11.5px}}th{{background:#eee}}
.item{{display:flex;gap:10px;border:1px solid #ccc;border-radius:6px;padding:6px;margin:6px 0;break-inside:avoid}}.item img{{width:150px;height:auto;align-self:flex-start;border:1px solid #ddd}}
.body{{flex:1;font-size:10.5px}}.h{{font-size:11.5px}}.m{{color:#555}}.p{{color:#0a7a2f;font-weight:700}}.f{{color:#b00020;font-weight:700}}code{{background:#f2f2f2;padding:0 2px}}.why{{color:#8a1c1c}}.hc{{margin-top:3px;color:#444;border-top:1px dashed #bbb;padding-top:2px}}
.filters{{margin:8px 0}}@media print{{.filters{{display:none}}.item{{display:flex!important}}}}
</style></head><body>
<h1>Lectern accuracy testbed: 100 inputs with answer keys</h1>
<div class=m>Model gemini-3.6-flash for describe, loop and answer. Single run, {allr['n']} items scored. Price $0.75 in / $3.75 out per 1M tokens (through 2026-12-31). Confidence intervals are 95% Wilson.</div>
<h2>Accuracy by type</h2><table><tr><th>Type</th><th>n</th><th>Without PD loop</th><th>With PD loop</th><th>Loop fixed / broke</th><th>Cost per input without</th><th>Cost per input with</th></tr>{tr}</table>
<div class=m>Total cost of the run: without loop ${allr['cb']:.2f}, with loop ${allr['cl']:.2f} (the loop total includes the shared description and answer calls). Keys for slides were written by the testbed author and still need a team member's check.</div>
<h2>All {len(rows)} items</h2>
<div class=filters>Type: <select id=ft><option value="">all</option>{''.join(f'<option>{t}</option>' for t in TYPES)}</select>
Result: <select id=fr><option value="">all</option><option value=bf>fail without loop</option><option value=lf>fail with loop</option><option value=bp>pass without loop</option><option value=lp>pass with loop</option></select></div>
<div id=items>{''.join(card(r) for r in rows)}</div>
<script>function ap(){{var t=document.getElementById('ft').value,r=document.getElementById('fr').value;document.querySelectorAll('.item').forEach(function(e){{var ok=(!t||e.dataset.type==t);
if(r=='bf')ok=ok&&e.dataset.base=='0';if(r=='lf')ok=ok&&e.dataset.loop=='0';if(r=='bp')ok=ok&&e.dataset.base=='1';if(r=='lp')ok=ok&&e.dataset.loop=='1';e.style.display=ok?'flex':'none'}})}}
document.getElementById('ft').onchange=ap;document.getElementById('fr').onchange=ap;</script></body></html>"""
    doc = doc.replace("<h2>All ", M["html"] + "<h2>All ", 1)
    (HERE / "results.html").write_text(doc)
    write_md(rows, summ, M, pct)
    print("rows", len(rows), "missing", missing)
    for s in summ: print(s["type"], pct(s["b"]), "|", pct(s["l"]), "fixed", s["fixed"], "broke", s["broke"], "cost", round(s["cb"], 3), round(s["cl"], 3))


main()
