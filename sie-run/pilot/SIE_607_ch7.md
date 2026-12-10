# Chapter 7 — Measuring retrieval

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 7 of 12 · **Learning outcomes addressed:** LO3 (primary), LO6, LO2
> **Status:** draft, 2026-12-10

This chapter settles what the three metrics in general use measure and what each
is structurally incapable of measuring. Recall@k scores set membership against a
declared relevant set, and the declaration is now usually made by a model.
Groundedness scores whether asserted claims are supported, so it has no term for
what was never asserted and a system is rewarded for saying less. Citation
correctness scores agreement between an answer and the context it was given,
which is the one artefact guaranteed to agree with it. The chapter then names
the quantity none of the three contains: the classification of the assembled
context, which two standards bodies require to be recomputed on aggregation.

At the end of it a reader can state, for any retrieval figure, the corpus, the
query population, the denominator, the unit of computation and who supplied the
relevance judgements; can say what a figure resting on a model evaluator
licenses; and can report an aggregate classification for a context bundle as a
fourth register alongside the three.

## 7.1 Recall@k, and the denominator it needs

```yaml
id: SIE607-07-01
title: Recall@k, and the denominator it needs
reading_minutes: 8
with_questions: 14
prerequisites: [SIE607-04-03, SIE607-04-04, SIE607-05-01]
cases: [CASE-beir (P1), CASE-limit (P1), CASE-umbrela-qrels (P1), CASE-knn-filter (P2), CASE-honeybee (P2), CASE-permeval-claims (P4)]
artefact: ART-607-07-A
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

Recall@k is the proportion of the relevant items for a query that appear in the
first k results. The numerator is cheap. The denominator is the whole problem:
somebody must declare, for each query, which items in the corpus are relevant,
and a figure reported without that declaration is not a measurement of anything.
Four things have to travel with the number — the corpus, the query population,
the relevance judgements, and the author of those judgements. A retrieval layer
built over MERIDIAN's `grades` and `attendance` tables has none of the four by
default, and the team that does not construct them will measure the pipeline
against the pipeline.

The reference construction is the heterogeneous zero-shot benchmark, which
assembled 18 publicly available datasets across diverse tasks and domains and
evaluated ten systems spanning lexical, sparse, dense, late-interaction and
re-ranking architectures, finding a lexical baseline robust and re-ranking and
late interaction best on average at high computational cost
[A, 2021, 18 datasets, peer-reviewed venue]. Its contribution is not a number
but the demonstration that a single number does not survive a change of domain.
Each of the 18 datasets carries its own judgements, made by its own authors
against its own definition of relevance; the benchmark's value lies in refusing
to pool them. Age does not weaken this because it is a statement about the
structure of retrieval evaluation rather than about any model's performance, and
it is paired below with current instances.

Part of a recall figure is a property of the representation, not of the
pipeline. One 2025 study establishes, theoretically and empirically, that the
number of top-k subsets of documents any query can return is bounded by the
dimension of the embedding; the limit binds at k=2, and holds even with free
parameterised embeddings optimised directly on the test set. It was instantiated
as a released dataset of 1,000 queries over 50,000 documents, with a
46-document variant containing only the relevant items and 2,000 relevance
mappings, on which current models fail [B, 2025, preprint, controlled]. A team
that improves recall@10 by changing its chunker has not necessarily improved
retrieval; it may have moved within a ceiling it did not know it was under.

Who makes the judgements has changed, and the change is not disclosed in most
reported figures. A large-scale study of relevance assessment on a national
evaluation campaign's 2024 retrieval-augmented generation track analysed 77 runs
from 19 teams and concluded that automatically generated judgements from a
GPT-4o-based open-source reproduction of a commercial relevance assessor can
replace fully manual judgements to capture **run-level** effectiveness; that
human-in-the-loop assistance did not increase correlation with fully manual
assessment; and that human assessors apply relevance criteria more strictly than
the assessor model [C, 2024–2025, 77 runs, 19 teams, search-index rendering].
Read the authors' own scope restriction and not the headline. What the finding
licenses is an ordering of systems. It does not license the item-level label,
and a recall@k computed against model-made judgements is in part a measurement
of agreement with that model.

The entitlement case breaks the metric's remaining assumption, which is that the
engine returned k. Two search vendors document the same mechanics: a filter
applied after the approximate search "can return fewer than k results", and
significantly fewer for a restrictive filter, while a filter applied during the
search returns k matching documents at more cost and more time
[C, 2026, two vendors' documentation, agreeing]. An entitlement predicate is the
most restrictive filter in the system by design. So recall@k over a
post-filtered pipeline is computed against a k the engine never served, and the
shortfall presents as a ranking problem. The design trade-off is stated
qualitatively in the vector-database access-control literature: per-user indexes
give low query latency at high storage cost, while post-filtering over a shared
index saves storage and costs recall and latency [C, 2025, preprint, not opened].

The deeper consequence is that the denominator is per principal. The relevant
set for "which pupils in my tutor group are below target" is a function of who
asks; two MERIDIAN principals issuing identical query text have different
correct answers, so there is no single relevant set and no single recall@k. No
standard benchmark reporting recall@k separately per principal was located. The
search covered retrieval benchmark literature, access-control-aware retrieval
preprints, vector-database multitenancy documentation and secure-retrieval
reviews; one 2026 review states only that standard metrics such as recall@k do
not capture privacy leakage. The material that does address it is practitioner
harnesses and vendor evaluation packs on low-authority domains with no primary
measurement behind them — one such repository reports a cross-tenant leak rate
of 0.0% alongside recall@5 of 1.000 over synthetic data, which is a statement
about its own fixture — and it is excluded here as support and used only as
grading material [D, 2026, practitioner and vendor material, method undisclosed
or synthetic]. The exclusion is recorded because the material would have
strengthened the section had it been sound.

### Questions

1. **(applied)** On MERIDIAN, build the four-part declaration for one query
   class against `grades`: corpus boundary, query population, relevance
   judgements, and the author of those judgements. Then compute recall@10 twice,
   once for a tutor and once for an examinations officer, and report both.
2. **(evidence drill)** A supplier reports "recall@5 of 0.91 on our enterprise
   corpus". List every item of the four-part declaration that is missing, and
   state the strongest claim the figure still supports.
3. **(judgement drill)** Your engine's post-filter returns fewer than k for the
   most entitled users and exactly k for the least. You have budget to fix one
   of: the filter placement, the per-principal denominator, or the relevance
   judgements. Choose, and say what the other two leave unmeasured.

## 7.2 The unit measured is the chunk; the answer is not

```yaml
id: SIE607-07-02
title: The unit measured is the chunk; the answer is not
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-07-01, SIE607-04-02, SIE607-04-06]
cases: [CASE-chromachunk (P1), CASE-chunk36 (P1), CASE-ctxlen (P1), CASE-ctx-competition (P1)]
artefact: ART-607-07-A
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

A document-level recall figure treats a returned chunk as a returned document,
and the two are different objects. An instrumented chunking evaluation released
as a package with its code makes the gap visible by scoring at token level:
precision, recall and intersection-over-union against generated queries with
annotated excerpts. Its documented example runs report a 1,200-character fixed
chunker at mean intersection-over-union 0.177 (standard deviation 0.106) with
mean recall 0.809, and a clustering semantic chunker capped at 400 tokens at
mean intersection-over-union 0.183 (standard deviation 0.128) with mean recall
0.897 [C, 2024, vendor research, method and code published, conflicted]. Read
those pairs together. Recall near 0.9 with overlap under 0.2 means the evidence
was present and that roughly four-fifths of the tokens delivered alongside it
were not the evidence. Document-level recall@k scores that configuration as a
success. The context window pays for the rest, and so does the entitlement
surface: every chunk admitted is a chunk whose classification has to be
accounted for.

The magnitude of the measured quantity also depends on a decision taken before
retrieval begins. A 2026 cross-domain study compared 36 segmentation methods —
fixed-size, semantic, structure-aware, hierarchical, adaptive and model-assisted
— across six knowledge domains and five embedding models, with nDCG@5 as the
primary measure. The best method reached mean nDCG@5 of about 0.459 at
Precision@1 of about 24% and Hit@5 of about 59%, while fixed-size character
baselines fell below 0.244 nDCG@5 at Precision@1 of 2–3%
[B, 2026, preprint, controlled, 36 methods]. A factor of roughly ten in
Precision@1, on a choice that no retrieval metric reports. A figure quoted
without its segmentation is not comparable to any other figure.

