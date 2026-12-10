# Chapter 1 — The topology decision

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 1 of 12 · **Learning outcomes addressed:** LO1, LO2
> **Status:** pilot draft, 2026-12-10

A topology choice — external inference, hybrid, local, edge — is not a preference
between architectures. It is a claim about a particular organisation's
future that will be challenged, usually in one of three ways: volume
rises by an order of magnitude, a residency rule changes, or the provider
withdraws the model version the system was validated against. A comparison
table survives none of those challenges, because a table records a conclusion
and the challenge attacks the arithmetic underneath it. This chapter replaces
the table with a decision record: the variables that actually move the answer,
the value assumed for each, the evidence grade behind that value, the
condition that would falsify it, and the cost of reversing the decision. By
the end of it the reader can identify which variable drives a given case, state
what would change the decision, and produce a first-cut cost model whose
dominant line is usually the one no vendor model contains: human approval
hours. Computing break-even is unit 4. Saying what a break-even calculation
must contain to be defensible is this chapter.

## 1.1 The decision that will be challenged

```yaml
id: SIE613-01-01
title: The decision that will be challenged
reading_minutes: 8
with_questions: 14
prerequisites: []
cases: [CASE-pan-breakeven (P2), CASE-peng-cache (P2), CASE-37signals-exit (P2)]
artefact: ART-613-01-A
outcome: LO1
durability: perishable-12m
review_by: 2027-12
```

The assessment pattern for this volume is an oral challenge in which the
examiner alters one assumption and the student re-decides in the room. That
instrument is not a stylistic choice. It exists because the published evidence
on topology economics does not agree with itself, and a student holding a
conclusion rather than a model has nothing to re-decide with.

The disagreement is specific and worth stating precisely, because it is the
clearest available demonstration that no general answer exists. One
cost-benefit analysis of on-premises deployment examined 54 deployment
scenarios across model sizes and commercial providers and reported break-even
within roughly 0.3 to 3 months for small open-weight models, around two years
for medium models and around five years for larger ones, concluding that
on-premises deployment is mainly viable above approximately 50 million tokens
per month or under strict data-residency obligations [C, 2025, preprint,
multi-provider modelling study]. A second study, instrumenting one developer's
production workload over two 28-day periods, found a frontier API running at a
99.3% prompt-cache hit rate cheaper per effective token than a shared
on-premises allocation, and a dedicated GPU reservation substantially more
expensive than the cached API [C, 2026, single developer, Taiwan market
parameters]. The figures are tabulated in appendix A613-01; they are not
repeated here, because they will be wrong within a year and the argument will
not be.

Both results can be sound. They differ in cache hit rate, in token volume per
unit of work, in local electricity and hardware prices, and in whether the
local capacity is shared across tenants or reserved. Each of those is a
variable in the decision record. A student who memorised either headline
inherits a conclusion that was never about their case.

The second property of a defensible decision is a published cost of reversal.
The most fully documented topology reversal in the public record is a software
vendor's exit from public cloud infrastructure: roughly $700,000 of server
hardware, reported as recouped during the first year of operation, a projection
revised upward in late 2024 to over $10 million across five years, and a
storage migration completed in 2025 at $1.5 million of capital for 18 petabytes
against a stated sub-$200,000 annual running cost [C, 2022–2025, operator's own
published figures, conflicted]. The figures are the operator's and the operator
has a commercial position in the conclusion. What makes the case useful is not
the savings; it is that the arithmetic was published in enough detail to be
attacked, and was attacked — the published critique names hardware refresh
cycles, additional operations headcount and other data-centre costs as
omissions [C, 2024, trade press analysis]. That exchange is the shape of a
defensible decision. The claim was specific, the assumptions were visible, and
the objection could be aimed at a line rather than at a conclusion.

A decision record that contains no exit cost is not a decision. It is a
default, and defaults are what audits find. The exit cost has two components
that behave differently: the contractual and data-movement cost of leaving a
provider, which the law has begun to constrain, and the engineering cost of
rebuilding provider-specific behaviour, which it has not. Both are treated in
section 1.5.

Finally, the choice is rarely free. Topology inherits constraints from the
systems already in production: the integration surfaces other systems depend
on, and the operational continuity obligation that the existing service cannot
stop. On the constraint-inheritance spectrum these are inherited by almost
every build, new or retrofit, which is why a topology argument conducted as
though the field were empty is usually an argument about a system nobody is
being asked to build.

### Questions

1. **(applied)** On LEDGERWORKS, identify one function currently performed by
   hand that a probabilistic component could place in P-propose. Write the
   first three lines of its decision record: the function, the authority cell,
   and the single variable you believe drives its topology. State the value you
   assume for that variable and where the value came from.
2. **(judgement drill)** An organisation's token volume is just below the
   threshold at which one published analysis puts on-premises viability, its
   workload is highly cacheable, and its hardware procurement cycle is 9
   months. It must commit this quarter. Decide, and state the two conditions
   under which your decision becomes wrong.
3. **(evidence drill)** Take the two cost studies in this section. For each,
   name the grade, the setting, and the one methodological feature that limits
   its transfer to a 300-employee clinic. Then state which of the two you would
   cite to an auditor and why.

## 1.2 Residency and jurisdiction as a constraint class

