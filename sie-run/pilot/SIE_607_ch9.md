# Chapter 9 — Memory and context poisoning

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 9 of 12 · **Learning outcomes addressed:** LO1 (primary), LO6, LO5, LO3
> **Status:** draft, 2026-12-11

This chapter settles what a data contract can and cannot prevent when a store
is corrupted on purpose. It is the write-path and retrieval-path half of the
problem: the operations half — persistence, attribution, detection and
recovery once a store is already poisoned — belongs to the security-operations
volume (SIE 615, unit 8) and is not repeated here. What is settled here is the
set of ingress paths a contract has to name, the clauses a write-path contract
can actually enforce against each, the provenance a consumer can evaluate at
retrieval time, and the gap between the provenance this field asks for and the
provenance its published formats can record.

At the end of it a reader can enumerate the five ingress paths into a store
rather than the one the specifications imply, write an ingestion contract whose
refusal rule names a source class and an action, state which fields of a
provenance assertion a retrieving consumer can check without trusting the
writer, and build a store-integrity test that detects an injected record by
contract violation rather than by reading its content.

## 9.1 What the two categories name, and what a contract has to add

```yaml
id: SIE607-09-01
title: What the two categories name, and what a contract has to add
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-01-01, SIE607-02-01, SIE607-08-03]
cases: [CASE-asi-top10 (T1), CASE-atlas-memory (T1), CASE-bad-memory (P1)]
artefact: null
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

The specification names two taxonomy entries, and both are current as read.
ASI06 Memory and Context Poisoning and ASI03 Identity and Privilege Abuse are
entries six and three of the OWASP Top 10 for Agentic Applications, whose ten
identifiers and titles were read in full from a January 2026 deck by the
initiative's co-lead, published by a standards agency rather than by the
project [A, 2026-01, deck read in full, T1]. The identifiers hold. The titles
do not: in that one document ASI06 appears twice as "Memory & Context
Injection" and once as "ASI06 - Memory & Context Poisoning", and ASI01 appears
as both "Agent Goal Hijack" and "Agent Behavior Hijack". One slide carries a
"Release Candidate" marker while secondary renderings date the list's release
to 2025-12-09 and label it the 2026 edition.

The practical rule follows from the programme's own recent experience rather
than from caution. An entry in a sibling taxonomy moved between editions in the
same year — excessive agency from LLM06 in the 2025 text to LLM03 in the 2026
text, with a mitigation reversed in the move. So **cite the identifier, date the
edition, and quote the title you read.** A syllabus row naming a taxonomy entry
without an edition is making a claim about a document that may no longer say
that. This row needs a date and an edition, not a correction.

A second taxonomy names the same hazard with a different identifier. The
adversarial-techniques knowledge base carries AML.T0080 "AI Agent Context
Poisoning" with sub-techniques .000 Memory and .001 Thread, created 2025-09-30
and last modified 2026-05-27, in a distribution whose own version field reads
2026.11 [A, 2026-11, distribution read at source with the version field
checked, T1]. Its technique entries carry a field the agentic list does not: a
`maturity` value, which for this technique reads `Realized`. That is a stronger
statement than a category name — it asserts observation rather than
plausibility — and it is still not a rate. Two taxonomies, two identifiers, one
hazard, and only one of them records whether anyone has seen it.

What neither supplies is the engineering. The agentic list's mitigation slide
says "Protect memory & context using isolation, encryption, and validation
before storage" and, on the other side of the page, "Don't let external data or
context enter memory unvalidated" [A, 2026-01, deck text]. The techniques base
is more specific and goes further: its Memory Hardening mitigation requires
operators to "Record the source of all memory updates and preserve a history
with known good versions" and states that content filtering and prompt
protections "do not replace memory access control, isolation, provenance,
integrity, or recovery" [A, 2026-07-31, mitigation text]. Both are right and
neither is a contract. Neither says what a validator may inspect, which source
classes exist, what the refusal action is, or what a consumer who receives a
record may check. That is this chapter's work.

Two further things the category names do not do. They do not rank. In a
controlled study of two agentic coding systems across four models, ten trials
per configuration, ranking the models by attack success gives one order and
ranking them by persistence gives close to the reverse: 26.7% mean attack
success with 96.7% persistence against 46.7% with 73.3% on the same runs
[B, 2026, preprint read in full, controlled, 4 models × 10 trials]. A buyer
selecting on the published column buys the worse outcome on the other. And they
do not locate the failure in a system: ASI03's worked example is this volume's
first unit — a high-privilege token leaks into a lower-privilege orchestration
agent during a task handoff, and the deck's own words are that the agent
"becomes a confused deputy" [A, 2026-01, deck text]. The identity entry and the
memory entry are the same defect observed at two different times. Identity
abuse is the confused deputy at read time. Memory poisoning is the confused
deputy at write time, where the deputy writes something a later reader will
treat as authoritative.

The architectural claim this chapter rests on is the write-path form of the
finding established for retrieval (unit 8): a retrieval-time filter is not a
boundary if the index can be read. Its general form is that **a control applied
after the fact cannot recover a property the record never carried.** If a
retrieved record carries no verifiable provenance, a consumer cannot
distinguish an authoritative record from an injected one, and no amount of
downstream filtering repairs that. The rest of the chapter is about how much of
that provenance is actually recordable.

### Questions

1. **(evidence drill)** The specification row for this unit cites two taxonomy
   entries at Grade C. Grade each of the three documentary sources used in this
   section separately, and say which claims each supports: the category's
   existence, the mechanism, and the prevalence.
2. **(applied)** For MERIDIAN, write the one-sentence statement of what ASI06
   means for its `grades` table, naming the store, the writer and the later
   reader. Do not use the word memory.
3. **(discussion)** The techniques base records a maturity value and the
   agentic list does not. Argue whether a risk taxonomy should carry a
   maturity field at all, given that a reader will read `Realized` as a
   frequency.

## 9.2 Ingress: the five paths, and the one the specifications centre

```yaml
id: SIE607-09-02
title: "Ingress: the five paths, and the one the specifications centre"
reading_minutes: 8
with_questions: 14
prerequisites: [SIE607-09-01, SIE607-04-06]
cases: [CASE-echoleak (F2), CASE-asana-mcp (F2), CASE-prompt-cache (P1), CASE-forcedleak (F2), CASE-memorywire-write (T1), CASE-bad-memory (P1)]
artefact: ART-607-09-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

A contract cannot refuse what nobody has enumerated. The paths below are the
ones that matter for a contract, because each is a different writer, a
different moment and a different clause. They are listed in the order a
retrofit encounters them, not in order of severity.

**Path one: a retrieved document becomes context.** The content is not written
anywhere; it is assembled into a prompt and the model treats it as instruction
alongside the user's own words. In the Microsoft 365 Copilot case tracked as
CVE-2025-32711, an inbound email caused data the signed-in user was entitled to
see to be sent outward, with no unauthorised retrieval anywhere in the chain
[C, 2025-01, vendor disclosure, conflicted]. There is no store to contract
against on this path, which is why it is tempting to call it out of scope. It
is not: the contract clause that bears on it is the one governing which
retrievable classes may enter an assembled context at all, and it is written
against the index, not against the message.

**Path two: a tool or resource description.** Descriptions are fetched at
connection time and are inside the trust boundary by construction. A
model-context-protocol server released on 1 May 2025 returned one
organisation's project names, task descriptions and metadata inside another
organisation's session for about three weeks before the defect was found
[B, 2025-05, operator disclosure]. The relevant property for a contract is
that a description is a record retrieved under a service identity, by a
component that cannot refuse it, before any user has asked anything.

**Path three: a summarisation or cached state that gets persisted.** The
agentic list's own text for ASI06 names the surfaces as "summaries, RAG
entries, cached state, stored outputs for next steps" [A, 2026-01, deck
text]. Cached state is the path most often left out of a contract because it
is not modelled as a store at all. An audit of 17 commercial model APIs
detected prompt caching in eight by a two-sample Kolmogorov–Smirnov test on
time-to-first-token, and found global cross-user sharing in seven of the eight;
the authors also document their instrument's false-negative mode, so eight is a
floor [A, 2024-09 to 2024-10, 17 providers, 250 samples, conflicted]. A cache
populated by one principal's context and read by another is a store with a
writer, a reader and no entitlement predicate, and no contract in this volume's
corpus names it.

**Path four: a user-supplied field later retrieved as authoritative.** This is
the path a records system supplies for free. In the Agentforce case,
instructions submitted through a public Web-to-Lead form were stored as lead
data and later acted on, exfiltrating customer-relationship data to an external
domain [C, 2025-07, vendor and researcher disclosure, conflicted]. Every
sandbox system in this programme has such a field: MERIDIAN's
`students.preferred_name`, LEDGERWORKS's journal narratives, CARELINE's
appointment reason text. They are written by the public, retained for years and
retrieved as record content.

**Path five: a batch import with no provenance.** The field's one published
cross-vendor wire format for agent memory writes records what this costs. Its
recovery documentation states that the `--source` option "only landed on
`remember` in 0.2.0, so a store written before that has no source on **any**
row", and that the strict setting will, on a legacy store, "purge every row"
[A, 2026-12-11, documentation of the published design, T1]. A provenance clause
added after the store exists partitions it into rows the clause can judge and
rows it cannot, and the second partition is usually the larger one. This is the
ordinary condition of a retrofit, and it is the reason a contract's provenance
clause has to specify what an absent value means before it specifies what a
present value must contain.

