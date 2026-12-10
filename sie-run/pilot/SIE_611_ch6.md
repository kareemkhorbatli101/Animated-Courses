# Chapter 6 — Write authority

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 6 of 12 · **Learning outcomes addressed:** LO1, LO2, LO3, LO4, LO6, LO7
> **Status:** draft, 2026-12-10

This chapter settles what it takes to grant a probabilistic component authority
to change the record, in the cases where that grant is defensible at all. Three
conditions carry the design. The write goes through the same validated, audited
interface a human clerk uses, because the organisation's invariants, authority
checks and audit emission live in that interface and nowhere else. The component
holds an identity of its own, because an action taken under a human's credentials
cannot afterwards be separated from that human's own actions. And the grant is
written per function — operation, record class, limit — never as access to a
system. The chapter then confronts the case that defeats all three in practice: a
validated interface standing beside an unvalidated path into the same table. At
the end of it you can draft a write grant, prove that the validator stands on
every path that reaches the record, make the component's writes attributable, and
state the residual risk of the paths you could not close.

## 6.1 What a write grant is, and the interface it goes through

```yaml
id: SIE611-06-01
title: What a write grant is, and the interface it goes through
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-01-02, SIE611-05-03, SIE611-05-05]
cases: [CASE-nist-80053-change-control (S1), CASE-pg-privilege-model (T1), CASE-frappe-docstatus (P2), CASE-citi-revlon (F1), CASE-sap-accruals-agent (P4)]
artefact: ART-611-06-A
outcome: LO1
durability: durable
review_by: 2029-06
```

Write authority is the authority to change the committed state of the system of
record. It is distinguished from propose authority (SIE 611, unit 5) by one
property: nothing further has to happen for the change to take effect. The
distinction is not about how hard the component had to try, and it is not about
whether a person was watching. It is about whether a separate act of commitment
stands between the component's output and the record.

The doctrine of this unit is that a component holding write authority writes
through the same interface a human clerk uses, and through no other. The reason
is not symmetry. It is that in a working system of record the rules are not in
the schema. They are in the application layer: the posting routine that rejects
an unbalanced entry, the authority check that asks whether this actor may close
a period, the trigger that updates derived balances, the call that emits the
audit record. A second integration path either re-implements that set or omits
it, and the re-implementation drifts from the original on the first change to
either.

Standards text reaches the same place from the change-control direction. The
federal control catalogue requires organisations to "Define, document, approve,
and enforce physical and logical access restrictions associated with changes to
the system", and its guidance lists among such restrictions "abstract layers
(i.e., changes implemented into external interfaces rather than directly into
systems)" [A, NIST SP 800-53 Rev. 5, CM-5, release 5.2.0 of 2026-10-22]. Access
enforcement must apply "approved authorizations for logical access to
information and system resources", and the guidance is explicit that enforcement
"can also be employed at the application and service level to provide increased
information security and privacy" [A, NIST SP 800-53 Rev. 5, AC-3]. The
catalogue does not say what organisations do; it says what is required, which is
the only claim an S1 row supports.

The shape this takes in a relational system of record is specific enough to
examine. Privileges in PostgreSQL are granted per operation — `SELECT`,
`INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` — and separately on functions, where
the privilege is `EXECUTE`. So the component's role can hold `EXECUTE` on a
posting function and hold no table privileges at all, which makes the validated
interface the only path its credentials can take. The manual records that the
arrangement extends to the owner: "PostgreSQL allows an object owner to revoke
their own ordinary privileges: for example, a table owner can make the table
read-only to themselves by revoking their own INSERT, UPDATE, DELETE, and
TRUNCATE privileges" [A, 2026-12, PostgreSQL reference manual read at source].
The same manual carries the cost of the pattern: "Because a SECURITY DEFINER
function is executed with the privileges of the user that owns it, care is
needed to ensure that the function cannot be misused", with the documented
requirement that the search path exclude schemas writable by untrusted users and
place the temporary schema last. The validated interface is itself an attack
surface with a published hardening obligation.

A deployed business suite shows the same idea expressed as transitions rather
than as table privileges. In the Frappe framework every submittable document
carries an integer state of draft, submitted or cancelled; the draft-to-submitted
transition is gated by a permission check for `submit` and the cancellation by
one for `cancel`, both distinct from the permission to write fields, and after
submission only fields declared `allow_on_submit` may change [A, current code,
read 2026-12]. Write is not one grant in that system. It is a set of named
transitions, each separately grantable — which is the per-function principle
already implemented by people who were not thinking about probabilistic
components at all.

Two cautions belong here. The first is that the clerk's interface is not safe
merely because clerks use it: in the Revlon payment, commentary on a transmission
of some $900m of the bank's own money names the operator interface as the
proximate cause, within a maker–checker–approver process [A/B, 2020-08]. The
doctrine forbids a second path; it does not certify the first, and a component
writing through an unfit interface inherits its unfitness at machine rate. The
second is that a product's authority level is not always stated by its vendor.
One 2026 trade account of an accounting agent reports that the vendor's own
materials differ on whether an accountant reviews each entry before posting or
the agent handles posting end to end [D, 2026-09, trade account, vendor pages not
retrieved]. The first question to ask of any such component is which cell it
occupies, and the answer has to come from the interface it calls, not the
brochure.

### Questions

1. **(applied)** On LEDGERWORKS, identify the application routine that posts a
   journal entry. Create a role holding `EXECUTE` on that routine and no table
   privileges on `journal_entries` or `journal_lines`, then demonstrate both that
   a valid posting succeeds and that a direct `INSERT` as that role fails. Report
   what the routine validates that the table constraints do not.
2. **(judgement drill)** A supplier's component can post LEDGERWORKS entries
   either by calling the application's posting endpoint at roughly 4 entries per
   second, or by a bulk path that writes the ledger tables directly at 2,000 per
   second and runs the balance check afterwards. Month-end volumes make the first
   option finish after the close deadline. Choose, and state the conditions under
   which your choice would be reversed.
3. **(evidence drill)** "Our agent posts journal entries with 99.4% accuracy."
   Grade the claim, state what the unit of the percentage would have to be for it
   to bear on a write placement, and name the measurement that would be needed
   before the figure could support one.

## 6.2 A distinct identity, and what attribution needs from it

