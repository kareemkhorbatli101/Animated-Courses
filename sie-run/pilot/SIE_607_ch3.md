# Chapter 3 — Semantics in legacy systems

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 3 of 12 · **Learning outcomes addressed:** LO1 (primary), LO4, LO6
> **Status:** draft, 2026-12-10

The previous unit supplied the data contract and its entitlement clause. This
chapter addresses what makes both hard against a system of record: a contract
can only state semantics someone has recovered, and in a legacy schema nobody
wrote them down. They sit in the column name, the constraints applied and not,
the writing code, the reports that read it, and the memory of staff who may have
left. The chapter settles what a field name is evidence of, how one field
carries several meanings, how value sets and nulls accumulate unstated rules,
what a process change does to a column nobody touched, and which recovery
methods establish what.

At the end of it a reader can take an undocumented column and write a
semantics statement carrying a method, a date and a grade per clause; can locate
the era, tenant and subtype boundaries inside one field; can say which part of
its history is unrecoverable and what that forbids; and can explain why handing
recovery to a probabilistic component yields a confident answer rather than a
failure.

## 3.1 What a field name is evidence of

```yaml
id: SIE607-03-01
title: What a field name is evidence of
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-02-01]
cases: [CASE-dbt-contract (P2), CASE-odcs-v3 (P2), CASE-bird (P1)]
artefact: ART-607-03-A
outcome: LO1
durability: durable
review_by: 2029-06
```

A column in a system of record carries four descriptions, and they are
independent of one another. The **name** is a claim made by one person on one
day, usually before the system had its current users, and never re-asserted
afterwards. The **declared type** bounds the representation and says nothing
about the referent: `numeric(10,2)` is as true of a currency amount as of a
weight in kilograms or a scale factor. The **declared constraint** bounds the
admissible values, and in legacy schemas it is typically weaker than the rule
actually in force, because the rule was enforced in application code or not at
all. The **meaning in use** is the only one that governs an answer: it is the
set of decisions that produced the values now present in the column, across
every era and every writer the system has had.

Contract tooling validates the first three and cannot evaluate the fourth. A
transformation framework's model contract with `enforced: true` requires every
column's name and `data_type` and fails the build on mismatch, producing a table
that names the definition type, the contract type and the reason; a primary-key
constraint is definable but not enforced, and is therefore not part of what the
contract guarantees, while `not_null` is enforced [C, current at 2026-12,
transformation vendor documentation]. The open data contract standard is the
same shape at the specification level: thirteen top-level sections, four
required properties, `classification` as free text, and no field expressing a
row predicate or a column mask [C, 2025–2026, open standard]. Neither carries a
slot for the sentence that matters — *this column means X, recovered by method
Y on date Z, at evidence grade G* — and the absence is not an oversight of one
tool. A schema language describes shape, and meaning is not shape.

The strongest available evidence that names and types underdetermine meaning
comes from the benchmark literature, where it was discovered as an obstacle
rather than argued as a thesis. The BIRD text-to-SQL benchmark was built
because earlier benchmarks "concentrate primarily on database schema, leaving
database contents largely unexplored"; it ships 12,751 question–SQL pairs over
95 databases spanning 37 professional domains and 33.4 GB, and alongside each
question it ships an `evidence` field holding "the external knowledge evidence
annotated by experts", because the schema alone does not determine the correct
query [B, 2023, benchmark construction, project repository read directly]. The
benchmark's own human baseline on the development set, reported with that oracle
knowledge supplied, is 92.96 per cent execution accuracy against 54.89 per cent
for the strongest model at publication [C, 2023, figures via search-index
rendering; the preprint host was blocked]. Read structurally rather than as a
model-capability result, the design concedes the point of this chapter: the
expert annotation exists because the meaning had to be recovered and written
down before anyone, human or model, could answer.

The practical discipline follows from treating a semantic statement as a claim
of fact rather than as documentation. Ground truth recovery (SIE 603, unit 10)
produces statements, and a statement without a method and a date is not usable
in a contract, because nobody can tell later whether it was measured, inferred
or remembered. Three columns in MERIDIAN illustrate the four descriptions
pulling apart. `grades.legacy_scale` is named as a scale indicator, typed
boolean, constrained not at all, and used — on inspection of the rows — to mark
which of two marking conventions a row's `score` was recorded under, with a
third convention from a brief period marked by neither value.
`students.preferred_name` is nullable, and the null does not mean "no preferred
name": it means the field was absent from the intake form before a given year.
`fee_ledger.reconciled` is a flag whose name asserts a state and whose use
excludes 4,000 historically unbalanced rows from the reconciliation report. In
all three cases the name is the least reliable of the four descriptions, and in
all three it is the only description a retrieval layer sees.

### Questions

1. **(applied)** On MERIDIAN, write the four descriptions — name, declared type, declared constraint, meaning in use — for `grades.legacy_scale`, `attendance.session_code` and `fee_ledger.reconciled`. For the fourth description, state the method you used and the date, and mark any statement you could not establish.
2. **(evidence drill)** A colleague cites the 92.96 per cent human baseline as evidence that "humans understand legacy schemas". Grade the claim, state what the figure actually measures, including the condition under which it was obtained, and write the corrected sentence.
3. **(judgement drill)** A contract gate can enforce column names and types today, and nothing else. You have one sprint. Decide whether to spend it widening enforcement to a semantics statement that no tool can check, or on profiling three fields properly, and state what your choice gives up.

## 3.2 One field, several meanings: era, tenant, subtype

```yaml
id: SIE607-03-02
title: One field, several meanings — era, tenant, subtype
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-03-01]
cases: [CASE-sap-cta (P1), CASE-gao-suspense (F1), CASE-onc-match (M1)]
artefact: ART-607-03-B
outcome: LO1
durability: durable
review_by: 2029-06
```

An **overloaded field** carries more than one meaning in the same column, with
the discriminator held somewhere other than the row. Three axes recur, and they
compose.

**By era.** The values written before some change in rule or process answer a
different question from those written after it, and the change is recorded, if
at all, in a release note. The boundary is a date, and the date is not in the
schema.

**By tenant or site.** A column generic enough to ship to every customer gets
repurposed by each of them. This axis now has a measurement. A 2025 study of
enterprise data-engineering tasks compared model performance on a public table
benchmark with performance on an enterprise vendor's own customer data and
reported a substantial drop; for the customer-defined columns specifically — the
extension fields each customer fills with its own meaning — F1 scores were near
zero, and scaling the label set from 200 semantic types to the 5,089 in the
vendor's actual system lowered scores further [B, 2025, enterprise ERP vendor's
customer data, peer-reviewed venue; figures via search-index rendering of the
paper, host blocked; authors employed by the vendor whose data was used]. The
finding is about model behaviour, but the artefact it exposes is the schema:
customer-defined columns are the mechanism by which one shipped field becomes
several thousand local meanings.

**By record subtype.** One table serves several kinds of record, and a column is
meaningful for only some of them. The accounting instance is the account whose
posting behaviour has drifted from its stated purpose. A national audit office's
2021 examination of a defence department's suspense accounts — accounts intended
to hold transactions temporarily while their correct destination is determined —
found that unreliable financial information results when suspense-account
transactions are not properly recorded, and that clean-up initiatives had not
identified and addressed the root causes of the control deficiencies [B, 2019–2021,
federal defence accounting, national audit office; report PDF blocked in this
environment, findings via search-index rendering, graded down from Grade A].
The pattern generalises: an account's name describes what it was opened for, and
its balance describes what has been posted to it, and no constraint links the
two. LEDGERWORKS carries three accounts in exactly this condition.

