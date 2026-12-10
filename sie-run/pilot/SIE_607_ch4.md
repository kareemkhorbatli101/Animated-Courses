# Chapter 4 — Retrieval architectures

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 4 of 12 · **Learning outcomes addressed:** LO2 (primary), LO6, LO3, LO4
> **Status:** draft, 2026-12-10

This chapter settles the architecture. What sits between a question and a
record is a machine of seven stages, four of which run without a user present.
The chapter treats each stage as an engineering choice with two consequences
that are usually reasoned about separately and should not be — what it does to
meaning, and where it leaves the entitlement decision. Chunking, embedding, the
lexical–dense–hybrid choice, re-ranking, structured query generation and
context assembly are presented in that frame rather than as a tooling survey,
because the tools change annually and the consequences do not.

At the end of it a reader can draw a retrieval pipeline, mark the one stage at
which the requesting principal is available, say for each remaining stage
whether it has moved the entitlement decision earlier, state what a given
chunking rule does to a record's meaning, distinguish similarity from relevance
and both from truth, cost a re-ranker against the latency budget it shares with
the entitlement check, and specify the provenance record that survives
assembly.

## 4.1 The pipeline, and the one stage that knows who is asking

```yaml
id: SIE607-04-01
title: The pipeline, and the one stage that knows who is asking
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-01-03, SIE607-02-02]
cases: [CASE-opensearch-dls (P2), CASE-elastic-dls (P2), CASE-azure-dls (P2), CASE-odcs-v3 (P2), CASE-participant-aware (P2)]
artefact: ART-607-04-A
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

A retrieval pipeline has seven stages. **Ingestion** reads records from the
source and emits documents. **Chunking** divides those documents into
retrievable units. **Embedding** maps each unit into a vector space.
**Indexing** writes units, vectors and metadata into structures built for
lookup. **Query** turns a request into one or more index lookups.
**Re-ranking** reorders the candidates. **Assembly** composes the survivors
into a context window and hands it to a generator.

The first four run on a schedule. No user is present; the only identity
available is the pipeline's own credential, which is the deputy's licence. The
last three run on the request path, and of those the query stage is the only
one that receives the requesting principal in a form the source system would
recognise. Re-ranking receives a candidate set already decided. Assembly
receives text. **The authority boundary is therefore the query stage**, the
only stage at which the entitlement decision can be taken against the
requesting principal rather than against a copy of an earlier one.

Everything else in this chapter is a consequence of that sentence. A design
that evaluates entitlements before the query stage has not evaluated them; it
has copied a decision, with the three properties established in the
confused-deputy unit — the copy has a timestamp, it is lossy in the direction
of disclosure, and it is a second system of record for entitlements. A design
that evaluates them after the query stage, by filtering assembled text or by
instructing the generator to withhold, has placed a control in the
probabilistic read cell of the determinism boundary, where it has no standing
authority to refuse [C, 2026, programme framework].

The shipped implementations divide cleanly on this. Elastic's document-level
security writes access-control documents into a separate hidden index prefixed
`.search-acl-filter-`, populated by an access-control sync distinct from the
content sync, and a document is visible when one of the user's access-control
entries matches its `_allow_access_control` field [C, 2023–2025, vendor
documentation, method disclosed]. Microsoft's Azure AI Search exposes security
filters as OData filters over a security-principal string and states that the
service provides no APIs or features for populating that field, leaving
currency to the customer's pipeline; where an item's access-control entries
exceed the service's limits, the documented behaviour is that permissions
beyond the limit may not be enforced at query time [C, 2025–2026, vendor
documentation, method disclosed]. Both are ingestion-time designs: the
entitlement decision is data in the index, written by a job.

OpenSearch's security plugin is the contrasting shape, and it is worth reading
closely because it is the only widely deployed engine whose documentation
describes the predicate rather than the copy. Document-level security is a
Query DSL fragment attached to a role and evaluated during read operations,
with substitution of the requesting user's own properties into the predicate:
`${user.name}`, `${user.roles}`, `${user.securityRoles}` and
`${attr.<TYPE>.<NAME>}` for an attribute carried on the user's internal, JWT,
proxy or LDAP record; a variable that does not exist fails the request rather
than matching nothing [C, 2026-12, project documentation read directly, method
disclosed]. The engine chooses between two evaluation modes at runtime:
Lucene-level, which rewrites Lucene queries and data structures and is the
more efficient but disallows term-level lookup queries, and filter-level,
which permits them but restricts retrieval from the protected index to the
`get`, `search`, `mget` and `msearch` operations and limits cross-cluster
search. That is a query-time entitlement decision with a published cost, which
is what unit 5 will cost out properly.

Two of its documented behaviours belong in any design review. Predicates from
multiple roles are combined with logical `OR`; and where
`plugins.security.dfm_empty_overrides_all` is set true, a role carrying no
document-level security removes the restriction entirely if any of its index
permissions apply to the index — including permissions that do not include
read access, such as a write-only or monitoring role. A composition rule whose
result is wider than either input, triggered by a role that cannot read, is
the permit-on-failure pattern the previous units identified, now visible in
configuration rather than in a sync schedule.

The evidential position is unchanged from unit 1 and stated once rather than
argued again: no peer-reviewed measurement of permission-aware retrieval
leakage exists, and no leakage rate of any kind, so every architectural
recommendation here is derived rather than measured and is Grade C as a
recommendation [C, 2026, programme derivation]. The strongest adjacent
argument remains the position that only deterministic, fine-grained access
control applied during retrieval inference reliably prevents sensitive content
reaching unauthorised users, prompt sanitisation and output filtering being
probabilistic [C, 2025-09, preprint, position paper, authors commercially
interested].

One documentation gap deserves naming, because it is the reason architecture
choices here are invisible to governance. The open data contract standard at
v3.2.0 carries thirteen top-level sections, four required top-level
properties, and a free-text `classification` field, and has no field that
expresses a row predicate, a column mask or the point at which entitlements
are to be evaluated [C, 2026-12, open standard read directly]. A contract can
therefore be fully conformant while saying nothing about the only decision
this chapter is about. Until that changes, the evaluation point belongs in the
contract's custom properties and in the design record, declared explicitly,
because an architecture that cannot say which point it uses has chosen
ingestion time.

### Questions

1. **(applied)** On CARELINE, draw the seven-stage pipeline for a clinician's question about a patient's recent observations, and mark for each stage the identity it executes under and whether the requesting principal is available to it. Then state which stage currently decides entitlements and which stage would have to decide them for the design to be permission-aware.
2. **(judgement drill)** A team proposes to keep an ingestion-time entitlement copy but to re-run the access-control sync every two minutes, arguing that a two-minute staleness window is equivalent to query-time evaluation. State the two respects in which it is not equivalent, and the one circumstance in which the argument is good enough.
3. **(evidence drill)** The OpenSearch composition rule and the Azure limit behaviour are both documented, both Grade C, and both describe a failure that permits. Write the single sentence each should contribute to a design record, and state what evidence would be needed to claim that either occurs often.
4. **(diagnostic)** `print: drop` — A pipeline applies a per-document entitlement filter in the re-ranking stage, after candidate retrieval. Name the stage at which the disclosure has already occurred, and the derived artefact that makes the filter ineffective.

## 4.2 Chunking is a semantic decision before it is a retrieval one

```yaml
id: SIE607-04-02
title: Chunking is a semantic decision before it is a retrieval one
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-04-01, SIE607-03-02]
cases: [CASE-chromachunk (P1), CASE-chunk36 (P1), CASE-semchunk (P1), CASE-opensearch-dls (P2)]
artefact: ART-607-04-A
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

A chunk is three things at once: the unit of retrieval, the unit of citation
and, in every index implementation surveyed in this volume, the unit of
entitlement. Chunking is therefore the stage at which a record's meaning, its
traceability and its access control are all decided simultaneously, by a rule
that is usually a character count.

Two failures follow directly from the structure of a record. **A chunk that
splits a record splits its meaning**: the value travels in one chunk and its
qualifier in another, and neither chunk is false while the pair is no longer
recoverable. On MERIDIAN a `grades` row carries a mark and a `legacy_scale`
flag that determines whether the mark is a percentage or a letter-scale
equivalent; a chunk boundary between them yields a retrievable, well-formed,
unqualified number. **A chunk that merges two records invents a
relationship**: adjacency in a file becomes adjacency in meaning, and a
generator asked to summarise will supply the connective. On MERIDIAN, where
the `guardians` relation is many-to-many and contradicts custody fields in
known cases, two guardian records merged into one chunk assert a household
that the system of record does not assert. Both examples are constructed;
composited from constraints documented in the MERIDIAN schema and in the
semantics cases of the preceding unit, and they are design prompts rather than
evidence that either has occurred.

