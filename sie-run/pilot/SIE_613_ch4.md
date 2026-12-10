# Chapter 4 — Cost modelling

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 4 of 12 · **Learning outcomes addressed:** LO2 (build a total-cost
> model with sensitivity analysis including labour, utilisation, caching
> effects, context length and hardware lifecycle) and, in support, LO1 (choose
> among topologies using an explicit decision record stating assumptions,
> evidence and what would change the decision)
> **Status:** draft, 2026-12-10

The first-cut model of unit 1 priced tokens, approver hours and exit. It was
enough to show that the approval line usually dominates and that a comparison
across a diverging queue is meaningless. It is not enough to survive an
adversarial cost review or an audit. This chapter completes the model and makes
each of its numbers defensible: it enumerates the lines a real deployment
carries and the ones published calculators omit, replaces cost per token with
cost per unit of work completed, treats queue utilisation as a feasibility gate
rather than a cost line, and attaches to every figure a statement of whether it
was measured, modelled or assumed. At the end the reader can build a model
whose answer changes only when a named parameter crosses a named value, say
which parameter that is, and show an examiner or an auditor where each number
came from. Almost every figure in this chapter is modelled or single-case, and
is marked as such.

## 4.1 The lines a model carries, and the ones the calculators omit

```yaml
id: SIE613-04-01
title: The lines a model carries, and the ones the calculators omit
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-01-04, SIE613-02-04]
cases: [CASE-nvidia-tco (P4), CASE-concurrency-cost (P1), CASE-eval-cost (P3), CASE-fp8kv-validation (P1), CASE-aiact-logging (S1), CASE-openai-dec2024 (F2), CASE-azure-retirement-policy (T1)]
artefact: ART-613-04-A
outcome: LO2
durability: durable
review_by: 2029-06
```

A cost model is a list of lines, a provenance for each line, and a rule for
when the comparison is admissible. The lines a gated deployment carries are:
inference, as an external price per token after caching or as local capital
amortised plus power, cooling and hosting; the serving infrastructure and its
utilisation; storage and egress; evaluation before deployment and
re-evaluation after every change; human approval hours; incident response and
on-call; re-validation forced by a version change the organisation did not
choose; and exit. Eight lines, of which published calculators generally price
one and a half.

That is a claim about documents, so it needs evidence. A vendor engineering
model of inference cost builds a yearly server cost from hardware
depreciation, hosting fees and software licensing, divides by the requests a
server can serve in a year, and states the divisor as being computed
"assuming 100% uptime", adjustable afterwards for an actual uptime fraction
[D, 2026, vendor guidance, method described]. The arithmetic is correct and
the omissions are the point: no approval line, no evaluation line, no
re-validation line, no exit line. A 2026 survey of more than fifteen public
cost calculators found that over ninety per cent accept only a model name and
token counts, and that every one of them "treats GPU utilization as a fixed
input" rather than as a consequence of load [B, 2026, preprint, controlled,
42 runs]. A model built from those tools cannot be wrong about the price of a
token. It can be wrong about the cost of the system by more than an order of
magnitude, and section 4.2 gives the measured size of that error.

Evaluation is the line most often treated as a project cost rather than a
recurring one. No published measurement of an organisation's own annual
re-evaluation spend was located; the search covered benchmark-cost
methodology papers, an evaluation-practice community publication and
technology trade press. What exists is three independent attestations that
the cost is material and extraordinarily variable: an evaluation-practice
write-up reporting that the cost of a single benchmark run varies by four
orders of magnitude across one agent-benchmark collection, and by three
orders within some individual benchmarks [C, 2026, practitioner community,
method partly disclosed]; a methodology preprint computing benchmark cost
from token counts at published prices and reporting roughly $3,000 per task
for one reasoning configuration on one benchmark [C, 2025]; and a 2025 trade
report quoting a researcher's estimate of more than $1,800 for a single run
of one multiple-choice suite, with the reproducibility consequence stated
[C, 2025, secondary]. Three attestations of a direction are not a measurement
of a rate. What the re-evaluation line costs in a particular organisation is
its own suite, run at its own cadence, and must be computed rather than
cited.

The value of that line is best argued from a campaign whose result is known.
The validation of 8-bit cache and attention quantisation in the dominant
open-source serving engine covered four models and two accelerator
generations and found a long-context accuracy collapse — 91% to 13% on a
128k retrieval task — traced to accumulation precision in the accelerator's
8-bit tensor cores, and recovered to 89% after a kernel fix [B, 2026,
measured validation campaign, conflicted: the authors' employers sell the
stack under test]. The engineering hours in that campaign are the cost of the
line. The regression it caught is what the line buys.

Three lines are set by parties outside the organisation. Log retention is
fixed by law, not by preference: high-risk systems must technically allow
automatic event logging over their lifetime, with a retention floor of at
least six months [A, Reg (EU) 2024/1689 Arts 12, 19, 26(6)] — storage volume
is therefore a compliance quantity with a known minimum. Re-validation
cadence is set by a provider's published lifecycle terms, one of which
promises at least sixty days' notice before retiring a generally available
model and thirty before upgrading a preview version [A as the terms published
on a stated date, consulted 2026-12; D for any performance claim made
alongside them]. And the incident line exists whether or not it is budgeted:
one frontier provider's own write-up records a serving outage running from
15:16 to 19:38 Pacific on 11 December 2024 [B, 2024, provider's published
post-incident account]. The cost to the deploying organisation is its own
on-call staffing and the engineering hours spent during someone else's
incident, which no provider credit reimburses.

Artefact ART-613-04-A carries the full line list with a provenance column.
The discipline it enforces is that a line with no number is reported as
unmeasured, never as zero.

### Questions

1. **(applied)** On CARELINE, enumerate all nine lines for the
   appointment-reminder drafting function and mark each measured, modelled,
   assumed or unmeasured. Report how many are unmeasured and which of those
   you could measure this week.
2. **(evidence drill)** A supplier's model states a cost per thousand prompts
   derived from a yearly server cost "assuming 100% uptime". Grade the figure,
   name the two parameters that would change it most, and write the sentence
   you would add to a decision record before using it.
3. **(case extension)** Take the 8-bit cache validation campaign and change
   one variable: the organisation does not run long-context workloads. State
   what the re-evaluation line should then contain, and what it must still
   contain.

## 4.2 Utilisation: the serving line is a price divided by a load

```yaml
id: SIE613-04-02
title: Utilisation — the serving line is a price divided by a load
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-04-01, SIE613-02-02]
cases: [CASE-concurrency-cost (P1), CASE-asi-utilisation (P1), CASE-sm-util-caution (P1), CASE-ptu-capacity (T1), CASE-bench-conditions (P4), CASE-mlperf-interactive (M2)]
artefact: ART-613-04-A
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

A local serving cost per million tokens is not a property of the hardware. It
is the hourly price of the hardware divided by the throughput actually
achieved, and achieved throughput is set by the arrival rate of requests and
by the latency objective, both of which belong to the business process rather
than to the accelerator. Define utilisation as achieved throughput over the
maximum the configuration can reach. The naive estimate divides by the
maximum; the true cost divides by the achieved figure; the ratio between them
is one over utilisation. A 2026 study puts the whole of the chapter's
utilisation argument in that one identity and then measures it.

The measurements are large. Across six serving configurations at seven
arrival rates — forty-two runs on one accelerator model, with a fifty-six-run
replication on an older one — effective cost ranged from $0.21 to $15.25 per
million output tokens on identical hardware, with the penalty between 2.5×
and 24× across one to ten requests per second and up to 36.3× at the lowest
arrival rate [B, 2026, preprint, controlled, 42 runs, open-source meter
released]. One dense 8-billion-parameter configuration carried a 24.4×
penalty at one request per second, falling to 1.18× at twenty-five. The
replication on the older accelerator reproduced the shape at a narrower
spread of 7.0–11.4×. Two details make the study usable rather than merely
striking: repeat runs on one configuration varied by no more than 0.31%, and
the author flags a 653× swing observed in a one-hour live test as a
stress-test artefact rather than a reproducible billing figure. A source that
marks its own unreproducible number has shown it applies a standard to
itself.

The latency objective then prices the line again. In the same study the
cheapest point on one curve sat at an arrival rate whose 99th-percentile
time-to-first-token was 7.4 seconds; the cheapest point that satisfied a
stated objective of 300 ms and 50 ms per output token cost between 1.13× and
1.91× more. The cost floor and the admissible cost are different numbers, and
only the second one belongs in a model. The denominator convention matters
equally: the same curves double when a dedicated node is charged instead of a
co-tenant share of one accelerator, so the model must state which it assumes.

What utilisation actually is in production is a separate question, and the
largest published answer is a six-month trace of 155,410 accelerators at one
hyperscale operator, which reports a median streaming-multiprocessor
utilisation of 6% for online inference, with generative serving occupying 94%
of accelerator memory and 5% of compute capacity. Its account of why is the
useful part: capacity is reserved for diurnal traffic, failover and peak
events, and free capacity is stranded by missing host resources or network
locality rather than by fragmentation from sharing, which is rare [B, 2026,
production trace, peer-reviewed venue; primary not retrieved, figures from
search renderings]. Reserved headroom is a deliberate purchase of
availability, and it is paid for in utilisation.

These two instruments must not be multiplied together. Compute-occupancy
percentages and achieved-over-peak throughput measure different things, and a
2026 profiling study argues directly that a single occupancy percentage
misleads for inference because a device can appear busy for reasons unrelated
to useful work [C, 2026, preprint, search rendering]. The cost model needs
achieved throughput at the admissible latency, which is measurable on the
programme's own hardware; occupancy figures belong in the capacity
conversation, not in the cost arithmetic.

Committed capacity converts the risk into a fixed line without removing it.
One managed provider's reserved-capacity documentation defines a provisioned
unit as a fixed quantity of processing capacity, quota-bound per subscription
and region, states a per-model latency *target* in tokens per second rather
than a per-request guarantee, supplies a utilisation metric and offers
spillover to on-demand capacity [C, as published, consulted 2026-12;
downgraded because the vendor page was not retrievable in this session]. A
reservation sized for peak is a reservation whose average utilisation is the
peak-to-mean ratio of the workload, and that ratio is a parameter of the
business process.

Finally, no published figure licenses an assumption about your own achieved
throughput. Vendor engineering guidance concedes that published inference
latency figures are generally produced at low concurrency on warm instances
with short prompts [C, 2026, vendor guidance, method described]. An audited
benchmark suite's interactive scenario is defined by a 450 ms
99th-percentile time-to-first-token limit and a 40 ms per-output-token limit;
those definitions are documentation, and a submitted result read as a
deployment figure is Grade D [B for the published constraint definitions as
of v5.0; D for any vendor result used as a deployment figure].

### Questions

1. **(applied)** On MERIDIAN, measure achieved throughput for the
   report-summarisation function at three arrival rates spanning your observed
   peak-to-mean ratio, compute effective cost per million output tokens at
   each, and report the ratio between the highest and lowest.
2. **(judgement drill)** Your local configuration reaches its cheapest cost
   per million tokens at a load whose 99th-percentile time-to-first-token is
   six seconds; the function's objective is two seconds. Decide whether to buy
   more hardware, relax the objective or move the function external, and state
   the evidence you would need for each.
3. **(evidence drill)** A colleague cites a 6% median occupancy figure from a
   production trace to argue that your proposed local deployment will cost
   sixteen times its naive estimate. Identify the error and write the
   corrected claim.

## 4.3 Cost per unit of work completed

```yaml
id: SIE613-04-03
title: Cost per unit of work completed
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-04-02]
cases: [CASE-peng-cache (P2), CASE-agent-tokens (P1), CASE-cost-of-pass (M2), CASE-anthropic-ratelimits (T1), CASE-cost-arithmetic (P5)]
artefact: ART-613-04-A
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

