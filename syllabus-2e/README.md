# English Programme, Second Edition — Resume Pack

**For the Claude Code session that picks this up.** Read this file first, then
`RESUME.md`. Everything you need is in this folder; nothing outside it is
required.

## 1 · What this project is

Sixteen English-for-specific-purposes course series. Each is **six books**, each
book **ten units**, so **sixty units a series** and 960 units in all. A first
edition of these courses already exists and is being replaced, because its unit
topics were written from the inside with no external benchmark — the owner's
words were that the topics are "boring and vague".

The second edition inverts the method. **Every unit begins life as a named
communicative event that a working professional in that field actually faces,
together with the specific way it goes wrong.** The language of the unit is then
whatever that event demands. The event comes from field research, not from a
grammar list looking for a home.

### What is being produced right now

**Syllabus specifications, not the courses themselves.** One Word document per
series — roughly 170,000 words and 300 pages when a series is complete —
specifying every unit's content, language, task, assessment and visual plan.
The owner will review these and only then commission the books.

A unit specification says what the reading passages are *about* and what trap
each one hides. It does not contain the passages. It says what happens in each
dialogue and which turn does the damage. It does not write the lines. It
specifies every figure — code, type, pedagogical function, what it shows, the
job it does — and does not draw any of them.

**Do not start writing course content.** If asked to "build the books", that is
a separate phase that runs off these specifications.

### The sixteen series

| Code | Title | Levels |
|---|---|---|
| `med` | English for Doctors | A2.1 – B2.2 |
| `nur` | English for Nurses | A2.1 – B2.2 |
| `den` | English for Dentists | A2.1 – B2.2 |
| `pha` | English for Pharmacists | A2.1 – B2.2 |
| `hos` | English for Hospital Management | A2.1 – B2.2 |
| `cyb` | English for Cybersecurity | A2.1 – B2.2 |
| `ngo` | English for NGOs | A2.1 – B2.2 |
| `ogs` | English for the Oil and Gas Industries | A2.1 – B2.2 |
| `col` | English for College Students | A2.1 – B2.2 |
| `hsc` | English for High School Students | A2.1 – B2.2 |
| `dip` | English for Diplomats — Syria Edition | A2.1 – B2.2 |
| `intl` | English for Diplomats — International Edition | A2.1 – B2.2 |
| `comm` | English for Commercial Correspondence — Syria Edition | A2.1 – B2.2 |
| `cci` | English for Commercial Correspondence — International Edition | A2.1 – B2.2 |
| `mgmt` | English for Management with AI | **B1.1 – C1.2** |
| `mfa` | English for the Foreign Ministry with AI — Syria Edition | **B1.1 – C1.2** |

`dip`/`intl` and `comm`/`cci` are paired editions of the same subject. They must
stay genuinely distinct, not paraphrases of each other. `mgmt` and `mfa` run two
half-levels higher than the rest — do not give them A2 books.

## 2 · What is in this pack

```
README.md / README.docx   this orientation
RESUME.md                 exact instructions and prompts for continuing
STATE.md                  how far every series got, book by book
architecture/             the binding design documents (read before writing)
research/                 seventeen research briefs — the evidence base
syllabi/                  48 draft files, the work so far
tools/                    the docx build chain and the auditor
example/                  one finished series, built from this pack
```

`example/` holds **English for Pharmacists** assembled into Word: 210,000 words
and 641 pages. It is what a finished series looks like, and it is proof the
toolchain in `tools/` runs correctly from inside this pack. Open it before you
write anything.

### architecture/ — binding, read before writing anything

| File | What it governs |
|---|---|
| `ARCHITECTURE.md` | **The one to read.** All the parts below, concatenated. |
| `UNIT_TEMPLATE.md` | The exact 21-field shape of a unit specification. |
| `WORKED_EXAMPLE.md` | One unit written to standard. **Match this depth.** |
| `WRITER_BRIEF.md` | What writer A, B and C each produce. |
| `ARCH_01_frame.md` | The fourteen-part document, and what each part is for. |
| `ARCH_05_levels.md` | What a half-level means, and the per-book budgets. |
| `ARCH_06_unit.md` | The twelve-part unit and the complexity-lever sequence. |
| `ARCH_07_visual.md` | The visual system: five functions, the quota, the fifteen-figure inventory, the five-point test. |
| `ARCH_1011_assess.md` | Assessment and the record of achievement. |
| `ARCH_12_proof.md` | The twenty-eight audited quality factors. |
| `ARCH_13_production.md` | Production notes and risks. |
| `RESEARCH_SPEC.md` | The ten-section spec every research brief answers. |
| `OVERVIEW_head.md` | Front matter for the delivered package. |

