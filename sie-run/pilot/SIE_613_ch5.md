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
five-minute lifetime and 2 times at a one-hour lifetime, and a cache read costs
0.1 times the base input price on most of its models and 0.05 or 0.025 times on
named recent ones [A, as published, consulted 2026-12; D for any saving claim].
The break-even follows by arithmetic rather than by assertion: at the shorter
lifetime one write and one read cost 1.35 against 2 for two uncached requests,
so a single read repays the write; at the longer lifetime one write and two
reads cost 2.2 against 3, so two reads are needed.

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
it as a measured property of the provider has mislocated the variable. On the
terms cited in section 5.1, the rendered prompt has a fixed order — tool
definitions, then the system instruction, then the conversation — and a change
at any level invalidates that level and everything after it, so a tool
definition edited for an unrelated reason discards the system and conversation
caches with it. Several
request settings that read like transport options rather than content are
rendered into the prompt and invalidate it too. A timestamp in the system
instruction is the canonical failure: it guarantees a write on every request
and a read on none, which is not a neutral outcome but a surcharge, because a
write costs more than the uncached input it replaces.

Three mechanisms make this fail quietly rather than loudly. A prompt shorter
than the model's minimum cacheable prefix is simply not cached and no error is
returned. A breakpoint placed after the part of the prompt that varies writes a
distinct entry per request that nothing ever reads. And the lookback that matches a
new request against a stored entry is bounded — the same documentation puts a
breakpoint pushed twenty or more blocks past the last cache write outside the
window — so a long sequential tool loop in one turn can cause every subsequent
request to rewrite the whole prefix with byte-identical content. All three present as a cost that is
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
face value prices a facility without asking what it copies or who can reach
it.

A cache hit is faster than a miss. That difference is observable from outside,
so the presence of a cache, and the scope over which it is shared, can be
measured by anyone with an API key. A study conducted in September and
early October 2024 and published at a peer-reviewed machine-learning venue did
exactly that across 17 commercial inference providers. The method is a two-sample
one-sided Kolmogorov–Smirnov test on response-time distributions under a null
hypothesis of no caching, at a significance level of 10⁻⁸ with Bonferroni
correction, on 5,000-token prompts with 250 samples per setting. Caching was
detected in 8 of the 17 providers, and in 7 of those 8 the cache was shared
*globally* — a request could be served, or detected, from an entry created by a
different customer in a different organisation [A, 2024-09/10, 17 providers,
peer-reviewed, conflicted].

Three properties of that result deserve naming, because each is a different
kind of lesson.

The first is that the detected count is a floor rather than a rate. Detection
accuracy falls for short prompts and short shared prefixes, and one provider
whose own API reports cache-hit token counts showed no timing signal at all;
its cache was separately confirmed per-user. The instrument has false
negatives, so "8 of 17" bounds caching prevalence from below and says nothing
about the nine undetected. A tally from an instrument with known misses is not
a measurement of the population.

The second is that the sharing scope is a disclosed term rather than an
engineering property, and the authors found that providers often did not
disclose it. The three levels: per-user sharing leaks nothing,
per-organisation sharing carries a slight risk where users within one
organisation hold different entitlements, and global sharing carries the most,
because an attacker can infer whether anyone else sent a prompt sharing a
prefix. The same study found that prefix caching detected in an embedding endpoint
implies a decoder-only architecture the provider had not published, so a cache
leaks facts about the model as well as about other customers. Disclosure was
made in October 2024 and at least five providers changed behaviour, including
disabling global sharing across organisations.

The third is what the current terms say, which an engineer must read for the
provider actually under consideration. One frontier provider's caching
documentation, consulted on 2026-12-10, states that "Different organizations
never share caches, even if they use identical prompts", that on three of its
five delivery platforms caches are isolated between workspaces as well, and
that cache representations and content hashes are "held in memory only and are
not stored at rest", with entries deleted "promptly, though not immediately"
after their minimum lifetime [A, as published, consulted 2026-12]. That is a
usable guarantee. It is also a dated one, scoped to a named principal,
different on two of the same provider's own platforms, and silent on where the
memory holding the cache is located. It belongs in the decision record as a
clause with a date, which is what ART-613-05-B is for.

Scope defined over a billing principal has a specific failure mode. A 2026
single-author audit of an API gateway argues that because the gateway presents
all its downstream customers to the provider as one organisation, a
per-organisation isolation guarantee does not isolate those customers from one
another [C, 2026, preprint, one gateway, primary not
retrieved]. The argument is structural and does not need the measurement to be
persuasive: an inherited guarantee is defined over the principal the supplier
can see, and inserting an intermediary redefines that principal. That is a
constraint inheritance question (SIE 611, unit 2) rather than a cost question.
A related aggregation of cross-customer cache reuse in pooled gateway
configurations circulates in a vulnerability database whose own page states the
findings are not independently verified; it is excluded.

Timing side channels have separately been demonstrated against shared prefix
caches and semantic caches in a 2024 preprint, which proposes sharing prefixes
only in blocks of at least k tokens [C, 2024, preprint, demonstrated exploit].
A demonstrated exploit establishes that the vulnerability exists and nothing
about how often it is exercised; no incidence figure is asserted.

The design consequence is concrete. Where a prompt prefix carries identifying
content, the cache is a copy of that content, held by the processor for a
stated lifetime, in a location the provider chooses, reachable by principals
defined in a contract. On CARELINE a cached prefix containing patient name and
appointment reason is therefore a processing location and a retention period
rather than an optimisation, and a high-risk system's logging and retention
duties attach to it (Art 12 and the six-month deployer floor of Arts 19 and
26(6), Reg (EU) 2024/1689). The isolation-first radiology service this volume
has used throughout reached the same conclusion by construction: a local
eight-accelerator deployment holds its caches inside the boundary and pays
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

Thresholds for other providers circulate widely — 200,000, 272,000 and 512,000
token cut-offs, with whole-request repricing — but appear only on aggregation
sites whose model names and effective dates contradict one another, with no
primary retrieved. They are excluded and the exclusion stated. The supportable form of the teaching point is that context-length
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

## 5.5 An agent is a distribution of token counts, not a token count