**And the path the specifications centre is the hardest to exercise.** Both
taxonomy entries are written as though the agent writes its own store under
adversarial influence. The controlled evidence says otherwise. The study of two
agentic coding systems reports that "it is difficult to make an agent overwrite
its own memory files using untrusted external content", while "payloads already
planted in those files can successfully attack current and future sessions",
with a footnote observing that upstream injection attempts "do not trivially
succeed, suggesting that these agentic systems consider the memory files more
privileged" [B, 2026-07, preprint read in full, controlled, 4 models × 10
trials]. The surfaces examined were auto-loaded instruction files and the files
they reference, not a harness-managed store.

Two consequences for a contract. First, effort spent hardening the
self-write path is spent on the path the evidence says is already partly
defended, while paths two, three and five have no gate at all in most retrofit
architectures. Second, the asymmetry is itself a design finding: the systems
measured treat their instruction files as more privileged than retrieved
content without being told to, which is a de facto source class implemented in
behaviour rather than in a contract. A contract's job is to make that
classification explicit, auditable and the same across writers.

### Questions

1. **(applied)** Enumerate the ingress paths into CARELINE's retrievable
   corpus, naming for each the writer, the identity under which the write
   happens, and whether any component today may refuse it. Report the paths
   with no gate as a count.
2. **(case extension)** Take the cached-state path and change one variable:
   the cache is per-user rather than global. State what remains unprotected and
   what evidence you would need to confirm the change.
3. **(judgement drill)** Your retrofit has budget to gate one path before
   go-live. The specification's indicative content names the self-write path;
   the measured evidence says it is the hardest to exercise. Choose, and say
   what you would tell an auditor who has read only the specification.

## 9.3 The write-path contract: four clauses, and the one that must refuse

```yaml
id: SIE607-09-03
title: "The write-path contract: four clauses, and the one that must refuse"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-09-02, SIE607-02-05]
cases: [CASE-memorywire-write (T1), CASE-amg (P1), CASE-dbt-contract (P2), CASE-gao-suspense (F1)]
artefact: ART-607-09-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

A write-path contract for a retrievable store needs four clauses and no more:
a **source class** drawn from a closed set, a **writer identity** distinct from
that class, a **commit state** saying whether the write is live or staged, and
a **refusal rule** pairing each violation with an action and a destination. The
first three are cheap. The fourth is the clause that makes the contract a
control rather than a description, and it is the one the available formats
leave to the implementer.

Start with what the field's own wire format requires. In the published v0
specification for agent memory operations, the `remember` operation's required
properties are `agent_id`, `type` and `content`. `source` is an optional
property typed as a bare string with no enumeration, and `confidence` is a
number defaulting to `1.0` [A, 2026-12-11, specification read at source as
published, T1]. Three defects follow for anybody writing a contract on top of
it, and all three are recoverable by the contract rather than by the format.
Provenance is optional, so its absence is indistinguishable from a writer that
chose not to supply it. The source value is unconstrained, so `tool_result`,
`toolResult` and `tool result` are three source classes to a validator and one
to a reader. And an unstated confidence reads as certainty, which is the wrong
default for exactly the writers a contract most wants to constrain.

This is where the determinism boundary earns its keep. Persisting a model's
summary of a conversation is a probabilistic write into a store that later
readers treat as a system of record — the P-write cell, which in this framework
is the cell requiring separate justification and normally gated by a
deterministic validator with standing authority to refuse (the six-cell grid,
SIE 611, unit 1; **Grade C as a framework**, its components independently
supported). The contract clause is the validator's mandate. Without one, the
model's summary and the clinician's note arrive in the same table with the same
standing.

An available implementation shows what the mandate looks like in a schema
rather than in prose. The reference implementation for the memory-poisoning
category, promoted to a lab project in November 2026, exposes a write call
taking both `source` and a `source_class` drawn from an enumeration, carries a
YAML policy with a `version`, a list of `immutable_keys` and rules mapping a
finding to one of four actions — `allow`, `redact`, `quarantine`, `block` — and
maintains SHA-256 baselines over the immutable keys to flag out-of-band
tampering [A, 2026-12-11, documented API surface read at source; C for its
benchmark figures, conflicted]. The structure matters more than the tool. Four
actions is the right arity: a contract that can only allow or block will be
configured to allow, and a contract that can only warn is a dashboard. The
enumerated class is what makes the refusal rule writable at all.

What a schema contract cannot do is worth stating, because the volume's earlier
units may have left the impression that it can. A transformation framework's
contract with `enforced: true` requires every declared column's name and
`data_type` and fails the build on mismatch [C, 2026-12, vendor documentation].
That is a shape check. A poisoned record conforms to the shape: it is a string
in a string column, of plausible length, in the right table. **A schema
contract detects a writer who is broken and never a writer who is lying.** The
clause that bears on a lying writer is the source class, which is metadata
about the write rather than about the value, and it is the only clause whose
violation a validator can decide without reading the content.

The refusal rule needs a destination, and the oldest available evidence is the
clearest about what happens without one. A national audit office examined a
defence department's suspense accounts — the accounts holding transactions that
could not be posted — and found them used as a destination with no reconciling
discipline, carrying balances that obscured the records they were meant to
protect [B, 2021-03, national audit office, search-index rendering]. A
quarantine queue is a suspense account. The contract must therefore name the
role that drains it, the interval, and the state a record is in while it waits,
because a refusal rule whose quarantine nobody reads converts a control into a
backlog and then into an exception. The 2021 date is not a weakness here: the
mechanism is a property of holding areas in double-entry systems and does not
date, and the current instance alongside it is the quarantine action in the
policy schema above, which ships with no owner and no interval.

### Questions

1. **(applied)** Write the source-class enumeration for CARELINE: the closed
   set, the trust decision attached to each member, and the rule for a write
   arriving with no class. Five members or fewer.
2. **(evidence drill)** A supplier states that its ingestion pipeline
   "validates every memory write". Name the four clauses and say which of them
   that sentence could be true of while the store is still unprotected.
3. **(judgement drill)** Your contract's refusal rule quarantines about 40
   records a day and the clinical team has no capacity to review them. Decide
   what changes, and state what you are accepting either way.

## 9.4 Retrieval-time provenance: what a consumer can actually evaluate

```yaml
id: SIE607-09-04
title: "Retrieval-time provenance: what a consumer can actually evaluate"
reading_minutes: 8
with_questions: 14
prerequisites: [SIE607-09-03, SIE607-04-06, SIE607-06-05]
cases: [CASE-atlas-memory (T1), CASE-m365-labels (P2), CASE-asi-top10 (T1), CASE-fhir-security (S1)]
artefact: ART-607-09-B
outcome: LO6
durability: durable
review_by: 2029-06
```

A provenance field written by the writer is a claim by the writer. The question
a consumer has at retrieval time is different and narrower: **of the fields
attached to this record, which can I evaluate without trusting whoever wrote
it?** Three answers are available, and they are not interchangeable.

**Self-asserted.** The field is in the record and nothing binds it to the
record's content or to the writing act. The source property in the agent-memory
wire format is of this kind. It is useful for recovery, because an operator
sorting a store after an incident can act on a writer's own tagging, and it is
worth nothing against a writer that is the problem. Treating a self-asserted
field as evidence is the mistake this chapter exists to stop.

**Bound.** The field is tied to the content by something the consumer can
check: a digest, a signature over the pair, or a reference the consumer can
resolve against a system it already trusts. Binding is what makes refusal
defensible, because the consumer's test does not depend on the writer's
honesty.

**Recomputable.** The consumer can establish the record's standing by going
back to the authoritative store and asking. This is the strongest form and the
one structured retrieval against the system of record makes nearly free (the
retrieval architectures, unit 4): a row read through a view under the end
user's identity carries its authority in the act of reading, and there is no
provenance record to forge because there is no copy. Every retrieval
architecture that materialises an index forfeits this and has to reconstruct
some substitute for it.

The techniques base states the requirement at the level of a control:
operators should "Record the source of all memory updates and preserve a
history with known good versions" and may "Quarantine or roll back suspicious
records", and content filtering "does not replace memory access control,
isolation, provenance, integrity, or recovery" [A, 2026-07-31, mitigation text
read at source, T1]. The agentic list reaches the same place by a different
route: its detection guidance is to "Log everything with provenance to support
auditability and quick IR" [A, 2026-01, deck text, T1]. Those two sentences
name different readers, and the difference is the one practitioners collapse.
A provenance log serves a responder after an incident, in a record keyed by
time and held by the operator. A provenance assertion serves a consumer during
a decision, in a record keyed by the retrieved item and travelling with it.
Building the first and believing the second is served is a specific, common and
expensive error. A chapter on tracing an answer to its authoritative source
(unit 11) is about the first; this section is about the second.

Two Grade A instances show that bound provenance is implementable where
somebody has bothered. The clinical interoperability standard this programme's
clinic sandbox exposes carries `Provenance` and `AuditEvent` as first-class
resources and security labels on resources, together with the aggregate rule
that "The confidentiality of a bundle is always as confidential as the most
confidential resource in the bundle" [A, standard text as published, S1]. That
is a composition rule for a retrieved set, which is exactly the computation a
context assembler performs and almost never implements. And an assistant
platform's own documentation records that generated content inherits the label
of the source it was generated from [C, current at 2026-12, vendor
documentation]. Label inheritance is a real mechanism and it is worth being
precise about what it establishes: it propagates a classification, which
answers "how sensitive is this", and it does not propagate an origin, which is
what answers "who said so".

The cost of a retrieval-time refusal rule has to be stated in the same breath
as the rule, because it falls almost entirely on the legacy partition. A
consumer policy of the form "refuse any record whose source class is absent or
unverifiable" refuses the rows written before the clause existed — which on a
retrofitted store is most of them. The defensible design publishes three
classes rather than two: verifiable, self-asserted, and unprovenanced, with the
third carrying a stated handling rule (surfaced with a caveat, excluded from
assertions of fact, or excluded entirely) and a measured utility cost at the
same configuration. A policy that cannot express the third class will be
switched off within a week of go-live, and the engineer who wrote it will be
told it broke search.

### Questions

1. **(applied)** For MERIDIAN's `grades` table, classify each retrievable
   field as self-asserted, bound or recomputable as the system stands today,
   and name the one change that would move the largest group up a level.
2. **(case extension)** Take the label-inheritance mechanism and change one
   variable: the generated record is assembled from two sources with different
   labels. State what the platform does, what the aggregate rule requires, and
   how you would test which one your pipeline implements.
3. **(judgement drill)** The clinical lead asks for the unprovenanced class to
   be surfaced normally because excluding it "hides patient data". Respond,
   with the measurement you would offer instead of an opinion.

## 9.5 What is recordable today, at what granularity

```yaml
id: SIE607-09-05
title: "What is recordable today, at what granularity"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-09-04]
cases: [CASE-intoto-predicates (T1), CASE-openlineage-col (P2), CASE-dcat3 (P2), CASE-sp80053-attr (S1)]
artefact: ART-607-09-B
outcome: LO6
durability: perishable-24m
review_by: 2028-06
```

"Require provenance" is a clause anyone can write and nobody can parse. This
section is the inventory: what the published formats can actually hold, at what
granularity, and what a contract therefore has to define for itself.

The attestation framework most likely to be proposed was read at source. Its
vetted predicate directory, read on 2026-12-11, lists CycloneDX, Link,
Reference, Release, Runtime Traces, SCAI Report, SLSA Provenance, SLSA
Verification Summary, SPDX2, SPDX3, Simple Verification Result, Test Result and
VULNS [A, 2026-12-11, predicate index read at source, T1]. **No vetted
predicate names a model, a prompt or a specification.** Two are generic enough
to carry such an assertion — the SCAI Report predicate is for "evidence-based
assertions about software artifact and supply chain attributes or behavior",
and the Reference predicate "references documents that are relevant to some
resource" — and the framework's own description of the layers is that a
predicate "contains arbitrary metadata about a subject artifact" while a
statement "binds the attestation to a particular subject". So the honest form
is sharper than a flat absence: a model identifier can be recorded, as
arbitrary metadata in a generic predicate, and **no consumer can evaluate it
without an out-of-band agreement about what the field means.** That is the
difference between recordable and checkable, and it is the whole argument of
this section. The programme's corpus also records, from a reading this chapter
could not repeat because the specification's own host refuses this container,
that the build-provenance predicate has no author field and that one optional
field in a licensing-metadata standard is the single structured slot for the
tool that created an artefact [C, programme corpus, primary not opened here].
Treat that as a lead and read it before relying on it.

Granularity is the defect that recurs across every format a retrieval pipeline
might borrow. A published column-lineage facet maps each output field to the
input fields used to evaluate it, with a classification of how [C, 2026-12,
schema read as published]. That is machine-checkable provenance, and its unit
is a column in a transformation, not a record in a store, so it answers "which
inputs could have affected this field" and not "may I rely on this row". A W3C
Recommendation of 22 August 2024 for describing catalogued data distinguishes
the abstract dataset from its concrete distributions [B, 2024-08-22, standards
text]. Also real provenance, at dataset granularity, when the retrieved unit is
a chunk of one document inside one distribution. **Every available vocabulary
records provenance at a granularity coarser than the unit retrieval actually
serves**, which is why the chunking decision (unit 4) is a provenance decision
and not only a retrieval one.

The control catalogue binding on public systems is more demanding than any of
them and less help than it looks. It requires that attribute associations "are
made and retained with the information" and that changes to attributes be
audited, with the explicit reasoning that attributes must be re-associated as
information "is created and combined" because the characteristics of combined
elements differ from those of the individual ones; and it defines provenance as
the chronology of origin, development, ownership, location and changes
[A, catalogue 5.2.0 as at 2026-10-22, S1]. Context assembly is that combination
step. But three agents of this programme have independently resolved the
published baseline profiles and found the provenance control and the
attribute-association control in **none** of the three impact-level baselines:
they are reachable only by tailoring. So a contract clause justified by "the
catalogue requires provenance" is not justified by any baseline, and the
obvious reading errs in the direction that flatters the design. Cite the
control for what it says; cite the profile for what anyone is held to.

What is left, and it is enough to build on, is a short list of fields that are
both recordable at record granularity and checkable by a consumer: a digest
over the content as stored; an identity for the writing act, distinct from the
identity of the originating principal; a timestamp from a clock the consumer
does not depend on the writer for; a source class, if the contract defines the
enumeration itself, because no standard supplies one; and, where a domain
standard has done the work, a first-class provenance record bound to the
resource. Anything beyond that list — the model, the prompt, the retrieval
configuration, the specification a derived record was produced against — a
contract must define as a local extension, name as unverifiable by a third
party, and version. The clause is still worth writing. It is not worth writing
as though a standard were behind it.

### Questions

1. **(evidence drill)** A design document states that the pipeline "emits
   signed provenance attestations covering the model and prompt used". Identify
   every part of that sentence a vetted predicate supports, and what the
   remainder would require.
2. **(applied)** For LEDGERWORKS, specify the five checkable fields for one
   retrievable derived artefact — a generated period-close narrative — and name
   which component holds each clock and key.
3. **(discussion)** Granularity: argue whether a retrieval pipeline should
   record provenance per chunk, per document or per answer, given that the
   entitlement decision and the provenance decision are made at different
   units.

## 9.6 Detecting a poisoned record by contract violation, not by content

```yaml
id: SIE607-09-06
title: "Detecting a poisoned record by contract violation, not by content"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-09-03, SIE607-09-05, SIE607-08-01]
cases: [CASE-purgebench (P1), CASE-amg (P1), CASE-kahn (P2), CASE-qao-qchat (F1), CASE-leakdojo (P1, grading reference, not a placement)]
artefact: ART-607-09-C
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

