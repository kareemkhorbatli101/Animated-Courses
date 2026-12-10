# Chapter 5 — Caching and context economics

> **Volume:** SIE 613 — Deployment Topologies: Local, Hybrid and External Inference
> **Unit:** 5 of 12 · **Learning outcomes addressed:** LO2 (total-cost model with
> sensitivity analysis, including caching effects and context length), LO1
> (topology decision record stating assumptions, evidence and what would change
> the decision)
> **Status:** draft, 2026-12-10

Unit 4 built a cost model whose dominant terms were utilisation and approver
hours. This chapter attacks the term that model treated as a price: the
effective cost of a token. Four mechanisms travel under the word caching, only
one of them has a published price, and that price is a contract term with a
date rather than a property of the hardware. The chapter establishes what a
cache hit costs, what breaks a cache, why a cache is shared storage and
therefore an isolation question before it is a cost question, how context
length moves the billed and the effective curves in opposite directions, and
why an agent is a distribution of token counts rather than a token count. By
the end of it the reader can populate the cache and context lines of the cost
model from measurement, state the hit rate at which a decision reverses, and
say what the cache is a copy of and who else can reach it.

## 5.1 Four things called caching, and the one with a published price

```yaml
id: SIE613-05-01
title: Four things called caching, and the one with a published price
reading_minutes: 8
with_questions: 13
prerequisites: [SIE613-02-03, SIE613-04-01]
cases: [CASE-cache-terms (T1), CASE-mooncake-pd (P1), CASE-semcache-categories (P1)]
artefact: ART-613-05-A
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

A cache is a copy of work already done, held where the next request can reach
it. Four distinct mechanisms travel under the word in inference systems, and
conflating them is the commonest defect in a cost model.

The first is the serving engine's key-value cache: the attention state of
tokens already processed, held in accelerator memory and, where the engine
supports it, reused across requests that share a prefix. That cache is a
memory constraint rather than a billing line, and its arithmetic is the
key-value cache capacity calculation (unit 2). It can nonetheless be the
organising principle of an entire architecture: a peer-reviewed
prefill–decode disaggregation serving a large commercial service is built
around the cache rather than around the model, and reported handling 115% and
107% more requests on two named accelerator clusters when trace replays stood
in for live traffic [B, 2024–2025, peer-reviewed, replayed traces]. The second
is the provider-side prompt cache: the same reuse exposed as a priced
contractual facility. The third is a semantic or response cache, which answers
a request from the stored answer to a *similar* request. The fourth is not a
cache and is regularly mistaken for one — resending the conversation on every
turn, which reprocesses the same tokens and bills them again.

Only the second has terms a reader can hold a supplier to, so it is the only
one that belongs in a cost model as a price. One frontier provider's published
caching documentation, consulted on 2026-12-10, states the arithmetic
completely: a cache write costs 1.25 times the base input price at a
five-minute lifetime and 2 times at a one-hour lifetime, a cache read costs
0.1 times the base input price on most of its models and 0.05 or 0.025 times
on named recent ones, and the facility therefore pays for itself "after one
cache read" at the shorter lifetime and after two at the longer [A, as
published, consulted 2026-12; D for any saving claim].

That last sentence is the structurally interesting one, and it is why this unit
sits where it does in the volume. Every other break-even in SIE 613 is counted
in months or years — hardware against tokens, capital against price. The cache
break-even is counted in *reads*, and it settles within one cache lifetime. A
decision whose evidence arrives in five minutes should not be carried in a
model as an assumption, and the measurement protocol in ART-613-05-A exists
because it costs almost nothing to run.

Two consequences follow for the model's structure. First, the unit price of an
external path is not one number but three — write, read and uncached input,
each with a different multiplier — plus output at its own price. A single
"price per million tokens" cell cannot represent a cached workload, and a
comparison built on one is wrong by a factor that depends on the hit rate
rather than on anything either topology does. Second, the multipliers differ
by model within one provider's range. A model switch made for quality reasons
moves the cache economics by a factor of four between the named tiers above,
in a cell nobody revisits.

The semantic cache deserves separating because it is a different kind of
component. A prompt cache matches exactly and cannot return a wrong answer; a
semantic cache matches approximately and can. Under the determinism boundary
(SIE 611, unit 1) it is a probabilistic component placed in the read path, so
it is a P-read element requiring the same treatment as any other, and the
threshold that sets its hit rate also sets its error rate. Its hit rate is
also a property of the traffic rather than of the cache: one 2025 evaluation
of category-aware semantic caching reports 40–60% hit rates for
high-repetition request categories against 5–15% for low-repetition or
volatile ones in the same system [C, 2025, preprint, primary not retrieved].
A design that reports one blended hit rate across a mixed workload has
averaged two populations that behave differently, which is the error unit 3
made its subject under a different name.

The practical ordering is therefore: establish which of the four mechanisms is
in play for each path in the design, price only the contractual one, treat the
engine's cache as capacity, and place a semantic cache on the boundary grid
before pricing it at all.

### Questions

1. **(applied)** On MERIDIAN, take the guardian-contact summarisation flow and
   classify every cache in its request path into the four mechanisms above.
   For each, state what the cache is a copy of, where it is held, how long it
   lives, and whether it appears in the cost model as a price, as capacity, or
   not at all.
2. **(diagnostic)** A workload makes 3 requests per hour that share a 20,000
   token prefix, and the provider's five-minute lifetime applies. Does the
   prompt cache reduce cost? State the reason in one sentence. `print: drop`
3. **(evidence drill)** A supplier's proposal states that prompt caching "cuts
   inference cost by up to 90%". Identify which published quantity this figure
   is derived from, what it assumes about the workload, and the grade you would
   give the sentence as written.

## 5.2 The hit rate is designed, not discovered

```yaml
id: SIE613-05-02
title: The hit rate is designed, not discovered
reading_minutes: 8
with_questions: 14
prerequisites: [SIE613-05-01]
cases: [CASE-dontbreak (P1), CASE-semcache-metrics (M2), CASE-semcache-categories (P1)]
artefact: ART-613-05-A
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