A price per token is an input price. A cost model needs a unit cost, and the
unit must be a thing the organisation wanted: a journal line coded and
posted, a discharge summary accepted, an attendance register reconciled. The
substitution matters because the number of tokens consumed per completed unit
is not a constant and is not even approximately stable between topologies.

The volume's own evidence settles the direction. An instrumented comparison
over two 28-day periods on one production monorepo, measuring a
prompt-cached external frontier API against quantised models served
on-premises, found the external path consumed approximately 16.9 times the
tokens of the local path for the same work, at an effective external price of
$0.57 per million tokens against $2.83 for shared on-premises capacity and
$11.87 for a dedicated reservation, with total cost of ownership 40.1% lower
for shared on-premises and 43.8% higher for the dedicated case [C, 2026,
single developer, N=1, Taiwan market parameters]. That study is one developer
on one repository and must be read as one; its value here is the ratio, not
the price. The arithmetic it forces is elementary: a path five times cheaper
per token that consumes seventeen times the tokens is roughly three times
more expensive per unit of work. No per-token comparison recovers that
ordering.

Nor is token consumption per unit stable within a topology. A study of eight
frontier models on a verified software-engineering benchmark reports that
agentic use consumes roughly a thousand times the tokens of chat or
reasoning use, that input rather than output tokens drive cost, that runs on
the same task can differ by up to 30× in total tokens, and that two named
models consumed on average more than 1.5 million tokens more than a third on
the same tasks [C, 2026, preprint, eight models; abstract read, full method
not retrieved]. Two findings in it bear directly on modelling practice.
Accuracy peaks at intermediate cost and saturates above it, so spending more
tokens is not a route to a better result; and the models predict their own
token use with correlations no higher than 0.39, systematically
underestimating, so a model's own estimate of its cost is not evidence. A
parameter with a 30× spread on a fixed task cannot be entered as a point
value. It is entered as a distribution from repeated runs, reported with the
run count.

The metric that follows is cost per completed unit, and there is a published
framework for its research-facing form: the expected monetary cost of
generating a correct solution, with a frontier defined as the minimum
achievable across available models or a human expert priced at an approximate
hiring cost [C, 2025–2026, modelling framework over published prices and
benchmark accuracies; primary not retrieved]. It is M2 and modelled
throughout: it establishes a relationship between accuracy, price and cost
per correct answer, and says nothing about any organisation's workload. Its
transferable move is the denominator — correct answers, not tokens — and its
inclusion of the human alternative at a priced rate, which is the comparison
an organisation is actually making.

What counts as a billed token is a contractual question, not an engineering
one, and the terms differ. One provider's published rate limits define three
independent per-minute limits for requests, input tokens and output tokens;
exclude cache reads from the input-token limit; enforce at sub-minute
granularity; and state that the limits "represent maximum allowed usage, not
guaranteed minimums" [A as the terms published on a stated date, consulted
2026-12; D for any capacity or performance claim]. A model whose cached
tokens are priced and counted differently from its uncached ones is not
comparable to a model that treats them alike unless the convention is stated.
Caching and context economics are unit 5's subject; what this unit requires is
that the convention be written down beside the number.

On LEDGERWORKS the unit cost is computable from unit 1's measured inputs. At
240 proposals per working day the suggested-coding function completes roughly
5,040 posted lines a month, against an approver line of £82,800 a year, or
about £1.37 per posted line, and an inference line that at 11 million tokens a
month is between about £5 and £105 a month at the three price points above —
between a tenth of a penny and about two pence per posted line [constructed;
composited from unit 1's measured inputs and the published price points, at an
assumed £1 = $1.26; arithmetic, not a measurement]. The unit cost is
dominated by one line, and the full sensitivity treatment is in
ART-613-04-A.

### Questions

1. **(applied)** On LEDGERWORKS, define the completed unit for the
   suggested-coding function, measure tokens consumed per completed unit over
   at least twenty units in each topology you are comparing, and report the
   median and the 90th percentile with the run count.
2. **(case extension)** The single-developer comparison found a 16.9× token
   ratio. Change one variable — the local path is given the same verbose
   prompting strategy as the external one — and state what happens to the
   ratio, to the unit cost and to what the study can support.
3. **(diagnostic)** `print: drop` A function consumes a median of 42,000
   tokens per completed unit externally at $0.60 per million, and 2,500 tokens
   per completed unit locally at an effective $3.00 per million. Which path
   has the lower inference cost per completed unit, and by what factor?
4. **(evidence drill)** Grade the claim "our agent costs $0.004 per task" as
   it would appear in a vendor datasheet, and list the three things that must
   accompany it before it can enter a cost model.

## 4.4 The approver-hours line: a locally measured parameter with a range

```yaml
id: SIE613-04-04
title: The approver-hours line — a locally measured parameter with a range
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-01-04, SIE613-04-03]
cases: [CASE-scribe-timemotion (P1), CASE-radiology-readtime (P1), CASE-verification-surveys (P3), CASE-cost-arithmetic (P5)]
artefact: ART-613-04-B
outcome: LO2
durability: durable
review_by: 2029-06
```

The approval line established in unit 1 is proposal volume multiplied by
approver minutes per proposal multiplied by the loaded hourly rate of the
approving role. Volume and rate are available from the business and from
payroll. Minutes per proposal is the parameter on which the dominant line of
the model depends, and there is no published value for it.

The absence is declared rather than worked around. No time-motion or
logged-timing study measuring approver minutes per AI-generated proposal was
located; the search covered clinical-informatics time-motion literature,
radiology reader studies, ambient-documentation trials, accounting and audit
trade press, and vendor-commissioned workplace surveys. This is a gap in the
public record, not in the search: the deployments where the measurement would
be taken sit under commercial confidentiality, and the published literature
measures adjacent tasks instead.

Two adjacent measurements are close enough to be instructive. A prospective
observational time-motion study at a Singapore hospital's outpatient clinics
had five trained observers time 169 consultations by nine clinicians with and
without an in-house ambient documentation tool, reporting documentation time
per consultation falling 15.0%, from 5.3 to 4.5 minutes (P=.036), eye-contact
proportion rising from 69.6% to 77.1% (P=.009), and no significant change in
consultation duration [B, fieldwork Dec 2024–May 2025, Singapore, nine
clinicians, 169 consultations; peer-reviewed journal, figures from the
published abstract and the preprint rather than the full text]. Its
methodological finding transfers more usefully than its headline: timings
derived from system logs can overestimate, because a note window left open
counts as work, and the authors state that "Direct time-motion observation,
though more resource intensive, offers superior accuracy." The tool in that
study was not integrated with the record system, so clinicians transferred
notes manually — a step outside the measured interval. Read as an approval
measurement it is an underestimate of the same shape as a log-derived figure.

The second is a crossover multi-reader study of chest radiographs with
randomised case order, in which three of five radiologists read faster with
an assistive system, median reductions of between 6 and 17 seconds per case,
with no accuracy gain and several reader-and-system combinations less
accurate through additional false positives [B, 2026, five readers,
crossover; primary not retrieved]. Two lessons follow. Per-item review time
differs between reviewers of the same grade on the same items, so the
parameter is a distribution over people and not a constant. And a reduction
in review time is not evidence of a better decision, which matters because
the approval tier exists to produce a defensible decision rather than a fast
one.