**Identity is the overload with the worst consequences for retrieval**, because
it determines not what an answer says but whose record it concerns. MERIDIAN
carries two legacy identifier schemes and duplicate student records across them.
The sector analogue is patient matching, where a 2014 national health-IT report
identified inconsistent formatting of names and addresses as a principal driver
of unmatched records; secondary accounts of the same programme's work put
average duplicate-record rates near 8 per cent, higher in large systems, and
report match rates as low as 50 per cent between organisations using the same
records vendor [C, 2014, US health IT, government report with figures taken from
secondary renderings; the primary PDF host was blocked]. The 2014 date is beyond
the currency window for current practice; it is used here as a pattern, paired
with the 2025 enterprise-column measurement above, and the pattern is that
identity overload is a property of accumulated administrative data rather than of
any one vendor.

For a permission-aware retrieval layer, each axis has a distinct failure. Era
overload produces answers that silently mix populations. Tenant overload
produces an answer correct for one site and wrong for another from the same
index. Subtype overload produces an answer that is arithmetically right and
about the wrong thing. Identity overload produces an answer about the wrong
person, and — because entitlements are evaluated against an identifier — it can
also produce an answer the requester was not entitled to, with every access
check passing. That last case is the confused deputy (unit 1) reached through
the data model rather than through the credential: nothing in the identity
topology is wrong, and the disclosure happens anyway because two identifiers
denote one person and the entitlement was attached to only one of them.

The contract consequence is that an overloaded field cannot be described by a
single semantics statement. It needs one statement per segment, each with its
own discriminating predicate, and an explicit statement for the residue that
matches no segment. Where the discriminator cannot be reconstructed, that is
the finding, and it belongs in the permitted-uses clause as a prohibition
rather than in a footnote.

### Questions

1. **(applied)** On MERIDIAN, identify every student appearing under both legacy identifier schemes, and for one such student show what a retrieval answer to "list all absences" returns under each identifier. Then state which of the two rows a guardian entitlement is attached to.
2. **(case extension)** Take the enterprise customer-defined-column finding and change one variable: the column names are not customer-defined but centrally defined and re-used locally for different purposes. State which recovery method from this chapter still works and which fails.
3. **(diagnostic)** `print: drop` — Given a table with one `status` column, rows from 2014 to 2026, and a vendor release note dated 2019 announcing a new workflow, state the minimum additional information needed before any count grouped by `status` can be reported across the whole range.

## 3.3 Value sets that grew, and nulls that encode a rule

```yaml
id: SIE607-03-03
title: Value sets that grew, and nulls that encode a rule
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-03-02]
cases: [CASE-odcs-deprecation (P2), CASE-dfe-attendance (P2), CASE-k8s-compat (P2), CASE-dqd (P2), CASE-kahn (P2)]
artefact: ART-607-03-A
outcome: LO4
durability: perishable-24m
review_by: 2028-12
```

Status and flag columns are where a schema's history is most legible, because
their permitted values grow by accretion and almost nothing is ever removed. A
value is added when a new case arises; the rows already written keep the value
that was available when they were written; and the old value is retained in the
permitted set because deleting it would invalidate history. The result is a
column whose value list is a chronology, and whose correct interpretation
requires knowing which values were available — and what they then meant — in
the period a given row was written.

Standards bodies behave the same way, which makes their published artefacts
usable as evidence of the mechanism. The open data contract standard applies
deprecation to itself: its `apiVersion` property enumerates eight versions from
v2.2.0 to v3.2.0, `dataProduct` is marked "DEPRECATED since v3.1.0", the array
form of `team` is deprecated in favour of an object with the note that the old
form "will be removed in ODCS 4.0", and one service-level field reads
"DEPRECATED SINCE 3.1. WILL BE REMOVED IN ODCS 4.0" [C, 2025–2026, open
standard, canonical schema read directly]. Every one of those is a permitted
value or structure that remains valid while meaning something different from
the form that replaced it.

The statutory case is sharper, because the meaning changes on a date fixed in
law and the field does not move. England's school attendance registers were
re-specified by regulations in force from 19 August 2024, with accompanying
statutory guidance from the same date. The code set changed rather than merely
expanded: the `H` code for authorised holiday was retired and holiday absence
moved under `C`; the `B` code was narrowed to approved educational activity; a
`Y1`–`Y7` family was introduced for absence the pupil could not avoid; and the
`#` code ceased to be usable for staggered starts [C, 2024-08, England,
statutory instrument and departmental guidance; the primary legislation host was
blocked in this environment and the detail is taken from local-authority and
school-information-system vendor renderings, which disagree on the operative date
— one gives 1 August 2024 against 19 August 2024 in the others]. A system that
stores the code string and not the code set version therefore holds a column in
which `C` before the boundary and `C` after it are different facts, and in which
the disappearance of `H` is not a data-quality problem to be cleaned. MERIDIAN's
`attendance` table has the same structure for a different reason, and the drill
in the laboratory programme turns on noticing it.

