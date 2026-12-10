# Chapter 3 — Quantisation

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 3 of 12 · **Learning outcomes addressed:** LO3; LO2 in part
> **Status:** draft, 2026-12-10

Unit 1 priced the topology options and unit 2 found the constraint that binds
first inside the serving box: key-value cache memory rather than arithmetic.
Quantisation is the lever that moves those numbers furthest, and the one most
often pulled on the strength of a published table. This chapter separates the
three decisions the single word conceals — the precision of the weights, of the
activations and of the key-value cache — and shows that they buy different
things at different costs. It then does the arithmetic that is honest, because
memory saving is calculable, and separates it from the throughput claim, which
is not. The remainder is about behavioural cost: where quantisation damage
appears, why an aggregate benchmark score is close to the worst available
instrument for finding it, and what measurement licenses a quantised
deployment. At the end the reader can size a quantised configuration from
arithmetic, state what a published recovery figure does and does not license,
and specify the measurement that would settle the question on their own task.

## 3.1 Three decisions inside one word: weights, activations and the cache

```yaml
id: SIE613-03-01
title: Three decisions inside one word - weights, activations and the cache
reading_minutes: 8
with_questions: 12
prerequisites: [SIE613-02-03]
cases: [CASE-vllm-quantdocs (T1), CASE-fp-nondeterminism (P1), CASE-aks-coldstart (P2)]
artefact: ART-613-03-B
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

A quantised deployment is one in which some of the numbers inside the model are
stored, and sometimes multiplied, in fewer bits than the model was trained in.
The word covers three separable decisions, and an engineer who treats them as
one will mis-attribute both the saving and the damage.

The dominant open-source serving engine's own documentation supplies the
vocabulary that keeps them apart. It distinguishes a **method** — the
implementation that loads a quantised checkpoint — from a **scheme**, defined
there as "the numeric format of one tensor: its data format, its scale format,
and what shares a scale", from a **kernel**, "the code that runs a layer for a
given weight and activation scheme" [A as documentation of the project's own
terms, consulted 2026-12]. Schemes are written `W<n>A<m>`, n bits of weight and
m bits of activation, and the documentation states the consequence without
hedging: "Weight-only schemes save memory; the matrix multiply still runs in
16-bit unless activations are quantized too." The quotation keeps the source's
spelling.

So the first decision is the precision of the **weights**. It is static, fixed
at build time, and it governs whether the model fits at all, how long it takes
to load, and how many bytes each decode iteration must read. Unit 2's cold-start
measurement is a weight-bytes measurement: a quantised mid-sized open-weight
model on one accelerator took a quarter of an hour to reach readiness, by either
of the two paths tested [C, 2026-07, one node, single run per arm]. Halving the
weight bytes moves that clock and the scale-from-zero exposure with it.

The second is the precision of the **activations** — the values flowing between
layers, which are not known until a request arrives and must therefore be
scaled dynamically or against scales fixed by calibration. Activations are the
decision that buys arithmetic. Until they are quantised too, the low-precision
tensor cores are not doing the multiply, whatever the weights are stored as.

The third is the precision of the **key-value cache**, configured separately in
the serving engine and executed in the attention kernel rather than in the
linear layers. It buys concurrency and context length, which unit 2 established
as the capacity constraint. It can be chosen independently of the weights, and
usually should be: the three decisions have different failure surfaces and
different calibration requirements.

Separating them matters because the stack will sometimes make the choice
instead. The same documentation records that when the kernels for a requested
activation scheme are unavailable on the device, the engine by default keeps the
quantised weights and runs activations in 16 bits, so a W8A8 checkpoint runs as
W8A16 and a W4A4 checkpoint as W4A16. The documentation is explicit that this
"costs no accuracy, but it is not the scheme the checkpoint was calibrated and
benchmarked with", that it is logged once as a warning, and that a strict-mode
environment variable exists to forbid it [A as documentation, consulted
2026-12]. A deployment can therefore be running a scheme nobody chose, with the
memory saving intact and the arithmetic saving silently gone, on the evidence of
one log line printed at start-up.

Numerical precision was also a variable before anyone decided to quantise.
A controlled study carried in the failure-taxonomy volume found that reasoning
models under greedy decoding in 16-bit swung by up to nine accuracy points, and
by thousands of response tokens, with nothing changed but the number of
accelerators, their type and the evaluation batch size; the cause was traced to
floating-point non-associativity at limited precision, and the proposed
mitigation keeps 16-bit weights while accumulating in 32 bits [A, 2025,
controlled, peer-reviewed]. Two consequences follow for this unit. A
quantisation comparison that does not hold hardware and batch configuration
fixed is measuring at least two things at once. And the baseline against which
recovery is reported is itself a distribution, not a point.

The working rule for the rest of the chapter: a configuration is named by
weight scheme, activation scheme, cache dtype, scale granularity, calibration
set and kernel. "Quantised" is not a configuration. On CARELINE, the
appointment-reminder drafting function and the clinician-facing encounter
summary can sit on the same node, the same weights and the same month, and
differ in every one of the remaining five fields.

### Questions

1. **(applied)** On MERIDIAN, take the attendance-history summarisation function
   and write its full configuration tuple as defined above, with one line per
   field saying where the value comes from and whether you can read it from a
   running service. Mark every field you cannot currently observe.
2. **(diagnostic)** `print: drop` — A team deploys a W8A8 checkpoint on an
   accelerator generation with no 8-bit activation kernel, and reports that
   memory fell as predicted while tokens per second did not move. Which of the
   three decisions did they actually make? One sentence.
3. **(judgement drill)** A clinical summarisation function on CARELINE needs
   either 4-bit weights or an 8-bit cache to fit its concurrency target on
   existing hardware, and there is budget to validate only one of the two
   changes this quarter. State which you would take first, the property of the
   function that decides it, and what you would tell the records owner you have
   not tested.

## 3.2 Formats, scales and calibration: what distinguishes one scheme from another

```yaml
id: SIE613-03-02
title: Formats, scales and calibration - what distinguishes one scheme from another
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-03-01]
cases: [CASE-vllm-quantdocs (T1), CASE-llmcompressor-record (T1), CASE-llamacpp-quanttable (P2), CASE-gemma-qat (P4), CASE-apple-qat (P4), CASE-calib-language (P1)]
artefact: ART-613-03-A
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

Format names are the least informative part of a quantisation decision. Three
properties behind the name decide what a scheme costs: the element format, the
scale, and what shares a scale.

The element format is a bit layout. The serving engine's documentation sets out
the notation it uses: `E`*x*`M`*y* is a float with x exponent and y mantissa
bits, so E4M3 is the common 8-bit float and E2M1 the common 4-bit one, while
E8M0 is an unsigned 8-bit exponent — a power of two — used as a block scale
rather than as a value [A as documentation, consulted 2026-12]. Integer formats
of the same width carry no exponent and distribute their resolution evenly,
which is why 8-bit integer and 8-bit float schemes with identical bit budgets
behave differently on tensors with outliers.

The scale is where the quality is won or lost at a fixed bit width. A single
scale for a whole tensor must cover that tensor's largest outlier, and every
small value in it is then represented with the resolution left over. A scale per
output channel, per group of a fixed number of elements, or per attention head
has to cover only its own neighbourhood. The documentation also separates
**static** scales, stored in the checkpoint or computed once at load, from
**dynamic** scales, recomputed from the tensor on every forward pass; weights
use static scales, activations may use either. For the key-value cache the
engine offers per-tensor and per-attention-head scales, and notes that
per-head scales require the calibration pathway of the companion compression
library and one particular attention backend [A as documentation, consulted
2026-12]. Microscaling formats industrialise the idea: a narrow element format
with a small shared block exponent, which is why 4-bit floating-point schemes
of this family are now shipped where flat 4-bit integer schemes were not.

The third distinction is whether the scheme needs calibration, training, or
neither. Weight-only post-training schemes — the GPTQ and AWQ families — pass a
sample of data through the model to estimate weight updates and scales. The
companion library's own recommended 4-bit recipe uses 512 samples of a general
instruction dataset truncated to 2,048 tokens, alongside the instruction that
"It's best to use calibration data that closely matches your deployment data"
[A as documentation, consulted 2026-12]. Both halves of that matter: the default
recipe is calibrated on short general chat, and a deployment whose real prompts
run to five figures of tokens over legacy records is not calibrated by it.
Weight-and-activation schemes add a step for the activation distribution, of
which SmoothQuant is the familiar example; the same library lists GPTQ, AWQ and
SmoothQuant together with 8-bit, 4-bit and microscaling schemes and with
attention and cache quantisation [A as documentation of the project's published
capability, consulted 2026-12, vendor-affiliated].

Mixed precision inside one checkpoint is now normal rather than exotic, and the
pattern is informative. Published 4-bit checkpoints of large
mixture-of-experts models quantise the expert and dense projection layers while
keeping the router, the embeddings and the output head at their original
precision, stated by the publisher as being done "to maintain accuracy
recovery"; average bit widths per parameter of roughly 4.2 and 4.5 are reported
for two such checkpoints [A as documentation of the published checkpoints,
consulted 2026-12, vendor-affiliated; D for the recovery claim]. The
widely used file-format toolchain exposes the same judgement as options: the
output tensor and the token embeddings take their own types, multimodal
encoders are conventionally kept at 8-bit or 16-bit because their output feeds
everything downstream, and requantising an already-quantised file carries the
project's own warning that it "can severely reduce quality" [C, project
documentation, consulted 2026-12]. The teaching point is that no serious
low-bit deployment quantises a model uniformly, so a bit width quoted without
its exclusions is not a specification.

