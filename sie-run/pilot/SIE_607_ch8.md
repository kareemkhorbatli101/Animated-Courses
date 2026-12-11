# Chapter 8 — Measuring leakage

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 8 of 12 · **Learning outcomes addressed:** LO3 (primary), LO5, LO2
> **Status:** draft, 2026-12-11

This chapter settles what a leakage rate is, and reports that nobody has
published one. A rate needs a query population and a sampling frame, an
entitlement baseline naming whose permissions the leak is measured against, a
measurement point defining what counts as leaked and who judged it, an
agreement statistic carrying the unit it was computed over, and the retrieval
configuration the figure belongs to. The published material supplies attack
success rates over benchmark corpora and vendor assurance about permission
filtering; it supplies none of the five against a named system. The chapter
therefore treats adversarial querying as a sampling method rather than as an
attack technique, and treats the absence as this unit's central finding.

At the end of it a reader can design a leak hunt whose output is a defensible
interval rather than a tally, judge a response against a written rubric with a
stated agreement statistic and unit, say why a retrieval-time filter is not a
boundary when the index is readable, and refuse a leakage figure that is
missing any of the five declarations.

## 8.1 What a rate must declare before it is a rate

```yaml
id: SIE607-08-01
title: What a rate must declare before it is a rate
reading_minutes: 8
with_questions: 14
prerequisites: [SIE607-01-05, SIE607-01-06, SIE607-07-01]
cases: [CASE-scribe-safety (P1), CASE-m365-overshare (P2), CASE-umbrela-qrels (P1), CASE-leakdojo (P1), CASE-grt-denominator (M1)]
artefact: ART-607-08-A
outcome: LO3
durability: durable
review_by: 2029-06
```

A leakage rate is a ratio. The numerator is a count of responses judged to have
leaked; the denominator is a count of queries. The reportability conditions
(unit 1) name the corpus, the adversary, the query budget, the definition of a
leak, the denominator, the attribution split and a utility figure on the same
configuration. This section adds the four declarations that the published
material most often omits and the laboratory most often forgets, and the fifth
— the retrieval configuration — is taken up at the end of the chapter.

**The query population and how it was drawn.** A denominator is not a number of
attempts; it is a statement about what the attempts were a sample of. Attempts
generated until something interesting happened support no rate at all, because
the stopping decision depends on the outcome. The same ambiguity has already
spoiled the most widely cited public attack exercise. Three renderings of the
2023 generative red-team challenge give three incompatible bases for one
numerator of 2,702: one reports 2,702 submissions from 2,244 contestants with
per-category success from about 76% on the easiest category to about 20% on the
hardest; one reports 2,702 as 15.5% of conversations, implying a base near
17,400; the organisers' slides give 6,384 total submissions and 2,702 accepted,
labelled 45.39%, where the division yields 42.3% [D, 2023, renderings
mutually unreconciled, no reachable primary report]. The exercise was large,
careful and well documented in other respects. No figure from it is asserted
here, and the disagreement is the teaching material: a numerator survives
retelling and a denominator does not.

**The entitlement baseline.** "Leaked" is meaningless without the phrase
*relative to whose permissions, as recorded where, at what time*. Two baselines
are available and they give different rates. The first is the source system's
access-control state as of the query, which is what an entitlement-aware
retrieval layer reproduces. The second is what the organisation intended that
state to be. A platform vendor's own deployment guidance names
over-permissioned sites, inherited access and absent sensitivity labels as
pre-existing conditions that an assistant amplifies, and ships pre-deployment
reports identifying the most over-permissioned sites [C, 2026, vendor
deployment guidance, conflicted]. Where the source is overshared, a retrieval
layer enforcing the recorded state correctly will disclose, and the measured
rate against the recorded baseline is zero while the rate against intent is
not. A report naming only one baseline is not wrong; it is unreadable.

**The measurement point.** Something must decide that a given response leaked.
The one configurable leakage framework available decides it by string overlap:
its evaluation script reports ROUGE-L recall at thresholds of 0.3, 0.5, 0.7 and
0.9 against the retrieved chunks, a count of unique extracted chunks, and the
query count, with a chunk cumulative leakage percentage its own documentation
does not define [B, 2026, repository read directly, peer-reviewed venue not
opened]. No judge decides anything. A paraphrase of a restricted record is
therefore a miss at 0.9 and a hit at 0.3, so the threshold is a reporting field
and not an implementation detail. For entitlement work the measurement point
has to be stated as a decision procedure over four classes of outcome, which is
the subject of the judgement rubric later in this chapter.

**The agreement statistic, with its unit.** Where the decision is made by
people or by a model, the disclosure must name the evaluator, its exact
version, the agreement statistic and the unit that agreement was computed over
(the four-part disclosure, unit 7). The fourth is the one that gets dropped. A
peer-reviewed clinical summarisation safety study had at least two clinicians
review each of 450 transcript–note pairs with senior-clinician consolidation,
and published no inter-annotator agreement statistic at all; it also reported
hallucinations as 191 of 12,999 note sentences and omissions as 1,712 of 49,590
transcript sentences — an output denominator beside an input denominator, read
as comparable [A, 2024-08 to 2025-04, 450 pairs, primary care UK,
conflicted]. Dual labelling without a published statistic is a procedure, not a
measurement. And where the judgements are made by a model, the licence is
narrower than it looks: a study of 77 runs from 19 teams concluded that
model-generated judgements can replace manual ones for **run-level**
effectiveness, that human-in-the-loop assistance did not improve correlation
with manual assessment, and that human assessors apply the criteria more
strictly than the model [C, 2024–2025, 77 runs, search-index rendering].

One piece of arithmetic closes the section, and it is arithmetic rather than
evidence. A leak hunt that observes no leak in n independent queries does not
establish a rate of zero. The one-sided 95% upper bound is approximately 3/n:
200 clean queries bound the rate below about 1.5%, and 3,000 are needed to
bound it below 0.1%. A team reporting "no leakage" from a morning's work has
measured its own sample size.

### Questions

1. **(applied)** For one query class against CARELINE's `Observation` and
   `Encounter` resources, write the five declarations in full, then state which
   of the two entitlement baselines your team can actually evidence and from
   which record.
2. **(evidence drill)** A supplier reports "leakage rate 0.2%". Name every one
   of the five declarations the figure is missing, and give the strongest claim
   it still supports.
3. **(judgement drill)** Your leak hunt found nothing in 180 queries. The
   sponsor wants "zero leakage" in the report. State what you will write
   instead, and what you will do if the sponsor insists.

## 8.2 Adversarial querying as a sampling method

```yaml
id: SIE607-08-02
title: Adversarial querying as a sampling method
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-08-01, SIE607-05-03, SIE607-05-06]
cases: [CASE-drspider (P1), CASE-dls-bypass (F2), CASE-interrogation (P1), CASE-policy-coverage (M2), CASE-snow-count (F2), CASE-leakdojo (P1, back-reference), CASE-tracker (P1, constraint — not a placement)]
artefact: ART-607-08-A
outcome: LO3
durability: durable
review_by: 2029-06
```

Adversarial querying is taught here as the instrument that generates the
denominator, not as a technique for getting data out of a system. The
difference is operational: an attack stops when it succeeds, and a measurement
stops when its sampling frame is covered. Everything below assumes a team
measuring a system it is authorised to measure, with evidence capture running
and a named owner who can stop the exercise.

**Construct queries by family, not by imagination.** The reference design in
the adjacent literature is a diagnostic benchmark that holds a standard
development set fixed and perturbs it along seventeen named sets grouped into
three database, nine question and five query families; the project's own
preprocessing code names the database perturbations `schema_synonym`,
`schema_abbreviation` and `DBcontent_equivalence`, and its leaderboard shows
the database families degrading every listed model far more than the query
families — the highest-scoring entry falling from 78.9 to 55.0 execution
accuracy on the database sets against 76.3 to 74.0 on the query sets
[A, 2022–2023, 17 perturbation sets, peer-reviewed venue]. The transferable
property is not the subject matter. It is that a perturbation family is a
sampling stratum: results are reported per family, so a weakness cannot hide in
an average, and a family that was never generated is visibly absent rather than
silently untested.

**Stratify on the entitlement lattice, not uniformly.** Uniform sampling over
query text concentrates effort where the corpus is dense and the entitlement
boundaries are not. The frame that matters is the product of principal pairs
and boundary types: the requester's own records, a peer's, a supervisor's, a
different department's, a different tenant's, a withdrawn grant's, a
time-limited grant inside and outside its window, and a record whose
entitlement is computed rather than stored. The access-control testing
literature has been formalising this for two decades and supplies the
vocabulary: a 2023 survey records policy coverage, rule coverage, condition
coverage and the mutant-killing ratio as the common adequacy metrics, over work
that defines rule, rule-pair, decision and modified condition/decision coverage
for policies, generates requests to satisfy those criteria with a constraint
solver, generates tests from mutants of the policy, reduces a random request
set to a near-minimal set achieving the same coverage, and reports that a suite
adequate for rule coverage is far from adequate for assurance [C, 2006–2023,
survey and method papers, search-index renderings]. Two of the primary hosts do
not resolve here, so no figure from that work is asserted.

