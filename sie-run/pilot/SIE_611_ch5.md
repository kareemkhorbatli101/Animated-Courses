# Chapter 5 — Propose authority

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 5 of 12 · **Learning outcomes addressed:** LO1, LO2, LO3, LO4, LO7
> **Status:** draft, 2026-12-10

This chapter settles what the middle column of the grid actually grants. Propose
is routinely described as the safe cell, on the ground that a proposal has no
effect until something else commits it. That is a design intention, not a
property of a system: a proposal is a record, it lives somewhere, other people
read it, and the thing that commits it is either a deterministic gate or a
convention. The chapter specifies the pending store, the commit gate and the
committer's evidence set as three design objects with their own failure modes;
establishes that a validated proposal is a claim about a state that may already
have moved; and sets out what an approver must have in front of them for the
approval to be worth anything afterwards. At the end of it you can place a
function at propose authority, name where its proposals live and who may read
them, state which invariants the gate decides and which it cannot, and specify
the record the commit leaves behind.

The pattern itself has Grade A standards support for its components and no
measured deployment in the public record. Both are stated, and the gap is named
rather than smoothed.

## 5.1 What propose authority grants, and what it costs

```yaml
id: SIE611-05-01
title: What propose authority grants, and what it costs
reading_minutes: 7
with_questions: 13
prerequisites: [SIE611-01-02, SIE611-02-02]
cases: [CASE-frappe-docstatus (P2), CASE-nist-80053-change-control (S1), CASE-stanford-ai-drafts (P1), CASE-scribe-note-errors (P1)]
artefact: ART-611-05-A
outcome: LO1
durability: durable
review_by: 2029-06
```

Propose authority is not the absence of write authority. It is a grant to create
a record of a particular kind, in a particular place, which some other principal
may later promote into the authoritative state. Three things are therefore being
granted at once, and teams that place a function at propose typically specify
only the first: the right to compute a candidate, the right to persist it, and
the obligation on somebody else to decide about it.

That the three come apart is visible in the source of a deployed system of
record. The Frappe framework, which underlies the ERPNext business suite, gives
every submittable document an integer `docstatus` with three values — 0 draft, 1
submitted, 2 cancelled — and treats movement between them as a permission
question distinct from the permission to write the document's fields: the draft
to submitted transition calls a transition-permission check for `submit`, and
the cancellation transition calls one for `cancel` [A, 2026, framework source
code read directly, for the documented behaviour]. Two transitions are refused
outright. A submitted document cannot be returned to draft, and a draft cannot
be cancelled without first being submitted; the framework raises a transition
error naming each case [A, 2026, framework source]. After submission only fields
declared `allow_on_submit` may change, and a separate routine compares every
other field against the stored values and rejects the update [A, 2026, framework
source]. The commit is one-way, the amendment path runs through a new document
carrying an `amended_from` link to the cancelled one, and the authority to
propose is a different grant from the authority to commit. None of this was
designed for probabilistic proposers. It is what a system of record looks like
when somebody has thought about who may finalise a figure.

The pattern is also required control text, which matters for an engineer arguing
a placement. The United States federal control catalogue obliges an organisation
to "Review proposed configuration-controlled changes to the system and approve
or disapprove such changes", to "Document configuration change decisions
associated with the system", to "Implement approved configuration-controlled
changes" and to retain the records; its automation enhancement goes further and
requires mechanisms that "Document proposed changes to the system", "Notify
[organisation-defined approval authorities] of proposed changes to the system and
request change approval", "Highlight proposed changes to the system that have
not been approved or disapproved within [an organisation-defined time period]"
and "Prohibit changes to the system until designated approvals are received"
[A, NIST SP 800-53 Rev. 5, CM-3(b)–(e), CM-3(1)(a)–(d)]. The last clause is
propose-then-commit stated as an obligation. The catalogue says what is required
and nothing about what organisations do (C12i).

The cost of the grant is measured, and it is paid in proposals nobody wants. A
prospective quality-improvement study at Stanford Health Care ran an
electronic-record-integrated draft reply tool across 162 analysed clinicians in
primary care and gastroenterology over a 35-day pilot in July and August 2023:
of 12,844 patient messages that received a reply, 9,621 — 75% — had a draft
available, and "The mean AI-generated draft response utilization rate across
clinicians was 20%" [A, 2023, 162 clinicians, single academic health system,
US]. Four proposals in five were generated, stored, read and discarded. Any
propose-authority design whose cost model counts only committed proposals has
mispriced the function by a factor of five, and any design whose audit model
records only committed proposals has lost the evidence of what the component was
asking for.

The discard path is also where the error distribution lives. A pilot of ambient
listening generative documentation reviewed 356 generated clinical notes and
found accidental omissions in 18% (n=64), hallucinations in 11.5% (n=41) and
accidental inclusions in 9.3% (n=33) [C, 2024, instrumented single-site pilot,
n=356, US]. Those are properties of the candidate, not of the record, and they
become properties of the record only through a commit. The whole of the
remaining design — store, gate, committer — exists to keep that conversion
honest.

### Questions

1. **(applied)** On LEDGERWORKS, enumerate every path by which a row can reach
   `journal_lines`. For each, state whether a draft state exists, whether
   promoting a draft is a distinct permission from writing it, and whether the
   path can be taken by direct insert. Report the paths that have no draft state.
2. **(judgement drill)** A supplier's component will draft LEDGERWORKS journal
   entries. The supplier offers two integrations: writing draft rows into
   `journal_entries` with a status flag, or holding candidates in its own store
   and posting only on approval. The first puts unapproved rows inside your
   system of record; the second puts your financial data outside it. Choose, and
   state what you would require of the supplier to make the choice defensible.
3. **(evidence drill)** "Our drafting assistant has a 20% utilisation rate,
   which shows clinicians trust it." Grade the claim, name what the figure
   measures, and state what additional measurement would be needed before any
   statement about trust could be made.

## 5.2 Where a proposal lives, and who reads it before it is committed

```yaml
id: SIE611-05-02
title: Where a proposal lives, and who reads it before it is committed
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-05-01]
cases: [CASE-odoo-inalterability (T1), CASE-abandoned-orders (P1), CASE-birmingham-oracle (F2)]
artefact: ART-611-05-C
outcome: LO4
durability: durable
review_by: 2029-06
```

A pending record is a record. It has an identity, a location, a retention
obligation and a reader set, and the claim that it has no effect holds only for
the one effect the designer was thinking about. Four properties have to be
specified before a propose placement is defensible: where candidates are stored,
whose classification they inherit, how long they survive undecided, and who can
see them while they wait.

The storage question is answered by the integrity boundary, and in accounting
systems that boundary is the commit. An open-source business suite widely
deployed in small and medium enterprises implements inalterability by
fingerprinting each secured entry with SHA-256 over the values of the `name`,
`date`, `journal_id`, `company_id`, `debit`, `credit`, `account_id` and
`partner_id` fields and chaining each hash to its predecessor's, so that an
insertion between two secured entries breaks the chain; the documentation warns
that "Once you post an entry in a restricted journal, you cannot disable the
feature anymore, nor edit any secured entry" [A, 2026, vendor documentation
read directly, for the documented behaviour]. Everything before the post is
outside that guarantee. The pending store is, by construction, the mutable part
of the system of record, which means it carries none of the integrity properties
the committed part carries and all of the sensitivity.

The retention question is the one teams answer by accident. An inpatient
order-entry study across two hospital sites defined an abandoned order as one
"initiated but not signed within 24 hours of initiation" and instrumented silent
alerts to count them, reporting that over half were reordered within 24 hours —
65.3% at the first site and 54.2% at the second — and that the most senior
clinicians had the lowest abandonment rates [C, 2018–2023, two hospital sites,
read through a search-index rendering]. The finding that matters here is not the
rate but the mechanism: an undecided proposal does not sit inert. It is read,
it is duplicated, it is reordered, and in a clinical record a duplicate order is
a safety event in its own right. A pending store without an expiry policy is a
queue whose oldest item is unbounded, and the second-order effect of that
unboundedness is re-proposal rather than inaction.

The visibility question is a disclosure question, and the read-authority unit
settled the principle: a derived artefact inherits the classification of its
inputs and not the classification of its store (derived artefacts, SIE 611,
unit 4). A pending record is such an artefact, and a worse one than most,
because a candidate is assembled from whatever had to be read in order to
compute it. A proposed LEDGERWORKS accrual concentrates supplier terms,
contract dates and prior-period balances into one row of a pending table, held
outside the access model of the records it was drawn from unless somebody
specified otherwise. The design question is not whether the pending store is
secure but whose classification it carries, and the only defensible answer is
the highest classification of any input.

Where the pending store is unevidenced, no part of this can be demonstrated. An
external auditor's findings on a 2022 enterprise resource planning implementation
at a large English local authority record a system in which bank accounts could
not be reconciled, the cash position could not be reliably understood and a
period of roughly eighteen months ran without an audit trail or fraud detection
[B/C, 2022–2026, local government, UK, from trade reporting of auditor
findings]. The published cost figures do not reconcile with one another and none
is asserted here. For this unit the relevant consequence is narrow: in that
state the question "what was proposed, by whom, and what happened to it" has no
answer, and so a propose-authority placement could not have been audited even if
the gate had worked.

MERIDIAN shows the end state of an undrained pending store. Its `fee_ledger`
holds about 4,000 historical unbalanced rows behind a `reconciled` flag. The flag
was a queue marker; nobody drained the queue; and the rows are now part of the
history that any new boundary design inherits (constraint inheritance: data
model, audit and retention obligations).

### Questions

