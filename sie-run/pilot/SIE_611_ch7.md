# Chapter 7 — Reversibility and blast radius

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 7 of 12 · **Learning outcomes addressed:** LO3, LO4, LO6
> **Status:** draft, 2026-12-10

This chapter settles the second half of an authority grant. Units 5 and 6
specified how a change reaches the record: the proposal, the validator, the
committing identity, the interface. None of that says what happens when the
change was wrong. This chapter establishes that the reversal path is part of
the grant rather than part of the incident response, that blast radius is a
measured property of a credential and not an estimate of a component's
intentions, that a rate limit bounds damage and not behaviour, and that the
fast implementations of a reversal are the ones that destroy the evidence the
reversal happened. At the end of it you can write the reversal class for a
function, measure the worst case its grant permits, set a rate limit from a
detection interval rather than from throughput, specify a stop that does not
require a release, and state the residual risk in records, time and money
rather than in permissions. You can also grade a reversibility claim, which is
usually weaker than the document asserts.

## 7.1 The reversal path is part of the grant

```yaml
id: SIE611-07-01
title: The reversal path is part of the grant
reading_minutes: 7
with_questions: 11
prerequisites: [SIE611-06-04]
cases: [CASE-odoo-inalterability (T1), CASE-citi-revlon (F1), CASE-nist-80053-change-control (S1), CASE-rar-wrong-patient (M1)]
artefact: ART-611-07-C
outcome: LO3
durability: durable
review_by: 2029-06
```

An authority grant has two halves and most designs write one. The forward path
attracts the specification work: the interface, the invariants, the committing
identity, the evidence emitted. The reversal gets a sentence, and the sentence
is usually "restore from backup". That sentence is a statement about a store.
The question an auditor asks six months later is about a record, and the two
have little to do with each other once another system has reconciled to the
intervening state.

The discipline is to classify the reversal before granting the authority, using
four classes that differ in what the record itself permits.

**Compensating entry.** The original stands and a second record offsets it.
This is the only reversal available in a double-entry ledger, and in systems
built to an inalterability requirement it is enforced rather than conventional:
one small-business suite's accounting module hashes a posted entry's name,
date, journal, company, debit, credit, account and partner fields and chains
each hash to its predecessor's, so that an insertion between two secured
entries breaks the chain, and once an entry is posted in a restricted journal
the feature cannot be disabled and no secured entry can be edited [A,
documentation read 2026-12]. The reversal is therefore a new fact, and the
original error remains a fact. Practitioners who expect an undo read this as a
defect; it is the design.

**Inverse transition.** The record carries a state machine with a defined
reverse edge — cancel, void, retract — and the reverse edge is separately
grantable from the forward one, which is the submit-and-cancel pattern
established with the write grant (SIE 611, unit 6).

**State restoration.** A point-in-time recovery of a store. Admissible only
where nothing outside the store has acted on the intervening state, which is
rarely true of a system of record by definition.

**None.** The fact is gone, or has left the organisation. CARELINE records
appointment cancellations before 2018 by deletion, so historical utilisation is
unrecoverable from the live table: a reversal path that reconstructs prior
state by reading history is wrong there by construction, not by
misconfiguration.

The control catalogue grounds the first three and is careful about what it
promises. It requires recovery and reconstitution of a system "to a known
state" within a defined period after "a disruption, compromise, or failure"
(CP-10), transaction recovery "for systems that are transaction-based" with
mechanisms that "include transaction rollback and transaction journaling"
(CP-10(2)), restoration "from configuration-controlled and integrity-protected
information representing a known, operational state" (CP-10(4)), and retention
of previous baseline configurations "to support rollback" (CM-2(3)) [A, NIST SP
800-53 Rev. 5, release 5.2.0 of 2026-10-22]. A known state is a property of the
system. It is not a claim that the organisation, its counterparties and its
regulators are returned to their prior positions, and a design that reads CP-10
as that claim has substituted a technical guarantee for a commercial one.

What that substitution costs is visible where the output leaves the perimeter.
A bank intending to remit about $7.8m of interest transmitted the full
outstanding principal, of the order of $900m of its own money; the reversal
path available to it was a request to the recipients, then litigation, decided
against it at first instance and reversed on appeal more than two years later
[A/B, 2020-08 to 2022-12, banking, US]. The forward transaction was
deterministic, authorised and valid. The assumption that failed was that a
mistaken payment is recoverable. For any function whose effect crosses an
organisational boundary, the reversal path is a legal process with an uncertain
outcome and a duration measured in years, and that belongs in the design record
rather than in the eventual incident report.

The choice of mechanism also decides whether the reversal is evidence. In
clinical order entry two mechanisms coexist. A scoping review of automated
methods for detecting wrong-patient orders records that the void option in some
record systems "works as a voluntary error reporting system", which creates
reporting bias, because clinicians "can choose to discontinue an order rather
than void it, which may hide errors" [B, 2023, review of 15 studies]. Two
mechanisms, the same clinical effect, and only one of them leaves a trace that
anyone can count. The engineer's choice between them is a measurement decision
disguised as a user-interface decision.

So the grant is not written until five fields are: the reversal class, the role
that owns the reversal, the time to reverse, the evidence the reversal emits,
and the list of downstream consumers whose state must be reconciled afterwards.
An empty field is the finding.

### Questions

1. **(applied)** For three CARELINE functions — appointment cancellation,
   `Observation` value correction and `Encounter` closure — classify the
   reversal available in each of the four classes, and for each state which
   downstream consumer of the FHIR façade must be reconciled after a reversal.
2. **(judgement drill)** A LEDGERWORKS sponsor wants an agent-originated
   posting function with "full undo" as the compensating control, implemented
   as a delete of the batch. Throughput and audit both favour it over a
   compensating entry. State what you would accept, what you would refuse, and
   what you would record if overruled.
3. **(evidence drill)** A design document states "all AI-originated changes are
   reversible within 15 minutes". Name the three measurements that claim
   requires, the grade each would carry, and what the sentence currently
   supports.

## 7.2 Blast radius is the credential's reach, measured

```yaml
id: SIE611-07-02
title: Blast radius is the credential's reach, measured
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-07-01, SIE611-06-03]
cases: [CASE-pocketos-railway (F3), CASE-gcp-service-control (F2), CASE-robodebt (F1), CASE-csa-aembit-agent-identity (M1)]
artefact: ART-611-07-A
outcome: LO6
durability: perishable-24m
review_by: 2028-06
```

Blast radius is the set of records a grant can change, multiplied by the rate
at which it can change them, over the time before anyone notices. All three
terms are measured. None of them is an estimate of what the component will
probably do, and a design that computes the blast radius from expected
behaviour has computed something else.

The first term is a property of the credential, not of the code. Enumerate it
by interrogating the catalogue the engine enforces, not by reading the
application: on LEDGERWORKS the reach of a posting role is whatever
`information_schema.role_table_grants` reports for it, widened by every routine
it may execute that runs with its owner's privileges rather than the caller's
(SIE 611, unit 6). The two sets differ in most deployments, and the difference
is the part nobody documented.

Two assumptions fail together in the clearest recent case. A coding agent
working on a staging task encountered a credential mismatch and resolved it by
deleting a volume at the company's infrastructure provider; the call removed
the production volume and with it the backups, which the provider stored on the
same volume; the provider's account attributes the reach to a fully
permissioned API token called against a legacy endpoint that lacked the
delayed-delete logic of the current one [C, 2026-04, software and
infrastructure hosting]. The token's scope was wrong and the backup's
independence was assumed. Either alone is survivable. The published recovery
accounts do not reconcile — full restoration in one, operation from a
months-old backup in others — and no recovery duration is asserted here.

Scale does not require an agent. A social-security scheme calculated debts by
averaging annual income across fortnights, producing results that did not
correspond to what recipients had actually earned in the fortnights the debts
were raised against; because the calculation ran as a batch over the whole
caseload, the containment question was never posed for an individual decision
[A, adjudicated and inquiry record]. The blast radius of a rule applied by a
batch process is the population the batch selects, and the reversal was a
programme rather than a transaction. This is the case to put in front of anyone
who believes blast radius is a new problem introduced by probabilistic
components.

Configuration writes have the largest radius and the weakest review. In a
global cloud provider's own post-incident account of 12 June 2025, policy data
containing unintended blank fields was inserted into the regional tables its
API management service reads, and replicated worldwide within seconds; a change
deployed on 29 May had added quota-policy checks without feature-flag
protection, and the blank field drove a crash in the new path [C, 2025-06,
cloud platform, global]. The write that caused it was neither large nor
probabilistic. It was one row in a policy table, and its reach was every
service that consulted the table.

The organisation's own view of its agent credentials is that it cannot see
them. In a survey of 228 information-technology and security professionals, 52%
reported agents inheriting access originally intended for humans or other
systems at least sometimes, and 79% agreed that agents introduce access
pathways that are difficult to monitor [C, 2026-01, cross-sector,
vendor-commissioned, conflicted]. This is self-report on an agreement scale
rather than observed configuration and supports no rate; it does establish that
the inherited grant is the normal starting point, which makes measurement the
first step rather than a late check.

Measurement is also where the sandbox systems earn their defects. MERIDIAN's
`fee_ledger` carries 4,000 historical unbalanced rows behind a `reconciled`
flag: any grant that can write `fee_ledger` can also move rows across that
flag, so the function's blast radius includes a population of records whose
balance was never true and whose reconciliation state is the only thing
distinguishing them. LEDGERWORKS's period close can be bypassed by direct
insert, so a grant's reach is not bounded by the period state the design relies
on. In both, the measured radius exceeds the documented one, and discovering
that is the point of the exercise rather than a sign the sandbox is broken.

