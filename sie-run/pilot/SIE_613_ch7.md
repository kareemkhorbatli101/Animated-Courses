# Chapter 7 — Offline and intermittent operation

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 7 of 12 · **Learning outcomes addressed:** LO1, LO2, LO4, LO6
> **Status:** draft, 2026-12-10

A hybrid topology buys inference from somewhere else, and in doing so it buys
that somewhere else's availability. This chapter treats the sentence "the
deterministic floor must survive the outage" as a claim to be tested rather
than a principle to be asserted, and the test has a clear result: the floor
survives only where the dependency sits on the probabilistic path alone. A
clinic that cannot record an order because an external endpoint is unreachable
has not suffered a degraded service; it has discovered that its system of
record acquired an availability dependency nobody priced. By the end of the
chapter the reader can locate that dependency in a design, enumerate the
admissible degraded modes rather than discover one during an incident, specify
an offline buffer whose replay is safe and whose record is not worse than the
record it replaces, size a standby, and put the whole thing on the cost model
as named lines with switching values. The deliverable is not a resilient
architecture but a drill that produces numbers, because expected unavailable
hours is the one term in this model nobody has published.

## 7.1 The dependency the design acquired

```yaml
id: SIE613-07-01
title: The dependency the design acquired
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-01-01, SIE613-04-01]
cases: [CASE-service-tiers (T1), CASE-api-error-terms (T1), CASE-cloudflare-1118 (F2), CASE-aws-use1 (F2), CASE-fca-opres (S1), CASE-sp80053-contingency (S1), CASE-outage-arithmetic (P5)]
artefact: ART-613-07-A
outcome: LO1
durability: durable
review_by: 2029-06
```

Place a function in the grid of authority levels (SIE 611, unit 1) and the
availability question answers itself. A probabilistic component in P-read or
P-propose produces something a human or a deterministic validator then acts on.
If that component is unreachable, the proposal does not arrive. Whether the
record can still be written is a separate fact about the write path, and it is
decided by one question: does the deterministic write require an input that
only the probabilistic component produces.

Where it does, the two components are in series, and serial composition
multiplies. A write path whose own machinery is available 99.9% of the time and
which cannot complete without a call to an endpoint available 99.5% of the time
is available 99.4% of the time, which is about 52 hours a year. The arithmetic
is trivial and the design error it describes is not: the organisation believed
it had added a convenience to a system of record and had in fact added a term
to that system's availability product. These figures are constructed arithmetic
over published targets, not a measurement of any installation [C, constructed, supports no empirical claim].

The published terms make the size of the term visible, and they are worth
reading rather than assuming. One frontier provider documents three service
tiers. Of the default it says: "The standard tier is the default service tier
for all API requests. The API prioritizes these requests alongside all other
requests with best-effort availability." The only uptime figure anywhere in
that material attaches to the other tier — "Priority Tier targets 99.5 percent
uptime with prioritized computational resources" — and three qualifications sit
on top of it. The page opens "Service tiers are legacy." Capacity commitments
are "no longer available for purchase", with existing commitments running to
their contract end date. And the tier is documented as unsupported on every
model in the provider's current generation [A, 2026-12, published terms,
consulted 2026-12-10; D for any availability inference]. So the engineer
specifying a validated write path against a current model on the default tier
is specifying it against best-effort availability with no published number at
all. That is not a criticism of the provider; it is the term the design has to
carry, and a cost model that omits it has omitted a constraint rather than a
rounding error.

Two further properties of the dependency defeat the obvious mitigation. The
first is that overload is documented as a shared condition, not an independent
one: the provider's error reference records 529 `overloaded_error` as "The API
is temporarily overloaded" and warns that "A 529 error can occur when the API
experiences high traffic across all users" [A, 2026-12, published terms]. A
failure correlated across all customers is not smoothed by having more
customers. The second is that two providers are not two independent
dependencies when they share a layer beneath. In the global network failure of
18 November 2025, a permissions change altered a query's output, producing an
oversized configuration file that crashed the module consuming it; several
widely used model services were unreachable for part of the roughly six hours
to full recovery [B, 2025-11, operator's published post-incident account]. The
regional impairment of 19–20 October 2025 ran about 14.5 hours on a published
root cause in internal DNS automation for a database's regional endpoints [B,
2025-10, operator's published account]. Neither event was a model failure.
Both took model-dependent paths down.

The standards catalogue states the obligation this creates in terms that
survive the next product cycle. NIST SP 800-53 requires a contingency plan
that "Identifies essential mission and business functions and associated
contingency requirements" and that "Addresses maintaining essential mission and
business functions despite a system disruption, compromise, or failure", with
the supporting guidance naming the specific moves this chapter enumerates:
"orderly system degradation, system shutdown, fallback to a manual mode,
alternate information flows" [A, SP 800-53 control catalogue version 5.2.0,
last modified 2026-10-22, CP-2]. And the accountability does not move with the
dependency. A financial-services regulator's published observations record that
firms had until 31 March 2025 to be able to operate important business services
within their impact tolerances, that mapping must include third-party
relationships capable of affecting that ability, and that the firm remains
answerable where a third party fails — while conceding that staying inside
tolerance during a severe third-party outage would be a complex challenge
[C, 2025–2026, regulator's guidance, search-index rendering of the primary
page; `www.fca.org.uk` is not reachable in this container].

So the chapter's governing sentence, restated as something testable: the
deterministic floor survives an outage if and only if every D-write it performs
can complete without a probabilistic input, and the system records that it did
so. Three questions settle it for any function. Does unavailability block a
write. Does it block a read. Does the record afterwards show which mode the
work was done in. On LEDGERWORKS, suggested coding of journal lines fails all
three when the period-close routine requires every line coded and the coder is
external. On CARELINE, extraction that produces the coded element of an order
fails the first.

### Questions

1. **(applied)** Take the LEDGERWORKS period-close routine and the suggested
   coding of journal lines. Write the serial availability expression for the
   close, state every component in it, and identify the single change to the
   write path that removes the external term. Report the assumed availability
   of each component and its source.
2. **(judgement drill)** A clinical lead asks for extraction to populate the
   coded element of an order, because free-text orders are the larger clinical
   risk. Accepting makes the order write depend on an external endpoint;
   refusing leaves the free-text risk in place. Decide, and state the condition
   under which you would decide the other way.
3. **(evidence drill)** The sentence "the provider offers 99.5% uptime" is
   circulating in your team. Grade it against the terms quoted in this section
   and write the supportable form in one sentence.

## 7.2 What the terms describe, and what no one has measured

```yaml
id: SIE613-07-02
title: What the terms describe, and what no one has measured
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-07-01]
cases: [CASE-api-error-terms (T1), CASE-service-tiers (T1), CASE-gpt45-deprecation (F2), CASE-azure-retirement-policy (P4), CASE-apifailure-preprint (M1), CASE-gateway-errorrates (P4)]
artefact: ART-613-07-B
outcome: LO6
durability: perishable-12m
review_by: 2027-12
```

An availability dependency is monitored through the failures it produces, so
the error surface is what to read first, and it distinguishes conditions a
degradation design must treat differently. A
429 `rate_limit_error` covers three unlike situations — a rate limit, a usage
tier's monthly spend cap, and a workspace spend limit — and the documentation
records that the spend-cap variant "has no `retry-after` header and keeps
failing until access resumes". It also records that "A sharp increase in usage
can also cause a 429 even while you're under your rate limits". A 504
`timeout_error` also arrives "with other status codes, such as a 500", and a
503 carrying `overloaded_error` "counts as a 5xx, not as a 529" [A, 2026-12,
published terms, consulted 2026-12-10]. Four are transient and one is a wall that retrying cannot clear. A client
mapping all of them onto one retry policy will hammer the wall and give up on
the transients too early.

The retry defaults are published, which makes them a parameter rather than a
mystery. The provider's software development kits retry "up to two times
(three attempts in all)", follow an `x-should-retry` header where present,
otherwise retry "connection errors, timeouts, and the statuses 408, 409, 429,
and 500 and above", and wait as a `retry-after` header directs, "otherwise, it
uses exponential backoff from 0.5 to 8 seconds" [A, 2026-12, published terms].
Two consequences follow. The timeout a clinician experiences is the configured
timeout times the attempt count. And the retry budget is where a correlated
outage becomes a self-inflicted one: every client in the estate retrying three
times against a provider under general load triples the offered load at exactly
the wrong moment.

The documentation also supplies this programme's own standing lesson from the
publisher's side. On a streamed response, "an error can occur after the API
returns a 200 response. In that case, error handling doesn't follow these
standard mechanisms", and "The SDK doesn't retry an error in a stream"
[A, 2026-12, published terms]. A health check that records a 200 has recorded
nothing about whether the work completed. Monitoring that tests for a response
rather than for a usable response will report an available dependency through
an outage its users can see.

A second kind of unavailability is permanent and scheduled, and the terms treat
it as product lifecycle rather than availability. A large
preview model was announced deprecated on 14 April 2025 and removed from the
interface on 14 July 2025, about three months' notice, with the provider's own
developer forum recording users hitting not-found errors after the cutoff
having missed the notice [A for the dates and notice; C for the disruption,
2025, provider announcement plus an independent forum attestation]. One
hyperscaler publishes at least 60 days' notice before retiring a generally
available model and at least 30 before upgrading a preview, with emergency
retirement on shortened notice reserved for compliance or security issues and
rollout region by region without a per-region schedule [A as documentation of
the published terms, consulted 2026-12]. The service-tier terms close the loop: a capacity
commitment is defined over "A specific model version" [A, 2026-12, published
terms]. The availability commitment and the version commitment are one object,
so a version retirement is an availability event arriving with notice and a
re-validation bill (unit 4's line L7) rather than an incident page.

What the engineer cannot get is the number the model most needs: how often, and
for how long, a hosted frontier endpoint is actually unavailable. **No published
measurement of hosted-model endpoint availability with a stated method, a
stated denominator and a named measurement point was located.** The search
covered provider status-page histories, operator post-incident accounts, the
reliability-measurement preprint literature, commercial gateway telemetry and
analyst availability trackers. Four kinds of thing exist; none is that number. A 2025 preprint computes mean time to repair and mean time between
failures across eight services from three providers; it could not be retrieved
here — `arxiv.org` has no DNS answer and `huggingface.co/papers` returned 404
for its identifier — so no figure from it is quoted and the row records only
what it measures [C, 2025, preprint, primary not retrieved]. A commercial
gateway publishes monthly per-provider error rates, reporting for June 2026 a
median major provider at 0.09% of requests failing with a provider 5xx and
0.12% rate-limited; the publisher sells routing between providers, the
denominator is attempts rather than user-visible requests, and failed attempts
are counted even where the gateway's own fallback returned an answer [D, 2026,
vendor telemetry, method partly disclosed, conflicted]. That last property is why the
figure supports nothing and is worth reading anyway: per-attempt and
per-request availability are different quantities, and the gateway's fallback
converts one into the other. Status-page tallies and analyst "disruption day"
counts share the older defect — a count of detected or reported events has no
denominator and is not a rate. The gap looks like one in the public record
rather than in this search, for the structural reason already recorded for the
missing run-to-run agreement measurement (SIE 605, unit 5): provider-side
capacity and routing are not observable from outside. Until it closes,
expected unavailable hours is a local parameter, and section 7.6 treats it
as one.