Training-aware approaches sit outside most deployment teams' reach and still
matter to their reasoning. One vendor reports applying quantisation-aware
training for about 5,000 steps using the unquantised checkpoint's own
probabilities as targets, and a 54% reduction in the perplexity *increase* at
4-bit, measured with the open-source toolchain above [C, 2025, vendor,
method partly disclosed]. Another compressed a roughly 3-billion-parameter
on-device model to 2 bits per weight with quantisation-aware training, and its
server model to 3.56 bits per weight by a different method [C, 2025, vendor
technical report]. Neither figure transfers to a team that does not own the
training run. They explain why some published low-bit models behave better than
anything a calibration pass will produce, which is a reason to prefer a
publisher's own low-bit release over a local requantisation, not a reason to
expect the same recovery locally.

Calibration data is itself a design variable with measurable consequences. A
2026 study reports that post-training quantisation is conventionally calibrated
on small English-only sets, that a multilingual calibration set lowered
perplexity only modestly on an 8-billion-parameter model at 4-bit, that the
largest per-language gains came from matching the calibration language to the
evaluation language, and that some language-and-quantiser combinations
degraded, which the authors trace to differences in activation ranges across
languages [C, 2026, preprint accepted to a conference, primary not retrieved].

### Questions

1. **(applied)** On LEDGERWORKS, assemble a calibration set for a 4-bit
   weight-only quantisation of the journal-line coding function: state the
   sampling frame, the number of samples, the sequence-length distribution you
   are matching, and how you will keep the three accounts whose names
   contradict their posting behaviour in the set rather than out of it.
2. **(evidence drill)** A model publisher's card states "4-bit" and reports an
   average recovery figure. Write the three questions that must be answered
   before that figure means anything for your deployment, and name the grade
   you would assign the figure while they remain unanswered.
3. **(discussion)** Deployment teams cannot run quantisation-aware training,
   and publishers who can do not release the training data or the recipe. The
   field disagrees about whether this makes a publisher's own low-bit release
   more trustworthy than a locally calibrated one or less auditable. Set out
   the argument on each side and state what evidence would settle it.

## 3.3 The arithmetic that is honest: memory now, throughput only when measured

```yaml
id: SIE613-03-03
title: The arithmetic that is honest - memory now, throughput only when measured
reading_minutes: 8
with_questions: 12
prerequisites: [SIE613-03-01, SIE613-02-03]
cases: [CASE-kv-arithmetic (P5), CASE-llamacpp-quanttable (P2), CASE-fp8kv-validation (P1), CASE-llmcompressor-record (T1), CASE-vllm-paged (P1)]
artefact: ART-613-03-A
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

Two quantities in a serving deployment are linear in bytes per element, and both
can be computed before anything is deployed. Weight bytes are the parameter
count multiplied by bytes per parameter, less the tensors deliberately left at
higher precision. Cache bytes per token are, from the serving capacity model
(unit 2), twice the product of layers, key-value heads, head dimension and bytes
per cache element. Halving either term halves its contribution. That is the
entire calculable saving, and it is the only part of a quantisation claim an
engineer may assert without measuring.

Worked on the MERIDIAN function of unit 2 — a 70-billion-parameter-class model
on two 80-gibibyte accelerators, serving a measured 90th-percentile sequence
length of 14,000 tokens — the arithmetic decides the topology question that unit
1 left open. At 16-bit weights the model consumes essentially the whole memory
budget and leaves no cache: the configuration is not slow, it is impossible.
At 8-bit weights with a 16-bit cache the node carries about fifteen concurrent
requests at that sequence length. Quantising the cache to 8 bits doubles that.
Moving the weights to 4 bits as well is what clears the forty-concurrent
requirement that eliminated this node in unit 1. The full table is in
`## Appendix A613-03`; the shape is the lesson. Cache precision is the stronger
lever as sequence length grows, because cache bytes scale with tokens while
weight bytes do not, and the two levers are therefore not substitutes
[constructed arithmetic over published architecture parameters; labelled
constructed, supports no empirical claim].

Published compression ratios corroborate the arithmetic at the scales where it
matters most. An 816-billion-parameter mixture-of-experts checkpoint published
at an average of about 4.2 bits per parameter is roughly 74% smaller than its
16-bit form, and a second at about 4.5 bits per parameter roughly 72% smaller
[A as documentation of the published checkpoints, consulted 2026-12]. The
file-format toolchain's own documentation gives the same arithmetic for a dense
family: a 70-billion-parameter model at a common 4-bit mixture occupies about
15% of its 16-bit footprint, and a 405-billion-parameter model about 15% of its
own [C, project documentation, consulted 2026-12].

Throughput is where the arithmetic stops. Unit 2 established that decode is
bounded by memory bandwidth and prefill by arithmetic, and quantisation
therefore does not move them together. The same project documentation publishes
a ladder of quantisation types for an 8-billion-parameter model with measured
prompt-processing and generation rates, and the pattern contradicts the
intuition that less precision is faster everywhere: the 16-bit build has the
highest prompt-processing rate and the lowest generation rate of the entire
ladder, while a common 4-bit mixture gives roughly two and a half times the
generation rate and gives up about a tenth of prompt processing [C, 2026, project documentation, hardware and
repetition count not stated]. A weight-only scheme buys decode and pays a little
for prefill, which is the opposite of what a single tokens-per-second headline
suggests.

Cache quantisation has the same conditional character, and a 2026 validation
campaign on a single accelerator measured it directly. On an 8-billion-parameter
dense model, 8-bit cache reduced the slope of inter-token latency against input
length to 54% of the 16-bit slope with only a small fixed intercept penalty, so
the context length at which the quantised cache becomes the faster option fell
to roughly seven thousand tokens. On a hybrid model whose sliding-window
attention layers have bounded cache, the same flag initially produced 96% of the
baseline slope and a break-even beyond seven hundred thousand tokens — no
benefit at any context length a deployment will see — until kernel work and a
flag that leaves those layers at 16 bits were added [B, 2026-04, single
accelerator, method published, vendor-affiliated authors]. The engineering
content is that cache quantisation pays in proportion to how much of the cache
is unbounded, which is a property of the model's attention architecture and not
of the format.

Two cautions carry into the cost model (unit 4). First, the saving becomes
concurrency only if the allocator can use it; the peer-reviewed result that
established cache memory as the constraint identified fragmentation rather than
arithmetic as what bound throughput in practice [A, 2023, peer-reviewed;
structural, and paired here with the 2026 measurement above]. Second, the
throughput figure must be measured on the kernel actually selected, because of
the silent activation fallback of section 3.1. The discipline is the one the
serving capacity model already imposes: a line is tagged measured or assumed,
and an assumed throughput may not be carried into a cost argument. A quantisation
proposal that states a memory saving as a calculation and a throughput gain as a
measurement is defensible. One that states both as calculations is not.

### Questions

1. **(applied)** On CARELINE, size the encounter-summary function at four
   configurations — 8-bit and 4-bit weights, each with a 16-bit and an 8-bit
   cache — using the serving capacity model and your own measured
   sequence-length distribution. Report memory-bound concurrency for each, and
   mark every line that is arithmetic and every line that would need
   measurement.
2. **(case extension)** Take the hybrid-model result above and change one
   variable: the function's prompts are 2,000 tokens rather than long-context.
   State what happens to the case for cache quantisation, and what you would now
   expect the break-even context length to tell you.
3. **(evidence drill)** A vendor blog reports that quantising a model "doubled
   throughput". Name the two things that claim must separate before it can be
   graded, and write the sentence you would put in a decision record if the
   vendor does not separate them.

## 3.4 Where the damage is: the tail, not the mean

