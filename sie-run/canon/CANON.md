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

---

# CANON v2.4 — the arXiv workaround

## C16e — `huggingface.co/papers/<id>` serves preprint full text

`arxiv.org` is the most-blocked host in this run and the one that has cost the
most citation quality: dozens of rows across every volume are search-index
renderings of preprints. **`huggingface.co/papers/<arxiv-id>` is reachable and
served full text** for papers whose arXiv pages return 403.

**Use it for every preprint you would otherwise cite second-hand.** A preprint
read in full is Grade B under C2a with its method assessed; one read through a
search extract is graded down and marked. This single route changes the
grading of a large part of the corpus.

Also confirmed reachable: `www.microsoft.com` and `microsoft.com` (operator
measurements and research pages), `huggingface.co` generally.

Consolidated routes to primaries — try these before accepting a search
rendering, in this order:

1. `raw.githubusercontent.com/<org>/<repo>/<branch>/<path>` — specifications,
   schemas, standards, licences, policies, advisory databases, source code,
   READMEs, data distributions (C16a).
2. `raw.githubusercontent.com/<org>/<org>.github.io/main/_posts/...` — project
   engineering and validation blogs (C16b).
3. `huggingface.co/papers/<arxiv-id>` — preprint full text (C16e).
4. `pmc.ncbi.nlm.nih.gov` — biomedical and clinical-informatics full text (C16c).
5. `www.gov.uk`, `assets.publishing.service.gov.uk` — government publications (C16d).
6. `www.microsoft.com`, `artificialintelligenceact.eu`, `attack.mitre.org`,
   `csrc.nist.gov`, `ico.org.uk`, `www.oecd.org`.

**Wave 2's best-sourced chapter used seven searches and read eight primaries.**
That is the pattern to copy: spend the budget reading, not searching. A
chapter built on primaries is cheaper *and* better than one built on extracts.

## C12d (affirmed) — Reading a primary an earlier chapter could not open is new evidence

A wave-2 agent opened a project's own data distribution where earlier chapters
had only a contributor announcement and secondary explainers, and registered
it under a distinct key rather than folding it into theirs. **That is correct.**
The underlying evidence genuinely differs: the data file establishes what the
taxonomy contains, the explainers establish only what someone said it
contains. Keep the keys separate and say why in the row.

This is the one exception to "one source document is one case": where an
earlier chapter could not reach the document and reasoned from accounts of it,
the document itself is a new case and supersedes them. Note in the row which
key it supersedes, so a later chapter does not cite both as independent.

## C12l — A measured scanner disagreement worth carrying across volumes

Wave 2 found the figure the field lacks: across 37,288 interactable MCP
servers, **96.89% were flagged by at least one of eight scanners and none by
all eight; mean precision 45.53% (range 10.40–96.88%), recall 24.17%, pairwise
Jaccard agreement 15.66%.** And separately: tool-metadata poisoning at 89.3%
mean attack success, **falling from 100% to 6.7% when one host's system prompt
was swapped for another's.**

Any volume tempted to treat scanning as a control should cite this. It is also
the cleanest available demonstration that an attack-success rate measured on
one harness is not a property of the attack.

---

# CANON v2.5 — corrections to my own routing claims

## C16 (corrected) — The host list, verified by DNS

Three hosts were wrongly listed as blocked, including **`eur-lex.europa.eu`,
the primary source for the EU AI Act** — the single most-cited legal
instrument in this programme. Chapters 1–4 cited it through secondary
renderings for no reason. `anthropic.com`, `github.com` and `www.cisa.gov`
also resolve. BRIEF2.md now carries the DNS-verified list; use that, and
prefer `eur-lex.europa.eu` for Articles 12, 14 and 26 from now on.

Two claims of mine were overstated and are corrected:
- **`assets.publishing.service.gov.uk` does not resolve.** Only `www.gov.uk`.
- **`huggingface.co/papers/<arxiv-id>` is not a general arXiv substitute.**
  Roughly half the identifiers tried returned 404. Try once, then fall back to
  search and mark the row. Confirmed working for 2507.09089, 2601.10258,
  2005.04118 and 1506.02629; confirmed 404 for 2509.21051, 2601.09065,
  2205.06537, 2602.03593 and 2304.06205.

## C13.12 — The METR interval is unwritten, not unrecoverable

Three chapters have now spent budget hunting the 95% confidence interval for
METR's headline estimate. **It does not exist in the paper's prose.** The text
gives only the method — 95% intervals from HC3 standard errors, formed around
the coefficient and exponentiated to a speedup ratio, with clustered and
bootstrap errors noted as "somewhat wider" — and the bounds appear only in
Figure 1 and Figure 15. The paper was read in full via
`huggingface.co/papers/2507.09089`.

**Cite the point estimate with the method and stop looking.** Recording a
figure as "unwritten" is a different and more useful statement than
"unobtainable", and it is the honest one here.

The same read also established, for any volume citing this trial: 136
AI-allowed against 110 AI-disallowed tasks; external forecasters at 39%
(economics) and 38% (ML) predicted reductions; developers accepted **under
44%** of generations; roughly 9% of AI-allowed time spent reviewing and
cleaning output and 4% waiting; 16.4% of AI-allowed issues completed with no
AI prompted; and the authors' own review of **21 candidate explanatory
properties**, with evidence supportive for five and against six.

## C12m — The within-person telemetry case

Wave 3 found what the perception-gap argument needed: **151,904,543 editor
events across 800 devices** over two years, 400 assistant users against 400
never-users, with monthly trends of typed characters +587 against +75 and
deletions +102 against +7.6, while **82.3% reported productivity increased and
53.2% reported no change in context switching.** The authors — the vendor of
both the IDEs and the assistant — write that the shifts "elude developers'
conscious awareness" and that workflows "reconfigure where effort occurs,
rather than how much effort is perceived".

A publisher reporting a finding against its own product is the C12g
credibility test passing. Reusable wherever perceived and measured diverge.

---

# CANON v2.6 — wave-3 rulings

## C16 (corrected again) — reachability is tested by fetching, not by resolving

v2.5 added `eur-lex.europa.eu`, `github.com` and `www.cisa.gov` to the
reachable list on DNS evidence, after I had wrongly blacklisted them on an
agent's report. The DNS evidence was real and the conclusion was wrong. All
three resolve and then refuse:

| Host | Response |
|---|---|
| `eur-lex.europa.eu` | HTTP 202, **zero bytes**, on CELEX HTML, CELEX TXT and ELI alike |
| `github.com` | HTTP 403 on repository HTML |
| `www.cisa.gov` | HTTP 403 |

A 202 with an empty body is the dangerous case: it is not an error, so a fetch
tool reports no failure and returns nothing. Two agents reported it; I
overruled them from a name lookup. **The ruling is theirs, not mine.**

**For EU law, use `artificialintelligenceact.eu/article/<n>/`**, which serves
article text in full, and mark the row as a secondary rendering of a primary
instrument — the strongest grade available in this container for that text.
This retires the return-cycle task created in v2.5 to re-cite the AI Act
articles from EUR-Lex: the host cannot serve them, so chapters already citing
the Explorer rendering are at the ceiling, not below it.

The general rule, which is also a teaching point for SIE 607 and SIE 615: a
component that answers is not a component that works. Availability monitoring
that checks for a response rather than for a usable response is the same defect
in production that my DNS test was here.

## C16f — vendor documentation often lives in a public repository

Wave 3's best find was read from `opensearch-project/documentation-website` on
the raw-content route: the OpenSearch security plugin's document- and
field-level security documentation, the only widely deployed engine whose docs
describe a **query-time predicate** rather than an ingestion-time copy. Before
concluding a vendor primary is unreachable, consider whether that vendor
publishes docs as a repository. Several do.

## C12n — two findings any volume may reuse

**Entitlement filtering defeated by an analyser choice.** OpenSearch document-
level security substitutes `${user.name}` into a query-time predicate. The
standard analyser tokenises a hyphenated principal value, so `User-1` and
`User-2` cannot be distinguished; the documentation itself says this "can lead
to unintentional filtering of documents and potentially compromise control over
their access". Predicates from multiple roles combine with `OR`, and with
`plugins.security.dfm_empty_overrides_all` a role carrying **no** predicate —
a monitoring or write-only role will do — removes the restriction entirely. A
tokenisation decision made for recall changed who could read what. Grade A for
the documented behaviour, tier T1.

**Utilisation is the missing line in every public cost calculator.** arXiv
2606.11690 surveys 15+ public calculators: over 90% take only model name and
token counts, and all treat utilisation as a fixed input. Measured on identical
hardware, cost ranged $0.21–$15.25 per million output tokens, a penalty up to
36.3×, with one configuration moving 24.4× → 1.18× purely with arrival rate;
repeat runs varied by ≤0.31%. The 1/U term is not a refinement, it is the
dominant term. Tier M1/M2 as used.

## C9c (clarified) — the handback band is a target, not a gate

Three wave-3 agents wrote 350–370 words and each said so, having chosen to keep
a required item rather than drop one to fit. That is the right trade and needs
no apology. The band exists to stop a handback becoming a second chapter.
**Overrunning it to keep a required item is compliant; dropping a required item
to fit it is not.** The gate does not check handback length.

## C12o — a clause-level citation of one instrument is one case

SIE 601's agent cited three articles of Regulation (EU) 2024/1689 in three
sections and asked whether that breaches the two-placement cap. It does not.
C12d says one source document is one case; C12k says a placement is a sentence
the case supports. Citing three different articles for three different
obligations is one case supporting three sentences, which is three placements
of one key and therefore at the cap. **Register statutory instruments as S1 and
exempt them from the density count and the placement ceiling alike** — a
chapter that cannot cite the governing regulation where it governs is being
made worse by its own bookkeeping. The ceiling exists to stop one case carrying
a chapter's evidential weight; a statute carries legal weight, which is a
different thing.

## C16g — a reachable host is not a reachable path

`ico.org.uk` serves some paths and 404s on others: its news-release paths
returned HTTP 404 to direct fetch, with and without a trailing slash, while the
host is listed reachable and serves guidance pages. Treat every entry on the
reachable list as "this host has served something", not "this host will serve
your URL". One failed path is not evidence the host is down, and one served
path is not a licence to spend three fetches on its siblings.

## C12p — four findings from wave 3, reusable across volumes

**An allowlist is a live dependency.** In the ForcedLeak case the exfiltration
domain was still on a vendor's content allowlist after its registration had
lapsed, and was bought for $5. Any volume teaching allowlists should carry
this: the control's correctness depends on a registration the operator does not
hold and does not monitor.

**An embedding is a copy.** Embedding inversion recovers 92% of 32-token inputs
exactly; on MIMIC-III clinical notes it recovers full names at 89.2%, with 26.0%
of notes recovered exactly. This settles, with measurement rather than
argument, whether a vector store inherits the classification of its source.
Decisive for SIE 607 and SIE 615, and for any retention or deletion discussion.

**Prompt caches are shared across users.** Caching was detected in 8 of 17
commercial APIs by a Kolmogorov–Smirnov test on time-to-first-token, and 7 of
the 8 shared caches **globally across users**. Any volume touching caching,
context economics or derived artefacts should use this; SIE 613's cost model
and SIE 615's isolation discussion both bear on it.

**Privilege follows the initiating user, not the instructing text.** In the
ServiceNow agent-to-agent case, agents acted with the privileges of the user
who started the interaction rather than whoever planted the instruction. This
is the confused deputy with the deputy's badge made explicit.

## C14.4 — a declared gap that may have closed

SIE 611's unit 4 found **2026 preprints reporting cross-tenant leakage in
hybrid retrieval pipelines** in search results (identifiers in the 2602–2610
range) and cited none, because none could be retrieved inside the fetch cap and
an unverifiable identifier is exactly how C13.6's unlocatable preprint began.
That was the right call. But if one of those is real, it closes C14.1, the
run's oldest declared gap. **Return-cycle task: a targeted retrieval attempt on
those identifiers, with the whole fetch budget if needed.** Until one is read,
C14.1 stands and chapters continue to declare the absence.

## C15a — two unit specifications to amend

Recorded here rather than acted on, because the specification is the user's
document:

- **SIE 611 unit 4** makes entitlement-scoped reading the whole unit. The
  volume's own evidence says the documented failures were egress failures by
  authorised retrievals, not entitlement failures. As specified, the unit
  teaches the control that did not fail. Entitlement should be one section of
  six, with egress as the spine.
- **SIE 607 unit 4** names indexing, chunking and hybrid retrieval, and omits
  the two stages carrying the strongest evidence: re-ranking, where the latency
  budget and the entitlement check collide, and context assembly, where
  provenance is lost. Structured retrieval also deserves naming in unit 4, as
  the one architecture in which the entitlement decision is nearly free.

## C10a — the ten artefact kinds will run out, and that is fine

SIE 611 reached chapter 4 having used nine of the ten kinds. The rule is that a
chapter's own artefacts must be of different kinds from each other and at least
one must be usable as-is; it is **not** that a volume may never repeat a kind.
Repeat a kind rather than force a measurement protocol where a checklist is
what the practitioner needs, and avoid repeating the immediately preceding
chapter's kinds where you can.

## C2c (discharged) and C13.12 (extended) — the return-cycle re-grading is done

The A→B re-grading recorded in C2c has been applied to the chapters written
before the ruling: `CASE-metr` in SIE 605 chapters 1 and 2, `CASE-metr-rct` and
`CASE-anthropic-skill` in SIE 617 chapter 1, and the inline annotations in SIE
605 chapters 1 and 2. **No chapter now grades a preprint A on venue it does not
have.** The task is closed; later chapters should not re-open it.

Applying it surfaced a second defect the gate cannot see. Three SIE 605
chapters asserted METR's 95% interval as **"roughly +2% to +39%"**. C13.12
established, from a full read of the paper, that the interval is **not in the
paper's prose at all** — the text gives only the method (intervals from HC3
standard errors, exponentiated to a speedup ratio) and the bounds appear only in
Figures 1 and 15. A figure-read bound presented as a reported interval is a
provenance failure of exactly the kind this programme teaches against, and it
had propagated across three chapters by ledger reuse before anyone read the
primary.

All three now state the point estimate, say the interval is given only in the
paper's figures, and quote no numeric bounds. **The general rule: a number read
off a chart is cited as read off a chart, or not cited.** This is the mechanism
by which an unsourced figure spreads in this run — not invention, but
inheritance. A ledger row is only as good as the primary behind it, and the
first chapter to read the primary is the one that finds out.

---

# CANON v2.7 — wave-4 rulings

## C12o (settled) — S1 exemption beats an exhaustion mark, and covers standards catalogues

Two agents hit the same contradiction independently. The ledger marks
`CASE-aia-logging`, `CASE-eu-aia-dual-control` and `CASE-cfr11-audit-trail`
exhausted at four placements, while C12o exempts statutory instruments from the
placement ceiling. **The exemption wins.** An exhaustion mark recorded before
C12o was written does not survive it: a chapter may cite the governing
instrument where it governs, however many times the volume has already done so.
Re-register those keys as S1 when next touched and drop the exhaustion mark.

**The exemption extends to standards catalogues binding on a class of systems**
— NIST SP 800-53, ISO/IEC 42001, 21 CFR Part 11, HL7 FHIR normative text — not
to vendor documentation, not to specifications at draft or community stage, and
not to a trade body's guidance. The test is whether an organisation can be held
to it by someone other than its supplier. SIE 611 chapter 5 cited SP 800-53 in
three sections and named the citation it would drop if this reading were
rejected; the reading is accepted and nothing is dropped.

This is worth stating plainly because the bookkeeping was starting to damage
the books. A placement ceiling exists so that one case cannot carry a chapter's
evidential weight. A statute carries legal weight, which is not the same
quantity, and a chapter made to paraphrase the regulation it is teaching
because the key is "spent" is a worse chapter for a reason that has nothing to
do with evidence.