1. **(applied)** On MERIDIAN, design the pending store for proposed grade
   amendments. Specify the table, the classification it inherits, the expiry
   rule, the reader set, and the query that lists proposals older than the expiry
   threshold. Then run that query against the seeded data and report what the
   existing `legacy_scale` and duplicate-student defects do to your reader set.
2. **(case extension)** Take the abandoned-order finding and change one
   variable: the proposer is a probabilistic component generating candidates at
   fifty times the human rate. State which of the observed consequences you would
   expect to scale linearly, which to scale faster, and what you would instrument
   first.
3. **(diagnostic)** `print: drop` — A proposal is stored in a table whose
   access control is inherited from the pending-records schema, while its source
   rows sit in a table with row-level restrictions. Which of the following is
   true? (a) the proposal is adequately protected because it is not yet
   committed; (b) the proposal's classification is that of its source rows; (c)
   classification applies only to committed records; (d) the restriction is
   re-applied automatically on read.

## 5.3 The commit gate: what a deterministic validator can decide

```yaml
id: SIE611-05-03
title: The commit gate: what a deterministic validator can decide
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-02-02, SIE611-05-02]
cases: [CASE-k8s-admission (T1), CASE-nist-80053-change-control (S1), CASE-crowdstrike-validator (F2), CASE-nats-fprsa (F1), CASE-fr-einvoicing-rejections (M1)]
artefact: ART-611-05-B
outcome: LO3
durability: perishable-24m
review_by: 2027-12
```

The validator was specified in the deterministic floor (SIE 611, unit 2): where
it sits, what it may see, what it may do, and that it is neither a filter nor a
reviewer. What remains for propose authority is narrower and more practical.
Which properties of a candidate can a deterministic component actually decide;
what does the gate's own configuration surface do to the guarantee; and what
should happen when the gate cannot decide.

Start with the configuration surface, because it is where designed gates quietly
stop being gates. The Kubernetes admission system is the most widely deployed
commit gate with published semantics, and its policy objects carry a
`validationActions` field with three values: "`Deny`: Validation failure results
in a denied request", "`Warn`: Validation failure is reported to the request
client as a warning", and "`Audit`: Validation failure is included in the audit
event for the API request" [A, 2026, project documentation read directly, for
the documented behaviour]. One of those three is a gate and two are telemetry,
the policy expression is identical in all three cases, and the difference is one
word in a binding object a different team may own. A second field decides what
happens when the gate itself fails: `failurePolicy` accepts `Ignore`, where "an
error calling the ValidatingAdmissionPolicy is ignored and the API request is
allowed to continue", or `Fail`, where the request is rejected; and the
documentation is explicit that policy-evaluation errors are enforced according
to the validation actions "only if the `failurePolicy` is set to `Fail`" [A,
2026, project documentation]. A gate that fails open under load is the
configuration default of nothing here, but it is a two-character edit away, and
the unit-2 ruling that a validator may not downgrade a rejection to a warning is
in this system a field value rather than an architectural property.

What a deterministic gate can decide is bounded by what can be expressed as a
predicate over the candidate and the committed state. The federal control
catalogue's input-validation control asks an organisation to "Check the validity
of the following [organisation-defined information inputs]" and its guidance
describes the scope precisely as "checking the valid syntax and semantics of
system inputs—including character set, length, numerical range, and acceptable
values" [A, NIST SP 800-53 Rev. 5, SI-10 and SI-10 discussion]. For a system of
record the decidable set is larger than that but still enumerable: double-entry
balance, referential integrity, period-close state, entitlement of the
committing principal, duplicate detection against a stated key, range and domain
constraints, and reference-data validity at a stated as-of date. The undecidable
set is the one that matters: whether the proposal is the right proposal. No
predicate over LEDGERWORKS tells you that a correctly balanced accrual belongs
in this period rather than the next, and the catalogue's change-control
obligation to "approve or disapprove such changes" sits where it sits precisely
because somebody has to answer the question the gate cannot [A, NIST SP 800-53
Rev. 5, CM-3(c)]. The same catalogue requires that enforcement be evidenced:
automated mechanisms must "Automatically generate audit records of the
enforcement actions" [A, NIST SP 800-53 Rev. 5, CM-5(1)(b)]. A rejection that
leaves no record is an outage, not a control.

Gates are also wrong. The published root-cause analysis of a July 2024 global
endpoint-software outage records a content validator that admitted a new
template type defining 21 input parameter fields while the integrating code
supplied 20, with the mismatch surfacing as an out-of-bounds read at runtime
rather than as a rejection at the gate [C, 2024, vendor post-incident account,
conflicted]. The gate existed, ran, and passed the candidate that destroyed the
fleet. And gates meet candidates they cannot evaluate: the United Kingdom's
flight-plan processing failure of August 2023 arose from a flight plan whose
attributes in combination produced an exception the system could not process,
and the system's response was to stop and fall back to manual processing rather
than to guess [B, 2023, national air traffic services, UK, regulator-published
interim and final analysis]. That is the correct behaviour of a gate that cannot
decide, and the cost of it — a day of national disruption — is the honest price
of fail-closed. It is also the reason the reversal path and the manual path have
to be designed before the authority is granted (reversibility and blast radius,
SIE 611, unit 7).

What is missing is the base rate. A deterministic gate's rejection rate is the
single most useful operating number in this pattern, and no reliable published
figure was located. The nearest candidate is France's public invoicing portal
during the September 2026 mandate start, for which circulating figures include
23% rejection on the first day, a daily rate rising from 7% to 32% across the
first week, and 43.5% on 10 September against 924,040 submitted flows; all trace
to one analysis citing data presented by the national agency and tax
administration to accredited platforms, and no primary publication was retrieved
[D, 2026, secondary, method undisclosed]. Four numbers, one attestation, and
they do not reconcile. The figures are reported here as grading material and
none is asserted.

### Questions

1. **(applied)** On LEDGERWORKS, write the predicate set for a proposed journal
   entry and classify each predicate as decidable at propose time, decidable only
   at commit time, or undecidable. Then implement the gate so that a rejection
   writes the failing predicate identifier and the invariant set version, and
   demonstrate that a direct insert bypassing the gate is detectable afterwards.
2. **(judgement drill)** Your commit gate depends on a reference-data service
   that is unavailable for two hours a month. Failing closed stops the month-end
   close; failing open admits entries nobody validated. Operations asks for
   `Ignore` during close week only. Decide, and state what you would put in the
   record so that the decision is attributable to whoever made it.
3. **(evidence drill)** You are given: "validator rejection rates in production
   run at about 15%." Grade the claim, state the three things you would need to
   know before using it as a planning figure, and say what the French invoicing
   figures do and do not establish.

## 5.4 Staleness: a validated proposal is a claim about a state that has moved

```yaml
id: SIE611-05-04
title: Staleness: a validated proposal is a claim about a state that has moved
reading_minutes: 7
with_questions: 12
prerequisites: [SIE611-05-03]
cases: [CASE-tf-plan (T1), CASE-frappe-docstatus (P2), CASE-k8s-admission (T1), CASE-citi-81-trillion (F3)]
artefact: ART-611-05-C
outcome: LO3
durability: durable
review_by: 2029-06
```

Between the moment a candidate is computed and the moment it is committed, the
record changes. That interval is the defining property of propose authority —
without it there is no gate and no approver — and it is also the pattern's
characteristic defect. Three distinct failures live in it. The proposal becomes
invalid, which a gate at commit time catches. The proposal remains valid but is
no longer correct, which a gate cannot catch. Or the proposal is committed on an
approval that was given against facts since superseded, which nothing catches
unless the approval was bound to the facts.

Infrastructure tooling states the problem plainly because its users meet it
daily. A speculative plan, generated for review rather than for execution, is
documented with the warning that "other changes made to the target system in the
meantime might cause the final effect of a configuration change to be different
than what an earlier speculative plan indicated, so you should always re-check
the final non-speculative plan before applying to make sure that it still
matches your intent" [A, 2026, vendor documentation read directly, for the
documented behaviour]. The same documentation describes the control that removes
the protection for speed: disabling the refresh step "causes Terraform to ignore
external changes, which could result in an incomplete or incorrect plan" [A,
2026, vendor documentation]. A staleness check that can be switched off per
invocation is a staleness check whose presence has to be evidenced per
invocation.

A system of record answers the same problem with optimistic concurrency, and the
implementation is worth reading because it ties the staleness check and the
authority check together. The Frappe framework's commit path calls a routine
that "Checks if `modified` timestamp provided by document being updated is same
as the `modified` timestamp in the database. If there is a different, the
document has been updated in the database after the current copy was read. Will
throw an error if timestamps don't match", and the same routine then validates
the draft-to-submitted-to-cancelled transition [A, 2026, framework source code
read directly, for the documented behaviour]. One call decides both "is this
candidate still about the state it was computed against" and "is this transition
one you may make". The same code path carries flags that suppress the permission
check and the post-submission field check, which is the honest form of the unit-2
observation that a bypassable gate is a convention: the bypass here is a named
flag in the framework, not an oversight, and a propose-authority design on this
platform has to state which code paths may set it.

Validation is also not commitment, which is the subtler half. The Kubernetes
admission documentation warns implementers that "a call to an admission webhook
does not guarantee the admitted object will be persisted as is, or at all", for
three enumerated reasons — later components may modify the object, a conflict may
be encountered while writing to storage, or the server may lose power before
persisting — and concludes that any gate making out-of-band changes needs a
reconciliation mechanism that periodically compares its own side effects against
the actual state [A, 2026, project documentation read directly]. A validator that
records "approved and posted" at the moment it approves has recorded a fact that
may not become true.