**Requiredness and nullability are semantic content, not mechanical detail.** The
clearest published statement of that comes from a large open-source project's
API change policy, which defines a compatible change as one that does not change
existing semantics, "including: the semantic meaning of default values *and
behavior*", the "interpretation of existing API types, fields, and values", and
"which fields are required and which are not" [C, project policy text read
verbatim from the project's own repository, current at 2026-12]. In a legacy
schema the inverse holds: a nullable column whose nulls are concentrated in one
period, one site or one record subtype is a rule that was never written as a
constraint. The null is doing the work of a discriminator. Recovering what the
null means is a separate exercise from recovering what the populated values
mean, and conflating the two is how a retrieval answer acquires a denominator it
should not have.

Measurement practice in one regulated sector shows what this looks like when it
is institutionalised. An open-source data-quality tool for a common clinical
data model runs parameterised check types against an instance; the descriptions
file for the current model version carries 27 check types across table, field
and concept level, organised by a published data-quality terminology into
verification and validation contexts and conformance, completeness and
plausibility categories, and instantiating them against a model version resolves
to approximately 4,000 individual checks [C, current at 2026-12, open-source
clinical data-quality project, check descriptions read directly from the project
repository]. Three of its field-level checks — `isRequired`,
`measureValueCompleteness`, `sourceValueCompleteness` — measure completeness as a
proportion rather than asserting it, and most checks carry the severity
`characterization` rather than `fatal`, which encodes the right doctrine:
profiling output describes a column, it does not adjudicate it. The taxonomy
itself is from a 2016 peer-reviewed harmonisation paper, cited here as the
implementing project cites it [B, 2016, health-records research; the article
itself was not opened, so it is graded down from the Grade A a peer-reviewed
framework would otherwise carry].

The contract clause that follows has three parts for every coded column: the
value set in force, with the date from which it has been in force; the
predecessor value sets and their boundary dates; and a statement of what a null
means in each period. Where the predecessor set cannot be established, the
clause says so and the permitted-uses clause forbids aggregation across the
boundary.

### Questions

1. **(applied)** On MERIDIAN, produce the value-by-period table for `attendance` codes: every distinct value, first and last appearance, and monthly frequency. Mark each value as current, superseded or unexplained, and state for one unexplained value what evidence would settle it.
2. **(judgement drill)** A coded column has eleven permitted values; six appear in fewer than 50 rows, all before 2019, and no documentation survives. The retrieval layer is due in three weeks. Decide what the contract says about those six values, and state the cost of each option to the answers the system will give.
3. **(evidence drill)** Two circulating sources give different operative dates for the attendance-code change. Grade the claim as it stands, state what a Grade A citation would require, and write the sentence you would publish without the primary text.

## 3.4 When the process changed: granularity, dates, units and scales

```yaml
id: SIE607-03-04
title: When the process changed — granularity, dates, units and scales
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-03-03]
cases: [CASE-mco (F1), CASE-ucum22 (P2), CASE-dqd (P2)]
artefact: ART-607-03-C
outcome: LO4
durability: durable
review_by: 2029-06
```

A process change re-meanings a field without altering a single definition. Four
forms of it account for most of the damage.

**Granularity.** MERIDIAN recorded attendance at half-day granularity before
2019 and at period granularity afterwards. The column names did not change and
neither did the types. Any rate computed across the boundary divides events of
one kind by a denominator of another, and the result is not wrong in a way that
announces itself: it is plausible, monotone and reportable. The corrective is
not a cleaning script but a declared boundary date and a prohibition on
cross-boundary aggregation.

**Dates.** A date column's meaning follows the process that writes it. When a
back-office step moves from end-of-day to real time, or from manual entry to
ingestion from another system, a column named for an event comes to record the
moment the system learned of the event. That is the distinction between valid
time and transaction time, and in a single-date schema the two
are indistinguishable after the fact. Sentinel dates are the related artefact: a
far-future or far-past value standing in for "unknown", "open-ended" or "not
applicable", with the three meanings not separable.

**Units and scales.** The canonical adjudicated instance remains the loss of a
Mars orbiter in 1999. The investigation board found that output from the
`SM_FORCES` ground software, which the project's own software interface
specification required to be in metric units of newton-seconds, was delivered in
pound-seconds; the values passed into the angular-momentum desaturation file and
an erroneous trajectory was computed from them [B, 1999, spaceflight mission,
mishap investigation board report; the report hosts were blocked in this
environment and the findings are taken from search-index renderings, graded down
from the Grade A an adjudicated investigation record would carry]. The board's
second-phase report added that verification and validation had not confirmed
that the navigation software and the testing team used the interface
specification. **Age does not weaken this case**, because the mechanism is
structural: an interface specification states a unit, the data carries a
different one, both are numerically valid, and no component in the path can
detect the discrepancy without an independent statement of the expected scale.
Every retrieval layer built over a numeric column inherits exactly that
condition.

A unit code is not a fixed point either. The maintainers of the unified code
system for units of measure released version 2.2 as the first release since May
2017 and the first made through their public repository, adding two unit codes —
`[NTU]` and `[FNU]` for two turbidity measures — and updating a set of physical
constants to current national-institute values [C, project README read directly,
current at 2026-12; the README does not date the release and anticipates a
further one]. A stored unit string is therefore interpretable only against a
version of the code system, and a legacy column holding free-text units has no
version at all. CARELINE is the sandbox instance: `Observation` units are
inconsistent before 2020, so a numeric value and a unit string together still do
not determine a quantity. The clinical data-quality tool discussed above carries
a concept-level check for exactly this, `plausibleUnitConceptIds`, which tests
whether the unit recorded against a measurement concept is one of the plausible
units for it [C, current at 2026-12, project repository read directly] — a check
that presupposes someone has written down the plausible set, which is the
recovery work this chapter is about.

**Deletion.** The hardest case is where the process did not change the meaning of
a value but destroyed the record of the event. CARELINE recorded appointment
cancellations before 2018 by deleting the row. No profiling method recovers a
deleted row, so historical utilisation is not recoverable from the live table,
and the only honest semantics statement is that the field has no meaning before
2018. This is a different kind of finding from an unknown one: an unknown
meaning can be escalated and resolved, while an unrecoverable one bounds what
the system may ever be asked. The calculation model in this chapter's artefacts
exists to make that bound explicit before someone builds a trend report on it.

### Questions

1. **(applied)** On CARELINE, compute monthly appointment volumes from 2016 to 2026 and mark the segment affected by deletion-based cancellation. Then state, in one sentence suitable for a contract, what the utilisation figure for 2017 can support.
2. **(case extension)** Take the units case and change one variable: the interface specification is absent rather than violated, so no stated expected unit exists. State which of your controls still fires, and what you would have to construct to replace the specification.
3. **(judgement drill)** A clinical lead asks for a five-year trend across MERIDIAN's 2019 attendance-granularity boundary, for a safeguarding review with a deadline. Decide what you produce, and state what you write alongside the number.

## 3.5 Five recovery methods and what each establishes

```yaml
id: SIE607-03-05
title: Five recovery methods and what each establishes
reading_minutes: 10
with_questions: 15
prerequisites: [SIE607-03-04]
cases: [CASE-openlineage-col (P2), CASE-anao-isis (F1), CASE-sa-legacy (M1), CASE-dbt-ownership (M1)]
artefact: ART-607-03-A
outcome: LO1
durability: durable
review_by: 2029-06
```

Recovery is five methods, and the discipline is knowing which statements each
one can support. None of them is sufficient alone, and the order matters,
because the cheap methods generate the questions the expensive ones answer.

**Profiling and distribution analysis.** Counts, cardinalities, value
frequencies, null rates and ranges, computed per period rather than over the
whole table. Profiling establishes what is in the column; it establishes a
meaning only by elimination. Its highest-value output is the location of
boundaries: a step change in cardinality, mass arriving at a sentinel value, a
modal unit shifting, a value disappearing from one month to the next. The
institutional form of profiling — parameterised checks with severities that
separate a violated declaration from a described distribution — was set out in
the preceding section; what matters for recovery is that the boundary, and not
the check result, is the finding.

**Reading the code that writes the field.** Every value in a column was written
by some statement, and that statement is the nearest thing to an authority on
the column's meaning. Column-level lineage makes the exercise tractable at
scale, and the published lineage specification's distinctions are the ones that
matter: its column-lineage facet maps each output field to the input fields used
to evaluate it, classifies each dependency as `DIRECT` or `INDIRECT`, carries a
boolean `masking` flag on a transformation, and holds a dataset-level entry for
dependencies that affect the whole dataset through "filtering, sorting,
grouping (aggregates), joining, window functions" [C, specification read
directly from the project repository, current at 2026-12]. The indirect
dependencies are where the undocumented rule usually lives: a field's meaning is
frequently set by a `WHERE` clause upstream rather than by the expression that
computes it.

**Reading the reports that read it.** A long-lived report is a statement of
meaning made by someone who had to be right, and its filters are the rule. Where
a report excludes a status value, treats a null as zero, or restricts a date
range, the exclusion is evidence about the column — weaker than the writing code,
because a report can be wrong, but often the only surviving record of a
business rule. The method is also a political instrument: a semantics statement
contradicting a report in use will be contested by the people who use it, which
is the point at which the contradiction becomes visible.