### Questions

1. **(diagnostic)** `print: drop` — Match each to the correct client
   behaviour: 429 with `retry-after`; 429 from a tier spend cap; 529; a 200
   followed by a mid-stream error. Options: retry after the stated delay; stop
   retrying and degrade; retry with backoff; treat as a failed request and do
   not rely on the status code.
2. **(applied)** Instrument the CARELINE extraction call for one week with
   ART-613-07-B. Report attempted calls, user-visible failures, the two rates
   separately with both denominators named, and the longest single period in
   which no call succeeded.
3. **(evidence drill)** A vendor deck states "99.9% availability measured
   across 215 services". Name the three things you must know before the figure
   can enter a cost model, and say which of them the sources in this section
   disclose.
4. **(discussion)** Provider-side capacity is not observable from outside, so
   the availability figure a cost model needs cannot be measured by the
   customer. Is the right response to demand it contractually, to measure
   user-visible availability at the customer's own boundary and treat the cause
   as irrelevant, or to design so that the figure does not matter.

## 7.3 Degradation is enumerated, not discovered

```yaml
id: SIE613-07-03
title: Degradation is enumerated, not discovered
reading_minutes: 8
with_questions: 12
prerequisites: [SIE613-07-01]
cases: [CASE-ehr-downtime-cohort (M1), CASE-federal-ehr-2025 (F3), CASE-sp80053-contingency (S1), CASE-aiact-robustness (S1), CASE-vllm-preemption (P2), CASE-icu-alarms (P1)]
artefact: ART-613-07-A
outcome: LO4
durability: durable
review_by: 2029-06
```

Graceful degradation is not a property a system has. It is a finite list of
modes, each written down in advance with its own authority level, its own
record, and its own owner. Five modes exhaust the useful space for a
probabilistic component on a records system. **Refuse the function** and tell
the user why, leaving the deterministic path untouched. **Queue the proposal**
for generation when the endpoint returns, which defers work rather than losing
it. **Substitute a deterministic rule** of lower quality — the last coding
used for this supplier, the default dose for this protocol — labelled as such
in the record. **Substitute a local model**, which is section 7.5. **Carry on
without the proposal**, which is admissible and is the honest answer whenever
the function was never load-bearing. The design decision is made per function,
and the artefact that records it is ART-613-07-A.

Two of those five are not what an unconfigured system does. An unconfigured
system either blocks, because a timeout sits in front of a commit, or fails
open, because the call's failure is swallowed and the write proceeds without
the check. Fail-open is the specific error to design against here, and this
volume already carries the strongest available statement of it: a commit gate
and a dashboard are indistinguishable in the policy text, because the action a
validator takes on refusal is a configuration field (the validation-action
finding, SIE 611, unit 5). The rule holds under outage conditions too. A validator may not downgrade refusal to a warning because its
own dependency is unavailable. If the validator needs the model, the validator
has inherited the model's availability, and the floor has moved.

The standards catalogue licenses the deliberate version of all five modes and
is unusually explicit that a degraded control is still a control. CP-12 directs
a system to "enter a safe mode of operation" when defined conditions are
detected, and the guidance describes that mode as one that "restricts the
operations that systems can execute", allowing "only selected functions to
execute that can be carried out under limited power or with reduced
communications bandwidth". CP-13 covers substitution directly: employ
alternative mechanisms "when the primary means of implementing the security
function is unavailable or compromised", with the guidance conceding that
"The mechanisms may be less effective than the primary mechanisms." SI-17
requires fail-safe procedures for defined failures and names this chapter's
condition among them — "Failure conditions include the loss of communications
among critical system components or between system components and operational
facilities" — with the permitted procedures including "doing nothing"
[A, SP 800-53 catalogue 5.2.0, 2026-10-22, CP-12, CP-13, SI-17]. The binding
regulation is weaker and should be quoted as weak: high-risk systems "shall be
as resilient as possible regarding errors, faults or inconsistencies", and
"The robustness of high-risk AI systems may be achieved through technical
redundancy solutions", which may include backup or fail-safe plans
[A, Regulation (EU) 2024/1689, Art 15(1), 15(4)]. Redundancy is named as one
permitted means, not required; the design obligation is resilience, and the
choice among the five modes is the engineer's.

The mode list has to be ordered by what actually happens, and the measured
answer is that total unavailability is the rare case. A retrospective matched
cohort at one academic medical centre identified 2,047 record-system downtime
incidents over six years, excluded 1,854 of them at a median duration of one
minute, and analysed the remaining 176: median duration 152 minutes
(interquartile range 86–269), of which **145 (82%) were impairments and 31
(18%) were outages**, with computerised provider order entry among the affected
applications in 29 (16.5%) [B, work 2011–2016, published 2019, single centre,
peer-reviewed matched cohort, n=176 episodes]. Eighty-two per cent of the
events that mattered were partial. A health check with two states cannot see
them, and a degradation design with two modes cannot answer them. The same
pattern appears inside the serving layer, where a request can be evicted and
restored by recomputing its prefill or swapping its blocks, and can thrash —
preempted again after a few tokens, so work repeats without progress
[C, 2026-11, preprint and engine documentation, mechanism only]. From outside,
thrashing looks like a slow endpoint, not a failed one.

Degradation also has a human cost that the mode list must carry. A mode that
replaces one unavailable proposal with a stream of warnings is not a graceful
degradation. A qualitative meta-synthesis of eleven studies found that high
alarm volume increased nursing workload and reduced trust in the alarms
themselves [B, 2025, evidence synthesis across eleven studies]. The applicable
design rule is that a degraded mode is specified with its notification budget,
and a mode that exceeds the budget is not shipped. Where a whole records system
goes down the fallback is institutional rather than technical: in the
nationwide outage of a federal electronic health record reported on 4 or 5
March 2025 — the renderings disagree on the date — hospitals were instructed to
use standard contingency procedures, with roughly five and a half hours
reported for restoration across six medical centres and 26 community clinics
[C, 2025-03, search-index renderings of press accounts; several outlets
reporting one incident is one attestation, and the operator's own notice was
not retrieved].

### Questions

1. **(applied)** Complete ART-613-07-A for three CARELINE functions: coded
   extraction on the ordering path, visit summarisation, and appointment
   reminder drafting. Assign each a mode from the five, and for each state what
   the record shows afterwards.
2. **(case extension)** The cohort study found 82% of consequential events were
   impairments rather than outages. Re-specify your degradation trigger for the
   impairment case: what observable, measured where, over what window, moves
   the system into a degraded mode, and what moves it back.
3. **(judgement drill)** Your validator calls the model to check whether a
   proposed journal-line coding is consistent with the narrative. The endpoint
   is unreachable during period close. Choose between blocking the close,
   passing the lines unchecked with a flag, and passing them with the
   lower-quality deterministic rule. Defend the choice to an auditor.

## 7.4 The buffer is a record, and the replay is the hard part

```yaml
id: SIE613-07-04
title: The buffer is a record, and the replay is the hard part
reading_minutes: 9
with_questions: 13
prerequisites: [SIE613-07-03]
cases: [CASE-fhir-conditional-create (S1), CASE-ehr-downtime-lab (M1), CASE-fp-nondeterminism (P1), CASE-agent-tokens (P1)]
artefact: ART-613-07-A
outcome: LO4
durability: durable
review_by: 2029-06
```

Queueing is the mode teams choose most readily and specify least. A buffer that
holds work through an outage is itself a record, written under different rules
from the record it feeds, and someone has to reconcile the two afterwards.
Three properties decide whether that is possible: whether the buffer keeps both
times, whether its replay is safe, and whether what it captured is as good as
what the online path would have.

A buffered entry carries two dates, and conflating them destroys the audit
trail retention duties require (unit 4, line L11). Valid time is when the
fact was true. Transaction time is when the system learned it, which during a
flush is hours later and in bulk. A buffer stamping only the flush loses the
first; one stamping only the decision loses the second and makes the record
look as though it was always there. CARELINE carries the cautionary instance in its own schema: appointment
cancellations were recorded by deletion before 2018, so historical utilisation
is unrecoverable from the live table — the limiting case of a record keeping
neither time.

Replay safety is where the published specification is thinner than the design
needs, and the honest reading matters more than the reassuring one. FHIR R4
defines conditional create: a client may "create a new resource only if some
equivalent resource does not already exist on the server", and "The client
defines what equivalence means in this case by supplying a FHIR search query"
in an `If-None-Exist` header. The server's behaviour is specified by match
count — "No matches: The server processes the create as above"; "One Match: The
server ignores the post and returns 200 OK"; "Multiple matches: The server
returns a 412 Precondition Failed error indicating the client's criteria were
not selective enough" — and the stated purpose is to "avoid the risk of two
clients creating duplicate resources". Three qualifications travel with it.
The specification says of this family that "the conditional create, update,
patch and delete are trial use until further experience is gained with their
use"; servers "can choose which of these interactions are made available"; and
versioning is declared at one of three levels, only the third —
`versioned-update` — making a version-aware update mandatory
[A, FHIR R4 normative source read at the specification's own repository,
consulted 2026-12-10; the conditional-create material is at trial-use status,
which the register records]. So the
de-duplication on which a clinic's flush depends is a client-written search
expression, evaluated by an optional interaction at trial-use status, and a
single match returns 200 OK — success, indistinguishable at the status code
from a create. A buffer assuming exactly-once semantics from this has assumed three things the
text does not grant.

The second trap is specific to probabilistic components and has no analogue in
ordinary store-and-forward. Replaying a *call* is not replaying a *result*. A
controlled study of reasoning models under greedy decoding in 16-bit floating
point found accuracy swings up to 9 points and response-length swings of about
9,000 tokens attributable to accelerator count, accelerator type and evaluation
batch size, traced to floating-point non-associativity at limited precision
[A, 2025, controlled study, peer-reviewed venue]. The design consequence is
blunt: a queued prompt generated on flush produces a new proposal, not the one
the clinician would have seen, and its valid time is the flush. Where the
buffered item is a proposal a human already acted on, buffer the output and the
identifier it derived from; where none has, buffer the request and stamp the
proposal at the flush. Those are different records and the artefact
distinguishes them.

