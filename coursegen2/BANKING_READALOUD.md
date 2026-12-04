# The read-aloud lab — numbers, amounts, references and codes

A specific trainable skill with a specific failure mode. Staff have to say an
account number, a reference, an amount, a date and a BIC code aloud, accurately,
to somebody who is writing it down, on a line that drops syllables. Nothing else
in the six books fails as often or as expensively, and nothing else is as easy
to fix — ten minutes a session for six weeks closes most of it.

This document is the apparatus: the conventions, the drills, the protocol, the
score sheet, and where each piece sits in the six books.

---

## 1. The failure modes, in the order they cost money

1. **An amount wrong by a factor of a thousand.** *Milliard* against *billion*
   (§3), and *lakh* and *crore* from colleagues trained in South Asia. Three
   orders of magnitude, said confidently, in a sentence that is otherwise
   correct.
2. **A digit lost in a cluster.** *Seven-two-nine-four* said at speed arrives as
   *seven-two-nine* on a bad line. The cure is grouping and the check-back, not
   slower speech.
3. **Five and nine, fifteen and fifty.** The two pairs that account for most
   single-digit errors in every language pair. *Fifty* has the stress at the
   front and *fifteen* takes it at the end, and on a poor line neither stress
   survives — so the number is said twice, in two different ways.
4. **The decimal comma against the decimal point.** A Syrian keyboard, a French
   training and an English statement do not agree. *12,480.50* and *12.480,50*
   are the same amount written two ways and a different amount read two ways.
5. **A letter heard as another letter.** *B* and *D*, *S* and *F*, *M* and *N*
   on a telephone. A BIC code is letters: it is said with the alphabet in §4 or
   it is not said at all.
6. **A date that is two dates.** *03/06* is the third of June and the sixth of
   March. Every date said aloud carries the month in words.
7. **A reference read as a word.** *TRF* said as *turf*. Codes are spelled
   unless the institution has a convention that they are not.

---

## 2. The seven conventions

These are the house conventions of the line. They are not the only correct ones;
they are the ones the books teach and the ones to hold a cohort to.

1. **Group a long digit string.** Account and reference digits go in twos and
   threes, in the groups the printed document uses, with a pause between
   groups: *oh-three-eight-one · five-five · seven-two-nine-four*. Never a
   single stream of eleven digits.
2. **Zero is *zero* in an amount and *oh* in a reference.** *Zero point five
   per cent*, but *oh-three-eight-one*. Say which convention the institution
   uses and then use it every time.
3. **Say an amount as an amount, then as digits if asked.** *Twelve million,
   four hundred and eighty thousand, five hundred* — and only then
   *one-two-four-eight-oh-five-zero-zero* if the other side asks for it. A
   figure read digit by digit first invites the error in §1.3.
4. **Say the currency before the number and the unit after it.** *Syrian pounds
   twelve million four hundred and eighty thousand, five hundred* — because the
   currency is the thing most often assumed and least often said.
5. **The decimal is always *point*, and the groups are always *thousand*.** A
   comma is never read aloud as anything. If the document uses a decimal comma,
   say so once — *decimal comma on this statement* — and then read it as
   *point*.
6. **Every date carries its month in words.** *The third of June*, or *June the
   third*; never *oh-three-oh-six*.
7. **Letters take the alphabet in §4, every time, with no exceptions for easy
   ones.** A cohort that spells only the difficult letters spells inconsistently
   and the other side stops trusting any of it.

---

## 3. Milliard against billion — and the three others

| What is said | What it is | What the other side may write |
| --- | --- | --- |
| **milliard** (Arabic مليار, French *milliard*) | one thousand million, 10⁹ | correct if they are European; *10¹²* if they are old-school British |
| **billion**, modern English | one thousand million, 10⁹ | the same number as *milliard* |
| **billion**, older British usage | a million million, 10¹² | a thousand times what was meant |
| **lakh** | one hundred thousand, 10⁵ | nothing, usually — it is simply not understood |
| **crore** | ten million, 10⁷ | nothing, usually |

The rule for the line, and it is absolute: **say the number of thousands or
millions, never the word *billion* or *milliard*.** *Two thousand three hundred
million* takes a second longer than *two point three billion* and cannot be
misread by a factor of a thousand. Teach it as a professional habit rather than
as a language point, because the people who most need it are the ones whose
English is otherwise good.

In writing, the line's own convention — set in the books and in `lbqa.py` —
is that no amount in a model text carries a figure at all where a proportion
will do. *About a seventh of the weighted book* dates more slowly than a
number and cannot be misread at all.

---

## 4. The spelling alphabet

The NATO alphabet, because it is the one aviation, shipping and SWIFT
operations already use in the region. Twenty-six words, learned in two
sessions, and then never thought about again.