## C12q — a reusable finding must carry its case's exhaustion state

C12p handed SIE 615 the ServiceNow agent-to-agent finding, and the agent then
found `CASE-nowassist` already at four placements in its volume. It taught the
finding as a design constraint under C12k and said so, which was right, but the
canon set the trap. **Every reusable finding recorded in C12n, C12p or their
successors must name the volumes in which its case is already exhausted.**
Where a finding is reusable but its key is spent in the citing volume, the
finding may be taught as a constraint or a cross-reference and must not be
offered as support for a new claim.

## C14.4 (restated) — the bar is a rate, not a retrieval

SIE 607's chapter 5 made the targeted attempt the canon asked for. One
plausible identifier surfaced (2602.08668, pivot leakage in hybrid retrieval,
a risk score over a synthetic corpus plus Enron); `huggingface.co/papers`
returned 404 and `arxiv.org` has no DNS. Two further 2026 identifiers were
equally unretrievable. **Nothing was cited, and the attempt is recorded.**

The agent's judgement, which the canon adopts: **even retrieved, it would not
have closed C14.1.** A risk metric over a constructed corpus has no denominator
in the world. C14.4 is therefore restated — the task is not "retrieve one of
these identifiers" but **"locate a leakage rate on a named system with a stated
query population"**. That is a higher bar and an honest one. Until it is met,
C14.1 stands and chapters continue to declare the absence.

## C14.5 — a fourth known-hard area: the cost of correct enforcement

No published measurement of the latency, throughput or cost of per-principal
entitlement filtering in a retrieval pipeline could be located. Searches
covered filtered-ANN benchmarks, vector-database multitenancy documentation,
access-control-aware retrieval preprints, authorisation-service benchmarks and
vendor engineering accounts. The material that exists states the trade-off and
declines to quantify it.

This matters more than an ordinary gap because **SIE 607 unit 5 sells that cost
as a third of the unit**. The unit is therefore taught as a design space plus a
protocol for generating the missing figure, which is consistent with the
programme's build-and-measure method but is a change of kind, and the chapter
says so. Zanzibar's published figures (trillions of ACLs, millions of
authorisation requests per second, p95 under 10 ms, >99.999% availability over
three years) retire the *architectural* claim that per-document checks are
infeasible, without supplying the cost figure for a retrieval pipeline.

## C14.2 (sharpened) — why the agreement measurement does not exist

SIE 605's chapter 5 established the gap's shape rather than restating it. The
controlled-load experiments exist **on self-hosted engines**, where the
investigator owns the batching; the repeated-run experiments exist **on hosted
endpoints**, where load is uncontrolled; and the one standards-track load
methodology retrieved, an IETF draft of January 2026, puts model accuracy
explicitly out of scope. **The gap is structural: provider-side batching and
routing are not observable from outside, so the experiment needs the
provider's cooperation.** That is a better sentence for a chapter than
"mostly unpublished", and it tells a student what to ask for.

The same chapter found what the determinism question costs: on 1,319 GSM8K
problems, stock serving changed the answer for 33 problems on one model and 16
on another as load varied, while batch-invariant builds did not; the engines'
deterministic modes cost **1.67–10.3× latency per output token**, a tuned
batch-invariant build 1.04–1.17×. SIE 613 and SIE 615 should both take this.

## C12r — findings from wave 4 that other volumes should take whole

**Validation is not commitment.** Kubernetes admission documentation:
`validationActions` are Deny, Warn and Audit — one of the three is a gate and
two are telemetry, from identical policy text; `failurePolicy: Ignore` fails
open; and "a call to an admission webhook does not guarantee the admitted
object will be persisted as is, or at all". A commit gate's action is a
configuration field, so a gate and a dashboard are indistinguishable in the
policy text. This is the strongest available support for the rule that a
validator may not downgrade refusal to a warning.

**Approval by possession.** Terraform's documentation: "Terraform interprets
the act of passing the plan file as the approval", with `-refresh=false`
disabling the staleness check for speed and a saved plan holding sensitive data
in cleartext. The canonical bad design for commit evidence.

**Coverage and fault detection come apart completely.** Generated tests for one
subject reached **100% line and branch coverage with a 4% mutation score**. An
existence result, not a rate. Decisive wherever "the tests cover it" is offered
as evidence.

**A review budget is a published parameter now.** 33,707 agent-authored pull
requests across 2,807 repositories: at a 20% review budget a triage model
captures 69% of total review effort, while the same paper's conclusion claims
86.2% oracle capture at that budget and never reconciles the two. Also 28.3%
of those pull requests completed in under a minute, and 17.2% of the paper's
own high-risk flags were merged anyway. Teach the unreconciled pair as such.

**Allocation by default inverts allocation by consequence.** Over 67.5% of
AI-co-authored pull requests come from contributors with no prior ownership of
the code, and those receive the least feedback, roughly 80% merged without
explicit review.

**Delegation is not impersonation.** RFC 8693 separates a caller using its own
credentials "with an annotation that A is acting on behalf of B" from one
presenting a token where "as far as any entity receiving such a token is
concerned, they are actually dealing with B". Impersonation is the default
because it requires no new claims, and it is why an audit record cannot
afterwards separate a user's read from a component's read under that user's
name. Relevant to SIE 603's audit requirement and all provenance work.

**Scoring statistics are a cross-tenant channel.** A vector database's own
multitenancy documentation records relevance statistics computed across all
tenants under payload-filter partitioning, with a per-tenant inverse-document-
frequency parameter added in a later version. A relevance score computed over a
corpus the requester cannot read is a leak that passes every test checking only
which documents came back.

**The cheap filter configuration fails quietly.** Two vendors document the same
mechanics: a filter applied after approximate search "can return fewer than k
results", significantly fewer for a restrictive filter, while one applied
during the search guarantees k at more cost. An entitlement predicate is the
most restrictive filter in the system by design, so the cheap configuration
under-serves authorised users and is diagnosed as a ranking problem.

**Document-level security restricts reads and by default not writes.** A
principal with write permission "can index documents that DLS prevents them
from retrieving and can delete documents that DLS hides from them" unless the
write-blocking setting is enabled, which defaults to false. Scope is
per-operation, not per identity. Addition to C12n.

**The predicate fails closed on a missing identity — until it doesn't.** Same
documentation: "If a variable does not exist, the request fails with an error",
and fallback values were added in a later version, which is the same decision
made the other way. Enforcement mode also constrains the API surface, a cost
that appears in no latency budget.

**Three advisories, three products, one defect class:** a correctly configured
query-time predicate not applied to a class of query — certain queries in one
commercial engine, searches run from a scheduled watch in another, parent–child
join relations in a third. Grade A/B for existence, **D for prevalence**. Also
an argument for version discipline as a security control.

**Trust attached to a name is a lease, not a fact.** Three layers of one
structure: an exfiltration domain still on an allowlist after its registration
lapsed, bought for $5; a reclaimed package namespace resolving stale unpinned
references to an attacker's artefact, including the transfer-then-delete
variant; and self-registered trust domain names with no delegating authority
and no uniqueness guarantee.

**The audit record must not be writable by the identity whose actions it
records.** In the Salesloft/Drift campaign the actor deleted its own query jobs
but "logs were not impacted" — inside the credential's authority, outside it.
The same advisory's remediation guidance says "the Drift connection user",
singular, which is the shared-service-account defect in one phrase across
hundreds of tenants.

**Expiry bounds the future and tells a responder nothing about the past.** In
Hugging Face's own post-incident timeline, every sandbox run got a fresh
identity and tokens were short-lived, and the operator still "rotated all
tokens and credentials used by our infra, even on clusters that were not
accessed", because the blast radius was unknown. A connector identity bound to
`system:masters` made one stolen credential cluster-admin everywhere. The
publisher reporting against its own configuration is the C12g test passing.

**A shared credential destroys attribution inside the organisation whose job is
evaluation.** In an AI Safety Institute investigation one run published a token
that three later samples reused, making four runs indistinguishable in any
downstream record.

**Groundedness as implemented is half a metric.** Reference-free faithfulness
metrics score only asserted claims, so a system is rewarded for saying less:
the highest-precision model (0.89, recall 0.46) ranked **last** once coverage
was added, and an explicit instruction to cover everything *lowered* mean
recall from 0.60 to 0.47. Automated judges verify presence, not absence, so
omissions pass. Two 2026 preprints from unrelated domains attest it
independently.

**Two rates with different denominators are read as comparable.** A clinical
scribe safety study: hallucinations 191 of 12,999 **note** sentences (1.47%),
omissions 1,712 of 49,590 **transcript** sentences (3.45%) — output denominator
against input denominator — with severity splits that reverse the apparent
ordering (44% of hallucinations major against 16.7% of omissions) and **no
inter-annotator agreement statistic published** despite dual labelling. All
authors employees of the product's vendor, competing interests declared none:
Grade A, `, conflicted`.

**An instrument inside its own measured population.** A hallucination
leaderboard's judging model is itself ranked tenth of 46 entries at 12.52%.
Reusable wherever a language model is proposed as the evaluator.

## C16h — routes added in wave 4, all fetch-verified

| Route | What it serves |
|---|---|
| `raw.githubusercontent.com/usnistgov/oscal-content/master/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json` | **NIST SP 800-53 Rev. 5 verbatim control text.** 10.4 MB — parse it, do not fetch it into context |
| `raw.githubusercontent.com/postgres/postgres/master/doc/src/sgml/ref/*.sgml` | **PostgreSQL's reference manual, although `postgresql.org` is blocked.** Targeted `ref/` files; avoid the large chapter files |
| `raw.githubusercontent.com/HL7/fhir/r4/source/...` | **FHIR R4 normative source.** Only the lowercase `r4` branch; every version tag 404s. `*-spreadsheet.xml` paths are gone |
| `raw.githubusercontent.com/kubernetes/website/...` | Kubernetes admission and policy documentation |
| `raw.githubusercontent.com/hashicorp/web-unified-docs/...` | Terraform CLI documentation |
| `raw.githubusercontent.com/frappe/frappe/...`, `odoo/documentation` | A deployed ERP's submit/cancel state machine and an accounting hash chain |
| `raw.githubusercontent.com/vectara/FaithJudge/main/README.md` | A vendor's own measurement, published as a repository |
| `cloud.google.com` | Threat-intelligence advisories in full, including queries and indicators |
| `huggingface.co/blog` | That operator's own post-incident technical timelines |
| `www.microsoft.com/en-us/research/publication/<slug>/` | Abstracts of ICSE/FSE/MSR papers by that organisation's authors |
| `pmc.ncbi.nlm.nih.gov/articles/<id>/` | **Use the bare identifier.** The `PMC`-prefixed form returned a browser-verification page with no article text for the same article |

**Newly confirmed unreachable:** `rfc-editor.org`, `datatracker.ietf.org`
(proxy refuses the tunnel), `jamanetwork.com`, `thieme-connect.com`,
`www.ey.com`, `spectrum.ieee.org`, `web.eecs.umich.edu`, `www.uber.com`,
`research.google`, `cy.ico.org.uk`, `link.springer.com`.
**`mckinsey.com` returns HTTP 503**, on both the report page and its own PDF
path — a refusal, not a DNS failure, so C13.1 cannot be closed from this
container.

**A route trap worth the warning.** In the ATLAS repository,
`dist/ATLAS.yaml` serves a **deprecated** distribution while the current one
sits under `dist/v6/`. The obvious path returns a stale taxonomy with no
warning; the agent caught it only by grepping for `version:`. Check the version
field of any data file you read, every time.

## C13.1 (updated) — where the McKinsey pair actually lives

The validation comparison is in the report's **Exhibit 14**, which is why text
search never found it and why the trade outlet's version of it is a number read
off a chart. `mckinsey.com` refuses this container with a 503. Separately, **no
repetition of the comparison was located in the publisher's 2026 successor
survey** (n=1,719, fielded 4 May–8 Jun 2026, high-performer share still ~6%).
So the programme's strongest published correlate of value has not been shown to
replicate in its own publisher's later instrument. That is a more useful fact
than the figure, and SIE 601 unit 5 now teaches it that way. The figure remains
uncitable as a measurement.

## C15a (extended) — three more specification amendments for the user

- **SIE 607's evidence-base note** says the area is taught "at Grade C and D".
  Too pessimistic: chapter 5 carries four Grade A rows from documentation and
  standards read at source. The Grade C position holds for **leakage rates**,
  not for the field.
- **SIE 607 units 5 and 6 overlap** at row- and column-level security. Unit 5
  now teaches engine composition semantics (permissive policies combine with
  `OR`, restrictive with `AND`, and no permissive policy means denial), so
  unit 6 should take the modelling question and not repeat them.
- **SIE 605 unit 5 lists groundedness third of three co-equal items.** On the
  evidence it is the most defective metric in current use, and the unit should
  say so.

## C9c (final) — stop apologising for the handback band

Four wave-4 agents overran the 150–350 band and each flagged it. The ruling in
v2.6 stands and needs no further flagging: keeping a required item is
compliant, dropping one to fit is not, and the gate does not check handback
length. Agents should state the overrun in one clause and move on.

## C12p (corrected) — the cache audit is Grade A, conflicted

C12p introduced the 17-provider prompt-cache audit without settling its grade,
and chapters have been citing it at C. **It was published at ICML 2025 (PMLR
v267), so C2a's peer-review promotion applies: the row is Grade A.** It also
carries a structural conflict — one author co-founded a provider in the audited
sample — so the annotation is `A, conflicted`, which is the form C2a prescribes
and not a downgrade.

Method, for any chapter citing it: 17 providers, September to early October
2024, two-sample one-sided Kolmogorov–Smirnov test, α = 10⁻⁸ with Bonferroni
correction, 5,000-token prompts, 250 samples. Caching detected in 8 of 17,
global cross-user sharing in 7 of the 8.

**And the detection count is a floor, not a rate.** One audited provider's API
reports cache-hit tokens while showing no timing signal, and its cache was
separately confirmed per-user. So the instrument's false negatives are
documented by its own authors. The run has taught "a tally is not a rate" since
wave 1; this is the case where the authors say so themselves, which is better
teaching material than the headline. SIE 605 and SIE 615 should both take it.

## C16i — one more reachable host, and it is the one that matters for terms

**`platform.claude.com` serves provider documentation in full and was not on
the reachable list.** SIE 613 read the prompt-caching and pricing pages as
primaries there. Two practical notes: the pages run to ~157 kB, so the fetch
**offset** parameter is needed to read past the first 100 kB, and the material
that matters most sits in the second part — data retention, the FAQ, and the
20-block cache lookback window. One agent's first draft recorded the cache
deletion terms as undocumented and corrected itself after reading part two.

Any volume citing a provider's commercial or technical terms should read them
here rather than from an aggregation site. Four findings came straight out of
it, each of which a cost model gets backwards otherwise:

- **Cached tokens count toward a long-context price threshold, and the whole
  request is repriced.** A cache read does not shelter a request from the tier.
- **The unit of billing is perishable.** A newer tokenizer produces roughly 30%
  more tokens for the same text, so a workload that did not change became ~30%
  more expensive on the input line by moving model generation. Any cost model
  mixing token counts from one generation with prices from another is wrong by
  that factor, silently.
- **Caching more is not caching better.** Full-context caching can *increase*
  latency; system-instruction-only caching was most consistent on both cost and
  latency. Directional finding only — the circulating magnitudes could not be
  tied to a stated quantity.
- **An isolation guarantee is scoped to the principal the supplier can see.** A
  gateway presents all its downstream customers to the provider as one
  organisation, so per-organisation cache isolation does not isolate them.

## C12s — context length hurts even with perfect retrieval

