# Compliance notes (privacy and accessibility law)

Status: notes for the defense Q&A, Dec 19, 2026. Not legal advice; nothing here has been reviewed by the university.

## 1. Lecture files sent to Google (Gemini)

Lectern sends slide images and text to Google's Gemini API. Google's terms (effective March 23, 2026, [aistudio.google.com/docs/terms](https://aistudio.google.com/docs/terms), read Dec 19):

| Tier | What Google does with what we send |
|---|---|
| Free (unpaid) | Uses prompts, files and responses to improve Google products and machine learning |
| Paid | Does not use them to improve products; logs them for a limited time only to detect abuse |

**What this means for us:** a real deployment must use a **paid** API key. [To confirm: which tier our current key is on.] Lecture slides are the instructor's material; a university would also want an agreement covering this.

## 2. Ontario privacy law (FIPPA)

Ontario's Freedom of Information and Protection of Privacy Act covers Ontario universities, including UWindsor. [Not yet checked against the official text: the ontario.ca page refused automated access. A team member should open it and confirm.]

**What this means for us:** if Lectern ever stores anything about a student (that they are blind, their questions), that is personal and health-related information. Today Lectern stores no student identity; the review screen stores slide edits only. Keep it that way, or get a privacy review first.

## 3. Ontario accessibility law (AODA)

The AODA Information and Communications Standard (O. Reg. 191/11) has a section for educational institutions about providing course materials in accessible or conversion-ready formats on request. [Exact wording not yet checked: the ontario.ca page refused automated access. Confirm section 15 before quoting it.]

**What this means for us:** this is the legal reason SAS does the work Lectern speeds up. It supports "who pays": the university already has this duty.

## Open items
- [ ] Confirm our Gemini key's tier (paid or free)
- [ ] Read FIPPA and AODA s.15 on ontario.ca and quote them accurately
- [ ] Decide what the deck says: one line on the compliance slide, details in Q&A