```yaml
id: SIE613-05-05
title: An agent is a distribution of token counts, not a token count
reading_minutes: 8
with_questions: 14
prerequisites: [SIE613-05-02, SIE613-04-03]
cases: [CASE-agent-tokens (P1), CASE-price-terms (T1), CASE-dontbreak (P1)]
artefact: ART-613-05-C
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

An agentic path differs from a single call in three ways that each multiply
tokens, and in a fourth that defeats the ordinary method of budgeting them.

The multipliers are observable. A 2026 benchmark study of eight frontier models
on a verified software-engineering task set reported agentic use consuming
roughly a thousand times the tokens of chat or reasoning use on the same tasks,
with input rather than output tokens driving the cost, and accuracy peaking at
intermediate cost rather than rising with it [C, 2026, 8 models, preprint
abstract read]. The first multiplier is replay: every turn resends the
conversation, so a loop of n turns pays for the history n times unless a cache
or a thread intervenes. The second is tool surface. Published per-model figures
put the system instruction that enables tool use at between 286 and 804 tokens,
a shell tool definition at about 325, a file-editing tool at about 974, a
desktop-control toolset at about 4,500 and a browser toolset at about 6,600,
with roughly 880 more if every optional member is enabled [A, as published,
consulted 2026-12]. Those are present on every request of the loop, before any
work is done. The third is tool results: the same terms state that search
results count as input tokens both while the model continues searching within a
turn and in later turns of the conversation, and estimate a fetched research
paper at about 125,000 tokens — enough, by itself, to carry a request across the
100,000-token pricing threshold of section 5.4.

The fourth property is the one that breaks budgeting. The same benchmark study
reported that runs of the *same* task differed by up to thirty times in total
tokens, and that the models predicted their own token use with correlations no
higher than 0.39, systematically underestimating. A mean is not a budget for a
quantity with that spread, and a self-reported estimate is not an input to a
cost model. The operational consequence is the one unit 4 reached for approver
minutes by a different route: report the median and the 90th percentile per
completed unit with the run count, set a hard ceiling, and treat the ceiling
rather than the mean as the capacity planning figure. Where the platform
provides a token budget the agent can see, that ceiling can be advisory and
graceful; where it does not, it is an admission control decision (unit 2) and
the loop is terminated.

Fan-out interacts with caching in a way that is counter-intuitive and is
documented rather than inferred. Parallel workers each assembling a slightly
different prompt over the same shared context write a separate cache entry each
and read none of one another's, so widening a fan-out converts reads into
writes at 1.25 times the base input price. Where input cost dominates, fewer
lanes over a byte-identical prefix, or one worker making several sequential
passes, turns the same work from writes back into reads. This is the same
finding as section 5.2 from the other end: the agentic caching evaluation found
that caching the system instruction alone outperformed caching the full
context, because in a loop the static preamble is the part that is read many
times [C, 2026, preprint, 500 sessions, conflicted].

Two further lines belong in the model and are not tokens at all. Server-side
tools carry their own usage prices — one provider's terms put web search at $10
per thousand searches on top of the tokens the results consume — and a managed
agent platform meters session runtime separately, at a published $0.08 per
session-hour accrued only while the session is running. A token-only model
undercounts an agent, and by an amount that grows with how long the agent waits
rather than with how much it generates.

Finally, the unit of billing is itself perishable. The same published terms
record that a newer tokenizer introduced with one model generation produces
approximately 30% more tokens for the same text. A workload that did not change,
on a provider whose price per token did not change, became about 30% more
expensive on the input line by being moved to a newer model. Any cost model
whose token counts were measured on one model generation and whose prices were
read from another is wrong by that factor, silently, and the only remedy is to
re-count tokens against the model identifier actually in use.

### Questions

1. **(applied)** On LEDGERWORKS, run the period-close exception agent twenty
   times on the same five exceptions. Report the median, 90th percentile and
   maximum total tokens per exception, the ratio of input to output tokens, and
   the proportion of input served from cache. State the ceiling you would set.
2. **(judgement drill)** The agent's cost per completed unit is acceptable at
   the median and unacceptable at the 90th percentile. You may cap the loop and
   fail the long tasks, narrow the tool surface and lose two capabilities, or
   move the long tail to a cheaper model. Decide, and name the measurement that
   would tell you within a month whether the decision was wrong.
3. **(case extension)** Take the eight-model benchmark result and change one
   variable: the tasks are halved in length. State which of the three
   multipliers above you would expect to change, which you would not, and why
   the thirty-times run-to-run spread is not predictable from the change.

## 5.6 The cache and context lines, and the date they expire

```yaml
id: SIE613-05-06
title: The cache and context lines, and the date they expire
reading_minutes: 8
with_questions: 14
prerequisites: [SIE613-05-01, SIE613-05-04, SIE613-05-05]
cases: [CASE-pan-breakeven (M2), CASE-concurrency-cost (P1), CASE-anthropic-ratelimits (T1), CASE-ptu-capacity (T1), CASE-cache-arithmetic (P5)]
artefact: ART-613-05-A
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

The total cost model is unit 4's artefact and is not rebuilt here. What this
unit adds is a decomposition of one of its lines, two derived terms, and a
review trigger, with the existing line numbering preserved.

The inference line L1 splits into four components that cannot be averaged into
one price: L1a cache writes at the write multiplier, L1b cache reads at the
read multiplier, L1c uncached input at the base price, and L1d output. From
those follows the first derived term, the effective input price, which is the
weighted mean of the three input components at the measured hit rate H. The
second derived term is L1e, the proportion of requests classified into a
long-context price tier, computed per request from total input tokens including
cache reads, as section 5.4 requires. A new line L14 carries the cost of the
cache-isolation and residency controls of section 5.3 — the engineering to keep
identifying content out of a shared prefix, or the contractual work to
establish and evidence the scope — because that cost is incurred to make the
cheap price admissible and belongs beside it.

Three switching values follow, and they are the deliverable rather than the
figures. The first is the hit rate at which the external path's effective input
price crosses the local path's cost per token at measured utilisation. The
second is the context length at which the long-context tier changes the
recommendation. The third is the agent token multiplier at which the inference
line overtakes the approver line — which, on the LEDGERWORKS worked example of
unit 4, sat so far outside the plausible range at single-call volumes that the
topology question was not decision-relevant, and which an agentic path can
bring inside it in one design change. Working the arithmetic forward from that
example: at 11 million tokens a month the inference line was between £5 and
£104 a month against an approver line of £6,900, so a thousand-fold token
multiplier with no change in proposal volume moves inference to between about
£5,000 and £104,000 and the comparison is live again. The figures are
constructed arithmetic over unit 1's measured inputs and published price
points, and are not a measurement of any installation.

Two cautions about the inputs. First, the volume's own headline utilisation
study — which measured effective cost from $0.21 to $15.25 per million output
tokens on identical hardware, with an underutilisation penalty of up to 36.3
times — explicitly disabled prefix caching and speculative decoding in its
configurations, and the author states its figures are therefore upper bounds
[B, 2026, preprint, controlled, 42 runs]. Its numbers cannot be used to reason
about a cached workload, and a model that imports them alongside a cache hit
rate has combined two mutually exclusive configurations. Second, published
accounting boundaries decide whether two unit costs are comparable at all: one
provider's rate-limit terms exclude cache reads from the input-token limit
while retaining separate per-minute limits for requests, input and output
tokens [A, as published, consulted 2026-12; D for any capacity claim], and a
reserved-capacity régime states a per-model latency *target* in tokens per
second rather than a per-request guarantee, with a utilisation metric and
spillover to on-demand capacity [C, as published, vendor page not retrievable].
A committed-capacity path does not remove the utilisation risk; it fixes the
denominator and leaves the numerator to the workload.

The cache and context cells perish faster than anything else in the model, and
for reasons that are now documented rather than speculative. Within one
provider's range the cache read multiplier differs by a factor of four between
model tiers. A long-context premium has been removed on most of one provider's
models and retained on one. The tokenizer changed and produced about 30% more
tokens for the same text. The documented cache-sharing scope changed after a
disclosure, and differs between delivery platforms of the same provider. Each
of those is a dated term on a page, so every cache and context cell carries the
date it was read and the page it was read from, and the model carries an
explicit re-read trigger: any model change, any platform change, any insertion
or removal of a gateway, and a calendar review at twelve months.

That is also the answer to the conflict the specification sets up. The modelling
study this volume uses puts break-even for on-premises deployment at roughly 50
million tokens a month, with between about 0.3 and 3 months for small
open-weight models and about five years for larger ones [C, 2025, 54 modelled
scenarios]. The single-developer instrumented study that reaches the opposite
conclusion does so principally on a 99.3% cache hit rate, which is a property
of one monorepo's prompt assembly rather than of either topology; it is
discussed here as evidence and not relied on, and its placements in this volume
are exhausted. The two results do not conflict once the hit rate is a measured
input rather than a hidden assumption. That is the whole argument of this
chapter compressed into one cell of one model.

### Questions

1. **(applied)** Extend your team's unit 4 model with L1a–L1e and L14, populate
   them from the measurement protocol in ART-613-05-A for one MERIDIAN
   function, and report the three switching values of this section with the
   plausible range of each parameter beside it.
2. **(judgement drill)** Your model's recommendation flips between topologies at
   a hit rate of 55%. Your measured hit rate is 61% over two weeks, and the
   prompt is maintained by a team that ships weekly. Recommend, and state the
   monitoring and the reversal cost that make the recommendation defensible.
3. **(discussion)** Two 2025–2026 studies of the same question reach opposite
   conclusions about on-premises break-even, and the difference is largely one
   parameter. Argue whether a cache hit rate should be treated as a property of
   the workload, which the organisation controls, or of the provider, which it
   does not — and what follows for who owns that cell of the model.

## Artefacts

### ART-613-05-A — Cache and context measurement protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer accountable for the deployment; the hit-rate and
token-count cells are co-owned by whoever owns the prompt, because prompt
changes move them · **Usable as-is:** yes ·
**Feeds:** ART-613-04-A lines L1a–L1e and L14 and its derived cost per
completed unit (unit 4), ART-613-05-C (supplies the detection signals),
ART-613-01-A rows 8 and 2 (unit 1), the energy computation (unit 11), the
studio topology decision record (unit 12).