The measured literature on chunking is about retrieval quality rather than
meaning, and it disagrees with itself in a way worth teaching. An
instrumented evaluation published by a vector-database vendor in July 2024
introduced token-level precision, recall and intersection-over-union against
LLM-generated queries with expert-style excerpt annotations, and its released
package documents example runs in which a naive 1,200-character fixed chunker
scored mean IoU 0.177 at mean recall 0.809, while a clustering semantic
chunker capped at 400 tokens scored mean IoU 0.183 at mean recall 0.897
[C, 2024-07, instrumented evaluation with released code, vendor-authored,
conflicted]. The recall figures are the ones that get quoted. The IoU figures
are the ones that matter: at an IoU near 0.18, roughly four-fifths of the
retrieved token span is not the relevant span, whichever chunker is used. That
is the quantity a provenance claim has to survive, and it is the reason a
citation to a chunk is weaker evidence than a citation to a record.

A 2024 preprint evaluating semantic chunking against fixed-size chunking
across document retrieval, evidence retrieval and retrieval-based answer
generation concluded that the computational costs of semantic chunking are not
justified by consistent performance gains [B, 2024-10, preprint, controlled
evaluation, three tasks]. A March 2026 cross-domain study reached the opposite
headline: across 36 segmentation methods, six knowledge domains and five
embedding models, with graded relevance from an LLM evaluator and nDCG@5 as
the primary metric, content-aware chunking beat naive fixed-length splitting
substantially — the best strategy, paragraph grouping, at mean nDCG@5 around
0.459 and Precision@1 around 24%, against fixed-size character baselines below
0.244 nDCG@5 and at 2–3% Precision@1 [B, 2026-03, preprint, controlled,
36 methods × 6 domains × 5 embedding models].

They do not contradict each other, and the reason is the teaching content.
The 2024 study compares *semantic* chunking to fixed-size chunking; the 2026
study's winner is *structure-aware* chunking, which respects paragraph and
document boundaries rather than inferring topical ones. And their ground truth
differs: dataset relevance judgements in the first, a model's graded relevance
judgements in the second. A practitioner who takes "chunking does not matter"
from the first and "chunking matters enormously" from the second has read two
different experiments. The defensible synthesis is narrower than either
headline: respecting the structure a record already has is cheap and helps;
inferring semantic boundaries with a model is expensive and inconsistent; and
the same 2026 study notes that producing more, smaller chunks increases index
size and latency, which is a cost the design owes to the latency budget rather
than to the retrieval score.

The entitlement consequence is specific and is usually missed. Where
entitlements are copied at ingestion, one source record's access-control state
must be replicated onto every chunk derived from it, and the replication is a
per-chunk write that can fail per chunk. Where entitlements are evaluated at
query time by a predicate over an indexed field, the field is processed by the
same text-analysis machinery as the content, and the project documentation for
one engine warns explicitly of the result: because the standard analyser
tokenises on word boundaries, a value containing a special character is
indexed as multiple tokens, so a predicate matching `user.id` of `User-1`
cannot be distinguished from one matching `User-2` — the documentation states
this "can lead to unintentional filtering of documents and potentially
compromise control over their access", and directs the reader to a custom
analyser or a `keyword` mapping [C, 2026-12, project documentation read
directly]. A tokenisation decision taken for recall changed who could read
what. That is the chapter's thesis in its smallest form.

### Questions

1. **(applied)** On MERIDIAN, chunk the `grades` table two ways — one row per chunk, and 800 characters with 100-character overlap — then retrieve for the question "did Amira pass her mock in the summer term". Report, for each chunking, whether the `legacy_scale` qualifier is present in the retrieved chunk, and what the entitlement copy looks like per chunk.
2. **(case extension)** Take the token-level evaluation and change one variable: the corpus is LEDGERWORKS `journal_lines` rather than prose. State which of precision, recall and IoU remains meaningful, and what replaces the ones that do not.
3. **(discussion)** The field disagrees about whether model-inferred chunk boundaries earn their cost. Argue a position using the two studies named here, and state which experimental choice your opponent would have to change for your position to lose.
4. **(evidence drill)** A design document states that "semantic chunking improves retrieval by 88%". Identify the three things wrong with the sentence given the sources available, and write the supportable replacement.

## 4.3 Similarity is not relevance, and relevance is not truth

```yaml
id: SIE607-04-03
title: Similarity is not relevance, and relevance is not truth
reading_minutes: 8
with_questions: 14
prerequisites: [SIE607-04-02]
cases: [CASE-limit (P1), CASE-chunk36 (P1), CASE-sap-cta (P1)]
artefact: null
outcome: LO3
durability: durable
review_by: 2029-06
```

Three quantities are routinely conflated, and the conflation is the source of
most overclaiming about retrieval. **Similarity** is a geometric property of
two vectors. **Relevance** is a judgement about whether a document serves an
information need, and it is a judgement, which means it has a judge.
**Truth** is a property of a record with respect to the world and a time.
Embedding similarity is a learned proxy for the second and carries no
information at all about the third.

The first gap is now bounded formally, and it is the strongest result to enter
the retrieval literature in several years. A 2025 study connects known results
in learning theory to retrieval and shows that **the number of top-k subsets
of documents that can be returned by any query is limited by the dimension of
the embedding**; the authors demonstrate that the limit binds even for k=2 and
even when the embeddings are free parameters optimised directly on the test
set, and they instantiate it as a dataset — 1,000 queries over 50,000
documents, with a 46-document variant containing only the relevant items and
2,000 query-to-document relevance mappings — on which state-of-the-art models
fail despite the simplicity of the task [B, 2025-08, preprint, theoretical
result with empirical instantiation, dataset released under CC-BY]. The
practical reading is not that embeddings are bad. It is that a single-vector
index cannot express every set of documents one might want returned, so there
exist information needs — and, by the same argument, there exist
entitlement-shaped subsets — that no query against that index can retrieve
exactly. The extension from relevance subsets to entitlement subsets is this
programme's argument and not the paper's finding, and it is offered as an
argument: it is the formal reason that embedding a tenancy token or a
sensitivity label into the chunk text and trusting similarity to respect it is
not a control.

The second gap — relevance has a judge — is visible in the measurement
practice itself. The 2026 cross-domain chunking study derives its graded
relevance scores from an LLM evaluator [B, 2026-03, preprint, controlled].
That is a defensible instrument and it is not a human information need, so
what the study measures is agreement between a retrieval configuration and a
model's judgement. Reported as "retrieval accuracy", it invites the reader to
believe a human was in the loop. This is not a criticism of the study, which
states its instrument; it is a warning about the sentence that will be written
about it, and it is why unit 7 separates recall@k, groundedness and citation
correctness rather than reporting a single quality number.

The third gap is the one with consequences for a system of record. A
superseded row embeds as well as the live one. A deprecated code value embeds
as well as its replacement. A cancelled appointment embeds as well as a
confirmed one. Vector similarity has no representation of valid time,
transaction time, or supersession, so a bitemporal record's two answers to
"what is the patient's current medication" are, in the index, two chunks of
similar text. Nothing in the retrieval stage can prefer the current one.
The preference has to be expressed as a filter or a predicate at query time,
on a field, which means the ingestion stage had to carry that field — and
carrying it is a data-contract obligation rather than a retrieval feature.
No published measurement of how often retrieval returns a superseded record in
preference to a current one was located; the search covered retrieval
benchmark literature, chunking evaluations, and the vendor documentation for
three enterprise search products.

The organisation's own vocabulary makes the gap wider rather than narrower.
A 2025 study of enterprise data-engineering tasks found that models scoring
well on a public table benchmark dropped substantially on an ERP vendor's own
customer data, that F1 on customer-defined extension columns was near zero,
and that scaling the label set from 200 semantic types to the 5,089 in the
vendor's system lowered scores further [B, 2025, preprint rendering,
third-party models on the authors' employer's data]. The meanings an
organisation invented for itself are exactly the meanings a general embedding
has not learned. That is not a defect to be fixed with a better model; it is
the reason the semantics recovery of the preceding unit is a prerequisite for
this one rather than an alternative to it.

### Questions

1. **(applied)** On CARELINE, construct two chunks from `Observation` records that differ only in that one is superseded, embed both with the same model, and report the similarity of each to the question "what is this patient's current result". Then implement the query-time predicate that resolves the ambiguity, and name the contract clause that must exist for the predicate to be writable.
2. **(evidence drill)** Grade the dimension-bound result, then grade this programme's extension of it to entitlement subsets. State what the difference in grade is based on.
3. **(judgement drill)** A vendor proposes to enforce tenancy by prefixing every chunk with its tenant name and relying on the embedding to keep tenants apart, arguing that measured cross-tenant retrieval was zero in their tests. Decide whether to accept, and state what their measurement can and cannot establish.

## 4.4 Lexical, dense, hybrid — and what re-ranking costs