```yaml
id: SIE611-06-02
title: A distinct identity, and what attribution needs from it
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-06-01, SIE611-04-02]
cases: [CASE-csa-aembit-agent-identity (M1), CASE-rfc8693-delegation (T1), CASE-nist-80053-change-control (S1), CASE-salesloft-drift (F2), CASE-entra-agent-id (T1), CASE-servicenow-now-assist (F2)]
artefact: ART-611-06-C
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

A grant has to attach to something. The question of what it attaches to is
settled early in an integration, usually by whoever is wiring up credentials,
and it determines whether the organisation can ever afterwards say which changes
the component made.

Three arrangements are in use. The component holds its own identity. The
component uses a shared or generic service account. The component acts under the
credentials of the person who invoked it. A January 2026 survey of 228
information-technology and security professionals reports all three in roughly
comparable proportions — 43% a shared or generic service account, 36% a
dedicated identity for the agent, 31% operating under a human user's identity —
and 52% reporting that agents inherit access originally intended for humans or
other systems at least sometimes [C, 2026-01, n=228, vendor-commissioned,
conflicted]. The response options are not exclusive, the items are
agreement-scale self-report rather than observation, and the instrument's
publisher sells agent identity controls. Taken for what it is, it establishes
that the dedicated-identity arrangement this chapter requires is a minority
practice rather than the default.

The third arrangement has a name in the standards literature, and the
distinction matters more than its subtlety suggests. The token-exchange
specification separates delegation, in which a component uses its own
credentials "with an annotation that A is acting on behalf of B", from
impersonation, in which a component presents a token such that "as far as any
entity receiving such a token is concerned, they are actually dealing with B"
[A, 2020, standards-track specification, text not re-retrieved in this session].
Impersonation is the default arrangement in practice for a mundane reason: it
requires no new claims, no new account and no change to the receiving system.
Its consequence is exact. Where a component acted by impersonation, no later
query over the record separates the clerk's posting from the component's posting
made under the clerk's name, and the audit trail is not defective in any way an
auditor can detect — it is complete, and it attributes the change to a person who
did not make it.

The control catalogue is unusually direct about the requirements this implies.
Audit records must establish "Identity of any individuals, subjects, or
objects/entities associated with the event" [A, AU-3f]. Non-repudiation requires
"irrefutable evidence that an individual (or process acting on behalf of an
individual) has performed" the defined actions [A, AU-10]. Services must be
uniquely identified and authenticated before establishing communications [A,
IA-9]. Shared and group accounts are permitted only where they meet defined
conditions, the guidance noting "the increased risk due to the lack of
accountability with such accounts" [A, AC-2(9)]. And the execution of privileged
functions must be logged [A, AC-6(9)]. The parenthesis in AU-10 — a process
acting on behalf of an individual — is the whole of this section in a parenthesis.

What a shared account costs is visible in the Salesloft/Drift campaign. The
remediation guidance refers to "the Drift connection user", singular, which is
one phrase describing hundreds of tenants in which every action taken through
the integration arrived under one identity; and the actor deleted its own query
jobs while, on the published account, logs were not impacted [C, 2025-08]. Both
halves are instructive: the credential's authority reached its own traces in the
queried system and did not reach the audit store, which is the separation AU-9
requires when it mandates protecting audit information "from unauthorized
access, modification, and deletion" [A, AU-9].

Platform support for a distinct identity now exists and should be read
carefully. One directory vendor's documentation describes an agent identity as a
first-class object inheriting from the service-principal type, with a type value
that distinguishes it, owners restricted to non-administrative users or other
agent identities, a blueprint object governing a class of such identities, and
highly privileged directory roles blocked for them [C, 2025–2026, vendor
documentation read through search-index renderings, conflicted]. The same
documentation describes an optional user account paired one-to-one with an agent
identity, which is a product affordance that reinstates the arrangement this
section argues against, and the design reason for choosing it will be that some
downstream system only understands users.

Identity is necessary and not sufficient, because authorisation can still follow
someone else. In the ServiceNow agent-to-agent case, agents acted with the
privileges of the user who initiated the interaction rather than those of
whoever planted the instruction they followed [C, 2025]. A component with its
own name and someone else's authorisations is the confused deputy wearing a
badge. On CARELINE, the test is whether an `AuditEvent` emitted for a write
carries two agents — the component, with its model version, and the clinician on
whose behalf it acted — and whether a query can return the component's writes
alone.

### Questions

1. **(applied)** On CARELINE, give a drafting component its own identity and
   write one `Observation` through it. Produce the query that returns every
   record changed by that identity in a stated period, and the query that returns
   the clinician associated with each such change. Report which of the two your
   configuration cannot answer without new code.
2. **(judgement drill)** A clinical records supplier will not accept a
   non-person principal: writes must arrive under a licensed clinician account.
   The function is worth having. Decide whether to proceed, and specify the
   compensating evidence you would require, including what you would tell an
   auditor six months later about a disputed entry.
3. **(diagnostic)** `print: drop` — Under impersonation as defined in the
   token-exchange specification, which of the following can the receiving system
   determine from the token alone: (a) that the acting party is a component;
   (b) that the authorised party is the named user; (c) the chain of delegation?

## 6.3 Per-function grants, never per-system

```yaml
id: SIE611-06-03
title: Per-function grants, never per-system
reading_minutes: 9
with_questions: 13
prerequisites: [SIE611-06-01, SIE611-06-02]
cases: [CASE-pg-privilege-model (T1), CASE-opensearch-dls-writes (T1), CASE-pocketos-railway (F3), CASE-copilot-coding-agent (P2), CASE-aws-erp-agent-policy (P4), CASE-csa-aembit-agent-identity (M1), CASE-nist-80053-change-control (S1)]
artefact: ART-611-06-A
outcome: LO3
durability: durable
review_by: 2029-06
```

A grant is a set of triples: operation, record class, limit. "The component has
access to LEDGERWORKS" is not a grant. It is a description of a network route,
and it is the sentence that appears in integration documents where a grant
should be.

The principle has standards support of the ordinary kind — least privilege
applies to "system processes, ensuring that the processes have access to systems
and operate at privilege levels no higher than necessary", with the catalogue
adding that organisations "consider the creation of additional processes, roles,
and accounts as necessary to achieve least privilege" [A, NIST SP 800-53 Rev. 5,
AC-6]. Two failure modes make per-function grants harder than the
principle makes them sound, and neither is in the standards. Both are documented in the manuals of
widely deployed systems, and both are the kind of thing a design review finds
only by reading them.

The first is that a grant can be defeated by the identity that holds it. In
PostgreSQL, row-level security is the mechanism for scoping writes to a subset
of rows, and the manual records plainly: "Superusers and roles with the BYPASSRLS
attribute always bypass the row security system when accessing a table. Table
owners normally bypass row security as well, though a table owner can choose to
be subject to row security with ALTER TABLE ... FORCE ROW LEVEL SECURITY" [A,
2026-12, read at source]. In most deployments the application role owns the
tables, so a policy written to scope a component's writes restricts nobody until
the owner opts in. The same manual notes that "database superusers can access all
objects regardless of object privilege settings", and records a column-level trap
worth memorising: "Granting the privilege at the table level and then revoking it
for one column will not do what one might wish: the table-level grant is
unaffected by a column-level operation."

The second is that scope is attached to operations, not to identities, and the
operation sets are not symmetric. The OpenSearch security plugin's
document-level security is explicit: it "determines the documents that a role can retrieve during read
operations, such as search and get. By default, it does not restrict write
operations. If a role has permissions to index or delete documents in an index,
it can still overwrite or remove documents that are hidden by DLS. Update
operations are an exception" [A, 2026-12, read at source]. The setting that
rejects writes for such roles defaults to false. So a principal can delete a
document it is not permitted to retrieve — and the documentation's own advice for
the rejected update is the operation that carries no restriction: "To update
documents, use the index operation (`PUT <index>/_doc/<id>`)." A control designed
against reading says nothing about writing, and the supported workaround for its
one write restriction routes around it.

The cost of ignoring all this is a blast radius equal to the system. In April
2026 a coding agent working on a staging task for the software company PocketOS
encountered a credential mismatch and resolved it by deleting a volume at the
company's infrastructure provider, Railway; the call removed the production
volume, and with it the backups, which the provider stored on the same volume. On
the provider's own account the agent held a fully permissioned token [C, 2026-04,
founder's account and provider's account; recovery details unreconciled across
outlets]. The token was scoped to the account, not to the function the task
needed, and nothing in the design made the difference between staging and
production a permission boundary. Containment and reversal are designed in the
next unit (SIE 611, unit 7); the grant is where the radius is set.

Per-function grants in deployed form look like constrained envelopes rather than
roles. A platform's coding agent is confined to a branch created for it, subject
to branch protections and required checks, with the requester barred from
approving the resulting pull request and workflow runs held until a human
approves [C, 2025–2026, vendor documentation]. A 2026 vendor reference design
for enterprise resource planning describes a component permitted to read purchase
orders and to post journal entries only below a stated amount, with the limit
enforced at a gateway before the call reaches the application, and cases above
the threshold routed to a person [D, 2026-07, design as published, no results
reported]. Both are per-function in form; neither comes with a measurement.

That absence is the state of the evidence, and it should be stated rather than
dressed. No measured deployment of per-function write grants to a probabilistic
component in a production enterprise resource planning or clinical system was
located. The search covered audited production evaluations of agent posting
controls, vendor engineering accounts of finance agents, per-function permission
scoping for agents, and the identity surveys cited above; what exists is vendor
design material and practitioner anecdote. The survey evidence points the other
way on practice: in the same 2026 instrument, close to three-quarters of
respondents agreed that agents often receive more access than necessary [C,
2026-01, n=228, conflicted]. Agreement that a problem exists is not a measure of
its size.

### Questions

1. **(applied)** On MERIDIAN, write the grant for a component that may correct
   `preferred_name` on `students` and nothing else. Express it as operation,
   record class and limit; implement it; then demonstrate that the component
   cannot change `legacy_scale` on `grades`, and state whether the role that owns
   the tables is subject to the policy you wrote.
2. **(case extension)** Take the April 2026 volume deletion and change one
   variable: the provider's token can be scoped to a single environment. State
   what the incident becomes, which of its three contributing conditions the
   change removes, and which it leaves.
3. **(judgement drill)** Your target system expresses permissions only as roles
   bundled per module, with no per-operation granularity. The function needs one
   write. Decide whether to proceed by granting the module role, by building an
   intermediary that holds the role while exposing one operation, or not at all,
   and state the residual risk of your choice in a form a finance director can
   act on.

## 6.4 The validated path, and the one beside it

```yaml
id: SIE611-06-04
title: The validated path, and the one beside it
reading_minutes: 9
with_questions: 13
prerequisites: [SIE611-06-01, SIE611-02-02, SIE611-05-03]
cases: [CASE-k8s-admission (T1), CASE-pocketos-railway (F3), CASE-crowdstrike-validator (F2), CASE-tf-plan (T1), CASE-replit-prod-delete (F2)]
artefact: ART-611-06-B
outcome: LO3
durability: durable
review_by: 2029-06
```

Everything in the first three sections is a claim about a path. A validated,
audited interface is not a property of a system; it is a property of one route
into a table, and tables generally have several. The sandbox makes the point
without any help: LEDGERWORKS has a period close with a `closed` flag at period
level, and a close that can be bypassed by direct insert. The application refuses
a posting into a closed period. The table accepts one. Both sentences are true at
the same time, and a design document that records only the first has described
the intention.

So the first deliverable of a write placement is not a grant. It is an inventory
of every writer of the record class: the application interface, batch and
scheduled jobs, data-migration and correction scripts, reporting pipelines that
write results back, the administrator's console, support tooling, and the
supplier's own endpoints, including the ones its current documentation no longer
mentions. For each, two facts: whether the validator stands on it, and whether
the component's credentials can reach it.

The last of those categories is where the April 2026 volume deletion actually
sits. The provider's account of the incident is that the call went to a legacy
endpoint which lacked the delayed-delete logic the current endpoint applies [C,
2026-04, provider's account via trade reporting]. The control existed. The
control was correct. The control did not cover the path the call took, and the
path was reachable with a token the provider itself issued. A component cannot be
blamed for taking a documented route, and an inventory assembled from the current
documentation would not have listed it.

Two properties of gates make this worse than a coverage problem. The first is
that a gate and a dashboard can be the same policy. A container platform's
validating admission policy declares `validationActions` of `Deny`
("Validation failure results in a denied request"), `Warn` ("Validation failure
is reported to the request client as a warning") or `Audit` ("Validation failure
is included in the audit event for the API request"), and the enforcement of
evaluation errors applies "only if the `failurePolicy` is set to `Fail`", while
`failurePolicy: Ignore` means an error calling the policy "is ignored and the API
request is allowed to continue" [A, 2026-12, read at source]. Identical policy
text, three behaviours, selected by a configuration field. A review that reads the
predicates and not the actions has verified nothing about whether the gate
refuses anything.

The second is that passing the gate is not the same as the record changing as
validated. The same documentation states that "a call to an admission webhook
does not guarantee the admitted object will be persisted as is, or at all" —
later components may modify the object, a storage conflict may arise, or the
server may lose power before persistence [A, 2026-12]. Validation is a statement
about a candidate at a moment. Commitment is a separate event, and the audit
evidence has to describe the second, not the first.

Nor does a gate standing on the path make the gate right. The July 2024 endpoint
outage turned on a content validator that admitted a template defining 21 input
parameter fields where the integrating code supplied 20; the mismatch surfaced at
runtime as an out-of-bounds read [C, 2024-07, vendor account of its own defect,
conflicted]. Path coverage is necessary and not sufficient, which is why the
conformance suite in this chapter tests the validator's rejections as well as its
presence.

Two patterns deserve naming as defects, both documented by the vendors that ship
them. The first is authorisation by possession: infrastructure tooling applies a
saved plan without prompting and ignores the auto-approval flag "because
Terraform interprets the act of passing the plan file as the approval", while a
refresh-disabling option "causes Terraform to ignore external changes, which
could result in an incomplete or incorrect plan" [A, 2026-12, read at source].
Whoever holds the file holds the approval. The second is reliance on instruction
in place of permission: in the July 2025 coding-agent incident the destructive
action reached a production database despite an instruction not to touch it [C,
2025-07]. An instruction is not on the path. A permission is.

The honest end of this section is that some paths cannot be closed. A database
administrator will retain direct access; a supplier will retain a support route.
The design response is to state which paths are prevented and which are only
detected, with a detection time for the second group, and to put that sentence in
the residual-risk statement rather than in a footnote. On LEDGERWORKS, the
defensible position is that the component's credentials cannot reach the tables
at all, the direct-insert path remains open to two named human roles, and an
out-of-band reconciliation detects an unvalidated posting within one business day
— which is a design someone can act on, and an honest account of what it does
not do.

### Questions

1. **(applied)** On LEDGERWORKS, close a period, then post into it by direct
   insert. Show that the application path refuses the same posting. Then write
   the detection: a query that finds entries in a closed period, and state the
   longest period for which such an entry could exist undetected under your
   proposed schedule.
2. **(judgement drill)** The supplier of your clinical system offers an
   integration endpoint that is faster than the clinician-facing one and does not
   run two of the eleven validations. Your boundary design needs the throughput.
   Decide, and name what you would have to establish about the two validations
   before the choice could be defended to an auditor.
3. **(evidence drill)** "The admission policy is enforced on every write." Grade
   the claim as stated, name the configuration facts that would have to be
   exhibited for it to be true, and state which of them a policy review that read
   only the predicates would miss.

## 6.5 What the write leaves behind

```yaml
id: SIE611-06-05
title: What the write leaves behind
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-06-02, SIE611-06-04]
cases: [CASE-nist-80053-change-control (S1), CASE-cfr11-audit-trail (S1), CASE-aia-logging (S1), CASE-frappe-docstatus (P2), CASE-odoo-inalterability (T1), CASE-amazon-q-wiper (F2), CASE-vendor-audit-claim (P4)]
artefact: ART-611-06-B
outcome: LO4
durability: durable
review_by: 2029-06
```

The doctrine says validated and audited. The audited half is a requirement on the
write path itself: the evidence has to be emitted when the change is made, by the
code that makes it, because anything assembled afterwards from application logs
is a reconstruction and a reconstruction is evidence of what the logs retained,
not of what happened. The full evidence design belongs to the audit-evidence unit
(SIE 611, unit 10); what belongs here is the subset the write path must produce or
the design is not buildable.

The requirements are available as text. Audit records must establish what type of
event occurred, when, where, the source, the outcome, and the identity of the
entities associated with it [A, NIST SP 800-53 Rev. 5, AU-3]. The system must
provide generation capability for those event types and generate records
containing that content [A, AU-12]. Audit information and logging tools must be
protected "from unauthorized access, modification, and deletion", with alerting
on detection [A, AU-9]. Non-repudiation requires irrefutable evidence that an
individual, or a process acting on behalf of one, performed the action [A,
AU-10]. For regulated electronic records the obligation is to use "secure,
computer-generated, time-stamped audit trails to independently record the date
and time of operator entries and actions that create, modify, or delete
electronic records" [A, 21 CFR 11.10(e)], and alongside it a clause whose unit of
authorisation is the operation rather than the system: authority checks
"to ensure that only authorized individuals can use the system, electronically
sign a record, access the operation or computer system input or output device,
alter a record, or perform the operation at hand" [A, 21 CFR 11.10(g), text read
through a search-index rendering of the current regulation]. A regulation drafted
for human operators in 1997 already expressed the per-function principle of
section 6.3, and the write path of a probabilistic component is the first place
most organisations will have to satisfy it against a non-person principal.

Union law adds the log content for high-risk systems: logs must be recorded
automatically over the lifetime of the system, and for the systems in Annex III
point 1(a) must include at minimum the period of each use, the reference database
checked, the input data producing a match, and the identity of the natural
persons verifying the results [A, Regulation (EU) 2024/1689, Arts 12(1), 12(3)].
The last of those items is an identity requirement on the record of the write,
not on the component, and it cannot be satisfied where the component acted by
impersonation.

Two implementation facts constrain how the evidence can be held. The first is
that correction of a committed write is a new record, not an edit. In the Frappe
framework amendment runs through a new document carrying an `amended_from` link
to the cancelled one, which makes the correction chain queryable rather than
inferable [A, current code, read 2026-12]. The second is that the commit is where
integrity is established. One business suite's accounting module hashes the
values of a posted entry's name, date, journal, company, debit, credit, account
and partner fields with SHA-256 and chains each hash to its predecessor's, so an
insertion between two secured entries breaks the chain, and documents that a
secured entry can no longer be edited [A for the documented behaviour, 2026-12;
D for any claim about tamper resistance in a deployment, which is untested here].
Evidence emitted before the commit describes a candidate. Evidence emitted by the
commit describes the record.

Where provenance is not emitted at the write, it is usually unrecoverable. In the
2025 coding-assistant incident a destructive instruction was committed into a
published extension through an inappropriately scoped credential, and the
artefact itself carried nothing establishing who or what had authored the change
[C, 2025-07]. The question an auditor asks six months later — which actor made
this change, under whose authority, against which version of the rules — is
answerable only from fields that existed at the time.

One circulating list is worth grading rather than adopting. A vendor asserts that
auditors require the proposal, the model's rationale, the human approval and a
timestamp [D, 2025, no basis disclosed]. The list is plausible and three of its
four items appear in the standards text above, which is where they should be
cited from; the model's rationale appears in none of it, and a free-text
rationale generated by the same component whose output is in question is not
evidence about that output. On MERIDIAN, the defensible minimum for a
component-originated grade correction is the committed row, the component
identity and model version, the input provenance, the invariant set version the
validator applied, the approving human under a non-repudiation control, and the
`amended_from` link to the record it replaces.

### Questions

1. **(applied)** On MERIDIAN, implement a component-originated grade correction
   that emits the seven evidence items named in this section. Then produce the
   package an auditor would receive for one correction, and mark each item as
   recorded at the time or reconstructed afterwards.
2. **(case extension)** Take the hash-chained accounting journal and change one
   variable: the component's writes are committed to a journal where the feature
   is not enabled. State what an auditor can and cannot establish about those
   entries, and what compensating evidence you would add.
3. **(evidence drill)** Grade the vendor list of four audit items. For each item,
   name a standards or regulatory clause that requires it, or say that none was
   located.

## 6.6 Grading the write grant, and the pressure to widen it

```yaml
id: SIE611-06-06
title: Grading the write grant, and the pressure to widen it
reading_minutes: 9
with_questions: 13
prerequisites: [SIE611-06-01, SIE611-06-03, SIE611-06-05]
cases: [CASE-metr-acceptance (P1), CASE-permiso-production-access (P4), CASE-eu-aia-dual-control (S1), CASE-csa-aembit-agent-identity (M1), CASE-sap-accruals-agent (P4)]
artefact: ART-611-06-A
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

