# Chapter 2 — Serving architecture

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 2 of 12 · **Learning outcomes addressed:** LO1, LO2; LO6 in part
> **Status:** draft, 2026-12-10

A topology decision is defended with numbers that the serving layer produces,
and the topology decision record (unit 1) is built without opening the box.
This chapter opens it. Between a request arriving and a token reaching a reader
there is a queue, a single forward pass over the prompt, and a loop that emits
one token at a time, and the three fail differently. The chapter separates the
two latency products a serving layer sells, shows why throughput and
per-request latency are bought from one another rather than optimised together,
names the constraint that binds first in practice — key-value cache memory, not
arithmetic — distinguishes the admission limits an engineer sets from the ones a
provider gives, and prices the cold start that makes autoscaling a partial
remedy. At the end of it the reader can size a serving deployment from memory
arithmetic, say which serving parameter moved a latency figure, and state what
changes in the topology cost model when a serving choice changes. Feasibility is
usually settled here, before any model is chosen.

## 2.1 The request lifecycle and the two clocks inside the inference clock

```yaml
id: SIE613-02-01
title: The request lifecycle and the two clocks inside the inference clock
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-01-03]
cases: [CASE-splitwise-phases (P1), CASE-mlperf-interactive (M2), CASE-otel-genai (T1), CASE-pd-contention (M2)]
artefact: ART-613-02-A
outcome: LO1
durability: durable
review_by: 2029-06
```

A request to an inference service passes through four stages, and the engineer
should be able to name which one a given latency figure describes. It is
admitted or rejected. It waits in a queue. Its prompt is processed in a forward
pass, conventionally called prefill, which is parallel across prompt tokens and
limited by arithmetic. Then it decodes: one iteration per output token, each
iteration reading the model weights and the accumulated attention state, so the
loop is limited by memory bandwidth rather than by arithmetic. The distinction
is not a taxonomy. It was established by measurement on production traffic: a
2024 peer-reviewed characterisation using traces from two of a hyperscaler's
own inference services describes a compute-intensive prompt phase and a
memory-intensive generation phase with distinct latency, throughput, memory and
power profiles, and proposes splitting them onto separate machines on that
basis [B, 2023–2024, two production inference services, peer-reviewed; primary
not retrieved]. The result is older than this volume's 24-month currency window
for tooling, and is carried as a structural property of the computation with a
current instance alongside in the next section.

Two clocks follow from the two phases. Time-to-first-token is queueing plus
prefill. The interval between subsequent tokens — inter-token latency, also
written as time per output token — is the decode iteration time. They are
different products sold to different consumers. A reader watching text stream
buys inter-token latency and barely notices a slower first token. A
deterministic validator inside a transaction window buys completion time and
does not care when the first token arrived. An agentic loop that parses a
structured response before acting buys completion time, repeatedly. Writing a
single latency number for a service conceals which of these the service is
actually selling.

The separation is now encoded in instruments rather than argued. One audited
benchmark suite added an interactive variant of an existing large-model
scenario defined by two independent thresholds, a 99th-percentile
time-to-first-token limit and a per-output-token limit, both several times
tighter than the original server scenario's [B, 2025-04, audited benchmark
definitions; thresholds in appendix A613-02]. Treat the thresholds as
documentation of how the benchmark defines the products. Treat any throughput
figure produced under them as benchmark-derived and therefore modelled relative
to another workload, not as a measurement of what a deployment will do [D for
any deployment claim]. The emerging vendor-neutral telemetry convention makes
the same separation: it names time-to-first-token and time per output chunk as
distinct server-side metrics, alongside token usage [A as documentation of the
specification on a stated date, consulted 2026-12]. That convention is not
stable, which matters in section 2.6.

The two clocks interact, and this is where single-number reasoning fails
hardest. Prefill and decode normally share a device, so processing one long
prompt delays every decode iteration running beside it. A 2026 modelling study
formalises this as state-dependent contention — prefill work throttling
concurrent decodes — within a multiclass many-server queueing network
calibrated to measured iteration times, and derives admission and routing
policies from the model [C, 2026-02, preprint, modelling study, numerical
experiments]. Its figures are modelled, not observed, and must never be
reported otherwise. The mechanism, however, explains an effect practitioners
meet immediately: a workload mixing short interactive requests with long
document prompts produces an inter-token latency distribution with no stable
mode, because each decode is competing with whatever prefill happens to be
resident.

This refines rather than replaces the measurement discipline of unit 1. That
unit defined two clocks, inference and approval, and found the approval clock
dominant in gated designs. This unit splits the inference clock in two and
requires the function's latency product to be named before any figure is
recorded. On CARELINE, the appointment-reminder drafting function is a batch
P-propose function whose product is completion time inside an overnight
window; on MERIDIAN, a guardian-contact lookup presented to a staff member
while they wait is an interactive P-read function whose product is
time-to-first-token. The same model, the same hardware and the same month can
produce an acceptable figure for one and an unacceptable figure for the other.

### Questions

1. **(applied)** On MERIDIAN, choose two functions, one interactive P-read and
   one batch P-propose. For each, name the latency product, state the threshold
   you would write into a service-level objective, and state the concurrency at
   which that threshold must hold. Do not measure anything yet; the deliverable
   is three lines per function.
2. **(diagnostic)** `print: drop` — A service's median completion time is
   unchanged after a new document-summarisation workload is added, but the
   inter-token latency of its existing short-prompt traffic has become erratic.
   Which stage is the likely cause: decode arithmetic, prefill contention on the
   shared device, or model weights? One sentence.
3. **(evidence drill)** A vendor publishes a tokens-per-second figure for a
   model under a named benchmark's interactive latency constraints. State the
   grade of that figure as evidence for your own deployment, name the two things
   it documents reliably, and write the one sentence you would put in a decision
   record citing it.

## 2.2 Continuous batching, and why throughput and latency are bought from one another

```yaml
id: SIE613-02-02
title: Continuous batching, and why throughput and latency are bought from one another
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-02-01]
cases: [CASE-orca-iteration (P1), CASE-sarathi-chunked (P1), CASE-mooncake-pd (P1), CASE-pan-breakeven (M2)]
artefact: ART-613-02-A
outcome: LO2
durability: durable
review_by: 2029-06
```

Batching exists because decode is memory-bandwidth-bound: the weights must be
read for every iteration, so reading them once for many concurrent sequences is
nearly free throughput. Batching naively does not work, because generative
requests finish at different lengths, and a batch held together until its
longest member completes leaves the device idle and the early finishers
waiting. The resolution, now standard, is to schedule at the granularity of the
iteration rather than the request: a newly arrived request can join after a
single iteration and a finished one leaves immediately. The original
peer-reviewed system reported a very large throughput improvement at equal
latency against a 2022 baseline on a 175-billion-parameter model, and had to
introduce selective batching to get there, because attention cannot be batched
across requests sitting at different positions while the parameter-bearing
layers can [A, 2022, peer-reviewed systems measurement; primary not retrieved].
The headline multiple is against a baseline nobody now runs and should not be
quoted as a current margin; the structural claim — that iteration-level
scheduling is what makes a shared serving device economic — is what transfers.

The trade-off is the part that gets taught badly. Admitting a new request means
running its prefill, and prefill occupies the device, so a scheduler that
prioritises prefill gains throughput while stalling the decodes already in
flight, and a scheduler that prioritises decode does the reverse. A 2024
peer-reviewed system addresses this by splitting prefill into chunks and
folding them into decode batches, bounding the tokens processed per iteration so
that admission no longer stalls generation. It reports substantial increases in
serving capacity under a latency objective, on a small model on one accelerator
and on a very large model across eight, and it reports the price: the chunking
raises time-to-first-token slightly [A, 2024, peer-reviewed systems
measurement; figures in appendix A613-02]. Two features of that case deserve
attention beyond the method. First, it measures capacity under a stated latency
objective rather than peak throughput, which is the only throughput figure worth
quoting. Second, the conference abstract and a preprint version of the same work
report different multiples for the large-model configuration, which is a
reminder that a headline figure belongs to a configuration and not to a system.

The next structural move is to stop sharing the device at all: run prefill on
one pool of machines and decode on another. This is in production. A
disaggregated, cache-centric architecture serving a large commercial chatbot was
published at a peer-reviewed systems conference in 2025 and reports that the
architecture let the service handle roughly twice as many requests as its
predecessor on two named accelerator clusters [B, 2024–2025, commercial chatbot
service, peer-reviewed]. The method must be stated with the result: the
experiments replay traces of real workloads against a stand-in model of the same
architecture rather than running live traffic, and the conference and preprint
versions report different quantities, so the figures are not interchangeable.
It is a measurement on replayed production traces, which is strong evidence and
not the same thing as a measured deployment.