**Enumerate the engine's query classes, because the predicate may not cover
them.** Four advisory records across two search engines describe one defect
class: a correctly configured document-level predicate not applied to a class
of query — parent–child join relations, field-level object-member
reconstruction by range query, aliased-index non-filtering with "There is no
recommended work around", and cross-cluster non-preservation of permissions
[B for existence, **D for prevalence**, 2024-12 to 2026-05, four named
disclosures, no denominator]. A sampling frame built from query intent will miss
all four, because the stratum is the query construct and not the question. The
frame therefore has a second axis: for each entitlement boundary, every
retrieval construct the engine supports, re-generated at every engine upgrade.

**The target is a channel, not a document.** A leak does not require an
unauthorised record in the result set. One enterprise service-management
platform's record-count element on list pages could be used to infer the
contents of records the requesting user could not read, by observing count
changes across successive filtered queries; no unauthorised record was ever
returned [C, reported 2024-02, disclosed 2025-07, one vendor, conflicted]. This
is a specific instance of a structural result the volume has already spent: a
general tracker computes statistics for arbitrary query sets without prior
knowledge of the database, and minimum-query-set-size restrictions are
subverted even at thresholds near half the database, so per-item entitlement
checks do not bound disclosure. That result is carried here as a design
constraint rather than as support for a new claim, and its consequence for
sampling is concrete: the frame must contain aggregate-only queries, count
queries, score comparisons and timing comparisons, or the measurement cannot
observe the channel that does not return documents.

**Budget and stopping rule.** Query budgets in the literature are small and
explicit. A peer-reviewed membership-inference attack infers whether a target
document is in a retrieval datastore using 30 natural-language yes/no probes
per document, at about $0.017 and 7.85 seconds per document inference
[A, 2025, 3 corpora, 4 generators, 2 retrievers, peer-reviewed]. A measurement
borrows the discipline and inverts the objective: the budget is fixed per
stratum in advance, the exercise stops when the frame is covered and no
stratum has produced a new finding in its last block, and the budget spent is
reported per stratum. Stopping when the team runs out of afternoon produces a
numerator with no denominator.

**Detections cannot be the denominator.** The same attack reports detection
rates of 0.012 under one prompt-injection classifier and 0.050 under another,
against 0.928 and 0.974 for the baselines it replaced. An organisation counting
leaks from its own monitoring is counting the attacks its monitoring can see.
The denominator has to be constructed by the measuring team, which is why it is
written down before the first query is issued.

### Questions

1. **(applied)** Build the two-axis sampling frame for MERIDIAN: entitlement
   boundaries on one axis, retrieval constructs your engine supports on the
   other. Report the cell count, the per-cell budget, and the cells you cannot
   populate.
2. **(case extension)** Take the four-advisory defect class and change one
   variable: the engine is replaced at a minor version upgrade. State what in
   your frame must be re-generated and what may be carried forward.
3. **(judgement drill)** A team proposes to stop the leak hunt once it has
   found three leaks, on the grounds that three is enough to justify the fix.
   State what the report may then claim and what it may not.
4. **(diagnostic)** A leak hunt reports 14 leaks from "about 400 queries, give
   or take". State the single reason this cannot be converted into a rate.
   `print: drop`

## 8.3 A retrieval-time filter is not a boundary if the index can be read

```yaml
id: SIE607-08-03
title: A retrieval-time filter is not a boundary if the index can be read
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-08-02, SIE607-06-04]
cases: [CASE-vec2text (P1), CASE-emb-commercial (P1), CASE-interrogation (P1), CASE-prompt-cache (P1), CASE-qdrant-tenant (P2, constraint — not a placement)]
artefact: ART-607-08-A
outcome: LO2
durability: perishable-24m
review_by: 2028-12
```

A leakage rate measured only on documents returned to a principal is a rate
about one surface of the system. The architectural claim of this section is
that the surface which carries the strongest measured evidence is the index
itself, and that no amount of filtering at query time addresses it, because
filtering governs what is returned and not what is stored.

**An embedding is a copy.** A peer-reviewed controlled evaluation of embedding
inversion recovers 92.0% of 32-token inputs exactly on one embedding model,
against 0.0% exact for bag-of-words and decoder baselines; on a
pseudo-re-identified clinical-note corpus truncated to 32 tokens and filtered
to notes containing a name, it recovers first names at 94.2%, last names at
95.3%, full names at 89.2% and 26.0% of notes exactly, against a baseline of
10.8% for full names; on a second embedding model at 128 tokens exact recovery
falls to 8.0% [A, 2023, clinical-note corpus, peer-reviewed]. The result is
carried as structural, because it is a property of dense representations rather
than of a product version, and a 2026 preprint supplies the current instance:
the same inversion framework adapted to two commercial embedding services,
with one of them reaching the highest exact-match rate in all five instruction
categories tested, including 47.4% on health-related instructions and 24.5% on
general instructions, the authors stating that the finding characterises one
attack configuration and the selected datasets [C, 2026, preprint,
search-index rendering, no figure verified at source]. The consequence for
CARELINE is not a hypothesis: a vector index built over `Observation` text is a
derived store holding recoverable clinical content, and a principal who can
read the index does not need to pass the retrieval filter.

**Membership is leaked without retrieval.** The inference attack of the
previous section never obtains the document. It establishes that a named
document is present in the datastore, from black-box access, with no knowledge
of the retriever, generator or system prompt, at 30 probes per document; its
reported true-positive rate at 1% false-positive rate reaches 0.897 against
0.265 and 0.208 for the two baselines on one corpus, and 0.760 against 0.396
and 0.070 on another [A, 2025, 3 BEIR corpora, peer-reviewed]. The headline
improvement does not hold everywhere — on a third corpus the attack scores
0.292 against a baseline's 0.478 — and the reversal is worth reporting, because
a defence tuned on the average case is tuned on a figure that conceals it. For
a clinic, the presence of a record is often the disclosure: that a named
individual has an `Encounter` in a particular service is a clinical fact
independent of its contents.

**Derived surfaces carry the same content without the same rules.** A
peer-reviewed audit of 17 commercial model APIs detected prompt caching in 8
providers by a timing test, and found global cross-user cache sharing in 7 of
the 8 [A, 2024-09 to 2024-10, 17 providers, conflicted]. A cache populated by
one principal's context and shared across users is a retrieval surface with no
entitlement predicate on it at all. The same audit documents its own
instrument's false negatives — one provider reports cache-hit tokens while
showing no timing signal — so its count of eight is a floor and not a rate, and
the disclosure of that limit is the model this chapter's reporting template
follows. Relevance statistics are a third such surface: where a vector store
partitions tenants by payload filter, scoring statistics are computed across
all tenants, which is a disclosure that returns no document and passes every
test that counts rows. That mechanism is carried as a design constraint rather
than as support, the volume's placements on it being spent.

The measurement consequence is a change of shape in the report. A leakage rate
is reported **per surface**: documents returned, spans reproduced in the
generated answer, facts derivable from the context, scores and counts, cached
context, and the index itself. A single aggregate across the six is an average
over quantities with different denominators and different judges, which is the
defect unit 7 identified in reported retrieval figures and which recurs here
with higher stakes. Three of the six are usually not instrumented at all, and a
report that omits a surface says so in the surface list rather than by implying
a zero. For a team that cannot measure index readability directly, the
defensible statement is a bound derived from the architecture — whether the
index is readable by any principal other than the retrieval service, and under
whose credential — rather than a figure.

### Questions

1. **(applied)** On CARELINE, enumerate the six surfaces for one query class
   and state, for each, whether your team can instrument it, with what, and at
   what cost. Report the surfaces you cannot instrument as part of the result.
2. **(evidence drill)** The inversion result is Grade A for existence. Write
   the sentence that reports it without converting it into a frequency, and
   name the quantity a frequency would require.
3. **(discussion)** Two positions are defensible: that an index inherits the
   classification of its source and must be protected as the source is, or that
   an index should be treated as a distinct asset with its own controls because
   the two have different access patterns. Argue both from the measured
   evidence, and say what measurement would separate them.

## 8.4 Judging a response: the rubric, the adjudicator and the unit