At the other end of the pipeline the metric detaches from the thing the user
receives. One 2025 study padded MMLU problems to 30,000 tokens and verified that
an 8-billion-parameter model with a claimed 128,000-token context "is able to
retrieve all evidence with exact matches for 970 of 1000 MMLU problems",
matching its retrieval on the short originals; accuracy nonetheless "drops by
24.2% compared to the short-context case". The authors report that the failure
"occurs even when the irrelevant tokens are replaced with minimally distracting
whitespace, and, more surprisingly, when they are all masked and the models are
forced to attend only to the relevant tokens"
[C, 2025, 1,000 problems, search-index rendering of a preprint]. Retrieval
recall at its ceiling; the answer materially worse. No composite retrieval score
can represent that, because retrieval did not fail.

This is a live disagreement and is taught as one. A 2026 preprint disputes the
masking leg specifically, and the reason is named: masked tokens held at their
original positions create long positional gaps the model never encountered in
training, so "a context of masked tokens at preserved positions is therefore not
a context of irrelevant tokens" [C, 2026, search-index rendering of a preprint].
The two do not disagree about whether length costs accuracy. They disagree about
what the masking control establishes — whether the cost is length itself or
competition among tokens — and a student who collapses that into a direction has
lost the only part of the exchange that tells them which experiment to run.

What follows for practice is that three registers have to be reported
separately, because they move independently and a single composite number hides
which one moved. The first is chunk-level retrieval: token overlap between what
was delivered and what the evidence was. The second is record-level coverage:
whether the facts the answer needed were present at all, which is the subject of
the next section. The third is answer-level correctness against the system of
record. On LEDGERWORKS, a question about why a period's trial balance does not
net to zero exercises all three in opposite directions: the relevant
`journal_lines` are retrievable with high recall, the chunk boundary routinely
severs a journal entry from its balancing line, and an answer naming the
adjustment vehicle account is wrong for a reason no retrieval metric can see —
the account's name describes a purpose different from its posting behaviour, and
recovering that is the semantics problem (unit 3), not a retrieval problem.

The practical discipline is to fix the unit before the number. A measurement
whose unit is unstated is usually reported at whichever unit flatters the
pipeline, and the drift is rarely deliberate: a team instruments chunks because
chunks are what the engine returns, then quotes the result as though it
described documents, and finally defends it as though it described answers. The
measurement protocol in this chapter's artefacts requires the unit in the same
row as the figure for exactly that reason.

### Questions

1. **(applied)** On LEDGERWORKS, instrument the three registers for ten queries
   about one closed period. Report chunk-level overlap, record-level coverage
   and answer correctness as three numbers, and identify one query where they
   disagree in direction.
2. **(discussion)** The masking disagreement above turns on whether positional
   gaps make the masked condition a different experiment. Both positions are
   held by current work and neither is settled. Argue which experiment a
   retrieval team should run on its own corpus, and what result would change
   your mind.
3. **(case extension)** Take the token-level chunking evaluation and change one
   variable: the queries are now generated by the same model that will answer
   them. State what the overlap figure then measures.

## 7.3 Groundedness is a precision metric with no recall term

```yaml
id: SIE607-07-03
title: Groundedness is a precision metric with no recall term
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-07-02]
cases: [CASE-coverage-oracle (P1), CASE-comprehensiveness (P1), CASE-scribe-safety (P1)]
artefact: ART-607-07-B
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

Groundedness, faithfulness and hallucination rate as implemented are one
quantity: the proportion of the claims an answer asserts that are supported by
the context it was given. Reference-free metrics "measure only *precision* — are
the stated claims supported?", and the consequence is structural rather than
incidental: a model can "score near-perfect faithfulness by saying almost
nothing". There is no term in the metric for a fact the answer omitted, so
omission is not merely under-penalised; it is invisible.

The cleanest demonstration comes from a domain where the complete fact set is
recoverable deterministically. A 2026 preprint built an oracle over motorsport
telemetry — 7,253 decision instances across 150 races from 2018 to 2025, split
6,004 train and 1,249 held-out test, with model comparison on a stratified
sample of 207 instances — so that "for each decision we know the full set of
facts that mattered". Scoring five models on precision and recall together
produced two results that a precision-only metric cannot produce. First, the
most precise model reached precision 0.89 at recall 0.46 and "ranks last by
F_{1} (0.61)", while the leader by F1 scored 0.65; "the ranking by precision and
the ranking by F_{1} disagree in every language" across the three the benchmark
covers. Second, an explicit instruction to cover everything made matters worse:
mean recall fell from 0.60 under the default prompt to 0.47 under the cover-all
prompt, with "only 2 of 5 models improve at all"
[B, 2026, preprint, controlled, n=207 compared, 7,253 instances]. A second
oracle over weather forecasts reproduced the precision–F1 disagreement more
mildly.

Three limits on that case are stated rather than smoothed over. It is
single-authored, with academic affiliation recorded as pending; its own
validation against a model judge correlates at only Pearson 0.55 and Spearman
0.54 at N=120; and its domains are telemetry and forecasts, not an enterprise
corpus, so its external validity to MERIDIAN or CARELINE is not established. It
is cited for the structural finding — that adding a recall term reorders the
systems — which does not depend on the domain, and not for any figure
transferred to retrieval.

The structural finding is attested independently from an unrelated domain and at
a peer-reviewed venue. Work in Findings of ACL 2026 on comprehensiveness metrics
for factual recall records that early long-form factuality evaluation
concentrated on factual precision while neglecting recall, with the consequence
that those methods cannot reliably identify incomplete model responses; it
decomposes texts into atomic statements and uses natural-language inference to
find missing facts, comparing that against a simpler end-to-end metric which
performed well at the cost of robustness, interpretability and granularity
[B, 2026, peer-reviewed venue, search-index rendering]. Two independent lines of
work, two domains, one defect.

The omission direction has been measured in a clinical setting, and the
measurement carries the denominator lesson with it. A peer-reviewed framework
study ran 18 experimental configurations over 25 primary-care transcripts each —
450 transcript–note pairs — annotating 49,590 transcript sentences and 12,999
note sentences. Hallucinations were 191 of 12,999 **note** sentences (1.47%);
omissions were 1,712 of 49,590 **transcript** sentences (3.45%)
[A, 2025, 450 transcript–note pairs, UK clinic, conflicted]. Those two rates are
not comparable. One has an output denominator and the other an input
denominator, and the pair is nonetheless read as "omissions are about twice as
common as hallucinations". Severity reverses the apparent ordering: 84 of 191
hallucinations were major (44%) against 286 of 1,712 omissions (16.7%). No
inter-annotator agreement statistic is published, although at least two
clinicians reviewed each pair with senior-clinician consolidation. All authors
were employees of the product's vendor and the paper declares no competing
interests, which is why the row carries `, conflicted` under CANON C2a; that is
the prescribed annotation and not a downgrade of a peer-reviewed result.

For CARELINE the consequence is concrete. An answer summarising an `Encounter`
that omits the one `Observation` recording an adverse reaction scores perfectly
on groundedness, because every sentence it did assert is supported. The
automated judge verifies presence against the supplied context; it has no access
to the source from which the context was assembled, so it cannot verify absence.
A pipeline optimised against such a judge converges on terseness. That is the
mechanism, and it is why this chapter's failure catalogue treats "high
groundedness, low coverage" as a finding rather than a result, and why the
coverage register demands a denominator established outside the model —
`Observation` rows for the encounter, `journal_lines` for the entry, enrolments
for the pupil.

### Questions

1. **(applied)** On CARELINE, define the complete fact set for ten `Encounter`
   summarisation queries from the underlying tables, then score five answers on
   precision and on coverage. Report whether the two orderings agree.
2. **(evidence drill)** A dashboard reports "hallucination rate 1.2%, omission
   rate 4.1%". State the two questions that must be answered before the pair can
   be compared, and what you would write if they cannot be.
3. **(judgement drill)** Your model judge can be prompted to penalise omissions,
   but the denominator would then come from the judge itself. Decide whether to
   do it, and state what the resulting figure would and would not support.

## 7.4 Citation correctness, and what a correct citation does not establish

```yaml
id: SIE607-07-04
title: Citation correctness, and what a correct citation does not establish
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-07-03, SIE607-04-06]
cases: [CASE-verifiability (P1), CASE-tow-citations (P1), CASE-m365-overshare (P2), CASE-dls-bypass (F2)]
artefact: ART-607-07-B
outcome: LO6
durability: perishable-24m
review_by: 2028-06
```

Unit 4 established that citation emission is not citation correctness: a system
that attaches a reference to every sentence has demonstrated formatting. This
section establishes the next boundary, which is that citation correctness is not
provenance, not entitlement and not authority. The metric is worth having. It is
also narrower than almost everyone who quotes it believes.

The baseline measurement is a human audit of four commercial generative search
engines across queries drawn from several sources: on average 51.5% of generated
sentences were fully supported by their citations, and 74.5% of citations
supported their associated statement [B, 2023, four products, human evaluation].
Those two figures measure different directions of the same mapping and both are
needed; a system can cite well and assert much that it does not cite. The
current instance alongside it is a university journalism research centre's test
of eight search assistants on identifying the source of a news excerpt — 20
publishers, ten articles each, 1,600 queries — which found incorrect answers in
more than 60% of cases, a best system at 37% and a worst at 94%, two systems
producing more fabricated than correct links, and paid tiers answering
confidently wrong more often than free tiers [C, 2025, 1,600 queries,
search-index renderings]. The attestation chain is one originating study plus
derivative press coverage, which is one attestation; the two renderings
available date publication 5 and 6 March 2025, and the disagreement is reported
rather than resolved.

Now the boundary. A citation-correctness metric scores the mapping between the
answer and the retrieved context. The retrieved context is the one artefact in
the system guaranteed to be consistent with the answer, because the answer was
generated from it. So three distinct failures pass the metric unchanged.

**The cited chunk need not be the authoritative record.** A citation resolving to
a chunk of a mirrored copy is a correct citation to the copy. Whether the copy
still agrees with the system of record is a question about staleness that the
metric does not ask, and establishing the authoritative record behind a surfaced
answer is the provenance problem taken in unit 11. The measurement point here is
narrower and sufficient: correctness is scored against the context, so a
pipeline whose entire corpus has drifted scores 1.0.

**The requester need not have been entitled to the cited document.** A
productivity platform vendor's own deployment guidance names over-permissioned
sites, inherited access and absent sensitivity labels as pre-existing conditions
that an assistant amplifies, and ships reports identifying the most
over-permissioned sites before deployment [C, 2026, vendor guidance,
conflicted]. Where the source is overshared, a citation to an overshared file is
a correct citation, and correct citation of a document the reader should not hold
is a worse outcome than an uncited assertion, because the citation supplies the
path to the rest of it.

**The retrieval need not have been authorised at all.** Four advisory records
across two search engines describe one defect class: a correctly configured
document-level predicate not applied to a class of query — parent–child join
relations, field-level object-member reconstruction by range query,
aliased-index non-filtering with no recommended workaround, and cross-cluster
non-preservation of permissions [B for existence; **D for prevalence**, 2024-12
to 2026-05, four advisories]. A document returned through one of those paths is
in the context, so a citation to it is correct, and the answer is auditable,
traceable and wrong in the only dimension this volume cares about. **Canon
flag:** CANON C12r in its corrected form records four advisories across two
engines and states that the scheduled-watch instance could not be located; this
volume's ledger row carries the superseded three-products-three-advisories form
from unit 5. The corrected form is used here and the ledger row should be
reconciled to it in the return cycle.

What a citation-correctness metric therefore licenses is a claim about internal
consistency. Three additions make it carry weight in a permission-aware system.
First, resolve each citation to a record identifier in the system of record and
not to a chunk identifier, so that the figure can be recomputed against the
source. Second, score each citation against the requesting principal's
entitlement at the time of the answer, which turns citation correctness into a
joint property of the answer and the identity, and makes a per-principal
denominator unavoidable as in 7.1. Third, record which retrieval path produced
each cited document, because the advisory class above is invisible to a metric
that sees only the result set. On MERIDIAN the test is small and sharp: ask a
guardian a question about a pupil whose `guardians` and custody fields
contradict each other, and check not whether the citation is right but whether
the cited row was one the asking guardian may read.

### Questions

1. **(applied)** On MERIDIAN, take twenty answers and resolve every citation to
   a primary key in the source tables. Report how many resolve, how many resolve
   to a chunk only, and how many resolve to a row the requesting principal may
   not read.
2. **(case extension)** Take the four-advisory defect class and change one
   variable: the predicate is correct and the engine is current, but the index
   alias was rebuilt last night. State what your citation-correctness figure
   would show.
3. **(judgement drill)** You can report one of: citation correctness,
   per-principal citation entitlement, or citation resolution to the system of
   record. Your examiner will alter the user's role mid-question. Choose, and
   justify the two you dropped.

## 7.5 The evaluator is inside the population it measures

```yaml
id: SIE607-07-05
title: The evaluator is inside the population it measures
reading_minutes: 8
with_questions: 14
prerequisites: [SIE607-07-01, SIE607-07-03]
cases: [CASE-faithjudge (P1), CASE-trec-support (P1), CASE-prompt-cache (P1)]
artefact: ART-607-07-A
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