Capture quality is the finding the literature supplies, and it runs against the
intuition that a manual fallback at least preserves the facts. A study of a
2016 ransomware-driven total downtime — all systems down about 48 hours, then
about 48 hours of partial restoration, the laboratory off network almost four
days — measured turnaround against the same period a year earlier and found 11
of 15 test types delayed, nine significantly, mean turnaround up 20 minutes or
62%, ranging from 8 minutes (32.5%) to 36 minutes (173%). The authors then report what the fallback record was worth:
"the archival data were incomplete due to inconsistencies in the downtime paper
records"; "The manual review and reporting steps were rarely documented despite
being required by the downtime procedures"; and "none of the paper records from
one of the two hospitals were sufficiently complete for a meaningful analysis"
[B, work 2016, published 2019, one 300-bed facility analysed, 293 downtime
observations against 10,376 normal, peer-reviewed]. Note the denominators, and
note that four tests appeared *faster* during downtime, which the authors
decline to interpret on the grounds of too few downtime observations. A
degraded mode is a measurement regime as well as an operating one, and the
first thing it degrades is its own evidence. Sizing follows: where buffered
work is agentic, token consumption per task is a distribution — runs on the
same task have been measured differing by up to 30× in total tokens [C, 2026,
preprint, abstract read] — so the buffer is sized from a percentile and the
flush from a rate limit.

### Questions

1. **(applied)** Specify the CARELINE offline buffer schema. Include valid
   time, transaction time, the mode the entry was captured in, the de-duplication
   key, and the field that records whether a human acted on a proposal before
   the flush. Then write the query that finds entries whose replay would be
   ambiguous.
2. **(case extension)** The downtime study's paper records were too incomplete
   to analyse at one of two hospitals. Take your buffer design and state the
   minimum set of fields whose absence would put it in the same position, then
   make each one non-nullable or justify why not.
3. **(evidence drill)** "Four laboratory tests were faster during the outage."
   Grade the claim, identify the missing quantity, and write the sentence the
   authors wrote instead.
4. **(judgement drill)** Your clinic's buffer holds 400 unflushed extraction
   requests after an eight-hour outage. Flushing generates 400 new proposals
   needing clinician review on top of a normal day's load. Decide what to flush,
   what to discard, and what to record about the discard.

## 7.5 A standby is a second system, and it is idle by design

```yaml
id: SIE613-07-05
title: A standby is a second system, and it is idle by design
reading_minutes: 8
with_questions: 12
prerequisites: [SIE613-07-01, SIE613-07-03]
cases: [CASE-serverlessllm (P1), CASE-aks-coldstart (P2), CASE-concurrency-cost (P1), CASE-mamai-offline (P2), CASE-sp80053-contingency (S1), CASE-fhir-conditional-create (S1)]
artefact: ART-613-07-B
outcome: LO1
durability: perishable-24m
review_by: 2028-12
```

The fourth degraded mode substitutes a local model, and it is the one that
looks like an architecture rather than a compromise. It also acquires a second deployment with its own capacity, lifecycle,
measurement and owner. Three failure modes account for most of its disappointments, and all
three are visible before the outage: the standby is not running, it is stale,
or it has never been measured on the task.

The standards catalogue states the first requirement in a form worth adopting
verbatim as an acceptance condition. SI-13 asks an organisation to determine
mean time to failure for the components in question and to "Provide substitute
system components and a means to exchange active and standby components", with
the guidance adding that "Standby components remain available at all times
except for maintenance issues or recovery failures in progress" and that "The
preservation of system state variables is also critical to help ensure a
successful transfer process". CP-7 requires an alternate processing site with
agreements "to permit the transfer and resumption" of operations for essential
functions within a defined period, naming the modern form: "failover to a
cloud-based service provider or other internally or externally provided
processing service". CP-10 requires recovery and reconstitution "to a known
state" [A, SP 800-53 catalogue 5.2.0, 2026-10-22, SI-13, CP-7, CP-10]. Read
together they rule out the design most organisations have, in which the standby
is a container image and a runbook, and the cost of making it run is the
subject of the rest of this section.

Cold start is the first quantity. A peer-reviewed serverless-inference system
locates the dominant cost in checkpoint loading and addresses it by keeping
checkpoints across the host's memory and solid-state tiers in a load-optimised
format, reporting 3.6–8.2× faster loading than two standard loaders in
micro-benchmarks and 10–200× end-to-end latency reduction in its own scenarios
— two figures measuring different quantities, which several secondary accounts
conflate [B, 2024, peer-reviewed systems measurement]. A vendor engineering
benchmark of cold start from zero for a quantised mid-sized open-weight model
on one node with a single 80 GB accelerator measured 15 minutes 45 seconds
pulling weights from a model hub to local disk, against 13 minutes 35 seconds
streaming them from object storage, on a single run per arm with the author's
own caveat that results vary with model, machine size, region, storage
configuration and software versions [C, 2026-07, vendor benchmark, n=1 per
arm]. Minutes, not seconds. A standby started on demand is not a response to a
35-minute incident; it is a second incident starting at the same time.

So the standby must be warm, and a warm standby is the worst case for the cost
model's dominant term. Unit 4's underutilisation penalty is 1 ÷ U applied to
the capital and running lines, and the measurement behind it is unambiguous
about its size: across six serving configurations at seven arrival rates on one
accelerator, effective cost ranged $0.21–$15.25 per million output tokens on
identical hardware, with the penalty 2.5–24× at 1–10 requests per second and up
to 36.3× at 1 request per second; one dense 8-billion-parameter configuration
sat at 24.4× at 1 request per second and fell to 1.18× at 25 [B, 2026,
controlled measurement, 42 and 56 runs, instrument released]. A standby exists
to be idle, so its utilisation is near zero by construction and its cost per
unit of work is unbounded. That is not an argument against standbys but for pricing them as a capacity
reservation (line L20 below) rather than as inference, and sizing them to the
degraded-mode workload — a clinic in a degraded mode is not doing everything it
does online.

Staleness and measurement are the other two. A fallback model is a different
model, so it needs its own run through the quantisation acceptance rubric
(unit 3) and its own result on the student's own evaluation set (SIE 605);
inheriting the primary's acceptance is the same error as inheriting a ledger row
without reading the primary behind it. Version skew is scheduled rather than
accidental, since the primary's version moves on the provider's notice periods
and the standby's on the organisation's. And the fallback obeys the same
write-path rules: its proposals enter the pipeline of section 7.4 and must carry
the same de-duplication keys, or the flush produces two orders where the clinic
intended one [A, FHIR R4 normative source, conditional create at trial-use
status].

The implementation evidence for a genuinely offline clinical path is thin and
should be reported as thin. One 2026 research prototype describes an on-device
medical retrieval system for nurses and midwives running fully offline on
commodity mobile hardware, evaluated at retriever, generator, end-to-end and
latency layers; its identifier returned 404 on the preprint-full-text route and
`arxiv.org` has no DNS answer here, so no figure is quoted [C, 2026, preprint,
primary not retrieved]. **No measured field trial of an offline fallback model
inside a records system under a real link failure was located.** The search
covered offline and edge clinical deployments, the intermittent-connectivity
literature and vendor accounts of offline capability; the vendor material makes
outcome claims with no instrument and is excluded, and named in the register so
a later chapter does not mistake it for evidence.

### Questions

1. **(applied)** On MERIDIAN, cost a warm standby for attendance-note
   summarisation using unit 4's lines with the measured underutilisation range.
   Report the standby's cost per unit of degraded-mode work and the primary's
   cost per unit of normal work side by side, with U stated for each.
2. **(judgement drill)** Your warm standby costs more per year than the entire
   external inference line it protects. Decide whether to keep it, and name the
   quantity — not the principle — that makes the decision.
3. **(case extension)** The cold-start benchmark ran one trial per arm. Design
   the repetition that would let you put a number in line L20's tested-range
   column, and say how many runs you need and why.
4. **(diagnostic)** `print: drop` — Which of these satisfies SI-13's "remain
   available at all times": a container image in a registry; a model loaded in
   accelerator memory and serving synthetic traffic; a documented runbook for
   provisioning on demand; a nightly batch job that loads the model and exits.

## 7.6 Pricing the dependency, and the drill that produces the parameter

```yaml
id: SIE613-07-06
title: Pricing the dependency, and the drill that produces the parameter
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-07-01, SIE613-07-02, SIE613-07-05]
cases: [CASE-aws-use1 (F2), CASE-cloudflare-1118 (F2), CASE-accurx-scribe (F2), CASE-federal-ehr-2025 (F3), CASE-scribe-timemotion (P1), CASE-fca-opres (S1), CASE-greenbook-switching (S1), CASE-outage-arithmetic (P5)]
artefact: ART-613-04-A
outcome: LO2
durability: perishable-24m
review_by: 2028-12
```

An availability dependency has a cost line, so unit 4's model is extended
rather than rebuilt, keeping the numbering through L18.
**L19, availability dependency:** expected unavailable hours per year × units
of work affected per hour × incremental cost per unit of the chosen degraded
mode. **L20, standby capacity:** the warm standby priced as a reservation at
its own measured utilisation, not as inference (section 7.5).
**L21, buffer and reconciliation:** buffer storage and retention, plus
reconciliation engineer-hours and approver-hours per flush, plus the cost of
resolving ambiguous replays. **L22, drill:** the rehearsal cost per period, the line
most often omitted because it buys nothing visible. L19 is the line to watch: it is a product of three terms, and expected
unavailable hours has no published measurement (section 7.2), so under the
model's own gates it is reported assumed, and an assumed term in a product
makes the output a range.

The right response to an assumed term is a switching value, not a point
estimate. Central government appraisal guidance defines a switching value as
the value a key input would need to take for the recommended option to switch
to another, directing that "Switching values, the values at which decisions are
likely to change, should be shown where appropriate" [B, 2026 edition, central
government appraisal guidance, graded down because the primary document did not
resolve in this session]. For L19 that value is the one the topology decision
record (unit 1) needs: the expected unavailable hours at which the local
topology stops being more expensive.

The parameter's plausible range comes from events, and three events are not a
rate. A regional impairment ran about 14.5 hours on 19–20 October 2025, on a
published root cause in internal automation managing DNS records for a
database's regional endpoints [B, 2025-10, operator's published account]. A
global network failure beginning 11:20 UTC on 18 November 2025 took about six
hours to full recovery and left several widely used model services unreachable
[B, 2025-11, operator's published account]. At the other end, a clinical
documentation vendor's own incident record for 27 April 2026 reports its
assistant unavailable for 1 hour 35 minutes with an authentication failure
shown to users, and notes clinicians may not have had access to previous notes
during the window [C, 2026-04, vendor's own incident record read only as a
search-index rendering; `intercom.help` does not resolve here]. That last is
the instructive shape: what failed was not the model. Three durations from 1.6 to 14.5 hours, from three causes, none of them
inference, are a range for a sensitivity analysis and nothing more.

The cost per unit of the degraded mode is locally measurable, and published
work gives the order of magnitude. A prospective time-motion study in which
five trained observers timed 169 consultations by nine clinicians found
documentation time per consultation of 5.3 minutes without an ambient
documentation tool against 4.5 with it, a 15.0% reduction (P=.036); the tool
was not integrated with the record system, so note transfer fell outside the
measured interval [B, fieldwork Dec 2024–May 2025, peer-reviewed, Singapore
outpatient clinics]. Read in the direction this chapter needs, that difference is the
per-consultation penalty of working without the tool, for one adjacent task at
one site. It is not CARELINE's ordering penalty, and the artefact asks for the
local figure.

The worked arithmetic, constructed over unit 1's and unit 4's measured inputs
and this chapter's published terms [C, constructed, supports no empirical
claim]: LEDGERWORKS at 240 proposals a working day, a degraded mode that costs
0.8 approver-minutes more per proposal at £46 an hour, and 8 assumed unavailable
hours a year at 7.5 working hours a day gives L19 ≈ 240 × (8 ÷ 7.5) × 0.8 ÷ 60
× £46 ≈ **£157 a year** — three orders of magnitude below the approver line
itself, which is why on LEDGERWORKS the dependency is a design question and not
a cost question. On CARELINE the same arithmetic gives a different verdict, because the blocked
unit is an order rather than a coding suggestion and the refusal mode is not
available: the switching value is reached not in pounds but at the first hour
in which an order cannot be recorded. That asymmetry is the chapter's result,
and why two formally identical architectures take different modes from section
7.3.

