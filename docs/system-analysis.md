# System analysis and system design

Written Dec 16, 2026. This file covers guide sections C, D, E8 and N2 of `docs/splash-guide-gap-audit.md`.

Diagrams are in Mermaid, which GitHub renders. A visual copy is in `docs/system-analysis.html`.

Labels used here:
- **Evidence:** we have it, with a file.
- **To get:** planned, not yet done.
- **Assumption:** not tested.

---

## 1. The real use case (problem first)

| Question | Answer | Source |
|---|---|---|
| **For whom?** | Blind and low vision university students who use a screen reader or a braille display | Evidence: SAS interview Nov 24; `research/evidence-register.md` |
| **Their objective** | Learn the same information as their classmates from the same course material (slides, PDFs, diagrams, charts, formulas) | Evidence: ER3 problem statement |
| **The difficulty** | A screen reader reads text only. The meaning of a diagram, chart or formula is lost | Evidence: our scan of 27 lecture PDFs (12 untagged, 376 of 1,852 pages mostly picture, 3% of figures described, 0 formulas described) |
| **Why it happens** | Slides are made by sighted people for sighted people. Describing visuals takes time and skill. Tagging tools fix structure, not meaning. SAS works per request | Evidence: PDF scan, SAS interview. Assumption: instructor workload. To get: one instructor's view |
| **Consequence** | The student depends on a sighted person (SAS, a tutor, a friend), waits, loses independence and privacy, or misses the content | Evidence: SAS interview, literature. To get: the students' own words (the Nov 30 ACB and NABS replies) |

**A real use case (scenario):** a blind student in COMP 2540 opens the week-5 slides on Brightspace the night before a lab. Slide 23 is a picture of two pixel grids and a formula. VoiceOver says "image". Today, the student emails SAS or asks a friend and waits. With Lectern, the student opens the lecture, hears the overview of slide 23, and asks "how is the third grid computed?". They get the answer in about 3 seconds, without a sighted person.

**Prototype vs the real use case:**

| Real use case needs | Prototype today | Gap |
|---|---|---|
| The student's real course PDFs (UWindsor) | Public CS231n and Georgia Tech lectures | To get: 10+ UWindsor slides (M1 plan) |
| Works on the student's own screen reader | axe-core: 0 violations; built for VoiceOver, NVDA, JAWS | To get: VoiceOver/NVDA walk-through; a session with a real user (M2) |
| Correct information | AI2D 90%, ChartQA 88%, Ask 14/15 | To get: M1 on 20 labelled slides |
| Available when needed, no waiting | 98 slides in under 2 min; live website | Evidence |
| Braille for braille readers | BRF file; 136/136 numbers survive the back-translation check | To get: a braille reader checks it |
| Private | Slides are sent to Google Gemini | Assumption: acceptable. To get: an SAS / privacy office view |

---

## 2. System map: where the information gets lost

```mermaid
flowchart LR
  I[Instructor<br/>makes slides] -->|PDF / PPTX| B[Brightspace]
  B -->|download| S[Blind student]
  S --> SR[Screen reader<br/>VoiceOver / NVDA / JAWS]
  SR -->|"image" — meaning lost ✗| S
  S -->|request, waits days| SAS[Student Accessibility<br/>Services]
  SAS -->|manual description| S
  S -->|asks| H[Friend / tutor]
  H -->|explains| S
  B -.->|Lectern: PDF in| L[Lectern]
  L -.->|described slides, answers, braille| S
  L -.->|BRF| BD[Braille display / APH Monarch]
  BD -.-> S
  classDef broken fill:#fde8e4,stroke:#a31b00;
  classDef ours fill:#e7f0fb,stroke:#0b5cad;
  class SR broken
  class L ours
```

**Where the mechanism is:**
- The visual meaning is never encoded as text at the source (instructor), and nothing downstream adds it automatically.
- SAS adds it by hand, per request, so it is slow and does not scale.
- Lectern acts at that point: it turns the picture into structured text the student's existing tools can read.

## 3. The four roles (guide line 436)

| Role | Who | Notes |
|---|---|---|
| Experiences the problem | Blind and low vision students | |
| Owns the problem | The university (AODA duty), carried out through SAS | Evidence: SAS interview |
| Can change the situation | Instructors (at the source), SAS (per request), the student (with a tool) | |
| Direct user of Lectern | The student. Possibly SAS later, to check outputs before release | Decision: student-first (decisions log) |