| | | | | |
| --- | --- | --- | --- | --- |
| A Alfa | B Bravo | C Charlie | D Delta | E Echo |
| F Foxtrot | G Golf | H Hotel | I India | J Juliett |
| K Kilo | L Lima | M Mike | N November | O Oscar |
| P Papa | Q Quebec | R Romeo | S Sierra | T Tango |
| U Uniform | V Victor | W Whiskey | X X-ray | Y Yankee |
| Z Zulu | | | | |

Four to drill hardest with Arabic speakers: **Papa** (the /p/ of §1 in the L1
traps document — *Papa*, not *Baba*), **Victor** (the absent /v/), **Whiskey**
(the /w/ against /v/), and **Quebec** (ki-BEK, not KWE-bek).

A BIC is read in its four blocks with the alphabet and a pause between blocks:
*Bravo Kilo Sierra Yankee · Sierra Yankee · Delta Alfa · Two Two*.

---

## 5. The check-back

The one procedure that catches almost everything, and the reason the lab exists.
Four moves, in this order, every time a figure or a code matters:

1. **Say it grouped**, by the conventions in §2.
2. **Ask for it back**: *could you read that back to me?*
3. **Confirm the whole of it**, not the part you doubt: *that is correct — oh
   three eight one, five five, seven two nine four.*
4. **Say the one thing that disambiguates**: the currency, the month in words,
   or the number of millions.

A cohort that does the check-back on every amount for two weeks does it
permanently, and the measurable effect is in the branch's own error log rather
than in a test.

---

## 6. The drills

Ten minutes a session. One examiner, one card, a pair of learners back to back
or at opposite ends of the room — which is the cheapest simulation of a bad
line there is.

**Drill 1 · Grouped digits (2 minutes).** Twelve account numbers, read and
written down, back to back. Score: strings correct out of twelve. Expect four or
five out of twelve in week one and eleven or twelve in week five.

**Drill 2 · Five and nine, fifteen and fifty (1 minute).** Twenty single
figures and teens, mixed, at speed. The learner who writes them repeats each one
before writing it.

**Drill 3 · Amounts (2 minutes).** Six amounts, each said twice — first as an
amount, then in digits — with the currency first. One amount in each set of six
is in the millions and one is in thousands of millions, which is where §3
bites.

**Drill 4 · The alphabet on a BIC (2 minutes).** Four codes, four blocks each,
with a pause between blocks. Score: whole codes correct out of four.

**Drill 5 · Dates and the check-back (3 minutes).** Four payment instructions,
each with a value date and an amount, run with the full check-back in §5. This
is the drill that transfers to the counter, and it is the one to keep when there
are only three minutes.

---

## 7. Where this sits in the six books

| Book | What the lab does |
| --- | --- |
| `bank` A2.2 *At the Window* | Drills 1, 2 and 5. Unit 3 (the transfer that left) and unit 4 (the one that stopped) both turn on a reference said aloud. This is the book where the habit is built, and the placement instrument puts anybody who fails Part C1 here. |
| `bankst` B1.1 *Inside the Bank* | Drills 1 and 4, against unit 4 (the anatomy of a payment message) — the fields of a message read aloud, field by field. |
| `bank` B1.2 *The File and the Transfer* | Drills 3, 4 and 5 at full length: amounts with currencies, BIC codes, value dates, and the check-back as part of the written confirmation. |
| `bankst` B2.1 *Risk, Rules and the Record* | Drill 3 only, and the §3 rule applied to the sector figures in unit 10. |
| `bank` B2.2 *The Counterparty and the Board* | Drill 5, with the figures of unit 4 (position, limit, day) — a limit said aloud to a dealer is the check-back under time pressure. |
| `bankst` C1.1 *The Bank and the System* | §3 as a writing rule rather than a speaking one: proportions instead of figures, denominators named, and the read-aloud lab retired except as a weekly two-minute opener. |

---

## 8. Score sheet

```
Cohort ..................................  Week ....  Date ........

                                   learner A        learner B
Drill 1  grouped digits  / 12      ........         ........
Drill 2  5/9, 15/50      / 20      ........         ........
Drill 3  amounts         / 6       ........         ........
Drill 4  BIC codes       / 4       ........         ........
Drill 5  check-back      / 4       ........         ........

Check-back used unprompted?          yes ☐ no ☐      yes ☐ no ☐
Currency said before the number?     yes ☐ no ☐      yes ☐ no ☐
Month said in words?                 yes ☐ no ☐      yes ☐ no ☐
Any amount wrong by a factor of 1000? ...............................

Trainer ..........................
```

The three yes-or-no lines matter more than the scores. A learner who scores
nine out of twelve with the check-back is safe at work; a learner who scores
twelve without it is not.

---

## 9. What the lab cannot do

It cannot be run from a recording, and this project produces no audio. The lab
is two people, a card and a room — which is why it survives in a branch between
shifts, where anything needing equipment does not. And it does not teach
listening to connected speech: the books do that, and a learner who hears every
digit on a lab card and nothing in listening 2 of a unit has a different problem
and needs the unit rather than the lab.