What circulates instead of a measurement is self-report. Three independent
instruments with separate fieldwork agree in direction and are weak in
method in all three cases: roughly 4.6 hours weekly saved against about 4
hours 20 minutes spent validating; roughly 16 minutes of review per hour of
use; nearly half of finance respondents at 15 or more hours weekly on
verification [C, 2026, self-reported, two of the three vendor-commissioned
and conflicted]. Three attestations of a direction do not make a rate, and
none of these may be entered in a model.

The line is therefore a measured local parameter carried as a range. The
protocol: time at least thirty proposals per approver across at least three
approvers, by observation rather than from logs; separate reading time from
correction time from escalation time, because only the first scales with
volume while the second scales with the model's error rate; report the median
and the 90th percentile with the observation count; and re-measure after any
version change, since correction time is a property of the version tuple and
not of the function (the version-tuple finding, unit 3). The range then enters
the model as a range. On the unit 1 LEDGERWORKS example, 1.2 against 2.6
minutes per proposal moves the annual approver line from about £55,200 to
about £119,600 — a band wider than the entire inference line at that volume
[constructed; composited from unit 1's measured inputs; arithmetic].

What would close the gap is specifiable, and students should be able to
specify it: a logged-timing study on a production propose-then-commit
deployment, pre-registered, recording per-proposal entry and decision
timestamps, reviewer identity, decision outcome, correction magnitude and
whether a deterministic validator had already rejected candidates, reported
as a distribution with the observation count and the setting, in at least two
organisations. Until something of that shape exists, the honest sentence in a
decision record names the parameter as locally measured, gives its range, and
states the date of the measurement.

### Questions

1. **(applied)** On MERIDIAN, run the approver-minutes protocol above for the
   guardian-contact correction function, and report the median, the 90th
   percentile, the observation count and the split between reading and
   correction time.
2. **(judgement drill)** Your measured range is 1.1 to 3.4 minutes and the
   line is 68% of modelled total cost. The sponsor asks for a single figure
   for the board paper. Decide what you give them, and what you refuse.
3. **(discussion)** The adjacent evidence shows review time falling while
   accuracy does not improve, and in some pairings falls. Argue whether an
   approval tier whose measured review time is very short should be priced as
   a control at all, or recorded as an unevidenced one.

## 4.5 Queue utilisation as a feasibility gate, not a cost line

```yaml
id: SIE613-04-05
title: Queue utilisation as a feasibility gate, not a cost line
reading_minutes: 7
with_questions: 12
prerequisites: [SIE613-04-04, SIE613-02-04]
cases: [CASE-pd-contention (M2), CASE-icu-alarms (P1), CASE-cost-arithmetic (P5)]
artefact: ART-613-04-A
outcome: LO2
durability: durable
review_by: 2029-06
```

Queue utilisation is the ratio of work arriving at the approval tier to the
capacity of that tier: proposals per day multiplied by minutes per proposal,
divided by approver headcount multiplied by the minutes each can actually
spend in the queue. It appears in the first-cut model of unit 1 as a derived
quantity with a rule attached, and the rule is the content of this section. At
or above a utilisation of one, the queue does not become expensive; it grows
without bound, and approval latency diverges. Above roughly 0.8 the latency
is already dominated by variability rather than by the mean service time. In
that state the approver line is not a cost but an estimate of work that will
not be done.

The consequence for cost modelling is strict. A comparison between two
topologies conducted across a diverging queue compares two infeasible
systems, and the line that differs between them is the smallest line in the
model. Unit 1's LEDGERWORKS example makes the scale visible: 240 proposals a
day at 1.8 measured minutes against 150 available approver minutes a day
gives a utilisation of 2.88, nearly three times capacity, while the inference
line at that volume is between about £5 and £105 a month against an approver
line of £6,900 a month [constructed; composited from unit 1's measured inputs
and published price points; arithmetic]. Choosing the cheaper topology there
optimises about one per cent of the model while the other ninety-nine per
cent is unworkable. The gate is reported first, and the comparison is
suspended until the gate is passed.

That the mathematics is the same mathematics as the serving queue is worth
making explicit, because it is the connection students miss. A 2026 modelling
study treats large-scale inference as a multiclass many-server queueing
network with state-dependent service rates calibrated to measured iteration
times, and derives gate-and-route admission policies argued asymptotically
optimal in a many-device limit, with results from numerical experiments
[C, 2026, modelled throughout, no deployment measurement]. It is M2: Grade C
for what the model establishes, and evidence about a model rather than about
any installation. Its structure nonetheless carries over. Admission control —
the serving-layer concept of unit 2 — is the correct response to an
oversubscribed human tier as well: refuse work at the boundary, deterministically
and visibly, rather than accept it into a queue that cannot clear.

The gate also protects something a budget cannot. A 2025 qualitative
meta-synthesis of eleven intensive-care nursing studies found that high alarm
volume increased workload and reduced trust in the alarms themselves [B,
2025, eleven-study synthesis]. A tier operating above capacity is dismissed
rather than reviewed, and dismissal produces no evidence of review while
consuming its full hours. The audit position of a design whose approval tier
runs at a utilisation above one is therefore worse than that of a design with
no approval tier at all, because the architecture claims a control the
records cannot demonstrate. This is the cost-side form of the boundary
argument: the engineering move that most reduces the dominant line is a
deterministic validator with standing authority to reject, which removes work
from the queue permanently and at near-zero marginal cost (validator gating
and the authority levels, SIE 611, unit 1).

Four moves change the gate, in descending order of leverage: raise capacity,
reduce minutes per proposal, interpose a validator that disposes of proposals
without human time, or reduce proposal volume by changing the business
process. Topology is not among them, and this is the single most useful thing
a cost model can tell an organisation that arrived asking which topology to
buy. The adversarial cost review used in this course should open by asking
for the utilisation figure and its two inputs; a model that cannot produce
them has not yet established that its comparison means anything.

### Questions

1. **(applied)** On LEDGERWORKS, compute queue utilisation for the
   suggested-coding function at current volume and at ten times volume, using
   your own measured minutes-per-proposal range rather than unit 1's point
   value, and report the range of utilisation values.
2. **(judgement drill)** Utilisation is 1.4. The validator you could build
   would dispose of an estimated 45% of proposals but has not been measured,
   and hiring one more approver is funded and available now. Decide, and state
   what you would measure in the first month to test the decision.
3. **(evidence drill)** A model reports an approver line, a utilisation of
   1.9 and a recommended topology. Identify which of the three outputs is not
   admissible and write the sentence that should replace it.

## 4.6 Sensitivity, switching values and the evidence column

```yaml
id: SIE613-04-06
title: Sensitivity, switching values and the evidence column
reading_minutes: 10
with_questions: 15
prerequisites: [SIE613-04-01, SIE613-04-02, SIE613-04-03, SIE613-04-05]
cases: [CASE-greenbook-switching (S1), CASE-pan-breakeven (M2), CASE-37signals-exit (P2), CASE-nao-businesscase (F1), CASE-eu-data-act-switching (S1), CASE-kurtic-bf16 (P1), CASE-cost-arithmetic (P5)]
artefact: ART-613-04-C
outcome: LO1
durability: durable
review_by: 2029-06
```

The deliverable of this unit is not a cost figure. It is a model whose answer
is a function of named parameters, together with the value each parameter
would have to reach for the recommendation to change. Public-sector appraisal
guidance has carried that discipline for decades and names the quantity: a
switching value is the value a key input would need to take for the
recommended option to switch to another option. The United Kingdom's current central appraisal
guidance, mandatory for government departments and their arm's length bodies,
carries a section titled "Sensitivity analysis and switching values" with a
worked switching-value example, and its optimism-bias guidance states that
"Sensitivity testing
should be used to consider uncertainties around the adjustment for optimism
bias. Switching values, the values at which decisions are likely to change,
should be shown where appropriate." [B, 2026 edition; graded down from A for
published guidance because the primary document did not resolve in this
session — figures and quotation from search renderings]. The engineering
translation is exact: report the switching value of every parameter the
decision is sensitive to, and do not report the ones it is not.

Which parameters move the answer is answerable from this chapter's
evidence. Utilisation moves it by more than an order of magnitude on fixed
hardware, which is the largest single effect measured anywhere in this
volume's cost material. Approver minutes move the dominant line in any gated
design, and move it by a factor of two across a plausible measured range.
Tokens consumed per completed unit move it by up to 30× on a fixed task and
by nearly 17× between topologies for the same work. Amortisation life and the
charging convention for a shared accelerator each move the local line
twofold. Against those, the list price per token at low volume moves
nothing: on the LEDGERWORKS example, monthly volume would have to exceed
roughly 730 million tokens at the dedicated on-premises price point, or
fifteen billion at the cached external one, before the inference line reached
the approver line [constructed; composited from unit
1's measured inputs and published price points at an assumed £1 = $1.26;
arithmetic]. That is the switching value of the parameter organisations spend
most of their deliberation on, and reporting it is usually the most valuable
single output of the model.

The two published studies this course sets against each other disagree for
reasons the sensitivity analysis explains. A cost-benefit analysis across 54
on-premises-against-API scenarios puts break-even at 0.3 to 3 months for
small open-weight models, around two years for medium and about five for
larger, with on-premises mainly viable above approximately 50 million tokens
a month or under strict residency [C, 2025, modelling, 54 scenarios]. The
instrumented single-developer comparison of section 4.3 found the cached
external path cheapest per token and shared on-premises capacity cheapest in
total cost of ownership — the two orderings disagreeing inside one study.
They differ on cacheability, on achieved throughput and therefore utilisation,
on volume, and on whether capacity is shared or dedicated: the four parameters
identified above as load-bearing. Both are admissible evidence about a model
or a case and neither settles the general question; a student citing either as
the answer has made the error the oral challenge catches.

