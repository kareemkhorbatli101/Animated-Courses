# Banking Pair 3 — Alignment Table and Build Record

**`bank` B2.2 · *The Counterparty and the Board*** — the institution speaking to
other institutions.
**`bankst` C1.1 · *The Bank and the System*** — the sector read as a system, and
read critically.

Book 3 of each track, and the last pair of the line as planned. Ten units in
each book, each with its own teacher's book; four print volumes in all.

The practitioner's book takes a bank officer from answering a correspondent
questionnaire to writing a position paper the institution will be held to. The
student's book takes a final-year student from reading a central bank mandate to
writing a four-hundred-word answer that argues for an ordering, concedes a cost
and names its own judgement. The two meet at the same place from opposite
directions: writing that somebody who was not in the room will act on.

---

## Alignment table

| # | `bank` B2.2 — the practitioner | Grammar | `bankst` C1.1 — the student | Grammar |
| --- | --- | --- | --- | --- |
| 1 | The Questionnaire, Answered | formal register; undoing a nominalisation | What a Central Bank Can and Cannot Do | the abstract impersonal |
| 2 | Across the Table | conditionals for offers and limits | Trust, and the Years the Transfers Stopped | institutional narrative; the past perfect |
| 3 | The Decision Nobody Makes Alone | advisory modals; *it is recommended that* | Correspondent Banking and De-risking | complex causation; chains kept at length |
| 4 | Position, Limit, Day | size, direction and time | The Boundary of a Bank's Duty | the precise reading of rules |
| 5 | The Visit, and the Finding | concession | Capital, and What It Absorbs | technical abstraction: a ratio into a claim |
| 6 | The Programme, to the Board | cleft sentences and emphasis | Islamic Banking as a System | comparative analysis without ranking |
| 7 | When We Are the Ones Who Were Wrong | the honest passive; hedging | Payments as Infrastructure | systems description in the present simple |
| 8 | The Long File: Reconstruction Finance | hypotheticals; the future in the past | A Supervisor's Report | critical reading: hedge, scope note, silence |
| 9 | The Branch Behind You | instructional and persuasive language | The Argument You Can Defend | academic argument: claim, warrant, rebuttal |
| 10 | The Written Voice of the Institution | review: the position paper | A System Coming Back | review: the long written answer |

The two books share a spine and never share a text. Unit 3 of the practitioner's
book is a committee minute; unit 3 of the student's book is the seven-step chain
from a rule in one country to a closed account in another. Both are about a
decision nobody in the room took alone.

### Where the pair meets the line

| Thread | Pair 1 | Pair 2 | Pair 3 |
| --- | --- | --- | --- |
| The payment | a transfer at the window | the message, field by field | a corridor that closes from the other end |
| The file | what the loan file says | a credit as a contract | the long file, over a decade |
| The rule | shall, must, may | the rulebook and where it comes from | the mandate, and what it does not reach |
| The record | the statement | the audit trail | the methodology note and the footnote |
| Saying it | the reference, aloud | the finding, in writing | the position, under challenge |

---

## Content conventions held throughout

- **No real institution, scheme or jurisdiction is named**, in either book, in
  any unit, case or reading. Every case is set in an unnamed system with the
  features of several, and task 8.1 of `bankst` C1.1 unit 10 says so to the
  student in the rubric.
- **No interest rate, exchange rate or percentage figure** in any model text.
  Proportions where a number would date: *about a seventh of the weighted book*,
  *roughly a third of the increase*. Where a percentage must be said, it is said
  in words.
- **No identifier in a live format.** Account numbers, references and codes in
  the read-aloud material are plainly synthetic and are never twelve or more
  consecutive digits.
- **No case resolves by avoiding a control.** Every case that raises a doubt
  routes it: to a named officer, a committee, a board or an authority. The line
  gate in `lbqa.py` checks this, and it is the convention that took the most
  care in Pair 3, where several cases turn on what may not be said.
- **The teacher's books are bilingual.** Every one of the eighty core terms a
  book is glossed in English and Arabic with a teaching note, and every case
  carries an Arabic line for the moment the discussion stalls.
