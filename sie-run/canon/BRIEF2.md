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

## Hosts: verified by fetch, not by DNS and not by rumour

(Added v2.9i: `raw.githubusercontent.com/opensearch-project/documentation-website`,
`raw.githubusercontent.com/HL7/fhir/r4/source/search.html`,
`raw.githubusercontent.com/postgres/postgres/master/doc/src/sgml/` all REACHABLE.
Newly BLOCKED: `slsa.dev` 403, `www.alphaxiv.org` 403, `blogs.cisco.com`,
`colab.ws`, `ora.ox.ac.uk`, `www.anao.gov.au`, `www.gwern.net`.)

(Added v2.9d: `www.nist.gov/publications/...` REACHABLE — publisher abstract pages;
a document read only there is Grade B from the abstract, not A from the text.
`nvlpubs.nist.gov` remains dead. Newly BLOCKED: `status.claude.com` 403,
`intercom.help`, `prolangs.cs.vt.edu`, `techrep.csc.ncsu.edu`, `thieme-connect.com`.)

This list has now been wrong twice, in both directions, and the corrections
cost agents real budget. The reason is worth internalising: **DNS resolution is
not reachability.** Three hosts resolve and then refuse — one of them answers
HTTP 202 with a zero-byte body, which looks like success to a fetch tool and
yields nothing. Every entry below was checked with an actual HTTP request and
a byte count, not a name lookup.

**REACHABLE — fetch-verified, bytes returned:**

`raw.githubusercontent.com` · `huggingface.co` · `pmc.ncbi.nlm.nih.gov`
`www.gov.uk` · `artificialintelligenceact.eu` · `attack.mitre.org`
`anthropic.com` · `platform.claude.com` · `www.microsoft.com` · `csrc.nist.gov`
`ico.org.uk` · `cloud.google.com` · `www.oecd.org` · `en.wikipedia.org`

Read CANON C16h and C16i before spending a fetch: they carry the specific
paths that serve NIST SP 800-53, the PostgreSQL manual, FHIR R4 normative
text, Kubernetes and Terraform documentation, provider pricing and caching
terms, and threat-intelligence advisories — all of them primaries, on hosts
whose obvious paths do not work. Two traps live there: use the **bare**
identifier on `pmc.ncbi.nlm.nih.gov/articles/<id>/`, and check the `version:`
field of any data file you read.

**RESOLVES BUT SERVES NOTHING — do not spend a fetch:**

- **`eur-lex.europa.eu`** — HTTP 202, **zero bytes**, on the CELEX HTML, CELEX
  TXT and ELI endpoints alike, via WebFetch and via curl with a browser user
  agent. Two agents reported this independently and I overruled them on DNS
  evidence; they were right. For Regulation (EU) 2024/1689 use
  `artificialintelligenceact.eu/article/<n>/`, which serves the article text in
  full, and mark the row as a secondary rendering of a primary instrument.
- **`github.com`** — HTTP 403 on repository HTML. Go to
  `raw.githubusercontent.com` directly.
- **`www.cisa.gov`** — HTTP 403.

**BLOCKED — no DNS answer, do not attempt:**

`arxiv.org` · `aclanthology.org` · `www.usenix.org` · `proceedings.mlr.press`
`owasp.org` · `genai.owasp.org` · `atlas.mitre.org` · `nvlpubs.nist.gov`
`metr.org` · `nber.org` · `dora.dev` · `openai.com` · `learn.microsoft.com`
`jepsen.io` · `postgresql.org` · `docs.oracle.com` · `pcaobus.org`
`www.sec.gov` · `www.gao.gov` · `www.ecfr.gov` · `www.hhs.gov` · `oig.ssa.gov`
`www.law.cornell.edu` · `www.judiciary.uk` · `caselaw.nationalarchives.gov.uk`
`www.edpb.europa.eu` · `www.hl7.org` · `www.nao.org.uk`
`committees.parliament.uk` · `www.legislation.gov.uk`
`assets.publishing.service.gov.uk` · `pubmed.ncbi.nlm.nih.gov` (cookie wall)
`medium.com` · `sciencedirect.com` · `stackoverflow.blog`
`link.springer.com` · `philarchive.org` · `scholar.harvard.edu`
`www.fca.org.uk` · `engc.org.uk` · `idpc.org.mt` · `cse.hkust.edu.hk`

## The routes that reach primaries

1. **`raw.githubusercontent.com/<org>/<repo>/<branch>/<path>`** — specifications,
   schemas, standards, licences, advisory databases, data distributions, source
   code, READMEs, and vendor documentation published as a docs repository. The
   strongest route in the run: one chapter read eight primaries this way,
   another read the OpenSearch security plugin's document- and field-level
   security documentation from `opensearch-project/documentation-website`.
   Think about whose docs live in a public repo before you conclude a vendor
   primary is unreachable.
2. **`artificialintelligenceact.eu/article/<n>/`** — the AI Act article by
   article, in full. This is the EU law route. EUR-Lex is not available.
3. **`huggingface.co/papers/<arxiv-id>`** — preprint full text, **but only
   where a papers page exists.** Roughly half the identifiers tried have
   returned 404, and the route does not cover law-review or social-science
   preprints at all. Try it once; if it 404s, fall back to search and mark the
   row. Do not spend three fetches on it. Confirmed served: 2507.09089,
   2601.10258, 2005.04118, 1506.02629, 2606.11690, 2508.21038, 2410.13070,
   2603.06976, 2004.12832, 2104.08663, 2307.03172, 2502.05167.
   Confirmed 404: 2509.21051, 2601.09065, 2205.06537, 2602.03593, 2304.06205,
   2608.00150, 2109.05067, 2509.08514, 2607.13080, 2509.18101.
4. **`pmc.ncbi.nlm.nih.gov`** — biomedical and clinical-informatics full text.
   This has produced several of the run's best cases, including measured
   override rates and alert-burden syntheses that stand in for gaps the
   software literature has not filled.
5. **`www.gov.uk`** — UK government publications, including regulator working
   papers, appointment guidance for named statutory roles, and appraisal
   guidance. Use the `www.gov.uk` page itself; the assets host does not resolve.

**Budget: 10–14 WebSearch calls, no more than 6 fetch attempts.** If a fetch
fails twice, stop fetching and work from search renderings, marking the rows.
The best-sourced chapter in this run used seven searches and read eight
primaries: spend the budget reading, not searching.
