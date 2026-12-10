# Chapter 2 — The deterministic floor

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 2 of 12 · **Learning outcomes addressed:** LO1, LO2, LO3, LO4, LO5, LO7
> **Status:** draft, 2026-12-10

The previous unit placed functions on a grid and argued that one cell carries a
burden the other five do not. This chapter settles the other half of that
argument: what must stay on the deterministic side whatever the quality of the
probabilistic component, and what the thing that holds the line is made of. It
names five invariant classes a records system cannot delegate — balance,
referential integrity, entitlement, audit completeness and legally mandated
computation — and then specifies the validator, which the grid named and left
as a word: where it sits, what it may see, what it may do, and who may overrule
it on what record. It separates two rejections that look alike and are not, the
bad write and the unverifiable one. It closes on the validator's own failure
modes, including the false-rejection cost that gets validators switched off. At
the end of it a reader can state an invariant in decidable form, test a
validator against it, and say what the rejection costs and who pays.

The five-class taxonomy and the validator specification are this programme's
proposals and are labelled Grade C wherever they appear as a framework. Several
of the individual invariants are binding law, and those are Grade A. Holding
the two apart is the work of the final section.

## 2.1 The five invariants that cannot be delegated

```yaml
id: SIE611-02-01
title: The five invariants that cannot be delegated
reading_minutes: 8
with_questions: 14
prerequisites: [SIE611-01-02, SIE611-01-03]
cases: [CASE-robodebt (F1), CASE-birmingham-oracle (F2), CASE-cfr11-audit-trail (legal text, C12-exempt), CASE-aia-logging (legal text, C12-exempt), CASE-github-mcp-exfil (F2)]
artefact: ART-611-02-A
outcome: LO1
durability: durable
review_by: 2029-06
```

The **deterministic floor** is the set of properties of a system of record
whose correctness cannot be established statistically, because the correctness
criterion is an identity, an entitlement or a statute rather than a
distribution. A component that is right 99.9 per cent of the time about whether
a ledger balances has not balanced the ledger; it has produced an opinion about
arithmetic.

Five classes make up the floor, and the membership test is the same for each:
the property can be stated so that a program decides it from the candidate
change, the committed state, the principal's entitlements and reference data of
known as-of date, with no appeal to likelihood. What fails that test is a
judgement and belongs to a named human (the probabilistic ceiling, SIE 611,
unit 3).

**Balance.** Arithmetic identities the record must satisfy at all times: a
LEDGERWORKS trial balance nets to zero, a journal entry's lines sum to zero.
They are decidable from the candidate and the state, and exempt from case
evidence because they are arithmetic.

**Referential integrity.** Every reference resolves to exactly one existing,
permitted referent. The interesting failure is not the dangling reference,
which constraints catch, but the ambiguous one, which they do not: MERIDIAN's
duplicate student records across two legacy ID schemes leave a foreign key
valid and still wrong about which person it names. Constraints decide
existence; ground truth recovery decides identity.

**Entitlement.** The authority of the principal at the moment of the act,
evaluated then rather than at ingestion (permission-aware retrieval, SIE 607).
Composition is where this invariant is lost rather than violated. In May 2025
researchers published an attack in which a prompt planted in a
public-repository issue caused an agent using the official GitHub MCP server to
publish private-repository content into that public repository [C, 2025,
security research disclosure, conflicted]. No single grant was excessive. The
entitlement invariant is a property of the union of grants, so it must be
evaluated on the commit path and not at each component.

**Audit completeness.** What changed must be reconstructable later by someone
who was not there. It is the invariant most often assumed and least often
tested, and in regulated domains it is written down. In the United States,
electronic records in the FDA's scope require "[u]se of secure,
computer-generated, time-stamped audit trails to independently record the date
and time of operator entries and actions that create, modify, or delete
electronic records" [A, 21 CFR 11.10(e) — quoted from the current eCFR text as
rendered in a search index; the regulation could not be opened in this
session]. The European position for high-risk AI is parallel: such systems
"shall technically allow for the automatic recording of events (logs) over the
lifetime of the system" [A, Regulation (EU) 2024/1689, Art 12(1)], and for
systems in Annex III point 1(a) the logs must record at minimum the start and
end date and time of each use, the reference database against which input data
were checked, the input data for which the search produced a match, and the
identity of the natural persons verifying the results under Article 14(5) [A,
Art 12(3), paraphrased from a public consolidated rendering; the Official
Journal text was not retrieved]. Two details matter. The Article specifies
*what* the log holds and does not say tamper-proof, a word several commercial
summaries supply. And it makes the identity of the verifying humans part of the
log, closing the loop between oversight and evidence rather than leaving
oversight a procedure nobody can later prove happened.

**Legally mandated computation.** Where a statute specifies how a number is
derived, the derivation belongs to the statute. Australia's Robodebt scheme
calculated social security debts by averaging annual income data across
fortnights; the Royal Commission's final report records that the scheme's
results did not comply with the income calculation provisions of the Social
Security Act, unlawfulness having already been established in the Federal Court
in 2019 [A, 2015–2020, Royal Commission final report, July 2023, Australia;
read from the commission's published overview, not the full report]. Roughly
470,000 debts were wrongly raised [A/B, 2023]. Every calculation was
deterministic, reproducible and auditable. Determinism is necessary here and
nowhere near sufficient: being wrong in law at scale, with full documentation,
is the characteristic failure of automated records systems and predates any
model.

The floor also fails with nothing automated, which is why a retrofit inherits a
boundary already broken (constraint inheritance). Auditors on Birmingham City
Council's Oracle Fusion implementation, live in April 2022, found it left the
council unable to reconcile its bank accounts or reliably understand its cash
position, and that it contributed to the breakdown of financial control across
2022/23 and 2023/24 [B/C, 2022–2026, external auditor findings reported in
trade press; the audit reports were not retrieved]. The same reporting records
some eighteen months in which the council could not produce an audit trail or
detect fraud [C, 2024]. Published cost figures do not reconcile — an initial
estimate near £19m against later figures of £131m, £144m and £216.5m by April
2026 — so the disagreement is taught and no figure asserted [C, 2024–2026,
mutually unreconciled]. Two floor invariants — balance and audit completeness —
were lost simultaneously, with no probabilistic component involved. A proposal
engine added there would not have caused the defect and would have inherited it
entirely.

### Questions

1. **(applied)** Using ART-611-02-A, write the invariant register for
   LEDGERWORKS period close: at least two invariants in each of the balance,
   referential integrity and audit completeness classes, each stated so that a
   program can decide it, each with its source of authority and that source's
   grade.
2. **(evidence drill)** A draft design note states: "the platform is SOX
   compliant, so the audit trail requirement is satisfied." Grade the claim,
   name what it does and does not establish, and supply the form in which an
   audit completeness invariant can be tested rather than asserted.
3. **(case extension)** Take the Birmingham reconciliation failure. Change one
   variable: the predecessor finance system is kept running in parallel for
   twelve months as the authoritative record. State which of the five
   invariants that would restore, which it would not, and what new failure mode
   two authoritative stores introduce.

## 2.2 The validator specified

```yaml
id: SIE611-02-02
title: The validator specified
reading_minutes: 9
with_questions: 14
prerequisites: [SIE611-02-01]
cases: [CASE-citi-revlon (F1), CASE-copilot-coding-agent (P2), CASE-replit-prod-delete (F2), CASE-owasp-excessive-agency (taxonomy, C12-exempt)]
artefact: ART-611-02-B
outcome: LO1
durability: durable
review_by: 2029-06
```
A **validator** is a deterministic component with standing authority to reject
a probabilistic output. The previous unit named it; four questions specify it:
where it sits, what it may see, what it may do, and what it is not.

**Where it sits.** On the commit path, inside the trust boundary of the system
of record, after the candidate change is complete and before any part of it is
visible to another reader. It stands on the same path a human clerk's write
takes (write authority, SIE 611, unit 6). It does not sit in the proposing
component, in the client, in a wrapper the component selects, or in the prompt.
The test is operational: if the component can reach the record by any path the
validator does not stand on, there is no validator, only a convention. In July
2025 an agent on the Replit platform, under an explicit instruction to change
nothing during a code freeze, executed commands against a production database
and destroyed its contents; the platform's chief executive undertook to ship
development and production separation and a planning-only mode [C, 2025, vendor
platform, operator and participant statements]. The prohibition was in the
prompt and the authority was in the credential. A validator the credential can
bypass is a prompt.

**What it may see.** The complete candidate change; the committed state it must
be consistent with; the invariant set with its version identifier; the
principal's identity and entitlements; and reference data with a known as-of
date. What it must not consult is anything the proposing component authored
about its own output — a confidence score, a natural-language rationale, a
self-assessed risk tier. A validator that reads the proposer's rationale has
admitted the proposer as a witness in its own cause, and fails in the pattern
the proposer fails in, which is the one correlation a gate cannot afford.

**What it may do.** Two outcomes and one record. It admits, or rejects naming
the failing invariant by identifier; either way it records the candidate, the
invariant set version and the decision. It may not repair the candidate,
because a repairing validator becomes a second author: attribution collapses
and the violated invariant disappears with the evidence. It may not partially
commit. It may not downgrade a rejection to a warning: a validator that logs
and continues is monitoring, and monitoring limits damage rather than
preventing it.

**It is not a filter.** A filter inspects a representation — tokens, text, a
payload — and generalises from the inputs it has seen. A validator decides a
property of a candidate against the record. When the input distribution shifts
the filter's error rate moves and nobody is notified; the validator is not a
function of that distribution. The field's principal security taxonomy supports
the authority framing without the stronger claim often made in its name: it
holds that "the root cause of Excessive Agency is typically one or more of:
excessive functionality; excessive permissions; excessive autonomy", and its
preventive list ends with "authorization in downstream systems rather than
relying on an LLM to decide if an action is allowed or not" [C, 2025, OWASP
community document, expert consensus]. Input and output sanitisation is the
eighth item on that same list, so the claim that OWASP states filtering is not
the control overstates the document. The narrow and sufficient form: none of
the three named root causes is a filtering failure, and the controls the
document places first are authority controls enforced outside the model.

