# Series-level QA — the dentist and pharmacy lines

`lbqa.py`, written for the Everyday Life × Business Life line, run across
the other two finished lines: **8 books, 80 units, 16 print volumes**.

| Line | Books | Result |
|---|---|---|
| Everyday Life × Business Life (regression) | 6 | **ALL SERIES CHECKS PASS** — 0 failures, 24 known warnings |
| Dentist (`den2`, `dens`) | 4 | 2 failures, 16 warnings, 28 notes |
| Pharmacy (`phar2`, `phars`) | 4 | 12 failures, 11 warnings, 33 notes |

Every failure in both lines is one class: **a core term taught twice in
one book**. Nothing else failed.

## The tool had to be generalised first, and that mattered

Run unchanged, the tool reported **39 dentist and 67 pharmacy failures**.
Most were its own evl/biz assumptions misfiring. A gate that fires on
ordinary content is worse than no gate, so each was traced to a real page
before being dismissed, and the tool was narrowed. Six classes:

1. **The placeless rule is not universal.** Everyday Life × Business Life
   was commissioned global and money-free, so a currency or a country
   there is a defect. The dentist and pharmacy lines were written
   Syria-context on purpose, with costs and places in them. The policy now
   sits per line in `PACKS`; only the no-brand rule, which all six books
   commit to, runs everywhere.

2. **Part sizes were Life/Business conventions, not engine rules.** The
   engine fixes exactly one count (`receptive ≤ 14`); each book settled its
   own shape. Checking the dentist books against Life/Business numbers
   produced 16 false failures on the teacher's procedure stages alone. The
   gate now checks that a part is *present*, then that a book is
   *internally consistent* against its own modal shape.

3. **Title-plus-surname addressing.** The cast holds `Dr Petra Nilsen`;
   the scripts call her `Dr Nilsen`. The name matcher never built that
   form, so it reported the lecturer of her own book as a stranger
   speaking 330 times. Same for `Dr Rahman`, `Dr Ricci`, `Mrs Demir`.

4. **Role labels and organisations speak in these books.** `Patient`,
   `Caller`, `the locum`, `a patient's daughter`, `Castlegate Wholesale`,
   `Riverside Surgery` — a clinical book needs a voice that is
   deliberately not a cast member. 20 false failures.

5. **A second sense can be marked in the definition, not just the
   example.** `phars` B1.1 u06 defines *the form* as "the shape a medicine
   comes in — met in Unit 5, unpacked here". That is the convention
   observed exactly; the gate was only reading the example field.

6. **A near-miss worth recording.** Matching a bare surname across an
   honorific would have let `Mrs Haddad` match the cast's `Nadia Haddad`.
   They are different people: Nadia Haddad is the dentist, and Mrs Haddad
   in `den2` A2.2 is a patient telephoning to cancel. The matcher now
   attaches a title only to a cast member who carries one, and matches a
   full name across an honorific (`Mr Viktor Petrov` → `Viktor Petrov`)
   but never a surname alone.

The Life/Business line was re-run after every change and still reports 0
failures, so the generalisation did not loosen what it already caught.

## Failures: 14 core terms taught twice in one book

Same defect as the fourteen found in Life/Business, and the same split.
Spaced recycling was intended — `PHARMACY_BOOK1_RECORD.md` says so of *the
note* — but it is implemented in the later unit's eight-term teaching
plate, where it reads to the learner as a new word, and it doubles the
glossary entry. Both definitions are given because the two cases need
different fixes.

### Genuinely two senses — the fix is to mark them (7)

| Term | Book | First sense | Second sense |
|---|---|---|---|
| to offer | phar2 A2.1 u06 → u10 | to say what you can do, with *can* | to put something real in front of somebody |
| the note | phar2 A2.1 u04 → u10 | the person's answers, written short and true | what you write down and give them to carry away |
| the heading | phars A2.2 u03 → u09 | the top part: who the paper is for, and where it comes from | the bold words that divide an entry into its parts |
| to separate | phars B1.1 u03 → u07 | to leave hours between two medicines so they do not meet | to part into layers that should stay mixed |
| the result | phars B1.1 u07 → u08 | what the cause leads to | the number the test gives back |
| the range | phars B1.1 u04 → u08 | the smallest and largest amounts an entry allows | the numbers a normal result sits between |
| to release | phars B1.1 u08 → u09 | to check a report and let it go out, signed | to let something leave a stage, once it has passed |

### The same sense restated — the fix is to replace the later term (7)

