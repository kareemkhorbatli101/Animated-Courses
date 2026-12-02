# Pharmacy Book 1 Pair — Alignment Table and Build Record

Closing QA record for the first pharmacy pair, built on the coursegen2
engine. Two books, ten units each, delivered as two sub-books per book
(units 1–5 and units 6–10), student and teacher volumes throughout.

| | Practitioner book | Student book |
|---|---|---|
| Package | `phar2` (book code A21) | `phars` (book code A22) |
| Title | *English for Pharmacists 2e* — At the Counter | *English for Pharmacy Students* — The Medicine and the Dispensary |
| CEFR | A2.1 (production band 8.5–12.5 w/sentence, A2 lexis ceiling, 12-word turn cap) | A2.2 (band 12.0–16.5, B1 lexis ceiling, 30-word sentence cap) |
| Pages | 386 (units 1–5 build) + 389 (units 6–10 build) | 396 (units 1–5 build) + 405 (units 6–10 build) |

## Alignment table

| Unit | phar2 A2.1 — title | phar2 grammar | phars A2.2 — title | phars grammar |
|---|---|---|---|---|
| 1 | Good Morning. This Is the Pharmacy. | the verb be: I am, this is, we are open from nine to six | The Pharmacy, Part by Part | there is / there are, with prepositions of place |
| 2 | Taking In a Prescription | polite requests: can I have …?, could you …?, please | The Dose Forms, and How We Name Them | naming a class: is a …, is called, and the plurals |
| 3 | What Is Written, and What Is Missing | there is, there are, and there is no | The Prescription, Line by Line | each and every, with has: each line has a job |
| 4 | The Three Questions at the Counter | questions with do, does and have | The Label, and What Each Line Does | the label verbs: tells you, says, shows + question words |
| 5 | Handing It Over, and Hearing It Back | imperatives with once, twice and three times a day | The Equipment on the Bench | is for + -ing, and is used to + verb |
| 6 | We Do Not Have It Today | we do not have, and offers with can | The Instruction in One Sentence | the imperative, and what, how much, how often, when |
| 7 | Telephoning the Surgery | I am calling about … / to ask …: saying why, first | Storage: Where the Medicine Waits | the zero conditional: rules that are always true |
| 8 | The Label and the Second Check | has it been checked yet?: the state of a bag | Counting, Measuring and Checking | the passive of process: it is counted, checked, signed |
| 9 | A Child’s Medicine, and the Parent at the Counter | the two-part question: who is it for, and how old? | The Reference Shelf: Looking Something Up | defining relative clauses with where, which and that |
| 10 | When You Cannot Supply Today | the two-part answer: I cannot … but I can … | The Whole Dispensing, from Basket to Bag | time clauses with before, after, once and until |

Thread check: the `recycles`/`prepares` chain was read for all twenty
units and is coherent end to end, including across the sub-book boundary
(phar2 u05 teachback → u06 kind no; phars u05 bench → u06 instruction).
Units 7–10 of both books, written in an earlier pass, were harmonised
against the final units 1–6: stale concept names were renewed (the
query road → the find-and-pass of Unit 3; the tell-back → the teachback
of Unit 5) and every cross-unit reference re-verified. Where a later
unit re-uses an earlier word (e.g. *the note* at the counter in u04 and
the written take-home note in u10), it is a deliberate new-sense
recycle, not an accidental duplicate; both books end by handing forward
to Book 2 (the week and the stock; how a medicine works).

## Content conventions held throughout

- No brand, maker or product names; medicines named by job or class.
- Assistants and students explain and route; pharmacists and prescribers
  decide. The recurring boundary lines: *the counter finds; the
  pharmacist decides* · *the counter carries; the pharmacist weighs* ·
  *my choices are vans and phone calls — hers are medicines*.
- Error content framed safety-consciously: the teachback as a warm,
  no-blame catch (“nearly”, never “no”); the kind no built around real
  choices and promises the van can keep; queries routed to the
  pharmacist rather than decoded at the counter; no live
  dose-manipulation or confrontation scenes.

## Quality gates (all at zero)

- Per-unit authoring gates (`gates2`): **0 failures** for u01–u10 in
  both books, re-run as a full-pair regression after the harmonisation
  pass (phars 0 warnings; phar2 carries 3 cosmetic reading-length
  warnings of ≤ 3 words over band, accepted). Covers lexis ceilings,
  reading/listening length bands, sentence and turn caps, mean sentence
  length, definitions, task answerability, Bloom mix, case structure,
  recycling and review coverage.