## 4. Why hasn't this been done by professional engineers?

Partly, it has:
- Be My AI and Seeing AI describe photos.
- Microsoft and Adobe add alt text.
- MathCAT reads coded math.

What is still hard, and is our engineering problem:
1. **Accuracy on technical diagrams.** A wrong value teaches something false. General describers are tuned for photos.
2. **Structure.** A student needs the overview first, then parts, relationships, math and tables, all navigable by heading. A single alt-text paragraph doesn't do that.
3. **Staying on the slide.** Follow-up answers must not invent outside facts.
4. **Braille output with math**, sized for the devices students actually use.
5. **Privacy and cost at the scale of a university.**

Our work is the engineering around the model: the schema, the prompts, the tests against answer keys, the refusal behaviour, the braille check.

**Claims to avoid:**
- "Nobody has combined these." ER1 feedback warned that maybe nobody needed to.
- Any claim about professional engineers that we have no evidence for.

---

## 5. UML and design diagrams

### 5.1 Use case diagram

```mermaid
flowchart LR
  ST((Student)):::actor
  SA((SAS staff)):::actor
  GM((Gemini API)):::ext
  subgraph Lectern
    U1([Upload lecture PDF])
    U2([Read a slide explained])
    U3([Ask about a slide])
    U4([Download braille])
    U5([Change reading settings])
    U6([Try the example lecture])
  end
  ST --- U2 & U3 & U4 & U5 & U6
  ST --- U1
  SA -.- U1
  U1 --- GM
  U3 --- GM
  classDef actor fill:#fff,stroke:#333;
  classDef ext fill:#f3f3f3,stroke:#999,stroke-dasharray:3;
```

### 5.2 Component diagram

```mermaid
flowchart TB
  subgraph Browser
    UI[React app: Library, Explain, Ask, Braille, Settings, Help]
  end
  subgraph Server["Python back end (laptop) / Vercel function (web)"]
    API[server.py — JSON API]
    RUN[run.py — PDF pipeline]
    DES[describe.py — slide → JSON]
    ASK[ask.py — answer from one slide]
    BRL[braille.py — liblouis → BRF]
    HTML[build_html.py — MathML, accessible HTML]
  end
  subgraph Store[Files per lecture]
    IMG[(images/*.png)]
    DSC[(descriptions/*.json)]
    BRF[(braille/*.brf)]
    LOG[(runs.csv, ask-log.csv)]
  end
  UI -->|HTTP JSON| API
  API --> RUN --> DES
  API --> ASK
  API --> BRL
  API --> HTML
  RUN --> IMG
  DES --> DSC
  ASK --> DSC
  BRL --> BRF
  DES & ASK -->|vision model| G[(Google Gemini)]
  RUN -->|pdftoppm, pdftotext| P[(poppler)]
  HTML -->|LaTeX→MathML| PD[(pandoc)]
  BRL -->|UEB grade 2| LL[(liblouis)]
```

### 5.3 Sequence: upload and describe a lecture

```mermaid
sequenceDiagram
  actor S as Student
  participant UI as React app
  participant API as server.py
  participant R as run.py
  participant G as Gemini
  S->>UI: choose PDF, "Make accessible"
  UI->>API: POST /api/upload (PDF bytes)
  API->>API: check %PDF, size ≤ 60 MB
  API->>R: run pipeline
  loop each page
    R->>R: pdftoppm → PNG, pdftotext → text
    R->>G: image + text + schema prompt
    G-->>R: JSON (overview, parts, relationships, math, tables)
    R->>R: save descriptions/page-NNN.json, log tokens
  end
  R-->>API: lecture name
  API-->>UI: {name}
  UI-->>S: opens lecture, focus on slide heading
```

### 5.4 Sequence: ask a follow-up question (R2)

```mermaid
sequenceDiagram
  actor S as Student
  participant UI as AskPanel
  participant API as ask endpoint
  participant A as ask.py
  participant G as Gemini
  S->>UI: types or clicks a question
  UI->>API: POST {page, question, history ≤ 6 turns}
  API->>A: validate (not empty, ≤ 500 chars, slide exists)
  A->>G: slide image + saved description + history + "answer only from this slide"
  G-->>A: {answer, found_on_slide}
  A-->>API: answer
  API-->>UI: 200 {answer}
  UI-->>S: added to the conversation, read out by the live region
```

