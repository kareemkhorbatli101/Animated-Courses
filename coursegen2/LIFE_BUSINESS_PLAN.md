# Everyday Life × Business Life — Series Plan (coursegen2 line)

Three pairs of books on the coursegen2 engine, mirroring the dental and
pharmacy pairs one for one: the same unit anatomy, the same gates, the
same teacher apparatus, the same sub-book delivery — but set in general
life and general work, in a **global, international context** (no
country-specific institutions, currencies, laws or place names; scenes
work in any large city on any continent).

## 1. What is being built

Two tracks, like practitioner/student in the professional pairs:

- **English for Everyday Life** — the "practitioner" seat: a person
  living their life in English. Production-weighted: short dialogues,
  spoken routines, counters, phones, neighbours.
- **English for Business Life** — the "student" seat: a person working
  in English. Reception-weighted at the top of each pair: longer
  readings, process texts, briefings/lectures, written tasks.

Three pairs, stepped exactly like the professional line (the life book
half a level below its business partner):

| Pair | Everyday Life book | CEFR | Business Life book | CEFR |
|---|---|---|---|---|
| 1 | *Streets, Shops and Small Talk* | A2.1 | *The Office, Day by Day* | A2.2 |
| 2 | *Home, Money and Plans* | A2.2 | *Orders, Deadlines and Reports* | B1.1 |
| 3 | *People, Problems and Stories* | B1.1 | *Clients, Projects and Decisions* | B1.2 |

Ten units per book; every unit the full coursegen2 anatomy (warm-up,
preview with 8 set terms + receptive plate + phrase box, vocabulary ×4,
grammar with mnemonic + contrast figure + tasks ×4, listening ×3 with
pre/while/post, speaking ×3, reading ×3, writing ×3, review ×5 across
the four skills, fluency task, three discussion cases, closing one-page
figure, per-part recaps). Full teacher volume per book (routes
60/90/180, sample answers for every open task, 3×3 case notes, marking
rubrics, glossaries with Arabic glossing, pronunciation notes, L1
traps, engagement games, defects log, transcripts, answer key).

Note: these are **new coursegen2 editions**, independent of the early
"English for Work" and "English for Life" six-book series built on the
first-generation engine; nothing is reused from those.

## 2. Engine mapping

| | Everyday track | Business track |
|---|---|---|
| Package | `evl` | `biz` |
| KIND | `'E'` — gated with the production bands (as `'P'`) | `'B'` — gated with the reception bands (as `'S'`) |
| Book codes | A21, A22, B11 | A22, B11, B12 |

Gate bands per level, copied from the proven professional settings:

- **A2.1** (evl A21): A2 lexis ceiling, mean sentence 8.5–12.5, cap 26,
  script turn cap 12 words, reading 220–320, listening 180–260.
- **A2.2 production** (evl A22): A2 ceiling, mean 10.0–14.0, cap 28,
  turn cap 14, reading 280–420, listening 180–260.
- **A2.2 reception** (biz A22): B1 ceiling, mean 12.0–16.5, cap 30, no
  turn cap, reading 450–650, listening 180–260, lecture genre allowed.
- **B1.1** (evl B11 production variant / biz B11 reception variant) and
  **B1.2** (biz B12): as in the Book-2 professional pairs, with one new
  band entry to add in `gates2` for B1.2 reception (B2 lexis ceiling,
  mean 13.0–18.0, cap 32, reading 500–700).