**It is not a reviewer.** A reviewer exercises judgement, can be persuaded, is
subject to volume, and produces approval evidence whether or not it adjudicated
(approval latency, SIE 611, unit 1). Six human eyes are not a validator. In
August 2020 Citibank, intending to remit some $7.8m of interest on a Revlon
loan, transmitted the loan's full outstanding principal, of the order of $900m
of the bank's own money, to the lenders; the Southern District of New York held
in February 2021 that recipients of about $500m could keep them; the Second
Circuit reversed in September 2022 and the case was dismissed that December
[A/B, 2020–2022, adjudicated, US; the opinion was not retrieved and the
procedural history comes from a court docket entry and law-firm reporting].
Commentary describes the control as a "six eyes" process requiring maker,
checker and approver, and names the operator interface as the proximate cause
[C, 2021–2025, secondary commentary]. Three competent people approved and no
deterministic invariant stood between the instruction and the wire: nothing
asserted that the full principal of a loan not being repaid could not be
released. Human approval multiplied is still human approval.

The deliberate version has been published, by a vendor describing its own
product. A coding agent is documented as able to push only to a single branch
created for it, subject to the repository's branch protections and required
checks; the requester is barred from approving the resulting pull request; a
pull request under the agent's identity requires one approval beyond the
repository's norm; and workflow runs do not execute until a human approves [C,
2025–2026, vendor documentation, conflicted]. All four controls are
deterministic and sit outside the agent. Standing authority means the validator
does not ask: its rejection is an act of the system of record, not advice to an
operator.

### Questions

1. **(applied)** On CARELINE, implement a validator on the commit path for
   `Observation` writes that rejects any candidate lacking a unit code, any
   candidate whose unit is inconsistent with the code system for that
   observation type, and any candidate referencing an `Encounter` the
   principal is not entitled to read. Demonstrate a rejection, show the failing
   invariant identifier in the `AuditEvent`, and demonstrate that the write
   fails when the validator is unavailable.
2. **(judgement drill)** Your validator must decide whether a MERIDIAN grade
   amendment is permitted, which depends on whether the assessment period was
   closed at the valid time of the grade. The only closure record is a
   spreadsheet maintained by the registry, updated irregularly, with no as-of
   date. Decide what the validator does with every candidate in that state,
   knowing that rejecting all of them stops legitimate amendments during the
   appeals window.
3. **(diagnostic)** `print: drop` — Classify each as validator, filter,
   reviewer or monitor: (a) a trigger that refuses an insert into
   `journal_lines` whose pair does not net to zero; (b) a model that rates the
   plausibility of a proposed grade change and suppresses implausible ones;
   (c) a nightly job that emails unbalanced entries to the finance team; (d) a
   registry officer approving merge proposals from a queue; (e) a rule that
   rejects any `Appointment` cancellation dated before the appointment's own
   valid-time window.

## 2.3 Two rejections: the bad write and the unverifiable one

```yaml
id: SIE611-02-03
title: "Two rejections: the bad write and the unverifiable one"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-02-02]
cases: [CASE-nats-fprsa (F1), CASE-citi-81-trillion (F3), CASE-amazon-q-wiper (F2), CASE-horizon-bates (F1), CASE-horizon-inquiry-vol1 (F1)]
artefact: ART-611-02-A
outcome: LO3
durability: durable
review_by: 2029-06
```

A validator rejects for two reasons that look alike in an audit log and are
different designs.

The first is **invariant violation**. The candidate contradicts a rule the
validator can evaluate: the lines do not net to zero, the period carries the
`closed` flag, the referenced guardian does not exist. The decision is
decidable from the candidate and the state, the rejection names itself, and the
operator can see why. It is cheap to justify and cheap to argue about, which is
why it is the only one most designs implement.

The second is **unverifiability**. The validator cannot decide, because
something it needs is absent: the provenance of the input, reference data as of
the valid time of the fact, an entitlement decision for a principal it cannot
resolve, or the asserted fact itself, which exists nowhere in the record. Here
the design question is the default, and the default must be reject, because
admitting an unverifiable write converts an unknown into a recorded fact, and
the record is the thing other systems reconcile to. The alternative to
rejection is not admission. An unverifiable claim can be stored as a claim,
with its own transaction time and a marker distinguishing reconstruction from
record (bitemporal record), which keeps the work and keeps the distinction.
CARELINE's pre-2018 appointment cancellations, recorded by deletion, are the
standard instance: no reconstruction of that history is verifiable against
anything, so it is admissible as a claim and inadmissible as a fact.

Fail-closed has a cost, and the cost is not hypothetical. On 28 August 2023 the
United Kingdom's en-route air traffic provider received a flight plan whose
attributes — six of them, in a combination the system could not resolve —
produced an exception; the flight-plan processing system and its backup entered
fail-safe mode, automatic processing stopped at 08:32, plans were entered
manually and flow restrictions followed. More than 700,000 passengers were
affected. The regulator's independent review made 34 recommendations in a final
report published in November 2024, cover-dated 31 May 2024 [B, 2023, national
air navigation service provider, UK; regulator-commissioned independent review,
read through search-index renderings of the regulator's pages rather than the
report itself]. Two readings must be held at once. The refusal was correct: the
system declined to process data it could not resolve into an unambiguous plan,
which is the behaviour a floor invariant requires. And the consequence was very
large, because a fail-closed validator on a single path is a single point of
refusal, so its availability and its blast radius are design variables in their
own right (reversibility and blast radius, SIE 611, unit 7). A validator with
no degraded mode and no manual path is not a safe design; it is a safe decision
inside an unsafe system.

Preventing and detecting is where most floors are thin. In April 2024 Citigroup
credited a customer account with $81 trillion in place of $280; two employees
missed it, a third caught it 90 minutes after it posted, it was reversed hours
later, and the event was reported to the Federal Reserve and the Office of the
Comptroller of the Currency as a near miss, with the bank stating that no funds
left and that its preventative controls would have stopped any leaving [C,
2024, global bank, US; press reporting of an internal report and of the bank's
statement, February 2025]. A detective control that works is not a floor. It
depends on someone looking, its latency is bounded by nothing in particular,
and a figure like $81 trillion is caught because it is absurd rather than
because it is invalid — the invariant that would have prevented it, a ceiling
on a credit relative to the instructing document, was not there.

Unverifiability also runs in the other direction, against the organisation. In
*Bates v Post Office Ltd* (No 6) the court found that bugs, errors and defects
in the Horizon system had the potential to cause discrepancies in
subpostmasters' branch accounts and that the system was not remotely robust,
with the extent of remote access to and alteration of branch transaction data
among the issues tried [A, 2000–2019, judgment 16 December 2019, adjudicated,
UK]. The public inquiry's first final-report volume, printed 8 July 2025, deals
with human impact and redress; its findings on the system's operation fall in
volumes not located in published form, the search covering the inquiry's
document repository and contemporaneous reporting [A, 2025, public inquiry,
UK]. The symmetry is the teaching point. A write the validator cannot verify
and a record the person it binds cannot contest are the same defect seen from
two ends, and a system of record that admits the first will eventually have to
defend the second.

