# Everyday Life × Business Life, Pair 1 — Alignment Table and Build Record

Closing QA record for the first pair of the Everyday Life × Business
Life series, built on the coursegen2 engine. Two books, ten units each,
delivered as two sub-books per book (units 1–5 and units 6–10), student
and teacher volumes throughout. Global context: no brands, no
currencies, no named countries. The invented city is **Westbridge** and
the invented company is **Northgate Trading**.

| | Everyday Life book | Business Life book |
|---|---|---|
| Package | `evl` (book code A21) | `biz` (book code A22) |
| Title | *English for Everyday Life* — Streets, Shops and Small Talk | *English for Business Life* — The Office, Day by Day |
| CEFR | A2.1 (production band 8.5–12.5 w/sentence, A2 lexis ceiling, 26-word sentence cap, 12-word turn cap) | A2.2 (reception band 12.0–16.5, B1 lexis ceiling, 30-word sentence cap, no turn cap) |
| Seat | production — the learner speaks first and most | reception — the learner reads, checks and writes back |
| Pages | 385 (units 1–5) + 387 (units 6–10) | 388 (units 1–5) + 399 (units 6–10) |
| Figures | 655 in the 6–10 build, 27 in the teacher volume | 655 in the 6–10 build, 27 in the teacher volume |

## Alignment table

| Unit | evl A2.1 — title | evl grammar | biz A2.2 — title | biz grammar |
|---|---|---|---|---|
| 1 | Hello. I Am New Here. | the verb be: I am, this is, we are | The Office, Part by Part | there is / there are + prepositions of place |
| 2 | In the Shop | polite requests: can I have …?, could you …?, please | Jobs, Teams and What We Call Them | naming: is a …, is called, and the plurals |
| 3 | The Street and the Flat | there is, there are, there is no | The Email, Line by Line | each and every, with has: each line has a job |
| 4 | Small Talk: The Questions People Ask | questions with do, does and have you | The Calendar and the Deadline | time: at, on, from … until, by |
| 5 | Directions, and Getting Around | imperatives + once, twice, every day | The Tools on the Desk | is for + -ing, and is used to + verb |
| 6 | When They Do Not Have It | we do not have, and offers with can | The Instruction in One Sentence | the imperative + what, how much, when |
| 7 | On the Phone, and in Messages | I am calling about … / to ask … | Office Rules That Are Always True | the always-true rule: if + present, present |
| 8 | Eating Out, and Meeting at Seven | prepositions of time: at, on, in, before, after | The Order and the Invoice | the passive of process: it is checked, it is signed |
| 9 | Family, Friends and Whose It Is | possessive 's, my/mine, for + person | Finding It in the System | defining relatives with where, which, that, who |
| 10 | Saying No Kindly, and Making a Plan | the two-part answer: I cannot … but I can … | The Whole Task, from Inbox to Done | time clauses with before, after, once and until |

Thread check: the `recycles`/`prepares` chain was read for all twenty
units and is coherent end to end, including across the sub-book
boundary (evl u05 directions → u06 the shop that has not got it; biz
u05 the desk tools → u06 the one-sentence instruction). The two books
are paired but not parallel: each unit of `biz` is one notch above its
`evl` partner in band and in seat, so a learner can take either alone
or both together. Deliberate cross-register echoes are built in and
flagged in the teacher notes — *at / on / in* (evl u08) against *at,
on, from … until, by* (biz u04); *whose it is* (evl u09) against *where
it lives* (biz u09); the kind refusal (evl u10) against the reported
block (biz u10). Both books end by handing forward to Pair 2 (home,
money and plans; orders, deadlines and reports).

## Content conventions held throughout

- No brand names, no product names, no currencies, no named countries
  or cities other than the invented **Westbridge**; one invented
  employer, **Northgate Trading**, with a fixed recurring cast (Priya
  Nair, Omar Haddad, Ingrid Olsen, Carlos Rivera, Ms Tanaka, Velda as a
  supplier).
- Teacher books are English-only. The Syrian-Arabic teacher apparatus
  used in the professional series is deliberately absent, at the user's
  instruction: these two books are for a global market.
- `evl` keeps the learner in the speaking seat — counter exchanges,
  directions, telephone calls, invitations, refusals. `biz` keeps the
  learner in the reading-and-writing seat — emails, calendars,
  instructions, invoices, searches, hand-overs.
- Error and conflict content framed safety-consciously throughout: no
  live confrontation scenes; anger is pre-cooled before the learner
  speaks; nobody in a case is careless; no medical, legal or financial
  advice — such questions are routed to a professional. The recurring
  no-blame lines: *the supplier was slow, the silence was expensive* ·
  *eleven sends is a folder problem, not a person problem* · *nobody
  had ever told them to report a block*.
- Every case is answerable more than one way, and every set of case
  notes names the position that is "correct in spirit and dead on
  arrival", so learners are not taught to propose the unapprovable.

