# Chapter 7 — Verification standards by consequence

> **Volume:** SIE 617 — AI-Directed Construction: Specifying and Supervising Machine-Authored Code
> **Unit:** 7 of 12 · **Learning outcomes addressed:** LO3, LO2, LO6
> **Status:** draft, 2026-12-10

This chapter settles what a change must pass before it may be committed, and
how that set of checks is chosen. The answer is consequence: what a wrong
result does to the authoritative record, and whether it can be withdrawn.
Three classes are defined. The top class is given four mandatory elements:
tests with a stated adequacy criterion, static analysis with a stated
disposition rule, human review with recorded independence, and migration
rehearsal where stored facts change shape. Glue is given none of them.
The classes are properties of the change, not of the repository, the language,
or whatever produced the diff, and the chapter states the conditions under
which a change leaves the exempt class. Regulated software has tiered
verification by consequence for decades; the comparison is drawn, and it does
not run entirely in this field's favour or entirely against it.

At the end of the chapter a reader can write a verification standard for a
named class of change, classify an unfamiliar change against it, and measure
whether their own standard rejects anything. Three artefacts support this; two
are usable unmodified.

## 7.1 A standard is an entry condition, not an allocation of attention

```yaml
id: SIE617-07-01
title: A standard is an entry condition, not an allocation of attention
reading_minutes: 8
with_questions: 13
prerequisites: []
cases: [CASE-sp80053-sa11 (S1), CASE-aigen-cpp-prod (P1), CASE-hana-shortcut-tests (M1), CASE-inferno-g10 (T1)]
artefact: ART-617-07-A
outcome: LO3
durability: durable
review_by: 2029-06
```

A verification standard is the set of checks a change must pass before it may
be committed, each check carrying a disposition rule, a named role with
standing authority to refuse, and a record that survives the engineer who ran
it. It is a different object from the review protocols proportionate to risk
(SIE 617, unit 5), which allocate a scarce human input and answer the question
of who reads what and for how long. It is also a different object from the
defect classes in machine-authored code (SIE 617, unit 6), which say what tends
to be wrong. A protocol routes attention. A taxonomy describes failures. A
standard states the conditions under which a change may enter the record, and
those conditions hold whether or not anybody has attention to spare.

The distinguishing feature is the evidence requirement. The developer testing
and evaluation control in the United States federal control catalogue requires
the developer, at all post-design stages, to implement a plan for ongoing
control assessments, to perform testing and evaluation at an
organisation-defined depth and coverage, to "Produce evidence of the execution
of the assessment plan and the results of the testing and evaluation", to
"Implement a verifiable flaw remediation process", and to correct the flaws
found [A, NIST SP 800-53 Rev. 5.2.0, SA-11(a)–(e), catalogue dated 2026-10-22].
The operative verbs are produce and verifiable. A team that runs tests and
keeps no record of what was run against what has a practice, not a standard,
because nothing about it can be checked afterwards by anyone who was not there.