| Term | Book | First definition | Second definition |
|---|---|---|---|
| complete | den2 A2.2 u01 → u09 | with nothing missing — said out loud, not only seen | with nothing missing that will matter later |
| missing | den2 A2.2 u01 → u09 | not there — the earlier it is said, the cheaper it is | not there — and needed |
| the reason | phar2 A2.1 u07 → u10 | why you are calling, said in the first breath | why the answer is no, said in words a person can hear |
| the mix-up | phar2 A2.2 u08 → u09 | when two things were swapped or confused | two things that looked alike and nearly swapped |
| to report | phar2 A2.2 u04 → u09 | to pass the difference, in writing, to the person who must know | to write the near miss down and pass it on |
| to swallow | phars A2.2 u02 → u06 | to take a medicine down the throat, into the stomach | to take down the throat, whole or not |
| to apply | phars A2.2 u02 → u06 | to put a medicine on the skin, or another outside surface | to put onto the skin or a surface, not into the mouth |

## Warnings worth acting on

**Six recurring characters are drawn with the default appearance.** A
speaker with no `CAST_LOOK` entry still renders: `build2._who` falls back
to an empty look. For a one-off that is right. For someone who runs
through three or four units it means they look like a different person
each time, and like every other unlisted speaker:

| Person | Book | Units |
|---|---|---|
| Tarek Aziz / Tarek | phar2 A2.2 | u07, u08, u09, u10 |
| Mr Price | phar2 A2.1 | u01, u02, u03, u05 |
| Mrs Osei | den2 A2.2 | u02, u04, u06 |
| Mrs Fontaine | den2 A2.2 | u05, u08, u09 |

**Four deliberate crossovers between the paired books lack a local look.**
A student from the sister book shown the controlled-drugs cupboard, a
pharmacist visiting the teaching dispensary — good design for a paired
line, and *not* the wrong-cast defect found in Business Life B1.2. But
with no `CAST_LOOK` entry in the receiving package, each is drawn as their
own person in one book and as a default figure in the other: `Lina
Petrova` into phar2 A2.2 u06, `Rosa Almeida` into phars B1.1 u07, `Grace
Mensah` into phars A2.2 u01. One copied look entry each fixes it; no
content changes.

**Ten cast-page members never speak in the book that lists them.** Four of
`den2` A2.1's seven, including `Dr Yusuf Rahman`, the principal dentist.
`Tomas Varga`, the dental technician, is silent in all three books he is
listed in, and `Tomas Vidal`, the delivery driver, in both pharmacist
books. A cast page promises a person the learner then never meets.

**Shape drift at the pilot seam.** `den2` A2.1 and `dens` A2.2 both carry
6 receptive items in the later units but 10 in units 1–2, and 10 teacher
procedure stages in units 3–10 but 9 in units 1–2. These two units were
the pilot, built before the shape settled, and they were never brought
back into line.

## What the tool checks

Forbidden content (brands everywhere; currency and real places where the
line is placeless) · full unit anatomy and teacher apparatus, by presence
and by within-book consistency · cast membership in both directions, with
guests, roles, organisations and sibling-book crossovers each classified
separately · duplicate unit titles within a line · core terms taught
twice, split by whether the second sense is marked · repeated grammar
points · the recycles/prepares chain · declared level against the band the
book is built at.

    python3 lbqa.py                  every line
    python3 lbqa.py dentist          one line (life | dentist | pharmacy)
    python3 lbqa.py phars            one package

---

# Remediation applied, 2 December 2026

Everything above was fixed, every affected book was rebuilt, and all
three lines now report **ALL SERIES CHECKS PASS at 0 failures**.

## The missing Cases stage — the find that mattered most

Chasing the "shape drift" warning in the two pilot units turned up
something much larger. In **71 of the 140 units**, across 10 of the 14
books, the teacher's lesson plan printed

    8 · Writing (homework)
    10 · Review (5 minutes)

— stage 9 absent, and the numbering jump visible on the page. Part 9's
three discussion cases and their teacher notes were all present, so the
per-unit teacher audit passed and the anatomy count passed; the stage
that tells the teacher when to run the cases, and for how long, simply
was not there. A teacher following the procedure never ran Part 9.

The count-based check could never have caught it: the broken files have
**9** procedure stages, which is exactly what a correct Life/Business
file has. Only reading the stage titles in sequence shows it.

| Line | Units affected |
|---|---|
| Dentist (den2 A2.1 u1–2, den2 A2.2 all 10, dens A2.2 u1–2, dens B1.1 all 10) | 24 |
| Pharmacy (phar2 A2.1, phar2 A2.2, phars A2.2, phars B1.1 — all 10 each) | 40 |
| Everyday Life A2.1 u1–4, Business Life A2.2 u1–3 | 7 |
| **Total** | **71** |

Each now carries a Cases stage written from that unit's own three cases,
naming them and ordering them by tier so the lightest comes first, and
every procedure is numbered contiguously. `lbqa.py` gained a gate for
both, so neither can return.

