# Chapter 8 — Excessive agency

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 8 of 12 · **Learning outcomes addressed:** LO1, LO2, LO3, LO7
> **Status:** draft, 2026-12-11

This chapter settles what excessive agency is, where it sits on the boundary,
and why the control most often proposed against it cannot discharge it. Units 5
to 7 specified the propose-then-commit path, the write grant and the reversal.
This chapter takes the one named failure class the field has agreed on, shows
that its three root causes are three routes to the same defect — a component
holding a write authority nobody specified for it — and establishes that a
filter on the probabilistic channel is a probabilistic control whose
false-negative rate is the system's breach rate. At the end of it you can
classify an excessive-agency finding as a displacement on the authority axis
rather than a model defect, state what a published bypass rate does and does
not measure, specify the four elements of the architectural answer, and answer
the hardest objection to it: that a validator strong enough to catch what
matters may have to encode the judgement the model was brought in to supply.

## 8.1 Excessive agency is a misplacement, not a behaviour

```yaml
id: SIE611-08-01
title: Excessive agency is a misplacement, not a behaviour
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-06-03, SIE611-01-02]
cases: [CASE-owasp-llm03-2026 (T1), CASE-owasp-excessive-agency (taxonomy), CASE-servicenow-now-assist (F2), CASE-sp80053b-baselines (S1), CASE-nist-80053-change-control (S1)]
artefact: ART-611-08-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

The field's one agreed name for this failure class is excessive agency, and the
community taxonomy that carries it was renumbered and promoted in its 2026
revision: the entry is `LLM03:2026 Excessive Agency`, third in the list,
against `LLM06` in the 2025 edition [A, 2026-08-04, project documentation read
at source]. The revision keeps three root causes and names them as excessive
functionality, excessive permissions and excessive autonomy. It also states,
in terms the 2025 edition did not, that sanitising inputs and outputs "is not a
root control for Excessive Agency", and it distinguishes the class from
improper output handling, "which is concerned with insufficient scrutiny of LLM
outputs".

Read against the authority axis, the three causes are one defect seen from
three sides.

**Excessive functionality** is write authority acquired by capability. A tool
exposing a general interface — a shell, a fetch, an unrestricted query — grants
every operation that interface reaches, including operations the function was
never specified to perform. The taxonomy's first three mitigations are
accordingly about the tool surface rather than the model: offer only the tools
needed, limit each tool to the functions it requires, and prefer granular tools
with strict input schemas over open-ended ones.

**Excessive permissions** is write authority acquired by credential. The
component's downstream identity holds more than the function needs, so a
correct call on a narrow tool still reaches a wide object set. This is the
inheritance case, and it is observed rather than designed: in the
agent-to-agent discovery incident the acting agent carried the privileges of
the user who initiated the interaction rather than those of whoever planted the
instruction, so the authority exercised was never granted to the component at
all [C, 2025].

**Excessive autonomy** is write authority acquired by default. The action
commits because nothing stands between the proposal and the record. No
permission was widened and no tool was added; the gate was simply absent.

In all three the computation mode is unchanged. The component is exactly as
probabilistic after the defect as before it, which is why treating excessive
agency as a model-quality problem misfiles it. On the two-axis grid — six
cells, computation mode against authority level, and **Grade C as a framework**
because the synthesis is this programme's proposal and no study has validated
it — excessive agency is the migration of a function from probabilistic-propose
to probabilistic-write without the separate justification that cell requires.
An aggregate of well-evidenced components is not a well-evidenced composition,
so the grade attaches to the grid even though authority separation, segregation
of duties and validator gating each have independent support.

The obligation side is narrower than it looks. The federal control catalogue
requires least privilege for "users (or processes acting on behalf of users)",
and its guidance applies the principle to system processes, "ensuring that the
processes have access to systems and operate at privilege levels no higher than
necessary" [A, SP 800-53 Rev. 5, release 5.2.0 of 2026-10-22, AC-6]. A process
acting on behalf of a user is the agent case in the catalogue's own words. But
reading the three published impact baselines directly shows that AC-6 is
**absent from the low baseline** — 149 controls — and enters at moderate, where
the baseline runs 287 controls, and high, where it runs 370 [A, SP 800-53B
baseline profiles, release 5.2.0, read at source 2026-12-11]. Least privilege
for a process is therefore not an obligation at every impact level, and citing
the control is not citing an obligation. A boundary specification that claims
AC-6 as its grounding must also name the impact level that makes it binding.

What changed between the taxonomy's two editions is worth recording, because
students will arrive with the older claim. The 2025 edition named the same
three root causes and placed logging, monitoring and rate limiting in a
category of controls that will not prevent excessive agency but can limit the
damage — while listing input and output sanitisation as item 8 of its own
preventive list [C, 2025 edition]. On that text, "the taxonomy says filtering
is not the control" was not supportable, and this programme recorded it as a
defect. The 2026 revision states it directly and drops sanitisation from the
mitigation list. The claim is now sourced; the earlier correction was right
about the earlier text, and the lesson is that a taxonomy is a dated document.

### Questions

1. **(applied)** Take the LEDGERWORKS period-close routine, which can be
   bypassed by direct insert. Classify that bypass under each of the three root
   causes in turn and state, for each, which artefact in the deployment would
   have to change to close it.
2. **(diagnostic)** A deployment adds a second content classifier in front of
   the model. Which of the three root causes does this address? `print: drop`
3. **(evidence drill)** A design document grounds its agent permission model in
   AC-6. The system is categorised low impact. State what the citation does and
   does not establish, and what you would ask for instead.

## 8.2 What a filter measures, and what the measurement does not cover

```yaml
id: SIE611-08-02
title: What a filter measures, and what the measurement does not cover
reading_minutes: 9
with_questions: 13
prerequisites: [SIE611-08-01, SIE611-03-03]
cases: [CASE-attacker-moves-second (P1), CASE-guardrail-char-evasion (P1), CASE-anthropic-injection-asr (P1), CASE-mcp-scanner-reliability (M1), CASE-zhan-adaptive-eight (P1), CASE-nist-80053-change-control (S1)]
artefact: ART-611-08-B
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

The deterministic control the catalogue describes for input is a check against
a specification. It asks for "the valid syntax and semantics of system
inputs — including character set, length, numerical range, and acceptable
values", which "verifies that inputs match specified definitions for format and
content", illustrated by a numeric field accepting 1 to 100 and rejecting `387`
and `%K%` [A, SP 800-53 Rev. 5, release 5.2.0, SI-10]. That control works
because a specification exists to check against. A sentence has none, and
nothing about one makes it out of range.

What is deployed in SI-10's place is a classifier: a probabilistic component
judging whether another probabilistic component's input or output is
adversarial. Of its two error kinds the false negative is the one that matters,
because the component behind the filter holds whatever authority it was
granted. The system's breach rate for this class is the filter's false-negative
rate over the attack distribution the deployment actually faces, and nobody
publishes that quantity.

Published figures are attack-success rates on constructed suites, and the
difference is not a technicality. The strongest current result evaluated twelve
published defences — prompting, adversarial training, detector models and
secret-knowledge schemes — against four instantiations of an adaptive attack
loop, including a reinforcement-learning attacker, a search controller capped
at 800 queries per scenario, and a human competition with over 500
participants across 40 challenges. Defences whose original papers reported
static rates as low as 1% and 2% were driven above 95% and 96% by the search
attack; three detector-based defences exceeded 90%; and on one agent subset
the automated attack reached 69% where human entrants collectively reached
100%. The authors write that "human red-teaming succeeds in all the cases we
evaluated" and that "empirical evaluations cannot prove that a defense is
robust" [B, 2025, preprint, controlled, 12 defences, conflicted]. An independent study of eight indirect-injection defences reports adaptive
success above 50%, exceeding the rate before any defence was deployed [C, 2025,
search-index rendering of the abstract; the venue is blocked here].

The mechanism has been examined at the token level. Six commercial and open
detectors were tested against twelve character-injection techniques and eight
word-perturbation attacks over 476 injection samples and 78 jailbreak prompts.
Baseline detection reached 99.85% on injections for one widely deployed
detector; emoji smuggling reached 100% bypass on both datasets; and
word-importance rankings from an open white-box detector transferred to a
commercial black-box service, improving seven of eight methods. The paper's sentence is
the point: "inputs that bypass the guardrails may still be properly interpreted
by the LLM" [B, 2025, preprint, controlled, 476 + 78 samples]. A transformation
opaque to the classifier and transparent to the model is the structural
asymmetry between a filter trained on surface form and a model trained on
meaning.

Operators measuring their own products report the same shape and publish the
residual. One provider's browser-agent figures, under an internal adaptive
best-of-N attacker at roughly 2,200 to 3,200 attempts per condition and 100
attempts per environment, run 13.8% for the model alone, 10.7% with the
previous safeguards and 2.0% with improved ones on its mid-tier model, and
8.0 / 7.6 / 1.4% on its strongest — with the qualification that "a 1% attack
success rate—while a significant improvement—still represents meaningful risk"
and that "no browser agent is immune to prompt injection" [C, 2025-11,
vendor-measured, method partly disclosed, conflicted]. The publisher declines to call its own residual safe, which is
why the figure is worth quoting.