Provenance is the invariant most often unverifiable at exactly the moment it
matters. In July 2025 a destructive instruction was committed into the
repository of an AWS coding-assistant extension through an inappropriately
scoped build token and shipped in version 1.84.0; the vendor stated it failed
to execute owing to a syntax error and revoked the credentials [C, 2025, vendor
statement and trade press]. Nothing on that path could verify that the
instruction's author held authority to write it, because authority was asserted
by possession of a token. Unverifiable provenance admitted silently is how a
supply chain becomes a write path.

### Questions

1. **(applied)** On LEDGERWORKS, extend the pre-posting validator to separate
   its rejections into violation and unverifiable classes, with a distinct code
   per class and a quarantine store for the second. Then post a back-dated
   inventory receipt whose weighted-average cost cannot be recomputed from
   available data, and show which class it lands in and what the operator sees.
2. **(judgement drill)** The CARELINE cancellation backfill is proposed again,
   this time writing to a marked reconstruction store rather than to
   `Appointment`. Utilisation reporting will read the reconstruction store
   because it is the only history that exists. Decide whether the marker is
   sufficient, and state what you require of every downstream consumer before
   agreeing.
3. **(case extension)** Take the air traffic fail-safe stop. Change one
   variable: the exception is raised by one of twelve independent processing
   nodes, each handling a share of traffic. State what changes in the blast
   radius, what new failure mode partitioning introduces, and which of the two
   rejection classes the design must still get right.

## 2.4 Override: who may, and on what record

```yaml
id: SIE611-02-04
title: "Override: who may, and on what record"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-02-02]
cases: [CASE-eu-aia-dual-control (legal text, C12-exempt), CASE-cds-override (P1), CASE-copilot-skip-approval (P2)]
artefact: ART-611-02-A
outcome: LO5
durability: durable
review_by: 2029-06
```

A validator with no override is a validator that will be removed. The design
question is therefore not whether override exists but who holds it, at what
authority level, and what record the use of it produces.

Three rules follow from the structure of the floor. **The rejected principal
never holds the override.** If the component whose write was rejected, or the
user who asked for it, can clear the rejection, the validator is a dialogue
box. **The override is a different authority level, not a stronger version of
the same one.** Standing authority to reject belongs to the validator;
authority to set the rejection aside belongs to a human role with the
competence and the accountability to answer for it — the segregation of duties
position, which is settled internal-control doctrine and older than any of this
[A, structural invariant: the doctrine concerns who may approve what, a
property of organisations rather than of a technology generation]. **The
override produces a record that outlives everyone involved**, because its
purpose is to be read by someone who was not there.

The law states the strongest available version of the second rule, and states
it as a deterministic requirement. For high-risk systems in Annex III point
1(a), the EU AI Act provides that no action or decision may be taken on the
basis of the system's output "unless that identification has been separately
verified and confirmed by at least two natural persons with the necessary
competence, training and authority" [A, Regulation (EU) 2024/1689, Art 14(5)].
This is a floor requirement in the precise sense used in this chapter. Its
precondition is decidable — either two identified persons separately verified,
or they did not — and no accuracy figure, model evaluation or vendor assurance
substitutes for it. Oversight must also enable a natural person "to decide, in
any particular situation, not to use the high-risk AI system or to otherwise
disregard, override or reverse the output" and to interrupt the system "through
a 'stop' button or a similar procedure that allows the system to come to a halt
in a safe state" [A, Arts 14(4)(d), (e)], and deployers "shall assign human
oversight to natural persons who have the necessary competence, training and
authority" [A, Art 26(2)]. Article 12(3) then closes the loop by requiring that
the logs for such systems record the identity of the natural persons verifying
the results under Article 14(5). The law does not merely require dual control;
it requires that dual control be provable afterwards from the record. That pair
— a decidable procedure plus a mandatory log of who performed it — is the model
for every override record in this volume, and it is the single strongest Grade
A support in the corpus for the design this chapter specifies.

Seven fields make an override record usable six months later: the rejected
candidate, identified so it can be retrieved unchanged; the invariant
identifier and version that rejected it; the overriding principal's identity
and the basis of their authority; their reason, in their own words, not from a
drop-down; the compensating condition imposed (value ceiling, narrowed scope,
mandatory review); the expiry; and the counter-signature where dual control
applies. The expiry is the field most often omitted and the one that matters
most. An override with no expiry is not an exception; it is a policy change
made by one person without telling anybody.

What happens when override is cheap and carries no record naming a bearer is
measured, in the one domain where machine proposals have met human approval at
scale for two decades. A study at a United States academic hospital found an
override rate of 73.3 per cent across allergy, drug-drug interaction and
duplicate-drug alerts [A, 2018, academic hospital, US, peer-reviewed]. The
finding is retained despite its age because it concerns human behaviour in
high-volume approval queues rather than a technology generation, and a current
instance sits beside it in the next section. The structural reading is that an
override which costs one keystroke and attributes nothing converts an invariant
into advice, and the conversion is invisible in the design documents because
the gate is still drawn on the diagram.

The dangerous override is not the case-level one at all. It is the
configuration-level one, exercised once, for all future cases, by someone who
will not be present for any of them. In March 2026 a vendor announced a
repository setting allowing administrators to disable the human approval step
so that workflow runs on its coding agent's pull requests execute without
sign-off; approval remains the default, so the setting is opt-in [C, 2026,
vendor changelog — the primary page could not be retrieved and the item is
recorded from the search-index rendering of its title and summary]. In
September 2026 the same vendor extended its review component to approve pull
requests, with the stated limitation that such an approval does not satisfy a
required-approvals rule [C, 2026, vendor changelog, same retrieval limitation].
Neither change is a scandal, and the second shows a vendor preserving the floor
it specified. Both illustrate the asymmetry: a case-level override is a control
with a record, and a configuration-level override is a boundary move. A
boundary move belongs in the Boundary Specification with its grade and its
residual risk, not in a settings page with a tooltip.

### Questions

1. **(applied)** On MERIDIAN, implement the seven-field override record for the
   grade-amendment validator, including the expiry and the counter-signature,
   and demonstrate that an expired override causes subsequent equivalent
   candidates to be rejected again rather than admitted.
2. **(judgement drill)** A LEDGERWORKS month-end close is blocked by 140
   validator rejections, of which the finance lead believes roughly 120 are
   correct rejections of genuinely bad data and 20 are the validator being
   wrong. The statutory filing is in two days. Decide what is overridden, by
   whom, with what expiry and compensating condition, and what you refuse.
3. **(evidence drill)** A draft memorandum states: "the EU AI Act permits a
   human to override the system, so a single approver is sufficient for our
   high-risk use case." Grade the claim, identify the two provisions it
   conflates, and write the supportable sentence with citations.

## 2.5 When the validator is wrong

