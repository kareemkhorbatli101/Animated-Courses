# SIE Canon Pack — Pilot Edition (frozen)

This document is binding on every authoring agent. Where it conflicts with the
syllabus, this document wins and the conflict is recorded in the agent's
handback note. Do not restate this document inside a chapter; apply it.

---

## C1 — The determinism boundary (the field's signature framework)

The boundary is a **two-axis grid with six cells**, not four quadrants. Any text
saying "the four quadrants" is a defect; use the six-cell form.

**Axis 1 — computation mode:** deterministic | probabilistic
**Axis 2 — authority level:** read | propose | write

The six cells:

| | read | propose | write |
|---|---|---|---|
| **deterministic** | D-read: queries, reports, reconciliations | D-propose: rules-engine suggestions, validation flags | D-write: posted transactions, state changes |
| **probabilistic** | P-read: summarisation, classification, extraction over records | P-propose: drafted entries, suggested codings, ranked candidates | P-write: autonomous commitment to the system of record |

**Doctrine.** Probabilistic components are admissible in P-read and P-propose.
**P-write is the cell that requires separate justification** and, in records
carrying legal, financial or clinical consequence, is normally refused or
gated by a deterministic validator that can reject the write on its own
authority. The engineer's job is to place each function in a cell and to make
the placement defensible.

**Grade of the framework itself: C.** It is a proposal of this programme, not a
validated result, and must be labelled Grade C every time it is presented as a
framework. Its components (authority separation, segregation of duties,
validator gating) have independent Grade A/B support; the two-axis synthesis
does not.

---

## C2 — Evidence-grading protocol

Every claim of fact carries a grade, a date, and where relevant a setting.

- **Grade A** — binding legal or standards text; peer-reviewed or controlled measurement.
- **Grade B** — large structured survey; audited benchmark; an operator's own instrumented measurement published with method.
- **Grade C** — single non-peer-reviewed report; analyst forecast; preprint; vendor claim that discloses method.
- **Grade D** — secondary aggregation; marketing; hiring statistics; any claim of undisclosed method. **Grade D supports no assertion.** It may be cited only as an object of study ("the vendor claims X; the method is undisclosed").

**Annotation format**, inline, at the end of the sentence or clause it governs:

`[B, 2025, 400-bed hospital, US]` — grade, year the work happened, setting.
`[A, ISO/IEC 42001:2023 §6.1.2]` — for legal and standards text, the citation.
`[C, 2024, vendor-disclosed method]`

**Grade inflation is the defect to watch.** A Grade C forecast must never be
written as a statement of fact because the sentence reads better. Write "one
2024 report, method undisclosed, puts the figure near X [C]" and not "the
figure is X".

**Conflict note.** Where the source has a commercial interest in the finding,
append `, conflicted` to the annotation.

---

## C4 — Term bank (use these; do not coin alternatives)

- **Systems Intelligence Engineering (SIE)** — designing how AI is integrated into an organisation's existing systems of record, and building the deterministic parts of that solution with AI under the engineer's supervision.
- **System of record** — the authoritative store for a class of fact; the thing other systems reconcile to.
- **The determinism boundary** — the interface between probabilistic and deterministic computation within one system.
- **Authority level** — what a component may do to the record: read, propose, or write.
- **Validator** — a deterministic component with standing authority to reject a probabilistic output.
- **Approval latency** — elapsed time between a proposal entering a human queue and a decision leaving it.
- **Constraint inheritance** — see C11.
- **Retrofit** — integration into a system of record already in production.
- **Ground truth recovery** — establishing what the current encoded rules actually are, as distinct from what they are documented to be.
- **Permission-aware retrieval** — retrieval that applies the requesting principal's entitlements at query time rather than at ingestion time.
- **Confused deputy** — a component acting with its own authority on behalf of a principal who lacks that authority.
- **Bitemporal record** — a record carrying both valid time (when the fact was true) and transaction time (when the system learned it).

**Banned:** "Applied AI Integration" / "A2I2" (established elsewhere);
"AI-directed engineer" (ambiguous about who directs whom); "four quadrants";
"AI transformation"; "paradigm shift"; "revolutionise". Use British spelling
throughout (organisation, behaviour, programme, modelled, centre, licence as noun).

---

## C5 — The three sandbox systems (use these for all worked examples)

Every worked example, artefact specimen and exercise uses one of these. Do not
invent a fourth. Each is seeded with deliberately messy legacy data.

**1. MERIDIAN — school management system.** PostgreSQL. Tables: `students`
(nullable `preferred_name`, two legacy ID schemes), `enrolments`, `grades`
(mix of percentage and letter, a `legacy_scale` flag), `attendance`
(half-day granularity before 2019, period granularity after),
`guardians` (many-to-many, no primary-contact constraint until 2021),
`fee_ledger` (double-entry, with 4,000 historical unbalanced rows behind a
`reconciled` flag). Known defects: duplicate student records across the two ID
schemes; guardian relationships that contradict custody fields.

