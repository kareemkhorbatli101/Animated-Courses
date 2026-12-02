# Everyday Life × Business Life — Final QA Report

A QA pass across both series: two packages, six books, sixty units, sixty
sets of teacher notes, twenty-four print volumes and three package zips.

The per-unit suite (`gates2`, `taudit`, the icon survey) had been run after
every chapter and was clean. It checks one unit at a time and cannot see
across a book or across the three books of a package, so this pass added a
series-level tool, `lbqa.py`, for the defects that only appear when the
whole line is read at once. **That tool found one serious defect and two
real ones, all now fixed, plus two classes of issue that need a decision
rather than a fix.**

## 1. Per-unit suite, re-run across all sixty units

| Book | Gates | Icons | Teacher audit |
|---|---|---|---|
| evl A2.1 *Streets, Shops and Small Talk* | 0 fail / 0 warn | 10/10 clean | 0 problems |
| evl A2.2 *Home, Money and Plans* | 0 fail / 0 warn | 10/10 clean | 0 problems |
| evl B1.1 *People, Problems and Stories* | 0 fail / 0 warn | 10/10 clean | 0 problems |
| biz A2.2 *The Office, Day by Day* | 0 fail / 0 warn | 10/10 clean | 0 problems |
| biz B1.1 *Orders, Deadlines and Reports* | 0 fail / 0 warn | 10/10 clean | 0 problems |
| biz B1.2 *Clients, Projects and Decisions* | 0 fail / 0 warn | 10/10 clean | 0 problems |

Covers lexis ceilings, reading and listening length bands, sentence and
turn caps, mean sentence length against the production/reception band,
definitions, task answerability, Bloom mix, case structure, distinct
listening and writing genres, review coverage, own-practice tasks, every
open task modelled, eight core terms glossed, three sets of case notes,
eight pronunciation notes, and all twenty-one keys the builder indexes.

## 2. Deliverables

Twenty-four print volumes present, all images at 300 dpi.

| Pair | Everyday Life | Business Life |
|---|---|---|
| 1 | A2.1, 4 volumes | A2.2, 4 volumes |
| 2 | A2.2, 4 volumes | B1.1, 4 volumes |
| 3 | B1.1, 4 volumes | B1.2, 4 volumes |

Every delivered half: ALL CHECKS PASS, 105/105 closing figures, 34 pt worst
residual white space, 655 figures per student volume, 27 per teacher
volume. Zip-internal naming is consistent across all three pairs
(`{L,B}{1,2,3}UNITS{range}_English_for_{…}_Life_{level}[_TEACHER]_print.docx`),
eight volumes per zip.

## 3. Defects found and fixed in this pass

### 3.1 Serious — the Business Life B1.2 book was peopled by the Everyday Life cast

Six of the ten units of *Clients, Projects and Decisions* (u02–u07) used
**Amal Haddad, Mei Chen and Jonas Weber** — the Everyday Life cast — while
units 1 and 8–10 correctly used the Business Life cast, and the book's cast
page and cover listed people who never appeared in six of its units. Both
delivered halves were affected.

No per-unit gate could see this: each unit is internally consistent, and
the cast page is assembled by the builder from `series.py` rather than from
the units.

Checked before fixing, so that the fix would be a rename and not a rewrite:

- the units are genuinely **business** content — suppliers, clients,
  meetings, contracts, deadlines. The apparent everyday-life vocabulary was
  a false alarm: 106 hits for "rent" were substrings of *different* and
  *current*, and the one "the flat" was "flat word order".
- no appositive role description was attached to any of the three names, so
  nothing had to be rewritten around them.
- the three characters were used symmetrically across u02–u07, with no role
  hierarchy to preserve.

Fixed by a gender-preserving remap onto the three voices the book already
used in units 1 and 8–10, so every pronoun stays correct:

| was | is now |
|---|---|
| Amal Haddad (she) | Priya Nair (she) |
| Mei Chen (she) | Lucia Moretti (she) |
| Jonas Weber (he) | Tomas Novak (he) |

Both halves re-gated (0/0, icons clean, taudit clean), `make2` verified in
the open for each, and the whole book rebuilt and redelivered.

### 3.2 A real city name in a line that forbids them

`biz` B1.2 u04 referred to "the London office" in seven places. The line's
standing convention is no named countries or cities other than the invented
**Westbridge**. Changed to "the Westbridge office".

### 3.3 A speaker missing from a cast page

Carlos Rivera speaks in `biz` B1.2 u01, but the per-book cast list added
earlier in the session omitted him. Added.

## 4. Open items — these need a decision, not a fix

### 4.1 Fourteen core terms taught twice as new inside one book

Each book has eighty core-term slots (eight a unit). In fourteen places a
term fills two of them. Reading both definitions separates two kinds:

**Six are the same sense restated. These are duplicates to replace.**

| Book | Term | | |
|---|---|---|---|
| evl A2.1 | the neighbour | u01 *a person who lives next to you or near you* | u09 *the person who lives next to you* |
| evl B1.1 | to sort out | u04 *deal with something until it is finished* | u10 *put something into the state it should be in* |
| biz A2.2 | to share | u01 *use one thing together with other people* | u05 *let other people use or see a thing* |
| biz A2.2 | the folder | u05 *the box that keeps files of one job together* | u09 *the box that holds one project's files* |
| biz A2.2 | the step | u06 *one numbered part of a longer job* | u10 *one numbered part of the task* |
| biz B1.1 | the quotation | u04 *a price given in writing for a piece of work* | u06 *a supplier's written offer at a stated price* |