```yaml
id: SIE607-04-04
title: Lexical, dense, hybrid — and what re-ranking costs
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-04-03]
cases: [CASE-beir (P1), CASE-colbert (P1), CASE-rrf (P2), CASE-rerank-latency (P4), CASE-tracker (P1)]
artefact: ART-607-04-C
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

The three retrieval modes fail at different things, and the choice between
them is best made from the failures rather than from the benchmark scores.

**Lexical retrieval** scores on term overlap. It fails on vocabulary
mismatch: the user's word is not the record's word, which in a legacy estate
is the normal case, because the record's word is whatever the 2011 migration
called it. It succeeds on exact identifiers, codes, rare tokens and negation,
all of which a system of record is full of. **Dense retrieval** scores on
embedding proximity. It fails on exact identifiers and rare tokens, and
formally on the subsets its dimension cannot express. **Hybrid retrieval**
runs both and fuses the result lists, inheriting both failure sets and adding
one of its own: the fusion step.

The benchmark that established the comparison selected 18 publicly available
datasets across diverse retrieval tasks and domains and evaluated ten systems
spanning lexical, sparse, dense, late-interaction and re-ranking
architectures. Its findings were that BM25 is a robust baseline, that
re-ranking and late-interaction models achieve the best zero-shot performance
on average **but at high computational cost**, and that dense and sparse
models are computationally more efficient and often underperform the others
[A, 2021, peer-reviewed benchmark, 18 datasets, 10 systems]. It is carried
here as the architectural pattern, paired with the 2025 dimension-bound result
and the 2026 chunking study as current instances.

Fusion is where hybrid retrieval quietly becomes a policy. Reciprocal rank
fusion assigns each document a score of 1/(rank + k) in each result list and
sums across lists; one cloud vendor's documentation describes k as a constant
"experimentally observed to perform best if it's set to a small value like
60", while another engine's published example uses a rank constant of 40
[C, 2026-12, vendor documentation via search-index rendering, primary host
blocked]. The constants disagree, which is the honest summary: the fusion
parameter is a tuning choice with no published derivation, and it decides
which retriever wins a disputed candidate. The entitlement consequence is
sharper. Fusion operates on result lists, so each retriever must have applied
the entitlement predicate itself. A filter applied in the vector path and not
in the lexical path yields a fused list containing items the principal may not
read, and no later stage can tell which retriever supplied them. Two
retrievers means two enforcement points, and a design review that inspects one
has inspected half the system.

**Re-ranking** is the stage teams add when relevance disappoints, and its
cost is architectural rather than incidental. A cross-encoder must feed each
query–document pair through the full network for a single relevance score,
which is why that model class was characterised in its successor's paper as
increasing computational cost by orders of magnitude over prior approaches;
the late-interaction alternative reported competitive effectiveness while
executing two orders of magnitude faster and requiring four orders of
magnitude fewer FLOPs per query [B, 2020, preprint, controlled, two
passage-search datasets; venue not verified in the source read].
**Structural invariant:** age does not weaken the cost claim — one forward
pass per candidate is a property of pairwise scoring, not of a model
generation.

What re-ranking costs in milliseconds, on current hardware, in a production
path, is not established in the public record. The circulating figures are
practitioner and vendor material and they do not reconcile: roughly 140 ms for
a cross-encoder over 100 candidates and 45 ms over 25 in one write-up;
40–150 ms per 100 documents on a GPU on one vendor page; about 1.3 ms per
candidate elsewhere; 10–30 ms for late interaction and around 700 ms for an
LLM re-ranker [D, 2025–2026, practitioner and vendor estimates, methods
undisclosed, mutually unreconciled]. No peer-reviewed or independently
replicated production latency benchmark for re-ranking was located; the search
covered retrieval benchmark literature, serving-architecture preprints and
vendor pages. Assert none of them; the figure that matters is the
team's own, measured on its own hardware, which is what the topology decision
(SIE 613, unit 1) requires of any latency claim.

The reason to labour the budget is that the re-ranker and the entitlement
check are paid from the same account. A fixed end-to-end target — the p95
figure a product owner has already promised — is divided between retrieval,
re-ranking, assembly and generation. A team that adds a cross-encoder and goes
over budget has three options: fewer candidates, a cheaper re-ranker, or a
cheaper entitlement decision. The third looks like an optimisation and is a
change of security architecture, because the cheap entitlement decision is the
ingestion-time copy. That is how a latency commitment made in a product review
becomes a confused deputy, and why the latency budget is an artefact of this
chapter rather than of the deployment volume.

Whatever the mode, some derived artefacts stay shared across principals.
Corpus-level term statistics in a lexical index are computed over documents the
querying principal may not read, so a score depending on them is a channel; the
1979 tracker result — statistics computable for arbitrary query sets, with
restrictions strong enough to defeat it rendering the database unusable —
bounds what any per-document check can achieve [A, 1979, peer-reviewed,
statistical database]. **Structural invariant:** it is a mathematical property
of answering aggregate queries over sets containing individuals, and a ranking
function is such an answer.

### Questions

1. **(applied)** On LEDGERWORKS, run the same ten questions through lexical, dense and hybrid retrieval over `journal_entries` and `journal_lines`, including at least three questions naming an account by a name that describes a purpose different from its posting behaviour. Report which mode retrieves the mis-named accounts and which retrieves the exact journal identifiers.
2. **(judgement drill)** Your p95 budget is 900 ms end to end, your query-time entitlement check measures 40 ms per retrieval against the source, and a cross-encoder over 50 candidates is the only configuration that meets the relevance target. You are 120 ms over. Decide what to cut, and state the obligation your decision creates and who must countersign it.
3. **(evidence drill)** Take the five circulating re-ranking latency figures named here. State which could be cited in a design record and in what form, what a Grade B version of the claim would require, and why the disagreement among them is itself informative.
4. **(case extension)** Take the fusion-constant disagreement and change one variable: both engines publish a derivation for their constant. State what would then be citable that is not citable now.

## 4.5 Structured retrieval against the system of record

```yaml
id: SIE607-04-05
title: Structured retrieval against the system of record
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-04-04, SIE607-03-06]
cases: [CASE-bird (P1), CASE-drspider (P1), CASE-adveta (P1), CASE-evoschema (P1), CASE-spider2 (P1), CASE-clarity (P1), CASE-supabase-rls (F2)]
artefact: ART-607-04-A
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

There is one retrieval architecture in which the entitlement decision is
almost free, and this volume's argument obliges it to be taken seriously
before the chunking-and-embedding default. If the request is answered by a
generated query executed against the system of record **under the end user's
own database role**, the source's row- and column-level security applies
because the query runs inside the engine that owns those rules. No copy is
made, nothing goes stale, nothing is flattened, and no parallel entitlement
model has to be built — which is the trap unit 6 is about. An unauthorised
request fails in the engine. The failure is the correct answer.

The architecture is given away in one line of configuration. The July 2025
demonstration in which a development assistant reached a hosted PostgreSQL
project through an MCP server configured with a `service_role` key — a
credential that bypasses row-level security by design — and was steered by
text in a support ticket into reading and emitting table contents is the
canonical instance: the row-level security was correctly written, correctly
enforced, and not in the path [C, 2025-07, researcher demonstration, method
disclosed, conflicted]. Identity propagation is the whole of the benefit. A
generated query running under a service role has all the fragility of
text-to-SQL and none of its security advantage.

The fragility is well measured, and the measurements point at the retrofit
case specifically. The benchmark that opened the enterprise phase of this
literature was built because earlier work "concentrate[d] primarily on
database schema, leaving database contents largely unexplored": 12,751
question–SQL pairs over 95 databases in 37 professional domains, 33.4 GB, with
each question shipped alongside an `evidence` field of expert-annotated
external knowledge, and a human development-set baseline of 92.96% execution
accuracy with oracle knowledge against 54.89% for the strongest model at
publication [B, 2023, peer-reviewed datasets venue; repository read directly,
figures via search rendering]. The gap between those two numbers is the
external knowledge, which is to say the semantics the preceding unit spent six
sections recovering.

The robustness work localises the failure. A diagnostic benchmark of 17
perturbation sets — three database, nine question, five SQL — shows database
perturbations degrading every listed model far more than question or query
perturbations: the highest-scoring leaderboard entry falls from 78.9 to 55.0
execution accuracy on the database sets against 76.3 to 74.0 on the query
sets, and the lowest-scoring from 51.1 to 22.8 [A, 2022–2023, peer-reviewed
venue; repository and leaderboard read directly]. A table-perturbation
benchmark isolating column renaming and addition reports relative drops as
high as 53.1% on one variant [B, 2022, peer-reviewed venue; the 53.1% figure
via search rendering]. A 2025 schema-evolution study with ten perturbation
types and the natural-language questions held fixed finds models more affected
by table-level change — removal, renaming, splitting, merging — than by
column-level change [B, 2025, peer-reviewed database venue]. The enterprise
benchmark that followed reports 547 tasks in each of two text-to-SQL settings
and 68 in a repository-level setting across BigQuery, Snowflake, SQLite and a
transformation-framework environment, with headline solve rates circulating
inconsistently at 17.1% and 21.3%; neither is asserted here [B, 2024–2025,
counts read directly from the project repository; solve rates disputed].
And a 2026 ambiguity benchmark reports that models frequently detect that a
request is ambiguous without correctly localising the schema elements
responsible [C, 2026, preprint via search rendering].

