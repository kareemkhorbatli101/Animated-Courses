# Authoring crib: the unit dict, the gates, the figures

Everything in this file was read out of `gates2.py`, `figs2.py`, `build2.py`,
`make2.py` and `lbqa.py`, not remembered. If one of those files changes, this
file is wrong and the source is right. Read this before authoring a unit;
read it again before debugging a gate failure.

Written because the same facts kept being re-derived from scratch: the key
order of the unit dict, the shape of a case, which figure helper takes which
keyword, and why a gap that looks fine fails. Every rule below has cost at
least one failed gate run.

---

## 1. The engine at a glance

| Thing | Where |
|---|---|
| Unit files | `<pkg>/units/<CODE>/u01.py` … `u10.py`, each defining one `U = dict(...)` |
| Teacher files | `<pkg>/units/<CODE>/t01.py` … `t10.py` |
| Series constants | `<pkg>/series.py` — `CAST`, `CAST_LOOK`, `CAST_BY_CODE`, `DOMAIN`, `KIND` |
| Page renderer | `build2.py` (`unit()` walks the dict in part order) |
| Book assembler | `make2.py` (front matter, sources table, figure list, then the gates) |
| Figure helpers | `figs2.py` |
| Authoring gates | `gates2.py` |
| Line QA | `lbqa.py <line>` — `banking`, `dentist`, `pharmacy`, `life` |

Banking packages: `bank` (practitioner, `KIND='P'`, codes `A22 B12 B22`) and
`bankst` (student, `KIND='S'`, codes `B11 B21 C11`).

### The loop that works

```
python3 $SP/gate.py   <pkg> <CODE> 1,2,3        # authoring gates, one or many units
python3 $SP/lexadd.py <pkg> <CODE> 7            # triage above-band words into DOMAIN
python3 teacher2.py   <pkg> <CODE> [--units 7]  # teacher's book
python3 make2.py      <pkg> <CODE> --units 1,2,3
bash    fitbuild.sh   <pkg> <CODE> 1,2,3,4,5,6,7,8,9,10
python3 lbqa.py banking
bash    $SP/bankbook.sh <pkg> <CODE> <basestem> <prefix> <shortname>
```

`--units` takes a **comma list, not a count**. `$SP` is the scratchpad.

### Authoring mechanics that matter

- Write unit files with Bash heredocs (`cat > file`, then `cat >> file`), not
  the Write tool. After each append check it parses:
  `python3 -c "import ast,io; ast.parse(io.open(F,encoding='utf-8').read()+')')"`
  — the trailing `)` lets you parse a file that is not yet closed.
- Patch with a Python script that `assert s.count(old)==1` before writing.
  The assert fires before the file is opened for writing, so a failed patch
  changes nothing and the whole patch must be re-run.
- Continuation indent inside a `['Name', '…']` turn is **24 spaces**. A
  pattern written with 23 will not match. Diagnose with
  `print(repr(s[i-30:i+90]))` around the intended match.
- `s.index('review_intro=')` also matches inside `preview_intro=`. Anchor
  section splits with a newline: `s.index('\nreview_intro=')`.

---

## 2. The unit dict: 65 keys, in this order

`build2.unit()` reads them in part order, so keep the file in this order for
anyone reading it, even though Python does not care.

```
num level allow title strap threads can_do recycles prepares
warm warm_fig warm_fig_cap warm_fig_alt warm_fig2 warm_fig2_cap
preview_intro set set_fig set_fig_title set_fig_cap set_note
preview_task p1_ask p1_icons p1_recap
receptive p2_ask p2_recap
g_point g_source g_rule g_fig g_fig_cap
g_mnemonic_title g_mnemonic g_mnemonic_cap g_mnemonic_note g_tasks
p3_ask p3_icons p3_recap
vocab_tasks p4_ask p4_recap
listen_intro listening
read_intro reading
speaking writing
cases_intro cases
review_intro review
phrase_note phrases phrase_fig_title phrase_fig_cap
fluency
end_fig_title end_fig_steps end_fig_cap end_fig_note
p10_ask p10_recap
```