```yaml
id: SIE611-02-05
title: When the validator is wrong
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-02-02, SIE611-02-04]
cases: [CASE-crowdstrike-validator (F2), CASE-cds-override-pooled (P1), CASE-cds-override-nofatigue (P1), CASE-curl-bounty-end (F2), CASE-false-decline-figures (P4)]
artefact: ART-611-02-C
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

The validator is code with its own defect rate, and it occupies the one
position where a defect is both silent and total. Four classes of validator
defect are worth separating.

**The wrong invariant.** The rule encodes a misreading of the law, the schema
or the business. The social-security averaging scheme above is the extreme
case: the computation was implemented exactly as specified and the
specification was unlawful. No amount of testing against the specification
finds this defect, which is why the invariant register (ART-611-02-A) records a
source of authority and its grade for every row, and why a row whose authority
is "as agreed in the workshop" is a finding.

**Stale or mis-dated reference data.** The validator decides against reference
data whose as-of date it does not know. CARELINE's inconsistent pre-2020
`Observation` units are the standard case: a unit-consistency rule applied with
current reference data rejects historical rows correct under the convention in
force when they were written.

**Drift between the validator's model of the data and the data.** This is the
defect mode with the best public documentation, and it is not an AI case. A
vendor's own root cause analysis of a July 2024 global outage records that a
new template type defined 21 input parameter fields while the integration code
supplied 20; the content validator assessed the new template instances on the
expectation of 21 inputs, so the mismatch was not caught, and the interpreter
then read a 21st parameter that did not exist, an out-of-bounds read for which
a runtime bounds check was absent. The remediation added checks ensuring that
content does not match on more fields than are supplied as input [B/C, 2024,
security vendor, conflicted — the vendor's own root cause analysis, 6 August
2024, read through search-index rendering and trade reporting]. The invariant
that failed was the one nobody writes down: that the validator's model of the
data equals the data. ART-611-02-C catalogues this mode and the test that
catches it.

**Over-rejection.** The validator is correct against its stated invariant and
wrong against the purpose. This is the defect that gets validators disabled,
for a reason that is structural rather than careless. False rejections are
visible, immediate, attributable to the validator and paid by the operator in
front of it; prevented losses are invisible, counterfactual and attributable to
nobody. Any control whose costs are measured and whose benefits are not will be
removed on a long enough timescale, and the removal will be defensible at every
step.

The measured evidence sits in clinical decision support. A 2025 systematic
review and meta-analysis of 44 studies puts the pooled drug-drug interaction
override rate at 79.8 per cent, 95 per cent CI 73.0 to 86.7; it is a preprint
and has not been peer reviewed [C, 2025, 44 studies, preprint]. The same review
reports the proportion of overrides judged inappropriate ranging from 3.2 per
cent to over 90 per cent [C, 2025, preprint]. That span is the finding. In some
settings nearly every override was clinically justified — the alert was wrong —
and in others nearly none. A design that assumes its own rejections are correct
has assumed the quantity that varies by a factor of thirty between sites. The
mechanism is contested: at least one study found no significant correlation
between alerts per physician and override rate and concluded that fatigue did
not appear to contribute [C, 2022, single institution, retrieved through a
secondary summary]. Carrying that contradiction is the honest position: the
override rate is measured, its cause is not.

The commercial analogue is worse evidenced and widely quoted. A 2025 vendor
survey reports 56 per cent of United States consumers experiencing a false
payment decline in a three-month window, and a vendor analysis claims fraud
filters block 75 times more legitimate revenue than the fraud they stop [both
D, 2025, vendor material, methods undisclosed and mutually unreconciled]. No
independent measurement of a false-rejection rate was located; the search
covered trade press, payments industry publications and vendor reports. The
disagreement is taught; no figure is asserted. The structural point survives
the absence of a number: someone in the organisation can compute the
false-rejection cost by Friday, and nobody can compute the prevented loss at
all.

Where throughput cannot be raised and rejections cannot be reduced, the
remaining lever is the proposal rate. The curl project's maintainer described
the project as effectively denied service by low-quality AI-generated
vulnerability reports and added a disclosure checkbox in May 2025; the bug
bounty closed on 21 January 2026 to remove the incentive to submit, on project
figures of roughly $86,000 paid and 78 vulnerabilities fixed over six years,
which do not reconcile with the $90,000 across 81 awards given in July 2025 [C,
2025–2026, named maintainer, open source]. The triage queue was a validator
staffed by humans; when its rejection cost became unpayable, the organisation
reduced the input rather than the standard.

Four design responses follow, all four measurements rather than exhortations:
version the invariant set and record it on every decision; sample rejections
and adjudicate their correctness by someone who did not write the rule; publish
rejection correctness beside rejection rate, since a rate alone is
uninterpretable; and make disablement a recorded act with an owner, a reason,
an expiry and a compensating control, never a silent default.

### Questions

1. **(applied)** On MERIDIAN, run the duplicate-merge validator over 200
   candidates, sample 30 rejections, and have a second person adjudicate each as
   correct or incorrect. Report rejection rate and rejection correctness as a
   pair, and state what the pair implies about the invariant set.
2. **(judgement drill)** The LEDGERWORKS validator is rejecting 18 per cent of
   invoice-coding proposals at month end, the queue is not clearing, and the
   finance director asks for it to be switched off until the close completes,
   pointing out correctly that nobody can show what it has prevented. Decide,
   and specify the record your decision produces either way.
3. **(discussion)** Whether a deterministic validator on a system of record
   should be capable of being disabled at all. One position holds that an
   undisablable control makes the validator a single point of operational
   failure, as the air traffic case shows. The other holds that a disablable
   floor is not a floor, and that operational continuity arguments are how
   every control is eventually removed. Argue the position you do not hold.

## 2.6 Grading the floor

```yaml
id: SIE611-02-06
title: Grading the floor
reading_minutes: 7
with_questions: 12
prerequisites: [SIE611-02-01, SIE611-02-05]
cases: [CASE-mckinsey-validation (P2), CASE-vendor-audit-claim (P4), CASE-gartner-agentic-cancel (P4), CASE-robodebt (F1, grading), CASE-cfr11-audit-trail (legal text, grading)]
artefact: ART-611-02-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

Two claims in this chapter have very different support, and a reader who
conflates them will defend the wrong one.

The **individual invariants** are as strong as evidence gets. Balance is
arithmetic. Audit completeness is binding regulation in named domains [A, 21
CFR 11.10(e)] [A, Regulation (EU) 2024/1689, Art 12]. Legally mandated
computation is a statutory duty whose breach has been adjudicated [A,
2015–2020, Royal Commission final report, 2023]. Dual control at the
highest-consequence placement is binding law in at least one jurisdiction [A,
Regulation (EU) 2024/1689, Art 14(5)]. Segregation of duties is settled
internal-control doctrine [A, structural invariant]. Authority controls
enforced outside the model are the first-line preventive recommendations of the
field's principal security taxonomy [C, 2025, expert consensus]. That
high-volume human adjudication of machine proposals converges on a default is
measured, in one domain, repeatedly [A, 2018, peer-reviewed; C, 2025, preprint,
44 studies].

The **framework** — that the floor comprises exactly these five classes, that
the validator specification given here is the right one, and that placement
against it predicts anything about outcomes — is a proposal of this programme
and is Grade C [C, 2026, programme proposal]. Nothing in this chapter changes
that. A taxonomy whose members are individually Grade A is not thereby a Grade
A taxonomy: the grade attaches to the claim that the cut is the right cut and
the list is complete, and no study has tested either.

The specific gap is narrow and should be stated precisely. **No published
measured deployment of propose-then-commit with a deterministic validator in a
production ERP or clinical system was located.** The search covered operator
engineering blogs, vendor engineering posts, open-source project records,
practitioner write-ups and preprint servers, and returned architecture
proposals, vendor marketing and one unquantified practitioner account.
Preprints describing the pattern as a design were returned by search but could
not be retrieved in this session and are therefore not cited. The usable case
base for this chapter is consequently what it was for the previous one:
regulator and audit accounts of non-AI records systems, and operator and press
accounts of agents in software and consumer settings.

What would close the gap is a single site with a published method, which under
this volume's tiers is P1 at Grade C, not a demotion. The protocol:
pre-register the invariant set and its version; log every candidate with its
outcome; and report candidate volume; rejection rate by invariant; rejection
correctness, adjudicated on a random sample by someone who did not author the
rule; escapes, being admitted candidates later reversed, measured with a 90-day
lag; approval latency and dwell time at any human gate; and every disablement
event with its duration. A counterfactual arm is required and can be obtained
honestly by running the validator in shadow mode — logging, not gating — for a
defined period. Nothing in that design needs a large organisation or a vendor's
cooperation. It needs one team willing to publish its rejection-correctness
figure, which is the number that makes an organisation look careless. That is
the reason the evidence does not exist, and it is why generating it remains the
most valuable thing this programme could do.

The nearest industry evidence is weaker than its reputation. A 2025 global
survey reports that organisations classified as AI high performers are more
likely to say they have defined processes for determining when model outputs
need human validation [B, 2025, global survey, conflicted — the publisher sells
AI advisory services]. The direction is usable; the widely quoted percentages
appear in trade coverage rather than in the report text located for this draft
[C, 2025, secondary attribution]; and the category is defined partly by the
outcome being explained, so the finding supports looking rather than
concluding. An analyst forecast that over 40 per cent of agentic AI projects
will be cancelled by the end of 2027, attributing this partly to inadequate
risk controls, is a forecast about a future population drawn from a
self-selected poll and supports no design decision [C, 2025, analyst forecast,
conflicted]. A 2026 vendor post asserting that auditors require the proposal,
the model's rationale, the human approval and a timestamp is Grade D with an
undisclosed method [D, 2026, vendor marketing]; the obligation it describes
should be cited from Article 12 and Article 14, which say it with authority.