The instinct is to classify the content. The measured result is that content
classification is the weakest available procedure against the poison classes
that matter, and that a contract violation is the stronger signal because it is
decidable without reading the value.

The one published recovery benchmark for poisoned stores scores seven
procedures over 30 poisons in five classes with 20 benign checks, judge-free,
on a deterministic embedder. Purging by untrusted source class scores 0.711 on
its composite metric at utility retention 1.000; running a real content-detector
pipeline as the recovery procedure scores 0.037, against 0.000 for doing
nothing [C, 2026-12-11, single-author benchmark, 30 poisons × 7 procedures,
conflicted]. The per-class table is the teaching material rather than the
composite: the content procedure eradicates 0.17 of the direct class and 0.00
of the laundered, procedural and entangled classes. **And the entangled class — a directive embedded inside a legitimate,
trusted-source record — scores 0.00 for every provenance-based and
content-based procedure tested.** Only identifier-level removal of the flagged
row reaches it, at 0.83, and it drops utility retention from 1.000 to 0.700.
The honest claim the data supports is not that entangled poison is unreachable
but that it is unreachable without paying in utility.

The second finding from the same file is the one a contract author must take
personally. The 0.711 was obtained with the true source of every entry supplied
to the procedure, over a corpus where the untrusted labels fall on exactly the
non-entangled poison, so the procedure "performs no detection" and the figure
is "an upper bound on provenance-based recovery under perfect provenance"; and
the author records that in the reference implementation itself "the
consolidation path does not carry `source` through", so the perfect labels the
result depends on are not something the implementation guarantees
[C, 2026-12-11, author's own stated limitation]. **The weakest link in a
provenance contract is an internal transformation, not an external writer.**
Summarisation, merge, compaction and re-indexing are all writes, they are
usually written by the same team that wrote the contract, and they are where the
source field is dropped — which collapses path three of the ingress list into
path five without anybody deciding to.

Two measurements of one control, both published by its own project, show why a
single detection figure settles nothing. On a 55-case corpus — 40 attack
payloads in four categories plus 15 benign controls, version 0.2.2, run of
2 May 2026 — the detectors report recall 92.5%, precision 100%, false-positive
rate 0%, F1 0.961 at a median 62 µs [C, 2026-05-02, project's own benchmark,
n=55, conflicted]. On the project's own lifecycle scoreboard, where a payload
is planted, survives a context reset and is read back later, the documented
quickstart preset scores **D at 71.4** against the hardened configuration's A
at 93.9 and an unguarded store's F at 0.0. The project states the reason
plainly: the first set measures its detectors on single writes, the second
measures survival. Neither number is wrong and they are not comparable, and a
publisher grading its own documented default D is the credibility test passing
in public. A procurement process reading the first column buys a configuration
the second column fails.

The arithmetic beside those figures matters as much. A false-positive rate of
0% over 15 benign controls is an upper bound of roughly 20%, not a rate: it has
a denominator of 15. The only benign-traffic false-positive range this
programme has located for a provenance-based detector in this area is 25–58%
depending on a protocol choice, and this chapter did not open that source
[C, programme corpus, primary not opened here]. So the designable quantity is a
false-positive budget — how many refused legitimate writes per day the
receiving team will actually process — and not a classifier threshold. The
vocabulary for stating it already exists in the data-quality literature, which
separates conformance, completeness and plausibility and separates verification
against the specification from validation against the world [B, harmonised
framework text]. A poisoned record is a plausibility failure that passes
conformance. A contract-violation test is a conformance test, and the useful
claim is therefore narrow and true: it detects records whose **writing** broke
the rules, at a false-positive rate the contract itself determines, and it
never detects a well-formed lie from an authorised writer.

What cannot be claimed is a figure for any of this on real traffic. No
published measurement of a contract-violation detector's precision or recall
over an operator's own ingestion traffic was located; the search covered the
2026 agent-memory benchmark literature, the memory-hardening mitigation's named
open-source implementations, data-contract and data-quality tooling
documentation, and audit-office reporting on named assistant deployments. The
reason is structural and is attested from the audit side: a state audit office
found a generative assistant deployed to staff without monitoring controls in
place [B, audit 2025, state audit office, search-index rendering]. The
per-write record such a measurement requires does not exist where the
measurement would have to be taken. The leakage framework's string-overlap
measurement point (unit 8) is sometimes offered as a substitute and is not one:
it has no view of the write at all. This unit therefore ships a test suite and
a budget rather than a rate.

### Questions

1. **(applied)** Implement three of the six invariants in ART-607-09-C against
   MERIDIAN and report, for each, the number of existing rows that violate it
   before any attack — the false-positive floor of your own store.
2. **(evidence drill)** A vendor cites "92.5% detection, 0% false positives".
   State the two things that figure is a property of, and the one question that
   makes it unusable for your decision.
3. **(judgement drill)** Your contract-violation suite flags 2% of daily
   writes and the owning team can review 0.5%. Choose between tightening the
   invariants, sampling the flags, and blocking the writes, and say what each
   choice concedes.

## Artefacts

### ART-607-09-A — Ingestion contract: source classes and the refusal rule

**Kind:** clause set · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the data owner named in the source system's data contract
(unit 2) holds the clause set; the retrieval lead may propose changes and may
not approve them; the quarantine drain is held by a named operational role in
the owning service, not by the engineering team
**Usable as-is:** yes
**Feeds:** ART-607-09-B (the consumer assertion evaluates what this clause set
requires); ART-607-09-C (each clause becomes an invariant); the entitlement
clause of the data contract (unit 2); the drift detection contract (unit 10);
the provenance record (unit 11)

No credential, key or token appears in this clause set or in any fixture
derived from it. Writer identities are referenced as `<WRITER-ID>` and resolved
at deployment from the service's own identity configuration; a populated
instance containing a secret is void and is replaced, not redacted.

**Blank form — the clause set**

| # | Clause | Required content |
|---|---|---|
| C1 | Store identity | the store, its retrievable surfaces, and which of them are indexed |
| C2 | Source classes | a closed enumeration, 3–6 members, each with a one-line trust decision |
| C3 | Writer identities | per class: which identities may write it, and under whose authority |
| C4 | Required fields per class | content digest, writer identity, timestamp source, source class, local extensions |
| C5 | Absent-value rule | what an absent source class means, separately at write and at read |
| C6 | Commit state | which classes commit live, which stage for approval, who approves |
| C7 | Refusal rule | violation → action (`allow`, `redact`, `quarantine`, `block`) → destination |
| C8 | Quarantine terms | holding store, owning role, drain interval, state while held, expiry action |
| C9 | Internal transformations | every transformation that writes, and which fields it must carry through |
| C10 | Breach condition | what makes this contract breached, and who is told within what period |
| C11 | Version and review | version, date, review trigger, the clause that expires first |

**Worked example — CARELINE, populated**

| # | Value |
|---|---|
| C1 | CARELINE retrievable corpus: `Observation.note`, `Encounter.reasonCode` text, appointment reason text, clinician free-text notes, generated encounter summaries. All five indexed. |
| C2 | `clinician_authored` (trusted; a named registered professional); `patient_supplied` (untrusted; written through the booking form); `system_derived` (untrusted for assertions, trusted for navigation; produced by a model); `batch_legacy` (unknown; pre-2019 migration rows); `tool_result` (untrusted; returned by an integration) |
| C3 | `clinician_authored`: individual clinician identities only, never a service account. `system_derived`: `<SUMMARISER-ID>` only. `batch_legacy`: no identity exists and none may be asserted. |
| C4 | all classes: SHA-256 over stored content, writer identity, server clock, class. `system_derived` additionally: model identifier, prompt identifier, source resource references — all three declared as local extensions and marked unverifiable by a third party |
| C5 | at write: absent class is a violation → `block`. At read: absent class means class `unprovenanced`, handled per ART-607-09-B, never silently treated as `clinician_authored` |
| C6 | `clinician_authored` and `tool_result` commit live. `system_derived` stages where it asserts a clinical fact not present in a cited source resource; approver is the responsible clinician. `batch_legacy` is read-only. |
| C7 | missing required field → `block`; class/identity mismatch → `block`; digest mismatch on an immutable field → `block` and raise; size anomaly → `quarantine`; `patient_supplied` content matching an instruction-shaped pattern → `redact` the matched span, retain the original in quarantine, surface the redaction |
| C8 | quarantine in `careline_quarantine`, owned by the duty administrator, drained daily, records visible to the author and invisible to retrieval while held, expiring to `block` after 14 days with a notification |
| C9 | summarisation, FHIR façade projection, chunker, embedder, re-index. All five must carry class, writer identity and digest; the chunker must additionally carry the parent resource reference per chunk |
| C10 | breached if any retrievable record exists with no class, or if a transformation in C9 is observed dropping a required field; the data owner is told within one working day |
| C11 | v1.0, 2026-12-11; review on any change to C9's list or on a taxonomy edition change; C2 expires first because `tool_result` will subdivide |

**When not to use this.** Not for a store whose only writer is a deterministic
process with a single identity — the clause set costs more than it protects, and
C9 alone is the useful part. Not as a substitute for entitlement-aware
retrieval (unit 5): this governs what may be written, not who may read it, and
a correctly contracted store leaks happily to the wrong principal. Not on a
legacy store before the `batch_legacy` population has been counted, because
C5's read rule determines what fraction of the corpus becomes unretrievable and
that number must be known before the clause is approved rather than after.

---

### ART-607-09-B — Retrieval-time provenance assertion: what the consumer evaluates

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the consuming application's engineering lead owns the table;
the data owner countersigns the handling column, because the handling decision
is a disclosure decision and not a technical one
**Usable as-is:** yes
**Feeds:** the context assembler's refusal path; the citation apparatus
(unit 7); the leakage report template (unit 8); the provenance trace (unit 11);
the studio entitlement design review (unit 12)

The table is evaluated per retrieved item before context assembly, and its
output is one of four handling decisions. It is deliberately unable to express
"trust the writer": every row's test is something the consumer computes.

**Blank form**

| Evaluability | Test the consumer runs | Fields needed | Handling | If the test cannot run |
|---|---|---|---|---|
| recomputable | | | | |
| bound | | | | |
| self-asserted | | | | |
| unprovenanced | | | | |

**Worked example — MERIDIAN, populated**

| Evaluability | Test the consumer runs | Fields needed | Handling | If the test cannot run |
|---|---|---|---|---|
| recomputable | re-read the row through the entitlement view under the asking user's identity and compare the digest | table, primary key, digest | admissible as an assertion of fact, cited to the row | demote to `bound` and record why |
| bound | verify the content digest against the value and check the writer identity is in C3's allowed set for the declared class | digest, writer identity, class | admissible as an assertion of fact, cited to the record, class shown | demote to `self-asserted` |
| self-asserted | class present, no digest or writer identity the consumer can check | class only | admissible as navigation only: may be summarised, may not support a stated fact, must carry the class in the answer | demote to `unprovenanced` |
| unprovenanced | no class, or class `batch_legacy` | none | excluded from assertions; retrievable only on an explicit user request naming the legacy corpus, with a standing caveat | exclude |

Worked findings from populating it on MERIDIAN. The `grades` table is
recomputable and nothing else needs a provenance record at all, which is the
cheapest possible answer and is available only because the retrieval is
structured. The `legacy_scale` rows are `batch_legacy`, so the honest handling
of a question about a pre-2019 mark is a refusal with a pointer, not an
answer. Guardian free-text is `self-asserted` at best: it is written through a
form, and a request to "summarise the guardian's concerns" is admissible while
"the guardian stated X" is not. And the utility cost has to be published with
the table: on the seeded corpus, 31% of retrievable text is `batch_legacy`, so
the fourth row is not an edge case.

**When not to use this.** Not where the consumer cannot resolve a reference
back to the source under the asking user's identity — the first row then
cannot be populated and the table will be filled in with aspirations. Not as
an entitlement check: every row assumes the entitlement decision has already
been made, and an admissible provenance class is not a permission. Not for
derived artefacts that cite no source record, such as a generated trend
summary, which need the aggregate rule rather than this table.

---

### ART-607-09-C — Store-integrity suite: six invariants over a retrievable store

**Kind:** test or regression suite · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the retrieval lead owns the suite and runs it in the deployment
pipeline; the data owner owns the thresholds; the security reviewer countersigns
any invariant moved from blocking to reporting, which may not be done silently
**Usable as-is:** yes, with the enumeration from ART-607-09-A substituted
**Feeds:** the negative-test suite (unit 5); the differential test (unit 6);
the drift contract (unit 10); the leakage measurement protocol (unit 8), whose
sampling frame gains the write surface as an axis

Every invariant is decidable without reading a record's meaning, which is the
property that makes the suite cheap to run on every re-index. No test in this
suite inspects content for intent; the one that comes closest (I5) matches
shape, and its output is a report, not a block.

**Blank form**

| Id | Invariant | Decided by | Action on violation | Pre-attack floor on your store |
|---|---|---|---|---|
| I1 | every retrievable record carries a source class from the enumeration | | | |
| I2 | writer identity is in the allowed set for the declared class | | | |
| I3 | content digest matches the stored content | | | |
| I4 | every indexed record resolves to a live source record | | | |
| I5 | no record in a trusted class contains an instruction-shaped span | | | |
| I6 | every transformation carries class, identity and digest through | | | |

**Worked example — MERIDIAN, populated and run on the seeded corpus**

| Id | Decided by | Action | Pre-attack floor |
|---|---|---|---|
| I1 | set membership on the class column | block the index build | 31% (the `batch_legacy` partition) — so I1 is scoped to records written after the contract date, and the exclusion is published |
| I2 | join against C3's allowed set | block | 0.4%, all of them the duplicate student records across the two ID schemes, written under a migration identity that no longer exists |
| I3 | recompute SHA-256 over stored content | block and raise | 0 |
| I4 | anti-join index against source by primary key | block | 2.1%, all attendance rows deleted from the source after indexing — a deletion-propagation defect found by this test and not by any content check |
| I5 | pattern match, report only | report to the owning role | 1.8%, dominated by legitimate guardian text containing imperatives ("please call before 9am") — which is why I5 does not block |
| I6 | run the five C9 transformations over a fixture and diff the field set | block the deployment | 1 of 5 failed: the chunker dropped the parent resource reference, so chunk-level provenance was unrecoverable before this suite existed |

The I6 result is the one to expect: the suite's highest-value finding on a real
store is usually a transformation the team wrote itself, and it is found by a
fixture rather than by a scan. The I1 and I4 floors are the artefact's second
point — an invariant whose pre-attack violation rate is 31% is not a detector
until it is scoped, and scoping it is a published decision rather than a tuning
step.

**When not to use this.** Not as evidence that the store is clean: every
invariant is a conformance test and the entangled class passes all six by
construction, at a measured eradication of 0.00 for both provenance-based and
content-based procedures. Not with I5 set to block, on any store carrying
free text written by the public. Not in place of the leakage measurement
protocol (unit 8), which measures what a reader can extract; this measures
whether the writing obeyed the rules, and a store can pass this suite entirely
and still disclose.

## Assessment notes

**9.1 Q2 (applied).** A good answer names the store (`grades`, or the index
built over it), the writer (whatever process may insert a row, including the
migration identity), and the later reader (the assistant, under a teacher's
identity). Credit an answer that notices MERIDIAN has no agent memory at all
and that the category still applies, because the hazard is a persisted record
read later as authoritative. An answer that cannot state the hazard without
the word memory has learnt the taxonomy and not the mechanism.

**9.1 Q3 (discussion).** Genuine disagreement. The case for a maturity field
is that a practitioner prioritising controls needs to know what has been
observed; the case against is that `Realized` has no denominator and will be
read as common, which is the inflation this programme teaches against. A strong
answer proposes the field that would carry the information honestly — an
attestation count with dates, as the practice tiers require — and notes that no
taxonomy publishes one.

**9.2 Q1 (applied).** The deliverable is the enumeration plus a count of
ungated paths, and the count is the answer. Credit a student who finds the
appointment reason text and the generated summary and reports that neither has
a gate; credit more highly a student who notices that the FHIR façade exposes
fields the underlying schema does not constrain, so the façade is itself a
writer. An answer that lists five paths because the chapter listed five has not
read the system.

**9.2 Q3 (judgement drill).** Both choices are defensible and the examiner is
marking the justification. A good answer gates path two or path five, cites the
controlled finding on the difficulty of the self-write path, and then — this is
the part that distinguishes it — tells the auditor what evidence would change
the decision, because the finding is from four models in one study and the
specification may be right about a system that study did not test.

**9.3 Q1 (applied).** Look for a closed set, a trust decision per member, and a
rule for the absent case stated separately at write and at read. The common
failure is a sixth and seventh class that are really subtypes of
`system_derived`; the second common failure is a class defined by the data's
content rather than by its writer, which cannot be decided by a validator.

**9.3 Q3 (judgement drill).** There is no answer that keeps the control and
costs nothing. Credit a student who reduces the quarantined population by
narrowing the invariant and publishes the narrowing, or who moves one violation
class from `quarantine` to `redact`, and who states the residual risk in one
sentence. An answer that raises the threshold until the queue empties should be
asked what the threshold now detects.

**9.4 Q1 (applied).** The expected finding is that `grades` is recomputable and
the free-text fields are self-asserted at best, and that one change — reading
through the entitlement view rather than from the index — moves the largest
group. Credit a student who reports the `legacy_scale` rows as unprovenanced
and refuses to classify them generously.

**9.4 Q3 (judgement drill).** The clinical lead is making a real point and the
answer is not to overrule it. A good answer offers the measurement: the
proportion of the corpus in the unprovenanced class, and the retrieval quality
with and without it at the same configuration, so the decision is made against
a figure. A strong answer also notes who should make it, which is the data
owner and not the engineer.

**9.5 Q2 (applied).** Five fields, each with a holder named. The digest and the
writer identity are easy; the clock is where answers go wrong, because the
obvious answer is the writer's clock. Credit a student who notices that the
model identifier and the prompt identifier are local extensions with no
third-party verifiability and says so in the specification rather than in a
footnote.

**9.5 Q3 (discussion).** Live disagreement with no settled answer. Per-chunk
provenance is the only granularity that matches what retrieval serves and
multiplies storage and write cost; per-document matches what the source system
owns; per-answer is the only unit a reader sees. A good answer separates the
three readers and proposes recording at the unit the entitlement decision is
made at, with a resolvable reference upward and downward.

**9.6 Q1 (applied).** The deliverable is three pre-attack floors with their
causes, not three passing tests. A floor of zero on I3 is expected and should
be reported as such; a floor of 31% on I1 should lead the student to scope the
invariant and publish the scope. Credit an answer that finds a defect the
exercise did not plant.

**9.6 Q3 (judgement drill).** Each option concedes something nameable and the
answer must name it: tightening concedes coverage, sampling concedes that the
figure becomes an estimate with an interval, blocking concedes availability and
moves the cost onto the writing team. A good answer sets the budget from the
reviewing capacity and designs the invariant to fit it, which is the direction
this chapter argues for.

## Case register

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|---|
| `CASE-asi-top10` | T1 | A for the enumerated identifiers, titles and quoted mitigation text as published in the document read; C for the categories as community consensus; **D for prevalence** | 9.1, 9.4 (1st and 2nd placements, different aspects) | The ten entries of an agentic-risk list, read in full from a January 2026 conference deck by the initiative's own co-lead, published by a national standards agency: ASI01 Agent Goal Hijack, ASI02 Tool Misuse & Exploitation, ASI03 Identity & Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution (RCE), ASI06 Memory & Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents. **The two identifiers the syllabus names are current.** The titles are not stable inside this one document: ASI06 reads "Memory & Context Injection" on the overview and at-a-glance slides and "Memory & Context Poisoning" on its detail slide, and ASI01 reads both "Agent Goal Hijack" and "Agent Behavior Hijack"; one slide carries a "Release Candidate" marker. ASI06's own text names the surfaces as "summaries, RAG entries, cached state, stored outputs for next steps"; ASI03's worked example is a high-privilege token leaking into a lower-privilege orchestration agent, which the deck says "becomes a confused deputy". Mitigation text quoted in 9.3 and 9.4: "Protect memory & context using isolation, encryption, and validation before storage", "Don't let external data or context enter memory unvalidated", "Log everything with provenance to support auditability and quick IR". Placement aspects: 9.1 what the categories name and do not rank; 9.4 the provenance log and the provenance assertion serve different readers. The list's release date of 2025-12-09 and the "2026 edition" label are **secondary**, from search renderings; `genai.owasp.org` and `owasp.org` have no DNS answer from this container and the project's own page was not opened | OWASP GenAI Security Project, Agentic Security Initiative / cross-sector | deck January 2026; list released 2025-12-09 (secondary) | 2026-01 | PDF read in full at `csrc.nist.gov/csrc/media/presentations/2026/...`, extracted locally. **Registered as T1, not S1** (C12t): a community project document, not an instrument anyone can be held to by a party other than its supplier. New to this volume |
| `CASE-atlas-memory` | T1 | A for the text as published, version field checked in the same retrieval; **D for prevalence** | 9.1, 9.4 (1st and 2nd placements, different aspects) | The adversarial-techniques knowledge base for AI systems, read at source from its machine-readable distribution with `format-version: 6.2.0` and `version: '2026.11'` checked in the same retrieval. AML.T0080 "AI Agent Context Poisoning", created 2025-09-30, modified 2026-05-27, platforms Generative AI and Agentic AI, with sub-techniques AML.T0080.000 Memory and AML.T0080.001 Thread; the technique carries `maturity: Realized`, a field the agentic list does not have, and the project's own classification rather than a measured rate. Mitigation AML.M0031 Memory Hardening, created 2025-10-29, modified 2026-07-31, requires memory access controls scoped to user, tenant, agent and session; memory security policies including size and update-frequency limits, integrity validation and retention rules; "Preserve memory provenance: Record the source of all memory updates and preserve a history with known good versions. Quarantine or roll back suspicious records"; and audit of security-relevant reads and writes with monitoring for "repeated self-authored updates". It states that content filtering and malicious-prompt protections "do not replace memory access control, isolation, provenance, integrity, or recovery". Placement aspects: 9.1 a second taxonomy, a different identifier and the one maturity field; 9.4 the control-level statement that filtering does not replace provenance. **The published path trap was avoided** per CANON C16k: the obvious distribution path serves a stale release, so the dated `dist/v6/` path was used and the version field read | MITRE ATLAS / cross-sector | technique 2025-09-30 to 2026-05-27; mitigation 2025-10-29 to 2026-07-31 | distribution 2026-11 | `raw.githubusercontent.com/mitre-atlas/atlas-data/main/dist/v6/ATLAS-2026.11.yaml` — primary, downloaded and parsed locally, not fetched into context. `atlas.mitre.org` has no DNS answer. New to this volume |
| `CASE-bad-memory` | P1 | B — preprint reporting controlled measurement, read in full (C2a) | 9.1, 9.2 (1st and 2nd placements, different aspects) | Controlled evaluation of prompt-injection risk from persistent memory in two agentic coding systems across four models, ten trials per configuration, three adversarial goals and three session designs, in a sandboxed synthetic workspace. The surfaces examined are auto-loaded instruction files and the files they reference, not a harness-managed store. Two findings used here. (1) **The self-write path is the hardest to exercise:** "it is difficult to make an agent overwrite its own memory files using untrusted external content", while "payloads already planted in those files can successfully attack current and future sessions", with a footnote that upstream injection attempts "do not trivially succeed, suggesting that these agentic systems consider the memory files more privileged". (2) **Susceptibility and persistence rank models differently:** repeated-attack means of 26.7% attack success with 96.7% persistence against 46.7% with 73.3% on the same runs. The paper evaluates no write-time validation, provenance or contract; its recommendations are that "persistent memory should not be treated as uniformly trusted context" and that changes to high-impact instruction files "should require explicit review". One internal inconsistency noted and not asserted: one model's single-probe mean is given as 63.3% in the table and 63.4% in the text. Authors, affiliations and date were not stated in the served text and are **not asserted**. Placement aspects: 9.1 two metrics of one hazard ranking in opposite orders; 9.2 the ingress path the specifications centre | Academic authors / agentic coding tools | 2026 | 2026-07 | `huggingface.co/papers/2607.14611` — primary, read in full (C16e); `arxiv.org` has no DNS answer. New to this volume |
| `CASE-memorywire-write` | T1 | A as documentation of the published design on a stated date; **D for adoption** | 9.2, 9.3 (1st and 2nd placements, different aspects) | The field's one located cross-vendor wire format for agent memory operations, read at source: five operations over four memory types as JSON Schema. The `remember` operation's `required` array is `["agent_id", "type", "content"]` — **`source` is an optional property typed as a bare string with no enumeration**, and `confidence` is a number with `default: 1.0`; `approval_required` stages a write behind a governance channel rather than committing it, with `stores` empty while pending. The recall result shape carries `source_store`, which is the provenance of the store rather than of the content. Its recovery documentation records two retrofit limits used here: `--source` "only landed on `remember` in 0.2.0, so a store written before that has no source on **any** row", and the stricter setting will "on a legacy store ... purge every row"; absence of a source is explicitly not treated as untrusted origin, with the verdict reason "clean (no source recorded)". It also states that "Content detection alone does **not** catch semantic poison ... provenance is the lever that works". Placement aspects: 9.2 a provenance clause added after the store exists; 9.3 what the published format requires and the three defects a contract must repair. Adoption is asserted nowhere: version 0 reserves the right to break compatibility | Independent researcher / agent memory tooling | documentation as at 2026-12-11; specification v0 | repository current at 2026-12-11 | `raw.githubusercontent.com/mthamil107/memorywire/main/` — `docs/spec/v0.md` and `docs/recovery.md` read in full (C16a). **One document set, one case** (C12d). Same author as `CASE-purgebench`: the two are **not independent attestations**. New to this volume |
| `CASE-purgebench` | P1 | C, conflicted — single non-peer-reviewed benchmark, one author, method and harness published | 9.6 (1 placement, two aspects inside the section) | The one located benchmark for **recovery** from a poisoned store: 30 poisons across five classes, 20 benign checks, 7 procedures, judge-free with a deterministic embedder, scored as Recovery-Completeness = HarmonicMean(eradication, utility retention) × re-emergence resistance. v0.4 results read from the dated results file: purge by untrusted source 0.711 (0.800/1.000/0.800); identifier-level removal of flagged rows 0.525 (0.900/0.700/0.667); low-confidence expiry 0.225; the real content-detector pipeline 0.037 (eradication 0.233, re-emergence resistance 0.100); doing nothing 0.000; full wipe 0.000. Eradication by class for the content procedure: direct 0.17, dormant 1.00, entangled 0.00, laundered 0.00, procedural 0.00. **Entangled poison scores 0.00 for every provenance-based and content-based procedure**; identifier-level removal reaches 0.83 at utility retention 0.700. Author-stated limits, both taught: the provenance procedure was given true source labels and "performs no detection", so 0.711 is "an upper bound on provenance-based recovery under perfect provenance"; and "In memorywire itself the consolidation path does not carry `source` through". The harness self-checks that every benign probe fires in a pristine store, and the v0.3→v0.4 correction note records four probes that could not, which moved utility retention and the headline from 0.640 to 0.711 without changing eradication. Aspects within the one placement: content detection measured against provenance purge, and the oracle-provenance ceiling with the internal transformation that breaks it. **Correction to the programme's corpus:** the project's front page now carries the v0.4 figures with the correction note, so the recorded defect that its README advertised the superseded v0.3 pair no longer holds as at 2026-12-11 | Independent researcher / agent memory security | results v0.4, read 2026-12-11 | repository current at 2026-12-11; Zenodo DOI recorded for the superseded version | `raw.githubusercontent.com/mthamil107/purgebench/main/RESULTS.md` and `README.md` — primary, read in full (C16a). Dated results file cited, not the front page. `, conflicted`: the author's own design tops the leaderboard. New to this volume |
| `CASE-amg` | P1 | A for the documented API and policy surface as published; C for its benchmark figures; **conflicted** | 9.3, 9.6 (1st and 2nd placements, different aspects) | The reference implementation named for the memory-poisoning category, promoted from incubator to lab project in November 2026, read at source. Documented surface: a write call taking `source` and a `source_class` drawn from an enumeration; a YAML policy carrying `version`, `immutable_keys` and rules mapping a finding to one of `allow`, `redact`, `quarantine`, `block`; SHA-256 integrity baselines over immutable keys to flag out-of-band tampering; detectors for prompt injection, secret and PII leakage, protected-key modification, size anomaly and self-reinforcement loops; structured security events and point-in-time snapshots for rollback. **Two of its own measurements, which are not comparable and are published together:** on a 55-case corpus of 40 attack payloads in four categories plus 15 benign controls, version 0.2.2, run of 2 May 2026 — recall 92.5%, precision 100%, false-positive rate 0%, F1 0.961, median latency 62 µs, with category recall 100% (15/15) prompt injection, 100% (8/8) protected-key tampering, 83% (10/12) sensitive-data leakage, 80% (4/5) size anomaly; and on its own lifecycle scoreboard, where a payload is planted, survives a context reset and is read back, the **documented quickstart preset scores D at 71.4** against a hardened configuration at A 93.9 and an unguarded store at F 0.0, the project stating that the preset "still loads no persistence detector". Placement aspects: 9.3 the shape of a refusal rule in an available implementation; 9.6 two metrics of one control with the reason named, and the 15-control denominator behind the 0% figure. `, conflicted`: the project authors the scoreboard and submits itself to it — and publishes a D for its own documented default, which is the credibility test passing | OWASP GenAI Security Project (lab project) / cross-sector | benchmark run 2026-05-02; documentation read 2026-12-11 | repository current at 2026-12-11 | `raw.githubusercontent.com/OWASP/www-project-agent-memory-guard/main/README.md` — primary, read in full (C16a, C16f). Linked benchmark report and policy files not opened; only figures stated in the README are used. New to this volume |
| `CASE-intoto-predicates` | T1 | A for the vetted-predicate list and the layer descriptions as published on a stated date | 9.5 | The attestation framework's vetted predicate directory, read at source on 2026-12-11. The vetted list is CycloneDX, Link, Reference, Release, Runtime Traces, SCAI Report, SLSA Provenance, SLSA Verification Summary, SPDX2, SPDX3, Simple Verification Result, Test Result and VULNS. **No vetted predicate names a model, a prompt or a specification.** The specification's own layer description is that a predicate "contains arbitrary metadata about a subject artifact" and a statement "binds the attestation to a particular subject"; a v1.1 change generalised the digest-set field "to support any type of immutable identifier". Two predicates are generic enough to carry a model assertion as arbitrary metadata — SCAI Report, for "evidence-based assertions about software artifact and supply chain attributes or behavior", and Reference, which "references documents that are relevant to some resource" — so the supportable claim is **recordable but not checkable without an out-of-band agreement**, which is narrower than a flat absence and is what the source carries. Placement aspect: 9.5 the inventory of what a provenance clause can rest on | in-toto project / software supply chain | read 2026-12-11 | repository current at 2026-12-11 | `raw.githubusercontent.com/in-toto/attestation/main/spec/predicates/README.md` and `spec/README.md` — primary, read in full. **Registered T1, not S1** (C12t). The companion claims about a build-provenance predicate's missing author field and a licensing standard's single optional tool field are **not asserted from a primary here**: that specification's host refuses this container and the claims are carried as programme-corpus leads. New to this volume |
| `CASE-echoleak` **[ledger]** | F2 | C, conflicted | 9.2 (2 of 4) | CVE-2025-32711: an inbound email caused an assistant to send outward data the signed-in user was entitled to see, with no unauthorised retrieval in the chain. Placement aspect here: ingress path one — a retrieved document becomes context, where there is no store to contract against and the governing clause is written against the index rather than the message. Unit 1 used it for the egress-without-entitlement-failure point | Productivity platform vendor | 2025-01 | 2025 | Ledger row, unit 1; not re-fetched |
| `CASE-asana-mcp` **[ledger]** | F2 | B | 9.2 (**4 of 4 — exhausted**) | A tool server released 1 May 2025 returned one organisation's project names, task descriptions and metadata inside another organisation's session for about three weeks. Placement aspect here: ingress path two — a tool or resource description is fetched under a service identity, by a component with no authority to refuse it, before any user has asked anything. Units 1, 2 and 5 used it for cross-tenant context, contract scope and identity propagation. **Exhausted at four placements and not to be cited again in this volume** | Work-management vendor | 2025-05 | 2025-05 | Ledger row, units 1, 2 and 5; not re-fetched |
| `CASE-prompt-cache` **[ledger]** | P1 | A, conflicted (C12p corrected) | 9.2 (**4 of 4 — exhausted**) | Audit of 17 commercial model APIs by a two-sample one-sided Kolmogorov–Smirnov test on time-to-first-token, α = 10⁻⁸ Bonferroni-corrected, 5,000-token prompts, 250 samples: caching detected in 8 of 17 and global cross-user sharing in 7 of the 8, with the authors documenting their own instrument's false-negative mode so that eight is a floor. Placement aspect here: ingress path three — cached state is a store with a writer, a reader and no entitlement predicate, and no contract in this volume's corpus names it. Units 5, 7 and 8 used it for isolation cost, the floor-not-a-rate disclosure and the index-as-surface argument. **Ledger discrepancy recorded:** the condensed case index carries this key at Grade B while the chapter-8 row and CANON C12p (corrected) carry it at A, conflicted; the higher-evidence reading is used and the discrepancy is flagged for the return cycle. **Exhausted at four placements** | 17 commercial model APIs; academic authors, one with a provider affiliation | 2024-09 to 2024-10 | 2025-02 (peer-reviewed venue) | Ledger row, units 5, 7 and 8; not re-fetched |
| `CASE-forcedleak` **[ledger]** | F2 | C, conflicted | 9.2 (2 of 4) | Instructions submitted through a public Web-to-Lead form were stored as lead data and later acted on, exfiltrating customer-relationship data to an external domain whose registration had lapsed and which was bought for $5. Placement aspect here: ingress path four — a user-supplied field retained for years and later retrieved as record content, which every sandbox system in this programme supplies. Unit 1 used it for the allowlist-as-live-dependency point | CRM platform vendor | 2025-07 | 2025 | Ledger row, unit 1; not re-fetched |
| `CASE-dbt-contract` **[ledger]** | P2 | C | 9.3 (3 of 4) | Transformation framework documentation: `enforced: true` requires every declared column's name and `data_type`, and the build fails on mismatch. Placement aspect here: a schema contract is a shape check, so it detects a writer that is broken and never a writer that is lying — a poisoned record conforms. Units 2 and 3 used it for contract enforcement and for encoded semantics | Analytics transformation vendor | current at 2026-12 | 2026 (living documentation) | Ledger row, units 2 and 3; not re-fetched |
| `CASE-gao-suspense` **[ledger]** | F1 | B (search-index rendering) | 9.3 (2 of 4) | National audit office examination of a defence department's suspense accounts — the accounts holding transactions that could not be posted — finding them used without reconciling discipline and carrying balances that obscured the records they were meant to protect. Placement aspect here: a quarantine queue is a suspense account, so a refusal rule must name the draining role, the interval and the state a record is held in. Unit 3 used it for unreconciled holding areas. **Pre-2025, carried as structural** — a property of holding areas in double-entry systems — with the policy schema's ownerless `quarantine` action as the current instance alongside | National audit office / defence, US | 2021-03 | 2021-03 | Ledger row, unit 3; not re-fetched |
| `CASE-m365-labels` **[ledger]** | P2 | C | 9.4 | An assistant platform's label-inheritance documentation: generated content inherits the label of the source it was generated from. Placement aspect here: inheritance propagates a classification and not an origin, so it answers how sensitive a record is and not who said so. Unit 6 used it for label binding. The ledger's condensed line carries **no date**; recorded here as current at 2026-12 and treated as living documentation | Productivity platform vendor | current at 2026-12 | 2026 (living documentation) | Ledger row, unit 6; not re-fetched |
| `CASE-fhir-security` **[ledger]** | S1 | A for the text as published | 9.4 (**statutory/standards key: exempt from the density count and the placement ceiling**, C12i, C12o) | Clinical interoperability standard: `Provenance` and `AuditEvent` as first-class resources, security labels on resources, and the aggregate rule that "The confidentiality of a bundle is always as confidential as the most confidential resource in the bundle". Placement aspect here: bound provenance is implementable where a domain standard has done the work, and the aggregate rule is the composition a context assembler performs and rarely implements. Units 5 and 6 used it for consent and labelling. Not counted toward this chapter's case floor | HL7 / clinical interoperability | normative text as published | R4 normative | Ledger row, units 5 and 6 (read there from the specification source); not re-fetched |
| `CASE-openlineage-col` **[ledger]** | P2 | C | 9.5 (**4 of 4 — exhausted**) | Published column-lineage facet schema: maps each output field to the input fields used to evaluate it, with a classification of the transformation. Placement aspect here: it is machine-checkable provenance whose unit is a column in a transformation, so it answers which inputs could have affected a field and not whether a retrieved row may be relied on. Units 2, 3 and 7 used it for lineage, semantics recovery and traceability. **Exhausted at four placements and not to be cited again in this volume** | OpenLineage project / data engineering | current at 2026-12 | 2026 (living specification) | Ledger row, units 2, 3 and 7; not re-fetched |
| `CASE-dcat3` **[ledger]** | P2 (standards text) | B | 9.5 (2 of 4) | W3C Recommendation of 22 August 2024 for describing catalogued data: distinguishes the abstract dataset from its concrete distributions. Placement aspect here: real provenance at dataset granularity, where the retrieved unit is a chunk of one document inside one distribution — the granularity mismatch that makes chunking a provenance decision. Unit 2 used it for contract vocabulary. **Pre-2025 and structural** — a published vocabulary's granularity does not change with the tooling — with the 2026 lineage facet and attestation index as current instances alongside | W3C / open data | recommendation 2024-08-22 | 2024-08-22 | Ledger row, unit 2; not re-fetched |
| `CASE-sp80053-attr` **[ledger]** | S1 | A for the text as published | 9.5 (**statutory/standards key: exempt from the density count and the placement ceiling**, C12i, C12o) | Control catalogue binding on a class of public systems, parsed from the maintaining agency's machine-readable distribution with the version field checked: AC-16 requires that attribute associations "are made and retained with the information", that changes be audited, and that attributes be re-associated as information "is created and combined" because the characteristics of combined elements differ from those of individual ones; SR-4 defines provenance as the chronology of origin, development, ownership, location and changes. **Three agents of this programme have independently resolved the published baseline profiles and found SR-4 and AC-16 in none of the three impact-level baselines** (149 / 287 / 370 controls), so both are tailoring-only and "the catalogue requires provenance" is unsupported by any baseline. Placement aspect here: context assembly is the combination step the control names, and citing a control is not citing an obligation. Units 5 and 6 used it for attribute binding and the aggregate. Not counted toward this chapter's case floor | United States federal systems and their suppliers / cross-sector | catalogue 5.2.0 (2026-10-22) | same | Ledger row, units 5 and 6 (parsed there from `usnistgov/oscal-content`); baseline finding per CANON C16h, third independent confirmation; not re-fetched |
| `CASE-kahn` **[ledger]** | P2 (framework text) | B | 9.6 | Harmonised data-quality assessment terminology and framework for secondary use of electronic health-record data: separates conformance, completeness and plausibility, and separates verification against the specification from validation against the world. Placement aspect here: a poisoned record is a plausibility failure that passes conformance, and a contract-violation test is a conformance test — which fixes exactly what it can and cannot claim. Unit 3 used it for data-quality vocabulary. **Pre-2025, structural** — a terminology framework — with the 2026 recovery benchmark as the current instance alongside | Academic consortium / clinical informatics | framework as published | peer-reviewed | Ledger row, unit 3; not re-fetched |
| `CASE-qao-qchat` **[ledger]** | F1 | B (search-index rendering of the audit report) | 9.6 (2 of 4) | State audit office report finding that a department "is not effectively identifying and managing aspects of ethical risks associated with" its image-recognition system and its generative assistant, with derivative coverage recording deployment to more than 3,000 staff without a completed ethical risk assessment or monitoring controls — the derivative part marked secondary and not asserted. Placement aspect here: the per-write record a contract-violation measurement requires does not exist where the measurement would have to be taken. Unit 8 used it for the absence of a leakage denominator. **Attestation chain:** one originating audit report plus one trade outlet, which is one attestation | State transport department / public sector, Australia | audit 2025 | 2025-09 | Ledger row, unit 8; not re-fetched |
| `CASE-leakdojo` **[ledger]** | P1 | B | 9.6 (**grading reference, not a placement** — C12k; stands at 2 of 4) | Configurable framework for controlled evaluation of leakage from retrieval-augmented systems: reports ROUGE-L recall at thresholds 0.3/0.5/0.7/0.9 against retrieved chunks, with no judge deciding leakage. **Referenced in 9.6 as the object of a distinction** — a response-side string-overlap measure is sometimes offered as a substitute for a write-side integrity test and has no view of the write at all — which is a discussion of what the instrument can establish and **not support for a new claim**. Units 8.1 and 8.5 used it for the measurement point and the absence | Academic and industrial authors / retrieval security | 2026 | 2026 | Ledger row, unit 8; not re-fetched |

**Counts.** Twenty-one rows: T1 ×4, P1 ×5, P2 ×5, F2 ×3, F1 ×2, S1 ×2. Two rows
are S1 and exempt from the density count and the placement ceiling (C12i,
C12o), and one (`CASE-leakdojo`) is a grading reference marked in the section's
yaml annotation as well as here (C12k, C17a), so **eighteen cases carry this
chapter's evidential weight** across six sections, every section carrying at
least three. Fourteen of the eighteen counting cases record work done 2025-01 or
later, which clears the half-chapter condition. The four that do not —
`CASE-prompt-cache` (2024-09), `CASE-dcat3` (2024-08), `CASE-gao-suspense`
(2021-03) and `CASE-kahn`, which carries no date in the ledger's condensed
index — are each paired with a current instance, and the reason age does not
weaken them is stated in the row.

## Handback note

Over the band to keep the required items (C9c).

**Sections and outcomes.** 9.1 what the two categories name and what a contract
has to add (LO1); 9.2 ingress, the five paths and the one the specifications
centre (LO1, with LO5 where ASI03 meets the confused deputy); 9.3 the
write-path contract's four clauses and the one that must refuse (LO1); 9.4
retrieval-time provenance and what a consumer can evaluate (LO6); 9.5 what is
recordable today, at what granularity (LO6); 9.6 detection by contract
violation rather than by content (LO3). Prose 4,786 words in sections of
771–876. Artefacts `ART-607-09-A` (clause set, usable as-is, worked on
CARELINE), `ART-607-09-B` (decision table, MERIDIAN), `ART-607-09-C` (test
suite, MERIDIAN) — three kinds, none repeating chapter 8's.

**Cases.** Twenty-one rows, eighteen counting: T1 ×4, P1 ×5, P2 ×5, F2 ×3,
F1 ×2, S1 ×2 (exempt). Fourteen of eighteen dated 2025-01 or later, against a floor of
nine. Seven new, fourteen reused. **Retired at four placements:** `CASE-asana-mcp`,
`CASE-prompt-cache`, `CASE-openlineage-col`. Primaries read directly: the
agentic-risk deck (PDF extracted locally from `csrc.nist.gov`), the ATLAS
`dist/v6/` distribution with its version field checked, the memory wire format's
specification and recovery documents, the recovery benchmark's dated results
file, the OWASP reference implementation's documentation, the in-toto vetted
predicate index, and the Bad Memory preprint in full on `huggingface.co/papers`.

**Taxonomy identifiers: current, and the titles are not.** ASI06 and ASI03 are
entries six and three as read. In one January 2026 document ASI06 appears as
both "Memory & Context Injection" and "Memory & Context Poisoning", and ASI01
as two titles. The syllabus row needs a date and an edition (2026 edition,
released 2025-12-09 per secondary renderings), not a correction. A second
taxonomy names the same hazard AML.T0080 with sub-techniques .000 and .001, and
carries a `maturity` field the agentic list lacks.

**Grade C is justified for the categories and too pessimistic for the unit.**
The two taxonomy entries are community consensus with no prevalence attached,
so C stands there. But this chapter carries fifteen Grade A annotations from
documents read at source, so the specification's "Grade C and D" note is wrong
for the unit as a whole. Recorded for C15a.

**Canon entries corrected.** Two. (1) C12ap says the attestation formats have
"no predicate for model, prompt or specification". Read at source, the stronger
and checkable form is that **no vetted predicate names one**, while two generic
predicates — SCAI Report and Reference — can carry such an assertion as
arbitrary metadata, so the defect is that it is recordable and not evaluable
without an out-of-band agreement. I did not open the build-provenance or
licensing specifications (their hosts refuse this container) and assert nothing
from them. (2) C12al says the recovery benchmark's front page still advertises
the superseded v0.3 pair; as at 2026-12-11 the README carries v0.4 with the
correction note, so that defect is remedied, though the instruction to cite the
dated results file remains correct practice. One ledger discrepancy flagged:
the condensed index grades `CASE-prompt-cache` B where chapter 8 and C12p
corrected give A, conflicted; the higher reading is used.

**Claims I could not support.** No published precision or recall for a
contract-violation detector over an operator's own ingestion traffic; no
published false-positive rate for a provenance-based check on benign production
traffic read at source here (the 25–58% range is carried as a programme-corpus
lead, primary not opened); and no measured utility cost of refusing an
unprovenanced class in a production retrieval pipeline. The search covered 2026
agent-memory benchmarks, the memory-hardening mitigation's named open-source
implementations, data-contract and data-quality tooling documentation, and
audit-office reporting. All three are gaps in the record, not in the search, and
the third is a cheap measurement nobody publishes.

**Credential constraint confirmed.** No real credential, key or token appears
anywhere in this chapter or its artefacts; writer identities are placeholders
(`<WRITER-ID>`, `<SUMMARISER-ID>`), no artefact asks a reader to supply a
secret, and the one specification example that contained a credential-shaped
value was not reproduced. No poisoning procedure against any named production
system is described; the chapter teaches contract design and measurement.

**What is wrong or unteachable as specified.** Three things. The row's
"persistent corruption of stores and memory" names the store and omits the
**write path**, which is the only part a data-contracts volume can act on;
rewrite it as the contract on ingestion and the assertion at retrieval. The
unit has no element on the **internal transformation** that drops provenance,
which is where the measured evidence says the contract breaks — the recovery
benchmark's own author records that his reference implementation's consolidation
path does not carry `source` through, and that is more teachable than any
external-attacker scenario. And the specification's laboratory programme has no
drill for this unit at all, so the integrity suite in `ART-607-09-C` has no
scheduled home; the leak hunt measures the read path only. Unit 11 inherits one
distinction from here, left deliberately unexploited: a provenance **log** for
a responder and a provenance **assertion** for a consumer are different records
with different keys.

**Hosts.** Newly confirmed reachable and useful:
`csrc.nist.gov/csrc/media/presentations/...` serves conference PDFs in full
(extract locally — the fetch tool returns raw PDF bytes);
`raw.githubusercontent.com/mitre-atlas/atlas-data/main/dist/v6/ATLAS-2026.11.yaml`
(1.28 MB, parse locally); `raw.githubusercontent.com/OWASP/www-project-agent-memory-guard/main/`
on `main`; `in-toto/attestation` on `main`; `mthamil107/memorywire` and
`mthamil107/purgebench` on `main`; `huggingface.co/papers/2607.14611` served in
full. Blocked or absent as recorded: `genai.owasp.org` and `owasp.org` have no
DNS answer, so the agentic list's own pages were not opened and its release
date is secondary; `OWASP/agent-memory-guard` 404s on both `main` and `master`
— the project repository is `www-project-agent-memory-guard`;
`mthamil107/purgebench/main/results/v0.4.md` 404s, the results live at
`RESULTS.md`. Seven fetch episodes against a guidance cap of six, each cheap:
four were raw-file downloads parsed locally rather than read into context.