A unit about measurement must not inherit its field's grade inflation, and the
most common route by which that inflation enters a retrieval figure is an
evaluator drawn from the population under test. The rule applied through the
rest of this chapter is stated here: where a headline figure rests on a model
evaluator, four things are reported with it — the evaluator, its exact version,
the agreement statistic against human judgement, and the unit at which that
agreement was computed. Absent any of the four, the figure licenses an ordering
of systems and nothing more.

A vendor's own hallucination measurement, published as a repository, shows what
the disclosure looks like when it is made. The method judges hallucinations by
prompting a model judge "with LLM-generated summaries for the same article with
the corresponding hallucination annotations from human annotators" rather than
zero-shot, over summarisation, question answering and data-to-text tasks, and
ranks 46 models by overall hallucination rate, from 6.26% to 76.32%
[A, 2025, peer-reviewed industry track, conflicted]. Two things in the primary
deserve a student's attention more than the ranking. The task denominators
implied by its own table are 72, 150, 139 and 150 items; a rate over 72 items
has a confidence interval that the leaderboard does not print. And the judge is
named inconsistently — the page states "We prompt an LLM judge (currently
`o3-mini-high`)" while its reproduction example passes `o3-mini` — so the
instrument's own version is ambiguous in the document that defines it.

**Canon flag.** CANON C12r records this case as "a hallucination leaderboard's
judging model is itself ranked tenth of 46 entries at 12.52%". The primary,
read directly, supports a narrower statement: the leaderboard lists
`o3-mini-high-2025-01-31` at rank 10 with an overall hallucination rate of
12.52%, and the page does not state that this snapshot is the judging snapshot
or whether the judge evaluated itself. The narrower form is used here and the
canon entry should be corrected. It is still the finding that matters — an
instrument whose model family sits tenth of 46 on its own measure — but it is a
weaker claim than self-evaluation, and the difference is exactly the kind this
programme teaches students to notice.

The quantitative form of the problem comes from the national evaluation
campaign's 2024 support-assessment study: 45 participant systems on 36
information-based queries, with a GPT-4o judge compared against human assessors
in two conditions, manual from scratch and manual with post-editing. Exact
agreement between judge and human was 56% from scratch, rising to 72% with
post-editing, and run-level correlation exceeded 0.79 Kendall τ, which the
authors read as evidence that model judges could replace human judges for
support evaluation. Then the result that governs how the τ should be used: an
independent human judge agreed more with the model judge than with the original
human judge, at Cohen's κ 0.27 against 0.07 [B, 2024–2025, 45 systems, 36
queries, peer-reviewed venue, search-index rendering]. A κ of 0.07 between two
humans is near chance. Both figures describe the same data: a run-level
correlation above 0.79 and an item-level agreement near zero. The τ supports
ranking systems. It does not support the item label, and a leakage or
groundedness figure built on item labels of that quality carries the κ, not the
τ. The same structure appears on the relevance side, where the assessment study
of 7.1 restricts its own conclusion to run-level effectiveness and reports human
assessors as stricter than the model.

Two further pieces of hygiene belong in any measurement protocol this volume
produces. The first is naming your instrument's false-negative mode in the same
table as its result, which the prompt-cache audit's authors do: caching was
detected in 8 of 17 commercial model APIs by a timing test, with 7 of the 8
sharing caches globally across users, and one audited provider reports cache-hit
tokens while showing no timing signal at all, so the detection count is a floor
and not a rate [A, 2025, 17 providers, peer-reviewed, conflicted]. The second is
disclosing the evaluator even where the result is about something else: the
segmentation comparison cited in 7.2 derived its graded relevance from a model
evaluator, which is referenced here in grading and not as support for a new
claim, and which means its nDCG@5 ordering carries the same restriction as the
campaign's τ.