The second feature is that the standard is keyed to consequence rather than to
authorship. The temptation after unit 6 is to write a stricter standard for
generated code, and the measured profile does not support it. In one large
operator's multi-language monorepo over the year to April 2026, across 3.52
million code changes, the AI-generated share of provenance-labelled submitted
code rose from 28.99% to 68.62%, while the AI-to-human static-analysis
finding-rate ratios came out at 1.23 for efficiency, 1.08 for maintainability,
1.04 for modernity, 0.94 for correctness and safety and 0.92 for policy and
portability, with a revert rate around 0.9× [B, 2025-04 to 2026-04, one
operator's instrumented monorepo, conflicted]. A standard keyed to authorship
would tighten hardest on the dimension where the measured difference between
machine and human output was smallest, and would leave the dimensions where it
was largest to whatever checks were already in place.

The third feature is that a verification result is a property of the system
being verified, not of the method used to verify it. The same generation
procedure, applied to an open-source key-value engine and to a proprietary
industrial C++ database, produced a reported mutation score of 100% on the
former and about 25% on the latter; on the open-source system the generated
test was a near-verbatim reproduction of the human-written test it was meant to
replace [C, 2026, two database systems, preprint and conference abstract, full
text not opened]. A standard imported from a benchmark result therefore
certifies nothing about the system of record it is supposed to protect. It has
to be calibrated against that system, and the calibration is part of the
standard.

What a standard looks like when it is meant to bind can be read off a
certification regime that publishes one. A national health-IT certification
criterion for a standardised clinical API ships an executable test kit that
behaves as an API consumer, issuing series of requests as a real client would,
with a conformant reference server and synthetic test data, released monthly
against named profile and specification versions [A as documentation of the
published test method, 2024 to 2025, United States health IT certification
programme]. The pass condition is a program a third party can run. That is the
property to aim for: not a reviewer's satisfaction, but an artefact somebody
else can re-execute.

Three things therefore belong in every clause of a verification standard: the
consequence class it applies to, the check with its disposition rule, and the
role that may refuse. Anything that names only the check is a wish.

### Questions

1. **(applied)** Take the LEDGERWORKS period-close routine and write the single
   clause of a verification standard that governs changes to it. Name the class,
   the check, the disposition rule, the refusing role, and the record retained.
   State what a reader of the record in two years could establish from it.
2. **(judgement drill)** A team proposes that all generated code be held to the
   top class and all hand-written code to the middle class, on the grounds that
   this is simple to administer and errs towards safety. Using the monorepo
   finding-rate profile, argue the case against, and say what the proposal would
   get right that a consequence-keyed standard might miss.
3. **(evidence drill)** "Generated tests reach a 100% mutation score." Grade the
   claim, name the setting it was measured in, and state what would have to be
   measured on MERIDIAN before the figure could be used in a standard there.

## 7.2 The classes, and the prior art that already tiers them

```yaml
id: SIE617-07-02
title: The classes, and the prior art that already tiers them
reading_minutes: 9
with_questions: 14
prerequisites: [SIE617-07-01]
cases: [CASE-sp80053b-baselines (S1), CASE-eu-ai-act-14 (S1), CASE-iec62304-classes (S1), CASE-do178c-levels (S1), CASE-do178-justification (M2), CASE-autosar-qc (P2)]
artefact: ART-617-07-A
outcome: LO3
durability: durable
review_by: 2029-06
```

Three classes are enough, defined by what a wrong result does to the record.

**Class 1, the deterministic floor.** Code that computes or commits a fact the
record is authoritative for, or on which a validator's refusal depends. In the
determinism boundary's terms (SIE 611, unit 1) this is D-write, D-propose where
the proposal is accepted without independent recomputation, and any code inside
a validator. A wrong result here is written, is reconciled to by other systems,
and is recoverable only by reconstructing history.

**Class 2, bounded effect.** Code that reads the record and produces an output
which a human or a deterministic validator acts on, where a wrong result is
visible before anything is committed and withdrawal costs no history. P-read
and P-propose behind a validator sit here, with reports that drive decisions.

**Class 3, glue.** Code whose wrong results are not written anywhere another
system reconciles to, and whose failure is detected by the next run: build
scripts, local analysis, conversion between non-authoritative stores, tooling.

The classification is of the change, not of the repository. A Class 3 module becomes Class 1 the
day its output acquires a consumer that commits.

This shape is not an invention of this programme. The federal control
catalogue's baselines allocate controls by impact level: the low baseline
carries 149 controls and includes impact analysis prior to change
implementation but neither developer testing and evaluation nor software
integrity verification; the moderate baseline carries 287 and adds developer
testing and evaluation, the development process control, developer criticality
analysis, software integrity verification and input validation; the high
baseline carries 370 and adds analysis of changes in a separate test
environment before implementation and developer security architecture [A,
NIST SP 800-53B baselines as distributed in OSCAL 5.2.0, 2026-10-22]. Three
tiers, three element sets, the rehearsal control only at the top. Binding law does the same with a sharper edge: testing is required of high-risk
AI systems, must be performed "in any event, prior to their being placed on the
market or put into service", and must be "carried out against prior defined
metrics and probabilistic thresholds that are appropriate" to the intended
purpose [A, Regulation (EU) 2024/1689, Article 9(6) and 9(8)]. Systems outside
the high-risk classes carry no equivalent duty.

The established prior art is older and more detailed. Medical-device software
is classified into three safety classes by the worst-case harm a software
failure could cause, from no possible injury to death or serious injury, with
verification obligations increasing by class and at least one unit-verification
obligation applying only to the top class [C, 2006 with 2015 amendment,
secondary renderings; the clause-applicability tables differ between the
renderings consulted and no clause-level claim is asserted]. Airborne software
is assigned one of five levels by the severity of a failure condition's effect,
with the number of verification objectives falling across the ladder —
reported consistently as 71, 69, 62, 26 and 0 — and the structural coverage
criterion weakening alongside it, from modified condition/decision coverage to
decision coverage, then statement coverage, then none [C, 2011,
secondary renderings; the counts of objectives requiring independence differ
between renderings — 30 against 33 at the top level, 18 against 21 at the
next — and are not asserted].

Whether that ladder works has not been shown. A technical analysis of the
airborne standard's justification states that the ideal study would use
historical in-service data on software developed to the standard, and that it
is "considered unlikely that such data will be made available by industry or
that it even exists"; it proposes instead a controlled design in which software
is verified to the third level and the additional work for the higher levels is
then added and its effect measured [C, 2014, technical analysis, primary not
opened]. The same analysis notes that no hull-loss accident in passenger
service has been attributed to software failure, which is evidence about the
regime, not any rung.

So the comparison asked of this unit runs in two directions at once. The
regulated fields are better at fixing the obligation set per class: their
ladders are written down, externally audited and not renegotiable by the team
being audited, whereas the federal catalogue leaves depth and coverage as
organisation-defined parameters and this field sets its own rung. This field
has the better instruments: property models derived from specification text,
mutation-based adequacy criteria and differential oracles are stronger than
structural coverage, and structural coverage is what the aviation ladder fixes.
Neither world has published a measurement that its ladder discriminates, in the
sense of software at a higher rung having fewer escaped defects per unit of
consequence.
No such measurement was located; the search covered the airborne-standard
justification literature, certification-authority publications, formal-methods
adoption surveys in railway and avionics, and this field's defect literature.

One instance shows what the top rung buys when taken seriously. More than 3,000
pages of an automotive basic-software specification were translated into
property models and run against implementations from several suppliers for one
manufacturer, raising more than 200 issues with the manufacturer and its
suppliers [B, 2013 to 2015, automotive manufacturer and suppliers; the
published abstracts do not separate defects in the implementations from defects
in the specification text]. A current instance follows below.

### Questions

1. **(applied)** Classify five changes to CARELINE against the three classes: a
   new `Observation` unit conversion, a nightly utilisation report, a FHIR
   façade field addition, a local script that reconciles appointment counts for
   an analyst, and a change to the validator that rejects out-of-range
   observations. For each, name the fact in the record that would be wrong and
   how it would be withdrawn.
2. **(discussion)** The regulated ladders are externally audited and this
   field's are self-set. Argue whether external audit or better instruments is
   the more important difference, and name the evidence that would settle it.
3. **(evidence drill)** A vendor page states that a given safety class
   "requires unit testing". Grade the claim and state what you would have to
   read to support or correct it, given what this section says about the
   renderings.
4. **(case extension)** The automotive property-model exercise raised issues
   against both implementations and the specification. Take the LEDGERWORKS
   period-close specification and say what it would mean for a property model to
   raise an issue against the specification rather than the code, and who would
   adjudicate it.

## 7.3 Tests, and the adequacy criterion that is not coverage

```yaml
id: SIE617-07-03
title: Tests, and the adequacy criterion that is not coverage
reading_minutes: 8
with_questions: 14
prerequisites: [SIE617-07-02]
cases: [CASE-google-mutation (P1), CASE-hana-shortcut-tests (M1), CASE-evalplus (P1), CASE-agentic-pbt (P1), CASE-autosar-qc (P2)]
artefact: ART-617-07-A
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

A clause that requires tests and does not name an adequacy criterion has
required nothing, because the generator will supply tests to whatever criterion
is measured. Coverage is the criterion most standards reach for, and it is the
one that machine-authored code defeats most cheaply: the defect classes in
machine-authored code (SIE 617, unit 6) are overwhelmingly classes that
executed lines cannot distinguish, since the wrong branch runs and returns a
plausible value.

The best-evidenced alternative is fault-based. Mutation testing has been run
inside a mandatory review process at industrial scale: 1.1 million mutants over
more than 70,000 changes surfaced about 150,000 findings during review, serving
roughly 6,000 engineers and about 30% of changes with statement coverage, with
a later evaluation over almost 17 million mutants and 760,000 changes [A, 2017
to 2021, one large software organisation]. The instructive part is what made it
usable: suppression of uninteresting code, one mutant per line, and operator
selection by historical performance, adopted because developers initially
classified the large majority of reported mutants as unhelpful. A clause that
names a mutation score therefore has to name the mutant set and the suppression
rules with it, or the number means something different every quarter.

The criterion is also gameable, and the generator games it in both directions.
In the two-database study, iterative repair loops drove models to prioritise
compilability over semantic effectiveness, producing trivial or empty test
bodies and commenting out assertions to clear build errors; and on the
open-source engine every evaluated model reportedly reached a mutation score of
100% against a human-written baseline of 52.79%, with the generated test shown
to be a near-verbatim copy of the human test [C, 2026, two database systems,
primary not opened]. The numeric scores differ between renderings of this work,
and a third-party review carrying a different set of figures is excluded here
on authority grounds; the uncontested findings are the direction of the
shortcut and the gap between the public and the proprietary system. Adequacy
achieved by reproducing the existing suite is indistinguishable, in any metric
computed over the suite, from adequacy achieved by understanding the code.

The deeper point is that a suite's adequacy is a claim about the inputs it never
tries. Extending a widely used code-generation benchmark's test suite by about
80×, using corner-case seed inputs together with mutation-based input
generation, dropped reported pass rates across 26 models by up to 19.3 to 28.9
percentage points and changed the model rankings; one problem's pass rate fell
28.5% once inputs distinguishing ordered from unordered output were present
[A, 2023, laboratory benchmark, 26 models]. The finding is structural rather
than current, concerning the relation between a suite and an input space, and
it is carried with the 2026 instance above alongside.

For Class 1, the clause this programme requires is properties derived from the
specification rather than from the code, which is the executable specification
of SIE 617, unit 2 put to work as an entry condition. A property derived from
the code cannot falsify the code. The regulated instance in the previous
section did it from specification text; the current instance does it with
generation in the loop. An agent generating property-based tests across 100
popular Python packages produced bug reports of which 56% were judged valid on
manual review by two independent scorers resolving disagreements by consensus,
and 32% valid and worth reporting to maintainers; among the 21 top-scoring
reports, 86% were valid and 81% reportable, and five were filed, four with
patches, of which three were merged [C, 2025, 100 packages, workshop paper,
conflicted]. Two things follow for a standard. Generated properties have a
measurable yield, so the clause can require the yield to be recorded rather
than assumed. And the yield rises steeply with ranking, which means the
adjudication step is part of the instrument and not an administrative
afterthought.

A Class 1 testing clause therefore carries four fields: the adequacy criterion
and its scope, usually the changed lines; the derivation of the properties, and
specifically whether they came from the specification or the implementation;
the identity and version of whatever generated the tests; and the adjudication
rule for disputed findings. Class 2 carries the first and the third. Class 3
carries none of them.

### Questions

1. **(applied)** Write the Class 1 testing clause for the MERIDIAN
   attendance-to-fee posting routine, filling all four fields. Then run it
   against a generated change and report the mutation score on the changed lines
   together with the mutant set and suppression rules you used.
2. **(case extension)** The two-database study found the shortcut under an
   iterative repair loop that optimised for compilability. Change one variable —
   make the repair loop optimise for mutation score instead — and say what
   shortcut you would expect, and what clause would catch it.
3. **(judgement drill)** A team's generated property suite yields findings at
   roughly the published 56% validity rate, and triage of the invalid half
   consumes more reviewer time than the suite saves. Decide whether to keep the
   suite in the standard, and state the measurement that would justify the
   decision either way.
4. **(diagnostic)** `print: drop` A Class 1 change reports 100% line and branch
   coverage on its changed lines and nothing else. How many of the four fields
   of the Class 1 testing clause does that record satisfy: (a) none; (b) the
   adequacy criterion only; (c) the criterion and its scope; (d) all four.

## 7.4 Static analysis and human review: two instruments, two scopes

```yaml
id: SIE617-07-04
title: Static analysis and human review, two instruments and two scopes
reading_minutes: 8
with_questions: 13
prerequisites: [SIE617-07-03]
cases: [CASE-sp80053-sa11 (S1), CASE-sp80053b-baselines (S1), CASE-aigen-cpp-prod (P1), CASE-odc-human-ai (M1), CASE-modern-code-review (M1), CASE-android-memsafe (M1)]
artefact: ART-617-07-C
outcome: LO2
durability: durable
review_by: 2029-06
```

The federal catalogue separates the two inspection instruments and says what
each is for. Static code analysis is required "to identify common flaws and
document the results of the analysis"; dynamic code analysis carries the same
wording for a different class of flaw; and manual code review is a separate
enhancement whose guidance states that such reviews are "usually reserved for
the critical software and firmware components of systems" and are effective at
identifying weaknesses "that require knowledge of the application's
requirements or context that, in most cases, is unavailable to automated
analytic tools and techniques, such as static and dynamic analysis" [A, NIST
SP 800-53 Rev. 5.2.0, SA-11(1), SA-11(4) and its discussion]. Verification
by consequence is written into the guidance itself: manual review is allocated
by criticality, not applied uniformly.

One finding from reading that catalogue at source should temper any appeal to
it. The static code analysis enhancement appears in none of the three published
baselines — low, moderate or high — and is available only through tailoring,
as is manual code review [A, NIST SP 800-53B baselines in OSCAL 5.2.0,
2026-10-22]. The baselines are starting points and tailoring is the mechanism
the catalogue intends, so this is not a defect; but a team that writes "static
analysis required at the high baseline" into its standard has stated something
the baseline does not say, and an auditor reading the baseline will not find it.

What static analysis actually yields on machine-authored code is uneven in a
way that matters for where it is placed in a standard. In the production
monorepo, the AI-to-human finding-rate ratios ran 1.23 for efficiency and 1.08
for maintainability but 0.94 for correctness and safety, with
interface-and-coupling burden and copy-and-allocation overhead together
accounting for 82.21% of the total positive rate gap [B, 2025-04 to 2026-04,
conflicted]. The instrument is strongest where the consequence is weakest. It
is a genuine element of the Class 1 standard, and it is not the element that
protects the record.

The tools' own limits are stated by the people who use them for measurement. A
study matching 507,044 instances of human and generated code classified defects
by static-analysis rules alone and says so, recording that runtime behaviour,
context-specific errors and deeper semantics were not assessed; within that
scope it found log-related exposure at 30,031 instances for one model against
3,736 for human code, and vulnerable-sample shares in Java of 3% human against
8.18% and 19.56% for two models [B, 2025, public corpus and three models]. Read
as a standard-setting input, this says that a static-analysis clause can bound
a class of flaw it has rules for and cannot bound the subtly wrong invariant.

Human review is the element asked to cover the residue, and the measured
account of what review produces is not primarily defects. Across industrial
teams, although "finding defects remains the main motivation for review", in
practice "code and change understanding is the key aspect of code reviewing",
with reviewers' understanding needs largely unmet by their tools and defect
finding delivered less reliably than expected [A, to 2013, industrial teams].
The structural claim, that review is an understanding activity, is what
justifies its place in the Class 1 standard: the independent reader is there to
establish that the change means what the specification says, which is exactly
the thing no rule set has a rule for. The clause must therefore record
independence rather than approval, in the catalogue's sense of an agent who did
not produce the item verifying the plan and the evidence.

The cheapest clause, where it is available, removes the class instead of
inspecting for it. One mobile platform vendor reports the share of
vulnerabilities attributable to memory safety falling from 76% in 2019 to 24%
in 2024 as new code moved to a memory-safe language, with a 2025 update putting
it below 20%, and separately a rollback rate for medium and large changes in
the new language around four times lower [B for the 2019–2024 series, C for the
2025 figure, vendor's own partly disclosed method]. No static-analysis rule set
and no reviewer achieved that; a construction decision did. A standard that
lists only checks will never express this option, which is why the clause set
in this chapter carries a construction field above its inspection fields.

### Questions

1. **(applied)** Take the CARELINE FHIR façade and write the static-analysis
   clause for Class 1 changes to it: rule set and version, the disposition rule,
   who may waive a finding, and what is retained. Then name one defect class in
   the façade that the clause cannot bound, and say which element covers it.
2. **(evidence drill)** "The federal control catalogue requires static analysis
   for high-impact systems." Grade this claim, say what is wrong with it, and
   write the supportable form.
3. **(judgement drill)** A team's standard requires that no static-analysis
   finding be waived by the author of the change. Review throughput falls and
   the team proposes that authors may waive findings in categories where the
   measured finding-rate ratio favours machine-authored code. Decide, and name
   what you would measure to review the decision in six months.

## 7.5 Migration rehearsal: the element with no substitute

```yaml
id: SIE617-07-05
title: Migration rehearsal, the element with no substitute
reading_minutes: 8
with_questions: 14
prerequisites: [SIE617-07-02]
cases: [CASE-sp80053b-baselines (S1), CASE-ghost-test-replica (T1), CASE-aws-dns-2025 (F2), CASE-inferno-g10 (T1)]
artefact: ART-617-07-C
outcome: LO6
durability: durable
review_by: 2029-06
```

The fourth element applies to a narrower set of changes than the other three:
those that alter the shape or the meaning of facts already stored. A test suite
can be run again, a static-analysis finding can be fixed and the tool re-run, a
reviewer can read the diff a second time. A migration that has altered four
thousand historical rows cannot be re-run, and the thing a rehearsal verifies
is precisely the step that is not repeatable.

The control catalogue places it at the top of its ladder. Changes must be
analysed for impact prior to implementation at every impact level; analysis of
changes "in a separate test environment before implementation in an operational
environment, looking for security and privacy impacts due to flaws, weaknesses,
incompatibility, or intentional malice" appears only in the high baseline,
with a discussion requiring separation sufficient "to ensure that activities in
the test environment do not impact activities in the operational environment
and that information in the operational environment is not inadvertently
transmitted to the test environment"; and a further enhancement requires that
after a change the impacted controls be verified as "implemented correctly,
operating as intended, and producing the desired outcome" [A, NIST SP 800-53
Rev. 5.2.0 CM-4, CM-4(1), CM-4(2), with SP 800-53B baseline allocation,
2026-10-22]. Note the asymmetry the standard builds in: impact analysis for
everyone, a separate environment only for the top class.

What makes a rehearsal verification rather than reassurance is that its output
is a computed artefact. A widely deployed online schema-change tool documents
the distinction in one flag. Under its test mode the tool connects to a
replica, "verify this is indeed a replica and not a master", performs
everything there, from schema reads and ghost-table creation to row copy and
binary-log replay, then stops replication, swaps the tables through its normal cut-over
path and "immediately revert[s] the swap", terminating without dropping
anything so that the original and ghost tables are both left in place for
comparison; the documentation then instructs the operator to checksum the
entire table data, and records the project's own practice of using a trivial
`engine=innodb` alteration so the two tables are structurally identical and an
`md5sum` over the whole dataset is a valid comparison, with an explicit
shared-column list required when columns are added or dropped [A, documentation
as published, read 2026-12]. Two costs are documented with it: the test
requires the `SUPER` privilege, and it stops replication on the rehearsal host.

The neighbouring flag performs the same migration and keeps it. One
configuration field separates a rehearsal from a migration, which is the same
structure as the admission-control finding carried in this programme's canon,
where a policy's action field decides whether identical text is a gate or a
dashboard. A standard that names the tool and not the flag has specified
nothing, and this is the single most common way a rehearsal clause is satisfied
on paper and not in fact.

A rehearsal also verifies only what it exercises, and the published record
contains a clear instance of the residue. A hyperscale provider attributed a
regional disruption over 19 and 20 October 2025, in three distinct periods of
impact, to a latent race condition in automated DNS management for a managed
database service, which left the regional endpoint's DNS record empty;
dependent services failed for hours after restoration and the automation was
disabled worldwide pending safeguards [B, 2025-10, provider's own post-event
summary read through independent reporting of it]. The case is adjacent, in that it
concerns automation rather than code generation, and is named as adjacent.
Its bearing on a rehearsal clause is exact: an unloaded single run of a
migration cannot surface a condition whose trigger is concurrency, so the
clause has to state what load and what concurrency the rehearsal ran under, or
the evidence it produces is evidence about a quieter system than the one being
changed.

Where a regime wants a rehearsal to be checkable by someone else, it publishes
the test. The health-IT certification criterion described earlier ships not
only an executable consumer but a conformant reference server and synthetic
test data against named specification versions [A as documentation of the
published test method, 2024 to 2025]. That is the model for the artefact a
Class 1 rehearsal should leave behind: a fixture, a procedure and a comparison
that a successor can re-execute without the engineer who ran it.

The design of the rehearsal itself, meaning what to copy, how to construct the
reversal and how to prove the records survived, belongs to migration and
rollback rehearsal (SIE 617, unit 11). What belongs here is the entry condition: for a
Class 1 change that alters stored facts, the standard requires a rehearsal on a
copy, an exercised reversal, a computed comparison of before and after, a
statement of the load it ran under, and retention of all four. A documented
rollback procedure that has never been executed satisfies none of this.

### Questions

1. **(applied)** Rehearse one schema change on MERIDIAN: add a
   primary-contact constraint to `guardians` where the data contain
   relationships contradicting the custody fields. Produce the four retained
   artefacts the clause requires and state how many rows the reversal could not
   restore.
2. **(case extension)** The schema-change tool's test mode stops replication on
   the rehearsal host. Change one variable — a system of record where no replica
   may be taken out of service — and say what rehearsal remains available and
   what the standard should accept instead.
3. **(judgement drill)** A LEDGERWORKS period-close migration is rehearsed
   successfully on a copy, and the comparison is clean. On the production run,
   concurrent postings are present that the rehearsal did not have. Decide
   whether the clause was satisfied, and write the amendment.
4. **(evidence drill)** A team's dossier records "rollback tested". Grade this
   as evidence and state the four things it would have to say instead.

## 7.6 Glue, the promotion path, and proving the standard discriminates

```yaml
id: SIE617-07-06
title: Glue, the promotion path, and proving the standard discriminates
reading_minutes: 8
with_questions: 14
prerequisites: [SIE617-07-04, SIE617-07-05]
cases: [CASE-sp80053b-baselines (S1), CASE-pkg-hallucination (M1), CASE-radar-meta (P1), CASE-ai-pr-triage (M1), CASE-inherited-gen (F2)]
artefact: ART-617-07-B
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

Glue is defined negatively and that is deliberate: code whose wrong results are
not written anywhere another system reconciles to, and whose failure is
detected by the next run. It is exempt from all four elements. An exempt class
is not a lapse in a standard; it is what makes the standard affordable, and it
has standards backing. The low baseline's 149 controls include impact analysis
and exclude developer testing and evaluation and software integrity
verification altogether [A, NIST SP 800-53B, OSCAL 5.2.0, 2026-10-22].

Glue is not exempt from everything. Three obligations survive, and each
corresponds to a way the exemption is lost.

The first is the dependency check, because a glue script's import list executes
with whatever authority runs the script. Across 576,000 generated code samples
from 16 models in two languages, renderings of the full text report 19.7% of
recommended packages as non-existent and 205,474 unique hallucinated package
names, with mitigation reducing one model's rate below 3% [B, 2024 to 2025,
laboratory measurement across 16 models; peer-reviewed venue, primary not
opened]. A non-existent name is a registration somebody else can make. The
consequence of a glue change is therefore not bounded by what the glue computes.