```yaml
id: SIE613-03-04
title: Where the damage is - the tail, not the mean
reading_minutes: 9
with_questions: 13
prerequisites: [SIE613-03-03]
cases: [CASE-fp8kv-validation (P1), CASE-flips (P1), CASE-longctx-quant (P1), CASE-niah-cliff (P1), CASE-rareword-gguf (P1), CASE-longtail-counter (P1)]
artefact: ART-613-03-A
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

The 2026 cache-quantisation validation campaign introduced in section 3.3 is
the clearest available teaching case, because it published both the reassuring
figures and the catastrophic one, from the same configuration. On decode-heavy
reasoning benchmarks, 8-bit cache and attention quantisation changed aggregate
accuracy by at most one to two points, with the lowest single-benchmark
recovery at 97%. On long-context retrieval, aggregate area under the
accuracy-against-length curve recovered 93% to 98% depending on model and
backend, and on one model supporting million-token inputs it recovered fully.
On a 128,000-token needle-in-a-haystack task, the same feature on the same
accelerator generation produced **13% against a 91% 16-bit baseline** [B,
2026-04, single accelerator, method published, vendor-affiliated authors].

The two results are not in tension and that is the point. The cause was not the
cache format. It was imprecise accumulation inside the accelerator's 8-bit
tensor cores once the contraction dimension of the attention product passed
roughly a hundred thousand — a hardware-level behaviour the authors tie to a
published account from a large training run — and a two-level accumulation
strategy restored the figure to 89% at the cost of prefill speed on large head
dimensions. Three transferable conclusions follow. The damage appeared only
beyond a context length no aggregate benchmark in the campaign reached. It lived
in a kernel rather than in a format, so the same flag on the same model is a
different experiment after a release. And the authors ran every accuracy
evaluation with uncalibrated per-tensor scales, stating this as a deliberate
worst case and a lower bound — which is the reporting convention this chapter
recommends, because it is the configuration a deployment gets by default.

The same campaign supplies the detection lesson. On one model with a
non-standard attention backend, the aggregate score fell only modestly and the
error bands overlapped, but the shift was negative in every length bucket; the
authors call it "systematic rather than random" and recommend calibration when a
persistent downward shift appears on a real workload rather than isolated noisy
buckets. The instrument that found it was the sign pattern across buckets, not
the aggregate, and no significance test on the aggregate would have fired.

Equal aggregate scores can also conceal wholesale behavioural change. A
peer-reviewed 2024 study defines a **flip** as an answer that changes between
correct and incorrect in either direction between the baseline and the
compressed model, and reports that compression schemes which preserve aggregate
accuracy still flip a substantial minority of answers — up to 13.6% in its
tests — with the divergence between baseline and quantised token distributions
tracking the flip rate closely. The authors' conclusion is that accuracy and
perplexity are necessary and not sufficient for evaluating a compressed model
[B for the method and the definition; C for the figures, primary not retrieved].
For a system of record this is the whole argument against aggregate scores:
a net-zero change in accuracy on a coding function means a set of journal lines
now coded correctly and a different set now coded wrongly, and reconciliation
cares which items moved.

Averages and worst cases also diverge by an order of magnitude within a single
study. A 2025 evaluation across five quantisation methods, five models and
around ten thousand long-context test items found 8-bit methods nearly lossless
on average, 4-bit methods losing between roughly two and seven points on
average, and one 4-bit method losing as much as 59 points on one task for one
model [C, 2025, preprint, primary not retrieved]. The average is the figure that
circulates. Related work reports that cache quantisation moves where
long-context retrieval fails rather than lowering accuracy uniformly: in one
2026 account the usable context length under strict grading fell by half, and
the authors recommend reporting the position of that cliff against a
full-precision baseline rather than a mean over a context sweep [C, 2026,
conference listing, search-index rendering of the primary].

Whether damage concentrates on rare content specifically is genuinely
unsettled, and the honest treatment is to teach the disagreement. A 2026
preprint on aggressively quantised small models reports that definitions of
common words were unchanged at a 3-bit rung while definitions of rare words fell
by 47.3%, and that the loss begins earlier in the quantisation ladder for
smaller models [C, 2026, preprint, primary not retrieved]. A 2025 preprint
testing 3-bit and 4-bit weight-only methods found a *milder* impact on
long-tail examples on two corpora [C, 2025, preprint, primary not retrieved].
The two are not straightforwardly comparable: "tail" means token frequency in
one and item popularity in the other, and neither is sequence length. No study
located in this search settles the general question. What survives is narrower
and sufficient: tails differ, each is measurable on a real task, and an
aggregate score is evidence about none of them.

### Questions

1. **(applied)** Take the LEDGERWORKS journal-line coding evaluation set and
   bucket it by sequence length and by account, then compute the flip rate
   between a 16-bit baseline and an 8-bit candidate rather than the net accuracy
   change. Report the buckets in which flips exceed the aggregate change.
2. **(case extension)** The 91%-to-13% regression above was found at 128,000
   tokens. Change one variable: the deployment's 99th-percentile prompt is 16,000
   tokens. State what the campaign's evidence does and does not tell you about
   your risk, and what single test you would run before accepting the figure.
3. **(evidence drill)** A summary reports "average accuracy loss of 2.7% at
   4-bit". Given the study above, state what the reader cannot conclude from
   that sentence, and rewrite it as a sentence that would pass this programme's
   grading rules.
4. **(diagnostic)** `print: drop` — A quantised candidate scores within noise of
   the baseline on an aggregate metric, but its score is lower in every one of
   eight length buckets. Is this noise or a systematic shift, and which
   observation decides it? Two sentences.

## 3.5 Populations, formats and the behaviours that are not accuracy

```yaml
id: SIE613-03-05
title: Populations, formats and the behaviours that are not accuracy
reading_minutes: 8
with_questions: 12
prerequisites: [SIE613-03-04]
cases: [CASE-multiling-quant (P1), CASE-mt-quant (P1), CASE-longctx-quant (P1), CASE-quant-bias (P1), CASE-jsonschemabench (P1), CASE-calib-language (P1)]
artefact: ART-613-03-C
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

Quantisation damage is distributed unevenly across the populations a system of
record serves, and the instrument most teams use cannot see it. A 2024 study
across four multilingual models from 8 to 103 billion parameters and up to 23
languages combined automatic benchmarks, an automated judge and human
evaluation. Its central finding is methodological: harmful effects are apparent
to human evaluators that the automatic metrics severely underestimate. The
example the authors give is a 1.7% average drop across automatic tasks in
Japanese against a 16.0% drop reported by human evaluators on realistic prompts.
They also report that non-Latin-script languages were worst affected, that
harder tasks degraded faster, and — in the direction that guards against
over-reading — that quantisation sometimes helped, with one 35-billion-parameter
model gaining on average at 8-bit [C, 2024, conflicted: the authors' employer
publishes the models tested; primary not retrieved]. The study predates this
volume's currency window and is paired here with two later instances.

The later instances agree on direction. A 2025 machine-translation study across
55 languages reports that 4-bit quantisation often preserves quality for
high-resource languages and large models while low-resource and typologically
diverse languages degrade significantly, with the effect worse at 2-bit and
worse for models under roughly ten billion parameters [C, 2025, preprint,
primary not retrieved]. The 2025 long-context study cited in section 3.4 reports
that under quantisation the drop in non-English work can be several times the
drop in English [C, 2025, preprint, primary not retrieved]. And the calibration
study of section 3.2 locates one mechanism rather than merely the effect:
activation ranges differ across languages, so a scheme calibrated on English
text is fitted to the wrong distribution for everything else [C, 2026, preprint
accepted to a conference]. For this programme the consequence is concrete. The
Arabic and code-switched evaluation set a student builds in the measurement
volume (SIE 605, unit 9) is the instrument that decides a quantisation question
for a bilingual deployment, and an English-only recovery figure is not evidence
about it.

The second uneven distribution is across behaviours that are not accuracy at
all. A 2026 study of three instruction-tuned models at five precision levels,
over roughly twelve thousand bias-benchmark items with five seeds, reports that
perplexity rose by under half a percentage point at 8-bit and under three points
at 4-bit, while a few per cent of previously unbiased items acquired
stereotypical responses at 4-bit and several times that proportion did so at
3-bit, and the models' willingness to answer "unknown" fell by roughly a sixth
(values in the appendix) [C, 2026, preprint, controlled with seeds, primary not retrieved;
the method would support a higher grade if the primary were readable]. The
accuracy-adjacent part of that result is the abstention collapse. A model's
refusal to answer is the cheapest input a deterministic validator has, and in
this study it was the behaviour that moved most while the aggregate metric moved
least.

Structured-output conformance is the case where the honest answer is that the
evidence does not exist. No peer-reviewed measurement of schema-conformance loss
across quantisation levels was located; the search covered the structured-output
benchmark literature, serving-project documentation, model-publisher release
notes and practitioner reports. Two supportable statements remain. First,
constrained decoding guarantees that an output parses against a schema and does
not guarantee that the call is correct; benchmark work on structured generation
makes the distinction explicitly and a 2026 benchmark states that schema
compliance alone is an insufficient measure of structured-output quality [C,
2025–2026, benchmark literature, primaries not retrieved]. Second, and
following from it, a conformance rate measured under constrained decoding cannot
detect quantisation damage, because the damage moves into the argument values
the schema does not constrain — it is masked by construction. One small
single-author measurement reporting a specific failure mode, numbers emitted as
strings where the schema requires a number, was located on a low-authority
publishing platform with no primary behind it; it is excluded, and the exclusion
is recorded here rather than the finding.

None of this is a new failure mode. Mapped onto the failure taxonomy ordered by
effect on the record (SIE 605, unit 2), quantisation changes the *rates* of
failures already in the taxonomy and leaves the ordering alone: the rare-word
result is unsupported content, the schema and truncation exposure is instruction
breach, the multilingual results are population-dependent degradation, and the
abstention collapse is a corrupted gate. That mapping is what makes a
quantisation study specifiable: the buckets to measure are the taxonomy's
categories, measured on the deployment's own corpus, rather than whatever a
benchmark suite happens to contain.

### Questions

1. **(applied)** On MERIDIAN, construct the bucket plan for a quantisation study
   of the guardian-contact summarisation function: name the buckets you would
   report separately, the minimum item count per bucket, and which two buckets
   you expect to be thinnest given the sandbox's known defects.
2. **(judgement drill)** A bilingual deployment must choose between a 4-bit
   configuration that meets its concurrency target and a 8-bit configuration
   that needs a second node the budget does not have. The English-language
   evaluation shows no difference; the Arabic set has not been built yet. State
   what you would do, what you would commit to in writing, and what you would
   refuse to claim.
3. **(evidence drill)** Grade the following and name what is missing: "we tested
   the quantised model on our evaluation set and schema conformance stayed at
   100%, so the quantisation is safe for the structured-output function".

## 3.6 The measurement that licenses the deployment, and who published the one you are reading

