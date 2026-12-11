# Chapter 8 — On-device inference

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 8 of 12 · **Learning outcomes addressed:** LO1, LO3, LO4, LO6
> **Status:** draft, 2026-12-11

On-device inference is usually presented as an escape: no endpoint, no
availability dependency, no transfer. This chapter tests that proposition and
finds an exchange rather than an escape. The dependency moves — from an
endpoint's availability to a platform model's version policy and a device's
thermal envelope — and the new dependencies are harder to see because they live
in documents nobody audits. The unit's harder half is certification. A device
deployment has to meet a threshold, and the published figure that appears to
establish the threshold was produced under conditions the deployment will not
reproduce. By the end of the chapter the reader can read a platform model's
documentation for the constraints that bind a system of record, separate a
certification threshold from a measurement, interrogate a published figure back
to its conditions, treat a quantised model as a different component with its
own error profile, and certify a continuous-operation device deployment from a
plateau figure rather than a burst figure.

## 8.1 The platform model is a component you cannot pin

```yaml
id: SIE613-08-01
title: The platform model is a component you cannot pin
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-01-01, SIE613-03-01]
cases: [CASE-apple-fm-docs (T1), CASE-apple-qat (P4), CASE-llamacpp-quanttable (P2), CASE-mamai-offline (P2)]
artefact: null
outcome: LO1
durability: perishable-12m
review_by: 2027-12
```

There are two ways to run a model on a device. Either the platform supplies the
model and an application framework calls it, or the deployment ships its own
weights and runtime. The first is cheaper to build and much harder to analyse,
because the component's properties are published selectively and the deployment
owns none of them.

One platform's on-device framework documentation, read at source, states the
constraint that governs every records application built on it: a context window
of 4,096 tokens per language model session, with everything counted against it
— instructions, all prompts, the information of tools including schemas, inputs
and outputs, generable schemas, and all of the model's responses [A, 2026-12, published vendor framework documentation, read at source]. The
documentation is explicit about why the limit is low rather than apologetic
about it: "Context window size is determined by model architecture and hardware
limits. An on-device LLM running on your iPhone needs a relatively small
context window to run efficiently." When the window is exhausted the framework
throws an error and "the session won't be able to respond"; the documented
remedy is a new session, which "doesn't convey the state of the original
session". The same page advises a maximum of three to five tools and warns that
capping the response length "can lead the model to produce malformed results or
grammatically incorrect partial responses". For a system of record that last
sentence is the important one: a hard output ceiling is a documented source of
truncated structured output, which is a defect class rather than a degradation.

The window does not merely limit capacity; it mandates architecture. The
vendor's own guidance for workloads that exceed it is to split the task across
sessions or to integrate retrieval, with chunking, embedding and a local store
[A, 2026-12, published vendor framework documentation]. A device deployment that adopts a platform model therefore
acquires a retrieval component, its index, and that index's staleness, inside
the device — which is a consequence of the token ceiling and is almost never
costed as one.

What the framework documentation does not state is as important. It gives no
parameter count, no quantisation scheme, no accuracy figure, no latency figure
and no memory figure. The platform discloses the token ceiling and withholds
the component. A separate vendor research release describes a roughly
3-billion-parameter on-device model compressed to 2 bits per weight with
quantisation-aware training [C, 2025, vendor technical report, method
disclosed]. No accuracy claim is taken from it. The two documents do not join: nothing in the framework
documentation ties the model an application calls to that description, and the
description carries no version. A practitioner certifying a device deployment
cannot name the component being certified.

Version is where the analysis bites. The class reference states that the vendor
"periodically updates" the model "in routine OS updates", and that three model
versions are currently live, aligned to operating-system bands [A as
published]. Availability is a runtime property with three documented failure
states: the device is not eligible, the model "isn't ready because it's
downloading or because of other system reasons", or it is unavailable "for an
unknown reason". A component that can be absent at runtime for a reason the
calling code cannot enumerate is not a component a write path may depend on.
The deterministic path has to be the default rather than the fallback, which is
the test established for intermittent operation in unit 7 applied to a
dependency that never leaves the building.

The alternative — shipping your own weights — removes the version problem and
replaces it with a selection problem. The dominant local-inference project's
quantisation tooling publishes a ladder of roughly two dozen types spanning
about 2.0 to 8.5 bits per weight [C, 2026, project documentation, read at source in unit 3]. "Four-bit" names a
region of that ladder, not a component, so a device artefact is a choice among
two dozen candidates each of which has to be measured separately. A documented
fully offline clinical path of this kind exists: a 2026 research prototype for
nurses and midwives, reported as running on commodity mobile hardware with
retrieval and generation on the device and evaluated at retriever, generator,
end-to-end and latency layers [C, 2026, preprint; cited for existence only, no
figure was read at source].

The constraint set to record for any platform model is therefore short and
specific: the token ceiling and what consumes it; the states in which the
component is absent; the version policy and how many versions are live in the
field; and the list of properties the documentation does not publish. The
fourth item is the one that decides whether a certification is possible at all.

### Questions

1. **(applied)** On CARELINE, take the arrival-note drafting function and write
   the four-item constraint set for a platform model you could actually call on
   a clinic tablet. Use the vendor's own documentation, cite the page, and for
   each property the documentation does not publish state how you would obtain
   it.
2. **(evidence drill)** A design document states that the on-device model "is a
   3B model at 2-bit quantisation with under 1% quality loss". Grade each of
   the three claims separately, name the source type each would need, and say
   which of them the platform's framework documentation supports.
3. **(judgement drill)** A platform model's context window is 4,096 tokens. The
   MERIDIAN guardian-contact reconciliation prompt needs about 6,000 tokens of
   record context to be correct and about 1,200 to be plausible. Choose between
   splitting the task across sessions, adding on-device retrieval, and refusing
   the function, and state the condition under which your choice becomes wrong.

## 8.2 A threshold is a specification; a benchmark is a measurement

```yaml
id: SIE613-08-02
title: A threshold is a specification; a benchmark is a measurement
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-08-01]
cases: [CASE-copilotplus-threshold (T1), CASE-mlperf-interactive (M2), CASE-sm-util-caution (P1), CASE-npu-stagelevel (P1), CASE-aiact-robustness (S1)]
artefact: ART-613-08-A
outcome: LO1
durability: perishable-12m
review_by: 2027-12
```

The most widely applied device-class certification in current practice is a
hardware floor for a class of personal computer. Read at the vendor's own
specification page, it requires "A compatible processor or System on a Chip
(SoC) with an NPU capable of performing 40+ TOPs", 16 GB of DDR5 or LPDDR5
memory and 256 GB of SSD or UFS storage, and states that "devices with fewer
than 16 GB of RAM or lower storage configurations are not" members of the class
[A, 2026-12, published vendor certification page, read at source, for the threshold as published; D, 2026-12, for any performance claim]. The same page says the class's features "require a
neural processing unit (NPU) capable of 40+ trillion operations per second" to
"function as intended".

Three properties of that threshold matter for a records deployment, and the
first is its unit. An operations-per-second rating is an arithmetic-rate
specification. The page states no workload, no numeric precision, no sequence
length and no duty cycle at which the rating holds. Nothing in it can be
compared with a benchmark result, because a benchmark result is tokens per
second or a time to first token on a stated workload, and no published function
converts the one into the other. A procurement floor expressed in this unit
eliminates devices; it does not predict the performance of any of them.

The second property is that the certified class is not internally uniform, by
the certifier's own account. The same page restricts some features to devices
in the class built on one named vendor's processors, places other effects at a
10-trillion-operation threshold, and records that available actions "vary by
device, region, language and character set". A kiosk fleet procured against the
threshold is therefore not a fleet of equivalent devices, and a measurement
taken on one member does not transfer to another. The third property is that
the threshold is revisable: the page states that these "requirements may change
over time" and that "Additional requirements may apply over time and for
updates". A device certified at procurement is not certified for the life of
the deployment, and the certifying document says so.

The underlying error is older than this threshold. A profiling analysis of
inference workloads argues that a single compute-occupancy percentage misleads,
because the phases of inference are bounded by different resources [C, 2026, preprint, profiling measurement]. Measurement on mobile hardware makes the same point
about the accelerator the threshold certifies. A 2026 stage-level study on one
flagship system-on-chip reports a scheduling tax — per-call overhead of roughly
8 to 22 times the operator execution time for lightweight operators — and a
cross-backend fallback penalty of about 1.5 times, which together erode the
accelerator's advantage [C, 2026, preprint, one device, search-index renderings
only]. The unit named in the threshold may not be the unit that executes the
phase the deployment is waiting on.

What a threshold looks like when it is done properly exists in the same field.
An audited benchmark suite's interactive server variant is *defined* by a
time-to-first-token constraint of 450 milliseconds, so every throughput figure
reported under that variant is a figure relative to a stated constraint
[B, 2025-04, audited suite, published constraint definition; D for any vendor result read as a deployment figure]. Threshold
and measurement sit in one document, in units that compose. The device-class
floor has no such companion.

The legal form of a threshold is stricter still, and it is the form a regulated
deployment will be held to. Article 15 of the Union's AI regulation requires
that levels of accuracy and the relevant accuracy metrics "shall be declared"
in the instructions for use of a high-risk system, and that such systems "shall
be as resilient as possible regarding errors, faults or inconsistencies" [A,
Regulation (EU) 2024/1689, Art 15(3), 15(4)]. A declaration naming a metric and
a level on a stated evaluation set is a threshold in the sense this chapter
needs. An operations-per-second rating is not one, and cannot be offered as
one.

The practical doctrine is a sentence: a threshold eliminates candidates and a
measurement certifies a deployment, and writing a procurement floor as though
it were performance evidence is the commonest and most expensive error in this
unit. The certification protocol at the end of the chapter exists to keep the
two columns apart on one page.

### Questions

1. **(applied)** Take the hardware floor quoted in this section and write the
   three thresholds it does *not* contain that a CARELINE check-in kiosk needs:
   a latency threshold at a stated percentile, a memory headroom threshold
   under the production concurrent workload, and an accuracy threshold at the
   record's unit of acceptance. For each, state who sets it and how it is
   measured.
2. **(case extension)** The audited suite defines its interactive variant by a
   450 ms time-to-first-token constraint. Re-specify that constraint for a
   device fleet rather than a server: name what has to be added to the
   definition so that two devices' results are comparable.
3. **(evidence drill)** A procurement paper states: "the device exceeds 40
   TOPS, so it will support the reconciliation assistant." Identify every step
   of the inference and say what grade the conclusion carries.