- **Three of everything, and a named route.** Three listenings, readings,
  speakings, writings and cases a unit, so that a trainer can cut without
  improvising; the teacher's book names which one to keep and which stage never
  to cut.

---

## Quality gates (all at zero)

| Gate | Scope | Result |
| --- | --- | --- |
| `gate.py bank B22 1–10` | lexis bands, length bands, variety, demand, recycling, genre distinctness, case answerability | **ALL CHECKS PASS**, 0 failures, 0 warnings |
| `gate.py bankst C11 1–10` | the same, at C1 bands | **ALL CHECKS PASS**, 0 failures, 0 warnings |
| `taudit.py bank B22 1–10` | every teacher file: models, key, script, routes, fluency, glossary, cases, keys, pronunciation | clean, 10/10 units |
| `taudit.py bankst C11 1–10` | the same | clean, 10/10 units |
| `lbqa.py banking` | six books, sixty units: anatomy, shape consistency, cast, recycles/prepares chain, bands, and the banking line gate | **ALL SERIES CHECKS PASS**, 0 failures |

Four standing warnings in the line QA, all pre-existing and all deliberate:
`bank` B2.2 u9 and `bankst` B1.1 u8 contain the phrases *work around*, *bypass*
and *not report it* inside passages that argue against doing those things. The
gate flags the words; the passages are the argument for the control.

One note worth recording rather than fixing: `bankst` C1.1 u1 case 3 is flagged
by the escalation check because its routing is a ministry rather than a named
officer. The case does route — the price table goes to the ministry that holds
it, with a date — and the gate's pattern is looking for an internal escalation
word. Left as a note.

---

## The sample-answer count, and why it is level

Every teacher file in both books carries a worked answer for every open task,
and the line QA additionally checks that the count is consistent across a book —
a unit with four worked answers beside nine others is a unit somebody wrote in a
hurry. `bank` B2.2 runs at nineteen a unit and `bankst` C1.1 at eighteen, each
level across all ten units.

---

## The recycles/prepares chain

Units 2–10 of `bankst` C1.1 were authored with `recycles` and `prepares` as term
lists, where every other book in the three lines carries prose that names the
units the thread runs between. The inconsistency was invisible until the book
became complete, at which point the line QA's chain gate — which only runs on a
finished book — read a list where it expected a sentence. Rewritten as prose
naming the units, with the term threads kept inside the sentences.

---

## Deliverables

Four volumes, eight print files, two glossaries.

| File | What it is |
| --- | --- |
| `bank/out/English_for_Banking_Professionals_B2-2_The_Counterparty_and_the_Board.docx` | the student's volume, units 1–10 |
| `bank/out/…_TEACHER.docx` | the teacher's book, units 1–10 |
| `bank/out/BPUNITS1-5_…_print.docx` + `…_TEACHER_print.docx` | print sub-book A, slimmed |
| `bank/out/BPUNITS6-10_…_print.docx` + `…_TEACHER_print.docx` | print sub-book B, slimmed |
| `bankst/out/English_for_Banking_Students_C1-1_The_Bank_and_the_System.docx` | the student's volume, units 1–10 |
| `bankst/out/…_TEACHER.docx` | the teacher's book, units 1–10 |
| `bankst/out/BSUNITS1-5_…_print.docx` + `…_TEACHER_print.docx` | print sub-book A, slimmed |
| `bankst/out/BSUNITS6-10_…_print.docx` + `…_TEACHER_print.docx` | print sub-book B, slimmed |
| `bank/out/GLOSSARY_B22.md`, `bankst/out/GLOSSARY_C11.md` | the eighty core terms a book, English and Arabic |

Built in two halves of five units each, because a single ten-unit build of a
book at this figure density exceeds what the print pipeline will slim in one
pass. The two halves are the print volumes; the full-length file is the master.

---

## The line, complete

| Pair | Practitioner (`bank`) | Student (`bankst`) |
| --- | --- | --- |
| 1 | A2.2 *At the Window* | B1.1 *Inside the Bank* |
| 2 | B1.2 *The File and the Transfer* | B2.1 *Risk, Rules and the Record* |
| 3 | **B2.2 *The Counterparty and the Board*** | **C1.1 *The Bank and the System*** |

