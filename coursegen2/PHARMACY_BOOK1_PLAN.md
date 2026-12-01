# Pharmacy Book 1 Pair — Plan

The first pharmacy pair in the coursegen2 line, completing the catalogue
to dentist parity. Both books are already mapped in their series files;
this plan fixes the grammar ladder and authoring conventions.

| | Practitioner | Student |
|---|---|---|
| Package / code | `phar2` / `A21` | `phars` / `A22` |
| Title | *English for Pharmacists 2e* — **At the Counter** | *English for Pharmacy Students* — **The Medicine and the Dispensary** |
| CEFR | A2.1 — production bands (mean 8.5–12.5, cap 26, turn cap 12, reading 220–320, listening 180–260, A2 lexis ceiling) | A2.2 — reception bands (mean 12.0–16.5, cap 30, no turn cap, reading 450–650, listening 180–260, **B1 lexis ceiling**) |
| Cast | Rosa Almeida, Samir Haddad, Grace Mensah, Petra Horakova, Dr Anna Lindgren, Tomas Vidal — Millbrook Pharmacy | Lina Petrova, Marcus Oyelaran, Dr Sofia Ricci, Petra Horakova, Samir Haddad — Northgate School of Pharmacy |
| Delivery | sub-books `P1UNITS1-5` and `P1UNITS6-10`, student + teacher, A2-1 stem | same, A2-2 stem |

## Grammar ladder

| U | phar2 A2.1 — At the Counter | grammar | phars A2.2 — The Medicine and the Dispensary | grammar |
|---|---|---|---|---|
| 1 | Good Morning. This Is the Pharmacy. | be: I am, this is, it is open from … to | The Pharmacy, Part by Part | there is / there are + prepositions of place |
| 2 | Taking In a Prescription | polite requests: can I …?, could you …?, please | The Dose Forms, and How We Name Them | naming a class: is a …, is called, the plurals |
| 3 | What Is Written, and What Is Missing | there is / there are / there is no | The Prescription, Line by Line | each and every + has: each line has one job |
| 4 | The Three Questions at the Counter | questions with do / does / have you | The Label, and What Each Line Does | tells you + question word: when to take it, how much |
| 5 | Handing It Over, and Hearing It Back | imperatives + once/twice a day, with food | The Equipment on the Bench | purpose: is for + -ing, is used to |
| 6 | We Do Not Have It Today | the present simple negative + offers with can | The Instruction, in One Sentence | imperative word order + once daily, every four hours |
| 7 | Telephoning the Surgery | on the phone: could I …?, spelling, numbers | Storage: the Shelf, the Fridge and the Cabinet | must and must not + keep |
| 8 | The Label, and the Second Check | prepositions in instructions: with, before, after, at | Counting, Measuring and Checking | how much / how many + the units of measure |
| 9 | A Child’s Medicine, and the Parent at the Counter | possessive ’s, my / your / her, it is for + person | The Reference Shelf: Looking Something Up | alphabetical order: before, after, under + first/second |
| 10 | When You Cannot Supply Today | cannot and must, and the polite no | The Whole Dispensing, from Basket to Bag | the sequence in the present simple: first, then, next, finally |

Both u10s hand forward to their Book 2 (the week behind the counter; how
a medicine works). The student u10’s active first-person sequence is the
deliberate ladder into B1.1 u09’s process in the passive.

## Conventions carried over from the Book 2 pair

- Per-chapter loop: author u+t in both books → gates 0/0 → taudit clean
  → icon survey clean → commit+push per chapter. Builds only at the
  5-unit boundaries, delivered as sub-books.
- Teacher books carry all template keys in both kinds, including
  `cases_intro` and `marking` (the Book 2 lesson).
- No brand or product names; medicines by job or class; assistants and
  students explain and route, prescribers decide.
- Script turns written ≤12 words from the start in the practitioner
  book; listening always two speakers.
- No re-teaching: a term already a set term in the same package’s other
  book stays receptive here. phar2 A22 holds (among others): the order,
  the stock, the count, the fridge, to check, to sign, to report, the
  record, the register. phars B11 holds: the label, the form, the dose,
  the entry, the storage, to measure, to look up, the question, the
  answer. Book 1 teaches its own layer: the counter, the basket, the
  dose forms by name, the label’s lines, the bench equipment.