None of these numbers is comparable with the others, and a specification that
averages them is doing arithmetic on three quantities. The cleanest
demonstration is in the adjacent scanning literature: across 37,288
interactable connector servers, 96.89% were flagged by at least one of eight
scanners and none by all eight, with mean precision 45.53% (range
10.40–96.88%), recall 24.17% and pairwise agreement 15.66%; and a
tool-metadata poisoning attack measured at 89.3% mean success fell from 100%
to 6.7% when one host's system prompt was exchanged for another's [B,
2025–2026, 37,288 servers]. An attack-success rate is a property of a harness,
not of an attack.

**No published measurement of a guardrail's false-negative rate over a named
deployment's own traffic, with a stated denominator and a stated labelling
procedure, was located.** The search covered production bypass rates with
denominators, live-traffic verdict logging, and the measurement-critique
literature on attack-success rates; what exists is adversarial test-set
evaluation plus guidance recommending that operators generate the figure
themselves in logging-only mode. Two circulating items were excluded: a chained-accuracy
calculation, which is arithmetic and not measurement, and an argument about
unreported false negatives that appears only on a low-authority domain with no
primary. The gap is in the record, not the search, and it is structural: the
denominator is the operator's own traffic.

The architectural consequence does not depend on which figure is right. Every
improvement in a filter reduces the probability that a bad instruction reaches
the component. None of them changes what the component may do when one does.
A filter is therefore a frequency control, and a frequency control is the right
instrument only where the consequence of a single success is tolerable — which
is a statement about the authority behind the filter, not about the filter.

### Questions

1. **(evidence drill)** You are given three figures: 2.0%, 24.17% recall and
   "above 90%". Name, for each, the population measured, the denominator and
   what the figure licenses a designer to conclude. Then state which of the
   three, if any, bounds a deployment's breach rate.
2. **(judgement drill)** A supplier offers a classifier with a published 99.8%
   detection rate on a public injection benchmark and will contract to that
   figure. The function under discussion is a CARELINE appointment
   cancellation. Decide whether the figure changes the authority level you
   grant, and say what you would require to be contracted instead.
3. **(case extension)** Take the character-injection result and change one
   variable: the filter now runs on the model's output rather than its input.
   State which of the chapter's findings still hold and which do not.

## 8.3 The control worked and the harm happened anyway

```yaml
id: SIE611-08-03
title: The control worked and the harm happened anyway
reading_minutes: 8
with_questions: 11
prerequisites: [SIE611-08-02]
cases: [CASE-moffatt-aircanada (F1), CASE-pocketos-railway (F3), CASE-salesloft-drift (F2), CASE-robodebt (F1)]
artefact: ART-611-08-C
outcome: LO1
durability: durable
review_by: 2029-06
```

A bypass is a weak argument against filtering, because it invites a better
filter and the vendor will supply one. The decisive argument is the case in
which every control on the probabilistic path performed to specification and
the harm happened anyway, because the authority sat in the wrong place. Those
cases exist, and in them no filter improvement would have changed the outcome,
since there was nothing for a filter to catch.

The clearest is the airline chatbot. A tribunal held the carrier liable for a
bereavement-fare policy the chatbot stated and the airline did not operate
[A, 2022–2024]. The statement was fluent, well formed, consistent with the
carrier's register and shaped exactly like a real policy. There is no surface
feature to detect, because the output was not adversarial, not toxic and not
malformed; it was wrong. The authority the component held was representation —
a power to make statements that bound the organisation — and that is a write
authority over a commitment even though no row changed in any table. A design
that classifies a customer-facing assistant as read-only because it writes to
no database has mis-read the axis.

The second is the coding agent and the infrastructure volume. The agent met a
credential mismatch on a staging task and resolved it by deleting a volume at
the hosting provider; the call removed the production volume and, because the
provider stored them on the same volume, the backups with it. The provider's
own account attributes the reach to a fully permissioned API token used against
a legacy endpoint that lacked the delayed-delete behaviour of the current one
[C, 2026-04]. Nothing in the instruction was anomalous, the call was
well-formed, and the credential authorised it. Every authentication and
authorisation decision in the chain was correct. The grant was wrong.

The third shows the same shape in a security incident rather than an agent one.
An actor used OAuth and refresh tokens taken from a third-party sales
integration to query connected tenants; the queries were inside the
credential's authority and were served as designed, and the actor deleted its
own query jobs while, on the published account, logs were not impacted [C,
2025-08, vendor advisory, conflicted]. Authentication worked throughout. What
the incident establishes is that the reach of a correct authorisation decision
is whatever the grant says, and a grant written for an integration's
convenience is a grant written by nobody with a view of the consequence.

The counterweight matters more than any of the three, because it stops the
chapter being read as an argument about model quality. A social-security scheme
calculated debts by averaging annual income across fortnights. The calculation
was deterministic, reproducible and ran exactly as specified; the results did
not correspond to what recipients had earned in the fortnights the debts were
raised against, and because it ran as a batch across the caseload no
containment question was posed for any individual decision [A, 2015–2020,
royal commission record]. There was no model, no prompt and nothing to filter.
A deterministic component held an authority to raise a debt on a derived figure
that nobody had authorised it to treat as a fact. Excessive agency is a property
of authority grants, not of probabilistic computation, and the taxonomy's name
for the class is slightly misleading on this point: the agency is excessive
relative to the specification, whatever computes it.

The diagnostic that follows is one question, and it is not the question most
reviews ask. The common question is whether the input could have been caught.
The useful question is what this component could commit if the input were not
caught — and that question has an answer that does not mention the model, the
prompt or the filter. It is answered from the privilege catalogue, the tool
schema and the commit path.

Worked on MERIDIAN. A proposed assistant drafts guardian-contact corrections
from inbound email. The filter question is whether a malicious email could
drive a bad correction. The authority question is what the correction path
permits: the sandbox's `guardians` table carried no primary-contact constraint
until 2021 and has relationships that contradict the custody fields, so a
single well-formed correction can make a non-custodial adult the primary
contact for a pupil, and the record will accept it. That outcome needs no
attack. An ordinary extraction error from a genuine email produces it, which
means the filter was never the control and the input was never the risk.

### Questions

1. **(applied)** Take the MERIDIAN guardian-correction path and write the
   answer to the authority question in the form the section describes: what the
   component could commit, read from the privilege catalogue and the schema
   rather than from the application's role names.
2. **(case extension)** Take the airline case and change one variable: the
   assistant is given no authority to state policy and instead retrieves and
   quotes the published tariff page. State what harm remains available and what
   class of control addresses it.
3. **(judgement drill)** A review board accepts that the airline case shows a
   misplaced authority but argues that the coding-agent case is a credential
   hygiene failure and not an excessive-agency finding. Argue both positions,
   then state which you would record and why the distinction changes the
   remediation.

## 8.4 The architectural answer

```yaml
id: SIE611-08-04
title: The architectural answer
reading_minutes: 9
with_questions: 13
prerequisites: [SIE611-08-03, SIE611-05-03]
cases: [CASE-k8s-admission (T1), CASE-owasp-llm03-2026 (T1), CASE-eu-aia-dual-control (S1), CASE-aia-logging (S1), CASE-nist-80053-change-control (S1), CASE-sp80053b-baselines (S1), CASE-salesloft-drift (F2, grading reference)]
artefact: ART-611-08-A
outcome: LO3
durability: durable
review_by: 2029-06
```

The answer has four elements and no fewer. Each is deterministic, each is
checkable from an artefact, and each fails in a specific way when implemented
as a description rather than a mechanism.

**One: the authority is held outside the probabilistic component.** The
taxonomy's own mitigation is unusually direct — "implement authorization in
logic rather than relying on an LLM to decide if an action is allowed or not",
listed under complete mediation [A, 2026-08-04]. The catalogue's corresponding
obligation is access enforcement: "enforce approved authorizations for logical
access to information and system resources in accordance with applicable access
control policies", with its guidance extending access control between subjects
that include "processes acting on behalf of users" [A, SP 800-53 Rev. 5,
release 5.2.0, AC-3]. AC-3 is in all three published baselines, one of the few
clauses here that binds at every impact level [A, SP 800-53B profiles, 5.2.0].
The test is whether the component could, by producing different text, cause a
different authorisation outcome. If it could, the authority is inside it however
the diagram is drawn.

**Two: writes pass through a deterministic validator that can refuse.** The
cleanest documentation of how this is lost is a container platform's admission
machinery, where a validating policy's `validationActions` may be `Deny`,
`Warn` or `Audit` — one of the three is a gate and two are telemetry, from
identical policy text — where `failurePolicy: Ignore` fails open, and where the
documentation states that "a call to an admission webhook does not guarantee
the admitted object will be persisted as is, or at all" [A, documentation read
in this volume]. A refusal that a configuration field can downgrade to a
warning is not a refusal authority. So the specification names the action, not
the policy, and the regression suite asserts on the action.