**Interviewing the people who maintain it.** This is the only method that
recovers intent, and it is the one most likely to be unavailable. A national
audit office reported in January 2026 that a social-security agency's
forty-year-old core mainframe calculates pension entitlements automatically and
that the agency had advised the auditor there is no available documentation
listing the business rules for those calculations; the audit also found no
process to independently check system-determined payments, rated the relevant
processes partly effective, and recorded the agency's agreement to document the
rules [B, 2025 audit, published 2026-01, national social-security agency;
findings via search-index rendering and trade-press summary, the report PDF host
being blocked — graded down from Grade A]. Figures above five billion dollars in
incorrect payments circulate in press coverage of that audit; the basis was not
established in this search and the figure supports nothing [C, secondary]. A
second audit office, reporting in June 2026 on legacy systems across ten state
agencies selected from eighteen surveyed, links maintenance of those systems to
external contractors and names knowledge and succession risk [C, 2025–2026,
state government, audit survey via search-index rendering]. The precondition for
the interview failing is usually simpler than system age: a vendor-commissioned
practitioner survey of 363 respondents, fielded late 2025 to early 2026, found
ambiguous data ownership named as an obstacle by 41 per cent [C, 2025-12 to
2026-01, analytics engineering, vendor-commissioned, conflicted]. Where nobody
owns the field, there is nobody to interview, and the recovery falls back to the
three methods above.

**Adjudication by the data owner.** Where two methods disagree, somebody with
authority decides, and the decision is recorded as a decision rather than as a
discovery. MERIDIAN's guardian relationships contradict its custody fields; no
amount of profiling settles which is authoritative, because both are populated
and neither is derived from the other. The engineering failure here is to
resolve the contradiction inside the retrieval layer, usually toward whichever
reading returns an answer. The correct output is an escalation with both
readings stated and the retrieval path blocked for that field until the owner
rules — which, in an entitlement-bearing field, is also the only safe option
(unit 1).

Each method yields statements of different strength, and the rubric in this
chapter's artefacts grades them: writing code read and tested outranks a report
filter, which outranks an interview recollection, which outranks an inference
from distribution alone. The output is not a document. It is a set of graded
clauses that go into the contract's semantics section and into the drift tests
(unit 10), each carrying what would falsify it.

### Questions

1. **(applied)** On LEDGERWORKS, take the three accounts whose names describe a purpose different from their posting behaviour. Using writing-code analysis and report analysis only, produce one semantics statement per account, each with method, date and what would falsify it.
2. **(discussion)** The field disagrees on whether an unverifiable field should be excluded from a retrieval index or included with a warning in its metadata. Argue a position, and state what your position implies for a question the system cannot refuse to answer.
3. **(evidence drill)** Grade the two audit-office findings used in this section, state for each what it can and cannot support about the prevalence of undocumented business rules, and identify the figure in the section that supports nothing.
4. **(case extension)** Take the audit finding that a system calculates entitlements with no documented rules, and change one variable: the documentation exists but was last revised eleven years ago. State what changes in your recovery plan and what does not.

## 3.6 Why a probabilistic recoverer is the wrong instrument

```yaml
id: SIE607-03-06
title: Why a probabilistic recoverer is the wrong instrument
reading_minutes: 10
with_questions: 15
prerequisites: [SIE607-03-05]
cases: [CASE-drspider (P1), CASE-adveta (P1), CASE-evoschema (P1), CASE-spider2 (P1), CASE-clarity (P1), CASE-abiss (P2)]
artefact: ART-607-03-B
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The obvious shortcut is to hand the recovery to the component that is good at
language: show a model the schema, the sample rows and the report SQL, and ask
what the column means. The objection is not that the model is often wrong. It
is that the failure is silent and confident. A deterministic consumer meeting a
field it cannot interpret raises an error attached to the field; a probabilistic
one returns a fluent answer in which the misreading is not visible, and the
answer is then cited, stored or acted on.

The measurement for this comes from text-to-SQL, and here — unlike in the
versioning setting, where the transfer had to be labelled an assumption — the
transfer is direct, because renamed and re-meaninged schema elements are
precisely what those benchmarks perturb. A diagnostic robustness benchmark
published at a peer-reviewed venue in 2023 builds 17 perturbation test sets, and
its own code names the three database perturbations: `schema_synonym`,
`schema_abbreviation` and `DBcontent_equivalence` [A, 2023, peer-reviewed,
controlled; benchmark structure and leaderboard read directly from the project
repository]. Two of the three are renames. In the project's published
leaderboard, the database perturbation sets degrade every model listed by far
more than the query-perturbation sets do: the highest-scoring entry falls from
78.9 to 55.0 execution accuracy on the database sets while moving only from 76.3
to 74.0 on the query sets, and the lowest falls from 51.1 to 22.8 on the
database sets. A 2022 benchmark isolates the column case, perturbing table columns only by
replacement and by addition across three datasets, and was published at a
peer-reviewed venue rather than as a preprint [B, 2022, peer-reviewed;
benchmark construction read directly from the project repository; the reported
relative drop of up to 53.1 per cent on one variant is from a search-index
rendering of the paper]. Current work in a database venue defines ten
schema-evolution perturbation types with the natural-language questions held
fixed and finds models more affected by table-level perturbations than by
column-level ones, with training on perturbed data improving robustness [B,
2025, peer-reviewed venue; abstract via search-index rendering].

Scale and setting make it worse rather than better. An enterprise-oriented
benchmark presented at a peer-reviewed venue in 2025 moves the task onto real
warehouse environments across several SQL dialects, with 547 tasks in each of
its two text-to-SQL settings and 68 in a repository-level setting [B, 2025,
enterprise data warehouses; task counts and settings read directly from the
project repository]. Its headline solve rate is reported inconsistently in
public sources — the project's own site gives 17.1 per cent for one model where
the paper's abstract gives 21.3 per cent for an agent framework [C, 2024–2025,
figures disagree across the project site and the paper abstract; neither is
asserted here]. The direction is not in dispute and the magnitude is: the same
models that score in the eighties on an academic schema score in the low tens to
low twenties against enterprise ones.

Two 2026 results address the behaviour that matters most here. A benchmark of
interacting ambiguities reports that current models frequently detect that a
request is ambiguous without correctly localising the schema elements
responsible [C, 2026, preprint and industry-track paper via search-index
rendering]. A related paper argues that the dominant loss is the decision not to
ask — that systems answer rather than seek clarification, and that benchmarks
with fixed clarification turns cannot observe this [C, 2026, argument, not
measurement; labelled as such]. Together they describe the exact behaviour a
legacy schema punishes: the component notices that `legacy_scale` is odd,
produces a reading anyway, and does not surface the alternative.

The placement follows from the determinism boundary (SIE 611, unit 1).
Semantic recovery by a probabilistic component is admissible as **P-propose**
and nothing more: it may generate candidate meanings, rank them, and draft the
clause. The statement entering the contract is the one a named owner accepted,
and the acceptance is recorded with the owner, the date and the method. The
deterministic part is the enforcement: the recovered meaning is pinned to a
meaning version (unit 2), the index records the version it was built against,
and a validator refuses to serve when the two differ. No measurement of a
retrieval layer's answer quality under a renamed or re-meaninged field was
located; the search covered peer-reviewed database and computational-linguistics
venues, preprint listings for schema robustness and ambiguity, and open-source
benchmark repositories. The cohort's own measurements remain the available
evidence, which is the position this volume states in week one.

### Questions

1. **(judgement drill)** You have a model-generated semantics statement for 240 columns and budget to verify 30. Decide the selection rule, state what you will claim about the other 210 in the contract, and justify the rule against the perturbation findings in this section.
2. **(evidence drill)** Grade the two circulating solve rates for the enterprise benchmark, state why they differ, and write the sentence that uses the benchmark without asserting either figure.
3. **(applied)** On MERIDIAN, ask a probabilistic component to state the meaning of `grades.legacy_scale` from the schema and 20 sample rows, then from the schema, the rows and the writing code. Record both answers, mark which clauses each got wrong against your recovered statement, and note whether either answer expressed uncertainty.
4. **(discussion)** The field disagrees on whether a model should be permitted to propose semantics at all for entitlement-bearing fields, given that a plausible wrong reading can widen access. Argue a position and state the control that makes your position safe.

## Artefacts

### ART-607-03-A — Column semantics recovery protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** data engineer on the retrofit team, with the source system's
data owner named as the accepting authority for every statement produced
**Usable as-is:** yes
**Feeds:** ART-607-03-B (confidence rubric); the contract's semantics and
permitted-uses clauses (unit 2); the drift detection tests (unit 10); the
provenance record (unit 11)

Run the eleven probes in order against one column. Record the output and the
date; do not record an interpretation in the output column. Probes 1–6 are
deterministic queries against the source system; 7–9 require reading code or
documents; 10–11 require a person. Stop and escalate at any probe whose result
contradicts an earlier one.

**Blank form**

| # | Probe | Method | Output | Date run |
|---|---|---|---|---|
| 1 | Distinct values and frequency, whole table | query | | |
| 2 | Distinct values and frequency **by month of row creation** | query | | |
| 3 | First and last appearance of each distinct value | query | | |
| 4 | Null rate by month, by site or tenant, and by record subtype | query | | |
| 5 | Mass at sentinel values (0, 1900-01-01, 9999-12-31, 'UNKNOWN', '') | query | | |
| 6 | Range, modal magnitude and decimal-place distribution by month | query | | |
| 7 | Every statement that writes the column, with its `WHERE` clauses | code read | | |
| 8 | Indirect dependencies: filters, joins, grouping upstream of the write | lineage | | |
| 9 | Every live report reading the column, with its filters and null handling | report read | | |
| 10 | What the maintaining team says the column means, verbatim, per person | interview | | |
| 11 | What the data owner rules where 7–10 disagree | adjudication | | |

Derived outputs, one row per segment found: discriminating predicate; meaning
statement; recovery method; date; what would falsify it; residue not matched by
any segment.

**Worked example — MERIDIAN, `attendance.session_code` (abridged)**

| # | Output |
|---|---|
| 2 | Value `H` present monthly to 2024-07, absent from 2024-09; `Y3` first appears 2024-09 |
| 3 | `#` appears throughout; its co-occurrence with first-period rows ends 2024-07 |
| 4 | Null rate 0.2% before 2019-09, 11.4% after — nulls concentrated in afternoon periods |
| 6 | Sessions per pupil per day: 2 before 2019-09, 5 or 6 after |
| 7 | Two writers: the register screen and a nightly import from the timetable system; the import writes no code for periods a pupil was not timetabled |
| 9 | The termly attendance report excludes nulls from the denominator; the safeguarding report counts them as absences |

