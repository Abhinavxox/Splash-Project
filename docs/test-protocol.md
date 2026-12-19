# Test protocol: how we prove Lectern helps

**Status:** rules fixed on Dec 19, 2026, **before** any of these tests is run. Nothing here runs until the lead says so.
**Why fixed in advance:** the course guide (P2-15, P3-16) and the instructor's email (FP-11) require success criteria defined before results are known. Changing a rule after seeing results must be recorded as a change, with the reason, and both results reported.

We provide evidence in two ways:

| Track | What it shows | Who runs it |
|---|---|---|
| **A. Test bed** | Lectern's descriptions carry the right facts (accuracy, N1) | Team, on the lead's go |
| **B. Real person** | A real user can understand and use the material (impact, M2, defense point 5) | The lead adds the person; team runs the session |

---

## Track A: test bed re-run (week 11, "pipeline v2")

### A1. What is frozen
- The **100 items, their answer keys and the v1 prompts** in `prototypes/testbed/` (`FREEZE.json` holds their SHA-256 hashes). Re-check the hashes before the run; if any differ, stop.
- The **critic model** (`gemini-3.8-flash`) and its prompt.
- The **v1 grading rules** (exact text, numeric tolerance, normalised text, LaTeX rule). v1 numbers are always reported with these rules.

### A2. What may change (and only this)
- Lectern's own pipeline: description prompt, checker rules, checker thinking level, which claim types are checked.
- Every change must fix a **root cause** written in `prototypes/testbed/week11/ROOT-CAUSES.md`, and must be **general**: it would apply to any lecture, not to a test item.

### A3. Not allowed
- Any rule, prompt text or code that names, matches or special-cases a test item, its picture or its answer.
- Editing answer keys after seeing results. A key found to be wrong is reported as a key error with evidence; the item stays and is scored both ways.
- Dropping items, re-running until a better number appears, or reporting the best of several runs.
- Changing the critic or the v1 grading rules. A new rule (e.g. a looser LaTeX match) is reported **separately** as "v2 grader", next to the unchanged v1 numbers.

### A4. Models
| Step | Model | Notes |
|---|---|---|
| Describe | `gemini-3.6-flash` | Same as v1 |
| Check (accuracy loop) | `gemini-3.6-flash` | Thinking level as chosen in the fix, stated in the report |
| Answer the test question from the description ("conclusions") | `gemini-3.5-flash-lite` | v1 descriptions are re-answered with the same model, so both versions are compared the same way |
| Critic (grading) | `gemini-3.8-flash` | Unchanged |

### A5. Runs and budget
- **Order:** (1) re-answer v1 with Flash-Lite, (2) pipeline v2 without loop, (3) pipeline v2 with loop.
- **One run each.** Say so; differences inside the 95% ranges are not claimed as improvements.
- **Budget cap:** $8 total (Google price read on the run day, URL and date recorded). If step 3 would exceed it, run the loop on a stratified subset (same share of each type, fixed seed 8117) and say so.

### A6. Metrics (all reported, per type and overall)
- Accuracy with 95% Wilson ranges; per-item table (every item, fixed / broke / unchanged).
- Invented-claim rate (claims the checker marks unsupported).
- Loop as a detector: recall, precision, false-alarm rate.
- Cost and time per item (mean, p95).
- Critic vs human agreement once a team member hand-checks 10 random items (seed 8117): % and Cohen's kappa.

### A7. Pass criteria (set now)
| Measure | Pass |
|---|---|
| Overall accuracy, pipeline v2 without loop | Not lower than v1 (93%) beyond the 95% range |
| Items broken by v2 that v1 got right | ≤ 2, each explained |
| Loop false-alarm rate | Lower than v1 (66%) |
| Loop cost per item | Lower than v1 ($0.108) |
| Planted-error recall (9 errors, 3 slides) | ≥ 8/9 |

A fail is reported as a fail, with the reason. It is not hidden or re-run.

---

## Track B: evidence from a real person

The full session plan is `docs/user-test-plan.md`. These are the rules that make its results count as evidence.

### B1. Before the session
- The person is added by the lead. Record only: role (student / SAS staff / parent), vision (blind / low vision / sighted supporter), screen reader and device. **No name, email or face in the repo.** Code them P1, P2…
- Slides and **answer keys are written and committed before** the session (`results/user-tests/keys.md`), so the keys can't be adjusted afterwards.
- Consent read aloud and "yes" recorded (wording in the user test plan, section 4).

### B2. During
- The facilitator reads tasks and does not help. Any hint given is written down and the task counts as "done with a hint".
- The same tasks in the same order for everyone. The PDF-only baseline is done first by half the participants (alternate P1, P2…).
- Notes are taken live; audio only with separate consent.

### B3. After
- Write-up within 24 hours: `results/user-tests/P<n>.md`, using the measures in the plan (comprehension score vs key, task success, time, wrong information taken from Lectern, narration rating, SUS).
- Quotes only with permission, by participant code.
- Every problem goes into `results/user-tests/issues.md` with severity; fixes follow the Track A rule (root cause, general fix).

### B4. How we report it
- Fewer than 5 participants: report **counts**, not percentages ("2 of 3 answered correctly").
- Report every session, including ones that went badly.
- Say plainly what one or two sessions can and cannot show.

### B5. What counts as "it helps"
Set now, before any session:
| Measure | Counts as evidence it helps |
|---|---|
| Comprehension with Lectern vs the original PDF | More correct answers with Lectern, on the same kind of slide |
| Wrong information taken from Lectern | 0 |
| Screen reader use | All tasks done without sighted help |
| SAS staff | Can release a checked lecture, and say how long it took against their current method |