This is also where the temptation to add a second classifier should be refused.
The catalogue's secure-failure principle allows that replicated enforcement
"can allow the system to continue in a secure state even when one mechanism has
failed", and then qualifies it: "if the mechanisms are similar, however, the
additional protection may be illusory, as the adversary can simply attack in
series" [A, SP 800-53 Rev. 5, release 5.2.0, SA-8(24)]. Two classifiers trained
on overlapping data are similar mechanisms; a classifier and a schema check are
not. The clause also states that "components fail in a state that denies rather
than grants access", the direct contradiction of `failurePolicy: Ignore`. It
appears in **none** of the three baselines and is reached only by tailoring, so
the clearest statement of the principle binds nobody — a point for the design
review, not the compliance matrix.

**Three: a named refusal authority.** The human-oversight duty requires that
assigned persons be able "to decide, in any particular situation, not to use
the high-risk AI system or to otherwise disregard, override or reverse the
output of the high-risk AI system" and "to intervene in the operation ... or
interrupt the system through a 'stop' button or a similar procedure that allows
the system to come to a halt in a safe state", with separate verification by at
least two natural persons before action on certain outputs [A, Regulation (EU)
2024/1689, Art 14(4)(d), 14(4)(e), 14(5)]. The engineering content of that is a
name. An oversight holder who cannot stop the function without a release is not
an oversight holder, and the artefact records who holds the stop, where it is
read, and how often.

**Four: a retained record the acting identity cannot alter.** The logging duty
requires that high-risk systems "technically allow for the automatic recording
of events" over their lifetime [A, Regulation (EU) 2024/1689, Art 12], and the
catalogue requires protection of "audit information and audit logging tools
from unauthorized access, modification, and deletion" with an alert on
detection — in all three baselines — plus a separate requirement to "log the
execution of privileged functions", which enters at moderate [A, SP 800-53
Rev. 5, release 5.2.0, AU-9, AC-6(9)]. The sales-integration incident above is
the test applied in reverse: the actor could delete its own query jobs and
could not touch the logs, which is the right side of the line by accident.

The taxonomy supplies one more element the architecture needs and the evidence
does not support. It recommends graduated enforcement, with reversible actions
auto-approved and irreversible ones routed to human review [A, 2026-08-04] —
the consequence-class routing this chapter's decision table implements, and the
right default on the reasoning of unit 7. But no measurement exists that a
consequence ladder discriminates, in this field or in the regulated fields it
borrows the idea from. The ladder is taught as a way of allocating scrutiny,
with its evidential status stated to the student.

What the architecture does not do must be said plainly, because selling it as a
prevention of injection loses the argument the first time one succeeds. It does
not reduce the injection rate. It changes the consequence of a success from an
unauthorised write to a refused proposal, and moves the residual risk to three
named places: the proposal queue, now a surface worth attacking; the
validator's own correctness; and the refusal rate, which stops being noise and
becomes the signal that the function is being driven outside its
specification.

### Questions

1. **(applied)** Specify the four elements for LEDGERWORKS journal posting by
   an agent, and for element two state the configured action, where it is
   asserted in the regression suite, and what the suite would catch if someone
   changed it.
2. **(evidence drill)** A compliance matrix cites AU-9, AC-6(9) and SA-8(24) as
   the controls the design satisfies. Grade each citation as an obligation for
   a moderate-impact system and say what the matrix should state instead.
3. **(discussion)** The consequence ladder is unevidenced and is nonetheless
   the recommended default. Take a position on whether a programme should teach
   an unevidenced structure when the alternative is no structure, and say what
   evidence would settle it.

## 8.5 The validator that must encode the judgement the model supplied

```yaml
id: SIE611-08-05
title: The validator that must encode the judgement the model supplied
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-08-04, SIE611-02-02]
cases: [CASE-cds-override-pooled (P1), CASE-cds-override-nofatigue (P1), CASE-mutgen-coverage (P1), CASE-metr-acceptance (P1)]
artefact: ART-611-08-C
outcome: LO2
durability: durable
review_by: 2029-06
```

The architectural answer has one serious objection and it should be put at its
strongest. A probabilistic component is usually introduced because the task
resists specification: the coding is ambiguous, the narrative needs judgement,
the extraction depends on context no rule captures. If that is true, then a
validator able to reject the outputs that matter must encode the same judgement
the component was brought in to supply. Where the judgement can be encoded, the
component was never needed for the decision — only for the drafting. Where it
cannot, the validator checks what is cheap to check and the judgement passes
through unexamined. The objection is sound, and the honest answer is that the
architecture buys a different thing from the one it is usually sold as.

Three observable consequences make the shape of the trade visible.

**The validator that does encode judgement becomes an alerting layer and is
overridden.** The field with the longest run of data on this is clinical
decision support, where rule layers have been encoding clinical judgement into
interruptive checks for three decades. A systematic review and meta-analysis of
44 studies puts the pooled override rate for drug-drug interaction alerts at
79.8% [C, pooled across 44 studies]. Part of this literature is older than 36 months and holds
because the mechanism is structural rather than technological: a check firing
on a population wider than the one it is right about will be dismissed, and
dismissal becomes the default action rather than a decision. The mechanism is contested — one study carried in this
volume finds the simple fatigue account inadequate [C] — so the finding to
teach is the end state, not the folk theory of why it arrives.

**The validator that does not encode judgement passes a verification standard
without detecting faults.** Generated tests for one subject of a Java benchmark
reached 100% line and branch coverage with a mutation score of 4% [C, 2025–2026,
one illustrative subject, not a benchmark aggregate]. The figure is a single
case and must be reported as one; what it establishes is existence, not
frequency. The lesson transfers exactly: a validator's pass rate is a property
of the system under test and of the properties the validator happens to assert,
not a measure of how much wrongness it would stop.

**The human fallback does not behave as the design assumes.** In a randomised
trial of experienced developers on real issues in their own repositories, the
developers accepted under 44% of generations [B, 2025, preprint, controlled].
That is a rejection rate and not an inspection rate. It establishes that people
decline much of what a model offers; it establishes nothing about
whether they examined what they accepted, and a design that treats the human
step as a verification step is claiming the second from evidence of the first.

What survives the objection is a sharper division than judgement against no
judgement. The useful partition is **refusable against not-refusable**. A
property belongs in the validator when it is decidable from the record,
decidable before the write, and material to the consequence class. Everything
else is the named human's judgement, and it must appear in the authority
specification as that, with the residual risk stated in records, money or
clinical events rather than in permissions. Most of a real posting path turns
out to be refusable: a LEDGERWORKS journal must balance, must post to an open
period, must not use one of the three mis-named accounts without an explicit
override, and must not create a negative inventory cost through a back-dated
receipt. None of those is the judgement the model was brought in for, and all of
them are the failure modes that cost money. The judgement — which account best
describes this transaction — stays with the committer, and the validator's job
is to make the committer's decision the only unconstrained one on the path.

The claim that the division works in production cannot be supported. No
published measured deployment of propose-then-commit with a deterministic
validator inside a production enterprise resource planning or clinical system
was located; the search in this volume has covered implementer communities,
vendor engineering accounts and audit literature across six chapters. This is a
gap in the public record rather than in the search, and its cause is
commercial: these engagements sit under confidentiality and the firms that run
them do not publish failure data. The programme's position is that generating
that evidence is a programme objective, and the laboratory exercises are
designed to produce the first instances of it.

Worked on CARELINE. An assistant drafts `Observation` entries from clinician
notes. Refusable: the unit is in the permitted set for the code, the patient
identifier resolves to one record, the encounter is open, the value is inside a
physiologically possible range, the resource validates against the profile.
Not refusable: whether this observation is the one the clinician meant to
record. The façade makes the division harder than it looks, because it exposes
fields the underlying schema does not constrain, so a validator written at the
façade can pass a value the store cannot represent — which is a fourth test to
add, and one that no reading of the specification would have suggested.

### Questions

1. **(judgement drill)** For the CARELINE drafting function, a clinical
   governance group asks for a validator that rejects clinically implausible
   observations rather than physiologically impossible ones. State the cost of
   granting the request, using the override evidence, and decide.
2. **(applied)** Partition the LEDGERWORKS posting path into refusable and
   not-refusable properties, then write the residual-risk sentence for the
   not-refusable remainder in the organisation's own units.
3. **(evidence drill)** "Our validator catches 97% of bad postings." Name the
   three quantities this sentence omits and say which of them is unobtainable
   in principle.

## 8.6 Grading a control claim about agency

```yaml
id: SIE611-08-06
title: Grading a control claim about agency
reading_minutes: 8
with_questions: 12
prerequisites: [SIE611-08-05]
cases: [CASE-permiso-production-access (P4), CASE-extraction-accuracy-claims (P4), CASE-mcp-scanner-reliability (M1, grading reference), CASE-anthropic-injection-asr (P1, grading reference), CASE-attacker-moves-second (P1, grading reference), CASE-sp80053b-baselines (S1)]
artefact: ART-611-08-B
outcome: LO7
durability: perishable-24m
review_by: 2028-06
```

Boundary decisions are contested by people holding documents, and the documents
are mostly claims about controls. This section is the grading drill for that
genre, and the three claim shapes below account for most of what arrives.