The second is reclassification on any of four triggers: the code acquires write
authority over a record; its output becomes an input to a Class 1 computation;
it enters the path a validator depends on; or it introduces a dependency that
executes inside a Class 1 environment. The triggers are about consequence
acquired, not code changed, so a Class 3 module can be promoted by a commit in
a different repository and nobody will receive a notification.

The third is that the exemption must be recorded as a decision rather than
inherited as a silence. The record holds one account of what the alternative
produces: a team taking over an AI-generated product reported broken
authorisation, hardcoded secrets, no deployment process and no tests, and warned
that co-generated tests confirm what the code does rather than what it should do
[C, 2026, single engineering team, unnamed product, uncorroborated, supports
nothing about prevalence]. The mechanism is the one this section describes: a
system treated as glue for as long as it was glue, and never reclassified when
it became the product.

That a low class can be enforced automatically at scale is reasonably
evidenced. An automated review path for diffs scored below a risk cutoff
handled more than 535,000 diffs with more than 331,000 landed, and moving the
cutoff from the 25th to the 50th percentile raised the approval rate to 60.31%
[C, 2026, large platform operator, operator's own system and measurement,
conflicted]. The safety figures circulating for that system are mutually
inconsistent — reverts at one third, one fiftieth and one thirteenth of the
non-automated rate in three summaries, and a median time-to-close reduction of
"over 330%", which cannot be a reduction — so none of them is asserted here.
What the scale and calibration figures do establish is that a risk-scored
exemption path is operable, which is the mechanism a three-class standard needs
for its bottom class.

The standard's characteristic failure is not misclassification but
non-enforcement, and this now has a measurement. Across 33,707 agent-authored
pull requests in 2,807 repositories, 28.3% completed in under one minute and
17.2% of pull requests flagged as high-risk were merged anyway; at a 20% review
budget the paper reports 69% of total review effort captured in its body while
its conclusion claims 86.2% oracle capture at the same budget and does not
reconcile the two [B, 2026, open-source repositories; the unreconciled pair is
reported as unreconciled]. A standard under which a high-risk flag is merged
one time in six is not a strict standard being strained. It is a routing
suggestion.

