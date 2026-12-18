"""Step 3 build: inject each slide's manifest into player.html -> out/page-NNN/player.html (no server needed)."""
import json
from common import HERE, OUT
tpl = (HERE / "player.html").read_text()
for p in (22, 23, 52):
    m = json.loads((OUT / f"page-{p:03d}" / "manifest.json").read_text())
    (OUT / f"page-{p:03d}" / "player.html").write_text(tpl.replace("__PAGE__", str(p)).replace("__MANIFEST__", json.dumps(m)))