The protocol has five measurements and one test. All six are cheap; none is
an estimate. Nothing in it licenses a figure for another installation.

**Blank form**

| # | Measurement | Procedure | Reported as | Minimum run |
|---|---|---|---|---|
| M1 | Cache hit rate H | Record cache-write, cache-read and uncached-input tokens per request from the provider's own usage fields over a run of consecutive production-shaped requests | read tokens ÷ (read + write + uncached input), with the three components reported separately | 200 requests spanning at least two cache lifetimes |
| M2 | Effective input price | Apply the published write, read and base multipliers to the M1 components, on a stated date, from the provider's own page | currency per million input tokens, with the date and the page | same run as M1 |
| M3 | Context tokens per completed unit | Count total input tokens per completed unit of work, counted against the model identifier in use, not a prior generation's tokenizer | median, 90th percentile, maximum, with n | 50 completed units |
| M4 | Long-context tier exposure | For each request, total input tokens including cache reads and writes, classified against the provider's published threshold | proportion of requests in the higher tier, and the cost difference it caused | same run as M3 |
| M5 | Agent token distribution | Repeat the same task set without changing it; record total tokens per run | median, 90th percentile, maximum, ratio of max to median | 20 runs per task, ≥5 tasks |
| T1 | Cache scope test | For a prefix carrying no sensitive content, compare time-to-first-token for a prefix the account has sent against one it has not, under the provider's documented scope | documented scope, and whether the observed timing is consistent with it | 25 paired samples |
| M6 | Semantic cache corrected-hit rate | Where a semantic cache serves answers, log served hits in shadow mode and have the uncached answer generated alongside; count served hits later judged wrong | corrected hits ÷ served hits, with the similarity threshold stated | 500 served hits |

**Worked example — MERIDIAN, attendance-anomaly summarisation (P-propose),
continuing the unit 1 and unit 4 measurements.** The function assembles a
fixed 6,200-token instruction and schema, a 1,400-token term glossary, a
per-cohort attendance extract that changes daily, and the question.

- *First assembly.* The breakpoint sat after the per-cohort extract. M1 over
  200 requests: writes on every request, reads covering nothing. H ≈ 0. M2
  showed an effective input price 1.25 times the base price — the design was
  paying a surcharge to cache content nothing read. This is failure F2 of
  ART-613-05-C and it is invisible in any log that records only latency and
  totals.
- *Second assembly.* Instruction and glossary moved ahead of the breakpoint,
  the daily extract after it, the question last. M1 reported H in the high
  0.7s on weekday traffic and near 0 on the first request after each overnight
  gap, because the gap exceeds the five-minute lifetime. M2's effective input
  price fell to roughly a quarter of the base price on cached traffic.
- *M3.* Context tokens per completed unit: median 9,100, 90th percentile
  24,600, maximum 41,000 — the tail driven by cohorts with the two legacy
  identifier schemes, where duplicate student records lengthen the extract.
- *M4.* No request approached the provider's published 100,000-token
  threshold, so L1e is reported as 0% and the long-context tier is dropped
  from this function's model with the reason recorded.
- *T1.* The provider documents organisation-scoped sharing on the platform in
  use. The glossary and instruction contain no identifying content; the extract
  sits after the breakpoint and is therefore never cached. The scope is
  recorded in ART-613-05-B and the design is admissible without further
  control, so L14 is zero for this function and is reported as zero rather
  than unmeasured.
- *Overnight gap.* The one-hour lifetime would cost 2 times base on the write
  and does not span a fourteen-hour gap either, so it buys nothing here; the
  first request of each morning is a cold write and is budgeted as one.

**When not to use this.** Not as a substitute for the cost model — it populates
cells and computes none of the switching values. Not on a workload whose prompt
is still being iterated weekly, where H will not be stable and the honest
report is a range with the iteration rate beside it. Not for choosing a model
or a quantisation level, which are units 2 and 3. Not for a semantic cache
without M6: a hit rate for an approximate cache, reported without its corrected
rate, is a number that looks like a saving and may be an error rate.

### ART-613-05-B — Cache scope, residency and deletion clause set

**Kind:** clause set · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** whoever holds the supplier contract, countersigned by the
records owner for the affected system of record; the engineer supplies the
technical facts but does not own the clauses ·
**Usable as-is:** yes, as a drafting basis — it is not legal advice and the
grade of each answer is the point, not the wording ·
**Feeds:** ART-613-05-A test T1 and line L14, ART-613-01-A rows 1–4 (unit 1),
the residency analysis (unit 6), the exit lines L8–L10 of ART-613-04-A, the
studio decision record (unit 12).

The set is a list of questions whose answers must be *documented terms with a
date*, not assurances. For each, record the answer, where it is published, the
date consulted, and the grade. An undocumented answer is recorded as
undocumented, which is itself a finding.

**Blank form**

| # | Clause | What must be stated | Recorded answer | Source + date | Grade |
|---|---|---|---|---|---|
| 1 | Cache sharing scope | Per-user, per-workspace, per-organisation or global | | | |
| 2 | Scope per delivery platform | Whether the scope differs by platform or region for the same provider | | | |
| 3 | Intermediaries | Whether any gateway, aggregator or reseller sits in the path, and what principal the provider sees | | | |
| 4 | Cache residency | Where cache entries are held, and whether that is the same as the inference region | | | |
| 5 | Lifetime and deletion | Entry lifetime, whether a read extends it, and whether deletion can be requested or only awaited | | | |
| 6 | Content scope | Whether tool definitions, tool results, images and system instructions are cached as well as message text | | | |
| 7 | Disclosure of change | Notice period before a change to caching behaviour or scope | | | |
| 8 | Evidence | What the provider will produce to evidence scope and deletion to an auditor | | | |
| 9 | Pricing terms | Write, read and base multipliers, per model, and any context-length tier | | | |
| 10 | Accounting boundary | Whether cache reads count against rate limits, quotas or committed capacity | | | |

**Worked example — CARELINE, appointment-reminder drafting (P-propose).**
Answers recorded 2026-12-10 against one frontier provider's published pages.

| # | Recorded answer | Grade |
|---|---|---|
| 1 | "Different organizations never share caches, even if they use identical prompts"; workspace isolation on the first-party API | A as published, consulted 2026-12 |
| 2 | Differs: workspace isolation on three delivery platforms, organisation-only isolation on two | A as published |
| 3 | None at present. Recorded as a change-control condition: inserting a gateway re-opens clauses 1 and 2 | A, architecture inventory |
| 4 | Representations and content hashes "held in memory only and are not stored at rest"; the geographic location of that memory is **not stated** on the pages consulted | A for the at-rest statement; undocumented for location |
| 5 | Five-minute default minimum, one-hour option; a read restarts the lifetime at no cost; entries deleted "promptly, though not immediately" after the minimum lifetime; no on-demand deletion mechanism documented | A for lifetime and expiry; undocumented for deletion on request |
| 6 | Tool definitions, system instruction, message text and images all form part of the cached prefix | A as published |
| 7 | Not stated for caching specifically; the model-retirement notice of unit 1 does not cover it | — |
| 8 | Nothing documented beyond a stated zero-data-retention eligibility. Recorded as the gap that blocks the clinical sign-off | — |
| 9 | 1.25× write at five minutes, 2× at one hour, 0.1× read on most models and 0.05× or 0.025× on named ones | A as published; D for any saving claim |
| 10 | Cache reads excluded from the input-token rate limit; three separate per-minute limits remain | A as published; D for any capacity claim |

Clauses 7 and 8 are undocumented and clause 4 only partly, and that result
drives the design rather than the contract: patient name and appointment reason
are moved after the cache breakpoint so that no identifying content enters a
cached prefix, and the cached portion is reduced to the instruction, the schema
and the clinic's standing templates. The hit rate falls and the function becomes admissible
without a clause the provider has not written. The cost of that choice is
recorded in L1 and the reason in the decision record.