A prompt cache matches on exact bytes. The consequence is that the hit rate is
set by the order in which the prompt is assembled, and an engineer who treats
it as a measured property of the provider has mislocated the variable. The
rendered prompt has a fixed order — tool definitions, then the system
instruction, then the conversation — and a change at any level invalidates
that level and everything after it, so a tool definition edited for an
unrelated reason discards the system and conversation caches with it. Several
request settings that read like transport options rather than content are
rendered into the prompt and invalidate it too. A timestamp in the system
instruction is the canonical failure: it guarantees a write on every request
and a read on none, which is not a neutral outcome but a surcharge, because a
write costs more than the uncached input it replaces.

Three mechanisms make this fail quietly rather than loudly. A prompt shorter
than the model's minimum cacheable prefix is simply not cached and no error is
returned. A breakpoint placed after the part of the prompt that varies writes a
distinct entry per request that nothing ever reads. And the lookback that
matches a new request against a stored entry searches a bounded number of
positions back, so a long sequential tool loop in a single turn can push the
previous entry out of range and cause every subsequent request to rewrite the
whole prefix with byte-identical content. All three present as a cost that is
higher than the model predicts, with no failure anywhere in the logs. A
component that answers is not a component that works, and a cost model that
checks for a response rather than for a cache read has the same defect as
availability monitoring that checks for a response rather than a usable one.

The measurement is cheap and it is reported by the provider on every call: the
tokens written to cache, the tokens read from cache and the uncached input
tokens are separately returned, so the hit rate and the effective price per
request are observable without instrumentation. The diagnostic signature of
the misplaced breakpoint is distinctive — cache writes on every request while
reads never cover the full shared prefix.

The strongest available evidence that more caching is not better caching comes
from a 2026 evaluation of prompt-caching strategies for long-horizon agentic
tasks: 500 agent sessions on a multi-turn research benchmark, four flagship
models across three providers, 10,000-token system instructions, and three
strategies compared against an uncached baseline — caching the full context,
caching the system instruction only, and caching everything except dynamic
tool results. All four models showed statistically significant cost
reductions. The finding that matters is directional and does not depend on any
single figure: caching the full context can *increase* latency, and caching the
system instruction alone gave the most consistent benefit on both cost and
latency [C, 2026, preprint, 500 sessions, primary not retrieved, conflicted].
A magnitude range of 13–31% appears in renderings of the paper without a
stated referent, and a third-party summary of it claims 45–80% savings; neither
could be tied to a quantity in the text retrieved here, and neither is
asserted.

The reason the full-context strategy can lose is the one the terms already
state. The static preamble is read many times and written once; the tool
results and the latest turn are written once and read never. Marking the whole
prompt pays the write premium on the volatile tail on every request to buy
reads on a prefix a narrower marker would have bought anyway.