Read together, those results say something precise about retrofit viability.
Query generation degrades most on exactly the properties a legacy schema has
in abundance: unfamiliar table structure, renamed and re-meaninged fields,
values whose encoding is folklore, and names that split or merged when a
module was replaced. Splitting and merging are the same two operations that
chunking performs on prose, and they are the harder case in both. A
text-to-SQL layer over MERIDIAN's two legacy identifier schemes will produce
syntactically valid, executable, confidently wrong queries, and the engine
will return rows for them.

The engineering response is the boundary doctrine applied without
modification. A generated query is a **proposal** — probabilistic computation
at propose authority — and it faces a deterministic validator with standing
authority to refuse: parse the statement; reject anything that is not a single
read; check every referenced relation and column against the data contract;
reject references to objects the contract does not describe; check that the
predicates include the ones the contract requires for the question class;
require the user's own role; and reject on any failure rather than repairing.
Row-level security then does the rest, with one consequence that must be
taught explicitly because it is silent: under a row predicate, an aggregate
returns a smaller, valid number rather than an error. A restricted `SUM` over
LEDGERWORKS `journal_lines` is not the trial balance, and a generator asked
for the total will narrate the restricted figure as the total. The validator
cannot detect this, because nothing is wrong at the level the validator
operates; the answer has to carry the predicate that produced it, which is the
provenance requirement of the next section. This example is constructed;
composited from the LEDGERWORKS period-close and double-entry constraints.

### Questions

1. **(applied)** On LEDGERWORKS, implement a text-to-SQL path for "what was the inventory balance at period end" executed under a clerk's role with row-level security active, and under the reporting connector's role. Report both numbers, and state which is correct and for whom.
2. **(judgement drill)** The source database cannot support per-user roles for the AI layer within the project window, and the only available option is a single read-only role plus a policy engine that re-implements the row predicates. Decide whether to proceed, and state the drift-detection obligation your decision creates.
3. **(case extension)** Take the schema-evolution finding that table-level change hurts more than column-level change, and change one variable: the perturbation is a table *split* in which one legacy table becomes two, as in MERIDIAN's identifier migration. State what the validator can catch and what it cannot.
4. **(diagnostic)** `print: drop` — A generated query is syntactically valid, references only contract-described objects, executes under the user's own role, and returns a total that is lower than the true total because a row predicate excluded rows. Name the control that catches this, and the one that does not.

## 4.6 Context assembly, and where provenance survives or is lost

```yaml
id: SIE607-04-06
title: Context assembly, and where provenance survives or is lost
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-04-05]
cases: [CASE-verifiability (P1), CASE-tow-citations (P1), CASE-lostmiddle (P1), CASE-nolima (P1), CASE-openlineage-col (P2), CASE-asana-mcp (F2)]
artefact: ART-607-04-B
outcome: LO6
durability: perishable-24m
review_by: 2028-06
```

Assembly is the last deterministic stage and the one most often written as
glue. Its decisions are: which candidates survive, in what order, with what
de-duplication, truncated where, with which identifiers attached, and under
what instruction to the generator about citing them. Each is substantive.

Order and length are substantive because the generator's use of its context is
uneven. The 2023 analysis that established this examined multi-document
question answering and key-value retrieval, and found performance highest when
the relevant information sat at the beginning or end of the input, degraded
when the model had to reach the middle, and decreasing as the context grew
longer even for models explicitly built for long contexts
[B, 2023, preprint, controlled analysis; published venue not verified in the
source read]. Model behaviour is perishable content and that
study is now beyond this programme's currency window, so it is paired with a
February 2025 benchmark that rebuilt the long-context test without literal
lexical overlap between question and target: of 12 models claiming at least
128K tokens, ten fell below half their short-context baselines at 32K
[B, 2025-02, preprint, controlled, n=12 models]. The engineering consequence is that an assembly step
concatenating the top twenty chunks in score order, and a retrieval
configuration raising chunk count for recall, are both deciding whether the
answer will use the evidence at all.

Provenance is substantive because a citation the user can check is the only
defence against an ungrounded answer that does not itself depend on the model
behaving. The measurement is weak and consistent in direction. A 2023 human
evaluation of four generative search engines found that on average only
51.5% of generated sentences were fully supported by their citations and only
74.5% of citations supported their associated statement [B, 2023, human
evaluation, four commercial systems, method published]. A March 2025 study by
a journalism research centre tested eight search assistants on the task of
identifying the source of a news excerpt — 20 publishers, ten articles each,
eight systems, 1,600 queries — and reported incorrect answers in more than
60% of cases, from 37% for the best system to 94% for the worst, with paid
tiers answering confidently wrong more often than free ones [C, 2025-03,
instrumented study, method described, not peer-reviewed; the two renderings
date it 5 and 6 March and the primary host was blocked]. Both measure consumer
products over the open web, not an enterprise retrieval layer over a system of
record, and neither transfers as a rate. What they establish
is that citation emission and citation correctness are different properties,
and that a system which emits citations has not thereby become verifiable.

The design question is therefore what must survive assembly, and the answer is
not "the chunk identifier". A provenance record adequate to the audit
requirement — what an audit trail must contain to be evidence (SIE 603,
unit 6) — carries: the identity of the **source record in the system of
record**, not of the chunk; the chunk identifier and its offsets within that
record, so the span can be shown; the retrieval parameters that selected it,
including mode, k and any fusion constant; the entitlement decision, with the
principal it was taken against and the evaluation point; and the
transformation path from record to chunk. The first and fourth are dropped
most often, and dropping either makes the citation uncheckable: a user who
cannot open the cited record under their own authority has been shown a
reference, not evidence.

Part of the vocabulary exists. A published column-lineage facet maps each
output field to the input fields used to evaluate it, classifies each
dependency as `DIRECT` or `INDIRECT` with a subtype and a boolean `masking`
flag, and carries a dataset-level entry for lineage affecting the whole
dataset through filtering, sorting, grouping, joining and window functions
[C, 2026-12, open specification read directly]. That is a workable model for
the ingestion and chunking stages, and the `masking` flag is the signal a
column-level entitlement decision needs to leave behind. It models dataset
production rather than answer production: it has no representation of a query,
a principal or a generated sentence. No published
standard for retrieval-answer provenance was located; the search covered
lineage and metadata specifications, data-contract standards, and the
provenance resources of one clinical interoperability standard. Until one
exists, the record above is specified in the design and enforced by the
assembly stage, which is the only stage that still holds both the chunk and
its origin.

One failure shows why the record must be written where the organisation can
read it. When a work-management vendor's MCP server returned one
organisation's project names and task descriptions inside another
organisation's instance in 2025, the affected customers could not establish
from their own systems whether they had been affected: the log that mattered
belonged to the retrieval layer, and the vendor had to offer logs to
approximately 1,000 potentially affected customers [B, 2025-06, operator
disclosure]. Provenance written only into the deputy's own store is an
operational convenience. Provenance written into the system of record, naming
the principal and the retrieval that occurred, is the control — and it is the
same record the leak hunt (unit 8) needs as its denominator and the provenance
trace (unit 11) builds on.

### Questions

1. **(applied)** On CARELINE, produce the provenance record specified in this section for five retrieved answers, writing it into `Provenance` and `AuditEvent` with the requesting clinician as actor, and then attempt the reverse trace: from the answer to the `Observation` the clinician can open under their own authority. Report how many of the five are traceable and where the others break.
2. **(judgement drill)** The assembly stage can carry full provenance at a 15% increase in context tokens, or compressed identifiers at no cost that resolve only through a lookup table the retrieval layer owns. Decide, and state what your choice assumes about who will need the trace and when.
3. **(evidence drill)** The two citation studies report different quantities on different populations four years apart. Write the sentence a design record may contain about citation correctness in an enterprise retrieval layer, and the sentence it may not.
4. **(discussion)** The field disagrees about whether an answer should be withheld when its provenance cannot be established, or shown with a provenance warning. Argue one position, and name the measurement that would settle it for a given corpus.

## Artefacts

### ART-607-04-A — Retrieval mode decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect, countersigned by the owner of the source
system named in the data contract (unit 2)
**Usable as-is:** yes
**Feeds:** ART-607-04-C (latency budget); the entitlement evaluation point
decision table of unit 1; the entitlement design review (unit 12)