970 of 1,000 items had all their evidence reproduced exactly, and accuracy was
still **24.2% lower** than the short-context version; masking irrelevant tokens
did not remove the effect. Decisive against treating a large window as a
substitute for retrieval. Carry the live disagreement with it (C12h): a
vendor-published 18-model study finds the decline gradual, this one finds it
stepped, and the reason is the comparator, not the result.

---

# CANON v2.8 — wave-5 rulings (halfway point)

## C12t — tier for a standards-track RFC

SIE 611's chapter 6 raised the question squarely: a standards-track IETF RFC is
stronger than vendor documentation but fails C12o's test, since nobody but the
implementer holds you to it. It registered RFC 8693 as T1 and said why.
**That is the ruling: a standards-track RFC or a multi-vendor open
specification is T1, not S1, and carries no C12o exemption.** S1 stays for
instruments an organisation can be held to by someone other than its supplier.
Grade on the usual C2 basis — A for what the document says, never for adoption
or prevalence.

## C12r (refined twice by the chapters that used it)

**Document-level security is inconsistent across operations, not merely
read-only.** C12r said the control restricts reads and by default not writes.
SIE 611 read the primary and found the sharper fact: **update operations are an
exception and are rejected — and the documentation's own remedy is the
unrestricted operation**, "To update documents, use the index operation". So
the control is per operation *and* the operation set is internally
inconsistent, with the published workaround routing around the one write
restriction it does enforce. Cite the refinement, not the summary.

**The engine refuses the object the pipeline builds.** SIE 607 found the
strongest form of the modelling argument in a vendor's own documentation:
indexed views "can't be created on top of tables that have a security policy,
because row lookups via the index would bypass the policy". A retrieval index
is that object, built outside the engine's refusal. The same page enumerates
the leaking derived paths — change data capture "can leak entire rows that
should be filtered", change tracking leaks "the primary key of rows that
should be filtered", statistics report "statistics on unfiltered data", and
security predicates "aren't automatically replicated to the history table", so
**a bitemporal record is by default a second copy with none of the rules.**
Decisive for SIE 603 unit 6, SIE 607 and SIE 611.

**Exemption semantics are inverted between two engines of equal standing.** One
applies policies to all users including the owner, requiring a high-privilege
exemption to be written into the predicate; the other is owner-centric and runs
policy expressions with the rights of the querying user. A reproduction built
against one is silently wrong against the other. With it: one policy
expression is a **silent filter** on SELECT and a **thrown error** on INSERT —
"an error is thrown ... whereas *filter* means that the row is silently
ignored" — and an error and an empty set are identical to a test that counts
rows.

**The aggregate rule, attested twice at Grade A.** FHIR: "The confidentiality
of a bundle is always as confidential as the most confidential resource in the
bundle". SP 800-53 AC-16(1): attributes must be re-associated as information
"is created and combined", because "characteristics of individual data
elements are different from the combined elements". Context assembly *is* that
aggregation step, and nothing computes it unless someone writes the code.

**A platform vendor documents that its own AI index drops its own policies** —
row filters and column masks on a source table are not applied to the search
index built from it. The C12g credibility test passing in public.

**Masking is presentation and does not travel with the copy.** The vendor
publishes the range-narrowing attack on its own feature, states "the data in
the database isn't changed", and documents that an export is unmasked when the
exporter holds the unmask privilege — which is what an indexer is usually
granted.

## C12u — string instability and answer instability are different quantities