```yaml
id: SIE613-03-06
title: The measurement that licenses the deployment, and who published the one you are reading
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-03-04, SIE613-03-05]
cases: [CASE-kurtic-bf16 (P1), CASE-nvfp4-vendor (P4), CASE-ukb-openweights (P1), CASE-redhat-regression (P2), CASE-vllm-release-process (P2)]
artefact: ART-613-03-B
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

The defensible position this unit teaches is narrow and unpopular: a quantised
deployment requires its own measurement on its own task, and a published
recovery figure is not a substitute for it. A perplexity delta is a statement
about a corpus someone else chose. A benchmark recovery percentage is a
statement about an instrument someone else built, under a configuration someone
else ran. Both are modelled relative to the reader's deployment, not measured
in it, and must be written as such.

That holds even for the best evidence in the area. The study most often cited
for the view that 8-bit formats are near-lossless and 4-bit weight-only schemes
recover most of their accuracy ran, by its own account, more than half a million
evaluations across one model family and three format classes, and was published
at a peer-reviewed venue. Its authors are employed by the company that publishes
the quantised checkpoints, maintains the compression library used to produce
them and ships a commercial distribution of the serving engine that runs them
[C, 2024–2025, peer-reviewed venue, conflicted; primary not retrieved —
`arxiv.org` and `aclanthology.org` are both unreachable in this session]. The
conflict is structural and is recorded as such rather than as a reason to
discard the work: the finding is corroborated in direction by independent
studies in section 3.4. What cannot be done is quote its recovery percentages as
measurements of anything else. This programme's specification quotes three such
percentages, and they could not be verified against the primary in this session;
they appear in `## Appendix A613-03` attributed as specification-sourced and
unverified. A student should treat an unverifiable recovery percentage as the
normal case rather than the exception.

At the other end of the evidence scale, an accelerator vendor's documentation
claims under 1% accuracy loss for its own 4-bit cache format against 16-bit and
8-bit baselines, including on a long-context retrieval benchmark. The page was
not retrievable here, the method is not disclosed in the retrievable rendering,
and the claim concerns the vendor's own format on the vendor's own hardware
[D; usable as grading material and for nothing else].

What a defensible claim looks like is already in this volume. A peer-reviewed
hospital study found open-weight models competitive with a closed frontier model
for extracting findings from radiology reports, and a much smaller tuned model
closing the gap after training on more than three thousand of the
organisation's own structured reports [B, 2024–2025, university hospital
radiology, Germany]. The transferable element is not the result but the design:
the organisation's own task, its own corpus, a stated baseline, and a comparison
run by the party that would bear the consequence.

A quantisation measurement is also valid for a version tuple rather than for a
format, which makes re-validation part of the design and not an afterthought.
The 91%-to-13% regression of section 3.4 was a kernel defect, invisible in the
format name and fixed in a kernel release. A vendor engineering account records
gating a downstream serving build against upstream in continuous integration and
finding a throughput regression on a large open-weight model traced to a
library update two dependency levels below the model [C, 2026-09, one vendor
account]. The serving project's own records carry both a published
benchmarking and release process and a user-filed report of performance
degradation between two consecutive releases [C, 2026, project post and project
forum]. The serving-change regression gate (unit 2) therefore applies to every
quantisation change, and its quality gate is the part that matters here: a
latency or capacity improvement reported without an accuracy measurement is a
failed gate rather than a passed one.

The measurement itself has six requirements, which the artefacts below
operationalise. It runs on the student's own evaluation set from the measurement
volume (SIE 605, unit 3), not on a public benchmark. It holds the hardware, the
batch configuration and the seeds fixed, because section 3.1 showed those move
the baseline on their own. It reports by bucket — sequence length to beyond the
real 99th percentile, language, output schema, and the taxonomy's failure
categories — and never by aggregate alone. It reports paired disagreement
between baseline and candidate, not only net score. It records the full
configuration tuple and the date. And it states, in the sentence that goes into
the decision record, exactly what was not tested.

This is what the oral challenge in this volume's assessment examines. A student
who answers that 8-bit is safe because recovery is around 99% has already failed
it; the figure is someone else's, on someone else's task, from a date that may
precede two kernel releases. The answer that survives is of the form: this
configuration, on this function, at these sequence lengths, in these languages,
on this stack, measured on this date, cost this much in the buckets the record
cares about, and these buckets were not measured.

### Questions

1. **(applied)** Write the quantisation measurement plan for one CARELINE
   function using ART-613-03-C, then run the first two steps and report what you
   could not fix or observe. The deliverable is the plan plus the list of
   unobservables.
2. **(judgement drill)** A model publisher releases a 4-bit checkpoint of the
   model you run, with a recovery table that is better than anything your own
   calibration run achieves. Your evaluation set shows a 3% loss on one bucket
   that matters. State your decision, the evidence you would put to the records
   owner, and the condition under which you would reverse it.
3. **(evidence drill)** You are given a quantisation recovery figure, its
   venue, its authors' affiliation and its date. Write the grade, the
   annotation, and the one sentence of hedging the grade requires.
4. **(discussion)** Almost all published quantisation measurement comes from
   parties that sell either the hardware, the checkpoints or the serving stack.
   The field disagrees about whether this makes the literature unusable, merely
   conflicted, or better than nothing because no one else has the accelerators.
   Argue the position you would defend, and state what institution would have to
   fund to change the answer.

## Artefacts

### ART-613-03-A — Quantisation acceptance rubric

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer accountable for the serving deployment; criteria 7
to 9 are co-owned by the owner of the evaluation set, and criterion 10 by the
records owner for the affected system of record ·
**Usable as-is:** yes ·
**Feeds:** the topology elimination table (unit 1) row 5; the topology cost
model (unit 1) and the total-cost model with sensitivity analysis (unit 4); the
serving-change regression gate (unit 2); ART-613-03-B; the individual
quantisation measurement report; the studio topology decision record (unit 12).

The rubric scores a *proposal to deploy a quantised configuration*, not a
model. It is deliberately asymmetric: criteria 1, 3, 7 and 11 are gates, and a
zero on any of them fails the proposal whatever the total.

**Blank form.** Score each criterion 0 (absent), 1 (asserted), 2 (evidenced) or
3 (measured on this task). Gate criteria are marked **G**.

| # | Criterion | 0 | 2 | 3 |
|---|---|---|---|---|
| 1 **G** | Configuration named in full: weight scheme, activation scheme, cache dtype and skipped layers, scale granularity, calibration set, engine and kernel versions | "quantised" | most fields | every field, read from the running service |
| 2 | Memory saving derived by arithmetic from architecture parameters | quoted from a vendor | derived, unchecked | derived and reconciled against measured allocation |
| 3 **G** | Throughput claim separated into prefill and decode and marked measured or assumed | one tokens-per-second figure | separated, assumed | separated, measured on the selected kernel |
| 4 | Activation-scheme fallback checked (is the deployed scheme the benchmarked scheme?) | not considered | log inspected | strict mode enabled or fallback explicitly accepted in writing |
| 5 | Calibration data matched to deployment data in domain, language and length | library default | partially matched | drawn from the deployment's own corpus |
| 6 | Baseline held fixed: same hardware, batch configuration and seeds | not stated | stated | stated and variance across seeds reported |
| 7 **G** | Results reported by bucket, including sequence lengths beyond the real 99th percentile | aggregate only | some buckets | all taxonomy buckets plus the long tail |
| 8 | Paired disagreement reported (flips), not only net score | not reported | reported | reported per bucket with the items listed |
| 9 | Population coverage: the deployment's real language mix and its non-English sets | English only | one other language | the programme's bilingual set |
| 10 | Record-facing behaviours measured: abstention rate, schema conformance separated from argument correctness, truncation | not measured | one of three | all three, against the failure taxonomy |
| 11 **G** | Evidence provenance: every external figure graded, dated and marked for conflict | ungraded figures | graded | graded, with the deployment's own measurement as the operative evidence |
| 12 | Falsification condition and review date stated | absent | stated | stated with the owner and the trigger that would re-run the study |

**Scoring.** Gates first. Then total the twelve criteria: 30 and above with no
gate at 0 is an accept; 20 to 29 is a conditional accept naming the criteria to
be raised before the next review; below 20 is a reject.

**Worked example — CARELINE, encounter-summary drafting, 4-bit weights with an
8-bit cache**

Scored at the point the proposal arrived: 1 = 2 (kernel version absent); 2 = 3;
3 = 1 (a single tokens-per-second figure from a vendor page); 4 = 0; 5 = 1
(library default calibration on general chat at 2,048 tokens, against a corpus
whose 90th-percentile prompt is far longer); 6 = 2; 7 = 1 (aggregate plus two
length buckets); 8 = 0; 9 = 0; 10 = 1 (schema conformance only, measured under
constrained decoding and therefore uninformative); 11 = 2; 12 = 0. Total 13,
with gates 3 and 7 at or near zero.

Verdict recorded: reject, with the three cheapest remediations named — enable
strict scheme checking, rebuild the calibration set from the clinic's own
encounter notes, and re-report by length bucket with flips. The proposal
returned four weeks later at 27 and was conditionally accepted for the
overnight batch function only, with the clinician-facing path left at 8-bit
weights pending the Arabic set.

**When not to use this.** Not for choosing between models; it scores a precision
change against a fixed model and will reward a well-evidenced bad choice. Not
for an external topology, where criteria 1 to 6 are unobservable and the
provider's model version may change without notice — use the admission-control
analysis and the deprecation lines of unit 1 instead. Not as a substitute for
the serving-change regression gate (unit 2): that gate decides whether the
change may ship, this rubric decides whether the evidence behind it is worth
reading.