Segments: (a) rows before 2019-09, half-day granularity, code set as then in
force; (b) 2019-09 to 2024-07, period granularity, same code set; (c) from
2024-09, period granularity, revised code set. Residue: 341 rows with codes
belonging to no segment's set, escalated. Contract consequence: no attendance
rate may be computed across a segment boundary, and the null means "not
timetabled" only in segments (b) and (c).

**When not to use this.** Not on a column the organisation created inside the
last two years under a live contract, where the writing code and the owner are
both current — the protocol will cost more than reading the contract. Not as a
data-cleaning instrument: it produces statements about the column, and nothing
in it authorises changing a value.

---

### ART-607-03-B — Semantic confidence rubric

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** data owner for the source table; applied by the engineer who ran
the recovery protocol, reviewed at each contract version
**Usable as-is:** yes
**Feeds:** the semantics clause and the permitted-uses clause (unit 2); the
retrieval layer's field-level allow list; ART-607-03-C (recoverability budget)

Score every semantics statement independently. The score sets a ceiling on what
the statement may be used for; it is not advice.

**Blank form**

| Level | Basis of the statement | Permitted use |
|---|---|---|
| S1 | Writing code read, and a test demonstrates the stated behaviour on current rows | Any use, including entitlement decisions |
| S2 | Writing code read; no test | Reporting and retrieval; not entitlement decisions without a test |
| S3 | Live report filters plus profiling agree; writing code unavailable | Retrieval with the statement surfaced in the answer's provenance |
| S4 | Maintainer recollection, uncorroborated by code or report | Internal analysis only; not an answer surfaced to a user |
| S5 | Inference from distribution alone, or a probabilistic component's proposal not yet accepted by the owner | No use; it is a question, not a statement |
| S6 | Contradiction between two methods, unresolved | Field blocked in the retrieval layer pending adjudication |

Each scored statement carries: segment predicate, date scored, method, scorer,
owner acceptance (yes/no/date), and the falsifier.

**Worked example — LEDGERWORKS, three accounts whose names misdescribe their
posting behaviour**

| Account | Statement | Level | Permitted use |
|---|---|---|---|
| `2150` "Customer deposits" | Receives unidentified bank receipts pending allocation; cleared manually, historically irregularly | S2 — posting routine read; no test written | Reporting only; excluded from any customer-balance answer |
| `6400` "Staff welfare" | Carries staff welfare and, since a 2021 chart-of-accounts shortcut, subscriptions | S3 — two live reports split it this way; writing code not located | Retrieval with the split stated in the answer's provenance |
| `9900` "Suspense" | Two maintainers describe it differently: one as period-close rounding, one as inter-company | S6 — unresolved contradiction | Blocked; escalated to the financial controller |

**When not to use this.** Not for grading evidence about the world — that is the
evidence-grading protocol's job, and the two scales must not be conflated. Not
as a maturity model: a table of S1s is not a sign of a healthy system, only of a
well-understood one.

---

### ART-607-03-C — Unrecoverable-history budget

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrofit lead, with the figure countersigned by the data owner
before any trend or utilisation claim is published from the field
**Usable as-is:** yes, with the caveat that the three ratios must be computed
from the organisation's own rows
**Feeds:** the permitted-uses clause (unit 2); retrieval evaluation design
(unit 7); the studio's entitlement design review (unit 12)

For one field over one requested reporting window, compute the share of the
window whose semantics are established, and derive what may be claimed.

**Blank form — inputs and derivation**

| Symbol | Input | Source |
|---|---|---|
| `W` | Months in the requested window | the request |
| `M_S` | Months covered by statements at rubric level S1–S3 | ART-607-03-B |
| `M_U` | Months with an accepted statement of the form "unrecoverable" | ART-607-03-B |
| `M_Q` | Months with no accepted statement (S4–S6 or absent) | ART-607-03-B |
| `B` | Count of segment boundaries inside the window | ART-607-03-A |
| `R_D` | Rows known destroyed or unrepresented in the window | source system |
| `R_T` | Total rows in the window | source system |