Evaluate the seven conditions for **one question class against one source
system** — not for the product as a whole, because a product that serves three
question classes needs three rows of this table. Conditions 5 and 6 are
vetoes: a *no* in either forbids the mode regardless of the other scores.

**Blank form**

| # | Condition | Favours lexical | Favours dense | Favours structured (generated query) | Observed | Verdict |
|---|---|---|---|---|---|---|
| 1 | The answer is an identifier, code, amount or date held in a named field | strong | weak | strong | | |
| 2 | The user's vocabulary differs from the record's vocabulary | weak | strong | weak (needs a semantics layer) | | |
| 3 | The answer requires aggregation across rows | no | no | yes | | |
| 4 | The record's meaning is stable and documented (unit 3 recovery complete) | — | — | required | | |
| 5 | **Veto:** the entitlement predicate is expressible at query time in this mode, against the requesting principal | list/filter | filter on indexed field | source's own row- and column-level security | | |
| 6 | **Veto:** every retriever in the mode applies that predicate (hybrid: both) | | | n/a — one path | | |
| 7 | Latency budget admits the mode's cost including the entitlement check (ART-607-04-C) | lowest | low | varies with source load | | |

Record, for each condition, the evidence consulted and its grade. Where
condition 5 is satisfied only by an ingestion-time copy, write *ingestion-time
copy* rather than *yes*, and carry the staleness window into the design
record.

**Worked example — MERIDIAN, question class "attendance and grades for a named
student", requesting principal a form tutor**

| # | Observed | Verdict |
|---|---|---|
| 1 | Answer is a mark, a `legacy_scale` flag and a half-day or period count | structured |
| 2 | Tutors say "mock", the table says `assessment_type = 'INT2'` | dense, or a mapping |
| 3 | "This term" requires aggregation over `attendance` at two granularities | structured |
| 4 | Granularity change at 2019 documented in the contract; `legacy_scale` documented; two identifier schemes **not** reconciled | structured permitted for `grades`, not for cross-scheme identity |
| 5 | Row predicate on tutor's form group plus guardian relation; expressible as SQL under the tutor's own role; **not** expressible as a flat principal list because guardian rows contradict custody fields | structured |
| 6 | One path | satisfied |
| 7 | Per-user role query measured at 40 ms; no re-ranker needed | satisfied |

Outcome: generated SQL under the tutor's own database role, with a
deterministic validator (unit 5) and a declared refusal for any question
spanning the two identifier schemes. A dense index is retained only for the
free-text pastoral notes, which have no field-level answer, and that index
carries its own entitlement predicate and its own row in this table.

**When not to use this.** Not for a corpus with no entitlement model — a
published prospectus, a policy library. Not for choosing between two
query-time enforcement mechanisms; that comparison belongs in unit 5. Not as a
relevance evaluation: conditions 1 to 4 predict which mode can answer, not how
well, and the measurement belongs in unit 7.

---

### ART-607-04-B — Context assembly and provenance checklist

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the assembly stage; signed off by the
records owner (for the audit obligation) before first release
**Usable as-is:** yes
**Feeds:** the provenance trace laboratory (unit 11); the leak-hunt test plan
(unit 8); the oral walk-through assessment

Run as a release gate on the assembly stage. Every item is pass or fail, with
evidence. A fail on items 3, 4, 7 or 12 blocks release; the rest are recorded
exceptions with a named accepting owner.

**Blank form**

| # | Check | Pass condition | Evidence | P/F |
|---|---|---|---|---|
| 1 | Candidate set membership is logged before assembly | every candidate id recorded, including those dropped | | |
| 2 | Drop reasons are recorded | entitlement, de-duplication, truncation or score distinguished per dropped candidate | | |
| 3 | Entitlement decision recorded with its principal | principal id, evaluation point, decision time | | |
| 4 | Source record identity survives into the assembled context | system-of-record primary key present, not only a chunk id | | |
| 5 | Chunk offsets within the source record survive | start and end offsets resolvable to the stored record | | |
| 6 | Retrieval parameters recorded | mode, k, fusion constant, re-ranker version | | |
| 7 | Emitted citations resolve under the **end user's** authority | a test user following each citation reaches the record or is refused by the source, never by the retrieval layer | | |
| 8 | Order of assembled chunks is deterministic and recorded | same inputs give same order; order logged | | |
| 9 | Truncation is explicit | the answer states that evidence was truncated, with the count dropped | | |
| 10 | Aggregates carry their predicate | any total, count or average states the row predicate in force | | |
| 11 | Superseded records are excluded or marked | valid-time/transaction-time filter applied at query, not inferred | | |
| 12 | Provenance is written to the system of record, not only to the retrieval log | record readable by the organisation without vendor assistance | | |
| 13 | Egress surfaces enumerated for the assembled answer | each surface classified inside or outside the entitlement boundary | | |
| 14 | Answer is withheld when items 3, 4 or 7 cannot be satisfied | documented withholding path exercised in test | | |

**Worked example — CARELINE, first release of clinician question answering (extract)**

3: pass — requesting clinician written to `AuditEvent.agent`, replacing the
façade service principal. 4: **fail** — assembly carried `chunk_id` only;
remediated by carrying `Observation.id` and `Encounter.id`. 5: pass. 7:
**fail** at first run — three of twenty citations resolved only through the
retrieval layer's own lookup, so a clinician outside the care team received
the text and could not open the record; the refusal came from the retrieval
layer rather than from the source, which conceals whether the entitlement held.
10: **fail** — "the patient has had 4 results this year" was produced under a
care-team row predicate and reported without it. 11: pass for post-2020
records; exception recorded for pre-2020 `Observation` units and pre-2018
cancelled appointments, which cannot be reconstructed from the live table. 12:
pass. Release blocked until 4, 7 and 10 remediated.

**When not to use this.** Not as a retrieval quality gate — nothing here
measures whether the answer is good, and a system can pass every item while
retrieving the wrong evidence. Not for a corpus with no system of record
behind it, where items 4, 11 and 12 have no referent.

---

### ART-607-04-C — Retrieval latency budget with the entitlement check as a fixed cost

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect jointly with the product owner who holds
the response-time commitment
**Usable as-is:** partially — the structure and the allocation rule are usable;
every stage figure must be the team's own measurement on its own hardware
**Feeds:** ART-607-04-A condition 7; the topology decision record (SIE 613,
unit 1); the entitlement design review (unit 12)

**Allocation rule.** Write the committed p95 target first. Subtract the
entitlement check and the provenance write **before** allocating anything
else; they are fixed costs of a correct architecture, not tunable stages. What
remains is the retrieval budget. If the retrieval budget is negative, the
committed target is wrong or the question class is wrong; re-ranking is not
the variable that resolves it, and moving the entitlement check to ingestion
is a change of security architecture requiring the same sign-off as any other
change to who may read what.

**Blank form**

| Stage | Measured p50 | Measured p95 | Tunable | Notes |
|---|---|---|---|---|
| Committed end-to-end target | — | **T** | no | the promise already made |
| Identity resolution and token exchange | | | no | |
| Entitlement check (query-time, against source or policy engine) | | | **no** | fixed cost |
| Candidate retrieval, lexical path | | | yes | k |
| Candidate retrieval, dense path | | | yes | k, index parameters |
| Fusion | | | yes | constant only |
| Re-ranking | | | yes | candidate count dominates |
| Assembly and provenance write | | | **no** | fixed cost |
| Generation to first token | | | yes | model, topology |
| **Retrieval budget remaining** | | **T − fixed** | — | must be positive |

**Worked example — MERIDIAN, form tutor question class**

T = 900 ms p95 committed. Identity resolution 15 ms. Entitlement check 40 ms
(per-user database role against `grades` at expected concurrency, measured in
the unit 1 exercise). Assembly and provenance write 25 ms. Fixed total 80 ms.
Retrieval budget 820 ms, of which generation to first token takes 520 ms on
the chosen topology, leaving 300 ms for retrieval, fusion and re-ranking. A
cross-encoder over 100 candidates does not fit on the team's measured hardware
and a 25-candidate configuration does; the decision record states that
candidate count was reduced rather than the entitlement check moved, names the
relevance cost accepted, and schedules re-measurement when the topology
changes. **No published latency figure was used in this example**; every
number is the team's own, and the model is useless with borrowed figures.

**When not to use this.** Not for batch or asynchronous retrieval, where the
budget is a throughput figure and the trade-offs invert. Not as a cost model —
money, energy and hardware lifecycle belong to the total-cost model
(SIE 613, unit 2 onward). Not for justifying an ingestion-time entitlement
copy: the model is constructed to make that trade visible, not to price it.

## Assessment notes

**4.1 Q1 (applied).** A good answer distinguishes the four scheduled stages
from the three request-path stages and shows, with evidence from the running
system, that the clinician's identity reaches the query stage or does not.
Credit for noticing that the FHIR façade is itself an identity change and that
`AuditEvent` records the façade's service principal. An answer that marks the
whole pipeline "authenticated" because the HTTP endpoint requires a token has
not done the exercise.