Both the parameter and the evidence come from the drill. This unit's laboratory
exercise severs the clinic sandbox's wide-area link and requires the hybrid
design to degrade with every deterministic function unaffected; ART-613-07-B is
its measurement protocol. The standards catalogue makes rehearsal an obligation rather than good
practice, requiring that lessons learned from contingency plan testing be
incorporated into testing and training, and that resumption of defined
functions be planned within a defined period of plan activation [A, SP 800-53
catalogue 5.2.0, CP-2(g), CP-2(3)]. The
evidence matters as much as the design, because accountability does not move
with the dependency: a financial-services regulator's published observations
record that the firm remains answerable where a third party fails to keep
within impact tolerance [C, 2025–2026, regulator's guidance, search-index
rendering]. A drill that produced no numbers produced no evidence, the same
failure in the small as a decision record with no exit cost (unit 1).

### Questions

1. **(applied)** Extend your team's unit 4 model with L19–L22 for one
   LEDGERWORKS and one CARELINE function. Populate every provenance cell, and
   report the switching value of expected unavailable hours for each.
2. **(judgement drill)** L19 comes out at £157 a year for the LEDGERWORKS
   coding function. Decide whether that justifies dropping the degradation
   design, and state what else the line fails to capture.
3. **(case extension)** The three outage durations in this section come from
   three unrelated causes. Add a fourth event of your own finding, state its
   cause and duration, and say whether four events change the range, the
   distribution, or neither.
4. **(evidence drill)** A colleague proposes using the 15.0% documentation-time
   reduction as the degraded-mode penalty for CARELINE ordering. Grade the
   transfer and name the two differences that defeat it.

## Artefacts

### ART-613-07-A — Degraded-mode specification table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer accountable for the integration, with the mode
column co-owned by whoever owns the system of record for that function — the
financial controller on LEDGERWORKS, the clinical safety officer on CARELINE ·
**Usable as-is:** yes ·
**Feeds:** ART-613-07-B (which measures what this table claims),
ART-613-04-A lines L19–L22, ART-613-01-A rows on availability (unit 1),
ART-613-02-B serving-layer failure catalogue (unit 2), the studio topology
decision record (unit 12).

One row per function that calls a probabilistic component. A function with no
row is not deployed. The table is the answer to section 7.1's three questions
and is completed before the integration, not after the first incident.

| # | Function | Authority cell | Does the D-write require this input | Degraded mode | Trigger: observable, threshold, window | What the record shows | Recovery action | Notification budget | Falsification condition |
|---|---|---|---|---|---|---|---|---|---|
| | | D/P × read/propose/write | yes / no | refuse · queue · deterministic substitute · local model · proceed without | | mode flag, valid time, transaction time, derivation id | flush · regenerate · discard with reason · none | messages per user per hour | what would make this mode wrong |

**Rules.** (1) A row whose fourth column reads "yes" is rejected: the write
path is re-cut until it reads "no", or the function is refused. (2) The mode
"proceed without" requires a named person to accept that the proposal was
never load-bearing. (3) No row may specify a mode whose trigger is not
observable from the caller's own boundary. (4) A validator's own row may not
carry the mode "proceed without".

**Worked example — CARELINE, three functions.**

| # | Function | Cell | D-write needs it | Mode | Trigger | Record | Recovery | Notifications | Falsified if |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Coded extraction populating the coded element of an order | P-propose into D-write | **yes, as built** — re-cut to **no**: the order is accepted with a free-text element and a `coding_pending` flag | queue | two consecutive call failures, or p95 latency above 8 s over 5 min | mode flag on the order; coding valid time stamped at the flush | flush, with the coder reviewing the pending queue | 1 banner per clinician per session | a regulator requires coded-at-entry orders |
| 2 | Visit summarisation for the clinician's own review | P-read | no | proceed without | one call failure | summary absent, absence recorded | none | none | summarisation becomes the handover record |
| 3 | Appointment reminder drafting | P-propose | no | deterministic substitute — the template reminder | any failure | mode flag on the sent reminder | none; the substitute stands | none | the template breaches a tone or language duty |

Row 1 is the chapter in one line. As first designed it made an order
unrecordable during an outage; the re-cut moves the dependency onto the coding
rather than the order, and the cost is a pending-coding queue someone owns. Row
2 is the mode teams forget is available. Row 3 is cheaper than both and is
correct here because a reminder has a deterministic fallback of acceptable
quality, which the other two do not.

**When not to use this.** Not for functions with no probabilistic component.
Not as an incident runbook: it specifies steady-state behaviour in a degraded
mode, and the runbook is a separate document naming people. Not once — a new
endpoint, a new model version, or an inserted intermediary re-opens every row,
and the version and date are on the artefact for that reason. Not as a
substitute for the lawful-basis or clinical-safety assessment of the degraded
mode, which it feeds and does not perform.

### ART-613-07-B — Intermittent-connectivity drill protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer who owns the integration, with the drill scheduled
and signed off by whoever owns business continuity; the clinical or financial
owner signs the degraded-mode acceptance ·
**Usable as-is:** yes ·
**Feeds:** ART-613-04-A lines L19–L22 (it produces every assumed value in
them), ART-613-07-A (it falsifies rows), ART-613-01-C latency and
approval-latency measurement protocol (unit 1), the assessed total-cost model.

The drill severs the link rather than simulating a severed link, because the
failure modes of interest live in the client, the buffer and the people.
Every output is a count or a duration with a stated denominator; no output is
a score.

| # | Step | What is severed or forced | Measured | Reported as |
|---|---|---|---|---|
| D1 | Baseline | nothing | calls attempted, user-visible failures, p50/p95 latency, units of work completed, over one normal week | two rates, both denominators named |
| D2 | Hard outage | the wide-area link, for a stated duration | units of work completed in each degraded mode; units blocked; buffer depth over time | counts per hour, and peak buffer depth |
| D3 | Impairment | latency inflated to the trigger threshold, no failures | whether the trigger fired, and how long it took | seconds to detect; fired / did not fire |
| D4 | Answers-but-wrong | a 200 followed by a mid-stream error | whether monitoring recorded availability | recorded available / recorded failed |
| D5 | Wall | a non-retryable rejection with no `retry-after` | retry attempts made before the client stopped | attempts, and wall-clock blocked |
| D6 | Flush | link restored | replays attempted, duplicates created, ambiguous replays requiring a human | three counts, denominator = buffer depth at D2 |
| D7 | Record audit | nothing | fields missing from degraded-mode records against the D1 record schema | missing fields per record, as a proportion |
| D8 | Standby | primary endpoint blocked, standby invoked | seconds to first usable token from the standby; its acceptance result on the local evaluation set | seconds, and the rubric result |

**Gates.** (1) D7 is the pass condition that matters: if degraded-mode records
are missing fields the online path captures, the mode is not accepted whatever
D2 shows. (2) A drill that does not run D6 has not tested the design. (3) D8 is
run only where ART-613-07-A specifies a local-model mode; its absence is
recorded, not inferred.

**Worked example — CARELINE, 90-minute severed link, constructed figures
demonstrating the reporting form and not a measurement of any installation.**
D2: 61 orders recorded with `coding_pending`, 0 blocked, buffer depth peaking
at 61. D3: trigger fired at 14 minutes, because the threshold was written
against failures and the impairment produced none — the row in ART-613-07-A was
falsified by its own drill and rewritten to include a latency predicate. D4:
monitoring recorded the dependency available throughout. D6: 61 replays, 2
duplicates from an `If-None-Exist` query that matched on patient and date but
not on prescriber, 4 ambiguous. D7: 3 of 61 records lacked the derivation
identifier. The deliverable is those numbers, not the conclusion that the
design works.

**When not to use this.** Not on a production clinical system without the
clinical owner's written acceptance and a scheduled window — the drill creates
the condition it measures. Not as a load test: D3 inflates latency rather than
offered load, and capacity work belongs to unit 2's protocol. Not as a one-off
before go-live; the parameter it produces is perishable, and L19 inherits its
review date.

### ART-613-04-A v1.2 — Total cost model, extended with the availability lines

**Kind:** calculation model · **Version:** 1.2 (extends v1.1; the line
numbering of v1.0 and the residency lines L15–L18 are preserved and not
renumbered) · **Date:** 2026-12-10 · **Owner role:** unchanged — the engineer
accountable for the deployment, with L19 and L22 co-owned by whoever owns
business continuity and L21 by the owner of the system of record ·
**Usable as-is:** yes ·
**Feeds:** the studio topology decision record (unit 12), the assessed
total-cost model with sensitivity analysis, ART-613-07-A (which supplies L19's
mode) and ART-613-07-B (which supplies every measured value).

| Line | Formula | Value | Provenance | Grade, date, setting | Tested range | Switching value |
|---|---|---|---|---|---|---|
| L19 **Availability dependency** | expected unavailable hours/year × units of work affected per hour × incremental cost per unit of the degraded mode | | | | | |
| L20 **Standby capacity** | (capital ÷ life + running) × 1 ÷ U_standby, with U_standby measured in drill step D8 | | | | | |
| L21 **Buffer and reconciliation** | buffer storage × retention + flush events/year × (reconciliation engineer-hours + approver-hours) × rate + ambiguous replays × resolution minutes × rate | | | | | |
| L22 **Drill** | drills/year × (engineer-days + clinical or financial owner hours) × rate + any production window cost | | | | | |

**Gates added at v1.2.** (5) L19 is reported as a range whenever expected
unavailable hours is assumed rather than measured, and the model's output
carries the range. (6) A model with L20 populated and ART-613-07-A specifying
no local-model mode is rejected as inconsistent. (7) Where the degraded mode is
"refuse", L19's third term is the business cost of not doing the work, which is
named by the function's owner and not by the engineer.