Engineering work before unit 1 (one task, like "package skeletons +
glyph family" in the pharmacy line):

1. Package skeletons `evl/` and `biz/` with `series.py` (KIND, DOMAIN
   whitelist, CAST, ICON_FOR seeded).
2. Gate-band entries for the two new KINDs at every level above,
   including the new B1.2 row; everything else in `gates2` (Bloom mix,
   answerability, recycle/review checks) applies unchanged.
3. Glyph additions to `figs2`: everyday family (house, bus, train,
   market, cup, key, umbrella, suitcase, parcel) and business family
   (desk, laptop, email, chart, meeting table, badge, invoice,
   folder) — drawn in the existing style, print-size text rule held.
4. Casts, globally diverse and track-specific, e.g. Everyday: Amal,
   Jonas Weber, Mei Chen, Tunde Okafor, Sofia Marchetti, Mrs Devi;
   Business: Ms Tanaka, Omar Haddad, Ingrid Olsen, Carlos Rivera,
   Priya Nair, Mr Mensah. No character shared with the professional
   series.

## 3. Pair 1 — A2.1 / A2.2

Shared world: one international city; the life book lives in it, the
business book works in it. Each unit pair shares a communicative
function (the alignment column that the records will later verify).

| Unit | Everyday A2.1 — *Streets, Shops and Small Talk* | Grammar | Business A2.2 — *The Office, Day by Day* | Grammar |
|---|---|---|---|---|
| 1 | Hello. I Am New Here. | the verb be: I am, this is, we are | The Office, Part by Part | there is / there are + prepositions of place |
| 2 | In the Shop | polite requests: can I have …?, could you …?, please | Jobs, Teams and What We Call Them | naming: is a …, is called, and the plurals |
| 3 | The Street and the Flat | there is, there are, there is no | The Email, Line by Line | each and every, with has: each line has a job |
| 4 | The Questions People Ask | questions with do, does and have you | The Calendar and the Deadline | time: at, on, from … until, by |
| 5 | Directions, and Doing Things Daily | imperatives + once, twice, every day | The Tools on the Desk | is for + -ing, and is used to + verb |
| 6 | When They Do Not Have It | we do not have, and offers with can | The Instruction in One Sentence | the imperative + what, how much, when (the SOP line) |
| 7 | On the Phone | I am calling about … / to ask …: saying why, first | Office Rules That Are Always True | the zero conditional: if + present, present |
| 8 | Times, Days and Being On Time | prepositions of time: at, on, in, before, after | The Order and the Invoice | the passive of process: it is checked, it is signed |
| 9 | Family, Friends and Whose It Is | possessive 's, my/your/their, for + person | Finding It in the System | defining relatives with where, which and that |
| 10 | Saying No Kindly, and Making a Plan | the two-part answer: I cannot … but I can … | The Whole Task, from Inbox to Done | time clauses with before, after, once and until |

## 4. Pair 2 — A2.2 / B1.1

Shared world: running a household / running a small department.

| Unit | Everyday A2.2 — *Home, Money and Plans* | Grammar | Business B1.1 — *Orders, Deadlines and Reports* | Grammar |
|---|---|---|---|---|
| 1 | The Week on One Page | time: at, on, from … until, by | What a Company Is Made Of | is made up of / consists of / is added so that |
| 2 | The Rules of the Building | must, must not, never, not until | How an Order Moves Through the Company | time clauses: once, as, until, by the time |
| 3 | Done, or Done Already? | past simple vs present perfect (errands) | When Two Deadlines Meet | conditionals: if + present / will; unless |
| 4 | Money, and Whether There Is Enough | some, any, much, many, enough, too few | The Price, and Why It Is Not a Guess | as … as, twice as, the more … the more |
| 5 | The Night the Heating Broke | past simple: was/were, went, did not | Reading a Contract Clause | relative clauses: that, which, who, where |
| 6 | What I Have To Do This Week | have to, need to, be allowed to | Comparing Two Offers | whereas/while; both … and, neither … nor |
| 7 | Habits, Good and Bad | adverbs of frequency, and their position | Why a Project Slips | because of, due to, as a result, so … that |
| 8 | Let Me Help You With That | I will, I can, let me — offers and promises | The Monthly Report | the passive: was measured, is tested |
| 9 | The Small Accident | past continuous + past simple, joined by when | A Process, Described | sequence linkers + time clauses, in the passive |
| 10 | The Week, Told Whole | summarising: first, then, finally | Answering a Short Written Question | state the point, support, explain, conclude |

## 5. Pair 3 — B1.1 / B1.2

Shared world: a life with other people in it / work that faces clients.

| Unit | Everyday B1.1 — *People, Problems and Stories* | Grammar | Business B1.2 — *Clients, Projects and Decisions* | Grammar |
|---|---|---|---|---|
| 1 | The People You Know | defining relative clauses for people and places | The Client's Words, Carried Whole | reported speech: said, told, asked |
| 2 | If the Plan Changes | first conditional; unless | If We Had More Time | second conditional for options and trade-offs |
| 3 | Two Cities, Compared | comparatives; as … as; the more … the more | Reading Between the Lines | deduction: must be, might be, cannot be |
| 4 | How Things Are Done Here | the present passive for customs and systems | Asking Without Demanding | would, could, might — hedged requests in negotiation |
| 5 | The Story of the Move | past perfect + narrative linkers | The Plan and Its Risks | future forms: will, going to, likely to |
| 6 | Saying What You Think | that-clauses: I think that …; agreeing, disagreeing | Although, However, Even So | concession and contrast across sentences |
| 7 | Why Things Happen | because of, due to, so … that | The Complaint, Answered in Writing | register shift: spoken apology → formal written reply |
| 8 | What You Should Do | should, could, might — advice and options | Getting Things Done by Others | have something done; get someone to do |
| 9 | What They Said | reported speech basics: said, told, asked | The Meeting, Summarised | non-defining relatives and apposition |
| 10 | A Problem, Solved and Told | sequencing + summary of a whole episode | The Decision Memo | argument: position, grounds, concession, close |

## 6. Content conventions (held 100%, adapted to the domain)

- **Global context**: no real brands, companies, banks, chains, laws or
  institutions; "the bank", "the landlord", "the city office", "the
  client". Money in round neutral units ("twenty"), never a named
  currency. Food, weather, transport and festivals chosen to read
  naturally on any continent. Names globally mixed, as in §2.
- **The boundary lines**, this line's equivalent of "the counter
  carries; the pharmacist weighs": *you can say no to the plan and yes
  to the person* · *the message belongs to the sender until it is
  confirmed back* · *a deadline is a promise with a date on it — resize
  it before it breaks, never after* · *disagree with the idea, never
  with the face*.
- **Safety-conscious framing** exactly as in the professional books: no
  live confrontation scenes (anger arrives pre-cooled, resolved by
  structure, not by winning); money trouble framed as planning, never
  as desperation; the complaint case is about mending, not blame; no
  medical, legal or financial advice content — those route to "ask the
  professional", recycling the professional line's referral habit.
- **Teacher apparatus unchanged**: the teacher template keys are
  engine-level (glossary with Arabic glossing, L1 traps, pronunciation,
  case notes, marking), so they stay; the *content* of every scene and
  example is globally set. If the Arabic glossing should be dropped or
  swapped for these two tracks, that is a one-line template decision to
  take before chapter 1 — say so and it comes out cleanly.

## 7. Quality bars (identical, no exceptions)

- `gates2` **0 failures / 0 warnings** per unit before commit (small
  cosmetic length warnings tolerated only when the run still prints
  ALL CHECKS PASS, as in the pharmacy line).
- `taudit` clean per teacher unit: every open task modelled, 8 terms
  glossed, 3×3 case notes, 8 pronunciation notes.
- Icon survey clean: no fallback glyphs, no unknown icon names; every
  set term and mnemonic in `ICON_FOR`.
- Every listening — lectures included — two speakers (the fit-pipeline
  rule learned on the pharmacy build).
- No set term re-taught by the next book up in its own track (checked
  against the ladder above at authoring time, as a hard rule this time,
  since all six books are planned together).
- Fit builds **ALL CHECKS PASS, 105/105 closing figures** per delivered
  half; images slimmed to 300 dpi.

## 8. Delivery and order of work

Per pair, the proven loop: author chapter by chapter (both books, unit
+ teacher, gate → taudit → icons → commit) · sub-book A build at unit 5
(`UNITS1-5`, 4 files, verified, fit state committed, delivered) ·
chapters 6–10 · sub-book B build (`UNITS6-10`, 4 files) · full-pair
regression gates · closing record (`LIFE_BUSINESS_PAIR<N>_RECORD.md`,
alignment table + build record) · zip into the final package. File
naming: `L1UNITS1-5_English_for_Everyday_Life_A2-1_print.docx`,
`B1UNITS1-5_English_for_Business_Life_A2-2_print.docx`, etc., with
`_TEACHER` twins — 8 files per pair, **24 print volumes** in all, three
records, three zips added to the package manifest.

Order: engineering task (skeletons, bands, glyphs, casts) → Pair 1 →
Pair 2 → Pair 3, lowest level first so each book can recycle downward
exactly as the professional line does. Long builds monitored on the
20-minute check cadence.

Estimated shape from the pharmacy pair's actuals: one chapter (two
units + two teacher books, gated clean) per working block; one pair ≈
the effort of Pharmacy Book 1; the whole line ≈ three times that, plus
one engineering block up front.