No measured prompt-cache hit rate for an AI retrofit into a named incumbent
records system was located. The search covered provider documentation, gateway
operator publications, evaluation-practice and practitioner write-ups, and
preprint servers. What circulates instead is a set of figures with no method:
one agent reported moving from 3–4% to about 92% utilisation of its cache after
restructuring its prompt, a gateway operator reported 77% of input tokens read
from cache on one platform against 24% on another, and a vendor analysis
reported a median agent turn of about 67,600 tokens across 167 sessions. Each
appears only on low-authority domains or in vendor marketing with no published
instrument, each would have made this section more vivid, and all three are
excluded. The direction they agree on — that the hit rate is a design outcome
with a wide range — is already established by the agentic evaluation above.

For a semantic cache the measurement problem is different and has been named:
a 2026 methodology preprint argues that offline ranking metrics miss the
deployment objective, which is the precision of cache hits held across
utilisation levels rather than similarity ranked in the abstract [C, 2026,
preprint, conflicted]. The operational form is a corrected-hit rate: the
proportion of served cache hits later found wrong. ART-613-05-A specifies both.

### Questions

1. **(applied)** On LEDGERWORKS, instrument the journal-line coding flow to
   report cache writes, cache reads and uncached input per request over 200
   consecutive requests. Report the hit rate, the effective price per request,
   and the single change to prompt assembly that would most improve it.
2. **(judgement drill)** Your agent's system instruction contains the current
   date, which one downstream behaviour depends on. Removing it raises the
   measured hit rate from 4% to an estimated 80%; keeping it and moving it
   after the breakpoint requires a change to how the date reaches the model.
   You have one sprint. Decide, and state what you would measure to confirm the
   decision was right.
3. **(evidence drill)** Grade the sentence "production cache hit rates run
   20–45%, not the 90–95% the research reports", and state what would have to
   be published for it to support a cell in a cost model.

## 5.3 A cache is shared storage, so isolation precedes cost

```yaml
id: SIE613-05-03
title: A cache is shared storage, so isolation precedes cost
reading_minutes: 9
with_questions: 15
prerequisites: [SIE613-05-01, SIE613-01-02]
cases: [CASE-cache-audit (M1), CASE-cache-terms (T1), CASE-cacheprobe-gateway (P1), CASE-timing-sidechannel (P1), CASE-ukb-radiology (P2), CASE-aiact-logging (S1)]
artefact: ART-613-05-B
outcome: LO1
durability: durable
review_by: 2029-06
```

The specification frames this unit as cost. The strongest available evidence
about prompt caches is not about cost, and an engineer who takes the framing at
face value prices a facility without asking what it is a copy of or who can
reach it.

A cache hit is faster than a miss. That timing difference is observable from
outside, so the presence of a cache — and the scope over which it is shared —
can be measured by anyone with an API key. A study conducted in September and
early October 2024 and published at a peer-reviewed machine-learning venue did
exactly that across 17 commercial inference providers. The method is a two-sample
one-sided Kolmogorov–Smirnov test on response-time distributions under a null
hypothesis of no caching, at a significance level of 10⁻⁸ with Bonferroni
correction, on 5,000-token prompts with 250 samples per setting. Caching was
detected in 8 of the 17 providers, and in 7 of those 8 the cache was shared *globally* — a request from
one customer could be served, or detected, from a cache entry created by a
different customer in a different organisation [A, 2024-09/10, 17 providers,
peer-reviewed, conflicted].

Three properties of that result deserve naming separately, because each is a
different kind of lesson.

The first is that the detected count is a floor rather than a rate. Detection
accuracy falls for short prompts and short shared prefixes, and one provider
whose own API reports cache-hit token counts showed no timing signal at all;
its cache was separately confirmed per-user. The instrument has false
negatives, so "8 of 17" bounds caching prevalence from below and says nothing
about the nine undetected. A tally from an instrument with known misses is not
a measurement of the population.

The second is that the sharing scope is a disclosed term rather than an
engineering property, and the authors found that providers often did not
disclose it. They grade the three levels: per-user sharing leaks nothing,
per-organisation sharing carries a slight risk where users within one
organisation hold different entitlements, and global sharing carries the most,
because an attacker can infer whether anyone else sent a prompt sharing a
prefix. The same study found that detecting prefix caching in an embedding
endpoint implies a decoder-only architecture the provider had not published, so
a cache leaks facts about the model as well as about other customers.
Disclosure was made in October 2024 and at least five providers made changes,
including disabling global sharing across organisations.