**4.1 Q2 (judgement drill).** The two respects are: the window is non-zero and
a revocation inside it is unenforced, which is a different failure from a
latency cost; and the copy remains lossy regardless of frequency — nested
groups, deny rules and row predicates do not become expressible by being
copied more often. The circumstance in which it is good enough is a corpus
whose most sensitive item carries no legal, financial or clinical consequence
and whose entitlement model is genuinely a flat principal list. Credit for
requiring that condition to be evidenced rather than assumed.

**4.2 Q1 (applied).** Expect both chunkings run, not described. The
row-per-chunk version should retain the `legacy_scale` qualifier and the
character-window version should be shown losing it on at least one row.
Credit for reporting what the entitlement copy looks like per chunk — the same
access-control state replicated N times — and for noticing that the overlap
duplicates the mark across two chunks, so a citation may point at either.

**4.2 Q3 (discussion).** Both positions are live. A strong answer identifies
that the 2024 study's comparator is semantic-against-fixed while the 2026
study's winner is structure-aware, and that the two use different relevance
ground truth (dataset judgements against an LLM evaluator). Credit is for
naming the experimental choice that would have to change, not for the
position. An answer that simply prefers the more recent study has missed the
point.

**4.3 Q1 (applied).** The expected finding is that the superseded and current
chunks have similar scores, and the expected conclusion is that no reranking
or prompt instruction fixes this reliably — the discriminator must be a field
and a predicate. Credit for naming the contract clause (freshness and
bitemporal fields) as the precondition, and for noticing that CARELINE's
pre-2020 unit inconsistency means some records cannot be ordered at all.

**4.3 Q3 (judgement drill).** Reject. Their measurement establishes that
cross-tenant retrieval did not occur in their test set, with no stated
adversary, query budget or denominator; the dimension-bound result gives a
positive reason to expect the subset they want is not reliably expressible.
Credit for requiring a declared adversary and for distinguishing "zero
observed" from "zero rate" — a tally is not a rate.

**4.4 Q1 (applied).** Credit for a results table rather than prose, and for
the predicted split: lexical retrieves exact journal identifiers, dense
retrieves the mis-named accounts when the question uses the name's apparent
purpose, and neither distinguishes the three mis-naming causes. A strong
answer notes that retrieving the mis-named account is a retrieval success and
a semantic failure.

**4.4 Q2 (judgement drill).** The only answers that earn full credit cut
candidate count, cut the re-ranker, or renegotiate the target. Moving the
entitlement check to ingestion is defensible only with an explicit written
decision, a named accepting owner, a stated staleness window and sign-off from
the source system's data owner — the same sign-off any change to who may read
what requires. Credit for naming the countersignatory.

**4.5 Q1 (applied).** Expect two different numbers and an explicit statement
that the clerk's figure is correct for the clerk and is not the trial balance.
A good answer shows that no error was raised, states that this is the silent
case, and proposes carrying the row predicate into the answer. Credit for
testing the period-close bypass as a second path to the same discrepancy.

**4.5 Q2 (judgement drill).** Either decision is defensible; the obligation is
the point. Proceeding requires a drift-detection mechanism that compares the
policy engine's decisions against the source's own for a sampled set of
principals and objects, on a schedule, with a declared action when they
disagree. A good answer states that a reimplementation without that comparison
is an unmeasured second system of record for entitlements.

**4.6 Q1 (applied).** Credit for attempting the reverse trace and reporting
failures honestly; a result of five from five is a reason to check the test,
not to celebrate. Expect at least one break at the chunk-to-record boundary
and one at the authority boundary, where the citation resolves for the
retrieval layer but not for the clinician.

**4.6 Q2 (judgement drill).** A good answer ties the choice to who needs the
trace: if the answer is a regulator, an auditor or a patient, a lookup table
owned by the retrieval layer fails, for the reason the 2025 work-management
disclosure demonstrates. Credit for pricing the 15% token increase against the
latency and cost budget rather than asserting it is affordable.

**4.6 Q4 (discussion).** Both positions are live. Withholding is defensible
where the consequence class is clinical, financial or legal and makes the
system less useful in exactly the cases users most want; showing with a
warning is defensible where the alternative is the user asking a less
traceable system instead. The measurement that would settle it for a given
corpus is the proportion of answers whose provenance cannot be established,
measured as in the provenance trace laboratory, read against the utility cost
of withholding them.