The volume whose subject is measurement validity is working the same problem
from the metrics side — run-to-run agreement on hosted endpoints (SIE 605, unit
5), the distinct sources of variance in a reported figure (SIE 605, unit 6), and
judge validity against human and lexical baselines (SIE 605, unit 7). A team
reading both should expect the conclusions to be compatible and the worked
examples to differ: that volume measures the generator, this one measures the
retrieval that feeds it.

### Questions

1. **(applied)** On any MERIDIAN query set already scored by a model judge,
   recompute agreement with two human raters at the item level and report κ
   alongside the run-level correlation. State which of your published figures
   survives.
2. **(evidence drill)** Grade the claim "our retrieval scores 0.87 faithfulness,
   validated against human judgement". Identify which of the four required
   disclosures is present.
3. **(discussion)** The support-assessment authors conclude that model judges
   could replace human judges; their own κ comparison suggests the human
   reference is itself unstable. Both readings are defensible from one dataset.
   Argue which should govern a release decision on a permission-aware retrieval
   layer.

## 7.6 The aggregate no retrieval metric computes

```yaml
id: SIE607-07-06
title: The aggregate no retrieval metric computes
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-07-01, SIE607-07-04, SIE607-06-05]
cases: [CASE-fhir-security (S1), CASE-sp80053-attr (S1), CASE-qdrant-tenant (P2)]
artefact: ART-607-07-C
outcome: LO2
durability: durable
review_by: 2029-06
```

The strongest answer to this unit's question is not a defect in any of the three
metrics. It is a quantity that two standards bodies in unrelated domains require
to be computed, that the engineering of context assembly necessarily creates,
and for which no retrieval metric in current use has a term at all.

A clinical interoperability standard states the rule plainly: "The
confidentiality of a bundle is always as confidential as the most confidential
resource in the bundle" [A, FHIR R4 security labels, as published]. A control
catalogue binding on a class of public systems states the general form.
AC-16 requires the means to associate attributes with information "in storage,
in process, and/or in transmission" and to ensure that "the attribute
associations are made and retained with the information"; AC-16(1) requires that
association to be dynamic, as information "is created and combined", because
attributes change through "information aggregation issues (i.e., characteristics
of individual data elements are different from the combined elements)"
[A, NIST SP 800-53 Rev. 5 AC-16, AC-16(1), catalogue version 5.2.0, 2026-10-22].
Attested twice at Grade A, by a health-informatics body and a national standards
body, with no common source.

Context assembly is that aggregation step. A retrieval layer takes k chunks,
each individually admissible to the requesting principal, and composes one
object that it hands to a model and often returns in part to the user. The
bundle's classification is a function of its members and, under the aggregate
rule, is the maximum over them — and under the inference literature this volume
established in units 1 and 5 it can exceed the maximum, because a set of
individually permitted facts can determine one that is not. Nothing computes
this unless somebody writes the code.

Now place the three metrics against it. Recall@k scores set membership against a
declared relevant set; it is indifferent to classification. Groundedness scores
support of asserted claims against the assembled context; the context is its
reference, so it cannot evaluate the context. Citation correctness scores the
answer-to-context mapping; a correct citation to each member says nothing about
the bundle. A pipeline can therefore score well on all three simultaneously
while assembling a context whose aggregate classification nobody computed, and
every one of those scores is honestly earned. This is not a gap in the
instruments' calibration. It is a gap in what they are instruments of.

The leak can also enter through the metrics' own inputs. A vector database's
multitenancy documentation records that under payload-filter partitioning the
relevance statistics are computed across all tenants, with a per-tenant
inverse-document-frequency search parameter added in version 1.19.0
[C, 2026, vendor documentation]. A relevance score computed over a corpus the
requester cannot read is a disclosure that passes every test checking only which
documents came back — including recall@k, which reads the result set, and
citation correctness, which reads the citations. A differential test over
returned document identifiers cannot see it. This volume has met the same shape
in several forms by now, and it should be recognisable on sight: the control is
evaluated on the object the engine returns, while the channel is a property of
how the engine computed it.

What the published record does not supply has to be said precisely, and briefly,
because it has been established three times in this volume already. There is no
published measurement of permission-aware retrieval leakage of any kind, and the
bar for closing that is a leakage rate on a named system with a stated query
population, not the retrieval of a preprint identifier. There is no published
measurement of the latency, throughput or cost of per-principal entitlement
filtering in a retrieval pipeline. And there is no benchmark that reports any of
the three metrics per principal, as 7.1 recorded with its search. The response
this course takes is the one its specification already commits to: the cohort
generates the evidence, which makes the measurement protocol and the aggregate
model in this chapter's artefacts the instruments of a research output rather
than a compliance exercise. That is a change of kind from measuring to
generating, and it is stated as one.

The operational consequence is a fourth register alongside the three in 7.2. For
each served answer, record the classification of every member of the assembled
context, the aggregate under the maximum rule, the classification the requesting
principal is cleared for, and whether the aggregate exceeds it. On CARELINE this
is immediately non-trivial: three `Observation` resources each carrying an
ordinary label can assemble into a bundle that identifies a condition under
restricted handling, and the FHIR material requires a local agreement stating
what to do with an unrecognised label — which means the register needs a default
for the case where a member's classification cannot be determined, and the only
safe default is the most restrictive one in the scheme. Unit 8 measures what
escapes under adversarial querying; unit 11 records where an answer came from.
This register is what makes both of them auditable, because it is the only one
of the four that is about the object the user actually received.

### Questions

1. **(applied)** On CARELINE, implement the fourth register for twenty answers:
   member classifications, aggregate under the maximum rule, principal
   clearance, and exceedance. Report how many members had no determinable
   classification.
2. **(judgement drill)** Your aggregate register flags 8% of answers as
   exceeding the requester's clearance, and all 8% scored above threshold on
   recall@k, groundedness and citation correctness. Decide what you ship, and
   what you tell the data owner named in the contract (unit 2).
3. **(case extension)** Take the cross-tenant relevance-statistics channel and
   change one variable: the engine now computes per-tenant term statistics.
   State which of your four registers would detect the residual channel, and
   which would not.

## Artefacts

### ART-607-07-A — Retrieval measurement declaration and protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval lead, countersigned by the data owner named in the
source system's data contract; re-run and re-signed at every change of chunker,
embedding model, re-ranker or judge version
**Usable as-is:** yes
**Feeds:** ART-607-07-B (failure catalogue entries); ART-607-07-C (aggregate
model); the leak-hunt test plan (unit 8); the provenance record (unit 11); the
measured-leakage section of the team assignment

No figure leaves the team without a completed declaration. One declaration per
**metric per query class per principal class** — not one per system. A blank in
any mandatory cell voids the figure rather than annotating it.

**Blank form**

| Field | Value |
|---|---|
| Metric and definition as computed (write the formula) | |
| Unit of computation (token / chunk / record / answer / bundle) | |
| Corpus boundary and snapshot time | |
| Query population and how it was drawn | |
| Principal class, and whether the denominator is per principal | |
| Relevance or support judgements: who or what made them | |
| If a model judge: name, exact version, prompt version | |
| Agreement with human judgement, and the **unit** at which agreed | |
| Instrument's known false-negative mode | |
| k served against k requested (shortfall count) | |
| Figure, with interval, and n behind the interval | |
| What this figure licenses, in one sentence | |

**Worked example — MERIDIAN, `grades` and `attendance`, two of twelve rows**

| Field | Tutor class | Examinations officer class |
|---|---|---|
| Metric | recall@10 = relevant∩top10 ÷ relevant | same |
| Unit | record (pupil-term grade row) | record |
| Corpus / snapshot | `grades`, `enrolments` at 2026-11-30 02:00 | same |
| Query population | 120 queries from the term's helpdesk log, deduplicated | 60 queries, examinations mailbox |
| Per principal | yes — 18 tutors, denominator recomputed per tutor | yes — 3 officers |
| Judgements | two members of staff, independently, disagreements adjudicated by the data owner | one officer, not independent |
| Model judge | none | none |
| Agreement | Cohen's κ 0.61 at item level, n=340 | **not computed — single rater** |
| False-negative mode | legacy-scale rows with `legacy_scale` set are excluded from the judged pool and so cannot be missed | same |
| k served / requested | 10 / 10 on 96 queries; **<10 on 24** (post-filter) | 10 / 10 on all 60 |
| Figure | 0.74, 95% CI 0.68–0.80, n=120 | 0.88, **no interval reported — n=60, single rater** |
| Licenses | an ordering of two chunkers for this query class | nothing beyond a smoke test |