Six books, sixty units, six teacher's books, twenty-four print volumes, and the
apparatus the plan called for beyond the books themselves:

- `BANKING_PLACEMENT.md` — twenty minutes a candidate, out to a book, a track
  and a date, with two overrides that keep the instrument honest.
- `BANKING_ROLLOUT.md` — cohort size, four cadences, the ten-stage session, what
  to cut and in what order, and running it in a branch between shifts.
- `BANKING_READALOUD.md` — the lab for numbers, amounts, references and codes,
  including the *milliard* rule that is worth three orders of magnitude.
- `BANKING_L1_TRAPS.md` — the line's contrastive list in one place, by block,
  with the Arabic reason beside each item.
- `BANKING_GLOSSARY.md` and six per-book glossaries — 458 terms A–Z, generated
  from the teacher's books rather than written a second time, with the
  twenty-one terms taught in two books marked so the Arabic can be held
  consistent.
- The `banking` line in `lbqa.py`, with its own four checks.

**Still not produced by this pipeline: audio.** The listening texts are written
to be recorded, two speakers and a transcript in the teacher's book, and the
trainer reads them aloud. Said plainly in the plan, in the rollout guide and
here.

---

## Known variance to review before print

The line glossary marks twenty-one terms taught in two books, and in these the
Arabic differs between books. Most are legitimately context-bound — *the
mandate* is التفويض in a practitioner's account of a customer's authority and
الولاية القانونية in a student's account of a central bank; *the withdrawal* is
a customer taking money out in Pair 1 and the ending of a correspondent
relationship in Pair 3. Four are worth a decision before a print run:

| Term | Variants | Note |
| --- | --- | --- |
| the value date | تاريخ الاستحقاق / تاريخ القيمة | these are not the same concept; تاريخ القيمة is the accurate one |
| to honour | الوفاء بالاعتماد / السداد / يُنفِّذ الدفع | all three are used; pick one for the line |
| the discrepancy | المخالفة / عدم المطابقة | عدم المطابقة is the documentary-credit term |
| the advising / issuing bank | البنك … / المصرف … | a house-style choice between بنك and مصرف, which should be the same throughout |

None of these is an error in a book. All four are places where the line should
say one thing rather than two.

**Resolved.** All four were decided and carried through the teacher files; see
*Final remediation round* at the end of this record for what each one is now,
and for the three terms that deliberately keep two glosses.

---

## Build history

Both books are built in two halves, units 1–5 and units 6–10, because a
single ten-unit render of a book at this figure density does not fit in the
container's memory. Each half runs the same four passes: a measuring pass with
no closing figure, two passes that build against the measured targets, and a
final build that is verified. The closing-figure count is the measure that
matters — every part of every unit must end on a filling recap visual, and the
figure must be found on the page, not merely emitted.

| Volume | Half | Pages | Closing figures | Worst white | Figures | Key lines |
| --- | --- | --- | --- | --- | --- | --- |
| bank B2.2 *The Counterparty and the Board* | units 1–5 | 441 | 105/105 | 34pt | 678 | 579 |
| bank B2.2 | units 6–10 | 444 | 105/105 | 34pt | 660 | 621 |
| bankst C1.1 *The Bank and the System* | units 1–5 | 488 | 105/105 | 34pt | 678 | 700 |
| bankst C1.1 | units 6–10 | 478 | 105/105 | 34pt | 675 | 663 |

Each half reports `RESULT: ALL CHECKS PASS` from the verified final build.
Worst white at 34pt in every half means no part anywhere in the pair ends with
a short page: 34pt is the floor the fitter aims at, the height of the last
line's descender plus the page's bottom margin, and reaching it in all four
halves means the measuring loop converged everywhere rather than in most
places.

Pair 3 is therefore **1,851 printed pages and 2,691 figures** across the two
student books, with 420 closing recap visuals, and two teacher's books of 27
figures each.

### Print volumes delivered

Each half is slimmed to 300 dpi for print. The unslimmed book is kept as the
master.