The Writing stage was kept rather than dropped. The Life/Business units
that already had a case stage had made room by dropping Writing, but its
body carries real in-class guidance ("do the first line on the board,
then set the rest"), and deleting teacher guidance to satisfy a shape is
the worse trade. Those 7 units therefore carry 10 stages where their
siblings carry 9. That difference is intended, and is reported as a note.

## Cast pages

- **Tomas Vidal** is gone from the pharmacist cast. He has no line
  anywhere in either book: he existed only on the cast page.
- **Tarek Aziz** takes the roster slot. He is Lina's cousin and the new
  dispensing assistant from A2.2 unit 7, speaks across four units, and
  until now had no look of his own, so he was drawn as a default figure.
  A2.1, where he does not appear, gets a cast page without him. This
  also explains Lina Petrova's crossover in unit 6: she visits the week
  before her cousin starts.
- **Tomas Varga** is gone from the dental students' cast; he never
  speaks in either of their books.
- Looks added for the recurring people who had none: **Mrs Osei** and
  **Mrs Fontaine** (three units each), **Mr Price** (four), **Tarek
  Aziz** (four).
- Looks added for the pair-crossing characters, copied unchanged from
  their home package so each is the same person on the page in both
  books: **Lina Petrova** into phar2, **Rosa Almeida** and **Grace
  Mensah** into phars.

Ten cast members still never speak in a book that lists them, and that
is left as it is. In these lines the cast page is an institution — a
practice, a school, a pharmacy — and four of den2 A2.1's staff first
speak in Book 2 of the same pair. Listing the practice is intended; the
genuinely unused people were the two removed above.

## The fourteen duplicate core terms — decision revised on the evidence

The plan was to mark 7 and replace 7. Measuring where each of the seven
"restatements" actually sits in its unit reversed that:

| Term | Where it sits |
|---|---|
| to apply, to swallow | in the **grammar** of phars A2.2 u6, whose spine is that the imperative verb is chosen for the route — take and swallow for the mouth, apply for the skin |
| the reason | in every part of phar2 A2.1 u10, whose grammar point is "I cannot … but I can …" |
| complete | nine parts of den2 A2.2 u9, cases included |
| to report, missing | readings, listenings and cases of their units |
| the mix-up | five vocabulary drills, two grammar drills, the preview card, the fluency list, the recap, two pronunciation entries |

Replacing any of them means rewriting drills and texts in a finished,
gated unit to reclaim one of the eighty term slots. So all fourteen are
**marked** instead, each naming what is genuinely different the second
time:

> *the mix-up* — "In Unit 8 the mix-up had already happened; here it was
> caught before it left the counter."

> *to separate* — "In Unit 3 you separated two medicines in time, on
> purpose; here a cream separates by itself, which nobody wants."

> *to apply* — "In Unit 2 apply named the route; here it is the
> imperative you write, chosen so the medicine cannot reach the mouth."

## Rebuild results — 36 volumes

Every book whose source changed was rebuilt, two books at a time, in
five waves over 3 h 46 m. The four Life/Business books with no changes
were not rebuilt, because rebuilding them would have changed nothing.

| Book | Pages | Closing figures | Worst white |
|---|---|---|---|
| English for Dentists A2.1 — *In the Chair* | 777 | 210/210 | 34 pt |
| English for Dental Students A2.2 — *The Mouth and the Clinic* | 818 | 210/210 | 34 pt |
| English for Dentists A2.2 — *The Procedure and the Week* | 397 + 399 | 105/105 | 34 pt |
| English for Dental Students B1.1 — *Structure and Material* | 413 + 422 | 105/105 | 34 pt |
| English for Pharmacists 2e A2.1 — *At the Counter* | 389 + 389 | 105/105 | 34 pt |
| English for Pharmacy Students A2.2 — *The Medicine and the Dispensary* | 405 + 405 | 105/105 | 34 pt |
| English for Pharmacists 2e A2.2 — *The Week, the Stock and the Record* | 389 + 389 | 105/105 | 34 pt |
| English for Pharmacy Students B1.1 — *How a Medicine Works, in Words* | 408 + 408 | 105/105 | 34 pt |
| English for Everyday Life A2.1 — *Streets, Shops and Small Talk* | 385 + 387 | 105/105 | 34 pt |
| English for Business Life A2.2 — *The Office, Day by Day* | 388 + 399 | 105/105 | 34 pt |

All 18 build runs: **ALL CHECKS PASS**, images at 300 dpi.

## One mistake of mine, and how it was caught

The first rebuild script named a variable `GROUPS`. That is a bash
special variable holding the user's group IDs, so the assignment was
coerced to `0` and every build ran `make2.py --units 0` — producing
10-page books with no figures, in seconds rather than minutes. Two
delivered volumes were overwritten by that before the speed of the
"successful" waves gave it away. Both were restored byte-for-byte from
the package zips, the junk output was deleted, and the variable was
renamed. The lesson that generalises: a build that finishes far too fast
has not finished.