**When not to use this.** Not as a procurement questionnaire sent blind — three
of the ten answers are usually already published and asking for them signals
that the published terms were not read. Not for a function with no sensitive
content in any prefix, where clauses 1–6 are recorded once at the platform
level and not per function. Not as a substitute for the residency analysis of
unit 6, which covers inference and storage as well as caches.

### ART-613-05-C — Context- and token-growth failure catalogue

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10 ·
**Owner role:** the engineer who owns the prompt assembly, reviewed by the
engineer accountable for the deployment at each prompt release ·
**Usable as-is:** yes ·
**Feeds:** ART-613-05-A (each row names the measurement that detects it),
ART-613-04-A lines L1a–L1e and L13, the regression suite of unit 2, the studio
decision record (unit 12).

Each row is a mechanism by which cost rises with no change to the work done,
and every one of them is silent in a log that records latency and totals only.

**Blank form / catalogue**

| Key | Failure | Mechanism | Detection signal | Line hit |
|---|---|---|---|---|
| F1 | Volatile prefix | A timestamp, request identifier or unsorted serialisation ahead of the breakpoint | writes on every request, reads near zero | L1a |
| F2 | Breakpoint after the varying tail | The marked prefix includes content unique to each request | write tokens ≈ full prompt on every request; reads never cover the shared prefix | L1a |
| F3 | Below the minimum cacheable length | Prompt shorter than the model's minimum; nothing is cached and no error is returned | both write and read token counts are zero | L1c |
| F4 | Lookback exhausted | A long sequential tool loop pushes the breakpoint 20 or more blocks past the last cache write, outside the lookback window | byte-identical payloads rewriting the whole prefix every request | L1a |
| F5 | Setting-induced invalidation | A tool added or removed, or a thinking, effort or speed setting changed mid-conversation, invalidating its level and all later ones | reads collapse at a known deployment or configuration change | L1a, L1c |
| F6 | Model-switch cache loss | Caches are keyed to the model; a routing change or a cascade across two models forfeits reuse across them | hit rate falls in proportion to traffic routed away | L1b |
| F7 | Fan-out write amplification | N parallel workers over the same context write N entries and read none of one another's | write tokens scale with lane count | L1a |
| F8 | Retrieval top-k creep | A quality fix raises retrieved documents per request; nobody re-measures tokens | M3 median rises with no release note about cost | L1c, L1e |
| F9 | Tool-surface accretion | Tool definitions added and never removed; the definition block is billed on every request of every loop | fixed input tokens per request rise between releases | L1c |
| F10 | Tool-result replay | Search or fetch results remain in context and are billed again on every later turn | input tokens grow superlinearly in turn count | L1c |
| F11 | Threshold crossing by cached tokens | Total input including cache reads crosses a long-context price tier; the whole request is repriced | M4 exposure rises while H is unchanged or improving | L1e |
| F12 | Tokenizer change | A model generation counts more tokens for the same text | measured token counts rise against a prior baseline with identical inputs | L1c, L1d |
| F13 | Retry storm | A failed tool call retried inside the loop multiplies both tokens and session runtime | maximum-to-median token ratio rises while the median holds | L1c, L13 |
| F14 | Semantic cache threshold drift | A similarity threshold lowered to raise the hit rate raises the false-hit rate with it | M6 corrected-hit rate rises | correctness, not cost |

**Worked example — LEDGERWORKS, period-close exception agent.** Three rows
fired in one release cycle. F9: two diagnostic tools added during an incident
and left in place, adding roughly 1,300 tokens to every request of a
twelve-turn loop — about 15,600 tokens per exception, which exceeded the
exception's own content. F10: the trial-balance extract returned by a tool in
turn two remained in context for ten further turns, so it was billed eleven
times; moving it to a summary after first use removed roughly a third of the
input tokens per exception. F13: a back-dated-receipt failure, the known
negative-inventory defect, caused the agent to retry the same posting check
five times, producing the run that set the maximum in M5 and a session-runtime
charge four times the median. None of the three changed the work done and none
appeared as an error.

**When not to use this.** Not as a checklist for a single-call function, where
F4, F7, F9, F10 and F13 cannot arise and the remaining rows are better handled
inside the measurement protocol. Not as a severity ranking: F11 and F12 are
pricing events and F14 is a correctness event, and they are not comparable. Not
as a substitute for the serving-side regression suite of unit 2, which catches
a different class of change.

## Appendix A613-05 — dated figures (perishable-12m, review by 2027-12)

Figures referenced from the body. None should be quoted without its date, grade
and provenance. Replace this appendix annually; the decision procedure in the
sections does not depend on the values. **T** marks a published commercial term
rather than a measurement, **M** a modelled figure and **S** a single-case one.

