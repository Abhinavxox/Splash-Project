# User test session P1

- **Participant:** P1. Blind university student. VoiceOver on a Mac with AirPods; NVDA on a laptop sometimes; uses a braille display sometimes. No name, contact or other identifying detail is recorded, as agreed with the participant.
- **Consent:** P1 agreed to be quoted by code only ("yes, p1 is fine").
- **Run by:** the team lead, in person, Dec 2026, on the live site (example lecture, slide 23).
- **Answers:** written down by the session runner; quoted below as recorded.

## Deviation from our protocol (stated openly)

`docs/test-protocol.md` says the answer keys go into `results/user-tests/keys.md` **before** a session. That file was not written first. The keys below come from Lectern's checked description of slide 23 (`prototype/out/lecture2/descriptions/page-023.json`), which existed before the session and was not changed after it.

| Question | Key |
|---|---|
| What two images are being compared? | A test image and a training image |
| What number does the slide end with? | 456 (the final L1 distance) |

## About P1

| Question | Answer |
|---|---|
| Role | student |
| Vision | blind |
| Screen reader | "voiceover on my mac, usually with airpods. nvda on laptop sometimes" |
| Braille | "i used skydive too, plus a braille display sometimes" |
| How they get a chart's meaning today | "i get pictures through the pdf and ask someone, or use the alt text if it exists, which it usually doesnt. the mac accessibility tool helps with the rest" |

## Tasks

| # | Task | Result |
|---|---|---|
| 1 | Open the example lecture, go to slide 23 | Done, about 40 seconds |
| 2a | "What two images are being compared?" | "two pictures, i think one is a test image and one is from the training set": **correct** |
| 2b | "What number does the slide end with?" | "it ends with 23": **does not match the key (456)**. 23 is the slide number. Our question was ambiguous; see findings. |
| 3 | Own question in Ask | "what does l1 distance mean": answer explained absolute differences per pixel; **correct** |
| 4 | Listen, 30 s, change speed | Done |
| 5 | Braille file | Downloaded and opened on the Mac with AirPods (screen reader reading the file, not a braille display); "numbers and labels read ok" |
| 6 | Check badge: what does it mean? | "it checked itself. i think it means its right but im not sure" |
| 7 | SAS upload/review | Not applicable |
| 8 | Baseline: second slide, original PDF only | "couldnt get the pictures. answered 'add' and guessed": **failed** |

## After the tasks

| Question | Answer |
|---|---|
| Understanding, 1–5 | Lectern 4 · original PDF 1 |
| Anything wrong or confusing | "the explanation didnt say which pixels, a bit confusing" |
| Trust | "mostly yes but i'd check it with someone" |
| Narration | helpful 4, calm 4, speed 3; "use it when im reviewing at home" |
| Missing | "a sentence on what the formula gives as output" |
| Would use it? | "yes for reading. the badge needs explaining" |
| SAS-checked or right away? | "get it from sas after they check it" |
| Other | nothing |

**SUS:** 4, 2, 4, 2, 4, 2, 4, 2, 4, 2 → **75** (above the usual 68 average).

## Findings

1. With Lectern, P1 answered the image question correctly and asked a follow-up that was answered correctly. With the original PDF alone, P1 could not get the pictures and guessed. Self-rated understanding: 4 with Lectern, 1 with the PDF.
2. No wrong information from Lectern was taken by P1.
3. **Our task wording was ambiguous.** "What number does the slide end with?" was read as the slide number. Next session: "What is the final distance shown on the slide?"
4. **The check badge is not understood.** It needs one sentence saying what was checked and whether a person reviewed it.
5. **Content gap:** add a sentence on what the formula outputs; say which pixels are compared.
6. **Supports SAS-first:** P1 would rather receive descriptions after SAS checks them.
7. Narration speed rated 3 of 5; default may be slow for an experienced screen reader user.

## Limits

One participant, one slide, one session. Counts, not percentages. Keys were not committed before the session. Not tested on a braille display.
