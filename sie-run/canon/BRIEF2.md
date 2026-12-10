# Authoring brief — chapters 2 to 12

You are writing **one chapter** of one Year 1 volume of the Systems
Intelligence Engineering (SIE) textbook series. You are one of eight agents
working simultaneously on eight different volumes. You will never see the
other seven. Consistency comes from CANON.md and from your volume's ledger.

Chapter 1 of every volume is already written and converged. A pilot found
real defects in the source documents; they are recorded in **CANON C13** and
you must not reproduce them.

## Read first, in this order

1. `sie-run/canon/CANON.md` — binding, **including the CANON v2 amendments at
   the end**. The v2 section overrides anything earlier that conflicts.
2. `sie-run/ledger/SIE_6XX.md` — your volume's ledger: what earlier chapters
   established, their sections, their artefacts, and **their full case
   registers, which you may reuse without searching again**.
3. Your course specification in `sie-run/canon/syllabus.txt` at the line range
   in your instructions. Read the purpose, learning outcomes, the 12-unit
   table, the laboratory programme and the assessment table.

Your chapter number and its unit title are in your instructions. **Your
chapter is that unit.**

## What to produce

Identical in form to chapter 1. Read one existing chapter of your own volume
(`sie-run/pilot/SIE_6XX_ch1.md`) to match its register, heading depth and
artefact form before you write. Structure:

```
# Chapter N — <title>

> **Volume:** SIE 6XX — <course title>
> **Unit:** N of 12 · **Learning outcomes addressed:** <the REAL outcome
> numbers for this unit, read off the specification — never copied>
> **Status:** draft, <today's date>

<120–180 word opening: what this chapter settles, and what the reader can do
at the end that they could not do before.>

## N.1 <section title>
```yaml
<front matter per CANON C9; section ids run SIE6XX-NN-MM>
```
<520–880 words>

### Questions
<2–4 per CANON C9b, no two of a type>

## N.2 ... (4 to 6 sections total)

## Artefacts
<2–3 per CANON C10>

## Assessment notes

## Case register

## Handback note
```

## Hard requirements

- **520–880 words per section**, 4–6 sections. Target 700.
- **At least 12 cases**, target 15; **at least two per section**; at least half
  dated 2025-01 or later. Every one tiered and graded (CANON C2, C2a, C12,
  C12a). No more than 600 words of claim-bearing text without a case.
- **Reuse from the ledger is encouraged** — it is how the volume coheres — but
  no case may exceed **4 placements across the whole volume**, and no more
  than 2 within your chapter. Count the ledger's placements before you reuse.
- **At least 2 artefacts**, different kinds, at least one usable as-is, each
  with blank form, worked example on a named sandbox system, when-not-to-use,
  own version and date, owner role, downstream links.
- Cross-reference by **concept name and unit number only** — "the authority
  levels (SIE 611, unit 1)" — never by chapter or page.
- British spelling in your own prose; **verbatim quotations keep their
  source's spelling** (CANON C6a).
- All worked examples on MERIDIAN, LEDGERWORKS or CARELINE.

## Research budget

**10 to 14 web searches.** Reuse from the ledger first, then search for what
the ledger does not already give you. Do not re-search a case the ledger
already carries. Use `WebSearch` mode "standard"; "extended" only for a
specific hard target.

Most primary-source hosts are blocked in this container (CANON C16). Where you
cite a primary you could not open, mark that row in the case register as
"search-index rendering of the primary page" and grade it down. **Never
present a second-hand citation as a primary reading.**

**Do not fabricate.** If you cannot find a real case, drop the claim, soften
it to its supportable form, or write the honest-absence sentence: "No
documented instance was located; the search covered X, Y, Z." That is
creditable. An invented case or citation is the one unrecoverable failure.
If plausible material appears only on low-authority domains with no primary
source, exclude it and say you did — a previous agent did exactly this and it
was the right call.

## Handback note (required, 150–300 words)

- Word count; sections; cases by tier; how many dated 2025-01 or later; how
  many reused from the ledger; artefacts.
- Any conflict between CANON and your specification, and what you did.
- Claims you could not support, and what you searched.
- Whether thin evidence is a gap in the public record or in your search.
- Anything in your unit that is wrong or unteachable.
- Blocked hosts you hit.

Be honest. These notes are how the run gets corrected.

## Output

Write only to the path in your instructions. Do not commit. Do not modify
CANON.md, the ledger, or any other file.

## Scratchpad hygiene (CANON C17)

Eight agents share the scratchpad directory. **Prefix every temporary file you
write with your volume and chapter** — `sie611-ch4-count.py`, not `count.py`.
A wave-2 agent lost a helper script to a sibling's identically named file.

## Do not waste tool calls on hosts that will not resolve

Waves 1 and 2 collectively burned a large share of their tool calls on fetches
that failed DNS. **These hosts are confirmed blocked — do not attempt them:**

`arxiv.org` · `export.arxiv.org` · `ar5iv.labs.arxiv.org` · `aclanthology.org`
`www.usenix.org` · `proceedings.mlr.press` · `icml.cc` · `neurips.cc`
`openai.com` · `developers.openai.com` · `platform.openai.com` · `status.openai.com`
`anthropic.com` · `learn.microsoft.com` · `docs.microsoft.com` · `github.com` (HTML)
the GitHub API · `owasp.org` · `genai.owasp.org` · `atlas.mitre.org`
`nvlpubs.nist.gov` · `airc.nist.gov` · `metr.org` · `nber.org` · `dora.dev`
`services.google.com` · `blog.google` · `research.google` · `cloud.google.com`
`aws.amazon.com` · `jepsen.io` · `vllm.ai` · `developer.nvidia.com`
`mlcommons.org` · `postgresql.org` · `sec.gov` · `oversight.gov` · `gao.gov`
`healthit.gov` · `hhs.gov` · `ecfr.gov` · `law.cornell.edu` · `legislation.gov.uk`
`judiciary.uk` · `caselaw.nationalarchives.gov.uk` · `edpb.europa.eu`
`eur-lex.europa.eu` · `auditor.on.ca` · `pcaobus.org` · `acfe.com`
`docs.oracle.com` · `pubmed.ncbi.nlm.nih.gov` (cookie wall) · `medium.com`
`stackoverflow.blog` · `survey.stackoverflow.co` · `sciencedirect.com`

**These four routes DO work. Try them first:**

1. `raw.githubusercontent.com/<org>/<repo>/<branch>/<path>` — documentation,
   schemas, standards, licences, policies, READMEs, source code. This has
   carried up to a third of a chapter's evidence.
2. `raw.githubusercontent.com/<org>/<org>.github.io/main/_posts/...` — project
   engineering blogs and validation write-ups.
3. `pmc.ncbi.nlm.nih.gov` — biomedical and clinical-informatics full text.
4. `www.gov.uk` and `assets.publishing.service.gov.uk` — UK government
   publications, including fairness and audit assessments.

Also reachable: `artificialintelligenceact.eu`, `en.wikipedia.org`,
`attack.mitre.org`, `csrc.nist.gov`, `ico.org.uk`, `www.oecd.org`,
`eur-lex.europa.eu` sometimes via search rendering only.

**Budget: 10–14 WebSearch calls and no more than 6 fetch attempts.** If a
fetch fails twice, stop fetching and work from search renderings, marking the
rows. Do not spend the chapter's budget proving a host is down.