| Figure | Value | Grade / date / provenance | Case key |
|---|---|---|---|
| Cache write multiplier | 1.25× base input at the five-minute lifetime; 2× at the one-hour lifetime | A/T as published, consulted 2026-12-10 | CASE-cache-terms |
| Cache read multiplier | 0.1× base input on most models; 0.05× and 0.025× on named recent tiers | A/T as published, consulted 2026-12-10 | CASE-cache-terms |
| Cache break-even, derived | one read repays a five-minute write (1.35 against 2); two repay a one-hour write (2.2 against 3) | arithmetic from the published multipliers | — |
| Cache lookback window | a breakpoint pushed 20 or more blocks past the last cache write falls outside it | A/T as published | CASE-cache-terms |
| Cache retention | representations and content hashes "held in memory only and are not stored at rest"; entries deleted "promptly, though not immediately" after the minimum lifetime; caching stated as zero-data-retention eligible; **location of that memory not stated** | A/T as published, consulted 2026-12-10 | CASE-cache-terms |
| Minimum cacheable prefix | 512–4,096 tokens depending on model; shorter prompts are not cached and "no error is returned" | A/T as published | CASE-cache-terms |
| Cache breakpoints per request | maximum 4 | A/T as published | CASE-cache-terms |
| Documented isolation | "Different organizations never share caches, even if they use identical prompts"; workspace isolation on three delivery platforms, organisation-only on two | A/T as published, consulted 2026-12-10 | CASE-cache-terms |
| Cache lifetime accounting | measured from the start of the writing or reading request, not the end of its response; a read restarts it at no cost | A/T as published | CASE-cache-terms |
| Prompt caching detected | 8 of 17 commercial providers; **a floor, not a rate** | A, fieldwork Sep–early Oct 2024, peer-reviewed, conflicted | CASE-cache-audit |
| Global cache sharing | 7 of those 8 shared caches globally across users and organisations | A, 2024, same study | CASE-cache-audit |
| Audit test parameters | two-sample one-sided Kolmogorov–Smirnov, α = 10⁻⁸ with Bonferroni correction, 5,000-token prompts, 250 samples per setting | A, 2024, method published | CASE-cache-audit |
| Audit cost per test | roughly $1.69–$8.44 per test at 25 victim requests | A, 2024, authors' own figure | CASE-cache-audit |
| Architecture leakage | prefix caching detected in an embedding endpoint implies a decoder-only transformer; one provider's undisclosed architecture inferred | A, 2024 | CASE-cache-audit |
| Post-disclosure change | at least five of the affected providers changed behaviour, including disabling cross-organisation sharing | A, 2024–2025 | CASE-cache-audit |
| Gateway isolation argument | a gateway presents its customers to the provider as one organisation, so per-organisation isolation does not isolate them | C/S, 2026, single-author preprint, one gateway, primary not retrieved | CASE-cacheprobe-gateway |
| Agentic caching evaluation | 500 agent sessions, 4 flagship models, 3 providers, 10,000-token system instructions, 3 strategies against an uncached baseline | C, 2026, preprint, primary not retrieved, conflicted | CASE-dontbreak |
| Strategy result | all four models showed statistically significant cost reduction; full-context caching can **increase** latency; system-instruction-only caching most consistent on cost and latency | C, 2026, same study | CASE-dontbreak |
| Circulating magnitudes, excluded | 13–31% (no stated referent in the renderings retrieved) and 45–80% (third-party summary) | **excluded**, unverified | CASE-dontbreak |
| Long-context pricing, most models | full 1M window at standard rates: "A 900k-token request is billed at the same per-token rate as a 9k-token request" | A/T as published, consulted 2026-12-10 | CASE-price-terms |
| Long-context pricing, one small model | prompts over 100,000 tokens priced at 5× input, 5× output and 5× cache read; prompt length counts cache reads and writes; each request priced on its own | A/T as published | CASE-price-terms |
| Other providers' thresholds | 200,000 / 272,000 / 512,000 tokens with whole-request repricing | **excluded** — low-authority aggregations, contradictory dates and model names | — |
| Tool-use overhead | tool-enabling system instruction 286–804 tokens by model; shell tool ≈325; file editor ≈974; desktop toolset ≈4,500 (≈410 recoverable); browser toolset ≈6,600 (+≈880 all optional members) | A/T as published, consulted 2026-12-10 | CASE-price-terms |
| Server-tool pricing | web search $10 per 1,000 searches plus the tokens its results consume, billed again in later turns; fetched research paper ≈125,000 tokens | A/T as published | CASE-price-terms |
| Managed-agent runtime meter | $0.08 per session-hour, accrued only while the session is running, metered to the millisecond | A/T as published | CASE-price-terms |
| Tokenizer change | a newer generation produces approximately 30% more tokens for the same text | A/T as published | CASE-price-terms |
| Batch discount | 50% on input and output; stacks with the caching multipliers | A/T as published | CASE-price-terms |
| Agentic token consumption | ≈1000× chat or reasoning use on the same tasks; input tokens dominate cost | C, 2026, 8 models, preprint abstract | CASE-agent-tokens |
| Run-to-run token spread | up to 30× on the same task; model self-estimates correlate ≤0.39 and underestimate | C, 2026, same study | CASE-agent-tokens |
| Context length against retrieval | 13.9%–85% degradation with length across 5 models; 970/1000 items with all evidence reproduced exactly and accuracy still −24.2% against short context; masking irrelevant tokens did not remove it | B, 2025, peer-reviewed venue, primary not retrieved | CASE-ctxlen-retrieval |
| Second long-context attestation | same direction across 18 models with task complexity held fixed; degradation described as non-uniform | C, 2025, vendor-published, conflicted | CASE-context-rot |
| Semantic cache hit rate by category | 40–60% for high-repetition request categories; 5–15% for volatile ones | C, 2025, preprint, primary not retrieved | CASE-semcache-categories |
| Circulating semantic-cache rates, excluded | 20–45% "production" against 90–95% "research" | **excluded** — practitioner blogs, no instrument | — |
| Effective cost spread on identical hardware | $0.21–$15.25 per million output tokens; underutilisation penalty up to 36.3×; **prefix caching disabled, figures are upper bounds** | B, 2026, preprint, controlled, 42 runs | CASE-concurrency-cost |
| Rate-limit accounting | cache reads excluded from the input-token limit; three separate per-minute limits retained | A/T as published, consulted 2026-12; D for capacity claims | CASE-anthropic-ratelimits |
| Reserved capacity | per-model latency *target* in tokens per second, not a per-request guarantee; utilisation metric; spillover to on-demand | C/T as published, vendor page not retrievable | CASE-ptu-capacity |
| Break-even, on-premises against API | ≈50M tokens/month; 0.3–3 months small models, ~2 years medium, ~5 years larger | C/M, 2025, 54 modelled scenarios | CASE-pan-breakeven |
| 8-bit cache long-context regression | 128k retrieval 91% → 13% → 89% after a two-level accumulation fix | B, 2026-04, measured campaign, conflicted | CASE-fp8kv-validation |
| Cache-centric disaggregated serving | 115% and 107% more requests on two named clusters, trace replay | B, 2024–2025, peer-reviewed | CASE-mooncake-pd |
| MERIDIAN hit rate, second assembly | H high 0.7s on weekday traffic, ≈0 on the first request after each overnight gap | constructed arithmetic over unit 1's measured inputs | CASE-cache-arithmetic |
| MERIDIAN context tokens per completed unit | median 9,100; 90th percentile 24,600; maximum 41,000 | constructed arithmetic | CASE-cache-arithmetic |
| LEDGERWORKS inference line under a 1000× multiplier | ≈£5,000–£104,000/year against an approver line of £6,900/month | constructed arithmetic, assumed £1 = $1.26 | CASE-cache-arithmetic |
| LEDGERWORKS tool accretion | ≈1,300 tokens × 12 turns ≈ 15,600 tokens per exception from two unremoved tools | constructed arithmetic | CASE-cache-arithmetic |

## Assessment notes

**5.1 Q1 (applied).** The mark is in the classification, not the arithmetic. A
good answer reaches four distinct mechanisms and places each correctly as a
price, as capacity, or as neither; a strong answer notices that resending the
conversation is the largest of the four for a multi-turn function and is the
one with no cache in it at all. Credit any answer that identifies the semantic
cache as a probabilistic component in the read path before costing it. Penalise
answers that treat the engine's key-value cache as a billing line.

**5.1 Q3 (evidence drill).** The figure derives from the read multiplier — a
cache read at 0.1 times the base input price is a 90% reduction on the cached
*portion of the input*, at a 100% hit rate, before the write premium. A good
answer names all three qualifications and grades the sentence D as written,
because the claim as phrased is about inference cost rather than about cached
input tokens. Credit any answer that computes what the figure becomes at the
hit rate the supplier's own proposal implies.

**5.2 Q1 (applied).** Expect three token series and one ratio, with the
assembly order described. A good answer reports the hit rate separately for
cold and warm traffic rather than blending them, and identifies the single
highest-value change rather than listing five. A student who reports one
blended hit rate across a day that contains an overnight gap has not met the
requirement; one who reports the distribution of inter-request gaps and sizes
the lifetime choice against it has exceeded it.

**5.2 Q2 (judgement drill).** No option is free and the sprint constraint is
the content. A good answer prices the surcharge the current design pays — a
write premium on every request with no reads — and notices that this makes the
status quo the most expensive option, which reverses the usual bias toward
deferral. Credit any answer that moves the date after the breakpoint as a
tactical fix while scheduling the proper one, and that states how it would
confirm the downstream behaviour still works. Penalise any answer that accepts
an estimated hit rate without saying it will be measured.

**5.3 Q1 (judgement drill).** Genuinely hard and all three options are
defensible. A good answer separates the cost question from the entitlement
question and notices that the second is not settled by the first: partitioning
is the only option that removes the entitlement exposure, and it does so at a
measurable price that can be computed from the measurement protocol. Credit any
answer that writes the decision record entry — the documented scope, the date,
the principals, the falsification condition — rather than only choosing.
Penalise any answer that treats an undocumented scope as acceptable because
nothing has gone wrong.

**5.3 Q2 (applied).** The mark is in the enumeration and in the honesty of the
undocumented rows. A good answer lists the fields from the schema rather than
from the flow description, and reports which of the ten clauses the provider
has not published rather than filling them with assurances. Credit any answer
that concludes the design should change because a clause is missing, and any
answer that treats the cache as a processing location with a retention period.

**5.4 Q1 (applied).** Three measurements and one inflection point, with the
task genuinely held constant. A good answer reports accuracy and cost per
completed unit at each length and resists reporting cost per token. The
intended realisation is that the two curves cross, and that the crossing point
is a property of this model on this task. Credit any answer that verifies the
model could reproduce the relevant evidence at the longest setting, which is
the measurement that separates a retrieval failure from a length effect.

**5.4 Q2 (judgement drill).** The arithmetic decides it and the arithmetic is
not symmetric: crossing the threshold reprices the whole request, including the
cached portion, so the marginal 12,000 tokens cost far more than their own
price. A good answer computes the repriced total, compares it with the two
alternatives, and notices that splitting the request changes the work and
therefore needs an accuracy check rather than only a cost one. Credit any
answer that asks whether the threshold is on the provider's current page.

**5.5 Q1 (applied).** The distribution carries the marks. A good answer reports
median, 90th percentile and maximum with the run count, gives the
maximum-to-median ratio, and sets a ceiling with a stated reason — commonly the
90th percentile plus a margin, not the maximum. Credit explicit statement of
which tokens were cache reads, and any answer that identifies the task whose
runs were least reproducible and investigates why. The expected failure is
running each task once and reporting a mean.

