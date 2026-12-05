# How to resume

You have read `README.md` and `STATE.md`. This file is the operating manual.

## 0 · Set up, and check the toolchain works

```bash
cd <the folder this pack was unzipped into>
export PACK="$PWD"
python3 -c "import docx; print('python-docx', docx.__version__)"
pandoc --version | head -1
# if reference.docx is missing or you change the house style:
python3 tools/mkref.py tools/ref_base.docx tools/reference.docx
```

`assemble.py` and `pack.py` expect `syllabi/`, `research/`, `architecture/` and
`reference.docx` to sit beside them. Either run them from a directory laid out
that way, or set the paths at the top of each script to `$PACK`.

**Build what already exists, before writing a word.** It proves the chain works
and shows you what a finished document looks like:

```bash
python3 tools/audit.py pha          # the quality table, counted from the text
python3 tools/assemble.py pha       # one series -> .docx
python3 tools/pack.py               # every ready series + overview + zip
```

## 1 · Decide the order of work

Ask the owner before spending heavily. A reasonable order:

1. **Finish `pha`** — one unit, Book 4 unit 10. Cheapest meaningful completion
   and it gives you a fully finished exemplar.
2. **Finish Books 1–2** of the fifteen others, where 3–7 units are missing each.
3. **Books 3 and 5**, which are part-written.
4. **Books 4 and 6**, which are unwritten everywhere but `pha`.

Each series file is independent, so work can go series by series. Prefer
finishing one series completely over advancing sixteen a little: a complete
series is a deliverable, sixteen part-finished ones are not.

## 2 · Before appending to any file

```bash
tail -40 syllabi/<code>_B.md          # did it stop mid-unit?
grep -c '^### Unit' syllabi/<code>_B.md
grep -n '^## Book' syllabi/<code>_A.md
sed -n '/^# Part Eight/,/^## Book /p' syllabi/<code>_A.md   # the contract table
```

The contract table is binding. It fixes each book's title, its job, its ten
events and its exit task. Do not renegotiate it; the other books were written
against it.

Also read the `## Running lists` section at the end of any sibling file, so you
do not teach a lexical item or a grammar pattern that another book already
teaches as new.

## 3 · The prompt to give a writer agent

Substitute the bracketed parts. This is the prompt that produced the work in
`syllabi/`, with the corrections already folded in.

> You are **writer [B|C]** for the second-edition syllabus of **[TITLE]**
> (series code `[code]`).
>
> Read these in order, in full, before writing anything:
> 1. `architecture/WRITER_BRIEF.md` — your binding instructions. Follow the
>    section "If you are writer B or C".
> 2. `architecture/ARCHITECTURE.md` — the programme architecture. Do not
>    contradict it.
> 3. `architecture/UNIT_TEMPLATE.md` — the exact shape every unit takes.
> 4. `architecture/WORKED_EXAMPLE.md` — one unit written to the required
>    standard. **Match this depth.** It is from the Pharmacists series: reuse its
>    grain, never its content.
> 5. `research/[code].md` — your evidence base, in full. Your units come from
>    unit-topic candidates **[21–40 | 41–60]** in §9, sharpened, reordered or
>    replaced where your judgement is better. §10 is a register of what could
>    not be verified: do not assert anything it marks unverified as established.
> 6. `syllabi/[code]_A.md` — and every other `[code]_*.md` that exists.
>
> **Writer A's Part Eight six-book table is a contract.** It fixes your books'
> titles, their job, their ten events and their exit tasks. Take the world, the
> towns, the institutions, the cast naming conventions and the house manner from
> it. Read the `## Running lists` sections of the sibling files and do not
> collide with them.
>
> **You write Book [N] ([level]) and Book [M] ([level])**, in this shape:
> `## Book N · <level> · <title from the contract table>`, then
> `### What this book does` (~200 words on the arc, naming which complexity
> lever rises at which unit, per Part Six), then `### The cast` (a table), then
> ten `### Unit N · <title>` specifications.
>
> [For writer C only:] Then end the file with `## What would date this series` —
> the table the brief specifies.
>
> Append to `syllabi/[code]_[B|C].md`. **If the file already exists, read its
> last unit first and continue cleanly from there — do not overwrite it.**
> **Author with Bash heredocs, appending in several calls** — never one giant
> call, and never the Write tool.
>
> Every unit is checked by `tools/audit.py` and must carry: an **Event(s)
> taught** line; three named CEFR scales; exactly **8 productive and 6
> receptive** lexical items each marked **P** or **R**; a `**Mediation.**`
> paragraph; an AI-boundary box containing the words WHAT THIS DOES NOT DO; a
> `**Recycling.**` line; a figure table of 15–18 rows in which every row states
> the job that figure does; and an exercise table of 24–36 rows numbered `N.1`,
> `N.2` … in which **every exercise names its planned visual**.
>
> The figure quota is organisational 35%, interpretational 29%, transformational
> 18%, representational 18%, decorational 0%, with the ranges in Part Seven.
> Landing inside those ranges is compliance — **do not declare a deviation**.
>
> Do no web research; everything you need is in the research brief. Report back
> in under 200 words: units written, word count, and anything in the contract
> table you could not honour.

### Budget discipline

One writer costs roughly 300,000–400,000 tokens and produces about 20 units.
Sixteen complete series from scratch is of the order of forty writers. **The
previous session ran forty-six at once and the owner stopped it for cost.** Tell
the owner the expected cost before launching a batch, and keep batches small.

## 4 · Finishing a series

```bash
python3 tools/audit.py <code>        # must report no missing fields, no out-of-quota
python3 tools/assemble.py <code>     # builds the .docx
```

`assemble.py` splices the audit result into Part Twelve, lifts §10 of the
research brief into Part Fourteen as the sources-and-verification section, and
pulls `## What would date this series` out of writer C's file into Part
Thirteen. So the audit numbers in the finished document are counted from the
document, not claimed.

Check the result by eye at least once per series:

```bash
soffice --headless --convert-to pdf English_for_*.docx
pdftoppm -r 90 -png -f 1 -l 3 <name>.pdf page
```

## 5 · Delivering

`python3 tools/pack.py` builds every series that is ready, plus the programme
overview and a docx of all seventeen research briefs, and writes one zip. It
skips series that are not ready rather than shipping a stub.

If the owner wants a partial delivery, say plainly in the covering note how far
each series goes — `STATE.md` has the table.

## 6 · What this project is not

Do not write course content — reading passages, dialogue lines, exercise items —
and do not draw figures. Those belong to the build phase, which happens only
after the owner approves these specifications. If the owner asks for the books,
that is a new phase: the generator for the first edition lives in the
`coursegen/` tree of the main repository, not in this pack.