The consequence for the cost argument of unit 1 is direct and usually missed. A
break-even threshold such as a monthly token volume above which local serving
becomes viable is conditional on an assumed achieved throughput per device; the
widely cited multi-scenario modelling study is explicit that its results derive
from a stated model rather than from observation [C, 2025, preprint, modelling
study, 54 scenarios]. Serving architecture sets that denominator. A cost model
built on a vendor's peak tokens-per-second figure is modelling a machine that
nobody will operate, because peak throughput is achieved at a latency the
function cannot accept; a cost model built on capacity under the function's own
latency objective is modelling the real one. The same arithmetic also shows why
the batch window is a design variable rather than an operational detail: a
function whose output is consumed overnight can be served at a utilisation an
interactive function cannot approach, so the authority cell and the presence of
a human gate — settled before this unit, in the boundary placement — already
constrain the serving target before any model is named.

### Questions

1. **(applied)** On LEDGERWORKS, take the suggested-coding function over journal
   lines. Measure completion-time percentiles at three concurrency levels on one
   serving configuration, then re-measure with the per-iteration token budget
   halved. Report capacity at a fixed latency objective rather than peak
   throughput, and state which figure you would put in a cost model.
2. **(evidence drill)** You are given two throughput multiples for the same
   published system, from the conference version and the preprint version of
   one paper. Grade each, state what makes them non-comparable, and write the
   sentence that cites the work honestly in a single clause.
3. **(judgement drill)** A serving change raises sustainable throughput by a
   third and raises time-to-first-token by 150 ms. The affected functions are an
   overnight reminder batch and a staff-facing lookup. Decide whether to deploy
   it, for which functions, and state what you would have to be able to
   configure for your answer to be implementable.

## 2.3 Key-value cache memory as the capacity constraint

```yaml
id: SIE613-02-03
title: Key-value cache memory as the capacity constraint
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-02-02]
cases: [CASE-vllm-paged (P1), CASE-kv-arithmetic (P5, constructed), CASE-vllm-preemption (P2), CASE-ukb-radiology (P2)]
artefact: ART-613-02-A
outcome: LO2
durability: durable
review_by: 2029-06
```

Every decode iteration attends over the keys and values computed for all
preceding tokens of that sequence, so those tensors are retained for the life of
the request. The retained state is the key-value cache, and it is the resource
that runs out first. Its size per token is arithmetic, not measurement: two
tensors, multiplied by the number of layers, by the number of key-value heads,
by the head dimension, by the bytes per element. For a 70-billion-parameter
class model in 16-bit precision the result is a few hundred kibibytes per token
— the computation and its inputs are set out in appendix A613-02 and labelled
as constructed arithmetic over published architecture parameters, because it is
a calculation and not a reported figure. From there the capacity of a device
follows: subtract the weights, the activation workspace and an operating
headroom from device memory, divide the remainder by the per-token cost, and
divide again by the mean sequence length, prompt plus expected output, to get
concurrent requests. Tensor parallelism shards the per-token cost across
devices; cache quantisation reduces the bytes per element; sliding-window
attention bounds the retained length. All three change the arithmetic and none
changes its form.

Two conclusions follow that reorder the usual way the local option is assessed.
The first is that serving capacity is a memory number computable before
procurement, from published architecture parameters and a measured sequence-
length distribution. It is the one input to the topology decision that requires
no vendor and no benchmark, which makes it the right place to start a local
sizing argument and the fastest way to eliminate a candidate. The second is
that the binding constraint was never arithmetic throughput. The peer-reviewed
result underneath contemporary serving engines identified memory fragmentation
in this cache as the limit on general-purpose serving and reported a multiple
of two to four times the throughput at equal latency against 2023 baselines
once the cache was managed in fixed-size pages [A, 2023, peer-reviewed systems
measurement]. The age of that measurement does not weaken it: the constraint is
a property of how attention state must be stored, and the margin over current
engines, which have all adopted the technique, is smaller than the original
figure.

What happens at the memory boundary is the operationally important part, and it
is not graceful. When the cache is exhausted the engine preempts running
requests, either discarding their blocks and recomputing the prefill later or
swapping the blocks out over the host interconnect and swapping them back. A
2026 preprint on long-output serving describes the resulting pathology: a
restored request can be preempted again after generating only a few tokens, so
the system repeatedly pays the transfer or the recomputation while the request
makes almost no progress [C, 2026-11, preprint, named open-source serving
engine]. Throughput then collapses rather than degrading, and the collapse is
invisible to a dashboard watching utilisation, because the device is fully
busy. The signals that reveal it are preemption count, queue depth and cache
occupancy, which is why those three appear in the failure catalogue in
ART-613-02-B and not in most default deployments.

Context length is the multiplier that converts this into a cost question.
Doubling the mean sequence length halves concurrency at the same memory, which
is the mechanism behind the long-context effect on break-even treated in the
caching and context economics unit (unit 5); the token price is only half of
that story, and the capacity half is the half a vendor's calculator omits.
Reducing the bytes per element in the cache buys concurrency back at some cost
in accuracy, which is the subject of unit 3, and the point to carry forward is
that the quantisation decision is a serving-capacity decision before it is an
accuracy decision.