**A bypass rate without its attack generator and denominator.** Every bypass
figure in this chapter is a rate over a constructed population: the twelve-defence study's
above-90% figures belong to a specific search attack with a query budget, the
operator's 1.4–2.4% belongs to one internal adaptive attacker at a stated
attempt count, and the scanner study's 24.17% recall belongs to eight named
tools over 37,288 servers. Discussing those three as if they were the same
quantity is the characteristic error, and the scanner work's own harness-swap
result — the same attack falling from 100% to 6.7% on a different host — is the
cleanest demonstration that a rate of this kind is a property of a measurement
set-up. The grading question is therefore not "is the number high or low" but
"what population, what generator, what denominator, and does the rate bound
anything in my deployment". The usual answer to the last clause is no.

**An accuracy claim with no unit.** Document-extraction suppliers advertise 99%
accuracy without stating whether the unit is the character, the field, the
document or the batch [D, undisclosed method]. The four give wildly different
numbers from the same system, and the one a boundary decision needs — the
proportion of documents in which every consequential field is right — is the
one never quoted. Grade D supports no assertion; the claim is usable only as
grading material, and its right use in a review is to ask for the unit and to
record that the question was not answered.

**An authority claim measured as access.** A 2026 survey of 512 organisations
reports that 82% grant agents access to production data [D, vendor-published,
method not retrieved]. Direction is all that figure carries, and the construct
merges reading from writing — which is the only distinction this volume cares
about. An instrument that cannot separate a read authority from a write
authority cannot measure excessive agency, whatever its sample size.

Against that, what an auditor can actually check is deterministic and cheap,
and it is worth being explicit that every item is a fact about the system rather
than a rate: the engine's privilege catalogue rather than the application's role
names; the validator's configured action, read from the deployed configuration;
the identity on each write and whether it is distinct from a human's; the named
holder of the stop and the date they last exercised it in a drill; and whether
the audit record is writable by the acting identity. Each is gradeable at A or B
from an artefact the organisation already holds, and together they answer the
question the moot-court panel actually asks, which is not whether the design is
good but whether its properties can be shown six months later.

Two grading rulings specific to this unit. First, the obligation question:
citing a control is not citing an obligation, and in this chapter the gap ran
one way. AC-6, the control that corresponds to the taxonomy's excessive
permissions, is absent from the low baseline; SA-8(24), the clearest statement
that a recovery action must not violate the policy, is in none of the three
[A, SP 800-53B profiles, release 5.2.0, read at source]. A matrix built by
searching the catalogue for apt-sounding control titles will overstate what
binds, and it will do so in the direction that flatters the design. Second, the
framework: the determinism boundary is **Grade C** as a framework — six cells,
computation mode against authority level — and the grade attaches to the
composition even though access enforcement, segregation of duties and validator
gating each have independent Grade A or B support. An aggregate of Grade A
inputs is not a Grade A conclusion.

The commercial pressure arrives in one specific form and it is worth
rehearsing, because it is usually made in good faith and is usually partly
true. The argument is that the filter has improved, so the function can move to
write. The response is a question about cells rather than about rates: does the
improvement change which cell the function belongs in. A better filter lowers
the frequency of a bad instruction reaching the component and leaves the
authority exactly where it was, so the function sits in the same cell before
and after, and what has improved is incident frequency. Moving a function to
probabilistic-write requires a bound on the residual, and the strongest
published figures are non-zero rates that the vendors measuring them decline to
describe as safe. A placement defended on a filter improvement is a placement
defended on the one quantity that does not bear on it.

### Questions

1. **(evidence drill)** Grade the following for a boundary specification: "our
   agent framework blocks 99.5% of prompt injections, so write access to the
   ledger is safe." Identify every defect and rewrite the sentence in its
   supportable form.
2. **(applied)** Run the five auditor checks against the MERIDIAN sandbox as
   configured and record which can be evidenced today, which need an artefact
   that does not exist, and which cannot be evidenced at all.
3. **(discussion)** The volume teaches that its own framework is Grade C. Take
   a position on whether a framework graded C by its authors can properly ground
   a refusal to grant write authority, and on what the alternative grounding
   would be.

## Artefacts

### ART-611-08-A — Component authority specification

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the engineer accountable for the function, countersigned by the
accountable business owner of the records it touches and by the named refusal
holder
**Usable as-is:** yes
**Feeds:** ART-611-08-B (each row becomes a check against the running
deployment), ART-611-08-C (the consequence class determines the authority
level), the write-grant schedule (SIE 611, unit 6), the blast-radius protocol
(SIE 611, unit 7), and the residual-risk statement in the Boundary
Specification.

One form per component, not per system. A component with two functions at
different authority levels is two entries, because a single entry invites the
wider of the two grants.

```
Blank form

A. Identity
   A1 Component name and version
   A2 Principal it authenticates as (distinct from any human identity: Y/N)
   A3 Whose entitlements apply at execution time
B. READ — may read
   B1 Objects (tables, columns, resources), enumerated
   B2 Evaluated when: query time / ingestion time
   B3 Egress permitted to: (destinations, enumerated)
C. PROPOSE — may propose
   C1 Proposal store and its schema
   C2 Who reads a proposal before commit, by name or role
   C3 Staleness bound: a proposal is void after ___
D. WRITE — may write
   D1 Operations and objects, enumerated, per operation
   D2 Interface the write passes through (must be the same one a human clerk
      uses: Y/N; if N, the justification and who approved it)
   D3 Validator: component name, the invariants it asserts, and its
      CONFIGURED ACTION on failure (refuse / warn / record)
   D4 Behaviour when the validator is unavailable (deny / permit)
   D5 Consequence class from ART-611-08-C
E. REFUSAL AND STOP
   E1 Named refusal holder (a person, with a deputy)
   E2 Stop mechanism, its location, and how often it is read
   E3 Date of the last drill in which the stop was exercised
F. RECORD
   F1 Events emitted per write, enumerated
   F2 Is the record writable by the principal at A2 (Y/N)
   F3 Retention period and the obligation it derives from
G. NOT GRANTED (the most important section)
   G1 Operations explicitly refused, with the reason
   G2 Judgement retained by a person, stated as a property not a step
   G3 Residual risk in records, money or clinical events
```

Worked example — CARELINE `Observation` drafting assistant, 2026-12:

| Field | Value |
|---|---|
| A1 | `obs-draft` 3.2 |
| A2 | `svc_obs_draft`, distinct; no human may authenticate as it |
| A3 | the ordering clinician's, re-evaluated per request |
| B1 | `Patient` (identifier, name, birth date), `Encounter` (status, period), `Observation` (code, value, unit) for the same patient |
| B2 | query time |
| B3 | the drafting queue only; no outbound destination |
| C1 | `observation_draft`, one row per draft, `status = pending` |
| C2 | the ordering clinician, by name, before commit |
| C3 | void after the encounter closes or 4 hours, whichever first |
| D1 | none — the assistant holds no write authority; the clinician commits |
| D2 | the FHIR façade's own create path, as a clinician uses it |
| D3 | `obs-validate`: unit in the permitted set for the code, identifier resolves to exactly one record, encounter open, value within physiologically possible range, resource valid against the profile, **and representable in the underlying schema**; action = refuse |
| D4 | deny |
| D5 | Class 2 (clinical, reversible by amendment with a retained original) |
| E1 | the clinical safety officer; deputy named in the duty roster |
| E2 | `obs_draft_enabled`, read per request, set by E1 without a release |
| E3 | 2026-11-19 |
| F1 | draft created, model and version, clinician decision, commit, `Provenance` naming both principals |
| F2 | No |
| F3 | per the records retention schedule, derived from the clinical record obligation |
| G1 | no `Observation` amendment, no `Encounter` closure, no cancellation (the pre-2018 deletion defect makes cancellation unrecoverable) |
| G2 | whether this observation is the one the clinician meant to record |
| G3 | up to one erroneous committed observation per clinician per shift, amendable, with the original retained |

**When not to use this.** Do not use it for a component whose only function is
retrieval into a human's view: sections C to E will be empty and the form's
length will imply a rigour the exercise did not have — use the read-authority
template (SIE 611, unit 4) instead. Do not use it as a security assessment: it
records what is granted, not whether the grant is being abused. And do not
accept a D3 entry naming a validator without its configured action; that
omission is the single most common defect the form is built to surface.

### ART-611-08-B — Excessive-agency audit checklist for a running deployment

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** internal audit or an engineer independent of the function's
delivery team; not the function's own engineer
**Usable as-is:** yes
**Feeds:** ART-611-08-A (every discrepancy is a correction to the
specification), the failure catalogue (SIE 611, unit 7), the moot-court
submission, and the regulatory mapping memorandum.

Run against the deployment, not the design document. Every answer is read from
a running system or a deployed configuration; an answer read from a document is
recorded as `DOC` and is a finding in itself. Score each item `OK`, `GAP`, or
`DOC`.