Optimism bias is observable in this volume's own cases. One operator's
documented exit from rented infrastructure revised its five-year projection
upward from about $7 million to more than $10 million as the work proceeded
[C, 2022–2024, operator's own account, conflicted]. National audit material
shows the same direction under scrutiny: one digital programme's business case
moved from about £400 million to £841 million in delivery costs, and a 2026
audit records departments unconvinced by their cluster's business case [B,
2025–2026, national audit office reports; press and summary renderings]. The
appraisal guidance's remedy — an explicit adjustment, with the sensitivity
analysis run around the adjustment rather than instead of it — is adopted
here.

Every number then carries a provenance, and the three categories are not
interchangeable. **Measured** requires a method, a date, an observation count
and a setting. **Modelled** requires the model and its assumptions, and is
marked M2 in this programme's tiers: a modelling result can be Grade A for
what the model establishes and still say nothing about any installation. **Assumed** requires a
named person and a statement of what would change it. The
specification of this course supplies a worked example of the failure: three
quantisation accuracy-recovery percentages that the quantisation unit could
not verify, from a study whose authors' employer publishes the checkpoints,
the compression library and a commercial serving distribution [C, 2024,
specification-sourced and unverified, conflicted]. A re-validation saving
booked against those figures is an assumption wearing a citation. Exit
figures need the same treatment and are datable rather than estimable:
switching charges for cloud services are capped at the provider's costs from
12 September 2025 and prohibited from 12 January 2027, with a 30-day
transition [A, Reg (EU) 2023/2854 Ch VI], so an exit line asserting a
contractual charge must state which régime applied on which date.

The audit test is whether a reader can reproduce each number from its stated
source in one step. ART-613-04-C scores it, and the adversarial cost review
applies it.

### Questions

1. **(applied)** For your team's LEDGERWORKS model, compute and report the
   switching value of four parameters: achieved throughput, approver minutes,
   tokens per completed unit, and amortisation life. State which switching
   values are inside the plausible range of the parameter and which are not.
2. **(judgement drill)** Your model's recommendation reverses within the
   measured range of a single parameter. Decide what you recommend, and how
   you word the recommendation so that it remains true after the parameter is
   re-measured.
3. **(evidence drill)** Take the three accuracy-recovery percentages in this
   course's own specification. Grade them, state what the quantisation unit
   established about them, and write the line a cost model should carry in
   their place.
4. **(case extension)** The 54-scenario break-even analysis assumed an
   achieved throughput that your own measurement does not reach. Recompute the
   direction of its conclusion for your case and state what else in the
   analysis that one change invalidates.

## Artefacts

### ART-613-04-A — Total cost model with sensitivity analysis, switching values and an evidence column

**Kind:** calculation model · **Version:** 1.0 (supersedes the first cut
ART-613-01-B v0.9; the line numbering is preserved and extended) ·
**Date:** 2026-12-10 · **Owner role:** the engineer accountable for the
deployment; the approver line is co-owned by the line manager of the approving
role, and the exit lines by whoever holds the supplier contract ·
**Usable as-is:** yes · **Feeds:** the caching and context-economics model
(unit 5), the energy, carbon and lifecycle computation (unit 11), the studio
topology decision record (unit 12), and the assessed total-cost model with
sensitivity analysis.

**Blank form — annual cost, per candidate topology.** Every row carries all
six columns. A row with no value is reported `unmeasured`, never zero.

| Line | Formula | Value | Provenance: measured / modelled / assumed | Grade, date, setting | Tested range | Switching value |
|---|---|---|---|---|---|---|
| L1 Inference, external | tokens per month × 12 × effective price per token after caching | | | | | |
| L2 Inference, local capital amortised | hardware cost ÷ assumed useful life | | | | | |
| L3 Inference, local running | power + cooling + hosting | | | | | |
| L3a **Utilisation** U | achieved throughput ÷ maximum throughput at the admissible latency | | | | | |
| L3b **Underutilisation penalty** | 1 ÷ U, applied to L2 + L3 | | | | | |
| L4 Serving operations labour | FTE fraction × loaded annual rate | | | | | |
| L5 **Approver hours** | proposals/day × 250 × minutes per proposal ÷ 60 × loaded hourly rate | | | | | |
| L6 Validator build and maintenance | one-off + annual | | | | | |
| L7 Re-validation on forced version change | expected changes/year × engineer-days × daily rate | | | | | |
| L7a **Evaluation and re-evaluation** | suite runs/year × (compute or token cost + engineer-days × rate) | | | | | |
| L8 Exit, capital stranded | | | | | | |
| L9 Exit, recurring commitments to contract end | | | | | | |
| L10 Exit, one-off engineering to rebuild provider-specific behaviour | | | | | | |
| L11 **Storage and retention** | retained log and artefact volume × storage price × retention period | | | | | |
| L12 **Egress** | bytes leaving × price per byte on a stated date; switching egress priced separately under its own régime | | | | | |
| L13 **Incident and on-call** | on-call rota cost + expected incident engineer-hours × rate | | | | | |
| **Derived** Queue utilisation ρ | (proposals/day × minutes per proposal) ÷ (approver FTE × available minutes/day) | | | | | |
| **Derived** Cost per completed unit | total annual cost ÷ completed units per year | | | | | |

**Gates, applied in this order.** (1) If ρ ≥ 0.8 the model is reported as
capacity-constrained and the topology comparison is suspended. (2) If L3a is
assumed rather than measured, L2 and L3 are reported as a range from the
measured peak-to-mean ratio, not as point values. (3) If L5 is assumed, the
model reports the line unmeasured and the recommendation is withheld. (4) The
comparison is reported per completed unit; a per-token comparison is not an
output of this artefact.

**Worked example — LEDGERWORKS, suggested coding of journal lines
(P-propose), continuing the unit 1 measurement.** Inputs: 240 proposals per
working day; approver minutes per proposal measured at a median of 1.8 over 30
proposals, range 1.2–2.6; loaded approver rate £46/hour; 150 approver minutes
a day realistically available; 11 million tokens a month; roughly 5,040 posted
lines a month. Assumed £1 = $1.26, stated as an assumption and varied below.

- ρ = (240 × 1.8) ÷ 150 = **2.88**. Gate 1 fires. The comparison is suspended
  and the remaining figures are reported as diagnostics, not as a choice.
- L5 at the median = 240 × 250 × 1.8 ÷ 60 × £46 = **£82,800/year**
  (£6,900/month); across the measured range, **£55,200–£119,600**.
- L1 at 11M tokens/month: about **£5/month** at $0.57 per million effective,
  about **£25** at $2.83, about **£104** at $11.87 — all three
  specification-sourced single-case price points, not local measurements.
- Cost per completed unit, approver line alone: £6,900 ÷ 5,040 ≈ **£1.37**.
  Inference line: **£0.001–£0.021**.
- Switching value of monthly token volume, at which L1 reaches L5: roughly
  **730 million tokens a month** at the dedicated price point, roughly
  **15 billion** at the cached external price point. Both are far outside the
  plausible range of this function, so the model reports the topology question
  as not decision-relevant at current volume and the approval tier as the
  decision.
- Switching value of approver minutes, at which ρ reaches 0.8: **0.5 minutes
  per proposal** at current volume and capacity — also outside the plausible
  range, which is why the validator rather than the stopwatch is the move.
- Sensitivity on the currency assumption: ±10% on the exchange rate moves L1
  by ±10% and the recommendation not at all; it is reported and dropped.

All figures in this worked example are constructed arithmetic over unit 1's
measured inputs and published price points. They demonstrate the procedure
and are not a measurement of LEDGERWORKS or of any real installation.

**When not to use this.** Not for functions with no human gate, where L5 and ρ
are zero and the model collapses to an infrastructure comparison — use L1–L4
and L7a–L13 only. Not with an assumed L3a where measurement is possible: the
underutilisation penalty is the largest single term and assuming it defeats
the artefact. Not as an energy or carbon model; embodied carbon and
end-of-life belong to unit 11 and are not costed here. Not as a procurement
negotiation tool: the switching values tell a supplier exactly which
concession is worthless to you.

### ART-613-04-B — Cost-parameter discovery guide

**Kind:** interview or discovery guide · **Version:** 1.0 ·
**Date:** 2026-12-10 · **Owner role:** the engineer building the model, jointly
with the finance business partner who will own the figures afterwards ·
**Usable as-is:** yes · **Feeds:** ART-613-04-A (populates every provenance
cell), ART-613-04-C (supplies the evidence the rubric scores), the studio
decision record (unit 12).

**Blank form.** One session per role, 30–40 minutes, notes recorded against
the line numbers of ART-613-04-A. The purpose is to find the lines nobody
prices and the parameters nobody owns.

1. *To the process owner.* How many proposals does this function generate in a
   working day now, and what in the process sets that number? If the marginal
   cost per proposal fell to nothing, would you generate more? (L5, L1)
2. *To the approving role.* Walk me through the last proposal you rejected.
   How long did reading it take, how long did correcting it take, and what did
   you do when you were not sure? (L5, and the reading/correction split)
3. *To the line manager of the approving role.* Of a working day, how many
   minutes can this role actually spend in this queue, after clinics, closes
   and meetings? What happens today when the queue is not cleared? (ρ)