The window after commit matters as much as the window before it. In April 2024 a
customer account at a large bank was credited with $81 trillion in place of $280;
two employees missed it and a third caught it some 90 minutes later, and reversal
was possible because no money had left the institution [C, 2024, bank, US, trade
reporting of an internal account]. Ninety minutes of exposure was survivable for
that class of transaction and would not be for an outbound payment, which is the
design question: the acceptable staleness and detection windows are properties of
the function, not of the platform.

Four rules follow. Validate at commit against current state, never at propose
only. Bind every candidate to the state version it was computed against, so that
a mismatch is a refusal rather than a judgement. Make the approval a decision on
a candidate-and-state pair rather than on a document. And carry both clocks — the
time the fact was true and the time the system learned it (bitemporal record) —
so that a disputed commit can be reconstructed as it appeared to the person who
made it. On CARELINE, where appointment cancellations before 2018 were recorded
by deletion, the second clock is the only thing that distinguishes a proposal
computed before a cancellation from one computed after it.

### Questions

1. **(applied)** On CARELINE, build a proposal flow for amending an
   `Observation` unit. Bind each candidate to the resource version it was derived
   from, then force a conflicting update between proposal and commit and
   demonstrate the refusal. Report what the pre-2020 unit inconsistency does to
   your validator's reference-data check.
2. **(case extension)** Take the $81 trillion case and change one variable: the
   proposal was generated by a probabilistic component and the queue holds 4,000
   such proposals a day. State what the detection window becomes, and which of
   the three employees in the original chain your design has replaced.
3. **(judgement drill)** A proposal queue drains in four hours. Your reference
   data refreshes nightly. Re-validating at commit against refreshed data would
   invalidate roughly 30% of a morning's approved proposals, each of which a
   named human has already approved. Decide whether to re-validate, and state who
   is told what.

## 5.5 Who commits, and on what evidence

```yaml
id: SIE611-05-05
title: Who commits, and on what evidence
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-05-03, SIE611-05-04]
cases: [CASE-pharmacist-verification (P1), CASE-nist-80053-change-control (S1), CASE-tf-plan (T1), CASE-citi-revlon (F1), CASE-horizon-bates (F1), CASE-copilot-coding-agent (P2)]
artefact: ART-611-05-A
outcome: LO4
durability: durable
review_by: 2029-06
```

Three questions have to be answered separately: who may commit, what they must
have in front of them, and what the system records about their decision. Teams
answer the first, assume the second and discover at the first dispute that they
never specified the third.

On who may commit, the standards position is old and precise. The federal
catalogue's separation-of-duties control requires an organisation to identify and
document the duties of individuals and to "Define system access authorizations to
support separation of duties", with guidance that separation of duties
"addresses the potential for abuse of authorized privileges and helps to reduce
the risk of malevolent activity without collusion" [A, NIST SP 800-53 Rev. 5,
AC-5 and AC-5 discussion]. The complementary obligation is evidential: the
non-repudiation control requires "irrefutable evidence that an individual (or
process acting on behalf of an individual) has performed [organisation-defined
actions]", and its guidance lists "approving information" among the covered
actions [A, NIST SP 800-53 Rev. 5, AU-10 and AU-10 discussion]. Approval is
itself an act requiring evidence of authorship, which is a stronger statement
than most approval queues implement. The AI Act dual-control requirement was
established in the deterministic floor (SIE 611, unit 2); the control catalogue
adds that the approving act needs the same non-repudiation treatment as the
record it approves.

A deliberate implementation exists in developer tooling, documented by its
vendor. A coding agent pushes only to a branch created for it, subject to branch
protections and required checks; the person who asked for the work is barred from
approving the resulting pull request; a pull request under the agent's identity
requires one approval beyond the repository's normal rule; and workflow runs do
not execute until a human approves them [C, 2025–2026, vendor documentation,
conflicted]. Proposer, requester and committer are three roles, separated by the
platform rather than by policy.

The failure mode at the other end is an approval whose evidence is possession.
The same infrastructure tooling that warns about stale plans applies a saved plan
without prompting, and documents why: the `-auto-approve` option is ignored when
a plan file is passed, "because Terraform interprets the act of passing the plan
file as the approval" [A, 2026, vendor documentation read directly]. For
automation that is coherent. For a system of record it is not: the artefact
records what was proposed and nothing about who decided or what they saw.

That gap has been adjudicated. In August 2020 a bank intending to remit some
$7.8m of interest on a loan transmitted the loan's full outstanding principal, of
the order of $900m of its own money, and litigation over about $500m of it ran to
an appellate reversal in September 2022 [A/B, 2020–2022, adjudicated, US;
procedural history from a court docket entry and law-firm reporting]. Commentary
describes a maker, checker and approver process and names the operator interface
as the proximate cause [C, 2021–2025, secondary commentary]. Three competent
people approved; the evidence in front of each did not show the consequence of
the instruction. The converse failure is a committer required to commit without
evidence at all: the 2019 English High Court judgment on a national post office
accounting system found that bugs, errors and defects in the system had the
potential to cause discrepancies in branch accounts, while branch operators were
required to sign off accounts they had no means of verifying [A, 2019,
adjudicated, UK]. The inquiry's technical volumes remain unpublished, so no
inquiry finding on the system's mechanics exists and none is attributed here.

The only measured account of a routine deterministic-plus-human commit gate in a
production record system comes from hospital pharmacy, where every prescriber
order is a proposal and a pharmacist is the committer. A cross-sectional study at
a tertiary centre in Jeddah analysed 2,405 documented pharmacist interventions by
52 pharmacists, drawn from 14,144 interventions over the first quarter of 2020
against roughly 155,649 inpatient orders, and reported that "The prevalence of
prescribing order entry errors was 9.1%" of total orders, with incorrect dilution
40.2% (n=972), dose substitution 27.7% (n=665) and duplicate therapy 10.3%
(n=248) [A, 2020, 52 pharmacists, tertiary hospital, Saudi Arabia]. Two further
findings are the teaching material. First, 66.5% (n=1,600) of the interventions
were themselves documented inappropriately against the hospital's own standard
[A, 2020]: the approval record is a second artefact with its own defect rate, and
a propose-then-commit design that assumes the commit record is clean has assumed
away the thing an auditor will read. Second, the study reports that junior
physicians accounted for 45.2% of interventions requiring pharmacist action,
specialists 31.4% and senior physicians 15.5% [A, 2020]. Those are shares of
interventions, not rates: with no denominator of orders written by each grade,
they cannot support the reading that junior prescribers err more often. A design
that sets a gate's strictness from the proposer's identity needs the rate, and
the rate is not in the study.

The committer's evidence set follows: the candidate in the exact form it will
take; the invariant set version and which predicates passed; what the gate could
not decide, named; the state version the candidate was computed against; the
proposer's identity and model version; the reversal path and who may execute it;
and the decision itself, bound to a person under a non-repudiation control.

### Questions

1. **(applied)** On LEDGERWORKS, implement the commit step so that the approval
   record contains every item of the evidence set above, then produce the
   evidence package for one committed AI-originated entry as an auditor would
   receive it. Report which items your platform cannot produce without new code.
2. **(judgement drill)** The only person entitled to commit a class of
   LEDGERWORKS entries is the person whose team drafted them, because the
   organisation has four finance staff. Separation of duties is unachievable by
   headcount. Decide what you implement instead, and state the residual risk in
   terms the board can act on.
3. **(discussion)** Should a proposal be labelled to its committer as
   machine-generated? One position is that the label is required for informed
   approval and for the audit record. The other is that labelling changes
   approval behaviour in ways nobody has measured, in either direction, and that
   an unlabelled candidate is judged on its merits. Take a position and say what
   evidence would settle it.

## 5.6 What the queue does to the committer, and grading propose-then-commit