### ART-613-03-B — Quantisation decision record (specimen)

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer who signs the deployment; countersigned by the
records owner where the function writes to or proposes against a system of
record ·
**Usable as-is:** yes ·
**Feeds:** the topology decision record (unit 1); the total-cost model (unit 4);
the telemetry and monitoring plan (unit 11); the studio presentation (unit 12);
the individual quantisation measurement report.

A one-page record, filled before deployment and re-opened on review. Its
purpose is to make the claim falsifiable and dated, so that the oral challenge
can change one assumption and watch the record answer.

**Blank form**

```
QUANTISATION DECISION RECORD                       version: ___  date: ______
Function and system of record: ______________  Authority cell: ____________
Decision: ___________________________________  Review by: ______________

1 CONFIGURATION
  weights: ______  activations: ______  cache dtype: ______ skipped layers: ___
  scale granularity (w / a / kv): ______  static or dynamic: ______
  calibration set: ______ (source, n, length distribution, languages)
  engine version: ______  kernel / backend: ______  hardware: ______
  tensors left at original precision: ______

2 WHAT IS CALCULATED (arithmetic; assert)
  weight bytes: ______  cache bytes per token: ______
  memory-bound concurrency at measured p90 sequence length: ______

3 WHAT IS MEASURED (this task, this stack, this date)
  evaluation set and version: ______  baseline: ______  seeds: ______
  by bucket: length ___ | language ___ | schema ___ | abstention ___
  paired disagreement (flips): ______
  worst bucket and its size: ______

4 WHAT IS BORROWED (external evidence)
  figure | source | date | grade | conflict | what it does NOT license

5 WHAT WAS NOT TESTED
  ______________________________________________________________

6 FALSIFICATION
  this decision is wrong if: ______________________________________
  trigger to re-run: ______ (model version, engine version, kernel library,
  corpus drift, sequence-length distribution shift)
  owner: ______
```

**Worked example — LEDGERWORKS, suggested coding of journal lines (P-propose)**

Decision: 8-bit weights, 8-bit cache, sliding-window layers excluded, deployed
for the overnight batch; the interactive path stays at 16-bit weights.
Calculated: concurrency rises from fourteen to thirty at the measured
90th-percentile sequence length, which removes the second node from the cost
model. Measured: aggregate coding accuracy within noise over five seeds; flips
at 4.1% of items, concentrated in two buckets — month-end entries whose prompts
retrieve prior-period lines, and the three accounts whose names describe a
purpose different from their posting behaviour. Borrowed: one published
recovery figure, Grade C, conflicted, recorded as licensing nothing beyond the
expectation that 8-bit is the safer rung. Not tested: Arabic-language
descriptions, the schema-conformance path under constrained decoding, and
sequence lengths above 20,000 tokens. Falsification: the decision is wrong if
flips in the month-end bucket exceed 5% at the next quarter close, which is
also the review trigger.

**When not to use this.** Not for a managed external endpoint, where the
provider sets the precision and does not disclose it; the honest record there
says so and moves the risk to the deprecation and version-change lines of unit
1. Not as a substitute for the measurement itself — an empty section 3 with a
full section 4 is the failure mode this template exists to make visible.

### ART-613-03-C — Pre-measurement fixity checklist

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** whoever runs the quantisation study; the corpus items are
co-owned by the evaluation-set owner ·
**Usable as-is:** yes, on any deployment that can serve a baseline and a
candidate side by side ·
**Feeds:** ART-613-03-A criteria 1 to 6; ART-613-03-B section 1; the
serving-change regression gate (unit 2); the laboratory quantisation study.

Everything below must be fixed or explicitly recorded as unfixable *before* the
first comparison run. An unfixed item does not invalidate the study; an
unrecorded one does, because the difference it causes will be attributed to
precision.

```
[ ] 1  Accelerator count, type and interconnect identical across arms
[ ] 2  Batch configuration and maximum concurrency identical across arms
[ ] 3  Seeds fixed and recorded; at least three runs per arm
[ ] 4  Sampling parameters identical and recorded (and stated as the
       deployment's, not the benchmark's, defaults)
[ ] 5  Engine, kernel library and attention backend versions pinned and recorded
[ ] 6  Requested scheme confirmed as the executed scheme (strict mode on, or
       the start-up warning read)
[ ] 7  Cache dtype and any skipped layers recorded per layer type
[ ] 8  Scale granularity and calibration status recorded; uncalibrated runs
       labelled as the worst case they are
[ ] 9  Evaluation corpus version pinned; buckets defined before any result is seen
[ ] 10 Sequence-length buckets extend beyond the deployment's measured 99th
       percentile
[ ] 11 Language buckets include the deployment's real mix
[ ] 12 Grading rule written down before the run (strict or lenient, and why)
[ ] 13 Per-item outputs retained, so flips can be computed after the fact
[ ] 14 Baseline run on the same day as the candidate
```

**Worked example — MERIDIAN, attendance-history summarisation**

Items 1 to 5, 7, 9, 10 and 13 fixed. Item 6 found the study's first result
before any accuracy was measured: the start-up log showed the requested 8-bit
activation scheme running with 16-bit activations because the available kernel
did not support it on the installed accelerator generation, so the "W8A8"
arm was a W8A16 arm and its throughput figure would have been attributed to the
wrong cause. Item 8 recorded the cache scales as uncalibrated. Item 11 could
not be satisfied — the bilingual set for this function did not yet exist — and
was recorded as unfixable, which is why the decision record's "not tested" line
names it. Item 12 mattered more than expected: under lenient grading the
candidate matched the baseline at every length bucket, and under strict grading
it fell at the two longest, which are the buckets produced by the 2019
attendance-granularity change.

**When not to use this.** Not for a production A/B comparison on live traffic,
where items 1, 2 and 14 cannot be held and the correct instrument is the
regression gate with a recorded trace. Not for comparing two published
checkpoints from different publishers, where almost nothing in the list is
under the reader's control and the honest output is a grading exercise rather
than a measurement.

## Appendix A613-03 — dated figures (perishable-12m, review by 2027-12)

Every figure the body refers to, with its grade, its date and its case key.
Modelled, benchmark-derived and specification-sourced rows are marked; none may
be reported as a measurement of any deployment. Replace this appendix annually.
The argument in the sections does not depend on the values.