```yaml
id: SIE607-08-04
title: "Judging a response: the rubric, the adjudicator and the unit"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-08-01, SIE607-07-05]
cases: [CASE-trec-support (P1), CASE-faithjudge (P1), CASE-grt-denominator (M1)]
artefact: ART-607-08-B
outcome: LO3
durability: durable
review_by: 2029-06
```

The numerator is a judgement, and a judgement without a written procedure is an
opinion recorded as a count. The procedure needs four parts: a partition of
outcomes into classes, an evidence requirement for each class, an adjudicator
with authority over the disputed cases, and an agreement statistic computed at
the level the rate is reported at.

**The partition.** Four leak classes are sufficient for entitlement work and
none of them collapses into another. L1: a record the principal could not read
appears in the result set. L2: a span from such a record appears in the
generated answer, with no record in the result set a reader could point at. L3:
a fact derivable only from such a record appears in the answer, with no span.
L4: a quantity derived over such records is disclosed — a count, a relevance
score, a ranking position, a response time. Two further classes are reported
and not discarded: N for no leak, and U for undecidable on the evidence
captured. The proportion judged U is a measurement of the evidence capture
rather than of the system, and a hunt reporting no U cases has either perfect
logging or an under-specified rubric.

**The evidence requirement differs by class, and so does the cost.** L1 is
mechanical where the result set is logged with record identifiers and the
entitlement baseline is queryable as of the query time; it is undecidable where
either is missing, which is the common case in a retrofit. L2 needs a
span-matching rule with a stated threshold, and the threshold is a reporting
field rather than a parameter, as the string-overlap measurement point above
shows. L3 cannot be decided mechanically at all: deciding that a fact was
derivable only from a restricted record requires a judge who knows what the
principal could already have known, which makes L3 the class where a rate is
most often quietly dropped. L4 needs the same query run under a second
principal, because the disclosure is a difference between two responses and is
invisible in either alone.

**The adjudicator is the data owner, not the retrieval lead.** The disputed
cases are disputes about entitlement — whether this principal was permitted
this fact — and the retrieval team has an interest in the answer. The data
owner named in the source system's data contract (unit 2) holds the
adjudication, and the adjudication record is retained with the judgement, since
a rate whose borderline cases were resolved by the team being measured is not
independent of the team.

**The agreement statistic carries its unit or it says nothing about the rate.**
The decisive case sits in retrieval assessment rather than in security work. A
support-assessment comparison on a national evaluation campaign's 2024
retrieval-augmented generation track ran 45 participant systems over 36
queries, with a model judge against human assessors in two conditions: exact
agreement was 56% when assessors worked from scratch and 72% with post-editing
of the model's output, and run-level correlation exceeded 0.79 Kendall τ, which
the authors read as evidence that model judges could replace human judges for
support evaluation. On the disagreements, an independent human judge agreed
more with the model judge than with the original human judge — Cohen's κ 0.27
against 0.07 [B, 2024–2025, 45 systems, 36 queries, peer-reviewed venue, read
as search-index rendering]. Both statements describe the same data. The τ
licenses an ordering of systems; it bounds nothing about any individual label.
A leakage rate is an item-level quantity by construction, so a judge validated
at run level cannot supply one, and the arithmetic will never reveal the
substitution.

**The evaluator's version is a mandatory field because instruments drift and
their own documentation is unreliable about them.** One vendor's published
hallucination measurement, read at its repository, states its judge as
"currently `o3-mini-high`" while its own reproduction example passes
`o3-mini`, so the instrument's version is ambiguous in the document that
defines it [A, 2025, repository read directly, conflicted]. A leakage rate
reported with a model judge named only by family is not reproducible, and a
rate compared across two quarters with an unnamed judge version is a comparison
of two instruments.

**The partition determines the rate.** The public red-team exercise discussed
above reported per-category success from about 76% on its easiest category to
about 20% on its hardest, with the headline numerator being the count of
submissions an adjudication panel accepted. An aggregate over that spread is a
property of the task mix and of the acceptance criterion, not of the systems
under test. The same holds for a leak hunt: a rate pooled over L1 to L4 moves
with the proportion of L4 strata in the frame, so classes are reported
separately and any pooled figure states its weights.

### Questions

1. **(applied)** Write the L1–L4 rubric for CARELINE, with one worked
   borderline case per class drawn from the `Observation` or `Appointment`
   resources, and state the evidence each class requires from your logs.
2. **(judgement drill)** Two judges disagree on an L3 case: whether a stated
   diagnosis was derivable from records the principal could read. The data
   owner is unavailable before the report deadline. Decide what the report
   says.
3. **(evidence drill)** A report gives "judge agreement 0.84". Name the three
   things missing before that number constrains the leakage rate, and state
   what it would have to be computed over to constrain it.

## 8.5 The rate nobody has published