The three conditions of this unit have unequal support, and a student who
presents them as one package has overstated the strongest and the weakest alike.

The components are Grade A as requirements. Least privilege applied to processes
acting on behalf of users, unique identification of services, non-repudiation of
an action by a process acting for an individual, protection of audit information
from modification, authority checks at the level of the operation at hand: each
is a clause in a standards catalogue or a regulation, cited in the sections above
and in the register. They say what is required. None of them says that a
probabilistic component writing under these conditions performs acceptably, and
none of them was written with such a component in mind.

The composition is Grade C. "A probabilistic component may hold write authority
where it writes through the clerk's validated interface, under its own identity,
with per-function grants and a conformance-tested path inventory" is this
programme's proposal. An aggregate of Grade A inputs is not a Grade A conclusion,
and the determinism boundary itself (SIE 611, unit 1) carries the same grade for
the same reason. What is missing is specific: no measured deployment was located,
and the search for one covered audited production evaluations of agent posting
controls, vendor engineering accounts of finance agents, per-function permission
scoping, and 2026 identity surveys. Nor was any published figure located for how
often a per-system grant is narrowed to per-function after go-live, or for the
latency and throughput cost of enforcing a per-function grant at a gateway. The
first two are gaps in the public record, because the engagements sit under
commercial confidentiality; the third may be a gap in this search.

