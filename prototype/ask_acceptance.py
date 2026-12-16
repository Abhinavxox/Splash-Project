"""Live acceptance test for ask.py (P1, R2). Calls the real model.

Usage: python3 ask_acceptance.py TEST_SET.json OUT_DIR RESULT.json
Writes every question, key and model answer to RESULT.json for grading by a person.
"""
import json
import sys

import ask
import describe


def main():
    test_set, out_dir, result_path = sys.argv[1:4]
    backend, model, client = describe.load_backend()
    items = json.load(open(test_set))["items"]
    results = []
    for it in items:
        try:
            r = ask.answer(client, backend, it["question"], it["page"], out_dir)
            ask.log(out_dir, it["page"], it["question"], r)
            results.append({**it, "answer": r["answer"], "found_on_slide": r["found_on_slide"],
                            "seconds": r["seconds"], "usage": r["usage"], "error": None})
        except ask.AskError as e:
            results.append({**it, "answer": None, "error": str(e)})
        print(f"slide {it['page']}: {results[-1]['answer'] or results[-1]['error']}", file=sys.stderr)
    json.dump({"backend": backend, "model": model, "results": results}, open(result_path, "w"),
              indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