4. *To the engineer who owns serving.* What throughput do we achieve at the
   latency we promise, measured when? What is our peak-to-mean ratio? (L3a)
5. *To whoever holds the supplier contract.* What notice are we owed before a
   model we depend on is retired or upgraded, and where is that written? What
   do we owe if we leave in month nine of twelve? (L7, L9)
6. *To the records or compliance owner.* What must we retain, for how long,
   and in what form, for this function to be auditable? (L11)
7. *To the evaluation owner.* What does one full run of our evaluation suite
   cost in compute or tokens and in person-time, and how often must it run?
   (L7a)
8. *To the on-call owner.* What did the last three provider or platform
   incidents cost us in engineer-hours? (L13)
9. *To everyone.* Which number you have just given me is measured, which is
   modelled, which is a guess, and who else would give me a different answer?

**Worked example — CARELINE, appointment-reminder drafting.** The sessions
produced four findings the model would not otherwise have contained. The
process owner expected proposal volume to rise with lower marginal cost, which
converted L5 from a fixed line into a function of L1. The approving clinician
reported that correcting a wrong reminder took longer than writing one from
scratch, which put the correction split into the protocol of section 4.4. The
records owner established that the function's logs fall under a retention
floor, fixing L11 as a compliance quantity. And the engineer who owns serving
could not state achieved throughput at the promised latency, which set L3a to
`unmeasured` and, under gate 2, turned the local option's cost into a range.
Historical utilisation could not be reconstructed to validate the volume
assumption, because CARELINE recorded appointment cancellations by deletion
before 2018.

**When not to use this.** Not as a substitute for measurement: every answer it
collects is testimony and is recorded as such until measured. Not with the
approving role's manager present when asking question 2, because the answer
becomes a contractual figure rather than an observed one. Not for a function
whose authority cell has not yet been decided — the authority placement comes
first (the authority levels, SIE 611, unit 1), since it determines whether L5
exists at all.

### ART-613-04-C — Evidence-provenance rubric for a cost line

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the reviewer in an adversarial cost review; in an audited
organisation, whoever signs the business case · **Usable as-is:** yes ·
**Feeds:** ART-613-04-A (the provenance and grade columns), the oral challenge
(assessment), the studio decision record (unit 12).

**Blank form.** Score every line of the model independently. A model's score
is the score of its *lowest-scoring load-bearing line* — a line whose
switching value lies inside the plausible range of its parameter.

| Score | Criterion |
|---|---|
| 4 — measured | Own instrumented measurement: method, date, observation count, setting and conditions stated; a reader can reproduce the number from the stated source in one step |
| 3 — externally measured, conditions stated | Someone else's measurement, with method and conditions published, and an argued case that the conditions resemble ours |
| 2 — modelled | Derived from a stated model; assumptions listed and sensitivity tested; marked M2 so no reader mistakes it for an observation |
| 1 — assumed | A named person's assumption, with what would change it stated |
| 0 — inadmissible | A figure with no method, a vendor claim used as a performance figure, a benchmark result read as a deployment figure, or a number inherited from a specification that could not be verified |

**Rules.** A load-bearing line at score 0 or 1 withholds the recommendation,
not merely the figure. A line at 3 must name the condition that differs most
between the published setting and ours. A modelled line may be Grade A for
what its model establishes and still scores 2 here, because the score records
what the number is evidence about. Any line whose source has a commercial
interest in the result carries `conflicted` beside its score regardless of
venue.

**Worked example — MERIDIAN, report-summarisation for guardians.** Scored:
achieved throughput at the promised latency, own measurement over five days
with concurrency range recorded — **4**. Approver minutes, timed over 34
proposals across three approvers, median and 90th percentile reported —
**4**. Effective external price per token, read off the published price sheet
on a stated date — **3**, with the condition that our cache hit rate is
unmeasured. Accuracy recovery after quantisation, taken from a figure in the
course specification — **0**, `conflicted`; the line is replaced by a local
measurement against the student's own evaluation set. Exit engineering,
estimated by the engineer who would do the work — **1**, with the stated
trigger that it be re-estimated once the two legacy identifier schemes have
been reconciled, since the duplicate student records across them make any
data-movement estimate unreliable until ground truth is recovered. Model
score: **0** on a load-bearing line, so the recommendation is withheld and
the quantisation measurement is scheduled first.

**When not to use this.** Not as a quality bar for the whole model: a line
scoring 1 on a parameter whose switching value is far outside its plausible
range is acceptable and should be left alone, and scoring it up wastes
measurement effort. Not as a supplier scorecard; it grades numbers, not
organisations. Not in place of the sensitivity analysis — the rubric tells you
how good a number is, and only the switching value tells you whether that
matters.

## Appendix A613-04 — dated figures (perishable-12m, review by 2027-12)

Figures referenced from the body. None should be quoted without its date,
grade and provenance. Replace this appendix annually; the decision procedure
in the sections does not depend on the values. **M** marks a modelled figure
and **S** a single-case one; neither is a measurement of a population.