The documented local instance is consistent with this reading. A German
university hospital runs open-weight models as a permanent service to a staff
population above ten thousand on a single server with eight 80-gigabyte
accelerators, and its authors report latency acceptable for routine text
workflows rather than a competitive figure [C, 2026, >10,000-staff university
hospital, Germany, authors' own report]. That is the correct register, and the
arithmetic above explains why a single server can be the honest answer: the
claim is concurrency at an accepted latency for text-shaped work, not peak
throughput. On MERIDIAN the sequence-length distribution is a property of legacy
data rather than of the design — attendance is at half-day granularity before
2019 and period granularity after, so a summarisation prompt over an
attendance history has a length set by which years it spans. Capacity planning
on MERIDIAN therefore begins with a query against the data, not with a model
card.

### Questions

1. **(applied)** On MERIDIAN, compute the memory-bound concurrency of one
   candidate model on one candidate device for the attendance-summarisation
   function, using ART-613-02-A. Measure the prompt-length distribution first
   and report the concurrency at the 50th and 90th percentiles of sequence
   length separately.
2. **(case extension)** Take the hospital deployment serving a staff population
   above ten thousand from one server. Change one variable: the function becomes
   a long-document retrieval summary with mean sequence length five times
   higher. State what happens to concurrency, what you would measure to confirm
   it, and what the smallest adequate change to the design would be.
3. **(diagnostic)** `print: drop` — Device utilisation reads 100%, queue depth
   is growing, completion-time percentiles have more than doubled and the
   preemption counter is incrementing steadily. Is the service compute-bound or
   cache-memory-bound, and what is the first parameter to change? Two sentences.

## 2.4 Admission control: the limits an engineer sets and the limits a provider gives

```yaml
id: SIE613-02-04
title: "Admission control: the limits an engineer sets and the limits a provider gives"
reading_minutes: 9
with_questions: 15
prerequisites: [SIE613-02-03]
cases: [CASE-anthropic-ratelimits (T1), CASE-ptu-capacity (T1), CASE-peng-cache (P2), CASE-pd-contention (M2)]
artefact: ART-613-02-B
outcome: LO1
durability: perishable-12m
review_by: 2027-12
```

A serving layer with no admission control does not fail by refusing work. It
fails by accepting all of it, and the refusal is then administered by the queue,
in the form of a latency distribution with no upper bound. This is the same
queueing failure that unit 1 located in the human approval tier, one layer down
and with the same property: the system looks healthy by every utilisation
measure right up to the point where it is unusable. Admission control is
therefore not a safety feature bolted on after capacity planning. It is the
mechanism by which a capacity number becomes an operational guarantee.

Self-hosted, the parameters are the engineer's: maximum concurrent sequences,
maximum queue depth, the per-iteration token budget, the policy applied when
the cache is full, and what the service returns when it declines. The last of
these is a design decision with consequences outside the serving layer. A
rejection that a caller can see and retry is recoverable; a rejection
administered as unbounded latency is not, because every upstream timeout then
fires at once and the retries arrive as a second wave.

Externally, the limits are given rather than chosen, they are published, and
their published form repays close reading. One frontier provider's current
documentation defines three independent per-minute limits — requests, input
tokens and output tokens — applied per model class at an organisation level,
enforced through a continuously replenished token bucket rather than reset at
fixed intervals, and states that a per-minute allowance may be enforced over a
shorter window, so a burst can be refused while the minute's total is well
inside the limit. A separate ramp limit caps how fast usage may grow, and can
refuse a request that is inside all three stated limits because the increase was
too sharp. Tokens read from the cache are excluded from the input-token limit,
so caching raises admitted throughput and not only cost. Refusals carry a
status code and, in most cases, a header stating how long to wait. And the
documentation states in terms that the limits represent maximum allowed usage
and not guaranteed minimums [A as documentation of the published terms,
consulted 2026-12; D for any performance or capacity claim]. The last sentence
is the one to teach: an external endpoint's published ceiling cannot be used as
a capacity floor in a serving plan, and a decision record that treats it as one
has assumed a guarantee the provider has explicitly declined to give.

Three engineering consequences follow. A capacity plan for an external topology
must model rejection as a rate and not only tokens as a bill. Retry behaviour
must honour the stated wait, because a client that retries immediately converts
a transient refusal into a self-inflicted incident. And a burst-shaped workload
can be refused at a mean rate far below the published limit, which makes the
shape of the arrival process a line item rather than a detail. The commercial
remedy is reserved capacity: units of model processing capacity purchased
against a region and a subscription quota, documented with a per-model latency
target expressed in tokens per second rather than a per-request guarantee, with
retry guidance for refusals that still occur, a utilisation metric to watch for
saturation, and spillover to on-demand capacity [C, as published, consulted
2026-12; the vendor's primary documentation page was not retrievable in this
session and this is a search-index rendering of it]. Reservation converts a
queueing problem into a procurement problem. It does not abolish refusal, and
anything it implies about latency is a target, not a term.

Volume is the variable that decides whether a function fits inside any of this,
and it is not set by the model. The instrumented single-developer study behind
much of this volume's cost material found that the external path consumed
roughly seventeen times the tokens of the local path for the same work [C, 2026,
single developer, N=1, preprint]. It is one developer and one workload and must
be reported as such. But in a rate-limited regime the mechanism it illustrates
is a claim on the admission budget and not merely on the invoice: a design whose
agentic loop multiplies tokens by an order of magnitude has multiplied its
exposure to refusal by the same factor, at the same subscription tier. That is a
serving-feasibility finding derived from a cost study, and it is the clearest
available demonstration that token volume per unit of work belongs in the
elimination table rather than in the cost model alone.

The research direction is consistent. The 2026 contention model concludes with
gate-and-route policies — admission control on prefill, routing for decode —
and argues their optimality in a many-device limit [C, 2026-02, preprint,
modelling study]. The figures are modelled. The structure, that admission is the
controllable variable and the tail is the controlled one, is the structure of
every working answer in this section, including the ones a provider implements
on an organisation's behalf and declines to guarantee.

### Questions

1. **(applied)** On CARELINE, instrument the appointment-reminder drafting
   function for one week and report, alongside the latency percentiles required
   by the measurement protocol established in unit 1, the count of requests
   refused, the reason given for each refusal, and the arrival-rate distribution
   in one-minute buckets. State whether the workload is limited by its mean rate
   or by its shape.
2. **(judgement drill)** Your external provider's published limits comfortably
   exceed your mean token rate, but your workload arrives in a 20-minute burst
   each morning and you are refused during it. Choose between reshaping the
   arrival process, buying reserved capacity, and building a local path for the
   burst, and state the one measurement that would settle the choice.
3. **(evidence drill)** A colleague's capacity plan cites a provider's published
   per-minute token limit as the throughput the service will deliver. Name the
   grade of that citation for that purpose, quote the kind of statement in the
   provider's own documentation that defeats it, and rewrite the plan's sentence.

## 2.5 The tail under load, and what autoscaling can and cannot recover

```yaml
id: SIE613-02-05
title: The tail under load, and what autoscaling can and cannot recover
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-02-04]
cases: [CASE-bench-conditions (P4), CASE-aks-coldstart (P2), CASE-serverlessllm (P1), CASE-mlperf-interactive (M2)]
artefact: ART-613-02-B
outcome: LO1
durability: perishable-24m
review_by: 2028-12
```

Unit 1 fixed the latency budget at the 99th percentile, and at the 99.9th where
the function sits in a clinical or financial path. This unit supplies the
reasons the tail moves while the median holds. Queueing delay rises faster than
linearly as utilisation approaches capacity, so a service at 70% of capacity and
the same service at 90% have similar medians and very different tails. A long
prefill delays every decode sharing the device, so the tail of an interactive
stream is partly a function of someone else's prompt length. Preemption
restarts work, so a request unlucky in its timing pays its prefill twice. And a
benchmark run at low concurrency on a warm instance with short prompts measures
none of these: published inference latency figures are generally produced under
exactly those favourable conditions, and the 99th percentile of
time-to-first-token can degrade while the median holds steady [C, 2026, vendor
engineering guidance, method described].

The better instruments now constrain the tail explicitly rather than reporting a
median, which is progress: the audited interactive benchmark scenario discussed
in section 2.1 is defined by a 99th-percentile time-to-first-token threshold
rather than an average [B, 2025-04, audited benchmark definitions]. A result
under that constraint is still a result on a tuned system at a chosen
concurrency, so it bounds what the hardware can do and predicts nothing about a
given deployment. The operative instruction is the one unit 1's measurement
protocol already carries: report the concurrency range, whether instances were
warm, and the prompt-length distribution, because a figure without those is not
comparable to any other figure. This unit adds two fields to that protocol —
preemption count and refusal count — which ART-613-02-C turns into an
acceptance gate.

Autoscaling is the standard answer to load variation, and its cost is the time a
new replica takes to become useful. That interval has five components: image
pull, container start, weight fetch, weight load into device memory, and engine
warm-up including graph capture. The published measurements are in minutes, not
seconds. One cloud vendor's engineering benchmark on a single 80-gigabyte
accelerator serving a quantised mid-sized open-weight model measured cold start
from zero at well over ten minutes in both of two configurations, the faster
arm streaming weights from object storage rather than pulling them to local
disk first [C, 2026-07, one node, one model, single run per arm, vendor
engineering blog, author's own caveat that results vary with model, machine
size, region, storage configuration and software version]. It is a single run
per arm and must be read as a direction to test rather than as a benchmark. The
research literature locates the same cost in checkpoint loading and reports
large reductions by keeping checkpoints across the serving host's own memory
and solid-state tiers in a load-optimised format [B, 2024, peer-reviewed
systems measurement; primary not retrieved]. That paper's headline end-to-end
latency reduction and its checkpoint-loading speed-up measure different things
and must not be conflated, a conflation that appears in several secondary
accounts of it.

The design consequence is sharp enough to state as a rule. Scale-to-zero is a
cost strategy for a workload that tolerates minutes of first-request delay. It
is not a latency strategy, and where the cold start exceeds the duration of the
spike, autoscaling arrives after the incident it was bought to prevent. The
available responses are a warm floor of replicas, which is a capacity cost
belonging in the local-running line of the unit 1 cost model; admission control
that sheds load rather than queueing it, which is section 2.4; a smaller model
held warm as a degraded path, which is the serving form of the deterministic
floor argument in the offline and intermittent operation unit (unit 7); or a
documented and accepted degradation. Choosing none of them is the default, and
defaults are what audits find.

One asymmetry carries over from unit 1 and is worth restating in serving terms,
because it cuts the opposite way from the usual assumption. Under a managed
endpoint, elasticity is the provider's problem and the provider absorbs the
cold-start cost invisibly, which is a genuine engineering benefit; but the
observed tail is produced by a queue the customer cannot see, shared with
tenants the customer cannot characterise, and the only available instrument is
the response time. Under a self-hosted deployment the cold start is visible and
owned, the queue is instrumented, and the tail is attributable. The decision record
should record which of the two forms of ignorance it has chosen, and neither
should be written as an unmeasured advantage.

### Questions

1. **(applied)** On LEDGERWORKS, run the same workload at 40%, 70% and 90% of
   the memory-bound concurrency computed in section 2.3, and report p50, p95,
   p99 and maximum for time-to-first-token and for completion, plus preemption
   and refusal counts, at each level. Plot the tail against utilisation and
   state the utilisation above which you would not operate.
2. **(judgement drill)** Your workload is idle for 20 hours a day and saturated
   for 4. Cold start on your serving configuration is measured in minutes.
   Decide the scaling policy, state the cost line your decision adds to the
   unit 1 cost model, and state what you are accepting at the start of each busy
   period.
3. **(case extension)** Take the cold-start measurement in this section, which
   compared pulling weights to local disk against streaming them from object
   storage on one node with one model, single run per arm. Change one variable:
   the model is four times larger and the deployment is on premises with no
   object-storage tier. State what you expect, and state what you would have to
   measure before putting any figure in a decision record.

## 2.6 Managed endpoint or self-hosted server: failure, upgrade and observability

```yaml
id: SIE613-02-06
title: "Managed endpoint or self-hosted server: failure, upgrade and observability"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-02-05]
cases: [CASE-openai-dec2024 (F2), CASE-aws-use1 (F2), CASE-cloudflare-1118 (F2), CASE-redhat-regression (P2), CASE-vllm-release-process (P2), CASE-azure-retirement-policy (T1), CASE-otel-genai (T1)]
artefact: ART-613-02-C
outcome: LO6
durability: perishable-24m
review_by: 2028-12
```

The operational difference between a managed inference endpoint and a serving
stack an organisation runs itself is not the difference between reliable and
unreliable, and it is not principally about cost. It is a difference in which
failures belong to the organisation, when changes happen, and what evidence can
be produced.
Each of the three is treatable as a line in the decision record.

Failure first. A managed endpoint fails as a dependency, and its failures are
mostly not in the model. Two events in late 2025 removed access to widely used
model services without any model failing: a regional impairment of roughly
fourteen and a half hours whose published root cause was a race condition in
internal automation managing DNS records for a database's regional endpoints,
and a network provider's multi-hour failure caused by a permissions change that
altered a query's output and produced an oversized configuration file which
crashed the module consuming it [B, 2025-10, operator post-event summary; B,
2025-11, operator post-incident account]. A third, from December 2024, is the
most instructive for this unit because it was a serving-platform failure rather
than a network one: a newly deployed telemetry service's configuration
triggered resource-intensive calls to the orchestrator's control plane,
overwhelming its API servers, and because data-plane services depended on that
control plane for name resolution the overload propagated into serving; the
published account runs the incident to a little over four hours [B, 2024-12,
provider's published write-up, retrieved as a search-index rendering of the
primary page]. Read the three together and the pattern is that serving fails in
its control plane, its configuration path and — in the third case — its
observability stack. Self-hosting does not remove those three. It transfers
them, and transfers the post-incident write-up obligation with them.

Upgrade next, and this is where the asymmetry is cleanest. A managed endpoint
changes on the provider's schedule. One hyperscale provider's published policy
commits to at least 60 days' notice before retiring a generally available model
and 30 days before upgrading a preview version, reserving emergency retirement
for compliance or security issues [A as documentation of the published terms,
consulted 2026-12; no performance commitment attaches]. A self-hosted stack
changes when the engineer chooses, which sounds strictly better until the
dependency is priced. The dominant open-source serving engine is fast-moving:
the project itself published an account of its continuous integration,
benchmarking and release process in July 2026, and its own public discussion
forum carries a user-filed performance-degradation report comparing two
consecutive releases [C, 2026, open-source project record]. A vendor
engineering account from September 2026 describes gating a downstream build by
benchmarking it against upstream in continuous integration, and reports finding
a throughput regression on a named large open-weight model on named hardware,
traced to an update of a kernel library two dependency levels below the model
[C, 2026-09, vendor engineering account, method described]. The conclusion is
not that self-hosting is riskier. It is that with a managed endpoint the change
cannot be deferred, and with a self-hosted stack it cannot go untested, so the
re-validation obligation established in unit 1 extends to the serving stack and
not only to the model version. An engine upgrade is a re-validation event.

Observability differs more than control does. Self-hosted, the available
signals include queue depth, preemption count, cache occupancy, batch
composition and the per-iteration token budget — every quantity this chapter has
argued is causal. Under a managed endpoint the signals are the request and
response, the headers, and whatever the provider's usage reporting exposes; the
causal quantities are inside someone else's process. The convention that would
make the two comparable is not yet stable: the vendor-neutral generative-AI
telemetry conventions remain at development status with no tagged release as of
December 2026, having been moved to a separate repository, although they do
define time-to-first-token and time per output chunk as distinct server-side
metrics and token usage as a separate measure [A as documentation of the
specification's status on a stated date, consulted 2026-12; D for any claim
that adopting it makes two topologies comparable]. The practical rule is to
record the fields the external path can give from the first day of operation,
because they cannot be backfilled. CARELINE demonstrates the cost of learning
that late: appointment cancellations were recorded by deletion before 2018, so
historical utilisation is unrecoverable from the live table, and no amount of
later instrumentation repairs it.

The resolution in practice is usually a split rather than a choice, and the
split is per function rather than per organisation: interactive P-read on
whichever path meets the tail at the required concurrency, gated P-propose on
whichever is cheaper per admitted token, and the deterministic floor local
because the requirement says so. That is the serving-level form of the
elimination table from unit 1, which is also why serving architecture decides
feasibility before model choice. A model that cannot be served inside the tail
budget at the required concurrency on affordable hardware is not a candidate,
whatever it scores on an evaluation set. The order of work is: place the
function in an authority cell, name its latency product and its concurrency,
compute the memory-bound capacity, and only then choose among the models that
fit.

### Questions

1. **(applied)** On CARELINE, write the serving telemetry specification for one
   P-propose function under both candidate topologies: list every field you
   would record, mark which are obtainable under a managed endpoint and which
   only under a self-hosted stack, and mark which cannot be reconstructed later
   if omitted now.
2. **(discussion)** It is contested whether running your own serving stack
   reduces operational exposure or relocates it, from a provider's control plane
   and release schedule to your own engine upgrades, kernel-library
   dependencies and on-call rota. Argue one side using the failure and upgrade
   evidence in this section, and say what evidence would change your mind.
3. **(evidence drill)** A design review cites a provider's published retirement
   notice period as evidence that the serving path is stable for the next 60
   days. State what the citation supports and what it does not, grade it for
   each purpose, and name the serving-stack change that the notice period says
   nothing about.

## Artefacts

### ART-613-02-A — Serving capacity model: memory-bound concurrency and admitted throughput

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer accountable for the serving deployment; the
sequence-length distribution is co-owned by the records owner for the affected
system of record ·
**Usable as-is:** yes ·
**Feeds:** the topology elimination table (unit 1) rows 5, 7 and 8; the topology
cost model (unit 1) lines L1 to L4; the quantisation study (unit 3); the
total-cost model with sensitivity analysis (unit 4); ART-613-02-C.

The model answers one question: how many concurrent requests of this shape fit
on this device, and what admitted throughput follows. It is deliberately a
memory model. Arithmetic throughput enters only through the assumed completion
time, which must be measured and not assumed before the result is used in a
cost argument.

**Blank form**

| Line | Quantity | Value | Source / grade |
|---|---|---|---|
| S1 | Layers | | model architecture, A |
| S2 | Key-value heads | | model architecture, A |
| S3 | Head dimension | | model architecture, A |
| S4 | Bytes per cache element | | serving configuration, A |
| S5 | **Cache bytes per token** = 2 × S1 × S2 × S3 × S4 | | arithmetic |
| S6 | Tensor-parallel degree | | serving configuration |
| S7 | Cache bytes per token per device = S5 ÷ S6 | | arithmetic |
| S8 | Usable device memory | | device specification, A |
| S9 | Weights per device | | model and precision, A |
| S10 | Activation and workspace allowance | | engine documentation / measured |
| S11 | Operating headroom | | policy, stated |
| S12 | **Cache memory per device** = S8 − S9 − S10 − S11 | | arithmetic |
| S13 | Cache tokens per device = S12 ÷ S7 | | arithmetic |
| S14 | Mean sequence length (prompt + expected output) | | **measured** on the real corpus |
| S15 | 90th-percentile sequence length | | **measured** on the real corpus |
| S16 | **Memory-bound concurrency at the mean** = S13 ÷ S14 | | arithmetic |
| S17 | Memory-bound concurrency at the 90th percentile = S13 ÷ S15 | | arithmetic |
| S18 | Measured completion time at S17 concurrency | | **measured**, else report as assumed |
| S19 | Admitted requests per hour = S17 × 3600 ÷ S18 | | arithmetic |
| S20 | Admitted tokens per month at stated operating hours | | arithmetic |
| **Derived** | Serving utilisation ρ-serve = offered concurrency ÷ S17 | | |

Rule: where ρ-serve exceeds 0.7, the model reports the deployment as
tail-at-risk and latency percentiles must be measured at that utilisation
rather than extrapolated from a lower one. Rule: where S18 is assumed rather
than measured, S19 and S20 are reported as assumed and may not be carried into
a cost model.

**Worked example — MERIDIAN, attendance-history summarisation (P-read, staff-facing)**

A 70-billion-parameter-class open-weight model, 80 layers, 8 key-value heads,
head dimension 128, 16-bit cache, served across two 80-gibibyte accelerators
with 8-bit weights.

- S5: 2 × 80 × 8 × 128 × 2 = 327,680 bytes = **320 KiB per token**.
- S7: 320 ÷ 2 = **160 KiB per token per device**.
- S12: 79 − 35 (weights) − 6 (workspace) − 8 (headroom) = **30 GiB per device**.
- S13: 30 GiB ÷ 160 KiB = **196,608 tokens**.
- S14: prompt 6,000 + output 400 = **6,400 tokens**, measured over 500 real
  requests. S15: **14,000 tokens**, driven by requests spanning the 2019
  granularity change in the attendance table.
- S16: 196,608 ÷ 6,400 = **30 concurrent requests**. S17: 196,608 ÷ 14,000 =
  **14 concurrent requests**.
- S18: not yet measured. The model therefore stops reporting at S17.

Three teaching results. The sizing answer is 14 and not 30, because the tail of
the sequence-length distribution is where capacity is actually consumed, and on
MERIDIAN that tail is produced by a legacy schema change rather than by user
behaviour. The binding input is a measurement against the data, not a model
card. And the elimination question for unit 1 is now answerable: if the function
needs 40 concurrent requests at this sequence length, one such node is
eliminated on arithmetic before any benchmark is consulted, and the remaining
options are a second node, a shorter prompt, a quantised cache, or a smaller
model.

**When not to use this.** Not as a throughput prediction: it bounds concurrency
and says nothing about tokens per second, which must be measured. Not for
embedding or classification workloads with no generative decode, where the cache
term is negligible and the model collapses to a weights-and-batch calculation.
Not with an unmeasured sequence-length distribution; an assumed S14 produces a
confident number with no content. Not for external topologies, where capacity is
a published limit rather than a memory calculation — use ART-613-02-B row 4 and
the admission-control analysis instead.

### ART-613-02-B — Serving-layer failure catalogue

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer who holds the service-level objective; row 8 is
co-owned by whoever owns the orchestration platform ·
**Usable as-is:** yes ·
**Feeds:** the latency and approval-latency measurement protocol (unit 1), which
it extends by two fields; ART-613-02-C; the intermittent-connectivity drill
(unit 7); the telemetry and monitoring plan (unit 11).

Each row names a failure, the signal that reveals it, the metric that must
therefore be collected, the first mitigation, and the failure it is most often
mistaken for. The last column is the point of the artefact: most serving
incidents are misdiagnosed as model or capacity problems.

| # | Failure | First visible signal | Metric required | First mitigation | Confused with |
|---|---|---|---|---|---|
| 1 | Sustained overload: offered load above capacity | completion percentiles rising with a flat median | queue depth over time, ρ-serve | admission limit with explicit refusal | "the model got slower" |
| 2 | Cache exhaustion and preemption thrashing | utilisation at 100% with throughput falling | preemption count, cache occupancy | reduce max concurrency or sequence length | compute saturation |
| 3 | Prefill–decode interference | erratic inter-token latency on short requests | per-iteration token budget, batch composition | chunked prefill, or separate the pools | network jitter |
| 4 | External admission refusal (rate, token or ramp limit) | refusals clustered in bursts | refusal count with reason code, arrival rate per minute | honour the stated wait; reshape arrivals | provider outage |
| 5 | Self-hosted refusal at the queue cap | callers see explicit errors under load | refusal count, queue cap configuration | raise capacity or lower offered load | a bug in the client |
| 6 | Cold-start stampede after restart or scale-from-zero | first requests after a quiet period time out | replica readiness time, weight-load time | warm floor of replicas, or accept and document | a slow model |
| 7 | Serving-stack upgrade regression | percentiles shift at a deployment boundary | version-tagged percentile history | roll back; gate with ART-613-02-C | a workload change |
| 8 | Control-plane or configuration failure removing serving | total loss with healthy model hosts | control-plane error rate, config-change audit log | the platform's own runbook | a model-provider incident |
| 9 | Context overflow or silent truncation | quality falls with no latency change | input token count distribution, truncation events | reject over-length input explicitly | model degradation |
| 10 | Retry amplification | load spike immediately after a brief failure | retry rate, status codes by client | enforce backoff and the stated wait | a genuine demand spike |

**Worked example — CARELINE, appointment-reminder drafting, observed in one week**

Rows 4, 6 and 9 fired. Row 4: refusals clustered in a nine-minute window each
weekday morning when the overnight batch overlapped the clinic opening, at a
mean token rate well inside the published limit — the arrival shape, not the
volume, was the cause. Row 6: the first request after each overnight quiet
period exceeded the completion objective, consistent with a warm-up cost rather
than with a model change. Row 9: a subset of reminders drew on `Observation`
records whose units are inconsistent before 2020, producing over-length prompts
after unit normalisation was prepended; the prompts were silently truncated and
the drafts lost the reason-for-visit field. Row 9 was reported first by a
clinician as a quality problem and was diagnosed only when the input-token
distribution was plotted. Rows 1, 2 and 3 did not fire, and the catalogue
records that as a finding rather than leaving it blank.

**When not to use this.** Not as an incident-response runbook: it diagnoses, it
does not remediate, and row 8's mitigation is deliberately a pointer to the
platform's own procedure. Not as a completeness claim; it catalogues the
failures for which this volume holds evidence, and a deployment with retrieval,
tool use or a multi-step agent loop has failure modes above the serving layer
that belong to other units. Not for comparing two providers: rows 1 to 3 and 9
are unobservable from outside a managed endpoint, so an empty column means
absent instrumentation and not an absent failure.

### ART-613-02-C — Serving-change regression gate

**Kind:** test or regression suite · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer who holds the service-level objective; the quality
gate is co-owned by whoever owns the evaluation set ·
**Usable as-is:** yes, on any deployment that can replay a recorded workload ·
**Feeds:** the quantisation measurement report (unit 3); the total-cost model
(unit 4); the telemetry and monitoring plan (unit 11); the studio topology
decision record (unit 12).

The gate applies to any change to the serving path: engine version, kernel or
compiler library, batching or scheduling parameters, quantisation of weights or
cache, autoscaling policy, hardware generation, or a managed endpoint's model
version. It exists because a serving change is a re-validation event, and
because performance regressions in this layer have been traced to dependencies
two levels below the model.

**Blank form**

1. Record the baseline as a version tuple: model version, engine version,
   kernel or compiler library versions, quantisation of weights and of cache,
   hardware, and the serving parameters of ART-613-02-A lines S4, S6, S10 and
   the admission limits.
2. Fix the workload: a recorded request trace with its real prompt-length
   distribution and its real arrival shape, not a synthetic uniform load.
   Record the trace's own version.
3. Run baseline and candidate at three utilisation levels relative to the
   ART-613-02-A concurrency, one of which is at or above 0.7 of it.
4. Report at each level, for both: p50, p95, p99 and maximum for
   time-to-first-token, for inter-token latency and for completion; preemption
   count; refusal count with reason; and observation counts. Never a mean alone.
5. Apply the thresholds. A candidate passes only if every percentile the
   objective is written against is within its stated tolerance at every level,
   and preemption and refusal counts have not risen at the highest level.
6. Apply the quality gate: the candidate's accuracy on the student's own
   evaluation set (SIE 605) must be reported alongside, because a serving
   change that alters numerics is an accuracy change. A latency improvement with
   unreported accuracy is a failed gate, not a passed one.
7. State the rollback criterion and who may invoke it, before deployment.
8. File the result against the version tuple so that a later percentile shift
   can be attributed to a change rather than to the workload.

**Worked example — LEDGERWORKS, suggested coding of journal lines, cache quantisation change**

Baseline and candidate differ in one line: the key-value cache moves from
16-bit to 8-bit, which by ART-613-02-A doubles memory-bound concurrency. The
replayed trace is four weeks of journal-line proposals including the month-end
peak, when prompt length rises because more prior-period lines are retrieved
for context.

Result recorded: at 0.4 and 0.6 of concurrency all percentiles improve and
preemption counts fall to zero. At 0.85 of the new concurrency, completion p99
improves but inter-token latency p99 worsens, and the refusal count rises
because the admission limit was not re-derived after the capacity change. The
quality gate reports a small but measurable fall in coding accuracy on the
evaluation set, concentrated on the three accounts whose names describe a
purpose different from their posting behaviour.

Verdict recorded: conditional pass. The capacity gain is real; the admission
limit must be re-derived before deployment, which is the second lesson — a
capacity change invalidates the admission configuration that was tuned against
the old capacity. The accuracy fall is referred to the quantisation study
(unit 3) rather than being accepted here, because this gate measures time and
reports accuracy; it does not adjudicate it.

**When not to use this.** Not for a model change where the serving path is held
constant and the question is purely accuracy; that is the evaluation set's job.
Not without a recorded trace: a synthetic uniform load will pass a candidate
that fails on real arrival shapes, which is the specific failure this gate
exists to prevent. Not as an acceptance test for a managed endpoint's model
version where the provider's notice period has already expired, because at that
point there is no rollback and the gate can only document the consequence.

## Appendix A613-02 — dated figures (perishable-12m, review by 2027-12)

Figures referenced from the body, and the arithmetic worked in ART-613-02-A.
All are dated; none should be quoted without its date and grade. The
benchmark-derived and modelled rows are marked as such and must not be reported
as measurements of any deployment. Replace this appendix annually; the argument
in the sections does not depend on the values.

| Figure | Value | Grade / date | Case key |
|---|---|---|---|
| Audited benchmark, original large-model server scenario | 2 s time-to-first-token, 200 ms per output token | B, 2024–2025, benchmark definition | CASE-mlperf-interactive |
| Audited benchmark, interactive variant | 450 ms 99th-percentile time-to-first-token, 40 ms per output token | B, 2025-04, benchmark definition | CASE-mlperf-interactive |
| Tightening, interactive against server variant | ≈4.4× on time-to-first-token, 5× on per-output-token | B, 2025-04, benchmark definition | CASE-mlperf-interactive |
| Vendor results under the interactive constraints | ≈62,851 tokens/s on an 8-accelerator system | **D for any deployment claim**; benchmark-derived, 2025 | CASE-mlperf-interactive |
| Iteration-level scheduling against a 2022 baseline | 36.9× throughput at equal latency, 175B model | A, 2022, peer-reviewed; baseline obsolete | CASE-orca-iteration |
| Chunked prefill, capacity under a latency objective | up to 2.6× (7B, 1 accelerator); up to 2.8× (34B); up to 5.6× (OSDI abstract) or 6.9× (preprint) for a 180B model on 8 accelerators | A, 2024, peer-reviewed; the two large-model multiples are not interchangeable | CASE-sarathi-chunked |
| Chunked prefill, stated cost | marginal increase in time-to-first-token | A, 2024, peer-reviewed | CASE-sarathi-chunked |
| Prefill–decode disaggregation in production, conference version | 115% and 107% more requests on two named accelerator clusters | B, 2024–2025, peer-reviewed, replayed traces with a stand-in model | CASE-mooncake-pd |
| Same work, preprint version | 75% more requests on real workloads; up to 525% throughput in simulated scenarios | C, 2025, preprint; different quantities from the conference figures | CASE-mooncake-pd |
| Phase splitting across machines | up to 1.4× throughput at 20% lower cost | B, 2023–2024, peer-reviewed | CASE-splitwise-phases |
| Paged key-value cache management | 2–4× throughput at equal latency vs 2023 baselines | A, 2023, peer-reviewed | CASE-vllm-paged |
| Cache bytes per token, 70B-class model at 16-bit (80 layers, 8 KV heads, head dim 128) | 2 × 80 × 8 × 128 × 2 = 327,680 bytes = 320 KiB | constructed arithmetic over published architecture parameters | CASE-kv-arithmetic |
| Worked memory-bound concurrency, MERIDIAN example | 30 at the mean sequence length, 14 at the 90th percentile | constructed arithmetic; S18 unmeasured | CASE-kv-arithmetic |
| Local hospital deployment hardware | 1 server, 8 × 80 GB accelerators, >10,000 staff served | C, 2026, Germany, authors' own report | CASE-ukb-radiology |
| On-premises viability threshold (modelled) | ≈50M tokens/month, or strict residency | C, 2025, modelling study, 54 scenarios | CASE-pan-breakeven |
| Token volume ratio, external agentic path vs local, same work | ≈16.9× | C, 2026, single developer, N=1 | CASE-peng-cache |
| Published external limits, structure | three independent per-minute limits (requests, input tokens, output tokens) per model class; token-bucket replenishment; sub-minute enforcement; separate ramp limit; cache reads excluded from the input-token limit | A as published, consulted 2026-12; **D for any performance claim** | CASE-anthropic-ratelimits |
| Published external limits, the governing sentence | limits "represent maximum allowed usage, not guaranteed minimums" | A as published, consulted 2026-12 | CASE-anthropic-ratelimits |
| Provider's own cache illustration | a 2,000,000 input-token-per-minute limit with an 80% cache hit rate admits ≈10,000,000 total input tokens per minute | A as the provider's published arithmetic; **not a measurement** | CASE-anthropic-ratelimits |
| Reserved capacity terms | capacity units quota-bound per region and subscription; per-model latency *target* in tokens/s, not a per-request guarantee; documented retry on refusal; utilisation metric; spillover to on-demand | C, as published, consulted 2026-12, search-index rendering of the primary page | CASE-ptu-capacity |
| Cold start from zero, one node, one quantised mid-sized model | 15 min 45 s pulling weights to local disk; 13 min 35 s streaming from object storage | C, 2026-07, single run per arm, vendor engineering blog | CASE-aks-coldstart |
| Serverless inference, checkpoint loading | 3.6–8.2× faster than two standard loaders (micro-benchmark); 10–200× end-to-end latency reduction in the paper's scenarios — different quantities | B, 2024, peer-reviewed; primary not retrieved | CASE-serverlessllm |
| GA model retirement notice, one provider's policy | ≥60 days; ≥30 days for preview upgrades; emergency retirement reserved | A as published, consulted 2026-12 | CASE-azure-retirement-policy |
| Telemetry convention status | development status, no tagged release as of 2026-12; defines time-to-first-token and time per output chunk as distinct server-side metrics | A as documentation of the specification's status; **D for comparability claims** | CASE-otel-genai |
| Serving-platform failure, provider's own account | ~4 h 20 m, 11 Dec 2024; telemetry deployment overwhelmed the orchestrator control plane; data plane depended on it for name resolution | B, 2024-12, search-index rendering of the primary page | CASE-openai-dec2024 |
| Cloud region impairment | ~14.5 h, 19–20 Oct 2025 | B, 2025-10, operator post-event summary | CASE-aws-use1 |
| Network provider impairment | from 11:20 UTC, ~6 h to full recovery, 18 Nov 2025 | B, 2025-11, operator post-incident account | CASE-cloudflare-1118 |

## Assessment notes

**2.1 Q1 (applied).** The deliverable is discrimination, not measurement. A good
answer names time-to-first-token for the interactive function and completion
time for the batch function, and sets the batch threshold from the window the
output is consumed in rather than from a user's patience. The common failure is
writing one latency threshold for both. Credit any answer that states the
concurrency alongside the threshold; a threshold without a concurrency is not a
service-level objective. Full credit requires a reason for the choice of
product, not only the choice.

**2.2 Q1 (applied).** The mark is in what is reported. A good answer reports
capacity at a fixed latency objective and says explicitly that peak throughput
was not the figure sought. Expect the halved token budget to improve inter-token
latency and worsen time-to-first-token; credit an answer that observes the
direction even where the magnitude is small or noisy, and penalise one that
reports a single throughput number. The strongest answers note that the figure
entering a cost model must be the capacity figure, because that is the one the
organisation can actually sustain.

**2.2 Q3 (judgement drill).** There is no single correct deployment. A good
answer deploys for the batch function and not for the interactive one, and then
confronts the real constraint: doing so requires either separate serving
deployments or per-request control of the scheduling parameter, which many
configurations do not offer. Credit any answer that identifies that
configurability as the binding question rather than treating the trade-off as
free. Penalise answers that average the two functions into one decision.

**2.3 Q1 (applied).** The arithmetic is mechanical and the measurement is not.
A good answer measures the prompt-length distribution before computing
anything, reports concurrency at both percentiles, and uses the 90th-percentile
figure for sizing. On MERIDIAN the expected realisation is that the long tail of
sequence lengths comes from the 2019 attendance-granularity change rather than
from users, so the capacity number is a property of the legacy schema. Credit
explicit statement of the operating headroom assumed, and penalise any answer
that reports a single concurrency figure without saying which percentile it
belongs to.

**2.4 Q1 (applied).** The new content is the refusal and arrival-shape data. A
good answer reports refusals with their reason codes rather than as a single
count, plots arrivals in one-minute buckets, and reaches a conclusion about
shape against mean rate. The intended realisation is that a workload can be
refused while its mean rate sits far inside the published limit. Credit an
answer that notices its own retry behaviour contributed to the refusal count. A
student who reports only latency percentiles has answered the unit 1 question
instead of this one.

**2.4 Q2 (judgement drill).** All three options are defensible and the answer
turns on one measurement: the shape of the arrival process, specifically whether
the burst can be flattened without violating the function's own deadline. A good
answer names that measurement, commits to an option, and prices it — reserved
capacity as a recurring line, a local path as capital plus operations, reshaping
as engineering plus a possible deadline change. Credit recognition that
reshaping is the only option that costs nothing per month. Penalise any answer
that buys reserved capacity on the assumption that it eliminates refusal.

**2.5 Q1 (applied).** The deliverable is the shape of the curve, not three
tables. A good answer shows the tail rising faster than the median as
utilisation rises, states an operating ceiling with a reason, and reports
preemption and refusal counts at each level. Credit an answer whose ceiling
falls below the memory-bound concurrency and says why. The expected error is
measuring only at a comfortable utilisation and extrapolating; a student who
does that should be asked which part of their curve the extrapolation came from.

**2.5 Q2 (judgement drill).** Both a warm floor and accepted degradation are
creditable; scale-to-zero with no mitigation is creditable only if the
acceptance is documented and the authority to accept it is named. A good answer
adds the warm-floor capacity to the local-running line of the cost model rather
than treating it as free, and states what the first users of each busy period
experience. Credit any answer that proposes a small warm model as a degraded
path and connects it to the deterministic floor requirement. Penalise answers
that assume autoscaling removes the problem.

**2.6 Q1 (applied).** The third column is where the marks are. A good answer
separates fields that are obtainable from fields that are reconstructable, and
identifies that queue depth, preemption and batch composition are unavailable
under a managed endpoint at any price, so the two topologies cannot be compared
on those axes. Credit explicit identification of the fields that cannot be
backfilled, and credit any answer that reaches the CARELINE precedent, where
cancellation-by-deletion before 2018 made historical utilisation permanently
unrecoverable.

**2.6 Q2 (discussion).** This is live disagreement and both positions are
creditable. The stronger answers argue from the evidence rather than in
principle: the managed side points to control-plane and configuration failures
that a small organisation cannot staff against, and to a published notice period
it cannot negotiate; the self-hosted side points to engine releases and
kernel-library updates that produced measurable regressions, and to the fact
that a managed change cannot be deferred at all. Credit any answer that names
the evidence that would change its mind — most usefully, a measured on-call and
re-validation cost for a self-hosted stack, which this volume could not locate.
Penalise answers that treat "we control it" as self-evidently lower exposure,
and answers that treat a provider's notice period as a stability guarantee.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-splitwise-phases | P1 | B | Peer-reviewed characterisation of production inference traces from two of a hyperscaler's own inference services, establishing a compute-intensive prompt phase and a memory-intensive generation phase with distinct latency, throughput, memory and power profiles; splitting the phases across machine pools reported up to 1.4× throughput at 20% lower cost | hyperscale cloud provider, production inference services | traces 2023-11; study 2024 | ISCA 2024 | Patel et al., Splitwise, ISCA 2024; arXiv:2311.18677; trace subset released as an Azure public dataset | n/a — structural result, age flagged in body and paired with a 2025 and a 2026 instance. Proceedings page and arxiv.org not retrievable in this session; characterised from the preprint rendering and engineering summaries |
| CASE-mlperf-interactive | M2 (constraint definitions are documentation; any derived throughput figure is modelled relative to another workload) | B for the published constraint definitions as of v5.0; D for any vendor result read as a deployment figure | An audited benchmark suite added an interactive variant of its large-model server scenario, defined by a 450 ms 99th-percentile time-to-first-token limit and a 40 ms per-output-token limit, against 2 s and 200 ms in the original scenario | benchmark consortium and submitting vendors | 2025-04 | 2025-04 | MLCommons MLPerf Inference v5.0 results; NVIDIA developer-blog write-up of the v5.0 submission; HPCwire coverage 2 Apr 2025 | n/a — mlcommons.org and developer.nvidia.com not retrievable in this session; search-index rendering of the primary pages, graded down for anything beyond the constraint definitions |
| CASE-otel-genai | T1 | A as documentation of the specification's status and metric names on a stated date; D for any claim of cross-topology comparability | Vendor-neutral generative-AI telemetry semantic conventions remain at development status with no tagged release, having been moved to a separate repository; the metrics document defines a server-side time-to-first-token metric, a per-output-chunk duration and token-usage measures | open standards body (OpenTelemetry, CNCF) | consulted 2026-12 | 2024–2026 | opentelemetry.io generative-AI semantic-convention pages; open-telemetry/semantic-conventions-genai repository; OpenTelemetry blog Jan 2025 and 2026 | n/a |
| CASE-pd-contention | M2 | C | Modelling study treating large-scale inference as a multiclass many-server queueing network with state-dependent service rates calibrated to measured iteration times; formalises prefill work throttling concurrent decodes, and derives gate-and-route admission and routing policies argued asymptotically optimal in a many-device limit; results from numerical experiments | academic | 2026-02 | arXiv:2602.02987, 3 Feb 2026 | arxiv.org/abs/2602.02987 | n/a — arxiv.org blocked; characterised from search-index renderings of the abstract. Modelled throughout; contains no deployment measurement |
| CASE-orca-iteration | P1 | A | Peer-reviewed serving system introducing iteration-level scheduling and selective batching, reporting 36.9× throughput at equal latency against a 2022 baseline on a 175B model, with models evaluated up to 341B | academic and industry | 2022 | OSDI 2022 | Yu et al., Orca, OSDI 2022 | n/a — structural result; the baseline is obsolete and the margin over current engines is far smaller, stated in body. usenix.org blocked; characterised from an openly mirrored PDF rendering and secondary summaries |
| CASE-sarathi-chunked | P1 | A | Peer-reviewed system introducing chunked prefills and stall-free batching to bound the per-iteration token budget; serving capacity under a latency objective up to 2.6× (7B, one accelerator), 2.8× (34B) and 5.6–6.9× (180B, eight accelerators) against two prior schedulers, at the stated cost of a marginal increase in time-to-first-token | industry research | 2024 | OSDI 2024 | Agrawal et al., Sarathi-Serve, OSDI 2024; arXiv:2403.02310 | n/a — the conference abstract and the preprint report different multiples for the large-model configuration; both recorded, neither reconciled. Primary not retrieved |
| CASE-mooncake-pd | P1 | B | Peer-reviewed (best-paper) cache-centric disaggregated prefill/decode architecture serving a large commercial chatbot, reporting 115% and 107% more requests handled on two named accelerator clusters; the preprint version instead reports 75% more requests on real workloads and up to 525% throughput in simulated scenarios | commercial model provider, China | 2024–2025 | FAST 2025; arXiv:2407.00079, v1 Jun 2024, v4 Sep 2025 | usenix.org/conference/fast25/presentation/qin; arxiv.org/abs/2407.00079 | n/a — experiments replay traces of real workloads against a stand-in model of the same architecture rather than live traffic, and the two versions measure different quantities; both facts stated in body. Primaries not retrieved |
| CASE-pan-breakeven | M2 (re-tiered from P2 in unit 1 under CANON C12a) | C | Cost-benefit analysis across 54 on-premises-versus-API deployment scenarios; break-even 0.3–3 months for small open-weight models, ~2 years medium, ~5 years larger; on-premises mainly viable above ≈50M tokens/month or under strict residency | multi-provider, academic (Carnegie Mellon and co-authors) | 2025 | arXiv:2509.18101, v1 Aug 2025, v3 11 Nov 2025 | arxiv.org/abs/2509.18101 | n/a — reused from the volume ledger; used here for the conditionality of its volume threshold on an assumed achieved throughput |
| CASE-vllm-paged | P1 | A | Peer-reviewed systems measurement: paging key-value cache memory raised serving throughput 2–4× at equal latency against 2023 baselines, identifying memory fragmentation rather than arithmetic as the binding constraint | academic / open-source serving engine | 2023 | SOSP 2023 | Kwon et al., PagedAttention, SOSP 2023 | n/a — age noted in body; structural result. Reused from the volume ledger |
| CASE-kv-arithmetic | P5 (constructed; composited from published model-architecture parameters) | C — supports no empirical claim; it is arithmetic | Cache memory per token computed as 2 × layers × key-value heads × head dimension × bytes per element, worked for a 70B-class model at 16-bit precision to 320 KiB per token, and carried through to a memory-bound concurrency for the MERIDIAN worked example | constructed, this volume | 2026-12 | this chapter | ART-613-02-A; per-token formula and worked values corroborated against two independent engineering references (a vendor capacity-sizing document and a practitioner reference) | n/a — excluded from the case-density count as arithmetic per CANON C12; labelled constructed |
| CASE-vllm-preemption | P2 | C | A 2026 preprint on long-output serving documents the preemption behaviour of a named open-source serving engine — evicting a request and restoring it either by recomputing its prefill or by swapping its blocks over the host interconnect — and the thrashing pathology in which a restored request is preempted again after a few tokens, so work is repeated without progress | academic, named open-source serving engine | 2026-11 | arXiv:2611.20106 | arxiv.org/abs/2611.20106; vLLM engine documentation on cache blocks and preemption | n/a — arxiv.org blocked; mechanism characterised from search-index renderings and the engine's own documentation. The mechanism is the usable part; the paper's proposed method and its figures are not relied on |
| CASE-ukb-radiology | P2 | C | On-premises open-weight LLM service for radiology on a single server with 8 × 80 GB GPUs, isolation-first design, permanent service to >10,000 staff, prospective one-week radiologist pilot reporting latency acceptable for routine text workflows; code published | university hospital, Germany | 2026 | arXiv:2604.22768 | arxiv.org/abs/2604.22768; github.com/ukbonn/ukb-gpt | n/a — reused from the volume ledger; used here for the hardware-to-concurrency aspect rather than the residency aspect |
| CASE-anthropic-ratelimits | T1 | A as documentation of the published terms, consulted 2026-12; D for any performance or capacity claim | Published API rate-limit documentation defines three independent per-minute limits (requests, input tokens, output tokens) per model class at organisation level, enforced by a continuously replenished token bucket, with sub-minute enforcement stated explicitly ("a rate of 60 requests per minute (RPM) might be enforced as 1 request per second"); a separate ramp limit can refuse a request that is inside all three stated limits; cache reads are excluded from the input-token limit; refusals return 429 with a `retry-after` header in most cases; and the page states that the limits "represent maximum allowed usage, not guaranteed minimums" | frontier model provider, published API terms | as published; consulted 2026-12 | consulted 2026-12 | platform.claude.com/docs/en/api/rate-limits | n/a — **primary page retrieved and read directly in this session**, unlike most primaries in this chapter. Quotations reproduce the source's own spelling per CANON C6a |
| CASE-ptu-capacity | T1 | C (downgraded from A under CANON C16: the vendor's primary documentation page was not retrievable in this session) | Published reserved-capacity terms for a managed model endpoint: a provisioned unit is a fixed quantity of model processing capacity, quota-bound per subscription and region; the documentation states a per-model latency *target* expressed in tokens per second rather than a per-request guarantee, gives retry guidance for refusals that still occur (wait the indicated interval), provides a utilisation metric for saturation, and offers spillover to on-demand capacity | hyperscale model provider, published terms | as published; consulted 2026-12 | consulted 2026-12 | learn.microsoft.com, Azure OpenAI / Foundry provisioned-throughput and latency pages | n/a — search-index rendering of the primary page; learn.microsoft.com is outside this session's network allowlist |
| CASE-peng-cache | P2 (instrumented, N=1 — a single-developer case study and must be reported as one) | C | Two 28-day periods on one production monorepo comparing a cached frontier API against quantised on-premises models; the external path consumed ≈16.9× the tokens for the same work (the aspect used here); cost figures in the volume ledger and in unit 1's appendix | single developer, software, Taiwan market parameters | 2026 | arXiv:2607.13080, 13 Jul 2026 | arxiv.org/abs/2607.13080 | n/a — reused from the volume ledger; used here for the admission-budget aspect rather than the cost aspect. Third of a permitted four placements across the volume |
| CASE-bench-conditions | P4 | C (method described) | Vendor engineering guidance stating that published inference latency figures are generally produced under favourable conditions — low concurrency, warm instance, short prompt — and that p99 time-to-first-token can degrade while the median holds | cloud vendor engineering guidance | 2026 | 2026 | DigitalOcean community engineering articles on p50/p99 LLM inference | n/a — reused from the volume ledger |
| CASE-aks-coldstart | P2 | C | Vendor engineering benchmark of cold start from zero for a quantised mid-sized open-weight model on one node with a single 80 GB accelerator in a named region: 15 min 45 s pulling weights from a model hub to local disk against 13 min 35 s streaming them from object storage | hyperscale cloud provider engineering blog | 2026-07 | 13 Jul 2026 | blog.aks.azure.com/2026/07/13/runai-streamer-vllm | n/a — single run per arm, no repetition and no percentiles; the author's own caveat that results vary with model, machine size, region, storage configuration and software versions is reproduced in the body. Tiered P2 rather than P1 for that reason |
| CASE-serverlessllm | P1 | B | Peer-reviewed serverless-inference system locating cold-start cost in checkpoint loading and addressing it by keeping checkpoints across the serving host's memory and solid-state tiers in a load-optimised format; reports 3.6–8.2× faster loading than two standard loaders in micro-benchmarks and 10–200× end-to-end latency reduction in its scenarios | academic | 2024 | OSDI 2024 | Fu et al., ServerlessLLM, OSDI 2024; arXiv:2401.14351 | n/a — the two reported figures measure different quantities and several secondary accounts conflate them; both stated separately in the body. Primary not retrieved (usenix.org and arxiv.org blocked). Age paired with the 2026 instance above |
| CASE-openai-dec2024 | F2 | B | A newly deployed telemetry service's configuration triggered resource-intensive calls to the orchestrator's control plane, overwhelming its API servers; because data-plane services depended on that control plane for name resolution, the overload propagated into serving. The provider's published write-up records the outage running from 15:16 to 19:38 Pacific on 11 Dec 2024 | frontier model provider, global service | 2024-12 | 2024-12 | status.openai.com incident write-up (ctrsv3lwd797); TechCrunch 13 Dec 2024; an independent engineering analysis of the control-plane name-resolution dependency | Provider's own write-up is the primary; the trade report derives from it (one attestation), the independent engineering analysis of the DNS dependency is a second. Not advanced to F3. status.openai.com not retrievable in this session — search-index rendering of the primary page |
| CASE-aws-use1 | F2 | B | Regional impairment ~14.5 h on 19–20 Oct 2025; published root cause a race condition in internal automation managing DNS records for a database's regional endpoints, producing an empty record; the implicated automation was disabled worldwide | hyperscale cloud provider, US region | 2025-10 | 2025-10/11 | aws.amazon.com/message/101925/ | n/a — reused from the volume ledger; used here for the control-plane-failure aspect |
| CASE-cloudflare-1118 | F2 | B | Global network failure from 11:20 UTC on 18 Nov 2025, ~6 h to full recovery; cause a permissions change altering a query's output, producing an oversized configuration file that crashed the module consuming it; several widely used model services unreachable | network and security provider, global | 2025-11 | 2025-11 | blog.cloudflare.com/18-november-2025-outage/ | n/a — reused from the volume ledger; used here for the configuration-path aspect |
| CASE-redhat-regression | P2 | C (vendor engineering account, method described) | A vendor's engineering article describes gating its downstream build of an open-source serving engine by benchmarking it against upstream in continuous integration, and reports finding a throughput regression on a named large open-weight model on named accelerators, traced to an update of a kernel library two dependency levels below the model | enterprise software vendor, AI platform engineering | 2026-09 | 17 Sep 2026 | developers.redhat.com article, 17 Sep 2026, on catching performance and accuracy regressions before deployment | n/a — one vendor account; supports the existence and the mechanism of serving-stack regression, not any rate or frequency |
| CASE-vllm-release-process | P2 | C | Open-source project record for the dominant open-source serving engine: the project published an account of its continuous integration, benchmarking and release process in July 2026, and its own public discussion forum carries a user-filed performance-degradation report comparing two consecutive releases | open-source serving engine and its users | 2026 | 16 Jul 2026 (project post); forum thread 2025–2026 | vllm.ai/blog/2026-07-16-keeping-vllm-production-quality; discuss.vllm.ai thread on performance degradation between two releases | Project post and user forum report are two independent records within one project. A third-party claim of a specific breaking change at one release is Grade D and is excluded rather than cited |
| CASE-azure-retirement-policy | T1 (re-tiered from P4 in unit 1 under CANON C12a) | A as documentation of the vendor's own published terms on a stated date; D for any performance claim | Published policy: ≥60 days' notice before retiring a GA model, ≥30 days before upgrading a preview version, emergency retirement with shortened notice reserved for compliance or security issues, rolling region-by-region without a per-region schedule, fine-tuned models on a separate schedule | hyperscale model provider | as published | consulted 2026-12 | learn.microsoft.com, Azure OpenAI / Foundry model retirements and model lifecycle pages | n/a — reused from the volume ledger; used here for the upgrade-schedule aspect. learn.microsoft.com not retrievable in this session |

## Handback note

**Counts.** Body text 4,595 words across six sections (675, 691, 778, 827, 759,
865); chapter opening 175 words. Twenty-four register entries; CASE-kv-arithmetic
is constructed arithmetic and excluded from the density count, leaving
twenty-three cases: P1 ×6, P2 ×7, P4 ×1, P5 ×1 (excluded), M2 ×3, T1 ×4, F2 ×4.
Seventeen of the twenty-three have a work date of 2025-01 or later; the six
older entries are structural systems results or a 2024 failure account, each
paired in the body with a current instance and flagged. Eight cases are reused
from the volume ledger; every section carries at least two cases; no case
appears in more than two sections. Three artefacts, three different kinds
(calculation model, failure catalogue, test and regression suite), all three
usable as-is.

**Bindings applied.** arXiv 2607.13239 is not cited anywhere. CASE-peng-cache is
reported in the body as a single-developer N=1 case study, and its ≈16.9× token
ratio is used for the admission-budget argument rather than as a cost claim. All
benchmark-derived and modelled figures (CASE-mlperf-interactive,
CASE-pd-contention, CASE-pan-breakeven) are marked as modelled in the body, the
appendix and the register. The two published-terms cases are Grade A or
downgraded-A for the terms on a stated date and Grade D for any performance
claim. Figures sit in appendix A613-02 and the sections are largely figure-free,
following the unit 1 pattern.

**Where CANON met the specification.** Two frictions. (1) The specification
grades this unit's content "Grade A" on the strength of the PagedAttention
result. That grade holds for that one 2023 measurement and for two further
peer-reviewed systems results I added, but not for the unit as a whole: the
admission-control, autoscaling and observability material rests on published
vendor terms (Grade A as terms, D as performance), vendor engineering accounts
(C) and one modelling study (C). I wrote the grades per claim and flag the unit
header as overstated. (2) C12a's new tiers resolved most of unit 1's tier
strain. I used M2 for benchmark- and model-derived figures, T1 for published
terms, and re-tiered two ledger cases accordingly — CASE-pan-breakeven from P2
to M2 and CASE-azure-retirement-policy from P4 to T1. A reviewer should decide
whether re-tiering ledger entries is permitted or whether the original tiers
must stand for consistency; I recorded the change in each row rather than
making it silently.

**Claims I could not support.** No measured on-call, staffing or re-validation
cost for a self-hosted serving stack was located, and section 2.6 therefore
argues the managed-versus-self-hosted question without a cost figure on the
self-hosted side; the search covered vendor engineering blogs, the serving
project's own records, enterprise platform vendors' articles and practitioner
write-ups, and found only process descriptions. I judge this a gap in the public
record rather than in the search, for the same reason unit 1 gives for approver
minutes: it is operationally sensitive and nobody has a commercial reason to
publish it. I also found no independent measurement of p99 degradation against
utilisation on a managed endpoint — the quantity section 2.5 most needs — and
say so in the body. Cold-start evidence is thin in a different way: the usable
2026 figure is a single run per arm on a vendor's own blog, and the peer-reviewed
work beside it is 2024 and measures a different quantity. That is a gap in the
search as much as in the record; a reviewer with access to operator write-ups
should look again.

**Anything wrong or unteachable in the unit.** The unit as specified lists
"batching, paged attention, throughput against latency" and omits the two things
that most often decide feasibility in practice: key-value cache memory as the
capacity constraint, which is computable before procurement and is the fastest
way to eliminate a candidate, and admission control, which is where an external
topology's published ceiling meets a workload's arrival shape. I made both
first-class sections. I would add memory-bound concurrency to the laboratory
programme's first exercise as a predicted figure to be checked against
measurement, which would also give the quantisation study (unit 3) a capacity
axis alongside its accuracy axis.

**Blocked hosts.** arxiv.org, www.usenix.org, learn.microsoft.com,
developer.nvidia.com, status.openai.com and mlcommons.org all failed to resolve
in this session. One primary was retrieved and read directly
(platform.claude.com rate-limit documentation) and is marked as such in the
register; every other primary is characterised from search-index renderings and
marked accordingly, with grades reduced where the row's weight depended on the
primary.