| Figure | Value | Grade / date | Case key |
|---|---|---|---|
| Cache bytes per token, 70B-class model at 16-bit (80 layers, 8 KV heads, head dim 128) | 2 × 80 × 8 × 128 × 2 = 327,680 bytes = 320 KiB | constructed arithmetic over published architecture parameters | CASE-kv-arithmetic |
| Same, per device at tensor-parallel degree 2 | 160 KiB (16-bit cache); 80 KiB (8-bit); 40 KiB (4-bit) | constructed arithmetic | CASE-kv-arithmetic |
| Weight footprint, 70B-class model | ≈130.4 GiB (16-bit); ≈65.2 GiB (8-bit); ≈32.6 GiB (4-bit) | constructed arithmetic | CASE-kv-arithmetic |
| Cache budget per device, 79 GiB usable less 6 workspace and 8 headroom | 65 GiB, less weights per device | constructed arithmetic | CASE-kv-arithmetic |
| Memory-bound concurrency, MERIDIAN example at the measured 90th-percentile sequence length of 14,000 tokens | 16-bit weights: configuration does not fit; 8-bit weights + 16-bit cache: 15; 8-bit + 8-bit: 30; 4-bit + 8-bit: 45; 4-bit + 4-bit: 91 | constructed arithmetic; completion time unmeasured, so no throughput follows | CASE-kv-arithmetic |
| Quantisation ladder, 8B dense model, bits per weight and file size | IQ1_S 2.00 bpw / 1.87 GiB; Q4_K_M 4.89 bpw / 4.58 GiB; Q8_0 8.50 bpw / 7.95 GiB; F16 16.00 bpw / 14.96 GiB | C, 2026, project documentation, hardware not stated | CASE-llamacpp-quanttable |
| Same ladder, prompt processing @512 and generation @128 | F16 923.5 / 29.2 tokens/s; Q8_0 865.1 / 50.9; Q4_K_M 821.8 / 71.9; IQ1_S 858.9 / 79.7 | C, 2026, project documentation; repetitions and hardware not stated | CASE-llamacpp-quanttable |
| Model size at a common 4-bit mixture against 16-bit | 8B: 4.9 GB against 32.1 GB; 70B: 43.1 against 280.9; 405B: 249.1 against 1,625.1 | C, 2026, project documentation | CASE-llamacpp-quanttable |
| Published mixed-precision MoE checkpoints | ≈1,644 GB → ≈428 GB (≈74% smaller, ≈4.2 bits/parameter); ≈1,507 GB → ≈415 GB (≈72%, ≈4.5 bits/parameter) | A as documentation of the published checkpoints, consulted 2026-12; **D for the accompanying recovery claim** | CASE-llmcompressor-record |
| Tensors held at original precision in those checkpoints | router, embeddings, output head, multi-token-prediction layers | A as documentation, consulted 2026-12 | CASE-llmcompressor-record |
| Default 4-bit calibration recipe | 512 samples of a general instruction dataset, truncated to 2,048 tokens | A as documentation, consulted 2026-12 | CASE-vllm-quantdocs |
| Default uncalibrated cache quantisation | all scales set to 1.0 | A as documentation, consulted 2026-12 | CASE-vllm-quantdocs |
| Activation-scheme fallback | W8A8 runs as W8A16, W4A4 as W4A16, when no kernel supports the requested activation scheme; logged once; strict mode available | A as documentation, consulted 2026-12 | CASE-vllm-quantdocs |
| 8-bit cache, inter-token latency slope, 8B dense model, one accelerator | 4.37e-05 → 2.37e-05 ms/token (54% of 16-bit); intercept 6.44 → 6.58 ms; break-even ≈7,010 tokens, against 24,889 before the kernel work | B, 2026-04, single accelerator, method published, vendor-affiliated | CASE-fp8kv-validation |
| Same, hybrid model with sliding-window layers | slope 96% of 16-bit and break-even 741,565 tokens before the work; 80% full 8-bit and 71% with sliding-window layers skipped, after | B, 2026-04 | CASE-fp8kv-validation |
| Needle-in-a-haystack at 128k, before and after the accumulation fix | 91% (16-bit) → 13% (8-bit) → 89% (8-bit, two-level accumulation) | B, 2026-04, uncalibrated per-tensor scales | CASE-fp8kv-validation |
| Aggregate recovery in the same campaign | reasoning benchmarks within 1–2 points, lowest single-benchmark recovery 97%; long-context AUC 97–98% at 128k, 94–98% at 256k, full at 1M; 93–96% on a different backend | B, 2026-04 | CASE-fp8kv-validation |
| Prefill cost of the fix at head dimension 256 | time-to-first-token ≈1.6× at long contexts | B, 2026-04 | CASE-fp8kv-validation |
| The campaign's own abandonment threshold | calibrate or avoid where uncalibrated accuracy falls below 95% on your workload | B as the authors' stated rule, 2026-04; **not a threshold for any other deployment** | CASE-fp8kv-validation |
| Flips between baseline and compressed model at matched aggregate accuracy | up to 13.6%; divergence between token distributions tracks the flip rate | B for the method and definition, 2024, peer-reviewed; C for the figures, primary not retrieved | CASE-flips |
| Long-context evaluation, average accuracy loss by method | 8-bit float 0.2%; 8-bit integer (GPTQ) 0.8%; 4-bit AWQ 1.8%; 4-bit GPTQ 2.7%; 4-bit NF4 6.9% | C, 2025, preprint, ≈9.7K items, 5 models, primary not retrieved | CASE-longctx-quant |
| Same study, worst case | up to 59 points lost on one task for one 70B model at 4-bit NF4 | C, 2025, preprint | CASE-longctx-quant |
| Same study, non-English | drop up to ≈5× the English drop | C, 2025, preprint | CASE-longctx-quant |
| Cache quantisation and the retrieval cliff | usable context under strict grading halved, 64K → 32K | C, 2026, conference listing, search-index rendering | CASE-niah-cliff |
| Rare-word definitions, aggressively quantised small models | common words unchanged at the 3-bit rung; rare-word definitions −47.3% | C, 2026, preprint, primary not retrieved | CASE-rareword-gguf |
| Counter-evidence on long-tail items | milder impact on long-tail examples at 3-bit and 4-bit weight-only | C, 2025, preprint, primary not retrieved | CASE-longtail-counter |
| Multilingual, automatic against human evaluation | Japanese: −1.7% automatic, −16.0% human; one 35B model +1.3% at 8-bit | C, 2024, conflicted, primary not retrieved | CASE-multiling-quant |
| Machine translation across 55 languages | 4-bit broadly preserves high-resource quality; significant degradation for low-resource and typologically diverse languages, worse at 2-bit and below ≈10B parameters | C, 2025, preprint, primary not retrieved | CASE-mt-quant |
| Alignment behaviour under compression | perplexity +<0.5% at 8-bit and +<3% at 4-bit, while 2.5–5.6% of previously unbiased items acquire stereotyped responses at 4-bit and 6–21% at 3-bit; abstention ("unknown") −17.4% | C, 2026, preprint, controlled, 12,148 items, 3 models, 5 seeds, primary not retrieved | CASE-quant-bias |
| Calibration language | English-only 14.88 against multilingual 14.64 perplexity, 8B model at 4-bit AWQ; largest gains when calibration language matches evaluation language | C, 2026, preprint accepted to a conference, primary not retrieved | CASE-calib-language |
| Quantisation-aware training, vendor report | ≈5,000 steps against the unquantised checkpoint's probabilities; 54% reduction in the perplexity increase at 4-bit | C, 2025, vendor, method partly disclosed | CASE-gemma-qat |
| On-device quantisation-aware training, vendor report | ≈3B-parameter model at 2 bits per weight; the same vendor's server model at 3.56 bits per weight by a different method | C, 2025, vendor technical report | CASE-apple-qat |
| Accuracy-recovery figures quoted in this programme's specification | 8-bit average recovery 99.75%; 4-bit weight-only average 99.36%, worst case 96.88%; "FP8 essentially lossless" | **specification-sourced and unverified**: `arxiv.org` and `aclanthology.org` unreachable in this session; search-index renderings support the qualitative claims and the 1–3% 8-bit integer degradation only. Treat as C at best | CASE-kurtic-bf16 |
| Accelerator vendor's 4-bit cache claim | "under 1% accuracy loss" against 16-bit and 8-bit baselines including a 64K retrieval benchmark | **D**, vendor's own format on its own hardware, page not retrieved; grading material only | CASE-nvfp4-vendor |
| Cold start, one node, quantised mid-sized open-weight model | 15 min 45 s pulling weights to local disk; 13 min 35 s streaming from object storage | C, 2026-07, single run per arm, vendor engineering blog | CASE-aks-coldstart |
| 16-bit numerical non-determinism before any quantisation | up to 9 accuracy points and ≈9,000 response tokens swing from accelerator count, type and evaluation batch size | A, 2025, controlled, peer-reviewed | CASE-fp-nondeterminism |

## Assessment notes

**3.1 Q1 (applied).** A good answer treats the tuple as an observability
exercise, not a documentation exercise. It reads weight and activation schemes
and cache dtype from the running service rather than from the checkpoint card,
and marks scale granularity, calibration provenance and the selected kernel as
the fields most often unobservable from outside. Credit the student who
discovers that the configuration they believed they had deployed differs from
the one running, and the student who records a field as unobservable rather than
guessing it.

**3.1 Q3 (judgement drill).** There is no clean answer; the discriminating
property is sequence length. Cache precision is the stronger lever where prompts
are long, weight precision where they are short or where the model does not
otherwise fit. A strong answer names the measured sequence-length distribution
as the deciding input, picks one change, and writes the untested-risk sentence
to the records owner in the language of the failure taxonomy rather than in the
language of accuracy. Weak answers choose on bit width alone.

**3.2 Q1 (applied).** Look for a sampling frame drawn from the deployment's own
corpus, a stated length distribution matched to the real one rather than to the
library default, and deliberate inclusion of the sandbox's known-defective
accounts. The best answers notice that a calibration set which excludes the hard
cases produces a model fitted to the easy ones, and state how they will keep
calibration and evaluation sets disjoint.

**3.2 Q3 (discussion).** Genuine disagreement. The publisher-release side rests
on training-aware methods being unavailable locally and on the publisher's
greater calibration budget; the local-calibration side rests on auditability,
on calibration-data fit to the deployment's own distribution, and on the
publisher's conflict of interest. A good answer states what would settle it —
an independent re-measurement of both on the same task with published method —
and does not pretend the question is closed.

**3.3 Q1 (applied).** The deliverable is the separation, not the numbers. Every
memory line should be arithmetic and asserted; every completion-time or
tokens-per-second line should be marked unmeasured and therefore barred from the
cost model. Credit answers that identify the configuration which first clears
the concurrency requirement and then refuse to call it feasible until throughput
is measured on the kernel actually selected.

**3.4 Q1 (applied).** The point of the exercise is that flips can exceed the net
change by a wide margin. A good answer reports the flip rate per bucket, lists
the items that moved in each direction, and states what reconciliation would
have to do about the newly-wrong items. An answer that reports only an aggregate
flip rate has understood half of it.

**3.5 Q1 (applied).** Expect buckets for sequence length beyond the 99th
percentile, for language, for output schema, and for the failure-taxonomy
categories, with a minimum item count per bucket stated and justified. The
strongest answers name the two thinnest buckets as the ones produced by the
sandbox's own defects — the pre-2019 attendance granularity and the contradictory
guardian relationships — and propose how to populate them rather than dropping
them.

**3.5 Q2 (judgement drill).** The constraint is real and the evidence is absent,
so the answer must be a decision plus a written limitation. Credit students who
deploy the cheaper configuration only for the function's English-language path,
commit to the bilingual set with a date, and refuse in writing to claim
equivalence for Arabic-language work. Penalise both the answer that claims
safety from the English result and the answer that refuses to decide.

**3.6 Q1 (applied).** The list of unobservables is the assessable output. Look
for strict scheme checking actually enabled, grading rules written before the
run, per-item outputs retained, and an honest record of which checklist items
could not be fixed and what will be attributed to precision as a result.

**3.6 Q2 (judgement drill).** The discriminating question is what the affected
bucket does to the record. A 3% loss on a bucket that feeds a validator with
rejection authority is different from a 3% loss on a bucket that reaches a human
queue. Good answers put the bucket, not the aggregate, to the records owner,
and state a reversal condition that someone other than the author could observe.