**Worked example — LEDGERWORKS, suggested coding of journal lines, continuing
unit 4's figures [constructed arithmetic, not a measurement].** 240 proposals
per working day, 250 working days, loaded approver rate £46/hour, degraded mode
"deterministic substitute" costing 0.8 approver-minutes more per proposal, and
expected unavailable hours assumed at 8 per year across a 7.5-hour working day.

- L19 = 240 × (8 ÷ 7.5) × 0.8 ÷ 60 × £46 ≈ **£157/year**, reported as
  £59–£275 across an assumed 3–14 hour range.
- L20 = unmeasured; ART-613-07-A specifies no local-model mode for this
  function, so gate 6 applies and the line is struck rather than zeroed.
- L21 = 12 flush events × (1 engineer-hour + 2 approver-hours) ≈ **£1,400/year**
  at the same rates, which is nine times L19.
- L22 = 2 drills × 1 engineer-day at £368 ≈ **£736/year**.
- Switching value of expected unavailable hours at which L19 reaches the
  approver line L5 (£82,800): roughly **4,200 hours**, which is 48% of the year
  and outside any plausible range — so on this function the availability
  dependency is a design question, not a cost question, and the model says so
  in one cell.
- The same four lines on CARELINE's ordering path do not resolve, because the
  "refuse" mode is unavailable and gate 7's third term is not a dropped
  suggestion but an unrecordable order. The model reports the function as
  constraint-bound and refers the decision to ART-613-07-A row 1.

**When not to use this.** Not for a function with no probabilistic component,
where all four lines are zero and the model collapses to unit 4 v1.1. Not with
an assumed L19 presented as a point value — the gate exists because the term
most likely to be assumed is the one being multiplied. Not as a business
continuity plan: it prices the modes that plan selects and does not select
them. And not with an expected-unavailable-hours figure taken from a provider's
status page, for the reasons in section 7.2.

## Appendix A613-07 — dated figures (perishable-24m, review by 2028-12)

| Quantity | Value | Grade, date | Case |
|---|---|---|---|
| Default service tier's availability commitment | "best-effort availability"; no figure published | A as published, 2026-12 | CASE-service-tiers |
| Legacy priority tier | "targets 99.5 percent uptime"; commitments "no longer available for purchase"; unsupported on the current model generation | A as published, 2026-12 | CASE-service-tiers |
| Client retry default | up to two retries, three attempts in all; backoff 0.5–8 s absent a `retry-after` header | A as published, 2026-12 | CASE-api-error-terms |
| Overload status | 529 `overloaded_error`; "can occur when the API experiences high traffic across all users" | A as published, 2026-12 | CASE-api-error-terms |
| Record-system downtime episodes | 2,047 incidents in 6 years, 1,854 excluded at median 1 min, 176 analysed; median 152 min (IQR 86–269); 145 impairments (82%), 31 outages (18%) | B, work 2011–2016 | CASE-ehr-downtime-cohort |
| Downtime clinical effect | operating-room duration ratio 1.10 (95% CI 1.08–1.12, p<.001); postoperative stay 1.04 (1.01–1.08, p=.007); 30-day mortality 1.26 (0.81–1.98, p=.307) | B, work 2011–2016 | CASE-ehr-downtime-cohort |
| Total-downtime turnaround penalty | mean +20 min, +62%; range +32.5% to +173%; 11 of 15 test types delayed, 9 significantly | B, work 2016 | CASE-ehr-downtime-lab |
| Cold start from zero | 15 min 45 s hub-to-disk against 13 min 35 s streamed from object storage, single run per arm | C, 2026-07 | CASE-aks-coldstart |
| Underutilisation penalty | 1 ÷ U at 2.5–24× for 1–10 req/s, to 36.3× at 1 req/s; effective cost $0.21–$15.25 per M output tokens | B, 2026 | CASE-concurrency-cost |
| Published outage durations | ~14.5 h (2025-10); ~6 h (2025-11); 1 h 35 min (2026-04) | B, B, C | CASE-aws-use1, CASE-cloudflare-1118, CASE-accurx-scribe |
| Gateway-reported provider error rates | June 2026: median major provider 0.09% provider 5xx, 0.12% rate-limited, per attempt | D, 2026, conflicted | CASE-gateway-errorrates |

## Assessment notes

**7.1 Q1 (applied).** A good answer writes the product rather than a list, and
names every component on the critical path including the ones the student did
not install: the record system, the application, the network path, the
provider's endpoint. The marker is looking for the realisation that the
external term enters only because the close routine demands a coded line — so
the single change is to make the coding optional at commit and mandatory before
reporting, which moves the dependency off the write path. An answer that
proposes "add retries" or "add a second provider" has not understood serial
composition; a second provider removes the term only if it is independent,
which section 7.1 shows it often is not. Full credit requires a source and a
grade for each assumed availability figure, and the statement that the
provider's own figure is a target on a tier the deployment cannot buy.

**7.1 Q2 (judgement drill).** There is no clean answer and the marker should
not reward one. A strong answer separates the two risks by consequence class:
the free-text risk is a quality risk distributed across many orders, the
availability risk is a total-blocking risk concentrated in rare windows. It
then proposes the third option the question withholds — accept the order with a
free-text element and a pending-coding flag — and states the condition that
would defeat it, namely a rule requiring orders coded at entry. An answer that
simply picks a side without naming the switching condition scores poorly
however well argued.

**7.2 Q2 (applied).** The deliverable is two rates with two denominators and
one duration, not a percentage. Look for attempts against user-visible
requests kept separate, for the retry count folded into neither, and for the
longest no-success window computed over a stated window length. The common
error is to report the client library's error count as the availability figure,
which counts retried attempts; the second is to report availability as uptime
without saying at which boundary it was observed.

**7.2 Q4 (discussion).** Genuine disagreement, and all three positions are
defensible. The contractual position has the published terms against it: the
one commitment on offer is legacy, unpurchasable and absent on current models.
The customer-boundary position is the measurement this chapter recommends and
has the weakness that it cannot distinguish a provider outage from the
customer's own network, which matters for remedy but not for design. The third
position is the chapter's own and should not be awarded by default: a design
that makes the figure irrelevant has paid for a standby, and the student should
be pushed to price it. Reward answers that notice the regulator's position
makes the first option insufficient on its own.

**7.3 Q1 (applied).** Look for three different modes across the three
functions, not one mode applied three times, and for the recognition that the
ordering function as described fails the table's rule 1 and must be re-cut.
The record column is where answers thin out: a mode flag alone is not enough
without the two times and the derivation identifier. An answer that assigns
"local model" to all three should be asked where the standby's cost line is.

**7.3 Q3 (judgement drill).** The defensible answers are blocking the close and
substituting the deterministic rule; passing the lines unchecked with a flag is
the fail-open pattern the section argues against, and an answer choosing it
must confront the ruling that a validator may not downgrade refusal because its
own dependency is unavailable. Blocking is defensible if the close has
slack in the reporting calendar, and the strongest answers ask what that slack
is before deciding. Full credit requires the sentence the auditor will actually
want: which mode the lines were posted in, and where that is recorded.

**7.4 Q1 (applied).** The schema must separate valid time from transaction
time, and the strongest answers add a third field for the mode and a fourth for
whether a human acted before the flush — because that field decides whether the
output or the request is replayed. The ambiguity query is the discriminating
part: a good one finds entries whose de-duplication key matches more than one
candidate, which is the 412 case in the specification, and entries where a
human acted on a proposal that the flush would regenerate.

**7.4 Q4 (judgement drill).** Discarding is a legitimate answer and students
are often reluctant to give it. A strong answer triages by whether a human
already acted, discards the rest with a recorded reason and a count, and
notices that flushing everything transfers the outage's cost to the approvers
as a queue — which is unit 4's ρ gate firing a day late. Reward any answer that
computes the resulting ρ.

**7.5 Q1 (applied).** The two cost-per-unit figures must be reported with U
stated for each, and the standby's figure should come out absurd. That is the
point. A good answer then reframes the standby as a reservation and sizes it to
the degraded-mode workload rather than the primary one, and says what fraction
of the primary workload the degraded mode actually carries, with a source for
that fraction.

**7.5 Q2 (judgement drill).** The quantity is the cost of the work blocked
during the expected unavailable hours, which is L19's third term, and on most
MERIDIAN and LEDGERWORKS functions it is small. The answer should therefore
usually be to drop the standby and take a cheaper mode — and should say so
without embarrassment. Reward the student who identifies the class of function
where the answer reverses, which is the one with no acceptable deterministic
substitute and no permission to refuse.

**7.6 Q1 (applied).** Every provenance cell populated, L19 reported as a range,
and gate 6 applied where no local-model mode is specified. The switching value
is the graded output: an answer that reports a point estimate for L19 has
missed the gate the artefact added. Look also for L21 exceeding L19, which is
the usual result and the useful surprise.