**2. LEDGERWORKS — small-business ERP.** PostgreSQL. Double-entry general
ledger (`journal_entries`, `journal_lines`, trial balance must net to zero),
AR/AP, inventory with weighted-average cost, period close with a `closed`
flag at period level. Known defects: three accounts whose names describe a
purpose different from their posting behaviour; a period-close routine that
can be bypassed by direct insert; inventory costs that go negative on
back-dated receipts.

**3. CARELINE — clinic system.** PostgreSQL plus an HL7 FHIR R4 façade
(`Patient`, `Appointment`, `Encounter`, `Observation`, `AuditEvent`,
`Provenance`). Known defects: FHIR façade exposes fields the underlying
schema does not constrain; `Observation` units inconsistent pre-2020;
appointment cancellations recorded by deletion before 2018, so historical
utilisation is unrecoverable from the live table.

---

## C6 — House style

- **Register:** austere, declarative, specific. No marketing cadence. No second-person exhortation. No rhetorical questions in body text. No "it is important to note". No em-dash-heavy drama; use them sparingly.
- **British spelling.** Oxford comma not used unless needed for sense.
- **Hedging must match grade.** Grade A/B: assert. Grade C: "one report puts", "a single documented instance". Grade D: name it as a claim, never as a fact.
- **Method in the chapter; numbers in the appendix.** Long tables go to an appendix reference, not the body.
- **Cross-references by concept name and unit number only** — never by chapter number or page. Write "the authority levels (SIE 611, unit 1)", never "see Chapter 4".
- **Honesty requirement.** Where the evidence does not exist, say so and say what was searched. "No documented instance of X was located; the search covered Y and Z" is a creditable sentence, not a failure.
- **No fabrication.** An invented case presented as real is a hard fail. A constructed example must be labelled: "constructed; composited from constraints documented in [cases]".
- Chapter length target for this pilot: **3,200–4,200 words** of body text excluding front matter and artefacts.

---

## C9 — Section schema (every section is one web page)

A chapter is **4 to 6 sections**. Each section is **500–900 words**, covers one
idea, carries **at least one case**, and ends with a question block.

Each section opens with machine-readable front matter in a fenced yaml block:

```yaml
id: SIE611-01-03
title: Why write is the cell that needs defending
reading_minutes: 7
with_questions: 12
prerequisites: [SIE611-01-02]
cases: [CASE-key-1 (P2), CASE-key-2 (F2)]
artefact: null
outcome: LO2
durability: durable | perishable-24m | perishable-12m
review_by: 2028-06
```

`durability` records whether the content is expected to hold. Tooling,
pricing and model-behaviour content is perishable and must carry a review date.

---

## C9b — The question block

Ends every section. **2 to 4 questions, never two of the same type.** Types:

- **applied** — do this on a named sandbox system.
- **judgement drill** — a decision under stated constraints with no clean answer.
- **discussion** — reserved for genuine disagreement in the field; do not use for settled matter.
- **case extension** — take a case in the section and change one variable.
- **diagnostic** — closed, auto-markable. Flag `print: drop`.
- **evidence drill** — grade a supplied claim, or find the missing grade.

Format:

```
### Questions

1. **(applied)** ...
2. **(judgement drill)** ...
3. **(evidence drill)** ...
```

Applied, judgement and discussion questions get an **assessment note** in the
instructor apparatus describing what a good answer contains, not a model
answer. Place these at the end of the chapter under `## Assessment notes`.

---

## C10 — Artefact specification

**Minimum 2 artefacts per chapter**, at least one usable without modification.
No chapter ships two of the same kind. The ten kinds: template/specimen;
decision table; checklist; measurement protocol; test or regression suite;
calculation model; rubric or scoring guide; interview or discovery guide;
failure catalogue; clause set.

Every artefact carries:
- a **blank form** and a **worked example on a named sandbox system**;
- a **when not to use this** note;
- its **own version and date**, independent of the volume;
- a **named owner role** (who in an organisation holds it);
- **links to downstream artefacts** it feeds.

Place artefacts at the end of the chapter under `## Artefacts`, each with a
stable key like `ART-611-01-A`.

---

## C11 — The constraint-inheritance spectrum

**This replaces the brownfield/greenfield binary.** It is a deliberate
departure from the master plan's "brownfield is the centre" convention, and
the reason is empirical: the binary does not survive contact with practice.

Six things can be inherited:

1. **Data model** — existing schema and its encoded assumptions.
2. **Encoded business rules** — logic living in code, triggers, reports and spreadsheets.
3. **Authority structure and segregation of duties** — who may approve what.
4. **Audit and retention obligations** — what must be provable, for how long.
5. **Operational continuity** — the system cannot stop.
6. **Integration surfaces** — what other systems already depend on.

A **pure greenfield inherits none of the six and barely exists inside a working
organisation.** A typical new build inherits four (3, 4, 5, 6) and differs
from a retrofit mainly in the schema.