## Quality gates (all at zero)

- Per-unit authoring gates (`gates2`): **0 failures and 0 warnings**
  for u01–u10 in both books, re-run as a full-pair regression after the
  sub-book B build. Covers lexis ceilings (A2 for `evl`, B1 for `biz`),
  reading and listening length bands, sentence and turn caps, mean
  sentence length against the production/reception band for the level,
  definitions, task answerability, Bloom mix, case structure, distinct
  listening and writing genres, recycling and review coverage.
- Teacher audits (`taudit`): every open task modelled, all eight core
  terms glossed, 3/3 case notes with positions, pushes, poles and
  marks, 8/8 pronunciation notes, transcripts and answer key printed —
  t01–t10, both books.
- Icon surveys: no fallback glyphs and no unknown icon names; every set
  term and every grammar mnemonic mapped in `ICON_FOR`. (Note for
  future units: `figs2.pick_icon` lowercases the term, so `ICON_FOR`
  keys must be lowercase, and mapping a term to `'speech'` still counts
  as a fallback failure.)
- Fit builds: **ALL CHECKS PASS** with **105/105 closing figures** on
  every one of the four delivered halves; worst residual white space
  34 pt after the fit passes, on all four.

## Deliverables (8 files)

| File | Size |
|---|---|
| L1UNITS1-5_English_for_Everyday_Life_A2-1_print.docx | 42.6 MB |
| L1UNITS1-5_English_for_Everyday_Life_A2-1_TEACHER_print.docx | 2.2 MB |
| L1UNITS6-10_English_for_Everyday_Life_A2-1_print.docx | 43.3 MB |
| L1UNITS6-10_English_for_Everyday_Life_A2-1_TEACHER_print.docx | 2.2 MB |
| B1UNITS1-5_English_for_Business_Life_A2-2_print.docx | 44.0 MB |
| B1UNITS1-5_English_for_Business_Life_A2-2_TEACHER_print.docx | 2.2 MB |
| B1UNITS6-10_English_for_Business_Life_A2-2_print.docx | 45.6 MB |
| B1UNITS6-10_English_for_Business_Life_A2-2_TEACHER_print.docx | 2.2 MB |

All images slimmed to 300 dpi for print. 24 print volumes are planned
for the whole series; these 8 are Pair 1.

Sizes are as the filesystem reports them (MiB). Earlier revisions of
this record quoted `slim.py`'s own decimal-MB figure, which is the same
file about 5 per cent larger on paper; all three pair records now use
the one measure.


## Build history (this pair)

- Series plan and both grammar ladders: `c24c658`.
- Engineering block — `evl` and `biz` package skeletons, gate bands for
  the `E` and `B` series kinds, glyph families, casts, English-only
  teacher template: committed with the plan.
- Chapters 1–5 authored, gated and committed chapter by chapter in both
  books, ending `44847a6` (chapters 1–3), `e65e287`, `52625a5`,
  `02fae36`.
- Sub-book A verified fit state: `576dbd7`; L1UNITS1-5 and B1UNITS1-5
  (4 files) built, verified and delivered.
- Chapters 6–10: `02c2557`, `9877728` (ch 6), `da98089`, `42326a2`
  (ch 7), `7a89fe2`, `ef16d92` (ch 8), `d9220c6`, `1efc86b` (ch 9),
  `6608ad1` (evl ch 10, book complete), `51858d3` (biz ch 10, book
  complete).
- Sub-book B fit measurement and verified fit state: `a9f8a44`,
  `fbdf0bc`; L1UNITS6-10 and B1UNITS6-10 (4 files) built, verified and
  delivered.

## Evaluation checkback

The materials-evaluation pass that preceded authoring asked seven
questions of the plan. Each is answered here against what was actually
built.

1. **Currency.** No currency symbols or amounts anywhere; prices are
   handled as *the May price*, *the figure*, *the amount* — which is
   also what makes the books usable in any market. Dates are written
   year-first only inside file names (biz u09), with the local order
   explicitly preserved for prose.
2. **Sequencing.** Each `evl` unit sits one band below its `biz`
   partner, and within each book the grammar ladder moves from *be* and
   *there is* through questions, imperatives and the present passive to
   time clauses. No unit needs a structure that a later unit teaches.
   Verified by reading the `recycles`/`prepares` chain across all
   twenty units.
3. **Interest.** Every unit carries at least one told-experience
   listening with a real cost in it — twelve days lost to silence, four
   weeks covered by six lines, eleven sends that should have been one
   explanation. The cases are the quiet failures of careful people, not
   the mistakes of careless ones, which is what makes learners
   recognise themselves.
4. **Variety.** Listening genres are distinct within every unit
   (checked by gate) and across the book: desk-side coaching,
   cautionary account, told experience, counter exchange, register
   shift. Writing genres likewise: numbered steps, email, list, note.
   Task kinds rotate through match, gap, odd-one-out, sort, order,
   choice, true-false and short answer.