### research/ — the evidence base

One brief per series, plus `00_FOUNDATIONS.md` on pedagogy. Each has ten
sections: benchmark courses, tests and certifications, competency frameworks, a
communicative-event inventory, genres, lexis, currency, where existing materials
fail, **sixty ordered unit-topic candidates**, and sources.

**§10 of every brief is a verification register** listing what the researcher
could not confirm. This matters more than anything else in the pack: web access
was heavily restricted and several publisher and regulator sites refused every
request. **Never assert anything §10 marks unverified as though it were
established.** Teach the practice; route the number to an appendix with a review
date.

### syllabi/ — the work so far

Three files per series: `<code>_A.md` (front matter + Books 1–2), `<code>_B.md`
(Books 3–4), `<code>_C.md` (Books 5–6 + the dating register). `assemble.py`
concatenates them in that order.

### tools/

| Tool | What it does |
|---|---|
| `mkref.py` | Builds `reference.docx`, the Word style sheet. |
| `assemble.py` | Turns one series' markdown into a finished .docx. |
| `audit.py` | Counts the quality factors from the text. Nothing is asserted. |
| `pack.py` | Builds every ready series, the overview, the research appendix, and zips the lot. |

## 3 · The rules a unit specification must satisfy

`audit.py` checks these mechanically. A unit that fails them is not finished.

1. An **Event(s) taught** line naming the communicative event.
2. **Three CEFR scales** — one reception/production/interaction, one mediation,
   one strategy or competence.
3. Exactly **8 productive and 6 receptive** lexical items, each marked **P** or
   **R**. No item may be taught as new twice in a series.
4. A `**Mediation.**` paragraph.
5. An AI-boundary box containing the words **WHAT THIS DOES NOT DO** — the point
   is to teach where the tool stops being trustworthy, not to praise it.
6. A `**Recycling.**` line, on the equal-long schedule (+1, +3, +6, +10 units).
   Expanding rehearsal is **not** established; do not use it.
7. A **figure table of 15–18 rows**, each stating the job that figure does.
8. An **exercise table of 24–36 rows** numbered `N.1`, `N.2` …, in which
   **every exercise names its planned visual.** This is an explicit requirement
   from the owner: every single exercise has a planned visual of high
   pedagogical value.

### The figure quota — read `ARCH_07_visual.md` before arguing with it

| Function | Target | Permitted |
|---|---|---|
| Organisational | 35% | 32–40% |
| Interpretational | 29% | 24–32% |
| Transformational | 18% | 14–20% |
| Representational | 18% | 14–22% |
| Decorational | 0% | none |

Two writers independently misread this chapter and declared a false deviation.
The chapter explains that the fifteen-figure inventory mandates three
transformational figures per unit, so the ~10% the prose-reading literature
suggests is arithmetically unreachable; the table above is the real rule. **If
you land inside these ranges you are compliant. Do not declare a deviation.**

## 4 · Hard-won lessons — do not rediscover these

- **Cost.** This work was stopped early because it was burning the owner's
  balance too fast. Forty-six writer agents ran at once. **Do not fan out that
  wide.** Ask before launching more than a few, and say what it will cost.
- **Author long files with Bash heredocs, appending in several calls.** Not the
  Write tool, and never one giant call.
- **Every "is this phrase present" check must run on unwrapped text.** The
  source is hard-wrapped at ~76 columns, so `WHAT THIS DOES NOT DO` is routinely
  split across a line break. The same fault silently truncated the vocabulary
  parser at the first newline for a while.
- **Do not cite research events by row number.** The inventories were rewritten;
  row numbers no longer resolve. Cite events by name.
- **`WebFetch` resolves DNS against a frozen list** and cannot see hosts added to
  the network allowlist mid-session. Use `curl`, which goes through the proxy.
- **The web-search budget is shared across every agent in a turn.** It runs out
  fast when several agents search at once.
- **Pandoc's TOC is a Word field.** It fills when opened in Word and shows empty
  in LibreOffice. That is expected, not a bug.
- There is a **content constraint** in the pharmacy brief, honoured throughout:
  no dose-abbreviation decoding anywhere. Timing and quantity are handled as
  verify-against-a-source and confirm-aloud.

## 5 · Standing editorial conventions

- British English throughout.
- Invented institutions, towns and companies only — no real organisation,
  product or brand in any unit body, so nothing dates and nothing needs
  clearing.
- AI tools are named **by type**, never by product, for the same reason.
- Every series invents its own world and a cast of eight per book, each
  character appearing in at least four of the ten units.
- Writer C ends the file with `## What would date this series` — a table of
  everything tied to a regulation, practice, technology or market condition that
  could change, with where it appears, why it could date, and the revision.
