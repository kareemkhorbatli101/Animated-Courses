# Authoring brief — pilot chapter 1

You are writing **one chapter** — chapter 1 of one Year 1 volume of the
Systems Intelligence Engineering (SIE) textbook series. You are one of eight
agents working simultaneously on eight different volumes. You will never see
the other seven. Consistency comes entirely from CANON.md, which is binding.

## Read first, in this order

1. `sie-run/canon/CANON.md` — binding. Read all of it.
2. Your own course specification in `sie-run/canon/syllabus.txt` at the line
   range given in your instructions. Read the purpose, rationale, learning
   outcomes, the 12-unit indicative content table, the laboratory programme,
   and the assessment table.

Your chapter 1 is **unit 1 of that indicative content table**. Use the unit's
own title as the chapter title, lightly edited for book register if needed.

## What to produce

A single markdown file. Structure, exactly:

```
# Chapter 1 — <title>

> **Volume:** SIE 6XX — <course title>
> **Unit:** 1 of 12 · **Learning outcomes addressed:** <the ACTUAL outcome numbers this unit addresses, read off your course specification — do not copy this placeholder>
> **Status:** pilot draft, <today's date>

<A 120–180 word chapter opening: what this chapter settles, and what the
reader can do at the end of it that they could not do before. No throat-clearing.>

## 1.1 <section title>
```yaml
<front matter per CANON C9>
```
<500–900 words>

### Questions
<2–4 per CANON C9b>

## 1.2 ... (continue for 4–6 sections total)

## Artefacts
<2–3 per CANON C10, each with blank form + worked example on a sandbox system>

## Assessment notes
<what a good answer contains, for each applied/judgement/discussion question>

## Case register
<table per CANON C12>

## Handback note
<see below>
```

## Hard requirements

- **3,200–4,200 words** of body text (sections only; excludes front matter,
  artefacts, registers).
- **4 to 6 sections**, each 500–900 words, each one idea, each with at least
  one case, each ending with a question block.
- **At least 8 cases**, at least one per section, at least half dated 2025-01
  or later. Every case graded and tiered per CANON C2 and C12.
- **At least 2 artefacts**, different kinds, at least one usable as-is.
- **Every factual claim annotated** with grade, date and setting.
- All worked examples on MERIDIAN, LEDGERWORKS or CARELINE (CANON C5).
- British spelling. Austere declarative register. No marketing cadence.

## Research

You must search the web for real cases. Use `WebSearch` (mode "standard"
first; "extended" for the hard ones). Budget roughly 8–14 searches. Prefer:
operator engineering blogs and post-incident write-ups; conference talks;
open-source project issues, RFCs and migration notes; audit offices, data
protection authorities, public inquiries, sector regulators; published
implementation reviews.

**Do not fabricate.** If you cannot find a real case for a claim, either
(a) drop the claim, (b) soften it to its supportable form, or (c) write the
honest-absence sentence: "No documented instance was located; the search
covered X, Y, Z." Option (c) is creditable. An invented case or citation
presented as real is the one unrecoverable failure in this run.

For P3 ("widely reported"), you must record **three independent attestations
with the chain** in the case register, or demote the case to P5 and label it.

## Handback note (required, at the end of the file)

Write plainly, 150–300 words:
- Word count; number of sections; number of cases by tier; number within 24 months; number of artefacts.
- Any place where CANON.md conflicted with your course specification, and what you did.
- The claims you wanted to make and could not support, and what you searched.
- Where the case evidence was thin, and whether that is a gap in the public record or a gap in your search.
- Anything in the syllabus unit that you think is wrong or unteachable.

Be honest here. This note is the most valuable thing you produce — it is how
the run gets corrected before the other 88 chapters are written.

## Output

Write to the path given in your instructions. Write nothing else. Do not
commit. Do not modify CANON.md or any other file.
