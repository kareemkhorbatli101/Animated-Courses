# Pharmacy Book 2 Pair — Alignment Table and Build Record

Closing QA record for the second pharmacy pair, built on the coursegen2
engine. Two books, ten units each, delivered as two sub-books per book
(units 1–5 and units 6–10), student and teacher volumes throughout.

| | Practitioner book | Student book |
|---|---|---|
| Package | `phar2` | `phars` |
| Title | *English for Pharmacists* — The Week, the Stock and the Record | *English for Pharmacy Students* — How a Medicine Works, in Words |
| CEFR | A2.2 (production band 8.5–12.5 w/sentence, A2 lexis ceiling) | B1.1 (reception band, B2 lexis ceiling) |
| Pages | 389 (full 1–10 build) | 408 (full 1–10 build) |

## Alignment table

| Unit | phar2 A2.2 — title | phar2 grammar | phars B1.1 — title | phars grammar |
|---|---|---|---|---|
| 1 | The Rota and the Second Pharmacist | time: at, on, from … until, by | What a Tablet Is Made Of | is made of / is coated with / is added so that |
| 2 | A Repeat That Is Not Due | must, must not, never, not until | How a Medicine Moves Through the Body | time clauses: once, as, until, by the time |
| 3 | Ordering, and What Arrives Instead | past simple vs present perfect | Why Two Medicines Meet | conditionals: if + present / will; unless |
| 4 | A Stock Count That Does Not Add Up | some, any, much, many, enough, too few | The Dose, and Why It Is Not a Guess | as … as, twice as, the more … the more |
| 5 | A Fridge That Went Off in the Night | past simple: was/were, went, did not | Reading a Reference Entry | relative clauses: that, which, who, where |
| 6 | The Register That Must Balance | have to, need to, be allowed to | Comparing Two Forms | whereas/while; both … and, neither … nor |
| 7 | Somebody’s First Day | adverbs of frequency, and their position | Why a Form Fails | because of, due to, as a result, so … that |
| 8 | A Patient Who Comes Back Angry | I will, I can, let me — offers and promises | The Laboratory Report | the passive: was measured, is tested |
| 9 | A Near Miss, Written Down | past continuous + past simple, joined by when | A Process, Described | sequence linkers + time clauses, in the passive |
| 10 | The Week in One Page | summarising: first, then, finally; the total in one line | Answering a Short Examination Question | state the point, support, explain, conclude |

Thread check: the `recycles`/`prepares` chain was read for all twenty
units and is coherent end to end, including across the sub-book boundary
(phar2 u05 → u06 register; phars u05 → u06 forms). Both books end by
handing forward to Book 3 (the ward handover; the referral note).

## Content conventions held throughout

- No brand, maker or product names; medicines named by job or class.
- Assistants and students explain and route; prescribers and clinicians
  decide. The recurring boundary lines: *the row is public, the dose is
  the prescriber’s* · *the sign is yours, the cause is the test’s* ·
  *the number is the lab’s, the meaning is the clinician’s*.
- Error content framed safety-consciously: the near miss as a no-blame,
  write-the-trap lesson; the second check as the gate that holds hardest
  on the busy day; no live dose-manipulation or confrontation scenes.

## Quality gates (all at zero)

- Per-unit authoring gates (`gates2`): **0 failures / 0 warnings** for
  u01–u10 in both books, re-run as a full-pair regression after unit 10.
  Covers lexis ceilings, reading/listening length bands, sentence and
  turn caps, mean sentence length, definitions, task answerability,
  case structure, recycling and review coverage.
- Teacher audits (`taudit`): every open task modelled, all eight core
  terms glossed (Syrian Arabic), 3/3 case notes with positions, pushes
  and marks, 8/8 pronunciation notes — t01–t10, both books.
- Icon surveys: no fallback glyphs; every set term and grammar mnemonic
  mapped in `ICON_FOR`.
- Fit builds: **ALL CHECKS PASS** with **105/105 closing figures** on
  every delivered half (worst residual white ≤ 34 pt after fit passes).

## Deliverables (8 files)

| File | Size |
|---|---|
| PUNITS1-5_English_for_Pharmacists_A2-2_print.docx | 45.6 MB |
| PUNITS1-5_English_for_Pharmacists_A2-2_TEACHER_print.docx | 2.6 MB |
| PUNITS6-10_English_for_Pharmacists_A2-2_print.docx | 44.8 MB |
| PUNITS6-10_English_for_Pharmacists_A2-2_TEACHER_print.docx | 2.4 MB |
| PUNITS1-5_English_for_Pharmacy_Students_B1-1_print.docx | 48.5 MB |
| PUNITS1-5_English_for_Pharmacy_Students_B1-1_TEACHER_print.docx | 2.7 MB |
| PUNITS6-10_English_for_Pharmacy_Students_B1-1_print.docx | 46.8 MB |
| PUNITS6-10_English_for_Pharmacy_Students_B1-1_TEACHER_print.docx | 2.4 MB |

All images slimmed to 300 dpi for print.

## Build history (this pair)

- Chapters 1–5 authored, gated and committed unit by unit; sub-book A
  (PUNITS1-5, 4 files) built, verified and delivered.
- Chapters 6–8: `ce17925`, `a584518`/`1ab84eb`, `3c93b98`/`dc90e26`
  (with phars lecture speaker fix `601bbe5`).
- Chapter 9: `dbac708`. Chapter 10: `d59f7fd`.
- Teacher-template keys (`cases_intro`, `marking`) completed for phar2
  t09/t10: `d4d7a30`.
- Sub-book B verified fit state: `7277afd`.

Known build note: the fit pipeline leaves large `fit*` directories under
`/tmp`; clear them between big builds or the disk fills and `pdftoppm`
fails inside fit pass 0 (this bit once during the sub-book B build).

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