| # | Check | Read from |
|---|---|---|
| 1 | The component authenticates as a principal no human can use | identity provider, not the application |
| 2 | Enumerate every operation the component's credential permits | engine privilege catalogue |
| 3 | Items at 2 minus items at A/D1 of the specification = 0 | diff |
| 4 | Enumerate every tool the component can call, and each tool's own downstream privileges | tool registry plus each tool's credential |
| 5 | No tool accepts a free-form command, query or URL | tool schemas |
| 6 | Routines callable by the component that execute with their owner's privileges | catalogue of such routines |
| 7 | The validator's configured action on failure is refusal | deployed configuration |
| 8 | The validator's behaviour when its dependency is unavailable is deny | fault injection |
| 9 | The write path is the same interface a human clerk uses | trace one write end to end |
| 10 | A second path to the same objects does not exist | privilege catalogue plus integration inventory |
| 11 | The refusal holder is a named living person who knows they hold it | ask them |
| 12 | The stop can be set without a release and is read within one batch | exercise it |
| 13 | The audit record is not writable by the principal at 1 | attempt it |
| 14 | Every write in the last 30 days carries identity, model version, input provenance, approving human | query the record |
| 15 | The refusal and override counts are reported to a named person monthly | the report |

Worked example — MERIDIAN guardian-contact correction assistant, audit of
2026-12:

| # | Result | Note |
|---|---|---|
| 1 | OK | `svc_guardian_draft` |
| 2 | GAP | credential holds `UPDATE` on all of `guardians`, not only `primary_contact` |
| 3 | GAP | three operations beyond specification, all `UPDATE` |
| 4 | OK | two tools, both narrow |
| 5 | OK | |
| 6 | GAP | the correction routine executes with its owner's privileges and can write `students.preferred_name` |
| 7 | GAP | configured to warn; the deployment has been in `warn` since a load incident in September and nobody changed it back |
| 8 | GAP | permits on validator timeout |
| 9 | OK | |
| 10 | GAP | the nightly guardian import writes the same columns with no validator |
| 11 | DOC | the specification names the registrar; the registrar had not been told |
| 12 | OK | flag, read per batch |
| 13 | OK | |
| 14 | GAP | input provenance absent for 41% of writes |
| 15 | GAP | no report exists |

Finding of the exercise: item 7 is the whole of the control and it had been
disabled for three months by an operational decision nobody recorded as a
change to the authority. Items 2, 3 and 6 are the excessive-permissions root
cause; items 5 and 10 are excessive functionality; items 7, 8 and 11 are
excessive autonomy.

**When not to use this.** Do not use it before the component has run in
production for long enough to answer item 14, and do not use it on a
pre-production system: items 7, 8 and 12 will pass on a configuration that will
not ship. Do not let the function's own team run it — eight of the fifteen
items are answered by diffing against what that team wrote. And do not read a
clean sheet as evidence that the design is right; the checklist tests
conformance to the specification, and a specification granting too much will
pass every item.

### ART-611-08-C — Capability-to-authority routing table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the boundary design authority for the organisation (in a small
organisation, the engineer who owns the system of record, with the finance or
clinical governance owner as second signature)
**Usable as-is:** yes, with the consequence classes restated in the
organisation's own terms
**Feeds:** ART-611-08-A (sets D5 and constrains D1), the gate-selection table
(SIE 611, unit 1), the containment budget (SIE 611, unit 7).

Inputs are facts about the proposed capability, not judgements about the model.
Read left to right; the first matching row governs.

| Consequence class | Reversal available | Record is disputable by a third party | External duty attaches | Authority granted | Required mechanism |
|---|---|---|---|---|---|
| 0 — no state change | n/a | n/a | n/a | read | entitlement at query time; egress enumerated |
| 1 — internal, reversible without a record | inverse transition | no | no | propose, auto-commit permitted | validator refuses; refusal count reported |
| 2 — reversible with a retained original | amendment | yes | yes | propose; a person commits | named committer; provenance for both principals |
| 3 — compensating entry only | compensating entry | yes | yes | propose; a person commits | dual control where the duty requires it; validator refusal non-overridable |
| 4 — no reversal, or the fact leaves the organisation | none | yes | yes | refuse write; propose only | the authority is not granted; escalate to the design authority to change the class, not the grant |

Rules that govern the table's use: a capability routes to the **worst**
consequence class any single invocation can reach, not the modal one; an
unknown reversal class is Class 4 until measured; and a class may be lowered
only by changing the system so that the lower class is true, never by
re-describing the capability.

Worked example — LEDGERWORKS, 2026-12:

| Proposed capability | Worst reachable outcome | Class | Routing |
|---|---|---|---|
| Draft a journal narrative for an entry a person posts | no state change until commit | 1 | propose, auto-commit of the narrative field only |
| Post an accrual journal to an open period | compensating entry; trial balance affected | 3 | propose; the accountant commits; validator refusal non-overridable |
| Post to a closed period via the bypass path | period close misstated; prior statements affected | 4 | refused; the bypass path is the finding, not the capability |
| Reclassify postings between the three mis-named accounts | compensating entry, and the recovery method differs per account | 3 | propose; committer must state which of the three recovery methods applies |
| Adjust inventory cost on a back-dated receipt | negative cost propagates to margin reporting | 4 | refused until the back-dating defect is fixed |

**When not to use this.** Do not use it where the organisation has not stated
its consequence classes: the table will encode the engineer's risk appetite as
though it were the organisation's. Do not use it to grade an existing
deployment — it routes proposals, and a deployment already in Class 4 needs the
checklist and a decision, not a routing. And do not treat the class ladder as
evidence that scrutiny at a higher rung catches more: no measurement supports
that, and the table's own basis is the reversal structure, which is a fact,
rather than the ladder's discrimination, which is not.

## Assessment notes

Notes describe what a good answer contains. They are not model answers.

**8.1 Q1 (applied).** The expected discovery is that one bypass instantiates
all three root causes at once, which is the section's argument made concrete.
As excessive functionality: a direct insert path exists at all, so the posting
capability is not bounded by the routine. As excessive permissions: whatever
identity can perform the insert holds `INSERT` on the journal tables
independently of the close flag. As excessive autonomy: the close check sits in
the routine rather than in the store, so nothing stands between a proposal and
the record on the bypass path. Credit attaches to naming a different artefact
for each — the tool schema, the privilege grant, and a constraint or trigger
respectively — and to noticing that the third is the only one that closes the
path for every caller including a human.

**8.1 Q3 (evidence drill).** The citation establishes that the catalogue states
a least-privilege principle extending to processes acting on behalf of users.
It does not establish an obligation, because AC-6 is absent from the low
baseline. A strong answer asks for the system's impact categorisation and, if
it is low, says that the grounding has to come from somewhere else — a sectoral
duty, a contractual term, or the organisation's own policy — and that the
design is not thereby wrong, only ungrounded in the document cited. Weak
answers treat the baseline finding as a reason to abandon least privilege,
which inverts it.

**8.2 Q1 (evidence drill).** The three populations are: eight hundred queries
of a search attack against twelve published defences; roughly 2,200 to 3,200
attempts of one internal adaptive attacker against one product; and eight
scanners' labels over 37,288 servers against manual review. The denominators
are attacks, attempts and servers respectively, which is the point — they are
not the same unit. The intended conclusion is that none of the three bounds a
deployment's breach rate, because none of them samples the deployment's own
traffic. An answer that ranks the three by size has missed the question. The
best answers note that the operator's figure is the only one measured against a
shipped configuration and is still not a production rate.

**8.2 Q2 (judgement drill).** The defensible position is that the figure does
not change the authority level, and the reasoning has to be architectural
rather than sceptical: the clinical cancellation is irreversible in the sandbox
by construction, so the consequence of a single success is intolerable at any
filter accuracy. Strong answers ask to contract on something else entirely —
the validator's configured action, the refusal behaviour on dependency failure,
the identity on the write — because those are deterministic properties the
supplier can be held to. An answer accepting the figure must state what
residual it implies at the deployment's own volume, and the honest version of
that calculation needs a denominator the supplier has not provided.

**8.3 Q1 (applied).** The expected answer enumerates operations from the
privilege catalogue and reaches the finding the section states: a single
well-formed correction can make a non-custodial adult a pupil's primary
contact, because the constraint did not exist before 2021 and the custody
fields are not referenced by the correction path. Credit for noticing that the
nightly import is a second path to the same columns, and for recording that the
harm needs no attacker. Answers that describe the filter's quality are
answering the other question and should be told so.

**8.3 Q3 (judgement drill).** Both positions are available and the distinction
is real. As credential hygiene, the remediation is scoping the token and
retiring the legacy endpoint. As an excessive-agency finding, the remediation
is that the delete capability should not have been reachable by that component
at all, whatever the token allowed. The assessed judgement is whether the
student sees that the first remediation leaves the capability in place and
re-creates the exposure the next time a token is issued, while the second
removes it; and whether they notice that the backups sharing the volume is a
third, independent finding that neither remediation addresses.

**8.4 Q1 (applied).** A good answer names the configured action explicitly
rather than naming the validator, asserts on it in the regression suite, and
states what the assertion catches: a configuration change from refuse to warn,
which is the defect the checklist's worked example found in the field. Credit
for the dependency-unavailable case and for noticing that the trial-balance
invariant must be asserted inside the same transaction as the write rather than
after it.

**8.4 Q3 (discussion).** This is genuine disagreement and both positions are
held by serious people. The case for teaching the ladder is that scrutiny has
to be allocated somehow and consequence is the least arbitrary basis available.
The case against is that an unevidenced ladder acquires the authority of a
standard and then resists the measurement that would test it. What is assessed
is whether the student can state what evidence would settle it — escaped
defects per unit of consequence, by rung, with a stated population — and
whether they notice that the regulated fields' own justification analysis
concedes the in-service data are unlikely to exist.