5. **Pedagogy.** Every unit holds the full coursegen2 anatomy: preview
   plate before anything else, a receptive plate kept separate from the
   eight productive terms, grammar from the unit's own sentences rather
   than from a rule, pre/while/post on every recording and reading,
   three speaking tasks with models and checklists, three writing tasks
   with scaffolds, a five-skill review that repeats no earlier task, a
   three-times fluency task and three discussion cases. Teacher notes
   carry a nine-stage procedure, a named core route with timings, L1
   traps, marking guidance and sixteen sample answers.
6. **Integration.** The two registers cross-reference deliberately
   rather than accidentally (see the thread check above), and the
   teacher notes name each echo so a teacher running both books can
   point at it.
7. **Caliber against the professional series.** Same engine, same gate
   suite, same anatomy, same figure density (655 figures a half), same
   fit discipline (105/105 closing figures, 34 pt worst white space).
   The one deliberate difference is the English-only teacher book.

## Known build notes

- The fit pipeline leaves large `fit*` directories under `/tmp`; clear
  them between halves or the disk fills and `pdftoppm` fails inside fit
  pass 0. `lbsplit.sh` does this between halves.
- A fit half sitting at 0 % CPU on `soffice` is hung, not slow: kill
  the tree and run `make2.py <pkg> <CODE> --units … --norecap` in the
  open to see the real error.
- `gates2.py` has no command-line entry point; drive it through the
  scratchpad `gate.py <pkg> <CODE> <n,n,…>` from `coursegen2`.
- `wraptool.wrap_sub` raises `SystemExit` on a miss, which kills the
  calling script before it writes the file. Wrap every call in
  try/except and collect the failures, or a whole batch of edits is
  silently lost.
- The gap-answer partial-term check skips answers containing a space,
  so a gap that would cut a two-word term in half is fixed by making
  the answer both words (*am late*, *is called*).

Safety note carried forward from the pharmacy series: the dose
abbreviation-decoding case that was stopped by the content safety
classifier must not be reintroduced in any series, even reworded. Error
content in these two books is framed as reporting, routing and
recovering, never as decoding something unclear or confronting somebody
live.

## QA remediation (applied 2 December 2026, commit `a852532`)

A series-level QA pass across both Life/Business series found defects that
no per-unit gate could see, because `gates2`, `taudit` and the icon survey
each read one unit at a time. The pass added `coursegen2/lbqa.py`, which
reads the whole line at once, and both books of this pair were rebuilt from
corrected source. Every half still verifies ALL CHECKS PASS with 105/105
closing figures and 34 pt worst residual white space.

What changed in this pair:

- **evl A2.1 unit 9** taught "the neighbour" a second time, in the same
  sense as unit 1. Its term slot now teaches **the owner** — "the person a
  thing belongs to" — which serves the unit's own possessive grammar
  better. The word *neighbour* stays throughout the unit's prose and
  cases, where it is correctly known from unit 1.
- **evl A2.1 units 8 and 10** teach genuine second senses of *to meet*,
  *the reason* and *to offer*. Each now says so on the page, in one clause
  of the example naming the earlier unit and the other meaning.
- **biz A2.2 units 9 and 10** repeated "the folder" from unit 5 and "the
  step" from unit 6. They now teach **the location** and **the status**.
- **biz A2.2 unit 5** marks its second sense of *to share*: unit 1 is
  co-using one object, unit 5 is granting access to a place. This one was
  first listed for replacement and then kept, because "save, label, share,
  back up" is that unit's spine and replacing it would have damaged it.
- **evl A2.1's 1–5 half re-measured at 385 pages**, four more than the 381
  recorded for the original build. Nothing in that half changed in this
  remediation, so the difference comes from the fit converging differently;
  it is recorded here as measured rather than explained.

Full findings, including the four classes of false positive the first draft
of the tool produced and the two items judged not worth fixing:
`coursegen2/LIFE_BUSINESS_QA_REPORT.md`.

## Second rebuild (2 December 2026)

Rebuilt again after a series-level pass over the dentist and pharmacy
lines found a defect in this pair: in units 1–4 of Everyday Life A2.1
and units 1–3 of Business Life A2.2, the teacher's procedure skipped the
stage that runs Part 9's three discussion cases and printed "8 ·
Writing" then "10 · Review". Those 7 units now carry a Cases stage built
from their own cases, and the procedure is numbered contiguously.

Those units keep their Writing stage, so they carry 10 procedure stages
where units 5–10 carry 9. That is deliberate: the sibling units made
room for the case stage by dropping Writing, and its body holds in-class
writing guidance worth more than a uniform stage count.

Verified after the rebuild: 385 + 387 pages (Everyday Life) and 388 +
399 (Business Life), 105/105 closing figures a half, 34 pt worst
residual white space, ALL CHECKS PASS, 300 dpi.
