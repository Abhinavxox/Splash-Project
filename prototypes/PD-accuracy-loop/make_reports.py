import json, pathlib, html
HERE = pathlib.Path(__file__).parent
E = html.escape
CSS = "body{font:15px/1.5 system-ui,sans-serif;max-width:1000px;margin:24px auto;padding:0 16px;color:#111}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:6px;vertical-align:top;text-align:left}th{background:#eee}.supported{background:#e6f4e6}.wrong{background:#fbe3e3}.not_checkable{background:#fff3d6}"

def claims_table(cl):
    rows = "".join(f"<tr class='{c['verdict']}'><td>{E(c['id'])}</td><td>{E(c['type'])}</td><td>{E(c['text'])}</td><td><b>{c['verdict']}</b> ({c['source']})</td><td>{E(c['evidence'])}" +
                   "".join(f"<br><small>URL: {E(u['title'] or '')} {E(u['uri'])}</small>" for u in c.get("urls", [])) + "</td></tr>" for c in cl)
    return f"<table><tr><th>ID</th><th>Type</th><th>Claim</th><th>Verdict</th><th>Evidence</th></tr>{rows}</table>"

def render(r):
    h = f"<h1>Check report: slide {r['page']} ({r['variant']})</h1><p>Model {E(r['model'])}. Fix rounds used: {r['rounds_used']} (max 2). Tokens in/out: {r['tokens_in']}/{r['tokens_out']}. Calls: {r['calls']} (search calls {r['search_calls']}). Seconds: {r['seconds']}.</p>"
    if "injection_results" in r:
        h += "<h2>Injected errors</h2><table><tr><th>Kind</th><th>Caught in round 0</th><th>Gone from final description</th><th>Still flagged for human</th></tr>" + "".join(
            f"<tr><td>{i['kind']}</td><td>{i['caught_round0']}</td><td>{i['gone_from_final']}</td><td>{i['still_flagged_final']}</td></tr>" for i in r["injection_results"]) + "</table>"
    for rd in r["rounds"]:
        h += f"<h2>Round {rd['round']}: {rd['n_wrong']} wrong claim(s)</h2>" + claims_table(rd["claims"])
        if rd["round"] > 0:
            h += f"<details><summary>Description checked in this round</summary><pre>{E(json.dumps(rd['description'], indent=1))}</pre></details>"
    h += "<h2>Flagged needs_human_check (for SAS staff)</h2>"
    h += ("<ul>" + "".join(f"<li>{E(c['text'])} ({c['verdict']}): {E(c['evidence'])}</li>" for c in r["needs_human_check"]) + "</ul>") if r["needs_human_check"] else "<p>None.</p>"
    return f"<!doctype html><meta charset=utf-8><title>Check report {r['page']}</title><style>{CSS}</style>{h}"

for p in sorted((HERE / "out").glob("*/page-*/check-report.json")):
    (p.parent / "report.html").write_text(render(json.load(open(p))))