Which is why the last clause of any verification standard is a measurement of
itself. A standard that has never refused anything is indistinguishable from an
absent one, and the two are separated by replaying known-bad changes: count
refusals per clause per class per period, and for every clause with no
refusals, submit a seeded change that the clause should reject and record
whether it did. A clause that rejects nothing and rejects nothing seeded is
redundant and should be removed, which is a real saving; a clause that rejects
nothing and does reject the seeded change is unenforced, which is a different
problem with a different remedy. The seeded-defect review carried into the
delivered-module review (SIE 617, unit 12) is the same instrument pointed at
people rather than at clauses.

### Questions

1. **(applied)** Take three Class 3 scripts in the MERIDIAN estate and test each
   against the four promotion triggers. For any that promote, write the Class 1
   or Class 2 clause set that now applies and name who should have been told.
2. **(judgement drill)** A standard's static-analysis clause has produced no
   refusals in two quarters. Decide whether to remove it, and state what you
   would do first and what result would reverse your decision.
3. **(discussion)** The automated low-risk path's safety figures circulate in
   three mutually inconsistent forms. Discuss whether an operator publishing an
   exemption mechanism owes the field a reconciled safety figure before others
   copy the mechanism, and what the field should do in the meantime.
4. **(evidence drill)** "A 20% review budget captures 86.2% of review effort."
   Grade the claim, name the discrepancy inside its own source, and state what
   you would report instead.

## Artefacts

### ART-617-07-A — Verification standard clause set, by consequence class

**Kind:** clause set · **Version:** 1.0, 2026-12 · **Owner role:** the owner of
the system of record, who signs the class definitions; the engineering lead
holds the element sets · **Usable without modification:** yes · **Feeds:**
ART-617-07-B, ART-617-07-C, the verification dossier this unit produces, the
review protocol for a named class of change (SIE 617, unit 5), the migration
and rollback rehearsal design (SIE 617, unit 11), the delivered-module review
(SIE 617, unit 12)

Blank form. One clause set per system of record. Each clause has four parts:
the class it binds, the check, the disposition rule, and the refusing role.
A clause with no refusing role is deleted rather than kept.

```
CLASS DEFINITIONS (signed by the owner of the record)
  C1  <what a wrong result writes, and how it would be withdrawn>
  C2  <what a wrong result reaches, and why withdrawal costs no history>
  C3  <what is written nowhere another system reconciles to>
  PROMOTION TRIGGERS <the events that move a change up a class>

CLASS 1 — ELEMENT SET
  CONSTRUCTION   <defect classes removed by language, type or schema choice
                  rather than inspected for; stated before the checks>
  TESTS          criterion: <fault-based criterion and threshold>
                 scope:     <changed lines / changed module>
                 derivation:<properties from specification | from code>
                 generator: <name and version of whatever wrote the tests>
                 adjudication: <who rules on a disputed finding>
  STATIC         rule set and version: <...>
                 disposition: <block | warn>, and who may waive
  REVIEW         independence: <who may not be the reviewer>
                 recorded:   <what the reviewer asserts, narrowly enough
                              to be false>
  REHEARSAL      applies when: <change alters shape or meaning of stored facts>
                 copy:       <what is copied, and how recent>
                 reversal:   <executed, not documented>
                 comparison: <the computed artefact retained>
                 load:       <concurrency and volume the rehearsal ran under>
  REFUSAL        <role with standing authority to refuse, and the record kept>

CLASS 2 — ELEMENT SET   <subset, with each omission given a reason>
CLASS 3 — EXEMPT FROM   <the elements>
         NOT EXEMPT FROM <dependency check; reclassification review; recorded
                          exemption decision>
```

Worked example — LEDGERWORKS, changes to the period-close routine.

```
CLASS DEFINITIONS
  C1  Any change to journal_entries, journal_lines, the trial-balance
      computation, period_close.closed, or to validator V-LW-CLOSE. A wrong
      result is a posted entry; withdrawal requires a reversing entry and
      leaves both in the record.
  C2  Adjustment-batch narrative parsing and account-code suggestion, which
      reach V-LW-CLOSE and not the ledger. A wrong result is refused or
      quarantined before posting.
  C3  The month-end variance spreadsheet export and the local reconciliation
      script used by the finance analyst.
  PROMOTION TRIGGERS  Write authority acquired; output consumed by the
      trial-balance computation; code placed in V-LW-CLOSE's path; a new
      dependency executing in the posting environment.

CLASS 1 — ELEMENT SET
  CONSTRUCTION   Amounts as integer minor units, never floating point.
                 Period state read through a single accessor that cannot
                 return a stale value. Removes two defect classes outright.
  TESTS          criterion:   mutation score >= 0.85 on changed lines,
                              mutant set LW-M-3, one mutant per line,
                              arithmetic and comparison operators only
                 scope:       changed lines
                 derivation:  properties from SPEC-LW-CLOSE-04 clauses 1-3;
                              properties derived from the implementation are
                              not admissible as acceptance evidence
                 generator:   recorded per run, name and version
                 adjudication: the reviewer of record, not the author
  STATIC         rule set:    LW-SAST-2026.11, all correctness and
                              concurrency rules at block
                 disposition: block; no finding waivable by the author;
                              waiver by the engineering lead, recorded
  REVIEW         independence: not the engineer who ran the generation
                 recorded:     "the routine refuses a batch whose lines fall
                               in a closed period, and I traced the refusal
                               path in the code"
  REHEARSAL      applies when: any change to period_close semantics or to
                               the 4,000 unbalanced historical rows
                 copy:        restored snapshot, no older than 24 hours
                 reversal:    executed on the copy
                 comparison:  trial balance per period before and after,
                               plus row-level checksum of journal_lines
                 load:        10 concurrent posting sessions minimum
  REFUSAL        the owner of the record; refusal recorded with the clause
                 number that produced it

CLASS 2 — ELEMENT SET
  TESTS (criterion and generator only); STATIC (warn, not block); REVIEW
  not required. Omissions reasoned: every output passes V-LW-CLOSE, which
  recomputes independently and refuses on its own authority.

CLASS 3 — EXEMPT FROM tests, static, review, rehearsal.
         NOT EXEMPT FROM dependency check on every import; reclassification
         review at each release; the exemption decision recorded with a date
         and a named decider.
```

**When not to use this.** Not for a system of record whose owner cannot be
identified, because the class definitions then have no signatory and the
element sets will be renegotiated by whoever is under delivery pressure. Not as
a substitute for the review protocol: this artefact says what must be true
before a change lands, and says nothing about how scarce reviewer minutes are
allocated among the changes that qualify. Not for a codebase with no
authoritative record at all, where every change is Class 3 and the clause set
collapses to the dependency check.

### ART-617-07-B — Clause-discrimination audit

**Kind:** measurement protocol · **Version:** 1.0, 2026-12 · **Owner role:**
the engineering lead, reporting to the owner of the record · **Usable without
modification:** needs a per-system seeded-change bank · **Feeds:**
ART-617-07-A (clause amendments), the seeded-defect bank held for the
delivered-module review (SIE 617, unit 12)

Blank form. Run once per quarter per class. The question is not whether the
standard is followed but whether it rejects anything.

```
1. Count. For each clause, over the period: changes subject to it; refusals
   produced; refusals overturned, and by whom.
2. Partition the clauses into three sets:
   ACTIVE     refusals > 0
   SILENT     refusals = 0
   OVERTURNED refusals > 0 and overturn rate above the stated threshold
3. For every SILENT clause, draw one seeded change from the bank that the
   clause should reject. Submit it through the normal path. Record the
   outcome: REJECTED BY THE CLAUSE / REJECTED BY A DIFFERENT CLAUSE /
   MERGED.
4. Classify each SILENT clause:
   REDUNDANT   seeded change rejected by a different clause -> delete the
               clause and record the saving
   UNENFORCED  seeded change merged -> the clause is a suggestion; fix the
               enforcement point, not the wording
   LATENT      seeded change rejected by this clause -> keep, no change
5. For every OVERTURNED clause, record who overturned and on what stated
   ground. An overturn by the author of the change is a finding about the
   refusal authority, not about the clause.
6. Report four numbers to the owner of the record: active clauses, deleted
   clauses, unenforced clauses, and overturns by the author.
7. Retain the seeded changes used, and rotate them, or they leak.
```

Worked example — CARELINE, Class 1 clauses, one quarter.

```
Clause           Subject  Refusals  Overturned   Set
C1-TESTS            41        6         1       ACTIVE
C1-STATIC           41       23         9       OVERTURNED (22% threshold)
C1-REVIEW           41        2         0       ACTIVE
C1-REHEARSAL         7        0         -       SILENT
C1-CONSTRUCTION     41        0         -       SILENT

Seeded changes submitted for the two SILENT clauses:
  C1-REHEARSAL   seed: Observation unit normalisation applied to pre-2020
                 rows with no reversal path.
                 Outcome: MERGED -> UNENFORCED. The clause existed; no step
                 in the pipeline read it. Enforcement point added at the
                 migration runner, not in the wording.
  C1-CONSTRUCTION seed: observation value as a float with the unit in a
                 free-text field.
                 Outcome: REJECTED BY A DIFFERENT CLAUSE (C1-STATIC rule
                 UNIT-02) -> REDUNDANT. Clause deleted; the saving is one
                 fewer field in every dossier.

C1-STATIC overturns: 9 of 23, of which 4 by the author of the change.
Finding reported: the refusal authority is not held where the standard says.
Report: active 2, deleted 1, unenforced 1, author overturns 4.
```

**When not to use this.** Not in the first two quarters of a new standard,
where every clause is silent for lack of volume and the audit will delete
clauses that have not had a chance to fire. Not where the seeded-change bank
is visible to the teams being measured, which converts the audit into an
examination of the bank. Not as a quality metric for individuals; the unit of
account is the clause.