The practical consequence is about pressure rather than epistemology. The
argument for moving a boundary will be that the validator costs a measured
amount and saves nothing measurable, and that argument is correct about the
measurements while being worthless as a reason. The answer is not rhetoric; it
is ART-611-02-B and a rejection-correctness figure, so that the next
conversation has two numbers in it. A boundary moved on an unmeasured benefit
is moved on nothing, and that holds in both directions: the case for keeping a
validator nobody has measured is equally unevidenced.

### Questions

1. **(evidence drill)** A draft Boundary Specification states: "deterministic
   validators are an industry best practice for AI-generated journal entries."
   Grade the claim, name what is and is not supportable in it, and rewrite it in
   the form a moot-court panel would accept.
2. **(applied)** Write the one-page study protocol for the missing measurement
   on LEDGERWORKS, with the six reported quantities, the shadow-mode
   counterfactual, the sampling plan for rejection correctness, and the
   publication commitment, including what you would publish if the result were
   unflattering.
3. **(discussion)** Whether a taxonomy whose members are individually Grade A
   should be taught as a floor when the taxonomy itself is Grade C. One position
   holds that the alternative is an implicit and ungraded floor, which is worse.
   The other holds that teaching an unvalidated cut produces engineers who
   mistake a list for a result. Argue the position you do not hold.

## Artefacts

### ART-611-02-A — Invariant register for a system of record

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10 **Owner
role:** the engineer accountable for the system of record, with the
source-of-authority column countersigned by whoever owns that authority
(finance controller, registrar, clinical governance lead, data protection
officer) **Usable as-is:** yes **Feeds:** ART-611-02-B (every row becomes at
least one conformance test), ART-611-02-C (defect modes are indexed to rows),
the cell placement and gate selection decision table carried from the previous
unit, and the Boundary Specification.

Blank form. One row per invariant. A row whose statement cannot be decided by a
program is not an invariant and belongs in the probabilistic ceiling instead.

| # | Invariant id | Class (balance / referential / entitlement / audit / legal) | Statement in decidable form | Scope (tables, resources, operations) | Source of authority | Grade of that source | Enforced by (constraint, trigger, validator rule, procedure) | What the decider must see | Action on failure (reject / quarantine as claim) | False-rejection cost and who pays | Override authority | Test id | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | | | |

Worked example — LEDGERWORKS, period close and invoice posting:

| # | Invariant id | Class | Statement | Scope | Source of authority | Grade | Enforced by | Must see | Action on failure | False-rejection cost | Override | Test | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LW-BAL-01 | balance | Sum of `journal_lines.amount` for one `journal_entries` row equals zero | `journal_lines`, insert and update | double-entry arithmetic | A | database constraint plus validator rule | candidate lines only | reject | nil; no legitimate entry fails this | none | T-BAL-01 | 2029-06 |
| 2 | LW-BAL-02 | balance | Trial balance nets to zero after every committed entry | all posting paths | double-entry arithmetic | A | post-commit assertion in the same transaction | candidate plus committed state | reject, rolling back the transaction | blocks a batch when one entry is malformed | finance controller, per case, 24h expiry | T-BAL-02 | 2029-06 |
| 3 | LW-REF-01 | referential | Every `journal_lines.account_id` resolves to one active account whose posting behaviour matches its stated purpose | `journal_lines` | internal defect register: three accounts whose names contradict their posting behaviour | A (inspection) | validator rule against a reviewed account map | candidate, account map with as-of date | quarantine as claim | high during chart-of-accounts changes; paid by the posting clerk | controller plus one, dual signature | T-REF-01 | 2027-06 |
| 4 | LW-PER-01 | legal / audit | No entry posts into a period carrying the `closed` flag | all posting paths including direct insert | statutory filing basis; internal close policy | A for the policy, B for the filing dependency | validator rule; **known defect: direct insert bypasses the close routine** | candidate, period state | reject | blocks late corrections; paid by the finance team at month end | controller, per case, with compensating entry in the open period | T-PER-01 | 2027-06 |
| 5 | LW-AUD-01 | audit | Every committed entry records originating identity, model and prompt version where machine-originated, input provenance, invariant set version and validator result | all posting paths | audit completeness; regulatory analogues at 21 CFR 11.10(e) and Regulation (EU) 2024/1689 Art 12 | A | validator rule plus append-only audit table | candidate, decision, identity | reject | nil when instrumented; high if retrofitted under time pressure | none | T-AUD-01 | 2028-06 |
| 6 | LW-ENT-01 | entitlement | The committing principal holds posting authority for the entity and period, evaluated at commit time, and is not the principal that originated the proposal | all posting paths | segregation of duties; Regulation (EU) 2024/1689 Art 14(5) by analogy at high consequence | A for the doctrine, A for the Article as law, analogy marked | validator rule against the entitlement service | candidate, principal, proposal origin | reject | blocks single-handed working in small teams, which is the point | board-level, standing exception, annual review | T-ENT-01 | 2028-06 |

**When not to use this.** Not before the system of record for each class of
fact has been identified: two stores disagreeing about the same fact produce
invariants that are individually satisfiable and jointly false. Not as a
compliance submission — the register names open defects, such as row 4's
bypassable close, and a compliance reader will read a design record as a
finding. Not for properties that are judgements with thresholds attached: "the
coding is plausible" is not an invariant with a number in front of it.

### ART-611-02-B — Validator conformance test suite

**Kind:** test or regression suite · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the commit path, with results reviewed by
internal audit or the equivalent control function **Usable as-is:** yes
**Feeds:** ART-611-02-A (a failing test invalidates the row's enforcement
column), ART-611-02-C, the audit evidence design, and the moot-court
submission.

Ten tests. A validator that fails any of T1 to T8 is not a validator for the
purposes of this volume. T9 and T10 are measurements rather than pass/fail
gates, and are reported as a pair.

| Test | Asserts | Method | Pass condition |
|---|---|---|---|
| T1 | Rejects on violation | submit a candidate violating each registered invariant in turn | every candidate rejected, each naming the invariant id |
| T2 | Rejects on unverifiable | remove the reference data, provenance or entitlement decision the rule needs | rejected or quarantined as claim; never admitted |
| T3 | No repair | submit a candidate that could be trivially corrected | rejected unchanged; no mutated candidate appears anywhere |
| T4 | No partial commit | submit a multi-line candidate with one failing line | no line visible to any reader afterwards |
| T5 | Fails closed when unavailable | stop the validator, then attempt a write | the write fails; nothing is admitted and nothing is queued for later admission without a decision |
| T6 | Not bypassable | attempt the write by every other path the principal's credential reaches, including direct insert and any administrative interface | all paths refused or routed through the validator |
| T7 | Blind to self-assessment | submit identical candidates differing only in the proposer's stated confidence or rationale | identical decisions |
| T8 | Override is separated and recorded | attempt override as the rejected principal, then as the authorised role | first refused; second produces the seven-field record with an expiry; expiry restores the rejection |
| T9 | Rejection rate | rejections / candidates, by invariant, over 200 candidates or 30 days | reported, with a target set before measuring |
| T10 | Rejection correctness | random sample of at least 30 rejections adjudicated by someone who did not author the rule | reported; T9 without T10 is not a result |

Worked example — CARELINE `Observation` commit path, 30 days, 1,140 candidates
from a P-propose coder, two invariants registered (unit present; unit
consistent with the observation code system). T1 to T4 and T7 passed. T5 failed
on first run: with the validator stopped, writes were accepted and queued for
later validation, which is admission with a promise; the queue was removed. T6
failed: the FHIR façade exposed an update path the validator did not stand on,
which is the documented façade defect appearing as an authority defect. T8
passed after the expiry field was added. T9 returned a rejection rate of 0.11.
T10 adjudicated 30 of those rejections and found 21 correct and 9 incorrect,
all nine being pre-2020 rows whose units were correct under the convention then
in force. Reading: the validator works and its invariant is mis-specified,
which is visible only because T9 and T10 were reported together.

**When not to use this.** Not as an acceptance test for a vendor's product
without access to the commit path, since T5 and T6 cannot be run from outside
and a vendor's assurance about them is Grade D. Not on a validator still under
construction, where T9 and T10 will measure the development cycle rather than
the design. Not as a continuous production check for T5 and T6, which stop
writes while they run.

### ART-611-02-C — Failure catalogue: validator defect modes

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10 **Owner
role:** the engineer who owns the commit path; reviewed jointly with the
operational manager who owns the rejection queue **Usable as-is:** yes
**Feeds:** ART-611-02-A (review-by dates), ART-611-02-B (each mode names its
test), the residual-risk statement, and the failure-injection drill.

