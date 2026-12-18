# Week 6: scope and requirements

## In the lead's words, Dec 18 (verbatim)
> and week 6 we got the requiement san dscope check the checlist too
> And then what is the scope of the things that is needed
> only accessiblity to students of any kind of material youtube video research papers math eheavy lecture pdfs and books too but books will ave to go
> the scope is accuracy we will make of the accuracy most of aanything
> and the ouputput in fomrat diredtly that can be used by a braile printer and monarch and then
> a simple feature that explains visual stuff w a nice voice as a learning tutor would in a human like voice, this was it the scope of the problem and we do nothing else apart from it.
> and we will do ti
> this was all decided and mocked in week 6. and team inovoments all done waht were they predict and decide okay who gets what part in ths. and till that. as well

## Summary
Week 6 fixed the scope and the requirements. David (SAS) was consulted and suggested more; the team kept only what is below.

**In scope:**
- **Material types:** lecture PDFs (including math-heavy ones), research papers, YouTube videos. **Books were dropped.**
- **Main quality: accuracy.** Accuracy comes before anything else.
- **Braille output** that a braille printer (embosser) and the APH Monarch can use directly.
- **An explanation feature:** it explains the visual content in a natural, human-like voice, the way a tutor would.

**Out of scope:** everything else, including books and David's other suggestions [list them].

The requirements were decided and mocked up in week 6 [attach the mockups].

## Requirements (week 6, draft wording for the team to confirm)
| ID | Requirement | How it will be checked |
|---|---|---|
| R1 | Explain the visual content of course material (lecture PDFs, research papers, YouTube videos) accurately | Accuracy against answer keys (later: M1) |
| R2 | Answer follow-up questions about a slide or figure *(confirm: was this decided in week 6?)* | Answer keys |
| R3 | Output braille ready for a braille embosser and the APH Monarch | Back-translation check; opens on the device |
| R4 | Speak the explanation in a natural, tutor-like voice | [criterion to decide] |
| Q | Accuracy first: no wrong values in an explanation | Critical-error rate |

## Roles this week (Claude's proposal, from the later owner split in final-plan-to-defense.md; the team confirms or corrects)
| Member | Proposed week 6 part |
|---|---|
| Abhinav | Scope decisions with David; technical feasibility and mockups; braille output (R3) |
| Aakriti | Requirements list and accuracy criteria (R1, Q) |
| Khemraj | Scope limits and risks: what is out and why; cost of each option |
| Shrijana | User side: the voice tutor feature (R4) and what students and SAS need from it |

## Checklist mapping
| Item | Requirement | Covered? | Status |
|---|---|---|---|
| P2-11 | Define an appropriate software scope | Yes | Done (impact-criteria file); week 6 is where it was set |
| P1-11, P4-04 | Declare scope; problem bounded | Yes | Done |
| P2-22 | Narrow scope, but demonstrate everything you claim | **At risk:** see notes | Partial |
| P2-21, P4-08 | Working release runs under real conditions | **At risk:** see notes | Partial |
| P4-06 | Scope follows from system analysis, not a fixed idea | Yes: from SAS and the research | Partial: link David's input |
| P2-15, P3-16 | Success defined before claiming it | Accuracy chosen; thresholds came later | Partial |
| P3-24, D.1 | Specifications turned into requirements | Yes | Partial: needs the requirements file with sources |
| P3-05 | Roles this week | Proposed above | Partial: team confirms |

## Claude's notes (critic)
1. **The scope claims more than the product does.**
   - Lectern today handles **lecture PDFs**.
   - **YouTube videos are not supported** and **research papers are untested**.
   - The guide says to reduce scope rather than promise, and to demonstrate everything you claim.

   Before the defense, either build and test these, or say that week 6 planned them and that a later week narrowed the scope to lecture PDFs. The second needs a dated decision in the decisions log.
2. **The voice feature (R4) isn't built.** Lectern relies on the student's own screen reader for speech. Either add a voice (browser text-to-speech or a TTS service) or record the decision to use the screen reader instead.
3. **Follow-up questions (Ask) aren't in your week 6 list,** but they're in the product. Confirm when Ask was added to the scope.
4. **Who the product is for.** Week 5 said "support groups first"; week 6 says "accessibility to students". Agree one sentence for both.
5. **Mockups.** If week 6 mockups exist (sketches, Figma, the Oct 25 HTML prototype), attach them. They prove this week.

## Gaps
| Gap | Smallest action now | Owner |
|---|---|---|
| David's other suggestions not listed | List them, with why each was left out | Abhinav |
| Week 6 mockups not attached | Add the files or screenshots | Abhinav |
| Scope vs product (YouTube, papers, voice) | Decide: build, or log the narrowing with its date | Team |
| Roles proposal unconfirmed | Each member confirms their row | Each member |
