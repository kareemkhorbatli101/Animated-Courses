# Chapter 5 — Propose authority

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 5 of 12 · **Learning outcomes addressed:** LO1, LO2, LO3, LO4, LO7
> **Status:** draft, 2026-12-10

This chapter settles what the middle column of the grid actually grants. Propose
is routinely described as the safe cell, on the ground that a proposal has no
effect until something else commits it. That description is a design intention,
not a property of a system: a proposal is a record, it lives somewhere, other
people read it, and the thing that commits it is either a deterministic gate or
a convention. The chapter specifies the pending store, the commit gate and the
committer's evidence set as three separate design objects, each with its own
failure modes; it establishes that a validated proposal is a claim about a state
that may already have moved; and it sets out what an approver must have in front
of them for their approval to be worth anything afterwards. At the end of it you
can place a function at propose authority, name where its proposals live and who
may read them, state which invariants the gate decides and which it cannot, and
specify the record the commit leaves behind.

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
unit 4). A pending record is such an artefact. The clearest statement of the
consequence comes from infrastructure tooling, whose saved plan file is a
proposal in exactly this sense: the documentation states that the file "does
contain your full configuration, all of the values associated with planned
changes, and all of the plan options including the input variables", that "If
your plan includes any sort of sensitive data, even if obscured in Terraform's
terminal output, it will be saved in cleartext in the plan file", and that saved
plans should therefore be treated "as potentially-sensitive artifacts" [A, 2026,
vendor documentation read directly, for the documented behaviour]. A proposal
that pulls data together in order to be judged is a concentration of that data
in one object, held outside the access-control model of the records it was drawn
from unless somebody specified otherwise.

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