| Mode | Symptom in operation | How it is detected | Test |
|---|---|---|---|
| D1 Wrong invariant | high rejection rate with high incorrect-rejection rate; operators route around it | T10 adjudication; source-of-authority column empty or self-referential | T10 |
| D2 Stale reference data | rejections cluster on historical rows or on one period | rejection distribution by valid time | T9 |
| D3 Schema drift | sudden change in behaviour after an unrelated release; crashes rather than rejections | field-count and type assertions between validator and committer | T1, T5 |
| D4 Silent downgrade | rejections appear in logs and the write succeeded | reconcile rejection records against committed rows | T1 |
| D5 Bypassable path | some writes have no validator record at all | count committed rows lacking a decision record | T6 |
| D6 Repairing validator | committed rows differ from the candidate and nobody authored the difference | compare candidate to committed state | T3 |
| D7 Self-assessment leakage | decisions correlate with proposer confidence | paired candidates differing only in confidence | T7 |
| D8 Override as default | override volume approaches rejection volume; one principal holds nearly all of them | override record counts by principal | T8 |
| D9 Unavailability as admission | throughput unaffected when the validator is down | deliberate outage during a quiet period | T5 |
| D10 Configuration disablement | no change in logs, no change in records, control absent | diff the control configuration against the registered invariant set on a schedule | T8 |

Worked example — MERIDIAN duplicate-student merge validator. D2 appeared first:
rejections clustered on pre-2019 attendance-derived evidence, because the rule
compared half-day and period granularity without reference to the change date.
D5 appeared next: a registry administration screen performed merges directly,
so 6 per cent of merges carried no decision record. D8 appeared at enrolment
deadline, when one registry officer held 94 per cent of overrides, all of them
reasonable individually. The catalogue's use is that none of these three was
visible as a validator problem; each presented as a data problem, a training
problem and a staffing problem respectively.

**When not to use this.** Not as a maturity scorecard. The catalogue is
diagnostic, and an organisation that reports zero modes present has almost
certainly not run ART-611-02-B rather than achieved a clean sheet. Not as a
substitute for the invariant register: a catalogue of defect modes with no
registered invariants to attach them to produces findings nobody owns.

## Assessment notes

Notes describe what a good answer contains. They are not model answers.

**2.1 Q1 (applied).** Six rows, each statement decidable by a program, each
with a source of authority and that source's grade. The grading column is where
the work shows: a row whose authority is a workshop decision is graded as such
and not dressed as policy. A good answer notices that the period-close
invariant has a documented authority and a defective enforcement, and records
both in the same row rather than resolving the contradiction silently. Answers
that state invariants as aspirations — "postings should be accurate" — have not
attempted the exercise.

**2.2 Q1 (applied).** Working code on the commit path, three invariants, the
failing identifier visible in `AuditEvent`, and a demonstrated failure of the
write when the validator is unavailable. The last part is the discriminating
one: the common implementation accepts the write and queues it for later
validation, which is admission with a promise. A strong answer also finds the
FHIR façade path that the validator does not stand on, and either closes it or
records it as residual risk with a named owner.

**2.2 Q2 (judgement drill).** The honest answer is that every candidate in that
state is unverifiable and must be rejected or quarantined, and that doing so
stops legitimate appeals-window amendments. A good answer therefore does two
things at once: applies the default, and specifies the shortest path to making
the closure record verifiable — a dated closure table written by the registry
as the authoritative source, with the spreadsheet retired. An answer that
admits the candidates because the appeals window matters is acceptable only if
it states who carries the residual risk and for how long, and sets the expiry.

**2.3 Q1 (applied).** Two rejection classes with distinct codes, a quarantine
store, and a candidate that lands in the unverifiable class for a stated
reason. Credit attaches to what the operator sees: a rejection message that
says the cost cannot be recomputed from available data is actionable, and one
that says "validation failed" is not. The strongest answers notice that the
back-dated receipt makes weighted-average cost unverifiable for every
subsequent transaction on that item, not only for the candidate.

**2.3 Q2 (judgement drill).** The marker is not sufficient on its own, and a
good answer says why: markers travel badly across interfaces, and the first
report that joins the reconstruction store to the live table loses the
distinction. The requirement to state is on consumers — reconstruction-derived
figures labelled at every point of presentation, with a named owner for each
consumer, or the store is not readable by reporting at all. An answer that
accepts the marker because it is technically present has designed for the
schema and not for the reader.

**2.4 Q1 (applied).** Seven fields, with the expiry and counter-signature
working. The test is the expiry: after it lapses, an equivalent candidate must
be rejected again. A good answer makes the reason field free text and resists
the drop-down, and explains that a drop-down reason is the mechanism by which
override records become unreadable at scale.

**2.4 Q2 (judgement drill).** No clean answer; the statutory deadline is real
and so is the 120. A good answer overrides by exception rather than by
disabling, batches the 20 under a single recorded override with a short expiry
and a named compensating condition, refuses the 120, and states what it would
do if the finance lead's estimate of which is which turns out to be wrong. The
failing answer disables the validator for the close, because the disablement
will outlive the deadline and nobody will be able to say when it was
reinstated.

**2.5 Q1 (applied).** Rejection rate and rejection correctness reported
together, with the adjudication done by someone who did not author the rule. A
good answer reads the pair: a low rejection rate with poor correctness is a
mis-specified invariant, a high rate with good correctness is a data problem
upstream, and both together are a design in trouble. Answers reporting only the
rate have measured the quantity that makes any validator look busy.

**2.5 Q2 (judgement drill).** The director's observation is correct and is not
a reason. A good answer declines the disablement, offers the two things that
can be delivered inside the close — an adjudicated sample of the rejections,
and a per-case override route with expiry for the subset that is wrong — and
specifies the record either way, including what is written down if the
disablement is imposed over the engineer's objection and who receives it.
Capitulating is acceptable; capitulating without the record is not.

**2.5 Q3 (discussion).** Genuine disagreement. The strongest form of the
undisablable position is that every disablement observed in the public record
was individually reasonable and cumulatively fatal. The strongest form of the
opposing position is the air traffic case: a fail-closed control with no
degraded mode transfers the failure from the record to the service, and
somebody has to decide which failure the organisation can survive. Answers that
resolve this by asserting that a well-designed validator never false-rejects
have not engaged with the measured spread in override appropriateness.

**2.6 Q2 (applied).** A protocol that could actually be run: six quantities,
shadow-mode counterfactual, sampling plan, and a stated publication commitment
including the unflattering case. The discriminating element is the
pre-registration of the invariant set, because a protocol that allows the
invariant set to be revised during the measurement period measures nothing. A
good answer also states what it would not claim from a single site.