**Boundary doctrine is taught as invariant across the spectrum.** What varies
is how ground truth is obtained: **recovered by archaeology** (retrofit) or
**derived and committed to in advance** (new build). The second is arguably
harder, because nothing contradicts you when you are wrong and the error
surfaces years later — but this comparison is carried as an **open empirical
question**, not asserted.

**Guard:** a chapter that drifts into product discovery, roadmaps, user
research or product-market fit is out of scope and will be returned.

---

## C12 — Case evidence (the hard condition)

**The trigger rule.** If a practitioner reading the sentence could reasonably
answer **"says who?"**, the sentence needs a case. Exempt, and excluded from
the density count: definitions, taxonomy, quoted legal or standards text,
arithmetic, and self-standing argument.

**Practice tiers** (evidence behind a recommendation):
- **P1** — measured deployment, method published. Grade B.
- **P2** — documented implementation, named organisation or named engineer. Grade B/C.
- **P3** — widely reported practice. Grade C. **Requires at least three independent attestations, each named and dated, with the chain recorded** — three sites quoting one original is one attestation, not three.
- **P4** — vendor or marketing claim. Grade D. Supports nothing; usable only as grading material.
- **P5** — constructed. Supports nothing. Must be labelled.

**Failure tiers:**
- **F1** — adjudicated or audited record. Grade A/B.
- **F2** — published post-incident account. Grade B/C.
- **F3** — widely reported incident. Grade C.

**Density, per chapter (pilot):** floor **8 cases**, target 10. No more than
**700 words of claim-bearing text without a case**. At least **one case per
section**. Reuse of the same case within a chapter: maximum 2 placements, and
they must be different aspects.

**Currency.** Current practice, tooling, cost and model behaviour: **within 24
months (i.e. 2025-01 or later), no exemption.** Patterns and architectures:
36 months or older is permitted only with a current instance alongside.
Structural invariants: no limit, but flag with one sentence on why age does
not weaken them. **At least half the chapter's cases within 24 months.**

**Three dates per case where available; the date the work happened governs.**
A 2026 write-up of a 2021 migration is a 2021 case.

**Case register.** Every chapter ends with `## Case register` — a table of
every case used: key, tier, grade, what happened, organisation or sector,
date the work happened, date published, source, and for P3/F3 the attestation
chain.

**Where to look:** operator engineering blogs and incident write-ups;
practitioner conference talks; open-source project records (issues, design
docs, migration notes, RFCs); published implementation reviews; sector and
implementer communities for incumbent ERP/SIS/clinical systems; and for
failures — national audit offices, data-protection authorities, public
inquiries and sector regulators.

**Known-hard areas, declared in advance:** SIE 607 (no peer-reviewed
permission-aware retrieval leakage measurement exists) and SIE 605
(measurement practice is mostly unpublished). In these, honest absence
reporting is expected and is not a failure.

---
---

# CANON v2 — amendments earned by the pilot

The pilot (chapter 1 of all eight volumes) is written and converged. These
amendments are binding on every chapter from chapter 2 onward and override
anything above that conflicts with them.

## C2a — Grading rules the pilot exposed as missing

**Preprints that report controlled measurement.** Grade A covers controlled
measurement; Grade C covers preprints. Much of the SIE 605 and SIE 617
evidence base is both. The rule: grade on the **strength of the method, not
the venue**. A preprint reporting a controlled experiment with a published
method, pre-registration or released data is **Grade B**. It becomes Grade A
only on peer review or independent replication. State the venue in the
annotation: `[B, 2025, preprint, controlled, n=16]`.

**A proof of concept is not an incidence rate.** A demonstrated exploit is
Grade A/B evidence that the vulnerability exists and says **nothing** about
how often it occurs. A vendor's disclosure of a flaw in its own product is
Grade A for existence and Grade D for prevalence. Never write a PoC as a
frequency.

**Author conflict is structural, not optional.** Where a study's authors are
employed by a vendor whose product is under test, or the trial ran inside that
vendor, the annotation carries `, conflicted` — regardless of venue or peer
review. This applies to Peng et al. (2302.06590) and Cui et al.
(Management Science), both of which the syllabus currently grades A
unqualified. Cui et al. also states it could not evaluate the quality of the
work produced; any use of its headline figure must say so, because the figure
is accepted volume, not conformance.

**Correlational findings defined by their outcome.** Where a survey's
"high performer" or "leader" category is defined partly by the outcome being
explained, say so in the sentence. Direction may be reported; causation may
not be implied.

## C6a — Style rulings

**Verbatim quotation keeps its source's spelling.** A direct quotation from a
Grade A or B source is reproduced exactly, American spellings included. The
British-spelling rule governs your own prose only.

**Learning outcomes are read off the specification.** Never copy the brief's
header example. Read the outcomes your unit actually addresses and name those.

## C12a — Case tiers added

The five practice tiers had no slot for three evidence types the volumes
actually rest on. Added:

- **M1 — published measurement of practice prevalence.** Structured survey,
  meta-analysis, pooled study or large-scale scanning study measuring what
  organisations do, as distinct from a single implementation. Grade B, or C
  where the method is undisclosed or the instrument vendor-commissioned.
- **M2 — modelling study or evidence synthesis.** A result derived from a
  stated model rather than observed. Grade B where assumptions are published
  and sensitivity tested; C otherwise. Never report a modelled figure as a
  measured one.
- **T1 — published contractual, licence or pricing terms.** Grade A as
  documentation of the terms as published on a stated date; Grade D for any
  performance, saving or suitability claim made alongside them.

**P1 is decoupled from Grade B.** P1 means measured deployment with published
method. An instrumented single-site or N=1 study with a published method is
P1 at Grade C, not a demotion to P2. Record n in the annotation.

## C12b — Density raised

The pilot's floor of 8 cases per chapter was too low: the mean delivered was
17, at chapter 1, which is the hardest chapter in every volume for case
evidence.

- **Floor: 12 cases per chapter. Target 15.**
- At least **two cases per section**.
- At least **half dated 2025-01 or later**, unchanged.
- No more than **600 words** of claim-bearing text without a case (was 700).
- Intra-chapter reuse of one case: maximum 2 placements, different aspects.
- **Intra-volume reuse: maximum 4 placements across the whole volume.** Check
  the volume ledger before using a case your volume has already used.

## C12c — Chapter length

The chapter band is derived from the section count, not fixed: **520–880 words
per section**. Four to six sections, so a chapter runs 2,080–5,280 words of
body text depending on how many sections it has. Target 700 words per section.

## C13 — Corrections register (binding)

The pilot found these in the source documents. **Do not reproduce any of them.**
If your unit's specification cites one, write the corrected form and record the
conflict in your handback note.

1. **McKinsey "55% v 20%" and "65% v 23%"** — not located in McKinsey's own
   text by either agent that searched. The surrounding facts are confirmed
   (n=1,993, 105 countries, published 2025-11-05, high performers ≈6%,
   "nearly three times as likely to have fundamentally redesigned individual
   workflows"). Write the direction, attribute the percentages as secondary
   `[C]`, and note that "high performer" is partly outcome-defined.
2. **"OWASP states that input and output filtering is not the control."**
   Not supportable from LLM06:2025. The text does name excessive
   functionality, permissions and autonomy as root causes, does distinguish
   excessive agency from insecure output handling, and does place logging,
   monitoring and rate limiting in a "will not prevent Excessive Agency, but
   can limit the level of damage caused" category — **but input and output
   sanitisation is item 8 of its preventive list.** Write the narrow form.
3. **DORA 2025 "throughput up, stability down"** and **"AI can make it easier
   to build the wrong thing faster."** DORA 2025 reports throughput
   *improved* year-on-year with instability as the counterweight; the quoted
   sentence belongs to earlier DORA material and was not confirmed in the 2025
   report. The amplifier finding, n≈5,000 and 90% adoption are confirmed. The
   "~30% report little or no trust" figure appears only in third-party
   reviews — cite as `[C, secondary]` or not at all. **SIE 617 unit 9 and
   SIE 601 unit 9 both depend on this: write the corrected framing.**
4. **Post Office Horizon.** The only published final-report volume (8 July
   2025) covers human impact and redress. **There is no inquiry finding on
   Horizon's technical mechanics** — discrepancy generation, remote access.
   The remaining volumes are delayed. Use Horizon **only** for the
   institutional-treatment point, and say that the technical volumes are
   unpublished. Attributing a system finding to the Inquiry is a hard fail.
5. **"FDE postings 8,137"** — no such figure found. The traced pair is 643
   (April 2025) → 5,330 (April 2026), Indeed, Grade D. Other figures in
   circulation (>1,000% growth Jan–Aug 2026; medians >$188,000, $173,816 at
   n≈1,000, $109,561) are Grade D and mutually unreconciled. Teach the
   disagreement; assert no figure.
6. **arXiv 2607.13239** (on-premises break-even ~309 queries/hour vision,
   617–2,684 text) — could not be located by identifier or content. **Do not
   cite it.** SIE 613's other cited preprints verified: 2509.18101 (54
   scenarios, break-even 0.3–3 months for small models) and 2607.13080
   (99.3% cache hit → $0.57/M effective; shared on-prem −40.1% TCO, dedicated
   +43.8%; external path consumed ~16.9× the tokens for the same work) —
   **2607.13080 is a single-developer N=1 case study and must be reported as
   one.**
7. **METR follow-up on withheld tasks (30–50%)** — still unlocated. Treat as
   an open item; do not cite.
8. **Regulation (EU) 2026/1744** — could not be verified against EUR-Lex.
   Secondary sources agree: OJ 24 July 2026, in force 27 July, Annex III
   high-risk duties moved to 2 December 2027, Annex I to 2 August 2028,
   Article 50 transparency applying since 2 August 2026. **Prefer citing
   Regulation (EU) 2024/1689 directly** — Articles 14(4)(d), 14(4)(e), 14(5)
   and 26(2) are verified. Article 14(5), requiring two natural persons to
   separately verify before action on an Annex III 1(a) output, is the
   strongest Grade A support in the corpus for dual control.