Derived: **semantic coverage** `C = M_S / W`; **destroyed-row share**
`D = R_D / (R_T + R_D)`, where `R_D` is unknown-but-nonzero if deletion was ever
the recording method; **claim ceiling**, by rule: a point-in-time answer is
permitted for any month in `M_S`; a trend claim is permitted only where `B = 0`
within the window and `C = 1`; an aggregate is permitted where `C = 1` and
`D = 0`; where `D` is unknown-but-nonzero, no denominator-bearing figure may be
published from the field at all.

**Worked example — CARELINE, appointment utilisation 2016-01 to 2026-12
(`W = 132`)**

`M_S = 84` (2020-01 onward, units and status semantics established at S2);
`M_U = 24` (2016-01 to 2017-12, cancellations recorded by deletion, accepted as
unrecoverable); `M_Q = 24` (2018-01 to 2019-12, cancellation recording changed
but unit semantics for `Observation` still inconsistent); `B = 2`; `R_D`
unknown-but-nonzero for the first 24 months. Coverage `C = 0.64`.

Ceiling: point-in-time utilisation answerable from 2020-01; no utilisation
series across 2016–2026; no 2017 utilisation figure of any kind, because the
denominator is missing rows by construction. The contract states the 2020-01
boundary and the retrieval layer refuses the earlier range rather than
answering it.

**When not to use this.** Not where the field is complete and single-segment;
the model will return `C = 1` and consume a day proving it. Not as a data-quality
score for a dashboard — it is computed per field per requested window, and
averaging it across fields produces a number with no referent.

## Assessment notes

**3.1 Q1 (applied).** A good answer keeps the four descriptions separate and
resists collapsing them: the meaning-in-use entry must cite a method and a date,
not a plausible reading of the name. Credit for marking at least one statement
as unestablished; the three MERIDIAN fields cannot all be settled from rows
alone. Full credit requires noticing that `fee_ledger.reconciled` names a state
and functions as a report-exclusion flag.

**3.1 Q3 (judgement drill).** Either choice is defensible. A good answer states
what the unenforceable clause buys — a reviewable statement, an owner, a
falsifier — and what profiling buys — boundaries nobody knew about — and names
the risk it is accepting. An answer that claims both can be done in the sprint
has not estimated the interview effort.

**3.2 Q1 (applied).** The expected finding is that entitlement attaches to one
identifier and the second record is reachable without it. A good answer
separates the duplicate-detection method from the entitlement question and does
not propose merging records as the fix inside the retrieval layer.

**3.3 Q1 (applied).** A good answer produces the table per period rather than
over the whole range, and classifies values rather than cleaning them. Credit
for naming a specific falsifiable source for the unexplained value — the writing
code, a release note, or a named maintainer — rather than proposing to infer it
from frequency.

**3.3 Q2 (judgement drill).** Three honest options: document the six values as
unexplained and forbid aggregation across them; exclude the pre-2019 rows from
the index; or ship with the values grouped as "other" and the grouping stated.
A good answer prices each in terms of the answers the system will then give, and
rejects the fourth option of guessing the meaning.

**3.4 Q1 (applied).** The expected answer marks 2016-01 to 2017-12 as affected
and states that the 2017 figure has no usable denominator, rather than
reporting it with a caveat. Credit for distinguishing the deletion period from
the later period where the recording method changed but unit semantics remain
inconsistent, and for a contract sentence that forbids rather than warns.

**3.4 Q3 (judgement drill).** A good answer refuses the single number or
supplies two numbers with the boundary stated, and recognises that a
safeguarding deadline raises the cost of a silent error rather than lowering the
standard. Credit for proposing what would make the trend answerable later.

**3.5 Q1 (applied).** Expect three statements of unequal strength and a
contradiction on at least one account. A good answer assigns different rubric
levels to the three and does not average them. Credit for a falsifier that could
actually be run.

**3.5 Q2 (discussion).** Genuine disagreement. The exclusion position says an
unverifiable field cannot be made safe by metadata nobody reads; the inclusion
position says exclusion silently changes the answer set and the user cannot tell.
A good answer commits, and addresses the case where the question cannot be
refused.

**3.5 Q4 (case extension).** The recovery plan changes little: an eleven-year-old
document is evidence of past intent, scored no higher than a maintainer
recollection unless the writing code corroborates it. A good answer says that
explicitly rather than treating documentation as authoritative because it exists.

**3.6 Q1 (judgement drill).** A good selection rule is risk-weighted rather than
random: entitlement-bearing fields, fields with segment boundaries, and fields
feeding published figures first. The claim about the unverified 210 must be a
rubric level, not silence.

**3.6 Q3 (applied).** The instructive result is usually that both answers are
fluent and that neither flags uncertainty. A good answer records the prompt and
the outputs verbatim so the comparison is reproducible, and separates "wrong" from
"unverifiable".

**3.6 Q4 (discussion).** Genuine disagreement, and the strongest answers
distinguish proposing from accepting: a proposal that cannot reach the index
without an owner's acceptance is a different risk from one that can. The named
control must be deterministic.

## Case register

