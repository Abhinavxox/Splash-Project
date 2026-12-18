# Assistive technology blind students use, and the scope we did not take

Written Dec 18, 2026, from general knowledge, to support the week 4 research. **Each row needs a source before it is used in a report or slide** (the Source column is empty until someone checks it). Owner: whoever presents point 1 or 2.

## 1. Technologies

| Group | Examples | What it does | Gap for course material | Source |
|---|---|---|---|---|
| Screen readers | JAWS, NVDA (Windows), VoiceOver (Mac/iOS), TalkBack (Android), Narrator | Reads text and structure aloud or sends it to a braille display | Reads only text and tags; a picture without a description is "image" | |
| Refreshable braille displays | HumanWare Brailliant, Focus, Orbit Reader | One line of braille cells, driven by the screen reader | Same as the screen reader: only text it is given | |
| Multi-line braille tablets | **APH Monarch** (APH + HumanWare) | Several lines of braille plus tactile graphics; reads BRF, eBraille, PDF, images | Graphics show as raised shapes, but labels and meaning still need a person or a description | |
| Braille notetakers | BrailleNote Touch | Braille keyboard and display with apps for notes and documents | Note taking, not access to visuals | |
| Braille embossers and translation | Index, ViewPlus embossers; Duxbury, liblouis | Print standard braille documents on paper (students use these printouts, per lead Dec 18); translate text to braille | Needs text first; math needs Nemeth or UEB technical | |
| Tactile graphics | Swell paper, PIAF, 3D printing | Raised diagrams | Made by hand by specialists; slow; labels must be braille | |
| AI and camera apps | Be My Eyes / Be My AI, Seeing AI, Envision, Google Lookout | Describe photos and read printed text with a camera or file | Tuned for everyday photos; not checked for technical diagrams or values | |
| Human help apps | Be My Eyes volunteers, Aira | A sighted person describes through video | Depends on a person; privacy | |
| Magnifiers (low vision) | ZoomText, OS zoom, high contrast | Enlarge and recolour the screen | Picture still needs to be legible when enlarged | |
| Audio and digital books | DAISY, Bookshare | Accessible textbooks | Covers published books, not instructors' own slides | |
| Math access | MathCAT, MathJax, MathML | Reads coded math aloud and in braille | Works only if the math is coded, not a picture | |
| Data and graphs | Sonification (Highcharts sonify, SAS Graphics Accelerator) | Turns chart data into sound | Needs the underlying data, not a picture of a chart | |
| PDF remediation | Adobe auto-tag, Equidox, CommonLook | Add tags to PDFs | Add no meaningful alt text; need human review (research/candidates/07-current-solutions.md) | 07-current-solutions.md |
| Institutional support | SAS (Student Accessibility Services) | Arranges accommodations and accessible formats | Per request, takes time, staff-limited (SAS interview, Nov 24) | research/interviews (SAS) |

## 2. Scope we saw and did not take

| Area | Why it matters | Why we did not take it (to confirm with team) |
|---|---|---|
| Lecture videos and live lectures | Much teaching is spoken plus visuals on screen | Needs frame capture and sync; larger than our time |
| Live whiteboard and in-class drawing | Not captured in any file | No source file to process |
| Exams and test accommodations | High stakes | Run by SAS and exam office; ethics and risk |
| Textbooks | Large share of reading | Already covered by Bookshare and publishers |
| Code, IDEs and lab work | Core in CS courses | Different problem (tool accessibility) |
| LMS navigation (Brightspace) | Where material is found | The vendor's responsibility |
| Instructor training | Fixes the problem at the source; the "instructors take double time" idea | Not a software intervention we could prove in the time; this is why the time-saving goal was dropped |
| Authoring tools (alt text at the source) | Prevents the problem | Needs instructor adoption; slow to prove |
| Tactile graphics production | What braille readers prefer for diagrams | Specialist skill and equipment |
| Math braille (Nemeth / UEB technical) | Needed for STEM | Needs a braille expert to check; listed as a limit |
| Low vision (magnification, contrast) | Bigger group than blind students | Partly covered by settings in Lectern; not the focus |

## 3. What we chose
Lecture slide PDFs: the visual content (diagrams, charts, formulas) explained in words, with follow-up questions and braille output. The reason was that this is where the meaning is lost and where software can act without a person in the loop. See `system-analysis.md` §2.