**Closed as a win:** the Anthropic skill-formation trial is no longer an open
item. Primary obtained: 52 mostly junior engineers, Trio, quiz 50% vs 67%,
Cohen's d 0.738, p = 0.01, time difference not significant (p = 0.391),
sidebar assistant not agentic. **SIE 617 unit 10 is written from this.**

## C14 — Known-hard areas (three, not two)

Declared in advance. In these, honest absence reporting is expected and is not
a failure.

1. **SIE 607** — no peer-reviewed permission-aware retrieval leakage
   measurement exists, and no leakage rate of any kind.
2. **SIE 605** — measurement practice is mostly unpublished. In particular no
   measurement of run-to-run agreement on a hosted commercial endpoint under
   controlled varied load exists.
3. **Engagement-level accounts of AI retrofits into named incumbent systems.**
   No post-incident account of an AI retrofit into a named incumbent ERP, SIS
   or clinical system was located; nor any published measured deployment of
   propose-then-commit with a deterministic validator in a production ERP or
   clinical system. These engagements sit under commercial confidentiality.
   **The usable case base is therefore (a) regulator and audit accounts of
   non-AI records systems, and (b) operator and press accounts of
   consumer-facing or developer-facing agents.** Any chapter whose argument
   assumes reference-architecture case material exists must instead say what
   evidence is missing and what would close it.

Two further declared gaps: **no time-motion or logged-timing study of approver
minutes per AI-generated proposal**, and **no case in which a bitemporal
design was tested in an adjudicated dispute and held** — the record keeps the
failures and not the successes.

## C15 — The open empirical question stands

SIE 611 unit 11 is titled "Greenfield as a limiting case" and its
specification frames new-build work as "harder, not easier". **CANON C11
carries that comparison as an open empirical question and C11 wins.** Teach
the inheritance spectrum, teach that ground truth is recovered by archaeology
in a retrofit and derived and committed to in advance in a new build, and
present the question of which is harder as unresolved, with the argument on
each side. Do not assert it.

## C16 — Container limits

The environment's network policy blocks most primary legal, standards and
engineering sources. Web search works. Where you cite a primary you could not
open, say so in the case register for that row — "search-index rendering of
the primary page" — and grade it down accordingly. **Never present a
second-hand citation as a primary reading.** Do not propose environment
changes; report blocked hosts in your handback note.

---

# CANON v2.1 — rulings from wave 1 (chapter 2)

## C16a — A reachable route to open-source primaries

**`raw.githubusercontent.com` resolves in this container even though
`github.com` HTML and the GitHub API do not.** Wave 1 used it to read as true
primaries: the Open Data Contract Standard's canonical JSON Schema, a
vendor's data-contract template, an SPDX licence text, and the Kubernetes
project's API change policy.