**3.6 Q4 (discussion).** A real and unresolved problem. Strong answers
distinguish the three evidence types this chapter uses — a vendor's own
measurement with a published method, an academic preprint that could not be
read, and documentation of defaults — and note that the independent studies in
this chapter mostly measure models the authors did not build but on hardware
somebody sold them. Credit specific institutional answers: a funded independent
evaluation facility, a benchmark consortium's audited quantisation track, or a
requirement that regulated deployments publish their own recovery measurements.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain / notes |
|---|---|---|---|---|---|---|---|---|
| CASE-fp8kv-validation | P1 (measured validation campaign across four models and two accelerator generations; method published) | B for the measurements; conflicted | Validation of 8-bit cache and attention quantisation in the dominant open-source serving engine. Found and fixed a long-context accuracy regression (128k needle-in-a-haystack 91% at 16-bit → 13% at 8-bit → 89% after a two-level accumulation fix), traced to imprecise accumulation in the accelerator's 8-bit tensor cores at large contraction dimensions; inter-token-latency slope reduced to 54% of 16-bit with break-even near 7,010 tokens, against 741,565 tokens for a hybrid model before kernel work and a sliding-window skip flag; aggregate recovery 94–98% of long-context AUC and within 1–2 points on reasoning benchmarks; all accuracy runs deliberately uncalibrated per-tensor as a stated lower bound; one model on a non-standard attention backend showed a modest but systematic downward shift across every length bucket | open-source serving project; authors at a hyperscale cloud provider and at the vendor that ships the commercial serving distribution and the compression library | 2026-04 | 22 Apr 2026 | Project blog post, "The State of FP8 KV-Cache and Attention Quantization in vLLM" | **Primary read directly in this session** via raw file hosting of the project's blog repository; `vllm.ai` itself does not resolve here. Conflicted: the authors' employers sell the stack under test. Two placements (3.3, 3.4) |
| CASE-vllm-quantdocs | T1 | A as documentation of the project's own terms, defaults and fallbacks on a stated date; D for any performance or accuracy claim | The serving engine's quantisation documentation: method, scheme and kernel defined and distinguished; `W<n>A<m>` notation; the ruling that weight-only schemes save memory while the multiply stays 16-bit unless activations are quantised; element formats (E4M3, E2M1, E8M0) and scale formats; static against dynamic scales; per-tensor and per-attention-head cache scales; the uncalibrated cache default of scale 1.0; per-layer-type cache skipping; the recommended 4-bit calibration recipe of 512 samples truncated to 2,048 tokens with the instruction to match deployment data; and the default activation-scheme fallback (W8A8 → W8A16, W4A4 → W4A16) logged once, with a strict mode to forbid it | open-source serving engine (vLLM) | consulted 2026-12 | main branch, 2026-12 | `raw.githubusercontent.com/vllm-project/vllm/main/docs/features/quantization/{README,formats,quantized_kvcache,llm_compressor/int4}.md` | **Primaries read directly in this session** (CANON C16a route). Treated as one case under C12d: one project's documentation, four pages. Two placements (3.1, 3.2) |
| CASE-llmcompressor-record | T1 | A as documentation of the library's published capability and checkpoints on a stated date; D for the accuracy-recovery claims made alongside them | The compression library's own record: GPTQ, AWQ and SmoothQuant; a quantisation-aware distillation modifier; 8-bit, 4-bit, microscaling and mixed-precision schemes; attention and cache quantisation. Published mixed-precision mixture-of-experts checkpoints at ≈4.2 and ≈4.5 bits per parameter, ≈74% and ≈72% smaller than their 16-bit forms, with the router, embeddings, output head and multi-token-prediction layers held at original precision, stated as being done to maintain accuracy recovery | vendor-maintained open-source project (Red Hat AI) | consulted 2026-12 | 2026 | `raw.githubusercontent.com/vllm-project/llm-compressor/main/README.md` | **Primary read directly in this session.** Conflicted: the publisher sells the serving distribution and the checkpoints. Two placements (3.2, 3.3) |
| CASE-llamacpp-quanttable | P2 | C | The local-inference project's quantisation tool documentation: a ladder of ~24 types from ≈2.0 to 8.5 bits per weight with file sizes and measured prompt-processing and generation rates (with standard deviations) for an 8-billion-parameter model; model-size table at 8B, 70B and 405B; perplexity and Kullback–Leibler divergence named as the project's own accuracy instruments, to be minimised with a suitable importance matrix; per-tensor type overrides for output and embedding tensors; the warning that requantising an already-quantised file "can severely reduce quality" | open-source local-inference project | 2026 | consulted 2026-12 | `raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/quantize/README.md` | **Primary read directly in this session.** Tiered P2 rather than P1: the document states no hardware, no repetition count and no perplexity values for the ladder. Two placements (3.2, 3.3) |
| CASE-kurtic-bf16 | P1 (controlled benchmark measurement across formats; not a deployment) | C (peer-reviewed venue, but primary not retrieved, and conflicted) | More than 500,000 evaluations across one open-weight model family comparing 8-bit float, 8-bit integer and 4-bit weight-only schemes. Retrievable findings: 8-bit float effectively lossless across scales; 8-bit integer degradation of roughly 1–3%; 4-bit weight-only more competitive than expected, rivalling 8-bit; 4-bit weight-only preferred for synchronous low-concurrency serving and 8-bit weight-and-activation for continuous batching | Red Hat AI (formerly Neural Magic) and IST Austria | 2024 | arXiv:2411.02355, Nov 2024; ACL 2025, 2025.acl-long.1304 | Search-index renderings of the abstract and the venue listing | Conflicted: the authors' employer publishes the quantised checkpoints, maintains the compression library and ships a commercial serving distribution. **The three accuracy-recovery percentages carried in this programme's specification could not be verified**: `arxiv.org` and `aclanthology.org` are both unreachable in this session. One placement (3.6) |
| CASE-flips | P1 (controlled benchmark measurement) | B for the method and the definition; C for the figures (primary not retrieved) | Defined a "flip" as an answer changing between correct and incorrect in either direction between baseline and compressed model, and showed that schemes preserving aggregate accuracy still flip a substantial minority of answers — up to 13.6% reported — with the divergence between baseline and quantised token distributions tracking the flip rate closely; concluded that accuracy and perplexity are necessary but not sufficient for evaluating compressed models | Microsoft Research | 2024 | NeurIPS 2024; arXiv:2407.09141 | Search-index renderings of the publisher's research page, the preprint and the conference listing | Age noted: a 2024 structural result about evaluation instruments, paired in the body with 2025 and 2026 measurements. One placement (3.4) |
| CASE-multiling-quant | P1 (controlled measurement combining automatic benchmarks, an automated judge and human evaluation) | C (conflicted; primary not retrieved) | Four multilingual models from 8 to 103 billion parameters across up to 23 languages: harmful effects apparent in human evaluation that automatic metrics severely underestimate (Japanese −1.7% automatic against −16.0% human on realistic prompts); non-Latin-script languages worst affected; harder tasks degrade faster; and quantisation occasionally beneficial (+1.3% average for a 35B model at 8-bit) | Cohere and Cohere For AI | 2024 | Findings of EMNLP 2024; arXiv:2407.03211 | Search-index renderings of the venue listing and the preprint | Conflicted: the models tested are the authors' employer's. Predates the 24-month window; paired with two later instances in the body. One placement (3.5) |
| CASE-longctx-quant | P1 (controlled benchmark measurement) | C (preprint; primary not retrieved) | Five quantisation methods across five models on roughly 9,700 long-context test items: average loss 0.2% (8-bit float), 0.8% (8-bit integer GPTQ), 1.8% (4-bit AWQ), 2.7% (4-bit GPTQ) and 6.9% (4-bit NF4), with a worst case of up to 59 points on one task for one 70B model, and non-English degradation up to roughly five times the English degradation | academic | 2025 | arXiv:2505.20276 | Search-index renderings of the preprint and a mirror | Two placements (3.4 for the average-against-worst-case lesson; 3.5 for the non-English aspect) |
| CASE-niah-cliff | P1 (controlled benchmark measurement) | C (conference listing only; search-index rendering) | Cache quantisation reported to move the long-context retrieval cliff rather than to lower accuracy uniformly: usable context under strict grading halved from 64K to 32K on one model family, with the recommendation that the cliff be reported against a full-precision baseline rather than a mean over a context sweep | academic | 2026 | NeurIPS 2026 listing | Search-index rendering of the conference listing; `neurips.cc` does not resolve here | Identified by title and listing; the paper itself was not read, and the figures are carried at the grade that implies. One placement (3.4) |
| CASE-rareword-gguf | P1 (controlled benchmark measurement) | C (preprint; primary not retrieved) | Aggressively quantised small models: definitions of common words unchanged at a 3-bit rung while rare-word definitions fell 47.3%, with definitional loss beginning earlier in the quantisation ladder for smaller models | academic | 2026 | arXiv:2610.04403 | Search-index rendering of the preprint | One placement (3.4). Carried alongside its counter-evidence rather than on its own |
| CASE-longtail-counter | P1 (controlled benchmark measurement) | C (preprint; primary not retrieved) | Weight-only 3-bit and 4-bit methods found to have a *milder* impact on long-tail examples on two corpora — the opposite direction to the rare-word finding | academic | 2025 | arXiv:2506.12044 | Search-index rendering of the preprint | Cited to teach the disagreement. The two studies define "tail" differently (token frequency against item popularity) and are not reconciled; no study located settles the general question. One placement (3.4) |
| CASE-quant-bias | P1 (controlled; five seeds, five precision levels) | C (preprint; primary not retrieved; the published method would support a higher grade if the primary were readable) | Three instruction-tuned models over roughly 12,100 bias-benchmark items: perplexity rose under 0.5% at 8-bit and under 3% at 4-bit, while 2.5–5.6% of previously unbiased items acquired stereotyped responses at 4-bit, rising to 6–21% at 3-bit, and willingness to answer "unknown" fell 17.4%; authors conclude that aggregate metrics systematically miss fairness-critical degradation | academic | 2026 | arXiv:2605.15208 | Search-index renderings of the preprint and a mirror | Used in the body for the abstention collapse, which is the record-facing part. One placement (3.5) |
| CASE-jsonschemabench | P1 (benchmark construction and evaluation) | C (primaries not retrieved) | Structured-output benchmark work establishing that constrained decoding guarantees schema compliance given a schema, and that schema compliance alone is an insufficient measure of structured-output quality; a 2026 benchmark restates the point | academic | 2025–2026 | arXiv:2501.10868; a 2026 structured-output benchmark | Search-index renderings | Used only for the validity distinction. **No measurement of schema-conformance loss across quantisation levels was located**; the honest-absence sentence in 3.5 states what the search covered. A single-author measurement on a low-authority publishing platform was located and excluded. One placement (3.5) |
| CASE-calib-language | P1 (controlled measurement) | C (preprint accepted to a conference; primary not retrieved) | Post-training quantisation conventionally calibrated on small English-only sets; a multilingual calibration set lowered perplexity modestly on an 8-billion-parameter model at 4-bit (14.88 → 14.64), with the largest per-language gains when the calibration language matched the evaluation language, and some language-and-quantiser combinations degrading, traced to differences in activation ranges across languages | academic | 2026 | EACL 2026; arXiv:2601.18306 | Search-index rendering of the preprint | Two placements (3.2 as a calibration design variable; 3.5 as the mechanism behind population-dependent degradation) |
| CASE-mt-quant | P1 (controlled benchmark measurement) | C (preprint; primary not retrieved) | Machine translation across 55 languages: 4-bit quantisation often preserves quality for high-resource languages and large models, while low-resource and typologically diverse languages degrade significantly, with the effect worse at 2-bit and for models below roughly 10 billion parameters | academic | 2025 | arXiv:2508.20893 | Search-index rendering of the preprint and a mirror | One placement (3.5) |
| CASE-gemma-qat | P4 | C (vendor, method partly disclosed) | Vendor quantisation-aware-training release: about 5,000 steps using the unquantised checkpoint's own probabilities as targets, reported as a 54% reduction in the perplexity increase at 4-bit, measured with an open-source toolchain; a later release applies targeted 2-bit quantisation to generation layers while keeping core layers at higher precision | hyperscale model vendor | 2025–2026 | 2025–2026 | Vendor developer blog; host not retrievable in this session | Supports the existence and the shape of the method, not any transferable recovery figure. One placement (3.2) |
| CASE-apple-qat | P4 | C (vendor technical report, method disclosed) | A roughly 3-billion-parameter on-device model compressed to 2 bits per weight with quantisation-aware training, with a balanced 2-bit value set reported as training more smoothly than an unbalanced one; the same vendor's server model compressed to 3.56 bits per weight by a different method | device vendor | 2025 | 2025 technical report (arXiv:2507.13575) | Search-index rendering of the report | This volume's unit 8 will want this case; one of four permitted placements used here. One placement (3.2) |
| CASE-nvfp4-vendor | P4 | D | Accelerator vendor claim of under 1% accuracy loss for its own 4-bit cache format against 16-bit and 8-bit baselines, including a 64K retrieval benchmark, and roughly half the cache footprint of 8-bit | accelerator vendor | 2026 | 2026 | `developer.nvidia.com`; not retrievable in this session | **Supports nothing.** Used in 3.6 as grading material and in an evidence drill. One placement |
| CASE-fp-nondeterminism | P1 | A | Controlled study of reasoning models under greedy decoding in bfloat16: accuracy swings up to 9 points and response-length swings up to about 9,000 tokens attributable to accelerator count, accelerator type and evaluation batch size; cause traced to floating-point non-associativity at limited precision; proposed mitigation retains 16-bit weights and computes in 32-bit | academic consortium | 2025 | NeurIPS 2025; arXiv:2506.09501 | **Carried from the SIE 605 volume ledger** (failure-taxonomy volume), where the table-level figures were recorded as garbled in retrieval and only abstract-level figures used | First placement in this volume. Used for the baseline-stability point, not for any quantisation claim. One placement (3.1) |
| CASE-ukb-openweights | P1 | B | Peer-reviewed finding that privacy-preserving open-weight models were competitive with a closed frontier model for extracting findings from radiology reports; a much smaller tuned model closed the gap after training on >3,500 structured reports | university hospital radiology, Germany | 2024–2025 | 2025, Radiology (RSNA) | Reused from the volume ledger | Second placement in this volume; used here for the *design* of a defensible claim rather than for the open-weight capability aspect |
| CASE-redhat-regression | P2 | C (vendor engineering account, method described) | A vendor's engineering article describes gating its downstream build of an open-source serving engine against upstream in continuous integration, and reports finding a throughput regression on a named large open-weight model traced to an update of a kernel library two dependency levels below the model | enterprise software vendor, AI platform engineering | 2026-09 | 17 Sep 2026 | Reused from the volume ledger; `developers.redhat.com` not retrievable in this session | Second placement; used here for the kernel-library attribution aspect, which is what makes a quantisation measurement valid for a version tuple rather than for a format |
| CASE-vllm-release-process | P2 | C | Project record for the dominant open-source serving engine: a published account of its continuous integration, benchmarking and release process, and a user-filed performance-degradation report comparing two consecutive releases | open-source serving engine and its users | 2026 | 2026 | Reused from the volume ledger | Second placement; used here for the release-to-release regression aspect. Project post and user report are two independent records within one project |
| CASE-aks-coldstart | P2 | C | Vendor engineering benchmark of cold start from zero for a quantised mid-sized open-weight model on one node with a single 80 GB accelerator: 15 min 45 s pulling weights from a model hub to local disk against 13 min 35 s streaming them from object storage | hyperscale cloud provider engineering blog | 2026-07 | 13 Jul 2026 | Reused from the volume ledger | Second placement; used here for the weight-bytes-to-load-time aspect. Single run per arm, no repetitions and no percentiles |
| CASE-vllm-paged | P1 | A | Peer-reviewed systems measurement: paging key-value cache memory raised serving throughput 2–4× at equal latency against 2023 baselines, identifying memory fragmentation rather than arithmetic as the binding constraint | academic / open-source serving engine | 2023 | SOSP 2023 | Reused from the volume ledger | Third of four permitted placements across the volume; used here only for the fragmentation aspect — that a calculated memory saving becomes concurrency only if the allocator can use it. Age noted in body; structural result |
| CASE-kv-arithmetic | P5 (constructed; composited from published model-architecture parameters) | C — supports no empirical claim; it is arithmetic | The unit 2 per-token cache formula, extended here by varying the bytes-per-element term for weights and for cache, and carried through to memory-bound concurrency at four precision configurations for the MERIDIAN worked example | constructed, this volume | 2026-12 | this chapter and unit 2 | Reused from the volume ledger; ART-613-02-A and ART-613-03-A | Second placement; **excluded from the case-density count as arithmetic** per CANON C12, and labelled constructed |