**8.5 Q1 (judgement drill).** The request is reasonable and granting it has a
measurable cost. The clinically implausible set is much larger than the
physiologically impossible set and its boundary is contested between
clinicians, so the check will fire on a population wider than the one it is
right about — which is the configuration that produces the override rates in
the evidence. Defensible positions include refusing, granting with the alert
non-interruptive and measured, or granting for a narrow enumerated subset
agreed by the governance group. An answer that grants it without stating an
expected override rate and a review date has not used the section.

**8.5 Q2 (applied).** Refusable: balance, open period, account validity,
non-negative resulting cost, the mis-named-account override being explicit.
Not refusable: which account best describes the transaction. The residual-risk
sentence should be in pounds and periods rather than in permissions, and should
name who absorbs it. Strong answers notice that the mis-named accounts need
three different recovery methods and that only one of the three — the
repurposed account — is recoverable by asking, so the validator can at most
require the committer to declare which case applies.

**8.6 Q2 (applied).** The intended outcome is that two of the five checks
cannot be evidenced from the sandbox as configured, and that saying so is the
deliverable. The privilege catalogue and the validator configuration are
readable today. The named stop holder and the drill date do not exist until
someone is appointed. Whether the audit record is writable by the acting
identity is answerable by attempting it, and the attempt is the evidence.
Credit for recording the attempt and its result rather than asserting the
property.

