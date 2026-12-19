# Tier A accuracy check: public labelled datasets, Nov 26, 2026

The questions and answers come from published datasets, written by people. We wrote none of them. Method and code: `prototype/evaluate.py`.

**Method:** the release describes each image exactly as it would a slide. A separate text-only call answers the dataset's question **from the description alone, without the image**. A correct answer means the description carried the information a blind reader would need.

| Dataset | What | Items | Correct | Time (16 in parallel) |
|---|---|---|---|---|
| AI2D (`lmms-lab-encoder/ai2d`, test 0–49) | Science diagrams, multiple choice | 50 | **90%** | 45 s |
| ChartQA (`HuggingFaceM4/ChartQA`, test, human-written questions only, GPL-3.0) | Charts, short answers | 50 | **88%** | 40 s |

Describer: Gemini 3.6 Flash with the release prompt. Answerer: Gemini 3.6 Flash, no thinking. 0 failed calls.

## Where it fails

1. **Life-cycle diagrams (AI2D 37, 38, 39, 46).** 4 of the 5 misses are "which stage comes after the egg". The description lists the stages but loses the order or which label points to which drawing. That is the relationships layer, which the prompt says matters most.
2. **Colour questions (ChartQA 11, 20).** "Which line is the green one?" Our prompt deliberately avoids colour-only meaning (ERQ1), so colours are often left out. Fix: name colours *as well as* meaning, since lecturers say "the green line" out loud.
3. **Exact values on dense charts (ChartQA 31, 40, 41).** A misread bar value or point count.

## Limitations

- 50 items each, one run. Textbook diagrams and web charts are not lecture slides. This finds weaknesses; the headline M1 number still comes from lecture slides.
- The same model family describes and answers, which may flatter the result.
- The ChartQA scorer was corrected once after the run (it rejected "60%" for 0.6 and "62:29" for 2.13). Rescored from the saved answers, no new calls. 82% before, 88% after.
- AI2D licence not yet confirmed on the dataset card. Check before publishing results.