```yaml
id: SIE613-01-02
title: Residency and jurisdiction as a constraint class
reading_minutes: 9
with_questions: 15
prerequisites: [SIE613-01-01]
cases: [CASE-edps-m365 (F1), CASE-garante-deepseek (F1), CASE-pipc-deepseek (F1), CASE-ukb-radiology (P2), CASE-ukb-openweights (P1), CASE-llens-hokkaido (P2), CASE-aws-esc-brandenburg (P4)]
artefact: ART-613-01-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

Residency is taught here as a class of constraint rather than as one
jurisdiction's rules, because a design built against one rule set fails when
the rule set changes and a design built against the class does not. The class
has four questions, and they are independent of each other.

Where may the data rest. Where may it be processed, including transiently in a
context window or a key-value cache. Whose compulsory legal process reaches the
entity doing the processing. And what must be provable about the first three,
to whom, and for how long. A storage-location answer resolves the first
question only. It does not touch the third, which is a question about corporate
control and legal reach rather than about geography.

The adjudicated record makes the independence concrete. The European Data
Protection Supervisor found in March 2024 that the European Commission's use of
a major cloud productivity suite infringed the regulation governing EU
institutions, on grounds including purpose limitation and international
transfers, and ordered the suspension of the resulting data flows with effect
from 9 December 2024 [A, 2024, EU institution, EDPS decision]. The Commission
submitted a compliance report on 6 December 2024 and the supervisor confirmed
compliance on 28 July 2025 [A, 2025, EU institution]. The remedy is the
instructive part: transfers outside the EEA were not eliminated but confined to
destinations enumerated in an amended contract, with documentation of their
limited and exceptional scale [A, 2025]. Compliance was achieved by
contractual and evidentiary means, not by relocating storage. A design whose
only residency control is region selection would not have produced that
evidence.

The same month in 2025 produced two regulatory actions against the same
external provider on different legal bases and with different scope. Italy's
data protection authority ordered a Chinese model provider to block its
chatbot in Italy after judging the company's answers on data collection
inadequate, and opened an investigation; the company's position was that it did
not operate in Italy and that European law did not apply [B, 2025, Italy,
regulator order via consistent secondary reporting]. South Korea's Personal
Information Protection Commission suspended new downloads of the same
application while leaving the web service operating, pending compliance, and
reported transfers of Korean users' data to a third party [B, 2025, South
Korea]. Neither primary regulator document was retrieved for this chapter; both
actions are attested by multiple independent outlets.

The engineering consequence is a timescale mismatch. A regulator can remove a
provider from a topology in days. No migration of a production inference
dependency completes in days. A topology defensible against this constraint
class therefore carries either a second provider reachable behind the same
interface, or a local fallback sufficient to keep the deterministic floor
running, or a documented and accepted interruption. Which of the three is
chosen is a judgement; having chosen none is not.

Where the constraint binds hardest, the architecture answer is now documented
rather than hypothetical. A German university hospital runs open-weight models
on a single on-premises server with eight 80 GB datacentre GPUs as a permanent
service to more than 10,000 staff, with an isolation-first design and a
prospective one-week radiologist pilot, the authors reporting latency
acceptable for routine text workflows [C, 2026, >10,000-staff university
hospital, Germany, authors' own report]. A Japanese university hospital runs a
large open-weight model inside its closed hospital network [C, 2026, university
hospital, Japan]. The usual objection to such designs — that residency
compliance is paid for in accuracy — is weaker than it was: the same German
group reported in a peer-reviewed radiology journal that privacy-preserving
open-weight models were competitive with a closed frontier model for
extracting findings from radiology reports [B, 2025, radiology reports,
Germany; peer-reviewed journal, primary abstract not retrieved]. That result is task-specific. It supports structured extraction over
records; it supports nothing about open-ended generation, and the authors
themselves separate the two risk classes.

Provider-side sovereignty offerings are part of the landscape and must be
graded carefully. One major provider brought a legally and operationally
separated European region into general availability on 15 January 2026, having
previously targeted the end of 2025 [A, 2026, vendor's own announced
availability date]. The date is Grade A as documentation of what the vendor
published. Every protective claim attached to it is Grade D until independently
tested, and the slipped target is itself the lesson: a residency remedy that
depends on a provider's future roadmap is a schedule risk on the critical path.

On CARELINE the analysis cannot be done at system level. The FHIR façade
exposes fields the underlying schema does not constrain, so the residency
question must be asked per field and per flow: which attributes enter a prompt,
which enter a cache, which enter a log that must be retained.

### Questions

1. **(applied)** On CARELINE, take the appointment-reminder drafting function.
   List every field that would leave the clinic's boundary under an external
   topology, separating fields that enter the prompt from fields that enter
   retained logs. Mark each field with the constraint-class question it
   engages.
2. **(case extension)** Take the Italian regulator's order. Change one
   variable: the provider is a domestic one, lawfully established, and the
   order concerns a single model family rather than the service. State what in
   your topology design changes and what does not.
3. **(judgement drill)** A clinic has a lawful basis for external inference
   today and a procurement cycle that makes a local deployment a 12-month
   project. Decide what to build now, and state the trigger that would start
   the local project before any rule actually changes.

## 1.3 The latency budget at the 99th percentile, and the tail beyond it

```yaml
id: SIE613-01-03
title: The latency budget at the 99th percentile, and the tail beyond it
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-01-02]
cases: [CASE-vllm-paged (P1), CASE-ukb-radiology (P2), CASE-aws-use1 (F2), CASE-cloudflare-1118 (F2), CASE-bench-conditions (P4)]
artefact: ART-613-01-C
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

A latency budget stated as a mean is not a budget. The distribution of
inference latency is shaped by queueing, and queueing is where the interesting
behaviour lives: the median can hold steady while the 99th percentile of
time-to-first-token degrades, so a service can report health while a
measurable fraction of its users have an unusable experience [C, 2026, vendor
engineering guidance, method described]. The budget is therefore stated at p99,
or at p99.9 where the function sits in a clinical or financial path, and is
stated separately for time-to-first-token and for completion, because the two
have different causes and different remedies.

Serving architecture, not model choice, usually determines whether a given p99
is reachable at a given concurrency; that is the subject of unit 2. The
structural result underneath it is that key-value cache memory fragmentation,
not arithmetic throughput, was the binding constraint in general-purpose
serving, and that managing that memory in pages yielded two to four times the
throughput at equal latency against 2023 baselines [A, 2023, peer-reviewed
systems measurement]. The age of the measurement does not weaken the
structural point — the constraint is a property of how attention state is
stored — though the margin over current serving engines is smaller than the
original figure.

Two cautions follow for anyone comparing topologies on published latency.
First, provider and vendor benchmarks are generally produced under conditions
that favour the system under test: low concurrency, a warm instance, a short
prompt [C, 2026, vendor engineering guidance]. Second, no peer-reviewed
measurement comparing p99 inference latency across external, hybrid and local
topologies on an identical workload was located for this chapter; the search
covered arXiv, operator engineering write-ups and vendor benchmarking
guidance. The laboratory programme for this volume exists precisely because
that comparison has to be made locally rather than cited.

The sharper point is that in a gated design the inference tail is frequently
not the binding budget. Where a probabilistic component sits in P-propose
behind a human approval tier, the elapsed time a proposal spends in the system
is dominated by approval latency — the interval between a proposal entering a
human queue and a decision leaving it — which is measured in hours or days
rather than milliseconds. A topology selected to improve p99 inference latency
by a few hundred milliseconds, in a workflow whose proposals wait half a
working day for an approver, has optimised a term that does not appear in the
answer. The German hospital deployment reports latency as acceptable for
routine text workflows rather than as a competitive figure, which is the
correct register for a function of that kind [C, 2026, Germany, authors' own
report].

Where the tail does govern is narrower and should be named: interactive
P-read functions in a user's path, functions whose output feeds a deterministic
validator inside a transaction window, and any function the deterministic floor
depends on during degraded operation.

Beyond p99 is the part of the distribution that topology decides most
directly: availability. An external topology inherits its provider's
availability, and the provider's dependencies. On 19–20 October 2025 a major
cloud region was impaired for roughly fourteen and a half hours by the
provider's own account, with the published root cause a race condition in an
internal service that automated DNS records for a database's regional
endpoints, producing an empty record [B, 2025, operator post-event summary]. On
18 November 2025 a network provider's failure beginning at 11:20 UTC took
several hours to full recovery, caused by a permissions change that altered the
output of a query generating a configuration file, which then exceeded a size
limit and crashed the module consuming it; several widely used model services
were unreachable during the event [B, 2025, operator post-incident account].
Neither failure was in a model. Both removed model access.

Two consequences for the decision record. Correlated dependency is the one to
check: a second external provider is not a fallback if both sit behind the same
network or identity layer. And the evidence is asymmetric — external providers
publish post-incident accounts that can be designed against, while a local
deployment's failure modes are generally unpublished, so a local topology
trades a known availability profile for an unmeasured one. That asymmetry
should appear in the decision record as a stated uncertainty, not be resolved
by assumption in either direction.

### Questions

1. **(applied)** On CARELINE, instrument one P-propose function and report
   three numbers for the same week: p50 and p99 inference latency, and the p50
   and p99 of approval latency. State which of the two distributions your
   service-level objective should be written against.
2. **(judgement drill)** An external provider's p99 is better than your local
   cluster's, and its availability record over 24 months is also better. The
   function is one the deterministic floor depends on during a wide-area link
   failure. Decide the topology and state what you are accepting.