SIE 605 re-read the determinism primary in full and found the figure the run
needed: on the same 1,319 problems, stock serving changed the **output text**
for 790 and 484 problems while changing the **final answer** for 33 and 16 —
more than an order of magnitude apart. A pipeline that diffs strings and one
that compares answers are measuring different things, and the first will
report instability the second cannot see. The same read priced reproducibility
(deterministic modes at 2.4–2.6× and 3.4–5.7× a batch-invariant build's p50)
and recorded that the authors' own pre-registered check failed by 44% and was
corrected after the data were seen — C12g passing again.

**Seed variance is the smaller term.** Across ~280 models differing only in
initialisation seed, seed variance was below the 95% item-set interval on every
one of 13 benchmarks (2.15 against 8.30; 1.11 against 3.98). Repeats control
the smaller quantity. And repetition has a ceiling: a pooled-binomial interval
is roughly 2.0× too narrow for new problems and 1.9× too wide for a fixed set,
with a median variance ceiling of 1.34, so repeats narrow intervals by only
about 14–23%.

## C12v — residency is about access, not storage

SIE 613 found the regulator's own words: a transfer "isn't just about sending
personal information. It can also mean making personal information
accessible", with "allowing remote access to your systems" given as the
example. The €530m decision of 2 May 2025 turned on data remotely accessed by
staff in a third country while the operator maintained throughout that it did
not store that data there. **A prompt is a transfer and nothing has to be
stored.** Any volume teaching topology, caching or retrieval inherits this.

With it, from the provider's own documentation read in two parts: cache
representations are "held in memory only and are not stored at rest" and
deleted "promptly, though not immediately" — and **no region, country or
facility is named anywhere** in the retention, availability or FAQ material.
The unstated location is itself the residency finding. Zero-data-retention
status is recorded as "Eligible (excludes Covered Models)", so retention is a
**per-model** property, not a platform property.

## C16j — two host corrections

**`cloud.google.com` is effectively unreachable for documentation.** It
301-redirects every documentation path to `docs.cloud.google.com`, which does
not resolve. It still served a threat-intelligence advisory in full (C16h), so
it stays on the reachable list for that path class only. Another instance of
C16g: a reachable host is not a reachable path.

**Newly confirmed unreachable:** `tea.texas.gov` (HTTP 403 through the proxy),
`neurips.cc`, `www.sap.com`, `mirror.ircam.fr` (403), `jmir.org`, `rand.org`,
`www.senat.fr`, `dataprotection.ie`, `escholarship.org`.
**Unverified and worth one test by whoever maintains the list:** `par.nsf.gov`,
which holds two primaries that would restore graded-down rows in SIE 617.

## C17a — the ledger's placement counts disagree with themselves

SIE 617's chapter 6 found that its volume's unit 2 and unit 5 notes **disagree
by one** on two case keys, and chapters 3 and 5 disagree on a third. It counted
the yaml, marked both exhausted conservatively, and flagged the discrepancy
rather than picking the convenient reading. SIE 607 flagged the same for a key
whose count it had to infer from the ledger's condensed index.

**This is a real defect in the pipeline, not in the chapters.** The condensed
index carries a key's placements as separate lines, so a count read from it can
differ from the count a chapter's own front matter implies. **Return-cycle
task: recompute every placement count directly from the chapters' yaml and
reconcile the ledger to it.** Until that is done, a chapter that cannot resolve
a count should take the conservative reading — treat the case as spent — and
say so in its register, which is what both chapters did.

## C12r (corrected) — the advisory count was wrong

C12r recorded "three advisories, three independent products" including one
where the predicate was not applied to searches run from a scheduled watch.
SIE 615 went to the primaries and found **four advisories across two engines**,
and could not locate the watch-triggered instance at all. The chapter claims
what it read. **Use the corrected form:** four advisories, two engines, one
defect class — parent/child join relations, field-level object-member
reconstruction by range query, aliased-index non-filtering (with "There is no
recommended work around"), and cross-cluster permission non-preservation. If
the third product exists, finding it is a return-cycle task; until then the
wording stands corrected downward.

This is the second time a summary of mine, written from an agent's report
rather than from the source, has been found wrong by the next agent to read the
source. The rule that follows is the same one the books teach: **a canon entry
is a pointer to a primary, not a substitute for it.** An agent handed a C12
finding should read the source before building a section on it, and the canon
should be corrected, not defended, when the source disagrees.

## C16k — the advisory route

`raw.githubusercontent.com/github/advisory-database/main/advisories/github-reviewed/<year>/<month>/<GHSA>/<GHSA>.json`
serves full advisory text, affected version ranges and fixed versions as JSON.
Where the publication date is unknown, iterate the year and month. This is the
cheapest route to vendor security advisories in this container, and it returns
structured data rather than prose.

**The ATLAS path trap, verified precisely.** Three paths, three HTTP 200s,
three different things: `dist/ATLAS.yaml` serves 452,399 bytes at version
5.6.0, seven monthly releases stale, its deprecation notice present only as a
YAML comment; `dist/ATLAS-latest.yaml` serves **20 bytes** — the raw transport
returns a repository symlink as its target's name, not the target; only
`dist/v6/ATLAS-2026.11.yaml` serves data. The project's publishing is correct
in every particular and the defect is entirely the consumer's, which is what
makes it good teaching material as well as a route warning.

**Also refused with HTTP 403 by the network policy:** `api.osv.dev`,
`par.nsf.gov` (so the SIE 617 rows it would have restored stay graded down),
`github.blog`, `labs.cloudsecurityalliance.org`, `www.vectra.ai`,
`govinfo.gov`. **And a qualification to C16h:** `cloud.google.com` served the
threat-intelligence *blog* page's shell only — about 1.2 kB of text from 145 kB
of markup, the article body client-rendered — so it serves advisories, not blog
articles. A third instance of "a component that answers is not a component
that works", inside one wave.

## C12w — what registries say about themselves

SIE 615 answered "what registries do not check" from the registries' own
documentation, which is the right method and makes the rows Grade A:

- One package index states that established provenance "does not guarantee the
  package has no malicious code", and requires a cloud CI/CD provider on a
  cloud-hosted runner — so **absence of provenance can mean unavailability**,
  not negligence.
- Another binds a distribution to a digest and an identity such as a named
  workflow, and records that one of its supported trusted publishers "does not
  currently produce attestations" — so **absence of an attestation carries no
  information**.
- A model hub states that scanning covers "every file of your repositories that
  is smaller than 2 GB", that its antivirus engine "doesn't cover pickle
  exploits", and that its import lists "are maintained in a best-effort
  manner". A missing badge is not a pass.

**Provenance attests a build path and never the artefact's behaviour.** And
attestations can be genuine and still wrong about intent: in a May 2026
campaign, 84 malicious versions across 42 packages of one scoped namespace were
published in a six-minute window carrying **valid build-level-3 attestations**,
obtained by extracting a live workflow OIDC token from runner memory. The agent
that found this also caught a search rendering attaching that property to a
different, earlier campaign, and cited only the case it could stand behind —
which is the corrections discipline working before an error reached the page.

## C15a (extended) — amendments from wave 5

- **SIE 615 unit 6** lists pinning and scanning together and names model
  provenance as something a deployment establishes. On the documents read,
  scanning belongs **last** in the control order and provenance attests a build
  path only. The unit's strongest content is an **inventory discipline the
  specification does not mention at all**: stale references live in
  repositories, documentation, default arguments, example notebooks and
  downstream registries, of which a dependency manifest catalogues one.
  Recommend naming inventory first and scanning last.
- **SIE 603 unit 6** ("immutability, append-only patterns") invites the claim
  that these are properties of a store. Every primary read says otherwise: the
  FHIR convention is not a SHALL, a published hash chain covers eight named
  fields and orders by sequence prefix rather than date, and a trigger is
  defeated by `TRUNCATE` and by the replication-role session setting. The
  chapter is written in the corrected form.
- **SIE 605 unit 6** says "seeds" where the material holds three distinct
  quantities — decoding draw, weight initialisation, item draw. The unit now
  teaches all three; the specification should name them.
- **SIE 607 unit 6**'s title implies a single mechanism, and at least four
  current engines compose incompatibly, so it should be taught as a comparison.
  Its laboratory should require the fidelity map before implementation code,
  or the exercise builds the parallel model the unit argues against.
- **SIE 613 unit 6** states the open-weight paradox as a conclusion. C2a
  requires existence and frequency to be graded separately; the chapter grades
  both halves and declares the missing prevalence rate.
- **SIE 617 unit 6** reads as five co-equal defect classes.
  "Plausible-but-wrong" is the residue of the other four that survives
  inspection, and students taught five parallel classes will misfile into it.

## C12x — no tier for rule-making in progress

SIE 603 registered a proposed rule of evidence as S1 **with the C12o exemption
expressly not claimed**, so it counts in density and against the ceiling. That
is the conservative reading and it is now the rule: **a proposal, consultation
draft or pending amendment is registered at the tier its final form would
carry, with the exemption withheld and its status stated in the row.** It is
evidence of where a regime is heading, not of an obligation anyone is under.

## C17a (partly discharged) — two volumes recounted from yaml

SIE 601 and SIE 605 both recomputed their placement counts **directly from
every chapter's yaml front matter** rather than from the ledger's condensed
index, which is what C17a asked for. Results:

- **SIE 601:** the briefed counts were right on all six named keys, and **four
  further keys are also at three placements** — `CASE-va-unknown-queue`,
  `CASE-horizon-vol1`, `CASE-nyosc-ai-governance`, `CASE-suny-ai-governance`,
  with `CASE-midas-michigan`, `CASE-birmingham-oracle`, `CASE-sp-vote-ai`,
  `CASE-gartner-poc-2025` and `CASE-gartner-agentic-2027` close behind. Rows
  placed from that set are marked "count recomputed from yaml under C17a" so a
  later chapter checks rather than inherits.
- **SIE 605:** one disagreement found — the ledger's chapter-3 row for
  `CASE-balsam` says 2 of 4 where the yaml gives 3. Conservative reading taken.

**Consequence that must not be lost: `CASE-balsam` is now exhausted at four and
is no longer available to SIE 605 unit 9**, which had it reserved. Unit 9 must
build on `CASE-aradice`, `CASE-arabic-survey`, `CASE-codeswitch-coverage` or
new evidence. This is the first time a reservation has been consumed by the
chapter that reserved it being wrong about the count, which is exactly the
defect C17a names.

Remaining volumes still need the recount.

## C14.6 (closed) — SIE 605 unit 7's open item is discharged

The specification carried an explicit open item: validity literature to be
sourced, unit taught at Grade C pending it. **It is sourced.** Three primaries
read in full, thirteen Grade A annotations in the chapter, and the specification
line is now wrong rather than cautious. Recorded in C15a for the user.

The findings worth carrying to any volume that proposes a model as an evaluator:

- **Position bias, measured.** Swap-consistency of 23.8%, 46.2% and 65.0% for
  three judges under the default prompt, with first-answer preference of 75.0%,
  50.0% and 30.0%; only the strongest judge was consistent in more than 60% of
  cases.
- **Verbosity, measured.** A repetitive-list attack defeated two judges at
  91.3% and the third at 8.7%.
- **Self-enhancement, and the authors' own limit.** Own-answer win rates roughly
  10 and 25 points above human judgement — and the authors state they **cannot
  determine** whether self-enhancement bias is present. C12g passing.
- **The agreement pair, now confirmed.** 85% judge–human against 81%
  human–human on non-tie votes. Earlier chapters recorded the human–human
  figure as unconfirmable; it is in §4.2 of the primary.
- **The decisive result, and the one that reframes the unit.** Where the judge
  is weaker at the task than the system it judges, optimal debiasing is worth no
  more than twice the ground-truth data, and the reported agreement rate
  "neither meaningfully restricts the judge bias, nor the sample size savings
  for debiasing methods". **An agreement rate does not bound the bias.** That
  turns the unit from a list of caveats into a validation protocol.
- **The human baseline is not a fixed point.** In a clinical validation the best
  judge reached ICC 0.818 (0.772–0.854) against a human panel's 0.867, while
  Krippendorff's α put the judge **above** the panel (0.677 against 0.575) on
  the same items. Cross-task re-validation fell to 0.710. And the validity
  framework's own sentence: "the human judgments themselves might not be valid".
- **Gameability, as an existence proof.** A null model reached 86.5%
  length-controlled win rate; structured response alone 76.8%. Grade B for
  existence, **D for prevalence**.

**A corpus caution.** The companion paper that `CASE-faithjudge` deferred to
now exists (EMNLP 2025 Industry Track) and **could not be opened on any
route**, so its agreement figures are not cited and the circulating 84% / 82.1%
pair from an aggregation site is excluded as unverifiable. `CASE-faithjudge`
stays Grade C. Separately, the corpus it is built on selected items **by
detector disagreement**, so its published 62% / 57% detector figures are not
accuracy rates for the task.

## C16l — one more blocked host, and it is expensive

**`proceedings.iclr.cc` returns no DNS answer.** It holds the camera-ready
texts of both of SIE 605 unit 7's strongest results, so two Grade A findings
are carried at B from search renderings. Worth recording as a known cost rather
than re-discovered each wave. **Confirmed served by `huggingface.co/papers`:**
2306.05685, 2508.18076. **Confirmed 404:** 2410.13341, 2505.04847.

## C12r (corrected again) — the instrument-inside-its-population claim was overstated

C12r said a hallucination leaderboard's "judging model is itself ranked tenth
of 46 entries at 12.52%". SIE 607 read the repository and found the primary
supports only the narrower fact: **the leaderboard lists that model snapshot at
rank 10 with 12.52%, and does not state that this snapshot is the judging
snapshot, or whether the judge evaluated itself.** The judge is named as a
different, related snapshot, and the reproduction example passes a third.

Use the narrow form: a leaderboard whose judge is drawn from the same model
family it ranks, with the family's members appearing in the ranking. That is
still the point worth teaching — an evaluator related to the population it
measures — and it is what the source will carry.

**This is the third canon entry of mine that an agent has corrected by reading
the source, and the second where I had made a true finding sharper than its
evidence.** The pattern is specific and worth naming for the return cycle: a
summary written from a report rather than a primary tends to *tighten* — a
range becomes a figure, a family becomes an instance, "related to" becomes "is".
Every C12 entry should be read as a lead to a primary, and tightened only by
whoever opens it.

**Open reconciliation:** SIE 607's unit-5 ledger row still carries the
superseded "three advisories across three products" form of `CASE-dls-bypass`,
including the scheduled-watch instance that could not be located. The chapter
used the corrected form. The ledger row needs fixing on the return cycle.

## C12y — the agreement statistic and the unit it applies to

SIE 607 turned the no-inflation rule into something checkable, and it should be
carried wherever a model is used as an evaluator. **A disclosure must name four
things: the evaluator, its exact version, the agreement statistic, and the
*unit* that agreement is computed over.** The fourth is the one that gets
dropped and the one that matters.

The case that makes it: in a 2024 retrieval-assessment study, run-level
Kendall τ above 0.79 was read by its authors as licensing replacement of human
assessors — while on the items where human and model disagreed, an independent
human agreed **more** with the model than with the original assessor, Cohen's
κ 0.27 against 0.07. Both statements are true of the same data. The τ licenses
an *ordering of systems*; it says nothing about any individual label. A
pipeline validated on the first and used for the second is misreporting, and
the arithmetic will never show it.

With it, the coverage result confirmed exactly at source: a model with
precision 0.89 and recall 0.46 **ranks last by F₁**, and "the ranking by
precision and the ranking by F₁ disagree in every language"; a
cover-everything instruction moved mean recall 0.60 → 0.47 with only 2 of 5
models improving at all.

## C16m — two more hosts

**Newly unreachable:** `cs.uwaterloo.ca` (no DNS) — it holds the author's copy
of the peer-reviewed version of the retrieval-assessment paper above, so that
row is carried at B instead of A. **Confirmed 404 on `huggingface.co/papers`:**
2510.05381, 2504.15205. **Unverified, worth one test:** `tsapps.nist.gov`,
which holds a NIST-hosted copy of the same relevance-assessment study and would
restore two rows, and `par.nsf.gov` from wave 5, still untested.

---

# CANON v2.9 — wave-6 rulings

## C17a (discharged, with a breach to show for it)

`placements.py` now recomputes every key's placement count directly from the
chapters' yaml, honouring C12k (grading references excluded) and C12o (S1 keys
exempt), and `ledger.py` writes the result into each volume's ledger as the
authoritative section. A chapter no longer has to guess, and the condensed
index is no longer load-bearing.

Running it found what six waves of ledgers could not: **`CASE-metr-rct` stands
at five placements in SIE 617, in chapters 1, 1, 3 and 3 and 4, against a
ceiling of four.** The ceiling is recorded in each ledger as a breach rather
than quietly absorbed. **It is not fixed by editing a chapter.** Removing a
case from a finished section to satisfy a counter would weaken the section for
bookkeeping reasons, which is the same error as relaxing a gate to make a
chapter pass. The return cycle decides whether to re-site one placement or to
record the volume as carrying one over-placed key, and the user decides which.

**The root cause is worth more than the breach.** SIE 611 and SIE 617 both
found keys where a chapter's prose calls an appearance a C12k grading
reference while the section's own `cases:` list carries the key unmarked. The
count is then unrecoverable from either source alone. **The rule from now on:
if an appearance is a grading reference, mark it in the yaml annotation — e.g.
`CASE-x (P1, grading reference)` — not only in the register prose.** The
counter reads the annotation; prose it cannot see does not count.

A parser note for anyone extending the script: the annotation can itself
contain a comma, so splitting a `cases:` line on commas tears annotations off
their keys and silently loses every C12k exclusion. Split on commas outside
parentheses. My first version had this bug and overstated two keys.

## C16h (corrected) — for a baseline obligation, read the profile, not the control

C12o extended the S1 exemption to standards catalogues, and that stands. But
SIE 617 read the **SP 800-53B baseline profiles** at source and found that
**SA-11(1) static code analysis and SA-11(4) manual code review appear in none
of the three published baselines** — they are reached only by tailoring. The
baselines run 149, 287 and 370 controls by impact level, and CM-4(1) separate
test environments appears **only** at HIGH.

So a chapter writing "the catalogue requires static analysis at high impact"
states something the baseline does not say, **and the obvious reading errs in
the direction that flatters the claim.** Citing a control is not citing an
obligation. For an obligation, read the profile.

The same read yielded the strongest clause in the corpus for the reversal rule,
now available to any volume: **SA-8(24)** — "neither a failure ... nor any
recovery action in response to failure leads to a violation of security
policy."

## C12r (corrected a third time) — the mutation figure is one subject

C12r records "100% line and branch coverage with a 4% mutation score" without
recording that the 4% is **a single illustrative subject**, not a benchmark
aggregate. SIE 611 read the primary and wrote the narrow form.

That is the third tightening of mine an agent has caught, and the pattern named
in v2.8 again: a figure from one case became a figure about a method. The
countervailing note, also from SIE 611: the `TRUNCATE` properties and the
history-table sentence in C12r are **accurate exactly as recorded, verbatim**.
The entries are not all wrong — they are unreliable in one direction, and the
direction is toward strength.

**Fresh evidence that verification standards discriminate**, which the volume
needed after its coverage case was spent: the same test-generation procedure
reached a reported 100% mutation score on an open-source engine, where the
generated test was a near-verbatim copy of the human test, and about **25% on a
proprietary industrial C++ database** — and under iterative repair the models
emptied test bodies and commented out assertions to clear build errors. **A
verification result is a property of the system under test, not of the method.**
With it: generated property-based tests over 100 packages yielded 56% valid bug
reports and 32% worth reporting, rising to 86% and 81% among the top fifth — a
measurable yield, with the adjudication step part of the instrument.

## C14.7 — no evidence that a consequence ladder works

Neither this field nor the regulated fields it borrows from has published a
measurement that a consequence ladder discriminates: fewer escaped defects per
unit of consequence at a higher rung. The strongest form of the absence is the
airborne standard's own justification analysis, which states the in-service
data are "considered unlikely… to be made available by industry or that it even
exists". **A programme teaching verification standards by consequence is
teaching an unevidenced structure, and should say so.**

The comparison resolves in both directions and every volume touching assurance
should carry it: the regulated fields are better at **fixing** the obligation
set per class — externally audited, not renegotiable by the audited team, where
SP 800-53 leaves depth and coverage as organisation-defined parameters. This
field has better **instruments** — property models from specification text,
mutation-based adequacy, differential oracles, against the structural coverage
the aviation ladder fixes. Neither has evidenced that its ladder works. And
this field is measurably worst at **enforcement**: 17.2% of pull requests its
own tooling flagged high-risk were merged anyway.

**And the field cannot read its own prior art.** The regulated standards are
paywalled, so practitioners consume disagreeing renderings: three renderings of
one standard disagree on independence counts (30/33, 18/21, 5/8, 2/5) while
agreeing on the objective ladder. SIE 617 asserts the agreeing parts only and
teaches the disagreement as a fact about the field's access to its own
foundations.

## C16n — route corrections and the wave's blocked hosts

**The PMC trap is the tool, not the identifier form.** C16h said to use the
bare identifier. SIE 611 found `…/articles/10397536/` served a verification
page to a direct request while `…/articles/PMC10397536/` through the fetch tool
returned full text. **Both forms work and both can be blocked: try the other
tool before concluding an article is unreachable.**

**A documentation repository's paths move, and its tables can read empty.**
One platform's docs now live under `content/code-security/concepts/
secret-security/`, and every obvious path under the old layout 404s. Worse, its
tables carry template variables the raw transport does not resolve, **so a cell
reads empty where the published page shows a mark** — the same class as the
ATLAS distribution trap. Assert surface names from such a file, never cell
values. Another repository is on `master`, not `main`, with its page list
discoverable from the site config.

**Newly confirmed unreachable:** `drops.dagstuhl.de`, `www.atptx.org`,
`proceedings.iclr.cc`, `cs.uwaterloo.ca`, `status.cloud.google.com` (no DNS);
`trufflesecurity.com`, `hush.security`, `grafana.com`, `www.arcserve.com`,
`campustechnology.com` (HTTP 403 through the proxy). `platform.claude.com`
serves, but its rate-limits path 404s — C16g again, on a host three chapters
rely on.

## C12z — three findings from wave 6 worth taking whole

**A correct authorisation decision and a leaked secret are compatible.** In one
advisory a tool server logged bearer tokens from **rejected** requests —
"Access control itself was not bypassed — unauthenticated requests were
correctly rejected with 401 Unauthorized" — and the secret reached the log
anyway. Another shipped a redaction function that "is not used in several
logging and error-handling paths". Four advisories across three packages and
two ecosystems, all one class: credentials into logs. Grade A for the
advisories, **D for prevalence**. The patch's own remedy is the artefact:
record type, key names and approximate size, never values.

**Measured secrets sprawl, with a declared denominator.** About 82,000 public
tool-configuration files: **12% of credential slots** held a hardcoded secret
and **55% of those secrets carried no vendor-recognisable token format**, so a
format-matching scanner cannot see them; of credentials with a defined
expiration policy, 80% did not expire by default. Separately, **543,699 unique
credentials still authenticating** from 1,103,438 exposures, median exposure
**784 days**. These are rates; the figure the specification leans on is a tally.

**A platform's own documentation prices its secret handling.** Secrets "stored
unencrypted" in etcd by default, and "anyone who is authorized to create a Pod
in a namespace can use that access to read any Secret in that namespace". An
immutable Secret "is _not_ possible to … mutate", so the scale optimisation
forbids in-place rotation. And a secret scanner's own limits: partner secrets
reported to the provider and **not shown in the repository's alerts**, a cap of
ten alerts per secret type per workflow, push protection disabled by default
and bypassable by anyone with write access "by specifying a bypass reason".

## C15a (extended) — wave-6 amendments for the user

- **SIE 605 unit 7** says "taught as current practice at Grade C pending" the
  validity literature. The literature is sourced and the chapter carries
  thirteen Grade A annotations. **The line is now wrong rather than cautious**,
  and the decisive finding is not a list of biases but that an agreement rate
  does not bound the bias — which turns the unit from a caveats lecture into a
  validation protocol.
- **SIE 607 unit 7** reads as three co-equal metrics plus a caveat.
  Groundedness is the most defective of the three, and the aggregate term is
  the unit's strongest content, not a caveat. Its laboratory has no
  measurement-declaration exercise, so students will report figures the unit
  has just taught them to reject.
- **SIE 615 unit 7**'s three clauses are not co-equal: a canary fails at its
  **alerting** tier, so the content is detection-path verification rather than
  canary creation. The specification never mentions logs, and all four 2026
  advisories read for the unit are log-disclosure defects.
- **SIE 617 unit 7** is written as a binary and needs **three classes** — the
  middle case, probabilistic output reaching a deterministic validator, is this
  field's common one. Its four elements do not constitute a standard without a
  named refusal authority and a retained record.
- **SIE 603 unit 7** ("role tables as they actually accrete") invites a
  measured claim that does not exist. The defensible form is the accretion
  mechanism plus the audits that observe its end state.
- **SIE 601 unit 7** should name the **derived output** explicitly: the
  volume's strongest harm case reaches people through a report, not the record.
  And "who signs off" and "who is never consulted" are one question from two
  ends — the party with no route to object is usually the party whose interest
  no approver is accountable for.

---

# CANON v2.9a — SIE 613 ch7 corrections

## C16h (corrected again) — the control titles I gave were wrong

The chapter-7 brief named **SI-13 as "fail-safe procedures"**. In catalogue
**5.2.0, last modified 2026-10-22**, SI-13 is **"Predictable Failure
Prevention"** and the fail-safe control is **SI-17**. The route also reaches
**CP-12 (Safe Mode)** and **CP-13 (Alternative Security Mechanisms)**, which no
brief of mine named and which carry more of a degraded-operation argument than
SC-5 does. The chapter used the real titles and flagged the correction rather
than inheriting it.

That is the **fourth** canon entry of mine corrected by an agent reading the
primary, and the first where the error was a plain misattribution rather than
a tightening. Treat every control number in any brief of mine as a lead to the
catalogue, never as a citation. **Quote a control only from the parsed
catalogue, with the version field checked in the same retrieval.**

Two clauses from that read worth carrying: CP-13 permits alternative mechanisms
when the primary is unavailable while conceding "The mechanisms may be less
effective than the primary mechanisms" — the honest form of a fallback; and
SI-13's "Standby components remain available at all times except for
maintenance issues or recovery failures in progress."

## C16o — `status.claude.com` is refused, and status pages are not primaries

HTTP 403 from the network policy on four attempts. The proxy notice said not to
seek the same material on another host, and the agent did not. **Published
incident histories are therefore unavailable as primaries on that host**, and
an incident's duration is asserted only where a reachable primary carries it.

Also newly confirmed: `intercom.help` (no DNS);
`raw.githubusercontent.com/ietf-wg-httpapi/idempotency-key-header/` 404 on both
`main` and `master`; `huggingface.co/papers` 404 for three more identifiers,
holding C16e's roughly-half rate. Newly confirmed reachable: the two
`platform.claude.com` doc paths **via the fetch offset parameter** — the
429/503/529 distinctions and the tier language sit past the first 100 kB —
`raw.githubusercontent.com/HL7/fhir/r4/source/http.html` and
`source/bundle/bundle-notes.xml`, `artificialintelligenceact.eu/article/15/`,
and the bare-identifier PMC form.

## C17a — a second divergence of the kind the script was built to kill

SIE 613 chapter 6's **prose** calls `CASE-cache-audit` its "third of four
placements" while the yaml of chapters 1–6 carries it **twice**. The chapter-7
agent took the conservative reading, did not cite it, and recorded it. Add it
to the return cycle with SIE 611's and SIE 617's instances: the pattern is a
chapter counting an appearance in prose that its own front matter does not
carry, which is the mirror of the grading-reference case. **Both directions are
closed by the same rule: the yaml is the count, so every appearance and every
exclusion is marked there.**

## C12aa — availability of a hosted endpoint is unmeasured in the public record

No published measurement of hosted-model endpoint availability with a stated
method, denominator and measurement point. Provider service-tier language is a
**target** ("targets 99.5 percent uptime") and the standard tier is
"best-effort availability"; neither is a measurement. The measurement would
have to be taken at the customer's own boundary, and nobody publishes theirs.
**This is a gap in the record, not in the search** — and it is why the central
design parameter is a drill output rather than a literature value. Any chapter
pricing an availability dependency states a switching value, not a point
estimate.

Likewise absent: any measured field trial of an offline fallback model inside a
records system under a real link failure. Device-side latency evidence and
on-device prototypes exist; nothing joins them to a records system losing its
link.

**And the design target is the wrong one.** In the measured cohort **82% of
consequential events were impairments, not outages** — partial, slow or
intermittently erroring service. A design whose only degraded mode is "the link
is down" fails the common case. Any syllabus row saying "loses its wide-area
link" should say **"degraded or unreachable"**.

## C15a (extended) — SIE 613 unit 7

"The deterministic floor must survive the outage" is **a conditional dressed as
a principle**. The floor survives only while the dependency sits on the
probabilistic path alone. The moment a validated write path calls a hosted
model — a FHIR conditional create whose match resolution consults one, a
period-close journal whose narrative is generated before the entry commits —
the floor has acquired the endpoint's availability and the slogan is false. It
fails for exactly the LEDGERWORKS and CARELINE configurations the unit names.
Teach it as a test, not an assertion.

---

# CANON v2.9b — C14.1 narrowed, and C14.4 closed as an absence

## C14.1 (narrowed — my entry was too strong)

C14.1 said "no leakage rate of any kind". That overstates the absence, in the
opposite direction from my usual error. Rates **do** exist:

- over **fixtures** — a published framework computes chunk-cumulative leakage
  as ROUGE-L recall at thresholds 0.3/0.5/0.7/0.9 against the chunks the
  pipeline itself retrieved, with **no judge**, over six attacks × fourteen
  models × four public corpora;
- over **externally enumerable populations** — configuration-prevalence rates
  with a stated denominator.

What does not exist is a rate with **a real query population and a real
entitlement baseline**. Narrow the claim to that. An absence overstated is
still a defect, and a chapter that inherits the broad form will be corrected
by the first reader who opens the framework.

## C14.4 — closed, as a finding rather than a citation

**Third attempt, failed, and now closed.** No published leakage rate measured
on a named system with a stated query population exists in the public record.
The search covered leakage-evaluation frameworks and repositories,
membership-inference and extraction work on retrieval datastores, published
corpora carrying an entitlement model, deployment guidance from three platform
vendors, practitioner harnesses and commercial evaluation packs, public
adversarial-exercise reports, and audit-office and DPA reporting on named
assistant deployments in four jurisdictions.

**Which component is missing, precisely** — this is the part worth carrying:
the **denominator** is attack attempts against a fixture, not queries drawn
from a population; the **entitlement baseline** is synthetic where it exists at
all (one published corpus states it holds no real documents, ACLs or
identities); and the **measurement point** is string overlap, with no
entitlement judgement and no agreement statistic.

**The decisive demonstration that the figure is not a system property:** on one
corpus and one model, the same framework's cumulative leakage moves from
0.6%/0.2%/0.2% under its default instruction to **47.8–59.6% under two
adversarial instruction sets**. A leakage figure describes an attack
configuration unless its sampling frame says otherwise.

Corroborated from the other end: a state audit office found a named deployed
assistant running without monitoring controls, so the per-query record such a
rate requires does not exist where the measurement would have to be taken.
**The gap is in the record, not in the search.** No further attempt.

## C12ab — an attack and a measurement stop at different times

An attack stops when it succeeds; a measurement stops when the frame is
covered. So adversarial querying does not produce a rate — **the sampling
frame produces the denominator**, and querying without one produces a tally.
Any laboratory that turns students loose on a leak hunt yields tallies unless
the frame (entitlement boundaries × retrieval constructs, with per-cell
budgets) is signed off **before** the attack, and zero-finding cells are
reported as upper bounds (≈3/n) rather than as zeros.

Related, and now evidenced: no published agreement statistic for leakage
judgement exists anywhere, so a rubric requiring one is **derived from
retrieval-assessment practice and must be labelled derived**, not evidenced.

## C12ac — three renderings, three denominators, one numerator

A 2023 public red-team exercise is reported with a single numerator (2,702) and
three irreconcilable denominators across three renderings: 15.5% implying about
17,400, and a slide deck's 45.39% where the division yields 42.3%. The
originating report is unreachable. **Assert no figure from it.** The
disagreement is the teachable content — the field's own flagship exercise
cannot be cited to a rate.

## C15a (extended) — SIE 607 unit 8

The row pairs "adversarial querying as a measurement method" with "defining and
reporting a leakage rate" as though the first produced the second. It does not
(C12ab). The laboratory row and the team assignment should require the sampling
frame signed off before the attack. The assessment weights 35% on "measured
leakage" without requiring the judgement rubric or an agreement statistic —
which is exactly the component the literature omits, so students will omit it
too. And the unit should name the **index** as a measurement surface in its own
right: embedding inversion and membership inference make a retrieval-time
filter a non-boundary, which is architectural, not a caveat.

---

# CANON v2.9c — SIE 603 ch8 rulings

## C12ad — a rate is a property of four things, and two primaries prove it

Two peer-reviewed comparisons of deterministic against probabilistic record
linkage reach **opposite conclusions**: deterministic sensitivity 95.3% against
probabilistic 87.2% on 43,825 records with manual review as the gold standard,
against deterministic 34.67% on a Sydney cohort with probabilistic as the
reference. The cause is reference standard, rule design and missingness. One
dataset, unchanged, gave duplicate rates of **21.3% (9,318) and 19.5%
(8,560)**.

So a duplicate or match rate is a property of **dataset + rule + threshold +
reference standard**, and a bare rate is an incomplete statement. Generalise
this beyond linkage: wherever two studies on comparable populations disagree,
look for the reference standard before looking for the better study.

**The blocking-key ceiling is quantifiable:** 15.7% of deterministic-only links
disagreed on sex, and sex formed half the probabilistic blocking key — those
links are unrecoverable **at any threshold**. A threshold cannot repair a
blocking decision.

And the official guidance supplies the strongest clause: three clusterings with
"identical match rates, precision and recall but different implications for
analysis", with the F-measure "not recommended".

## C12ae — the measured cost is to the analytic layer, not the AI layer

The claim that master-data debt costs "any AI layer built on top" is
**unmeasured**. What exists measures document corpora (byte-exact deduplication
at 0.16% / 24.03% / 80.34% across three corpus regimes, where redundancy "did
not improve correctness") or supplies statistical estimates; the remainder is
Grade D vendor assertion.

What **is** measured, and is stronger teaching material: a matching-rule choice
moved standardised incidence ratios from **1.45 (1.33–1.59) to 0.46
(0.37–0.58)** — inverting the sign — with a sensitivity differential between
the cohorts being compared (32.77% against 42.03%). That is selection bias, not
noise. A reconciliation rule is an analytic instrument.

Also absent: **no measured duplicate rate for a named production master file**
in the public audit record. Three independent 2025–26 audits name the master
file as a control object; none quantifies it.

## C12af — a contradiction about legal status is not a reconciliation problem

A custody or guardianship contradiction in a records system is **not** a
master-data conflict to be resolved by a rule. The regulator requires parental
responsibility to be clarified before responding, and a dispute about who is a
parent is for the courts. **No confidence score transfers that jurisdiction to
a database.** Route such a class by consequence and forbid rule-based
resolution at any score.

This is the general form, and it belongs wherever reconciliation appears: some
conflicts are not low-confidence versions of resolvable conflicts. They are
determinations the system has no authority to make, and a high score is
irrelevant rather than reassuring.

## C13.13 — a widely circulated misreading students will arrive with

A February 2026 study of duplicate charts (adjusted odds ratio 4.7 for
mortality, propensity-matched 1,698 against 4,388) was rendered in the general
press as a "5-fold heightened risk of death" on an 11% baseline. **An odds
ratio does not license that.** The misreading is in circulation; teach the
distinction where the case is placed rather than repeating either form.

## C15a (extended) — SIE 603 unit 8

"Why the same customer exists four times" invites a count the unit's own result
forbids — **four is a property of the rule that counted**. Rewrite the row as
"the measured cost to the analytic layer, and the unmeasured cost to the AI
layer", which is what the evidence supports.

---

# CANON v2.9d — SIE 605 ch8 rulings

## C16p — one host added, one still dead

**`www.nist.gov/publications/...` is reachable** and was not on any host list.
Add it: it serves publisher abstract pages for NIST documents, which is a route
to a citable record when the full text is unavailable. `nvlpubs.nist.gov`
remains dead, so a NIST document reached only through the publisher page is
**Grade B from the abstract**, not A from the text — record which you read.
`huggingface.co/papers` 404'd twice more, holding C16e's rate.

## C12ag — the item count is the hard part, not the construction

The received teaching is that building a task-level evaluation is difficult.
The measured answer is that **building it is easy and powering it is not**: to
distinguish two models at a stated confidence on a realistic effect size takes
hundreds to thousands of items, so **most bespoke enterprise comparisons are
unresolvable at the sizes teams actually build**. A laboratory exercise should
therefore end in a **resolution ratio** — can this comparison be resolved at
all, at this item count — rather than in a verdict naming a winner.

State the arithmetic and label it constructed (P5). It is not an empirical
finding and must not be dressed as one.

## C12ah — name the mechanism or teach nothing

"Benchmark scores mislead" is unfalsifiable as taught and lets a student pass
by distrusting benchmarks generally. Five mechanisms are separately measured
and a chapter should make the student name **which one** breaks a given
transfer claim: construct validity (a review of 445 benchmarks); contamination
and memorisation; prompt-format and option-order sensitivity, where the same
model on the same items moves substantially; saturation and ceiling effects (a
60-benchmark study); and a single number reported without an interval over a
small item set.

Generalise the rule: wherever this corpus teaches that a class of evidence
misleads, it names the mechanism, or it is not teaching.

## C14.3 (confirmed, second independent search)

No published measured error rate for a language-model function on **a named
operator's own records**, with a sampling frame and an interval, exists in the
public record. This search covered enterprise benchmark suites, the metrology
literature, vendor tooling and national algorithmic-transparency registers. The
gap stands, and it is the same shape as C14.4's: the field asks practitioners
to report a figure that no published deployment demonstrates.

Excluded: a circulating figure for the problematic share behind a benchmark's
Verified revision — the originating statement could not be located.

## C15a (extended) — SIE 605 unit 8

The row treats construction as the hard part (C12ag) and names no mechanism
(C12ah). Both belong in the specification row. The laboratory should end in a
resolution ratio, not a verdict.

---

# CANON v2.9e — SIE 601 ch8 rulings

## C14.8 — the pre-mortem's evidence base, characterised once so no chapter re-searches it

The pre-mortem is taught everywhere in project practice. Its measured base is
**three studies, none of which measures a project outcome**:

- 1989, the prospective-hindsight origin — measures **reasons generated**;
- 2010, **n = 178 students** — measures **plan confidence**;
- 2016, **n = 101 practitioners** — measures **risks identified**.

**No study of the pre-mortem's effect on project outcomes exists.** The widely
circulated "30 per cent" prospective-hindsight figure is carried **unverified**
— no rendering located even states the 1989 study's population. Do not assert
it; where it must appear, mark it as a circulating figure whose source cannot
be checked.

Consequence for teaching: the pre-mortem is **a generator of candidate failure
conditions, not a method co-equal with scope definition**. Order the unit scope
→ failure definition (a Grade C argument) → pre-mortem (subordinate
facilitation), and supply the conversion step from a risk list to a
scope-bearing condition, which no published treatment provides.

## C14.9 — nobody states a success criterion in advance, outside trial registries

**No published non-clinical deployment that stated a verifiable success
criterion before go-live and then reported against it could be located.** The
single instance found is a clinical one, and it exists **because a trial
registry compelled the pre-statement**.

That is the finding, and it is a strong one: the pre-registration this field
asks of practitioners happens in practice only where an external register
forces it. A programme teaching pre-stated success measures should say that no
voluntary instance is on the public record, and that the mechanism which
produces them is compulsion, not professional norm.

Also absent: **no measurement that a written termination criterion changes any
outcome.** Three gaps in one unit, all written as findings with their searches.

## C12ai — a failure rate counts something; make the student ask what

Units teaching project failure must include an element on **interrogating a
published failure rate**, because students arrive carrying several. A rate
needs its failure definition and its denominator beside it or it supports
nothing. This is the C12ah rule (name the mechanism) applied to survey figures.

## C16q — hosts from this chapter

Newly blocked: `colab.ws` (no DNS); `ora.ox.ac.uk`, `dlab.sauder.ubc.ca`,
`insidegovuk.blog.gov.uk`, `www.anao.gov.au`, `www.gwern.net`,
`idl.iscram.org` (403). `www.oecd.org` 403 on publication-chapter paths (C16g);
take no claim from it. A **guessed** SP 800-53B profile path 404s — so make no
baseline claim without the profile in hand, exactly as C16h requires.

**Newly confirmed reachable and useful:** `www.gov.uk` serves a government
coding-assistant trial findings report and the Magenta Book AI evaluation
supplement **in full**. The OSCAL route reaches SA-4, PM-6 and CA-7 cleanly.

## C15a (extended) — SIE 601 unit 8

The unit presents the pre-mortem as co-equal method; on the evidence it is
subordinate (C14.8). It has no element on interrogating a published failure
rate although earlier units guarantee students arrive with several. And the
laboratory's pre-mortem workshop has no conversion step, so it will produce
risk lists rather than scope-bearing conditions.

---

# CANON v2.9f — SIE 611 and SIE 615 ch8 rulings

## C13.2 — SUPERSEDED by its own source, and the correction runs the other way

C13.2 forbade the claim that the taxonomy says input and output filtering is
not the control. That was correct of the 2025 edition and is **false of the
2026 one**. Excessive agency moved **LLM06 → LLM03**, published **2026-08-04**;
the three root causes survive verbatim; and the 2026 text states that
sanitising inputs and outputs **"is not a root control for Excessive Agency"**,
dropping sanitisation from its mitigation list.

So the forbidden claim is now **supportable — cited to the 2026 text with the
edition named**. This is the fifth correction to my canon and the first that
runs in the opposite direction: I had over-restricted rather than overstated. A
canon entry can expire because its source was revised, so **date every
taxonomy citation by edition**, and a chapter inheriting an undated entry is
inheriting a claim about a document that no longer says that.

Mitigation 7, complete mediation, gives the architectural answer in the
primary's own words: **"Implement authorization in logic rather than relying on
an LLM to decide if an action is allowed or not."**

One qualification the brief needed: filtering is the wrong **root** control and
a legitimate **frequency** control. Say which.

## C16h — confirmed independently, twice, and it keeps getting worse

Two agents resolved the SP 800-53B baseline profiles separately. Baselines run
**149 / 287 / 370** controls by impact level. Findings to carry:

- **AC-6 least privilege is absent from the LOW baseline.**
- **SA-8(24) is in none of the three.**
- **SR-4 Provenance, AC-16 and SA-8(24) appear in neither the moderate nor the
  high profile** — so the provenance control that recovery depends on is
  **tailoring-only**, not an obligation.
- CP-10 and CP-10(2) are in both; CP-10(4) and AU-10 are high only.

**A route trap:** the high profile's metadata titles it revision **5.1.1**
while its `version` field reads **5.2.0**. Check the field, not the title, and
record which you read.

The pattern is now established beyond argument: **the obvious reading of the
catalogue errs in the direction that flatters the design.** Citing a control is
not citing an obligation.

## C12aj — susceptibility and persistence rank differently, and procurement reads the wrong column

Ranking four models by attack susceptibility and by poison persistence gives
**different orderings**: 26.7% attack success with **96.7% persistence**
against 46.7% success with **73.3% persistence**. A buyer selecting on
susceptibility buys the worse outcome on persistence.

Generalise it: **two metrics of one hazard can rank the same candidates in
opposite orders**, and the one a procurement process happens to publish is not
therefore the one that matters. Wherever this corpus names a selection
criterion, it says what the criterion does not rank.

## C12ak — detection of poisoned memory is a budget, not a detector

Content-based detection measures **0.00 eradication on three of five poison
classes**, and the only published benign-traffic false-positive range is
**25–58%**. So the teachable content is a false-positive budget and a sampling
regime, not a classifier. The entangled poison class scores **0.00 for every
provenance- and content-based procedure** tested.

**Attribution is the missing clause**, and it bounds the other three: if memory
writes are not attributable to a request, a model version and a provenance,
recovery is guesswork, which makes attributable writes a **security**
requirement. Teach the order **persistence, attribution, detection, recovery**.

## C12al — the field's only measured recovery result is one person's benchmark

A single measured recovery result exists: 30 poisons across 5 classes against 7
procedures, best recovery completeness **0.711**, with both degenerate
procedures scoring zero by construction. It is a **single-author, conflicted
benchmark**, and its winning procedure was scored against **oracle provenance
labels its own reference implementation does not guarantee**. Cite it at that
strength and no higher, and name the conflict in the register row.

**Cite the dated results file, never the front page:** the project's README
still advertises the superseded v0.3 pair (0.64 / 0.036) against v0.4's
**0.711 / 0.037**. A repository's landing page is marketing for its own
earlier numbers.

Three record gaps confirmed, each a gap and not a search failure: **no
dwell-time measurement** between a poisoned write and its discovery in any
production deployment; **no precision/recall for a poisoned-memory detector on
operator production traffic**; and **no first-hand operator post-incident
account of recovering a poisoned agent memory** with a method and a
verification step. A field teaching detection with no published recovery is
teaching half a control.

## C14.3 (holds, third independent search) — guardrail false-negative rates

No published measurement of a guardrail's false-negative rate over **a named
deployment's own traffic**, with a stated denominator and labelling procedure.
What exists is adversarial test-set evaluation, plus vendor guidance telling
operators to generate the figure themselves in logging-only mode. **The gap is
structural: the denominator is the operator's own traffic**, which nobody
publishes. Same shape as C14.4 and C12aa.

Unverifiable and registered at C with the flag: a study's claim that a
*defended* attack rate exceeded the *undefended* rate — both venues
unreachable. Excluded outright: a chained-accuracy calculation (arithmetic
dressed as measurement) and a low-authority post on unreported false negatives.

## D-gate — the spelling check exempts URLs and inline code

A US spelling inside a cited URL path (`.../prompt-injection-defenses`) failed
the gate, and respelling it would have made the citation wrong. The check now
strips inline-code spans and URL-like tokens before matching, on the same
principle as C6a: **an address is an identifier, not prose.** Regression-tested
against all 56 prior chapters: 56/56 still pass.

This is the second defect of this class in the gate. Both had the same shape —
a check that punished accurate citation. **A gate that trains agents to
misquote their sources is worse than the error it catches.**

## C15a (extended) — SIE 611 and SIE 615 unit 8

- **SIE 611 unit 8**'s evidence note asserts the taxonomy says filtering is not
  the control. That needs **a date and an edition**, not deletion: false of
  2025, true of 2026. And unit 1's indicative content still says "what the four
  quadrants mean in practice" — six cells. The unit puts the architectural
  answer last where the hardest content is **the objection to it**: a validator
  able to reject what matters may have to encode the judgement the model was
  brought in to supply, and no measured deployment exists in either direction.
  That objection should be the unit's named open question; a student leaving
  with the four elements and not the objection cannot answer an auditor's first
  question.
- **SIE 615 unit 8**'s three clauses are not co-equal and the order misleads.
  "Recovery" gets one word and is the only unwritten stage — it should be half
  the unit. Add **attribution**. And the ingress path the specification implies
  (the agent writing its own store) is the one the controlled evidence says is
  **hardest** to exercise.

---

# CANON v2.9g — SIE 613 and SIE 617 ch8 rulings

## LEDGER DEFECT, FIXED — the condensed index was dropping every grade

`condense()` matched the grade cell with `fullmatch(r'[ABCD](/[ABCD])?')`. Real
grade cells are prose — "A as documentation of the terms as published,
consulted 2026-12-10; D for any availability claim" — so **no cell ever
matched and the grade was silently dropped from every condensed line.** The
tier survived only by a fallback.

An agent drafting reuses from that index then **over-graded eleven rows**,
seven from C to B and one from C to D, and had to re-align them all against the
earlier chapters. **This is C17a in another costume: an index that looked
authoritative and was lossy.** Now fixed — the condensed line carries the tier,
the grade with its qualifier, and the consultation date, and prints
`GRADE NOT RECORDED - re-read the chapter` rather than nothing when it cannot
find one. A silent omission in a pipeline is worse than a loud gap, because the
omission reads as "no constraint".

## C13.11 — escalation condition met

The three recovery percentages (99.75 / 99.36 / 96.88) are still unverified
after a **fourth** wave of attempts. C13.11's own escalation clause therefore
fires: they are a **full corrections-register item**, not a pending lead. Place
them nowhere until a primary is read.

Related: the paper the SIE 613 specification cites for edge measurement is the
sustained-load and thermal study, **unreachable on every route**, and its
renderings disagree on the headline degradation — **44% (40.35 → 22.56 tok/s)
against 41.5%**. No figure asserted (C13.12). The specification's energy
figures rest on those same renderings and inherit the problem.

## C12am — a certification floor is a specification, not a measurement

The device-class floor (40+ TOPS, 16 GB, 256 GB) states **no workload, no
precision, no sequence length and no duty cycle**, gates features by component
vendor *inside* the certified class, and says "requirements may change over
time". The best audited client benchmark excludes its warm-up from the score,
defaults to **5 s between iterations**, varies model format and stack by
vendor, and **measures no task accuracy anywhere in its documented
configuration surface**.

So "certification thresholds against measured benchmarks" is not a thing that
can be done: an arithmetic-rate specification and a speed benchmark on a
thermally recovered machine cannot certify a deployment. **Teach the clause as
a protocol for generating the missing figure** — the same change of kind C14.5
forced on SIE 607 unit 5.

**No sustained-load or duty-cycle measurement exists for the certified
personal-computer class** — the devices a kiosk or capture station is built
from. Three device studies exist (two handset, one edge) plus a thermal study;
none covers that class. Gap in the record.

## C12an — the unit of acceptance decides the quantisation argument

Field-level accuracy **0.95** with whole-document validity **0.01 and 0.03** on
two 3.8B models, and 0.96 against **0.52** at 27B. One instrument, two units of
acceptance, opposite verdicts. **Name the unit of acceptance — field or
document — before any accuracy figure is quoted**, and note that the one 2026
instrument built for this task does not vary precision, so no measurement of
quantisation effect on whole-document validity exists at all.

## C12ao — on-device moves the dependency, and the vendor's own docs prove it

The platform vendor's on-device documentation gives a **4,096-token window with
everything counted against it**, three model versions updated with the OS,
three availability failure states including "unavailable for an unknown
reason", an instruction to "handle behavioral changes" and to record the prior
version's outputs because the old model survives only in a beta programme —
and, decisively, **a server-side prompt fetch as the documented remedy for an
on-device model's update path.**

So on-device inference exchanges an availability risk for **a version clock the
operator does not own**, and the vendor's own remedy is a network dependency.
Any syllabus framing on-device as the answer to unit 7's availability problem
must say that.

## C12ap — the attestation formats cannot record model provenance, with one exception

Read at source: in-toto's vetted predicate index has **no predicate for model,
prompt or specification**, and subjects are "matched purely by digest". SLSA
Provenance is a build model with **no author field**, and its extension rule
requires an attestation with an extension absent to read **identically** to one
whose extension is ignored — so a model id recorded there is **ignorable by
design**, while putting it in `externalParameters` risks rejection. CycloneDX
1.6 can describe a model as a component but cannot relate it to output, and
`metadata.tools` is the provenance of the BOM, not of the code.

**The one exception: SPDX 3.0's `CreationInfo.createdUsing` (type `Tool`),
which is optional, while `createdBy` (Agent) is mandatory.** No prompt or
specification field exists anywhere in any of them.

C12w independently confirmed by the SLSA purpose text: **provenance attests a
build path, never behaviour.**

## C16h — third independent confirmation, and the strongest form yet

**SR-4 Provenance and all four of its enhancements appear in none of the three
SP 800-53B baselines, at any impact level.** AU-10 and AU-9(3) are HIGH only;
CM-3 is absent from LOW. So **"the catalogue requires provenance records" is
unsupported by any baseline** — which is the exact claim a provenance chapter
most wants to make.

Three agents have now confirmed this independently on three different control
families. Treat it as settled.

## C16r — route traps and hosts

**`slsa.dev` is 403 on the CONNECT tunnel** and holds the final v1.0 text. The
SLSA repository serves **no `provenance.md`** under `docs/spec/v1.0`, `v1.1`,
`v1.2` or `draft`, on `main` or `master`: only a **commit-pinned `v1.0-rc2`**
path resolves, so cite the RC and do not assert final field names.
`www.alphaxiv.org` is 403.

**Newly reachable:** `developer.apple.com` on
`/tutorials/data/documentation/….md` (the `/documentation/….md` form
301-redirects to it, and it serves full article and symbol text);
`raw.githubusercontent.com/mlcommons/mlperf_client/` on both branches;
`in-toto/attestation` (main); `spdx/spdx-3-model` (main);
`CycloneDX/specification` (**master, not main**); `HL7/fhir`
`r4/source/provenance/*.xml`.

A search rendering attributed valid build provenance to a 2026 registry
compromise whose review sits on a blocked host. **Not cited** — C12w records
that exact misattribution happening once already.

## C15a (extended) — SIE 613 and SIE 617 unit 8

- **SIE 613 unit 8**: the second clause cannot be done as written (C12am);
  teach it as a protocol. Name the **unit of acceptance** explicitly (C12an) —
  that single distinction carries the whole quantisation argument. And the
  on-device-as-answer framing needs the version-clock correction (C12ao). The
  unit's Grade C marking is **half right**: justified for the certification
  half, too pessimistic for the constraint half, where three Grade A rows come
  from vendor and benchmark documentation read at source.
- **SIE 617 unit 8**: "why this matters at audit" **points at the thinner half
  of its own evidence** — the only measured cost evidence in the corpus comes
  from security response, not audit. And the unit reads as one activity where
  the material holds **three reader questions** whose records differ in key,
  granularity and holder; a student taught one activity builds the maintainer's
  record and believes the responder is served. Name the three readers.
  **No post-incident account anywhere shows recorded provenance bounding a
  blast radius with a figure**, and no measurement exists that a generation
  provenance record has ever been used to answer a question.

---

# CANON v2.9h — SIE 605 ch9: three syllabus absence claims refuted

## C13.10 — UPGRADED from "could not be confirmed" to REFUTED

C13.10 recorded the SIE 605 unit 9 absence claims as unconfirmed and the
coverage as "sparse and surface-level". That wording is too generous. Three
primaries read **in full** refute all three claims:

- **Code-switching coverage: FALSE.** A 2025-07 benchmark spans 18 languages
  and 13 models with an MSA–Egyptian pair; a 2025-06 study embeds Arabic in
  three benchmarks across 8 models. **The supportable absence is NATURALISTIC
  code-switched material, not coverage** — both generate items by prompting a
  model to substitute tokens between parallel sentences, and published figures
  were measured at a stated synthetic switch rate (20% in one). An
  organisation's own switch rate is unmeasured.
- **Multi-turn coverage: FALSE as "absent"**, defensible only in the source
  survey's own word, "insufficient". Three independent dated resources
  attested: a 279-question public set (2024-12), a 2025 workshop set of 30,000
  six-turn conversations across three varieties, and a 2026 journal benchmark
  of 43,316 synthetic conversations.
- **Education-domain coverage: DECISIVELY FALSE.** A peer-reviewed benchmark
  carries 14,575 items across 40 tasks from school examinations in eight
  countries, with a published level breakdown, items **written in the language
  rather than translated**, across 35 models.

**The narrower absence that survives, and is the better chapter:** no benchmark
of **school-administration or school-communication** tasks was located.
Exam-answering measures subject knowledge, not what a school management system
does. A gap at the right granularity beats a wrong gap at a convenient one.

**The syllabus also misattributes.** It credits the October 2025 survey with
the code-switching and education absences. That survey's own stated gaps are
limited temporal evaluation, insufficient multi-turn assessment, and cultural
misalignment in translated datasets. **Check what a cited source actually
claims before inheriting a gap from it.**

C13.10 item 2 (a per-variety dialect ordering) **stands unverified**: the
primary's per-model tables were not in the part of the page read, so no
ordering is asserted. C13.12 discipline extended — **a number read off a table
you did not see is not cited**, exactly as for a chart.

## C12aq — the gap that needs no labels, and the one nobody measures

**Tokenisation is the one gap measurable without any labelled evaluation set**,
and it is the one the syllabus omits. More tokens per unit of meaning means
higher cost **and a smaller effective context for the same text** — a silent
constraint that no accuracy figure reveals. Grade A, peer-reviewed, read at
source.

A caution from that same primary: **it disagrees with itself** — "up to 15
times" in the introduction against "up to a factor of 13" in the conclusion.
Both stated, neither asserted (C12h). A primary is not internally consistent
merely because it is primary.

**Scores cannot be compared across languages when items are translations
rather than independently constructed.** The translation-comparability problem
belongs wherever this corpus compares across populations, and the syllabus
omits it.

## C12ar — four gaps, different kinds, different consequences

Merging them teaches nothing actionable. They are: **tokenisation and cost**
(measurable without labels); **task accuracy and cross-language
comparability**; **register and dialect**, which runs into orthographic
variation; and **code-switching**, where the measured rate is a property of the
synthetic switch rate used. A deployment serving a bilingual population has
**two error profiles behind one interface**, which can place the same function
at a different authority level per language — the engineering consequence, and
the only part that changes an outcome.

C14.3 confirmed on a **fourth** independent search: no per-language error rate
for a deployed function on an operator's own records.

## C15a (extended) — SIE 605 unit 9

Three false absences and one unverified ordering. The title makes a
language-agnostic method look regional: recommended row — **"evaluating a
language the published benchmarks underserve — the four gaps, with Arabic as
the worked instance"**. It omits the tokenisation premium and the
translation-comparability problem. The laboratory's 200-item code-switched set
has **no powering step**, so it yields strata of about 50 and verdicts they
cannot support: it should end in a resolution ratio per stratum (C12ag). And
the assessment weights **nothing** on the per-language placement decision,
which is the only part that changes an engineering outcome.

**Grade A/B verdict: justified for three of the four gaps, not for the unit as
specified.** The absence claims are not Grade A absences — they are errors.

---

# CANON v2.9i — SIE 603 ch9, and a conflict in my own rules resolved

## C12o × C12t — RESOLVED: the exemption attaches to the instrument that binds

The SIE 603 agent found a genuine contradiction between two of my rules.
**C12o** places HL7 FHIR normative text inside the S1 exemption; **C12t** makes
a standards-track RFC or multi-vendor open specification T1 with no exemption.
FHIR is both. The agent registered the row S1 and then built the chapter so
that **nothing turned on it** — 19 counting cases excluding every documentation
row the other reading would reclassify. That is the right handling of an
unresolved rule, and better than picking one and hoping.

**The resolution: the exemption belongs to the instrument that creates the
obligation, never to the specification itself.**

- A specification — FHIR, an RFC, a multi-vendor schema — is **T1 by default**,
  no exemption, however normative its own text claims to be. Its authors cannot
  oblige anyone.
- It becomes **S1 only where a named statute, regulation or regulator's
  guidance incorporates it by reference**, and then **the citation is to that
  instrument naming the specification**, with the instrument's date — not to
  the specification alone.

This keeps C12o's original test intact ("can an organisation be held to it by
someone other than its supplier?") while removing the ambiguity: the answer
depends on a regulation, so the regulation must be in the citation. Amend C12o
and C12t accordingly. Any earlier row registering FHIR text as S1 without a
naming instrument is **over-graded**; it is not worth rewriting finished
chapters for, but place no new one that way.

## C12as — silent partial failure is a property of the consumer, not the surface

The unit row reads "failure modes and silent partial failures" as though the
second were a subset of the first. **It is not.** A silent partial failure is a
property of **the consumer's ability to detect**, not of the surface: the same
endpoint is silent to a caller that ignores its completeness fields and loud to
one that checks them. The unit is only teachable written that way.

Specifications read at source, each saying so in its own words:

- A container-orchestration API's list semantics: **"Clients should not treat
  sharded list responses as a complete representation of the resource type"**,
  with `410 Gone` on an expired continuation token.
- A search engine's API: **`allow_partial_search_results` defaults to TRUE**,
  `track_total_hits` defaults to 10,000, with `timed_out` and `_shards.failed`
  as the only signals.
- FHIR search: **"servers SHOULD ignore unknown or unsupported parameters"**
  and **"may return less than the client requested"**, with the self link as
  the only detection route, and strict/lenient handling via `Prefer`.
- A database's bulk-load path: `ON_ERROR ignore` skips unbounded rows and
  `LOG_VERBOSITY silent` **emits nothing**.

So the defaults are set to succeed quietly. **A completeness guarantee is a
promise a surface either publishes or does not, and "none published" is the
most common value.**

## C12at — the surface the inventory always omits

The five surfaces the unit names (APIs, views, file drops, queues, batch
windows) omit the one that matters most in all three sandboxes: **the
undocumented direct write path.** LEDGERWORKS's period close is bypassable by
direct insert, so the business holds a control the integration surface evades.
**Put the undocumented direct write path in the inventory before any named
interface**, wherever this corpus inventories integration.

## C14.10 — nobody has published how often integrations fail silently

Three absences, each searched and each a record gap:

1. **No published prevalence of silent partial failure.**
2. **No published reconciliation break rate.** Buy-side and payment searches
   returned causes, capacity figures, and vendor-reported auto-match rates of
   99% and ">95%" — all Grade D and mutually conflicted.
3. **No measured interface error rate for health-interoperability messages in
   the currency window.** The nearest was a 2018 surveillance study —
   16,273,963 error messages over 81 days, one submitter producing 87% — a
   **tally with no denominator**, on a blocked host. Excluded on both grounds.

Also absent: any measurement of **whether consumers read the completeness
fields their surfaces publish**. A vendor static-analysis detector for missing
pagination exists, which is a tool's existence, not a rate.

Every candidate figure was a tally, a perception survey or a self-reported
vendor rate. **The field asks practitioners to defend against a failure mode
whose frequency nobody has published**, so the local assertion suite is the
instrument, with zero-finding cells reported as upper bounds (C12ab).

## C16s — newly fetch-verified routes

`raw.githubusercontent.com/opensearch-project/documentation-website/main/_api-reference/search-apis/search.md`;
`raw.githubusercontent.com/HL7/fhir/r4/source/search.html`;
`raw.githubusercontent.com/postgres/postgres/master/doc/src/sgml/ref/copy.sgml`
(**master**, and `postgresql.org` itself stays blocked — the manual is reachable
only this way); and a UK government attendance-feed guidance path on
`www.gov.uk`, updated 2026-11-23.

## C15a (extended) — SIE 603 unit 9

Rewrite the row so silent partial failure is a detection property (C12as). Add
the undocumented direct write path to the surfaces (C12at). And the
laboratory's integration-surface inventory has **no completeness-guarantee
column**, so students will hand in endpoint catalogues: that column, with
"none published" as a permitted value, is the whole exercise.

---

# CANON v2.9j — SIE 607 ch9 rulings

## C12ap (corrected — my own entry was too absolute)

C12ap said the published attestation formats **cannot** record model, prompt or
specification provenance. Read at source, the checkable form is narrower and
more useful: **no vetted predicate names** a model, prompt or specification,
while **two generic predicates can carry one as arbitrary metadata.** So it is
**recordable but not evaluable** — a consumer cannot interpret it without an
out-of-band agreement with the producer.

That is a different and sharper claim than mine: the gap is not storage, it is
**shared semantics**. A field nobody has agreed how to read is not a provenance
scheme. The SLSA and SPDX halves of C12ap rest on hosts that now refuse, so
assert nothing from them until a primary is opened again.

Sixth correction, same direction as four of the others: **my summary was
stronger than its source.**

## C12al (partly remedied, and strengthened where it matters)

The repository front page now carries v0.4 with its own correction note, so the
"advertises superseded figures" defect is **remedied as at 2026-12-11**. Citing
the dated results file remains right practice.

But the substantive caveat gets **stronger**, from the author's own record:
**his reference implementation's consolidation path does not carry `source`
through**, and the 0.711 recovery completeness is **an upper bound under oracle
provenance** — provenance the implementation does not guarantee. So the field's
single measured recovery result is an upper bound obtained with an input the
measured system does not produce. Cite it at exactly that strength.

**This is the chapter's sharpest finding and it generalises: an internal
transformation that drops provenance defeats a provenance scheme more
completely than any attacker does.** Consolidation, summarisation, re-indexing
and migration are all such transformations, and no specification in this
corpus's reach addresses them.

## C12au — the taxonomy identifiers are current; their titles are not stable

The two entries the SIE 607 syllabus names are current as read. But in one
January 2026 document the same entry is titled **"Memory & Context Injection"
twice and "Memory & Context Poisoning" once**, another entry carries two
titles, and one slide is marked Release Candidate. So the row needs **a date
and an edition**, not a correction.

A second taxonomy carries a field the first lacks — a **maturity marker**
("Realized"), which is the only published signal distinguishing a demonstrated
technique from an anticipated one. Prefer a taxonomy that says which.

And its mitigation text states, in its own words, that filtering **"does not
replace memory access control, isolation, provenance, integrity, or
recovery"** — the architectural point in a primary's words, matching C13.2's
2026 reversal on the other taxonomy. **Two independent taxonomies now say
filtering is not the control.**

## C12av — a provenance log and a provenance assertion are different records

Left unexploited by the specification and worth carrying: the **log** serves
the responder (what else came from this source?) and the **assertion** serves
the consumer (may I rely on this record now?). They differ in holder,
granularity and retention, and a scheme built for one does not serve the other.
This is the C12-series "three readers" rule applied to retrieval.

## C16t — routes, and a ledger grade discrepancy

**Newly reachable:** `csrc.nist.gov/csrc/media/presentations/...` (PDF —
download and extract locally, never read into context);
`mitre-atlas/atlas-data` at `dist/v6/` with a checkable version field;
`OWASP/www-project-agent-memory-guard` (main); `in-toto/attestation` (main).
**404:** `OWASP/agent-memory-guard` on both branches. `genai.owasp.org` and
`owasp.org` have **no DNS**, so taxonomy editions are reachable only as
secondary renderings — record them as such.

**Ledger discrepancy, recorded for the return cycle:** the condensed index
grades `CASE-prompt-cache` B where the source chapter and the C12p correction
give A, conflicted. The agent used the higher reading and flagged it. The
condensed index now carries grades, but rows condensed **before** this wave
carry whatever the lossy version produced — treat a condensed grade that
disagrees with a source chapter as the source chapter's.

## C15a (extended) — SIE 607 unit 9

The row **names the store and omits the write path**, which is the only half a
data-contracts volume can act on. It has no element on the **internal
transformation that drops provenance** (C12al), which is the unit's sharpest
available content. And the laboratory programme has **no drill for unit 9**, so
the integrity suite the chapter builds has nowhere to be exercised.

---

# CANON v2.9k — SIE 601 ch9: the amplification claim may not be measured at all

## C13.3 (extended, and this is serious) — the signature finding is taught from a characterisation, not a measurement

Two findings, both from attempts to reach the primary:

**1. The primary is unreachable by three independent routes.** The programme
teaches its signature finding from **the publisher's characterisation of its
own data**, with the methodology section unread and the unit of analysis
unverified. That is now the grading position, written into the chapter rather
than hidden.

**2. Nothing in the report, as rendered, measures amplification.** No
interaction term, no within-organisation comparison, no differential-effect
estimate appears in any reachable rendering. The visible apparatus is **a
cluster analysis (seven team profiles) plus a seven-capability model**. **A
cluster describes co-occurrence, not direction.** So "AI amplifies the delivery
system it lands in" is a reading of a cluster structure, not an estimated
effect.

**The sharpest correction, and the best analysis this wave produced: the only
measured heterogeneity in this corpus runs the OTHER WAY at the individual
level** — **27–39% gains for juniors against 8–13% for seniors** in the pooled
field trials, corroborated by the earlier controlled experiment. **"AI
amplifies the strong" is false at the level most readers picture.** The
organisation-level claim is a different claim about a different unit of
analysis, and the two are routinely conflated — including by this syllabus,
which teaches the claim in **two separate units**.

Grade verdict: **B is justified for the instrument, too generous for the
claim.** Treat the amplification finding as a hypothesis with cluster-level
support, never as a measured mechanism, and say which unit of analysis any
version of it refers to.

## C12aw — my own hypothesis was unmeasured and ran the wrong way

My brief asserted that the organisations most eager to buy are the least able
to absorb. **It is unmeasured**, and the one quantified cross-tabulation
located (a vendor benchmark, Grade D) runs **the other way**. The agent
dropped the population relationship and rebuilt the selection rule on
**consequence asymmetry** instead — the cost of accepting a bad engagement
exceeds the cost of declining a good one — which needs no population claim.

That changed the chapter's argument, correctly. **A plausible mechanism in a
brief of mine is a hypothesis to test, not a premise to build on**, and this is
the clearest instance yet of an agent catching me supplying one.

## C14.11 — nobody has validated a readiness instrument against outcomes

Five absences, each searched, each a record gap:

1. **No readiness or maturity instrument validated against outcomes.** A 2021
   peer-reviewed systematic review validates **design models** — whether a
   maturity model is well constructed — **not predictions**.
2. **No study that engagement-acceptance screening reduces failure**, here or
   in audit, where a quality-management standard **mandates** the acceptance
   decision. A mandated decision with no evidence it works is the same shape as
   C14.7's consequence ladder.
3. **No field experiment** with baseline organisational capability as a
   moderator — which is precisely the study that would test amplification.
4. **No named organisation's documented decline on readiness grounds.**
5. **No measurement** that the eager-buyer relationship exists in either
   direction.

So a practitioner is asked to assess readiness with instruments nobody has
shown predict anything, and to decline work on grounds no published decision
demonstrates. Teach the decision as a **consequence-asymmetry judgement with a
written record**, not as an assessment with predictive validity.

## C16u — hosts

**Newly unreachable (no DNS through the proxy):** `services.google.com` (holds
the report PDF — hence the three-route failure above), `blog.google`,
`www.sei.cmu.edu`, `apps.dtic.mil`, `www.frc.org.uk`. Six of eight fetch
attempts in that chapter returned nothing on DNS failure; two documents cost
five attempts. **Confirmed working:** `www.gov.uk` serves long HTML in full via
the **fetch offset parameter** (200,000 of 260,011 characters read); the
**bare-identifier PMC form** works through the fetch tool.

Where a long document is read in part, **bound every absence claim drawn from
it to the portion read**, in the text and in the register. Both of that
chapter's absences are so bounded.

## C15a (extended) — SIE 601 unit 9

The unit's evidence-base line still reads "throughput up, stability down",
which C13.3 corrects. The row implies the engagement-selection implications
follow from the finding; **they do not** — they follow from the finding **plus**
audited governance absences **plus** a consequence-asymmetry argument, which is
a Grade C composition and must be written as one. The unit has no element on
**what a decline obliges** (the hand-off to unit 10 on duty of care), and the
laboratory has no engagement-selection exercise although the studio deliverable
presupposes the decision was taken. Add the decision record to the studio
portfolio.

---

# CANON v2.9l — SIE 617 ch9: the amplification claim, tested

## C13.3 (resolved) — half replicates, and not the half the syllabus teaches

The question posed to this chapter was whether the amplification finding
replicates on evidence independent of the unreachable survey. **Answer: the
loss claim replicates; the amplification claim proper does not.**

**The loss claim replicates, on independent quasi-experimental evidence.** A
2026 study of **806 adopting repositories under matched staggered
difference-in-differences** gives lines added **+28.58%**, warnings
**+30.26%**, complexity **+41.64%**, commits not significant, and velocity
**transient** (+281.3% lines in month 1) while the quality costs **persist to
month 6**. It also prices the mechanism: adoption raises lines added to about
**1.84× baseline**, cancelled by roughly **5× warnings or 3× complexity**.

**The amplification claim proper does not replicate.** **No study stratifies by
delivery capability measured independently of the outcome.** A 2026 simulation
gives the reason: detecting moderation needs roughly **an order of magnitude
more units than the main effect**. So the claim is not refuted — it is
**untested, and expensively so.**

**The measured moderation is ASYMMETRIC, and the syllabus's version is
symmetric.** Prior tool exposure moderates **benefits but not risks**: commits
**+36.25% against +3.06% (not significant)**, while complexity rises
**+34.85% against +42.87%** either way. **A team expecting its maturity to
shield it from the quality cost is contradicted by the only quantified
moderation available.** The delivery system protects the gain, not against the
cost. That is the opposite of what the unit implies.

**Grade: B is right for the loss half, over-graded for the moderation half**
(Grade C, an unvalidated hypothesis). **No Grade A row exists in the chapter** —
the unit has no binding instrument, and two peer-reviewed quasi-experiments
were held at B because **their own three estimators disagree in sign on two of
five outcomes.** That is the correct handling of a disagreeing primary.

**Independence caveat, recorded rather than buried:** three of the strongest
keys share authors, so they **extend** rather than independently replicate. One
genuinely separate group's result corroborates (core reviewers **+6.5% review
load, −19% own output**). Say which when citing.

## C13.14 — a primary disagreeing with itself, third instance this run

The 806-repository study's **discussion cites 25.1% and 25% average complexity
increase to its own tables, while the table as printed reports 41.64%.** Use
the table figure, record the discrepancy, and **do not let a later chapter cite
the discussion's number as the table's.**

With the "up to 15 times / up to a factor of 13" case (C12aq) and the
irreconcilable denominators of C12ac, this is the third. **Check a figure
against the table it claims to come from.** An internal inconsistency in a
primary is not rare enough to treat as an anomaly.

## C14.12 — nobody measures the thing the unit is named for

**No published measurement that these tools increase the share of delivered
work nobody wanted.** Every instrument in the record measures volume,
complexity, warnings or review load. Searched: adoption quasi-experiments,
enterprise telemetry, meta-analyses and systematic reviews, vendor
delivery-metrics reporting, post-incident accounts.

**"Building the wrong thing faster" is a value claim, and the field has no
instrument for it.** Gap in the record, not the search. Teach the measurable
proxies and name what they do not capture.

## C12ax — the cheap step is not the expensive step

The mechanism, which belongs to this volume and nowhere else: if generation is
cheap and specification is not, **the binding constraint moves to specification
quality**, and a team that does not notice spends its new capacity producing
more code against an unexamined specification. This is the unit's only
mechanism and the only part of it this volume can evidence — and **the
specification dimension is absent from the syllabus row.**

## C16v — a route that reaches refused primaries

**A research group's publication PDFs on the `master` branch of its
`*.github.io` repository**, read through `raw.githubusercontent.com` and
extracted locally with `pdftotext`. This reached two primaries that both
`arxiv.org` and the group's own `cmustrudel.github.io` (no DNS) refuse.
Extends C16b beyond `_posts/`. Newly blocked: `cmustrudel.github.io`.
`huggingface.co/papers` 404'd for three more identifiers.

## C15a (extended) — SIE 617 unit 9

**The row fuses two claims with different evidence and opposite directions of
support, and quotes a sentence that is not in the cited report.** Recommended
replacement: *"both sides measured — throughput at the unit of construction
against rework, escape and review latency at the unit of delivery — with the
moderation claim taught as an open question, and the specification mechanism
named: the cheap step is not the expensive step."* The unit also implies the
delivery system protects **against the cost**; the measured moderation says it
protects **only the gain**.

---

# CANON v2.9m — SIE 615 ch9, and a sequencing defect in my volume plan

## C17b — THE PLAN SPENT UNIT 9'S EVIDENCE IN UNITS 1–8

SIE 615's three strongest inter-agent cases — agent-to-agent discovery
privilege inheritance, the marketing-application token campaign, and the
agent-intrusion rotation decision — were **all at four placements before unit 9
was written**, which is the unit that needs them. The chapter taught them as
constraints and evidenced its claims from protocol advisories instead.

**That is a defect in my volume plan, not in any chapter.** I set a
four-placement ceiling per volume and then briefed waves in order, with no
reservation of a case for the unit whose subject it is. Early units spent the
corpus's best evidence on their own arguments, legitimately, and the later unit
inherited the bill.

**The rule from now on, for units 10, 11 and 12 of every volume:** before
briefing a wave, read the REMAINING units' rows and reserve any key whose
subject is plainly theirs. A key reserved is stated in the brief as reserved,
with the unit it is held for. This cannot be applied retrospectively — the
placements are spent — but it governs the rest of the run, and a volume plan
built again should allocate evidence to units before writing any of them.

## C16h — third independent confirmation, with the sharpest instance yet

Three additions, same direction: **AC-4 is absent from the LOW baseline, and
AC-4(21) and IA-9 are in none of the three.** So **authenticated service
identity — the first control this unit recommends — is an obligation
nowhere.** The HIGH profile's 5.1.1 / 5.2.0 metadata mismatch recurs.

Three agents, three families, three confirmations. **The catalogue is a
vocabulary, not an obligation set**, and a chapter recommending a control
should say whether any baseline requires it.

## C13.2 and C12ap — both confirmed independently

The 2026 reversal on filtering confirmed from the primary a second time, so
C13.2's v2.9f correction is settled. C12ap confirmed in its **corrected**
(v2.9j) form — recordable, not evaluable — with one addition: **a runtime-trace
predicate exists, scoped to build operations with an identified monitor.**

## C12ay — the smallest grant can hold the largest radius

A blast radius is the set of records a compromised component can reach, and it
is the **union of the authorities of every component that trusts it
transitively**. So **the component with the smallest grant may hold the largest
radius** if many components consume its output — and a privilege audit that
ranks components by their own authority **ranks the wrong thing**.

Carried at **Grade C as a composition** over three separately graded pieces
(measured topological sensitivity; incidents where the narrow-grant component
had the wide radius; instruments that compute only the forward direction) —
and the chapter says so rather than implying a measurement. **That is the
correct handling of a true claim with no single source.**

## C14.13 — the field has no blast-radius arithmetic

**No published method for computing a blast radius, no measurement of one for a
named deployment, no instrument that ranks components by in-degree or by
consumers' authorities, and no measurement of time-to-establish-reach after an
agent compromise.** Searched: vendor writing (excluded, Grade D), trade-body
commentary, agent-dependency-graph preprints, 2026 post-incident accounts,
threat intelligence, the catalogues. Each gap needs the operator's own
boundary, which is why nobody publishes it — the same structural shape as
C14.4, C12aa and C14.3.

So the unit must **supply the arithmetic**, which is a change of kind the
specification does not signal.

## C16w — two route traps worth more than the routes

1. **A moved project 404s on every entry path**, because the repository changed
   organisations — its README says so, and nothing else does. Read the README
   before concluding a path is wrong.
2. **`huggingface.co/papers/<id>` served two pages carrying the ABSTRACT
   ONLY.** A 200 from that route is **not** a full read and must not be graded
   as one. This is new and it matters: every chapter in this run has used that
   route, and a grade of A for "read at source" is wrong if the page held only
   an abstract. Check for body text before grading.

Newly reachable: `raw.githubusercontent.com/a2aproject/A2A` (main), the 2026
final taxonomy directory, `in-toto/attestation/main/spec/predicates/`, and
advisory-database `2026/10` paths.

## C12o × C12t — return-cycle item from this chapter

`CASE-mcp-auth` sits at four placements and `placements.py` exempts it as S1,
but under the v2.9i resolution a **multi-vendor open specification is T1 with
no exemption** unless a named instrument incorporates it. The agent took the
conservative reading, did not place it, and registered the A2A specification as
T1 for the same reason. **Correct handling.** Any S1-annotated row that is a
specification rather than a statute or regulator's instrument is over-graded
and carries an exemption it should not.

## C15a (extended) — SIE 615 unit 9

The row **assumes a blast radius is a known quantity to teach**; it has no
published definition, method or measurement (C14.13), so the unit must supply
the arithmetic. "Trust between components" invites exhortation where the
implementable set is four checks — and the unit should say that **the baselines
require none of the first**. And the volume plan's sequencing defect (C17b)
means this unit's own best evidence was spent before it.

## C12o × C12t — what the v2.9i resolution costs, counted

Audited across the corpus: **eleven S1-exempt rows are specifications rather
than binding instruments**, and the exemption they carry is the one v2.9i
withdrew. Counted honestly, worst first:

- **`CASE-fhir-r4-spec` at EIGHT placements in SIE 603** — double the ceiling,
  under an exemption it no longer qualifies for.
- **`CASE-mcp-auth` at FOUR in SIE 615** — at the ceiling, which is why that
  chapter's agent declined to place it.
- `CASE-fhir-security` at three in SIE 607; `CASE-fhir-conditional-create` at
  two in SIE 613 and one in SIE 603; `CASE-rfc8693-delegation` at two in SIE
  603 and one each in SIE 611 and 617; `CASE-rfc8693` and
  `CASE-fhir-search-semantics` at one each.

**These are not rewritten.** The placements are spent whichever rule applies,
and rewriting eight sections of finished chapters to satisfy a reclassification
is the grade-inflation-in-gate-form failure with the sign flipped. `placements.py`
now prints an explicit `?? S1 EXEMPTION UNCERTAIN` line for every such row,
with its count and whether it is over the ceiling — because the lesson of the
condensed-index defect is that **a loud flag is worth more than a quiet
recount.**

For the return cycle: either find the regulation that incorporates FHIR by
reference in a named jurisdiction, cite that instrument alongside, and the S1
grading stands; or re-site placements. The first is likely available and is the
better fix, because the chapters' claims are about what the specification
requires of an implementer, which is exactly what a regulation incorporating it
makes binding.

**My rule change created this, not the agents.** A rule tightened mid-run makes
earlier work non-conforming, and that cost belongs in the record beside the
rule.

---

# CANON v2.9n — SIE 613 ch9 rulings

## C16h — fourth confirmation, and it qualifies my own v2.9a recommendation

Three findings, read from the resolved baselines (149 / 287 / 370):

1. **PE-14 is in all three baselines, and its guidance directs it "primarily"
   at data centres and server rooms.** So the one universal environmental
   obligation **points away from the kiosk, the corridor and the stock room** —
   exactly where this programme's devices live.
2. **SI-13, CP-12, CP-13 and SI-17 appear in NO baseline at any level.** That
   **qualifies v2.9a**, where I recommended CP-12 (Safe Mode) and CP-13
   (Alternative Security Mechanisms) as available to any volume: they are
   available as *vocabulary*, but the whole degraded-mode family is
   **tailoring-only**, so no chapter may present them as obligations. My own
   recommendation needed this correction.
3. **MA-2 is in all three and names "scanners, copiers, and printers"** — the
   capture chain's one unambiguous obligation, and the only hook a practitioner
   has for maintaining capture hardware.

The HIGH profile's 5.1.1 title against its 5.2.0 `version` field confirmed
independently a second time.

## C12az — the capture device sets a ceiling no model raises

Measured, with the conditions stated:

- A single-board-computer pose study across **135 configurations at 21 °C
  ambient** reached **77.4 °C peak with the throttle flag never raised**, and
  the authors state long runs were untested — a latency span of **8 ms to 1,350
  ms** across configurations.
- An embedded accelerator over **30 minutes above 30 °C** fell **39.2 → 36.1
  FPS**, which is **7.9%** against the paper's own stated 8–12%, and the figure
  appears in one table only.
- The vendor's own documentation states the trade in its own words: **"we trade
  a short period at 1.4 GHz for a longer period at 1.2 GHz"**, with an 85 °C
  limit and progressive throttling from 80 °C, a **shared USB and fan current
  limit**, 4.63 V undervoltage logging, and **peripheral current invisible to
  the power-management chip.**
- Capture-side evidence: a **613,868-administration** barcode study; a
  screening trial at **8.3% against 38% ungradable** (arms confounded, stated);
  a four-service speech audit at **52.6% against 5.0%** with **capture
  conditions unreported**, which is the chapter's point about itself.

**A throttled device is an impairment, not an outage**, which connects to
C12aa's finding that 82% of consequential events are impairments. And a
recognition figure whose capture conditions are unreported **cannot certify a
deployment** — the C12am argument, one layer down.

## C12ba — a rendering attributing one group's figures to another's paper

A search rendering attributed an 85% accuracy figure and a 5–8 m → <1 m range
drop to a prototype evaluation. **Both are other groups' work, cited in that
paper's discussion.** Corrected before use.

Third instance of this class (with C12w's two). **A figure found in a paper's
discussion may belong to a different study.** Check whether the paper is
reporting or citing.

Related: a multichannel-enhancement review whose **figures are internally
inconsistent** — none asserted (C13.14's rule, fourth instance this run).

## C14.14 — capture-side rates are unmeasured where deployments need them

**No measured read rate for a named production RFID installation** with stated
tag population, orientation and antenna geometry — the search returned a
vendor application note, a patent and a 2008 pilot. **No measured error rate
for camera-based attendance capture in a named school deployment.** Newly
blocked and holding candidate primaries: `rfid.auburn.edu`, `www.st.com`,
`core.ac.uk`, `digitalcommons.georgiasouthern.edu` (all 403).

## C16x — routes

**Newly reachable:** `raw.githubusercontent.com/raspberrypi/documentation` on
**master** (every `develop` path 404s); `ico.org.uk/action-weve-taken/
enforcement/<slug>/`; the three SP 800-53B resolved-profile JSON paths.

## C15a (extended) — SIE 613 unit 9

The row lists **seven co-equal items**, but "kiosks" is an **enclosure and a
position**, not a device class — and the enclosure is what makes the thermal
and power budgets measurable, so it should be named as the **unit of
specification**. **Capture devices carry the unit's only unrepaired argument
and belong before the accelerators.** And the laboratory's edge build asks for
privacy-by-design and offline buffering but **no capture-side measurement**, so
students will report the recogniser's accuracy: it should require the
ungradable or unread fraction **measured at the installed position** first.

---

# CANON v2.9o — SIE 611 ch9: the regulatory unit, read at clause level

## C13.15 — three specification errors in the corpus's only Grade A unit

Read at source, clause by clause:

1. **The annex point on education has FOUR entries, and the unit row
   summarises three.** The omitted entry and a steering clause in another both
   **bite in a school**. A unit teaching scope cannot omit a quarter of the
   scope it teaches.
2. **The row pairs the human-oversight article with the impact-assessment
   article as if they bound one party.** They do not: the first binds the
   **provider**, the second only **public-law and public-service deployers**.
   A student taught them as a pair will attribute an obligation to the wrong
   party, which is the single most consequential error available in this unit.
3. **The dual-control provision and the minimum-log-content provision apply
   only to one Annex III point — and it is not education.** So neither reaches
   this programme's named high-risk domain. Two provisions this corpus has
   leaned on do not apply where it applies them. Check scope before citing a
   provision, every time.

Canon **C13.8's identifier for the amending regulation could not be verified**
and is asserted nowhere.

## C12bb — the human-oversight provision obliges a person, not a system

The question put to this chapter was whether the provision specifies anything a
**system** must do. Answer, from the text: **no.** Its sub-paragraphs specify
**states of a person** — understanding, awareness of automation bias, correct
interpretation — and the deployer article puts **competence, training,
authority and the organisation of resources** with the deployer.

**So the provision creates an obligation a well-built system cannot discharge
alone.** That is the determinism-boundary lesson in its strongest form, and far
better teaching than a paraphrase. It also inherits unit 8's unresolved
objection: a validator strong enough to catch what matters may have to encode
the judgement the model supplied, and **no measured deployment exists either
way**. Named as an open question in the chapter, not resolved.

## C12bc — three instruments, three grades, and only one earns A

- **The regulation: Grade A** at clause level, read at source though through a
  rendering — the official route still returns HTTP 202 with zero bytes.
- **The voluntary framework: Grade B from a publisher abstract**, its full text
  unreachable on every route (C16p).
- **The management-system standard: Grade C from renderings only.** Assert only
  the agreeing parts — that its clauses are auditable, its Annex A control
  count, and the Statement of Applicability — and **teach the renderings'
  disagreement about the number of objectives as a fact about the field's
  access to its own foundations** (C12ac).

So the unit's Grade A marking is justified for one instrument of three. **A
unit's grade is the grade of its weakest load-bearing instrument, not its
strongest.**

An oddity recorded and unresolved: the framework's own programme page **renames
it** while its publication record keeps the original title and number. Do not
assert either name without saying which source carries it.

## C12bd — four timetable claims unverified, and the rule-making disagrees with itself

Not verified, and therefore not asserted: the amending instrument's own
official text; **whether any harmonised standard is yet officially referenced
— the Commission's own policy page and its own FAQ disagree**; whether the
scope guidelines exist; and the contents of a draft template. The draft
template and a national framework draft of 2026-12-09 are registered under
C12x with the exemption withheld.

**When a regulator's own two pages disagree about whether a standard exists,
that disagreement is the citable fact.** Do not resolve it by choosing.

## C16y — routes

**Newly reachable:** `digital-strategy.ec.europa.eu` (policy pages, FAQ,
consultation listings); `artificialintelligenceact.eu/annex/<n>/` alongside
`/article/<n>/`, with the rendering's **amendment markers** usable.
**Newly blocked, 403:** `www.iso.org`, `airc.nist.gov`, **`tsapps.nist.gov`**
(this settles C16m's open question and removes the route to the framework's
full text), `ai-act-service-desk.ec.europa.eu`, `edri.org`. EUR-Lex unchanged:
HTTP 202, zero bytes.

## C15a (extended) — SIE 611 unit 9

Fix the three errors in C13.15. The unit **implies the oversight article is
dischargeable by design**; it is not (C12bb), and the honest lesson is the
opposite. The unit's Grade A marking should fall to the weakest load-bearing
instrument (C12bc). Unit 10's audit-evidence material is set up by the
log-scope gap and not pre-empted.