**Eight teach a genuine second sense or a narrower application.** These are
defensible — a learner meeting a known word in a new sense is good practice
— but nothing on the page marks them as second meetings, so each produces
two glossary entries.

| Book | Term | first sense | second sense |
|---|---|---|---|
| evl A2.1 | to meet | see and speak with somebody for the first time | come to the same place at the same time |
| evl A2.1 | the reason | why you are calling | why you cannot |
| evl A2.1 | to offer | would you like this one? | what you can do instead |
| biz B1.1 | the delay | time a thing spends not being worked on | time lost against the plan |
| biz B1.1 | the consequence | what follows from a decision | what a delay did to something else |
| biz B1.1 | the exception | the case a clause does not cover | the thing that broke the pattern |
| biz B1.1 | the stage | one named part of a process | a group of steps with one owner |
| biz B1.2 | the brief | what the client wants | what is to be achieved, and inside what limits |

Cost of remediation: replacing the six duplicates means authoring six new
terms with definitions, examples, collocations, icon mappings, glossary
lines and any task that uses them, across four books — then rebuilding
eight halves, roughly five hours of build time. Marking the eight second
senses is cheaper but still needs a rebuild to reach the page. **Neither is
a blocker and I have not done either.**

### 4.2 Cast-page members who never speak

Same class as the defect fixed at 3.1, found by the same check, and much
milder — a learner meets somebody on the cast page who never appears.

| Book | Listed but silent |
|---|---|
| evl A2.2 | Tunde Okafor |
| evl B1.1 | Tunde Okafor, Mrs Devi |
| biz B1.1 | Mr Mensah |

The engine now supports per-book cast lists (`series.CAST_BY_CODE`,
`series.COVER_BY_CODE`), so the fix is three short entries in `series.py`
plus a rebuild of those three books — six halves. Not done.

### 4.3 Twenty-four across-book re-teaches with an empty `recycle` field

A term met again in a later book of the same package is the intended
design, and 165 of the 480 term entries use the `recycle` field to record
it. Twenty-four do not. `recycle` is metadata only — the builder does not
print it and no gate reads it — so this affects documentation rather than
the books. Worth populating next time a book is touched for another reason.

## 5. False positives the first draft of the tool produced, and what they taught

Worth recording, because each would have become a wasted fix:

- **Brand names.** A brand list containing *Word*, *Teams*, *Slack*,
  *Windows*, *Apple*, *Amazon* and *Zoom* flagged six ordinary uses: a
  table header `['Word', 'What it does']`, "Teams keep misusing tools",
  "slack in a schedule". Two of those passages already said "not the
  software" in so many words. The list now holds only names that cannot be
  ordinary English.
- **Currency.** "a few per cent of lead time" matched a `cents?` pattern.
  Now excluded after *per*.
- **Cast names.** Scripts address people by first name (`('Amal', '…')`)
  and titled people by surname (`('Tanaka', '…')` for Ms Tanaka). Both are
  correct; the first draft reported 30 of them as unknown cast members.
- **The forward chain.** Pairs 1 and 2 point `prepares` at whichever later
  units pick the thread up — "Unit 6 … and Unit 8", "Book 2" — not strictly
  at unit n+1, which is what Pair 3 happens to do. The check now accepts
  any later unit or a hand-forward.

The lesson is the one the line keeps teaching: a gate that fires on
ordinary content is worse than no gate, because its output has to be
re-checked by hand every time.

## 6. What `lbqa.py` checks

Added to the repository as a reusable tool. `python3 lbqa.py` for both
packages, `python3 lbqa.py evl` for one.

1. No currency symbol or currency word, no brand name, no real country or
   city, in any string of any unit.
2. Full unit anatomy — eight core terms, ten receptive, three listenings,
   three readings, three speaking, three writing, three cases, five review
   activities with a figure and caption each, four phrase groups, five
   can-dos, three warm-up questions, a fluency task, a closing figure, a
   grammar mnemonic and a preview task.
3. Full teacher apparatus — sixteen sample answers, eight pronunciation
   notes, three sets of case notes, a nine-stage procedure.
4. Everybody who speaks is on that book's cast page, and everybody on the
   cast page speaks.
5. No duplicate unit title anywhere in the line.
6. No core term taught twice in one book; across books, a re-teach must
   mark itself with `recycle`.
7. No grammar point repeated as if new.
8. `recycles`/`prepares` joins each unit to a later one and hands forward
   out of unit 10.
9. Each unit's declared CEFR level matches the book it is in, and the seat
   and band are reported per book.

## Later addendum — a defect this pass missed (2 December 2026)

Running `lbqa.py` over the dentist and pharmacy lines turned up a defect
that reaches back into this one, and that this pass did not catch.

In **7 units of this line** — Everyday Life A2.1 units 1–4 and Business
Life A2.2 units 1–3 — the teacher's lesson plan printed "8 · Writing"
then "10 · Review", with no stage for Part 9's three discussion cases
and a visible gap in the numbering. The cases and their teacher notes
were present throughout, so nothing else flagged it.

The reason this pass missed it is worth recording: the anatomy gate
checked `len(T['procedure']) == 9`, and **9 is exactly the count a
broken file has**. The correct units in this line also have 9 stages —
they drop the Writing stage to make room for the case stage. Counting
could not distinguish them; only reading the stage titles in sequence
could. The gate now reads the titles, and fails on a missing case stage
or non-contiguous numbering.

All 7 units were fixed and Pair 1's eight volumes rebuilt and verified
(385 + 387 and 388 + 399 pages, 105/105 closing figures, 34 pt worst
white space). Pairs 2 and 3 were unaffected and were not rebuilt.

Full detail: `DENTIST_PHARMACY_QA_REPORT.md`.
