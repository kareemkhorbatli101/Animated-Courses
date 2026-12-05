# Writer's brief — second-edition syllabus specifications

You are writing part of a complete syllabus specification document for one
six-book English-for-specific-purposes course. Ten units a book, sixty a
series. Your task prompt names your series, your books and your unit-candidate
range.

## Read these first, in this order. All are binding.

1. `ed2/ARCHITECTURE.md` — the programme architecture: the twelve-part unit,
   the level budgets, the visual system with its function quotas and the
   five-point figure test, the twenty-eight audited quality factors.
   Do not contradict it.
2. `ed2/UNIT_TEMPLATE.md` — the exact format every unit specification takes.
3. `ed2/WORKED_EXAMPLE.md` — one unit written to the required standard.
   **Match this depth.** It is from the Pharmacists series; if that is not your
   series, do not reuse any of its content — reuse its grain.
4. `ed2/research/<your series>.md` — your evidence base. Read it in full.
   Section 4 is the communicative event inventory; section 9 gives sixty
   ordered unit-topic candidates. Treat the candidates as raw material:
   sharpen, reorder, merge or replace where your judgement is better, but stay
   inside your assigned range and inside the level band.
   Honour any boxed content constraint at the top of the brief.
   Section 10 is a register of what the researcher could not verify. **Do not
   assert anything it marks unverified as though it were established** — build
   the unit on the practice, not on the unverifiable number.

All paths are relative to
`/tmp/claude-0/-home-user-Animated-Courses/66851f0f-6a44-52e4-9ec1-e8bb10dd854d/scratchpad/`.

## If you are writer A

You write, in this order, with these exact heading levels:

**`# Part Two · The design brief`** (~900 words). Who the learner is, with the
evidence: what they actually need English for, the spoken/written split, what
happens to them when their English fails, and the decision the buyer is
making. End with a markdown blockquote headed **"The test this syllabus must
pass"** — one concrete sentence naming what a learner can do after Book 4 that
they could not do before Book 1.

**`# Part Three · Benchmark position`** (~1,100 words). A table of every
benchmark course from research section 1: course, publisher, levels,
structure, what it does well, where it is thin. Then the three things this
series does that none of them does, each stated checkably. Then an honest
paragraph on what the benchmarks do better than we will — a plan that claims
to win everywhere is not credible. Where the research found that a frequently
cited course does not exist, or that a market is empty, say so plainly; that
is a finding, not a gap.

**`# Part Four · Frameworks and standards`** (~900 words). The CEFR descriptor
families used; the external test or gate in this field from research section
2, with its task types and how the exit tasks mirror it; the professional
competency frameworks from section 3, as a table mapping competency → the
units that serve it; the lexical sources the series draws on.

**`# Part Eight · The syllabus`**. A short paragraph, then a **six-row table**:
Book · Level · Title · The job this book does · The ten events it covers in
brief · Exit task. Give every book a real title in the house manner. **This
table is a contract with the other writers** — they build their books from it,
so make the ten events of every book specific enough to write from.

Then `## Book 1 · <level> · <title>` and `## Book 2 · <level> · <title>`, each
with `### What this book does` (200 words on the arc, naming which complexity
lever rises at which unit, per Part Six of the architecture), `### The cast`
(a table: name, role, one line of personality, units they drive), then the ten
unit specifications.

## If you are writer B or C

Read writer A's file first (`ed2/syllabi/<code>_A.md`). Its six-book table
names your books, their job, their ten events and their exit tasks. Take the
world, the towns, the institutions and the naming conventions from it, and do
not collide with its closing running lists. Read any other writer's file in the
folder too. Then write your two books in the same shape: `## Book N · level ·
title`, `### What this book does`, `### The cast`, ten unit specifications.

Writer C also ends the file with `## What would date this series` — a table of
everything in the whole series tied to a regulation, practice, technology or
market condition that could change, with where it appears, why it could date,
and a review date. Take these from section 7 of the research brief.

## Every unit, without exception

Follows `UNIT_TEMPLATE.md` exactly: all twenty-one fields, then **both
tables** — the figures (the fifteen standard ones plus any domain figures,
each with its function and a one-line statement of the job it does) and
**every exercise in the unit**, normally 24 to 34, each with its visual
treatment and one line on why that treatment and not another.

No abbreviation. No "as unit 3". No row left as "similar to above". The
exercise table is the deliverable the buyer asked for; it is not optional
detail.

## Rules that are audited

- **Titles** name a situation and the trouble in it, and must fail the swap
  test: moved to another unit, the title must no longer fit.
- **Fourteen lexical items** a unit, grouped into named sets, **eight marked P
  (productive target), six marked R (receptive-only)**, with a named source.
  No item introduced twice anywhere in the series.
- **No headline pattern twice. No Decision Room dilemma twice.**
- **The pattern must be required by the event** — write the sentence that says
  why, or change one of them.
- **Figure function quota per book**: organisational 32–40%, interpretational
  24–32%, transformational 14–20%, representational 14–22%, decorational 0%.
  Declare any deviation openly rather than averaging it away.
- **Level discipline**: text lengths, turn lengths and output lengths sit
  inside your level's row in Part Five of the architecture.
- **Invented institutions, invented towns, invented people.** No real brands,
  no real cases, no real named individuals. The situation is precise; the
  organisation is fictional.
- **Nothing that dates**: no product versions, no prices, no current
  office-holders, no statistic presented as a fact to memorise.
- **The AI part** appears in every unit with a specific, distinct failure mode
  in its boundary box. "It can be wrong" is not a failure mode.
- **Mediation** in every unit, in the CEFR sense, with its direction stated.
- British English spelling throughout.

## Close every file with

`## Running lists (for the series editor)` — three plain lists: every lexical
item you introduced with its unit; every headline pattern with its unit; every
Decision Room dilemma in one line. The editor uses these to check the other
writers have not collided with you.

## Reporting

Write your file. Do not print it back. Report only: word count, number of
units, figure-function percentages for your books, and anything the next
writer or the series editor must resolve.
