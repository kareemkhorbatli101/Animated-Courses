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