## Handback note

**Counts.** Body text 4,706 words across six sections (709, 850, 782, 798, 759,
808); opening 173 words. Twenty-five register rows; CASE-kv-arithmetic is
constructed arithmetic and excluded from the density count, leaving twenty-four
cases: P1 ×15, P2 ×4, P4 ×3, T1 ×2. Twenty have a work date of 2025-01 or later;
the four older entries (2023, 2024 ×3) are each paired with a current instance.
Six cases are reused from this volume's ledger and one carried from the SIE 605
ledger; CASE-peng-cache and CASE-ukb-radiology were left alone as instructed.
Three artefacts, three kinds not used elsewhere in this volume: rubric,
template/specimen, checklist.

**CANON against specification.** The specification cites three accuracy-recovery
percentages (99.75%, 99.36%, 96.88%) from the format-comparison study. None
could be verified: `arxiv.org` and `aclanthology.org` are unreachable here, and
search-index renderings support only the qualitative claims and a 1–3% figure
for 8-bit integer degradation. Per C16 and C2a they sit in Appendix A613-03
marked specification-sourced and unverified, and the verification failure became
a teaching point in 3.6 rather than being quietly dropped. Under C12d I treated
the serving engine's four documentation pages as one case rather than splitting
them.

**Claims I could not support.** No measurement of structured-output schema
conformance across quantisation levels exists in the retrievable record; 3.5
carries the honest-absence sentence and names the search. A single-author
tool-calling measurement on a low-authority platform was located and excluded.
Whether damage concentrates on rare content is genuinely contested — two
preprints point opposite ways and define "tail" differently — so I taught the
disagreement and asserted no direction. No post-incident account of a production
quantisation rollback was found; that looks like a gap in the public record
rather than in the search, the nearest equivalents being vendor engineering
accounts and project forum reports.

**Blocked hosts.** `arxiv.org`, `aclanthology.org`, `vllm.ai`, `neurips.cc`,
`developers.redhat.com`, `ar5iv.labs.arxiv.org`, `developer.nvidia.com`.
`raw.githubusercontent.com` resolved and yielded four primaries read directly,
including the 2026 cache-quantisation validation post from the serving project's
own blog repository. That route — `_posts/` under a project's `github.io`
repository — is worth adding to the next wave's instructions.