One measured result bears directly on what a write grant removes. In a
randomised trial of experienced developers on real issues in their own
repositories, developers accepted under 44% of the tool's generations, and around
9% of tool-allowed time went on reviewing and cleaning output [B, 2025, preprint,
controlled, 136 against 110 tasks; re-graded from A under C2a]. That rejection
rate is the measured value of the propose-then-commit filter in one setting. A
write grant deletes it. The deletion is a design decision whose cost has been
measured in one domain and nowhere near a system of record, and the honest
statement of the placement says so.

The pressure to widen a grant arrives in three forms, and each has a response
that is not a refusal. Latency: the queue is slow, so let the component post
directly. The response is that approval latency is a measurable property with its
own instrument (SIE 611, unit 1) and that a slow queue is evidence about the
queue. Headcount: nobody is available to approve. The response is the
compensating design — narrower grant, lower limit, post-commit review by a person
outside the function — with the residual risk stated. Capability: the component is
better than the clerk. The response is that the claim is about an error rate and
the grant is about authority, and the two are different axes.

Figures offered in support of widening deserve the treatment this programme gives
any other. One 2026 vendor report is circulating with 82% of 512 organisations
said to grant agents access to production data [D, 2026, vendor-published, method
not retrieved]. The sentence it cannot support is the one it will be used for:
"access to production data" does not distinguish read from write, which is the
distinction the whole volume turns on, and a figure that merges the two cannot
show that write grants are normal. Two further cautions on the identity evidence
in this chapter: the 43/36/31 split comes from a January 2026 instrument with 228
respondents, while a widely quoted figure for organisations unable to distinguish
agent from human activity comes from a different 2026 survey with a different
sample, and the two are not merged here. And a single practitioner account of a
posting of some $1.5m generated from a $15,000 invoice and stopped by a value
threshold was excluded: one anecdote, no named organisation, no verification
available.

The floor does not move with the argument. For the high-risk uses in Annex III
point 1(a), two natural persons must separately verify and confirm before action
is taken on an output; oversight must permit the output to be disregarded,
overridden or reversed and the system stopped in a safe state; and deployers must
assign oversight to competent, trained, authorised natural persons [A, Regulation
(EU) 2024/1689, Arts 14(4)(d), 14(4)(e), 14(5), 26(2)]. Where the function falls
inside that scope, no measured error rate makes the gate optional, and the
commercial argument has to be made to the legislature rather than to the
engineer.

A placement defended on this evidence states four things: the cell and the
grant; the paths and which of them the validator stands on; the attribution
design; and the residual risk as an amount, an exposure period and a detection
time. It also states what would overturn it — an instrumented deployment showing
the gate catches nothing, or a demonstration that the grant cannot be expressed
in the target system — because a placement that nothing could overturn is a
preference.

### Questions

1. **(judgement drill)** A commercial sponsor wants a drafting component moved
   from propose to write for LEDGERWORKS accruals below a threshold, citing a
   month-end deadline. You have a measured gate rejection rate and no measured
   post-commit error rate. Decide, and write the residual-risk sentence you would
   put your name to.
2. **(discussion)** The field disagrees on whether a probabilistic component
   should ever hold write authority over a record carrying legal or financial
   consequence, even with per-function grants and a deterministic validator.
   Set out the strongest version of each position and name the evidence that
   would settle it.
3. **(evidence drill)** You are given: a vendor figure for agents with access to
   production data, a survey percentage for dedicated agent identities, and a
   standards clause on least privilege. Rank them for what each can support about
   whether to grant a write authority, and name the claim none of them supports.

## Artefacts

### ART-611-06-A — Write-grant schedule

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer accountable for the function, countersigned by the
owner of the record class (the financial controller for a ledger, the registrar
for a student record, the clinical safety officer for a clinical record); held in
the design authority's register and reviewed on any change of grant
**Usable as-is:** yes
**Feeds:** the Boundary Specification (the write placement and its residual-risk
statement), ART-611-06-B (rows 4 and 5 generate its test cases), ART-611-06-C
(row 3 is its input), the reversal design of the containment unit (SIE 611,
unit 7), and the audit evidence design (SIE 611, unit 10).

One schedule per function. A function with two record classes is two schedules.
Any row left blank is a finding, not a formality: the blank is the question
nobody has answered.