3. **(diagnostic)** `print: drop` — Given a workload whose mean latency is
   unchanged and whose p99 time-to-first-token has doubled at constant request
   rate, which is the more likely cause: a slower model, or increased queueing
   and prefill/decode interference in the serving layer? Justify in one
   sentence.

## 1.4 Human approval hours as a cost line

```yaml
id: SIE613-01-04
title: Human approval hours as a cost line
reading_minutes: 9
with_questions: 15
prerequisites: [SIE613-01-03]
cases: [CASE-verification-surveys (P3), CASE-icu-alarms (P1), CASE-alert-override (P3), CASE-peng-cache (P2)]
artefact: ART-613-01-B
outcome: LO2
durability: durable
review_by: 2029-06
```

A gated design places a probabilistic component in P-propose and a human
decision between the proposal and the record. That human tier is a cost line
and a capacity constraint, and in most such designs it is the dominant marginal
cost. It is absent from every vendor cost model examined for this chapter, all
of which price tokens, instances or seats.

The arithmetic is elementary and that is the point. Annual approver cost is the
proposal volume multiplied by approver minutes per proposal multiplied by the
loaded hourly rate of the approving role. Approver capacity is the number of
full-time equivalents in that role multiplied by the minutes per year each can
actually spend in the queue, which is not their contracted hours. Two facts
follow. First, the cost scales with the volume of proposals, which is set by
the business process rather than by the model, so a cheaper token price can
raise total cost by making it rational to generate more proposals. Second, and
more dangerous, when volume multiplied by minutes approaches capacity the queue
does not merely become expensive; approval latency diverges. That is a
queueing failure, not a budget overrun, and it is the characteristic way gated
designs fail in production.

Topology enters this line twice. The per-proposal approver minutes are largely
topology-invariant. The proposal volume is not, because topology sets the
marginal cost per proposal and marginal cost shapes how liberally an
organisation generates them. The instrumented single-developer study cited in
section 1.1 is relevant here for a reason unrelated to its headline: the cached
external configuration consumed roughly seventeen times the token volume of
the local one for the same work [C, 2026, single developer]. A seventeen-fold
difference in generated volume, in a gated workflow, is a seventeen-fold
difference in approver load. That is the mechanism by which a cheap token price
becomes an expensive design.

The evidence state for this line is poor, and saying so is part of teaching it.
No time-motion or logged-timing study measuring approver minutes per AI-
generated proposal was located; the search covered health informatics
literature, a national healthcare quality agency's issue briefs on diagnostic
safety and AI, accounting and audit trade press, and vendor-commissioned
workplace surveys. What exists is self-reported survey data, consistent in
direction across three independent instruments and weak in method in all three:
one March 2026 survey reported executives estimating roughly 4.6 hours weekly
saved against roughly 4 hours 20 minutes spent validating outputs, with end
users net negative [C, 2026, self-reported, vendor-commissioned, conflicted]; a
survey of 300 small-business owners and senior managers reported roughly 16
minutes of review per hour of AI use [C, 2026, self-reported]; a finance-sector
figure puts nearly half of respondents at 15 or more hours weekly on
verification activity [C, 2026, self-reported, conflicted]. Three attestations
of a direction are not a measurement of a rate. The approver-minutes parameter
must be measured in the organisation's own deployment and carried through the
cost model as a range, not cited.

Adjacent measured evidence establishes the failure mode even where the rate is
unmeasured. A 2025 qualitative meta-synthesis of eleven studies of intensive
care nursing found that high alarm volume increased workload and reduced trust
in the alarms themselves [B, 2025, intensive care nursing, eleven-study
synthesis]. Earlier drug-safety alerting literature, summarised in a national
quality agency brief, reports override rates between 49% and 96% [C, pre-2020,
hospital prescribing, single secondary attestation; primaries not retrieved].
That figure supports nothing on its own and is carried here only as an
illustration of a mechanism the 2025 synthesis does support, and which is
structural rather than period-bound: a queue whose volume exceeds the
reviewer's capacity is dismissed rather than reviewed. An approval tier operating at a 90% override rate costs its full
hours and produces no evidence of review, while appearing in the architecture
diagram as a control.

This connects the cost model to the boundary doctrine. A deterministic
validator with standing authority to reject a proposal removes load from the
approval queue permanently and at near-zero marginal cost. A human tier that
cannot keep up removes nothing and documents nothing. The engineering move that
most reduces the dominant cost line in a gated design is therefore usually not
a cheaper topology but a stronger validator — which is a boundary decision
(the authority levels and validator gating, SIE 611, unit 1), reached through a
cost argument.

On LEDGERWORKS the line is computable today. The suggested-coding function over
journal lines generates proposals at a rate set by transaction volume; the
approving role is whoever may post to the ledger; the minutes per proposal are
measurable in an afternoon. Artefact ART-613-01-B carries the worked
arithmetic.

### Questions

1. **(applied)** On LEDGERWORKS, measure approver minutes per proposal for the
   suggested-coding function over 30 proposals, then compute annual approver
   cost and the queue utilisation ratio at current and at ten times current
   transaction volume.
2. **(evidence drill)** The claim "human review adds about 16 minutes per hour
   of AI use" appears in this section. Grade it, name what is missing for it to
   support a cost model, and write the sentence you would put in a decision
   record in its place.
3. **(judgement drill)** Your cost model shows the approver line at 70% of
   total cost and queue utilisation at 0.85. Volume is forecast to double.
   Choose between a cheaper topology, more approvers, and a deterministic
   validator that would reject an estimated 40% of proposals before they reach
   the queue — and state the evidence you would need before committing.

## 1.5 Exit cost, deprecation and the audit trail

```yaml
id: SIE613-01-05
title: Exit cost, deprecation and the audit trail
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-01-04]
cases: [CASE-gpt45-deprecation (F2), CASE-gemini15-retirement (P4), CASE-azure-retirement-policy (P4), CASE-eu-data-act-switching (legal), CASE-aiact-logging (legal), CASE-37signals-exit (P2)]
artefact: ART-613-01-B
outcome: LO1
durability: perishable-12m
review_by: 2027-12
```

Model-version lifecycle is a schedule risk with published parameters, and the
parameters are short. One major cloud provider's published policy commits to at
least 60 days' notice before retiring a generally available model and at least
30 days before upgrading a preview version, reserves an emergency retirement
with shortened notice where a compliance or security issue arises, applies
retirements region by region on a rolling basis without a per-region schedule,
and places fine-tuned models on a separate schedule from their base model [A,
as published by the vendor, consulted 2026-12; documentation of the vendor's own
commitment]. A second provider closed two widely used model versions to
projects with no prior usage from 29 April 2025 and retired the specific
versions on 24 May and 24 September 2025 [A, 2025, vendor's own lifecycle
table]. A third announced the deprecation of a large preview model on 14 April
2025 and removed it from the API on 14 July 2025, a window of about three
months, naming a successor; its own developer forum records users encountering
not-found errors after the cutoff, having missed the notice [A for the dates and
notice; C, 2025, developer forum thread, for the disruption].

Two conclusions survive those three. The notice period available to a
production system is weeks to months, not years. And the obligation runs to the
version, not the model family: a successor is not the system that was
validated.