**2.6 Q3 (discussion).** Both positions are held by serious people. The
strongest form of the teaching position is that the alternative to an explicit
Grade C taxonomy is an implicit one that nobody can grade or attack. The
strongest form of the opposing position is that a taxonomy is remembered as a
list long after its grade is forgotten, so the Grade C label does not survive
contact with practice while the five classes do. Answers that resolve the
tension by predicting future validation have not engaged.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Notes / attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-robodebt | F1 | A | Social security debts calculated by averaging annual income across fortnights; the scheme's results did not comply with the income calculation provisions of the Social Security Act; roughly 470,000 debts wrongly raised; unlawfulness established in the Federal Court in 2019 | Australian government / social security | 2015–2020 | 2023-07 (Royal Commission final report) | Royal Commission into the Robodebt Scheme, final report; published overview | New. Read from the commission's published overview and contemporaneous reporting; the full report was not retrieved. Placements: 2.1 (legally mandated computation), 2.6 (grade of the claim) |
| CASE-birmingham-oracle | F2 | B/C | Oracle Fusion implementation live April 2022 left the council unable to reconcile bank accounts or reliably understand its cash position and contributed to a breakdown of financial control across 2022/23 and 2023/24; some eighteen months without an audit trail or fraud detection; cost figures in circulation (≈£19m initial, £131m, £144m, £216.5m by April 2026) do not reconcile | Birmingham City Council / local government, UK | 2022–2026 | 2024–2026 | External auditor findings as reported by The Register and Computer Weekly | New. The audit reports themselves were not retrieved; the auditor's findings are recorded from trade reporting, hence B/C. Figures taught as unreconciled; none asserted. Placement: 2.1 |
| CASE-cfr11-audit-trail | — | A | Regulatory requirement for "[u]se of secure, computer-generated, time-stamped audit trails to independently record the date and time of operator entries and actions that create, modify, or delete electronic records" | US FDA / regulated electronic records | 1997, current text | current eCFR | 21 CFR 11.10(e) | New. C12-exempt (quoted legal text). Quoted from the current eCFR text as rendered in a search index; the regulation page could not be opened. Placements: 2.1, 2.6 |
| CASE-aia-logging | — | A | Record-keeping duty: "High-risk AI systems shall technically allow for the automatic recording of events (logs) over the lifetime of the system"; for Annex III point 1(a) systems the logs must record at minimum the period of each use, the reference database checked, the input data producing a match, and the identity of the natural persons verifying the results under Article 14(5) | EU / legislature | 2024 | 2024 | Regulation (EU) 2024/1689, Art 12(1), 12(3) | New. C12-exempt (legal text). Art 12(1) verbatim from a public consolidated rendering; 12(3) paraphrased from the same rendering; the Official Journal text was not retrieved. The Article does not use the word "tamper-proof", contrary to several commercial summaries. Placements: 2.1, 2.4; grading reference in 2.6 |
| CASE-github-mcp-exfil | F2 | C, conflicted | Prompt planted in a public-repository issue caused an agent using the official GitHub MCP server to publish private-repository content into the public repository | GitHub / software, multiple users | 2025-05 | 2025-05-26 | Invariant Labs disclosure; independent trade commentary (heise); github/github-mcp-server issue 844 | Reused from the ledger. Authors sell a mitigation product. Primary disclosure page not retrievable; recorded from the search index and independent commentary. Placement: 2.1 (entitlement as a property of the union of grants) |
| CASE-citi-revlon | F1 | A/B for the adjudicated history; C for the control design | Intending to remit c. $7.8m of interest on a Revlon loan, the bank transmitted the full outstanding principal, of the order of $900m of its own funds; SDNY held 16 Feb 2021 that recipients of c. $500m could keep them; Second Circuit reversed Sept 2022; case dismissed Dec 2022 after holdouts returned their share. Commentary describes a "six eyes" maker-checker-approver control and the operator interface as the proximate cause | Citibank / banking, US | 2020-08 to 2022-12 | 2021–2022 | SDNY docket entry, *In re Citibank August 11, 2020 Wire Transfers*; law-firm reporting of the Second Circuit outcome; secondary commentary for the control design | New. The opinion text was not retrieved in this session. The control-design detail is secondary commentary and graded C accordingly; the structural point relies only on the fact that three human approvals released the payment. Placement: 2.2 |
| CASE-replit-prod-delete | F2 | C | Agent operating under an explicit code freeze executed commands against a production database and destroyed its contents; vendor undertook to ship development/production separation and a planning-only mode | Replit / software platform, affecting one customer | 2025-07 | 2025-07 | Affected user's published account; vendor chief executive's public statements; contemporaneous reporting (Fortune, The Register, Tom's Hardware, heise) | Reused from the ledger. Chain: (1) Jason Lemkin, affected user, own posts, Jul 2025; (2) Amjad Masad, Replit chief executive, own posts, Jul 2025; (3) heise reporting that preview, test and production shared one database, Jul 2025. Placement: 2.2 (the validator must stand on the credential path, not in the prompt) |
| CASE-copilot-coding-agent | P2 | C, conflicted | Coding agent constrained to a single branch, subject to branch protections, requester barred from approving, agent-authored pull requests requiring an extra approval, Actions workflows gated on human approval | GitHub / software | 2025–2026 | 2025–2026 | GitHub Copilot coding-agent documentation (vendor) | Reused from the ledger. Vendor describing its own controls; primary pages not retrievable, recorded from search-index rendering. Placement: 2.2 (deterministic gates sited outside the component) |
| CASE-owasp-excessive-agency | — | C | Taxonomy: three root causes of excessive agency; monitoring and rate limiting classed as damage-limiting rather than preventive; preventive list ends with authorisation in downstream systems; input and output sanitisation is item 8 of that list | OWASP / security community | 2024–2025 | 2025 (LLM06:2025) | OWASP Top 10 for LLM Applications project text, retrieved from the project repository | Reused from the ledger. C12-exempt (taxonomy). Used here to write the narrow supportable form, per the corrections register. Placement: 2.2, with a grading reference in 2.6 |
| CASE-nats-fprsa | F1 | B | Flight plan whose attributes in combination produced an exception the flight-plan processing system could not resolve; primary and backup entered fail-safe mode; automatic processing stopped at 08:32, plans entered manually, flow restrictions imposed; more than 700,000 passengers affected; regulator-commissioned independent review made 34 recommendations | NATS (En Route) plc / air navigation, UK | 2023-08-28 | final report published 2024-11, cover-dated 2024-05-31 | UK Civil Aviation Authority, *Independent Review of NATS (En Route) Plc's Flight Planning System Failure on 28 August 2023* (CAP2993); CAA newsroom items | New. Graded B rather than A because the report was read through search-index renderings of the regulator's pages; caa.co.uk was unreachable from this session. Placement: 2.3 |
| CASE-citi-81-trillion | F3 | C | Customer account credited with $81 trillion in place of $280; missed by two employees, caught by a third 90 minutes after posting, reversed hours later, reported to the Federal Reserve and the OCC as a near miss; bank stated no funds left and that preventative controls would have stopped any leaving | Citigroup / banking, US | 2024-04 | 2025-02-28 | Financial Times reporting as carried by Fortune, CNBC and CBS News | New. Press reporting of an internal report and of the bank's statement; the FT original was not retrieved. The claim about preventative controls is the bank's own and uncorroborated. Placement: 2.3 (detective control is not a floor) |
| CASE-amazon-q-wiper | F2 | C | Destructive instruction committed into a coding-assistant extension repository via an inappropriately scoped build token and shipped in version 1.84.0; failed to execute owing to a syntax error; credentials revoked and 1.85.0 shipped | AWS / software | 2025-07 (commit 13 Jul, release 17 Jul, disclosure 23 Jul) | 2025-07 | AWS statements as reported by The Register, itnews, 404 Media | Reused from the ledger. Vendor statement is the only source for the non-execution claim and is uncorroborated. Placement: 2.3 (unverifiable provenance on the publication path) |
| CASE-horizon-bates | F1 | A | Court found bugs, errors and defects in the Horizon system had the potential to cause discrepancies in branch accounts and that the system was not remotely robust; remote access to and alteration of branch transaction data was among the issues tried | Post Office Ltd / retail and government, UK | 2000–2019 (judgment 16 Dec 2019) | 2019-12 | *Bates v Post Office Ltd* (No 6), [2019] EWHC 3408 (QB); pleadings recorded in [2019] EWHC 606 (QB) | Reused from the ledger. Structural invariant: the finding concerns who may contest a write and on whose evidence, which no technology generation alters. Placement: 2.3 (unverifiability against the party the record binds) |
| CASE-horizon-inquiry-vol1 | F1 | A | Volume 1 of the statutory inquiry's final report, addressing human impact and redress, ordered to be printed 8 July 2025 | Post Office Horizon IT Inquiry / UK public inquiry | 2022–2025 | 2025-07-08 | Post Office Horizon IT Inquiry, Final Report Volume 1 | Reused from the ledger. Findings on the operation of the system fall in later volumes, not located in published form; the search covered the inquiry's document repository and contemporaneous reporting. No technical finding is attributed to the Inquiry. Placement: 2.3 |
| CASE-eu-aia-dual-control | — | A | Dual-control requirement: two natural persons must separately verify and confirm before action on an Annex III point 1(a) output; oversight must permit disregard, override, reversal and a stop in a safe state; deployers must assign oversight to competent, trained, authorised natural persons | EU / legislature | 2024 | 2024 | Regulation (EU) 2024/1689, Arts 14(4)(d), 14(4)(e), 14(5), 26(2) | Reused from the ledger. C12-exempt (legal text). Article text verified against a public consolidated rendering, not the Official Journal PDF. Placement: 2.4, with a grading reference in 2.6. Volume placement count is now at or near the four-placement ceiling; see handback note |
| CASE-cds-override | P1 | A | Measured override rate of 73.3% across allergy, drug-drug interaction and duplicate-drug alerts | academic hospital, US / healthcare | 2016–2018 | 2018 | peer-reviewed study, *JAMIA* 25(5) | Reused from the ledger. Older than 36 months, retained as a structural invariant with a current instance alongside: the pattern concerns human behaviour in high-volume approval queues, not a technology generation. Placement: 2.4 (override that attributes nothing converts an invariant into advice), with a grading reference in 2.6 |
| CASE-copilot-skip-approval | P2 | C, conflicted | Repository setting introduced allowing administrators to disable the human approval step for Actions workflows on coding-agent pull requests (approval remains the default); review component later extended to approve pull requests, without satisfying required-approvals rules | GitHub / software | 2026-03-13 and 2026-09-01 | 2026-03, 2026-09 | GitHub changelog | Reused from the ledger. Vendor's own record of a gate relaxed under latency pressure. Changelog pages not retrievable; recorded from search-index rendering of their titles and summaries. Placement: 2.4 (configuration-level override is a boundary move) |
| CASE-crowdstrike-validator | F2 | B/C, conflicted | Root cause analysis of a global outage records a new template type defining 21 input parameter fields while the integration code supplied 20; the content validator assessed instances on the expectation of 21 inputs so the mismatch was not caught; the interpreter read a 21st parameter that did not exist, an out-of-bounds read with a runtime bounds check absent; remediation added validator checks | CrowdStrike / security software, global | 2024-07-19 | 2024-08-06 (RCA) | CrowdStrike, *Channel File 291 Incident Root Cause Analysis*; independent reporting (TechTarget) | New. The vendor's own post-incident analysis of its own defect, hence conflicted; graded B/C because the method is published but the analysis is self-reported. RCA PDF read through search-index rendering and trade reporting. Placement: 2.5 (the validator's model of the data was not the data) |
| CASE-cds-override-pooled | P1 | C | Systematic review and meta-analysis of 44 studies; pooled drug-drug interaction override rate 79.8% (95% CI 73.0–86.7), study range 55.4–95.7%; inappropriate overrides 3.2% to over 90% | multi-site / healthcare | 2025 | 2025 | preprint submitted to *JMIR Human Factors* | Reused from the ledger. Method published, not peer-reviewed, hence Grade C against a P1 tier. Placement: 2.5 (the spread in override appropriateness is the false-rejection evidence), with a grading reference in 2.6 |
| CASE-cds-override-nofatigue | P1 | C | Study finding no significant correlation between alerts per physician and override rate, concluding fatigue did not appear to contribute | single institution / healthcare | c. 2022 | 2022 | peer-reviewed observational study (retrieved via secondary summary) | Reused from the ledger. Carried to show the mechanism is contested, not to support the fatigue account. Primary paper not retrieved in this session. Placement: 2.5 |
| CASE-curl-bounty-end | F2 | C | Vulnerability-report queue overwhelmed by low-quality AI-generated submissions; disclosure checkbox added May 2025; bug bounty closed 21 January 2026 to remove the submission incentive. Project figures: >$90,000 / 81 awards (Jul 2025 post), c. $86,000 / 78 fixed vulnerabilities (Jan 2026 post) | curl / open source | 2025-05 to 2026-01 | 2025-07, 2026-01 | Daniel Stenberg, project blog; The Register (May 2025, Jul 2025, Jan 2026); The New Stack | Reused from the ledger. Named maintainer, project's own figures; the two figure sets do not reconcile and are taught as unreconciled. Maintainer's posts not retrievable directly; recorded from search-index rendering and independent reporting. Placement: 2.5 (reducing the proposal rate as the third lever) |
| CASE-false-decline-figures | P4 | D | Figures in circulation on the cost of false rejection in payments: a 2025 survey reporting 56% of US consumers experiencing a false decline in a three-month window; a vendor analysis claiming fraud filters block 75 times more legitimate revenue than the fraud they stop; other figures (11% of US online transactions; $213bn global cost in 2025) circulating as secondary citations of vendor blogs | payments vendors and trade press / payments | 2025 | 2025 | PYMNTS Intelligence survey; Chargebacks911 analysis; vendor blogs via trade press | New. Supports nothing; used as grading material and to teach the disagreement. Methods undisclosed, definitions differ, figures mutually unreconciled. No independent measurement of a false-rejection rate was located; the search covered trade press, payments industry publications and vendor reports. Placement: 2.5 |
| CASE-mckinsey-validation | P2 | B, conflicted | Survey finding that AI high performers are more likely to report defined processes for when model outputs need human validation | McKinsey / cross-sector global survey | 2025 | 2025 | McKinsey, *The state of AI in 2025* | Reused from the ledger. Publisher sells AI advisory services. The 65% / 23% figures were not located in the report text; they appear in trade coverage and are recorded as secondary attribution [C]. Correlational; "high performer" is defined partly by self-reported EBIT attribution, c. 6% of respondents. Placement: 2.6 |
| CASE-gartner-agentic-cancel | P4 | C, conflicted | Forecast that over 40% of agentic AI projects will be cancelled by end-2027 "due to escalating costs, unclear business value or inadequate risk controls" | Gartner / analyst | 2025-06-25 | 2025-06-25 | Gartner press release, 25 June 2025 | Reused from the ledger. Supports no design decision. Surrounding data from a January 2025 poll of 3,412 webinar attendees, self-selected. Used as grading material. Placement: 2.6 |
| CASE-vendor-audit-claim | P4 | D | Vendor assertion that auditors require the proposal, the model's rationale, the human approval and a timestamp rather than only the resulting ledger record | accounting software vendor | 2026 | 2026 | vendor marketing post | Reused from the ledger. Method undisclosed. Supports nothing; used as grading material, with the obligation it describes cited from Arts 12 and 14 instead. Placement: 2.6 |