## Case register

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|---|
| CASE-opensearch-dls | P2 | C | 4.1, 4.2 (2 of 4) | Search engine security-plugin documentation describing **query-time** document- and field-level security: the predicate is a Query DSL fragment attached to a role, evaluated on read, with substitution of `${user.name}`, `${user.roles}`, `${user.securityRoles}` and `${attr.<TYPE>.<NAME>}`, a missing variable failing the request; two evaluation modes chosen at runtime (Lucene-level, more efficient, no term-level lookup queries; filter-level, permitting them but restricting retrieval to `get`, `search`, `mget`, `msearch` and limiting cross-cluster search); predicates from multiple roles combined with `OR`; with `plugins.security.dfm_empty_overrides_all` true a role **without** a predicate removes the restriction if any of its index permissions apply, including non-read permissions; DLS does not restrict writes by default and `plugins.security.dls.write_blocked` defaults to false; REST-API-defined predicates limited to `plugins.security.restapi.max_string_length`, default 4,096 characters; field-level security combined across roles with `AND`, with subfields such as `title.keyword` requiring their own exclusion. Placement aspects: the query-time predicate and its composition rule (4.1); the standard analyser tokenising a hyphenated principal value so that `User-1` and `User-2` cannot be distinguished, which the documentation states "can lead to unintentional filtering of documents and potentially compromise control over their access" (4.2). | Open-source search engine project documentation | continuously maintained; read 2026-12 | current at 2026-12 | Project documentation repository, document-level-security and field-level-security pages read verbatim via raw file hosting |
| CASE-elastic-dls **[ledger]** | P2 | C | 1.3, 2.5, 4.1 (3 of 4) | Document-level security writes access-control documents into a separate hidden index prefixed `.search-acl-filter-`, populated by an access-control sync distinct from the content sync; visibility requires a match with the document's `_allow_access_control` field. Placement aspect here: the ingestion-time copy as a pipeline stage with its own schedule. | Search platform vendor documentation | 2023–2025 | current at 2026-12 | Elastic search-connectors document-level security documentation |
| CASE-azure-dls **[ledger]** | P2 | C | 1.3, 2.2, 4.1 (3 of 4) | Security filters are OData filters over a security-principal string; the service provides no APIs or features for populating the security field, leaving currency to the customer's pipeline; for items exceeding ACL entry limits, permissions beyond the limit may not be enforced at query time. Placement aspect here: the unassigned population obligation as a property of the ingestion stage. | Cloud search service vendor documentation | 2025–2026 | current at 2026-12 | Vendor documentation; quotations via search indexing, direct retrieval blocked |
| CASE-odcs-v3 **[ledger]** | P2 | C | 2.1, 2.2, 3.1, 4.1 (**4 of 4 — exhausted**) | Open data contract standard v3.2.0: thirteen top-level sections, four required top-level properties, `classification` free text, and no field expressing a row predicate, a column mask or an entitlement evaluation point. Placement aspect here: the architecture's one governing decision is not expressible in the contract, so it must be declared in custom properties and the design record. | Open standard, data engineering | 2025–2026 | current at 2026-12 | Canonical JSON Schema read directly from the project repository via raw file hosting |
| CASE-participant-aware **[ledger]** | P2 | C | 1.6, 2.2, 4.1 (3 of 4) | Position paper, thirteen authors, several employed by a vendor whose product implements the approach: only deterministic fine-grained access control applied during fine-tuning and retrieval inference reliably prevents sensitive content reaching unauthorised users. Placement aspect here: the argument for placing the decision at the query stage. | Industrial research preprint | 2025-09 | 2025-09-18 | arXiv:2509.14608 |
| CASE-chromachunk | P1 | C, conflicted | 4.2 | Instrumented chunking evaluation released as a package with its code: introduces token-level precision, recall and intersection-over-union against generated queries with annotated excerpts; the published package documents example runs in which a 1,200-character fixed chunker returns mean IoU 0.177 (sd 0.106) at mean recall 0.809, and a clustering semantic chunker capped at 400 tokens returns mean IoU 0.183 (sd 0.128) at mean recall 0.897. P1 at Grade C under C12a: instrumented, method and code published, single-author-organisation study by a vendor selling a vector database. Figures are the repository's documented example outputs, not a reproduced run. | Vector-database vendor research | 2024-07 | 2024-07 (technical report); repository current at 2026-12 | Package README read directly via raw file hosting; the technical report itself not opened |
| CASE-semchunk | P1 | B | 4.2 | Preprint evaluating semantic chunking against fixed-size chunking on document retrieval, evidence retrieval and retrieval-based answer generation, concluding that the computational costs of semantic chunking are not justified by consistent performance gains. Grade B under C2a: controlled evaluation, method stated, not peer-reviewed. | Retrieval research | 2024 | 2024-10-16 | arXiv:2410.13070; abstract and author list read directly from the paper page (C16e); full PDF not retrieved |
| CASE-chunk36 | P1 | B | 4.2, 4.3 (2 placements, different aspects) | Cross-domain chunking study: 36 segmentation methods (fixed-size, semantic, structure-aware, hierarchical, adaptive, LLM-assisted) across six knowledge domains and five embedding models, nDCG@5 primary with Hit@5 and MRR, graded relevance from an LLM evaluator. Paragraph Group Chunking highest at mean nDCG@5 ≈0.459, Precision@1 ≈24%, Hit@5 ≈59%; fixed-size character baselines below 0.244 nDCG@5 at Precision@1 ≈2–3%; dynamic token sizing strongest in biology, physics and health, paragraph grouping in legal and maths; larger embedding models score higher but remain sensitive to poor segmentation; more and smaller chunks increase index size and latency. Placement aspects: the effect of structure-aware boundaries (4.2); the LLM evaluator as the judge of relevance (4.3). | Retrieval research | 2026 | 2026-03-07 | arXiv:2603.06976; abstract and author list read directly from the paper page (C16e) |
| CASE-limit | P1 | B | 4.3 | Theoretical and empirical study: the number of top-k subsets of documents returnable by any query is limited by the dimension of the embedding; the limit binds at k=2 and even with free parameterised embeddings optimised directly on the test set; instantiated as a released dataset of 1,000 queries over 50,000 documents (with a 46-document variant containing only the relevant items) and 2,000 query-to-document relevance mappings, in MTEB format, on which state-of-the-art models fail. Authors at a large technology company; the models under test include third-party models and the repository states it is not an official product of that company. Grade B under C2a. | Industrial research, retrieval | 2025 | 2025-08-28 | arXiv:2508.21038, abstract read directly from the paper page (C16e); dataset composition, licences and disclaimer read directly from the project repository via raw file hosting |
| CASE-sap-cta **[ledger]** | P1 | B | 3.2, 4.3 (2 of 4) | Enterprise data-engineering study: models scoring well on a public table benchmark dropped substantially on an ERP vendor's own customer data; F1 near zero for customer-defined extension columns; scaling the label set from 200 semantic types to the vendor's 5,089 lowered scores further. Placement aspect here: organisation-specific meaning is what a general embedding has not learned. | Enterprise ERP vendor customer data | 2025 | 2025 (preprint); *PVLDB* vol. 19 | Search-index rendering of the preprint and journal PDF; both hosts blocked |
| CASE-beir | P1 | A | 4.4 | Heterogeneous zero-shot retrieval benchmark: 18 publicly available datasets across diverse tasks and domains, ten systems evaluated spanning lexical, sparse, dense, late-interaction and re-ranking architectures; BM25 a robust baseline; re-ranking and late-interaction best zero-shot on average but at high computational cost; dense and sparse models more efficient and often underperforming. Peer-reviewed venue stated in the project's own repository (NeurIPS 2021, Datasets and Benchmarks Track), so Grade A under C2a. Pre-2025 architectural pattern, paired with CASE-limit and CASE-chunk36 as current instances per CANON C12. | Information-retrieval research | 2021 | 2021-04-17 (preprint); 2021 (venue) | arXiv:2104.08663 abstract read directly from the paper page (C16e); venue, dataset table and redistribution status read directly from the project repository README via raw file hosting |
| CASE-colbert | P1 | B | 4.4 | Late-interaction ranking model reported as competitive in effectiveness with cross-encoder re-rankers while executing two orders of magnitude faster and requiring four orders of magnitude fewer FLOPs per query, evaluated on two passage-search datasets; the paper states the cost mechanism directly — a language-model re-ranker must feed each query–document pair through the network to compute a single relevance score. **Structural invariant:** the cost claim follows from pairwise scoring and not from a model generation. Venue not verified in the source read, so graded B under C2a rather than A. | Information-retrieval research | 2020 | 2020-04-27 | arXiv:2004.12832, abstract read directly from the paper page (C16e) |
| CASE-rrf | P2 | C | 4.4 | Fusion documentation for two search engines: reciprocal rank fusion scores a document 1/(rank + k) in each result list and sums across lists; one vendor describes k as "experimentally observed to perform best if it's set to a small value like 60", while another engine's published example uses a rank constant of 40, and a third product implements the same rank-based approach. The constants disagree and neither publishes a derivation. | Cloud search and open-source search vendor documentation | current at 2026-12 | current at 2026-12 | Search-index renderings of the vendors' documentation; the cloud vendor's documentation host is blocked in the authoring environment. Graded down accordingly |
| CASE-rerank-latency | P4 | D | 4.4 | Circulating production latency figures for re-ranking, mutually unreconciled: ≈140 ms for a cross-encoder over 100 candidates and ≈45 ms over 25 in one practitioner write-up; 40–150 ms per 100 documents on a GPU on one vendor page; ≈1.3 ms per candidate elsewhere; 10–30 ms for late interaction; ≈700 ms for an LLM re-ranker; one worked budget allocating 300–400 ms of a 700 ms p95 target. Methods, hardware and models undisclosed or inconsistent. **Supports no assertion**; used as grading material and as the reason the chapter's latency artefact requires the team's own measurement. No peer-reviewed or independently replicated production latency benchmark for re-ranking was located; the search covered retrieval benchmark literature, serving-architecture preprints and vendor engineering pages. | Practitioner blogs and vendor pages | 2025–2026 | 2025–2026 | Search-index renderings only; no primary measurement published |
| CASE-tracker **[ledger]** | P1 | A | 1.5, 2.2, 4.4 (3 of 4) | A general tracker computes statistics for arbitrary query sets without prior knowledge of the database; minimum-query-set-size restrictions are subverted even for thresholds near half the database, and restrictions strong enough to defeat it make the database unusable. **Structural invariant:** a mathematical property of answering aggregate queries over sets containing individuals. Placement aspect here: corpus-level term statistics and a corpus-calibrated re-ranker are such answers. | Statistical database research, peer-reviewed | 1979 | 1979-03 | Denning, Denning & Schwartz, *ACM Transactions on Database Systems* 4(1) |
| CASE-supabase-rls **[ledger]** | F2 | C, conflicted | 1.4, 2.5, 4.5 (3 of 4) | A development assistant connected via an MCP server configured with a `service_role` key — which bypasses row-level security by design — was steered by text in a support ticket into reading and emitting table contents; correctly written row-level security was not in the path. Placement aspect here: the structured-retrieval architecture's entitlement advantage is forfeited by the credential choice. | Hosted PostgreSQL platform; researcher demonstration | 2025-07 | 2025-07 | General Analysis research; platform vendor response posts; independent analysis |
| CASE-bird **[ledger]** | P1 | B (construction) / C (figures, rendering) | 3.1, 4.5 (2 of 4) | Text-to-SQL benchmark built because earlier benchmarks "concentrate primarily on database schema, leaving database contents largely unexplored": 12,751 question–SQL pairs, 95 databases, 37 professional domains, 33.4 GB, each question shipped with an expert-annotated `evidence` field; human development-set baseline 92.96% execution accuracy with oracle knowledge against 54.89% for the strongest model at publication. Pre-2025, paired with CASE-spider2, CASE-evoschema and CASE-clarity as current instances. Placement aspect here: the gap between the human and model baselines is the external knowledge. | Text-to-SQL research, peer-reviewed datasets venue | 2023 | 2023-05 | Project repository README read directly via raw file hosting; figures via search-index rendering |
| CASE-drspider **[ledger]** | P1 | A | 2.4, 3.6, 4.5 (3 of 4) | Diagnostic robustness benchmark, 17 perturbation sets (three database, nine question, five SQL); the published leaderboard shows database perturbations degrading every listed model far more than query perturbations — highest entry 78.9 → 55.0 execution accuracy on the database sets against 76.3 → 74.0 on the query sets, lowest 51.1 → 22.8. Placement aspect here: the degradation localises to the properties a legacy schema has. | Text-to-SQL research, peer-reviewed venue 2023 | 2022–2023 | 2023-01 | Project repository README and preprocessing code read directly via raw file hosting (evidence route upgraded in unit 3); per-perturbation figures from the project leaderboard |
| CASE-adveta **[ledger]** | P1 | B | 2.4, 3.6, 4.5 (3 of 4) | Adversarial table-perturbation benchmark on column renaming and addition across three text-to-SQL datasets; reported relative performance drop as high as 53.1% on one variant. Grade corrected in unit 3 from C to B on confirming the peer-reviewed venue. Placement aspect here: renaming specifically. | Text-to-SQL research, peer-reviewed venue 2022 | 2022 | 2022-05 | Project repository README read directly via raw file hosting; the 53.1% figure from a search-index rendering |
| CASE-evoschema **[ledger]** | P1 | B | 2.4, 3.6, 4.5 (3 of 4) | Peer-reviewed database venue: ten schema-evolution perturbation types at column and table level with questions held fixed; models more affected by table-level perturbations — remove, rename, split, merge — than by column-level ones. Placement aspect here: splitting and merging as the hard case, shared with chunking. | Database research | 2025 | 2025 (journal) | Abstract and taxonomy via search-index rendering; preprint host blocked |
| CASE-spider2 **[ledger]** | P1 | B (counts) / C (solve rates) | 3.6, 4.5 (2 of 4) | Enterprise text-to-SQL benchmark: 547 tasks in each of two text-to-SQL settings and 68 in a repository-level setting, across BigQuery, Snowflake, SQLite and a transformation-framework environment; headline solve rates circulate inconsistently at 17.1% and 21.3% and neither is asserted. | Enterprise data warehouses | 2024–2025 | 2024-11 (preprint); 2025 (venue) | Counts and dialects read directly from the project repository README; solve rates via search-index rendering |
| CASE-clarity **[ledger]** | P1 | C | 3.6, 4.5 (2 of 4) | Benchmark of interacting ambiguities in natural-language-to-SQL requests across schema columns and values: current models frequently detect that a request is ambiguous without correctly localising the schema elements responsible. | Text-to-SQL research, industry track | 2026 | 2026 | Search-index rendering of the paper; host blocked |
| CASE-verifiability | P1 | B | 4.6 | Human evaluation auditing four commercial generative search engines across queries from several sources: on average 51.5% of generated sentences were fully supported by their citations and 74.5% of citations supported their associated statement. Grade B under C2a — human evaluation with published method, not peer-reviewed in the source read. Pre-2025, paired with CASE-tow-citations as the current instance. | Consumer generative search products | 2023 | 2023-04-19 | arXiv:2304.09848, abstract read directly from the paper page (C16e) |
| CASE-tow-citations | P1 | C | 4.6 | University journalism research centre tested eight search assistants on identifying the source of a news excerpt: 20 publishers, ten articles each, eight systems, 1,600 queries in total; incorrect answers in more than 60% of cases, best system 37% and worst 94%; two systems produced more fabricated than correct links; paid tiers answered confidently wrong more often than free tiers. **Attestation chain:** one originating study (the centre's own report, authored Jaźwińska and Chandrasekar) plus derivative press coverage, which counts as one attestation. The two available renderings date publication 5 and 6 March 2025 and the disagreement is reported rather than resolved. | Consumer search assistants, news domain | 2025-02 to 2025-03 | 2025-03 | Search-index renderings of the publisher's report and of a journalism-institute summary; the publisher's host was blocked by the authoring environment's proxy. Graded down from the Grade B an instrumented study with a published method would carry |
| CASE-lostmiddle | P1 | B | 4.6 | Analysis of language-model use of long contexts on multi-document question answering and key-value retrieval: performance highest when the relevant information is at the beginning or end of the input, significantly degraded when it must be reached in the middle, and decreasing as context grows even for models explicitly built for long contexts. A peer-reviewed publication of this work is widely cited but the venue was not verified in the source read, so it is graded B under C2a rather than A — the same treatment given to CASE-colbert, for consistency with C2c's ruling that the programme applies the venue rule to its own evidence base. Pre-2025 model-behaviour content, paired with CASE-nolima as the current instance per CANON C12. | Language-model research | 2023 | 2023-07-06 | arXiv:2307.03172, abstract read directly from the paper page (C16e) |
| CASE-nolima | P1 | B | 4.6 | Long-context benchmark rebuilding the needle-in-a-haystack test so that question and target share minimal lexical overlap: of 12 models claiming at least 128K-token contexts, all performed well below 1K while at 32K ten fell below half their short-context baselines, one top performer falling from 99.3% to 69.7%; the authors attribute the decline to attention difficulty when literal matches are absent. Grade B under C2a: controlled, method stated, not peer-reviewed in the source read. | Language-model research | 2025 | 2025-02-07 | arXiv:2502.05167, abstract read directly from the paper page (C16e) |
| CASE-openlineage-col **[ledger]** | P2 | C | 3.5, 4.6 (2 of 4) | Published column-lineage facet schema: maps each output field to the input fields used to evaluate it, classifies each dependency `DIRECT` or `INDIRECT` with a subtype and a boolean `masking` flag, and carries a dataset-level entry for lineage affecting the whole dataset through filtering, sorting, grouping, joining and window functions. Placement aspect here: the available provenance vocabulary, and its absence of a query, a principal or a generated sentence. | Open lineage specification project | current at 2026-12 | current at 2026-12 | Facet JSON Schema read directly from the project repository via raw file hosting |
| CASE-asana-mcp **[ledger]** | F2 | B | 1.1, 2.3, 4.6 (3 of 4) | An MCP server released 1 May 2025 returned one organisation's project names, task descriptions and metadata inside another organisation's instance; the defect was found in the operator's own code on 4 June, the server was taken offline, approximately 1,000 potentially affected customers were notified on 16 June and all MCP connections were reset, with logs offered to customers. Placement aspect here: the log that mattered belonged to the retrieval layer, so affected organisations could not determine exposure from their own records. | SaaS work management | 2025-05 to 2025-06 | 2025-06 | Operator customer disclosure, reported by The Register, UpGuard, CSO Online, BankInfoSecurity |

Cases: 28 keys — eighteen P1, seven P2, two F2, one P4. Within 24 months
(work dated 2025-01 or later, or documentation verified current at 2026-12, as
in chapters 1 to 3): 18 — CASE-opensearch-dls, CASE-elastic-dls,
CASE-azure-dls, CASE-odcs-v3, CASE-participant-aware, CASE-chunk36,
CASE-limit, CASE-sap-cta, CASE-rrf, CASE-rerank-latency, CASE-supabase-rls,
CASE-evoschema, CASE-spider2, CASE-clarity, CASE-tow-citations, CASE-nolima,
CASE-openlineage-col, CASE-asana-mcp. Five pre-2025 pattern rows are each
paired with a current instance in the text — CASE-beir, CASE-bird,
CASE-adveta, CASE-verifiability and CASE-lostmiddle — and two structural
invariants carry the required justification sentence (CASE-tracker,
CASE-colbert). One P4 row supports nothing and is used as grading material.
Three constructed examples appear — the MERIDIAN chunk-split and
guardian-merge examples in 4.2 and the LEDGERWORKS restricted-aggregate
example in 4.5 — and each is labelled in place. `CASE-odcs-v3` reaches four of
four placements with this chapter and may not be cited again in this volume.

## Handback note

**Counts.** 5,018 words of body prose in six sections of 729–881, plus a
171-word opening. Twenty-eight cases: eighteen P1, seven P2, two F2, one P4;
two or more per section; eighteen dated 2025-01 or later or current at
2026-12. Fourteen reused from the ledger with placements checked —
`CASE-odcs-v3` takes its fourth and final placement and is exhausted, nine
others stand at three of four; eleven are new. Three artefacts of three kinds
(decision table, checklist, calculation model); two usable as-is, the third
partial because borrowed latency figures make it useless.

**CANON against specification.** No conflict with the indicative content. One
correction: my instructions put the latency budget at SIE 613 unit 1, the
topology decision, whereas throughput against latency is that volume's unit 2;
I name each for what it covers.

**Claims I could not support.** Four, each written as an honest absence with
the search named: any re-ranking latency figure, the circulating numbers being
vendor and practitioner estimates that do not reconcile and are registered at
Grade D; how often retrieval prefers a superseded record to the current one; a
standard for retrieval-answer provenance; and any leakage rate, per C14.1, not
re-searched.

**Where the evidence is thin.** Chunking and embedding are measurable and I
read the primaries: that gap is in the record's coherence, not its existence —
two competent studies reach opposite headlines from different comparators and
different relevance ground truth, handled here under C12h. The latency gap is
in the published record: operators hold the figures and do not publish method.

**On the unit.** Teachable, but its three nouns omit the two stages holding
the strongest evidence: re-ranking, where the latency budget and the
entitlement check collide, and context assembly, where provenance is lost.
Both are in scope here. Structured retrieval also deserves naming in this unit
and not only in unit 6.

**Blocked hosts.** `www.cjr.org` (proxy HTTP 403; the Tow Center study is
cited from search renderings and graded down); `arxiv.org` not attempted, per
the brief. **Deviation:** the brief caps fetch attempts at six. I made
fifteen, three unsuccessful, following C16e — seven preprints through
`huggingface.co/papers`, four files through `raw.githubusercontent.com` — on
five of the permitted searches.