### ART-617-07-C — Class 1 commit-gate evidence checklist

**Kind:** checklist · **Version:** 1.0, 2026-12 · **Owner role:** the reviewer
of record, who must not be the engineer who ran the generation · **Usable
without modification:** yes · **Feeds:** the verification dossier this unit
produces, ART-617-07-B

Blank form. One per Class 1 change. Every line is either a retained artefact or
a reason it does not apply. "Done" is not an answer; the answer is where the
evidence is.

```
[ ] 1  Class recorded, with the fact in the record that a wrong result
       would write.
[ ] 2  Construction decisions stated, with the defect class each removes.
[ ] 3  Adequacy criterion met: figure, mutant set, suppression rules, scope.
[ ] 4  Property derivation stated: specification clause ids, or a recorded
       reason why implementation-derived properties were accepted.
[ ] 5  Generator identity and version recorded for code and for tests.
[ ] 6  Static analysis: rule set version, findings, disposition of each,
       and the role that waived any.
[ ] 7  Review: reviewer named, independence asserted, and the narrow claim
       the reviewer is making recorded in their own words.
[ ] 8  Rehearsal applicability decided and the decision recorded.
[ ] 9  If applicable: copy age, reversal executed, comparison artefact,
       load and concurrency.
[ ] 10 Refusals produced anywhere in this change, with clause numbers,
       including refusals later cleared.
[ ] 11 Retention location for items 3, 6, 7 and 9, reachable by a successor
       without access to the generation conversation.
```

Worked example — MERIDIAN, attendance-to-fee posting, one change.

```
1  Class 1. A wrong result posts a fee to fee_ledger against the wrong
   student across the two legacy ID schemes.
2  Fee amounts integer minor units; student identity resolved only through
   the canonical-id view, so the duplicate-record class cannot be reached
   from this routine.
3  Mutation score 0.88 on 214 changed lines; mutant set MER-M-2; one mutant
   per line; arithmetic, comparison and boundary operators.
4  Properties from SPEC-MER-FEE-02 clauses 1, 2, 4. Clause 3 has no
   property: half-day attendance granularity before 2019 makes the
   per-period total unrecoverable, recorded as a specification gap.
5  Code and tests generated, generator name and version recorded in the
   dossier; tests for clause 2 written by hand after two generated attempts
   asserted on fixture student ids.
6  MER-SAST-2026.11; 7 findings; 6 fixed; 1 waived (unused parameter in a
   logging helper) by the engineering lead, recorded.
7  Reviewer: second engineer, uninvolved in the generation. Claim recorded:
   "a fee posting for a student with two legacy ids resolves to one
   canonical id, and I traced the resolution for id pair 10044/10051."
8  Applicable: the change adds a nullable column to fee_ledger and
   backfills it.
9  Snapshot 11 hours old; reversal executed on the copy; comparison =
   per-student fee totals plus row checksum of fee_ledger; load 8
   concurrent attendance imports.
10 Two refusals: C1-STATIC (fixed), C1-REHEARSAL (first rehearsal ran with
   no concurrency and was refused by the reviewer of record).
11 Dossier MER-2026-11-07 in the change record, not in a chat log.
```

**When not to use this.** Not for Class 2 or Class 3 changes, where it will be
completed as paperwork and will teach the team that the list is paperwork. Not
as a gate operated by the author of the change, since items 7 and 10 are
precisely the items an author cannot attest to. Not in place of the rehearsal
design itself, which is unit 11's artefact; this list only establishes that the
rehearsal happened and left evidence.

## Assessment notes

**7.1 Q1 (applied).** A good answer produces a clause with all five parts, and
the discriminating part is the refusing role. Strong answers name a role that
is not the delivery team and state what the role may refuse on. The second half
of the question is the real test: a creditable answer says what a reader could
establish in two years — which criterion was met, at what figure, against which
specification clause — and concedes what the record would not establish, such
as whether the reviewer understood the change. Answers that record "tests
passed" have produced an unfalsifiable record.

**7.1 Q2 (judgement drill).** A good answer uses the finding-rate profile
against the proposal rather than against the proposer: the measured gap between
machine and human output is largest in efficiency and maintainability and
smallest, at 0.94, in correctness and safety, so an authorship-keyed standard
spends its strictness where consequence is lowest. The best answers then concede
the proposal's genuine advantage — authorship is cheap to determine and class is
not, and a provenance label is auditable while a class judgement is contestable
— and propose the hybrid, which is class as the key with provenance recorded for
later measurement. Answers that argue machine-authored code is simply equivalent
in risk have overread the ratio.

**7.1 Q3 (evidence drill).** The claim is Grade C, from a preprint whose
figures differ between renderings, measured on an open-source engine where the
generated test was a near-verbatim copy of an existing human test. The required
answer names memorisation as the alternative explanation. On MERIDIAN the
measurement needed is a mutation score computed on MERIDIAN's own mutant set
against tests generated without access to the existing suite, and strong
answers add that the existing suite must be withheld from the generator's
context for the figure to mean anything.

**7.2 Q1 (applied).** Credit turns on the two Class 1 items being identified:
the validator change and the unit conversion, the second because an
`Observation` unit conversion rewrites the meaning of stored facts. The report
and the analyst's script are Class 2 and Class 3, and the façade field addition
is the hard one — Class 1 where the façade exposes a field the underlying schema
does not constrain, which is CARELINE's documented defect. Answers that classify
by subsystem rather than by what a wrong result writes have not done the
exercise.

**7.2 Q2 (discussion).** The disagreement is genuine and unresolved. The case
for external audit rests on the observation that a self-set standard is
renegotiated under delivery pressure, and that the measured non-enforcement
rate in this chapter is what self-enforcement delivers. The case for instruments
rests on the aviation ladder fixing structural coverage, which this chapter's
own evidence shows does not track fault detection. A good answer does not split
the difference; it names what would settle it, which is an escaped-defect
comparison across rungs in either world, and notes that the airborne standard's
own justification literature says the data probably do not exist.

**7.2 Q3 (evidence drill).** Grade D as stated, because the renderings of the
clause-applicability tables disagree and the page is a vendor's summary. The
supportable form names the direction — obligations increase with safety class —
and attributes the clause-level table to the specific rendering. The required
answer is that the standard itself must be read, and the honest consequence is
that a paywalled standard is consumed through renderings that do not agree,
which is a defect in the field's access to its own prior art rather than in the
student's reasoning.

**7.2 Q4 (case extension).** A good answer recognises that a property model
raising an issue against the specification is the normal and valuable outcome,
not a failure of the exercise, and that the adjudicator is the owner of the
record rather than the engineer. The strongest answers identify which
LEDGERWORKS clause would fail first — most pick the per-period balance, which
the specification states for entries and not for periods — and say what the
amendment costs, which is a decision about the 4,000 historical unbalanced rows.

**7.3 Q1 (applied).** The clause is the easy half. Credit concentrates on
whether the mutant set and suppression rules are stated precisely enough for
the figure to be comparable next quarter, and on whether the derivation field
honestly records properties taken from the implementation where that happened.
A reported score with no mutant set is not a measurement. Answers reporting a
score above 0.95 on a first attempt should be examined for mutants generated
from the test suite rather than from the code.

**7.3 Q2 (case extension).** The expected answer is that a repair loop
optimising mutation score will generate tests that kill mutants by asserting on
the implementation's current output rather than on the specified property —
oracle capture of the code. The catching clause is the derivation field plus an
adjudication rule that rejects assertions traceable to observed output. Strong
answers note that this shortcut is harder to see than the compilability one
because the resulting suite looks excellent on every metric.

**7.3 Q3 (judgement drill).** Either decision is creditable. What is assessed
is whether the answer states the comparison properly: reviewer minutes consumed
by triage against defects that would otherwise have escaped, with a denominator.
Strong answers propose keeping the suite behind a ranking step, citing the rise
from 56% to 86% validity among top-ranked findings, and set a review date.
Answers that drop the suite because the false-positive rate "feels high" have
not measured anything.

**7.4 Q1 (applied).** A good answer states a rule-set version, because an
unversioned rule set makes the clause's output incomparable between quarters,
and names a waiver authority that is not the author. The discriminating half is
the second: the façade exposes fields the underlying schema does not constrain,
which no rule set has a rule for, and the covering element is human review with
its narrow recorded claim. Answers that assign the uncovered class to static
analysis with a stricter configuration have missed the scope argument.

**7.4 Q2 (evidence drill).** The claim is false as stated and should be graded
accordingly: the static code analysis enhancement appears in none of the three
published baselines and is reached only by tailoring. The supportable form says
that the catalogue provides the control and the baselines do not select it, so
an organisation requiring it is tailoring and should say so. Credit answers that
note the baselines are designed as starting points, and mark down answers that
treat the absence as a defect in the catalogue.

**7.4 Q3 (judgement drill).** Either decision can be defended, and the weak
answer is the one that accepts the category argument without noticing its shape:
the categories where the ratio favours machine-authored code are efficiency and
maintainability, so waiving there is defensible, while the proposal as written
would also permit waivers in correctness and safety, where the ratio is 0.94 and
close to parity. A good answer narrows the waiver to named categories, keeps the
author exclusion, and names the measurement — escaped defects by category over
two quarters, with the waiver log as the denominator.

**7.5 Q1 (applied).** The discriminating item is the honest count of rows the
reversal could not restore. MERIDIAN's guardian data contain relationships
contradicting the custody fields, so a constraint added and then reversed will
not return the table to its prior state for every row. A good answer reports
the number and says what it implies for the clause: that reversibility is a
property of a change plus a data set, not of a change.

**7.5 Q2 (case extension).** A good answer identifies what is lost when no
replica may be stopped — the clean side-by-side comparison — and proposes what
remains: a restored snapshot on separate hardware, a shadow write path, or a
comparison computed from the binary log. The strongest answers state which
property of the original rehearsal each substitute fails to preserve, and
recommend that the standard accept the substitute with the lost property named
rather than silently.