The third is what the current terms say, which is the counterpart an engineer
must read for the provider actually under consideration. One frontier
provider's caching documentation, consulted on 2026-12-10, states that
"Different organizations never share caches, even if they use identical
prompts", and that on three of its five delivery platforms caches are isolated
between workspaces as well, while on the other two they are isolated by
organisation only [A, as published, consulted 2026-12]. That is a usable
guarantee and it is also a dated one, scoped to a named principal, and
different on two of the same provider's platforms. It belongs in the decision
record as a clause with a date, which is what ART-613-05-B is for.

Scope defined over a billing principal has a specific failure mode. A 2026
single-author audit of an API gateway argues that because the gateway presents
all of its downstream customers to the provider as one organisation, a
provider's per-organisation isolation guarantee does not isolate the gateway's
customers from one another [C, 2026, preprint, one gateway, primary not
retrieved]. The argument is structural and does not need the measurement to be
persuasive: an inherited guarantee is defined over the principal the supplier
can see, and inserting an intermediary redefines that principal. This is the
confused deputy with the deputy's badge made explicit, and it is a constraint
inheritance question (SIE 611, unit 2) rather than a cost question. A related
aggregation of cross-customer cache reuse in pooled gateway configurations
circulates in a vulnerability database whose own page states the findings are
not independently verified; it is excluded.

Timing side channels have separately been demonstrated against shared prefix
caches and semantic caches in a 2024 preprint, which proposes sharing prefixes
only in blocks of at least k tokens [C, 2024, preprint, demonstrated exploit].
A demonstrated exploit establishes that the vulnerability exists and nothing
about how often it is exercised; no incidence figure is asserted here.

The design consequence is concrete. Where a prompt prefix carries identifying
content, the cache is a copy of that content, held by the processor, for a
stated lifetime, in a location the provider chooses, reachable by principals
defined in a contract. On CARELINE a cached prefix containing patient name and
appointment reason is therefore a processing location and a retention period,
not an optimisation, and the logging and retention duties of a high-risk
system attach to it (Art 12 and the six-month deployer floor of Arts 19 and
26(6), Reg (EU) 2024/1689). The isolation-first radiology service this volume
has used throughout reached the same conclusion by construction: a local
eight-accelerator deployment holds its caches inside the boundary, and pays
unit 4's utilisation penalty for them [C, 2025, single site, named
organisation]. That is the trade to price rather than assert.

### Questions

1. **(judgement drill)** The cheapest effective price per unit of work in your
   decision record depends on a cache the provider documents as shared across
   your whole organisation, and two business units with different entitlements
   use the same prompt prefix. You may partition prompts per unit and lose the
   hit rate, negotiate workspace-level isolation and wait a quarter, or accept
   the sharing and document it. Decide under the constraint that the function
   goes live in six weeks, and state what you would put in the decision record.
2. **(applied)** On CARELINE, enumerate every field that enters the cached
   prefix of the appointment-reminder drafting flow, and write the retention
   and residency statement for the cache itself: what is held, by whom, where,
   for how long, and which principals can reach it.
3. **(case extension)** Take the 17-provider audit and change one variable: the
   prompts are 300 tokens rather than 5,000. State what happens to the
   detection result and what you can and cannot conclude from the new number.

## 5.4 Context length: the billed curve rises while the effective curve falls

