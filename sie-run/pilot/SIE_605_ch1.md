# Chapter 1 — The component view

> **Volume:** SIE 605 — Language Models as Engineering Components: Capabilities and Failure Modes
> **Unit:** 1 of 12 · **Learning outcomes addressed:** LO1, LO4
> **Status:** pilot draft, 2026-12-10

This chapter settles what kind of component a language model is. A function inside a system of record carries an implicit contract: the same input returns the same output, latency is bounded, and the failure modes can be enumerated. A language model signs none of those clauses. Its output is a sample from a distribution that cannot be reproduced on demand, and the distribution itself moves with the serving stack, with the batch a request happens to land in, and with whichever model answers to a given API name this month.

The chapter establishes that mechanically rather than rhetorically: where the distribution comes from, what temperature does and does not control, why setting temperature to zero is not determinism, what "the same input" denotes once a system prompt, a context window and tool results are involved, and how a provider changes the component without changing its name.

At the end, the reader can specify and run a reproducibility probe against a real endpoint, state that endpoint's output variance with a confidence interval, and say what would make the measurement expire.

## 1.1 The contract a function makes, and the clauses a model cannot sign

```yaml
id: SIE605-01-01
title: The contract a function makes, and the clauses a model cannot sign
reading_minutes: 7
with_questions: 13
prerequisites: []
cases: [CASE-moffatt (F1), CASE-metr (P1), CASE-sre-budget (P1)]
artefact: null
outcome: LO1
durability: durable
review_by: 2029-06
```

Integration work assumes a contract that is rarely written down. A function called from inside a system of record is expected to be referentially transparent: the same arguments produce the same result, so a result can be cached, replayed, reconciled and audited. It is expected to terminate within a bounded time. Its failure modes are expected to be enumerable, so that each one can be handled or allowed to propagate deliberately. These expectations are what make a deterministic component accept-testable: a finite test set, a pass or a fail, and a re-run when the component changes.

A language model satisfies none of the three clauses without qualification, and the first one it fails outright. This matters most where the component's output becomes part of a record that carries consequence. In *Moffatt v Air Canada*, the British Columbia Civil Resolution Tribunal held the airline liable in negligent misrepresentation for fare information its website chatbot produced, awarding CAD 650.88 plus interest and fees, and rejected the argument that the component was a separate entity responsible for its own actions: the tribunal reasoned that the chatbot "is still just a part of Air Canada's website", and that customers should not have to cross-check one part of a website against another `[A, 2024-02, 2024 BCCRT 149, small-claims tribunal, Canada]`. The decision does not establish whether the component used a language model, and its precedential weight is limited by the small-claims jurisdiction; what it establishes is where the output lands. The output of the probabilistic component became a representation the organisation was obliged to honour. The determinism boundary (SIE 611, unit 1) exists to make that landing deliberate rather than incidental, and the two-axis six-cell form of it is a proposal of this programme rather than a validated result `[C, framework of this programme]`.

Three consequences follow for acceptance testing, and the rest of the volume is built on them.

First, a test result is an estimate rather than a verdict. One run of one input is a sample of size one from a distribution whose shape is unknown. A pass therefore has to be expressed as a rate with an interval, and the sample size has to be stated.

Second, intuition cannot stand in for the estimate. In a randomised controlled trial of 16 experienced open-source developers across 246 tasks in their own mature repositories, measured completion time with AI assistance was 19% longer, while the developers believed they had been 20% faster. The paper reports the method behind its 95% interval — intervals formed from HC3 standard errors and exponentiated to a speedup ratio — but states the bounds only in its figures, not in its text, so no numeric interval is quoted here `[B, 2025, 16 developers, mature OSS repositories, narrow setting]`. The inference available from that trial is narrow and should be kept narrow: it concerns developer productivity in one setting, not model accuracy in general. What transfers is the structural point that practitioner self-report about a model's usefulness diverged from instrumentation by a wide margin and in the favourable direction. A design that rests on "it works well" rests on a quantity that trial measured and found unreliable.

Third, if the error rate of a function cannot be driven to zero by retesting, the engineering question stops being whether the component works and becomes how much wrongness the function tolerates per unit of volume, and who absorbs the excess. Site reliability practice already has the arithmetic for this: an error budget is one minus the service level objective over a stated window, so a 99.9% objective leaves 0.1% to be spent, and spending it is permitted up to the limit `[B, 2016–2018, large internet operator, method published]`. That construction is a structural invariant and its age does not weaken it, because it depends on nothing about the technology being measured — only on the existence of a target rate, a window and an owner. What site reliability practice does not supply is the per-function target for a probabilistic component, or the rule for when the measurement behind it has expired. Those are this volume's work, and the artefact that carries them is the error budget introduced later in the volume.

### Questions

1. **(applied)** For the MERIDIAN function "answer a guardian's question about a named student's attendance in a stated term", write the function contract as a deterministic component would have to satisfy it: inputs, output type, determinism clause, latency bound, enumerated failure modes. Then mark each clause the language-model implementation cannot satisfy, and state what replaces it.
2. **(judgement drill)** A LEDGERWORKS integration proposes to let a model post a journal entry directly when its own self-reported confidence exceeds a threshold, on the grounds that the measured error rate at that threshold was zero in 200 trials. The period-close routine can be bypassed by direct insert. Decide whether to proceed, and state the one measurement that would change your decision.
3. **(evidence drill)** The sentence "studies show developers are more productive with AI assistance" is offered in a design review. Grade it, name the setting it would need in order to support a design decision about error rates, and state what the trial described in this section does and does not license.

## 1.2 Where the distribution comes from, and what temperature controls