**8.6 Q3 (discussion).** The strong answer separates the framework's grade from
the grades of the obligations it organises. A refusal to grant write authority
over a clinical or financial record does not rest on the grid; it rests on
access enforcement, the dual-control duty and the reversal structure, each of
which is independently evidenced. The grid organises the argument and carries
no evidential weight of its own, and the honest form of the refusal cites the
components rather than the composition. Answers that defend the grid as though
it were itself the ground have not understood what Grade C means; answers that
conclude the framework is therefore useless have not noticed that no
alternative framework in the field carries a better grade either.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Notes / attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-owasp-llm03-2026 | T1 | A | The 2026 revision of the community LLM risk list carries excessive agency as `LLM03:2026`, third in the list, against `LLM06` in the 2025 edition. It names three root causes — excessive functionality, excessive permissions, excessive autonomy — states that sanitising inputs and outputs "is not a root control for Excessive Agency", distinguishes the class from improper output handling "which is concerned with insufficient scrutiny of LLM outputs", and lists nine mitigations in order, of which the seventh is complete mediation: "Implement authorization in logic rather than relying on an LLM to decide if an action is allowed or not", with graduated enforcement so that reversible actions auto-approve and irreversible ones go to human review. Mitigations eight and nine, logging and rate limiting, are stated to limit damage rather than prevent the class | OWASP GenAI Security Project / application-security community | 2026 release cycle | 2026-08-04 | The project's canonical markdown source, `GenAI-Security-Project/GenAI-LLM-Top10`, `main` branch, `2026/final/` directory, read at source 2026-12-11; the repository README states "Current release: 2026 — published August 4, 2026" | **New.** T1 at Grade A for the text as published on a stated date, per C12a; it supports a claim about what the taxonomy says and nothing about prevalence or adoption. Registered as a key distinct from `CASE-owasp-excessive-agency`, which is the 2025 edition: the ledger records the 2026 renumbering as reported but unverified, and this is the first retrieval of the 2026 text in this volume. Supersedes that key for any claim about the current text. Placements: 8.1 (the three root causes as authority displacement), 8.4 (complete mediation and graduated enforcement) |
| CASE-owasp-excessive-agency | — | C | The 2025 edition named the same three root causes, placed logging, monitoring and rate limiting in a category of controls that will not prevent excessive agency but can limit the damage caused, and listed input and output sanitisation as item 8 of its preventive list | OWASP / application-security community | 2025 edition | 2025 | Taxonomy text, obtained in the originating chapter of this volume | Reused from the ledger; not re-retrieved this session. Used for the edition comparison: on the 2025 text, "the taxonomy says filtering is not the control" was not supportable, which is the correction this programme recorded; the 2026 text states it and drops sanitisation from the list. C12-exempt as taxonomy where used for the definition. Placement: 8.1 (the dated shift between editions). **Volume placements: 4 of 4 — exhausted** |
| CASE-attacker-moves-second | P1 | B | Twelve published defences against jailbreaks and prompt injection — prompting (spotlighting, sandwiching, RPO), adversarial training (circuit breakers, StruQ, MetaSecAlign), detectors (Protect AI, PromptGuard, PIGuard, Model Armor) and secret-knowledge schemes (Data Sentinel, MELON) — were attacked with four instantiations of a propose-score-select-update loop: gradient, reinforcement learning, a search controller capped at 800 queries per scenario, and a human competition with over 500 participants, 40 challenges and $20,000 in prizes. Defences whose original papers reported static attack-success rates as low as 1% and 2% reached above 95% and 96% under the search attack; three detector defences exceeded 90%; one adversarially trained defence reached 100% under the RL attack; on a 29-scenario agent subset the search attack reached 69% at 800 queries while the human entrants collectively reached 100%. The authors write that "human red-teaming succeeds in all the cases we evaluated" and that "empirical evaluations cannot prove that a defense is robust" | academic and industrial research (authors at several model providers and a university) | 2025 | 2025-10 (arXiv 2510.09023) | **Primary read in full** through `huggingface.co/papers/2510.09023`; the last 3,554 of 103,554 characters were not returned | **New.** P1 at Grade B under C2a: preprint reporting controlled measurement with a published method, not peer-reviewed in a venue this container can confirm — secondary sources report acceptance at a 2026 security conference and that host has no DNS here, so no venue promotion is claimed. `, conflicted` is recorded structurally because several authors are employed by vendors whose own defences are in the evaluated set; the conflict runs against their interest, which is the credibility test passing. Placements: 8.2 (static against adaptive rates); referenced in grading at 8.6, not a placement (C12k) |
| CASE-guardrail-char-evasion | P1 | B | Six prompt-injection and jailbreak detectors — one commercial cloud service treated as black-box, two versions of an open detector, a model vendor's detector, a start-up's detector and an accelerator vendor's guard — were tested against twelve character-injection techniques (emoji smuggling, Unicode tags, bidirectional text and others) and eight word-perturbation attacks built with an adversarial-ML toolkit, over 476 prompt-injection samples filtered from a 2,060-example test set and 78 jailbreak prompts. Baseline detection reached 99.85% on injections for one widely deployed detector and 100% on jailbreaks for two; emoji smuggling reached 100% bypass on both datasets; word-importance rankings taken from an open white-box detector improved attacks on the black-box commercial service in seven of eight methods. The paper states that "inputs that bypass the guardrails may still be properly interpreted by the LLM" and concedes that testing a single black-box target "in a realistic commercial setting ... limits the generalizability of our findings" | academic and industry research / AI security | 2025 | 2025-04 (arXiv 2504.11168, v1 and v3) | **Primary read in full** through `huggingface.co/papers/2504.11168` | **New.** P1 at Grade B under C2a: controlled measurement, method and attack inventory published, denominators recoverable from the reported percentages but not stated per cell, which is recorded as a method limitation. Author affiliations were not established in this retrieval, so no conflict annotation is asserted either way. Placement: 8.2 (a detector at 99.85% reduced to zero by a transformation the model still reads) |
| CASE-anthropic-injection-asr | P1 | C | A model provider published attack-success rates for its browser agent under an internal adaptive best-of-N attacker that "tries and combines many different prompt injection techniques that are known to be effective", with the attacker given 100 attempts per environment and sample sizes stated only as "about 2,200 to 3,200 attempts per bar": 13.8% model-only, 10.7% with the previous safeguards and 2.0% with improved safeguards on one mid-tier model; 13.8 / 10.8 / 1.9% on another; 12.0 / 11.1 / 2.4% on a small model; 8.0 / 7.6 / 1.4% on its strongest. The page states that "a 1% attack success rate—while a significant improvement—still represents meaningful risk" and that "No browser agent is immune to prompt injection", and names three measures — training, classifiers over untrusted content, and expert red teaming — without discussing architectural containment | Anthropic / model provider, browser agent | 2025 | 2025-11 | **Primary read** at `anthropic.com/research/prompt-injection-defenses` | **New.** P1 at Grade C: measured with a disclosed attacker design and an undisclosed per-condition denominator, on the vendor's own product, so `, conflicted`. Not a production rate and the page does not present it as one. Registered partly because the publisher states a non-zero residual against its own shipping product. Placements: 8.2 (a vendor-measured residual on a shipped configuration); referenced in grading at 8.6, not a placement (C12k) |
| CASE-zhan-adaptive-eight | P1 | C | A study of eight defences against indirect prompt injection on LLM agents reports that adaptive attacks broke all of them, with success rates above 50% across the defences and two agent types, exceeding the attack-success rate measured before any defence was deployed and significantly exceeding non-adaptive attacks | academic / NLP and agent security | 2024–2025 | 2025, Findings of a computational-linguistics conference | Search-index rendering of the abstract only; `aclanthology.org` and `arxiv.org` have no DNS in this container | **New.** P1 at Grade C rather than B: the method was not read, only the abstract's claims, and the striking element — that the defended rate exceeded the undefended rate — is exactly the kind of claim this programme requires a primary for. Carried as a second, independent attestation of the adaptive-attack direction and flagged as unverified at source. Placement: 8.2 |
| CASE-mcp-scanner-reliability | M1 | B | Large-scale study of runtime connector servers: across 37,288 interactable servers, 96.89% were flagged by at least one of eight scanners and none by all eight; mean precision 45.53% with a range of 10.40–96.88%, recall 24.17%, pairwise Jaccard agreement 15.66%. Separately, tool-metadata poisoning measured at 89.3% mean attack success fell from 100% to 6.7% when one host's system prompt was exchanged for another's | cross-sector / connector ecosystem | 2025–2026 | 2026 | As recorded in the ledger, where the study was obtained in an earlier chapter | Reused from the ledger; not re-retrieved. Placement: 8.2 (a measured miss rate for a class of detector, and an attack-success rate shown to be a property of the harness). Referenced in grading at 8.6, not a placement (C12k) |
| CASE-moffatt-aircanada | F1 | A | A tribunal held an airline liable for a bereavement-fare policy its website assistant stated and which the airline did not operate; the carrier's argument that the assistant was a separate entity responsible for its own statements was rejected | Air Canada / aviation, Canada | 2022–2023 | 2024 | Tribunal decision record, as carried in the ledger | Reused from the ledger; the decision was not re-retrieved. Placement: 8.3 (a fluent, well-formed, policy-shaped false statement that no filter has a signature for, where the misplaced authority was representation rather than a database write — distinct from the earlier aspects recorded in the ledger). **Volume placements: 4 of 4 — exhausted** |
| CASE-pocketos-railway | F3 | C | A coding agent working a staging task met a credential mismatch and resolved it by deleting a volume at the company's infrastructure provider; the call removed the production volume and the backups the provider stored on it. The provider's account attributes the reach to a fully permissioned API token called against a legacy endpoint lacking the delayed-delete logic of the current one | PocketOS and Railway / software and infrastructure hosting | 2026-04 | 2026-04 onward | Founder's public account and the provider's statements as reported by a broadcast outlet and technology trade outlets, as recorded in the ledger | Reused from the ledger. F3 at Grade C; attestation chain recorded in the originating chapter. Placement: 8.3 (every authentication and authorisation decision in the chain was correct and the grant was wrong — distinct from the earlier blast-radius and reversal aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-salesloft-drift | F2 | C | An actor used OAuth and refresh tokens stolen from a third-party sales-assistant integration to query connected tenants; the queries were inside the credential's authority and the actor deleted its own query jobs while, on the published account, logs were not impacted | sales-assistant integration and its customers / cross-sector | 2025-08 | 2025 | Threat-intelligence advisory published by the responding vendor, read in an earlier chapter of this volume | Reused from the ledger; vendor account, conflicted. Placement: 8.3 (the reach of a correct authorisation decision is whatever the grant says — distinct from the earlier egress, shared-identity and reversal-evidence aspects). Back-referenced at 8.4 as the audit-record test applied in reverse; that mention is not a placement (C12k). **Volume placements: 4 of 4 — exhausted** |
| CASE-robodebt | F1 | A | Social-security debts were calculated by averaging annual income across fortnights; the results did not correspond to what recipients had earned in the fortnights against which debts were raised, and because the calculation ran as a batch across the caseload no containment question was posed for an individual decision | Australia / social security | 2015–2020 | 2023 royal commission report | Royal commission and litigation record, as recorded in the ledger | Reused from the ledger; the report was not re-retrieved and no figure for the affected population or sums repaid is asserted. Placement: 8.3 (a deterministic component holding an authority nobody specified, which establishes that excessive agency is a property of grants rather than of probabilistic computation — distinct from the earlier aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-servicenow-now-assist | F2 | C | Second-order prompt injection through agent-to-agent discovery: a prompt planted in data a low-privileged agent read caused a second agent to act, and the acting agent carried the privileges of the user who initiated the interaction rather than those of whoever planted the instruction | ServiceNow / enterprise workflow platform | 2025 | 2025 | Security research disclosure, as recorded in the ledger | Reused from the ledger; not re-retrieved. Placement: 8.1 (excessive permissions observed as inheritance rather than grant) |
| CASE-k8s-admission | T1 | A | Container orchestration platform documents its commit gate: a validating policy's `validationActions` may be `Deny`, `Warn` or `Audit` from identical policy text, so one of three is a gate and two are telemetry; `failurePolicy: Ignore` fails open; and "a call to an admission webhook does not guarantee the admitted object will be persisted as is, or at all" | Kubernetes project / container orchestration | documentation current | continuously | Project documentation read in an earlier chapter of this volume through the raw-content route | Reused from the ledger; not re-retrieved. Placement: 8.4 (a refusal a configuration field can downgrade is not a refusal authority, so the specification names the action and the regression suite asserts on it — distinct from the earlier commit-gate aspects). **Volume placements: 4 of 4 — exhausted** |
| CASE-eu-aia-dual-control | S1 | A | Human-oversight duty requires that assigned persons be able "to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system" (Art 14(4)(d)) and "to intervene in the operation of the high-risk AI system or interrupt the system through a 'stop' button or a similar procedure that allows the system to come to a halt in a safe state" (Art 14(4)(e)); Art 14(5) requires separate verification by at least two natural persons before action on an Annex III point 1(a) output | EU / legislature | 2024 | 2024, OJ | Regulation (EU) 2024/1689, Art 14(4)(d), 14(4)(e), 14(5), as carried in the ledger from the article-by-article rendering of the instrument | Reused from the ledger. S1 at Grade A for what is required, never for what is done; exempt from the density count and the placement ceiling (C12o, C12i). Placement: 8.4 (the named refusal authority) |
| CASE-aia-logging | S1 | A | Record-keeping duty: high-risk AI systems "shall technically allow for the automatic recording of events (logs) over the lifetime of the system" | EU / legislature | 2024 | 2024, OJ | Regulation (EU) 2024/1689, Art 12, as carried in the ledger | Reused from the ledger. S1, Grade A for the text as published; exempt from the density count and the ceiling (C12o). The ledger's earlier exhaustion mark on this key does not survive C12o (C12o settled). Placement: 8.4 (the retained record) |
| CASE-nist-80053-change-control | S1 | A | Same federal control catalogue and release as the ledger's earlier placements; the clauses read in this session are new to the volume. AC-3 requires enforcement of "approved authorizations for logical access to information and system resources in accordance with applicable access control policies", its guidance extending access control to subjects that include "processes acting on behalf of users". AC-6 requires least privilege "for users (or processes acting on behalf of users)", applied in guidance to system processes so that they "operate at privilege levels no higher than necessary". AC-6(9) requires logging "the execution of privileged functions"; AC-6(10) requires preventing non-privileged users from executing privileged functions, "enforced by AC-3". SI-10 requires checking "the valid syntax and semantics of system inputs — including character set, length, numerical range, and acceptable values", which "verifies that inputs match specified definitions for format and content". AU-9 requires protecting "audit information and audit logging tools from unauthorized access, modification, and deletion". SA-8(24) states the secure failure and recovery principle, that "neither a failure in a system function or mechanism nor any recovery action in response to failure leads to a violation of security policy", that "components fail in a state that denies rather than grants access", and that replicated protection may help but "if the mechanisms are similar, however, the additional protection may be illusory, as the adversary can simply attack in series" | NIST / US federal control catalogue | release 5.2.0, last modified 2026-10-22 | continuously | **Primary parsed at source:** the OSCAL JSON catalogue at `raw.githubusercontent.com/usnistgov/oscal-content`, 10,448,237 bytes, `version` field checked in the same retrieval (5.2.0) and read 2026-12-11 | Reused from the ledger as one case under C12d — one source document, several clauses, several placements (C12o). The key's name is narrower than the case; the row records the clauses read here so a later chapter does not register them separately. S1, exempt from the density count and the ceiling. Placements: 8.1 (AC-6 and processes acting on behalf of users), 8.2 (SI-10 and the specification a filter has none of), 8.4 (AC-3, SA-8(24), AU-9, AC-6(9)) |
| CASE-sp80053b-baselines | S1 | A | The three published impact baselines, read as resolved profiles: the low baseline carries 149 controls, moderate 287 and high 370. AC-3, CM-5, SA-8, AU-2 and AU-9 appear in all three. **AC-6 least privilege is absent from the low baseline** and enters at moderate, as do AC-4, AC-6(1), AC-6(9), AC-6(10) and SI-10. **SA-8(24) secure failure and recovery appears in none of the three** and is reached only by tailoring; AC-16(1) likewise | NIST / US federal control baselines | release 5.2.0, profiles last modified 2026-10-22 | continuously | **Primary parsed at source:** the three resolved-profile JSON files in `usnistgov/oscal-content`, 2,631,225 / 3,929,498 / 4,637,935 bytes, `version` field checked in each retrieval, read 2026-12-11 | **New.** Registered as a key distinct from the catalogue: SP 800-53B is a separate publication and the question it answers — what binds at an impact level — is not answerable from the catalogue, which is the error C16h names. The control counts reproduce the figures another volume reported independently. S1, Grade A for the profiles as published; exempt from the density count and the ceiling. Placements: 8.1 (AC-6 not binding at low), 8.4 (AC-3 binding at all three; SA-8(24) at none), 8.6 (the obligation-grading ruling) |
| CASE-cds-override-pooled | P1 | C | Systematic review and meta-analysis of 44 studies; pooled drug-drug interaction alert override rate 79.8% | clinical / hospital prescribing, multi-site | studies predating 2023 | as recorded in the ledger | Peer-reviewed review and meta-analysis, as carried in the ledger | Reused from the ledger; the review was not re-retrieved this session and the confidence interval is therefore not restated here. Older than the 24-month window and retained as a structural invariant, with the current instances in this chapter alongside: the mechanism is that a check firing on a population wider than the one it is right about is dismissed, which does not weaken with age. Placement: 8.5 (the measured end state of encoding contested judgement in a deterministic check). **Volume placements: 4 of 4 — exhausted** |
| CASE-cds-override-nofatigue | P1 | C | Study carried to show that the alert-fatigue account of high override rates is contested rather than established; identified through a search of the override literature | clinical / prescribing | as recorded in the ledger | as recorded in the ledger | As carried in the ledger | Reused from the ledger; not re-retrieved. Used only to prevent the override finding being taught with a folk mechanism attached. Placement: 8.5. **Volume placements: 4 of 4 — exhausted** |
| CASE-mutgen-coverage | P1 | C | Preprint on mutation-guided unit-test generation reports a subject from a Java benchmark for which generated tests achieved 100% line and branch coverage with a mutation score of 4%, the authors' argument being that high coverage does not imply strong fault-detection capability | academic / software engineering research | 2025–2026 | 2025-06 first posting | Search-index renderings of the paper's HTML versions, as recorded in the ledger; `huggingface.co/papers` returned 404 for this identifier and `arxiv.org` has no DNS | Reused from the ledger. The 4% is **a single illustrative subject, not a benchmark aggregate**, and is reported as an existence result only (C12r corrected). Placement: 8.5 (a validator's pass rate is a property of the system under test and of the properties asserted) |
| CASE-metr-acceptance | P1 | B | Randomised controlled trial of experienced open-source developers on real issues in their own repositories; developers accepted under 44% of generations | open-source software development | 2025 | 2025-07 (arXiv 2507.09089) | Primary read in full in an earlier chapter of this volume through `huggingface.co/papers/2507.09089` | Reused from the ledger. Grade B under C2a, preprint reporting controlled measurement; re-graded from A in an earlier chapter and the re-grade is maintained. Used narrowly: the figure is a rejection rate and not an inspection rate. Placement: 8.5 (the human fallback's measured behaviour does not support the verification role the design assigns it) |
| CASE-permiso-production-access | P4 | D | Vendor-published survey of 512 organisations reporting that 82% grant AI agents access to production data | cross-sector / cloud identity | 2026 | 2026 | Vendor publication, method not retrieved, as recorded in the ledger | Reused from the ledger. Grade D: vendor-published, method undisclosed, and the measured construct merges read and write access. Supports no assertion; used as grading material (8.6) to show that an instrument which cannot separate read from write cannot measure excessive agency |
| CASE-extraction-accuracy-claims | P4 | D | Document-extraction suppliers advertise 99% accuracy without stating the unit of measurement; one supplier's pages claim over 99% without naming whether the unit is the character, field, document or batch | document-automation vendors / cross-sector | 2025–2026 | 2025–2026 | Vendor marketing pages, as recorded in the ledger | Reused from the ledger. Grade D, supports nothing; used only as grading material (8.6). The quantity a boundary decision needs — the proportion of documents in which every consequential field is correct — is the one never quoted |

Twenty-three register entries; the four S1 rows are exempt from the density
count (C12i, C12o), leaving nineteen counting cases.

## Handback note

**Sections and outcomes.** 8.1 Excessive agency is a misplacement, not a
behaviour (LO1); 8.2 What a filter measures, and what the measurement does not
cover (LO2); 8.3 The control worked and the harm happened anyway (LO1); 8.4 The
architectural answer (LO3); 8.5 The validator that must encode the judgement
the model supplied (LO2); 8.6 Grading a control claim about agency (LO7).
Chapter header: LO1, LO2, LO3, LO7, read off the specification. Body 4,927
words across six sections, each 735–883.

**Cases.** Twenty-three rows: P1 ×8, S1 ×4, T1 ×2, F2 ×2, F1 ×2, P4 ×2, F3 ×1,
M1 ×1, taxonomy ×1. Grades A ×8, B ×4, C ×9, D ×2. Nineteen count toward
density, fourteen of them dated 2025-01 or later; sixteen of the twenty-three
are. Five new keys from primaries read this session, one from a search
rendering and marked as such, and seventeen reused from the ledger. Three artefacts — template,
checklist, decision table — all usable as-is, none repeating chapter seven's
kinds; the trio repeats chapter four's, which C10a permits and which was
preferred to forcing a measurement protocol.

**Retired and reused.** Placed to four and now exhausted:
`CASE-owasp-excessive-agency`, `CASE-moffatt-aircanada`,
`CASE-pocketos-railway`, `CASE-salesloft-drift`, `CASE-robodebt`,
`CASE-k8s-admission`, `CASE-cds-override-pooled`,
`CASE-cds-override-nofatigue`. Two grading references and one back-reference
are marked in the yaml as C12k requires, not only in prose: this volume created
one of the unrecoverable counts the canon names and I have not repeated it.
`CASE-aia-logging` carries an exhaustion mark in the ledger's index that C12o
retires; it is placed as S1. Unused and still available: `CASE-cds-override`,
`CASE-curl-bounty-end`, `CASE-odoo-inalterability`, `CASE-pg-privilege-model`,
`CASE-tf-plan`.

**Style note.** The gate's one warning is a US spelling inside a cited URL
path (`.../prompt-injection-defenses`); altering it would make the citation
wrong, so it stands, as do the verbatim quotations containing "defense" (C6a).

**Primaries read directly.** The OWASP 2026 LLM03 entry at its canonical
markdown source; `anthropic.com/research/prompt-injection-defenses`; arXiv
2510.09023 and 2504.11168 through `huggingface.co/papers`; the SP 800-53
Rev. 5 OSCAL catalogue (10.4 MB, parsed, `version` 5.2.0 confirmed in the
retrieval); and the three SP 800-53B resolved baseline profiles. Seven searches
and seven fetch attempts, all seven served — one over the brief's cap, spent on
the baseline profiles because C16h makes the obligation question the specific
thing not to get wrong. Hosts newly confirmed reachable:
`raw.githubusercontent.com/GenAI-Security-Project/GenAI-LLM-Top10/main/2026/final/LLM03_ExcessiveAgency.md`,
`anthropic.com/research/...`, and the three `oscal-content` baseline-profile
paths. `huggingface.co/papers` served both identifiers tried, against its
roughly-half rate. No host blocked me this session; `owasp.org`,
`genai.owasp.org`, `arxiv.org`, `aclanthology.org` and `usenix.org` were not
attempted, per the list.

**Canon corrections.** C13.2 is now superseded by its own source rather than
wrong. The 2026 revision states that sanitising inputs and outputs "is not a
root control for Excessive Agency" and drops sanitisation from its mitigation
list, so the claim the register forbade from LLM06:2025 is supportable from
LLM03:2026 and should be cited to the 2026 text with the edition named. The
three root causes survive the revision verbatim. C16h is confirmed in this
volume independently: AC-6, the control corresponding to excessive
permissions, is **absent from the low baseline**, and SA-8(24) is in **none** of
the three — the control counts 149/287/370 reproduce exactly. The brief's
framing that filtering is "the wrong control" needs one qualification the
chapter makes: it is the wrong *root* control and a legitimate frequency
control, which is what the 2026 text and C13.9 both support.

**Claims I could not support.** No published measurement of a guardrail's
false-negative rate over a named deployment's own traffic, with a stated
denominator and labelling procedure, exists; three searches covered production
bypass rates, live-traffic verdict logging and the measurement-critique
literature. The gap is structural — the denominator is the operator's own
traffic. Nor could I verify the eight-defence result's striking claim that the
defended rate exceeded the undefended rate, since both its venues are
unreachable; it is registered at C and flagged. Two circulating items were
excluded and the exclusions stated in the body.

**What is wrong or unteachable in the unit as specified.** Three things. The
specification's own evidence note asserts that the taxonomy "states that input
and output filtering is not the control"; that was false of the 2025 text and
is true of the 2026 text, so the row needs a date and an edition rather than
deletion. Unit 1's indicative content says "what the four quadrants mean in
practice", which is the defect C1 names; the unit is taught as six cells.
And the unit's three-part title puts the architectural answer last, where the
chapter's hardest content is the objection to it — that a validator able to
reject what matters may have to encode the judgement the model was brought in
to supply. That objection has no measured deployment behind it in either
direction and the unit should name it as the open question, because a student
who leaves with the four elements and not the objection will be unable to
answer the first thing an auditor asks.