| Figure | Value | Grade / date / provenance | Case key |
|---|---|---|---|
| Public cost calculators surveyed | >15, over 90% taking only model name and token counts; all treating utilisation as a fixed input | B, 2026, preprint, controlled | CASE-concurrency-cost |
| Effective cost spread on identical hardware | $0.21–$15.25 per million output tokens | B, 2026, 42 runs, 6 configs × 7 arrival rates | CASE-concurrency-cost |
| Underutilisation penalty (1 ÷ U) | 2.5–24× at 1–10 req/s; up to 36.3× at 1 req/s | B, 2026, measured | CASE-concurrency-cost |
| One dense 8B configuration | 24.4× penalty at 1 req/s → 1.18× at 25 req/s | B, 2026, measured | CASE-concurrency-cost |
| Replication on an older accelerator | per-configuration spread 7.0–11.4×; repeat-run CV ≤0.31% | B, 2026, 56 runs | CASE-concurrency-cost |
| Latency-admissible cost premium over the cost floor | 1.13–1.91× (floor sat at p99 TTFT 7.4 s) | B/M, 2026, modelled from measured runs | CASE-concurrency-cost |
| Accelerator charging convention | $6.98/hr co-tenant vs $13.96/hr dedicated node doubles the curves | B, 2026, stated assumption | CASE-concurrency-cost |
| Production utilisation, online inference | median 6% compute occupancy; 94% of memory, 5% of compute | B, 2026, 155,410 accelerators, 6-month trace; search rendering | CASE-asi-utilisation |
| Benchmark-run cost variation | four orders of magnitude across one agent-benchmark collection; three within some benchmarks | C, 2026, practitioner community | CASE-eval-cost |
| Single-task evaluation cost, one reasoning configuration | ≈$3,000 per task | C, 2025, computed from published token prices | CASE-eval-cost |
| Single run of one multiple-choice suite | >$1,800 (researcher's estimate) | C, 2025, secondary | CASE-eval-cost |
| 8-bit cache long-context regression found and fixed | 128k retrieval 91% → 13% → 89% after kernel fix | B, 2026, measured campaign, conflicted | CASE-fp8kv-validation |
| Token ratio, external vs local, same work | ≈16.9× | C/S, 2026, single developer, N=1 | CASE-peng-cache |
| Effective price per million tokens, three points | $0.57 cached external; $2.83 shared on-premises; $11.87 dedicated | C/S, 2026, Taiwan market parameters | CASE-peng-cache |
| Total cost of ownership effect | shared on-premises −40.1%; dedicated +43.8% | C/S, 2026 | CASE-peng-cache |
| Agentic token consumption | ≈1000× chat or reasoning use; input tokens dominate cost | C, 2026, 8 models, preprint abstract | CASE-agent-tokens |
| Run-to-run token spread, same task | up to 30× | C, 2026, preprint abstract | CASE-agent-tokens |
| Model self-estimates of token use | correlations ≤0.39, systematically underestimating | C, 2026, preprint abstract | CASE-agent-tokens |
| Documentation time, ambient tool, time-motion | 5.3 → 4.5 min per consultation, −15.0%, P=.036; 169 consultations, 9 clinicians | B, fieldwork Dec 2024–May 2025, Singapore | CASE-scribe-timemotion |
| Per-case reading time with an assistive system | median −6 to −17 s for 3 of 5 readers; no accuracy gain | B, 2026, crossover multi-reader | CASE-radiology-readtime |
| Self-reported validation time | ≈4.6 h/wk saved vs ≈4 h 20 m validating; ≈16 min per hour of use; 48% of finance respondents ≥15 h/wk | C, 2026, self-reported, two of three conflicted | CASE-verification-surveys |
| Break-even, on-premises against API | 0.3–3 months small models; ~2 years medium; ~5 years larger; viability above ≈50M tokens/month | C/M, 2025, 54 modelled scenarios | CASE-pan-breakeven |
| Cloud-exit projection revised | ≈$7M → >$10M over five years; ≈$700k hardware recouped in year one | C, 2022–2024, operator's own, conflicted | CASE-37signals-exit |
| Public-sector business-case movement | ≈£400m → £841m delivery costs on one digital programme | B, 2025–2026, national audit office; press rendering | CASE-nao-businesscase |
| Interactive benchmark scenario constraints | 450 ms p99 time-to-first-token; 40 ms per output token | B for the definitions as of v5.0; D for any result read as a deployment figure | CASE-mlperf-interactive |
| Reserved-capacity terms | provisioned unit quota-bound; latency *target* not guarantee; utilisation metric; spillover | C, as published, consulted 2026-12 (vendor page not retrievable) | CASE-ptu-capacity |
| Published rate limits | three independent per-minute limits; cache reads excluded from the input-token limit; "maximum allowed usage, not guaranteed minimums" | A as published terms, consulted 2026-12; D for capacity claims | CASE-anthropic-ratelimits |
| Model retirement notice, one provider | ≥60 days GA; ≥30 days preview upgrade | A as published terms, consulted 2026-12 | CASE-azure-retirement-policy |
| Provider serving outage | 15:16–19:38 Pacific, 11 Dec 2024 | B, 2024, provider's own post-incident account | CASE-openai-dec2024 |
| Log retention floor | ≥6 months; logging over the system's lifetime | A, Reg (EU) 2024/1689 Arts 12, 19, 26(6) | CASE-aiact-logging |
| Switching charges | cost-capped from 12 Sep 2025; prohibited from 12 Jan 2027; 30-day transition | A, Reg (EU) 2023/2854 Ch VI | CASE-eu-data-act-switching |
| Quantisation accuracy recovery (specification-sourced) | 99.75% / 99.36% / 96.88% — **unverified** | C, 2024, specification-sourced, unverified, conflicted | CASE-kurtic-bf16 |
| LEDGERWORKS approver line | £82,800/yr at the measured median; £55,200–£119,600 across the measured range | constructed arithmetic over unit 1's measured inputs | CASE-cost-arithmetic |
| LEDGERWORKS queue utilisation ρ | 2.88 | constructed arithmetic | CASE-cost-arithmetic |
| LEDGERWORKS cost per posted line | ≈£1.37 approver; £0.001–£0.021 inference | constructed arithmetic, assumed £1 = $1.26 | CASE-cost-arithmetic |
| LEDGERWORKS switching value, monthly token volume | ≈730M tokens at $11.87/M; ≈15bn at $0.57/M | constructed arithmetic | CASE-cost-arithmetic |

## Assessment notes

**4.1 Q1 (applied).** The mark is in the count of unmeasured lines, not in the
numbers. A good answer reports several lines as unmeasured rather than
estimating them, and distinguishes lines that are unmeasured from lines that
are genuinely zero for a P-read function. Credit any answer that identifies
retention as a compliance quantity with a floor rather than a storage
preference, and any answer that notices the incident line cannot be set to
zero merely because the provider carries the outage.

**4.2 Q1 (applied).** Expect three throughput measurements and one ratio, with
the latency objective stated. A good answer reports the arrival rates it
tested and why those rates, and states whether the cheapest point satisfies
the objective. The intended realisation is that the cost per million tokens is
a curve rather than a figure. A student who reports a single cost per million
tokens has not met the requirement; one who reports the peak-to-mean ratio of
MERIDIAN's actual request pattern and sizes against it has exceeded it.

**4.2 Q2 (judgement drill).** No option is correct. A good answer prices all
three and notices that relaxing the objective is the only one that is free,
which makes it the one requiring the strongest evidence that the objective was
real. Credit treatment of the objective as belonging to the approval clock
rather than the inference clock where a human gate exists. Penalise any answer
that buys hardware without stating the achieved throughput it expects at the
objective.

**4.3 Q1 (applied).** The definition of the unit carries most of the marks: it
must be a thing the business wanted, not a request or a call. A good answer
reports a median and a 90th percentile with the run count and resists giving a
mean. Credit explicit statement of which tokens are billed and whether cache
reads were counted. The expected failure is measuring one run per topology and
comparing them.

**4.4 Q1 (applied).** The measurement must be by observation, of the approving
role, and split into reading and correction. A good answer reports a
distribution, not a figure, and notes which approver's results differ most and
why. Credit any answer that reports how its own observation may have changed
the behaviour being observed, and any answer that identifies the correction
time as a property of the current model version and therefore due for
re-measurement.

**4.4 Q2 (judgement drill).** The board paper is the test. A good answer gives
a range with the median and refuses the single figure, or gives a single
figure only as the upper bound with the reason stated. Credit answers that
offer the sponsor the switching value instead — the minutes-per-proposal value
at which the recommendation changes — since that is a single number and is
defensible. Penalise any answer that supplies the midpoint of the range
without saying it is a midpoint.

**4.4 Q3 (discussion).** Genuine disagreement, and both positions are
creditable. The stronger answers separate two questions: whether the tier
costs what it costs, which is settled by the measurement, and whether it
discharges the control it is claimed to discharge, which is not. Credit the
observation that a very short review time is consistent both with an easy
decision and with no decision at all, and that distinguishing them requires
the rejection rate and the correction magnitude, not the clock. Penalise
answers that infer dishonesty from speed.

**4.5 Q1 (applied).** Credit correct propagation of the measured range into a
range of utilisation values, and the realisation that the ten-times case
cannot be addressed by topology. A strong answer states which of the four
levers it would pull and what it would measure to justify the pull. A student
who reports a point utilisation from a point estimate of minutes has not met
the requirement.

**4.5 Q2 (judgement drill).** Both options are defensible and the evidence
asymmetry is the content: the approver is available now and needs no evidence
but does not scale; the validator needs a measured rejection rate on held-out
proposals before its 45% may enter the model. A good answer commits, names the
first-month measurement — rejection rate on held-out proposals, false-rejection
rate, and the utilisation that results — and states what would reverse the
decision. Credit the observation that the validator also improves the audit
position because its rejections are deterministic and loggable.

**4.6 Q1 (applied).** Four switching values, each with the plausible range of
its parameter stated beside it. The mark is in the second half: a switching
value outside the plausible range is reported and then dropped from the
decision, and a model that reports every parameter as decisive has not done
the analysis. Credit any answer that discovers the token price to be
irrelevant at its own volume and says so in one sentence.

**4.6 Q2 (judgement drill).** This is the oral-challenge shape. A good answer
recommends conditionally, in a form that survives re-measurement — the
recommendation names the parameter, the threshold and the review date — rather
than hedging. Credit any answer that commits to the cheaper option while
scheduling the measurement that would reverse it, provided the reversal cost
is itself priced. Penalise answers that defer the decision pending perfect
information without saying what the delay costs.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain / notes |
|---|---|---|---|---|---|---|---|---|
| CASE-concurrency-cost | P1 (controlled measurement, method published, instrument released) | B (preprint, controlled, 42 + 56 runs) | Surveyed more than fifteen public LLM cost calculators and found over 90% accept only a model name and token counts, with every one treating utilisation as a fixed input; then measured effective cost per million output tokens across six serving configurations at seven arrival rates on one accelerator model, with a 56-run replication on an older one. Effective cost $0.21–$15.25 on identical hardware; underutilisation penalty (1 ÷ U) 2.5–24× at 1–10 req/s and up to 36.3× at 1 req/s; one dense 8B configuration 24.4× at 1 req/s falling to 1.18× at 25; replication spread 7.0–11.4×; repeat-run coefficient of variation ≤0.31%; cheapest latency-admissible point 1.13–1.91× above the cost floor, whose own 99th-percentile time-to-first-token was 7.4 s | independent author, open-source serving engine on rented accelerators | 2026 | arXiv:2606.11690, Jun 2026 | `huggingface.co/papers/2606.11690`; `arxiv.org` blocked | **Primary read in full in this session** via `huggingface.co/papers/2606.11690` (CANON C16e route). Author's own stated limits reproduced in the body: synthetic fixed-length workloads, prefix caching and speculative decoding disabled (so figures are upper bounds), one serving engine for the headline numbers, three model architectures. The author flags a 653× one-hour live-test swing as a stress-test artefact rather than a billing figure — the self-critical number C12g asks for. Two placements (4.1, 4.2) |
| CASE-asi-utilisation | P1 (production trace, method published) | B (peer-reviewed venue; primary not retrieved, so graded down) | Six-month trace of 155,410 accelerators at one hyperscale operator: median compute-occupancy for online inference 6%, with generative serving occupying 94% of accelerator memory and 5% of compute capacity; low effective utilisation attributed to capacity reserved for diurnal traffic, failover and peak events, and to free capacity stranded by missing host resources or network-locality constraints, rather than to fragmentation from accelerator sharing, which is rare | hyperscale cloud operator, China | traces 2025–2026; study 2026 | OSDI 2026 | Search-index renderings of the paper, its slides and the released trace index; `usenix.org` and the author mirror both unreachable in this session | n/a — occupancy is not achieved-over-peak throughput, and the body says so. One placement (4.2) |
| CASE-sm-util-caution | P1 (profiling measurement) | C (preprint; primary not retrieved) | Profiling analysis arguing that a single compute-occupancy percentage misleads for inference workloads, because a device can register as busy for reasons unrelated to useful generation work | academic | 2026 | arXiv:2609.12923 | Search-index rendering | Used only for the measurement-instrument caution. One placement (4.2) |
| CASE-agent-tokens | P1 (controlled benchmark measurement) | C (preprint; abstract read, full method not retrieved) | Eight frontier models on a verified software-engineering benchmark: agentic use consumed roughly 1000× the tokens of chat or reasoning use, with input rather than output tokens driving cost; runs on the same task differed by up to 30× in total tokens; two named models averaged more than 1.5 million tokens more than a third on the same tasks; accuracy peaked at intermediate cost and saturated above it; models predicted their own token use with correlations no higher than 0.39 and systematically underestimated | academic (Stanford-affiliated) with industry co-authors | 2026 | arXiv:2604.22750, Apr 2026; NeurIPS 2026 listing | `huggingface.co/papers/2604.22750` (abstract only) | Abstract read on `huggingface.co/papers/2604.22750`; the page carries no method section, so the row is graded for an abstract reading. A secondary summary attributes the 30× figure to the maximum spread rather than the typical case, which the body states. One placement (4.3) |
| CASE-cost-of-pass | M2 (framework derived from published prices and benchmark accuracies) | C (primary not retrieved; conference-accepted) | Defines cost-of-pass as the expected monetary cost of generating a correct solution, and a frontier cost-of-pass as the minimum achievable across available models or a human expert priced at an approximate hiring cost; reports that lightweight models are most cost-effective for basic quantitative tasks, large models for knowledge-intensive ones and reasoning models for complex quantitative ones despite higher per-token price, and that common inference-time techniques rarely improve on the baseline model frontier | academic (Stanford) | 2025 | arXiv:2504.13359, Apr 2025; ICLR 2026 poster | Search-index renderings of the abstract, the venue listing and the released code repository | n/a — modelled throughout; establishes a relationship between accuracy, price and cost per correct answer and nothing about any organisation's workload. One placement (4.3) |
| CASE-eval-cost | P3 (three independent attestations, each named and dated) | C (every attestation weak in method) | Evaluation and re-evaluation cost reported as material and extremely variable: (1) an evaluation-practice community write-up (Apr 2026) reporting single-benchmark-run cost varying by four orders of magnitude across one agent-benchmark collection and three orders within some individual benchmarks, and asserting that evaluation compute now exceeds training compute by about two orders of magnitude in that corner of the field; (2) a 2025 methodology preprint computing benchmark cost from token counts at published prices and reporting ≈$3,000 per task for one reasoning configuration; (3) an April 2025 trade report quoting a researcher's estimate of >$1,800 for a single run of one multiple-choice suite, with the reproducibility consequence stated | evaluation-practice community, academic, technology press | 2025–2026 | 2025–2026 | `huggingface.co/blog/evaleval/...`; arXiv:2511.01203; TechCrunch, 10 Apr 2025 | Chain: three separate documents, separate authors, separate dates, no common original. They attest a direction and a spread, not a rate; the body says so and states that the local figure must be computed. One placement (4.1) |
| CASE-scribe-timemotion | P1 (prospective observational time-motion study, method published) | B (peer-reviewed journal; figures from the published abstract and preprint rather than the full text) | Five trained observers timed 169 consultations by nine clinicians, with and without an in-house ambient documentation tool, at a hospital's outpatient clinics: documentation time per consultation fell 15.0%, 5.3 → 4.5 minutes (P=.036); eye-contact proportion rose 69.6% → 77.1% (P=.009); consultation duration unchanged. The tool was not integrated with the record system, so notes were transferred manually — outside the measured interval. The authors state that log-derived timings can overestimate because an open note window counts as work, and that "Direct time-motion observation, though more resource intensive, offers superior accuracy" | tertiary hospital outpatient clinics, Singapore | 27 Dec 2024 – 30 May 2025 | JMIR Medical Informatics 2026;14:e85580 | Search-index renderings of the published abstract and of the preprint; `medinform.jmir.org` not fetched within this chapter's fetch budget | n/a — adjacent task: documentation, not approval of a proposal that may be wrong. The transferable content is the method and the log-overestimation finding, which the body states. Quotation reproduces the source's own spelling (CANON C6a). One placement (4.4) |
| CASE-verification-surveys | P3 (three separate instruments with separate fieldwork, reported independently) | C (self-reported throughout; two of the three vendor-commissioned and conflicted) | Self-reported time spent validating AI output: roughly 4.6 hours weekly saved against about 4 hours 20 minutes spent validating, with end users net negative; roughly 16 minutes of review per hour of use among 300 small-business owners and senior managers; nearly half of finance-sector respondents at 15 or more hours weekly on verification activity | cross-sector executives, small businesses, finance | 2026 | 2026 | Reused from the volume ledger | Chain: three instruments with separate fieldwork, published independently. Second of four placements. Three attestations of a direction, not a measurement of a rate, and the body says so. One placement (4.4) |
| CASE-radiology-readtime | P1 (crossover multi-reader study, randomised case order) | B (peer-reviewed journal; primary not retrieved) | Chest-radiograph reading with an assistive system: three of five radiologists read faster, median reductions of 6–17 seconds per case, with no accuracy gain and several reader-and-system combinations less accurate through additional false positives | radiology, multi-reader academic study | 2026 | Academic Radiology, 2026 | Search-index renderings of the article and of secondary coverage | n/a — used for two structural points: per-item review time is a distribution over reviewers, and faster review is not better review. One placement (4.4) |
| CASE-nvidia-tco | P4 | D (vendor guidance; method described, supports no assertion) | Vendor engineering model of inference cost: yearly server cost from hardware depreciation, hosting fees and software licensing, divided by requests servable per year, with the divisor computed "assuming 100% uptime" and adjustable afterwards for an actual uptime fraction; outputs cost per thousand prompts and per million input and output tokens. Carries no approval, evaluation, re-validation or exit line | accelerator vendor engineering and perspectives pages | 2026 | 2026 | `developer.nvidia.com` blog and `perspectives.nvidia.com` pages; the former is not retrievable in this session | **Supports nothing.** Used in 4.1 as the omission exhibit and in an evidence drill. One placement (4.1) |
| CASE-greenbook-switching | S1 (central government appraisal guidance, mandatory for departments and arm's length bodies) | B (graded down from A for published guidance: the primary PDF did not resolve in this session) | Current edition carries a section titled "Sensitivity analysis and switching values" with a worked switching-value example and an optimism-bias case study; a switching value is defined as the value a key input would need to take for the recommended option to switch to another; the accompanying optimism-bias guidance states that "Sensitivity testing should be used to consider uncertainties around the adjustment for optimism bias. Switching values, the values at which decisions are likely to change, should be shown where appropriate." | HM Treasury, United Kingdom | 2026 edition; supplementary guidance Jun 2026 | 2026 | The Green Book 2026 and its supplementary guidance on appraisal calculations, `assets.publishing.service.gov.uk` | n/a — `assets.publishing.service.gov.uk` returned no DNS answer in this session despite CANON C16d listing it as reachable; section titles, page references and quotation come from search renderings. Quotations reproduce the source's own spelling. One placement (4.6) |
| CASE-nao-businesscase | F1 (audited public record) | B (national audit office reports; figures from press and summary renderings, primaries not retrieved) | Audited accounts of public-sector digital business cases moving under scrutiny: one digital transformation programme's delivery costs reported rising from about £400 million in the original business case to £841 million; a January 2025 report finding technology procurement planned without detailed assessments of technical feasibility; a March 2026 shared-services update recording departments unconvinced by their cluster's business case and cost-and-benefit projections contingent on which participants remain | UK central government, national audit office | 2025–2026 | 2025, 2026 | National Audit Office reports on technology suppliers (Jan 2025) and government shared services (Mar 2026); Computer Weekly and Civil Service World renderings | Chain: the audit office's own reports are the primaries; the trade reports derive from them and are one attestation, not three. `nao.org.uk` not fetched within the chapter's fetch budget. Used for the direction of cost-estimate movement under audit, not for any rate. One placement (4.6) |
| CASE-peng-cache | P2 (instrumented, N=1 — a single-developer case study, reported as one) | C | Two 28-day periods on one production monorepo comparing a prompt-cached external frontier API against quantised models served on-premises: the external path consumed ≈16.9× the tokens for the same work; effective $0.57 per million tokens cached external, $2.83 shared on-premises, $11.87 dedicated; total cost of ownership 40.1% lower for shared on-premises and 43.8% higher for dedicated | single developer, software, Taiwan market parameters | 2026 | arXiv:2607.13080, 13 Jul 2026 | Reused from the volume ledger; `huggingface.co/papers/2607.13080` returned 404, so the C16e route does not serve this preprint and the row remains a search-index rendering | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used here for the cost-per-unit-of-work aspect (ledger placements: unit 1 cost, unit 2 admission budget, unit 2 register). Reported as N=1 per CANON C13.6. One placement (4.3) |
| CASE-pan-breakeven | M2 (modelling study) | C | Cost-benefit analysis across 54 on-premises-against-API scenarios: break-even 0.3–3 months for small open-weight models, about two years for medium and about five for larger; on-premises mainly viable above approximately 50 million tokens a month or under strict residency | multi-provider, academic | 2025 | arXiv:2509.18101 | Reused from the volume ledger; `huggingface.co/papers/2509.18101` returned 404, so this preprint is also outside the C16e index and the row remains a search-index rendering | **Third of four permitted placements across the volume; one remains** (unit 5 will want it). Used here for why it and the single-developer study disagree. One placement (4.6) |
| CASE-37signals-exit | P2 | C (operator's own account, conflicted) | Exit from rented infrastructure: ≈$700,000 of server hardware reported recouped within the first year, and a five-year projection revised upward from about $7 million to more than $10 million as the work proceeded; a separate storage repatriation at $1.5 million capital for 18 PB with under $200,000 a year running | software vendor, operator's own published account | 2022–2024 | 2023–2025 | Reused from the volume ledger | Second of four placements. Pre-2025 work date: used for the structural point that long-horizon projections move, and paired in the body with 2025–2026 audit material. Conflicted: the operator is advocating the move it describes. One placement (4.6) |
| CASE-fp8kv-validation | P1 (measured validation campaign across four models and two accelerator generations; method published) | B for the measurements; conflicted | Validation of 8-bit cache and attention quantisation in the dominant open-source serving engine, which found and fixed a long-context accuracy regression — 128k retrieval 91% at 16-bit, 13% at 8-bit, 89% after a two-level accumulation fix — traced to accumulation precision in the accelerator's 8-bit tensor cores | open-source serving project; authors at a hyperscale cloud provider and at the vendor shipping the commercial distribution | 2026-04 | 22 Apr 2026 | Reused from the volume ledger (primary read directly in unit 3 via raw file hosting) | Third of four placements. Used here for the cost of a real re-evaluation campaign and what it buys, not for any quantisation figure. Conflicted: the authors' employers sell the stack under test. One placement (4.1) |
| CASE-kurtic-bf16 | P1 (controlled benchmark measurement) | C (primary not retrieved; conflicted) | The study to which this course's specification attributes three accuracy-recovery percentages (99.75%, 99.36%, 96.88%). Unit 3 could not verify any of the three; search renderings support only the weaker "8-bit float effectively lossless" and "8-bit integer roughly 1–3% degradation" | Red Hat AI (formerly Neural Magic) and IST Austria | 2024 | arXiv:2411.02355; ACL 2025 | Reused from the volume ledger | Carried **as specification-sourced and unverified** per CANON C13.11. Conflicted: the authors' employer publishes the checkpoints, the compression library and a commercial serving distribution. Pre-2025 work date; used only as the exhibit of an assumed number wearing a citation. One placement (4.6) |
| CASE-ptu-capacity | T1 | C (downgraded from A under CANON C16: the vendor documentation page was not retrievable in this session) | Published reserved-capacity terms: a provisioned unit is a fixed quantity of model processing capacity, quota-bound per subscription and region; the documentation states a per-model latency *target* in tokens per second rather than a per-request guarantee, provides a utilisation metric and offers spillover to on-demand capacity | hyperscale model provider, published terms | as published | consulted 2026-12 | Reused from the volume ledger; `learn.microsoft.com` outside this session's allowlist | Second of four placements. Used here for committed capacity as a fixed cost that does not remove the utilisation risk. One placement (4.2) |
| CASE-anthropic-ratelimits | T1 | A as documentation of the published terms, consulted 2026-12; D for any capacity or performance claim | Published API rate-limit terms: three independent per-minute limits (requests, input tokens, output tokens) per model class at organisation level; sub-minute enforcement stated; cache reads excluded from the input-token limit; and the statement that the limits "represent maximum allowed usage, not guaranteed minimums" | frontier model provider, published API terms | as published | consulted 2026-12 | Reused from the volume ledger (primary retrieved and read directly in unit 2) | Second of four placements. Used here for the token-accounting boundary that makes two unit costs comparable or not. Quotation reproduces the source's own spelling. One placement (4.3) |
| CASE-azure-retirement-policy | T1 | A as documentation of the vendor's published terms on a stated date; D for any performance claim | Published lifecycle policy: at least 60 days' notice before retiring a generally available model, at least 30 days before upgrading a preview version, emergency retirement reserved for compliance or security issues, rolling region by region | hyperscale model provider | as published | consulted 2026-12 | Reused from the volume ledger; `learn.microsoft.com` not retrievable in this session | Third of four placements. Used here for the re-validation line's cadence being set outside the organisation. One placement (4.1) |
| CASE-mlperf-interactive | M2 (constraint definitions are documentation; any derived throughput figure is modelled relative to another workload) | B for the published constraint definitions as of v5.0; D for any vendor result read as a deployment figure | An audited benchmark suite's interactive variant of its large-model server scenario, defined by a 450 ms 99th-percentile time-to-first-token limit and a 40 ms per-output-token limit | benchmark consortium and submitting vendors | 2025-04 | 2025-04 | Reused from the volume ledger; `mlcommons.org` not retrievable in this session | Second of four placements. Used here only for the distinction between a published constraint definition and a deployment figure. One placement (4.2) |
| CASE-bench-conditions | P4 | C (vendor engineering guidance, method described) | Vendor engineering guidance stating that published inference latency figures are generally produced under favourable conditions — low concurrency, warm instance, short prompt — and that 99th-percentile time-to-first-token can degrade while the median holds | cloud vendor engineering guidance | 2026 | 2026 | Reused from the volume ledger | Third of four placements. Used here for why a published throughput figure cannot license a local utilisation assumption. One placement (4.2) |
| CASE-pd-contention | M2 | C | Modelling study treating large-scale inference as a multiclass many-server queueing network with state-dependent service rates calibrated to measured iteration times, deriving gate-and-route admission and routing policies argued asymptotically optimal in a many-device limit; results from numerical experiments | academic | 2026-02 | arXiv:2602.02987 | Reused from the volume ledger; `arxiv.org` blocked, characterised from search renderings | Second of four placements. Modelled throughout; contains no deployment measurement, and the body says so. Used here for the common mathematics of the serving queue and the approval queue. One placement (4.5) |
| CASE-icu-alarms | P1 (qualitative evidence synthesis, not a deployment) | B | Meta-synthesis of eleven studies of intensive-care nursing: high alarm volume increased nursing workload and reduced trust in the alarms themselves | intensive care nursing, eleven-study synthesis | 2025 | 2025 | Reused from the volume ledger | Second of four placements. Used here for the audit consequence of an oversubscribed tier: dismissal produces no evidence of review. One placement (4.5) |
| CASE-openai-dec2024 | F2 | B | A provider's published post-incident account of a serving outage running 15:16–19:38 Pacific on 11 Dec 2024, caused by a newly deployed telemetry service overwhelming the orchestrator's control plane, on which data-plane services depended for name resolution | frontier model provider, global service | 2024-12 | 2024-12 | Reused from the volume ledger; `status.openai.com` not retrievable in this session | Second of four placements. Pre-2025 work date: used for the structural point that the incident line exists for the customer too, and paired in the body with 2026 material. One placement (4.1) |
| CASE-aiact-logging | S1 (re-tiered from "binding legal text" under CANON C12i) | A for the text as published, cited to the article | High-risk systems must technically allow automatic event logging over the system's lifetime (Art 12), with a retention floor of at least six months for deployers and providers (Arts 19, 26(6)) | European Union, binding regulation | in force | 2024 | Reg (EU) 2024/1689 | Exempt from the case-density count as quoted legal text (CANON C12, C12i), and registered with its articles so a reader can check. Supports what is required, never what is done. Two placements (4.1, and the retention line of ART-613-04-A) |
| CASE-eu-data-act-switching | S1 (re-tiered from "binding legal text" under CANON C12i) | A for the text as published, cited to the chapter | Switching charges for cloud services are capped at the provider's costs from 12 September 2025 and prohibited from 12 January 2027, with a 30-day transition period | European Union, binding regulation | in force | 2023 | Reg (EU) 2023/2854 Ch VI | Exempt from the density count as quoted legal text. Used for the datable rather than estimable character of an exit charge. One placement (4.6) |
| CASE-cost-arithmetic | P5 (constructed; composited from unit 1's measured inputs and the published price points) | C — supports no empirical claim; it is arithmetic | The LEDGERWORKS worked model: approver line at the measured median and across the measured range, queue utilisation, cost per posted line, and the switching values of monthly token volume and of approver minutes, at an assumed sterling-dollar rate stated as an assumption | constructed, this volume | 2026-12 | this chapter; extends ART-613-01-B | ART-613-04-A | **Excluded from the case-density count as arithmetic** per CANON C12, and labelled constructed. Three placements within the chapter are all the same arithmetic object (4.3, 4.4, 4.5, 4.6 and the artefact), which is why it carries one key |

## Handback note

**Counts.** Body text 4,609 words across six sections (776, 782, 766, 759,
647, 879); opening 163. Twenty-eight register rows. One constructed row and
three S1 rows of quoted legal and guidance text are excluded from the density
count (C12, C12i), leaving twenty-four: P1 ×9, M2 ×4, T1 ×3, P2 ×2, P3 ×2,
P4 ×2, F1 ×1, F2 ×1. Twenty-one are dated 2025-01 or later; the three older
ones are flagged as structural or paired with a current instance. Sixteen are
reused from the ledger. Every section carries two or more. Three artefacts —
calculation model, discovery guide, rubric — no kind repeated in the chapter.

**Placements.** CASE-peng-cache is now **four of four and exhausted for this
volume**, as instructed; CASE-ukb-radiology untouched at three.
CASE-pan-breakeven reaches three, leaving one for unit 5.

**CANON against specification.** The specification cites arXiv 2607.13239;
C13.6 forbids it; I did not. The three quantisation recovery percentages
appear only as specification-sourced and unverified
(C13.11), as this chapter's exhibit of an assumed number wearing a citation.
2607.13080 is reported as N=1 throughout. Nothing in the unit is unteachable.

**Could not support.** No measurement of approver minutes per AI-generated
proposal (C14); 4.4 states the search and specifies the study that would close
it — a gap in the record. No measurement of an organisation's own annual
re-evaluation spend, and no provider price page for egress or accelerator hours
opened here, so no figure is asserted and the blog-circulated rates are named
Grade D and excluded; both gaps are in my access.

**Blocked and failed hosts.** `assets.publishing.service.gov.uk` and
`cse.hkust.edu.hk` returned no DNS answer, and `huggingface.co/papers/`
returned 404 for both 2607.13080 and 2509.18101, leaving this volume's two
core cost studies as search renderings — the Green Book row lost a grade the
same way. CANON v2.5 landed mid-chapter and confirms both findings
independently. It also records `eur-lex.europa.eu` as reachable: the six fetch
attempts were spent before that, so the AI Act and Data Act rows remain
ledger-sourced and a later chapter should read Articles 12, 19 and 26 at
source. `huggingface.co/papers/2606.11690` did serve in full, and is this
chapter's best-sourced case.