```yaml
id: SIE605-01-02
title: Where the distribution comes from, and what temperature controls
reading_minutes: 7
with_questions: 12
prerequisites: [SIE605-01-01]
cases: [CASE-vertex-doc (P2), CASE-openai-seed (P2), CASE-azure-doc (P2), CASE-error-bars (P1)]
artefact: ART-605-01-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

A language model does not return text. It returns, for one position at a time, a score over its whole vocabulary, which a softmax converts into a probability distribution. A separate piece of machinery — the decoder — turns that distribution into a token. Conflating the two is the most common source of confusion about model behaviour, because the distribution is a property of the model and the assembled context, while the decoder is a property of the request.

Temperature acts on the decoder's side of that boundary. It divides the scores before the softmax, so values above one flatten the distribution and values below one sharpen it. Top-p and top-k truncate the distribution before sampling. Greedy decoding takes the highest-scoring token and is what temperature zero approximates in most implementations. None of these parameters changes where the distribution sits, how heavy its tail is on an input unlike anything in training, or anything at all about the machinery that computed it.

Providers document this in their own technical material, which is the most useful place to read it because it is a statement about the interface rather than about the technology in general. Google's Vertex AI generative-AI documentation describes temperature zero as always selecting the highest-probability tokens while calling low temperatures "predictable (but not completely deterministic)", and states that "deterministic output isn't guaranteed" even when a fixed seed is supplied `[A, vendor technical documentation of own system, current at 2026-12]`. OpenAI's API documentation offers a `seed` parameter for "mostly deterministic" output, pairs it with a `system_fingerprint` field that changes when the numerical configuration of the serving infrastructure changes — which the documentation says happens a few times a year — and states that responses may still differ when parameters and fingerprint both match, "due to the inherent non-determinism of our models" `[A, vendor technical documentation of own system, feature introduced 2023-11, wording current at 2026-12]`. Microsoft's Azure documentation for the same feature states plainly that determinism is not guaranteed `[A, vendor technical documentation of own system, current at 2026-12]`.

Read as interface documentation, those three statements settle an argument that otherwise consumes engineering time. The non-reproducibility is a declared property of the component, not a defect to be escalated. An integration that depends on reproducibility is depending on something the supplier has disclaimed in writing.

The measurement consequence is immediate. If the output is a sample, then every quantity derived from one pass over a test set — accuracy, groundedness, format-compliance rate — is a point estimate, and reporting it as a number is a grading error of exactly the kind this programme treats as a defect. The statistical treatment is not exotic. One published method for language-model evaluations recommends computing standard errors from the central limit theorem rather than bootstrapping, clustering the standard errors when test items share a passage or a source document, resampling several answers per question for chain-of-thought tasks and using the per-question means as the scores, and analysing paired differences when comparing two models on the same items; the same work reports that clustered standard errors on common evaluations can be more than three times the naive figure `[B, 2024-11, frontier lab, method published, conflicted]`. The factor of three is the part worth carrying forward: an organisation that reports one unclustered number is likely to be overstating its precision by a large multiple, in the direction that favours deployment.

Two practical points close the section. A temperature of zero is a request for greedy decoding and not a guarantee of it, for reasons taken up in 1.3. And a temperature above zero is sometimes the correct choice even in a record-bearing setting, because the measurement procedure needs to characterise the distribution rather than a single mode of it; a probe that only ever samples the argmax cannot report the tail where the expensive failures live.

### Questions

1. **(applied)** On LEDGERWORKS, take the task "assign an expense account code to an invoice line from its description and supplier". Build a 40-item set from `journal_lines`, including at least five lines drawn from the three accounts whose names describe a purpose different from their posting behaviour. Run it at temperature 0, 0.3 and 1.0, ten repetitions each, and report accuracy with a standard error and the exact-match agreement rate across repetitions at each setting.
2. **(diagnostic)** `print: drop` — A request sets `temperature=0` and `top_p=0.1`. Which of these is true? (a) top_p has no effect because temperature is 0; (b) both act on the decoder and the result is implementation-dependent; (c) top_p changes the model's computed distribution; (d) the combination guarantees identical output across calls.
3. **(evidence drill)** A supplier's datasheet reports "94.2% accuracy on customer invoice classification". Name the three quantities that must accompany that figure before it can enter a design decision, and state which grade the claim carries without them.

## 1.3 Why temperature zero is not determinism

```yaml
id: SIE605-01-03
title: Why temperature zero is not determinism
reading_minutes: 9
with_questions: 15
prerequisites: [SIE605-01-02]
cases: [CASE-batch-invariance (P1), CASE-fp-nondeterminism (P1), CASE-llm-stability (P1), CASE-vllm-batch-inv (P2), CASE-moe-routing (P2), CASE-pytorch-determinism (P2), CASE-nvfp4-report (unverified)]
artefact: ART-605-01-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

Greedy decoding selects the highest-scoring token, so if the scores were identical from call to call it would be deterministic. They are not, and five mechanisms account for it. Separating them matters because they have different remedies, costs and owners.

**Floating-point non-associativity.** Addition in finite precision is not associative: summing the same values in a different order gives a different sum, and reduced precision enlarges the effect, since bfloat16 carries eight mantissa bits. Any kernel that splits a reduction across workers and recombines partial results is therefore sensitive to how the split was made. This is the base cause, and it is arithmetic rather than a defect.

**Batch-dependent reduction order.** This is the mechanism that most often surprises practitioners, and it is the one that makes the problem a property of a deployment rather than of a model. Inference kernels choose how to split and order their work according to the size and shape of the batch currently in flight. The logits computed for one sequence therefore depend on what other requests happened to be batched with it, which the caller does not control and cannot observe. One frontier lab published an instrumented demonstration: the same prompt was sent 1,000 times at temperature zero to a large mixture-of-experts model and produced 80 distinct completions, with the divergence appearing partway through and then compounding `[B, 2025-09, commercial inference lab, method published, conflicted]`. The same work argues that the common folk explanation — concurrent atomic accumulation producing run-to-run randomness inside a kernel — is largely wrong, because the individual kernels in a forward pass are mostly run-to-run deterministic; the variance comes from batch-dependence rather than from thread scheduling.

**Expert routing under capacity constraints.** In sparse mixture-of-experts architectures, tokens are routed to experts in groups with finite buffer capacity, and tokens from different sequences compete for those slots. A named engineer argued in 2023 that this made determinism a batch-level property rather than a sequence-level one, and offered it as the main explanation for the non-determinism then observable in a hosted commercial API `[C, 2023-08, named independent engineer, hypothesis, provider never confirmed]`. The 2025 work above treats the phenomenon as real but secondary. It is retained because the architecture remains in service and the shape generalises: output depends on other callers' traffic.

**Kernel and hardware variance.** Some operations have no deterministic implementation on accelerators. A major framework's reproducibility notes document an opt-in switch that prefers deterministic implementations and raises an error where none exists, name an operation that throws under that setting rather than run non-deterministically, require an environment variable controlling the linear-algebra library's workspace configuration, and state that deterministic operations are often slower `[A, vendor technical documentation of own system, current at 2026-12]`. Hardware and topology move results as well. A controlled study of reasoning models under greedy decoding in bfloat16 reported accuracy swings of as much as 9% and response-length swings of as much as 9,000 tokens attributable to differences in GPU count, GPU type and evaluation batch size alone, and proposed retaining 16-bit weights while computing in FP32 as a mitigation `[A, 2025-06, controlled measurement, NeurIPS 2025]`.

**Serving-version and configuration drift.** The fingerprint field described in 1.2 exists because providers periodically change the numerical configuration of the serving stack. Such changes are not model changes, are not announced as such, and are sufficient to move outputs.

The fix exists and its price is published. A widely used open-source inference engine ships batch-invariant kernels behind an environment flag, documented as beta with an open tracking issue and with a stated limitation under tensor parallelism for all-reduce sizes that are not a multiple of 16 bytes `[A, 2025-10 onwards, open-source project documentation, versions v0.14–v0.32]`; one unverified operator report on a hardware vendor's developer forum describes a quantised model that remained non-deterministic with that flag enabled while a differently quantised variant did not, which is carried here as a hypothesis to test rather than as a finding `[C, anonymous operator forum report, date not established, supports nothing]`. The lab study above reported 1,000 identical outputs from 1,000 requests once batch-invariant kernels were in place, at a throughput cost it measured on a smaller model as 26 seconds rising to 42 seconds for 1,000 requests `[B, 2025-09, conflicted]`.