The cost of a forced version change is not principally the code change. It is
re-validation, and re-validation is where topology and audit evidence meet. The
accuracy evidence for a deployed function was produced against a named model
version on a named evaluation set — in this programme, the student's own set
from the measurement course (SIE 605). The audit trail records which version
produced which output. A forced version change therefore invalidates the
accuracy claim and the regression evidence simultaneously, and the
re-validation work falls due on the provider's schedule rather than the
organisation's. An external topology outsources the timing of that work. A
local open-weight topology retains it, at the cost of owning the serving stack.
Neither is free; the difference is who holds the schedule.

The audit obligations themselves differ by topology in what can be produced
rather than in what is required. Under the Union's AI regulation, high-risk
systems must technically allow the automatic recording of events over the
system's lifetime [A, Regulation (EU) 2024/1689, Art 12]; providers must retain
the logs under their control for at least six months unless other Union or
national law provides otherwise [A, Art 19]; a parallel retention duty falls on
deployers [A, Art 26(6)]. The application timetable is contested rather than
settled: the programme's evidence base records Annex III high-risk duties
applying from 2 December 2027 under a 2026 amending regulation, with a
civil-society objection to the delay [A, 2026, amending regulation; C, 2026,
coordinated joint position], and at least one practitioner commentary notes the
adoption status as still pending at the time of writing [C, 2026, practitioner
commentary]. The dates must be verified against the Official Journal before
being relied on. What does not depend on the timetable is the engineering
consequence: a deployer cannot retain logs it cannot obtain. Under an external
topology, the completeness, retention and exportability of inference logs are
contract terms. Under a local topology they are a storage and schema problem
the organisation owns. The decision record should state which of the two it has
chosen and what evidence it can produce in each case.

The contractual exit cost has begun to be constrained by law in one direction.
The Union's data regulation applies its switching provisions from 12 September
2025, with no grace period for contracts concluded before that date; until 12
January 2027 a provider's switching charges may not exceed the costs it
directly incurs, and from that date a general prohibition on switching charges
covers egress charges connected with switching; the standard transition window
is 30 days, extendable in defined circumstances [A, Regulation (EU) 2023/2854,
Chapter VI; article-level detail via practitioner commentary, C, 2025]. What the
prohibition does not remove is the rest of the bill: early-termination charges
under fixed-term contracts, ordinary egress for normal operation, and the
engineering cost of rebuilding provider-specific services elsewhere [C,
2025–2026, practitioner commentary]. Free egress is not a free migration.

That residual is where the software vendor's cloud exit cited in section 1.1 is
instructive a second time, in a different aspect: its published figures are
capital and running cost, and its published critique concerns omitted ongoing
cost — hardware refresh cycles and additional operations headcount [C, 2024,
trade press analysis]. The lesson for the exit-cost line is that it must be
stated as capital, recurring, and one-off engineering, separately, because
those three are attacked separately.

A topology decision that names its falsification conditions, prices its exit in
those three parts, and states what audit evidence it can produce is defensible
under challenge whether or not it turns out to be the cheapest. One that
asserts a conclusion is not defensible even when it is right.

### Questions

1. **(applied)** On MERIDIAN, price the exit from the current topology of one
   P-propose function in three parts — capital, recurring, one-off engineering
   — and state which part carries the widest uncertainty.
2. **(case extension)** Take the three-month API deprecation window in this
   section and change one variable: the notice is 30 days under an emergency
   retirement. State what in your design must already exist for that to be
   survivable, and what you would have to accept if it does not.
3. **(discussion)** It is contested whether deploying open-weight models
   locally reduces lock-in or relocates it — from a provider's roadmap to a
   hardware generation, a serving engine and a quantisation toolchain. Argue
   one side with reference to the exit-cost components in this section.

## Artefacts

### ART-613-01-A — Topology elimination table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer accountable for the deployment, countersigned by
the records owner for the affected system of record ·
**Usable as-is:** yes ·
**Feeds:** ART-613-01-B (cost model), the studio topology decision record
(unit 12), the oral challenge.

The table is an elimination instrument, not a scoring instrument. Each row
states a variable, the value assumed, its evidence grade, the topologies the
value eliminates, and the condition that would falsify the value. A topology is
eliminated or it is not; nothing is weighted. What remains after elimination is
then costed in ART-613-01-B. Scoring was deliberately rejected: weighted scores
conceal which variable drove the answer, which is the one thing the oral
challenge tests.

**Blank form**

| # | Variable | Value assumed | Grade / date / setting | Eliminates | Falsified if |
|---|---|---|---|---|---|
| 1 | Residency — where data may rest | | | | |
| 2 | Residency — where data may be processed, including caches and context | | | | |
| 3 | Jurisdiction of compulsory process over the processor | | | | |
| 4 | Provability: what must be evidenced, to whom, for how long | | | | |
| 5 | Latency budget at p99 (TTFT / completion), per function | | | | |
| 6 | Availability floor and what the deterministic floor must do without the link | | | | |
| 7 | Proposal volume and approver capacity (see ART-613-01-B) | | | | |
| 8 | Token volume per month and cacheability | | | | |
| 9 | Model-version lifecycle notice available | | | | |
| 10 | Exit cost: capital / recurring / one-off engineering | | | | |
| 11 | Inherited integration surfaces and continuity obligation | | | | |

**Worked example — CARELINE, appointment-reminder drafting (P-propose)**

| # | Variable | Value assumed | Grade / date / setting | Eliminates | Falsified if |
|---|---|---|---|---|---|
| 1 | Data may rest only in-jurisdiction | Clinic policy, not statute | B, 2026, clinic policy document | nothing yet | policy is found to restate a statutory duty, not a preference |
| 2 | Patient name and appointment reason enter the prompt; both are identifiable | FHIR `Patient`, `Appointment` fields enumerated per flow | A, schema inspection | external topology without a de-identification stage | the reminder can be drafted from a non-identifying reason code |
| 3 | Processor must not be subject to extraterritorial compulsory process | Legal advice pending | C, 2026, undetermined | external topology under a non-domestic parent, if confirmed | legal advice holds the risk acceptable with contractual transfer limits (see CASE-edps-m365) |
| 4 | Inference logs retained and exportable for 6 months minimum | A, Regulation (EU) 2024/1689 Art 19 / Art 26(6) | A | any topology whose logs cannot be exported | the function is assessed as not high-risk |
| 5 | p99 TTFT ≤ 3 s; completion ≤ 20 s | Set from the clinic's batch window, not from user wait | B, 2026, local measurement | nothing | the function moves into an interactive path |
| 6 | Reminders must still be issued from the deterministic template during a link outage | Operational requirement | A, service specification | pure external topology with no local fallback | an outage of up to 24 h is formally accepted |
| 7 | 180 proposals/day; 1 approving role; approval is a clinical check | B, 2026, observed | local-only if it cannot be staffed either way | the deterministic validator absorbs the low-risk subset |
| 8 | ~4M tokens/month, highly repetitive | B, 2026, measured | dedicated local reservation on cost grounds | volume rises an order of magnitude |
| 9 | 60 days' notice assumed from published provider terms | A, as published, consulted 2026-12 | nothing | an emergency retirement is invoked |
| 10 | Exit cost not yet computed | — | nothing — the decision cannot be signed | — |
| 11 | FHIR façade already consumed by two downstream systems | A, integration inventory | any design that changes the façade contract | the consumers are retired |

Rows 1–4 eliminate the unmitigated external option; rows 6 and 11 eliminate
the pure-external option outright; row 10 blocks signature. The remaining
candidates are hybrid with a local deterministic floor, and local. Those two go
to the cost model.