## 8.3 Reading a published figure back to its conditions

```yaml
id: SIE613-08-03
title: Reading a published figure back to its conditions
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-08-02, SIE613-02-02]
cases: [CASE-mlperf-client (T1), CASE-bench-conditions (P4), CASE-nvfp4-vendor (P4), CASE-fp-nondeterminism (P1), CASE-npu-phasesplit (P1)]
artefact: ART-613-08-B
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

The method is mechanical. Take the figure, recover the conditions under which
it was produced, and ask which of those conditions the deployment reproduces.
Where a condition cannot be recovered, the figure is Grade D for this
deployment whatever its provenance, because an unreproducible condition is an
undisclosed method.

The audited client benchmark for personal computers is the best-documented
device-class instrument available, and its documentation was read from the
project's own repository rather than from an account of it. The scenario
configuration schema carries three fields that decide what the result means:
`Iterations`, `WarmUp` — "the number of warmup iterations to run the scenario
for" — and `Delay`, "the delay in seconds between each scenario iteration",
whose "default value is 5 seconds for LLM and image-generation scenarios". Each
hardware vendor's path is an execution provider with, in the project's words,
"their own custom model format and stack dependencies". Prompt selection
defaults to a base set, with an extended set available but not run by default.
The prompt template fixes decoding: greedy search, top-k of 1, stop on
end-of-sequence. Correctness is handled by a results verification file of
expected tokens and a data verification file of SHA-256 hashes, and an override
flag "Marks the configuration as not tested by MLCommons" [A, 2026, published
benchmark design and configuration schema, read at source].

Three gaps between that instrument and a kiosk follow immediately. A warm-up
iteration excluded from the score, plus a five-second default gap between
iterations, is a thermal recovery procedure; a queue of patients at a check-in
terminal supplies no gap. A cross-vendor comparison runs each vendor's own
converted artefact through that vendor's own stack, so a difference attributed
to a device is confounded with a difference in model conversion. And nothing in
the documented configuration surface or command-line options defines a
task-accuracy measurement: the verification files check expected tokens and
file integrity, which is reproducibility rather than correctness. The best
audited device benchmark in the field measures speed on a thermally recovered
machine and does not certify accuracy. That is not a criticism of the
instrument, which is doing what it says; it is a statement about what remains
for the deployment to measure.

The extended prompt set illustrates a second-order hazard. It exists and is off
by default, which is a fact from the primary. Its size circulates in secondary
accounts as "about 4K and 8K", with renderings disagreeing over whether the
unit is characters or tokens — a discrepancy of roughly four times on the
quantity that most strongly drives time to first token. No figure is asserted
here. The teachable content is that the default run is the short-prompt run, so
a long-document deployment sits outside the published envelope and a reader who
takes the larger reading of the unit will believe otherwise.

Vendor material is worse by construction, and one vendor says so. An
accelerator vendor's own engineering guidance states that published inference
latency figures are generally produced under favourable conditions [C, 2026,
vendor engineering guidance, method described, conflicted]. That one is citable,
narrowly, for what the publisher concedes. A second vendor claims under 1%
accuracy loss for its own 4-bit cache format without publishing the task set or
the measurement conditions [D, 2026, vendor claim, conflicted]. That one
supports nothing, and is the right material for the grading exercise — the only
use the evidence protocol permits for a claim of undisclosed method.

Some of the unrecovered conditions change accuracy rather than speed, which is
the part practitioners miss. A controlled study of reasoning models under
greedy decoding in 16-bit floating point found accuracy swings of up to 9
points, and response-length swings of around 9,000 tokens, attributable to the
number of accelerators, the accelerator type and the evaluation batch size,
with the cause traced to floating-point non-associativity at limited precision
[A, 2025, controlled study, academic consortium]. A device is a different
accelerator running at a different batch size from the machine the figure came
from. The accuracy difference that follows is not a quantisation effect and
will be misdiagnosed as one by anybody who has not held the hardware fixed.

Configuration is a condition too. A 2026 cross-layer mobile measurement
spanning five frameworks and three execution backends reports a phase split:
which backend is efficient depends on the inference phase, and thread
configuration, accelerator sleep latency and host polling intervals move the
outcome materially [C, 2026, preprint, search-index renderings only]. Its
energy magnitudes belong to unit 11 and are not taken here. What belongs here
is narrower and harder: a device figure published without the backend and
thread configuration is not reproducible even on the same handset, so the
condition list in the interrogation checklist has to descend below the device
name.

### Questions

1. **(applied)** Take one published on-device throughput figure for a model you
   could run and complete ART-613-08-B against it. Report how many conditions
   you could recover, how many your MERIDIAN deployment reproduces, and the
   grade the figure carries for that deployment.
2. **(case extension)** The audited client benchmark defaults to a five-second
   delay between iterations. Set that delay to zero and say which of the
   benchmark's reported quantities you would expect to change, which you would
   not, and what you would have to measure to find out.
3. **(evidence drill)** Two renderings of one benchmark's extended prompt set
   disagree on whether its size is given in characters or tokens. State what
   you would cite, what you would not, and what the disagreement implies about
   citing any figure you have not read in the primary.
4. **(discussion)** A vendor's engineering guidance concedes that published
   latency figures come from favourable conditions. Does that concession make
   the vendor's figures more usable, less usable, or neither? The field does
   not agree, and the answer turns on what the concession is evidence of.

## 8.4 A quantised model is a different component, and the measurement that would certify it is missing

```yaml
id: SIE613-08-04
title: A quantised model is a different component, and the measurement that would certify it is missing
reading_minutes: 10
with_questions: 15
prerequisites: [SIE613-03-04, SIE613-08-03]
cases: [CASE-llmstructbench (P1), CASE-llmstructbench (P1), CASE-ner-format (P1), CASE-rareword-gguf (P1), CASE-longtail-counter (P1), CASE-kurtic-bf16 (P1), CASE-flips (P1), CASE-jsonschemabench (P1)]
artefact: ART-613-08-A
outcome: LO3
durability: perishable-24m
review_by: 2028-12
```

Quantisation on a device is not a configuration setting. The artefact that runs
on the device is a different component from the checkpoint the published
accuracy figure was measured on, with a different error profile, so the figure
does not transfer and no amount of care about everything else repairs that.
Unit 3 established the formats, the scales and the calibration question; this
section asks only what a device certification has to measure, and finds that
the measurement it needs has not been published.

Start with the aggregate, because it is reassuring and misleading in equal
measure. More than 500,000 evaluations across one open-weight family comparing
8-bit floating point, 8-bit integer and 4-bit weight-only quantisation found
the aggregate effect small, with 8-bit formats close to lossless [C, 2024,
controlled benchmark measurement across formats; peer-reviewed venue, primary
unretrieved, conflicted]. The three recovery percentages the specification
attributes to that work remain unverified by any wave of this run, and the
authors' employer publishes the checkpoints, the compression library and a
commercial serving distribution. No figure from them appears here.

An aggregate delta is the wrong statistic for a record. A flip is an answer
changing between correct and incorrect in either direction, and a measured flip
rate establishes that a net delta near zero is consistent with a large volume
of two-way per-item change [C, 2024, controlled benchmark measurement, primary
unretrieved; B for the definition and the method]. A record system is judged per
record, so a quantisation that moves no average can still rewrite a substantial
fraction of individual outputs, half of them in the direction no reviewer sees.

The device case is the aggressive case, and the aggressive case is where the
damage concentrates. On small models at a 3-bit rung, definitions of common
words were unchanged while rare-word definitions fell by 47.3% [C, 2026,
controlled benchmark measurement, primary not retrieved]. A second controlled
study of weight-only 3-bit and 4-bit methods finds a milder long-tail effect on
two corpora, and the two define the tail differently — token frequency against
item popularity [C, 2025, controlled benchmark measurement, primary not
unretrieved]. The disagreement is the teaching content and no direction is
chosen from the pair. Either definition puts a records system's hard cases in
the tail: proper names, legacy identifiers, two student ID schemes, three
account names whose posting behaviour contradicts them.

Now the measurement a records deployment actually needs. A 2026 benchmark of
structured extraction from natural-language messages scores token-level
accuracy and whole-document validity as separate quantities across 995 test
cases spanning five use cases with their own schemas, 199 cases each, over 22
open-weight model variants from five families and five prompting strategies,
with one closed model as reference [B, 2026, preprint, controlled, n=995]. A
27-billion-parameter model and the closed reference both reach a field-level
score of 0.96 while whole-document validity is 0.52; two 3.8-billion-parameter
models — the device class — reach field-level 0.95 with whole-document validity
of 0.01 and 0.03 under one strategy. A 95% field accuracy and a 1%
whole-document success rate are the same measurement of the same system, and
for a system of record the unit of acceptance is the document, the journal
entry or the FHIR resource.

And that benchmark does not vary precision. It motivates its open-weight scope
by local deployability and reports no quantisation or precision condition. The
one instrument built closest to the task this programme cares about therefore
cannot answer the question a device certification has to answer. Unit 3
established the distinction that makes the question measurable — constrained
decoding guarantees schema compliance given a schema, and compliance is not
correctness — and registered that no measurement of schema-conformance loss
across quantisation levels could be located [C, 2025–2026, benchmark
construction and evaluation, primaries unretrieved]. It still cannot, and a
constrained decoder does not help, because the document measure counts fully
correct documents and guaranteeing a parse leaves it where it was. The 2026
instrument sharpens the gap rather than closing it, which is a more useful
statement than "the evidence is thin".

One confound makes the missing measurement harder than it looks. A
peer-reviewed 2026 result treats output format as a hyperparameter of
extraction and reports that on one biomedical corpus, changing only the output
format led a model to miss over 40% of entity mentions [B, 2026,
peer-reviewed, graded down from A: the primary host is unreachable here and the
finding was read as a search-index rendering]. Format and precision are not
separable unless both are held fixed, and almost no published device figure
states either. Two circulated accounts of quantised models failing to emit
valid structured output — a vendor-community forum post and a commercial blog —
were excluded: neither carries a controlled method or a primary, and both would
have strengthened this section.

The consequence is the one this volume keeps reaching. The only certifiable
accuracy claim about a device deployment is the one measured locally, per
record, at the exact artefact that will ship, with its digest recorded. That is
the quantisation measurement report in the assessment and the accuracy gate in
the certification protocol.

### Questions

1. **(applied)** On LEDGERWORKS, define the unit of acceptance for suggested
   coding of journal lines, then score your quantised artefact against your own
   SIE 605 evaluation set at both the field level and that unit. Report both
   numbers and the two-way flip rate against the 16-bit reference.
2. **(judgement drill)** Your device artefact reaches field-level 0.95 and
   document-level 0.46 on the local set. The 16-bit reference reaches 0.97 and
   0.71. You cannot ship the 16-bit model on the device. Decide what to do with
   the function and state the threshold at which your decision reverses.
3. **(discussion)** Two controlled studies disagree about how badly
   quantisation damages the long tail, and define the tail differently. Which
   definition is the right one for a school management system, and what would
   settle it?
4. **(diagnostic)** `print: drop` — A model scores an unchanged mean on a
   benchmark after quantisation. State what this does and does not establish
   about the proportion of individual answers that changed.

## 8.5 A burst figure does not describe a kiosk

```yaml
id: SIE613-08-05
title: A burst figure does not describe a kiosk
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-08-03]
cases: [CASE-edge-sustained (P1), CASE-edge-sustained (P1), CASE-mobile-cots (P1), CASE-melt-sustained (P1), CASE-therme-throttle (P1), CASE-mlperf-client (T1)]
artefact: ART-613-08-A
outcome: LO4
durability: perishable-24m
review_by: 2028-12
```

Almost every published device figure describes a thermally recovered machine
asked to do one thing. A kiosk at a clinic reception, a capture station at a
school gate and a stocktake terminal in a warehouse are none of those. The
quantity a continuous-operation deployment needs is the plateau, and the
literature that measures it is small, recent and consistent in direction while
disagreeing on magnitude.

The most directly relevant study is a 2026 sustained-load comparison across a
single-board computer with a dedicated accelerator module, two flagship
handsets and a laptop graphics processor, running 20 warm iterations per device
[C, 2026, preprint, four devices, search-index renderings only; the primary
could not be retrieved]. The handset class does not hold its throughput: on one
device degradation appears within two inferences, and on the other the
operating system enforces a frequency floor that terminates inference after six
runs. The dedicated accelerator module is close to invariant, with a throughput
coefficient of variation reported at 0.04%. The authors' own conclusion is the
one to carry: plateau throughput rather than peak is the realistic ceiling for
an always-on workload, and the gap between peak hardware specification and
sustained performance under thermal load remains poorly characterised.

The magnitude of the handset's fall is where this run has to be careful.
Renderings of the same paper give the reduction as 44%, from 40.35 to 22.56
tokens per second, and as 41.5%. The two cannot both be the paper's own
headline and the primary is unreachable here, so no single figure is asserted —
a number this chapter cannot trace to the source's own prose is not cited as
one. What the renderings agree on, and what the design decision rests on, is
the direction, the onset within the first two inferences and the existence of
an operating-system-enforced termination on one device. A termination is not a
performance figure; it is a function that stops.

Two 2024 studies attest the same direction independently. A performance study
on commodity handsets reports that only a few consecutive inference runs
suffice to trigger processor frequency reduction from thermal throttling, and
tracks temperature against throughput over 20 consecutive runs with throughput
fluctuating through the heating stage [C, 2024, preprint, commodity handsets].
A mobile evaluation framework from a different group defines sustained
performance as the ability to offer the same performance across multiple
requests, runs a 3-billion-parameter model over 50 prompts on one handset, and
concludes that continuous execution of such models remains elusive because
energy and thermal behaviour degrade the experience [C, 2024, preprint, named
framework]. Both work dates are 2024 and both are carried as structural: a
thermal mass and a frequency governor are properties of a physical device, not
of a model generation, which is why age does not weaken them. A 2026 study of
thermally constrained edge systems-on-chip puts a figure on the serving
consequence, reporting time to first token at 2.43 times its baseline after
prolonged throttling [C, 2026, preprint, search-index rendering only].

Three groups disagree on how much and agree on what. The 2026 sustained-load
study reports severe loss; the 2024 work describes throttling more as a side
observation at the 10 to 20% level over a handful of runs. The comparator
differs — a steady-state floor against a short consecutive-run window — so this
is a disagreement about what was measured and not about what happens, and it is
taught that way.

Why the benchmarks do not show any of this is now obvious from section 8.3. A
documented five-second default delay between iterations and a warm-up iteration
excluded from the score together constitute a thermal recovery procedure
[A, 2026, published benchmark configuration schema]. One 2026 mobile study
states the position honestly: no throttling occurred in its runs because it
targeted peak performance under controlled thermal conditions. That sentence is
exactly what a published figure should carry, and its presence tells a
practitioner the figure's scope rather than hiding it.

The absence is worth stating plainly because it decides what a certification
can claim. No sustained-load or duty-cycle measurement for the certified
personal-computer class — the devices a kiosk, capture station or reception
terminal would actually be built from — was located. The search covered the
audited client benchmark's own repository and documentation, mobile and edge
sustained-load preprints from 2024 to 2026, accelerator-vendor engineering
material and the certification page itself. The consequence is specific and
unavoidable: no published latency figure can certify a continuous-operation
deployment on a current platform device, so the deployment has to produce its
own plateau figure, and a protocol for producing it is the only honest
deliverable the public record permits.

That protocol has to state the enclosure, because a device in a wall-mounted
bracket behind a reception desk is thermally a different device from the same
model on a bench; the ambient envelope, because a corridor in July is not a
server room; the duty cycle, because an arrival queue is not a benchmark loop;
and the concurrent workload, because the terminal is also running the record
system's client. None of those four appears in any figure cited in this
chapter, which is the measure of how far the public record is from certifying
anything.

### Questions

1. **(applied)** Run the sustained-load procedure in ART-613-08-A on any device
   you have, for the longest continuous duty period your CARELINE design
   requires. Report peak throughput, plateau throughput, time to plateau and
   the ratio, and state the enclosure and ambient temperature.
2. **(judgement drill)** Your device meets the latency threshold cold and fails
   it at plateau. Procurement has already ordered 40 units. Decide what to
   change — the function, the threshold, the enclosure or the fleet — and name
   the evidence you would need to defend the choice at an audit.
3. **(case extension)** One handset in the sustained-load study is terminated
   by an operating-system frequency floor after six runs. Change one variable
   so that the deployment survives it, and say what the change costs.
4. **(evidence drill)** Two renderings of one preprint give a degradation of
   44% and of 41.5%. State what may be asserted, what may not, and the rule
   that decides it.

## 8.6 What moving the inference on-device actually moves

```yaml
id: SIE613-08-06
title: What moving the inference on-device actually moves
reading_minutes: 9
with_questions: 14
prerequisites: [SIE613-08-01, SIE613-08-04, SIE613-07-01]
cases: [CASE-ehr-downtime-cohort (M1), CASE-service-tiers (T1), CASE-ukb-openweights (P1), CASE-apple-fm-docs (T1), CASE-sp80053-contingency (S1), CASE-aiact-robustness (S1)]
artefact: ART-613-08-C
outcome: LO1
durability: perishable-24m
review_by: 2028-12
```

Unit 7 left two results that this unit is usually offered as the answer to. In
a matched cohort of record-system downtime at one academic medical centre, 176
episodes survived exclusion over six years and 145 of them — 82% — were
impairments rather than outages, at a median duration of 152 minutes
[B, work 2011–2016, single centre, United States]. And no published
measurement of hosted-endpoint availability with a stated method, denominator
and measurement point exists. On-device inference is routinely argued as the
remedy for both. The argument is half right, and the half that is wrong is
expensive.

What it removes is real and should be claimed. The hosted alternative's default
service tier commits to "best-effort availability", and the only tier carrying
a numeric target is published as legacy, no longer available for purchase, and
unsupported on the provider's current model generation [A, 2026-12, published
provider service-tier documentation]. A function moved onto the device no
longer inherits that, and in a records system that matters most for the
functions on the write path, which unit 7 showed acquire the endpoint's
availability whether or not anybody priced it.

What it adds, first, is a version you cannot pin. The platform's own
documentation states that the model is updated in routine operating-system
updates, that three versions are currently live across operating-system bands,
and advises developers to test their prompts "against the old and new model
versions to check whether there are unexpected differences in output", to
"handle behavioral changes", and to record the previous version's outputs
because "the older model is only included as part of the beta program"
[A, 2026-12, published vendor framework documentation, read at source]. The
remedy the same page recommends for fast prompt updates and rollback is a
server-side configuration fetch, cached locally so that "the latest updates are
available when you want to prompt the on-device foundation model offline". The
documented control for an on-device model's update path is a network
dependency. The dependency moved; it did not leave.

What it adds, second, is a patch rate set by somebody else. A server-side model
changes when the operator changes it, which is the property that makes a
hosted deployment patchable within an incident. A platform model changes when
the operating system changes, on a vendor's release calendar, across a fleet
the records owner may not administer, and the previous model is retrievable
only through a beta programme. For a system of record that is a re-validation
obligation with an external clock, which is why the certification protocol's
re-certification trigger is a version change rather than a date.

What it adds, third, is a capability ceiling — and here one confusion has to be
killed. "Open weights" and "device class" are different claims about different
things. The peer-reviewed finding that privacy-preserving open-weight models
were competitive with a closed frontier model on a clinical task was obtained
on a server carrying eight 80-gigabyte accelerators [B, work 2024–2025,
peer-reviewed evaluation, named institution]. It is evidence about weights and licensing, not
about a handset or a kiosk. The device-class evidence in section 8.4 runs the
other way for any task whose unit of acceptance is a whole document. A design
that cites the first result to justify the second has substituted a licensing
argument for a capability measurement.

The standards form of the exchange is already written. The federal contingency
catalogue permits alternative mechanisms "when the primary means of
implementing the security function is unavailable or compromised" while
conceding that "The mechanisms may be less effective than the primary
mechanisms", and provides for a safe mode that "restricts the operations that
systems can execute" [A, catalogue 5.2.0, control text as published]. A
device-class model used as a degraded-mode component is exactly that:
admissible, declared, and not equivalent to the primary. The Union's regulation
then requires the declared accuracy level for the system as placed on the
market [A, Regulation (EU) 2024/1689, Art 15(3)], which for a design with two
inference modes means two declarations rather than one, because the device mode
has a different error profile and section 8.4 says nobody can read it off the
hosted figure.

The routing decision is therefore per function and not per organisation, and it
has three destinations rather than two. The six cells of the determinism
boundary (SIE 611, unit 1) make the first cut, Grade C as a framework. On the
evidence assembled here a device-class model is not a candidate for autonomous
commitment to a record carrying legal, financial or clinical consequence; it is
a reasonable candidate where the unit of acceptance is a field rather than a
document, and a defensible degraded-mode component where the declaration is
made and the deterministic floor passes with the model forced unavailable. The
decision table at the end of the chapter routes on consequence class and the
binding threshold, and its last column is the one that keeps the argument
honest: the residual dependency the move did not remove.

### Questions

1. **(applied)** Take the three CARELINE functions you specified for degraded
   operation in unit 7 and route each through ART-613-08-C. For every function
   routed to the device, name the residual dependency and the threshold that
   binds.
2. **(judgement drill)** A clinic director proposes moving coding assistance
   on-device because of two endpoint impairments last quarter. The device
   artefact's whole-document validity on the local evaluation set is 0.58
   against 0.74 hosted. Decide, and state what you would measure before
   revisiting the decision.
3. **(evidence drill)** A board paper argues that open-weight models match
   frontier models, therefore a tablet can run the reconciliation assistant.
   Identify the substitution, name the grade each half of the argument carries,
   and write the sentence you would put in its place.
4. **(discussion)** Where a design has both a hosted and a device inference
   mode, should the accuracy declaration be one figure or two? The regulation
   requires a declaration and does not settle the question for two-mode
   systems.

## Artefacts

### ART-613-08-A — Device-class certification protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-11 ·
**Owner role:** the engineer accountable for the deployment, countersigned by
the records owner for the affected system of record; the sustained-load section
is co-owned by whoever holds the physical estate (facilities, or the school or
clinic manager for a wall-mounted unit) ·
**Usable as-is:** yes ·
**Feeds:** ART-613-08-C (routing table), ART-613-01-A (topology elimination
table, unit 1), the edge embodiment design (unit 9), the energy and lifecycle
computation (unit 11), the studio topology decision record (unit 12).

The protocol exists because no published figure can certify a device
deployment: section 8.5 establishes that the sustained-load measurement for the
certified device class does not exist in the public record. It therefore has
three parts that must stay separate on the page — the thresholds, the
conditions under which each is measured, and the pass gates — and one part that
is usually omitted, the re-certification trigger.

**Part 1 — Thresholds (blank form)**

| # | Threshold | Unit | Set by | Measurement condition that must be reproduced | Measured value | Pass gate |
|---|---|---|---|---|---|---|
| 1 | Time to first token, p99 | seconds | the function's user-wait or batch window | | | |
| 2 | Plateau throughput | tokens/s | the longest continuous duty period | | | |
| 3 | Accuracy at the record's unit of acceptance | proportion of whole records accepted | the records owner | | | |
| 4 | Field-level accuracy (reported, never the gate) | proportion | — | | | |
| 5 | Two-way flip rate against the 16-bit reference | proportion | the records owner | | | |
| 6 | Memory headroom with the production concurrent workload running | GB | the device's other software | | | |
| 7 | Thermal envelope | °C ambient, enclosure stated | the installed location | | | |
| 8 | Deterministic floor passes with the model forced unavailable | pass / fail | the records owner | | | |

Row 4 is reported and is never a gate. Section 8.4 is the reason: a field-level
score of 0.95 is compatible with a whole-document success rate of 0.01 on a
device-class model, and a gate written on row 4 certifies nothing.

**Part 2 — Conditions declaration.** Every figure in Part 1 is void unless all
of the following are recorded beside it: device model and system-on-chip;
firmware and operating-system version; platform model version, or for an
own-weights deployment the artefact name, quantisation scheme, bits per weight
and file digest; runtime and version; execution backend and thread
configuration; decoding parameters; prompt token length distribution at p50 and
p95; output token cap; concurrent workload running on the device; enclosure and
mounting; ambient temperature and airflow; mains or battery; duty cycle; and
the device's thermal state at the start of the run.

**Part 3 — Sustained-load procedure.**

1. Record ambient temperature, enclosure and mounting before starting.
2. Run the production prompt mix continuously for 30 minutes. Do not discard
   this period; it is the measurement, not a warm-up.
3. Continue for the deployment's longest continuous duty period, with no
   inter-request delay beyond the measured arrival process.
4. Report peak throughput, plateau throughput, time to plateau and the ratio of
   plateau to peak. Report p50, p95 and p99 time to first token **in the
   plateau window only**.
5. Record any operating-system-enforced frequency floor, suspension or
   termination as a **failure**, not as a data point.
6. Re-run the accuracy procedure inside the plateau window, not cold.
7. Repeat the whole procedure on a second unit of the same model, to separate
   unit variance from device-class behaviour.

**Part 4 — Re-certification triggers.** Operating-system version change;
platform model version change; runtime, backend or thread configuration change;
artefact digest change; enclosure or mounting change; duty-cycle change;
ambient envelope change. Not a date. Section 8.6 is the reason: the version
clock belongs to the platform vendor.

**Worked example — CARELINE, reception check-in terminal**

Two functions on one wall-mounted tablet in a corridor: read-back of the
patient's appointment details to the receptionist (currently proposed as
generated text) and drafting a structured arrival note for clinical review
(P-propose). Thresholds set by the clinic: p99 time to first token ≤ 1.5 s for
the read-back, because the patient is standing at the desk; plateau throughput
≥ 8 tokens/s; whole-document validity ≥ 0.98 for the arrival note, because a
note that is wrong in one field is rejected entire; memory headroom ≥ 1.5 GB
with the record system's client running.

| # | Threshold | Measured cold | Measured at plateau | Gate |
|---|---|---|---|---|
| 1 | p99 TTFT ≤ 1.5 s | 0.9 s | 2.3 s | **fail** |
| 2 | Plateau throughput ≥ 8 tok/s | peak 21.4 tok/s | 12.6 tok/s after 11 min, ratio 0.59 | pass |
| 3 | Whole-document validity ≥ 0.98 | 0.74 | 0.71 | **fail** |
| 6 | Memory headroom ≥ 1.5 GB | 1.9 GB | 1.1 GB with the client running | **fail** |
| 8 | Floor passes with model unavailable | — | pass | pass |

All figures in this table are **constructed**: composited from the ratios and
onset behaviour documented in the sustained-load cases of section 8.5, the
whole-document validity distribution of section 8.4 and the conditions schema
of section 8.3. They are labelled so because no measurement of this
configuration exists; the ordering is the teaching content and the numbers are
a specimen.

What the failures license is a re-cut rather than a retry. The read-back fails
at plateau and passes cold, so it is removed from the model entirely and
rendered from a deterministic template — a read-back of structured appointment
fields never needed generation. The arrival note fails on validity by a wide
margin, so it moves off the interactive path into a queue where a clinician
reviews a draft rather than a terminal emitting one, and the validity gate
becomes a review-acceptance measurement instead. Memory headroom fails only
with the client running, which is a scheduling fix. The certification is
therefore a pass for one function in one configuration and a refusal for the
design as proposed, which is the outcome a protocol is for.

**When not to use this.** Not for a hosted endpoint: that dependency is
measured by the intermittent-connectivity drill in unit 7, not here. Not for
microcontroller-class inference, which has its own audited benchmark and its
own duty cycles (unit 10). Not as an energy, power or carbon computation (unit
11) — power is recorded here only as a condition, and no energy figure in this
chapter is offered as a result. Not before the function has been placed in an
authority cell: a threshold set for an undefined function is a threshold about
nothing. And not with row 4 as a gate.

### ART-613-08-B — Benchmark-transfer interrogation checklist

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-11 ·
**Owner role:** the engineer who proposes to rely on the figure; signed off by
whoever owns the evidence column of the decision record ·
**Usable as-is:** yes ·
**Feeds:** ART-613-08-A (the conditions declaration), ART-613-01-A (unit 1),
the oral challenge.

One figure per sheet. The rule that makes it work: **any condition recorded as
unknown makes the figure Grade D for this deployment**, regardless of the
source's own standing, because an unrecoverable condition is an undisclosed
method.

**Blank form**

| # | Question | Answer from the source | Where in the source | Reproduced in our deployment? |
|---|---|---|---|---|
| 1 | What exactly was measured — tokens/s, TTFT, end-to-end, or a score? | | | |
| 2 | Which model artefact, by name, version and digest? | | | |
| 3 | Quantisation scheme and bits per weight? | | | |
| 4 | Runtime, backend and thread configuration? | | | |
| 5 | Prompt length and output length? Units stated, characters or tokens? | | | |
| 6 | Batch size and concurrency? | | | |
| 7 | Decoding parameters? | | | |
| 8 | Warm-up iterations, and are they in the reported figure? | | | |
| 9 | Delay between iterations? | | | |
| 10 | Thermal state at start; enclosure; ambient temperature? | | | |
| 11 | Duty cycle and total run length? | | | |
| 12 | Concurrent workload on the device? | | | |
| 13 | Number of runs, and is the variance reported? | | | |
| 14 | Who published it, and what do they sell? | | | |
| 15 | Is there a figure in the source that is bad for the publisher? | | | |
| | **Conditions recovered / total** | | | **Grade for this deployment** |

Question 15 is the credibility test: a source that reports only favourable
findings has not been shown to be dishonest, but it has not been shown to be
careful either.

**Worked example — MERIDIAN, a vendor figure for on-device summarisation**

A supplier offers "sub-second summaries on standard staff laptops" for
summarising attendance notes. Completing the sheet against the supplier's
published material recovers questions 1 and 5 partially (a time, no percentile,
prompt length unstated), 14 fully (the supplier sells the laptops), and nothing
else. Twelve of fifteen conditions unknown, including every thermal and
concurrency condition, and no variance. **Grade D for this deployment**: the
figure is retained in the decision record as a claim to be tested, never as an
assumed value, and ART-613-08-A row 1 is populated by local measurement
instead. The sheet took fifteen minutes and replaced an argument about
plausibility with a defensible line in the evidence column.

**When not to use this.** Not as a general credibility assessment of a source —
that is the evidence-grading protocol, and a source can be excellent and still
transfer nothing. Not for choosing a model or a quantisation level, which is
unit 3. Not on a figure nobody proposes to rely on; the sheet is for figures
entering a decision record.

### ART-613-08-C — Device, edge or hosted routing table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-11 ·
**Owner role:** the engineer accountable for the deployment, countersigned by
the records owner ·
**Usable as-is:** yes, after ART-613-01-A has eliminated the topologies the
constraint class forbids ·
**Feeds:** ART-613-08-A (each surviving route needs a certification),
ART-613-04-A (the cost model, unit 4), the studio decision record (unit 12).

The table routes **functions**, not organisations, and it eliminates rather
than scores. Its last column is mandatory: a route that removes one dependency
and acquires another has not removed a dependency, and the column is where that
is recorded rather than forgotten.

**Blank form**

| Function | Authority cell | Unit of acceptance | Consequence class | Binding threshold | Device | Edge | Hosted | Residual dependency of the chosen route |
|---|---|---|---|---|---|---|---|---|
| | | field / document / transaction | | | | | | |

**Worked example — LEDGERWORKS**

| Function | Authority cell | Unit of acceptance | Consequence class | Binding threshold | Device | Edge | Hosted | Residual dependency |
|---|---|---|---|---|---|---|---|---|
| Suggested coding of journal lines | P-propose | document (the entry) | financial, audited | whole-document validity ≥ 0.95 | eliminated — device-class validity unmeasured and the field-level score is not evidence (8.4) | candidate | candidate | hosted: endpoint availability on the propose path only; the floor passes without it |
| Narrative description on a posted entry | P-propose on the write path | transaction | financial, audited | the entry must commit without the model | eliminated | eliminated | eliminated — re-cut so the narrative is added after commit (unit 7) | none once re-cut |
| Searching supplier names across the ledger | P-read | field | low | p99 TTFT ≤ 2 s at plateau | candidate | candidate | candidate | device: platform model version clock, three live versions |
| Stocktake terminal reading handwritten counts | P-propose | field | inventory, reconcilable | plateau throughput ≥ 4 tok/s in a warehouse at 30 °C | candidate, subject to ART-613-08-A | candidate | eliminated — no wide-area link on the floor | device: thermal envelope and re-certification on OS change |

Two of the four functions are eliminated from the device route on measurement
grounds rather than on preference, one is eliminated from every route and
re-cut, and the two that survive carry named residual dependencies. That
distribution is the normal result and should not be read as hostility to the
device route.

**When not to use this.** Not as a procurement scoring sheet. Not before the
elimination table of unit 1, which removes the topologies the residency,
provability and continuity constraints forbid — this table assumes those rows
are already closed. Not for microcontroller-class functions (unit 10), whose
unit of acceptance and thresholds are different in kind. Not as a substitute
for the certification protocol: a route marked "candidate" here is a candidate
for measurement, not a decision.

## Appendix A613-08 — dated figures (perishable-12m for the platform rows, perishable-24m for the measurement rows; review by 2027-12)

| Quantity | Value | Grade, date | Case |
|---|---|---|---|
| Platform on-device model context window | 4,096 tokens per session, consumed by instructions, prompts, tool schemas and inputs and outputs, generable schemas and all responses | A as published, 2026-12 | CASE-apple-fm-docs |
| Platform model versions live in the field | three, aligned to operating-system bands | A as published, 2026-12 | CASE-apple-fm-docs |
| Platform model availability failure states | device not eligible; model not ready (downloading or other system reasons); unavailable for an unknown reason | A as published, 2026-12 | CASE-apple-fm-docs |
| Platform model size and format, vendor's own account | ~3B parameters, 2 bits per weight, quantisation-aware training | C, 2025, vendor technical report | CASE-apple-qat |
| Device-class hardware floor | NPU "capable of performing 40+ TOPs"; 16 GB DDR5/LPDDR5; 256 GB SSD/UFS; requirements "may change over time" | A as published, 2026-12 | CASE-copilotplus-threshold |
| Audited client benchmark conditions | warm-up iterations configurable and excluded from the score; `Delay` default 5 s between iterations for LLM scenarios; per-vendor model format and stack; base prompt set by default; greedy decoding, top-k 1 | A as published, 2026 | CASE-mlperf-client |
| Audited server interactive constraint | 450 ms 99th-percentile time-to-first-token constraint as the variant's definition | B, 2025-04, audited | CASE-mlperf-interactive |
| Accelerator scheduling tax, mobile | per-call overhead 8–22× operator time for lightweight operators; cross-backend fallback penalty ~1.5× | C, 2026 | CASE-npu-stagelevel |
| Hardware-attributable accuracy variation | up to 9 points accuracy and ~9,000 tokens response length from accelerator count, accelerator type and evaluation batch size | A, 2025 | CASE-fp-nondeterminism |
| Structured-extraction divergence | 27B model and closed reference: field 0.96, whole-document 0.52. Two 3.8B models: field 0.95, whole-document 0.01 and 0.03 under one strategy. 995 cases, 5 schemas, 22 open-weight variants | B, 2026, preprint, controlled | CASE-llmstructbench |
| Output-format sensitivity of extraction | changing only the output format: over 40% of entity mentions missed on one biomedical corpus | B, 2026, peer-reviewed, read as a rendering | CASE-ner-format |
| Quantisation aggregate effect | 8-bit formats close to lossless across one open-weight family; >500,000 evaluations | C, 2024, conflicted | CASE-kurtic-bf16 |
| Sustained-load degradation, handsets | degradation onset within two inferences on one device; operating-system frequency floor terminating inference after six runs on another; 20 warm iterations per device | C, 2026, renderings only | CASE-edge-sustained |
| Sustained-load degradation magnitude | reported as 44% (40.35 → 22.56 tokens/s) and as 41.5% by different renderings of one preprint — **no figure asserted** | C, 2026 | CASE-edge-sustained |
| Dedicated accelerator module stability | throughput coefficient of variation 0.04% | C, 2026, renderings only | CASE-edge-sustained |
| Throttled serving penalty, edge SoC | time to first token 2.43× baseline after prolonged throttling | C, 2026, rendering only | CASE-therme-throttle |
| Record-system downtime composition | 176 analysed episodes over six years; 145 (82%) impairments, 31 (18%) outages; median 152 min (IQR 86–269) | B, work 2011–2016 | CASE-ehr-downtime-cohort |
| Hosted default-tier commitment | "best-effort availability"; the only numeric target is on a legacy tier, unpurchasable and unsupported on the current model generation | A as published, 2026-12 | CASE-service-tiers |
| Quantisation ladder, local-inference project | ~24 types from ≈2.0 to 8.5 bits per weight | C, 2026, project documentation | CASE-llamacpp-quanttable |
| Rare-word degradation under aggressive quantisation | rare-word definitions fell 47.3% at a 3-bit rung; a counter-study finds a milder long-tail effect and defines the tail differently — **no direction asserted** | C, 2026 and C, 2025 | CASE-rareword-gguf, CASE-longtail-counter |

## Assessment notes

**8.1 Q1 (applied).** The deliverable is four items, and the fourth is the one
that separates a strong answer: the list of properties the documentation does
not publish. Look for the token ceiling stated with what consumes it (a student
who writes "4,096 tokens" without the tool schemas and the responses has not
read the page), for all three availability states including the unknown one,
for the version policy with the number of live versions, and then for an
honest admission that parameter count, quantisation scheme, memory footprint
and latency are absent. Full credit requires a cited page and a date, because
every one of these is perishable. An answer that supplies the missing
properties from a vendor research release without noting that the two documents
do not join has made exactly the error the section is about.

**8.1 Q3 (judgement drill).** No clean answer, and the marker should not reward
one. The three options differ in what they put at risk. Splitting across
sessions loses state that the documentation says is not conveyed, so the
reconciliation can contradict itself across chunks. On-device retrieval fits
the window and introduces an index whose staleness nobody has specified, which
on MERIDIAN is serious because the duplicate-student defect is exactly what
retrieval will reproduce. Refusal is defensible and is the only option with no
hidden cost, but it has to be argued from the function's consequence class
rather than from difficulty. Reward any answer that names the switching
condition; penalise an answer that assumes the 1,200-token version is
acceptable without saying who accepts it.

**8.2 Q1 (applied).** Three thresholds, each with a unit, a setter and a
measurement method. The common failure is to write the latency threshold
without a percentile, which makes it unmeasurable, or to set it from a guess
rather than from the patient standing at the desk. The accuracy threshold is
where answers thin out: a strong one states the unit of acceptance first — the
whole arrival note, not the fields — and only then a level. The memory
threshold must name the concurrent workload. An answer that reuses the
40-trillion-operations figure anywhere in the three rows has not understood the
section.

**8.3 Q1 (applied).** The sheet is the deliverable and the count is the result.
Expect between two and six conditions recovered from a typical published
figure, and expect the thermal and concurrency rows to be unknown. The marker
is looking for the student to apply the grading rule against their own
interest: having spent an hour on the sheet, the honest conclusion is usually
that the figure is Grade D for their deployment and cannot be used as an
assumed value. Credit question 15 answered seriously. An answer that recovers
few conditions and still carries the figure into the cost model has failed the
exercise however well the sheet is filled in.

**8.3 Q4 (discussion).** Genuine disagreement and three defensible positions.
The concession makes the figures *more* usable in one narrow sense — the
publisher has told you the direction of the bias, which an undisclosed method
does not — and less usable in the sense that matters, because a known direction
without a magnitude still supports no assertion. The third position, that it is
evidence about the publisher rather than about the figure, connects to the
credibility test and should be drawn out. Do not award the chapter's own view by
default; push students to say what additional disclosure would change the
grade.

**8.4 Q1 (applied).** Two numbers and a flip rate, not one number. The unit of
acceptance has to be defined before anything is scored, and on LEDGERWORKS the
defensible definition is the journal entry, because the trial balance nets at
entry level and a single wrong account makes the entry unpostable. Look for the
16-bit reference actually run, for the flip rate reported in both directions,
and for the artefact digest recorded. An answer that reports only the field
score, or only the difference in means, has reproduced the defect the section
documents.

**8.4 Q2 (judgement drill).** The strong answer refuses the binary. With
document-level 0.46 the function cannot be shipped as proposed, but the right
move is usually to change the unit of work — decompose the document into fields
that are individually acceptable, with a deterministic assembler and a
validator that rejects an incomplete set — rather than to abandon the device or
to ship at 0.46. The threshold at which the decision reverses must be stated in
document-level terms and must come from the records owner, not from the
engineer. Penalise an answer that proposes further prompt engineering without a
re-measurement plan.

**8.4 Q3 (discussion).** Live disagreement in the literature and the two
definitions are not reconcilable by argument. For a school management system
the better case is usually item popularity rather than token frequency, because
the records that matter are rare *as records* — the student with two
identifiers, the contested custody field — and their tokens may be common. A
strong answer says what would settle it: an evaluation set stratified by record
rarity rather than by token rarity, which is something the student can build
and nobody has published.

**8.5 Q1 (applied).** The report is four numbers and four conditions. Look for
the 30-minute period retained rather than discarded, for percentiles taken in
the plateau window only, and for the enclosure and ambient temperature recorded
before the run rather than reconstructed afterwards. Any
operating-system-enforced termination must be reported as a failure; a student
who averages through one has produced a figure that describes nothing. A second
unit is desirable and its absence should be stated, not hidden.

**8.5 Q2 (judgement drill).** All four levers are legitimate and they have
different owners, which is the point. Changing the function is the engineer's
to do and is usually right; changing the threshold requires the records owner
and is only honest if the original threshold was wrong rather than
inconvenient; changing the enclosure is cheap and is routinely overlooked;
changing the fleet is expensive and is somebody else's budget. Reward an answer
that identifies who must agree to each, and that states what evidence an
auditor would be shown. An answer that lowers the threshold without naming the
authority that may lower it should not pass.

**8.6 Q1 (applied).** Three functions, three routes, three residual
dependencies — and the marker should check that the residual column is
populated for every function routed to the device, because that is the column
students leave blank. Expect the version clock and the thermal envelope to
appear; expect at least one function to be eliminated from the device route on
the evidence of section 8.4 rather than on preference. An answer in which all
three functions move to the device has not used the table.

**8.6 Q2 (judgement drill).** The numbers are designed to make the move look
reasonable and the right answer is that they do not support it: 0.58 against
0.74 at whole-document level is a material loss on a financial-clinical record,
and two impairments in a quarter is a frequency with no denominator attached.
A strong answer separates the two quantities, proposes the hybrid in which the
hosted route serves the normal case and the device route serves the declared
degraded mode, and names the two accuracy declarations that follow. It also
says what to measure: impairment frequency and duration at the clinic's own
boundary, because no published figure supplies it.

**8.6 Q4 (discussion).** The regulation requires a declaration and does not
settle the two-mode case, so both positions are arguable. One declaration with
the worst-case figure is conservative, simple and penalises the hosted mode for
the device mode's limits. Two declarations are more informative and require the
instructions for use to tell a user which mode produced an output, which most
systems cannot currently do. Reward answers that notice the second option
imposes a provenance requirement on the record, and that connect it to the
logging obligation rather than treating it as a documentation question.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain / notes |
|---|---|---|---|---|---|---|---|---|
| CASE-apple-fm-docs | T1 (published vendor technical documentation) | A as documentation of the documented behaviour as published, consulted 2026-12-11; D for any performance, accuracy or quality claim | One platform vendor's on-device foundation-model framework documentation, read at source in this session across three documents of one documentation set. The technote states a context window of "4096 tokens per language model session" and that "All the input and response in the generation process contribute tokens to the context window of the current language model session, including instructions, all prompts, the information of tools (schemas, input, and output), `Generable` schemas, and all the model's responses"; that "Context window size is determined by model architecture and hardware limits. An on-device LLM running on your iPhone needs a relatively small context window to run efficiently"; that on exhaustion the framework "throws an [`.exceededContextWindowSize`] error, and the session won't be able to respond", with the remedy a new session which "doesn't convey the state of the original session"; a maximum of "3–5 tools"; and that a hard response-token limit "can lead the model to produce malformed results or grammatically incorrect partial responses like 'A cat is a small.'" It recommends splitting tasks across sessions and integrating retrieval. The class reference states that the vendor "periodically updates `SystemLanguageModel` in routine OS updates", that "Currently, there are 3 model versions" aligned to named OS bands, and three availability failure states — `.deviceNotEligible`, `.modelNotReady` ("because it's downloading or because of other system reasons") and "unavailable for an unknown reason". The version article directs developers to "test the prompts your app uses against the old and new model versions to check whether there are unexpected differences in output", to "handle behavioral changes", and states that "Because the older model is only included as part of the beta program, it's essential to produce a record of what output your prompt produces with the prior model"; its recommended route to fast updates and rollback is a server-side prompt fetch cached locally "so the latest updates are available when you want to prompt the on-device foundation model offline" | platform vendor, published developer documentation | as published | technote first published 2025-10-06, revised 2026-03-31; class reference and version article consulted 2026-12-11 | `developer.apple.com/tutorials/data/documentation/technotes/tn3193-…`, `…/documentation/foundationmodels/systemlanguagemodel.md`, `…/documentation/foundationmodels/updating-prompts-for-new-model-versions.md` — **primaries retrieved and read directly in this session**; this host was not on the fetch-verified list and is newly confirmed reachable | New key. **Three documents of one framework's documentation are treated as one case** per C12d, not split across keys to raise density. Quotations reproduce the source's own spelling (C6a). The vendor's documented remedy for the update path being a network dependency is this chapter's sharpest finding. Two placements (8.1 the constraint set; 8.6 the version policy and its server-side remedy) |
| CASE-copilotplus-threshold | T1 (published vendor hardware-certification terms) | A as documentation of the threshold as published, consulted 2026-12-11; D for any performance claim | One platform vendor's published hardware floor for a certified class of personal computer, read at source: "A compatible processor or System on a Chip (SoC) with an NPU capable of performing 40+ TOPs", "16 GB DDR5/LPDDR5", "256 GB SSD/UFS"; the class's features "require a neural processing unit (NPU) capable of 40+ trillion operations per second" to "function as intended"; "For example, devices with fewer than 16 GB of RAM or lower storage configurations are not Copilot+ PCs"; named processor families listed as what the class "currently includes"; some features restricted to devices "with Snapdragon® X Series processors"; some effects available at "10+ trillion operations per second (TOPS)"; available actions "vary by device, region, language and character set"; and "Specific features … may have additional hardware, software or other requirements", which "may change over time" | platform vendor, published product specification page | as published | consulted 2026-12-11 | `www.microsoft.com/en-gb/windows/windows-11-specifications` — **primary retrieved and read directly in this session** | New key. No measurement method, workload, precision, sequence length or duty cycle is stated for the operations-per-second rating anywhere on the page, which is the finding rather than a complaint. Quotations reproduce the source's own spelling. One placement (8.2) |
| CASE-mlperf-client | T1 (published benchmark design documentation and configuration schema) | A as documentation of the benchmark's documented design as published | The audited client benchmark's own repository documentation and configuration schema, read at source. Scenario fields include `Iterations`, `WarmUp` ("the number of warmup iterations to run the scenario for") and `Delay` ("the delay in seconds between each scenario iteration … the default value is 5 seconds for LLM and image-generation scenarios"); each hardware vendor path is an Execution Provider with "their own custom model format and stack dependencies"; prompts are selected as `base` (default), `ext` or `both`; the prompt template fixes decoding as greedy search with top-k 1, top-p 0.9 and stop-on-end-of-sequence; correctness mechanisms are a `ResultsVerificationFile` of `expected_tokens` and a `DataVerificationFile` of SHA-256 hashes; the `--ep-param` override "Marks the configuration as not tested by MLCommons"; `--skip-failed-prompts` allows a run to continue past failed prompts; reference models are named, spanning roughly 4B to 35B parameters. **Nothing in the documented configuration surface or command-line options defines a task-accuracy measurement** | benchmark consortium, published project repository | current `main` branch as of 2026-12-11 | repository documentation, consulted 2026-12-11 | `raw.githubusercontent.com/mlcommons/mlperf_client/main/README.md`, `…/docs/LLM_PROMPTS_GENERATION.md`, `…/data/prompts/llama_3_1_8b_instruct/template.json` — **primaries retrieved and read directly in this session** on the C16a route | New key. The repository README, the prompt-generation guide and the prompt template are one documentation set and one case per C12d. The extended prompt set's size is **not** asserted: secondary renderings disagree over whether its unit is characters or tokens, a factor of roughly four, and the primary read here does not give a figure. Two placements (8.3 the conditions the harness fixes; 8.5 the five-second delay and excluded warm-up as a thermal recovery procedure) |
| CASE-llmstructbench | P1 (benchmark construction and controlled evaluation, method published) | B — preprint reporting controlled measurement with a published method, per C2a | A 2026 benchmark of structured data extraction from natural-language messages that scores token-level accuracy and document-level validity as separate quantities: 995 test cases across five use cases each with its own schema at 199 cases apiece, 22 open-weight model variants from five families, five prompting strategies, with one closed model as reference. Reported divergence: a 27B model and the closed reference both at field-level 0.96 with whole-document validity 0.52; two 3.8B models at field-level 0.95 with whole-document validity 0.01 and 0.03 under one strategy; a 70B reasoning model still producing at least one wrong field in roughly half its runs. The open-weight scope is motivated by local deployability and **no quantisation or precision condition is reported** | academic | 2026 | arXiv:2602.14743, Feb 2026 | `huggingface.co/papers/2602.14743` — retrieved on the C16e route; the tool returned a structured summary rather than verbatim text, **so no sentence is quoted from it** and the figures are recorded as read from that retrieval | New key. The absence of precision as a variable is the chapter's gap statement and is a property of the instrument, not of the search. Two placements, both in 8.4, different aspects (the validity/accuracy divergence at device-class sizes; the absence of quantisation as a measured variable) |
| CASE-ner-format | P1 (controlled measurement of an output-format effect on extraction) | B — graded down from A under CANON C16: peer-reviewed venue but the primary host does not resolve in this container and the finding was read only as a search-index rendering | A peer-reviewed 2026 paper treating output format as a hyperparameter of named-entity extraction, reporting that on one biomedical corpus changing only the output format led a model to miss over 40% of entity mentions. Quantisation is not a variable in the study | academic | 2026 | EACL 2026 proceedings | `aclanthology.org` has no DNS answer in this container; search-index rendering of the proceedings page | New key. **Never presented as a primary reading.** Used for one aspect: format and precision are not separable unless both are held fixed. One placement (8.4) |
| CASE-edge-sustained | P1 (controlled device measurement under sustained load) | C — preprint; primary not retrieved on any available route, and renderings of it disagree on the headline magnitude | A 2026 sustained-load comparison across a single-board computer with a dedicated accelerator module, two flagship handsets and a laptop graphics processor, running 20 warm iterations per device and measuring throughput, latency, power and thermal behaviour. Reported: degradation onset within two inferences on one handset; an operating-system-enforced frequency floor terminating inference after six runs on the other; the dedicated module close to invariant with a throughput coefficient of variation of 0.04%; the authors' conclusion that plateau rather than peak throughput is the realistic ceiling for an always-on workload and that the gap between peak specification and sustained performance under thermal load remains poorly characterised | academic | 2026-03 | arXiv:2603.23640, Mar 2026 | `arxiv.org` has no DNS answer; `huggingface.co/papers/2603.23640` returned HTTP 404; search-index renderings only | New key, and the paper the volume's specification cites for edge measurement. **The magnitude is not asserted**: one rendering gives 44% (40.35 → 22.56 tokens per second) and another 41.5%, the primary cannot be opened here, and per CANON C13.12 a figure this run cannot trace to the source's own prose is not cited as one. The energy and per-token efficiency figures attributed to this paper belong to unit 11 and are **not** taken here. Two placements (8.5 the degradation onset and the termination; 8.5 the plateau doctrine and the stability contrast) |
| CASE-mobile-cots | P1 (controlled device measurement on commodity handsets) | C — preprint; primary not retrieved | A performance study of language models on commodity mobile devices reporting that only a few consecutive inference runs are sufficient to trigger processor frequency reduction from thermal throttling, with temperature and throughput tracked over 20 consecutive runs on a named handset and throughput fluctuating through the heating stage | academic | 2024 | arXiv:2410.03613, Oct 2024 | `arxiv.org` blocked; search-index renderings only | New key. Work date 2024, carried as a structural property: thermal mass and a frequency governor are properties of a physical device rather than of a model generation, and it is paired with 2026 material in the same section. An independent attestation of the direction, from a different group than `CASE-edge-sustained`. One placement (8.5) |
| CASE-melt-sustained | P1 (measurement framework with device measurements) | C — preprint; primary not retrieved | A mobile evaluation framework for language transformers that defines sustained performance as a device's ability to offer the same performance throughout the runtime of multiple inference requests, runs a 3-billion-parameter model over 50 prompts on one handset to locate where throughput falls, and concludes that continuous execution of such models remains elusive because both energy and thermal behaviour degrade the experience | academic | 2024 | arXiv:2403.12844, Mar 2024 | `arxiv.org` blocked; search-index renderings only | New key. Work date 2024, carried as structural for the same reason as `CASE-mobile-cots`. Third independent group attesting the direction; the three disagree on magnitude because they measure different windows, which is taught as a disagreement under C12h. One placement (8.5) |
| CASE-therme-throttle | P1 (controlled measurement on thermally constrained edge systems-on-chip) | C — preprint; primary not retrieved | A 2026 study of predictive thermal-headroom management for sustained inference on thermally constrained edge systems-on-chip, reporting that built-in throttling degrades serving performance once headroom is largely consumed, with time to first token reaching 2.43× its baseline after prolonged throttling | academic | 2026 | arXiv:2610.00267, Oct 2026 | `arxiv.org` blocked; search-index rendering only | New key. Used for one aspect: the serving-latency consequence of throttling, which the other sustained-load cases express as throughput. One placement (8.5) |
| CASE-npu-phasesplit | P1 (cross-layer measurement study across frameworks and backends) | C — preprint; primary not retrieved on any route | A 2026 cross-layer measurement of mobile language-model inference spanning five frameworks and three execution backends (host processor, graphics processor, dedicated accelerator), reporting a phase split in which the efficient backend depends on the inference phase, and material sensitivity to thread configuration, accelerator sleep latency and host polling intervals. The study states that no thermal throttling occurred in its runs because it targeted peak performance under controlled thermal conditions | academic | 2026-07 | arXiv:2607.05475, Jul 2026 | `arxiv.org` blocked; `huggingface.co/papers/2607.05475` returned HTTP 404; search-index renderings only | New key. **Its energy magnitudes are not taken**: they belong to unit 11. Used for the configuration-as-condition point and for the authors' own statement of their thermal scope, which is the honest form a published figure should carry. One placement (8.3) |
| CASE-npu-stagelevel | P1 (stage-level measurement on one named system-on-chip) | C — preprint; primary not retrieved | A 2026 stage-level analysis of mobile inference on one named flagship system-on-chip reporting a scheduling tax — per-call overhead of roughly 8 to 22 times the operator execution time for lightweight operators — and a cross-backend fallback penalty of about 1.5 times, which together erode the dedicated accelerator's advantage | academic | 2026-05 | arXiv:2605.27435, May 2026 | `arxiv.org` blocked; search-index renderings only | New key. Used for one aspect: the unit named in a certification threshold may not be the unit that executes the phase the deployment waits on. An independent attestation of the same direction as `CASE-npu-phasesplit`, from a different group; two attestations are recorded as two, not as a settled rate. One placement (8.2) |
| CASE-apple-qat | P4 (vendor technical report on its own model) | C — vendor technical report, method disclosed; no accuracy claim is taken | A roughly 3-billion-parameter on-device model compressed to 2 bits per weight with quantisation-aware training, with a balanced 2-bit value set | device vendor | 2025 | 2025 technical report (arXiv:2507.13575) | Reused from the volume ledger | Second placement in the volume; two remain. Used for the single aspect this unit adds: the vendor's framework documentation and the vendor's model description **do not join**, so a practitioner cannot name the component being certified. No performance claim is taken. One placement (8.1) |
| CASE-llamacpp-quanttable | P2 (project documentation of its own quantisation tooling) | C | The local-inference project's quantisation tool documentation: a ladder of roughly 24 types from about 2.0 to 8.5 bits per weight, with file sizes | open-source local-inference project | 2026 | consulted 2026-12 | Reused from the volume ledger | Third placement in the volume; one remains. Used for the aspect the earlier chapters left aside: on a device the artefact is a selection from two dozen candidate components, so "four-bit" names a region of a ladder and not a thing to be certified. One placement (8.1) |
| CASE-mamai-offline | P2 (documented implementation, named research group, released as a prototype) | C — preprint; primary not retrieved | A 2026 research prototype of an on-device medical retrieval and generation system for nurses and midwives, reported as running fully offline on commodity mobile hardware and evaluated at retriever, generator, end-to-end and latency layers | academic, East Africa deployment context | 2026 | arXiv:2606.29580, Jun 2026 | Reused from the volume ledger; `huggingface.co/papers/2606.29580` returned HTTP 404 again on retest in this session | Second placement in the volume; two remain. Cited for existence only; no figure is quoted because none was read at source. One placement (8.1) |
| CASE-mlperf-interactive | M2 (constraint definitions are documentation; any derived throughput figure is modelled relative to another workload) | B for the published constraint definitions; D for any vendor result read as a deployment figure | An audited benchmark suite's interactive variant of its large-model server scenario, defined by a 450 ms 99th-percentile time-to-first-token constraint | benchmark consortium and submitting vendors | 2025-04 | 2025-04 | Reused from the volume ledger | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used for the aspect the earlier chapters did not take: a threshold and the measurement it governs sit in one document in composable units, which is the form the device-class floor lacks. One placement (8.2) |
| CASE-sm-util-caution | P1 (profiling measurement) | C — preprint; primary not retrieved | Profiling analysis arguing that a single compute-occupancy percentage misleads for inference workloads, because a device can register as busy for reasons that do not bound the phase | academic | 2026 | arXiv:2609.12923 | Reused from the volume ledger | Second placement in the volume; two remain. Used for the aspect this unit adds: the same objection applies to an arithmetic-rate certification threshold, which is one number standing for a multi-phase workload. One placement (8.2) |
| CASE-bench-conditions | P4 (vendor engineering guidance) | C — method described, conflicted; citable narrowly for what the publisher concedes | Vendor engineering guidance stating that published inference latency figures are generally produced under favourable conditions | accelerator vendor | 2026 | 2026 | Reused from the volume ledger | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used as grading material only: the publisher conceding the rule the interrogation checklist enforces. No figure from it enters any threshold. One placement (8.3) |
| CASE-nvfp4-vendor | P4 (accelerator vendor claim about its own format) | D — supports no assertion; conflicted | Accelerator vendor claim of under 1% accuracy loss for its own 4-bit cache format against 16-bit and 8-bit baselines, with no task set or measurement conditions published | accelerator vendor | 2026 | 2026 | Reused from the volume ledger | Second placement in the volume; two remain. Used as grading material only, paired with `CASE-bench-conditions`. One placement (8.3) |
| CASE-fp-nondeterminism | P1 (controlled study) | A | Reasoning models under greedy decoding in bfloat16: accuracy swings up to 9 points and response-length swings up to about 9,000 tokens attributable to accelerator count, accelerator type and evaluation batch size; cause traced to floating-point non-associativity at limited precision | academic consortium | 2025 | NeurIPS 2025; arXiv:2506.09501 | Reused from the volume ledger | Third placement in the volume; one remains. Used for the aspect this unit adds: a device is a different accelerator at a different batch size, so some of the unrecovered conditions change accuracy rather than speed and the difference will be misdiagnosed as a quantisation effect. One placement (8.3) |
| CASE-kurtic-bf16 | P1 (controlled benchmark measurement across formats; not a deployment) | C — peer-reviewed venue, but the primary has not been retrieved by any wave of this run, and conflicted | More than 500,000 evaluations across one open-weight model family comparing 8-bit float, 8-bit integer and 4-bit weight-only quantisation, with 8-bit formats close to lossless in aggregate | vendor-affiliated academic authors | 2024–2025 | arXiv:2411.02355; ACL 2025 | Reused from the volume ledger | Third placement in the volume; one remains. **The three recovery percentages the specification attributes to this work (99.75%, 99.36%, 96.88%) remain unverified** — no wave of this run has opened the primary, and per CANON C13.11 they are carried as specification-sourced and unverified. No figure from them appears in this chapter, and the row is used only for the direction of the aggregate result. The authors' employer publishes the checkpoints, the compression library and a commercial serving distribution: conflicted, structurally. One placement (8.4) |
| CASE-flips | P1 (controlled benchmark measurement) | B for the definition and the method; C for the figures, the primary not having been retrieved | Defined a flip as an answer changing between correct and incorrect in either direction between baseline and quantised model, and measured the rate, establishing that a near-zero net delta is consistent with substantial two-way per-item change | Microsoft Research | 2024 | NeurIPS 2024; arXiv:2407.09141 | Reused from the volume ledger; primary not retrieved | Second placement in the volume; two remain. Work date 2024, carried as structural — the definition and the two-way property do not depend on a model generation — and paired with 2026 material in the same section. Used for the aspect a device certification needs: a records system is judged per record, so the per-item flip rate and not the mean is the quantity of interest. One placement (8.4) |
| CASE-rareword-gguf | P1 (controlled benchmark measurement) | C — preprint; primary not retrieved | Aggressively quantised small models: definitions of common words unchanged at a 3-bit rung while rare-word definitions fell 47.3% | academic | 2026 | arXiv:2610.04403 | Reused from the volume ledger | Second placement in the volume; two remain. Used for the device aspect: the device case is the aggressive-quantisation case and the small-model case at once, which is where the measured damage concentrates. One placement (8.4) |
| CASE-longtail-counter | P1 (controlled benchmark measurement) | C — preprint; primary not retrieved | Weight-only 3-bit and 4-bit methods found to have a milder impact on long-tail examples on two corpora, the opposite direction to the rare-word result; the two studies define the tail differently — token frequency against item popularity | academic | 2025 | arXiv:2506.12044 | Reused from the volume ledger | Second placement in the volume; two remain. Cited to teach the disagreement per C12h; no direction is chosen from the pair. One placement (8.4) |
| CASE-jsonschemabench | P1 (benchmark construction and evaluation) | C — primaries not retrieved | Structured-output benchmark work establishing that constrained decoding guarantees schema compliance given a schema, and that schema compliance alone is not task correctness. **No measurement of schema-conformance loss across quantisation levels** was located when the volume registered it, and none has been located since | academic | 2025–2026 | arXiv:2501.10868; a 2026 structured-output benchmark | Reused from the volume ledger | Second placement in the volume; two remain. Used for one aspect: the registered absence still stands, and the 2026 structured-extraction instrument sharpens the gap rather than closing it. One placement (8.4) |
| CASE-ehr-downtime-cohort | M1 (measurement of downtime incidence and its clinical effect in one named deployment, method published) | B — peer-reviewed venue, demoted from A on method per C2a: retrospective, single centre, with the authors' own statement of possible unmeasured confounding | Retrospective matched cohort of intraoperative record-system downtime: 2,047 incidents over six years, 1,854 excluded at a median duration of one minute, 176 analysed at a median 152 minutes (IQR 86–269), of which 145 (82%) were impairments and 31 (18%) outages | academic medical centre, inpatient surgery, United States | 2011–2016 | *JAMIA* 2019;26(10):928–933 | Reused from the volume ledger (primary read in full in unit 7 via `pmc.ncbi.nlm.nih.gov`) | Second placement in the volume; two remain. Work date 2011–2016, carried as a structural property of operated record systems and paired with 2026 material in the same section. Used for the aspect unit 7 established and this unit tests: the design target is the impairment, and on-device inference is offered as the remedy for it. One placement (8.6) |
| CASE-service-tiers | T1 (published commercial and technical terms) | A as documentation of the terms as published, consulted 2026-12; D for any availability or capacity claim | One frontier provider's service-tier documentation: the standard tier is the default with "best-effort availability"; the other tier "targets 99.5 percent uptime" but is headed "Service tiers are legacy", its capacity commitments "are no longer available for purchase", and its supported-model list excludes the provider's current generation | frontier model provider, published developer documentation | as published | consulted 2026-12 | Reused from the volume ledger (primary read in full in unit 7 via `platform.claude.com`) | Third placement in the volume; one remains. Used for one aspect: what the hosted route actually commits to, so that the gain from moving on-device is stated rather than assumed. One placement (8.6) |
| CASE-ukb-openweights | P1 (peer-reviewed evaluation at a named institution) | B | Peer-reviewed finding that privacy-preserving open-weight models were competitive with a closed frontier model on a clinical task, obtained on a single server with eight 80-gigabyte accelerators | university hospital, radiology and clinical text | 2024–2025 | 2025 | Reused from the volume ledger | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Spent deliberately on the aspect no earlier chapter took: the result is evidence about weights and licensing and not about a device class, and the substitution of the one for the other is the commonest error in this unit. One placement (8.6) |
| CASE-aiact-robustness | S1 (binding regulation) | A for the text as published, cited to the article | Article 15 of Regulation (EU) 2024/1689: high-risk systems are to achieve "an appropriate level of accuracy" and consistent performance over the lifecycle (15(1)); the levels of accuracy and the relevant accuracy metrics "shall be declared" in the instructions for use (15(3)); and systems "shall be as resilient as possible regarding errors, faults or inconsistencies" (15(4)) | European Union, binding regulation | in force | 2024 | Reused from the volume ledger (`artificialintelligenceact.eu/article/15/` read in unit 7; marked a secondary rendering of a primary instrument per CANON C16 v2.6, the strongest grade available in this container for EU law) | Registered S1 and **exempt from the density count and the placement ceiling** per C12o. Supports what is required, never what is done. Two placements (8.2 the declaration duty as the legal form of a threshold; 8.6 the two-mode declaration question), exempt from the ceiling |
| CASE-sp80053-contingency | S1 (binding standards catalogue) | A for the control text as published, cited to the control | NIST SP 800-53 contingency controls, parsed from the catalogue distribution in unit 7 with the `version` field checked and recorded as 5.2.0. Used here: CP-12 directs a system to "enter a safe mode of operation" that "restricts the operations that systems can execute"; CP-13 permits alternative mechanisms "when the primary means of implementing the security function is unavailable or compromised" while conceding "The mechanisms may be less effective than the primary mechanisms" | United States federal standards catalogue, binding on a class of systems | catalogue version 5.2.0, last modified 2026-10-22 | 2026-10-22 | Reused from the volume ledger (`raw.githubusercontent.com/usnistgov/oscal-content/…` parsed in unit 7) | Registered S1 and **exempt from the density count and the placement ceiling** per C12o. **No control number or title is introduced here that was not read from the parsed catalogue in unit 7**, per CANON C16h as corrected in v2.9a. One placement (8.6), exempt from the ceiling |
| CASE-device-arithmetic | P5 (constructed; composited from the ratios, onset behaviour and distributions documented in the cases of sections 8.3 to 8.5) | C — supports no empirical claim; it is a specimen | The CARELINE worked figures of ART-613-08-A: peak 21.4 and plateau 12.6 tokens per second at a ratio of 0.59 after 11 minutes, p99 time to first token 0.9 s cold against 2.3 s at plateau, whole-document validity 0.74 cold and 0.71 at plateau, memory headroom 1.9 GB falling to 1.1 GB with the record-system client running | constructed, this volume | 2026-12 | this chapter | ART-613-08-A v1.0 | **Excluded from the case-density count** as constructed and labelled as such in the artefact itself. The ordering of pass and fail is the teaching content; the numbers are a specimen and must not be reused as measurements |
| CASE-quant-structured-anecdotes-excluded | — | D — **excluded**, carries no claim | Two widely circulated accounts of quantised models failing to emit valid structured output: a vendor-community forum post reporting an 8-bit build failing across three retries on a denser input page where the 16-bit build succeeded, and a commercial blog reporting that 4-bit variants retain tool-call JSON validity while 1-bit collapses it | vendor developer forum; commercial blog | 2026 | 2026 | Search-index renderings only; no primary and no controlled method in either | **Excluded, and the exclusion stated in the body and in the handback.** Both would have strengthened section 8.4 and neither has a denominator, a controlled comparison or a stated method. Not a placement |

## Handback note

**Counts.** Body 4,889 words across six sections (800, 733, 790, 851, 872,
831); opening 150. Thirty-one register rows. Four are excluded from the density
count — two S1 rows of regulation and standards text exempt under C12, C12i and
C12o, one constructed arithmetic row, one row registered as excluded so a later
chapter does not adopt it — leaving twenty-seven counting cases: T1 ×4, M1 ×1,
M2 ×1, P1 ×16, P2 ×2, P4 ×3. Twenty-two of the twenty-seven are dated 2025-01
or later. Of the five that are not, three are carried as structural properties
of physical devices or of operated record systems, with current material beside
them in the same section, and two are 2024 quantisation measurements paired
with 2025 and 2026 studies. Eighteen keys are reused
from the volume ledger, eleven evidential keys are new. Three artefacts, three
kinds, all three usable as-is.

**Retired.** `CASE-mlperf-interactive`, `CASE-bench-conditions` and
`CASE-ukb-openweights` reach their fourth placement here and are exhausted for
the volume. The last was spent deliberately, on the one aspect no earlier
chapter took: an open-weight capability result obtained on eight 80-gigabyte
accelerators is not evidence about a device class, and the substitution is this
unit's commonest error.

**Primaries read directly.** One platform vendor's on-device framework
documentation (three documents, treated as one case under C12d); another
vendor's hardware-certification specification; the audited client benchmark's
own repository documentation, prompt-generation guide and prompt template; and
one 2026 structured-extraction benchmark retrieved on the preprint route. The
first and third are the chapter's foundations and neither was available to an
earlier chapter.

**Claims that could not be supported.** No sustained-load or duty-cycle
measurement for the certified personal-computer device class was located, and
the absence is stated in section 8.5 rather than papered over; the search
covered the audited benchmark's repository and documentation, mobile and edge
sustained-load preprints from 2024 to 2026, accelerator-vendor engineering
material and the certification page itself. No measurement of quantisation
effect on whole-document validity for a record-system task exists: the one
instrument built for the task does not vary precision. And the single magnitude
of one handset's sustained-load degradation is not asserted, because two
renderings of the one unreachable primary give 44% and 41.5% and this run does
not cite a figure it cannot trace to the source's prose.

**Thin evidence: record or search.** Both, and separably. The platform-
constraint half of this unit is Grade A from documentation read at source. The
certification half is a gap in the record: no audited device benchmark measures
task accuracy at all, and the sustained-load figure for the certified class has
not been published by anyone. That is why the chapter's deliverable is a
protocol that produces the missing figure.

**Conflicts and corrections.** The specification's Grade C marking for this
unit is **justified for the certification half and too pessimistic for the
constraint half**: three Grade A rows here are vendor and benchmark
documentation read at source, while every sustained-load row is Grade C from a
rendering. One amendment follows for the specification, recorded rather than
acted on: the unit's second clause pairs certification thresholds *with*
measured benchmarks as though a measured benchmark establishes a threshold, and
on the evidence it cannot — so the clause should read as a protocol for
generating the missing figure, which is what this chapter delivers. Two canon
items need recording. The three quantisation recovery percentages of C13.11 remain
unverified — this is the fourth wave to fail, and C13.11's own escalation
condition is therefore met. And the paper the specification cites for edge
measurement is the sustained-load study used in section 8.5; its primary is
unreachable on every route tried here, so the energy figures the specification
takes from it rest on the same renderings that disagree about its throughput
result.

**Blocked hosts.** `arxiv.org` and `aclanthology.org` remain without DNS.
`www.alphaxiv.org` is refused with HTTP 403 by the network policy — newly
confirmed. `huggingface.co/papers` returned 404 for four of six identifiers
tried, holding C16e's roughly-half rate. Newly confirmed reachable and not on
the fetch-verified list: `developer.apple.com` on its
`/tutorials/data/documentation/….md` paths, which serve full article and symbol
text and to which the `/documentation/….md` form 301-redirects; and
`raw.githubusercontent.com/mlcommons/mlperf_client/`, on both `main` and
`master`.

This note overruns the 150–350 band to keep the required items (C9c).