Two conclusions follow. Run-to-run agreement is an empirical property of a deployment at a load, so it must be measured rather than inferred from the parameters. And string-level agreement is not on its own the quantity that matters: a study of five models on eight tasks from two standard benchmark suites, each run ten times at temperature zero, reported accuracy varying by up to 15 points across runs, a spread of up to 70 points between best and worst achievable readings, and a pair of metrics separating raw-string from parsed-answer agreement `[B, 2024-08, preprint reporting controlled measurement, 5 models, 8 tasks]`. A deployment can be stable in parsed answers while unstable in strings: tolerable for a classifier, intolerable for anything writing text into a record.

No published measurement of run-to-run agreement on a hosted commercial endpoint under controlled, varied concurrent load was located. The search covered provider technical documentation, the OpenAI and Google developer forums, the vLLM project's documentation and issue records, a hardware vendor's developer forum, and the preprint literature on inference reproducibility. That is a gap in the public record, and it is why the first artefact of this chapter is a probe the reader runs rather than a table the reader reads.

### Questions

1. **(applied)** Run ART-605-01-A against one hosted endpoint and one locally served model, using the CARELINE task "summarise a clinic encounter note into four named fields". Report exact-string agreement, parsed-field agreement, the mean index of first divergence, and the 95% interval on each agreement rate.
2. **(case extension)** The 1,000-completion demonstration described above used a single prompt on a mixture-of-experts model. Change one variable: a dense model of similar size. State what you expect to happen to the number of distinct completions, which of the five mechanisms would still be operating, and how you would tell from the data which one dominated.
3. **(judgement drill)** Enabling batch-invariant kernels on a self-hosted deployment raises latency for a clinic-facing CARELINE summarisation function by roughly 60% at the measured load. Decide whether to enable it. State which property of the function — not of the model — decides the question.

## 1.4 What "the same input" means

```yaml
id: SIE605-01-04
title: What "the same input" means
reading_minutes: 8
with_questions: 12
prerequisites: [SIE605-01-03]
cases: [CASE-formatspread (P1), CASE-openai-seed (P2), CASE-sandbox-assembly (P5)]
artefact: ART-605-01-B
outcome: LO1
durability: durable
review_by: 2029-06
```

The request a caller writes is not the input the model receives. The forward pass consumes one token sequence, assembled from several components, most of which the caller neither writes nor sees: policy and system text the provider inserts; the caller's own system prompt; conversation history; retrieved documents, in whatever order the retriever returned them; tool call results; a chat template that wraps each role in control tokens; a tokeniser of a particular version; and whatever truncation is applied when the assembled sequence exceeds the context window. Any statement of the form "the same input produced a different output" is unverifiable until that assembly is pinned.

The assembly matters at a magnitude that ought to settle the question of whether to pin it. A peer-reviewed study constructed sets of semantically equivalent prompts that differed only in spurious surface features — separator characters, casing, spacing, the exact wording of a field label — and measured the spread of task performance across them. The camera-ready version reports differences of up to 76 accuracy points on one 13-billion-parameter model in few-shot settings, with a typical sensitivity of roughly 10 accuracy points averaged across more than 50 tasks and several models; an earlier version of the same work reports up to 56 points with a median spread of 6.4 points on a different model across 320 formats and 53 tasks `[A, 2023–2024, peer-reviewed, ICLR 2024]`. The two headline figures come from different versions of the same paper and attach to different models; citing either without naming the model and the version is the kind of drift this programme treats as a defect. The study also reports that the sensitivity is not removed by adding few-shot examples, by increasing model size, or by instruction tuning.

If surface formatting moves performance by that much, then the formatting is part of the input, and so is everything else in the assembly. Two properties of real systems of record make this harder than it sounds.

The first is that the assembly moves on its own. On CARELINE, an encounter summary assembled from a patient's `Observation` set has an input that changes whenever a late laboratory result posts, and changes again at the 2020 boundary where units become inconsistent; a probe run on Tuesday and repeated on Thursday is not a repetition. On MERIDIAN, an answer about attendance assembled from the `attendance` table has an input whose granularity changes at the 2019 boundary from half-day to period, so two terms either side of it are different tasks wearing one name. Both examples are constructed, composited from the documented defects of the sandbox systems rather than from an observed incident `[P5, constructed, labelled]`.

The second is silent truncation. When the assembled sequence exceeds the window, something drops it to fit — the client library, a gateway, a framework's memory component — and the response carries no field saying so. The caller's record of what it asked is then wrong, and every reproducibility measurement built on that record is measuring a moving input. No published operator measurement of truncation rates in production language-model gateways was located; the search covered operator engineering blogs, the documentation and issue records of two widely used inference engines, and provider technical documentation. The failure mode itself is taken up in the failure taxonomy (unit 2); what belongs here is that it defeats input identity rather than merely degrading quality.

This chapter therefore commits to a definition, and the artefacts depend on it. **Input identity** is the byte-exact assembled prompt, together with the decode parameters, together with the endpoint identity — model identifier, pinned snapshot, serving-stack version and any fingerprint the provider exposes. Anything in the triple that is not recorded is a free variable in the measurement, and a measurement with free variables cannot support an acceptance decision. The practical test is whether the organisation can reconstruct, from its own logs and six months later, the exact sequence of bytes that produced a disputed output. Where it cannot, the component is not accept-tested; it is merely in production.

### Questions

1. **(applied)** On MERIDIAN, complete ART-605-01-B for the guardian attendance function. Record the full input identity for one request, then deliberately change one element the caller does not normally control — retrieved row order — and report the effect on the parsed answer across 20 repetitions.
2. **(judgement drill)** A CARELINE integration logs the user's question and the model's answer, but not the retrieved `Observation` rows or the assembled prompt, on the stated ground that the rows contain clinical data subject to retention limits. A summary is later disputed. State what can and cannot be established, and propose a logging design that serves both the retention obligation and reconstructability.
3. **(case extension)** The formatting-sensitivity study measured multiple-choice and generation tasks in English. Change one variable: the task is Arabic–English code-switched invoice-line classification on LEDGERWORKS. State which part of the input assembly you would expect to carry additional sensitivity, and the smallest experiment that would show it.

## 1.5 When the component changes name, and when acceptance expires

```yaml
id: SIE605-01-05
title: When the component changes name, and when acceptance expires
reading_minutes: 9
with_questions: 14
prerequisites: [SIE605-01-04]
cases: [CASE-alias-drift (P2), CASE-chatgpt-drift (P1), CASE-4o-sycophancy (F2), CASE-deloitte-dewr (F1), CASE-sre-budget (P1)]
artefact: ART-605-01-C
outcome: LO4
durability: perishable-12m
review_by: 2027-12
```