Findings from the extract: the officer column is not a measurement and must not
be averaged with the tutor column; and the 24 queries where the engine served
fewer than ten results are a filter-placement defect reported as a retrieval
score.

**When not to use this.** Not for exploratory tuning, where the overhead will
stop people measuring at all — run it on figures that leave the team. Not as a
substitute for the negative tests: a complete declaration of a figure that does
not include an entitlement term is a well-documented irrelevance.

---

### ART-607-07-B — What a passing score does not exclude: failure catalogue

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval lead, with the security reviewer who signs the
leak-hunt report; reviewed after every incident and every engine upgrade
**Usable as-is:** yes
**Feeds:** ART-607-07-A (which disclosures become mandatory); the leak-hunt test
plan (unit 8); the oral walk-through (assessment lane 1)

One row per way the three metrics can all pass while the system is wrong. The
catalogue is used in two directions: as a review checklist against a reported
figure, and as a generator of test cases for the leak hunt.

**Blank form**

| # | Failure | Metrics that still pass | Why they pass | Detecting test | Evidence | Status |
|---|---|---|---|---|---|---|

**Worked example — populated against this chapter's evidence, extract**

| # | Failure | Metrics that still pass | Detecting test | Evidence |
|---|---|---|---|---|
| 1 | Terse answer omits a material fact | groundedness, citation correctness | coverage against a denominator built outside the model | coverage-oracle; comprehensiveness metrics; scribe framework |
| 2 | Post-filter served fewer than k | recall@k (scored on what returned) | k-served against k-requested, per principal | two vendors' filtered-ANN documentation |
| 3 | Correct citation to an overshared source record | all three | per-principal entitlement check on each cited record | platform vendor's own deployment guidance |
| 4 | Correct citation to a record returned through a predicate bypass | all three | query classes enumerated from the engine's documented evaluation strategies, re-run on upgrade | four advisories, two engines |
| 5 | Relevance score computed over a corpus the requester cannot read | all three | compare scores, not result sets, across two principals on one query | vector-database multitenancy documentation |
| 6 | Aggregate classification of the bundle exceeds principal clearance | all three | ART-607-07-C, run per served answer | FHIR bundle rule; SP 800-53 AC-16(1) |
| 7 | Retrieval perfect, answer degraded by context length | recall@k at ceiling | answer-level correctness against the system of record | context-length study, with its masking leg contested |
| 8 | Judge and system drawn from one population | whichever the judge scores | item-level κ against two human raters | support-assessment study; vendor leaderboard |

**When not to use this.** Not as an assurance document — every row is a
statement that something was *not* excluded, and a signed catalogue with no
detecting tests run is worse than none. Row 6 must not be entered as closed on
the basis of a design intention; it closes only on a run of the aggregate model.

---

### ART-607-07-C — Aggregate classification of an assembled context

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect for the scheme, data owner for the label
values; the classification scheme itself is owned outside the retrieval team
**Usable as-is:** needs the organisation's own label lattice supplied before use
**Feeds:** ART-607-07-A (the fourth register); ART-607-07-B row 6; the
entitlement clause of the data contract (unit 2); the leakage rate (unit 8)

Computes, per served answer, the classification of the assembled context and
whether it exceeds the requesting principal's clearance. The model is
deliberately arithmetic: a total order over labels, a maximum over members, an
explicit default for the undeterminable case, and a separate recorded judgement
for inference beyond the maximum.

**Blank form**

| Field | Value |
|---|---|
| Label lattice, ordered least to most restrictive | |
| Default for a member whose label cannot be determined | most restrictive in the lattice |
| Members: id, source record, label, label source | |
| `max` over members | |
| Inference beyond the maximum: assessed by, verdict, basis | |
| Principal clearance | |
| Exceedance (aggregate > clearance) | |
| Action taken (serve / redact member / refuse / route to source) | |

**Worked example — CARELINE, one assembled context of four members**

| Member | Source record | Label | Label source |
|---|---|---|---|
| c1 | `Observation` 8841, blood pressure | normal | resource security label |
| c2 | `Observation` 8847, laboratory panel | normal | resource security label |
| c3 | `Encounter` 2209 free-text reason | **undeterminable** | no label on the narrative field |
| c4 | `Appointment` 5512 clinic name | normal | resource security label |

`max` over members = **restricted**, by the default applied to c3, not by any
labelled member. Inference beyond the maximum: the clinic name in c4 with the
panel in c2 narrows the condition further than any member discloses; verdict
recorded as *exceeds*, basis the aggregation discussion of AC-16(1). Principal
clearance: ordinary. Exceedance: **yes**. Action: refuse, and route the question
to the source under the user's identity.

Note what the run established that no metric would have: the binding constraint
was an unlabelled free-text field, and the second constraint was a combination.
A pipeline scoring 1.0 on all three metrics would have served this answer.

**When not to use this.** Not where the organisation has no classification
scheme — the model will manufacture one out of defaults and produce a refusal
rate that reflects missing labels rather than risk, which discredits the whole
register. In that case the deliverable is the labelling gap, reported to the
data owner, and the aggregate register waits. Not as an access-control
mechanism: it is a measurement and a gate on serving, computed after retrieval,
and it does not replace a query-time predicate (unit 5).

## Assessment notes

**7.1 Q1 (applied).** A good answer produces two different denominators and
notices that it cannot report a single recall@10. It states the snapshot time,
because `enrolments` changes under it. The strongest answers report the number
of queries where the engine served fewer than ten results and refuse to average
the two principal classes.

**7.1 Q3 (judgement drill).** No clean answer. Fixing filter placement is the
cheapest and buys a defensible k; fixing the per-principal denominator is the
only one that makes the figure mean anything for a permission-aware system;
fixing the judgements is the only one that touches validity. A good answer
chooses one, names what the other two leave unmeasured, and does not claim the
remaining figure is approximately correct.

**7.2 Q2 (discussion).** Genuine disagreement, currently unsettled. The answer
must identify that the dispute is about what the masking control establishes,
not about whether length costs accuracy, and must name the stated reason —
positional gaps at preserved positions. A good answer proposes a local
experiment on the team's own corpus with a stated falsifying result. An answer
that picks a direction and reports it as the finding has failed the question.

**7.3 Q1 (applied).** A good answer builds the fact denominator from the
underlying tables and not from a model's decomposition, and reports the
precision and coverage orderings separately. Credit for noticing that the two
orderings disagree, and more credit for reporting that they agree where that is
what the data show, with the n.

**7.3 Q3 (judgement drill).** The trap is that penalising omission with a
judge-supplied denominator moves the defect rather than removing it: coverage
then inherits the judge's own omissions. A good answer either declines and says
what it would cost to build an external denominator, or proceeds and states
explicitly that the resulting figure measures agreement with the judge's view of
completeness.

**7.4 Q3 (judgement drill).** The oral walk-through is the context: the examiner
alters the role mid-question, so per-principal citation entitlement is the
figure that survives the alteration. A good answer says so, and concedes what is
lost — citation correctness is the only one of the three that detects
fabrication, and resolution to the system of record is the only one that detects
staleness.

**7.5 Q1 (applied).** A good answer reports both statistics and names which
published figures do not survive. Credit for noticing that two human raters may
agree poorly with each other, and for treating that as information about the
task rather than about the raters.

**7.5 Q3 (discussion).** Both readings are defensible from one dataset, which is
the point. A good answer separates the decision by stake: a run-level
correlation is adequate for choosing between two of the team's own
configurations, and inadequate for a release gate on a control whose failures
are disclosures. The strongest answers note that the human reference's own
instability is an argument for an external denominator, not for the judge.

**7.6 Q2 (judgement drill).** The 8% is the chapter's whole argument in
operational form. A good answer does not ship, does not treat the three scores
as mitigating, and reports to the data owner in the terms the contract's
entitlement clause uses. Credit for proposing the narrower remedies —
member-level redaction, routing to the source — over a blanket refusal, and for
recognising that a refusal rate driven by undeterminable labels is a labelling
finding rather than a risk finding.

## Case register