```yaml
id: SIE611-05-06
title: What the queue does to the committer, and grading propose-then-commit
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-05-05]
cases: [CASE-jeanselme-draft-replies (P1), CASE-npj-draft-utilisation (P1), CASE-metr-acceptance (P1), CASE-cds-override-nofatigue (P1), CASE-copilot-skip-approval (P2), CASE-mckinsey-validation (P2), CASE-gartner-agentic-cancel (P4), CASE-vendor-audit-claim (P4)]
artefact: ART-611-05-B
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

A gate is only as real as the queue behind it, and the queue is where propose
authority is usually defeated. Approval latency (SIE 611, unit 1) is the first
instrument; the second is what the queue does to each decision in it.

The largest measurement of a propose channel inside a clinical system of record
reports two directions at once. A study of 983,154 first responses to patient
portal messages from 1,542 clinicians and staff at one academic medical centre
between March 2023 and May 2025 found that adoption of a draft-reply tool was
associated with an increase in message turnaround time of 8.6% (95% CI
4.6%–12.9%; P < .001), while use of a draft on a given message was associated
with a decrease of 29.5% (95% CI −34.5% to −24.1%; P < .001), the largest gain
on laboratory-result messages at 35.9%, and no overall fall in after-hours
replies [B, 2023–2025, 1,542 staff, one academic medical centre, US; read
through search-index renderings, the publisher's host not resolving]. The
critique that accompanies it is the point: drafts are chosen for the messages
that were already simplest, so the per-message gain is partly selection. Adding
a propose channel slowed the queue while each proposal that went through it moved
faster, and both facts are measured in the same deployment. A second study, of
75 health professionals at a New York City health system between October 2023 and
August 2024, reports a 6.76% reduction in turnaround time alongside a marginal
increase in the actions required [C, 2023–2024, 75 staff, US, read through a
search-index rendering].

Acceptance behaviour is measured outside healthcare too. A controlled trial of
experienced open-source developers, read in full for this programme's canon,
recorded that developers accepted under 44% of the generations offered to them,
spent roughly 9% of allowed time reviewing and cleaning model output and 4%
waiting on it, and completed the tasks more slowly than without the tool, against
forecasts of a substantial speed-up [B, 2025, 16 developers, 246 tasks, preprint,
controlled; re-graded from A under C2a]. A propose channel whose acceptance rate
is under half imposes a review cost on every rejected candidate, and that cost is
borne by the person the gate depends on.

What happens to a committer under volume is contested rather than settled.
Override rates in clinical alerting are high across many settings, but the
mechanism is disputed: at least one study attributes high override to the
clinical appropriateness of the overrides rather than to desensitisation [C,
single study, carried to show the mechanism is contested]. The honest position
for a designer is that queue volume degrades decision quality by an unknown
function, which makes the degradation a measurement obligation and not an
assumption. No time-motion or
logged-timing study of approver minutes per machine-generated proposal was
located; nor was any measurement of reviewer time-on-diff against change size,
which would be the software equivalent. The searches covered published approval
and rejection metrics for human-in-the-loop agentic workflows, code-review
rubber-stamping with approval latency against diff size, and pharmacist and
prescriber order-verification rates. The gap is in the public record, not in this
search: the instruments exist and nobody has published the numbers.

Gates also get switched off deliberately. A repository setting was introduced
allowing administrators to disable the human approval step for workflow runs
[C, 2025, vendor documentation]. The gate's existence is a configuration value
owned by somebody who does not read this chapter.

Grading the pattern. Its components carry Grade A support: the obligation to
prohibit changes until approvals are received, separation of duties and
non-repudiation of the approving act are all binding control text, and human
committers rejecting proposals at measurable rates is measured practice. The
composition — a probabilistic proposer, a deterministic validator with standing
authority, and a named human committer, in front of a record carrying legal,
financial or clinical consequence — has no measured deployment in the public
record. No published measured deployment of propose-then-commit with a
deterministic validator in a production enterprise resource planning or clinical
system was located; the searches covered measured rejection rates for AI-drafted
journal entries under propose-then-commit, production agent deployments proposing
into pending records with human commit in hospital record systems, published
approval and rejection metrics for human-in-the-loop workflows, and deterministic
validation rejection rates for electronic invoices, claims and payment messages.
Vendor material is plentiful and discloses no method. Analyst material forecasts
project cancellations partly on inadequate risk controls and support no design
decision [D, 2025, analyst forecast]. The best survey evidence reports that
organisations identifying as high performers are substantially more likely to
have defined processes determining when model outputs need human validation, a
direction worth teaching with the percentages attributed as secondary and the
"high performer" category partly defined by the outcome being explained [C, 2025,
survey, n=1,993, secondary figures, conflicted]. A vendor assertion that auditors
require the proposal, the rationale, the approval and a timestamp has no
disclosed basis [D, 2025, vendor assertion]. So the pattern is Grade C as a
composition, exactly as the grid is, and the residual-risk sentence says so: the
controls are individually well-founded, their combination is untested at scale,
and the first organisation to instrument it will be producing evidence the field
does not have.

### Questions

1. **(evidence drill)** Grade each of: the obligation to prohibit changes until
   approvals are received; the finding that developers accepted under 44% of
   generations; the claim that propose-then-commit reduces posting errors; the
   claim that high performers are more likely to define validation processes.
   For each, name the tier and what it supports.
2. **(discussion)** Is the absence of a measured propose-then-commit deployment
   a gap in the public record or a sign that the pattern is not used as taught?
   The commercial-confidentiality argument and the not-actually-deployed argument
   predict the same silence. Say what observation would separate them.
3. **(applied)** Instrument the propose channel you built on LEDGERWORKS using
   the measurement protocol in this chapter's artefacts, run it for a simulated
   week of proposals, and report the six figures it asks for. State which of them
   your platform cannot produce and why.

## Artefacts

### ART-611-05-A — Commit-authority clause set

**Kind:** clause set · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer accountable for the function, drafted with the
commercial owner and countersigned by whoever holds the approval authority named
in clause 4; for a bought component, attached to the supplier contract
**Usable as-is:** yes
**Feeds:** the Boundary Specification (the propose placement, its gate design and
its residual-risk statement), ART-611-05-B (clauses 6 and 7 set the measurement
obligations), the audit evidence design of the audit-evidence unit (SIE 611,
unit 10), and the agent-identity and per-function grant design of the
write-authority unit (SIE 611, unit 6).

Each clause is written to be pasted into an internal design authority paper or a
supplier schedule. Square brackets are the only parts to complete. A clause that
cannot be completed is a finding: the blank is the question nobody has answered.

1. **Grant.** The component is granted authority to create candidate records of
   type [type] in [pending store] and is granted no authority to change the
   committed state of [system of record]. The grant is per function and does not
   extend to any other record type.
2. **Pending store.** Candidates are held in [store], classified at [the highest
   classification of their inputs], readable by [named roles], and expire
   undecided after [period], on expiry being [discarded / archived to X] with the
   expiry recorded.
3. **Gate.** Before any candidate is committed, [validator] evaluates it against
   invariant set version [v] on the commit path, and the commit cannot occur by
   any path on which the validator does not stand. The validator's action on
   failure is refusal; no configuration permits downgrading refusal to a warning
   or an audit entry, and no credential or flag held by the proposing component
   permits bypass.
4. **Committer.** Only [role] may commit. The requester of the candidate and the
   proposing component's owner may not commit it. Where [jurisdiction or record
   class] requires two persons to verify separately, the second is [role].
5. **Evidence of commit.** Each commit records: the candidate as committed; the
   invariant set version and the predicates evaluated; the predicates the
   validator could not decide; the state version the candidate was computed
   against; the proposing component's identity and model version; the committing
   person's identity under a non-repudiation control; and the reversal path.
6. **Staleness.** A candidate is bound to the state version it was computed
   against. Re-validation at commit is mandatory. A version mismatch is a refusal
   and is re-proposed, never committed on the earlier approval.
7. **Measurement.** The owner publishes monthly: candidates generated, candidates
   committed, candidates refused by the gate with cause, candidates refused by
   the committer with cause, candidates expired undecided, and the median and
   90th-percentile interval from candidate creation to decision.
8. **Change of authority.** Any change to clauses 1, 3 or 4, including a
   configuration change with the same effect, requires approval by [design
   authority] and is recorded with its date, requester and justification.

Worked example — LEDGERWORKS accrual drafting, clauses 1, 3 and 4 completed.

| Clause | Completed text |
|---|---|
| 1 | authority to create candidate records of type `journal_entry_candidate` in `je_candidates`; no authority on `journal_entries` or `journal_lines` by any path including direct insert |
| 3 | validator v2.4 on the commit path: trial balance nets to zero, period not `closed`, account exists and is postable, no duplicate against (source document, period, amount), reference data as of the candidate's state version. Refusal only; `warn` and `audit` modes are not available in this deployment and their absence is a conformance test in the regression suite of the deterministic floor (SIE 611, unit 2) |
| 4 | the financial controller commits. The management accountant who requested the draft may not. For entries above [materiality threshold] the second verifier is the finance director |

**When not to use this.** Not as a substitute for the invariant register: the
clause set names the gate and does not define what it checks, and a clause 3
completed without a versioned invariant set is a promise rather than a control.
Not for a function at read authority, where clauses 3 to 6 have no referent. And
not in an organisation that cannot staff clause 4 — four finance staff cannot
produce three independent roles, and the honest response is a compensating design
with a stated residual risk, not a clause nobody can satisfy.

### ART-611-05-B — Propose-channel measurement protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the function, with the figures countersigned
by the owner of the approval queue; reviewed quarterly by the design authority
**Usable as-is:** yes
**Feeds:** the residual-risk statement of the Boundary Specification, clause 7 of
ART-611-05-A, ART-611-05-C (a measured figure moving outside its band opens a
catalogue entry), and the audit-evidence design (SIE 611, unit 10).

This is the instrument the field does not have. The chapter's grading section
records that no measured deployment of this pattern has been published; an
operator running this protocol for two quarters would hold more evidence about it
than the public record contains.

**Unit of observation.** One candidate, from creation to terminal state.
**Terminal states**, exhaustive and mutually exclusive: committed; refused by the
gate; refused by the committer; superseded by re-proposal; expired undecided;
lost (no terminal state recorded — count it, do not reclassify it).

**Six figures, reported monthly with denominators.**

| # | Figure | Definition | Denominator | Common error |
|---|---|---|---|---|
| 1 | generation volume | candidates created | per function, per day | counting prompts rather than candidates |
| 2 | commit rate | committed ÷ created | all candidates created | using candidates decided, which hides the expired |
| 3 | gate refusal rate, by cause | refused by gate ÷ reaching the gate | candidates reaching the gate | reporting counts without a denominator; a tally is not a rate |
| 4 | committer refusal rate, by cause | refused by committer ÷ admitted by gate | candidates admitted by the gate | merging gate and committer refusals, which conceals whether the gate works |
| 5 | decision interval | creation to terminal state, median and 90th percentile | decided candidates | reporting the mean on a long-tailed distribution |
| 6 | staleness refusal rate | refused on state-version mismatch ÷ reaching the gate | candidates reaching the gate | treating these as gate refusals, which overstates candidate quality |

**Method.** Instrument at the store and the gate, not in the proposing component.
Record the state version with every candidate at creation. Sample 30 committed
candidates a month for independent re-examination against the record, and report
the proportion in which the committer's decision is not reproducible from the
evidence set in ART-611-05-A clause 5 — this is the figure that tells you whether
the approval record is usable in a dispute. Report figure 4 split by proposer
identity only where orders or candidates per proposer are known; otherwise report
shares and label them as shares.

Worked example — CARELINE encounter-coding candidates, one month.

| # | Figure | Value | Note |
|---|---|---|---|
| 1 | generation volume | 18,400 candidates, 612/day | one per closed encounter |
| 2 | commit rate | 61% | 24% refused by committer, 9% expired, 5% gate-refused, 1% lost |
| 3 | gate refusal rate | 5.2% | terminology code invalid as of state version 3.1%, duplicate 1.4%, unit domain 0.7% |
| 4 | committer refusal rate | 25.3% | clinically wrong 14%, right but not the coder's judgement 8%, unclear 3.3% |
| 5 | decision interval | median 4h 10m, p90 61h | p90 straddles the weekend; the expiry rule at 72h is doing real work |
| 6 | staleness refusal rate | 1.9% | all on `Observation` amendments |
| — | reproducibility sample | 23 of 30 reproducible | 7 failures all missing the predicates the gate could not decide |

The last row is the finding. The gate and the queue were working; the evidence of
why each commit happened was incomplete in roughly a quarter of cases, which is
the condition in which a dispute six months later cannot be answered.

**When not to use this.** Not for a function whose candidates are not persisted —
there is no unit of observation. Not as an acceptance test for a supplier, since
every figure is a property of the deployment and the queue rather than of the
component, and a supplier cannot be held to figure 4. Not monthly for a
low-volume function, where a month of data is too small for figures 3, 4 and 6
and the protocol should be run per quarter with the n stated.

### ART-611-05-C — Failure catalogue: propose-then-commit defect modes

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the design authority for the system of record, maintained by the
engineer who owns the function; each entry's detection row is owned by whoever
operates the detection
**Usable as-is:** yes, as a design review checklist against an existing design
**Feeds:** ART-611-05-A (each mode maps to the clause that closes it),
ART-611-05-B (modes 4, 7 and 9 are detected only by measurement), and the
reversal-path design of the reversibility unit (SIE 611, unit 7).

Distinct from the validator defect catalogue of the deterministic floor
(SIE 611, unit 2), which catalogues ways a validator decides wrongly. These are
ways a propose-then-commit design fails while every component behaves as built.

The blank form is the table below with two columns added — **found: yes / no /
unknown**, and **evidence**. "Unknown" is a permitted answer and a different
finding from "no": a mode whose detection is a measurement the deployment does
not take has not been ruled out.

| # | Mode | Mechanism | Detection | Closed by |
|---|---|---|---|---|
| 1 | gate not on the path | a path to the committed state exists on which the validator does not stand (direct insert, bulk load, support tooling) | enumerate write paths; attempt each in a test environment | clause 3 |
| 2 | gate demoted | the gate's action is configured to warn or audit rather than refuse | conformance test asserting a known-bad candidate is refused, run in production configuration | clause 3; conformance test |
| 3 | gate fails open | the gate errors or times out and the request proceeds | fault injection on the gate's dependencies | clause 3 |
| 4 | bypass flag in the commit path | a framework flag suppresses the permission or post-commit field check | code search for the flag; assert no production path sets it | clause 3; ART-611-05-B |
| 5 | pending store outside the model | candidates held in a store whose access control does not match their inputs | derived-artefact enumeration (read authority, SIE 611, unit 4) | clause 2 |
| 6 | undrained queue | candidates accumulate undecided and are re-proposed rather than decided | figure 5 p90 and the expired-undecided count | clause 2; clause 7 |
| 7 | approval on superseded state | the candidate is committed on an approval given against facts since changed | state-version mismatch count; sample re-examination | clause 6 |
| 8 | committer is the requester | the person who asked for the candidate commits it, often after editing it | query the commit records for requester equals committer | clause 4 |
| 9 | approval record not reproducible | the commit record does not show what the committer saw or could not see | reproducibility sample in ART-611-05-B | clause 5 |
| 10 | authority moved by configuration | a setting change removes the approval step with no design decision | change log on the settings in clauses 1, 3 and 4 | clause 8 |
| 11 | candidate counted as outcome | reporting treats generated candidates as work done | compare figure 1 against figure 2 | ART-611-05-B |

Worked example — MERIDIAN proposed grade amendments, review against the
catalogue.

| # | Found | Evidence |
|---|---|---|
| 1 | yes | the data-fix script used by the examinations office writes `grades` directly; the validator stands only on the application path |
| 5 | yes | candidates are held in a `proposals` table with schema-level permissions; the `grades` rows they are derived from carry per-cohort restrictions |
| 6 | yes | 1,400 candidates from the previous academic year are undecided, with no expiry rule |
| 8 | yes | in 31 of 212 sampled commits the requesting teacher is also the committer, permitted by the current role model |
| 11 | partly | the pilot report counts candidates generated as "amendments processed" |
| 2, 3, 4, 7, 9, 10 | not found | modes 7 and 9 are not found because nothing is measured; recorded as unknown, not as absent |

The last row is the entry that matters. Six modes were not found and two of them
could not have been found, because the detection for both is a measurement this
deployment does not take.

**When not to use this.** Not as a completeness claim: the catalogue is a record
of modes seen or reasoned about and a design can fail in a way not listed, so a
clean review is not an assurance. Not for a function at write authority without
a propose step, where modes 1 to 4 apply and the rest do not. And not as a
substitute for the reversal path — every mode here is about preventing a wrong
commit, and a design with no reversal path has nothing to do once one happens.

## Assessment notes

Notes describe what a good answer contains. They are not model answers.

**5.1 Q1 (applied).** The enumeration is the work, and the expected finding is
that at least one path has no draft state at all — the sandbox's period-close
routine can be bypassed by direct insert, and a team that reports only the
application path has enumerated the design rather than the system. Credit
attaches to separating the permission to write a draft from the permission to
promote it, and to noticing that on most platforms these are the same permission
unless somebody made them different.

**5.1 Q2 (judgement drill).** No clean answer. The first option puts unapproved
rows inside the system of record, where they inherit its audit and retention
obligations and can be read by anything that queries the table; the second puts
authoritative financial data in a supplier's store, where the organisation's
entitlement model does not reach. Defensible positions include the first with a
mandatory status predicate on every reporting query and a conformance test that
proves it, and the second with contractual retention limits and an export
obligation. The answer must name what it would require of the supplier: for the
second option, at minimum deletion on expiry, and a statement of who else's
candidates share the store.

**5.2 Q1 (applied).** The expiry rule is the part students omit. A good answer
sets one, states what happens on expiry, and reports the count of candidates
that would already be expired. The sandbox defects make the reader set
undecidable for some families, because guardian relationships contradict the
custody fields; an answer that reports this as an escalation rather than
resolving it silently has understood the exercise.

**5.3 Q1 (applied).** The classification matters more than the implementation.
A good answer puts balance, referential integrity and period state in the
decidable set, period attribution and materiality in the undecidable set, and is
explicit that reference-data validity is decidable only against a stated as-of
date. The rejection record must carry the predicate identifier and the invariant
set version; an answer whose rejection writes a free-text message has produced a
log entry rather than evidence. The strongest answers demonstrate the bypass and
then show it is detectable afterwards, which is the honest finding about the
sandbox.

**5.3 Q2 (judgement drill).** The conflict is real and both options are
defensible. Failing closed during close week stops the close, which has its own
regulatory consequence; failing open admits unvalidated entries into a period
that is about to be certified. Defensible answers include caching reference data
with a stated as-of date and failing closed on cache staleness, and queuing
rather than admitting. The decisive part is the second half of the question: the
decision must be recorded against a named person with authority to make it, and
an answer in which the engineer changes a configuration value alone has missed
the point of the unit.

**5.4 Q1 (applied).** The refusal must be demonstrated, not asserted. A good
answer binds the candidate to a resource version, forces a conflicting update,
and shows the commit refused rather than the later value silently overwritten.
The pre-2020 unit inconsistency means the reference-data check cannot be made
deterministic for historical observations; the expected answer scopes the
function to post-2020 data and says so, rather than coercing units.

**5.4 Q3 (judgement drill).** The trade is between invalidating approvals that
named humans have already given and committing on superseded facts. There is no
answer that keeps both. Defensible positions include re-validating and returning
the affected candidates to the queue with the cause stated, and committing on
the earlier approval for a defined, published class of low-consequence changes.
Credit attaches to recognising that a 30% invalidation rate is itself evidence
that the reference-data refresh and the queue drain time are mismatched, and
that the durable fix is to the cycle rather than to the gate.

**5.5 Q1 (applied).** The expected finding is that two or three items of the
evidence set cannot be produced without new code, most often the predicates the
gate could not decide and the state version. A good answer presents the package
as an auditor would receive it and is candid about which items are reconstructed
from logs after the fact rather than recorded at the time, because a
reconstruction is not evidence of what the committer saw.

**5.5 Q2 (judgement drill).** Separation of duties is unachievable and the answer
must stop pretending otherwise. Defensible compensating designs include
deterministic pre-commit validation plus mandatory post-commit review by a
person outside the function, external review above a materiality threshold, and
narrowing the grant until a single-committer design is tolerable. The residual
risk must be stated in a form management can act on — an amount, a period of
exposure and a detection time — and not as a statement that the control is
"partially implemented".

**5.5 Q3 (discussion).** Genuine disagreement, and the evidence is absent in both
directions. The strongest form of the labelling position is that the audit record
is incomplete without the proposer's identity, which the committer must therefore
know. The strongest opposing form is that labelling is an intervention on the
decision whose direction and size nobody has measured, so a design that adds it
for audit reasons has changed the behaviour it was auditing. Answers should
resolve to what would settle it — a controlled comparison of committer refusal
rates and error rates under labelled and unlabelled candidates — rather than to
a preference.

**5.6 Q2 (discussion).** Live and unsettled, and the strongest answers notice
that the two explanations are not exclusive. Separating them needs an
observation that distinguishes silence from absence: hiring for the role,
procurement documents specifying the pattern, conference material describing it
without numbers, or regulator findings that presuppose it. An answer that simply
prefers one explanation has not engaged with the symmetry.

**5.6 Q3 (applied).** The six figures are easy and the denominators are not. A
good answer reports figure 3 and figure 4 separately, states which candidates
are excluded from each denominator and why, and reports the expired and lost
counts rather than redistributing them. The reproducibility sample is where the
exercise bites; an answer that reports it honestly at a low number has produced
the most useful finding in the chapter.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Notes / attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-frappe-docstatus | P2 | A | Business-suite framework gives every submittable document an integer `docstatus` of 0 draft, 1 submitted, 2 cancelled; the draft-to-submitted transition is gated by a transition-permission check for `submit` and the cancellation by one for `cancel`, distinct from field-write permission; submitted-to-draft and draft-to-cancelled transitions raise a transition error; after submission only fields declared `allow_on_submit` may change and a separate routine rejects any other field change; amendment runs through a new document carrying an `amended_from` link; the commit path calls `check_if_latest`, which compares the document's `modified` timestamp against the stored one and throws on mismatch, and which also validates the docstatus transition; flags in the same path suppress the permission check and the post-submission field check | Frappe / ERPNext, open-source business suite | current code, read 2026-12 | continuously, MIT licence | `frappe/frappe` framework source, `frappe/model/docstatus.py` and `frappe/model/document.py`, `develop` branch | New. **Primary read directly** on the raw-content route. Grade A for the documented behaviour of the code as read; it says nothing about how deployments configure it, and the bypass flags are evidence that a bypass exists, not of how often it is used. Two placements, different aspects: 5.1 (propose and commit are distinct grants, and the commit is one-way) and 5.4 (optimistic concurrency as a commit precondition). Volume placements: 2 of 4 |
| CASE-nist-80053-change-control | S1 | A | Federal control catalogue requires an organisation to "Review proposed configuration-controlled changes to the system and approve or disapprove such changes", to document the decisions, to implement only approved changes and to retain the records (CM-3(b)–(e)); its automation enhancement requires mechanisms that document proposed changes, notify approval authorities and request approval, highlight changes undecided within a defined period, and "Prohibit changes to the system until designated approvals are received" (CM-3(1)); access restrictions for change must be enforced by automated mechanisms that "Automatically generate audit records of the enforcement actions" (CM-5(1)); separation of duties must be supported by defined access authorisations and "addresses the potential for abuse of authorized privileges and helps to reduce the risk of malevolent activity without collusion" (AC-5); non-repudiation requires "irrefutable evidence that an individual (or process acting on behalf of an individual) has performed" defined actions, with "approving information" named in the guidance (AU-10); input validation covers "the valid syntax and semantics of system inputs—including character set, length, numerical range, and acceptable values" (SI-10) | NIST / United States federal information systems | Rev. 5 2020, release 5.1.1 current | catalogue content read 2026-12 | NIST SP 800-53 Rev. 5 control catalogue, OSCAL JSON distribution, `usnistgov/oscal-content` | New. **Primary read in full** from the publisher's own machine-readable catalogue on the raw-content route, which is why the clause text here is verbatim rather than a rendering. S1 under C12i: Grade A for what is required on a stated date, silent on what organisations do. Three placements in this chapter — 5.1 (propose-then-commit as an obligation), 5.3 (what validation covers and that enforcement must be evidenced), 5.5 (separation of duties and non-repudiation of the approving act) — under C12o, which exempts instruments registered as S1 from the density count and the placement ceiling. Recorded as a judgement call: C12o names statutory instruments, and this is a standards catalogue binding on a class of systems |
| CASE-stanford-ai-drafts | P1 | A | Prospective single-group quality-improvement study of an electronic-record-integrated draft reply tool for patient portal messages: 197 enrolled and 162 analysed clinicians in primary care and gastroenterology/hepatology, 35-day pilot 10 July to 13 August 2023 against a 35-day prepilot period; of 12,844 messages receiving a reply, 9,621 (75%) had a draft available; mean per-clinician draft utilisation 20%, highest for primary care clinical pharmacists at 44%; no significant change in reply action time (+11.8s, P = .19), read time (+6.7s, P = .36) or write time (+5.1s, P = .40); physician task load fell 61.31 to 47.26 (P < .001) and work exhaustion 1.95 to 1.62 (P < .001); net promoter score 10; no adverse safety signals reported | Stanford Health Care / healthcare, US | 2023-07 to 2023-08 | 2024-03-20 | Garcia et al., "Artificial Intelligence–Generated Draft Replies to Patient Inbox Messages", *JAMA Network Open*, doi:10.1001/jamanetworkopen.2024.3201 | New. **Primary read in full** through the PubMed Central record. Peer-reviewed measurement, Grade A. Single site, novelty and Hawthorne effects acknowledged by the authors, and times taken from record metadata. Two co-authors declare industry grants and royalties outside the work; the conflict is disclosed rather than structural. Work predates the 24-month window and is retained with current instances alongside. Placement: 5.1 |
| CASE-odoo-inalterability | T1 | A | Business-suite accounting module secures a posted journal entry by hashing the values of its `name`, `date`, `journal_id`, `company_id`, `debit`, `credit`, `account_id` and `partner_id` fields with SHA-256 and chaining each hash to its predecessor's, so that an insertion between two secured entries breaks the chain; the documentation states that once an entry is posted in a restricted journal the feature cannot be disabled and no secured entry can be edited, and that entries secured through the wizard likewise can no longer be edited; a downloadable report states, per journal sequence prefix, whether the journal is restricted and whether all its entries hash correctly | Odoo / small and medium enterprise ERP | documentation current, read 2026-12 | continuously | Odoo product documentation, `odoo/documentation` repository, `saas-18.1` branch, accounting data-inalterability page | New. **Primary read in full** on the raw-content route. T1 for the terms and behaviour as published on the date read; Grade A for what the documentation describes and Grade D for any claim about tamper resistance in a deployment, which is not tested here. Used for the narrow finding that the commit is the integrity boundary and the pending store sits outside it. Placement: 5.2 |
| CASE-abandoned-orders | P1 | C | Study of inpatient computerised order entry at two sites defining an abandoned order as one "initiated but not signed within 24 hours of initiation" and instrumenting silent alerts to count them: site 1 June 2018 to May 2019 with alerts on all inpatient medication orders, site 2 July 2020 to May 2023 with alerts on study medications only; over half of abandoned orders were reordered within 24 hours, 65.3% at site 1 and 54.2% at site 2; attending physicians had the lowest abandonment rates | two hospital sites / healthcare | 2018–2023 | 2026 | "Abandoned Inpatient Orders: An Opportunity for Improving CPOE Safety and Efficiency", doi 10.1055/a-2786-0551 | New. Instrumented multi-site measurement with a published definition, hence P1, at Grade C because the article was **read only through a search-index rendering** — the publisher's host did not resolve — so the overall abandonment rate is not recorded here and is not asserted. The journal and year were not confirmed from the rendering. Used for the mechanism (an undecided proposal is re-proposed) rather than for any rate. Placement: 5.2 |
| CASE-tf-plan | T1 | A | Infrastructure tooling documents a two-step propose-then-apply workflow: a speculative plan carries the warning that "other changes made to the target system in the meantime might cause the final effect of a configuration change to be different than what an earlier speculative plan indicated, so you should always re-check the final non-speculative plan before applying"; disabling the refresh step "causes Terraform to ignore external changes, which could result in an incomplete or incorrect plan"; a saved plan file contains the full configuration, all planned values and all plan options, with sensitive data "saved in cleartext in the plan file", and should be treated "as potentially-sensitive artifacts"; a saved plan is applied without prompting and `-auto-approve` is ignored "because Terraform interprets the act of passing the plan file as the approval" | HashiCorp Terraform / infrastructure tooling | documentation current, read 2026-12 | continuously | Terraform CLI documentation, `plan` and `apply` command pages, `hashicorp/web-unified-docs` repository, v1.12.x | New. **Primary read in full** on the raw-content route; the plan and apply pages are one documentation set and therefore one case (C12d). T1 at Grade A for the documented behaviour on the date read. Two placements, different aspects: 5.4 (staleness of a validated proposal and a staleness control that can be switched off) and 5.5 (possession of an artefact standing as the approval). The chapter does not claim this tooling is a system of record; it is cited for the pattern's documented semantics |
| CASE-k8s-admission | T1 | A | Container orchestration platform documents its commit gate: a validating policy's `validationActions` may be `Deny` ("Validation failure results in a denied request"), `Warn` ("Validation failure is reported to the request client as a warning") or `Audit` ("Validation failure is included in the audit event for the API request"), with `Deny` and `Warn` not combinable; policy-evaluation failures are enforced according to those actions "only if the `failurePolicy` is set to `Fail`"; `failurePolicy: Ignore` means an error calling the policy "is ignored and the API request is allowed to continue"; webhook timeouts are 1–30 seconds and a timeout is resolved by the failure policy; webhooks making out-of-band changes must reconcile them because "a call to an admission webhook does not guarantee the admitted object will be persisted as is, or at all", later components being able to modify the object, a storage conflict arising, or the server losing power before persistence; webhooks must suppress side effects on `dryRun` requests or declare that they have none | Kubernetes project / container orchestration | documentation current, read 2026-12 | continuously | Kubernetes documentation, validating-admission-policy and extensible-admission-controllers pages, `kubernetes/website` repository, `main` branch | New. **Primary read in full** on the raw-content route. T1 at Grade A for the documented behaviour on the date read; it establishes what the platform's gate does and nothing about how often operators configure it to fail open, for which no measurement was located. Two placements, different aspects: 5.3 (the gate's configuration surface decides whether it is a control or telemetry) and 5.4 (validation is not commitment) |
| CASE-fr-einvoicing-rejections | M1 | D | Figures circulating for the rejection rate of the French public invoicing portal at the September 2026 mandate start: 23% on the first day; a daily rate rising from about 7% to 32% across the first week, peaking 5 September; and 43.5% on 10 September, on 402,423 non-compliant flows of 924,040 submitted; more than 2.5 million flows reported between 1 and 7 September. One analysis attributes the figures to data presented by the national invoicing agency and the tax administration to accredited platforms on 3 September 2026; causes are attributed to data quality and status-code misuse rather than format errors | French public invoicing portal / national e-invoicing mandate | 2026-09 | 2026-09 | Vendor and specialist-press analyses citing agency and tax-administration data; no primary publication retrieved | New. Registered as grading material only. Grade D: secondary aggregation, no primary located, method undisclosed, and the four circulating figures do not reconcile with one another. The chain collapses to **one attestation** — several outlets reporting one set of figures presented at one meeting is not several attestations. No figure is asserted anywhere in the chapter. Placement: 5.3, as the object of study for the claim that a deterministic gate's base rejection rate is not reliably published |
| CASE-pharmacist-verification | P1 | A | Cross-sectional observational study of pharmacist therapeutic intervention documentation during order verification: 2,405 documented interventions by 52 pharmacists analysed, drawn from 14,144 interventions in the quarter against roughly 155,649 inpatient orders, 1 January to 31 March 2020; "The prevalence of prescribing order entry errors was 9.1%" of total orders; intervention types incorrect dilution 40.2% (n=972), dose substitution 27.7% (n=665), duplicate therapy 10.3% (n=248); drug categories blood substitutes and perfusion solutions 41%, systemic antibacterials 35%; 66.5% (n=1,600) of interventions documented inappropriately against 33.4% (n=804) appropriate; by prescriber level, junior physicians 45.2% of interventions, specialists 31.4%, senior physicians 15.5% (χ², P < .05); internal medicine the highest specialty share at 22.7%; morning and evening shifts more likely than night shifts to document appropriately (OR 3.095 and 3.33) | King Abdulaziz Medical City, Jeddah / healthcare, Saudi Arabia | 2020-01 to 2020-03 | 2021-04-28 | Alwadie, Naeem, Almazmomi, Baswaid, Alzahrani and Alzahrani, "A Methodological Assessment of Pharmacist Therapeutic Intervention Documentation (TID) in a Single Tertiary Care Hospital in Jeddah, Kingdom of Saudi Arabia", *Pharmacy* 9(2):97, doi:10.3390/pharmacy9020097 | New. **Primary read in full** through the PubMed Central record. Peer-reviewed measurement with a published method, hence P1 at Grade A; authors declare no conflict and no external funding. The prescriber-level figures are **shares of interventions, not rates**: no denominator of orders by grade is published, and the chapter says so rather than using them as rates. Single site, cross-sectional, and only errors caught before dispensing were included, which bounds the 9.1% downward. Work predates the currency window and is retained as the pattern's closest measured instance with current instances alongside. Placement: 5.5 |
| CASE-jeanselme-draft-replies | P1 | B | Observational study of a draft-reply tool across 983,154 first responses to patient portal messages from 1,542 clinicians and staff at one academic medical centre, March 2023 to May 2025: adoption of the tool associated with an increase in message turnaround time of 8.6% (95% CI 4.6%–12.9%; P < .001), while use of a draft on a given message associated with a decrease of 29.5% (95% CI −34.5% to −24.1%; P < .001), largest for laboratory-result messages at 35.9%; after-hours replies did not fall overall | Columbia University Irving Medical Center / healthcare, US | 2023-03 to 2025-05 | 2026-10-30 | "AI-Generated Draft Response Tool, Message Turnaround Time, and After-Hours Replies Among Health Care Professionals", *JAMA Network Open* | New. Peer-reviewed measurement at scale, **read through search-index renderings and secondary summaries** after the publisher's host failed to resolve, hence Grade B rather than A and the figures not independently checked against the article. The per-message gain is partly a selection effect — drafts are chosen for simpler messages — which the chapter states. Placement: 5.6 |
| CASE-npj-draft-utilisation | P1 | C | Retrospective observational analysis of electronic-record audit logs covering how 75 health professionals used AI-generated drafts for patient messages at a large New York City health system, October 2023 to August 2024: drafts associated with a 6.76% reduction in message turnaround time despite a marginal increase in the record actions required; drafts were also generated for many messages that never received a reply | large health system, New York City / healthcare, US | 2023-10 to 2024-08 | 2025-10-02 | "Utilization of Generative AI-drafted Responses for Managing Patient-Provider Communication", *npj Digital Medicine*, doi 10.1038/s41746-025-01972-w | New. Instrumented audit-log measurement, hence P1, at Grade C because it was **read only through a search-index rendering** and a university news summary; the median figures reported in that summary are not carried into the chapter. Carried as the current instance alongside the 2023 and 2020 measurements. Placement: 5.6 |
| CASE-metr-acceptance | P1 | B | Randomised controlled trial of experienced open-source developers on real issues in their own repositories: 136 AI-allowed against 110 AI-disallowed tasks; developers accepted **under 44%** of generations; roughly 9% of AI-allowed time spent reviewing and cleaning output and 4% waiting; 16.4% of AI-allowed issues completed with no AI prompted; measured completion slower with the tool, against external forecasts of 39% and 38% reductions; the authors reviewed 21 candidate explanatory properties, finding evidence supportive for five and against six; the 95% interval around the headline estimate appears only in the figures and not in the prose | METR / software engineering, US | 2025 | 2025 (arXiv 2507.09089) | METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity" | New to this volume. Figures carried from this programme's canon pack, which records the paper as read in full through the preprint-mirror route; not re-retrieved in this session. Preprint reporting controlled measurement, hence **Grade B, re-graded from A under C2a**. Used here only for the acceptance rate and review cost of a propose channel, not for the headline productivity effect. Placement: 5.6 |
| CASE-scribe-note-errors | P1 | C | Pragmatic prospective pilot of ambient listening generative documentation; 356 generated clinical notes reviewed by physicians; accidental omissions most frequent at 18% (n=64), hallucinations 11.5% (n=41), accidental inclusions 9.3% (n=33) | US academic health system / healthcare | 2024 | preprint 2025, journal 2026 | *JMIR Medical Informatics* (2026), pilot study | Reused from the ledger. P1 at Grade C: instrumented single-site study read at abstract level in the originating chapter and not re-retrieved. Placement: 5.1 (the error distribution of a candidate, as distinct from the earlier uses for belief without record change and for the generated note as a persistent artefact). **Volume placements: 4 of 4 — exhausted, not to be cited again in this volume** |
| CASE-birmingham-oracle | F2 | B/C | Enterprise system implementation live April 2022 left the council unable to reconcile bank accounts or reliably understand its cash position; some eighteen months without an audit trail or fraud detection; cost figures in circulation do not reconcile | Birmingham City Council / local government, UK | 2022–2026 | 2024–2026 | External auditor findings as reported by The Register and Computer Weekly | Reused from the ledger. Audit reports not retrieved; findings from trade reporting, hence B/C. Figures taught as unreconciled; none asserted. Placement: 5.2 (a pending store whose state cannot be evidenced, so a propose placement could not be audited — distinct from the earlier detectability, invariant and unanswerable-read aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-crowdstrike-validator | F2 | C | Root cause analysis of a July 2024 global outage records a new template type defining 21 input parameter fields while the integrating code supplied 20; the content validator admitted the template and the mismatch surfaced at runtime as an out-of-bounds read | CrowdStrike / endpoint security, global | 2024-07 | 2024 | Vendor external technical root cause analysis, as reported | Reused from the ledger. Vendor account of its own defect, conflicted. Placement: 5.3 (the gate passed the candidate that caused the harm — the gate's own correctness, distinct from the earlier validator-defect and detectability aspects). Volume placements: 3 of 4 |
| CASE-nats-fprsa | F1 | B | Flight plan whose attributes in combination produced an exception the flight-plan processing system could not resolve; the system stopped and fell back to manual processing rather than proceeding, with a day of national disruption | NATS / air traffic services, UK | 2023-08 | 2023–2024 | Independent review and regulator-published analysis, as reported | Reused from the ledger. Placement: 5.3 (fail-closed is the correct behaviour of a gate that cannot decide, and its cost is the honest price — distinct from the earlier unverifiable-write and detectability aspects). Volume placements: 3 of 4 |
| CASE-citi-81-trillion | F3 | C | Customer account credited with $81 trillion in place of $280; missed by two employees, caught by a third some 90 minutes later; no money left the institution and the entry was reversed | Citigroup / banking, US | 2024-04 | 2025-02 | Trade reporting of an internal account | Reused from the ledger. Placement: 5.4 (the detection window after commit as a design parameter, distinct from the earlier use for near-miss detection). Volume placements: 3 of 4 |
| CASE-citi-revlon | F1 | A/B | Intending to remit c. $7.8m of interest on a Revlon loan, the bank transmitted the full outstanding principal, of the order of $900m of its own money; the first-instance court held recipients of about $500m could keep them and the Second Circuit reversed in September 2022, the case being dismissed that December. Commentary describes a maker, checker and approver process and names the operator interface as the proximate cause | Citibank / banking, US | 2020-08 to 2022-12 | 2021–2025 | Court docket entries and law-firm reporting; secondary commentary on the control process | Reused from the ledger. The opinion itself was not retrieved. Placement: 5.5 (what the committer had in front of them — the evidence set, distinct from the earlier use for "a validator is not a reviewer"). Volume placements: 2 of 4 |
| CASE-horizon-bates | F1 | A | Court found that bugs, errors and defects in the Horizon system had the potential to cause discrepancies in branch accounts, while branch operators were required to sign off accounts they had no means of verifying | Post Office / retail and government, UK | 1999–2019 | 2019-12 | *Bates v Post Office Ltd* (No 6: Horizon Issues), [2019] EWHC 3408 (QB) | Reused from the ledger. Judgment not retrieved in this volume; findings from the court's published summary as rendered in search indexes. Used only for the institutional and evidential point; the statutory inquiry's technical volumes are unpublished and no inquiry finding on the system's mechanics is attributed (C13.4). Placement: 5.5 (the committer required to commit without the evidence to commit on — distinct from the earlier institutional-treatment aspect). Volume placements: 3 of 4 |
| CASE-copilot-coding-agent | P2 | C | Coding agent constrained to a single branch created for it, subject to branch protections and required checks; the requester barred from approving the resulting pull request; a pull request under the agent's identity requiring one approval beyond the repository's norm; workflow runs not executing until a human approves | GitHub / software development platform | 2025–2026 | 2025–2026 | Vendor product documentation | Reused from the ledger. Vendor describing its own product, conflicted; documentation read through search-index renderings in the originating chapter. Placement: 5.5 (proposer, requester and committer as three platform-enforced roles — distinct from the earlier authority-envelope aspect). Volume placements: 3 of 4 |
| CASE-cds-override-nofatigue | P1 | C | Study attributing high clinical alert override rates to the clinical appropriateness of the overrides rather than to desensitisation | academic healthcare | pre-2024 | pre-2024 | Peer-reviewed study identified through a search summary | Reused from the ledger. Carried to show the mechanism is contested, not to support the fatigue account; identified through a search summary and not retrieved. Placement: 5.6 (queue volume degrades decision quality by an unknown function — distinct from the earlier use in the validator-is-wrong aspect). Volume placements: 3 of 4 |
| CASE-copilot-skip-approval | P2 | C | Repository setting introduced allowing administrators to disable the human approval step for workflow runs | GitHub / software development platform | 2025 | 2025 | Vendor documentation and release notes | Reused from the ledger. Vendor documentation, conflicted. Placement: 5.6 (the gate's existence is a configuration value — distinct from the earlier aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-mckinsey-validation | P2 | C | Survey of 1,993 respondents across 105 countries reporting that organisations identifying as high performers are substantially more likely to have defined processes determining when model outputs require human validation; high performers approximately 6% of the sample; "nearly three times as likely to have fundamentally redesigned individual workflows" | McKinsey / cross-sector survey | 2025 | 2025-11-05 | McKinsey, *The State of AI* 2025 | Reused from the ledger. Publisher sells AI advisory services, hence conflicted. The 65% / 23% and 55% / 20% figures were not located in the report text and are attributed as secondary `[C]` only (C13.1); the "high performer" category is partly defined by the outcome being explained, which the chapter states. Placement: 5.6. **Volume placements: 4 of 4 — exhausted** |
| CASE-gartner-agentic-cancel | P4 | D | Analyst forecast attributing projected cancellation of a majority of agentic AI projects partly to inadequate risk controls | Gartner / analyst | 2025-06 | 2025-06 | Analyst press release; surrounding data from a January 2025 poll of 3,412 webinar attendees, self-selected | Reused from the ledger. Grade D, supports no design decision, used as grading material only. Placement: 5.6. **Volume placements: 4 of 4 — exhausted** |
| CASE-vendor-audit-claim | P4 | D | Vendor assertion that auditors require the proposal, the model's rationale, the human approval and a timestamp | vendor / software | 2025 | 2025 | Vendor marketing material | Reused from the ledger. Grade D with no disclosed basis; used as grading material only and supports nothing. Placement: 5.6. Volume placements: 3 of 4 |

## Handback note

Body text 4,759 words across six sections (665 / 696 / 857 / 782 / 880 / 879).
Twenty-five register entries: P1 ×8, P2 ×4, T1 ×3, F1 ×3, F2 ×2, S1 ×1, M1 ×1,
F3 ×1, P4 ×2. Grades A ×8, A/B ×1, B ×3, B/C ×1, C ×9, D ×3. Fourteen entries
fall on or after 2025-01 counting documentation read in this session at its read
date. Thirteen entries are reused from the ledger, twelve are new, three to five
per section. Three artefacts of three kinds — clause set, measurement protocol,
failure catalogue — all usable as-is, none repeating chapter four's kinds.

Specification conflicts. The unit's indicative content is sound and is written
as specified. Two course-level items were written in their corrected forms
rather than as the specification states them: the OWASP claim that filtering is
not the control (C13.2) and the McKinsey 65% / 23% pair (C13.1). A bookkeeping
conflict needed deciding: C12b caps intra-chapter reuse at two placements, while
C12o exempts instruments registered as S1 from the placement ceiling. I cited
the federal control catalogue in three sections under C12o, treating a standards
catalogue binding on a class of systems as within an exemption whose text names
statutory instruments. If that reading is wrong, section 5.3's clause citation is
the one to drop. Related: the ledger marks the two AI Act keys and the 21 CFR key
exhausted, which C12o would have made unnecessary. I honoured the exhaustion and
sourced fresh standards text instead, which improved the chapter, but the
contradiction should be settled before print.

What I could not support. CANON C14's third declared gap holds. No published
measured deployment of propose-then-commit with a deterministic validator in a
production enterprise resource planning or clinical system was located; the
searches covered measured rejection rates for AI-drafted journal entries under
propose-then-commit with a deterministic validator, production agent deployments
proposing into pending records with human commit in hospital record systems,
published approval and rejection metrics for human-in-the-loop agentic workflows
with a stated method, and deterministic validation rejection rates for electronic
invoices, claims and payment messages. The closest match found is a prospective
human-in-the-loop surgical-triage workflow at a named US academic health system
running September 2025 to February 2026, carried as a preprint identifier in the
2603 range; a single retrieval attempt on the preprint-mirror route returned 404
and it is not cited, an unverifiable identifier being how C13.6's unlocatable
preprint began. That remains a return-cycle target, as C14.4 is. Also unlocated:
any reliable deterministic-gate rejection rate — the French invoicing figures are
registered at Grade D as grading material and no figure is asserted; any
time-motion measurement of approver minutes per machine-generated proposal; any
measurement of reviewer time-on-diff against change size; any measurement of how
often operators configure an admission gate to fail open; and any measurement of
whether labelling a candidate as machine-generated changes approval behaviour,
which became section 5.5's discussion question. These are gaps in the public
record, not in this search: the instruments are standard and the numbers are not
published. Instead the unit is built on adjacent measured evidence — draft
utilisation and turnaround measured in three clinical deployments, pharmacist
verification as the pattern's oldest instrumented form, acceptance rates from a
controlled developer trial, and the documented pending-record and commit-gate
semantics of four deployed systems read as primaries.

Excluded and stated. A nursing-conference account of workaround orders live
before signature (conference listing only, no primary); a training-module figure
of an approval rejection rate falling 28% to 12% and practitioner-blog figures of
23% to 5.1% error and a 99.7% approval rate (no method, first-person); vendor
claims of 99%+ journal-entry accuracy and under 0.5% rework (no method); a 2026
meeting presentation on editing burden available only as a press release; and a
64.3% merged-without-changes figure of unverifiable provenance. Each would have
strengthened a paragraph and none is cited.

One thing the specification treats as more settled than it is. Propose-then-commit
is settled control doctrine and an unmeasured AI deployment pattern, and the
chapter says so in both directions. One laboratory caution: the ERP sandbox's
period-close routine can be bypassed by direct insert, so a student can implement
the laboratory's propose-then-commit flow correctly and still have built nothing,
because the gate is not on every path. The failure catalogue's first mode is
written for exactly that.

Hosts and routes. Fourteen searches. Four primaries were read in full on the
raw-content route — the federal control catalogue's own OSCAL distribution, the
Kubernetes admission documentation, the Terraform CLI documentation and a
business-suite framework's source — and two peer-reviewed clinical studies were
read in full on PubMed Central. The raw-content route again returned more than
search did, including a vendor documentation set published as a repository
(C16f). Blocked: `jamanetwork.com` and `thieme-connect.com` returned no DNS
answer, which cost the two rows graded down in sections 5.2 and 5.6;
`arxiv.org` and `learn.microsoft.com` as previously recorded;
`huggingface.co/papers/2603.17234` returned 404. One route correction worth
recording: `pmc.ncbi.nlm.nih.gov/articles/PMC<id>/` returned a browser
verification page with no article text, while `pmc.ncbi.nlm.nih.gov/articles/<id>/`
on the same identifier served the full text. The path form matters, as C16g
predicts; use the bare identifier first.