Rows marked **[ledger]** are reused from this volume's earlier chapters; the
placement count given is the running total across the volume including this
chapter. Grades marked "rendering" indicate a primary the authoring environment
could not open.

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|---|
| CASE-dbt-contract **[ledger]** | P2 | C | 2.3, 3.1 (2 of 4) | Transformation framework documentation: `enforced: true` requires every column's name and `data_type`, and on mismatch the contract fails and the model does not build; a primary-key constraint is definable but not enforced, while `not_null` is enforced. Placement aspect here: the gate validates the declaration and cannot evaluate the meaning. | Data transformation vendor documentation | current at 2026-12 | current at 2026-12 | Search-index rendering of the vendor documentation; host blocked |
| CASE-odcs-v3 **[ledger]** | P2 | C | 2.1, 2.2, 3.1 (3 of 4) | Open data contract standard v3.2.0: thirteen top-level sections, four required top-level properties, `classification` free text, no field expressing a row predicate or column mask. Placement aspect here: no slot exists for a semantics statement carrying method, date and evidence grade. | Open standard, data engineering | 2025–2026 | current at 2026-12 | Canonical JSON Schema read directly from the project repository via raw file hosting |
| CASE-bird | P1 | B (construction) / C (figures, rendering) | 3.1 | Text-to-SQL benchmark built because earlier benchmarks "concentrate primarily on database schema, leaving database contents largely unexplored": 12,751 question–SQL pairs, 95 databases, 37 professional domains, 33.4 GB, each question shipped with an `evidence` field of "external knowledge evidence annotated by experts". Human development-set baseline 92.96% execution accuracy with oracle knowledge against 54.89% for the strongest model at publication. Pre-2025 pattern case, paired with CASE-spider2 and CASE-sap-cta as current instances. | Text-to-SQL research, peer-reviewed datasets venue | 2023 | 2023-05 | Project repository README read directly via raw file hosting; the human and model figures from a search-index rendering, the preprint host being blocked |
| CASE-sap-cta | P1 | B (rendering) | 3.2 | Study of enterprise data-engineering tasks: models scoring well on a public table benchmark dropped substantially on an ERP vendor's own customer data; for customer-defined extension columns F1 was near zero; scaling the label set from 200 semantic types to the 5,089 in the vendor's system lowered scores further. Models tested were third-party; the data is the authors' employer's. | Enterprise ERP vendor customer data | 2025 | 2025 (preprint); *PVLDB* vol. 19 | Search-index rendering of the preprint HTML and the journal PDF; both hosts blocked. Graded down from the Grade A a peer-reviewed controlled measurement would carry |
| CASE-gao-suspense | F1 | B (rendering) | 3.2 | National audit office examination of a defence department's suspense accounts — accounts holding transactions while their correct destination is determined — found that unreliable financial information results when suspense-account transactions are not properly recorded, and that clean-up initiatives had not identified and addressed root causes of the control deficiencies; secondary reporting adds that transactions are not always cleared within the required 60 days. Pre-2025; paired with CASE-odcs-deprecation and CASE-dbt-ownership as current instances. | Federal defence accounting, US | 2019–2021 | 2021-03 | Search-index rendering of the audit report; the report host was blocked. Graded down from the tier's Grade A |
| CASE-onc-match | M1 | C | 3.2 | National health-IT report on patient identification and matching: inconsistent formatting of names and addresses identified as a principal driver of unmatched records. Secondary accounts of the same programme put average duplicate-record rates near 8% (higher, 15–16%, in large systems) and match rates as low as 50% between organisations using the same records vendor. Used as a pattern for identity overload, paired with CASE-sap-cta. | US health IT, national programme | 2014 | 2014-02 | Search-index renderings only; the government PDF host was blocked. Figures are secondary to the report itself and are reported as such |
| CASE-odcs-deprecation **[ledger]** | P2 | C | 2.4, 3.3 (2 of 4) | The data contract standard applied to itself: `apiVersion` enumerates eight versions v2.2.0–v3.2.0; `dataProduct` "DEPRECATED since v3.1.0"; the array form of `team` deprecated with the note it "will be removed in ODCS 4.0"; one SLA field reads "DEPRECATED SINCE 3.1. WILL BE REMOVED IN ODCS 4.0". Placement aspect here: accretion — superseded forms remain permitted while meaning something different from their replacements. | Open standard, data engineering | 2025–2026 | current at 2026-12 | Canonical JSON Schema, read directly |
| CASE-dfe-attendance | P2 (statutory text) | C (rendering) | 3.3 | School attendance registers re-specified for England with effect from 19 August 2024: the `H` code for authorised holiday retired and holiday absence moved under `C`; `B` narrowed to approved educational activity; a `Y1`–`Y7` family introduced for unavoidable absence; `#` no longer usable for staggered starts; registers to be kept electronically and preserved six years. | England, state-funded schools | 2024-08 | 2024 | Local-authority and school-information-system vendor renderings; the primary legislation host was blocked. The renderings disagree on the operative date (one gives 1 August 2024 against 19 August 2024 in the others) and the disagreement is reported in the text. Graded down from the Grade A binding legal text would carry |
| CASE-k8s-compat **[ledger]** | P2 | C | 2.4, 3.3 (2 of 4) | A large open-source project's published API change policy defines a compatible change as one that does not change existing semantics, "including: the semantic meaning of default values *and behavior*", the "interpretation of existing API types, fields, and values", and "which fields are required and which are not". Placement aspect here: requiredness and default behaviour are semantic content, so nullability carries meaning. | Open-source infrastructure project | maintained continuously; read 2026-12 | current at 2026-12 | Project governance document read verbatim from the project's own repository via raw file hosting |
| CASE-dqd | P2 | C | 3.3, 3.4 | Open-source data-quality tool for a common clinical data model: the check-descriptions file for the current model version carries 27 parameterised check types at table, field and concept level, classified by context (verification, validation), category (conformance, completeness, plausibility) and subcategory, each with a severity of `fatal`, `convention` or `characterization`; the project states 24 check types in version 1 and approximately 4,000 individual checks once instantiated. Placement aspects: completeness measured rather than declared (3.3); the concept-level `plausibleUnitConceptIds` unit check (3.4). | Open-source clinical data-quality project | continuously maintained; read 2026-12 | current at 2026-12 | Project README and the CDM v5.4 check-descriptions CSV read directly from the project repository via raw file hosting |
| CASE-kahn | P2 (framework text) | B | 3.3 | Harmonised data-quality assessment terminology and framework for secondary use of electronic health-record data: verification and validation contexts crossed with conformance, completeness and plausibility categories. Structural: a taxonomy, so age does not weaken it. | Health-records research, peer-reviewed | 2016 | 2016 | Cited as the implementing project's documentation cites it (*EGEMS* 4(1):1244); the article itself was not opened, so graded down from Grade A |
| CASE-mco | F1 | B (rendering) | 3.4 | Mishap investigation board found that output from the `SM_FORCES` ground software, required by the project's software interface specification to be in metric newton-seconds, was delivered in pound-seconds; the values entered the angular-momentum desaturation file and an erroneous trajectory was computed. The second-phase report added that verification and validation had not confirmed that the navigation software and the testing team used the interface specification. **Structural invariant:** age does not weaken it, because a stated unit in an interface specification and a different unit in the data are both numerically valid and no component in the path can detect the discrepancy without an independent statement of the expected scale. | Spaceflight mission, US | 1999 | 1999-11-10 (phase I); 2000-03 (phase II) | Search-index renderings of the board's reports; all report hosts blocked. Graded down from the Grade A an adjudicated investigation record would carry |
| CASE-ucum22 | P2 | C | 3.4 | Maintainers of the unified code system for units of measure released version 2.2 as the first release since May 2017 and the first through their public repository, adding the unit codes `[NTU]` and `[FNU]` and updating a set of physical constants to current national-institute values. The README does not date the release and anticipates a further one, so the release date is not asserted here. | Units code system, international | release date not stated in the source | README current at 2026-12 | Project README read directly from the project repository via raw file hosting |
| CASE-openlineage-col | P2 | C | 3.5 | Published column-lineage facet schema: maps each output field to the input fields used to evaluate it; classifies each dependency as `DIRECT` or `INDIRECT`, with a subtype and a boolean `masking` flag; deprecates the earlier `transformationType` of `IDENTITY`/`MASKED`; and carries a dataset-level entry for lineage affecting the whole dataset through "filtering, sorting, grouping (aggregates), joining, window functions". | Open lineage specification project | current at 2026-12 | current at 2026-12 | Facet JSON Schema read directly from the project repository via raw file hosting |
| CASE-anao-isis | F1 | B (rendering) | 3.5 | National audit office report on a social-security agency's administration of a pension: entitlements are calculated automatically by a forty-year-old mainframe core system; the agency advised the auditor that there is no available documentation listing the business rules for those calculations; the agency has no process to independently check system-determined payments; the relevant processes were rated partly effective; the agency agreed to document the rules. Published payment-accuracy targets were missed in two consecutive years. A figure above five billion dollars of incorrect payments circulates in press coverage; its basis was not established and it supports nothing [C, secondary]. | National social-security agency, Australia | 2025 (audit) | 2026-01 | Search-index rendering of the audit report plus trade-press summary; the audit office host was blocked. Graded down from the Grade A an audit record would carry |
| CASE-sa-legacy | M1 | C (rendering) | 3.5 | State audit office review of legacy ICT systems: eighteen agencies surveyed in 2025 and ten selected for examination of how they manage legacy applications, operating systems, hardware, databases and virtualisation platforms; dependence on external contractors to maintain these systems linked to knowledge and succession risk; conclusion that agencies need a structured, risk-based approach. A trade-press account adds that almost half the ICT hardware devices across the ten agencies qualify as legacy; that figure is secondary. | State government agencies, Australia | 2025–2026 | 2026-06 | Search-index rendering of the report page and summary plus trade-press account; the audit office host was blocked |
| CASE-dbt-ownership **[ledger]** | M1 | C, conflicted | 2.1, 3.5 (2 of 4) | Vendor-commissioned practitioner survey, n=363, responses collected late 2025 to early 2026: ambiguous data ownership named as an obstacle by 41% of respondents. Measures reported obstacles, not ownership coverage. Placement aspect here: the precondition for the interview method being unavailable. | Analytics engineering, cross-sector | 2025-12 to 2026-01 | 2026 | Vendor report summary via search-index rendering; full report not opened |
| CASE-drspider **[ledger]** | P1 | A | 2.4, 3.6 (2 of 4) | Diagnostic robustness benchmark, 17 perturbation test sets; the project's own preprocessing code names the three database perturbations `schema_synonym`, `schema_abbreviation` and `DBcontent_equivalence`. The published leaderboard shows the database perturbation sets degrading every listed model far more than the query-perturbation sets do: the highest-scoring entry 78.9 → 55.0 execution accuracy on the database sets against 76.3 → 74.0 on the query sets, the lowest 51.1 → 22.8 on the database sets. The question-perturbation sets fall between the two and for one model exceed the database sets. **Evidence route upgraded:** chapter 2 cited this through a search-index rendering; the benchmark structure, the perturbation names and the leaderboard were read directly from the project repository here. Re-tiering under C12a was considered and rejected — M1, M2 and T1 do not fit a controlled benchmark of model behaviour — so the tier stands at P1. | Text-to-SQL research, peer-reviewed venue 2023 | 2022–2023 | 2023-01 | Project repository README and `data_preprocess.py` read directly via raw file hosting; per-perturbation-set figures remain unread, the preprint host being blocked |
| CASE-adveta **[ledger]** | P1 | B — **re-graded from C under C2a** | 2.4, 3.6 (2 of 4) | Adversarial table-perturbation benchmark: table columns only, perturbed by replacement and by addition, curated over three text-to-SQL datasets. **Provenance correction:** chapter 2 recorded this as a 2022 preprint; the project repository states publication at a peer-reviewed computational-linguistics venue in 2022 (ACL long papers, pp. 2007–2022), so the grade rises from C to B while the tier stands at P1. The reported relative drop of up to 53.1% on one variant was not verified in the primary. | Text-to-SQL research, peer-reviewed venue 2022 | 2022 | 2022-05 | Project repository README read directly via raw file hosting; the 53.1% figure from a search-index rendering of the paper |
| CASE-evoschema **[ledger]** | P1 | B | 2.4, 3.6 (2 of 4) | Peer-reviewed database venue: ten schema-evolution perturbation types across column and table level with natural-language questions held fixed; models more affected by table-level perturbations than column-level ones; training on perturbed data improves robustness. Placement aspect here: the asymmetry between table-level and column-level change. | Database research | 2025 | 2025 (journal) | Abstract and taxonomy via search-index rendering; preprint host blocked |
| CASE-spider2 | P1 | B (counts read directly) / C (solve rates, disagreeing) | 3.6 | Enterprise text-to-SQL benchmark presented at a peer-reviewed venue in 2025: 547 tasks in each of two text-to-SQL settings and 68 in a repository-level setting, across BigQuery, Snowflake, SQLite and a transformation-framework project environment. Headline solve rates circulate inconsistently — 17.1% on the project's own site against 21.3% in the paper's abstract — and neither is asserted. | Enterprise data warehouses | 2024–2025 | 2024-11 (preprint); 2025 (venue) | Task counts, settings and dialects read directly from the project repository README via raw file hosting; solve rates and the column-count claims via search-index rendering, the preprint host being blocked |
| CASE-clarity | P1 | C (rendering) | 3.6 | Benchmark of interacting ambiguities in natural-language-to-SQL requests, spanning schema columns and values in single- and multi-turn settings; reports that current models frequently detect that a request is ambiguous without correctly localising the schema elements responsible. | Text-to-SQL research, industry track | 2026 | 2026 | Search-index rendering of the paper; host blocked |
| CASE-abiss | P2 | C | 3.6 | Position and evaluation-design paper arguing that the dominant loss in these systems is the decision not to ask — that systems answer rather than seek clarification — and that benchmarks with fixed clarification turns cannot observe that decision. Argument, not measurement, and labelled as such in the text. | Text-to-SQL research, preprint | 2026 | 2026 | Search-index rendering of the preprint; host blocked |