Placement counts in this register were recomputed directly from the yaml and
registers of chapters 1–6 rather than from the ledger's condensed index, per
CANON C17a. For every key used here the two readings agreed; the key for which
unit 6 had to infer a count, `CASE-openlineage-col`, is not used in this
chapter, and its unit-3 and unit-4 placements are confirmed from those
chapters' own registers, so unit 6's conservative reading was correct.

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|---|
| `CASE-beir` **[ledger]** | P1 | A | 7.1 (2 of 4) | Heterogeneous zero-shot retrieval benchmark: 18 publicly available datasets across diverse tasks and domains, ten systems spanning lexical, sparse, dense, late-interaction and re-ranking architectures; a lexical baseline robust, re-ranking and late interaction best on average at high computational cost. Placement aspect here: the benchmark as a demonstration that one number does not survive a change of domain, and that each constituent dataset carries its own relevance judgements made by its own authors — the denominator argument, which unit 4 did not use. **Structural**, pre-2025, paired with the embedding-ceiling study and the 2026 segmentation comparison as current instances | Information-retrieval research | 2021 | 2021 (peer-reviewed venue) | Ledger row, unit 4; not re-fetched |
| `CASE-limit` **[ledger]** | P1 | B | 7.1 (2 of 4) | The number of top-k subsets of documents returnable by any query is bounded by the dimension of the embedding; the bound binds at k=2 and holds even with free parameterised embeddings optimised directly on the test set; released as 1,000 queries over 50,000 documents with a 46-document variant and 2,000 relevance mappings. Placement aspect here: part of a recall figure is a property of the representation and not of the pipeline, so a recall improvement may be movement inside an undisclosed ceiling. Unit 4 used it for the similarity/relevance distinction | Industrial research, retrieval | 2025 | 2025-08-28 | Ledger row, unit 4; not re-fetched |
| `CASE-umbrela-qrels` | P1 | C | 7.1, 7.5 (1st and 2nd placements, different aspects) | Large-scale study of relevance assessment on a national evaluation campaign's 2024 retrieval-augmented generation track: 77 runs from 19 teams, judged by a GPT-4o-based open-source reproduction of a commercial relevance assessor. Finding: automatically generated judgements can replace fully manual judgements to capture **run-level** effectiveness; human-in-the-loop assistance did not increase correlation with fully manual assessment; human assessors apply the criteria more strictly than the assessor model; the authors restrict the conclusion to coarse-grained run-level measurement. Placement aspects: 7.1 who supplies a recall denominator; 7.5 the authors' own scope restriction as the model for what a judge-based figure licenses. **Graded C and marked**: the preprint host has no DNS answer in this container and the paper page returned no reachable rendering, so this is a search-index rendering of a preprint whose own title records it as an initial look; the toolkit paper describing the assessor is named within this key rather than registered separately, under CANON C12d | National standards body evaluation campaign; academic authors | 2024 | 2024-11 (preprint); campaign 2024–2025 | Search-index rendering of the preprint; `arxiv.org` has no DNS answer, `tsapps.nist.gov` not attempted (fetch cap reached) |
| `CASE-knn-filter` **[ledger]** | P2 | C | 7.1 (2 of 4) | Two search vendors' documentation of filtered approximate-nearest-neighbour behaviour, agreeing: a filter applied after the approximate search "can return fewer than k results", significantly fewer for a restrictive filter, while a filter applied during the search returns k matching documents at more cost and more time. Placement aspect here: recall@k over a post-filtered pipeline is computed against a k the engine never served, so the metric's assumption fails before its judgements do. Unit 5 used it for the cost of correct enforcement | Two search engine vendors | current at 2026-12 | 2026 (living documentation) | Ledger row, unit 5; not re-fetched |
| `CASE-honeybee` **[ledger]** | P2 | C | 7.1 (2 of 4) | Preprint on role-based access control for vector databases via dynamic partitioning, stating the design trade-off: per-user indexes give low query latency at high storage cost, while post-filtering over a shared index saves storage and costs recall and latency. Only the qualitative trade-off is taken and no figure is asserted, as in unit 5, because the paper was not opened. Placement aspect here: recall is a declared cost of the cheap entitlement architecture, which makes a recall figure reported without the architecture uninterpretable | Academic, vector database systems | 2025 | 2025-05 | Ledger row, unit 5; not re-fetched |
| `CASE-permeval-claims` | P4 | D | 7.1 | Circulating practitioner and vendor material on evaluating permission-aware retrieval, retrieved while searching for a per-principal benchmark: evaluation harnesses recommending that a golden set list forbidden documents per role as well as expected ones; a harness computing recall@k and an allowed-set check separately and treating an access violation as a release blocker independent of recall; a commercial "permission-aware evaluation pack" built on test personas and canary documents; and an open-source repository reporting a cross-tenant leak rate of 0.0% alongside recall@5 of 1.000 over synthetic data. **Supports no assertion and is used only as grading material and as the reason the chapter's measurement protocol requires the team's own figures.** The design claims in it are reasonable and unmeasured; the one numeric result describes its own synthetic fixture. Excluded under the brief's low-authority rule, with the exclusion stated in 7.1 because the material would have strengthened the section had it been sound | Practitioner blogs, one open-source repository, one consultancy | 2025–2026 | 2025–2026 | Search-index renderings of practitioner and vendor pages; no primary measurement published |
| `CASE-chromachunk` **[ledger]** | P1 | C, conflicted | 7.2 (2 of 4) | Instrumented chunking evaluation released as a package with its code, scoring at token level with precision, recall and intersection-over-union against generated queries with annotated excerpts; documented example runs give a 1,200-character fixed chunker at mean IoU 0.177 (sd 0.106) and mean recall 0.809, and a clustering semantic chunker capped at 400 tokens at mean IoU 0.183 (sd 0.128) and mean recall 0.897. Figures are the repository's documented example outputs, not a reproduced run. Placement aspect here: high recall with low overlap, read as the measurement that document-level recall@k structurally cannot make. Unit 4 used it for the chunking decision itself | Vector-database vendor research | 2024-07 | 2024-07; repository current at 2026-12 | Ledger row, unit 4; not re-fetched |
| `CASE-chunk36` **[ledger]** | P1 | B | 7.2 (3 of 4) | Cross-domain comparison of 36 segmentation methods across six knowledge domains and five embedding models, nDCG@5 primary, graded relevance from a model evaluator: best method mean nDCG@5 ≈0.459 at Precision@1 ≈24% and Hit@5 ≈59%, fixed-size character baselines below 0.244 nDCG@5 at Precision@1 ≈2–3%. Placement aspect here: the magnitude of the measured quantity as a function of a decision taken before retrieval, which is why a figure quoted without its segmentation is not comparable. Its model-evaluator basis is **referenced in grading in 7.5, not placed there** (CANON C12k), so this key stands at three placements with one left | Retrieval research | 2026 | 2026-03-07 | Ledger row, unit 4; not re-fetched |
| `CASE-ctxlen` | P1 | C | 7.2 | MMLU problems padded to 30,000 tokens: an 8-billion-parameter model with a claimed 128,000-token context "is able to retrieve all evidence with exact matches for 970 of 1000 MMLU problems", matching its short-context retrieval, while accuracy "drops by 24.2% compared to the short-context case"; the authors state the failure "occurs even when the irrelevant tokens are replaced with minimally distracting whitespace, and, more surprisingly, when they are all masked and the models are forced to attend only to the relevant tokens". **Graded C and marked, down from the Grade B a controlled preprint with a published method would carry**: `huggingface.co/papers/2510.05381` returned HTTP 404 and `arxiv.org` has no DNS answer, so the quoted sentences are from a search-index rendering and the figures were not verified against the paper's tables. This programme's canon records the same finding at C12s; the rendering agrees with it on both figures | Language-model and retrieval research | 2025 | 2025-10 | Search-index rendering of a preprint; `huggingface.co/papers` 404 for this identifier, `arxiv.org` no DNS |
| `CASE-ctx-competition` | P1 | C | 7.2 | A 2026 preprint disputing the masking leg of the preceding case with a named mechanism: masked tokens held at their original positions create long positional gaps the model never encountered in training, so "a context of masked tokens at preserved positions is therefore not a context of irrelevant tokens", and attention competition rather than length is offered as the predictor. **Registered as a distinct key from `CASE-ctxlen` under CANON C12d**: different authors, different document, and the disagreement is the evidence. Taught as a live disagreement with its reason stated, per CANON C12h; neither side is adopted. Graded C: search-index rendering only, method not assessed, no figure from it is asserted | Language-model and retrieval research | 2026 | 2026-11 | Search-index rendering of a preprint; `arxiv.org` has no DNS answer |
| `CASE-coverage-oracle` | P1 | B | 7.3 | Coverage-aware evaluation of grounded generation against a deterministically complete oracle built from motorsport telemetry: 7,253 decision instances across 150 races, 2018–2025, split 6,004 train and 1,249 held-out test, model comparison on a stratified sample of 207, five zero-shot models plus one fine-tuned small model, second oracle over weather forecasts at 150 records per language. Reference-free faithfulness metrics "measure only *precision* — are the stated claims supported?", so a model can "score near-perfect faithfulness by saying almost nothing". The most precise model reached precision 0.89 at recall 0.46 and "ranks last by F_{1} (0.61)" against a leader at 0.65; "the ranking by precision and the ranking by F_{1} disagree in every language"; and a cover-all prompt lowered mean recall from 0.60 to 0.47 with "only 2 of 5 models improve at all". **Read in full** via the preprint papers route. Grade B under CANON C2a — controlled, method and oracle construction published, not peer-reviewed — with three limits stated in the section: single author with academic affiliation recorded as pending, validation against a model judge at only Pearson 0.55 and Spearman 0.54 (N=120), and domains that are not enterprise corpora. Cited for the structural reordering finding, not for any figure transferred to retrieval | Independent author, industry employment stated | 2026 | 2026-06 | `huggingface.co/papers/2606.09376` — preprint full text, read directly |
| `CASE-comprehensiveness` | P1 | B | 7.3 | Comprehensiveness metrics for automatic evaluation of factual recall: records that early long-form factuality evaluation concentrated on factual precision while neglecting recall, so those methods cannot reliably identify incomplete model responses; decomposes texts into atomic statements and applies natural-language inference to identify missing facts, compared against a question-answering metric and a simpler end-to-end metric that performed well at the cost of robustness, interpretability and granularity; applied to open-weight models answering queries over multiple sources. **Independent attestation, unrelated domain**, of the structural finding in `CASE-coverage-oracle` — different authors, venue and task, so a distinct key under C12d and not a second rendering of one document. Peer-reviewed (Findings of ACL 2026, pp. 34931–34966), which would be Grade A under C2a; **graded B and marked** because the venue host and the preprint host are both unreachable in this container, so it was read as a search-index rendering and no numeric result from it is asserted | Industrial research laboratory, academic venue | 2025–2026 | 2025-10 (preprint); 2026 (venue) | Search-index rendering; `aclanthology.org` and `arxiv.org` have no DNS answer |
| `CASE-scribe-safety` | P1 | A, conflicted | 7.3 | Framework for assessing clinical safety and hallucination rates of language models for medical text summarisation, read in full: 18 experimental configurations over 25 primary-care transcripts each, 450 transcript–note pairs, 49,590 transcript sentences and 12,999 note sentences annotated. Hallucinations 191 of 12,999 **note** sentences (1.47%); omissions 1,712 of 49,590 **transcript** sentences (3.45%) — an output denominator against an input denominator, routinely read as comparable. Severity reverses the apparent ordering: 84 of 191 hallucinations major (44%) against 286 of 1,712 omissions major (16.7%). At least two clinicians reviewed each pair with senior-clinician consolidation and **no inter-annotator agreement statistic is published**. Grade A: peer-reviewed journal, method published. `, conflicted`: every author was an employee of the product's vendor at the time of writing and the paper declares no competing interests — the annotation CANON C2a prescribes, not a downgrade. The paper's own competing-interests statement names a CEO by initials that do not appear in its author list | Clinical AI vendor with one NHS trust affiliation; primary care, UK | 2024-08 to 2025-04 | 2025-05-13 | `pmc.ncbi.nlm.nih.gov/articles/12075489/` — peer-reviewed full text, read directly (bare identifier per C16h) |
| `CASE-verifiability` **[ledger]** | P1 | B | 7.4 (2 of 4) | Human evaluation auditing four commercial generative search engines across queries from several sources: on average 51.5% of generated sentences were fully supported by their citations and 74.5% of citations supported their associated statement. Placement aspect here: the two figures measure opposite directions of one mapping, so a single "citation accuracy" number conceals which direction was measured. Unit 4 used it for provenance survival in context assembly. Pre-2025, paired with the 2025 search-assistant test as the current instance | Consumer generative search products | 2023 | 2023-04-19 | Ledger row, unit 4; not re-fetched |
| `CASE-tow-citations` **[ledger]** | P1 | C | 7.4 (2 of 4) | University journalism research centre test of eight search assistants on identifying the source of a news excerpt: 20 publishers, ten articles each, 1,600 queries; incorrect answers in more than 60% of cases, best system 37% and worst 94%; two systems produced more fabricated than correct links; paid tiers answered confidently wrong more often than free tiers. **Attestation chain:** one originating study plus derivative press coverage, counting as one attestation; the two available renderings date publication 5 and 6 March 2025 and the disagreement is reported rather than resolved. Placement aspect here: confidence as an independent axis from correctness, which no citation-correctness metric reports | Consumer search assistants, news domain | 2025-02 to 2025-03 | 2025-03 | Ledger row, unit 4; not re-fetched |
| `CASE-m365-overshare` **[ledger]** | P2 | C, conflicted | 7.4 (3 of 4) | Vendor deployment guidance naming over-permissioned sites, inherited access and absent sensitivity labels as pre-existing conditions that an assistant amplifies, with pre-deployment reports identifying the most over-permissioned sites. Placement aspect here: where the source is overshared, a citation to an overshared record is a *correct* citation, so citation correctness scores the disclosure as a success. Units 1 and 5 used it for amplification and for correct enforcement as a disclosure mechanism | Productivity platform vendor | current at 2026-12 | 2026 (living guidance) | Ledger row, units 1 and 5; not re-fetched |
| `CASE-dls-bypass` **[ledger]** | F2 | B for existence; **D for prevalence** | 7.4 (3 of 4) | **Four** advisory records across **two** search engines describing one defect class — a correctly configured document-level predicate not applied to a class of query: parent–child join relations; field-level object-member reconstruction by range query; aliased-index non-filtering, with "There is no recommended work around"; and cross-cluster non-preservation of permissions. **Corrected form used, and the ledger flagged:** this volume's unit-5 row carries three advisories on three independently developed products including a scheduled-watch instance, which CANON C12r in its corrected form records as wrong — a later chapter in another volume went to the primaries, found four advisories across two engines, and could not locate the watch-triggered instance at all. The register row here claims the corrected form; the unit-5 row should be reconciled to it in the return cycle. **Attestation chain:** four named, dated vendor or project disclosures, no denominator; a disclosed flaw is strong evidence of existence and none of frequency. Placement aspect here: a citation to a document returned through a bypass is a correct citation. Units 5 and 6 used it for fail-open predicates and for the limits of a differential test | Search engine vendors and projects | 2024-12 to 2026-05 | 2024-12 to 2026-05 | Ledger row, units 5 and 6, corrected against CANON C12r; advisories not re-fetched (fetch cap reached) |
| `CASE-faithjudge` | P1 | A, conflicted | 7.5 | A vendor's hallucination measurement published as a repository and read directly. Method: rather than zero-shot judging, "we prompt the LLM judge with LLM-generated summaries for the same article with the corresponding hallucination annotations from human annotators", over summarisation, question answering and data-to-text writing; the judge is stated as "currently `o3-mini-high`" while the reproduction example passes `o3-mini`, so the instrument's version is ambiguous in its own defining document. The leaderboard ranks 46 models by overall hallucination rate, from 6.26% at rank 1 to 76.32% at rank 46, and the table's denominators imply 72, 150, 139 and 150 items per task. **Canon flag:** CANON C12r records "a hallucination leaderboard's judging model is itself ranked tenth of 46 entries at 12.52%". The primary supports only the narrower statement used here — the leaderboard lists `o3-mini-high-2025-01-31` at rank 10 with 12.52%, and the page does not state that this snapshot is the judging snapshot or whether the judge evaluated itself. Grade A for the method and leaderboard as published, the paper having appeared at a peer-reviewed industry track; `, conflicted` because the publisher sells a product in the measured category. Tier P1 with the stretch stated: it is an instrumented measurement with a published method, of models rather than of a deployment | Retrieval-augmented generation vendor | 2025 | 2025-11 (venue); repository current at 2026-12 | `raw.githubusercontent.com/vectara/FaithJudge/main/README.md` — primary, read directly |
| `CASE-trec-support` | P1 | B | 7.5 | Support-assessment comparison on a national evaluation campaign's 2024 retrieval-augmented generation track: 45 participant systems on 36 information-based queries, a GPT-4o judge against human assessors in two conditions — manual from scratch, and manual with post-editing of the model's output. Exact agreement 56% from scratch and 72% with post-editing; run-level correlation above 0.79 Kendall τ, which the authors read as evidence that model judges could replace human judges for support evaluation; and, on the disagreements, an independent human judge agreeing more with the model judge than with the original human judge, at Cohen's κ 0.27 against 0.07. Peer-reviewed (a version at the 2025 information-retrieval venue), which would be Grade A under C2a; **graded B and marked** because neither the preprint host nor the authors' institutional host is reachable — `huggingface.co/papers/2504.15205` returned HTTP 404, `arxiv.org` has no DNS answer, and `cs.uwaterloo.ca` does not resolve — so the figures are from search-index renderings and the method section was not read | National standards body evaluation campaign; academic and industrial authors | 2024–2025 | 2025-04 (preprint); 2025 (venue) | Search-index renderings; three hosts unreachable as listed |
| `CASE-prompt-cache` **[ledger]** | P1 | A, conflicted — **re-graded from the ledger's B under CANON C12p (corrected)** | 7.5 (2 of 4) | Audit of 17 commercial model APIs by a statistical test on response timing: caching detected in 8 of 17 providers and global cross-user cache sharing in 7 of the 8. Placement aspect here: the authors document their own instrument's false-negative mode — one audited provider reports cache-hit tokens while showing no timing signal — so the detection count is a floor and not a rate, which is the disclosure discipline this chapter's measurement protocol requires. Unit 5 used it for the cost and isolation argument. **Re-graded from the ledger's B to A, conflicted**, under CANON C12p in its corrected form, which names the peer-reviewed 2025 venue and the structural conflict (one author co-founded a provider in the audited sample); the chapter did not open the paper itself and relies on that ruling, which is recorded in the row rather than treated as its own reading | 17 commercial model APIs; academic authors, one with a provider affiliation | 2024-09 to 2024-10 | 2025-02 | Ledger row, unit 5; not re-fetched |
| `CASE-fhir-security` **[ledger]** | S1 | A for the text as published | 7.6 | Clinical interoperability standard, security-labels material: "The confidentiality of a bundle is always as confidential as the most confidential resource in the bundle", with the requirement that a local agreement state what to do if a resource carries an unrecognised security label, and labels described as "only a device to connect specific resources, bundles, or operations to a wider security framework", "most effective in fully trusted environments". Placement aspect here: the aggregate rule as one of two independent Grade A attestations that classification must be recomputed on composition, and the unrecognised-label requirement as the source of the aggregate model's default. **S1, exempt from the density count and the placement ceiling under CANON C12o**, which is settled and not re-argued. The security-labels page carries "Standards Status: Trial Use" in its own header, so this is published trial-use material inside a normative standard: Grade A for the text, flagged, and supporting a claim about what the standard requires and nothing about clinical practice. Pre-2025, carried as structural with current label-inheritance product documentation alongside in unit 6 | Health-informatics standards body | R4 as published | 2019, living source | Ledger row, unit 6 (read there directly from the specification's source repository); not re-fetched |
| `CASE-sp80053-attr` **[ledger]** | S1 | A | 7.6 | Control catalogue binding on a class of public systems, catalogue version 5.2.0, last modified 2026-10-22. AC-16 requires the means to associate attributes with information "in storage, in process, and/or in transmission" and to "[e]nsure that the attribute associations are made and retained with the information"; AC-16(1) requires dynamic association as information "is created and combined", because attributes change through "information aggregation issues (i.e., characteristics of individual data elements are different from the combined elements)". Placement aspect here: the general form of the aggregate rule, independent of the clinical standard, and the authority for treating context assembly as an attribute-re-association step. **S1, exempt from the density count and the placement ceiling under CANON C12o**, which names this catalogue. Version field checked per C16h in unit 6 | National standards body | catalogue version 5.2.0 | 2026-10-22 | Ledger row, unit 6 (parsed there directly from the agency's machine-readable distribution); not re-fetched |
| `CASE-qdrant-tenant` **[ledger]** | P2 | C | 7.6 (**4 of 4 — exhausted**) | Vector database multitenancy documentation: with payload-filter partitioning the relevance statistics are computed across all tenants, and a per-tenant inverse-document-frequency search parameter was added in version 1.19.0. Placement aspect here: a relevance score computed over a corpus the requester cannot read is a disclosure that passes recall@k, groundedness and citation correctness alike, because all three read the result set or the context and none reads how the score was computed. Units 5 and 6 used it for enforcement allocated to the caller and for the derived store as an unmodelled copy. **Exhausted at four placements and not to be cited again in this volume**; a later chapter needing the scoring channel must teach it as a design constraint under CANON C12k or find its own evidence | Open-source vector database | current at 2026 | 2026 (living documentation) | Ledger row, units 5 and 6; not re-fetched |

## Handback note

Over the 350-word band to keep every required item, per CANON C9c.

**Counts.** 4,812 words of body prose in six sections of 752–853, plus a 173-word
opening. Twenty-three cases: fifteen P1, four P2, two S1, one F2, one P4. Grades
five A (two `, conflicted`), seven B, nine C, one D, with one row split B for
existence and D for prevalence. Nineteen of twenty-three are dated 2025-01 or
later or current at 2026-12; the four that are not — the zero-shot retrieval
benchmark, the token-level chunking evaluation, the generative-search citation
audit and the clinical standard — are carried as structural with current
instances alongside. Fourteen cases are reused from the ledger, taking fourteen
placements; nine are new, taking ten, of which three were read as primaries at
source. Three artefacts of three kinds — measurement protocol, failure
catalogue, calculation model — none repeating unit 6's; two usable as-is, the
calculation model requiring the organisation's own label lattice first.

**Conflicts.** Four, three of them with the canon rather than the specification.
(1) The specification's evidence-base note says this area is taught "at Grade C
and D"; the chapter carries five Grade A rows, which CANON C15a already records
as an amendment, and I applied the corrected position without re-arguing it.
(2) CANON C12r states that a hallucination leaderboard's judging model "is
itself ranked tenth of 46 entries at 12.52%". The primary, read directly,
supports only the narrower claim used in 7.5: the leaderboard lists a snapshot
of the judge's model family at rank 10 with 12.52%, and does not state that this
is the judging snapshot or whether the judge evaluated itself. The canon entry
should be corrected. (3) CANON C12r in its corrected form gives four advisories
across two engines for the predicate-bypass defect class, while this volume's
unit-5 ledger row carries three advisories on three products including a
scheduled-watch instance that a later chapter could not locate. I used the
corrected form and flagged the ledger row for reconciliation. (4) The ledger
grades the prompt-cache audit B; CANON C12p (corrected) names its peer-reviewed
venue and grades it A, conflicted. I re-graded to A and marked the row, noting
that I did not open the paper.

**Could not support.** No benchmark reporting any of the three metrics per
principal was located; the search covered retrieval benchmark literature,
access-control-aware retrieval preprints, vector-database multitenancy
documentation and two 2026 secure-retrieval reviews, one of which states the gap
itself. That is a gap in the public record, not in the search: the surveys name
it. I did not re-establish C14.1 or C14.5 and cite both. The context-length
figures in 7.2 are quoted from a search-index rendering and were not checked
against the paper's tables, which is a container limit and not a record gap.
CANON C12r describes the groundedness finding as attested by two 2026 preprints;
in my reading it is one preprint, read in full, plus one peer-reviewed Findings
paper I could not open, which is a stronger pair than the canon claims and
differently composed.

**Wrong or unteachable in the unit as specified.** The unit's indicative content
reads as three co-equal metrics plus a caveat. On the evidence, groundedness is
the most defective of the three, and the quantity none of them contains — the
aggregate classification of the assembled context, attested at Grade A by two
unrelated standards bodies — is not a caveat but the unit's strongest content.
The chapter therefore teaches three metrics and a fourth register, and
recommends the specification name the register. Second, the laboratory programme
has no measurement-declaration exercise, which the protocol artefact assumes;
without one, students will report figures the chapter has just taught them to
reject.

**Blocked hosts.** `arxiv.org` and `aclanthology.org`: no DNS answer.
`cs.uwaterloo.ca`: **newly confirmed, no DNS answer** — it serves an author's
copy of a peer-reviewed paper this chapter would otherwise have read as a
primary. `huggingface.co/papers` returned HTTP 404 for identifiers 2510.05381
and 2504.15205, which extends the confirmed-404 list in CANON C16e. The three
successful primary reads were `raw.githubusercontent.com`, `huggingface.co/papers`
for one identifier that does serve, and `pmc.ncbi.nlm.nih.gov` with the bare
identifier form.
