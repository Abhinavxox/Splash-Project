"""SAS review of slide descriptions (week 10, PD-1).

A person can correct a description and mark a slide approved. Files, per lecture folder:
  review/page-NNN.json           {status: "approved"|"pending", edited, updated_at, note}
  review/page-NNN.original.json  the description before the first edit (never overwritten)
The description file itself (descriptions/page-NNN.json) holds the corrected text, so every
other part of the app (Explain, Ask, braille, narration) uses it without changes.
No login yet: the review is not tied to a person. That is a known limit.
"""
import datetime
import json
import pathlib

MAX_TEXT = 4000
MAX_PARTS = 60


class ReviewError(Exception):
    pass


def path(out_dir, page):
    return pathlib.Path(out_dir) / "review" / f"page-{page:03d}.json"


def load(out_dir, page):
    f = path(out_dir, page)
    return json.loads(f.read_text()) if f.exists() else {"status": "pending", "edited": False, "updated_at": None, "note": ""}


def clean_edit(edit, current):
    """Validate an edit of the three text fields. Formulas and tables are kept as they are."""
    if not isinstance(edit, dict):
        raise ReviewError("The description is not valid.")
    overview = edit.get("overview", current.get("overview", ""))
    parts = edit.get("parts", current.get("parts", []))
    rel = edit.get("relationships", current.get("relationships", ""))
    if not isinstance(overview, str) or not overview.strip():
        raise ReviewError("The overview cannot be empty.")
    if not isinstance(rel, str) or not isinstance(parts, list) or not all(isinstance(p, str) for p in parts):
        raise ReviewError("The description is not valid.")
    parts = [p.strip() for p in parts if p.strip()]
    if len(parts) > MAX_PARTS or any(len(x) > MAX_TEXT for x in [overview, rel, *parts]):
        raise ReviewError("The description is too long.")
    return {**current, "overview": overview.strip(), "parts": parts, "relationships": rel.strip()}


def save(out_dir, page, status=None, description=None, note=None):
    """Apply an edit and/or a status. Returns the new review record."""
    out = pathlib.Path(out_dir)
    df = out / "descriptions" / f"page-{page:03d}.json"
    if not df.exists():
        raise ReviewError("That slide has not been described.")
    rec = load(out, page)
    if status is not None:
        if status not in ("approved", "pending"):
            raise ReviewError("Status must be approved or pending.")
        rec["status"] = status
    if note is not None:
        rec["note"] = str(note)[:500]
    if description is not None:
        current = json.loads(df.read_text())
        new = clean_edit(description, current)
        if new != current:
            orig = path(out, page).with_name(f"page-{page:03d}.original.json")
            orig.parent.mkdir(parents=True, exist_ok=True)
            if not orig.exists():
                orig.write_text(json.dumps(current, indent=2))
            df.write_text(json.dumps(new, indent=2))
            rec["edited"] = True
    rec["updated_at"] = datetime.datetime.now().isoformat(timespec="seconds")
    path(out, page).parent.mkdir(parents=True, exist_ok=True)
    path(out, page).write_text(json.dumps(rec, indent=2))
    return rec