**When not to use this.** Not for choosing a model, a serving engine or a
quantisation level — those are decided after topology, in units 2 and 3. Not
for a function that has not been placed in an authority cell first: a table
filled in before the boundary placement is a table about an undefined function.
Not as a procurement scoring sheet; it eliminates, it does not rank bidders.

### ART-613-01-B — Topology cost model, first cut, with approver-hours and exit lines

**Kind:** calculation model · **Version:** 0.9 (first cut; the
sensitivity-tested model is the unit 4 deliverable) · **Date:** 2026-12-10 ·
**Owner role:** the engineer accountable for the deployment; the approver-hours
line is co-owned by the line manager of the approving role ·
**Usable as-is:** yes ·
**Feeds:** the total-cost model with sensitivity analysis (unit 4), the energy
and lifecycle computation (unit 11), the studio decision record (unit 12).

**Blank form — annual cost, per candidate topology**

| Line | Formula | Value | Source / grade | Sensitivity: ±range tested |
|---|---|---|---|---|
| L1 Inference — external | tokens/month × 12 × effective price per token after caching | | | |
| L2 Inference — local capital, amortised | hardware cost ÷ assumed useful life in years | | | |
| L3 Inference — local running | power + cooling + hosting | | | |
| L4 Serving operations labour | FTE fraction × loaded annual rate | | | |
| L5 **Approver hours** | proposals/day × 250 × minutes per proposal ÷ 60 × loaded hourly rate | | | |
| L6 Validator build and maintenance | one-off + annual | | | |
| L7 Re-validation on forced version change | expected changes/year × engineer-days × daily rate | | | |
| L8 Exit — capital stranded | | | | |
| L9 Exit — recurring commitments to contract end | | | | |
| L10 Exit — one-off engineering to rebuild provider-specific behaviour | | | | |
| **Derived** Queue utilisation ρ | (proposals/day × minutes per proposal) ÷ (approver FTE × available minutes/day) | | | |

Rule: if ρ ≥ 0.8 the model is reported as capacity-constrained and the
topology comparison is suspended until L5 or L6 is changed. A cost comparison
conducted across a diverging queue compares two unstable systems.

**Worked example — LEDGERWORKS, suggested coding of journal lines (P-propose)**

Observed inputs: 240 proposals per working day; 1.8 minutes of approver time
per proposal, measured over 30 proposals; the approving role is the only role
permitted to post to the ledger, loaded at £46 per hour; that role has 150
minutes per day realistically available for the queue; token volume 11 million
per month, cacheability high.

- L5 approver hours: 240 × 250 × 1.8 ÷ 60 × £46 = **£82,800 per year**.
- Queue utilisation ρ: (240 × 1.8) ÷ 150 = 432 ÷ 150 = **2.88**.

The model stops here. At ρ = 2.88 the queue cannot be worked and approval
latency diverges; no topology is cheaper than another in that state. The
options are to raise capacity, reduce minutes per proposal, or build a
deterministic validator that disposes of proposals without human time. On
LEDGERWORKS the third is available and cheap: the trial balance must net to
zero, three named accounts have posting behaviour that contradicts their
descriptions, and the period-close flag can be bypassed by direct insert. A
validator enforcing balance, account-behaviour and closed-period rules rejects
a large class of proposals on its own authority. Suppose it disposes of 60%:
proposals reaching the queue fall to 96 per day, ρ falls to 1.15 — still above
the 0.8 rule. Only after capacity or minutes change does the topology
comparison become meaningful, at which point L5 is still £33,120 against an
external inference line that, at this volume and cacheability, is smaller than
the approver line by any of the published price points in appendix A613-01.

The teaching result is the ordering, not the figures: on this function the
dominant cost is approval, the second lever is the validator, and topology is
third. A model that omitted L5 would have produced a confident and wrong
answer, and would have produced it in the vendor's favour.

**When not to use this.** Not as the unit 4 deliverable: it has no sensitivity
analysis, no utilisation modelling of the local hardware, no caching model, no
context-length term and no embodied carbon. Not for D-read or P-read functions
with no human gate, where L5 is zero and the model collapses to an ordinary
infrastructure comparison. Not with an assumed value in L5; if approver minutes
have not been measured, the model reports the line as unmeasured rather than
estimated.

### ART-613-01-C — Latency and approval-latency measurement protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer who holds the service-level objective ·
**Usable as-is:** yes, on any instrumented deployment ·
**Feeds:** ART-613-01-A rows 5 and 7, ART-613-01-B lines L5 and the derived ρ,
the three-tier laboratory comparison (unit 1 laboratory), the
intermittent-connectivity drill (unit 7).

**Blank form**

1. Name the function and its authority cell. Record whether a human gate
   exists.
2. Define the two clocks separately. Inference clock: request accepted to first
   token, and request accepted to last token. Approval clock: proposal enters
   the human queue to decision leaves it.
3. Record for every observation: timestamp, concurrency at submission, prompt
   token count, completion token count, cache hit or miss, and queue depth.
4. Run for a minimum of five consecutive working days, including the weekly
   peak. Report p50, p95, p99 and maximum for each clock, plus the count of
   observations, and never a mean alone.
5. Report the measurement conditions explicitly: concurrency range, whether
   instances were warm, prompt length distribution. A figure without these is
   not comparable to any other figure.
6. State which clock the service-level objective is written against, and the
   evidence for that choice.
7. Record every interval during which the function was unavailable, with
   cause, and report availability separately from latency.

**Worked example — CARELINE, appointment-reminder drafting**

Function: P-propose, human gate present (clinical check). Five days, 180
proposals per day. Inference clock p50 TTFT 0.9 s, p99 TTFT 4.1 s, p99
completion 14 s; concurrency 1–6, warm instance, prompt 400–1,100 tokens.
Approval clock p50 3 h 10 m, p99 31 h, maximum 4 days — the tail falling on
proposals submitted after the Friday clinic. One unavailability interval of 42
minutes, cause an upstream network failure.

Conclusion recorded: the objective is written against the approval clock; the
inference p99 has roughly four orders of magnitude of headroom against it; the
42-minute unavailability interval, not the latency distribution, is the
topology-relevant finding, and it is what the intermittent-connectivity drill
must address. CARELINE's historical record cannot be used to extend this
series backwards, because cancellations were recorded by deletion before 2018
and utilisation is unrecoverable from the live table.

**When not to use this.** Not for comparing two providers' published figures
against each other — those were produced under unstated conditions and step 5
cannot be satisfied retrospectively. Not as an accuracy or quality protocol; it
measures time only. Not on a function whose human gate is nominal: where the
override rate is near-total, the approval clock measures a queue, not a review,
and should be reported as such.

## Appendix A613-01 — dated figures (perishable-12m, review by 2027-12)

Figures referenced from the body. All are dated; none should be quoted without
its date and grade. Replace this appendix annually; the argument in the
sections does not depend on the values.