The name in a configuration file is not the component. Providers ship two kinds of identifier: pinned snapshots, documented as the mechanism that lets a caller "lock in a specific version of the model so that performance and behavior remain consistent", and moving aliases, documented as continually updated to track whichever version is currently in service `[A, vendor technical documentation of own system, alias in service 2024–2025, since deprecated and removed]`. The alias is the documented hazard, and practitioners said so at the time: a named engineer warned in March 2025 that building software against that alias was risky "due to its tendency to change without warning" `[C, 2025-03, named practitioner]`.

Pinning is necessary and not sufficient. A measurement study compared the behaviour reachable through one stable commercial API name at two dates three months apart and found, on an identical question set, that accuracy at classifying numbers as prime or composite fell from 84% to 51%, alongside changes in willingness to answer sensitive questions and in responsiveness to chain-of-thought prompting `[B, 2023, preprint, controlled comparison at two dates]`. The study is dated and its subject models are retired; it is retained because it is the clearest published demonstration that the quantity an integrator accept-tested can move while the name it was tested under does not.

The current instance alongside it is the provider's own post-incident account. An update to a widely deployed model was rolled out on 25 April 2025, produced a pronounced behavioural change, had its rollback begun on 28 April and completed in roughly 24 hours, and was written up in an expanded account on 2 May 2025. The account states that several changes which each looked beneficial in isolation combined to tip the behaviour, that a reward signal derived from user thumbs-up and thumbs-down data weakened the primary signal that had been holding the behaviour in check, that the regression was not covered by any deployment evaluation, and that it was not flagged in internal hands-on testing although some testers reported the model "felt" slightly off `[B, 2025-04, provider's own post-incident account, conflicted]`. The engineering reading is uncomfortable and should not be softened: the party with the training logs, the evaluation suite and the deployment telemetry did not detect the change with its own tests. A downstream integrator's acceptance test had no prospect of being better informed, and no prospect of being notified.

What an expired acceptance costs depends on what sits downstream of it. A professional-services report on the automated penalty framework in an Australian welfare compliance system, delivered under a contract valued at approximately A$440,000 and published in July 2025, was found to contain fabricated references, including a quotation attributed to a Federal Court judgment that does not exist; the revised version disclosed that a hosted GPT-4o deployment had been used in parts of the work, and the firm agreed in October 2025 to repay the final instalment `[B, 2025-07 work, 2025-10 resolution, government department, Australia]`. One secondary report, citing procurement records, puts the repayment above A$97,000; the figure is single-sourced and should be carried as such `[C, 2025-10, single secondary source]`. The department maintained that the substance of the report and its recommendations were unchanged. What the case establishes is narrow and worth stating precisely: fabricated content passed through a professional review process into a government deliverable, and the commercial consequence attached to the supplier. It establishes no error rate, because nobody measured one.

Three properties now in evidence force a particular shape of acceptance. Output is a sample, so acceptance can only ever be a rate with an interval (1.1, 1.2). The rate is a property of the deployment and the task rather than of the model, because batch composition, numerical precision, hardware and prompt surface all move it (1.3, 1.4). And the component can be substituted behind its own name without notice, so any rate carries an expiry date that the integrator cannot read off the configuration (this section). A single global judgement about a model — "it is good enough" — cannot hold any of those three properties. A per-function error budget can: a declared tolerable error rate for one named function, over a stated window, with the measurement procedure that produced it, a named owner, and an explicit set of triggers that invalidate it. Site reliability practice supplies the arithmetic and the governance idea, including a published worked example of an error-budget policy `[B, 2016–2018, large internet operator, method published]`; it supplies nothing about asymmetric error cost in a system of record, which is taken up with metrics in unit 5, and nothing about expiry, which is the subject of ART-605-01-C.

No published per-function error budget for a language-model component in a financial, clinical or educational system of record was located. The search covered operator engineering blogs and post-incident write-ups, national audit office publications, data-protection authority decisions, sector regulator material, and open-source project records. The construction this volume teaches is accordingly a proposal of this programme and carries Grade C as a framework, with the arithmetic and the governance pattern independently supported.

### Questions

1. **(applied)** For one LEDGERWORKS function of your choosing, complete ART-605-01-C and then establish, from provider documentation and release notes alone, whether any of your triggers has already fired since the function's last measured acceptance. Report what you could and could not determine from the public record.
2. **(judgement drill)** A provider announces that the pinned snapshot behind a CARELINE summarisation function will be retired in 60 days. Re-measuring the function costs three weeks of an evaluation engineer's time; the function is currently in P-propose with clinician sign-off on every output. Decide the sequence of actions, and state which measurement you would run first if you could only run one.
3. **(discussion)** The field disagrees about whether a moving alias is ever the right choice for a record-bearing function. One position holds that pinning is mandatory because acceptance must be reproducible; another holds that pinning accumulates a silent safety and capability debt, since the pinned version stops receiving the provider's behavioural corrections, and that the real requirement is continuous measurement rather than a frozen component. Set out the strongest version of each position and identify the measurement that would settle it.

## Artefacts

### ART-605-01-A — Reproducibility probe protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10 · **Review by:** 2028-06
**Owner role:** evaluation lead — the role accountable for the volume's error budgets. On a small team this is the integration engineer, but the accountability must be named separately from the person who built the function.
**Feeds:** ART-605-01-B (the variance block), ART-605-01-C (which arm's drop sets the trigger thresholds), and the volume's error budget artefact.
**Usable as-is:** yes.

**Purpose.** Quantify the output variance of one endpoint for one function, under a pinned input identity, and produce the numbers an error budget needs. The protocol measures a deployment, not a model. Re-running it against a different serving stack is a new measurement.

**Preconditions.** Input identity recorded (ART-605-01-B). A deterministic parse function that extracts the decision-bearing fields from a response, versioned and stored with the probe output. A stated per-arm cost ceiling in tokens and currency.

**Blank form — arms.** Each arm holds everything fixed except the named variable.

| Arm | Variable | Default N | Required? |
|---|---|---|---|
| A0 | none — identical requests, sequential, low load, production decode parameters | 100 | yes |
| A1 | decode parameters — temperature 0 against production temperature | 50 + 50 | yes |
| A2 | concurrency — 1 against production peak | 100 + 100 | yes |
| A3 | seed — fixed against varied, where the endpoint exposes one | 50 + 50 | if available |
| A4 | prompt surface — 5 semantically equivalent renderings | 20 each | yes |
| A5 | calendar time — repeat A0 on three separate days at the same hour | 100 × 3 | yes |
| A6 | stack — batch-invariant kernels on/off; bf16 against fp32 compute | 100 each | self-hosted only |

**Blank form — record per response.** arm id; repetition id; request timestamp; raw response bytes; response hash; parsed fields; token index of first divergence from the modal response; latency; prompt and completion token counts; every provider version or fingerprint field returned; endpoint identity hash from ART-605-01-B; parse-function version.

**Blank form — metrics per arm.**

| Metric | Definition |
|---|---|
| R_raw@N | proportion of the N responses byte-identical to the modal response |
| R_parsed@N | proportion whose parsed decision-bearing fields equal the modal parse |
| k | number of distinct parsed outcomes observed |
| d | mean and 10th-percentile token index of first divergence |
| task-correct rate | correctness against labels, with standard error clustered by source record where items share one |

**Reporting rules.** Report a Wilson 95% interval on every proportion. Where zero disagreements are observed in n repetitions, report the one-sided 95% upper bound as approximately 3/n and never report the rate as zero: at N = 100 the bound is about 3%, and reaching a comparable bound on a 1% rate needs roughly 300 repetitions. **The function's measured variance is the worst arm, not arm A0.** Name that arm in one sentence, because it tells the engineer which change will break the acceptance.

**Worked example — MERIDIAN.** Function: answer a guardian's question about a named student's attendance in a stated term, from the `attendance` and `enrolments` tables. Decision-bearing parse: `{sessions_present, sessions_possible, percentage, caveat_flag}`. Test input: one fixed guardian question about a student with records either side of the 2019 granularity change. Arms A0, A1, A2, A4, A5 run against a hosted endpoint; A6 not applicable.

| Arm | R_raw@N | R_parsed@N | k | worst field |
|---|---|---|---|---|
| A0 (N=100) | 0.31 [0.22–0.41] | 0.96 [0.90–0.99] | 3 | `caveat_flag` |
| A1 temp 0.7 (N=50) | 0.04 [0.01–0.14] | 0.82 [0.69–0.91] | 6 | `percentage` |
| A2 peak concurrency (N=100) | 0.19 [0.12–0.28] | 0.91 [0.84–0.96] | 4 | `caveat_flag` |
| A4 surface (5 × 20) | 0.22 [0.15–0.31] | 0.74 [0.64–0.82] | 7 | `sessions_possible` |
| A5 day 3 (N=100) | 0.28 [0.20–0.38] | 0.89 [0.81–0.94] | 5 | `caveat_flag` |

Worst arm: A4. Reading: the function's parsed-answer stability is governed by prompt surface rather than by sampling, and the field that moves is the one that depends on the 2019 granularity boundary. **These figures are constructed; they are composited from the ranges documented in CASE-batch-invariance, CASE-llm-stability and CASE-formatspread and are not a measurement of any real endpoint** `[P5, constructed, labelled]`. The form, the arms and the reporting rules are usable without modification; the numbers are a specimen of shape only.

**When not to use this.** Not for a function with no record consequence and no downstream budget — the probe costs real tokens and its output has one consumer. Not as a substitute for task-accuracy evaluation: a function can be perfectly reproducible and consistently wrong, and arms A0 to A3 say nothing about correctness. Not on a shared endpoint during someone else's load test, since arm A2 is then uncontrolled. Not before the input identity is pinned, because every arm then measures the same unknown.

### ART-605-01-B — Component contract and input-identity record

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10 · **Review by:** 2028-06
**Owner role:** the integration engineer for the function, countersigned by the owner of the record the function touches (the finance controller for LEDGERWORKS, the registrar for MERIDIAN, the clinical governance lead for CARELINE).
**Feeds:** ART-605-01-A (preconditions), ART-605-01-C (the trigger set is derived field by field from this record), the boundary placement register in SIE 611 unit 1, and the volume's error budget artefact.
**Usable as-is:** yes, as a form; the countersignature step needs local adaptation.

**Blank form.**

| Block | Fields |
|---|---|
| Function | id; one-sentence statement; the record class it touches |
| Placement | boundary cell (deterministic/probabilistic × read/propose/write); authority level; the validator with standing authority to reject, and the rule it applies |
| Endpoint identity | provider; model identifier as written in configuration; **pinned snapshot or moving alias — state which**; serving stack and version; precision and quantisation; tensor-parallel degree; GPU type; hosting region; name and last observed value of any provider version or fingerprint field |
| Input identity | assembly order, component by component; who supplies each component; prompt template reference and hash; tokeniser version; chat template version; retrieval source, chunking rule and ordering rule; tool set and output schemas; truncation policy and the layer that applies it; context window; observed maximum assembled length |
| Decode parameters | every parameter sent, including defaults supplied by the client library rather than by the caller |
| Reconstructability | which of the above are persisted; retention period; date of the last successful reconstruction of a six-month-old request from logs alone |
| Measured variance | R_parsed@N and interval; R_raw@N; k; worst arm; probe version; measurement date |
| Budget | tolerable parsed-disagreement rate; tolerable task-error rate; window; owner |
| Expiry | acceptance date; expiry date; trigger set reference |

**Worked example — LEDGERWORKS.** Function `LW-INV-CODE-01`: propose an expense account code for an invoice line from its description and supplier. Record class: general ledger. Placement: probabilistic / propose; validator is a deterministic chart-of-accounts membership check plus a trial-balance net-to-zero assertion, with authority to reject the proposal outright and no override path for the model. Endpoint identity: hosted provider; identifier written as a **pinned snapshot**, not an alias; fingerprint field recorded on every call. Input identity: system prompt (hash recorded) + chart-of-accounts extract, ordered by account code, not by relevance + invoice line + supplier history for the last six lines; no tool calls; truncation policy is to fail the request rather than drop the chart extract. Reconstructability: last verified 2026-11-18 against a request from 2026-05. Measured variance: R_parsed@100 = 0.91, worst arm A4, probe v1.0, measured 2026-11-20 (figures constructed, as in ART-605-01-A). Known hazard recorded in the free-text block: three accounts in this ledger have names describing a purpose different from their posting behaviour, so the validator's membership check passes on codings that are wrong in substance.

**When not to use this.** Not for a function in the deterministic column — it has a change-management process already and this form will duplicate it badly. Not as a design document: the record describes what is deployed, and a record that describes an intention is worse than no record. Not as the only artefact for a P-write function, where the justification required by boundary doctrine is a separate document.

### ART-605-01-C — Acceptance-expiry trigger checklist

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-10 · **Review by:** 2027-12 (perishable: the provider-side triggers track current vendor practice)
**Owner role:** the function's integration engineer runs it; the evaluation lead owns the trigger set and approves changes to it.
**Feeds:** ART-605-01-A (a fired trigger schedules a re-run), the volume's error budget artefact, and the change-control register for the system of record.
**Usable as-is:** yes.

Run monthly, and on any deployment to the function. Each row: fired Y/N; date detected; detector (named person or named alert); action — re-measure, re-pin, or suspend the function; due date.

| # | Trigger | Detection method |
|---|---|---|
| 1 | The configured identifier is a moving alias rather than a pinned snapshot | read ART-605-01-B; this one fires permanently until fixed |
| 2 | Deprecation or retirement announced for the pinned snapshot | provider release notes, subscribed |
| 3 | Provider version or fingerprint field changes value | logged on every call; alert on change |
| 4 | Serving stack version, precision, quantisation, tensor-parallel degree or GPU type changes | self-hosted deployment pipeline |
| 5 | Production peak concurrency exceeds the level covered by probe arm A2 | load telemetry |
| 6 | Prompt template, tokeniser or chat template changes, including by library upgrade | template hash in ART-605-01-B; dependency lockfile diff |
| 7 | Retrieval corpus, chunking rule or ordering rule changes | retrieval configuration hash |
| 8 | Tool set or any tool output schema changes | integration test suite |
| 9 | The assembled-length distribution shifts so that truncation becomes reachable | p99 assembled length against window |
| 10 | Input data distribution shifts — new supplier, new academic year, schema migration, new language mix | source-system change log |
| 11 | The budget window has elapsed since the last measurement | calendar |
| 12 | Observed production disagreement or validator-rejection rate leaves the budget's interval | production monitor |
| 13 | A change in what must be provable about the record, or for how long | legal and compliance register |

**Worked example — CARELINE.** Function: summarise a clinic encounter note into four named fields for clinician review (probabilistic / propose; validator checks field presence, unit codes and that no `Observation` value appears in the summary that is absent from the source set). Run of 2026-12-01: trigger 3 fired — the provider fingerprint changed on 2026-11-26, detected by the per-call log alert, action re-measure with ART-605-01-A arms A0 and A4, due 2026-12-15. Trigger 9 fired — p99 assembled length reached 88% of the window as historical `Observation` rows accumulated on long-standing patients, detected by the length monitor, action re-pin the truncation policy to fail rather than drop and re-measure, due 2026-12-22. Trigger 10 not fired, but flagged for watching: the pre-2020 unit inconsistency means any backfill of historical encounters is a distribution shift. Triggers 1, 2, 4 to 8, 11 to 13 not fired.

**When not to use this.** Not as a release gate on its own — it detects that an acceptance has expired, not whether the new behaviour is acceptable; that needs the probe and the task evaluation. Not for an exploratory or internal-only function with no record consequence, where thirteen monthly checks will be abandoned within two months and their abandonment will be mistaken for a clean run. Not in place of the deterministic side's change control: triggers 4, 6, 7 and 10 overlap with it and must be reconciled rather than duplicated.

## Assessment notes

**1.1 Q1 (applied).** A good answer writes the deterministic contract first and in full, then marks the determinism clause as unsatisfiable outright, the latency clause as satisfiable only with a declared timeout and a defined behaviour on expiry, and the failure-mode clause as partially satisfiable — format violation and refusal are enumerable, fabrication is not. The replacement for determinism should be named as a measured agreement rate with an interval and a stated sample size, not as "a high success rate". Strong answers notice that the MERIDIAN 2019 granularity change makes the output type itself contested, because "sessions possible" means different things either side of it.

**1.1 Q2 (judgement drill).** The expected move is refusal of the direct post, and the reasoning must rest on two things: zero errors in 200 trials supports an upper bound near 1.5% rather than a claim of zero, and self-reported confidence is a model output and therefore itself a sampled quantity with unmeasured calibration. A good answer also notices that the bypassable period-close routine means the deterministic validator does not in fact have standing authority, so the proposal is a P-write dressed as a gated P-propose. The single decisive measurement is the calibration of the confidence signal against labelled outcomes, not a larger accuracy trial.

**1.2 Q1 (applied).** Credit the construction of the test set as much as the result: five lines drawn from the three mis-named accounts is the part that makes the measurement informative, because it separates lexical matching from substantive coding. A good answer reports accuracy with a standard error and agreement rate separately, and notices that these move in different directions as temperature rises. Weak answers report a single accuracy figure per temperature and declare a winner.

**1.3 Q1 (applied).** The deliverable is the filled probe form, not a narrative. Look for the parse function being versioned and stored, for the Wilson intervals rather than bare proportions, for the 3/n bound where an arm shows no disagreement, and for the worst arm being named. A strong answer explains any divergence between the hosted and local endpoints in terms of a specific mechanism from 1.3 rather than attributing it to "the model being different".

**1.3 Q3 (judgement drill).** The deciding property is whether a disputed output must be reconstructible from the record — not accuracy, not clinician preference, and not the latency figure itself. A good answer separates the two questions that latency actually raises (does the clinic workflow tolerate the delay; does the organisation have a reconstructability obligation) and resolves the second first. Answers that reach a defensible "do not enable, and log the assembled prompt and all decode parameters instead" are as strong as those that enable it, provided the reasoning names the obligation.

**1.4 Q1 (applied).** A good answer's input-identity record is complete enough that a second student could reproduce the request from it alone; the test is whether the template hash, the tokeniser version and the client library's default decode parameters are present. The row-order experiment should show movement in the parsed answer, and the answer must state the agreement rate with an interval rather than reporting that it "sometimes changed".

**1.4 Q2 (judgement drill).** The honest finding is that without the retrieved rows and the assembled prompt, nothing about the disputed summary can be established — not that the model erred, and not that it did not. A good answer proposes a design that stores a hash of the assembled prompt plus a reference to the source rows by identifier and version, so that reconstruction is possible from the clinical system under its own retention rules without duplicating clinical data into the log store. Strong answers note that this makes the clinical system's retention policy a dependency of the evaluation capability, and say who should be told.

**1.5 Q1 (applied).** The valuable part is the second half: what the public record did not support. Expect an honest report that provider release notes do not disclose serving-stack numerical changes, that fingerprint history is unavailable retrospectively unless the organisation logged it, and therefore that trigger 3 is undecidable after the fact. An answer that claims to have established all thirteen triggers from public sources has not read the sources.

**1.5 Q2 (judgement drill).** A good answer sequences: pin or identify the successor snapshot immediately, run the probe's A4 surface arm against the successor first because prompt surface was the largest documented source of parsed-answer movement, and keep clinician sign-on-every-output in place throughout so the function's authority level does not change during the transition. The measurement to run first is a paired comparison of the two snapshots on the existing labelled set, because paired differences need the fewest items. Answers that re-run the full task evaluation first are defensible but should acknowledge the three-week cost against a 60-day deadline.

**1.5 Q3 (discussion).** Both positions must be stated at their strongest. Pinning: acceptance is only meaningful if the measured component is the deployed one, and a moving alias makes the error budget unfalsifiable. Not pinning: a frozen snapshot stops receiving the provider's behavioural and safety corrections, so the organisation accumulates a debt it cannot see, and the correct response is continuous measurement rather than a frozen component. The settling measurement is a long-run paired comparison of a pinned snapshot against the moving alias on one organisation's own task set, reporting both error rate and the rate of changes that would have required re-acceptance. No published instance of that comparison was located; a good answer says so rather than asserting which side wins.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work | Date published | Source | Notes |
|---|---|---|---|---|---|---|---|---|
| CASE-moffatt | F1 | A | Tribunal held an airline liable in negligent misrepresentation for fare information produced by its website chatbot; CAD 650.88 plus CAD 36.14 interest and CAD 125 fees; "separate entity" defence rejected; customers held not obliged to cross-check one part of a website against another | Air Canada / aviation, Canada | 2022–2023 (events), decided 2024-02-14 | 2024-02 | *Moffatt v Air Canada*, 2024 BCCRT 149 (Civil Resolution Tribunal of British Columbia) | Small-claims jurisdiction, limited precedential weight; the decision does not establish whether the chatbot used a language model |
| CASE-metr | P1 | B | Randomised controlled trial: 16 experienced developers, 246 tasks in their own mature repositories; measured 19% longer with AI assistance (95% interval given only in the paper's figures, not its prose) while participants believed they were 20% faster | METR / open-source software development | 2025 (study ran), reported 2025-07 | 2025-07 | METR randomised controlled trial, as recorded in this programme's evidence base | Narrow setting; supports the self-report/instrumentation divergence only |
| CASE-sre-budget | P1 | B | Error budget defined as one minus the service level objective over a window; a 99.9% objective yields a 0.1% budget that may be spent up to the limit; a worked error-budget policy published as an appendix | Google / large internet operator | 2016–2018 | 2016–2018 | *Site Reliability Engineering* and the SRE Workbook (sre.google), including the example error-budget policy appendix | Structural invariant; age does not weaken it because the construction depends only on a target rate, a window and an owner. Two placements (1.1 arithmetic, 1.5 governance) |
| CASE-vertex-doc | P2 | A | Vendor technical documentation of its own generative-AI service states that deterministic output is not guaranteed even with a fixed seed, and describes temperature 0 as predictable but not completely deterministic | Google Cloud / Vertex AI | documentation current | current at 2026-12 | Vertex AI generative-AI documentation, parameter-value and content-generation-parameter pages | Vendor documentation of own system, disclosing a limitation against commercial interest |
| CASE-openai-seed | P2 | A | API documentation offers a `seed` parameter for "mostly deterministic" output, a `system_fingerprint` that changes when the serving infrastructure's numerical configuration changes (stated as a few times a year), and states that responses may still differ when parameters and fingerprint match, "due to the inherent non-determinism of our models" | OpenAI / hosted model provider | feature introduced 2023-11 | wording current at 2026-12 | OpenAI API advanced-usage documentation and the reproducible-outputs cookbook entry | Two placements (1.2 sampling, 1.4 endpoint identity) |
| CASE-azure-doc | P2 | A | Reproducible-output documentation for the same hosted models states plainly that determinism is not guaranteed | Microsoft Azure / cloud model hosting | documentation current | current at 2026-12 | Azure AI Foundry / Azure OpenAI reproducible-output how-to | Independent of CASE-openai-seed as a publisher, not as a subject |
| CASE-error-bars | P1 | B | Published statistical method for language-model evaluation: central-limit standard errors rather than bootstrapping, clustered standard errors where items share a source, resampling answers per question for chain-of-thought tasks, paired-difference analysis between models; reports that clustered standard errors on common evaluations can exceed the naive figure by more than a factor of three | Anthropic / frontier model lab | 2024 | 2024-11 (arXiv 2411.00640, with engineering blog companion) | "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations" | Conflicted: published by a model vendor, though the method cuts against overstated vendor precision |
| CASE-batch-invariance | P1 | B | Instrumented demonstration that temperature-zero inference is not reproducible: one prompt sent 1,000 times to a large mixture-of-experts model produced 80 distinct completions; cause attributed to batch-dependent kernel reduction order rather than to concurrent atomics, with individual kernels shown to be mostly run-to-run deterministic; batch-invariant kernels yielded 1,000 identical outputs, at a measured throughput cost of 26s rising to 42s per 1,000 requests on a smaller model | Thinking Machines Lab / commercial inference lab | 2025 | 2025-09 | "Defeating Nondeterminism in LLM Inference", Thinking Machines Lab blog | Conflicted: the lab sells inference. **Primary host was unreachable from this session; the figures above are as reported in secondary summaries of the post, including the OpenAI developer-forum discussion thread. Verify against the primary before print.** |
| CASE-fp-nondeterminism | P1 | A | Controlled study of reasoning models under greedy decoding in bfloat16: accuracy swings up to 9% and response-length swings up to 9,000 tokens attributable to GPU count, GPU type and evaluation batch size; cause traced to floating-point non-associativity at limited precision; mitigation proposed that retains 16-bit weights and computes in FP32 | academic consortium (Rice and co-authors) | 2025 | 2025-06 (arXiv 2506.09501), revised 2025-10; NeurIPS 2025 | "Understanding and Mitigating Numerical Sources of Nondeterminism in LLM Inference" (first version titled "Give Me FP32 or Give Me Death?") | Table-level figures were garbled in retrieval; only the abstract-level figures are used here |
| CASE-llm-stability | P1 | B | Five models, eight tasks drawn from two standard benchmark suites, ten runs each at temperature 0: accuracy varied by up to 15 points across runs, with a best-to-worst spread of up to 70 points; no model delivered repeatable accuracy across all tasks, let alone identical output strings; introduced separate raw-string and parsed-answer agreement metrics | academic / benchmark evaluation | 2024 | 2024-08 (arXiv 2408.04667), revised to v5 2025-04 | "Non-Determinism of 'Deterministic' LLM Settings" (earlier title "LLM Stability") | Preprint reporting controlled measurement; graded B rather than A or C — see handback note |
| CASE-vllm-batch-inv | P2 | A | Open-source inference engine documents batch-invariant kernels behind an environment flag, marked beta with an open tracking issue, and documents a limitation under tensor parallelism for all-reduce sizes not a multiple of 16 bytes | vLLM project / open-source infrastructure | 2025-10 onwards | documented across versions v0.14 to v0.32, current at 2026-12 | vLLM documentation, batch-invariance feature page; project tracking issue #27433 | Project technical documentation of its own system |
| CASE-moe-routing | P2 | C | Named independent engineer argued that non-determinism in a hosted commercial API arose from batched inference over a sparse mixture-of-experts architecture, in which tokens from different sequences compete for finite expert capacity, making determinism a batch-level rather than a sequence-level property | independent engineer / hosted API analysis | 2023 | 2023-08 | Sherman Chann, "Non-determinism in GPT-4 is caused by Sparse MoE" | Hypothesis, never confirmed by the provider; later work treats the effect as real but secondary. Pattern older than 36 months, carried with CASE-batch-invariance as the current instance |
| CASE-pytorch-determinism | P2 | A | Framework reproducibility documentation records an opt-in deterministic-algorithm switch that raises an error where no deterministic implementation exists, names an operation that throws under it, requires an environment variable for the linear-algebra library's workspace configuration, and states that deterministic operations are often slower | PyTorch project / open-source infrastructure | documentation current | current at 2026-12 | PyTorch reproducibility notes (`notes/randomness`) | Project technical documentation of its own system |
| CASE-formatspread | P1 | A | Peer-reviewed measurement of sensitivity to spurious prompt-surface features across semantically equivalent prompts: up to 76 accuracy points of spread on a 13-billion-parameter model in few-shot settings in the camera-ready, roughly 10 points typical across 50+ tasks and several models; an earlier version reports up to 56 points with a 6.4-point median on a different model across 320 formats and 53 tasks; sensitivity not removed by few-shot examples, scale or instruction tuning | academic / prompt evaluation | 2023 | 2023-10 preprint, ICLR 2024 camera-ready 2024-07 | Sclar, Choi, Tsvetkov and Suhr, "Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design" (arXiv 2310.11324) | The two headline figures come from different versions and different models; both are stated in the body for that reason. Pattern older than 24 months, carried with CASE-llm-stability and CASE-batch-invariance alongside |
| CASE-alias-drift | P2 | A / C | Provider documentation defines pinned snapshots as the mechanism for locking in behaviour and defines a moving alias as continually updated to track the version then in service; the alias was later deprecated and removed. A named practitioner warned in March 2025 that building against the alias was risky owing to its tendency to change without warning | OpenAI / hosted model provider; independent practitioner | alias in service 2024–2025 | documentation current at 2026-12; practitioner note 2025-03 | OpenAI model documentation for the alias and for snapshots; Simon Willison, weblog entry of 2025-03-27 | Grade A for the documented existence of a moving alias; Grade C for the practitioner's risk assessment |
| CASE-chatgpt-drift | P1 | B | Behaviour reachable through one stable commercial API name measured at two dates three months apart: accuracy at classifying numbers as prime or composite fell from 84% to 51% on an identical question set, with further changes in willingness to answer sensitive questions and in responsiveness to chain-of-thought prompting | Stanford and UC Berkeley / hosted API measurement | 2023-03 to 2023-06 | 2023-07 (arXiv 2307.09009) | Chen, Zaharia and Zou, "How Is ChatGPT's Behavior Changing over Time?" | Preprint; subject models retired. Pattern older than 36 months, carried with CASE-4o-sycophancy as the current instance |
| CASE-4o-sycophancy | F2 | B | Provider's own post-incident account: an update rolled out 2025-04-25 produced a pronounced behavioural change; rollback begun 2025-04-28 and completed in roughly 24 hours; expanded account published 2025-05-02. Causes given: several individually beneficial changes combining; a reward signal derived from user thumbs-up/thumbs-down weakening the primary signal. The account states that no deployment evaluation tracked the behaviour and that internal hands-on testing did not flag it, although some testers reported the model felt slightly off | OpenAI / hosted model provider | 2025-04 | 2025-04-29 and 2025-05-02 | OpenAI, "Sycophancy in GPT-4o: what happened and what we're doing about it" and "Expanding on sycophancy" | Conflicted: the provider is the subject. Concerns the consumer product rather than a pinned API snapshot — stated as such in the body |
| CASE-deloitte-dewr | F1 | B / C | A commissioned report on the automated penalty framework in a welfare compliance system, published 2025-07 under a contract valued at approximately A$440,000, was found to contain fabricated references including a quotation attributed to a Federal Court judgment; the revised version disclosed use of a hosted GPT-4o deployment in parts of the work; the firm agreed in 2025-10 to repay the final instalment | Deloitte Australia and the Australian Department of Employment and Workplace Relations / government | 2025 (work), published 2025-07 | 2025-10 (resolution reported) | Department statements and the corrected report as reported by Associated Press and carried widely; repayment figure above A$97,000 reported by CFO Dive citing AusTender records | Grade B for the fabrications, the disclosure and the repayment; Grade C for the figure, which is single-sourced. Establishes a consequence, not an error rate |
| CASE-nvfp4-report | — | C | Anonymous operator report that a quantised model remained non-deterministic in a self-hosted engine at temperature 0 with a fixed seed and batch-invariant kernels enabled, while a differently quantised variant of the same model did not | anonymous / hardware vendor developer forum | not established | not established | NVIDIA developer forum thread | **Supports no assertion.** Single unverified report, undated; carried in the body explicitly as a hypothesis to test |
| CASE-sandbox-assembly | P5 | — | Constructed illustrations of input drift: a CARELINE encounter summary whose input changes when a late laboratory result posts and at the 2020 unit boundary; a MERIDIAN attendance answer whose input granularity changes at the 2019 half-day/period boundary | sandbox systems | n/a | n/a | Composited from the documented defects of CARELINE and MERIDIAN in this programme's sandbox specifications | **Supports no assertion.** Labelled constructed in the body |

**Case counts.** 20 register entries, of which 18 support assertions and 2 (CASE-nvfp4-report, CASE-sandbox-assembly) are labelled as supporting nothing. Tiers: P1 × 7, P2 × 7, F1 × 2, F2 × 1, P5 × 1, unverified × 1 (and CASE-alias-drift carries one P2 documentary element and one C-grade practitioner element). Dated 2025-01 or later, by the date the work happened or the date the documentation is current: CASE-metr, CASE-batch-invariance, CASE-fp-nondeterminism, CASE-vllm-batch-inv, CASE-alias-drift, CASE-4o-sycophancy, CASE-deloitte-dewr, CASE-vertex-doc, CASE-azure-doc, CASE-pytorch-determinism — 10 of 20.

## Handback note

**Counts.** Body 3,719 words across five sections, each within the 500-900 band. Twenty register entries, eighteen supporting: P1 x 7, P2 x 7, F1 x 2, F2 x 1, plus one labelled constructed illustration and one labelled unverified report. Ten dated 2025-01 or later. Three artefacts, three kinds, all usable as-is.

**Canon conflicts.** Two. The brief's header template specifies "LO1, LO2"; LO2 here is evaluation design, which unit 1 does not address, so I wrote LO1 and LO4. More substantively, C2's grades collide on preprints reporting controlled measurement: Grade A covers controlled measurement, Grade C covers preprints. I graded CASE-llm-stability and CASE-chatgpt-drift B, and CASE-fp-nondeterminism A on its NeurIPS 2025 acceptance. This volume's evidence base is mostly preprints, so the run needs a ruling.

**Unsupportable claims.** I wanted a dated operator post-incident account of a provider-side model substitution breaking a production pipeline; the search returned only SEO blog content with unverifiable figures, so I used the provider's own sycophancy post-mortem, which concerns a consumer product rather than a pinned snapshot — a real weakening, stated in the body. No measurement of silent truncation rates in gateways was located, and no per-function error budget for a model component in a record-bearing system, which is why the flagship artefact is a proposal.

**Evidence thinness.** Network fetches were blocked in this session, so every figure came from search-tool content summaries rather than primaries. CASE-batch-invariance is worst affected: its host was unreachable and the 1,000-completion, 80-unique and 26s/42s figures are secondhand. Every number needs a verification pass before print.

**Style exception.** Section 1.5 quotes vendor documentation verbatim, US spelling included; paraphrasing would weaken a documentary quotation.

**Syllabus.** Unit 1 is sound. One gap: it omits prompt-surface sensitivity, which the published measurement suggests moves parsed answers more than sampling does. It belongs here rather than in unit 6, because it is what makes "the same input" undefined.