**Try raw file hosting before you accept a search-index rendering.** Any
standard, schema, licence, policy or specification kept in a public
repository is probably reachable this way. Raw paths for other mirrors
(`raw.githack.com`, a project's own `raw` endpoints) are worth one attempt
each. A primary you actually read is graded on its merits; one you could not
open is graded down and marked. This single route is the cheapest quality
improvement available to the run.

## C12d — One source document is one case

A case is the **underlying documented thing**, not the register key. Where one
report, standard, judgment or incident is cited for several distinct aspects,
those are **placements of one case**, however many keys they carry. Splitting
a single document across two keys to clear the density floor is a hard fail on
the same footing as an unlabelled constructed case.

Distinct keys are correct only where the underlying evidence differs — a
project's published schema and the same project's incident post-mortem are two
cases. Its schema and its deprecation notices are one.

## C12e — Re-tiering a ledger case is correct

Where an earlier chapter tiered a case under the pre-v2 tiers and C12a now
offers a better fit (M1, M2, T1, or P1 at a grade other than B), **re-tier it
and record the change in your register row**. Ledger tiers are not frozen.
Do not silently differ from the ledger: say "re-tiered from P2 under C12a".

## C13.9 — A ninth correction

**"Why filtering fails as a primary control"** (SIE 615 unit 2 indicative
content, and any volume carrying similar phrasing) invites exactly the claim
C13.2 forbids. The supportable form is **"what filtering can and cannot be
relied on to do"**. The strong, citable finding is that adaptive attacks
defeat published defences that originally reported near-zero attack success —
which supports architectural containment over filtering without overstating
what any standards body says.

## C13.10 — SIE 605 unit 9's premise needs rewriting

Three claims in the Arabic evaluation evidence base do not survive checking,
and unit 9 rests on them:

1. **"Large closed models outperform Arabic-centric models by sizable
   margins"** is the October 2025 Arabic survey's *characterisation* of
   BALSAM, not a published BALSAM finding. Secondary, Grade C.
2. **"Clear dialect gaps, pronounced in Egyptian Arabic"** (AraDiCE) could not
   be verified, and the only dialect comparison retrieved runs the other way,
   naming Gulf generation as easier for resembling MSA. Unverified.
3. **"No code-switching evaluation, no education-domain coverage"** could not
   be confirmed; the survey's retrieved taxonomy mentions domain coverage the
   claim denies, and at least one multilingual code-mixed benchmark includes
   MSA and Egyptian Arabic. **The supportable form is "sparse and
   surface-level", not "absent".**

Verified and usable from BALSAM: 78 tasks, 14 categories, 52,000 examples
(37,000 test / 15,000 dev), hidden test sets, and the methodological finding
that an LLM judge correlates with human judgement on its tasks while BLEU,
ROUGE and BERTScore do not — which bears directly on unit 7.

## C2b — The doctrine/practice split is a twice-attested defect

Both SIE 603 chapters have now independently flagged that the specification's
"Grade A as settled engineering and accounting doctrine" line licenses
practice claims at Grade A. **Treat it as corrected:** definitions, taxonomies
and impossibility results are Grade A; any claim about what organisations do
with them needs M1, M2 or P-tier evidence, and where none exists the
honest-absence sentence is the answer. Wave 1 searched for a measurement of
isolation levels in the field and found none.

## C9c — Handback note band relaxed

**150–350 words.** Two wave-1 agents went slightly over rather than drop a
required item; keeping the items is correct. Do not pad to reach the band.

## A note on what wave 1 did well, to be matched

- A tally of detected instances **is not a rate** — it has no denominator. One
  agent made this the worked lesson of a section.
- Four outlets reporting one database is **one attestation, not four.** Record
  the chain, not the count.
- Where circulating figures disagree, **teach the disagreement** and assert no
  figure.
- Where a current source misattributes a well-known figure to the wrong body,
  say so — students will arrive with the wrong provenance.
- Material that appears only on low-authority domains with no primary gets
  **excluded and the exclusion stated**, even when it would have strengthened
  the section.

---

# CANON v2.2 — rulings from wave 2

## C2c — The venue rule cascades, and that is correct

Applying C2a consistently moves three widely cited results from Grade A to
**Grade B**: the METR RCT (2507.09089), Peng et al. (2302.06590) and the
Anthropic skill-formation trial (2601.20245). All three are preprints
reporting controlled measurement; none is peer-reviewed. The syllabus, the
chapter-1 registers and the ledgers carry all three at Grade A.

**Re-grade them to B and mark the row "re-graded from A under C2a".** Do not
quietly differ from the ledger, and do not leave them at A because an earlier
chapter did. Cui et al. stays Grade A (peer-reviewed, *Management Science*)
with `, conflicted`. Pearce et al. stays A.

The protocol applies to the programme's own evidence base or it is decoration.

## C13.3 (revised) — DORA 2025, more precisely

The earlier wording said the "~30% report little or no trust" figure appears
only in third-party reviews. **That is too strong.** It also appears in the
publisher's own announcement and in renderings of the report's executive
summary. Carry it as `[C, publisher-secondary]`, and note that **the
breakdowns disagree as they circulate** (23/7 against 30/5, with a 49%
"somewhat" in one rendering). Assert no breakdown.

Also: the widely reproduced **−1.5% throughput / −7.2% stability** pair
belongs to the **previous edition**, not 2025. Exclude it and state the
exclusion. The 2025 figures that hold: nearly 5,000 respondents, fielded
13 June–21 July 2025, ~90% adoption, throughput improved year-on-year with
instability as the counterweight, amplifier framing reported as
correlational. The "build the wrong thing faster" sentence is consultancy and
vendor commentary, not report text.

## C12f — Placement ceilings are now live

Wave 2 exhausted two cases in SIE 617: **`CASE-microsoft-field` (Cui et al.)
and `CASE-copilot-rct` (Peng et al.) are at four placements and may not be
cited again anywhere in that volume.** Later chapters needing productivity
evidence use the 2026 pre-registered meta-analysis (arXiv 2605.04779:
10,115 records screened, 23 studies, 27 effect sizes, productivity Hedges'
g 0.33, 95% CI 0.09–0.58, p = 0.008, **I² = 99%**, no significant learning
effect) and the 2026 systematic review (arXiv 2611.21632: **187 distinct
productivity markers**, roughly five per study, positive results concentrated
in perceived and tendency-based findings).

The I² of 99% is the quantified form of the heterogeneity argument and is
better teaching material than any single trial.

**Read your ledger's placement notes before reusing a case.** A back-reference
in prose to a case cited elsewhere is not a placement; a sentence the case
supports is.

## C12g — A credibility test worth reusing

Wave 2 found that a vendor's own engineering blog post **was edited to remove
a claim it could not confirm as significant**. That is strong evidence the
publisher applies a standard to itself, and it is the right question to ask of
any interested source: **look for the number that is bad for the publisher.**
A source that reports only favourable findings has not been shown to be
dishonest, but it has not been shown to be careful either.

## C17 — Scratchpad hygiene

Agents in a wave share `/tmp/claude-0/s/523762154307/scratchpad` and a wave-2
agent had a helper script **overwritten mid-task by a sibling**. Any temporary
file you write must carry a unique name — prefix it with your volume and
chapter, e.g. `sie611-ch4-count.py`. Never write a scratch file under a
generic name.

## C16b — A second route to primaries: project blogs live in repositories

Wave 2 found that **a project's blog posts are kept in its `github.io`
repository under `_posts/`**, and read a serving project's FP8 validation post
as a primary that way even though the project's own domain does not resolve.

So the routes to try, in order, before accepting a search-index rendering:

1. `raw.githubusercontent.com/<org>/<repo>/<branch>/<path>` — documentation,
   schemas, standards, licences, policies, READMEs.
2. `raw.githubusercontent.com/<org>/<org>.github.io/main/_posts/...` — the
   project's blog, including engineering and validation write-ups.
3. A project's docs directory in its main repository, which is usually where
   the published documentation site is generated from.

That post is wave 2's best single find and shows why this matters: on one
configuration, 128k needle-in-a-haystack accuracy fell from **91% to 13%**,
traced to accumulation precision in the accelerator's 8-bit tensor cores
rather than to the cache format, and recovered to 89% once fixed — while
aggregate reasoning scores moved one to two points. Same configuration, both
results. No search extract would have given that.

## C13.11 — Provisional: three unverified recovery figures

SIE 613's specification carries three quantisation recovery percentages
(99.75%, 99.36%, 96.88%, attributed to arXiv 2411.02355 / ACL 2025). Wave 2
**could not verify any of them** — `arxiv.org` and `aclanthology.org` are both
unreachable — and search renderings support only the weaker "FP8 effectively
lossless" and "INT8 roughly 1–3% degradation". The paper's authors are
employed by an organisation that publishes the checkpoints, the compression
library and a commercial serving distribution: **conflicted, structurally.**

Carry the figures only as specification-sourced and unverified. If a later
wave also fails to verify them, they become a full corrections-register item.

## C12h — Teach a live disagreement as a disagreement

Where two credible sources contradict each other and neither settles it, say
so and name the reason. Wave 2's example: one 2026 preprint reports rare-word
definition accuracy falling 47.3% under quantisation while common words are
unchanged; a 2025 preprint finds a milder long-tail impact. **They define
"tail" differently.** That is the teachable content — not a direction picked
from the two.

## C16c — A third route: PubMed Central serves full text

`pmc.ncbi.nlm.nih.gov` resolves and serves **full text**. Wave 2 read a
peer-reviewed JAMA Network Open study directly there. For anything
biomedical, clinical or health-informatics — which CARELINE material and the
approval-latency literature both need — try PMC before accepting a search
extract. `pubmed.ncbi.nlm.nih.gov` serves a cookie wall; PMC does not.

Routes to primaries, consolidated: `raw.githubusercontent.com` for anything in
a public repository (C16a), the same host's `<org>.github.io/main/_posts/`
path for project blogs (C16b), and `pmc.ncbi.nlm.nih.gov` for biomedical
literature (C16c).

## C2c (note) — The re-grade must be back-propagated

Two wave-2 agents independently found the same inconsistency: C2a makes the
METR trial, Peng et al. and the Anthropic skill-formation trial Grade **B**,
but chapters already written in SIE 605 and SIE 617 carry them at **A**. Both
agents re-graded in their own chapters and flagged it rather than inherit the
inflation.

**This is a known defect in the corpus, recorded for the return cycle.** Rows
citing those three results in SIE 605 chapters 1–2 and SIE 617 chapters 1–2
must be re-graded to B with "re-graded from A under C2a" before print. Later
chapters: grade them B and do not inherit A from the ledger.

That two independent agents caught the programme inflating its own evidence,
in the volume that teaches against inflation, is the protocol working.

---

# CANON v2.3 — two tier rulings

## C12i — Tier S1: binding standard, statute or regulation

C12a left no tier for the case where **a standard or legal text is itself the
evidence**, as distinct from being quoted in passing. Wave 2 registered an
auditing standard as T1 "with the stretch stated". T1 is for published
commercial terms; this is different.

- **S1 — binding standard, statute, regulation or regulator's published
  guidance.** Grade **A** for the text as published on a stated date, cited to
  the clause. It supports a claim about **what is required**, never about what
  is done. A regulator's guidance is S1 for its own content and says nothing
  about compliance rates.

Quoted legal and standards text remains **exempt from the density count**
(C12) — a chapter cannot reach its case floor on statute alone. But an S1 row
belongs in the register, with its clause, so a reader can check it.

## C12j — A tier is not a grade cap

C2a promotes peer-reviewed work to Grade A; C12a described M2 (modelling
study, evidence synthesis) as "Grade B where assumptions are published and
sensitivity tested; C otherwise". Those collide for a peer-reviewed paper
reporting modelled results, and wave 2 resolved it by taking M2 at B and
saying so.

**The ruling: the tier says what kind of evidence it is; the grade says how
strong the method is. Neither caps the other.** A peer-reviewed modelling
paper is **M2 at Grade A** — Grade A for what the model establishes, and still
evidence about a model rather than about the world. The tier is what stops a
reader mistaking the one for the other, so no grade cap is needed and the
earlier wording is withdrawn.

The same holds throughout: M1 at Grade A for a peer-reviewed meta-analysis,
P1 at Grade C for an instrumented N=1 with a published method (already in
C12a), T1 at Grade A for terms as published.

## C16d — A fourth route: government publishing

`www.gov.uk` and `assets.publishing.service.gov.uk` serve full primary text.
Wave 2 read a department's July 2025 fairness assessment there — stratified
disparities with 95% confidence intervals, a four-fifths-rule test, a
randomised control comparison, **and a published statement of which protected
characteristics could not be measured and why**. That last part is a model of
the honesty this programme asks for, and it is worth teaching as such wherever
fairness measurement comes up.

Consolidated routes to primaries: `raw.githubusercontent.com` (C16a),
`<org>.github.io/main/_posts/` on the same host (C16b),
`pmc.ncbi.nlm.nih.gov` (C16c), `www.gov.uk` and
`assets.publishing.service.gov.uk` (C16d). Try these before accepting a
search-index rendering.

## C12f (note) — Exhausted in SIE 605

`CASE-4o-sycophancy` is at **four of four placements** and may not be cited
again anywhere in SIE 605. Units 6 and 7 both wanted it; they need their own
evidence.

## C12k — What counts as a placement

Three keys now sit on this ambiguity, so it needs settling.

**A placement is a sentence the case supports as evidence.** Where a case is
named as the *object* of discussion rather than as support — in a grading
section weighing what the evidence establishes, in a methodological aside
about how a figure was derived, or in a cross-reference back to where the case
was used — **that is not a placement** and does not count against the
four-per-volume cap.

The cap exists so density cannot be faked by recycling one case as support for
many claims. Discussing a case's own evidential standing is the opposite of
that, and the grading sections this programme requires would otherwise consume
a volume's placements on exactly the cases it most needs to examine.

So: `CASE-aia-logging` is **not** exhausted; the grading reference in SIE 611
chapter 2 does not count. Where you make such a mention, mark the row
"referenced in grading, not a placement" so a later chapter can tell.

**Genuinely exhausted at four placements**, and not to be cited again in their
volumes: `CASE-microsoft-field` and `CASE-copilot-rct` (SIE 617),
`CASE-4o-sycophancy` (SIE 605), `CASE-cds-override-pooled` (SIE 611).
`CASE-cds-override` stands at three in SIE 611, with one left.

## C2d — An aggregate of Grade A inputs is not a Grade A conclusion

Wave 2 wrote the sentence this programme needed and did not have: **a test
whose inputs are individually Grade A is not thereby a Grade A test.** The
grid, the ceiling and the floor are all syntheses of well-evidenced
components, and the synthesis carries its own grade — C — however good its
parts. Any chapter presenting a composed framework must grade the composition,
not the ingredients.

## C5a — LEDGERWORKS seeding, made precise

Wave 2 found that a worked example only reproduces if **LEDGERWORKS's three
mis-named accounts have three different causes**. Fixing that now, since every
volume uses this system:

- One account was **repurposed by people** — it still carries its original
  name, and a team began posting something else to it in 2021 because it was
  the closest fit. Recoverable by asking.
- One was **mis-mapped by a migration** — the name came across from the prior
  system and the mapping table sent a different account's postings to it.
  Recoverable only from the migration record.
- One is an **adjustment vehicle** — named for a purpose, used as the place
  where period-end differences are parked. Recoverable only from the pattern
  of its postings, which cluster at period boundaries.

The three causes need three different recovery methods, which is the teaching
point. The laboratory programme should say so.

## C2b (settled) — Stop flagging the doctrine/practice line

Three SIE 603 chapters have now independently flagged the specification's
"Grade A as settled engineering and accounting doctrine" line. **It is
settled: apply the corrected form and do not flag it again.** Definitions,
taxonomies and impossibility results are Grade A; claims about what
organisations do with them need M1, M2, P-tier or an honest absence. Chapter 4
onward should write the corrected form in a sentence and move on.

## C12i (note) — Statutory text now has its tier

Two wave-2 chapters placed statutes at T1 "with the extension flagged"
because no tier fitted. **C12i added tier S1 for exactly this.** Statutes,
regulations, binding standards and regulators' published guidance are S1 at
Grade A for the text as published, cited to the clause, supporting a claim
about what is required and never about what is done. Re-tier existing T1
statutory rows to S1 as you encounter them and mark the change (C12e).