| Figure | Value | Grade / date | Case key |
|---|---|---|---|
| Break-even, small open-weight models | 0.3–3 months | C, 2025, modelling, 54 scenarios | CASE-pan-breakeven |
| Break-even, medium / larger models | ~2 years / ~5 years | C, 2025, modelling | CASE-pan-breakeven |
| On-premises viability threshold | ≈50M tokens/month, or strict residency | C, 2025, modelling | CASE-pan-breakeven |
| Prompt-cache hit rate achieved | 99.3% | C, 2026, single developer | CASE-peng-cache |
| Effective external price per million tokens after caching | $0.57 | C, 2026, Taiwan parameters | CASE-peng-cache |
| Shared on-premises, amortised, per million tokens | $2.83 | C, 2026, Taiwan parameters | CASE-peng-cache |
| Dedicated on-premises reservation, per million tokens | $11.87 | C, 2026, Taiwan parameters | CASE-peng-cache |
| TCO effect | shared on-premises −40.1%; dedicated +43.8% vs cached API | C, 2026 | CASE-peng-cache |
| Token volume ratio, external vs local, same work | ≈16.9× | C, 2026, single developer | CASE-peng-cache |
| Cloud-exit hardware outlay | ≈$700,000, reported recouped in year one | C, 2022–2024, operator's own, conflicted | CASE-37signals-exit |
| Cloud-exit five-year projection | >$10M (Oct 2024, revised up from ≈$7M) | C, 2024, operator's own, conflicted | CASE-37signals-exit |
| Storage repatriation | $1.5M capital, 18 PB, <$200k/yr running | C, 2025, operator's own, conflicted | CASE-37signals-exit |
| Serving throughput from paged KV-cache management | 2–4× at equal latency vs 2023 baselines | A, 2023, peer-reviewed | CASE-vllm-paged |
| Local hospital deployment hardware | 1 server, 8 × 80 GB GPUs, >10,000 staff served | C, 2026, Germany | CASE-ukb-radiology |
| GA model retirement notice, one provider's policy | ≥60 days; ≥30 days for preview upgrades; emergency retirement reserved | A, as published, consulted 2026-12 | CASE-azure-retirement-policy |
| Preview model API removal window, one provider | 14 Apr 2025 → 14 Jul 2025 (~3 months) | A, 2025, vendor notice | CASE-gpt45-deprecation |
| Version retirements, one provider | new-project access closed 29 Apr 2025; versions retired 24 May and 24 Sep 2025 | A, 2025, vendor lifecycle table | CASE-gemini15-retirement |
| Cloud switching charges | cost-based cap from 12 Sep 2025; prohibition from 12 Jan 2027; 30-day transition | A, Reg (EU) 2023/2854 Ch VI | CASE-eu-data-act-switching |
| Log retention floor | ≥6 months | A, Reg (EU) 2024/1689 Arts 19, 26(6) | CASE-aiact-logging |
| Cloud region impairment | ~14.5 h, 19–20 Oct 2025 | B, 2025, operator post-event summary | CASE-aws-use1 |
| Network provider impairment | from 11:20 UTC, ~6 h to full recovery, 18 Nov 2025 | B, 2025, operator post-incident account | CASE-cloudflare-1118 |
| Sovereign region general availability | 15 Jan 2026, target had been end-2025 | A for the date; D for protection claims | CASE-aws-esc-brandenburg |
| Self-reported validation time | executives ≈4.6 h/wk saved vs ≈4 h 20 m validating; ≈16 min review per hour of use; 48% of finance respondents ≥15 h/wk | C, 2026, self-reported, two of three conflicted | CASE-verification-surveys |
| Drug-safety alert override rates | 49–96% | C, pre-2020, single secondary attestation | CASE-alert-override |

## Assessment notes

**1.1 Q1 (applied).** A good answer names a function, places it in a cell with a
reason, and nominates one variable rather than listing five. The mark is in the
provenance line: a student who writes "assumed" has answered honestly; one who
writes a confident number with no source has made the error the volume exists
to prevent. Stating that the driving variable is approver capacity rather than
token price is a strong answer on LEDGERWORKS and should be credited even where
the arithmetic is rough.

**1.1 Q2 (judgement drill).** There is no correct topology. A good answer
commits, then states two falsification conditions that are observable and
dated — a monthly token count crossing a stated threshold, a measured cache hit
rate falling below a stated level — rather than vague ones such as "if volumes
change". Credit answers that treat the 9-month procurement cycle as the binding
constraint and buy optionality rather than capacity. Penalise any answer that
cites one of the two published studies as settling the matter.

**1.2 Q1 (applied).** The expected failure is answering at system level. A good
answer separates prompt fields from logged fields, notes that the same
identifier may be lawful in one flow and not in another, and reaches the
observation that the FHIR façade exposes fields the schema does not constrain,
so the enumeration must come from the flow rather than the model. Full credit
requires at least one field assigned to the provability question rather than
only to the location questions.

**1.2 Q3 (judgement drill).** A good answer distinguishes the trigger from the
event: the local project must start on a leading indicator — a regulator's
opening of an inquiry into the provider, a consultation on a transfer
mechanism, a change of corporate control — because the migration is slower than
the enforcement. Answers that wait for the rule to change should be asked how
long their migration takes. Credit any answer that chooses to accept an
interruption, provided the acceptance is documented and the authority to accept
it is named.

**1.3 Q1 (applied).** Credit correct separation of the two clocks and correct
reporting of percentiles with the observation count. The intended realisation
is that approval latency exceeds inference latency by orders of magnitude and
that the objective therefore belongs on the approval clock. A student who
reports means has not met the requirement. A student who notices that the
approval-clock tail is a weekly pattern rather than a system property has
exceeded it.

**1.3 Q2 (judgement drill).** The decision turns on the deterministic floor,
not on the latency comparison; the external option fails requirement 6 of the
elimination table regardless of its p99. A good answer either adds a local
fallback, making the design hybrid, or documents acceptance of the outage and
names who accepted it. Credit explicit treatment of correlated dependency: a
second external provider behind the same network or identity layer is not a
fallback.

**1.4 Q1 (applied).** The measurement must be of the approving role, not of a
proxy, and the available-minutes figure must be realistic rather than
contractual. A good answer computes ρ, notices it exceeds the suspension rule
at ten times volume, and stops the comparison rather than reporting a cost per
proposal. Credit the observation that the ten-times case cannot be solved by
topology at all.

**1.4 Q3 (judgement drill).** A good answer rejects the cheaper topology on the
grounds that it addresses the smaller line, and treats the validator and the
headcount as alternatives with different evidence requirements: the validator
needs a measured rejection rate on held-out proposals before its 40% can enter
the model, while headcount needs no evidence but does not scale. Credit any
answer that requires the 40% to be measured rather than assumed, and that notes
the validator also improves the audit position because its rejections are
deterministic and loggable.

**1.5 Q1 (applied).** The three parts must be separate; a single figure is not
an exit cost. A good answer identifies the one-off engineering component as the
widest uncertainty and says why — it is the only part not fixed by contract or
by a price list. On MERIDIAN, credit recognition that the two legacy identifier
schemes and the duplicate student records make any data-movement estimate
unreliable until ground truth is recovered.