### Part map

| Part | Keys |
|---|---|
| warm-up | `warm`, two figures |
| 2 preview | `set` (8), `receptive` (10), `preview_task` |
| 3 vocabulary | `vocab_tasks` (5) |
| 4 grammar | `g_*`, `g_tasks` (4) |
| 5 listening | `listening` (3) |
| 7 reading | `reading` (3) |
| 6 speaking / 8 writing | `speaking` (3), `writing` (3) |
| 9 cases | `cases` (3) |
| 10 review | `review` (6) |
| close | `phrases`, `fluency`, end figure, `p10_recap` |

Closed-task labels the gates print: `2.1` preview_task · `3.n` vocab_tasks ·
`4.n` g_tasks · `5.na/b/c` listening pre/while/post · `7.nb/c` reading
while/post · `10.n` review (non-speaking, non-writing only).

---

## 3. Section shapes

### `set` — exactly 8 (gate allows 8–10)
```python
dict(term=…, pos='noun'|'verb', thread='domain'|'function',
     definition=…, example=…, collocation='x  ·  y', recycle=[8, 10])
```
Every item needs an `example`. A `definition` that merely repeats the term
fails (`_is_definition`). At A2 an abstract headword from `gates2.ABSTRACT`
fails.

### `receptive` — 10 (max 14)
```python
dict(term=…, definition=…, example=…)
```

### `preview_task` — one dict
`dict(kind='match', rubric=…, how=…, pairs=[[a, b], …])`

### `g_tasks` — 4 · `vocab_tasks` — 5
```python
dict(kind=…, rubric=…, how=…, example=…, pairs=[[stem, answer], …])
```
`example` is required or you get a *no worked example* warning. `how` is
optional but counts towards the demand regex, so it is a free lever.

### `listening` — 3, distinct `genre`
```python
dict(title=…, genre=…, speakers=['Name', 'Name'], what=…, point=…,
     conv_lines=[['L', …], ['R', …]], conv_note=…, conv_cap=…,
     fig=…, fig_cap=…,
     script=[['First', 'line'], …],
     pre=dict(rubric=…, how=…, items=[…]),
     **{'while': dict(kind='gap'|'short', rubric=…, example=…, pairs=[…]),
        'post':  dict(kind=…, rubric=…, example=…, pairs=[…])})
```
`while` is a Python keyword, hence the `**{…}`. `speakers` are first names in
the `script`; the full names go in `speakers` and must exist in `CAST_LOOK`.

### `reading` — 3, distinct `genre`
```python
dict(title=…, genre=…, source=…, source_tier='internal'|'A', point=…,
     fig=…, fig_cap=…, text=[para, …],
     pre=dict(rubric=…, how=…, items=[…]),
     **{'while': dict(…), 'post': dict(…)})
```
`source_tier='A'` without `source` fails.

### `speaking` — 3, distinct `genre`
```python
dict(title=…, genre=…, point=…, rubric=…, how=…, prompts=[…],
     model=[['Name', 'line'], …], fig=…, fig_cap=…, ask=…, checklist=[…])
```
`model` and `checklist` are both required.

### `writing` — 3, distinct `genre`
```python
dict(title=…, genre=…, point=…, rubric=…, how=…, prompts=[…],
     scaffold=[…], model=[para, …], fig=…, fig_cap=…, checklist=[…])
```
All four of `model`, `scaffold`, `checklist`, `rubric` are required.

### `cases` — 3
```python
dict(title=…, tier='B',
     who=['Name', 'Name'],            # 1 or 2 names, NOT (name, role) tuples
     point=…,
     situation=[para, para],          # 45–140 words total
     facts=[…],
     question=…,                      # the single framing question
     questions=[q1, q2, q3],          # exactly 3, none answerable yes/no
     how=…, ask=…,
     words=[…],                       # 4 or more
     icons=[…],                       # optional, for the fallback card figure
     language=[[heading, [line, line]], …])
```
The case's own `case_panel` figure is generated by `build2` from
`who`/`facts`/`question` — do **not** pass `fig` unless you also pass
`fig_cap2` for a second figure. The key is `situation`, not `setting`.
`tier='A'` requires `guidance=(label, claim, source)`.