## Handback note

**Counts.** 4,475 words of body prose in six sections of 660–825 words, plus a
178-word opening. Twenty-three cases: seven P1, ten P2 (two statutory
or framework text), three M1, three F1; at least two per section. Fifteen are
dated 2025-01 or later or are documentation verified current at 2026-12, as
chapters 1 and 2 did; each older row is paired with a current instance, and the
two structural rows carry the age justification. Eight ledger rows are reused,
each at two of four placements bar the data contract standard at three. Three artefacts of three kinds new to the volume.

**CANON against specification.** No substantive conflict. Two ledger rows
changed, both recorded in their register rows: the column-rename benchmark is
re-graded C to B, the repository showing peer-reviewed publication where
chapter 2 recorded a preprint; and the diagnostic benchmark's evidence route is
upgraded from a search-index rendering to a direct read of the repository,
perturbation names included. Re-tiering both under C12a was rejected — M1, M2
and T1 do not fit a controlled benchmark of model behaviour.

**Claims I could not support.** (i) Any measurement of a retrieval layer's
answer quality under a renamed or re-meaninged field: searched peer-reviewed
database and computational-linguistics venues, preprint listings for schema
robustness, and benchmark repositories. (ii) Published measurement
of documentation coverage or undocumented-knowledge prevalence: searches
returned vendor blog material and general data-quality surveys; two consultancy
figures sat only on low-authority domains with no primary and are excluded. (iii) That the clinical standard's base resource requires UCUM
units — what I found sits in profiles, so the claim is not made.

**Whose gap.** Audit offices evidence undocumented semantics precisely while the
recovery methods rest on tool documentation: a gap in the public record. Every
legal, audit and preprint host was blocked, so eleven rows rest on renderings. **Blocked:** `arxiv.org`,
`www.legislation.gov.uk`, `www.gao.gov`, `www.healthit.gov`, `llis.nasa.gov`,
`www.dcs.gla.ac.uk`. Reachable: `raw.githubusercontent.com`, six verbatim
primaries.

**On the unit.** Teachable as written; nothing is wrong or unteachable.
The schema-drift drill (unit 10) is this unit's work from the other end, and
would be stronger run against a statement students produced here.
