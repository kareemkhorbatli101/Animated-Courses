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