### `review` — 6
Items 1–4 are closed drills, items 5–6 are speaking and writing:
```python
# closed
dict(title=…, skill='vocabulary'|'listening'|'reading'|'grammar',
     kind=…, rubric=…, how=…, example=…,
     bank=[…], bank_head=…, pics=[…], pairs=[…], fig=…, fig_cap=…)
# productive
dict(title=…, skill='speaking'|'writing', rubric=…, how=…,
     model=…, checklist=[…], fig=…, fig_cap=…)   # no `kind`
```
The `skill` set must include all four of reading, listening, speaking,
writing. **Every one of the six needs `fig` and `fig_cap`** — `build2`
indexes them directly, so a missing one is a `KeyError` in a forty-minute
fit build.

### `phrases` — grouped, 8–14 chunks in total
```python
phrases=[[heading, [chunk, chunk, chunk]], …]
```
Four groups of three or four is the shape that lands in band. The gate counts
`sum(len(chunks))` and wants 8–14.

### `fluency` — one dict, all seven keys required
```python
fluency=dict(title=…, rubric=…, how=…, point=…,
             content=[6 lines], words=[6+ terms], icons=[…], fig_title=…)
```
`words` needs 6 or more, and more than half should be terms from this unit's
own `set`/`receptive` or you get a warning.

---

## 4. The gates, and how to satisfy them

`gate.py` runs `check_unit`, `check_review`, `check_level`, `check_cases`,
`check_recaps`, `check_recycle`, plus variety, demand, fluency, own,
answerable and gap-chunks. Target is **zero failures and zero warnings**.

### Bands (`gates2.py` top)

| | practitioner (`P`) | student (`S`) |
|---|---|---|
| mean sentence length, B2.2 | 15.0–21.0 | 17.0–23.0 |
| mean sentence length, C1.1 | 18.0–25.0 | 18.0–26.0 |
| sentence cap, B2 / C1 | 44 / 52 | 46 / 54 |
| reading words, B2 / C1 | 450–650 / — | 900–1200 / 1100–1500 |
| listening script words, B2 / C1 | 400–600 | 550–800 |
| longest turn, B2 / C1 | 28 / 35 | not checked |

Mean sentence length is computed over readings + `preview_intro` +
`listen_intro` + `cases_intro` + every case `situation`. It is a **failure**,
not a warning. Over-cap sentences are a warning above 3% of all sentences.

The student series reads one band up: `LEX_UP = {A1→A2, A2→B1, B1→B2,
B2→C1, C1→C1}`, so a `bankst` C1.1 unit is lexically checked at C1.

### Lexis

`check_level` sweeps nearly every string a learner sees. A word above band
fails unless it is in `series.DOMAIN`, in this unit's `allow`, or taught here
(`set`, `receptive`, `phrases`).

- `allow` is the deliberate-challenge list: **under 8 single words**.
- `lexadd.py` appends everything else to the `# LEXADD` block at the end of
  `DOMAIN`. Run it, read what it added, and reword anything that should not
  be in the book.
- **Words with apostrophes cannot be added**: `author's`, `officers'`,
  `morning's`, `days'`, `search's`. `lexadd` reports them under *NOT added
  (reword these)*. Reword before gating: "on the figures available this
  morning", not "this morning's figures". Pre-scan with
  `grep -n "’s\b\|s’ " file`.

### `check_variety`
At least 4 distinct `kind`s across all closed tasks; none over 55%.
`KINDS = gap match short order odd sort tf choice`.

### `check_demand`
At most 60% remember-level; at least 3 closed tasks above apply-level.
`_demand` matches `(rubric + ' ' + how).lower()` against `DEMAND` **in
order**, first hit wins:

| level | trigger |
|---|---|
| create | `write a`, `design`, `invent`, `make up`, `compose`, `produce a` |
| evaluate | `is this`, `would you`, `should`, `decide`, `judge`, `argue`, `defend`, `yes or no`, `true or false`, `circle the one that does not` |
| analyse | **`why`**, `what is wrong`, `compare`, `difference`, `in the order`, `put … in order`, `sort`, `which … and which`, `what does … tell`, `correction` |
| apply | `use`, `write the sentence`, `say it`, `rewrite`, `make the`, `what would you say`, `what do you say`, `what do you do`, `write what` |
| understand | `match`, `what does … mean`, `explain`, `in your own words`, `choose`, `circle a` |
| else | remember |

**The lever**: putting the word *why* in a rubric moves a task from remember
to analyse. "Say which line of the recording settles it" is remember; "say
**why** that line of the recording settles it" is analyse. Writing post-task
rubrics that way from the start avoids the whole class of failure.

### `check_own`
At least 2 tasks after part 1 must match
`your own (practice|clinic|surgery|school|words|mouth)` or
`in your (practice|clinic|country|school|own)` or `your own patient`.
In the banking books "in your own words" and "in your own practice" are the
two that carry it.

### `check_answerable`
A `while` task's keyed answer must actually appear in the script or text
(50% of content words, matched on a five-letter stem). Therefore **`while`
tasks must be `gap` or `short`, never `choice`** — a keyed `'a'` or `'b'`
has no content words in the source. Put `choice` in `post` or in the review.

### `check_gap_chunks`
A `gap` may not blank one word out of a taught multi-word term unless the
rest of the term is in the sentence. You cannot blank *Owner* when *the
action owner* is taught, or *date* when *the target date* is taught.
Exempt: function words, and a word that is itself a taught term.