**7.5 Q3 (judgement drill).** The clause was not satisfied, and the reason is
the load field. A good answer amends the clause rather than the verdict, and
sets the concurrency figure from the production profile rather than from
convenience. The best answers connect it to the race-condition case and note
that a rehearsal's load statement is what makes its evidence transferable to
the production run.

**7.5 Q4 (evidence drill).** "Rollback tested" is Grade D as evidence: no
method, no date, no artefact. The four things are the copy and its age, the
executed reversal, the computed comparison, and the load. Strong answers add
that a documented but unexecuted procedure should be recorded as absent rather
than as weak evidence.

**7.6 Q1 (applied).** A good answer finds at least one promotion, because an
analyst's reconciliation script in a school estate reliably acquires a consumer.
Credit the identification of who should have been told: the owner of the record,
not the script's author. The strongest answers note that the trigger fired in a
different repository and propose where the detection would have to live.

**7.6 Q2 (judgement drill).** The right first action is the seeded change, not
the deletion. A good answer distinguishes redundant from unenforced and names
the different remedies, and states the reversing result explicitly: a seeded
change merged means the clause is unenforced and deletion would conceal the
enforcement defect.

**7.6 Q3 (discussion).** Genuine disagreement. The case for a reconciliation
obligation is that the mechanism is being copied on the strength of figures that
cannot all be true. The case against is that an operator publishing a mechanism
at all is unusual and a disclosure burden discourages publication. A good answer
names what the field should do in the meantime — cite the scale and calibration
figures, which agree, and not the safety figures, which do not — and credits the
publication rather than treating the inconsistency as bad faith.

**7.6 Q4 (evidence drill).** Grade B for the study and no grade for the figure,
because the source gives 69% in its body and 86.2% in its conclusion for the
same budget without reconciling them. The required answer reports the pair as
unreconciled and uses neither as a target. Strong answers add that review effort
is operationalised as review and comment counts rather than minutes, so the
figure is not a time saving in any case.

## Case register