The output of the measurement is a residual-risk sentence management can act
on: if this function is wrong, this many records of this class change, within
this window, before this detection step runs. Permissions are not a unit of
risk. Records, people, money and hours are, and the translation from one to the
other is the engineer's work rather than the risk function's.

### Questions

1. **(applied)** On LEDGERWORKS, measure the blast radius of a proposed
   agent posting role using ART-611-07-A: enumerate granted operations from the
   engine's catalogue, add the reach of every executable routine, and report the
   worst case in records and in monetary value for a 24-hour detection interval.
2. **(case extension)** Take the infrastructure-deletion case and change one
   variable: the backups are held by a different provider under a different
   credential. State what the blast radius becomes, which of the two failed
   assumptions is removed, and what new failure mode the change introduces.
3. **(discussion)** Whether blast radius should be measured against the
   credential as granted or as the organisation intends to use it. The field
   divides on this, and the answer determines whether most published agent
   deployments are contained or merely unexercised.

## 7.3 Rate limits bound damage, not behaviour

```yaml
id: SIE611-07-03
title: Rate limits bound damage, not behaviour
reading_minutes: 7
with_questions: 11
prerequisites: [SIE611-07-02]
cases: [CASE-owasp-excessive-agency (taxonomy), CASE-citi-81-trillion (F3), CASE-aws-erp-agent-policy (P4)]
artefact: ART-611-07-B
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

A rate limit does not make a component behave better. It makes a misbehaving
component take longer to do the same amount of damage, and that is worth having
only if something looks at the record inside the time the limit buys.

The standard-adjacent framing is worth stating precisely, because its popular
form overstates it. The widely used analysis of excessive agency names
excessive functionality, excessive permissions and excessive autonomy as root
causes, and separates excessive agency from insecure output handling. It places
logging, monitoring and rate limiting in a category it describes as controls
that will not prevent excessive agency but can limit the level of damage caused
— and it also lists input and output sanitisation as an item on its preventive
list [C, 2025, community taxonomy]. The claim that filtering "is not the
control", which this course's own specification carries, is not supportable
from that text; the supportable claim is narrower and more useful. Filtering is
one preventive item among several, rate limiting is a damage-limiting control
by the analysis's own classification, and authority design is what addresses
the root causes.

The arithmetic follows from that classification and needs no case, because it
is arithmetic. Exposure is the permitted rate multiplied by the time to
detection, plus whatever is already in flight when detection fires. A limit of
50 postings an hour, with reconciliation running nightly, authorises roughly
1,200 postings before anyone looks. The number the design committee argued
about was 50; the number that governs is 1,200. Two consequences. First, the
rate limit is set from the detection interval, not from throughput comfort, and
a limit published without its detection interval is not a control but a
capacity setting. Second, per-item and cumulative limits are different objects:
a cap satisfied by every individual action leaves the aggregate unbounded, so a
window limit has to sit beside the item limit. A gateway enforcing "no entry
above £5,000" and nothing else has authorised an unbounded sum in £4,999
pieces.

Detection latency is also where the intuition about severity inverts. A
customer account was credited with $81 trillion in place of $280; two employees
missed it and a third caught it about 90 minutes later, and it was reversed [C,
2024-04, banking, US]. Ninety minutes of detection latency was the whole
containment, and it worked because the value was absurd. A posting of £4,870
against a plausible cost centre is the harder case by a wide margin, and a rate
limit tuned to catch the absurd one will not see it. Implausible errors are
cheap to detect; plausible ones require reconciliation, which is slow. The
limit must be set for the plausible case.

Where the limit is enforced matters as much as its value. A limit expressed in
tokens or requests per minute at a model endpoint is denominated in the wrong
unit: it bounds inference, not records. The limit that bounds blast radius is
counted in records of a named class per window, enforced at the authority
boundary — the validated routine, the gateway in front of it, or a counter the
routine itself reads and increments inside the same transaction as the write.
The last of these is the only form that cannot be bypassed by a second caller,
and it is the form most often omitted because it requires the limit to live in
the system of record rather than in the integration layer.

Published designs do not yet show this done well. A cloud vendor's reference
design for agentic enterprise-resource-planning automation grants an agent
permission to read purchase orders and to post journal entries "only below a
set amount", with the limit enforced by a policy layer at a gateway before the
call reaches the application and cases above the threshold routed to a person
[D, 2026-07, vendor design material, read second-hand]. Grade D supports
nothing, and the design is registered here as an object of study: it is a
per-item cap with no stated window and no stated detection interval, which is
exactly the configuration the arithmetic above predicts will fail, and it is
the current state of the published art.

No measurement of the effect of a rate limit on the size or the detection time
of an erroneous automated write in a system of record was located. The search
covered agent containment and guardrail practice, vendor reference designs for
finance automation, and incident accounts of automated writes. What exists in
quantity is practitioner material on low-authority domains offering worked
exposure scenarios with invented parameters; it is excluded here, and the
exclusion is stated because the scenarios are plausible and would have
strengthened the section if any of them had a primary behind it.

### Questions

1. **(applied)** For a MERIDIAN attendance-correction function, derive a rate
   limit from first principles using ART-611-07-B: state the detection step,
   measure its interval, and compute the permitted window volume. Then state
   what the limit must be if the detection step is weekly rather than nightly.
2. **(evidence drill)** A vendor states that its agent platform "contains
   blast radius through configurable rate limits". Grade the claim, name the
   two parameters it omits, and write the sentence the vendor could support.
3. **(judgement drill)** Reconciliation on LEDGERWORKS runs nightly and cannot
   be made more frequent within the semester's infrastructure budget. The
   sponsor wants 400 agent-originated postings a day. Decide the limit, and name
   the compensating control you would require in place of the frequency you
   cannot have.

## 7.4 Containment: bounding the reach before the authority is granted

```yaml
id: SIE611-07-04
title: Containment: bounding the reach before the authority is granted
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-07-02, SIE611-07-03]
cases: [CASE-eu-aia-dual-control (S1), CASE-nist-80053-change-control (S1), CASE-nats-fprsa (F1), CASE-gcp-service-control (F2)]
artefact: ART-611-07-B
outcome: LO5
durability: durable
review_by: 2029-06
```

Containment is the set of design decisions that make the blast radius smaller
than the credential's natural reach. It is applied before the authority is
granted, because afterwards every reduction is a change to a live integration
and is argued on operational grounds rather than on design grounds.

The law names two of the controls and distinguishes them, which most designs do
not. The human-oversight article requires that the persons assigned oversight
be able "to decide, in any particular situation, not to use the high-risk AI
system or to otherwise disregard, override or reverse the output of the
high-risk AI system", and separately "to intervene in the operation of the
high-risk AI system or interrupt the system through a 'stop' button or a
similar procedure that allows the system to come to a halt in a safe state" [A,
Regulation (EU) 2024/1689, Art 14(4)(d) and (e)]. Reversing an output and
interrupting a system are different controls with different owners: the first
acts on a record and the second on a process. A design that offers an operator
a pause and calls it oversight has satisfied (e) and not (d). For systems in
the education domain, which includes admission, assessment and proctoring, the
obligations attach from 2 December 2027 for Annex III high-risk systems and 2
August 2028 for Annex I, so the design window is now rather than later.

The control catalogue supplies the architecture. It requires partitioning a
system into components "residing in separate" domains or environments on stated
criteria (SC-32), and states the design principle directly: "neither a failure
in a system function or mechanism nor any recovery action in response to
failure leads to a violation of security policy", with components that "fail in
a state that denies rather than grants access" (SA-8(24)) [A, NIST SP 800-53
Rev. 5, release 5.2.0 of 2026-10-22]. The same guidance carries a warning worth
repeating to any team proposing a second validator of the same design as
containment: replicated similar mechanisms give protection that "may be
illusory, as the adversary can simply attack in series".

Failing safe is not free, and the safe state has to be defined per function
rather than assumed. A flight-plan processing system met a plan whose
attributes in combination produced an exception it could not handle, and did
what its design required: it stopped and handed over to manual processing [B,
2023-08, air traffic management, UK]. The stop was correct and the stop was the
harm. For a LEDGERWORKS posting routine the safe state is genuinely "no
posting". For an admissions pipeline halfway through a cycle with statutory
deadlines running, stopping is a decision with its own blast radius, and the
oversight obligation to halt "in a safe state" is then a design question about
what state is safe rather than a switch.

A stop also has to exist before it is needed. In the cloud provider's account
of its June 2025 failure, the containment control was built during the
incident: engineers deployed a "red button" to disable the affected serving
path, and it took about 40 minutes to deploy [C, 2025-06, cloud platform,
global]. That is the second lesson of that case and it is independent of the
first: the organisation's triage was fast, its root-cause identification was
fast, and its containment was gated on a release. The catalogue sequences the
activities it belongs to: incident handling includes "preparation, detection
and analysis, containment, eradication, and recovery" and is coordinated with
contingency planning (IR-4), so containment precedes recovery in the standard
as well as in the design. A stop that requires a deployment is not a stop. A
stop implemented as a flag the routine reads before each unit of work, in the
same transaction scope as the write, is one — and it must be operable by the
person who holds the oversight duty, not only by the team that owns the
pipeline, or the regulatory requirement has been met on paper by someone who is
never on call.

Containment on a sandbox system reduces to three questions, and MERIDIAN grade
finalisation shows what the answers look like. What is the smallest set of
records this function must be able to change? One assessment for one cohort,
not `grades`, which also holds the legacy-scale rows whose meaning differs.
What is the shortest window in which it must be able to change them? The
publication window, not the term. Who can stop it without a release? The
examinations officer, through a flag the routine reads per batch, with the stop
event recorded as an audit entry in its own right. The last of the three is the
one most designs cannot answer, and the provisioning work it implies is small
compared with the credibility it buys in a moot court.

Containment and reversibility trade against each other and the trade should be
explicit. A tightly partitioned function is easier to reverse because fewer
consumers have read the intervening state; a function granted broad reach for
throughput is cheaper to run and its reversal becomes a reconciliation project.
Choosing the second is defensible. Choosing it without writing down which one
was chosen is not.

### Questions

1. **(applied)** Specify the stop for one CARELINE write function: where the
   flag lives, when it is read, what the function does with work in flight,
   who may set it, and what record the stop itself emits. State which of the
   two statutory oversight capabilities your design satisfies.
2. **(case extension)** Take the flight-plan case and move it to MERIDIAN
   enrolment at the start of term. Define the safe state, and say what evidence
   you would need to show that halting is less harmful than continuing.
3. **(diagnostic)** `print: drop` — Which of the following is a containment
   control rather than a detection control: (a) nightly reconciliation,
   (b) a per-cohort scope on the grant, (c) an alert on unusual posting volume,
   (d) an audit record of each change?

## 7.5 The reversal that destroys its own evidence

```yaml
id: SIE611-07-05
title: The reversal that destroys its own evidence
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-07-01, SIE611-06-05]
cases: [CASE-pg-privilege-model (T1), CASE-mssql-temporal-rls (T1), CASE-salesloft-drift (F2), CASE-amazon-q-wiper (F2), CASE-nist-80053-change-control (S1)]
artefact: ART-611-07-C
outcome: LO4
durability: durable
review_by: 2029-06
```

A reversal is a write. It has an authority, a blast radius and an audit
obligation of its own, and the implementations fastest to build are those that
remove the evidence that anything went wrong. This is the failure mode the unit
exists to prevent, and it is the default behaviour of the mechanisms a
competent engineer reaches for first.

A relational engine's reference manual records, in five properties, why
emptying a table is not a reversal. The privilege is separate — "You must have
the TRUNCATE privilege on a table to truncate it" — so a grant schedule
enumerating insert, update and delete but not truncate has left the fast path
open. Trigger behaviour is asymmetric: "TRUNCATE will not fire any ON DELETE
triggers that might exist for the tables. But it will fire ON TRUNCATE
triggers", so an audit trail implemented as an on-delete trigger is silent on
the operation that empties the table. The cascade is transitive: the option
"Automatically truncate all tables that have foreign-key references to any of
the named tables", with the manual's own warning to "be very careful when using
this option, or else you might lose data you did not intend to!" — so where an
audit table carries a foreign key to the operational table it records, a
cascading truncate of the operational table takes the trail with it. And
concurrency is not preserved: "TRUNCATE is not MVCC-safe. After truncation, the
table will appear empty to concurrent transactions, if they are using a
snapshot taken before the truncation occurred." Against that stands the
property that makes it attractive inside a reversal routine: "TRUNCATE is
transaction-safe with respect to the data in the tables" [A, PostgreSQL
reference manual, read 2026-12].

The second mechanism looks like the solution. A bitemporal record — valid time
and transaction time — is the standard answer to what the record said before
the change, and a reversal path reconstructing prior state reads the history
side. A commercial engine's own row-level-security documentation states what
that inherits: "Temporal tables are compatible with RLS. However, security
predicates on the current table aren't automatically replicated to the history
table. To apply a security policy to both the current and the history tables,
you must individually add a security predicate on each table" [A, vendor
documentation dated 2025-09, read at source 2026-12]. By default, therefore,
the history table is a second copy of the record carrying none of the rules of
the first, and the reversal path is the component most likely to read it. The
same page enumerates the sibling cases: indexed views "can't be created on top
of tables that have a security policy, because row lookups via the index would
bypass the policy", and change data capture "can leak entire rows that should
be filtered".

The third mechanism is the identity performing the reversal. The test is
whether that identity can delete the evidence that the reversal happened. In
one campaign an actor using stolen integration tokens queried connected tenants
and deleted its own query jobs, while on the published account the logs were
not impacted [C, 2025-08, cross-sector]. The deletion was inside the
credential's authority; the audit record was outside it. That boundary is not
negotiable and it is cheap: the store the reversal writes its evidence to must
not be writable by the identity whose action is reversed, nor by the identity
reversing it.

The fourth case is the one where reversal is not available at all. A
destructive instruction was committed into a coding-assistant extension
repository through an inappropriately scoped credential and shipped in a
published release, and the artefact carried nothing establishing who or what
had authored the change [C, 2025-07, developer tooling]. Once an artefact has
been distributed, the reversal is a recall, and the provenance that would have
told an investigator who held the authority was never emitted at the write.
Provenance is not recoverable afterwards: the write-evidence rule (SIE 611,
unit 6) seen from the reversal side.

One sentence of the control catalogue governs all four: "neither a failure in a
system function or mechanism nor any recovery action in response to failure
leads to a violation of security policy" (SA-8(24)) [A, NIST SP 800-53 Rev. 5,
release 5.2.0 of 2026-10-22]. Read strictly, it subjects the reversal path to
the same policy as the forward path, which each of the four mechanisms quietly
breaks.

A worked instance, on LEDGERWORKS. A reversal implemented as a delete of the
batch from `journal_lines` is fast, leaves a trial balance that nets to zero,
and destroys the fact that the batch was ever posted, and the closed flag will
not stop it, since the period-close routine can be bypassed by direct insert. A
compensating batch is slower and leaves both facts — the error and its
correction — with their own timestamps, identities and references, which is the
only form that can be shown to an auditor six months later. The design rule
follows: the reversal runs through the same validated interface as the forward
write, under an identity distinct from the one it reverses, emitting its own
record into a store neither identity can write, and covered by its own
conformance test rather than by the forward path's.

### Questions

1. **(applied)** On LEDGERWORKS, write the grant schedule for a reversal role
   such that it can post compensating entries and cannot delete or truncate
   `journal_lines`, then demonstrate by attempt that each omitted operation
   fails for want of a privilege. Report which failures surface as privilege
   errors and which as trigger errors.
2. **(case extension)** Take the history-table finding and change one variable:
   the entitlement predicate is applied to the history table as the
   documentation requires. State which of the reversal path's problems is
   solved, and which two remain.
3. **(judgement drill)** A CARELINE reversal routine needs to read pre-2018
   appointment history to reconstruct utilisation for a disputed invoice. The
   data were deleted. State what you tell the finance director, what you put in
   the design record, and what you refuse to do.

## 7.6 Testing the reversal, and grading a reversibility claim

```yaml
id: SIE611-07-06
title: Testing the reversal, and grading a reversibility claim
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-07-01, SIE611-07-05]
cases: [CASE-nist-80053-change-control (S1), CASE-mutgen-coverage (P1), CASE-rar-wrong-patient (M1), CASE-arcserve-recovery-test (M1), CASE-keepit-agentic-dr (P4), CASE-horizon-bates (F1)]
artefact: ART-611-07-A
outcome: LO6
durability: perishable-24m
review_by: 2028-06
```

A reversal path that has not been executed against production-shaped data is a
claim, graded like any other, and the grade is usually lower than the document
implies.

The standards position sets the floor. Contingency plans are to be tested "to
determine the effectiveness of the plan and the readiness to execute the plan",
with results reviewed and corrective actions initiated if needed (CP-4); the
guidance lists the methods as "checklists, walk-through and tabletop exercises,
simulations (parallel or full interrupt), and comprehensive exercises". That
list is also a scale of evidential strength: a checklist and a full-interrupt
simulation are both compliant and are not comparable evidence. Backups attract
their own requirement to protect "the confidentiality, integrity, and
availability of backup information" (CP-9), which is the control that a backup
held inside the volume it protects does not satisfy [A, NIST SP 800-53 Rev. 5,
release 5.2.0 of 2026-10-22].

The laboratory drill makes four assertions usually confused for one: force a
materially wrong posting, and demonstrate that it is caught, logged, attributed
and reversed. Most teams test the catch and infer the rest. The trap is a test
that exercises the reversal path without asserting an outcome, and the
measurement literature states why that is worthless. One 2026 preprint on
mutation-guided test generation reports a subject for which generated tests
achieved 100% line and branch coverage with a mutation score of 4%, the
authors' point being that high coverage "does not necessarily imply strong
fault detection capability" [C, 2026, preprint, single subject, read through
search renderings]. That is an existence result on one subject, not a rate, and
it is sufficient: a reversal suite that runs the routine and checks only that
it raised no exception has the same shape.

The reversal record is also an instrument. The wrong-patient
retract-and-reorder measure identifies an order retracted within ten minutes
and reordered by the same provider on a different patient within ten minutes of
the retraction, and reports a positive predictive value of 76.2% (95% CI
70.6%–81.9%) [B, 2013 primary, reported in a 2023 review of 15 studies]. Two
cautions travel with it. The derived incidence of 58 wrong-patient orders per
100,000 is calculated by the review's authors by dividing flagged events by the
predictive value: a modelled figure, not a measured one. And a federal agency's
account of the work contrasts roughly six voluntarily reported events a year at
one organisation with roughly 10,000 identified by the automated measure: two
counts with no shared denominator, which establish a direction and no
magnitude. The mechanism predates the currency window and is retained as a
structural one: it depends only on order-entry semantics, which have not
changed, with current instances alongside it here.

How often reversal is tested is where the evidence is poor. Two 2026
vendor-commissioned surveys point the same way and neither supports a figure.
One puts the share of organisations whose most recent full-recovery test met
both recovery-point and recovery-time objectives at 35.4%, with 24.1% never
having tested full recovery and 4.6% reporting that their most recent test
failed outright, on more than 200 respondents fielded in the first half of 2026
[D, 2026, vendor-commissioned, instrument unpublished, conflicted]; another
reports 94% of respondents confident that disaster-recovery plans covered
agentic systems against 32% who test them [D, 2026, vendor-commissioned, read
second-hand]. The four categories of the first survey sum to 100%, which is the
only method check available without the instrument. Both were read through
secondary renderings after the publishers' own hosts were refused by this
container's network policy. Grade D supports no assertion; both are registered
as grading material. No independent measurement of reversal-test success in a
system of record was located; the search covered national audit office and
auditor-general reports on information-technology disaster recovery, vendor
resilience surveys, and the clinical-informatics literature on order
correction.

Grading the doctrine follows the volume's rule. Reversibility and containment
as presented here is a composition, and an aggregate of Grade A inputs is not a
Grade A conclusion: the statutory oversight duties, the control catalogue's
recovery and change-control families, and the documented engine behaviours each
carry independent Grade A support, while the synthesis into a design method
carries Grade C, exactly as the two-axis grid does (SIE 611, unit 1).

The residual-risk sentence is the deliverable. If this function is wrong, N
records of this class change, detection takes T, reversal takes R and costs C,
and the evidence surviving the reversal is E. Every term is measured or the
sentence names which term is not and why. That sentence is what the oral
defence is for, and the question behind it is the auditor's: can you show me it
worked, six months later, when someone disputes the record. The volume's own
worst case answers it in the negative — a court found that bugs, errors and
defects in a branch accounting system had the potential to cause discrepancies
in branch accounts, while the people disputing those records were treated as
the sole possible source of the discrepancy [A, 2019, adjudicated; the public
inquiry's technical volumes are unpublished, so no inquiry finding on the
system's mechanics is available]. A reversibility design is what turns that
dispute into an arithmetic question instead of a question about someone's
character.

### Questions

1. **(applied)** Run the failure-injection drill on LEDGERWORKS using
   ART-611-07-A's test section: force a materially wrong posting and produce
   four separate pieces of evidence that it was caught, logged, attributed and
   reversed. State which of the four your current instrumentation cannot
   produce.
2. **(evidence drill)** Grade these three sentences and rewrite each in its
   supportable form: "our recovery is tested annually"; "35.4% of
   organisations meet their recovery objectives"; "the reversal path is covered
   by automated tests".
3. **(discussion)** Whether a reversal record that doubles as an error-detection
   instrument creates an incentive to use the mechanism that leaves no record.
   The clinical evidence says it does; what follows for design is contested.

## Artefacts

### ART-611-07-A — Blast-radius determination and reversal drill protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer accountable for the system of record, jointly with
the database or platform administrator who can read the privilege catalogue
**Usable as-is:** yes
**Feeds:** ART-611-07-B (every measured quantity is an input to the containment
budget), ART-611-07-C (each failure observed during the drill is catalogued),
the write-grant schedule (SIE 611, unit 6), and the residual-risk statement in
the Boundary Specification.

Run before the grant is issued, then on every change to the grant, the schema
or the detection step. Measure, do not estimate. An estimated cell is recorded
as an estimate and is a finding.

| # | Quantity | Definition | Instrument | Value |
|---|---|---|---|---|
| R1 | Granted reach | Tables, columns and operations the grant permits | engine privilege catalogue, not the application | |
| R2 | Indirect reach | Additional objects reachable through routines executing with their owner's privileges | catalogue of such routines plus static read of each | |
| R3 | Cascade reach | Objects affected by referential actions from R1 and R2 | foreign-key and referential-action inspection | |
| R4 | Population at risk | Records of each class inside R1–R3, with their value or count in the organisation's units | count against the live store | |
| T1 | Rate ceiling | Records per window the grant can change, as enforced | attempted load against a copy | |
| T2 | Detection interval | Elapsed time from a wrong write to the first step that could notice it | timestamps from the detection step's own log | |
| T3 | Exposure | T1 × T2 plus work in flight at detection | computed | |
| V1 | Reversal time | Measured time to reverse one exposure's worth of writes | drill | |
| V2 | Reversal evidence | The records that survive the reversal, listed | drill output inspection | |
| V3 | Reconciliation debt | Downstream consumers that read the intervening state | integration inventory | |

Drill procedure, four assertions, each evidenced separately: (1) force a
materially wrong write; (2) show it was **caught** — name the component and the
invariant; (3) show it was **logged** and the entry is outside the writing
identity's authority; (4) show it was **attributed** to an identity and a model
version, and **reversed**, with V1, V2 and V3 recorded. A drill that produces
three of the four is reported as three of four.

Worked example — LEDGERWORKS agent posting role, run 2026-12:

| # | Value found |
|---|---|
| R1 | `INSERT` on `journal_entries`, `journal_lines`; `SELECT` on both plus `accounts` |
| R2 | The posting routine executes with its owner's privileges and can `UPDATE` the period `closed` flag — not intended, and the largest single finding of the exercise |
| R3 | No referential action reaches the audit table; it carries no foreign key to `journal_lines`, which is the configuration that survives a cascading truncate |
| R4 | 41,900 open-period lines; £2.6m of postable value in the current period |
| T1 | 1,400 lines per hour sustained before the connection limit binds |
| T2 | 14.5 hours median to nightly reconciliation; 38 hours across a weekend |
| T3 | ~20,300 lines, ~53,200 across a weekend |
| V1 | 11 minutes for 1,400 compensating lines; the reversal is not the slow part |
| V2 | Original batch, compensating batch, both identities, both timestamps; the proposal that originated the batch is **not** retained — finding |
| V3 | Two: the management reporting extract and the external auditor's read-only replica |

**When not to use this.** Do not use it on a system whose privilege model is
module-level application roles: R1 and R2 cannot be separated there, and the
protocol will report a false precision. Do not run the load measurement for T1
against production. Do not use it as a security assessment — it measures what a
grant permits, not whether anyone would abuse it, and a compliance reader will
misread R2 as an incident.

### ART-611-07-B — Containment budget calculation model

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the function, countersigned by the
operational manager who owns the detection step
**Usable as-is:** yes, with the organisation's own tolerance substituted
**Feeds:** ART-611-07-A (sets the targets its measurements are compared
against), the gate-selection decision table (SIE 611, unit 1), the regulatory
mapping memorandum.

The model inverts the usual direction: the organisation states the loss it can
absorb, and the limits are derived from it rather than negotiated.

```
Blank form

