# P2: Braille output (R3)

Owner: Abhinav Pandey. Code: `prototype/braille.py`. Tests: `prototype/tests/test_braille.py`. Test report: [TEST-REPORT.md](TEST-REPORT.md).
Status: **built Dec 16, 2026; checked by the tool chain only, not by a braille reader.**

## 1. Objective

A braille reader gets the same content as P1 (slide text, overview, parts, relationships, formulas, tables) as braille, on their refreshable display, the APH Monarch, or an embosser.

## 2. Risk

- **Technical:** can braille be made automatically without losing numbers, labels or math symbols?
- **Requirement:** R3 is the least confirmed requirement. No braille or Monarch user has confirmed they need a file, rather than their screen reader's own braille output from P1's HTML.

## 3. Design

```
P1 descriptions (out/<name>/descriptions/page-NNN.json)
 → braille.py
     text    → liblouis, UEB grade 2 (en-ueb-g2.ctb)
     math    → liblouis, UEB grade 1 on the LaTeX source (no contractions, every symbol kept)
     check   → translate back to print; count numbers and words that survive
 → out/<name>/braille/
     <name>.brf              Braille Ready File, 32 cells per line, 25 lines per page
     <name>-preview.txt      same braille as Unicode cells, for sighted checkers
     graphics/page-NNN.png   black-and-white slide image for a tactile viewer
     check.csv               back-translation result per slide
```

### Design decisions and why

| Decision | Why |
|---|---|
| liblouis, not our own translator | Open source (LGPL), used by NVDA, JAWS and BrailleBlaster. Our own translator would be slower to build and less correct |
| UEB grade 2 for text | UEB is the braille code adopted in Canada and the US. Grade 2 (contracted) is what adult braille readers normally read |
| Math as UEB grade 1 LaTeX, not real math braille | Grade 1 keeps every symbol. Proper UEB technical or Nemeth needs MathML through MathCAT, and a braille reader to check it. Stretch goal |
| 32 cells per line by default | The Monarch's braille line is 32 cells. `--width 40` for most 40-cell displays and embossers |
| BRF output | A standard braille file the Monarch, most braille displays and embossers open (see section 4) |
| Same order as the HTML page | A student can switch between speech (P1) and braille (P2) and find the same thing in the same place |
| Back-translation check built in | Catches tool-chain bugs automatically. It found one on day one (section 5) |

## 4. How it fits the tools students use, including the Monarch

What the APH Monarch opens, according to APH's own Monarch FAQ and best-practices documents (checked Dec 16, 2026; may change with updates):

| Monarch feature | File types (APH) | What P2 gives it |
|---|---|---|
| Braille reading | BRF, BRL, eBraille (eBRF), TXT, DOCX, EPUB, PDF and more | `<name>.brf` |
| Tactile Viewer (graphics) | PDF, PNG, JPG, BMP (APH says PDF is more reliable than image files) | `graphics/page-NNN.png` |

Sources: [APH Monarch FAQ](https://aph.org/app/uploads/2024/09/Monarch-FAQ.docx), [APH Best Practices, Monarch reference](https://louis.aph.org/documents/Best-Practices-Monarch-Reference.docx), [APH on the BRF to eBraille converter](https://www.aph.org/blog/introducing-the-brf-to-ebraille-converter/).

| Other tool | Fit |
|---|---|
| 40-cell refreshable displays (Focus, Brailliant) | Open the BRF (`--width 40`), or read P1's HTML through the screen reader |
| Embossers | Print the BRF on paper |
| NVDA with MathCAT | Already turns P1's MathML into math braille. This may make P2's math unnecessary for NVDA users. Ask users |

**Not done for the Monarch yet:**
- **eBraille.** APH's newer format. APH offers a BRF-to-eBraille converter; we have not produced eBraille ourselves.
- **Real tactile graphics.** Our PNG still contains print text, which cannot be read by touch. A proper tactile graphic removes text or replaces it with braille labels, which a transcriber normally does.
- **Tested on a real Monarch.** We do not have one. UWindsor SAS may; ask in January.

## 5. What it did

On CS231n lecture 2, slides 22, 23, 52 (Dec 16):
- One BRF file, 3 tactile PNGs, a preview and a check file.
- Back-translation: **136 / 136 numbers** and **719 / 720 words** survived. The one lost word is the variable "d" in the LaTeX `d_1`.
- **Bug found and fixed:** `lou_translate` treats a backslash in its input as an escape, so LaTeX `\sum` lost its `\s` and became "um". Back-translation also failed on any line with `\` (the braille sign for "ou"). Fixed by doubling backslashes; a regression test now guards it.

## 6. Limits

- Not checked by a braille reader. The back-translation check proves the tool chain, not readability.
- Math is UEB grade 1 LaTeX, not UEB technical or Nemeth.
- Tactile PNGs keep print text; not checked on a Monarch.
- Only as correct as P1's descriptions.

## 7. Decision

- Date: Dec 16, 2026
- Result: works end to end; 136/136 numbers and 719/720 words survive back-translation; one tool-chain bug found and fixed
- Decided: keep P2 as a feasibility prototype for the demo. Do not claim braille users can read it. Next: MathCAT for real math braille; ask SAS for a Monarch and a braille reader in January
- Copied to `docs/decisions-log.md`: yes
