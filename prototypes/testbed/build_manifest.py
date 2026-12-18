"""Build the 100-item testbed: download images + answer keys from public datasets into data/, write manifest.csv.
Slide items (20) come from slides_keys.csv (keys written by the testbed author) and the repo's own slide images.
Run: ../../prototype/.venv/bin/python build_manifest.py
"""
import csv, io, json, pathlib, random, shutil, urllib.parse, urllib.request
from PIL import Image

HERE = pathlib.Path(__file__).parent
IMG = HERE / "data" / "images"
IMG.mkdir(parents=True, exist_ok=True)
REPO = HERE.parent.parent
SEED = 8117
HF = "https://datasets-server.huggingface.co/rows?"


def rows(dataset, split, lo, hi):
    out = []
    for off in range(lo, hi, 100):
        q = urllib.parse.urlencode({"dataset": dataset, "config": "default", "split": split, "offset": off, "length": 100})
        with urllib.request.urlopen(HF + q) as r:
            out += [(b["row_idx"], b["row"]) for b in json.load(r)["rows"]]
    return out


def save_png(url, dest):
    raw = urllib.request.urlopen(url).read()
    Image.open(io.BytesIO(raw)).convert("RGB").save(dest)


def main():
    rnd = random.Random(SEED)
    man = []
    # AI2D: 30 multiple-choice science diagram questions (test split, rows 100-599; rows 0-49 were used in the Nov 26 eval)
    pool = rows("lmms-lab-encoder/ai2d", "test", 100, 600)
    for idx, r in rnd.sample(pool, 30):
        id_ = f"ai2d-{idx:05d}"
        save_png(r["image"]["src"], IMG / f"{id_}.png")
        opts = r["options"]
        man.append(dict(id=id_, type="ai2d", source="AI2D (Kembhavi et al. 2016) via HF lmms-lab-encoder/ai2d test",
                        license="see original AI2D release (Allen AI); HF card states none", question=r["question"],
                        options=json.dumps(opts), key=opts[int(r["answer"])], key_index=str(r["answer"]),
                        key_author="published dataset annotation", image=f"data/images/{id_}.png"))
    # ChartQA: 30 human-written questions
    pool = [(i, r) for i, r in rows("HuggingFaceM4/ChartQA", "test", 0, 1000) if r["human_or_machine"] == 0]
    for idx, r in rnd.sample(pool, 30):
        id_ = f"chartqa-{idx:05d}"
        save_png(r["image"]["src"], IMG / f"{id_}.png")
        man.append(dict(id=id_, type="chartqa", source="ChartQA (Masry et al. 2022) via HF HuggingFaceM4/ChartQA test, human-written questions",
                        license="GPL-3.0 (HF card)", question=r["query"], options="", key=r["label"][0], key_index="",
                        key_author="published dataset annotation", image=f"data/images/{id_}.png"))
    # im2latex-100k: 20 formulas, key = normalized LaTeX shipped with the dataset
    pool = rows("yuntian-deng/im2latex-100k", "test", 0, 1000)
    for idx, r in rnd.sample(pool, 20):
        id_ = f"math-{idx:05d}"
        save_png(r["image"]["src"], IMG / f"{id_}.png")
        man.append(dict(id=id_, type="math", source="im2latex-100k (Deng et al. 2017) via HF yuntian-deng/im2latex-100k test",
                        license="CC0-1.0 (HF card)", question="Write the LaTeX source of the formula in the image.", options="",
                        key=r["formula"], key_index="", key_author="published dataset annotation", image=f"data/images/{id_}.png"))
    # slides: keys by testbed author
    with open(HERE / "slides_keys.csv") as f:
        for s in csv.DictReader(f):
            id_ = s["id"]
            src = REPO / s["source_image"]
            Image.open(src).convert("RGB").save(IMG / f"{id_}.png")
            man.append(dict(id=id_, type="slide", source=s["source_name"], license="public lecture slides (CS231n / Georgia Tech), used for evaluation only",
                            question=s["question"], options="", key=s["key"], key_index="",
                            key_author="testbed author, to be checked by a team member", image=f"data/images/{id_}.png"))
    with open(HERE / "manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(man[0]))
        w.writeheader(); w.writerows(man)
    print(len(man), "items")


main()