### 5.5 Sequence: braille (R3)

```mermaid
sequenceDiagram
  actor S as Student
  participant UI as BraillePanel
  participant B as braille.py
  participant L as liblouis
  S->>UI: width 32 (Monarch), "Make braille"
  UI->>B: build(width=32)
  B->>L: paragraphs → UEB grade 2 (math → grade 1)
  L-->>B: ASCII braille
  B->>B: wrap 32 cells, 25 lines/page, form feeds
  B->>L: back-translate to check
  B-->>UI: BRF, preview, check (numbers / words kept)
  S->>UI: download BRF → braille display
```

### 5.6 Data model (class diagram)

```mermaid
classDiagram
  class Lecture { name; title; slides: int; braille: bool }
  class Slide { page: int; title; text; image }
  class Description { has_visual: bool; overview; parts: list; relationships }
  class MathItem { latex; spoken_context; mathml }
  class Table { caption; rows: list }
  class Turn { question; answer }
  class BrailleOutput { width; brf; preview; numbers_kept; words_kept }
  class Settings { detail; size; contrast; slideText; images }
  Lecture "1" *-- "many" Slide
  Slide "1" *-- "1" Description
  Description "1" *-- "many" MathItem
  Description "1" *-- "many" Table
  Slide "1" o-- "many" Turn : conversation
  Lecture "1" o-- "0..1" BrailleOutput
```

### 5.7 Deployment diagram

```mermaid
flowchart LR
  subgraph Laptop["Team laptop (full version)"]
    PY[Python server :8000] --- TOOLS[poppler, pandoc, liblouis]
    PY --- FILES[(prototype/out)]
  end
  subgraph Vercel["Vercel (public website)"]
    STATIC[Static React app + ready-made lectures + BRF]
    FN[Python function: /api/ask]
  end
  USER[Student browser + screen reader] --> STATIC
  USER --> FN
  USER -.local demo.-> PY
  FN --> GEM[(Google Gemini API)]
  PY --> GEM
  GH[(GitHub repo)] -->|push to main| Vercel
```

### 5.8 Activity: the student's journey

```mermaid
flowchart TD
  A[Open Lectern] --> B{First visit?}
  B -- yes --> W[Welcome guide, 4 steps] --> E
  B -- no --> E[Open a lecture]
  E --> X[Explain: hear the overview]
  X --> D{Need more?}
  D -- details --> X2[Parts, relationships, formulas, tables] --> D
  D -- question --> Q[Ask: pick or type a question]
  Q --> R{Answer on the slide?}
  R -- yes --> Q2[Follow-up] --> D
  R -- no --> N["The slide does not show that"] --> D
  D -- braille --> BR[Download BRF] --> F[Read on a braille display]
  D -- done --> Z[Next slide]
```

---

## 6. Evidence plan: what proves each claim

| Claim (defense point) | Evidence we have | Evidence still to get | Owner (final plan) | Status |
|---|---|---|---|---|
| The problem is real (1) | PDF scan, 60 sources, SAS interview | Summaries of the ACB and NABS replies; UWindsor PDF scan | Aakriti / Khemraj | Partly |
| The intervention fits the system (2) | This file, decisions log | One instructor or SAS view on where the fix should be | Abhinav | Partly |
| The product works (3) | Live site, 44 + 12 tests, demo | Run on 3 full UWindsor lectures | Abhinav | Partly |
| Method and quality (4) | Decisions log, design and test reports, axe-core 0 | VoiceOver/NVDA walk-through, cost register, team rubric | Khemraj | Partly |
| It removes the problem (5) | — | **M2 sessions** with blind or low vision students; M1 on 20 slides | Shrijana / Aakriti | **Missing** |
| Impact and scale (6) | M3 met (98 slides < 2 min) | M4 cost per lecture, scaling strategy | Khemraj | **Missing** |
| Evidence-based (7) | Impact criteria frozen before testing | `results/summary.md`, hypotheses final status | Aakriti / Khemraj | **Missing** |