**7.6 Q2 (judgement drill).** A good answer says yes to the arithmetic and no
to the conclusion, and names what L19 omits: the clinical or financial
consequence that is not a labour cost, the regulatory position that the firm
remains answerable, and the fact that the degradation design is also what
produces the evidence of control. The weakest answers treat £157 as a
refutation of the chapter.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain / notes |
|---|---|---|---|---|---|---|---|---|
| CASE-service-tiers | T1 (published commercial and technical terms) | A as documentation of the terms as published, consulted 2026-12-10; D for any availability or capacity claim | One frontier provider's service-tier documentation, read in full in this session. Three tiers; of the default: "The standard tier is the default service tier for all API requests. The API prioritizes these requests alongside all other requests with best-effort availability." Of the other: "Priority Tier targets 99.5 percent uptime with prioritized computational resources. Requests beyond your committed capacity automatically fall back to standard tier." A commitment comprises input tokens per minute, output tokens per minute, a duration of 1, 3, 6 or 12 months and "A specific model version". The page is headed "Service tiers are legacy" and records that "Priority Tier capacity commitments are no longer available for purchase", with existing commitments usable "through their contract end date"; the supported-model list excludes every model in the provider's current generation. `service_tier` accepts `auto` or `standard_only`, and `usage.service_tier` reports the assignment | frontier model provider, published developer documentation | as published | consulted 2026-12-10 | `platform.claude.com/docs/en/api/service-tiers` — **primary retrieved and read directly in this session** | New key: this document is not in the volume ledger and is distinct from the rate-limit documentation of `CASE-anthropic-ratelimits`, which is exhausted at four placements and is not cited here. Quotations reproduce the source's own spelling (C6a). Two placements (7.1 the default tier's absence of a commitment; 7.2 the commitment as a per-version object) |
| CASE-api-error-terms | T1 (published technical terms) | A as documentation of the terms as published, consulted 2026-12-10 | The same provider's error reference, read in full in this session: 429 `rate_limit_error` covering a rate limit, a tier monthly spend cap and a workspace spend limit, with the spend-cap variant having "no `retry-after` header" and keeping "failing until access resumes", and a note that "A sharp increase in usage can also cause a 429 even while you're under your rate limits"; 504 `timeout_error` returned "with other status codes, such as a 500"; 529 `overloaded_error`, "The API is temporarily overloaded", with the warning that it "can occur when the API experiences high traffic across all users"; a 503 with `overloaded_error` "counts as a 5xx, not as a 529"; on a streamed response "an error can occur after the API returns a 200 response. In that case, error handling doesn't follow these standard mechanisms" and "The SDK doesn't retry an error in a stream"; retry defaults of "up to two times (three attempts in all)", following `x-should-retry` and `retry-after` where present and "otherwise ... exponential backoff from 0.5 to 8 seconds"; and guidance on long requests, idle-connection drops and the batch interface as a way to manage network risk | frontier model provider, published developer documentation | as published | consulted 2026-12-10 | `platform.claude.com/docs/en/api/errors` — **primary retrieved and read directly in this session** | New key, distinct document from `CASE-service-tiers` and from the exhausted rate-limit key. The mid-stream 200 is this volume's own instance of CANON's rule that a component which answers is not a component that works. Two placements (7.1 overload as a correlated condition; 7.2 the error surface and the retry defaults) |
| CASE-sp80053-contingency | S1 (binding standards catalogue) | A for the control text as published, cited to the control | NIST SP 800-53 contingency, denial-of-service and failure controls, parsed from the catalogue distribution in this session. CP-2 requires a plan that "Identifies essential mission and business functions and associated contingency requirements" and "Addresses maintaining essential mission and business functions despite a system disruption, compromise, or failure", with guidance naming "orderly system degradation, system shutdown, fallback to a manual mode, alternate information flows"; CP-2(3) plans resumption within a defined period of activation; CP-6 and CP-7 require alternate storage and processing sites with "controls equivalent" to the primary, CP-7 naming "failover to a cloud-based service provider"; CP-10 requires recovery and reconstitution "to a known state"; CP-11 alternate communications protocols; CP-12 directs a system to "enter a safe mode of operation" that "restricts the operations that systems can execute"; CP-13 permits alternative mechanisms "when the primary means of implementing the security function is unavailable or compromised" while conceding "The mechanisms may be less effective than the primary mechanisms"; SC-5 and SC-5(2) denial-of-service protection and capacity management; SI-13 requires mean time to failure and substitute components, with "Standby components remain available at all times except for maintenance issues or recovery failures in progress"; SI-13(4) standby installation on detected failure; SI-17 fail-safe procedures, whose "Failure conditions include the loss of communications among critical system components or between system components and operational facilities" | United States federal standards catalogue, binding on a class of systems | catalogue version 5.2.0, last modified 2026-10-22 | 2026-10-22 | `raw.githubusercontent.com/usnistgov/oscal-content/master/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json`, parsed rather than read into context per CANON C16h — **primary retrieved and read directly in this session**; the `version` field was checked and is 5.2.0 | Registered S1 per C12i and **exempt from the density count and the placement ceiling** per C12o, which extends the exemption to standards catalogues binding on a class of systems. Supports what is required, never what is done. **Correction to the instruction given to this chapter:** SI-13 is titled "Predictable Failure Prevention" in catalogue 5.2.0, not "fail-safe procedures"; the fail-safe control is **SI-17**. Both are used, and CP-12 and CP-13 — which the instruction did not name — carry more of this unit's argument than SC-5 does. Five placements (7.1, 7.3 ×2, 7.5, 7.6), exempt from the ceiling |
| CASE-aiact-robustness | S1 (binding regulation) | A for the text as published, cited to the article | Article 15 of Regulation (EU) 2024/1689: high-risk systems are to achieve "an appropriate level of accuracy" and consistent performance over the lifecycle (15(1)); accuracy levels "shall be declared" in the instructions for use (15(3)); and systems "shall be as resilient as possible regarding errors, faults or inconsistencies" arising within the system or its environment, with the continuation that "The robustness of high-risk AI systems may be achieved through technical redundancy solutions", which may include backup or fail-safe plans (15(4)) | European Union, binding regulation | in force | 2024 | `artificialintelligenceact.eu/article/15/` — article text retrieved and read in this session; marked a secondary rendering of a primary instrument per CANON C16 (v2.6), the strongest grade available in this container for EU law | **Registered as a separate key from `CASE-aiact-logging` for the reader's convenience only.** Per C12o the instrument is one case and clause-level citations are placements of one key, exempt from the density count and the placement ceiling; the two keys are not independent attestations. Quoted as permissive: redundancy is one named means of achieving resilience, not a requirement. One placement (7.3) |
| CASE-fhir-conditional-create | S1 (normative specification text) with the C12o exemption **withheld** | A for the text as published, consulted 2026-12-10 | FHIR R4's HTTP interaction specification, read at the specification's own source in this session. Conditional create "allows a client to create a new resource only if some equivalent resource does not already exist on the server", where "The client defines what equivalence means in this case by supplying a FHIR search query" in an `If-None-Exist` header; outcomes are "No matches: The server processes the create as above", "One Match: The server ignores the post and returns 200 OK", "Multiple matches: The server returns a 412 Precondition Failed error indicating the client's criteria were not selective enough"; the stated purpose is to "avoid the risk of two clients creating duplicate resources". The specification states that "the conditional create, update, patch and delete are trial use until further experience is gained with their use", that servers "can choose which of these interactions are made available", and that versioning support is declared at one of three levels — `no-version`, `versioned`, `versioned-update` — only the last making a version-aware update mandatory | HL7 standards body, normative specification with a trial-use subsection | R4 as published | consulted 2026-12-10 | `raw.githubusercontent.com/HL7/fhir/r4/source/http.html` (lowercase `r4` branch per CANON C16h) — **primary retrieved and read directly in this session** | C12o extends the S1 exemption to FHIR normative text, but the conditional-create family is **trial use**, so per **C12x** the exemption is withheld, the row counts in the density count and against the placement ceiling, and the status is stated here and in the body. Quotations reproduce the source's own spelling. Two placements (7.4 replay safety and its three qualifications; 7.5 the fallback's de-duplication keys) |
| CASE-ehr-downtime-cohort | M1 (measurement of downtime incidence and its clinical effect in one named deployment, method published) | B — peer-reviewed venue, demoted from A on method per C2a: retrospective, single centre, with the authors' own statement of possible unmeasured confounding and selection bias, and ratios for continuous outcomes labelled as odds ratios in places | Retrospective matched cohort of intraoperative record-system downtime: 2,047 downtime incidents identified over six years, 1,854 excluded at a median duration of one minute, 176 analysed, median duration 152 minutes (IQR 86–269), of which 145 (82%) were impairments and 31 (18%) outages; affected applications included computerised provider order entry in 29 (16.5%); 4,115 exposed patients matched 1:1 with 4,103 unexposed from 87,024 eligible; operating-room duration ratio 1.10 (95% CI 1.08–1.12, p<.001), postoperative length of stay 1.04 (1.01–1.08, p=.007), 30-day mortality 1.26 (0.81–1.98, p=.307); no significant dose-response per hour of downtime | academic medical centre, inpatient surgery, United States | 2011–2016 | *JAMIA* 2019;26(10):928–933 | `pmc.ncbi.nlm.nih.gov/articles/7647211/` using the bare identifier per CANON C16h — **primary retrieved and read in full in this session** | Work date 2011–2016, carried as a structural property — the distribution of impairments against outages is a property of operated record systems, not of a model generation — and paired with 2025 and 2026 material in both sections. The incident tally here **has a denominator** (one centre, six years, 87,024 eligible patients), which is what distinguishes it from the status-page and user-report tallies also registered in this chapter. Two placements (7.3 the impairment/outage distribution; and the appendix's clinical-effect row) |
| CASE-ehr-downtime-lab | M1 (measurement of one named downtime event against a matched prior period, method published) | B — peer-reviewed venue, demoted from A on method per C2a: single facility analysed, 293 downtime observations, and the authors' own statement that their archival data were incomplete | Hybrid qualitative-quantitative study of a 2016 ransomware-driven total downtime: all systems down about 48 hours, then about 48 hours of partial restoration, the laboratory operating off network almost four days. Against the same period a year earlier, 11 of 15 test types delayed and nine significantly; mean turnaround up 20 minutes, a 62% increase, from 8 minutes (32.5%) to 36 minutes (173%); four tests appeared faster, which the authors decline to interpret for want of downtime observations. On the fallback record: "the archival data were incomplete due to inconsistencies in the downtime paper records"; "The manual review and reporting steps were rarely documented despite being required by the downtime procedures"; "none of the paper records from one of the two hospitals were sufficiently complete for a meaningful analysis". Also "total downtime events are more disruptive than a planned or even unplanned partial downtime" and "Total downtime scenarios are often not a part of the downtime contingency plans at hospitals" | two mid-Atlantic hospitals, one a 300-bed suburban acute care facility; 17 interviewees across seven sessions | 2016 | *Applied Clinical Informatics* 2019;10(3):495–504 | `pmc.ncbi.nlm.nih.gov/articles/6620179/` using the bare identifier — **primary retrieved and read in full in this session** | Work date 2016, carried as a structural property: the completeness of a manual fallback record does not depend on the model generation. Quotations reproduce the source's own spelling. Two placements (7.4 the delay measurement with its denominators; 7.4 the fallback record's measured incompleteness — two aspects of one document, which is the chapter's maximum for one case) |
| CASE-accurx-scribe | F2 (vendor's own published incident record) | C — downgraded from B under CANON C16: `intercom.help` does not resolve in this container, so the record was read only as a search-index rendering | A clinical documentation vendor's incident record for 27 April 2026 reports its assistant unavailable for 1 hour 35 minutes on the Monday morning, with users shown a "Scribe authentication failed" error and unable to use the feature, and notes that clinicians may not have had access to previous notes during the window | clinical documentation vendor and its primary-care customers, United Kingdom | 2026-04-27 | 2026 | Search-index rendering of the vendor's own incident article; `intercom.help` returned no DNS answer | **Never presented as a primary reading.** Used for one aspect: the component that failed was authentication rather than inference, so the availability dependency a design acquires is the whole provider path and not the model. No root cause is asserted beyond the error presented to users. One placement (7.6) |
| CASE-federal-ehr-2025 | F3 (widely reported incident) | C | A nationwide outage of a federal electronic health record, reported as 4 March 2025 by some accounts and 5 March by others, with one account giving 08:37 to 14:05 Eastern — about five and a half hours — and affecting six medical centres, 26 community clinics and remote supporting sites, plus users at two other federal departments; hospitals were instructed to use standard contingency procedures, and users reported frozen screens and inability to retrieve patient details. A separate earlier event at one site is reported at 21 hours by one outlet and nearly 24 by another | federal health system, United States | 2025-03 | 2025-03 | Search-index renderings of trade and general press accounts; the operator's own notice was not retrieved | **Several outlets reporting one incident is one attestation, not several**, and the date and the single-site duration disagree between renderings, so no single figure is asserted — the range and the disagreement are reported. Used for the institutional fallback and for the shape of a total outage of the record itself. Two placements (7.3 the institutional fallback; 7.6 the duration range) |
| CASE-apifailure-preprint | M1 (measurement of service failure characteristics across a defined sample) | C (preprint; primary not retrieved, no figure quoted) | A preprint computing mean time to repair and mean time between failures for eight large-model services across three named providers from outage and incident data | academic | 2025 | arXiv:2501.12469, Jan 2025 | `huggingface.co/papers/2501.12469` returned 404; `arxiv.org` has no DNS answer in this container | Registered for what it measures, not for any figure: the row exists so that a later chapter knows the measurement genre exists and that its identifier was tried on the C16e route and failed. One placement (7.2, the honest-absence passage) |
| CASE-gateway-errorrates | T1 (published vendor telemetry) | D — supports no assertion; cited as an object of study, conflicted | A commercial inference gateway publishes monthly per-provider error rates; for June 2026 the median major provider is reported at 0.09% of requests failing with a provider 5xx and 0.12% rate-limited. The publisher's own description records that the measurement is per attempt and that failed attempts count even where the gateway's fallback returned an answer to the user | commercial API gateway | 2026-06 | 2026 | Search-index rendering of the publisher's data page | **Grade D: used only to teach the denominator distinction**, which the publisher itself discloses. The publisher sells routing between providers, so a finding that providers fail favours its product. No figure from it enters any model in this chapter. One placement (7.2) |
| CASE-disruption-tally | P4 (commercial measurement firm's tally of user reports) | D — supports no assertion | A commercial network-measurement firm reports "AI disruption days" derived from 3.72 million user reports, rising from 6 in the first quarter of 2025 to 51 in the first quarter of 2026 | commercial measurement firm | 2025–2026 | 2026 | Search-index rendering of secondary coverage; the firm's own dataset page was not retrieved | Registered so a later chapter does not mistake it for an availability measurement: a count of user reports has no denominator and the reporting population is not characterised. **Referenced as grading material, not a placement** (C12k) |
| CASE-fca-opres | S1 (financial regulator's published rules and observations) with the C12o exemption **withheld** | C — downgraded from A under CANON C16: `www.fca.org.uk` is not reachable in this container and the material was read only as a search-index rendering | A financial-services regulator's operational-resilience material: firms in scope had until 31 March 2025 to be able to operate their important business services within their impact tolerances; mapping must include third-party relationships capable of affecting that ability; the firm remains answerable where a third party fails to remain within impact tolerance; and the regulator observes that remaining within impact tolerance during a severe cyber attack or a significant third-party outage would be a complex challenge for many firms. New incident-reporting and third-party notification requirements were published in March 2026, with one of the regulator's own pages giving 2027 as the start date | financial-services regulator, United Kingdom | rules effective 2025-03-31; observations and new requirements 2025–2026 | 2025–2026 | Search-index renderings of the regulator's own operational-resilience and insights pages | **Never presented as a primary reading.** The C12o exemption is **withheld** because the primary could not be opened, so the row counts in the density count and against the placement ceiling — the conservative reading. The start date of the 2026 requirements is reported as disagreeing between renderings and no date is asserted. Two placements (7.1 accountability does not move with the dependency; 7.6 why the drill's output is evidence) |
| CASE-mamai-offline | P2 (documented implementation, named research group, released as a prototype) | C (preprint; primary not retrieved) | A 2026 research prototype of an on-device medical retrieval and generation system for nurses and midwives, reported as running fully offline on commodity mobile hardware and evaluated at retriever, generator, end-to-end and latency layers | academic, East Africa deployment context | 2026 | arXiv:2606.29580, Jun 2026 | `huggingface.co/papers/2606.29580` returned 404; `arxiv.org` has no DNS answer | No figure is quoted because none was read at source. Used for the existence of a documented fully offline clinical path and for nothing about its performance. One placement (7.5) |
| CASE-llm-uptime-excluded | — | D — **excluded**, carries no claim | An analyst organisation's page reports a frontier provider's API availability at about 99.05% over the 90 days to late April 2026, roughly 20 hours of disruption, and characterises that as substandard against enterprise norms. The page's own header date and the date in its text disagree by a year | analyst organisation | unclear | unclear | Search-index rendering only | **Excluded and named here so a later chapter does not pick it up.** The internal date conflict is unresolvable from the rendering, and this run has already propagated one figure whose provenance did not survive checking (CANON C13.12). No figure from it appears in the chapter. Not a placement |
| CASE-retry-amplification-excluded | — | D — **excluded**, carries no claim | A widely summarised August 2026 platform outage is attributed by third-party write-ups to network saturation on load balancers followed by client-side retry amplification during recovery | developer platform, global | 2026-08 | 2026 | The operator's own postmortem could not be retrieved (`github.blog` is refused with HTTP 403 per CANON C16k); the only reachable document presenting itself as a postmortem was a template on a low-authority wiki | **Excluded**, and the exclusion stated in the handback. The retry-amplification mechanism is taught in section 7.2 from the provider's own published retry defaults instead, which is a primary. Not a placement |
| CASE-aws-use1 | F2 (published post-incident account) | B | Regional impairment of about 14.5 hours on 19–20 October 2025; published root cause a race condition in internal automation managing DNS records for a database's regional endpoints, producing an empty record; the implicated automation was disabled worldwide | hyperscale cloud provider, US region | 2025-10 | 2025-10/11 | Reused from the volume ledger | **Third and fourth of four permitted placements across the volume; exhausted after this chapter.** Used here for two aspects the earlier chapters did not take: a shared layer beneath two providers defeats provider redundancy, and a published duration is a parameter for a sensitivity analysis and not a rate. Two placements (7.1, 7.6) |
| CASE-cloudflare-1118 | F2 (published post-incident account) | B | Global network failure from 11:20 UTC on 18 November 2025, about six hours to full recovery; cause a permissions change altering a query's output, producing an oversized configuration file that crashed the module consuming it; several widely used model services unreachable | network and security provider, global | 2025-11 | 2025-11 | Reused from the volume ledger | **Third and fourth of four permitted placements; exhausted after this chapter.** Used for the correlation aspect in 7.1 and as a duration parameter in 7.6. Two placements (7.1, 7.6) |
| CASE-serverlessllm | P1 (peer-reviewed systems measurement) | B | Serverless-inference system locating cold-start cost in checkpoint loading and addressing it by keeping checkpoints across the host's memory and solid-state tiers in a load-optimised format; 3.6–8.2× faster loading than two standard loaders in micro-benchmarks and 10–200× end-to-end latency reduction in its own scenarios | academic | 2024 | OSDI 2024; arXiv:2401.14351 | Reused from the volume ledger; primary not retrieved (`usenix.org` and `arxiv.org` blocked) | Second placement in the volume; two remain. The two figures measure different quantities and are stated separately in the body, as the ledger row requires. Work date 2024, paired with the 2026 cold-start benchmark in the same paragraph. One placement (7.5) |
| CASE-aks-coldstart | P2 (vendor engineering benchmark) | C | Cold start from zero for a quantised mid-sized open-weight model on one node with a single 80 GB accelerator: 15 min 45 s pulling weights from a model hub to local disk against 13 min 35 s streaming them from object storage | hyperscale cloud provider engineering blog | 2026-07 | 2026-07-13 | Reused from the volume ledger | Third placement in the volume; one remains. Single run per arm with the author's own variability caveat, reproduced in the body. Used here for the single aspect the earlier chapters left aside: minutes-scale cold start makes an on-demand standby a second incident. One placement (7.5) |
| CASE-concurrency-cost | P1 (controlled measurement, method published, instrument released) | B (preprint, controlled, 42 + 56 runs) | Effective cost per million output tokens across six serving configurations at seven arrival rates on one accelerator, with a 56-run replication on an older one: $0.21–$15.25 on identical hardware; underutilisation penalty 1 ÷ U at 2.5–24× for 1–10 requests per second and up to 36.3× at 1; one dense 8B configuration 24.4× at 1 request per second falling to 1.18× at 25 | independent author, open-source serving engine on rented accelerators | 2026 | arXiv:2606.11690, Jun 2026 | Reused from the volume ledger (primary read in full in unit 4 via `huggingface.co/papers/2606.11690`) | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used for the aspect unit 4 did not develop: a standby is idle by construction, so it sits at the worst end of the measured penalty and must be priced as a reservation. One placement (7.5) |
| CASE-fp-nondeterminism | P1 (controlled study) | A | Reasoning models under greedy decoding in bfloat16: accuracy swings up to 9 points and response-length swings up to about 9,000 tokens attributable to accelerator count, accelerator type and evaluation batch size; cause traced to floating-point non-associativity at limited precision | academic consortium | 2025 | NeurIPS 2025; arXiv:2506.09501 | Reused from the volume ledger (carried there from the SIE 605 ledger) | Second placement in the volume; two remain. Used for the replay aspect only: a re-issued prompt is not a repeated result, so a buffered call and a buffered output are different records. No quantisation claim is taken from it. One placement (7.4) |
| CASE-vllm-preemption | P2 (project record and preprint characterisation) | C | Preemption behaviour of a named open-source serving engine — evicting a request and restoring it by recomputing its prefill or swapping its blocks over the host interconnect — and the thrashing pathology in which a restored request is preempted again after a few tokens, so work repeats without progress | academic, named open-source serving engine | 2026-11 | arXiv:2611.20106 | Reused from the volume ledger; `arxiv.org` blocked, mechanism characterised from renderings and the engine's own documentation | Second placement in the volume; two remain. Used for one aspect: from outside, thrashing presents as a slow endpoint rather than a failed one, which is why a two-state health check cannot drive a degradation trigger. One placement (7.3) |
| CASE-gpt45-deprecation | F2 (published announcement with an independent attestation of disruption) | A for the dates and notice; C for the disruption | A large preview model announced deprecated on 14 April 2025 and removed from the interface on 14 July 2025, about three months' notice, with a named successor; the provider's own developer forum records users hitting not-found errors after the cutoff having missed the notice | frontier model provider and its customers | 2025 | 2025 | Reused from the volume ledger | Second placement in the volume; two remain. Trade reports derive from one announcement (one attestation); the forum thread is a second, independent attestation. Used for the aspect this unit adds: a scheduled withdrawal is an availability event with notice. One placement (7.2) |
| CASE-azure-retirement-policy | P4 (vendor's published policy) | A as documentation of the vendor's own published terms on a stated date | At least 60 days' notice before retiring a generally available model, at least 30 before upgrading a preview version, emergency retirement on shortened notice reserved for compliance or security issues, rollout region by region without a per-region schedule, fine-tuned models on a separate schedule | hyperscale model provider | as published | consulted 2026-12 | Reused from the volume ledger | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used for the notice-period aspect only, against the service-tier terms' per-version commitment. One placement (7.2) |
| CASE-icu-alarms | P1 (evidence synthesis, not a deployment) | B | Qualitative meta-synthesis of eleven studies: high alarm volume increased nursing workload and reduced trust in the alarms themselves | intensive care nursing, multi-site | 2025 | 2025 | Reused from the volume ledger; primary synthesis not retrieved | Third placement in the volume; one remains. Used for the aspect the earlier chapters did not take: a degraded mode has a notification budget, and a mode that substitutes warnings for a missing proposal can exceed it. One placement (7.3) |
| CASE-scribe-timemotion | P1 (prospective observational time-motion study, method published) | B (peer-reviewed journal; figures from the published abstract and preprint rather than the full text) | Five trained observers timed 169 consultations by nine clinicians with and without an in-house ambient documentation tool: documentation time per consultation 5.3 → 4.5 minutes, a 15.0% reduction (P=.036); the tool was not integrated with the record system, so note transfer fell outside the measured interval | tertiary hospital outpatient clinics, Singapore | 27 Dec 2024 – 30 May 2025 | *JMIR Medical Informatics* 2026;14:e85580 | Reused from the volume ledger | Second placement in the volume; two remain. Read here in the reverse direction — the measured difference is the penalty of working without the tool — and the body states that this is an adjacent task at one site and not CARELINE's ordering penalty. One placement (7.6) |
| CASE-greenbook-switching | S1 (central government appraisal guidance, mandatory for departments and arm's length bodies) | B (graded down from A: the primary document did not resolve in this session) | Current edition carries "Sensitivity analysis and switching values", defines a switching value as the value a key input would need to take for the recommended option to switch to another, and directs that "Switching values, the values at which decisions are likely to change, should be shown where appropriate" | HM Treasury, United Kingdom | 2026 edition | 2026 | Reused from the volume ledger; `assets.publishing.service.gov.uk` does not resolve | Registered S1 and **exempt from the density count and the placement ceiling** per C12o. Quotation reproduces the source's own spelling. One placement (7.6) |
| CASE-agent-tokens | P1 (controlled benchmark measurement) | C (preprint; abstract read, full method not retrieved) | Eight frontier models on a verified software-engineering benchmark: agentic use consumed roughly 1000× the tokens of chat or reasoning use; runs on the same task differed by up to 30× in total tokens | academic with industry co-authors | 2026 | arXiv:2604.22750, Apr 2026; NeurIPS 2026 listing | Reused from the volume ledger (abstract read on `huggingface.co/papers/2604.22750`) | Third placement in the volume; one remains. Used for the sizing aspect: a buffer holding agentic work is sized from a percentile, not a mean. The 30× figure is the maximum spread and is stated as such. One placement (7.4) |
| CASE-outage-arithmetic | P5 (constructed; composited from unit 1's measured inputs, unit 4's worked model, this chapter's published terms and the measured durations registered above) | C — supports no empirical claim; it is arithmetic | The LEDGERWORKS and CARELINE worked figures of this chapter: the serial availability product, L19 at £157 a year with a £59–£275 assumed range, L21 at roughly £1,400, L22 at roughly £736, the switching value of about 4,200 unavailable hours, and the drill's reporting figures in ART-613-07-B | constructed, this volume | 2026-12 | this chapter; extends ART-613-04-A | ART-613-04-A v1.2, ART-613-07-A, ART-613-07-B | **Excluded from the case-density count as arithmetic** per CANON C12, and labelled constructed. The several appearances are one arithmetic object and carry one key |

## Handback note

**Counts.** Body text 5,231 words across six sections (849, 878, 874, 873, 878,
879); opening 178. Thirty register rows. Eight are excluded from the density
count — three S1 rows of standards, statutory or appraisal text exempt under
C12, C12i and C12o, one constructed arithmetic row, two Grade D rows that
support no assertion, and two rows registered as excluded so a later chapter
does not adopt them — leaving twenty-two counting cases: T1 ×2, M1 ×3, P1 ×6,
P2 ×3, F2 ×4, F3 ×1, P4 ×1, plus two S1 rows whose exemption is withheld.
Eighteen of the twenty-two are dated 2025-01 or later; the four older ones (the
2011–2016 downtime cohort, the 2016 total-downtime study, the 2024 serverless
measurement and FHIR R4) each carry a structural property, each say so, and
each are paired with 2025 or 2026 material in the same paragraph. Every section
carries at least four counting cases. Thirteen rows are reused from the ledger
without re-searching. Three artefacts — decision table, measurement protocol,
and the extension of the unit 4 calculation model — no kind repeated inside the
chapter and none repeating chapter 6's three. ART-613-04-A was **extended with
L19–L22 and not rebuilt**, keeping the numbering through L18. Every section
sits inside the 520–880 band on the gate's counting method.

**Primaries read, five directly.** The provider's error reference and its
service-tier documentation on `platform.claude.com`; NIST SP 800-53 parsed from
the OSCAL catalogue distribution, with the `version` field checked (5.2.0, last
modified 2026-10-22); FHIR R4's HTTP interaction specification from the
`r4` branch of the specification's own repository; and two peer-reviewed
downtime studies on PubMed Central using the bare identifier. Article 15 of
Regulation (EU) 2024/1689 was read through the Explorer rendering, which is the
ceiling in this container. Nine searches of the fourteen-call budget and six
fetch attempts of which one failed, plus scripted retrievals: the catalogue and
the two specification source files succeeded, three preprint identifiers 404ed
on the `huggingface.co/papers` route, two guessed paths for an IETF draft
404ed, and four attempts at the provider's own status history were refused.

**CANON against the instruction, one correction.** The instruction given to this
chapter names "SI-13 fail-safe procedures". In catalogue 5.2.0 **SI-13 is
"Predictable Failure Prevention"** and the fail-safe control is **SI-17**. The
chapter writes what the catalogue says, uses both, and adds **CP-12 (safe mode)
and CP-13 (alternative security mechanisms)**, which the instruction did not
name and which carry more of this unit's argument than SC-5 does — CP-13's
concession that an alternative mechanism "may be less effective than the
primary mechanisms" is the strongest standards-grade warrant available for a
deliberately degraded control. SC-5 and SC-5(2) are cited but are about flooding
rather than about a dependency going away, and a unit built on SC-5 alone would
teach the wrong control.

**CANON against the specification: no conflict, two applications recorded.**
First, **C12x** decides the FHIR row. C12o extends the S1 exemption to FHIR
normative text, but the conditional-create family is expressly "trial use", so
the exemption is withheld, the row counts in density and against the ceiling,
and the status is stated in the body as well as the register. The same
conservative reading is applied to the financial regulator's material, whose
primary could not be opened. Second, **C17a**: every placement count in this
chapter was recomputed from the chapters' yaml rather than read from the
ledger's condensed index, and one discrepancy surfaced — chapter 6's prose
records `CASE-cache-audit` as "third of four placements", while the yaml of
chapters 1–6 carries it twice. The conservative reading is that it is spent at
three with one remaining; this chapter does not cite it, so nothing here turns
on it, but the discrepancy is recorded for the return-cycle recomputation C17a
asks for. Exhausted at four after this chapter and not to be cited again in SIE
613: `CASE-aws-use1`, `CASE-cloudflare-1118`, `CASE-concurrency-cost`,
`CASE-azure-retirement-policy`. `CASE-anthropic-ratelimits` and
`CASE-ptu-capacity` were already exhausted and are **not** cited; the provider
terms this chapter needed came from two different documents on the same host,
registered as new keys, which is the C12d reading.

**Claims not supported.** Two declared absences, both in the body. **No
published measurement of hosted-model endpoint availability with a stated
method, a stated denominator and a named measurement point was located.** The
search covered provider status-page histories, operator post-incident accounts,
the reliability-measurement preprint literature, commercial gateway telemetry
and analyst availability trackers. This looks like a gap in the public record
rather than in the search, for the structural reason CANON C14.2 already
records for run-to-run agreement: provider-side capacity and routing are not
observable from outside, so the measurement needs the provider's cooperation.
The most useful consequence is that expected unavailable hours is an assumed
term, which is why L19 is gated to report a range and a switching value.
**No measured field trial of an offline fallback model inside a records system
under a real link failure was located** — searches covered offline and edge
clinical deployments, intermittent-connectivity design, and vendor offline
claims. That one is partly a gap in the search and partly in the record: it
sits inside CANON C14.3's declared area, and the implementation accounts that
exist are prototypes rather than deployments.

**Exclusions stated.** Four. An analyst organisation's ~99.05% availability
figure over 90 days to April 2026, because its own page's header and body dates
disagree by a year and the run has already propagated one figure whose
provenance failed (C13.12). A widely summarised August 2026 retry-amplification
outage, because the operator's postmortem is behind a refused host and the only
reachable "postmortem" was a template on a low-authority wiki — the mechanism
is taught instead from the provider's own published retry defaults, which is a
primary. A third-party tracker's ~86% customer-perceived availability figure
for a provider, low-authority and single-source. And vendor marketing claiming
offline clinical AI reduces patient transfers by 40%, which cites no
instrument. The two circulating tallies that remain in the register are
registered at Grade D as grading material and support nothing.

**What is wrong or unteachable in this unit as specified.** The indicative
content's third clause — "the deterministic floor must survive the outage" —
reads as a design principle and is not one; it is a conditional, and the
condition is that the dependency lies on the probabilistic path alone. Taught
as a principle it licenses the belief that a records system is inherently
resilient to an inference outage, which is exactly the belief that produces
row 1 of ART-613-07-A's worked example. The chapter therefore states it as a
claim and tests it. One further recommendation for the specification: the unit
title pairs "offline" with "intermittent", and the measured evidence says the
intermittent case dominates — 82% of consequential downtime events at one
measured site were impairments rather than outages. A unit weighted towards
total disconnection teaches the rarer half.

**Blocked and newly confirmed hosts.** `status.claude.com` is refused with
HTTP 403 by the network policy, so the provider's own incident history — the
best available primary for outage frequency and duration — could not be read,
and the chapter says so rather than inferring from renderings.
`intercom.help` returns no DNS answer. `www.fca.org.uk`, `arxiv.org`,
`github.blog`, `www.uber.com`, `thieme-connect.com` and
`assets.publishing.service.gov.uk` behaved as the canon records.
`huggingface.co/papers` returned 404 for 2606.29580, 2510.06263 and 2501.12469,
which adds three identifiers to C16e's confirmed-404 list. Newly confirmed
reachable and worth adding to the list: `platform.claude.com/docs/en/api/errors`
and `/docs/en/api/service-tiers`, both served whole without needing the fetch
offset; `raw.githubusercontent.com/HL7/fhir/r4/source/http.html` and
`source/bundle/bundle-notes.xml`; `artificialintelligenceact.eu/article/15/`;
and the bare-identifier PMC route for articles 6620179 and 7647211. The IETF
HTTP API working group's idempotency-key draft was tried on the raw hosting
route at two plausible paths and 404ed; the FHIR conditional-create text did
the same job better and is a stronger citation.