| File | Size |
| --- | --- |
| `bank/out/BPUNITS1-5_English_for_Banking_Professionals_B2-2_print.docx` | 56.4 MB |
| `bank/out/BPUNITS1-5_English_for_Banking_Professionals_B2-2_TEACHER_print.docx` | 3.1 MB |
| `bank/out/BPUNITS6-10_English_for_Banking_Professionals_B2-2_print.docx` | 57.5 MB |
| `bank/out/BPUNITS6-10_English_for_Banking_Professionals_B2-2_TEACHER_print.docx` | 3.1 MB |
| `bankst/out/BSUNITS1-5_English_for_Banking_Students_C1-1_print.docx` | 67.2 MB |
| `bankst/out/BSUNITS1-5_English_for_Banking_Students_C1-1_TEACHER_print.docx` | 3.0 MB |
| `bankst/out/BSUNITS6-10_English_for_Banking_Students_C1-1_print.docx` | 65.9 MB |
| `bankst/out/BSUNITS6-10_English_for_Banking_Students_C1-1_TEACHER_print.docx` | 3.1 MB |

### Final line gate

With Pair 3 complete, `python3 lbqa.py banking` runs every gate over all six
books of the line and ends:

```
RESULT: ALL SERIES CHECKS PASS   (0 failures, 4 warnings)
```

The four warnings are the evasion-language flags the gate is designed to
raise for human reading, not failures: *not report it* and *work around* in
`bank` B2.2 unit 9, and *work around* and *bypass* in `bankst` B1.1 unit 8.
All four sit inside passages that argue against the thing they name — a
compliance officer explaining why a colleague's suggestion is the offence, and
a reading in which a workaround is the fault being traced. The gate cannot
tell a quotation from an endorsement, so it asks every time, and the answer is
recorded here rather than silenced in the gate.

Two notes also stand, deliberately unfixed. `bankst` C1.1 unit 1 case 3 routes
a doubt to a ministry rather than to a named officer, so the escalation pattern
the gate looks for does not match; at C1.1 the question the case asks *is*
which institution owns the problem, and naming an officer would answer it in
advance. And the recurring guests — Araxi Boghossian, Bassel Ayoub, Nour
Tannous, Rana Khoury — speak in books whose cast page does not introduce them,
which is what makes them recurring: they are introduced once, in the book where
they first appear, and are expected to be recognised afterwards.

---

## Final remediation round

The variances recorded in the section above have been resolved rather than left
for a print decision, and two other inconsistencies the line gate reports as
notes have been closed with them. Nothing in this round touched a student
book: every fix lives in a teacher file or in the glossary tool, so the twelve
student print volumes are the ones already built and verified, and only the
twelve teacher volumes were re-rendered.

### One Arabic term, one gloss

Eighteen of the twenty-one terms taught in more than one book now carry exactly
the same Arabic in every book that teaches them. The line glossary marks them
**·**; nothing carries **· check** any more, and the legend says so.

| Term | Was | Now |
| --- | --- | --- |
| the value date | تاريخ الاستحقاق / تاريخ القيمة | تاريخ القيمة |
| to honour | الوفاء بالاعتماد / السداد / يُنفِّذ الدفع | الوفاء بالاعتماد |
| the discrepancy | المخالفة / الاختلاف / عدم المطابقة | عدم المطابقة |
| a waiver | تنازل عن المخالفة | التنازل عن عدم المطابقة |
| the applicant | طالب الاعتماد (المشتري) / الآمر | طالب الاعتماد / الآمر |
| to concede | يسلّم بنقطة / يقبل الملاحظة | يسلّم بالنقطة / يعترف بصحة نقطة |
| the expiry date | تاريخ الانتهاء | تاريخ انتهاء الصلاحية / تاريخ الانتهاء |
| the identity document | وثيقة الهوية / الهوية | وثيقة الهوية |
| the obligation | الإلزام / الواجب | الالتزام / الواجب |
| the ordering customer | العميل الأمر بالتحويل | العميل الآمر / المُحوِّل |
| the presentation | تقديم المستندات | التقديم / تقديم المستندات |
| the record | السجل / القيد الإلكتروني | السجل |