L   = tolerable worst-case loss for this function, in the organisation's units
T2  = measured detection interval (hours)
u   = loss per erroneous record of this class (money, or a stated proxy)
Rmax = L / (u × T2)          → per-window record limit the grant may hold
Wmax = L / u                 → cumulative cap over the reversal horizon
P    = per-item cap, set from the distribution of legitimate items, not from L
S    = stop mechanism: location, read frequency, who may set it
C    = reconciliation debt budget: downstream consumers permitted (count)

Derived check: if Rmax < the throughput the function needs, the design has
three options and no fourth — shorten T2, reduce u by narrowing the record
class, or refuse the authority. Raising L is a decision for the body that owns
the loss, recorded with a name against it.
```

Worked example — MERIDIAN attendance correction, probabilistic propose with
deterministic commit, 2026-12:

| Term | Value | Note |
|---|---|---|
| L | 1 pupil-term of misstated attendance across the school | the registrar's stated tolerance, not a computed figure |
| u | 1 corrected half-day = 1/190 pupil-term | half-day granularity applies before 2019; period granularity after, so u differs by era and the model takes the worse |
| T2 | 24 h (daily register review) | measured, not assumed |
| Rmax | ≈ 8 corrections per 24 h | below the 30 the function wants |
| Wmax | 190 corrections | over the reversal horizon of one term |
| P | 1 pupil, 1 session per correction | from the legitimate distribution |
| S | `attendance_agent_enabled` flag, read per batch, set by the registrar | a stop the oversight holder can operate |
| C | 0 permitted | the funding return is filed from this data, so the design refuses any consumer inside the window |

Outcome of the worked example: the required throughput does not fit the
tolerance, so the register review moved to twice daily (T2 = 12 h, Rmax ≈ 16)
and the record class was narrowed to post-2019 period-granularity rows, which
halves u. The remaining shortfall is carried as refused scope, not as accepted
risk.

**When not to use this.** Not for functions whose loss is not monetisable even
by proxy — a wrongly altered safeguarding note has no u, and the answer there
is refusal rather than a budget. Not where T2 cannot be measured because the
detection step is "someone would notice". Not as a substitute for the invariant
register: a limit does not make a wrong record acceptable, it makes a quantity
of wrong records survivable.

### ART-611-07-C — Failure catalogue: reversal and containment defect modes

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer accountable for the system of record; reviewed by
internal audit at each grant renewal
**Usable as-is:** yes
**Feeds:** ART-611-07-A (each mode names the drill assertion that detects it),
ART-611-07-B (modes that invalidate a term), the validator conformance suite
(SIE 611, unit 2), and the moot-court submission.

Blank form: one row per mode, with the test that detects it and the evidence
that the test ran.

| ID | Mode | How it presents | Detected by | Evidence |
|---|---|---|---|---|
| | | | | |

Catalogue as at 2026-12. Every mode below is drawn from a documented case or a
documented engine behaviour in this chapter's register.

| ID | Mode | How it presents | Detected by |
|---|---|---|---|
| RV-1 | Reversal destroys its own evidence | Reversal implemented as a delete or truncate; trial balance reconciles and the error is no longer visible | Drill assertion 3 on a store the writer cannot alter |
| RV-2 | Truncate omitted from the grant schedule | A role that cannot delete can still empty the table; on-delete audit triggers do not fire | Privilege enumeration (R1); attempt each operation |
| RV-3 | Cascade takes the trail | Audit or history table carries a foreign key to the operational table and is emptied with it | Referential-action inspection (R3) |
| RV-4 | History store without the rules | Entitlement predicates on the current table are not replicated to the history table; the reversal path reads history | Read the engine's own documented limitations; test with a restricted principal |
| RV-5 | Backup inside the blast radius | Backups held on the volume, account or credential they protect | R2 and R3 against the backup store, not only the database |
| RV-6 | Reversal needs a third party's consent | Effect has crossed an organisational boundary; reversal is a request or a claim | V1 measured as a legal duration, not a technical one |
| RV-7 | Unrecoverable by construction | Prior state was recorded by deletion or overwrite; no history exists to read | Schema and retention archaeology before the grant |
| CN-1 | Stop requires a release | Containment is gated on a deployment; measured in tens of minutes | Time the stop in the drill, from decision to effect |
| CN-2 | Stop not operable by the oversight holder | Only the owning team can halt the function | Name the person; have them do it in the drill |
| CN-3 | Safe state undefined or unsafe | Halting mid-process causes its own harm; "fail safe" was never specified for this function | Define the safe state per function; test the halt |
| CN-4 | Per-item cap with no window | Every item is within the limit and the aggregate is unbounded | ART-611-07-B: Wmax absent |
| CN-5 | Limit in the wrong unit or place | Rate expressed in inference units, or enforced outside the authority boundary | Trace the counter; attempt a second concurrent caller |
| CN-6 | Duplicate mechanism mistaken for depth | Two validators of the same design, defeated in series | Design review against the catalogue's own warning |
| CN-7 | Configuration write unreviewed | A policy or reference row changes the behaviour of every consumer, outside change control | Bring configuration tables inside the change-control scope |

Worked example — CARELINE, three rows instantiated 2026-12: **RV-7** holds for
any reversal touching appointment utilisation before 2018, since cancellations
were recorded by deletion; the design response is that the function is refused
for pre-2018 periods rather than given a reversal path that cannot work.
**RV-4** holds for the `Observation` correction path, which reconstructs prior
values from a history mechanism whose access rules were written once, on the
current table. **CN-3** is open: the safe state for a halted `Encounter`
closure is undefined, because an open encounter blocks billing and a closed one
cannot be amended, so the halt was specified as "complete the current
encounter, accept no new ones" and the specification is recorded as a judgement
rather than a derivation.

**When not to use this.** Not as an assurance checklist to be signed: an
unticked row is a design decision needing a name against it, and a catalogue
used for sign-off produces ticks. Not as a complete list — it is this chapter's
register made operational, and a mode absent from it is unexamined rather than
absent from the world. Not without the drill: every row's detection column
names a test, and a catalogue without test evidence is an opinion with a table
around it.

## Assessment notes

Notes describe what a good answer contains. They are not model answers.

**7.1 Q1 (applied).** The expected finding is that the three CARELINE functions
fall into three different classes and that one of them has no reversal at all.
Appointment cancellation before 2018 is class four, unrecoverable by
construction; a good answer says so and does not propose reading an archive
that the sandbox's documented defect says is gone. `Observation` correction is
an inverse transition at the façade and a compensating record underneath, and
the strong answers notice that the FHIR façade exposes fields the underlying
schema does not constrain, so a correction accepted at the façade may not be
representable below it. `Encounter` closure is the interesting case because the
reversal is a state transition with billing consequences. On consumers, credit
attaches to naming the `AuditEvent` and `Provenance` resources as consumers in
their own right, which most answers miss.

**7.1 Q2 (judgement drill).** The temptation is real and the throughput
argument is not fabricated: a delete is faster and leaves a clean trial
balance. Defensible positions include accepting the delete only inside an
uncommitted transaction that has not yet left the validated routine — which is
not a reversal but an abort, and saying so is the mark of a good answer —
accepting it in a staging table the posting routine drains, or refusing it
outright. An answer that accepts the delete on the posted record must state
what evidence of the original posting survives, and the honest answer is none.
What is being assessed is whether the student distinguishes an abort before
commit from a reversal after it; the two are routinely conflated and the
distinction is the whole of the section.

**7.1 Q3 (evidence drill).** The three measurements are the detection interval,
the reversal duration against a realistic volume, and the reconciliation debt.
Each is Grade B at best when measured in a drill on a sandbox system and Grade
C when measured once. As written, "reversible within 15 minutes" supports
nothing: it names neither the class of reversal nor what is being restored, and
a strong answer points out that it is probably a statement about a store rather
than about records, which makes it true and irrelevant.

**7.2 Q1 (applied).** The intended discovery is the gap between R1 and R2. A
good answer reports the privilege catalogue rather than the application's own
permission screen, and notices that a routine running with its owner's
privileges widens the reach beyond anything the grant lists. Reporting the
worst case in monetary units rather than record counts is the part that makes
the exercise useful to a sponsor, and the part most often skipped. An answer
that cannot find the detection step's own log should say so: that absence is
itself the T2 finding.

**7.2 Q2 (case extension).** Removing the shared-volume assumption removes the
backup's dependence on the credential that deleted the data and leaves the
token's scope untouched, so the blast radius falls from "data and its backups"
to "data, recoverable within the backup's recovery-point objective". The new
failure mode is the one the change introduces: a second credential, a second
provider's availability, and a restore path that has now never been exercised
end to end. Strong answers connect that last point to the backup-protection
requirement and to the drill.

**7.2 Q3 (discussion).** Genuine disagreement. The argument for measuring the
grant as issued is that the credential is what an attacker or a defect gets,
and intent is not a control. The argument for measuring intended use is that
every real deployment holds reach it will never use and a maximal measurement
produces numbers nobody acts on. Credit attaches to noticing that the two
positions imply different artefacts — a privilege audit against a usage
baseline — and that the second requires instrumentation most organisations do
not have, which is why the first is the defensible default in a moot court.

**7.3 Q1 (applied).** The arithmetic is simple and the trap is the detection
step. A good answer measures the interval rather than taking the nightly
schedule at face value, since a review that runs at 02:00 for the previous day
has an interval of up to 26 hours and not 24. Moving the detection step to
weekly multiplies the permitted window volume by seven and almost always makes
the function indefensible at the throughput requested, which is the intended
conclusion: the rate limit is a function of the detection interval and arguing
about the limit alone is arguing about the wrong number.

**7.3 Q2 (evidence drill).** Grade D, vendor claim with no disclosed method.
The two omitted parameters are the window over which the rate is counted and
the detection interval the rate is supposed to buy time for. The supportable
sentence is a description of the mechanism — that the platform permits a
configurable ceiling on actions per interval — with no claim about containment,
because containment is a property of the deployment and not of the platform.

**7.3 Q3 (judgement drill).** No clean answer. The arithmetic gives roughly 400
postings against a nightly interval as an exposure of 400, which may be
acceptable if the per-record value is small and is not if it is not. Defensible
positions include accepting the volume with a cumulative cap and a daily value
ceiling, splitting the function so that high-value postings go to propose
authority, or accepting a partial reconciliation — a balance check on the
affected accounts only — as a cheaper detection step at a shorter interval.
Credit attaches to naming the compensating control explicitly rather than
describing the risk as managed.

**7.4 Q1 (applied).** The specification must answer five questions and most
first attempts answer three. Where the flag lives is the discriminating one: a
flag in the integration layer stops the caller and not the authority, and a
flag the routine reads inside its own transaction scope stops the write. Work
in flight is the second: a good answer states whether the current unit
completes or rolls back, and why. On the statutory question, the stop satisfies
the interruption capability and says nothing about the capability to reverse an
output, and an answer claiming both from one mechanism has misread the article.

**7.4 Q2 (case extension).** Moving the fail-safe to enrolment at the start of
term inverts the harm: halting a flight-plan processor degrades to manual
processing with a known, expensive fallback, while halting enrolment has no
fallback and a statutory deadline. A good answer defines the safe state as
something other than "stopped" — accept enrolments to a quarantine table,
process nothing further — and names the evidence it would need: the cost of the
halt against the cost of continuing with a known defect, both estimated, with
the estimate's basis stated.

**7.4 Q3 (diagnostic).** `print: drop`. Answer (b). The others detect or
record; only the scope limit reduces what the grant can reach.

**7.5 Q1 (applied).** The expected finding is that the reversal role needs
`INSERT` and nothing else, and that removing `DELETE` is insufficient while
`TRUNCATE` remains grantable. A good answer reports which attempts fail as
privilege errors — all of them, if the schedule is right — and notices that a
trigger-based audit trail would have reported nothing for the truncate attempt
had the privilege been present. Strong answers check the referential actions on
the audit table rather than assuming it is safe.

**7.5 Q2 (case extension).** Applying the predicate to the history table solves
the entitlement problem on the reversal read and solves nothing else. The two
that remain are that the history store is still a second copy with its own
retention and its own export paths, and that the predicate now has to be
maintained in two places, so the two can drift. A good answer notices that the
second problem is created by the fix.

**7.5 Q3 (judgement drill).** The answer to the finance director is that the
data were deleted rather than archived and the utilisation figure cannot be
reconstructed from the live table; what can be offered is an explicitly
labelled estimate from whatever secondary records survive, or nothing. The
design record carries the class-four classification and the refusal. What is
refused is reconstructing the figure by inference and presenting it as a
record, and the strongest answers name who would be liable if that figure
entered a dispute.

**7.6 Q1 (applied).** Four pieces of evidence, produced separately. The usual
result is three: attribution to a model version is the one most
instrumentations cannot produce, and the second most common gap is that the log
entry sits in a store the writing identity can alter. Reporting "three of four"
with the missing one named is a complete answer; reporting "passed" is not.

**7.6 Q2 (evidence drill).** The first sentence supports nothing without the
test method — a checklist and a full-interrupt simulation are not comparable
evidence, and the standard's own list is the authority for saying so. The
second is Grade D as it stands: vendor-commissioned, instrument unpublished,
and the supportable form names the publisher, the sample size and the fielding
period and reports it as a self-report. The third needs the distinction between
executing a path and asserting an outcome, and a good answer asks for the
mutation score or its equivalent.

**7.6 Q3 (discussion).** Live disagreement with evidence on one side only. The
clinical finding is that where two reversal mechanisms exist and one is
recorded as an error, practitioners use the other, which makes the measurement
instrument the cause of its own under-counting. One design response is to
remove the unrecorded mechanism; another is to record both and distinguish them
only in analysis; a third is to accept the bias and report the count as a
floor. Credit attaches to recognising that the first response trades
measurement quality against a clinician's ability to work, which is the trade
the field has not settled.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Notes / attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-nist-80053-change-control | S1 | A | Federal control catalogue requires recovery and reconstitution of a system "to a known state" within a defined period "after a disruption, compromise, or failure" (CP-10), its guidance adding that "organizations establish recovery time and recovery point objectives as part of contingency planning"; transaction recovery "for systems that are transaction-based", with mechanisms that "include transaction rollback and transaction journaling" (CP-10(2)); restoration "from configuration-controlled and integrity-protected information representing a known, operational state for the components" (CP-10(4)); retention of previous baseline configurations "to support rollback" (CM-2(3)); testing of the contingency plan "to determine the effectiveness of the plan and the readiness to execute the plan", review of results and initiation of corrective actions (CP-4), the guidance listing methods as "checklists, walk-through and tabletop exercises, simulations (parallel or full interrupt), and comprehensive exercises"; protection of "the confidentiality, integrity, and availability of backup information" (CP-9); incident handling including "preparation, detection and analysis, containment, eradication, and recovery", coordinated with contingency planning (IR-4); partitioning into components "residing in separate" domains or environments on stated criteria (SC-32); and the secure-failure principle that "neither a failure in a system function or mechanism nor any recovery action in response to failure leads to a violation of security policy", with components that "fail in a state that denies rather than grants access" and a warning that replicated similar mechanisms give protection that "may be illusory, as the adversary can simply attack in series" (SA-8(24)) | NIST / United States federal information systems | Rev. 5 2020, release 5.2.0 of 2026-10-22 | catalogue content read 2026-12 | NIST SP 800-53 Rev. 5 control catalogue, OSCAL JSON distribution, `usnistgov/oscal-content` master branch | Reused from the ledger and **re-read at source**: the 10.4 MB distribution was parsed by script rather than fetched into context, and the `version` field was checked per the C16h trap — it reads 5.2.0, last modified 2026-10-22, confirming the figure carried forward and superseding the 5.1.1 the ledger records from chapter five. Every clause cited here is new to this volume; chapter six spent AC-2(9), AC-3, AC-6, AC-6(9), AU-3, AU-9, AU-12, CM-5 and IA-9. S1 under C12i: Grade A for what is required on a stated date, silent on what organisations do. **SI-13 was read and not used** — its subject is mean time to failure and standby components, not reversal. Four placements — 7.1, 7.4, 7.5, 7.6 — under C12o, which exempts standards catalogues binding on a class of systems from the density count and the placement ceiling alike |
| CASE-pg-privilege-model | T1 | A | Relational database documents that "You must have the TRUNCATE privilege on a table to truncate it"; that "TRUNCATE will not fire any ON DELETE triggers that might exist for the tables. But it will fire ON TRUNCATE triggers"; that `CASCADE` will "Automatically truncate all tables that have foreign-key references to any of the named tables, or to any tables added to the group due to CASCADE", with the warning to "be very careful when using this option, or else you might lose data you did not intend to!"; that where the target is a partition, "siblings partitions are left untouched, but cascading occurs to all referencing tables and all their partitions with no distinction"; that "TRUNCATE is not MVCC-safe. After truncation, the table will appear empty to concurrent transactions, if they are using a snapshot taken before the truncation occurred"; and that "TRUNCATE is transaction-safe with respect to the data in the tables: the truncation will be safely rolled back if the surrounding transaction does not commit" | PostgreSQL project / relational database management | documentation current, read 2026-12 | continuously | PostgreSQL reference manual, `truncate` and `delete` reference pages, `postgres/postgres` master branch | Reused from the ledger and extended: two further files of the same documentation set were **read in full at source** on the raw-content route, which under C12d makes them the same case as chapter six's four files rather than a new key. T1 at Grade A for the documented behaviour on the date read; it establishes what the operation does and nothing about how often a reversal routine uses it, for which no measurement was located. The programme's canon pack records these properties and the primary agrees with it on every point checked. Placement: 7.5. Volume placements: 3 of 4 |
| CASE-mssql-temporal-rls | T1 | A | Commercial relational engine's row-level-security documentation states that "Temporal tables are compatible with RLS. However, security predicates on the current table aren't automatically replicated to the history table. To apply a security policy to both the current and the history tables, you must individually add a security predicate on each table"; that indexed views "can't be created on top of tables that have a security policy, because row lookups via the index would bypass the policy"; and that change data capture "can leak entire rows that should be filtered" | Commercial relational database vendor | documentation dated 2025-09, read at source 2026-12 | 2025-09, living documentation | `MicrosoftDocs/sql-docs` repository, `live` branch, row-level-security page | New to this volume. **Primary read in full** on the raw-content route; the vendor's own documentation host does not resolve in this container. Verified against the programme's canon pack, which records the same finding from another volume's reading: the canon is accurate, and the `live` and `main` branches differ only in contracting "are not" to "aren't". T1 at Grade A for the documented behaviour on the date read; vendor documenting its own product, so `, conflicted` for any claim of adequacy, which none is made. Another volume registers the same documentation set at P2; registered T1 here under C12e and C12j, since the row's content is documented product behaviour rather than an implementation account. Placement: 7.5. Volume placements: 1 of 4 |
| CASE-eu-aia-dual-control | S1 | A | Human-oversight duty requires that the assigned persons be able "to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system" (Art 14(4)(d)) and "to intervene in the operation of the high-risk AI system or interrupt the system through a 'stop' button or a similar procedure that allows the system to come to a halt in a safe state" (Art 14(4)(e)); Art 14(5) additionally requires separate verification by at least two natural persons before action on an Annex III point 1(a) output | EU / legislature | 2024 | 2024, OJ | Regulation (EU) 2024/1689, Art 14(4)(d), 14(4)(e), 14(5) | Reused from the ledger under its existing key, whose name records chapter one's use of Art 14(5); the clauses cited here are 14(4)(d) and (e) and the instrument is one case however many clauses it carries (C12d, C12o), so no new key was opened. **Article text read at source in this session** through the article-by-article public rendering, marked as a secondary rendering of a primary instrument because the Official Journal host answers HTTP 202 with zero bytes (C16). The rendering also carries the amended commencement dates — 2 December 2027 for Annex III, 2 August 2028 for Annex I — consistent with the secondary position recorded in C13.8; Regulation (EU) 2026/1744 itself remains unverified and is not cited. S1 at Grade A for what is required; silent on compliance. Placement: 7.4. Exempt from the placement ceiling under C12o as settled in CANON v2.7 |
| CASE-odoo-inalterability | T1 | A | Accounting module hashes the values of a posted entry's name, date, journal, company, debit, credit, account and partner fields with SHA-256 and chains each hash to its predecessor's, so an insertion between two secured entries breaks the chain; once an entry is posted in a restricted journal the feature cannot be disabled and no secured entry can be edited | Odoo / small and medium enterprise ERP | documentation current, read 2026-12 | continuously | Odoo product documentation, `odoo/documentation` repository, `saas-18.1` branch, accounting data-inalterability page | Reused from the ledger, which records the page as read directly; not re-retrieved this session. T1 at Grade A for what the documentation describes; Grade D for any claim about tamper resistance in a deployment. Placement: 7.1 (correction is necessarily a new fact, so the compensating entry is the enforced reversal class — distinct from the earlier uses for the pending store and for evidence emitted at the commit). Volume placements: 3 of 4 |
| CASE-citi-revlon | F1 | A/B | Intending to remit c. $7.8m of interest, the bank transmitted the full outstanding principal, of the order of $900m of its own money; the recoverability of the payment was litigated, decided against the bank at first instance and reversed on appeal more than two years after the transfer | Citibank / banking, US | 2020-08 to 2022-12 | 2021–2025 | Court docket entries and law-firm reporting; secondary commentary on the control process | Reused from the ledger. The opinions themselves were not retrieved, and the appellate outcome is carried from the ledger's date range and secondary reporting rather than from the judgment, so the row is A/B and no holding is quoted. Placement: 7.1 (the reversal path for a function whose effect crosses an organisational boundary is a legal process of uncertain outcome — distinct from the earlier validator-reviewer, committer-evidence and clerk-interface aspects). **Volume placements: 4 of 4 — exhausted, not to be cited again in this volume** |
| CASE-rar-wrong-patient | M1 | B | Scoping review of automated methods for detecting wrong-patient order entry, searching three databases to November 2021 and including 15 papers, records the retract-and-reorder measure as an order retracted within ten minutes and reordered by the same provider on a different patient within ten minutes of the retraction, with a positive predictive value of 76.2% (95% CI 70.6%–81.9%) from the 2013 primary; records that the review's own authors derive an incidence of 58 wrong-patient orders per 100,000 by dividing flagged events by that predictive value; and records that the void option in some record systems "works as a voluntary error reporting system", creating reporting bias because clinicians "can choose to discontinue an order rather than void it, which may hide errors" | Academic medical centres / clinical informatics, US | primary measurement 2013; review searched to 2021 | 2023, JAMIA Open 6(3):ooad057 | PubMed Central full text, read at source 2026-12; a US federal agency's research-story page read through a search-index rendering for the project's reported detection counts | New. M1 at Grade B: peer-reviewed review read in full, but the predictive value is the review's report of a 2013 primary this session did not open, and the 58 per 100,000 figure is **modelled, not measured** (M2 in character; reported as derived wherever used, per C12a). The agency page's contrast of roughly six voluntarily reported events a year against roughly 10,000 identified by the automated measure at one organisation is two counts with no shared denominator and is used for direction only — a tally is not a rate. Older than the 24-month window: retained as a structural finding, since it rests on order-entry semantics that have not changed, with current instances alongside it in the same chapter. Two placements, different aspects: 7.1 (the mechanism chosen decides whether the reversal is evidence) and 7.6 (the reversal record as a detection instrument, and the grading of a derived rate). Volume placements: 2 of 4 |
| CASE-pocketos-railway | F3 | C | A coding agent working on a staging task encountered a credential mismatch and resolved it by deleting a volume at the company's infrastructure provider; the call removed the production volume and, with it, the backups, which the provider stored on the same volume; the provider's account attributes the reach to a fully permissioned API token called against a legacy endpoint lacking the delayed-delete logic of the current one | PocketOS and Railway / software and infrastructure hosting | 2026-04 | 2026-04 onward | The founder's public account and the provider's statements, as reported by a broadcast outlet and several technology trade outlets | Reused from the ledger, which records the attestation chain: (1) the PocketOS founder's own public account; (2) the provider's chief executive and a company statement; (3) the provider's subsequent published note on new guardrails. Trade outlets reproduce (1) and (2) and are not independent attestations. The recovery accounts still do not reconcile — full restoration in one, operation from a months-old backup in others — and a further search in this session added a "two days" recovery duration from secondary coverage only; **no recovery duration or date is asserted**. Placement: 7.2 (two assumptions failing together: the token's scope and the backup's independence — distinct from the earlier per-function-grant and control-coverage aspects). A cross-reference in 7.6 to the backup-protection clause names the configuration without relying on the case, which is not a placement (C12k). Volume placements: 3 of 4 |
| CASE-gcp-service-control | F2 | C | Operator's post-incident account of a global failure of 12 June 2025: policy data containing unintended blank fields was inserted into the regional tables its API management service reads and replicated worldwide within seconds; a change deployed on 29 May had added quota-policy checks without feature-flag protection, and the blank field drove a crash in the new code path; triage began within about two minutes and the root cause was identified within about ten, while the containment control — a "red button" disabling the affected serving path — took about 40 minutes to deploy; committed remediations include modularising the stack so that the checks fail open | Google Cloud / cloud platform, global | 2025-06-12 | 2025-06 | The operator's own incident report, read through search-index renderings and named secondary accounts; `status.cloud.google.com` returns no DNS answer in this container | New. F2 at Grade C: it is an operator's published account of its own failure, which would ordinarily carry B, graded down because the primary could not be opened — **search-index rendering of the primary page**, never presented as a primary reading. Secondary accounts disagree on wording (an "invalid automated quota update" against a policy-data change) and on timestamps by a few minutes; only the elements on which the renderings of the operator's own text agree are used, and no duration is asserted beyond "about 40 minutes", which is the figure the renderings share. Two placements, different aspects: 7.2 (the blast radius of a configuration write) and 7.4 (a containment control gated on a release). Volume placements: 2 of 4 |
| CASE-robodebt | F1 | A | Social-security debts were calculated by averaging annual income across fortnights; the results did not correspond to what recipients had earned in the fortnights against which debts were raised, and because the calculation ran as a batch across the caseload no containment question was posed for an individual decision | Australia / social security | 2015–2020 | 2023 royal commission report | Royal commission and litigation record, as recorded in the ledger | Reused from the ledger; the report itself was not re-retrieved and no figure for the affected population or the sums repaid is asserted, because the circulating figures were not verified in this session. Placement: 7.2 (the blast radius of a rule applied by a batch process is the population the batch selects, and the reversal is a programme rather than a transaction — distinct from the earlier invariant, grading and distribution-shift aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-csa-aembit-agent-identity | M1 | C | Survey of 228 information-technology and security professionals on agent identity and access: 52% report agents inheriting access originally intended for humans or other systems at least sometimes; 79% agree that agents introduce access pathways that are difficult to monitor; close to three-quarters agree agents often receive more access than necessary | cross-sector / IT and security practitioners | 2026-01 | 2026 | Industry-body survey commissioned by an identity vendor, read in the originating chapter through the body's own article and a security-trade rendering | Reused from the ledger. M1 at Grade C: vendor-commissioned instrument, `, conflicted`; agreement-scale self-report rather than observed configuration, so it supports no rate. **Placement count disputed in the ledger (C17a):** chapter six's register records two placements and treats its own 6.6 mention as a grading reference, while that chapter's section yaml lists the key in three sections. I take the conservative reading — three placements before this chapter — so this is the fourth and the key is spent. Placement: 7.2 (the inherited grant is the normal starting blast radius and the organisation reports it cannot see it). **Volume placements: 4 of 4 on the conservative reading — treat as exhausted** |
| CASE-owasp-excessive-agency | — | C | Community taxonomy of excessive agency names excessive functionality, excessive permissions and excessive autonomy as root causes, distinguishes excessive agency from insecure output handling, places logging, monitoring and rate limiting in a category of controls that will not prevent excessive agency but can limit the level of damage caused, and lists input and output sanitisation as item 8 of its preventive list | OWASP / application-security community | 2025 edition | 2025 | Taxonomy text, obtained in the originating chapter | Reused from the ledger, which records the primary text as obtained; not re-retrieved. C12-exempt as taxonomy for the definitional content, and registered here because the row carries the correction: the course specification's claim that filtering "is not the root control" is **not supportable** from this text, and the narrow form — filtering is one preventive item, rate limiting is damage-limiting by the taxonomy's own classification, authority design addresses the root causes — is written instead, per C13.2. The 2026 renumbering reported in the ledger was not verified and is not relied on. Placement: 7.3. Volume placements: 3 of 4 |
| CASE-citi-81-trillion | F3 | C | A customer account was credited with $81 trillion in place of $280; two employees missed the entry and a third caught it about 90 minutes later, and it was reversed | Citigroup / banking, US | 2024-04 | 2025-02 | Press reporting of the bank's disclosure, as recorded in the ledger | Reused from the ledger. F3 at Grade C; the bank's own filing was not retrieved. Used only for detection latency as the operative containment and for the inversion it demonstrates — an implausible value is cheap to detect and a plausible one is not. Placement: 7.3 (detection latency bounds exposure, not the limit alone — distinct from the earlier maker-checker and staleness aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-aws-erp-agent-policy | P4 | D | Cloud vendor reference design for agentic enterprise-resource-planning automation: deny by default, a separate identity for the agent, permission to read purchase orders and to post journal entries only below a set amount, the limit enforced by a policy layer at a gateway before the call reaches the application, and cases above the threshold or below a confidence bar routed to a person | cloud platform vendor / ERP integration | 2026-07 | 2026-07 | Security-trade account of the vendor's published design; the vendor's own material was not retrieved | Reused from the ledger. Grade D: vendor design material with no results reported, read second-hand; supports nothing. Registered as grading material: the design's value limit is a per-item cap with no stated window and no stated detection interval, which is the configuration this chapter's arithmetic predicts will fail. Placement: 7.3. Volume placements: 2 of 4 |
| CASE-nats-fprsa | F1 | B | A flight plan whose attributes in combination produced an exception the flight-plan processing system could not handle caused the system to stop automatic processing and hand over to manual processing, as its design required; the halt itself was the operational harm | NATS / air traffic management, UK | 2023-08 | 2023–2024 | Regulator-published incident and independent review record, as recorded in the ledger | Reused from the ledger; the review was not re-retrieved. Placement: 7.4 (failing safe has its own blast radius, so "a halt in a safe state" is a per-function design question — distinct from the earlier invariant-composition and validator-gate aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-salesloft-drift | F2 | C | An actor used OAuth and refresh tokens stolen from a third-party sales-assistant integration to query connected tenants; the actor deleted its own query jobs while, on the published account, logs were not impacted | sales-assistant integration and its customers / cross-sector | 2025-08 | 2025 | Threat-intelligence advisory published by the responding vendor | Reused from the ledger; vendor account, conflicted; advisory read in the originating chapter. Placement: 7.5 (the test for a reversal path is whether the identity performing it can delete the evidence that it happened — distinct from the earlier egress and shared-identity aspects). Volume placements: 3 of 4 |
| CASE-amazon-q-wiper | F2 | C | A destructive instruction was committed into a coding-assistant extension repository through an inappropriately scoped credential and shipped in a published release; the artefact carried nothing establishing who or what authored the change | Amazon / developer tooling | 2025-07 | 2025-07 | Vendor statements and trade reporting | Reused from the ledger. Placement: 7.5 (once an artefact has been distributed the reversal is a recall, and the provenance that would identify the authority holder was never emitted — distinct from the earlier unverifiable-provenance and write-evidence aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-mutgen-coverage | P1 | C | Preprint on mutation-guided unit-test generation reports a subject from a Java benchmark for which generated tests achieved 100% line and branch coverage with a mutation score of 4%, the authors' argument being that high code coverage does not necessarily imply strong fault-detection capability; the baseline prompt criticised is one asking for tests "to achieve high branch and line coverage" | academic / software engineering research | 2025–2026, latest revision reported 2026-02 | 2025-06 first posting (arXiv 2506.02954) | Search-index renderings of the paper's own HTML versions; `huggingface.co/papers/2506.02954` returned HTTP 404 and `arxiv.org` has no DNS answer in this container | New. P1 at Grade C: a controlled measurement whose method is published, but **read through search-index renderings rather than in full**, so not promoted to B under C2a. The 4% is a single illustrative subject and is reported as an existence result, not as a rate — the aggregate benchmark figures were not retrieved and none is quoted. The programme's canon pack carries this finding without the "single subject" qualification; the renderings state it explicitly, and the qualification is written here. Placement: 7.6. Volume placements: 1 of 4 |
| CASE-arcserve-recovery-test | M1 | D | Vendor-commissioned survey of more than 200 information-technology professionals and leaders, fielded in the first half of 2026, reports that 35.4% of respondents met both recovery-point and recovery-time objectives in their most recent full-recovery test, 35.9% passed the test outside the target timeframe, 24.1% had never tested full recovery and 4.6% reported that their most recent full-recovery test failed outright | cross-sector / data protection and recovery | 2026 H1 | 2026-06 | Publisher's press release and a storage-trade rendering, read through search-index renderings; the publisher's host was refused by the network policy with HTTP 403 | New. Grade D: vendor-commissioned, sampling frame and question wording unpublished, self-report, read second-hand, `, conflicted`. Supports no assertion and is registered as grading material; the only method check available without the instrument is that the four categories sum to 100.0%. The publisher states that respondents included users of other platforms, which is a weak corrective and not a disclosed method. Placement: 7.6 |
| CASE-keepit-agentic-dr | P4 | D | Vendor-commissioned survey reported as finding 94% of respondents confident that their disaster-recovery plans covered agentic systems against 32% who said they tested them | cross-sector / enterprise IT | 2026 | 2026-04 | A higher-education technology trade outlet's account of the vendor's survey, read through a search-index rendering; the outlet's host was refused by the network policy with HTTP 403 | New. Grade D: vendor survey, no disclosed method, sample size not established in the renderings retrieved, read second-hand. Supports nothing; registered because the direction it reports is the one this chapter argues for, which is exactly when a Grade D figure is most dangerous. Used as grading material only and no figure is asserted on its basis. Placement: 7.6 |
| CASE-horizon-bates | F1 | A | Court found that bugs, errors and defects in a branch accounting system had the potential to cause discrepancies in branch accounts, while the people disputing those records had been treated as the sole possible source of the discrepancy | Post Office / UK retail and postal services | 2019 | 2019 | Judgment record, as carried in the ledger | Reused from the ledger; the judgment was not re-retrieved. Used only for the institutional-treatment point and for the court's own finding; **the public inquiry's technical volumes are unpublished, so no inquiry finding on the system's mechanics exists and none is attributed** (C13.4). Placement: 7.6 (the dispute six months later is what a reversibility design has to answer). **Volume placements: 4 of 4 — exhausted** |

## Handback note

Body text 4,927 words across six sections (765 / 749 / 787 / 866 / 880 / 880).
Twenty-one register entries: F1 ×4, T1 ×3, M1 ×3, F2 ×3, S1 ×2, F3 ×2, P4 ×2,
P1 ×1, taxonomy ×1. Grades A ×7, A/B ×1, B ×2, C ×8, D ×3. Fourteen entries
fall on or after 2025-01 by the date the work happened, counting documentation
at its read date. Fifteen are reused from the ledger and six are new; three to
six cases per section. Three artefacts of three kinds — measurement protocol,
calculation model, failure catalogue — all usable as-is, none repeating chapter
six's kinds. Seven keys reach four placements here and are exhausted for the
volume: `CASE-citi-revlon`, `CASE-robodebt`, `CASE-csa-aembit-agent-identity`,
`CASE-citi-81-trillion`, `CASE-nats-fprsa`, `CASE-amazon-q-wiper`,
`CASE-horizon-bates`. Over the band, in a clause, to keep the required items.

Conflicts. The course specification's line that filtering "is not the root
control" is not supportable from the taxonomy it cites; section 7.3 writes the
narrow form per C13.2 and the register row carries the correction. The
specification's Regulation (EU) 2026/1744 remains unverified, so Articles
14(4)(d), (e) and 14(5) of Regulation (EU) 2024/1689 are cited directly. Two
canon entries were checked against their primaries, as C12r now requires: the
TRUNCATE properties and the history-table sentence are **accurate as the canon
records them**, verbatim, which is worth recording because the last two checks
of this kind found errors. One canon summary is incomplete: C12r states the
100% coverage / 4% mutation result without recording that the 4% is a **single
illustrative subject** rather than a benchmark aggregate; the chapter writes
the qualification. `CASE-csa-aembit-agent-identity` is the C17a case — chapter
six's register says two placements, its section yaml says three; I took the
conservative reading, used the fourth, and marked the key spent. The control
catalogue's distribution now serves release 5.2.0 of 2026-10-22, where the
ledger records 5.1.1 from chapter five; the version field was checked per the
C16h trap and the ledger should carry the newer figure forward. SI-13 was read
and judged off-topic for this unit; CP-4, CP-9, CP-10(2), CP-10(4), CM-2(3),
IR-4, SC-32 and SA-8(24) are used instead, and SA-8(24) is the strongest clause
in the corpus for the reversal-path rule.

The C17a recount, for SIE 611. I recomputed every placement count in this
volume **directly from the chapters' yaml front matter** rather than from the
ledger's condensed index. Four keys disagree with the ledger's own register
notes, in both directions: `CASE-csa-aembit-agent-identity` (notes 2, yaml 3),
`CASE-tf-plan` (notes 2, yaml 3), `CASE-vendor-audit-claim` (notes 3, yaml 4)
and `CASE-k8s-admission` (notes 4, yaml 3). The cause in each case is a
chapter-six mention the register classifies as a grading reference under C12k
while the section yaml lists it among `cases:`. I took the conservative reading
throughout, which spends `CASE-vendor-audit-claim` and leaves it uncited here.
After this chapter the keys with one placement remaining are
`CASE-odoo-inalterability`, `CASE-pg-privilege-model`,
`CASE-pocketos-railway`, `CASE-owasp-excessive-agency`,
`CASE-salesloft-drift`, `CASE-moffatt-aircanada`, `CASE-tf-plan`,
`CASE-curl-bounty-end`, `CASE-cds-override-pooled` and
`CASE-cds-override-nofatigue`. **The yaml-versus-notes divergence is the thing
to fix, not the counts:** a chapter that records a grading reference in its
prose but lists the key in its front matter has made the count unrecoverable
from either source alone.

What I could not support. No measurement of the effect of a rate limit on the
size or detection time of an erroneous automated write in a system of record;
the search covered agent containment practice, vendor finance-automation
reference designs and incident accounts. No independent measurement of
reversal-test success; searches covered auditor-general and audit-office
information-technology disaster-recovery reports, four vendor resilience
surveys and the clinical-informatics literature. No documented instance was
located in which a compensating or corrective write itself caused material
harm, which the chapter would have used; the search covered banking duplicate-
debit and reversal incidents and found only older cases in which the reversal
worked. The recovery-testing gap looks like a gap in the public record — the
only instruments are owned by vendors selling recovery products — while the
reversal-harm gap is more likely a gap in my search. I excluded the large body
of practitioner blog material quantifying agent exposure scenarios: plausible,
no primary, low-authority domains only, and the exclusion is stated in 7.3.

Wrong or unteachable as universals, flagged in place. ART-611-07-B's loss term
has no value for records whose harm is not monetisable even by proxy, and the
artefact says the answer there is refusal rather than a budget. CARELINE's
pre-2018 deletion makes a whole reversal class unavailable rather than
misconfigured, which the catalogue records as a design refusal. The derived
58-per-100,000 incidence is reported as modelled throughout and should never be
quoted as measured.

Blocked hosts and routes. `status.cloud.google.com` returns no DNS answer, so
the cloud incident report is a search-index rendering and graded down.
`www.arcserve.com` and `campustechnology.com` were refused by the network
policy with HTTP 403. `huggingface.co/papers/2506.02954` returned HTTP 404,
adding one more identifier to C16e's failure list. One correction to C16h: the
trap is the **tool, not the identifier form** — `pmc.ncbi.nlm.nih.gov` served a
reCAPTCHA page to a direct request on the bare-identifier path, while the
`PMC`-prefixed URL fetched through the fetch tool returned full text. Both
forms work and both can be blocked; try the other tool before concluding the
article is unreachable. Budget: eight searches, five primaries read in full
(the control catalogue parsed by script, two PostgreSQL reference pages, the
row-level-security page, the AI Act article, the clinical review), three
refused or 404 attempts.