**5.5 Q2 (judgement drill).** All three options are defensible and the evidence
asymmetry is the content: the cap is free and loses work, the narrower tool
surface costs capability and is reversible, the cheaper model needs an accuracy
measurement before it may enter the model at all. A good answer commits, names
the month-one measurement, and prices the reversal. Penalise any answer that
moves the tail to a cheaper model without an accuracy check, and any that sets
a ceiling at the observed maximum, which is not a ceiling.

**5.6 Q1 (applied).** Six populated lines and three switching values, each with
the plausible range of its parameter beside it. The mark is in the second half:
a switching value outside the plausible range is reported and then dropped. A
strong answer notices that for a single-call function at low volume the cache
lines are immaterial and says so in one sentence, which is the correct outcome
and not a failure to find an effect.

**5.6 Q2 (judgement drill).** A six-point margin on a two-week measurement from
a prompt that changes weekly is not a decision-grade margin, and saying so is
the answer. A good answer recommends conditionally, names the monitoring that
would detect the hit rate crossing 55%, and prices the reversal; a strong one
makes the hit rate a release gate owned by the team that ships the prompt.
Penalise any answer that treats 61% as comfortably above 55%.

**5.6 Q3 (discussion).** Genuine disagreement and both positions are
creditable. The stronger answers separate the components: prefix stability and
assembly order are the organisation's, while the matching rules, the minimum
length, the lifetime, the lookback window and the sharing scope are the
provider's. Credit the observation that ownership of the cell should follow
controllability, which puts it with the prompt owner, and that the provider's
half is what the clause set exists to pin down. Penalise answers that resolve
it by declaring one of the two studies wrong.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source | Attestation chain / notes |
|---|---|---|---|---|---|---|---|---|
| CASE-cache-audit | M1 (scanning study measuring provider behaviour across a defined sample) | A for the measurement (controlled method, peer-reviewed venue), conflicted | Audited 17 commercial inference providers for the presence and sharing scope of prompt caches by two-sample one-sided Kolmogorov–Smirnov tests on response-time distributions under a no-caching null, α = 10⁻⁸ with Bonferroni correction across three victim-request settings and across client- and server-side timing, 5,000-token prompts, 250 samples per setting, clients in California. Caching detected in 8 of 17; global cross-organisation sharing in 7 of those 8. Graded the three sharing levels (per-user leaks nothing, per-organisation slight where entitlements differ within an organisation, global highest). One provider whose API reports cache-hit tokens showed no timing signal and was separately confirmed per-user, so detection has false negatives. Prefix caching detected in an embedding endpoint implies a decoder-only transformer, inferring an undisclosed architecture. Disclosed to providers October 2024 with a 60-day window that was exceeded; at least five made changes, including disabling cross-organisation sharing. Recommended per-user-only caching, disclosure of scope, or delaying hits to look like misses. Authors' own limits: detection precision approaches chance at short prompts and short shared prefixes, cache-hit procedures cannot guarantee hits, server-side timing unavailable on some APIs, roughly $1.69–$8.44 per test at 25 victim requests, and prompt-extraction attacks were not demonstrated | 17 named commercial inference providers; academic authors | Sep–early Oct 2024 | arXiv:2502.07776, Feb 2025; ICML 2025 (PMLR v267) | **Primary read in full in this session** via `huggingface.co/papers/2502.07776` (CANON C16e route); `arxiv.org` and `proceedings.mlr.press` blocked, so the peer-review venue is attested by a search rendering of the proceedings listing | **Conflicted structurally** per C2a: one author is a co-founder of a provider in the audited sample. Grade A rather than B because the venue is peer-reviewed (C2a), with the venue attestation qualified above. Pre-2025 work date: used for a structural property of shared caches and paired in 5.3 with the 2026-12 published terms. Two placements (5.3, and the floor-not-a-rate lesson in the same section — recorded as one placement each for the prevalence finding and the instrument finding) |
| CASE-cache-terms | T1 (published commercial terms) | A as documentation of the terms as published, consulted 2026-12-10; D for any performance or saving claim | One frontier provider's prompt-caching documentation: write multiplier 1.25× base input at a five-minute lifetime and 2× at one hour; read multiplier 0.1× on most models and 0.05× or 0.025× on named recent tiers; stated break-even "after one cache read" at five minutes and after two at one hour; minimum cacheable prefix 512–4,096 tokens by model with shorter prompts silently not cached and "no error is returned"; maximum 4 breakpoints per request; exact-prefix matching with render order tools → system → messages and invalidation cascading to all later levels; a lookback that excludes an entry once the breakpoint sits 20 or more blocks past the last cache write; lifetime measured from the start of the writing or reading request with reads restarting it at no cost; cache representations and content hashes "held in memory only and are not stored at rest", entries deleted "promptly, though not immediately" after the minimum lifetime, and caching stated as zero-data-retention eligible, with no geographic location given for that memory; and the isolation statement that "Different organizations never share caches, even if they use identical prompts", with workspace isolation on three delivery platforms and organisation-only isolation on two | frontier model provider, published developer documentation | as published | consulted 2026-12-10 | `platform.claude.com/docs/en/build-with-claude/prompt-caching` — **primary retrieved and read directly in this session**, in two parts using the fetch offset parameter (host not previously on the run's reachable list) | Quotations reproduce the source's own spelling (CANON C6a). Distinct from CASE-price-terms: a different document establishing mechanics and isolation rather than prices, though the same publisher, so the two are not independent attestations and the body does not treat them as such. Two placements (5.1 economics and mechanics; 5.3 isolation scope) |
| CASE-price-terms | T1 (published commercial terms) | A as documentation of the terms as published, consulted 2026-12-10; D for any performance or saving claim | The same provider's pricing documentation: the full million-token window at standard rates for most current models, stating that "A 900k-token request is billed at the same per-token rate as a 9k-token request"; one small model priced by prompt length, with prompts over 100,000 tokens at 5× input, 5× output and 5× cache read, where prompt length counts all input tokens including cache reads and writes and each request is priced on its own; a 50% batch discount that stacks with the caching multipliers; a 1.1× multiplier for pinned-region inference applying to cache reads and writes and to the over-threshold prices; tool-use overheads of 286–804 system-instruction tokens by model, ≈325 for a shell tool, ≈974 for a file editor, ≈4,500 for a desktop-control toolset and ≈6,600 for a browser toolset; web search at $10 per 1,000 searches with results billed as input tokens in later turns as well; a fetched research paper estimated at ≈125,000 tokens; managed-agent session runtime at $0.08 per session-hour accrued only while running; and the statement that a newer tokenizer produces approximately 30% more tokens for the same text | frontier model provider, published pricing and tool documentation | as published | consulted 2026-12-10 | `platform.claude.com/docs/en/about-claude/pricing` — **primary retrieved and read directly in this session** | Quotations reproduce the source's own spelling. One publisher's terms; establishes what one provider charges on one date and nothing about any other provider or about any saving. Two placements (5.4 long-context tier; 5.5 tool and runtime overheads) |
| CASE-dontbreak | P1 (controlled evaluation across providers, method published) | C (preprint; primary not retrieved), conflicted | Evaluation of prompt-caching strategies for long-horizon agentic tasks: 500 agent sessions on a multi-turn research benchmark whose agents autonomously issue web-search tool calls, four flagship models across three providers, 10,000-token system instructions, comparing full-context caching, system-instruction-only caching and caching that excludes dynamic tool results against an uncached baseline. All four models showed statistically significant cost reductions with caching enabled; full-context caching can paradoxically increase latency; system-instruction-only caching gave the most consistent benefit across cost and latency | professional-services firm (PwC-affiliated authors) | 2026 | arXiv:2601.06007, v1 9 Jan 2026, v2 31 Jan 2026 | Search-index renderings of the abstract, the HTML version's figure caption and the listing; `huggingface.co/papers/2601.06007` returned 404 and `arxiv.org` is blocked | Conflicted: the publisher sells agentic implementation services. A 13–31% range appears in renderings with no stated referent and a third-party wiki claims 45–80%; **neither is asserted and both are recorded as excluded**. Only the directional findings are used. Two placements (5.2 strategy comparison; 5.5 fan-out and static-preamble aspect) |
| CASE-cacheprobe-gateway | P1 (instrumented audit with released instrument, n = 1 gateway) | C (single-author preprint; primary not retrieved) | Audit of prompt-cache isolation through an API gateway, arguing that because the gateway presents all of its downstream customers to the upstream provider as a single organisation, a provider's per-organisation cache-isolation guarantee does not isolate the gateway's customers from one another. Builds explicitly on the 17-provider audit above; an accompanying public repository implements the probe against direct, gateway and platform access paths | independent single author; one named gateway | 2026 | arXiv:2605.30613, 28 May 2026, cs.CR | Search-index renderings of the abstract, the listing and the repository index; `arxiv.org` blocked | P1 at Grade C per C12a (instrumented, method and instrument published, n = 1). Used for the structural argument only; no quantity is taken from it. A related vulnerability-database entry reporting cross-customer cache reuse in pooled gateway configurations states on its own page that the findings are not independently verified and is **excluded**. One placement (5.3) |
| CASE-timing-sidechannel | P1 (demonstrated exploit against named serving systems) | C (preprint; primary not retrieved) | Timing side channels in LLM serving systems demonstrated against shared prefix caches and semantic caches on named commercial services, with a proposed mitigation of sharing prefix caches only in blocks of at least k tokens | academic | 2024 | arXiv:2409.20002 | Search-index rendering | Grade A/B for existence and **D for prevalence** per C2a: a demonstrated exploit is not an incidence rate, and the body asserts no frequency. Pre-2025 work date: used for the existence of the channel and paired in 5.3 with the 2026-12 terms and the 2026 gateway audit. One placement (5.3) |
| CASE-ctxlen-retrieval | P1 (controlled measurement isolating input length from retrieval quality) | B (peer-reviewed venue; primary not retrieved, so graded down per C16) | Five open and closed models on mathematics, question-answering and coding tasks with input length varied and the task held constant: degradation of 13.9%–85% as input length grew. The decisive control is that one 8-billion-parameter model with a stated 128,000-token window reproduced all the relevant evidence with exact matches on 970 of 1,000 multiple-choice items and its accuracy still fell 24.2% against the short-context version of the same task; a comparable drop persisted when all irrelevant tokens were masked. The authors' mitigation is to have the model recite the retrieved evidence before answering, converting the long-context task into a short-context one, which improved one frontier model by up to 4% on an already strong long-context benchmark baseline | academic (US and Israeli institutions) | 2025 | arXiv:2510.05381, 6 Oct 2025; Findings of EMNLP 2025 | Search-index renderings of the abstract, the arXiv HTML and the venue listings; `huggingface.co/papers/2510.05381` returned 404, `arxiv.org` and `aclanthology.org` blocked | The 24.2% figure is attributed in the renderings to one model and one dataset; the body states which, and does not generalise it. One placement (5.4) |
| CASE-context-rot | P1 (controlled benchmark measurement across 18 models) | C (vendor-published, no peer review, primary not retrieved), conflicted | Study holding task complexity fixed and varying only input length across eighteen models, reporting that performance becomes less reliable as inputs grow and that the decline is non-uniform rather than smooth | retrieval-infrastructure vendor's research publication | 2025 | 2025 | Search-index rendering; `trychroma.com` not fetched within this chapter's fetch budget | **Conflicted:** the publisher sells retrieval infrastructure and a finding against long context favours its product. Used only as a second attestation of direction, and the body states that it and CASE-ctxlen-retrieval disagree on whether the decline is gradual or stepped — the disagreement is the teaching content (C12h). One placement (5.4) |
| CASE-semcache-categories | P1 (controlled evaluation of a cache design against workload categories) | C (preprint; primary not retrieved) | Category-aware semantic caching for heterogeneous workloads, reporting hit rates of 40–60% for high-repetition request categories against 5–15% for low-repetition or volatile categories within the same system | academic | 2025 | arXiv:2510.26835, Oct 2025 | Search-index rendering; `arxiv.org` blocked | Used for the point that a semantic cache's hit rate is a property of the traffic mix and that a blended rate averages populations that behave differently. Two placements (5.1 the semantic cache as a distinct mechanism; 5.2 referenced in the measurement discipline) |
| CASE-semcache-metrics | M2 (methodological argument with proposed metrics) | C (preprint; primary not retrieved), conflicted | Argues that offline ranking metrics misrepresent semantic-cache performance because the deployment objective is the precision of served cache hits sustained across utilisation levels, and proposes cache-aware metrics accordingly | academic authors with an in-memory-database vendor | 2026-06 | arXiv:2606.19719 | Search-index rendering | **Conflicted:** one author's employer sells a semantic cache. Modelled and methodological throughout; establishes what should be measured, not what any system achieves, and the body says so. One placement (5.2) |
| CASE-agent-tokens | P1 (controlled benchmark measurement) | C (preprint; abstract read, full method not retrieved) | Eight frontier models on a verified software-engineering benchmark: agentic use consumed roughly 1000× the tokens of chat or reasoning use, with input rather than output tokens driving cost; runs on the same task differed by up to 30× in total tokens; accuracy peaked at intermediate cost and saturated above it; models predicted their own token use with correlations no higher than 0.39 and systematically underestimated | academic (Stanford-affiliated) with industry co-authors | 2026 | arXiv:2604.22750, Apr 2026; NeurIPS 2026 listing | Reused from the volume ledger (abstract read in unit 4 via `huggingface.co/papers/2604.22750`) | Second of four placements across the volume. Used here for the multiplier and for the run-to-run distribution, which is the aspect unit 4 did not develop. One placement (5.5) |
| CASE-pan-breakeven | M2 (modelling study) | C | Cost-benefit analysis across 54 on-premises-against-API scenarios: break-even 0.3–3 months for small open-weight models, about two years for medium and about five for larger; on-premises mainly viable above approximately 50 million tokens a month or under strict residency | multi-provider, academic | 2025 | arXiv:2509.18101 | Reused from the volume ledger; `huggingface.co/papers/2509.18101` returned 404 in unit 4, so the row remains a search-index rendering | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used here for the token-volume threshold as the mechanism by which context length moves break-even (5.4) and for the resolution of the specification's conflict (5.6). Two placements (5.4, 5.6) |
| CASE-concurrency-cost | P1 (controlled measurement, method published, instrument released) | B (preprint, controlled, 42 + 56 runs) | Measured effective cost per million output tokens across six serving configurations at seven arrival rates, with a 56-run replication on an older accelerator: $0.21–$15.25 on identical hardware, underutilisation penalty up to 36.3× at 1 req/s, repeat-run coefficient of variation ≤0.31%; and a survey of more than fifteen public cost calculators finding over 90% accept only a model name and token counts | independent author, open-source serving engine on rented accelerators | 2026 | arXiv:2606.11690, Jun 2026 | Reused from the volume ledger (primary read in full in unit 4 via `huggingface.co/papers/2606.11690`) | Third of four placements across the volume; one remains. Used here **only** for the aspect unit 4 left aside: the author disabled prefix caching and speculative decoding, so the figures are upper bounds and cannot be combined with a cache hit rate. Its appearance in 5.2 is a methodological aside about how its figures were derived and is **referenced in grading, not a placement** (C12k). One placement (5.6) |
| CASE-anthropic-ratelimits | T1 | A as documentation of the published terms, consulted 2026-12; D for any capacity or performance claim | Published API rate-limit terms: three independent per-minute limits (requests, input tokens, output tokens) per model class at organisation level; sub-minute enforcement; cache reads excluded from the input-token limit; and the statement that the limits "represent maximum allowed usage, not guaranteed minimums" | frontier model provider, published API terms | as published | consulted 2026-12 | Reused from the volume ledger (primary retrieved and read directly in unit 2) | Third of four placements across the volume; one remains. Used here for the accounting boundary that decides whether two unit costs are comparable. Quotation reproduces the source's own spelling. One placement (5.6) |
| CASE-ptu-capacity | T1 | C (downgraded from A under CANON C16: the vendor documentation page was not retrievable in this or an earlier session) | Published reserved-capacity terms: a provisioned unit is a fixed quantity of model processing capacity, quota-bound per subscription and region; the documentation states a per-model latency *target* in tokens per second rather than a per-request guarantee, provides a utilisation metric and offers spillover to on-demand capacity | hyperscale model provider, published terms | as published | consulted 2026-12 | Reused from the volume ledger; `learn.microsoft.com` outside this session's allowlist | Third of four placements across the volume; one remains. Used here for committed capacity fixing the denominator and leaving the numerator to the workload. One placement (5.6) |
| CASE-mooncake-pd | P1 (systems measurement, trace replay) | B (peer-reviewed, best paper; primaries not retrieved) | Cache-centric disaggregated prefill/decode architecture serving a large commercial service, reporting 115% and 107% more requests handled on two named accelerator clusters, with experiments replaying traces of real workloads against a stand-in model of the same architecture rather than live traffic | large commercial chatbot operator with academic co-authors | 2024–2025 | 2024–2025 | Reused from the volume ledger | Used here for the structural point that a cache can be the organising principle of a serving architecture rather than an optimisation on top of one. The ledger records no placement count for this case; this is at most its second. One placement (5.1) |
| CASE-niah-cliff | P1 (controlled benchmark measurement) | C (preprint; primary not retrieved) | Cache quantisation reported to move the long-context retrieval cliff rather than to lower accuracy uniformly | academic | 2026 | 2026 | Reused from the volume ledger | Second of four placements across the volume. Used here for the interaction between the context channel and the precision channel. One placement (5.4) |
| CASE-fp8kv-validation | P1 (measured validation campaign across four models and two accelerator generations; method published) | B for the measurements; conflicted | Validation of 8-bit cache and attention quantisation in the dominant open-source serving engine, which found and fixed a long-context accuracy regression — 128k retrieval 91% at 16-bit, 13% at 8-bit, 89% after a two-level accumulation fix — traced to accumulation precision in the accelerator's 8-bit tensor cores | open-source serving project; authors at a hyperscale cloud provider and at the vendor shipping the commercial distribution | 2026-04 | 22 Apr 2026 | Reused from the volume ledger (primary read directly in unit 3 via raw file hosting) | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used here as the measured instance of context length bought, billed and not delivered. Conflicted: the authors' employers sell the stack under test. One placement (5.4) |
| CASE-ukb-radiology | P2 (documented implementation, named organisation) | C | On-premises open-weight LLM service for radiology on a single server with eight 80 GB accelerators, isolation-first design with the model and its caches held inside the organisational boundary | hospital radiology service, named organisation | 2025 | 2025 | Reused from the volume ledger | **Fourth of four permitted placements across the volume; exhausted — not to be cited again in SIE 613.** Used here for the single aspect this chapter needs: a local topology holds its caches inside the boundary and pays unit 4's utilisation penalty for them. One placement (5.3) |
| CASE-aiact-logging | S1 (binding regulation) | A for the text as published, cited to the article | High-risk systems must technically allow automatic event logging over the system's lifetime (Art 12), with a retention floor of at least six months for deployers and providers (Arts 19, 26(6)) | European Union, binding regulation | in force | 2024 | Reg (EU) 2024/1689; reused from the volume ledger (`eur-lex.europa.eu` serves zero bytes per CANON C16, v2.6) | Exempt from the case-density count as quoted legal text and from the placement ceiling (CANON C12, C12i, C12o), and registered with its articles so a reader can check. Supports what is required, never what is done. One placement (5.3) |
| CASE-cache-arithmetic | P5 (constructed; composited from unit 1's measured inputs, unit 4's worked example and the published price points) | C — supports no empirical claim; it is arithmetic | The MERIDIAN and LEDGERWORKS worked figures of this chapter: hit rate before and after re-assembly, effective input price, context tokens per completed unit, the inference line under a thousand-fold agent multiplier, and the tool-accretion and result-replay token counts | constructed, this volume | 2026-12 | this chapter; populates ART-613-04-A lines L1a–L1e and L14 | ART-613-05-A, ART-613-05-C | **Excluded from the case-density count as arithmetic** per CANON C12, and labelled constructed. The several appearances are one arithmetic object and carry one key |
| CASE-peng-cache | P2 (instrumented, N=1 — a single-developer case study, reported as one) | C | Two 28-day periods on one production monorepo comparing a prompt-cached external frontier API against quantised models served on-premises, reporting a 99.3% cache hit rate and an effective external price below a shared on-premises allocation | single developer, software, Taiwan market parameters | 2026 | arXiv:2607.13080, 13 Jul 2026 | Reused from the volume ledger; `huggingface.co/papers/2607.13080` returned 404 in unit 4 | **Exhausted at four placements in SIE 613 and not cited as evidence here.** It appears in 5.6 as the object of a grading discussion — why its conclusion rests on a hit rate that is a property of one repository's prompt assembly — and is therefore **referenced in grading, not a placement** (C12k). Reported as N=1 per CANON C13.6. **Excluded from this chapter's density count**, since it supports nothing here |