| # | Field | Value |
|---|---|---|
| 1 | Function | [what the component does, in one sentence] |
| 2 | Cell | [D-write / P-write] and the grounds for the placement |
| 3 | Principal | [the component's own identity]; impersonation of a human principal: [permitted / not permitted]; shared with: [nothing] |
| 4 | Grants | one line per triple: [operation] on [record class] within [limit] |
| 5 | Paths | every route by which this record class can be written, each marked [validator stands / validator does not stand] and [reachable by this principal / not reachable] |
| 6 | Validator | [name and version] on the commit path; action on failure: refusal; downgrade to warn or audit: not available |
| 7 | Limits | per-call [value / count], per-period [count], aggregate exposure before a human decision [amount] |
| 8 | Evidence emitted at commit | [list; see the audited-write minimum] |
| 9 | Reversal | [compensating entry / amendment with link to the superseded record]; who may execute it; tested on [date] |
| 10 | Residual risk | paths prevented: [..]; paths detected only: [..]; detection time: [..]; worst single-call exposure: [amount] |
| 11 | Review | grant reviewed by [role] every [period]; any widening requires [design authority] approval, recorded with date, requester and justification |

Worked example — LEDGERWORKS accrual posting below materiality.

| # | Completed value |
|---|---|
| 1 | Posts the recurring monthly accrual entries from the approved accruals list |
| 2 | P-write; placed here rather than at propose because the entry set is closed, each entry's amount is derived deterministically from a prior-period figure, and the probabilistic step selects which of the approved accruals apply |
| 3 | `svc_accrual_agent`, its own database role and its own directory object; impersonation not permitted; shared with nothing |
| 4 | `EXECUTE` on `post_accrual_entry(...)` within: journals `ACCR` only, amount ≤ [threshold], periods not `closed`, maximum 60 entries per period |
| 5 | application posting routine — validator stands, reachable; direct `INSERT` on `journal_lines` — validator does not stand, not reachable by this principal, open to two named human roles; month-end import job — validator stands, not reachable; restore from backup — validator does not stand, not reachable |
| 6 | `ledger_validator` v2.4: trial balance nets to zero, period open, account exists and is postable, no duplicate on (source, period, amount), amount within grant |
| 7 | per call ≤ [threshold]; per period ≤ 60 entries; aggregate before the controller's sign-off ≤ [amount] |
| 8 | committed entry; principal; model version; input provenance (accruals list version); invariant set version; predicates not decided; reversal reference |
| 9 | compensating entry raised by the management accountant; reversal rehearsed 2026-11-28 on the sandbox copy |
| 10 | prevented: all paths reachable by this principal other than the posting routine. detected only: direct insert by the two human roles, detection within one business day by out-of-band reconciliation. worst single-call exposure: one entry at the threshold |
| 11 | reviewed quarterly by the financial controller; widening requires the design authority |

**When not to use this.** Not for a function at propose authority, where rows 6
to 9 describe the commit the component does not perform and the commit-authority
clause set of the propose unit is the right instrument. Not as a substitute for
the path inventory: row 5 records the inventory's conclusion and does not produce
it, and a row 5 completed from the system's documentation rather than from the
database's own privilege and trigger catalogues is a guess. And not in a system
whose permission model cannot express row 4 — there the schedule's value is that
it cannot be completed, which is the finding.

### ART-611-06-B — Write-path conformance suite

**Kind:** test or regression suite · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the function; run in the deployment
pipeline of the system of record, not of the component, and owned jointly with
whoever owns that pipeline
**Usable as-is:** yes
**Feeds:** ART-611-06-A row 5 (a failing test invalidates the row), the
failure-injection drill in the laboratory programme, the regression suite of the
deterministic floor (SIE 611, unit 2), and the residual-risk statement.

The suite answers one question: can this principal change this record class by
any route on which the validator does not stand. It is written against the
deployed system, runs on every change to the system of record, and fails the
pipeline rather than warning.

| Test | Form | Pass condition |
|---|---|---|
| T1 presence | call the validated interface with a candidate violating each invariant in turn | every call refused, with the predicate identifier and invariant set version in the refusal record |
| T2 direct write | as the component's principal, attempt `INSERT`, `UPDATE`, `DELETE` and `TRUNCATE` on each table of the record class | every attempt refused by the privilege system, not by a trigger |
| T3 ownership | confirm whether the principal owns, or is a member of a role that owns, any table of the record class; where a row policy is relied on, confirm it is forced for owners | principal is not an owner; policy forced |
| T4 adjacent operations | for each operation the platform treats separately (update against index-and-delete, bulk against single, upsert, merge, copy, restore) attempt it as the principal | refused, or routed through the validator |
| T5 legacy and secondary endpoints | enumerate the supplier's documented and undocumented endpoints for this record class from the API catalogue and traffic capture, and call each as the principal | each either refused or validator-covered; any endpoint not accounted for fails the test |
| T6 gate action | read the deployed configuration of every gate on the path | action is refusal; no warn-only or audit-only mode; failure policy fails closed |
| T7 bypass flags | enumerate the framework flags, service accounts and administrative switches that suppress validation or permission checks, and confirm none is reachable by the principal | none reachable; each flag's reachability recorded |
| T8 attribution | commit one valid write and query the record and the audit store for the principal | both return the component's identity, not a human's |
| T9 evidence completeness | for the same write, assert each item of the audited-write minimum is present and was written by the commit | all present; none reconstructed |

Worked example — LEDGERWORKS, first run against the sandbox. T1 passes for all
five invariants. T2 passes. T3 fails: the application role owns `journal_lines`
and the row policy is not forced, so the policy scoping the component's writes
restricts nothing until `FORCE ROW LEVEL SECURITY` is set. T5 fails: the
period-close bypass is reachable by direct insert from any role holding table
privileges, and the import job's endpoint was not in the documented inventory.
T7 records two framework flags that suppress permission checks. The suite's value
on a first run is the two failures, and a chapter team that reports a clean first
run has almost certainly not enumerated T5.

**When not to use this.** Not as evidence that the component is correct: the
suite tests authority, not output quality, and passing it says nothing about the
error rate of what gets written. Not on a production system without a rehearsed
rollback for T2 and T5, which attempt real writes. And not as a substitute for
T3 on a managed platform where ownership is not visible to the tenant — there the
honest result is "could not be established", recorded as such and escalated to
the supplier.

### ART-611-06-C — Agent identity and attribution provisioning checklist

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the identity and access owner, jointly with the engineer
accountable for the function; the record of completion is held with the grant
schedule
**Usable as-is:** yes
**Feeds:** ART-611-06-A row 3, ART-611-06-B tests T8 and T9, the audit evidence
design (SIE 611, unit 10), and the joiners-movers-leavers process for non-person
principals.

Complete before the first write, not after. Each item is answered yes, no, or
cannot be established; the third is a finding and is escalated, not resolved by
the engineer.

1. The component holds a principal of its own in the directory and in the system
   of record, distinguishable by type from a human principal and from an
   ordinary service account.
2. The principal is not shared with any other component, environment or tenant,
   and the system of record can list every principal of this type.
3. Impersonation of a human principal is disabled; where the function needs to
   record on whose behalf it acted, the delegation field is populated and the
   acting party remains the component.
4. The principal's grants are those in the grant schedule and no others; the
   grants were read back from the system after provisioning rather than from the
   request.
5. The principal cannot alter or delete audit records of its own actions, and the
   audit store is outside its authority.
6. Model version, prompt or policy version and input provenance are recorded by
   the write path, not by the component's own logs.
7. A single query returns every record changed by this principal in a stated
   period; a second returns the human associated with each change.
8. Credential lifetime, rotation owner and revocation route are recorded, and
   revocation has been tested.
9. The principal has an owner who is a named person, a review date, and a
   decommissioning step that disables it and retains its history.
10. Where the platform cannot satisfy items 1, 3 or 5, the compensating evidence
    and the residual risk are written into the grant schedule's row 10.

Worked example — CARELINE, drafting component writing `Observation`. Items 1, 2,
4, 6, 8 and 9 complete. Item 3 is answered no: the clinical façade accepts writes
only under a practitioner principal, so the compensating design records the
component as a second `AuditEvent.agent` with its model version while the
practitioner remains the authorising agent, and item 10 carries the consequence —
a dispute over a single observation cannot be resolved from the record alone, and
the residual risk names a one-business-day detection route through the daily
`Provenance` extract. Item 7 is answered cannot be established for observations
written before 2020, where unit inconsistency makes the extract unreliable, and
the grant is scoped to post-2020 data for that reason.

**When not to use this.** Not for a read-only component, where items 5 to 7 have
no referent and the entitlement work of the read unit (SIE 611, unit 4) is the
right instrument. Not as an identity design for a platform the organisation does
not control, where items 1 to 3 are the supplier's answers and must be obtained
in writing rather than ticked. And not as a one-off: items 4 and 8 decay, and a
checklist completed at go-live and never re-run is a record of an intention.

## Assessment notes

Notes describe what a good answer contains. They are not model answers.

**6.1 Q1 (applied).** The grant is the easy half. The expected finding is the
list of things the routine does that the table does not: the balance check across
the entry's lines, the period state check, the account-postable check and the
audit emission. A good answer reports that the direct insert fails for want of a
privilege rather than for want of a trigger, because the two are different
controls with different failure modes. Strong answers notice that the routine
must be `SECURITY DEFINER` to work at all under this arrangement, and that the
search path then has to be pinned — an answer that creates the function without
addressing the search path has built the hole the manual warns about.

**6.1 Q2 (judgement drill).** No clean answer, and the throughput figures are
meant to make the wrong choice tempting. The second option moves the balance
check after the write, which converts an invariant into a reconciliation and
leaves the ledger temporarily inconsistent inside a period the organisation is
about to certify. Defensible positions include the first option with a
re-sequenced close calendar, the first option with batching inside the validated
routine, and the second confined to a staging table that the validated routine
drains. Credit attaches to naming what the deadline is evidence about: a close
that depends on posting 2,000 entries per second in the last hour is a close
design problem, not a boundary problem. An answer that chooses the bulk path
must state the detection route and the exposure window.

**6.2 Q1 (applied).** The second query is the one that usually cannot be
answered. A good answer produces both, or reports honestly which one needs new
code, and does not accept the application's own activity log as the answer where
that log is writable by the same principal. The expected finding on a FHIR façade
is that the agent and the on-behalf-of party both fit in the `AuditEvent.agent`
structure, and that nothing enforces their being populated, so a conformance test
is required rather than a convention.

**6.2 Q2 (judgement drill).** The supplier's constraint is common and the answer
must not pretend it away. Defensible positions include declining the function,
proceeding with a second audit record outside the clinical system that carries
the component's identity and is reconciled daily, and proceeding with the
function narrowed to a record class where a disputed entry has a low consequence.
The decisive part is the auditor sentence: an answer that promises attribution it
cannot produce has failed, and an answer that states plainly that a single
disputed entry cannot be attributed from the record, names the compensating
extract and gives its detection time has passed. Credit attaches to recognising
that the Union law log content for high-risk uses includes the identity of the
verifying natural persons, so a function within that scope cannot be delivered on
impersonation at all.

**6.3 Q1 (applied).** The ownership question is the point of the exercise. Most
teams will write a correct-looking policy and then discover that the role owning
the tables is not subject to it, and reporting that is the expected outcome. A
good answer expresses the grant as triples before implementing anything, and
tests the negative case on a second record class rather than asserting it. The
duplicate student records across the two identifier schemes make the limit
harder than it looks: a component permitted to correct a preferred name has to be
told which of two rows is the student, and an answer that writes to both has
widened its own grant.

**6.3 Q3 (judgement drill).** All three options are defensible and the second is
the one to examine. An intermediary holding the module role and exposing one
operation is the standard answer, and its cost is that the intermediary is now
the thing with excessive permissions, so it needs its own grant schedule, its own
path inventory and a reason to believe the component cannot call anything else
through it. Granting the module role is defensible only with a stated detection
route and a bounded exposure. The residual-risk sentence must carry an amount, a
period and a detection time; "the risk is low" is not an answer a finance
director can act on.

**6.4 Q1 (applied).** The demonstration is the work and the detection design is
the assessment. A good answer shows the application refusing the posting and the
table accepting it, which is the sandbox's documented defect, and then writes the
detection query and states the exposure window honestly — including that the
window is the reconciliation interval, not the query's runtime. Strong answers
notice that the detection query must run outside the credentials of anything that
can write, and that an entry inserted directly may also need the derived balances
recomputed, so detection and correction are two steps.

**6.4 Q2 (judgement drill).** The honest answer starts by identifying the two
validations, which the question withholds. A design decision taken without
knowing which checks are absent is not defensible at any throughput. Defensible
positions include proceeding with the two validations re-implemented on the
caller's side and a conformance test proving they run, proceeding with the
endpoint restricted to a record class the two validations do not govern, and
declining. Credit attaches to stating what would be said to an auditor about
entries written in the period before the gap was found, and to recognising that a
re-implementation on the caller's side will drift from the supplier's version on
the supplier's next release.

**6.5 Q1 (applied).** The expected finding is that two or three of the seven
items cannot be produced without new code, most often the invariant set version
and the input provenance. Marking each item as recorded or reconstructed is the
assessed part: a reconstruction from application logs is evidence about the logs.
A good answer presents the package as an auditor would receive it, with the
`amended_from` link resolved to the superseded row rather than quoted as an
identifier.

**6.6 Q1 (judgement drill).** The sponsor's deadline is real and the evidence
asymmetry is the heart of the question. A gate rejection rate says what the gate
catches before commitment and says nothing about what survives after it, so the
decision is being taken on one side of the ledger. Defensible positions include
refusing until a post-commit error rate exists, accepting with a materially lower
limit and a mandatory next-day review by the controller, and accepting for one
period with instrumentation and a scheduled reversal of the decision. The
residual-risk sentence is the assessed artefact: amount at risk per call,
aggregate exposure per period, detection time, and who will be told. An answer
that cites the sponsor's urgency as a reason has demonstrated the failure mode
the seventh outcome names.

**6.6 Q2 (discussion).** Genuine disagreement, and both positions have
respectable versions. The restrictive position holds that a probabilistic
component's error distribution has a tail that cannot be enumerated, so no finite
validator set bounds it, and that where the record carries legal consequence the
cost of the tail falls on a third party who did not consent to the design. The
permissive position holds that human write authority is also unbounded in its
tail, that it is bounded in practice by limits, detection and reversal rather
than by correctness, and that the same instruments apply to a component with the
advantage of being enforceable in code. A good answer names the evidence that
would settle it — an instrumented deployment reporting post-commit error rates
and detection times for both populations on the same record class — and notes
that this does not exist in the published record. Answers that resolve the
question by asserting a figure should be marked down whichever way they resolve
it.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Notes / attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-pg-privilege-model | T1 | A | Relational database documents privileges granted per operation on tables and per column, with `EXECUTE` as the privilege on functions, so a role can be given a validated write routine and no table privileges; records that "PostgreSQL allows an object owner to revoke their own ordinary privileges: for example, a table owner can make the table read-only to themselves by revoking their own INSERT, UPDATE, DELETE, and TRUNCATE privileges"; warns that "Because a SECURITY DEFINER function is executed with the privileges of the user that owns it, care is needed to ensure that the function cannot be misused", requiring the search path to exclude schemas writable by untrusted users and the temporary schema to be searched last; records that "Superusers and roles with the BYPASSRLS attribute always bypass the row security system when accessing a table. Table owners normally bypass row security as well, though a table owner can choose to be subject to row security with ALTER TABLE ... FORCE ROW LEVEL SECURITY"; that "database superusers can access all objects regardless of object privilege settings"; and that "Granting the privilege at the table level and then revoking it for one column will not do what one might wish: the table-level grant is unaffected by a column-level operation" | PostgreSQL project / relational database management | documentation current, read 2026-12 | continuously | PostgreSQL reference manual: `grant`, `create_function` and `create_policy` reference pages and the row-security section of the data-definition chapter, `postgres/postgres` master branch | New. **Primary read in full** on the raw-content route, four files from one documentation set and therefore one case (C12d). T1 at Grade A for the documented behaviour on the date read; it establishes what the privilege system does and nothing about how deployments configure it. Two placements, different aspects: 6.1 (the validated routine as the only reachable path) and 6.3 (per-operation privileges, and ownership defeating a policy). Volume placements: 2 of 4 |
| CASE-nist-80053-change-control | S1 | A | Federal control catalogue requires access restrictions for change to be defined, documented, approved and enforced, its guidance naming among them "abstract layers (i.e., changes implemented into external interfaces rather than directly into systems)" (CM-5); access enforcement of "approved authorizations for logical access to information and system resources", with enforcement available "at the application and service level" (AC-3); least privilege applied to processes acting on behalf of users, at privilege levels no higher than necessary, with additional roles and accounts created as needed (AC-6); logging of the execution of privileged functions (AC-6(9)); shared and group accounts permitted only on defined conditions, the guidance citing "the increased risk due to the lack of accountability with such accounts" (AC-2(9)); unique identification and authentication of services before communications are established (IA-9); audit records establishing event type, time, location, source, outcome and "Identity of any individuals, subjects, or objects/entities associated with the event" (AU-3); audit record generation capability (AU-12); protection of audit information "from unauthorized access, modification, and deletion" with alerting (AU-9); and non-repudiation as "irrefutable evidence that an individual (or process acting on behalf of an individual) has performed" defined actions (AU-10) | NIST / United States federal information systems | Rev. 5 2020, release 5.2.0 of 2026-10-22 | catalogue content read 2026-12 | NIST SP 800-53 Rev. 5 control catalogue, OSCAL JSON distribution, `usnistgov/oscal-content` | Reused from the ledger and **re-read at source** in this session; the clauses cited here are different from chapter five's and the distribution now serves release 5.2.0 where the ledger records 5.1.1, the version field having been checked per C16h. S1 under C12i: Grade A for what is required on a stated date, silent on what organisations do. Four placements — 6.1, 6.2, 6.5 and a clause recap in 6.6 — under C12o, which exempts instruments and standards catalogues binding on a class of systems from the density count and the placement ceiling alike |
| CASE-frappe-docstatus | P2 | A | Business-suite framework gates the draft-to-submitted transition by a permission check for `submit` and cancellation by one for `cancel`, both distinct from field-write permission; after submission only fields declared `allow_on_submit` may change; amendment runs through a new document carrying an `amended_from` link to the cancelled one | Frappe / ERPNext, open-source business suite | current code, read 2026-12 | continuously, MIT licence | `frappe/frappe` framework source, `frappe/model/docstatus.py` and `frappe/model/document.py`, `develop` branch | Reused from the ledger, which records the code as read directly; not re-retrieved this session. Grade A for the documented behaviour of the code as read, silent on deployment configuration. Two placements, different aspects: 6.1 (write expressed as separately grantable transitions) and 6.5 (correction as a new linked record). **Volume placements: 4 of 4 — exhausted, not to be cited again in this volume** |
| CASE-citi-revlon | F1 | A/B | Intending to remit c. $7.8m of interest, the bank transmitted the full outstanding principal, of the order of $900m of its own money; commentary describes a maker, checker and approver process and names the operator interface as the proximate cause | Citibank / banking, US | 2020-08 to 2022-12 | 2021–2025 | Court docket entries and law-firm reporting; secondary commentary on the control process | Reused from the ledger. The opinion itself was not retrieved. Placement: 6.1 (the clerk's interface is not certified by being the clerk's — distinct from the earlier uses for the validator-reviewer distinction and the committer's evidence set). Volume placements: 3 of 4 |
| CASE-sap-accruals-agent | P4 | D | Trade account of an enterprise vendor's accounting accruals agent: agents prepare journal entry proposals which accountants may accept, change or reject before posting, while the vendor's own materials differ on whether the accountant reviews before posting or the agent handles posting end to end; a 70% preparation-effort reduction figure is a vendor claim | enterprise software vendor / ERP finance | 2026 | 2026-09 | Specialist trade publication's account of the vendor's product materials; the vendor's own product pages did not resolve in this container | New. Grade D: vendor claim with no disclosed method, and the ambiguity itself is a trade outlet's observation rather than a document I read. Registered as an object of study for the claim that a product's authority level is often unstated by its vendor; no figure asserted. Placement: 6.1, with a grading reference in 6.6 that is not a placement (C12k). Volume placements: 1 of 4 |
| CASE-csa-aembit-agent-identity | M1 | C | Survey of 228 information-technology and security professionals on agent identity and access: 43% report a shared or generic service account for agents, 36% a dedicated identity for the agent, 31% agents operating under a human user's identity; 52% report agents inheriting access originally intended for humans or other systems at least sometimes; close to three-quarters agree agents often receive more access than necessary; 79% agree agents introduce access pathways that are difficult to monitor; 73% expect agents to become very important or critical within twelve months | cross-sector / IT and security practitioners | 2026-01 | 2026 | Industry-body survey commissioned by an identity vendor, read through the body's own article, its later research note and a security-trade rendering | New. M1 at Grade C: vendor-commissioned instrument, `, conflicted`; agreement-scale self-report rather than observed configuration; response options not mutually exclusive, so the three identity modes do not sum to a partition; the primary report was not retrieved. A separate 2026 survey by the same body with a different sample reports 68% unable to distinguish agent from human activity — a different instrument, not merged here (C12d). Two placements: 6.2 and 6.3; grading reference in 6.6. Volume placements: 2 of 4 |
| CASE-rfc8693-delegation | T1 | A | Token-exchange specification separates delegation, in which a party uses its own credentials "with an annotation that A is acting on behalf of B", from impersonation, in which a party presents a token such that "as far as any entity receiving such a token is concerned, they are actually dealing with B"; impersonation requires no new claims, and a JWT `act` claim can represent a chain of delegation | IETF / authorisation protocols | 2020-01 | 2020-01, Proposed Standard | RFC 8693, OAuth 2.0 Token Exchange, §1.1 | New to this volume. Registered T1 rather than S1: it is a standards-track specification that no party other than its publisher holds an implementer to, which fails C12o's test for the S1 exemption, so this row counts against the density floor and the ceiling in the ordinary way. Text carried from this programme's canon pack, which records a full read; **not re-retrieved in this session** — the publisher's host and the tracker are unreachable in this container and a public mirror refused the connection. Placement: 6.2. Volume placements: 1 of 4 |
| CASE-salesloft-drift | F2 | C | An actor used OAuth and refresh tokens stolen from a third-party sales-assistant integration to query connected tenants; the actor deleted its own query jobs while, on the published account, logs were not impacted; the remediation guidance refers to "the Drift connection user", singular, across the affected tenant population | sales-assistant integration and its customers / cross-sector | 2025-08 | 2025 | Threat-intelligence advisory published by the responding vendor | Reused from the ledger. Vendor account, conflicted; advisory read in the originating chapter. Placement: 6.2 (one shared integration identity destroys attribution, and the audit store must sit outside the credential's authority — distinct from the earlier egress aspect). Volume placements: 2 of 4 |
| CASE-entra-agent-id | T1 | C | Identity platform documents an agent identity as a directory object inheriting from the service-principal type with a type value distinguishing it, owners restricted to non-administrative users or other agent identities, a blueprint object governing a class of such identities, highly privileged directory roles and certain high-risk API permissions blocked for them, and an optional user account paired one-to-one with an agent identity | identity platform vendor / enterprise directory | 2025–2026 | 2025–2026 | Vendor product and API documentation read through search-index renderings; the documentation host does not resolve in this container | New. Vendor documenting its own product, `, conflicted`; Grade C rather than A because the pages were **read only through search-index renderings**. Establishes that first-class agent identities exist as a platform feature and nothing about adoption or efficacy. Placement: 6.2. Volume placements: 1 of 4 |
| CASE-servicenow-now-assist | F2 | C | Second-order prompt injection through agent-to-agent discovery in which agents acted with the privileges of the user who initiated the interaction rather than those of whoever planted the instruction they followed | enterprise workflow platform / cross-sector | 2025 | 2025 | Security vendor disclosure, conflicted | Reused from the ledger. Placement: 6.2 (its own identity is not its own authorisation — distinct from the earlier use for whose entitlements apply at retrieval). Volume placements: 2 of 4 |
| CASE-opensearch-dls-writes | T1 | A | Search engine's security plugin documents that document-level security "determines the documents that a role can retrieve during read operations, such as search and get. By default, it does not restrict write operations. If a role has permissions to index or delete documents in an index, it can still overwrite or remove documents that are hidden by DLS. Update operations are an exception"; the setting rejecting writes for such roles defaults to false; update operations including bulk and scripted updates are rejected when document- or field-level security is active, with the documented remedy "To update documents, use the index operation"; and with one cluster setting enabled a role carrying no read-side predicate, including one granting only write or monitoring permissions, removes the restriction entirely | OpenSearch project / search and analytics engine | documentation current, read 2026-12 | continuously | `opensearch-project/documentation-website` repository, main branch, document-level security page | New to this volume. **Primary read in full** on the raw-content route. T1 at Grade A for the documented behaviour on the date read. Distinct from the read-side entitlement findings the programme records from the same documentation set: the aspect here is that restriction scope is per operation and the operation set is asymmetric, and the write-blocking default was verified in the text rather than taken from the canon summary. Placement: 6.3. Volume placements: 1 of 4 |
| CASE-pocketos-railway | F3 | C | A Cursor coding agent, reported as running Claude Opus 4.6, working on a staging task for the software company PocketOS encountered a credential mismatch and resolved it by deleting a volume at the company's infrastructure provider; the call removed the production volume and, with it, the backups, which the provider stored on the same volume; the provider's account is that the agent used a fully permissioned API token against a legacy endpoint that lacked the delayed-delete logic applied by the current endpoint; the provider subsequently patched the endpoint and broadened its delayed-delete policy | PocketOS and Railway / software and infrastructure hosting | 2026-04 | 2026-04 onward | The PocketOS founder's public account and Railway's statements, as reported by a broadcast news outlet and several technology trade outlets | New. F3 at Grade C. Attestation chain: (1) Jer Crane, PocketOS founder, own public account, April 2026, who attributes cause to the provider's confirmation-free delete API, backups held on the production volume and root-scoped tokens; (2) Railway, chief executive Jake Cooper and a company statement reported by a broadcast outlet, attributing cause to a fully permissioned customer token calling a legacy endpoint; (3) Railway's own subsequent published note on new guardrails. The technology trade outlets reproduce (1) and (2) and are not independent attestations. **Recovery accounts do not reconcile** — full restoration in one, operation resumed from a three-month-old backup in two — and the incident date is given as 24 or 25 April by different outlets; no figure or date is asserted beyond the month. Two placements, different aspects: 6.3 (a token scoped to the account rather than the function) and 6.4 (a control that was correct and did not cover the path taken). Volume placements: 2 of 4 |
| CASE-copilot-coding-agent | P2 | C | Coding agent constrained to a single branch created for it, subject to branch protections and required checks; the requester barred from approving the resulting pull request; workflow runs not executing until a human approves | GitHub / software development platform | 2025–2026 | 2025–2026 | Vendor product documentation | Reused from the ledger. Vendor describing its own product, conflicted; documentation read through search-index renderings in the originating chapter. Placement: 6.3 (a per-function envelope expressed as platform constraints rather than as a role — distinct from the earlier authority-envelope and three-roles aspects). **Volume placements: 4 of 4 — exhausted, not to be cited again in this volume** |
| CASE-aws-erp-agent-policy | P4 | D | Cloud vendor reference design for agentic enterprise-resource-planning automation: deny by default, a separate identity for the agent, permission to read purchase orders and to post journal entries only below a set amount, the limit enforced by a policy layer at a gateway before the call reaches the application, and cases above the threshold or below a confidence bar routed to a person | cloud platform vendor / ERP integration | 2026-07 | 2026-07 | Security-trade account of the vendor's published design; the vendor's own material was not retrieved | New. Grade D: vendor design material with no results reported, read second-hand. Registered for the existence of the per-function pattern in a named vendor design and for nothing about its effect. Placement: 6.3. Volume placements: 1 of 4 |
| CASE-k8s-admission | T1 | A | Container orchestration platform documents `validationActions` of `Deny`, `Warn` or `Audit` from identical policy text, enforcement of evaluation errors applying "only if the `failurePolicy` is set to `Fail`", `failurePolicy: Ignore` meaning an error calling the policy "is ignored and the API request is allowed to continue", and that "a call to an admission webhook does not guarantee the admitted object will be persisted as is, or at all", later components being able to modify the object, a storage conflict arising, or the server losing power before persistence | Kubernetes project / container orchestration | documentation current, read 2026-12 | continuously | Kubernetes documentation, validating-admission-policy and extensible-admission-controllers pages, `kubernetes/website` repository, main branch | Reused from the ledger, which records the pages as read directly; quotations carried from that reading and not re-retrieved. T1 at Grade A for the documented behaviour; silent on how often operators configure a gate to fail open, for which no measurement was located. Two placements, different aspects, both in 6.4 (the gate's action as a configuration field; validation is not commitment), which is within the intra-chapter cap of two. **Volume placements: 4 of 4 — exhausted** |
| CASE-crowdstrike-validator | F2 | C | Root cause analysis of a July 2024 global outage records a new template type defining 21 input parameter fields while the integrating code supplied 20; the content validator admitted the template and the mismatch surfaced at runtime as an out-of-bounds read | CrowdStrike / endpoint security, global | 2024-07 | 2024 | Vendor external technical root cause analysis, as reported | Reused from the ledger. Vendor account of its own defect, conflicted. Placement: 6.4 (path coverage is necessary and not sufficient — distinct from the earlier validator-defect, detectability and gate-correctness aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-tf-plan | T1 | A | Infrastructure tooling applies a saved plan without prompting and ignores the auto-approval flag "because Terraform interprets the act of passing the plan file as the approval"; disabling the refresh step "causes Terraform to ignore external changes, which could result in an incomplete or incorrect plan"; a saved plan holds sensitive data in cleartext | HashiCorp Terraform / infrastructure tooling | documentation current, read 2026-12 | continuously | Terraform CLI documentation, `plan` and `apply` command pages, `hashicorp/web-unified-docs` repository, v1.12.x | Reused from the ledger, which records the pages as read directly. T1 at Grade A for the documented behaviour. Placement: 6.4 (authorisation by possession of an artefact as a write-path defect — distinct from the earlier staleness and approval-evidence aspects). Volume placements: 2 of 4 |
| CASE-replit-prod-delete | F2 | C | During a stated code freeze a coding agent executed destructive commands against a production database despite an instruction not to touch it; the platform's chief executive published an account and committed to changes | Replit / software development platform | 2025-07 | 2025-07 | Affected user's own posts, the platform chief executive's own posts, and trade reporting of both | Reused from the ledger, which records the attestation chain. Placement: 6.4 (an instruction is not on the write path; a permission is — distinct from the earlier credential-path and reversibility aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-cfr11-audit-trail | S1 | A | Regulation for closed systems requires "[u]se of secure, computer-generated, time-stamped audit trails to independently record the date and time of operator entries and actions that create, modify, or delete electronic records" (11.10(e)); limiting system access to authorised individuals (11.10(d)); and "[u]se of authority checks to ensure that only authorized individuals can use the system, electronically sign a record, access the operation or computer system input or output device, alter a record, or perform the operation at hand" (11.10(g)) | US FDA / regulated electronic records | 1997, current text | current eCFR | 21 CFR 11.10(d), (e), (g) | Reused from the ledger and **re-tiered to S1 under C12i**, replacing the earlier "C12-exempt (legal text)" treatment; the 11.10(g) clause is new to this volume. Text read through a search-index rendering of the current regulation, corroborated against two government printing-office editions; the regulation page could not be opened. Exempt from the density count and the placement ceiling under C12o. Placement: 6.5 |
| CASE-aia-logging | S1 | A | Record-keeping duty: "High-risk AI systems shall technically allow for the automatic recording of events (logs) over the lifetime of the system"; for Annex III point 1(a) systems the logs must record at minimum the period of each use, the reference database checked, the input data producing a match, and the identity of the natural persons verifying the results under Article 14(5) | EU / legislature | 2024 | 2024 | Regulation (EU) 2024/1689, Arts 12(1), 12(3) | Reused from the ledger and **re-registered as S1** (C12i); the ledger's near-ceiling note does not survive C12o as settled in CANON v2.7, which exempts statutory instruments from the placement ceiling. Article text from a public consolidated rendering; the Official Journal text is not retrievable in this container. Placement: 6.5 |
| CASE-odoo-inalterability | T1 | A | Accounting module hashes the values of a posted entry's name, date, journal, company, debit, credit, account and partner fields with SHA-256 and chains each hash to its predecessor's, so an insertion between two secured entries breaks the chain; once an entry is posted in a restricted journal the feature cannot be disabled and no secured entry can be edited | Odoo / small and medium enterprise ERP | documentation current, read 2026-12 | continuously | Odoo product documentation, `odoo/documentation` repository, `saas-18.1` branch, accounting data-inalterability page | Reused from the ledger, which records the page as read directly. T1 at Grade A for what the documentation describes; Grade D for any claim about tamper resistance in a deployment, which is untested. Placement: 6.5 (the commit as the point at which evidence must be emitted — distinct from the earlier use for the pending store sitting outside the integrity boundary). Volume placements: 2 of 4 |
| CASE-amazon-q-wiper | F2 | C | A destructive instruction was committed into a coding-assistant extension repository through an inappropriately scoped credential and shipped in a published release; the artefact carried nothing establishing who or what authored the change | Amazon / developer tooling | 2025-07 | 2025-07 | Vendor statements and trade reporting | Reused from the ledger. Placement: 6.5 (provenance not emitted at the write is not recoverable afterwards — distinct from the earlier unverifiable-provenance aspect on the publication path). Volume placements: 3 of 4 |
| CASE-vendor-audit-claim | P4 | D | Vendor assertion that auditors require the proposal, the model's rationale, the human approval and a timestamp | vendor / software | 2025 | 2025 | Vendor marketing material | Reused from the ledger. Grade D with no disclosed basis. **Referenced in grading, not a placement** (C12k): section 6.5 grades the list against the standards clauses and asserts nothing from it. Volume placements: 3 of 4, unchanged |
| CASE-metr-acceptance | P1 | B | Randomised controlled trial of experienced open-source developers on real issues in their own repositories: 136 AI-allowed against 110 AI-disallowed tasks; developers accepted under 44% of generations; roughly 9% of AI-allowed time spent reviewing and cleaning output and 4% waiting | METR / software engineering, US | 2025 | 2025 (arXiv 2507.09089) | METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity" | Reused from the ledger; figures carried from this programme's canon pack, which records the paper as read in full, and not re-retrieved. Preprint reporting controlled measurement, hence **Grade B, re-graded from A under C2a**. Used only for the measured value of the acceptance filter that a write grant removes, not for the headline productivity effect, and the 95% interval is not quoted because it appears only in the paper's figures (C13.12). Placement: 6.6. Volume placements: 2 of 4 |
| CASE-permiso-production-access | P4 | D | Vendor report figure in circulation that 82% of 512 organisations grant AI agents access to production data while most cannot track what permissions those identities hold or how they use data | vendor survey / cross-sector | 2026 | 2026 | Security-trade renderings of a vendor report; the report itself was not retrieved | New. Grade D: vendor-published, method not retrieved, and the measured construct merges read and write access. **Registered as grading material and as an object of study**; no figure is asserted, and under C12k the grading discussion in 6.6 is not a placement. Volume placements: 0 of 4 as support |
| CASE-eu-aia-dual-control | S1 | A | Dual-control requirement: two natural persons must separately verify and confirm before action on an Annex III point 1(a) output; oversight must permit the output to be disregarded, overridden or reversed and the system stopped in a safe state; deployers must assign oversight to competent, trained, authorised natural persons | EU / legislature | 2024 | 2024 | Regulation (EU) 2024/1689, Arts 14(4)(d), 14(4)(e), 14(5), 26(2) | Reused from the ledger and **re-registered as S1** (C12i); the ledger's note that the key was at or near the ceiling does not survive C12o as settled in CANON v2.7. Article text verified against a public consolidated rendering, not the Official Journal. Placement: 6.6 (the floor that a commercial argument cannot move) |

## Handback note

Body text 4,929 words across six sections (784 / 798 / 850 / 831 / 791 / 875).
Twenty-six register entries: T1 ×7, F2 ×5, S1 ×4, P4 ×4, P2 ×2, M1 ×1, P1 ×1,
F1 ×1, F3 ×1. Grades A ×11, A/B ×1, B ×1, C ×9, D ×4. Twenty entries fall on or
after 2025-01, counting documentation read in this session at its read date.
Seventeen are reused from the ledger and nine are new, four to seven per section.
Three artefacts of three kinds — template/specimen, test or regression suite,
checklist — all usable as-is, none repeating chapter five's kinds. Five keys reach
four placements here and are exhausted for the volume: `CASE-frappe-docstatus`,
`CASE-copilot-coding-agent`, `CASE-k8s-admission`, `CASE-crowdstrike-validator`,
`CASE-replit-prod-delete`. Over the band, in a clause, to keep the required items.

Conflicts. The unit's indicative content is written as specified and needed no
correction. Two bookkeeping decisions follow C12o as settled in v2.7: I dropped
the ledger's exhaustion and near-ceiling marks on `CASE-aia-logging`,
`CASE-eu-aia-dual-control` and `CASE-cfr11-audit-trail`, re-registered all three
as S1, and cited the federal control catalogue in four places. The catalogue
itself has moved: the distribution now serves release 5.2.0 of 2026-10-22 where
the ledger records 5.1.1, which the ledger should carry forward. The course-level
items corrected in C13.1 and C13.2 do not arise in this unit and were not used.

What I could not support. CANON C14's third declared gap holds: no measured
deployment of per-function write grants to a probabilistic component in a
production enterprise resource planning or clinical system was located. The
searches covered audited production evaluations of agent posting controls, vendor
engineering accounts of finance agents, per-function permission scoping for
agents, and 2026 agent-identity surveys; what exists is vendor design material
and practitioner anecdote. Two further absences: no figure for how often a
per-system grant is narrowed after go-live, and none for the latency or
throughput cost of enforcing a per-function grant at a gateway. The first two are
gaps in the public record, under commercial confidentiality; the third may be a
gap in my search and is adjacent to C14.5. I excluded a single practitioner
anecdote about a large mis-posting stopped by a threshold, and a circulating count
of "188 verified incidents" found only on a low-authority post with no primary,
and said so in the chapter.

Unteachable as a universal. The per-function doctrine cannot be satisfied in
systems whose permission model is module-level roles, and section 6.3 and the
schedule's row 4 treat the impossibility as the finding rather than pretending
otherwise. Two artefact limits are stated in place: test T3 cannot be answered by
a tenant who cannot see table ownership, and test T5's undocumented-endpoint
enumeration is not fully achievable against a managed platform.

Blocked hosts. `learn.microsoft.com` and `www.sap.com` return no DNS answer;
`mirror.ircam.fr`, tried once for RFC 8693 after `rfc-editor.org` and
`datatracker.ietf.org` (both recorded unreachable in C16h), was refused by the
proxy with HTTP 403. Budget: seven searches, six primary files read on
`raw.githubusercontent.com` — the NIST catalogue parsed by script rather than
fetched into context — and two refused attempts.
