# P2: Braille output (R3)

Owner: Abhinav Pandey. Planned code: `prototype/braille.py`. Status: designed, not built.

## 1. Objective

A braille reader gets the same description as P1, as correct braille, including math, on their braille display or embosser.

## 2. Risk

- **Technical:** can we make correct braille automatically, especially math (Nemeth or UEB technical)?
- **Requirement:** R3 is the least confirmed requirement. We have found no braille display (e.g. Monarch) user to confirm students need a file, rather than their screen reader's braille.

## 3. Design

```
P1 descriptions (JSON per slide)
 → braille.py
     text parts → liblouis (lou_translate, UEB grade 2 table)
     math       → minimum: LaTeX kept as text in UEB
                  stretch: MathML → MathCAT → Nemeth or UEB math
 → lecture.brf (Braille Ready File, one per lecture)
 → also shown as Unicode braille on screen for sighted checkers
```

| Decision | Why |
|---|---|
| Use liblouis, not our own translator | Open source (LGPL), used by NVDA, JAWS and BrailleBlaster. Writing a braille translator ourselves would be wrong and slow |
| Output .brf | Standard file that braille displays and embossers open |
| Math is the stretch, not the minimum | Math braille is the hardest part and needs a braille reader to check it |

## 4. How it fits existing tools

| Tool | Fit |
|---|---|
| Refreshable braille displays (Focus, Brailliant, Monarch) | Open .brf files directly, or read P1's HTML through the screen reader |
| Embossers | Print .brf on paper |
| NVDA with MathCAT | Already turns MathML into braille, so P1's MathML may already cover math braille for NVDA users. This is why P2 may not be needed: we must ask users |

## 5. Test

- Back-translate the braille to text and compare labels and numbers with the description.
- Limit: this checks the tool, not whether braille readers find it correct. No braille reader has checked it.

## 6. Decision (fill in after the test)

- Date:
- Result:
- Decided:
- Copied to `docs/decisions-log.md`: yes / no