## Handback note

**Counts.** Body text 4,913 words across six sections (735, 827, 880, 878,
741, 852); opening 164. Twenty-two register rows; one S1 row of quoted legal
text, one constructed row and one referenced in grading only are excluded from
the density count (C12, C12i, C12k), leaving nineteen: P1 ×11, T1 ×4, M2 ×2,
M1 ×1, P2 ×1. Sixteen are dated 2025-01 or later; the three older ones carry
structural properties and are each paired with 2026 material. Eleven rows are
reused from the ledger without re-searching, and every section carries two or
more. Three artefacts — measurement protocol, clause set, failure catalogue —
no kind repeated and none repeating chapter 4's three (C10a). ART-613-04-A was
extended, not rebuilt, with its L-numbering preserved.

**Placements.** Now exhausted at four: `CASE-pan-breakeven` (its reserved last
placement, as instructed), `CASE-fp8kv-validation`, `CASE-ukb-radiology`. One
remains for `CASE-concurrency-cost`, `CASE-anthropic-ratelimits` and
`CASE-ptu-capacity`; two for `CASE-agent-tokens` and `CASE-niah-cliff`.
`CASE-peng-cache` was not placed: its one appearance is a grading discussion,
marked as such. `CASE-mooncake-pd` carries no ledger count and its row says so.