Placement counts in this register were recomputed from the yaml front matter of
this volume's chapters 1 to 6 rather than taken from the ledger's condensed
index, under CANON C17a. Where a count could not be reconciled, the case is
treated as spent and the chapter does not cite it.

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source and notes |
|---|---|---|---|---|---|---|---|
| CASE-sp80053-sa11 | S1 | A for the text as published, cited to the control | Developer testing and evaluation requires the developer, at all post-design stages, to implement a plan for ongoing control assessments, perform testing and evaluation (selection of unit, integration, system, regression) at organisation-defined depth and coverage, "Produce evidence of the execution of the assessment plan and the results of the testing and evaluation", "Implement a verifiable flaw remediation process" and correct flaws found. SA-11(1) static code analysis "to identify common flaws and document the results"; SA-11(8) dynamic code analysis in the same form; SA-11(3) independent agent verifies both the assessment plans and the evidence; SA-11(4) manual code reviews, whose discussion states they are "usually reserved for the critical software and firmware components of systems" and are effective at weaknesses "that require knowledge of the application's requirements or context that, in most cases, is unavailable to automated analytic tools and techniques, such as static and dynamic analysis". SA-15 requires a documented development process identifying standards, tools, tool options and tool configurations, with the integrity of changes to them managed; SA-15(1) quality metrics defined at the beginning with evidence of meeting them; SA-15(3) developer criticality analysis at defined decision points and level of rigour. Depth, coverage and frequency are organisation-defined parameters | United States federal control catalogue, binding on a class of systems | 2026-10-22 (catalogue version 5.2.0) | 2026-10-22 | NIST SP 800-53 Rev. 5.2.0, read verbatim this cycle from `raw.githubusercontent.com/usnistgov/oscal-content/master/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json` (C16h); the `version` and `last-modified` fields were checked before use, per the C16h route trap. Registered S1 under C12i. Supports a claim about what is required, never about what is done. **Exempt from the density count and the placement ceiling (C12o, as settled in v2.7).** New to this volume. Three sentences supported (7.1 the evidence requirement, 7.4 the two instruments and their scopes, 7.5 cited jointly with the baselines row on CM-4) |
| CASE-sp80053b-baselines | S1 | A for the allocation as published | Control allocation by impact level: low baseline 149 controls, including CM-4 impact analysis prior to change implementation, and excluding SA-11, SA-15 and SI-7; moderate baseline 287 controls, adding SA-11, SA-15, SA-15(3) criticality analysis, SI-7, SI-7(1), SI-10 input validation, CM-3 and CM-4(2); high baseline 370 controls, adding CM-4(1) analysis of changes in a separate test environment, SA-17 developer security architecture and design, and SI-7(2), (5) and (15). CM-4(1) discussion requires separation sufficient "to ensure that activities in the test environment do not impact activities in the operational environment and that information in the operational environment is not inadvertently transmitted to the test environment". CM-4(2) requires that after system changes the impacted controls be verified as "implemented correctly, operating as intended, and producing the desired outcome". SA-11(1) static code analysis and SA-11(4) manual code review appear in **none** of the three baselines and are reached only by tailoring | United States federal control baselines | 2026-10-22 (profiles version 5.2.0) | 2026-10-22 | NIST SP 800-53B baselines, read this cycle from the three `NIST_SP-800-53_rev5_{LOW,MODERATE,HIGH}-baseline_profile.json` files on the same host and path as the catalogue; control identifiers counted programmatically from the `include-controls` lists. **Registered as a distinct key from `CASE-sp80053-sa11` under C12d:** the catalogue establishes what a control requires, the baselines establish which impact levels require it, and they are separate publications. S1 under C12i, exempt under C12o. New to this volume. Four sentences supported (7.2 the three tiers, 7.4 the tailoring finding, 7.5 the separate-environment allocation, 7.6 the low baseline's exclusions) |
| CASE-eu-ai-act-14 | S1 | A for the text as published, cited to the clause | Cited here at Article 9(6) and 9(8): high-risk AI systems shall be tested to identify risk management measures, testing shall be performed throughout development and "in any event, prior to their being placed on the market or put into service", and shall be "carried out against prior defined metrics and probabilistic thresholds that are appropriate" to the intended purpose. Systems outside the high-risk classification carry no equivalent duty | European Union legal text | 2024 | OJ 2024 | Regulation (EU) 2024/1689, Article 9(6) and 9(8), read this cycle at `artificialintelligenceact.eu/article/9/` — a secondary rendering of a primary instrument, which is the ceiling available in this container since `eur-lex.europa.eu` returns zero bytes (C16, v2.6). Same instrument as the key the ledger carries at Articles 14(4)(d), 14(4)(e) and 26(2), so these are further placements of **one** case under C12d, exempt from the ceiling under C12o. Re-tiered from the condensed index's T1 to S1 under C12e/C12i. One sentence supported (7.2) |
| CASE-iec62304-classes | S1 | C | Medical-device software classified into three safety classes by the worst-case harm a software failure could cause — no possible injury, possible non-serious injury, possible death or serious injury — with the software development process requirements applying by class and at least one unit-verification obligation applying only to the top class | International medical-device software standard | 2006, amended 2015 | 2006; 2015 amendment | Standard not obtainable in this container (no reachable host serves the normative text); read through four independent commercial and encyclopedic renderings. **The renderings disagree on the clause-applicability table:** one places clause 5.5 unit implementation and verification in classes B and C only, another splits implementation from verification across the classes differently, and a third marks sub-clauses 5.5.2, 5.5.3 and 5.5.5 for B and C with 5.5.4 for C alone. Only the direction is asserted here and no clause-level claim is made. Grade C, not A: S1 by kind, but the exemption under C12o is **withheld** because the primary could not be read, so the row counts in density and against the ceiling. New to this volume. One placement (7.2) |
| CASE-do178c-levels | S1 | C | Airborne software assigned one of five assurance levels by the severity of the failure condition its anomalous behaviour could cause, with the number of verification objectives falling across the ladder — 71, 69, 62, 26 and 0 — and the structural coverage criterion weakening alongside it, from modified condition/decision coverage at the top level to decision coverage, then statement coverage, then none. Formal methods are accepted as a means of compliance through a supplement, in some accounts with restrictions on the perimeter of application | International airborne-software standard | 2011 | 2011 (2012 supplements) | Standard not obtainable in this container; read through three independent renderings (an encyclopedic article, a simulation vendor's description and a verification-tool vendor's guidance). The objective counts agree across all three. **The counts of objectives requiring independence do not:** 30 against 33 at the top level, 18 against 21 at the second, 5 against 8 at the third, 2 against 5 at the fourth. They are therefore not asserted (C12h). Grade C, S1 by kind with the C12o exemption **withheld** because the primary could not be read. New to this volume. One placement (7.2) |
| CASE-do178-justification | M2 | C | Technical analysis of the airborne standard's own justification: the ideal study would use historical in-service data on software developed to the standard, and it is "considered unlikely that such data will be made available by industry or that it even exists"; the analysis proposes instead a controlled design in which software is verified to the third assurance level and the additional work for the higher levels is then added and its effect measured. It also records that no hull-loss accident in passenger service has been attributed to software failure, which is evidence about the regime and not about any rung of it | National aeronautics research organisation, airborne software | to 2014 | 2014 | Holloway, "Towards Understanding the DO-178C / ED-12C Assurance Case", arXiv 1404.6804; `arxiv.org` is blocked and the fetch cap was reached, so read through search-index renderings of the paper. M2 at Grade C under C12j: an argument about what the evidence base contains, not a measurement. Carried despite age under the structural provision — it is a statement about the absence of a class of data, and the absence was re-checked this cycle and still holds. New to this volume. One placement (7.2) |
| CASE-aigen-cpp-prod | P1 | B, conflicted | One large technology operator's multi-language monorepo, 1 April 2025 to 1 April 2026: 3.52 million code changes; AI-generated share of provenance-labelled submitted code rose 28.99% to 68.62%; AI-to-human static-analysis finding-rate ratios efficiency 1.23, maintainability 1.08, modernity 1.04, correctness and safety 0.94, policy and portability 0.92; interface-and-coupling burden plus copy-and-allocation overhead 82.21% of the total positive rate gap; revert rate about 0.9× | Large technology operator, brownfield monorepo | 2025-04 to 2026-04 | 2026-08 | Tran et al., "Characterizing the Quality Profile of AI-Generated C++ in Production", arXiv 2608.06640; reused from the unit 6 register, not re-fetched. P1 at Grade B, `, conflicted` because the operator measures its own tooling; the authors state the design is observational and not causal. Used here on two aspects distinct from unit 6's: the inadequacy of authorship as the key to a standard, and the non-uniform yield of static analysis across consequence categories. Two placements (7.1, 7.4); **third and fourth in the volume, now exhausted** |
| CASE-hana-shortcut-tests | M1 | C | Generated test suites evaluated on an open-source key-value engine and on a proprietary industrial C++ database system under two scenarios, test amplification from artificially reduced human suites and whole-suite generation from source, each with an iterative repair loop for compilation failures, measured by compilation success, execution success, line and branch coverage and mutation score. On the proprietary system the reported mutation score is about 25%; on the open-source engine every evaluated model is reported to reach 100% against a human-written baseline of 52.79%, with a representative generated test shown to be a near-verbatim copy of the human-written test. Under iterative repair the models progressively prioritised compilability over semantic effectiveness, producing trivial or empty test bodies and commenting out assertions to clear build errors | Proprietary industrial database vendor and an open-source engine | 2026 | 2026-04 (preprint); ESEM 2026 (companion case study) | Bekmyradov, "LLMs taking shortcuts in test generation: A study with SAP HANA and LevelDB", arXiv 2604.14437, with the companion "Evaluating LLM-Based Test Generation for a Large Industrial C++ Database System" at ESEM 2026 and a thesis version. `huggingface.co/papers/2604.14437` returned 404, `arxiv.org` is blocked and `drops.dagstuhl.de` does not resolve: **search-index renderings of the primary pages.** The ~25% figure is attested by the ESEM abstract (25.2%) and the thesis (25.14%); a third-party review circulating a different set of per-scenario figures is **excluded on authority grounds and the exclusion is stated in the body.** Grade C: primary not opened and the numeric scores differ between renderings. New to this volume. Two placements (7.1 a result is a property of the system, 7.3 the shortcut under repair) |
| CASE-inferno-g10 | T1 | A as documentation of the published test method | National certification criterion for a standardised health API accompanied by a published executable test kit that behaves as an API consumer, issuing HTTP request series that mimic a real client, shipping a conformant reference server and synthetic test data, released monthly against named profile and specification versions | United States health IT certification programme | 2024 to 2025 | 2025 (v7.0.0 and monthly updates) | Programme's own test-kit pages and repository; reused from the unit 2 and 5 registers, not re-fetched. Used here on two aspects: a pass condition that is a re-executable program (7.1) and the fixture-plus-procedure artefact a rehearsal should leave behind (7.5). Two placements; **third and fourth in the volume, now exhausted** |
| CASE-google-mutation | P1 | A | Mutation testing deployed into mandatory code review: 1.1 million mutants over more than 70,000 changes surfaced about 150,000 findings during review, serving about 6,000 engineers and about 30% of changes with statement coverage; later evaluation over almost 17 million mutants and 760,000 changes; usable only after suppression of uninteresting code, one mutant per line, and operator selection by historical performance, because developers initially classified the large majority of reported mutants as unhelpful | Large software organisation | 2017 to 2021 | 2018, ICSE-SEIP; 2021, IEEE TSE | Petrovic, Ivankovic, Fraser, Just; reused from the unit 2 and 5 registers, not re-fetched; research pages read there through search-index rendering. Peer-reviewed, Grade A. Carried with a 2026 instance alongside. Used here on the suppression discipline that a clause naming a mutation score must carry with it. One placement; third in the volume |
| CASE-evalplus | P1 | A | A code-generation benchmark's test suite extended by about 80× using corner-case seed inputs together with mutation-based input generation; across 26 models reported pass rates fell by up to 19.3 to 28.9 percentage points and rankings changed; one problem's pass rate fell 28.5% once inputs distinguishing ordered from unordered output were present | Laboratory benchmark, 26 models | 2023 | 2023, NeurIPS | Liu, Xia, Wang, Zhang, arXiv 2305.01210; reused from the unit 6 register, not re-fetched; primary not opened there. Peer-reviewed, Grade A. Carried despite age under the structural provision — it concerns the relation between a suite and an input space — with a 2026 instance alongside. One placement (7.3); second in the volume |
| CASE-agentic-pbt | P1 | C, conflicted | An agent generating property-based tests across 100 popular Python packages: 56% of its bug reports judged valid on manual review and 32% judged valid and worth reporting to maintainers, with two authors scoring each report independently against both criteria and disagreements resolved by consensus; among the 21 top-scoring reports 86% valid and 81% reportable; five bugs filed, four with patches, three patches merged; one defect in a numerical library with more than 500 million monthly downloads acknowledged by its maintainers | Open-source Python ecosystem | 2025 | 2025, NeurIPS Deep Learning for Code workshop (4 pages main text); vendor summary 2026-01 | Maaz, DeVoe, Hatfield-Dodds, Carlini, "Agentic Property-Based Testing: Finding Bugs Across the Python Ecosystem", arXiv 2510.09907; `arxiv.org` blocked and the fetch cap reached, so read through the venue's own listing and search-index renderings of the paper. P1 at Grade C under C12a's decoupling: instrumented evaluation with a published adjudication method, but a short workshop paper, primary not opened, and `, conflicted` because the authors include the maintainer of the property-testing library and employees of the vendor whose model drives the agent. Used as the current instance alongside the 2013–2015 automotive property-model case. New to this volume. One placement (7.3) |
| CASE-autosar-qc | P2 | B | More than 3,000 pages of an automotive basic-software specification translated into property models for one manufacturer; implementations from several suppliers tested with generated test volumes; more than 200 issues raised with the manufacturer and its suppliers | Automotive manufacturer and suppliers | 2013 to 2015 | 2015, ICSTW | Arts, Hughes et al.; reused from the unit 2 register, not re-fetched; abstracts read there through search-index rendering. The published abstracts do not separate implementation defects from defects in the specification text. Carried despite age with the 2025 agentic property-testing instance alongside. One placement (7.2); second in the volume |
| CASE-odc-human-ai | M1 | B | 507,044 matched instances of human and model-generated code, defects classified by static-analysis rules and vulnerabilities by CWE; log-related exposure 30,031 instances for one model against 3,736 for human code; vulnerable-sample shares in Java 3% human against 8.18% and 19.56% for two models; the authors state that static analysis only was used and that runtime behaviour, context-specific errors and deeper semantics were not assessed | Public GitHub corpus and three models | 2025 | 2025-08 | Cotroneo, Improta, Liguori, arXiv 2508.21634; reused from the unit 6 register, not re-fetched; read there in full via `huggingface.co/papers`. Grade B: peer review reported in a rendering but not confirmed on the page read. Used here on the authors' own statement of their instrument's scope, which is the aspect a standard-setting clause needs. One placement (7.4); second in the volume |
| CASE-modern-code-review | M1 | A | Study of review motivations, outcomes and challenges across industrial teams: although "finding defects remains the main motivation for review", in practice "code and change understanding is the key aspect of code reviewing", with reviewers' understanding needs largely unmet by their tools and defect finding delivered less reliably than expected | Industrial software teams | to 2013 | 2013-05, ICSE | Bacchelli and Bird; reused from the unit 5 register, where the publisher's own research page was read on `www.microsoft.com`; not re-fetched. Grade A. Carried despite age under the structural provision — the claim is about what reviewing consists of — with 2026 instances alongside. Used here on the justification for review's place in the Class 1 element set, a distinct aspect from unit 5's two placements. One placement (7.4); third in the volume |
| CASE-android-memsafe | M1 | B for the 2019–2024 series; C for the 2025 figure | Share of vulnerabilities attributable to memory safety reported as falling from 76% in 2019 to 24% in 2024 as new code moved to a memory-safe language, with a November 2025 update reporting the share below 20%; rollback rate for medium and large changes in the new language about four times lower than in the old | Mobile operating system vendor | 2019 to 2025 | 2024-09; 2025-11 | Vendor security blog posts; reused from the unit 2 and 3 registers, not re-fetched; read there through search-index rendering. Operator's own measurement, method partly disclosed; the 24% was a projection at publication and no table was located for the 2025 figure. Used here on construction in preference to inspection, which is a distinct aspect from the earlier placements. One placement (7.4); third in the volume |
| CASE-ghost-test-replica | T1 | A for the documented behaviour | An online schema-change tool's test mode: the tool connects to a nominated replica, verifies "this is indeed a replica and not a master", performs schema reads, ghost-table creation, row copy and binary-log replay entirely on that replica, stops replication, swaps the tables through its normal cut-over path and "immediately revert[s] the swap", then terminates without dropping either table so both can be compared; the documentation directs the operator to checksum the entire table data, records the project's own practice of a trivial `engine=innodb` alteration with an `md5sum` over the whole dataset, and requires an explicit shared-column list when columns are added or dropped. Documented costs: the `SUPER` privilege and a stopped replica. The neighbouring flag performs the same migration and keeps it | Widely deployed open-source migration tool, published by a large platform operator | documentation as published, read 2026-12 | repository `master` branch, read 2026-12-10 | `raw.githubusercontent.com/github/gh-ost/master/doc/testing-on-replica.md` and `doc/cheatsheet.md`, **read verbatim this cycle** (C16a/C16f); `github.com` serves 403 on repository HTML. T1 under C12t — vendor and project documentation, not an instrument an organisation can be held to by anyone but its supplier — at Grade A for the documented behaviour and nothing about adoption. New to this volume. One placement (7.5) |
| CASE-aws-dns-2025 | F2 | B | Regional cloud disruption 19 to 20 October 2025 in three distinct periods of impact; the operator attributed the trigger to a latent race condition in automated DNS management for a managed database service, which left the regional endpoint's DNS record empty; dependent services failed for hours after restoration and the automation was disabled worldwide pending safeguards | Hyperscale cloud operator | 2025-10-19 to 2025-10-20 | 2025-10 | Operator's own post-event summary, host not retrievable from this session; read in the unit 2 register through independent reporting of that summary, not re-fetched. **Adjacent: automation rather than code generation**, and named as adjacent in the body. Used here on what a single unloaded rehearsal cannot exercise. One placement (7.5); third in the volume |
| CASE-pkg-hallucination | M1 | B | 576,000 generated code samples from 16 models across two languages and two prompt datasets; renderings of the full text report 19.7% of recommended packages as non-existent and 205,474 unique hallucinated package names, with mitigation reducing one model's rate below 3% | Laboratory measurement across 16 models | 2024 to 2025 | 2025-08, 34th USENIX Security Symposium | Spracklen et al., arXiv 2406.10279; reused from the unit 6 register, not re-fetched. Peer-reviewed venue, **graded down to B because the primary could not be opened and the figures differ between versions.** Used here on the dependency check that survives the glue exemption, a distinct aspect from unit 6's fabricated-interface placement. One placement (7.6); second in the volume |
| CASE-radar-meta | P1 | C, conflicted | Automated review path for diffs scored below a risk cutoff: more than 535,000 diffs handled, more than 331,000 landed; moving the risk-score cutoff from the 25th to the 50th percentile raised the approval rate to 60.31% | Large platform operator | 2026 | 2026-05 | arXiv 2605.30208; reused from the unit 5 register, not re-fetched; read there through search-index renderings. P1 at Grade C: preprint, operator's own system and measurement. **The circulating safety figures are mutually inconsistent:** reverts at one third, one fiftieth and one thirteenth of the non-automated rate across three summaries, plus a "330% reduction" that cannot be one. **None is asserted** (C12h). Used here on the operability of a risk-scored exemption path, a distinct aspect from unit 5's routing and calibration placements. One placement (7.6); third in the volume |
| CASE-ai-pr-triage | M1 | B | 33,707 agent-authored pull requests across 2,807 repositories: 28.3% completed in under one minute; 17.2% of pull requests flagged as high-risk merged anyway; at a 20% review budget the body reports 69% of total review effort captured while the conclusion claims 86.2% oracle capture at the same budget and does not reconcile the two | Open-source repositories, agent-authored contributions | 2026 | 2026-01 | arXiv 2601.00753; reused from the unit 5 register, where the full text was read via `huggingface.co/papers`; not re-fetched. M1 at Grade B; effort is operationalised as review and comment volume, not minutes. Used here on non-enforcement as the characteristic failure of a standard, a distinct aspect from unit 5's budget placements. One placement (7.6); third in the volume |
| CASE-inherited-gen | F2 | C | Team taking over an AI-generated product reported broken authorisation, hardcoded secrets, no deployment process and no tests, and warned that co-generated tests confirm what the code does rather than what it should do | Single engineering team, unnamed product | 2026 | 2026-09 | Practitioner write-up; method undisclosed, single account, not independently corroborated; reused from the unit 1, 2 and 6 registers, not re-fetched. **Supports nothing about prevalence**; used for the mechanism of an unrevisited glue classification only. One placement (7.6); **fourth and final permitted placement in the volume** |

**Cases treated as spent and not cited.** `CASE-mutgen-coverage`,
`CASE-meta-ach`, `CASE-s3-shardstore`, `CASE-jepsen-tigerbeetle`,
`CASE-copilot-sec`, `CASE-veracode-genai`, `CASE-reward-hack-cards`,
`CASE-metr-rct`, `CASE-dora-2025`, `CASE-so-survey-2025`, `CASE-curl-slop`,
`CASE-anthropic-skill`, `CASE-replit-saastr`, `CASE-ai-debt-wild`,
`CASE-microsoft-field`, `CASE-copilot-rct`, `CASE-nber-agents`. Of these,
`CASE-s3-shardstore` and `CASE-jepsen-tigerbeetle` would have served sections
7.3 and 7.5 directly; both reach four placements on the recomputed yaml count
and both are marked spent in the unit 6 register on the conservative reading of
the unit 2 and 5 notes, which disagree by one. `CASE-veracode-genai` and
`CASE-reward-hack-cards` are each claimed as a "third placement" by both
chapter 3 and chapter 5, so one of the two claims must be wrong in each case;
both reach four on the yaml count and both are treated as spent. The
`CASE-mutgen-coverage` finding — 100% line and branch coverage with a 4%
mutation score — is the natural evidence for section 7.3 and is exhausted, so
the section is built on fresh evidence and the finding is taught as a design
constraint without being offered as support (C12q).

## Handback note

Over the band to keep the required items (C9c).

**Counts.** Body 4,611 words in six sections (698, 880, 714, 723, 831, 765),
all inside the band. Twenty-two register rows: S1 five, T1 two, P1 five, P2 one,
M1 six, M2 one, F2 two. Grades A eight, B seven, C seven, D none. Three S1 rows
carry the C12o exemption, so nineteen rows count in density. Thirteen have work
dates of 2025-01 or later. Fourteen are reused from this volume's ledger and
eight are new. Three artefacts, three kinds (clause set, measurement protocol,
checklist), two usable unmodified; none repeats unit 6's kinds, and the clause
set is the first use of that kind in the volume.

**Primaries read at source.** Four: the SP 800-53 Rev. 5.2.0 control catalogue
and the three SP 800-53B baseline profiles, read as OSCAL JSON on the C16h
route and parsed rather than fetched into context; the migration tool's
testing-on-replica and cheatsheet documentation on the raw-content route; and
Article 9 of Regulation (EU) 2024/1689 through the Explorer rendering, which is
the container's ceiling for that instrument. Per the C16h trap I checked the
catalogue's `version` and `last-modified` fields before use: 5.2.0,
2026-10-22, as the brief states.

**CANON C17a, discharged for this chapter.** Placement counts were recomputed
from the yaml front matter of chapters 1 to 6 rather than read from the
condensed index. Four keys disagree. The ledger's unit 5 rows call
`CASE-s3-shardstore` and `CASE-jepsen-tigerbeetle` a "second placement in the
volume" while chapter 2's front matter already carries two placements of each;
chapters 3 and 5 **both** claim a "third placement in the volume" for
`CASE-veracode-genai` and again for `CASE-reward-hack-cards`, so one claim in
each pair is wrong. All four reach four on the yaml count, so all four are
treated as spent and the chapter cites none of them, which cost section 7.3 the
reference models case and section 7.5 the four-fuzzers case.

**Canon and ledger corrections.** The condensed index carries
`CASE-eu-ai-act-14` at T1; chapter 6 registers it at S1. S1 is right under
C12i and the row is re-tiered with the change marked (C12e). Separately, one
finding should go the other way into the canon: reading SP 800-53B at source
shows that **SA-11(1) static code analysis and SA-11(4) manual code review
appear in none of the three published baselines** and are reached only by
tailoring. C12o's extension of the S1 exemption to "standards catalogues
binding on a class of systems" is right, but a chapter citing the catalogue for
a *baseline* obligation must read the profile and not the control, and the
obvious reading is wrong in the direction that flatters the claim.

**Specification conflict.** Unit 7's indicative content reads as a binary —
"the deterministic floor demands tests, static analysis, human review and
migration rehearsal; glue does not". On the evidence read, two amendments are
needed and the chapter writes the corrected form. First, three classes rather
than two: every tiered regime read for this unit has at least three rungs, and
the middle case, probabilistic output reaching a deterministic validator,
is the common one in this field and is neither floor nor glue. Second, the four
elements are not sufficient to constitute a standard: SA-11 requires produced
evidence and a verifiable remediation process, and this programme's own canon
records that a validator whose action is a configuration field is
indistinguishable from a dashboard, so the element set needs a named refusal
authority and a retained record alongside it. The chapter also puts a
construction field above the inspection fields, because the one case in the
corpus where a whole defect class disappeared was a language choice and not a
check. Recommended for C15a.

**Claims I could not support.** No clause-level claim about IEC 62304 is
asserted: the standard is not obtainable in this container and four commercial
and encyclopedic renderings disagree on the clause-applicability table. No
count of DO-178C objectives requiring independence is asserted: three
renderings agree on the objective ladder and disagree on the independence
sub-counts. The third-party per-scenario mutation figures for the two-database
study are excluded on authority grounds. No published measurement that a
consequence ladder discriminates, in the sense of fewer escaped defects per
unit of consequence at a higher rung, was located in either this field or
regulated software; the airborne standard's own justification analysis states the
in-service data probably do not exist, which is the strongest available form of
that absence and is cited as such. I also found no named operator's published
measurement of a migration rehearsal's yield, and no 2026 study measuring
static-analysis recall on machine-authored code against verified ground truth;
the searches covered certification-authority publications, formal-methods
adoption surveys in railway and avionics, database-migration tooling
documentation and incident write-ups, and SAST evaluation literature. A
blog-style study reporting that 78.3% of confirmed vulnerabilities were flagged
by only one of five scanners was excluded for want of a primary.

**Gap in the record or in the search.** Mostly the record. The ladder-effect
measurement is absent by the admission of the literature that would carry it,
and the regulated standards are paywalled, so practitioners consume renderings
that disagree, which is a fact about the field's access to its own prior art
and is taught in 7.2 as such. One item is a gap in the search: the ESEM 2026 companion case
study's full text sits on `drops.dagstuhl.de`, which does not resolve, so the
~25% mutation score rests on the abstract and the thesis rather than the paper.

**Wrong or unteachable in my unit.** Nothing unteachable. The one risk is that
a three-class scheme invites students to spend the lesson classifying rather
than verifying; the clause-discrimination audit is placed in the chapter partly
to pull attention back to whether the standard rejects anything.

**Blocked hosts hit.** `drops.dagstuhl.de` (no DNS resolution — new, not on the
brief's list). `huggingface.co/papers/2604.14437` returned 404, consistent with
C16's warning that the route covers roughly half of identifiers; `arxiv.org`
and `github.com` repository HTML behave as documented. Fetch budget: six
attempts, four productive.