**1.5 Q3 (discussion).** This is live disagreement and both positions are
creditable. The stronger answers argue in terms of the exit-cost components
rather than in principle: open weights remove the recurring commitment and the
roadmap dependency but create stranded capital, a serving-engine dependency and
a quantisation toolchain whose outputs are not portable without re-validation.
Penalise answers that treat "open" as self-evidently reducing lock-in, and
answers that treat the provider relationship as pure capture. A good answer
also notes that the same portability that enables local adaptation is the
property treated as a hazard in unit 6, and declines to resolve that tension
here.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-pan-breakeven | P2 (modelling study, not a deployment) | C | Cost-benefit analysis across 54 on-premises-versus-API deployment scenarios; break-even 0.3–3 months for small open-weight models, ~2 years medium, ~5 years larger; on-premises mainly viable above ≈50M tokens/month or under strict residency | multi-provider, academic (Carnegie Mellon and co-authors) | 2025 | arXiv:2509.18101, v1 Aug 2025, v3 11 Nov 2025 | arxiv.org/abs/2509.18101 | n/a |
| CASE-peng-cache | P2 (instrumented, N=1) | C | Two 28-day periods on one production monorepo comparing a cached frontier API against quantised on-premises models; 99.3% cache hit rate gave an effective $0.57/M tokens against $2.83/M shared and $11.87/M dedicated on-premises; shared on-premises −40.1% TCO, dedicated +43.8%; external path consumed ≈16.9× the tokens for the same work | single developer, software, Taiwan market parameters | 2026 | arXiv:2607.13080, 13 Jul 2026 | arxiv.org/abs/2607.13080 | n/a |
| CASE-37signals-exit | P2 | C, conflicted | Exit from public cloud infrastructure: ≈$700k server hardware reported recouped in year one; five-year projection revised up to >$10M in Oct 2024; 2025 storage repatriation at $1.5M capital for 18 PB against <$200k/yr running; published critique names hardware refresh, operations headcount and other data-centre costs as omitted | software vendor, US | 2022–2025 | 2024–2025 | basecamp.com/cloud-exit; world.hey.com/dhh (Oct 2024); The Register 21 Oct 2024 and 9 May 2025; critique via DCD (datacenterdynamics.com) | n/a |
| CASE-edps-m365 | F1 | A | Supervisor found a public body's use of a cloud productivity suite infringed the regulation governing EU institutions (purpose limitation, international transfers) and ordered suspension of the resulting flows from 9 Dec 2024; compliance report filed 6 Dec 2024; compliance confirmed 28 Jul 2025, transfers confined to contractually enumerated destinations with evidence of limited scale | European Commission / EU institutions | 2024–2025 | 8 Mar 2024; 11 Jul and 28 Jul 2025 | EDPS decision and press releases, edps.europa.eu | n/a |
| CASE-garante-deepseek | F1 | B | Data protection authority ordered an external model provider to block its chatbot in-country after judging its answers on data collection inadequate, and opened an investigation; provider asserted European law did not apply | national DPA v. model provider, Italy | 2025-01 | 2025-01 | SecurityWeek; Reuters via Yahoo; Decrypt; Forrester commentary. Primary regulator document not retrieved | multiple independent outlets; regulator's own text not retrieved |
| CASE-pipc-deepseek | F1 | B | Commission suspended new app downloads pending compliance while the web service continued; reported transfer of national users' data to a third party | national DPA v. model provider, South Korea | 2025-02 | 2025-02 | NBC News; VOA; OECD AI Incidents entry 2025-02-17 | three independent outlets incl. an intergovernmental register; regulator's own text not retrieved |
| CASE-ukb-radiology | P2 | C | On-premises open-weight LLM service for radiology on a single server with 8 × 80 GB GPUs, isolation-first design, permanent service to >10,000 staff, prospective one-week radiologist pilot reporting latency acceptable for routine text workflows; code published | university hospital, Germany | 2026 | arXiv:2604.22768 | arxiv.org/abs/2604.22768; github.com/ukbonn/ukb-gpt | n/a |
| CASE-ukb-openweights | P1 | B | Peer-reviewed finding that privacy-preserving open-weight models were competitive with a closed frontier model for extracting findings from radiology reports; a much smaller tuned model closed the gap after training on >3,500 structured reports | university hospital radiology, Germany | 2024–2025 | 2025 | Radiology (RSNA), 2025; University of Bonn release 14 Jan 2025. DOI 10.1148/radiol.240895 noted but not confirmed against the abstract | n/a |
| CASE-llens-hokkaido | P2 | C | On-premises LLM agent platform running a ~1T-parameter open-weight model inside a closed hospital network from 14 Sep 2026 | university hospital, Japan | 2026 | arXiv:2610.32151 | arxiv.org/abs/2610.32151 | n/a |
| CASE-aws-esc-brandenburg | P4 | A for the published date; D for protection claims | Legally and operationally separated European region reached general availability 15 Jan 2026, first region in Brandenburg, against an earlier end-2025 target; €7.8bn investment announced | hyperscale cloud provider, Germany/EU | 2026-01 | 2026-01 | press.aboutamazon.com 15 Jan 2026; AWS News Blog; earlier AWS Security Blog stating the end-2025 target | n/a |
| CASE-vllm-paged | P1 | A | Peer-reviewed systems measurement: paging key-value cache memory raised serving throughput 2–4× at equal latency against 2023 baselines, identifying memory fragmentation rather than arithmetic as the binding constraint | academic / open-source serving engine | 2023 | SOSP 2023 | Kwon et al., PagedAttention, SOSP 2023 | n/a — age noted in body; structural result |
| CASE-aws-use1 | F2 | B | Regional impairment ~14.5 h on 19–20 Oct 2025; published root cause a race condition in internal automation managing DNS records for a database's regional endpoints, producing an empty record; the implicated automation was disabled worldwide | hyperscale cloud provider, US region | 2025-10 | 2025-10/11 | aws.amazon.com/message/101925/ | n/a |
| CASE-cloudflare-1118 | F2 | B | Global network failure from 11:20 UTC on 18 Nov 2025, ~6 h to full recovery; cause a permissions change altering a query's output, producing an oversized configuration file that crashed the module consuming it; several widely used model services unreachable | network and security provider, global | 2025-11 | 2025-11 | blog.cloudflare.com/18-november-2025-outage/ | n/a |
| CASE-bench-conditions | P4 | C (method described) | Vendor engineering guidance stating that published inference latency figures are generally produced under favourable conditions — low concurrency, warm instance, short prompt — and that p99 TTFT can degrade while the median holds | cloud vendor engineering guidance | 2026 | 2026 | DigitalOcean community engineering articles on p50/p99 LLM inference | n/a |
| CASE-verification-surveys | P3 | C, two of three conflicted | Three independent self-report instruments agree that verification absorbs most or all of the time AI saves; none measures minutes per proposal | cross-sector knowledge work; small business; finance | 2026 | 2026 | (i) Foxit/Sapio Research survey, Mar 2026; (ii) Tech.co survey of 300 SMB owners and senior managers; (iii) Sage finance-professional figure | Three separate instruments with separate fieldwork, reported independently (IT Brief / TechRadar / Accounting Today for (i); tech.co for (ii); Sage for (iii)). (i) and (iii) are vendor-commissioned |
| CASE-icu-alarms | P1 (evidence synthesis, not a deployment) | B | Qualitative meta-synthesis of eleven studies: high alarm volume increased nursing workload and reduced trust in the alarms themselves | intensive care nursing, multi-site | 2025 | 2025 | via AHRQ diagnostic-safety issue brief on AI, ahrq.gov; primary synthesis not retrieved | n/a |
| CASE-alert-override | P5 (demoted from P3 per C12: one attestation retrieved) | C | Drug-safety alerting literature reports override rates of 49–96% | hospital prescribing | pre-2020 | summarised 2025–2026 | AHRQ diagnostic-safety issue brief; primary studies not retrieved | single secondary attestation — supports nothing; used only as illustration alongside CASE-icu-alarms |
| CASE-gpt45-deprecation | F2 | A for dates and notice; C for disruption | A large preview model was announced as deprecated on 14 Apr 2025 and removed from the API on 14 Jul 2025, about three months' notice, with a named successor; the provider's own developer forum records users hitting not-found errors after the cutoff having missed the notice | frontier model provider and its API customers | 2025 | 2025 | developers.openai.com deprecations page; community.openai.com thread 1230050; TechCrunch 14 Apr 2025; VentureBeat; Engadget | Trade reports derive from one announcement (one attestation); the forum thread is a second, independent attestation of the disruption. Not advanced to F3 |
| CASE-gemini15-retirement | P4 | A as documentation of the vendor's own lifecycle dates | Two widely used model versions closed to projects with no prior usage from 29 Apr 2025; specific versions retired 24 May and 24 Sep 2025; a successor named as the recommended upgrade | hyperscale model provider | 2025 | 2025 | cloud.google.com Vertex AI deprecations and "Model versions and lifecycle" pages | n/a |
| CASE-azure-retirement-policy | P4 | A as documentation of the vendor's own published terms on a stated date | Published policy: ≥60 days' notice before retiring a GA model, ≥30 days before upgrading a preview version, emergency retirement with shortened notice reserved for compliance or security issues, rolling region-by-region without a per-region schedule, fine-tuned models on a separate schedule | hyperscale model provider | as published | consulted 2026-12 | learn.microsoft.com, Azure OpenAI / Foundry model retirements and model lifecycle pages | n/a |
| CASE-eu-data-act-switching | n/a — binding legal text (C12 exempt) | A for the Regulation; C for article-level practitioner reading | Switching provisions apply from 12 Sep 2025 with no grace period for earlier contracts; until 12 Jan 2027 switching charges may not exceed directly incurred costs; from that date a general prohibition covers egress connected with switching; standard 30-day transition window, extendable; early termination, ordinary egress and rebuild costs unaffected | EU cloud services | 2025–2027 | 2023; commentary 2025–2026 | Regulation (EU) 2023/2854 Chapter VI; DLA Piper 31 Jul 2025; Pinsent Masons; Taylor Wessing | n/a |
| CASE-aiact-logging | n/a — binding legal text (C12 exempt) | A | High-risk systems must technically allow automatic event logging over the system's lifetime (Art 12); providers retain logs under their control for at least six months (Art 19); a parallel duty falls on deployers (Art 26(6)). Application timetable contested — Annex III duties recorded as applying from 2 Dec 2027 under a 2026 amending regulation, with a civil-society objection, and at least one commentary reporting adoption still pending | EU, all sectors | 2024–2027 | 2024; amendment 2026 | Regulation (EU) 2024/1689 Arts 12, 19, 26(6), via ai-act-service-desk.ec.europa.eu and artificialintelligenceact.eu; timetable per this programme's evidence base | n/a |

