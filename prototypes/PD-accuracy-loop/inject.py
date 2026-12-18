"""Build injected copies (3 deliberate errors per slide) and log them in injected-errors.json."""
import json, pathlib, copy
HERE = pathlib.Path(__file__).parent
SRC = HERE.parent.parent / "prototype/out/lecture2/descriptions"
# (kind, field, old, new, needles) - field is a JSON key; list fields use "parts" with old substring
SPEC = {
 "022": [("wrong_number", "parts", "Five small images", "Seven small images", ["seven"]),
         ("wrong_label", "parts", "'plane'", "'ship'", ["ship"]),
         ("invented_claim", "relationships", None, " The classifier then returns the label of the closest training image, which is 'dog', with a confidence of 92 percent.", ["92", "confidence", "dog"])],
 "023": [("wrong_number", "relationships", "final L1 distance score of 456", "final L1 distance score of 465", ["465"]),
         ("wrong_label", "parts", "Formula label: L1 distance:", "Formula label: L2 distance:", ["l2"]),
         ("invented_claim", "overview", None, " The slide also states that this metric takes about 2 milliseconds per image pair.", ["millisecond", "2 ms"])],
 "052": [("wrong_number", "parts", "dimensions 10x3072", "dimensions 12x3072", ["12x3072"]),
         ("wrong_label", "parts", "Parameters / Weights W", "Parameters / Weights V", ["weights v"]),
         ("invented_claim", "relationships", None, " The slide states that the bias b is learned with a softmax loss and a learning rate of 0.01.", ["softmax", "learning rate", "0.01"])],
}
log = {}
for pg, items in SPEC.items():
    d = json.load(open(SRC / f"page-{pg}.json")); inj = copy.deepcopy(d); entries = []
    for kind, field, old, new, needles in items:
        if isinstance(d[field], list):
            i = next(i for i, s in enumerate(inj[field]) if old in s)
            before = inj[field][i]; inj[field][i] = before.replace(old, new); after = inj[field][i]
        elif old:
            before = inj[field]; assert old in before; inj[field] = before.replace(old, new); after = inj[field]
        else:
            before = inj[field]; inj[field] = before + new; after = inj[field]
        entries.append({"kind": kind, "field": field, "original_text": old, "injected_text": new, "needles": needles, "field_after": after})
    json.dump(inj, open(HERE / f"injected-page-{pg}.json", "w"), indent=2)
    log[pg] = entries
json.dump(log, open(HERE / "injected-errors.json", "w"), indent=2)