### `check_recycle`
A `10.x` review item may not reprint more than 25% of the stems of an
earlier **same-kind** task, and a review `speaking`/`writing` model may not
resemble a part 6 or part 8 model (ratio 0.80 / 0.85). Write the review from
fresh sentences; say so in its `how` ("None of these sentences appeared
earlier in the unit").

### `check_cases`
3 cases, distinct titles, `cases_intro` present, every required key present,
exactly 3 discussion questions, **none starting** `is are was were do does
did can could should would will has have must`, 4+ `words`, 1–2 people,
situation 45–140 words, non-empty `language`.

### `check_recaps`
`p1_recap` … `p10_recap` all present, and every listening, speaking,
reading, writing and case needs a `point`.

### Line QA (`lbqa.py banking`) — `gate_banking`
- **No real institutions**: Commercial Bank of Syria, Bemo, Byblos, QNB,
  Fransabank, Arab Bank, Cham Bank, Al Baraka, Syriatel, MTN Cash, Sham
  Cash, Visa, Mastercard, MoneyGram, Western Union, SWIFT, Oliver Wyman, …
  Invented banks only (Barada Bank, Nahr).
- **No priced rates**: a rate word with a figure within 60 characters dates
  the book. Percentages are fine where they are not a price.
- **No identifiers**: nothing IBAN-shaped (`XX00…`), no run of 12+ digits.
- **No evasion language in prescriptive content** (`cases`, `speaking`,
  `writing`, `review`, `fluency`, `phrases`, `g_*`, `set`, `can_do`,
  `end_fig_steps`): "avoid the check", "split the transfer", "under the
  limit", "work around", "bypass", "keep it off the…". In a reading or
  listening it is a warning — the passage must argue against it.
  A case that raises a doubt should name where the doubt goes (escalate,
  compliance, supervisor, refer, record).

### `gate_cast`
A speaker with no `CAST_LOOK` entry who appears in 3+ units is a **warning**
("drawn with the default appearance"); a one-off guest in 1–2 units is only a
note. `CAST_BY_CODE[code]` controls the cast page, so an outsider in
`CAST_LOOK` but not in `CAST_BY_CODE` is drawn consistently without
appearing on the cast page. This is how the B2.2 outsiders work:

```python
'Ms Varga', 'Ms Rihab Ajami', 'Mr Rateb Haddad', 'Mr Wasim Qabbani'
```

`CAST_LOOK` values: `skin='1'..'4'`, `hair`, `style`, and `tunic` from
`art2.TUNIC` — **only** `teal blue green plum sand grey`. Anything else is a
`KeyError`.

---

## 5. Figure helpers (`figs2.py`) — exact signatures

```python
set_plate(title, items, note=…)                 # items=[(term, gloss)]  NO cols
icon_cards(title, items, cols=4, note=None)     # items=[(label, icon)]  cols<=5
mini_table(title, header, rows, note=None, highlight=None, col_bold=(0,))
contrast(title, loose_t, loose, precise_t, precise, foot_l='', foot_r='')
step_sequence(title, steps, stop_points=None, note=None)
form_annotated(title, heading, fields, callouts=None, note=None)
part_recap(title, lines, icons=None, question=None, target_h=None,
           foot=…, cards=None)                  # NO note
phrase_box(title, groups, note=None)
morph_builder(title, rows, note=None)
exchange(title, left_name, left_lines, right_name, right_lines, note=None)
conversation(title, left, right, exchange_lines, note=None)
cast_cards(title, people, note=None)
grammar_mnemonic(title, cells, note=None)
case_panel(title, who, facts, question, note=None)
opinion_line(title, poles, marks, note=None)
instrument_plate(title, items, note=None)
```

Three that have each cost a crash:

- **`form_annotated`**: `fields` must be **2-tuples** `(label, value)`.
  Annotations go in `callouts=[(field_index, text)]`. A 3-tuple raises
  `ValueError: too many values to unpack (expected 2)` at `figs2.py:348`.
- **`set_plate`** takes no `cols` — it is always 2 columns.
- **`part_recap`** takes no `note` — the trailing line is `foot`.

`g_fig` is not a helper call but a **7-tuple** consumed by `F.contrast`:
`(title, left_title, [4 lines], right_title, [4 lines], foot_left, foot_right)`.

`g_mnemonic` is **4 × 4-tuple**: `(frame, gloss, example, icon)`.

### Icons actually used in the banking books
`person signcard balance door escalladder openform desk hand notepair tick
clock calendar speech attachment cross orgchart badge tellerwindow`

The full list is `figs2.ICON_NAMES` (about 150 names, most of them dental or
pharmacy). `F.pick_icon(term)` falls back to `speech`, and `build2` prefers a
case's own `icons` over a second generic speech bubble.

---

## 6. Pre-flight checklist

Run through this before the first `gate.py` call. Each line is a failure that
has actually happened.

- [ ] Listening genres distinct; reading, speaking, writing genres distinct.
- [ ] Every `while` task is `gap` or `short` — never `choice`.
- [ ] Every keyed `while` answer appears in the script or text.
- [ ] No gap blanks part of a taught multi-word term.
- [ ] *why* in the post-task rubrics, for demand balance.
- [ ] "in your own words" / "in your own practice" in at least 2 tasks after part 1.
- [ ] All six review items have `fig` **and** `fig_cap`.
- [ ] Review skills cover reading, listening, speaking, writing.
- [ ] Review stems and models are fresh, not reprints of 3.x / 4.x / 6.x / 8.x.
- [ ] Cases use `situation` (not `setting`), 3 questions, no yes/no openers, 1–2 people.
- [ ] `phrases` grouped, 8–14 chunks total.
- [ ] `fluency` has all seven keys and 6+ words.
- [ ] No apostrophised possessives anywhere (`grep -n "’s\b\|s’ "`).
- [ ] `allow` under 8 words.
- [ ] No real bank names, priced rates, IBANs or 12-digit runs.
- [ ] Every speaker name is in `CAST_LOOK`, with a tunic colour that exists.
- [ ] Readings and scripts inside their word bands (lengthen by adding a
      paragraph or 8–12 turns, then re-run `lexadd`).