**CANON against specification.** The specification cites arXiv 2607.13239;
C13.6 forbids it and I did not. 2607.13080 is reported as N=1 wherever
mentioned. The specification frames the unit as cost alone and omits that a
cache is shared storage; C12p makes the 17-provider audit the strongest
evidence available, so 5.3 treats isolation as prior to cost and the unit
addresses LO1 as well as LO2. **Recommended amendment: unit 5's indicative
content should name cache sharing scope and context residency.** Its "long
contexts extend break-even by multiples" is looser than the evidence: the
multiple comes from tokens per unit of work, from a per-request price tier that
counts cached tokens toward its threshold, and from serving-side memory — and
one of the three is a dated contract term, not a property of long context.
Nothing in the unit is unteachable.

**Could not support.** No measured prompt-cache hit rate for an AI retrofit
into a named incumbent records system was located; the search covered provider
documentation, gateway operator publications, evaluation-practice and
practitioner write-ups, and preprint servers. Nor was any semantic-cache
corrected-hit rate from a deployment located, which is why ART-613-05-A
specifies that measurement instead of citing one. Both are gaps in the record,
consistent with C14.3. Six figures that would each have strengthened a section
are excluded as Grade D with no published instrument, and named in the body or
appendix where they would have sat: two cache-utilisation figures and a median
agent-turn token count from vendor and practitioner posts, the 13–31% and
45–80% magnitudes circulating around the agentic caching evaluation, other
providers' long-context thresholds from contradictory aggregation sites, and a
vulnerability-database entry whose own page says it is unverified.

**Hosts and routes.** `platform.claude.com` **serves full primary text and is
not on the run's reachable list**: two provider primaries were read directly
from it here, the prompt-caching and the pricing documentation, the second long
enough to need the offset parameter. The run should add the host.
`huggingface.co/papers/` served 2502.07776 in full — this chapter's strongest
case — and 404'd for 2510.05381 and 2601.06007, so C16e's roughly even hit rate
holds. Blocked hosts were not attempted. Eight searches, six fetch attempts,
three primaries read in full.