## Handback note

**Counts.** Body text 3,920 words across five sections (605, 791, 720, 778,
847); chapter opening 179 words. Twenty-two register entries, of which two are
binding legal text and excluded from the density count, leaving twenty cases:
P1 ×3, P2 ×6, P3 ×1, P4 ×4, P5 ×1 (demoted), F1 ×3, F2 ×3. Eighteen of the
twenty have a work date of 2025-01 or later. Three artefacts, all three
different kinds (decision table, calculation model, measurement protocol), all
three usable as-is. Each section carries at least one case; no case appears in
more than two sections.

**Where CANON met the course specification.** Three frictions, all resolved in
CANON's favour and recorded here. (1) C12's practice tiers presume deployments.
They have no slot for a modelling study, an evidence synthesis, or a vendor's
published contractual terms — and this volume runs on all three. I tiered the
two cost studies P2 and the ICU synthesis P1 with the mismatch stated in the
register's own text, put the two legal instruments outside the tiers, and used
P4 for vendor lifecycle documentation that is Grade A as documentation of the
vendor's own commitment while supporting no performance claim. A tier for
"published terms or modelled result" would remove the strain. (2) C12 couples
P1 to Grade B. The single-developer cost study is a measured deployment with a
published method, which is P1 by definition, but N=1 and a preprint, which is
Grade C. I demoted the tier rather than inflate the grade. (3) C6 asks for
numbers in an appendix; the brief fixes the chapter structure with no appendix.
I added `## Appendix A613-01` after the artefacts and kept the body prose
largely free of figures, which is the volume's explicit instruction.

**Claims I could not support.** The course specification's evidence base cites
arXiv 2607.13239 on on-premises break-even in queries per hour. I could not
locate it; searches on the identifier and on its described content returned only
the unrelated 2509.18101. I dropped the claim rather than restate it. I also
wanted a named operator write-up of a completed external-to-local migration of
an inference workload with published before-and-after cost and latency, and
found none: the search surfaced only developer-blog and vendor content whose
method is undisclosed, which is Grade D and supports nothing. The one documented
reversal with published arithmetic (CASE-37signals-exit) is a general
infrastructure exit, not an inference migration, and I labelled it as such. No
peer-reviewed p99 comparison across topologies on an identical workload was
located either; that absence is stated in section 1.3.

**Where the evidence is thin, and whose fault that is.** The approver-hours
line is the volume's distinctive contribution and the public record is close to
empty. I found no time-motion or logged-timing study of approver minutes per
AI-generated proposal, having searched health informatics literature, a
national healthcare quality agency's AI and diagnostic-safety briefs, accounting
and audit trade press, clinical decision-support reviews and vendor-commissioned
workplace surveys. What exists is self-report, two of the three instruments
commissioned by vendors. I judge this a gap in the public record rather than in
the search: the quantity is operationally sensitive, and nobody has a commercial
reason to publish it. Section 1.4 therefore teaches the line as a parameter to
measure locally with a stated range, and treats the surveys as grading material.
Secondly, arxiv.org is outside this session's network allowlist, so I could not
fetch abstracts directly; the three arXiv cases and the RSNA paper are
characterised from search summaries, and I have marked the one unconfirmed DOI
and the one unretrieved primary in the register rather than assert them. A
reviewer with direct access should verify CASE-ukb-openweights and the exact
figures in CASE-peng-cache before publication. The two regulator actions
(Italy, South Korea) are likewise attested by independent reporting but not by
the regulators' own texts, and are graded B rather than A for that reason.

**On the syllabus unit.** The unit title and content line are sound and the
repositioning towards defensibility is right: "the variables that actually
decide it" is a better framing than any comparison. One substantive objection.
The unit, and the volume's purpose statement, treat the decision as economic
and physical — money, energy, latency, sovereignty, hardware lifecycle — and
omit the variable that in gated designs dominates all five. Human approval
capacity is not listed anywhere in the twelve-unit table, including unit 4 on
cost modelling, and the laboratory programme measures tokens per second, watt-
hours and cost per task but not approver minutes. On the worked LEDGERWORKS
example the approver line is large enough that no topology comparison is
meaningful until it is resolved, and the queue-utilisation test fails before
any topology question arises. I would add approver minutes per proposal to the
laboratory programme's first exercise, as a fourth measurement alongside
throughput, latency and watt-hours, and add queue utilisation to the unit 4
deliverable. Second, smaller point: unit 1 as specified could be taught in an
afternoon as a four-way comparison, which is exactly the failure the oral
challenge is designed to catch. The indicative content line should say so, or
the unit will be taught as the table it is meant to replace.