```yaml
id: SIE613-05-04
title: Context length — the billed curve rises while the effective curve falls
reading_minutes: 8
with_questions: 14
prerequisites: [SIE613-05-01, SIE613-03-04]
cases: [CASE-price-terms (T1), CASE-ctxlen-retrieval (P1), CASE-context-rot (P1), CASE-niah-cliff (P1), CASE-fp8kv-validation (P1)]
artefact: ART-613-05-A
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

The specification's claim for this unit is that long contexts extend break-even
by multiples. The claim is supportable, and the mechanism is not the one the
phrasing suggests. Context length acts on cost through three channels, and
through a fourth that acts on value rather than on cost.

The first channel is token count. A longer context is more input tokens per
unit of work, so at a constant price per token the inference line scales
linearly with context length, and the break-even volume in unit 4's model —
expressed by the modelling study this volume relies on as a monthly token
threshold of roughly 50 million tokens, with break-even between about 0.3 and
3 months for small open-weight models and around five years for larger ones —
is reached at proportionally fewer requests: doubling context halves the
request volume needed to cross it. That is arithmetic, not a finding.

The second channel is the price itself, and it is where the multiples live. One
provider's published pricing, consulted on 2026-12-10, prices the full
million-token window at standard rates for most of its current models, stating
that "A 900k-token request is billed at the same per-token rate as a 9k-token
request", while pricing one small model by prompt length: a request whose
prompt exceeds 100,000 tokens pays five times the input price and five times
the output price, and its cache reads rise by the same factor [A, as published,
consulted 2026-12; D for any saving claim]. Two details in the same terms
decide how that behaves in a real workload. A request's prompt length counts
all of its input tokens, cache reads and cache writes included; and each
request is priced on its own. So a cached prefix does not shelter a request
from the threshold — the cheapest tokens in the request can carry it across the
line, and the whole request is then repriced. A model that applies the cheap
tier to cached tokens and the expensive tier to the remainder is wrong in the
direction that flatters the design.

Thresholds and multipliers for other providers circulate widely — 200,000,
272,000 and 512,000 token cut-offs, with whole-request repricing — but appear
only on aggregation sites whose model names and effective dates contradict one
another, with no primary page retrieved. They are excluded and the exclusion is
stated. The supportable form of the teaching point is that context-length
pricing is a per-provider, per-model term with a date, that at least one
provider has removed its premium and at least one retains a cliff, and that the
only defensible number is the one read off the provider's own page on the day
the model is built. A cost model that carries a long-context premium without
the date it was read is carrying a guess.

The third channel is the serving side, which a local topology pays. Cache
memory per token is fixed by the model's architecture, so context length is
linear in accelerator memory, and memory is the capacity constraint that
decides concurrency (unit 2). A long-context workload buys its context with the
batch size, lowering achieved utilisation, which the unit 4 model multiplies by
the reciprocal of utilisation. The penalty compounds.

The fourth channel acts on the denominator. A peer-reviewed 2025 study isolated
input length from retrieval quality across five open and closed models on
mathematics, question-answering and coding tasks, and reported degradation of
13.9% to 85% as input length grew. Its decisive measurement is the one that
rules out the obvious explanation: on a thousand multiple-choice items, one
8-billion-parameter model with a stated 128,000-token window reproduced all the
relevant evidence exactly on 970 of them, and its accuracy still fell 24.2%
against the short-context version of the same task. Masking the irrelevant
tokens did not remove the drop. The authors' mitigation is to have the model
recite the retrieved evidence before answering, which converts the long task
into a short one [B, 2025, five models, peer-reviewed venue, primary not
retrieved]. A second study holding task complexity fixed across eighteen models
reports the same direction and describes the degradation as non-uniform rather
than smooth [C, 2025, 18 models, vendor-published, conflicted — the publisher
sells retrieval infrastructure, and a finding against long context favours its
product]. The two differ on whether the decline is gradual or stepped, and that
disagreement is the teachable content rather than a direction picked from the
pair.

Unit 3's measurements complete the picture for a quantised local deployment,
where the context channel and the precision channel interact: cache
quantisation moves the long-context retrieval cliff rather than lowering
accuracy uniformly [C, 2026, controlled benchmark], and the validation campaign
that found 128,000-token retrieval accuracy at 91% in 16-bit, 13% in 8-bit and
89% after a two-level accumulation fix is the measured instance of a context
length that was bought, billed and then not delivered [B, 2026-04, measured
campaign, conflicted].

So the two curves separate. Billed context rises linearly and sometimes
steps; effective context falls by an amount that is model-specific and not
predictable from the advertised window size. The model's unit of comparison
must therefore be cost per *completed* unit of work, which unit 4 already
requires, because cost per token rewards the design that fails here.

### Questions

1. **(applied)** On MERIDIAN, take the attendance-anomaly summarisation task
   and run it at 4,000, 32,000 and 128,000 tokens of supplied context with the
   task held constant. Report cost per completed unit and accuracy at each
   length, and state the context length at which cost per completed unit stops
   improving.
2. **(judgement drill)** Your workload sits at 95,000 input tokens per request
   on a model whose price multiplies by five above 100,000. Adding a retrieved
   document would improve answers and adds 12,000 tokens. You may add it and
   pay the tier, compress the existing context to make room, or split the
   request in two. Decide, with the arithmetic.
3. **(evidence drill)** A design document states that the model "supports a 1M
   token context window" and uses that to justify dropping retrieval. Name the
   two distinct claims being conflated and the evidence each would need.