*The discrepancy* is the one with a pedagogical gain beyond consistency: with
عدم المطابقة as the headline gloss, *to comply* (يُطابق) and *the discrepancy*
share a root in Arabic exactly as they are a pair in English, and the teacher's
note in both books still contrasts it with المخالفة, which sounds like an
offence and is not one.

### House style: مصرف, except in speech

بنك and مصرف were both in use. Terminology is now مصرف throughout — المصرف
المراسل, المصرف الوسيط, المصرف المُصدِر, المصرف المُبلِّغ, المصرف المجيب,
مصرف المستفيد, النظام المصرفي الأساسي — and the glossaries, headwords and
teaching notes follow it. The colloquial prompts a teacher says out loud keep
بنك, because that is the word a Syrian teacher and class actually use in the
room: *المشكلة بالبنك ولا بالأداة؟* is not improved by being corrected into
written Arabic. The distinction is deliberate: written terminology in one
register, spoken prompts in another.

### Three terms that keep two glosses

Three English headwords do two different jobs in banking, and each book glosses
the job it teaches. These carry **· two senses** in the line glossary, and each
gloss now names its sense in brackets so the divergence reads as the point
rather than as an oversight.

| Term | In one book | In the other |
| --- | --- | --- |
| the mandate | التفويض / حدود التفويض (تفويض العميل) — B2.2 u2 | الولاية القانونية (ولاية المصرف المركزي) — C1.1 u1 |
| the statement | كشف الحساب — A2.2 u9, B1.1 u3 | البيان (بمعنى التصريح، لا كشف الحساب) — B2.2 u7 |
| the withdrawal | السحب (سحب نقدي) — A2.2 u3 | إنهاء العلاقة (سحب الخدمة من مصرف مراسل) — C1.1 u3 |

### Even support across every book

A teacher's book that models fifteen answers in one unit and eleven in the next
tells the teacher, wrongly, that the thin unit needs less help. Three books
were uneven and are now flat:

| Book | Was | Now |
| --- | --- | --- |
| bank A2.2 | 4 units at 10, 6 at 11 worked answers | 11 in all ten |
| bank B1.2 | 11, 12, 14 and 15 across the book | 15 in all ten |
| bankst B2.1 | 14, 15 and 16 across the book | 16 in all ten |
| bank A2.2 | pronunciation notes 9 to 12 | 12 in all ten |

Twenty-five worked answers and sixteen pronunciation notes were written for
this, not padded: the answers model the speaking turns, the written documents
and the fluency runs that had no model, and the pronunciation notes take the
receptive items a Syrian learner mispronounces predictably — EN-trunce not
en-TRANCE, KOL-eeg not kol-LEEG, uh-RIJ-in-ul, di-nom-i-NAY-shun,
aw-thuh-ry-ZAY-shun, ri-SIP-ee-unt.

### Notes checked and left as they are

Thirty-one notes remain, and each is the gate asking a human to look rather
than reporting a defect.

- **Four case-routing notes** (bank A2.2 u3 c1 and u9 c3, bankst B2.1 u7 c2,
  bankst C1.1 u1 c3). Each was read. In all four the doubt is resolved where it
  arises — a bundle counted at the window, a statement read out at the counter,
  the ownership of a minute settled by its author, a question of mandate routed
  to the institution that holds it — and in all four the teacher's case notes
  carry the routing. Adding an escalation sentence would teach a counter clerk
  to refer a thirty-second job upwards.
- **Recurring guests not on a cast page.** The cast page of each book
  introduces that book's staff. Customers and guests from other books are drawn
  from their own look and are not re-introduced, which is what makes them
  recurring; the gate's own tiering treats this as a note and reserves its
  warning for a named person who appears in three or more units with no look at
  all. There is none in the line.
- **One-off guests drawn with the default appearance** (five in bank B1.2, one
  or two units each). By design: a guest who appears once is a figure at a
  counter, not a member of the cast.
- **Sentence-band notes.** One per book, reporting the measured mean sentence
  length against the band for the seat. All six are inside their bands.
- **Four evasion-language warnings.** Unchanged and explained above: all four
  sit in passages that argue against the thing they name.