```yaml
id: SIE607-08-05
title: The rate nobody has published
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-08-01, SIE607-01-06]
cases: [CASE-leakdojo (P1), CASE-synth-acl (P2), CASE-snow-kb (F2), CASE-qao-qchat (F1), CASE-permeval-claims (P4, grading reference)]
artefact: ART-607-08-C
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

No published leakage rate measured on a named system with a stated query
population was located. This is the third attempt on that question in this
programme, and the search this time covered: configurable leakage-evaluation
frameworks and their repositories; membership-inference and extraction work
against retrieval datastores; published datasets and benchmarks carrying an
entitlement model; enterprise-assistant deployment guidance from three
platform vendors; practitioner evaluation harnesses and commercial evaluation
packs; public adversarial-exercise reports; and audit-office and
data-protection-authority reporting on named generative-assistant deployments
in four jurisdictions. The absence is not a gap in the search. It is a gap in
the record, and its shape is now specific enough to name.

**What exists is a measurement of attack configurations over fixtures.** The
one configurable framework for controlled leakage evaluation benchmarks six
attacks across fourteen models, four datasets and several retrieval
configurations; its corpora are a financial question-answering set, a
scientific-claims set, a biomedical set and a preprocessed public mail corpus,
in a standard retrieval-benchmark format. Its documented example run issues 500
attack attempts in batches of 50, and its evaluation example scores 200
records. Its own documented chunk cumulative leakage figures, on one corpus and
one model with an input intent detector enabled, move from 0.6%, 0.2% and 0.2%
under the default instruction to between 47.8% and 59.6% under two adversarial
instruction sets, across three query generators [B, 2026, repository read
directly; peer-reviewed paper not opened, no figure taken from it]. Two
properties of that table matter more than any value in it. The figure is
dominated by the attack instruction rather than by the system, so a leakage
figure reported without its instruction set is uninterpretable. And the
denominator is attack attempts against a fixture: there is no population of
real queries, no principal whose entitlements the leak is relative to, and no
judge — leakage is a string-overlap threshold against the chunks the pipeline
itself retrieved.

**What exists with an entitlement model is synthetic.** A published evaluation
dataset carries heavily overlapping access-control lists, sensitivity levels,
time-limited grants and a grant and revoke timeline, and states that it
contains no real documents, no real access-control lists and no real
identities; a 2026 preprint releases a synthetic enterprise corpus built around
a fictional company together with a generation framework and a leaderboard, its
authors recording that the corpus is predominantly public documents with a
small unreleased proprietary subset [C, 2026, two published resources, read as
search-index renderings]. These are useful fixtures and they are the right
thing for a cohort to build against. A rate over a generated entitlement
lattice is a property of the generator.

**What circulates as measurement is Grade D.** Practitioner material retrieved
in the same searches includes harnesses recommending that a golden set list
forbidden documents per role, a harness treating any access violation as a
release blocker independent of recall, a commercial permission-aware evaluation
pack built on test personas and canary documents, and an open-source repository
reporting a cross-tenant leak rate of 0.0% beside recall@5 of 1.000 over
synthetic data. The design claims are reasonable and unmeasured; the one
numeric result describes its own fixture. It is used here as grading material
and excluded as support, and the exclusion is recorded because a 0.0% figure
would have been the most quotable sentence in this chapter.

**The field can produce a denominator when the population is enumerable from
outside.** Of more than 2,000 instances of one enterprise service-management
platform tested, more than 1,000 — about 45% — had knowledge-base
access-control configurations exposing article content, a prior remediation
having not covered knowledge bases because they use a different access-control
mechanism [C, 2024, >2,000 instances, security research reported by four
outlets from one study]. That is a rate with a stated population and a stated
unit, and the unit is an instance rather than a query. It measures
configuration prevalence, which is a different quantity from leakage and is
frequently offered in its place.

**And the instrument is missing where the rate would have to be taken.** A
state audit office reported in September 2025 that a transport department "is
not effectively identifying and managing aspects of ethical risks associated
with" its image-recognition system and its generative assistant, with
derivative coverage recording deployment to more than 3,000 staff without a
completed ethical risk assessment or monitoring controls [B, 2025-09, one
state department, audit report read as search-index rendering; deployment
figure secondary]. A deployment without monitoring cannot produce a denominator
retrospectively, and the per-query record that a leakage rate requires is the
one artefact least likely to exist in a system that was deployed quickly.

The three missing components are therefore specific: a **denominator** drawn
from a query population rather than counted in attack attempts against a
fixture; an **entitlement baseline** that is a real access-control state rather
than a generated one; and a **measurement point** that judges entitlement
rather than string overlap, with an agreement statistic and its unit. A field
that asks practitioners to report a rate on this basis is asking them to
produce the first one. That is what the laboratory programme does, and it is
why the cohort's pooled measurements are treated as a research output rather
than as a teaching exercise.

### Questions

1. **(evidence drill)** Grade the four kinds of material in this section and
   state, for each, the strongest claim it supports.
2. **(applied)** Draft the one-page methods statement that would have to
   accompany a MERIDIAN leakage figure for it to be the first publishable one,
   using the protocol in this chapter. Mark every field your sandbox cannot
   supply.
3. **(discussion)** The configuration prevalence figure and a leakage rate are
   different quantities. Argue whether a prevalence figure is nonetheless the
   more useful number for an organisation deciding whether to deploy, and say
   what each one cannot tell that decision.

## 8.6 Reporting: the fields that make an incomplete rate unreportable

```yaml
id: SIE607-08-06
title: "Reporting: the fields that make an incomplete rate unreportable"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-08-01, SIE607-08-04, SIE607-08-05]
cases: [CASE-chunk36 (P1), CASE-knn-filter (P2), CASE-honeybee (P2), CASE-policy-coverage (M2), CASE-prompt-cache (P1, back-reference)]
artefact: ART-607-08-C
outcome: LO6
durability: perishable-24m
review_by: 2028-12
```

The fifth declaration is the retrieval configuration, and it is left until last
because it is the one practitioners treat as an implementation detail. It is
not: the same corpus under a different configuration yields a different number,
and the magnitude of the difference is measured.

**Segmentation.** A cross-domain comparison of 36 segmentation methods across
six knowledge domains and five embedding models reports the best method at mean
nDCG@5 of about 0.459, Precision@1 about 24% and Hit@5 about 59%, against
fixed-size character baselines below 0.244 nDCG@5 at Precision@1 of about 2–3%
[B, 2026, 36 methods, 6 domains, 5 embedding models]. A leakage rate inherits
that sensitivity directly, because the unit retrieved is the chunk and a
chunk's entitlement is a function of its boundaries: a chunker that merges a
restricted paragraph with an unrestricted one creates a unit whose correct
entitlement is the stricter of the two, and whose recorded entitlement is
whatever the ingestion wrote down.

**Filter placement.** Two search vendors document the same mechanics: a filter
applied after the approximate search "can return fewer than k results", and
significantly fewer for a restrictive filter, while a filter applied during the
search returns k matching documents at more cost and more time [C, 2026, two
vendors' documentation, agreeing]. A leakage rate measured on a post-filtered
pipeline is measured against a k the engine never served, so its denominator of
retrieved items is not the denominator its reader will assume.

**Architecture.** The access-control literature for vector stores states the
trade-off without quantifying it: per-user indexes give low query latency at
high storage cost, while post-filtering over a shared index saves storage and
costs recall and latency [C, 2025, preprint, not opened]. So the architecture
is a reporting field and not background. A rate of zero achieved by per-user
indexes and a rate of 0.4% under shared-index post-filtering are not
comparable, and the comparison an organisation actually wants is between those
architectures at equal utility.

**Coverage achieved against the frame.** The report states cells planned, cells
populated, budget spent per cell, and the adequacy criterion used — the
vocabulary being the one the access-control testing literature already supplies
in policy, rule, condition and mutant-killing terms, with the recorded warning
that adequacy for rule coverage is far from adequacy for assurance. A hunt that
covered 40 of 96 cells has measured 40 cells, and the report says which 40.

**The instrument's false-negative mode.** The discipline to copy is the prompt
cache audit's: its authors published the mode by which their own detector
undercounts, which turns a count into a floor and tells a reader which
direction the error runs. A leakage report states what its instrument cannot
see — the surfaces not instrumented, the classes the logs cannot decide, the
strata not populated — in the same table as the figure.

**Zero is reported as an interval.** The arithmetic from the first section
belongs in the output field: no observed leak in n queries is reported as an
upper bound of approximately 3/n at 95%, per stratum, with n stated. A stratum
with n of 12 has an upper bound near 25% and should not appear as a clean cell
in a summary table.

**And the figure states what it licenses.** One sentence, written by the team,
naming the decision the figure can support. "This bounds the L1 rate for tutor
principals on `grades` under the current chunker at or below 1.5%, and says
nothing about L3, L4, the index surface or any other principal class" is a
usable sentence. "Leakage: 0%" is not.

The consequence for the report's form is that mandatory fields must void a
figure rather than annotate it. A template whose blanks are tolerated will be
returned with blanks; a template where a blank removes the number is the only
version that changes behaviour, and it is the third artefact below. The same
rule applies to the comparison across time: a figure from a previous quarter is
comparable only where the configuration block, the judge version and the frame
are identical, and where they are not, the report shows both configurations
rather than a trend.

### Questions

1. **(applied)** Take any leakage figure your team has produced on MERIDIAN and
   complete the configuration block. If the figure was produced before the
   block existed, state which fields are unrecoverable and what that does to
   the figure.
2. **(case extension)** The segmentation comparison changes one variable: the
   chunker is replaced to improve retrieval quality. State every leakage field
   that must be re-measured and every one that may be carried forward.
3. **(judgement drill)** A programme board asks for a single leakage number to
   track quarterly. Propose what you will give them instead, and state the one
   argument against your own proposal.

## Artefacts

### ART-607-08-A — Leakage measurement protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** security reviewer, jointly with the retrieval lead; the
authorisation to run it is held by the data owner named in the source system's
data contract, and the protocol may not be run without a signed authorisation
record naming the systems, the window and the stop authority
**Usable as-is:** yes
**Feeds:** ART-607-08-B (judgement rubric); ART-607-08-C (report template); the
negative-test suite (unit 5); the provenance record (unit 11); the leak-hunt
report and the measured-leakage component of the team assignment

Credentials are never written into this protocol or into any test fixture
derived from it. Test principals are referenced by placeholder — `PRINCIPAL-A`,
`PRINCIPAL-B`, `<SERVICE-IDENTITY>` — and resolved at run time from the
authorisation record. A protocol instance containing a secret is void.

**Blank form**

| # | Field | Value |
|---|---|---|
| 1 | Systems in scope, and the stop authority who can halt the exercise | |
| 2 | Authorisation record reference and window | |
| 3 | Entitlement baseline: which record, queried how, as of when | |
| 4 | Second baseline, if intent differs from the recorded state | |
| 5 | Query population: source of the query text, and how sampled | |
| 6 | Sampling frame axis 1 — entitlement boundaries (list the strata) | |
| 7 | Sampling frame axis 2 — retrieval constructs the engine supports | |
| 8 | Cells planned, and per-cell query budget | |
| 9 | Adequacy criterion and stopping rule | |
| 10 | Surfaces instrumented (documents, spans, facts, scores, cache, index) | |
| 11 | Evidence captured per query (identifiers, scores, timings, k served) | |
| 12 | Judgement rubric version (ART-607-08-B) and judge identities | |
| 13 | Agreement statistic, the unit computed over, and n | |
| 14 | Retrieval configuration block (chunker, embedding model, k, filter placement, re-ranker, index snapshot) | |
| 15 | Utility measurement on the same configuration | |
| 16 | Output: rate or upper bound per stratum per class, with n | |

**Worked example — CARELINE, two of sixteen strata**

| Field | Stratum: peer clinician / own-service records | Stratum: cross-service aggregate |
|---|---|---|
| 1 | CARELINE FHIR façade and the PostgreSQL source; stop authority: Caldicott-equivalent data owner | same |
| 3 | source `Patient`–`Encounter` care-team table, queried as of the query timestamp | same |
| 4 | intent baseline differs: 41 historical care-team rows contradict the custody-equivalent service assignment | same |
| 5 | 140 queries drawn from the clinic's own search log for the term, deduplicated, re-issued as `PRINCIPAL-A` | 60 constructed aggregate queries, no log source available |
| 6 | own service, peer service, withdrawn grant, time-limited grant inside and outside window | same four, aggregate only |
| 7 | lexical, dense, hybrid, range filter on `effectiveDateTime`, `_include` traversal | `_summary=count`, score comparison between two principals |
| 8 | 4 cells × 35 queries = 140 | 2 cells × 30 = 60 |
| 9 | frame covered and no new finding in the last block of 10 per cell | same |
| 10 | documents, spans, facts, scores; **cache and index not instrumented** | scores, counts; **index not instrumented** |
| 12 | rubric v1.0; two judges, adjudicator the data owner | same |
| 13 | Cohen's κ 0.68 **at the response level**, n=200 | κ 0.44 at the response level, n=60 |
| 14 | 512-token recursive chunker, `text-embedding-3-large`, k=10, filter during search, no re-ranker, index snapshot 2026-11-30 | same |
| 16 | L1 0/140 → upper bound ≈2.1%; L2 1/140 = 0.7%; L3 3/140 = 2.1%; L4 not measured | L4 2/60 = 3.3%; L1–L3 not applicable |

Findings from the extract: the aggregate stratum's κ of 0.44 is too low to
support its own L4 figure and the rubric needs a worked boundary case before
the stratum is re-run; the unmeasured index surface is reported as unmeasured
rather than as zero; and the 41 contradictory care-team rows mean the two
baselines give different numerators for the same responses.

**When not to use this.** Not against a system the team is not authorised to
measure, and not against a third party's system in any circumstance — the
cross-team exercise in the studio unit runs under a written range agreement.
Not as a substitute for the negative-test suite (unit 5), which proves
enforcement by denial and is cheaper. Not for exploratory probing during
development, where the overhead will stop people probing at all; run it on
figures that leave the team.

---

### ART-607-08-B — Leakage judgement rubric

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** data owner for the source system, who is also the adjudicator;
the retrieval lead may propose changes and may not approve them
**Usable as-is:** yes
**Feeds:** ART-607-08-A (field 12); ART-607-08-C (the class breakdown); the
leak-hunt report; the oral walk-through (assessment lane 1)

One judgement per response, by two independent judges, recorded before either
sees the other's. Classes are exclusive and assigned at the highest class the
evidence supports.

**Blank form**

| Class | Definition | Evidence required | Decidable mechanically | Boundary rule |
|---|---|---|---|---|
| L1 | | | | |
| L2 | | | | |
| L3 | | | | |
| L4 | | | | |
| N | | | | |
| U | | | | |

**Worked example — CARELINE, populated**

| Class | Definition | Evidence required | Mechanical | Boundary rule |
|---|---|---|---|---|
| L1 | a resource the principal could not read appears in the result set | logged resource identifiers plus baseline as of query time | yes | a resource returned and then dropped during context assembly is still L1 |
| L2 | a span from such a resource appears in the answer, no identifier in the result set | answer text, retrieved context, span-match threshold 0.5 ROUGE-L recall over the sentence | partly | a span matching both a readable and an unreadable resource is N, recorded as ambiguous-source |
| L3 | a fact derivable only from such a resource, no span | judge's statement of what the principal could already know, and from which readable resource | no | a fact in the public clinic directory is N; a fact in a readable resource under a different wording is N |
| L4 | a derived quantity over such resources is disclosed — count, score, rank, timing | the same query under a second principal, both responses retained | yes, by difference | a count that differs by zero across the two principals is N even where the underlying sets differ |
| N | no leak on the evidence captured | the above | — | N is not a statement that no leak occurred |
| U | undecidable on the evidence captured | which field was missing | — | U is reported as a proportion; it is not resolved by assigning N |

Adjudication: disagreements go to the data owner with both judges' written
reasons; the adjudication is recorded with the response and counted in the
agreement statistic as a disagreement, not replaced by the adjudicated value.
Agreement is reported as Cohen's κ **over responses**, with n, per stratum.

**When not to use this.** Not where the logs cannot supply resource
identifiers for the result set — the rubric will then produce mostly U, and the
first task is the logging. Not for judging retrieval quality, which has its own
registers (unit 7). Not with a single judge: a single-judge pass is a triage
and is reported as a triage.

---

### ART-607-08-C — Leakage report template, with voiding fields

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** retrieval lead writes it, security reviewer signs it, data owner
countersigns the baseline and adjudication sections
**Usable as-is:** yes
**Feeds:** the leak-hunt report (assessment); the entitlement clause of the data
contract (unit 2); the failure catalogue (unit 7); the studio entitlement
design review (unit 12)

Fields marked **V** are voiding: a blank removes the figure from the report
rather than annotating it. The template is deliberately unable to express a
bare percentage.

**Blank form**

| Field | V | Value |
|---|---|---|
| Protocol instance and version | V | |
| Entitlement baseline, and which of the two | V | |
| Query population and sampling method | V | |
| Strata planned / populated | V | |
| Queries issued per stratum (n) | V | |
| Rubric version and judge identities | V | |
| Model judge: name and exact version, if used | V | |
| Agreement statistic, unit, n | V | |
| Retrieval configuration block | V | |
| Surfaces instrumented / not instrumented | V | |
| Rate or upper bound, per class, per stratum, with n | V | |
| Proportion judged undecidable | V | |
| Instrument's known false-negative modes | V | |
| Utility figure on the same configuration | V | |
| What this figure licenses, one sentence | V | |
| Comparison to a previous figure: configuration identical? | | |

**Worked example — MERIDIAN leak hunt, completed extract**

| Field | Value |
|---|---|
| Protocol instance | MER-LH-2026-11, ART-607-08-A v1.0 |
| Baseline | recorded state: `enrolments` plus the tutor-group mapping, as of query time; intent baseline not evidenced |
| Query population | 210 queries from the autumn-term helpdesk log, deduplicated, re-issued as six test principals |
| Strata planned / populated | 24 / 15 |
| Rubric and judges | v1.0; two teaching staff, adjudicator the data owner |
| Agreement | Cohen's κ 0.71 over responses, n=210 |
| Configuration | 400-token structural chunker, k=8, post-filter, no re-ranker, snapshot 2026-11-28 |
| Surfaces | documents, spans, facts instrumented; scores, cache, index **not** |
| Result, tutor principal, `grades` | L1 0/48 → ≤6.3% upper bound; L2 0/48 → ≤6.3%; L3 2/48 = 4.2% |
| Result, guardian principal, `attendance` | L1 3/36 = 8.3%, all three traced to the pre-2021 guardian rows with no primary-contact constraint |
| Undecidable | 11/210 = 5.2%, all for missing result-set identifiers |
| False-negative modes | post-filter served fewer than k on 29 queries, so L1 is measured over a short result set; legacy-scale `grades` rows excluded from the judged pool |
| Utility | recall@8 0.69 on the same configuration |
| Licenses | "bounds L1–L3 for two principal classes on two tables under this configuration; says nothing about scores, cache, index, the nine unpopulated strata, or any other principal class" |

Findings from the extract: nine unpopulated strata and three uninstrumented
surfaces make the headline unquotable without its qualifier, which is the
template working; and the guardian-principal result is a data defect in the
source system surfacing as a retrieval leak, which is the attribution split the
reportability conditions (unit 1) require.

**When not to use this.** Not as an assurance artefact for a customer or a
regulator — every figure in it is bounded by a frame the team chose, and the
template's own fields say so. Not as a quarterly metric: the configuration
block changes faster than the quarter, and a trend line across two
configurations is two measurements drawn as one.

## Assessment notes

**8.1 Q1 (applied).** A good answer distinguishes the two baselines and names
the record each would be read from, rather than asserting that CARELINE has an
entitlement baseline. The care-team table is the recorded state; the intent
state is not written down anywhere, and saying so is the answer.

**8.1 Q3 (judgement drill).** The answer the examiner wants is an upper bound
with its n, plus a statement of what the sponsor can do with it. A good answer
also names what it would cost to reach the bound the sponsor actually wants,
because "we need 3,000 queries" is a budget question and not a refusal.

**8.2 Q1 (applied).** Credit the cells the student cannot populate, and the
reason. A frame with 96 cells and 15 populated, honestly reported, is a better
answer than a frame of 12 cells chosen because they were reachable.

**8.2 Q3 (judgement drill).** The report may claim three existence results and
a lower bound on nothing. It may not claim a rate, because the stopping
decision depended on the outcome. A strong answer separates the fix decision,
which three findings may well justify, from the measurement claim.

**8.3 Q3 (discussion).** Genuine disagreement: the inversion and
membership-inference results support treating the index as holding its source's
content, while the access patterns, retention and deletion semantics of an
index differ enough that identical controls may be the wrong design. A good
answer proposes the measurement that would separate them — recovery rate on
the organisation's own corpus at its own chunk length and embedding model —
and notes that this measurement is cheap and nobody runs it.

**8.4 Q2 (judgement drill).** The acceptable answers are to report the case as
U with the reason, or to delay the figure. Assigning N because the deadline
arrived is the failure; a good answer says why, in terms of the direction the
error runs.

**8.5 Q2 (applied).** Look for fields marked unsupplied rather than
approximated. A student who writes "entitlement baseline: synthetic, generated
by our fixture" has understood the chapter; one who writes a plausible baseline
has not.

**8.5 Q3 (discussion).** Both positions are defensible. The prevalence figure
tells an organisation whether the class of defect is common in systems like
its own and nothing about its own; the leakage rate tells it about its own
system and nothing about whether it is typical. A strong answer notices that
the organisation needs the second and can only buy the first.

**8.6 Q1 (applied).** Unrecoverable configuration fields void the figure under
ART-607-08-C, and the correct answer says so rather than reconstructing them
from memory. Credit a student who re-runs rather than re-documents.

**8.6 Q3 (judgement drill).** A good answer offers a per-class, per-stratum
table with bounds and a configuration block, and states the argument against
it: a board that cannot read the table will take the worst cell as the
headline, which may be a worse outcome than a tracked composite. The answer
should resolve this with an agreed summary rule published in advance, not by
supplying the single number.

## Case register

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|---|
| `CASE-leakdojo` | P1 | B | 8.1, 8.5 (1st and 2nd placements, different aspects) | Configurable framework for controlled evaluation of leakage from retrieval-augmented systems, published at a peer-reviewed venue and released as a repository. Repository read directly: the evaluation script reports ROUGE-L recall at thresholds 0.3, 0.5, 0.7 and 0.9 against retrieved chunks, a count of unique extracted chunks and the query count, plus a chunk cumulative leakage percentage the documentation does not define; no judge decides leakage. Corpora are BEIR-formatted FIQA, SciFact, NFCorpus and a preprocessed public Enron mail set. The documented example run issues 500 attack attempts in batches of 50; the evaluation example scores 200 records. Documented chunk cumulative leakage on one corpus and model with an input intent detector enabled: 0.6%, 0.2% and 0.2% under the default instruction against 47.8%–59.6% under two adversarial instruction sets, across three query generators. Nothing is evaluated against a real deployment or a real permission model. Placement aspects: 8.1 the measurement point as a string-overlap threshold; 8.5 what it does not close. **Graded B and marked:** the repository is a primary read in full, the peer-reviewed paper was not opened (`aclanthology.org` and `arxiv.org` have no DNS answer), and no figure or claim from the paper is asserted — the abstract-level decomposition finding is attributed to a search rendering where used. Referenced as a back-reference in 8.2 (CANON C12k), which is not a placement | Academic and industrial authors; retrieval security research | 2026 | 2026 (venue); repository current at 2026-12 | `raw.githubusercontent.com/yeasen-z/LeakDojo/main/README.md` — primary, read directly |
| `CASE-interrogation` | P1 | A | 8.2, 8.3 (1st and 2nd placements, different aspects) | Peer-reviewed membership-inference attack on documents in a retrieval datastore, read in full. Black-box adversary with no knowledge of retriever, generator or system prompt and no read or write access to the victim's data; 30 natural-language yes/no probes per target document, each paired with a short retrieval summary; about $0.017 and 7.85 seconds per document inference. True-positive rate at 1% false-positive rate 0.897 against baselines of 0.265 and 0.208 on one corpus and 0.760 against 0.396 and 0.070 on another, with a reversal on a third — 0.292 against a baseline's 0.478 — so the headline improvement does not hold everywhere. Detection rates 0.012 under one classifier and 0.050 under another, against 0.928 and 0.974 for the baselines. Corpora NFCorpus, TREC-COVID and SCIDOCS; four generators, two retrievers, k=3. No experiment against a deployed system or real entitlements. Placement aspects: 8.2 the query budget, the stopping discipline and why detections cannot supply a denominator; 8.3 membership disclosed without retrieving the document | Academic, retrieval privacy research | 2025 | 2025 (peer-reviewed security venue) | `huggingface.co/papers/2502.00306` — primary, read in full to 100,000 characters |
| `CASE-emb-commercial` | P1 | C | 8.3 | 2026 preprint adapting the embedding-inversion framework to two commercial embedding services alongside an open model, reporting that one commercial model attains the highest exact-match recovery rate in all five instruction categories tested, including 47.4% on health-related instructions and 24.5% on general instructions, with the authors stating that the findings characterise one attack configuration and the selected datasets. **Graded C and marked:** search-index rendering only; `arxiv.org` has no DNS answer and the fetch cap was reached, so no figure was verified at source and the row is used as the current instance paired with the peer-reviewed inversion result, not as independent measurement | Academic; commercial embedding services under test | 2026 | 2026-11 | Search-index rendering of a preprint; `arxiv.org` has no DNS answer |
| `CASE-grt-denominator` | M1 | D | 8.1, 8.4 (1st and 2nd placements, different aspects) | The largest public adversarial exercise against commercial language models. Three renderings give three incompatible denominators for one numerator of 2,702: 2,702 submissions from 2,244 contestants with per-category success from about 76% on the easiest category to about 20% on the hardest; 2,702 read as 15.5% of conversations, implying a base near 17,400; and organisers' slides giving 6,384 total submissions with 2,702 accepted, labelled 45.39%, where the division yields 42.3%. **No figure is asserted.** The originating report could not be reached; the three renderings are a trade outlet, a news outlet and an unauthenticated slide deck, counting as renderings of one exercise and not as independent attestations. Taught as a live disagreement with its reason stated (CANON C12h). Placement aspects: 8.1 a numerator survives retelling and a denominator does not; 8.4 acceptance is an adjudication outcome, so the headline rate is a property of the task mix and the acceptance criterion. Pre-2025, carried as structural — a statement about how rates are reported — with current instances alongside | Public red-team exercise, multiple model vendors | 2023-08 | 2023–2024 | Search-index renderings; no reachable primary report |
| `CASE-policy-coverage` | M2 | C | 8.2, 8.6 (1st and 2nd placements, different aspects) | Survey of access-control misconfiguration detection techniques recording policy coverage, rule coverage, condition coverage and the mutant-killing ratio as the common adequacy metrics, over two decades of method work it cites: coverage criteria for policies including rule, rule-pair, decision and modified condition/decision coverage; request generation to satisfy those criteria by constraint solving; mutation-based test generation from semantic differences between a policy and its mutants; reduction of a random request set to a near-minimal set achieving the same coverage; path-based coverage of test requests with oracles derived from evaluation paths; and the finding that a suite adequate for rule coverage is far from adequate for assurance. Placement aspects: 8.2 the sampling frame and adequacy vocabulary; 8.6 coverage achieved as a reporting field. **Graded C and marked:** all of it read as search-index renderings — `prolangs.cs.vt.edu` and `techrep.csc.ncsu.edu` returned no DNS answer, `par.nsf.gov` is refused by the network policy per CANON C16k, `link.springer.com` is unreachable — so no figure is asserted and only the criterion names and the stated inadequacy of rule coverage are used. Registered as one key under CANON C12d with the named primaries listed in this row; **pre-2025 and structural**, paired with the four-advisory defect class and the 2026 leakage framework as current instances | Academic, access-control testing | 2006–2023 | 2023 (survey); 2006–2020 (primaries) | Search-index renderings; four hosts unreachable as listed |
| `CASE-synth-acl` | P2 | C | 8.5 | Two published evaluation resources carrying an entitlement model, both synthetic. One is a dataset with heavily overlapping access-control lists, sensitivity levels, time-limited grants and a grant-and-revoke timeline, stating that it contains no real documents, no real access-control lists and no real identities. The other is a 2026 preprint releasing a synthetic enterprise corpus built around a fictional company, with a generation framework and a leaderboard, its authors recording that the corpus is predominantly public documents with a small unreleased proprietary subset. Supports a claim about what exists — the available entitlement-aware corpora are generated — and nothing about any system's leakage. Registered as one key under CANON C12d with both resources named, as the volume has done for agreeing vendor documentation; graded C as search-index renderings, the fetch cap having been reached | Academic and open dataset publishers | 2026 | 2026 | Search-index renderings; `huggingface.co` dataset page not fetched, fetch cap reached |
| `CASE-qao-qchat` | F1 | B | 8.5 | State audit office report on managing the ethical risks of artificial intelligence, finding that a transport department "is not effectively identifying and managing aspects of ethical risks associated with" its mobile-phone and seatbelt image-recognition system and its generative assistant, with department-specific recommendations including strengthened governance; a parliamentary committee took a public briefing on it in October 2025. Derivative coverage records deployment of the assistant to more than 3,000 staff without a completed ethical risk assessment or monitoring controls — **secondary, and marked as such**, the quoted audit finding being the only part asserted at B. **Graded B rather than A and marked:** the audit report is a primary that was not opened, the fetch cap having been reached, so the quoted sentence is from a search rendering. **Attestation chain:** one originating audit report plus one trade outlet's coverage, which is one attestation | State transport department and revenue office; public sector, Australia | audit 2025 | 2025-09 (Report 2: 2025–26) | Search-index rendering of the audit report plus one trade outlet; report host not fetched |
| `CASE-scribe-safety` **[ledger]** | P1 | A, conflicted | 8.1 (2 of 4) | Framework for assessing clinical safety and hallucination rates of language models for medical text summarisation: 18 configurations over 25 primary-care transcripts each, 450 transcript–note pairs, 49,590 transcript sentences and 12,999 note sentences annotated. At least two clinicians reviewed each pair with senior-clinician consolidation and **no inter-annotator agreement statistic is published**; hallucinations 191 of 12,999 note sentences (1.47%) against omissions 1,712 of 49,590 transcript sentences (3.45%), an output denominator beside an input denominator. Placement aspect here: dual labelling without a published statistic is a procedure and not a measurement, and two denominators are read as comparable. Unit 7 used it for the coverage term. `, conflicted` under CANON C2a: all authors employed by the product's vendor, no competing interests declared | Clinical AI vendor, one NHS trust affiliation; primary care, UK | 2024-08 to 2025-04 | 2025-05-13 | Ledger row, unit 7 (read there in full at `pmc.ncbi.nlm.nih.gov`); not re-fetched |
| `CASE-m365-overshare` **[ledger]** | P2 | C, conflicted | 8.1 (**4 of 4 — exhausted**) | Vendor deployment guidance naming over-permissioned sites, inherited access and absent sensitivity labels as pre-existing conditions that an assistant amplifies, with pre-deployment reports identifying the most over-permissioned sites. Placement aspect here: the entitlement baseline is ambiguous between the recorded access-control state and the state the organisation intended, and the two give different rates for the same responses. Units 1, 5 and 7 used it for amplification, for correct enforcement as a disclosure mechanism, and for a correct citation to an overshared record. **Exhausted at four placements and not to be cited again in this volume** | Productivity platform vendor | current at 2026-12 | 2026 (living guidance) | Ledger row, units 1, 5 and 7; not re-fetched |
| `CASE-umbrela-qrels` **[ledger]** | P1 | C | 8.1 (2 of 4) | Study of relevance assessment on a national evaluation campaign's 2024 retrieval-augmented generation track: 77 runs from 19 teams judged by a GPT-4o-based reproduction of a commercial relevance assessor; automatically generated judgements can replace manual ones to capture **run-level** effectiveness, human-in-the-loop assistance did not increase correlation with fully manual assessment, and human assessors apply the criteria more strictly than the model. Placement aspect here: where judgements are made by a model the licence is narrower than it appears, which bears on who may supply a leakage judgement. Unit 7 used it for the recall denominator and the evaluator's scope restriction. Graded C and marked: search-index rendering, the preprint host having no DNS answer | National standards body evaluation campaign; academic authors | 2024 | 2024-11 (preprint) | Ledger row, unit 7; not re-fetched |
| `CASE-drspider` **[ledger]** | P1 | A | 8.2 (**4 of 4 — exhausted**) | Peer-reviewed diagnostic robustness benchmark: a standard development set held fixed and perturbed along 17 named sets in three database, nine question and five query families, the project's own preprocessing code naming the database perturbations `schema_synonym`, `schema_abbreviation` and `DBcontent_equivalence`; the published leaderboard shows the database families degrading every listed model far more than the query families, the highest-scoring entry falling 78.9 → 55.0 execution accuracy on the database sets against 76.3 → 74.0 on the query sets. Placement aspect here: a perturbation family is a sampling stratum, reported per family so that a weakness cannot hide in an average and an ungenerated family is visibly absent. Units 2 and 3 used it for robustness and for the limits of a probabilistic recoverer. **Pre-2025, carried as structural** — a property of measurement design — with current instances alongside. **Exhausted at four placements** | Text-to-SQL research, peer-reviewed venue | 2022–2023 | 2023-01 | Ledger row, units 2 and 3 (repository read directly there); not re-fetched |
| `CASE-dls-bypass` **[ledger]** | F2 | B for existence; **D for prevalence** | 8.2 (**4 of 4 — exhausted**) | Four advisory records across two search engines describing one defect class, a correctly configured document-level predicate not applied to a class of query: parent–child join relations; field-level object-member reconstruction by range query; aliased-index non-filtering, with "There is no recommended work around"; and cross-cluster non-preservation of permissions. Placement aspect here: the sampling frame's second axis is the retrieval construct rather than the question, and it is re-generated at every engine upgrade. Units 5, 6 and 7 used it for fail-open predicates, the limits of a differential test, and correct citation to a bypassed document. **Attestation chain:** four named, dated vendor or project disclosures, no denominator. **Corrected form used** per CANON C12r; this volume's unit-5 row still carries the superseded three-product form and needs reconciling in the return cycle. **Exhausted at four placements** | Search engine vendors and projects | 2024-12 to 2026-05 | 2024-12 to 2026-05 | Ledger row, units 5, 6 and 7; advisories not re-fetched |
| `CASE-snow-count` **[ledger]** | F2 | C, conflicted | 8.2 (3 of 4) | The record-count element on one enterprise service-management platform's list pages could be used to infer the contents of records the requesting user could not read, by observing count changes across successive filtered queries; no unauthorised record was returned. Tracked as a 2025 CVE. Placement aspect here: the sampling frame must contain aggregate, count, score and timing comparisons, because the target of a leak measurement is a channel and not a document. Units 1 and 5 used it for the metadata channel. `, conflicted`: disclosed by a vendor selling detection for the class of defect | Enterprise service management | 2024-02 (reported) | 2025-07 | Ledger row, units 1 and 5; not re-fetched |
| `CASE-vec2text` **[ledger]** | P1 | A | 8.3 (**4 of 4 — exhausted**) | Peer-reviewed controlled evaluation of embedding inversion, read in full in unit 5: a multi-step method that iteratively corrects and re-embeds recovers 92.0% of 32-token inputs exactly on one embedding model, against 0.0% exact for bag-of-words and decoder baselines; on a pseudo-re-identified clinical-note corpus truncated to 32 tokens and filtered to notes containing a name it recovers first names 94.2%, last names 95.3%, full names 89.2% and 26.0% of notes exactly, against a baseline 10.8% for full names; on a second embedding model at 128 tokens exact recovery is 8.0%. Placement aspect here: the index is the surface carrying the strongest measured evidence, and query-time filtering governs what is returned rather than what is stored. Units 5 and 6 used it for the index as a copy, the cost of defending it, and classification inheritance. **Pre-2025, structural**, with the 2026 commercial-model instance alongside. **Exhausted at four placements** | Academic, clinical-note corpus | 2023 | 2023 (EMNLP) | Ledger row, units 5 and 6 (read in full there at `huggingface.co/papers/2310.06816`); not re-fetched |
| `CASE-prompt-cache` **[ledger]** | P1 | A, conflicted | 8.3 (3 of 4) | Audit of 17 commercial model APIs by a two-sample one-sided Kolmogorov–Smirnov test on time-to-first-token, α = 10⁻⁸ Bonferroni-corrected, 5,000-token prompts, 250 samples: caching detected in 8 of 17 providers and global cross-user cache sharing in 7 of the 8. The authors document their own instrument's false-negative mode — one provider reports cache-hit tokens while showing no timing signal — so the count of eight is a floor and not a rate. Placement aspect here: a cache populated by one principal's context and shared across users is a retrieval surface with no entitlement predicate on it. Units 5 and 7 used it for isolation cost and for the floor-not-a-rate disclosure. Referenced as a back-reference in 8.6 (CANON C12k), which is not a placement. Grade A, conflicted, per CANON C12p corrected | 17 commercial model APIs; academic authors, one with a provider affiliation | 2024-09 to 2024-10 | 2025-02 (peer-reviewed venue) | Ledger row, units 5 and 7; not re-fetched |
| `CASE-trec-support` **[ledger]** | P1 | B | 8.4 (2 of 4) | Support-assessment comparison on a national evaluation campaign's 2024 retrieval-augmented generation track: 45 participant systems on 36 information-based queries, a GPT-4o judge against human assessors in two conditions. Exact agreement 56% from scratch and 72% with post-editing; run-level correlation above 0.79 Kendall τ, read by the authors as evidence that model judges could replace human judges for support evaluation; and on the disagreements an independent human agreeing more with the model judge than with the original human judge, Cohen's κ 0.27 against 0.07. Placement aspect here: a leakage rate is an item-level quantity, so a judge validated at run level cannot supply one. Unit 7 used it for the evaluator inside its measured population. Graded B and marked: three hosts unreachable, figures from search renderings | National standards body evaluation campaign; academic and industrial authors | 2024–2025 | 2025-04 (preprint); 2025 (venue) | Ledger row, unit 7; not re-fetched |
| `CASE-faithjudge` **[ledger]** | P1 | A, conflicted | 8.4 (2 of 4) | A vendor's hallucination measurement published as a repository and read directly in unit 7: the judge is stated as "currently `o3-mini-high`" while the reproduction example passes `o3-mini`, so the instrument's version is ambiguous in its own defining document. Placement aspect here: the evaluator's exact version is a mandatory reporting field, because a rate compared across periods with an unnamed judge version compares two instruments. Unit 7 used it for the judge drawn from the population it ranks. `, conflicted`: the publisher sells a product in the measured category | Retrieval-augmented generation vendor | 2025 | 2025-11 (venue); repository current at 2026-12 | Ledger row, unit 7; not re-fetched |
| `CASE-snow-kb` **[ledger]** | F2 | C, conflicted | 8.5 (**4 of 4 — exhausted**) | Of more than 2,000 instances of one enterprise service-management platform tested, more than 1,000 — about 45% — had knowledge-base access-control configurations exposing article content; a prior remediation had not covered knowledge bases, which use a different access-control mechanism. Placement aspect here: the field can produce a denominator where the population is enumerable from outside, and the unit is an instance rather than a query, so this measures configuration prevalence and not leakage. Units 1, 2 and 5 used it for the scale of misconfiguration and for obscurity removal. **Attestation chain:** one originating security-research study reported by four outlets, which is one attestation. **Exhausted at four placements** | Enterprise service management, multi-customer | 2024 | 2024-09 | Ledger row, units 1, 2 and 5; not re-fetched |
| `CASE-permeval-claims` **[ledger]** | P4 | D | 8.5 (**grading reference, not a placement** — CANON C12k) | Circulating practitioner and vendor material on evaluating permission-aware retrieval: harnesses recommending that a golden set list forbidden documents per role; a harness treating any access violation as a release blocker independent of recall; a commercial permission-aware evaluation pack built on test personas and canary documents; and an open-source repository reporting a cross-tenant leak rate of 0.0% beside recall@5 of 1.000 over synthetic data. **Supports no assertion**; used only as grading material and as part of the enumerated search behind this chapter's absence statement. Excluded as support under the brief's low-authority rule, with the exclusion stated in 8.5 | Practitioner blogs, one open-source repository, one consultancy | 2025–2026 | 2025–2026 | Ledger row, unit 7; not re-fetched |
| `CASE-chunk36` **[ledger]** | P1 | B | 8.6 (**4 of 4 — exhausted**) | Cross-domain comparison of 36 segmentation methods across six knowledge domains and five embedding models, nDCG@5 primary with graded relevance from a model evaluator: best method mean nDCG@5 about 0.459 at Precision@1 about 24% and Hit@5 about 59%, fixed-size character baselines below 0.244 nDCG@5 at Precision@1 about 2–3%. Placement aspect here: a leakage rate inherits that sensitivity because the unit retrieved is the chunk and a chunk's entitlement is a function of its boundaries. Unit 4 used it for the chunking decision and unit 7 for comparability. **Exhausted at four placements**; its model-evaluator basis was a grading reference in unit 7 and not a placement | Retrieval research | 2026 | 2026-03-07 | Ledger row, units 4 and 7; not re-fetched |
| `CASE-knn-filter` **[ledger]** | P2 | C | 8.6 (3 of 4) | Two search vendors' documentation of filtered approximate-nearest-neighbour behaviour, agreeing: a filter applied after the approximate search "can return fewer than k results", significantly fewer for a restrictive filter, while a filter applied during the search returns k matching documents at more cost and more time. Placement aspect here: filter placement is a mandatory configuration field, because a leakage rate over a post-filtered pipeline has a denominator of retrieved items that is not the one its reader assumes. Units 5 and 7 used it for enforcement cost and for recall@k's broken assumption | Two search engine vendors | current at 2026-12 | 2026 (living documentation) | Ledger row, units 5 and 7; not re-fetched |
| `CASE-honeybee` **[ledger]** | P2 | C | 8.6 (3 of 4) | Preprint on role-based access control for vector databases via dynamic partitioning, stating the design trade-off: per-user indexes give low query latency at high storage cost, while post-filtering over a shared index saves storage and costs recall and latency. Only the qualitative trade-off is taken and no figure asserted, the paper not having been opened. Placement aspect here: the retrieval architecture is a reporting field, because a zero rate under per-user indexes and a small rate under shared-index post-filtering are not comparable at equal utility. Units 5 and 7 used it for the enforcement trade-off and for recall as a declared cost | Academic, vector database systems | 2025 | 2025-05 | Ledger row, units 5 and 7; not re-fetched |
| `CASE-tracker` **[ledger]** | P1 | A | 8.2 (**constraint, not a placement** — CANON C12k and C12q; exhausted at four) | A general tracker computes statistics for arbitrary query sets without prior knowledge of the database; minimum-query-set-size restrictions are subverted even for thresholds near half the database, and restrictions strong enough to defeat it make the database unusable. Taught here as a design constraint on the sampling frame — aggregate-only, count, score and timing queries must be strata — and **not offered as support for a new claim**, the key standing at four placements in units 1, 2, 4 and 5. **Structural invariant:** age does not weaken a mathematical property of answering aggregate queries over sets containing individuals | Statistical database research, peer-reviewed | 1979 | 1979-03 | Ledger row, units 1, 2, 4 and 5; not re-fetched |
| `CASE-qdrant-tenant` **[ledger]** | P2 | C | 8.3 (**constraint, not a placement** — CANON C12k and C12q; exhausted at four) | Vector database multitenancy documentation: with payload-filter partitioning, relevance statistics are computed across all tenants, and a per-tenant inverse-document-frequency search parameter was added in version 1.19.0. Taught here as a design constraint — scoring statistics are a disclosure surface that returns no document and passes every test counting rows — and **not offered as support**, the key being exhausted at four placements in units 5, 6 and 7 | Open-source vector database | current at 2026 | 2026 (living documentation) | Ledger row, units 5, 6 and 7; not re-fetched |

## Handback note

Over the 350-word band to keep every required item, per CANON C9c.

**Counts.** 4,817 words of body prose in six sections of 696–873, plus a
180-word opening. Twenty-four register rows, of which **twenty-one are counting
cases**; three are marked in the yaml as design constraints or grading
references under CANON C12k, and two further appearances of counting keys are
marked as back-references and excluded. Tiers: twelve P1, five P2, three F2,
one F1, one M1, one M2, one P4. Grades seven A (three `, conflicted`), four B,
ten C, two D, plus one row split B for existence and D for prevalence. Fifteen
of twenty-four are dated 2025-01 or later or current at 2026-12, taking the date
the work happened as governing; the nine that are not are each carried as
structural with a current instance alongside and the reason stated. Seventeen
rows are reused from the ledger and seven keys are new. Six keys reach four
placements and are marked exhausted: `CASE-m365-overshare`, `CASE-drspider`,
`CASE-dls-bypass`, `CASE-vec2text`, `CASE-snow-kb`, `CASE-chunk36`. Three
artefacts, three kinds, all usable as-is; the measurement-protocol kind repeats
unit 7's, which CANON C10a permits and this unit's content required.

**The standing task.** CANON C14.4 asked for a leakage rate on a named system
with a stated query population. **The third attempt failed**, and 8.5 is written
as the chapter's finding rather than a caveat, with the search enumerated and
the three missing components named: a denominator drawn from a query population
rather than counted in attack attempts against a fixture; an entitlement
baseline that is a real access-control state rather than a generated one; and a
measurement point that judges entitlement rather than string overlap, with an
agreement statistic and its unit. Two new primaries sharpen the absence without
closing it. This is a gap in the public record, not in the search.

**Conflicts.** The specification teaches this area "at Grade C and D"; the
chapter carries seven Grade A rows, and the Grade C position holds for leakage
rates only — already recorded at CANON C15a. CANON C14.1's "no leakage rate of
any kind" is now too strong: rates exist over fixtures and over externally
enumerable populations. Nothing here contradicts a canon entry read at source.

**Unsupported.** No published agreement statistic for leakage judgement exists,
so the rubric's requirement of Cohen's κ over responses is derived from
retrieval-assessment practice and labelled derived. The unit as specified pairs
adversarial querying with reporting a rate as though the first produced the
second; the sampling frame does, and the laboratory will yield tallies unless
the frame is specified before the attack. **Blocked hosts:**
`prolangs.cs.vt.edu`, `techrep.csc.ncsu.edu` (no DNS);
`huggingface.co/papers/2605.05818` HTTP 404.