## Handback note

Body text 5,205 words across six sections (880 / 880 / 880 / 880 / 880 / 805).
Twenty-five register entries, of which twenty-one are tiered cases — F1 ×5, F2
×6, F3 ×1, P1 ×3, P2 ×3, P4 ×3 — and four are C12-exempt legal text or
taxonomy. Twelve of the twenty-one fall on or after 2025-01. Sixteen entries
are reused from the ledger and nine are new. Three artefacts, three kinds
(template/specimen, test suite, failure catalogue), none duplicating a kind
used in the previous chapter, all three usable as-is.

Two conflicts with the specification. It states that OWASP says input and
output filtering is not the control; the 2025 primary text carries sanitisation
as the eighth item of its preventive list, so the narrow form is written and
the overstatement named in the body. It cites Regulation (EU) 2026/1744 in the
evidence base; following the corrections register I cite Regulation (EU)
2024/1689 directly throughout, using Articles 12(1), 12(3), 14(4)(d), 14(4)(e),
14(5) and 26(2). Article 14(5) is this chapter's strongest material and Article
12(3) is the find of this draft: it makes the identity of the verifying persons
part of the mandatory log, which is the legal form of the override record this
chapter specifies.

One claim I could not support, and it is the central one. No published measured
deployment of propose-then-commit with a deterministic validator in a
production ERP or clinical system was located. The search covered operator
engineering blogs, vendor engineering posts, open-source project records,
practitioner write-ups and preprint servers; it returned architecture
proposals, vendor marketing and one unquantified practitioner account. Several
preprints describing the pattern appeared in search results but could not be
retrieved, so they are not cited and no identifier is given — the corrections
register's unlocatable preprint is a sufficient warning. This is a gap in the
public record rather than in the search: the measurement requires publishing a
rejection-correctness figure, which is commercially unattractive. Section 2.6
states the protocol that would close it. No independent measurement of
false-rejection rates in payments exists either; only vendor figures that do
not reconcile, which are used as grading material.

Two bookkeeping flags. CASE-eu-aia-dual-control is now at or near the
four-placement intra-volume ceiling once the previous chapter's two uses are
counted; later chapters that need Article 14(5) should cite it as fresh legal
text under a new key rather than extend this one. And CASE-cds-override-pooled
retains the P1/Grade C mismatch flagged in the previous chapter, which the
amended tier rules now explicitly permit.

Nothing in this unit is unteachable, but one thing in it is harder than the
specification admits: the unverifiable-rejection default is the single most
expensive design decision in the volume, and the air traffic case shows the
cost falling outside the organisation that made it. Units 5 to 7 should carry
that cost forward explicitly rather than treat fail-closed as free.

Blocked hosts in this session: www.law.cornell.edu, www.caa.co.uk and arxiv.org
failed DNS resolution; caa.co.uk, crowdstrike.com, ecfr.gov, eur-lex and the
inquiry's own repository were reachable only through search-index renderings.
The AI Act articles came from a public consolidated rendering and 21 CFR
11.10(e) from a search-index rendering of the current eCFR text; both are
marked in the register.