- Teacher audits (`taudit`): every open task modelled, all eight core
  terms glossed (Syrian Arabic), 3/3 case notes with positions, pushes
  and marks, 8/8 pronunciation notes — t01–t10, both books.
- Icon surveys: no fallback glyphs and no unknown icon names; every set
  term and grammar mnemonic mapped in `ICON_FOR`.
- Every listening — lectures included — carries two speakers (the
  build’s conversation figure requires a pair; single-speaker lectures
  hang the fit pipeline and were fixed in `64b9aed`).
- Fit builds: **ALL CHECKS PASS** with **105/105 closing figures** on
  every delivered half (worst residual white ≤ 34 pt after fit passes).

## Deliverables (8 files)

| File | Size |
|---|---|
| P1UNITS1-5_English_for_Pharmacists_A2-1_print.docx | 46.9 MB |
| P1UNITS1-5_English_for_Pharmacists_A2-1_TEACHER_print.docx | 2.3 MB |
| P1UNITS6-10_English_for_Pharmacists_A2-1_print.docx | 48.1 MB |
| P1UNITS6-10_English_for_Pharmacists_A2-1_TEACHER_print.docx | 2.7 MB |
| P1UNITS1-5_English_for_Pharmacy_Students_A2-2_print.docx | 48.0 MB |
| P1UNITS1-5_English_for_Pharmacy_Students_A2-2_TEACHER_print.docx | 2.2 MB |
| P1UNITS6-10_English_for_Pharmacy_Students_A2-2_print.docx | 50.2 MB |
| P1UNITS6-10_English_for_Pharmacy_Students_A2-2_TEACHER_print.docx | 2.8 MB |

All images slimmed to 300 dpi for print.

## Build history (this pair)

- Series plan and grammar ladder: `1edabdc`.
- Chapters 1–5 authored, gated and committed unit by unit: `5a140e2`,
  `721dcc3`, `e370457`, `eeeb871`, `f3be62c`.
- phars lecture speaker fix (single-speaker hang): `64b9aed`.
- Sub-book A verified fit states: `206921a` (phar2), `604dbd9` (phars);
  P1UNITS1-5 (4 files) built, verified and delivered.
- Chapter 6 authored new and units 7–10 (both books, from an earlier
  pass) harmonised, icon-fixed and re-gated: `990fccd`.
- Sub-book B verified fit states: `39a3fa6` (phar2), `1ede553` (phars);
  P1UNITS6-10 (4 files) built, verified and delivered.

Safety note: one authoring pass (phars u03 cases) was stopped by the
content safety classifier over a case that walked students through
decoding an unclear dose abbreviation; the unit was rebuilt with
different, safety-conscious case framings (the query with no
destination; the spare form used as scrap) and passed. That content
must not be reintroduced, even reworded.

Known build note: the fit pipeline leaves large `fit*` directories under
`/tmp`; clear them between big builds or the disk fills and `pdftoppm`
fails inside fit pass 0. A fit half that sits at 0 % CPU on `soffice`
is hung, not slow: kill the tree and run `make2.py <pkg> <CODE> --units
… --norecap` in the open to see the real error.

## Series-level QA remediation (2 December 2026)

Both books were rebuilt after `lbqa.py`, a series-level gate that reads
all ten units of a book at once, found three things no per-unit check
could see:

- The teacher's procedure in **all ten units of each book** skipped the
  stage that runs Part 9's three discussion cases, printing "8 ·
  Writing" then "10 · Review". The cases and their notes were present;
  the stage scheduling them was not. Each unit now has one, built from
  its own three cases.
- **Tomas Vidal** had no line anywhere in either pharmacist book and was
  removed from the cast; **Tarek Aziz** — Lina's cousin, the new
  dispensing assistant from A2.2 unit 7 — took the roster slot and
  gained a look, as did Mr Price and the characters who cross between
  the two books of the pair.
- Core terms taught twice in one book are now marked as second senses,
  naming what differs the second time.

Re-verified: 105/105 closing figures a half, 34 pt worst residual white
space, ALL CHECKS PASS, 300 dpi. Full detail in
`DENTIST_PHARMACY_QA_REPORT.md`.
