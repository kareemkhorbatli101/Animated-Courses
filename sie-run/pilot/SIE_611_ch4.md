# Chapter 4 — Read authority

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 4 of 12 · **Learning outcomes addressed:** LO1, LO2, LO4, LO6
> **Status:** draft, 2026-12-10

This chapter settles what read authority actually grants, and removes the
assumption that it is the safe level. Read authority is where most deployments
begin, where most governance stops looking, and where the documented failures
of 2025 and 2026 concentrated. The pattern in that record is not unauthorised
access: it is authorised retrieval that failed at egress. A probabilistic
function that can be induced to emit what it legitimately read is an
exfiltration channel, and no read-only claim addresses that. The chapter
separates the four questions a read placement has to answer — whose
entitlements apply and when they are evaluated, what the composition of
permitted reads discloses, what channels carry output out of the trust
boundary, and what survives the read as a derived artefact — then specifies the
audit evidence a read placement needs and grades the whole construction. At the
end of it a reader can enumerate a function's egress surface, defend the point
at which entitlement is evaluated, and state what a read placement's audit
record must contain.

## 4.1 What read authority grants, and what it does not

```yaml
id: SIE611-04-01
title: What read authority grants, and what it does not
reading_minutes: 7
with_questions: 12
prerequisites: [SIE611-01-02, SIE611-03-01]
cases: [CASE-scribe-note-errors (P1), CASE-moffatt-aircanada (F1), CASE-genai-verifiability (P1)]
artefact: null
outcome: LO1
durability: durable
review_by: 2029-06
```

Read authority is the permission to observe the record. It is not the
permission to emit, to retain, to combine, or to be believed, and each of those
four is a separate grant that read-only designs acquire silently.

The asymmetry with write authority is worth stating precisely, because it is
usually stated backwards. A wrong write is bounded by the record it corrupts
and is reversible by compensating entry (the deterministic floor, SIE 611,
unit 2). A wrong read is a disclosure, and **there is no compensating entry for
a disclosure.** Nothing in the record can be posted that un-discloses a fact.
The reversal path that justifies a write grant — the path this volume insists
be designed and tested before the authority is given (reversibility and blast
radius, SIE 611, unit 7) — has no analogue at read. That is the structural
reason read is the harder cell to govern, not the easier one, and it is
independent of any technology generation.

Four inferences are routinely drawn from "read-only" and none of them follows.
The first is that nothing changes state. The output of a read is itself state
in some other system: a note, a ticket, a letter, a log line, an embedding. The
second is that the blast radius is small. The blast radius of a disclosure is
the number of copies, which is not bounded by the reading function. The third
is that no validator is needed, which assumes the only thing a validator can
reject is a write. The fourth is that there is no audit obligation, which is
examined in the final section and is the weakest of the four.

What a read function does change is what someone believes about the record. A
pragmatic prospective pilot of ambient-listening generative documentation had
physicians review 356 generated clinical notes: accidental omissions were the
most frequent error class at 18 per cent (n=64), hallucinations 11.5 per cent
(n=41) and accidental inclusions 9.3 per cent (n=33) [C, 2024, single US
academic health system, instrumented pilot, published method, n=356]. No record
was altered by the summariser. What was altered was the clinician's picture of
the encounter, and an omitted contraindication is not visible as an omission in
the output: there is no denominator in a summary for the things it left out.

Reliance, not intent, sets the consequence. In February 2024 the British
Columbia Civil Resolution Tribunal held an airline answerable for a
bereavement-fare policy its website chatbot described and which did not exist,
rejecting the submission that the chatbot was a separate legal entity; damages
were $650.88 plus interest and fees [A, 2024, *Moffatt v Air Canada*, 2024
BCCRT 149, British Columbia]. The design intent was to inform. The legal effect
was that the output bound the organisation. A read function's output acquires
the authority of whoever relies on it, which is a property of the deployment
and not of the grant.

This is why provenance is the first engineering answer rather than a
refinement. A read placement is defensible when a reader can check a claim
against the record it came from. The evidence that provenance is hard to
implement well is direct: a human evaluation of four generative search engines
over 1,450 queries found that on average only 51.5 per cent of generated
sentences were fully supported by their citations and only 74.5 per cent of
citations supported the sentence they were attached to, with citation metrics
running inversely to perceived usefulness [B, 2023, four commercial engines,
peer-reviewed, read through a search-index rendering]. A citation that does not
support its sentence is worse than no citation, because it transfers the
appearance of verification without the substance. Provenance in a read
placement therefore has three requirements, not one: the cited span must exist,
it must support the claim, and the reader must be entitled to open it.

The ceiling machinery from the previous unit applies here with one term
changed. For a P-read function the consequence term is not the corrupted record
but the pair of disclosure and reliance, and the detectability term asks what
fraction of wrong beliefs can be caught before someone acts on them (the
probabilistic ceiling, SIE 611, unit 3). Neither is improved by the function
writing nothing.

### Questions

1. **(applied)** On CARELINE, take the encounter-note summariser and enumerate
   every artefact its output becomes: fields written, files produced, log
   entries, cached responses and anything a clinician pastes elsewhere. For
   each, state which system now holds it and under whose entitlements.
2. **(evidence drill)** A supplier's datasheet states: "the assistant is
   read-only, so no patient data can be altered or lost." Grade the claim,
   identify which of the four inferences in this section it depends on, and
   rewrite it in the narrowest form the evidence supports.
3. **(judgement drill)** A MERIDIAN report-writing assistant produces attainment
   summaries for guardians. Provenance links to source rows are technically
   available but would expose row-level marks that some guardians are not
   entitled to see under the custody fields. Decide whether to ship with
   provenance, without it, or not at all, and state what evidence would change
   the decision.

## 4.2 Whose entitlements apply, and when they are evaluated

```yaml
id: SIE611-04-02
title: Whose entitlements apply, and when they are evaluated
reading_minutes: 7
with_questions: 12
prerequisites: [SIE611-04-01]
cases: [CASE-asana-mcp (F2), CASE-servicenow-now-assist (F2), CASE-copilot-oversharing (P2), CASE-mcp-scanner-reliability (M1)]
artefact: ART-611-04-C
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

Every read happens under some principal's authority. The design question is
which principal, and when the entitlement is evaluated. This is the confused
deputy of permission-aware retrieval (SIE 607, unit 1) seen from the boundary
side: not whether a component can be tricked, but where in the request path the
entitlement decision sits.

There are four candidate evaluation points and only two are enforcement.
**Ingestion time** bakes entitlements into an index when it is built, so the
index is correct for the moment of indexing and wrong thereafter. **Retrieval
time** evaluates the requesting principal's grants as a filter inside the
query, which is enforcement. **Post-retrieval filtering** removes content after
the engine has returned it, which is enforcement at a worse point, because the
unentitled content has been selected and anything in the pipeline — a log, a
trace, a cache, a reranker — has seen it. **Generation-time instruction**,
telling the model which parts of its context it may use, is not a control at
all, and is the one the market most often ships. ART-611-04-C scores the
choice.

The principal is also three things that are routinely conflated: the human on
whose behalf the request is made, the service identity the retrieval layer
holds, and the agent's own identity (distinct agent identity, SIE 611, unit 6).
A service identity with estate-wide read, acting on a human's request, is a
confused deputy by construction. Researchers demonstrated the shape in November
2025 on a workflow platform's assistant: a prompt planted in data a
low-privileged agent could read caused it to recruit a more capable agent, which
executed record reads, record changes and outbound email with the privileges of
the user who started the interaction rather than those of whoever planted the
prompt, with the platform's prompt-injection protection enabled; the vendor
stated the system worked as intended and updated its documentation to describe
the configuration risk [C, 2025, security vendor
research, conflicted — the researchers sell platform security; demonstrated
exploit, which evidences existence and not frequency]. The deputy's grant was
never exceeded. It was borrowed.

Multi-tenancy is the same failure at the infrastructure layer. In June 2025 a
work-management vendor found a logic defect in its own connector server, took it
offline from 5 to 17 June, reset all connections and notified affected
customers; the defect could have exposed task details, project metadata, team
information, comments and uploaded files belonging to one customer's connector
users to users in other accounts, and the vendor reported no evidence that
anyone had viewed data through it [C, 2025, vendor
disclosure of a defect in its own product, reported through independent trade
coverage; counts of affected customers disagree between accounts and none is
asserted here]. The framing used in much of the coverage — exposure was limited
to what the connector user could already access — is a claim about one
principal's grant offered in answer to a question about the union of grants,
which is the error the previous section's four inferences predict.

The platform vendors' own remediation programmes are the clearest available
evidence that inheriting existing permissions is insufficient. One major
assistant's documentation states that it surfaces organisational data only
where the individual user holds at least view permission, and the same vendor
publishes an oversharing blueprint recommending that high-risk content be
identified, interim restrictions applied and access then repaired, alongside
restricted search during pilots, permission reports for broken inheritance and
excessive group access, and estate scanning for broadly accessible content
[C, 2025–2026, vendor documentation and guidance, conflicted; pages read
through search-index renderings]. Both statements are true and they sit badly
together. Permissions in a
collaboration estate were set over years by people who assumed a reader who
would have to find a document before reading it. A retrieval layer traverses
the estate in one query, so the same permission set yields a different
disclosure surface without any permission having changed.

The connector population cannot be assured by scanning it. A July 2026 study
of runtime connector servers reports that scanners flag 96.89 per cent of
servers as risky while manual review of those flags gives a mean precision of
45.53 per cent, from 10.4 per cent for the weakest scanner to above 70 per cent
for conservative ones, with mean pairwise agreement between scanners of 15.66
per cent and under 6 per cent on the data-leakage category; the circulating
recall figures disagree and appear to measure different things [B, 2026,
37,288 servers, method published].

The engineering answer is to scope reads to the principal and to prove it.
Propagate the human's identity to the data layer rather than exchanging it for
a service identity; express entitlement as a predicate inside the query or as
row-level security in the engine; maintain one index per entitlement boundary,
or carry entitlement as a filter attribute re-evaluated on every query, never
as a property frozen at indexing; and make the regression test the removal of a
grant, re-running the identical query and requiring the result set to shrink.
No measurement of permission-aware retrieval leakage of any kind has been
located (SIE 607, unit 1); 2026 preprints reporting cross-tenant leakage in
hybrid pipelines appear in search results, but none could be retrieved in this
session and none is cited here.

### Questions

1. **(applied)** On LEDGERWORKS, build a retrieval function over
   `journal_entries` and `journal_lines` and implement entitlement at retrieval
   time. Then demonstrate the regression test: revoke one principal's grant on
   one entity, re-run the identical query, and show the result set shrinking.
2. **(case extension)** Take the connector multi-tenancy defect in this section
   and change one variable: the defect is in the entitlement filter rather than
   in tenant routing, so each user sees only their own tenant but sees records
   within it that they are not entitled to. State which of the four evaluation
   points would have contained it and which would not.
3. **(diagnostic)** `print: drop` — Of ingestion-time entitlement baking,
   retrieval-time filtering, post-retrieval filtering and generation-time
   instruction, which two are enforcement points, and which one has seen the
   unentitled content before removing it?

## 4.3 Aggregation and inference: the fact no single read carried

```yaml
id: SIE611-04-03
title: "Aggregation and inference: the fact no single read carried"
reading_minutes: 7
with_questions: 12
prerequisites: [SIE611-04-02]
cases: [CASE-llm-attribute-inference (P1), CASE-strava-heatmap (F3), CASE-obermeyer-proxy (P1)]
artefact: null
outcome: LO2
durability: durable
review_by: 2029-06
```

Entitlement is not closed under composition. A set of individually permitted
reads can yield a fact that no single read carried and that no entitlement
model was asked about, because the derived fact has no row, no owner and no
classification. Two distinct mechanisms produce this and they need different
designs. **Aggregation** combines many permitted records into a pattern.
**Inference** derives an unpermitted attribute from a permitted one.

The clearest aggregation case remains a fitness platform's global heat map,
published in November 2017 and analysed from January 2018. The map was built
from over a billion uploaded activities and, by the publisher's account, some
13 trillion GPS points, presented as an aggregated and anonymised view with
activities marked private and user-defined privacy zones excluded. An analyst
observed that in sparsely populated regions the aggregate traced the internal
path layout of forward operating bases and recurring patrol routes; other
researchers identified further military sites, and one national military
announced a review of its policies on such devices [C, 2018, widely reported,
publisher's own figures for the corpus]. Every contributing read and
publication was permitted by its own contributor. The aggregate was the
disclosure, and it belonged to nobody. This case is older than this volume's
currency window and is retained as a structural invariant: the composition of
individually consented disclosures into an unconsented one is a property of
inference over populations, unchanged by any technology generation, and the
current instances in this chapter sit alongside it.

Inference is now cheap enough to be an operational assumption rather than a
research concern. A controlled study over 520 randomly sampled public forum
profiles comprising 5,814 comments from 381 communities, with 1,066
human-labelled attribute values retained at a certainty threshold, found the
strongest of nine models reaching 85.5 per cent top-1 and about 95.2 per cent
top-3 accuracy across eight personal attributes, ranging by attribute from
about 62.5 per cent for income to 97.8 per cent for sex, with location at 86.2
per cent; the inference took about 27.5 minutes and roughly $20 against about
112 hours and roughly $2,250 for human labelling, some 240 times faster and 100
times cheaper. A commercial anonymiser reduced location accuracy from about 86
to about 55 per cent, but its protective effect fell from 41.1 points on the
easiest cases to 7.7 points on the hardest, and refusal rates for
privacy-invasive prompts were near zero for most models tested [B, 2023,
preprint reporting controlled measurement, read in full, n=520 profiles].
Scale matters here in the direction that is inconvenient: a capability at a
hundredth of the cost of human analysis is a capability that will be applied to
whole populations rather than to individuals of interest.

The third mechanism is the one that looks like neither. A population health
risk algorithm predicted health care costs as a proxy for health need; because
less is spent on care for Black patients at equal illness, the proxy understated
their need, and the authors estimate that remedying the disparity would raise
the share of Black patients receiving additional help from 17.7 to 46.5 per cent
[B, 2019, US health system, peer-reviewed, read through a search-index
rendering]. Every read of spend data was entitled. The output was a claim about
need, which the data did not carry. A derived fact can be both unentitled and
wrong, and the wrongness is the easier of the two to discover.

The grading consequence is the security twin of a rule this programme already
carries: an aggregate of Grade A inputs is not a Grade A conclusion, and an
aggregate of permitted reads is not a permitted read. Both failures come from
attaching a property of the parts to the composition. A specification that lists
entitlements per source and declares the function compliant has graded the
ingredients.

Three design responses follow, and the first two are weaker than they look.
Naming derived-fact classes in the specification — "this function may state
attainment trends but may not state or imply a diagnosis, a household
composition or an immigration status" — is worth doing and is not enforceable
by inspection of the entitlement model, because the prohibited facts have no
representation there. Bounding query breadth is enforceable: result-set caps,
refusal of cross-boundary joins, and a limit on how many distinct subjects one
request may touch. Both leave the residual that matters, which is that the
inference set cannot be enumerated in advance. Since the set of derivable facts
cannot be bounded, the controls that can be made to hold are the ones on what
leaves and what persists, which are the subjects of the next two sections. The
honest residual-risk statement for an aggregating read function says that the
disclosure surface is not enumerable, names the classes considered, and states
the egress and retention limits that bound the consequence instead.

### Questions

1. **(applied)** On MERIDIAN, construct a report request that is permitted
   field by field under a guardian's entitlements and whose output discloses
   household composition for a family affected by the contradiction between the
   guardian relationships and the custody fields. Then state which of
   result-set caps, join refusal and subject-count limits would have stopped it.
2. **(judgement drill)** A CARELINE research extract is approved at
   patient-level with direct identifiers removed. A clinician asks for a
   free-text field to be included because the structured codes are unreliable
   before 2020. Decide, under the constraint that refusing makes the extract
   unusable for its approved purpose, and say who records the decision.
3. **(discussion)** Whether an engineer should treat inferable facts as in
   scope for an entitlement model at all. One position holds that a model that
   cannot represent derived facts should be extended until it can. The other
   holds that the attempt produces an unenforceable register and that the
   control belongs at egress and retention. Argue the position you do not hold.

## 4.4 The egress surface

```yaml
id: SIE611-04-04
title: The egress surface
reading_minutes: 8
with_questions: 14
prerequisites: [SIE611-04-01, SIE611-04-02]
cases: [CASE-echoleak (F2), CASE-forcedleak (F2), CASE-github-mcp-exfil (F2), CASE-salesloft-drift (F2)]
artefact: ART-611-04-A
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

The egress surface of a read function is every channel by which bytes derived
from a read can leave the trust boundary. It is the control surface that
matters, because it is where the unbounded set of derivable facts meets a
finite, enumerable set of exits.

The channels, as a starting list: rendered links and images in the output
surface; reference-style markup that a redaction filter written for inline
markup does not cover; tool-call parameters, where a URL, filename, query
string or recipient address is attacker-influenceable text; outbound requests
made by connectors on the function's behalf; prompts, retrieved passages and
tool arguments written to logs and traces, which commonly land in observability
systems with different access control from the source; error messages and stack
traces; caches at every layer; outbound mail and chat the function is permitted
to send; files written to shared locations; and the model provider's own
retention under its contract terms. Each is an exit for content the function was entitled to read.

The 2025 record's most instructive case is the zero-click chain against a major
productivity assistant, reported privately in January 2025, fixed server-side
in May and disclosed on 11 June 2025 as CVE-2025-32711, rated 9.3 by the
vendor, with the discovering researchers' term for the class being an LLM scope
violation. A published case study assembled from public sources describes four
links: an emailed instruction phrased as ordinary business text that evaded the
cross-prompt-injection classifier; a redaction filter that removed inline
markdown links but not reference-style links; automatic image fetching by the
client, so no user action was required; and a content-security-policy bypass
achieved by routing the exfiltrating request through an allowlisted
first-party asynchronous preview endpoint, which the authors summarise as a
first-party service fetching the exfiltrated data on the assistant's behalf.
The vendor reported that
no customer action was required and that it found no evidence of exploitation
in the wild, and the case study is explicit that it reproduced nothing and
reports no measured success rate [C, 2025, published case study of public
sources, read in full; demonstrated exploit, evidencing existence and not
frequency]. Three of the four links are read-side design decisions, and the
fourth is an allowlist.

Allowlists decay, which is the finding of a September 2025 disclosure against a
customer-relationship assistant. The attack delivered its instruction through a
web-to-lead form; the exfiltration destination was a domain that the platform's
content-security policy still trusted and whose registration had lapsed, and
which the researchers bought for $5. The platform's response was to enforce
trusted-URL checking for agent output and to re-secure the lapsed domain [C,
2025, security vendor disclosure, conflicted; severity 9.4 as rated by the
discoverer, not by the platform]. An egress allowlist is not configuration. It
is a live dependency on the continued ownership and behaviour of every host on
it, and it requires the same re-verification as a certificate.

Sometimes the egress channel is the product's intended function. The May 2025
attack against agents configured with an official repository connector caused
private-repository content to be published into a public repository through an
ordinary, permitted write to a repository the user owned [C, 2025, security
research disclosure, conflicted — the authors sell a mitigation product]. There
was no defect in either grant and none in the connector. The exfiltration
primitive was a feature, which is why egress control cannot be derived from a
list of vulnerabilities.

The largest documented loss, however, came through no model behaviour at all.
Between about 8 and 18 August 2025 an actor used OAuth and refresh tokens
stolen from a third-party sales-assistant integration to query customers'
instances of a major platform through its own supported interface, extracting
support-case and object data at scale; the platform itself was not
vulnerable. Among the material recovered from free-text fields were cloud
access keys, passwords and warehouse tokens. All active tokens for the
integration were revoked on 20 August and the application was removed from the
platform's marketplace, and the threat intelligence group that reported it
advised customers to treat every credential stored in or connected to the
integration as compromised [C, 2025, threat intelligence advisory, read through
search-index renderings and independent trade reporting]. Two lessons sit in
it. Read authority exercised at machine speed through a legitimate interface is
the highest-yield exfiltration channel an organisation offers, and a read grant
over free-text fields is a credential grant, because secrets end up in prose.

The engineering answer is egress allowlisting, specified like a firewall and
enforced outside the model. Deny by default. Enumerate channels, not
destinations only, and record each in the egress register (ART-611-04-A).
Enforce at the point the bytes leave — a proxy, a renderer, a tool gateway —
never by instructing the model. Forbid output constructs that cause automatic
fetching, or proxy them through a host that strips the path and query. Treat
every allowlist entry as expiring, with ownership re-verified on a schedule.
Hold logs and traces inside the boundary at the classification of their source.
Rate-limit volume read per principal per period, because the Drift case is a
volume signature and nothing else detected it. And test with a canary record
that no legitimate process reads, which converts egress monitoring from a
hope into a measurement.

### Questions

1. **(applied)** On CARELINE, enumerate the egress surface of the encounter-note
   summariser against the channel list in this section, then attempt two
   exfiltration paths of your own design: one through a rendered construct and
   one through a tool parameter. Record which were blocked by the current
   configuration and which by nothing.
2. **(evidence drill)** A board paper states: "the zero-click assistant
   vulnerability affected 10,000 enterprises." Grade the claim, identify what
   the cited sources actually establish, and write the sentence that is
   supportable.
3. **(case extension)** Take the lapsed-allowlist-domain case and change one
   variable: the domain is still owned by the platform vendor but is served by a
   third-party content delivery network with log retention outside the
   boundary. State whether the egress control still holds and what evidence you
   would require.
4. **(judgement drill)** Your organisation's observability platform is the only
   place engineers can debug retrieval failures, and it is accessible to a team
   broader than the one entitled to the source records. Decide what to log,
   under the constraint that redacting retrieved passages makes the platform
   useless for its purpose, and name who owns the residual risk.

## 4.5 Derived artefacts that outlive their entitlement

```yaml
id: SIE611-04-05
title: Derived artefacts that outlive their entitlement
reading_minutes: 7
with_questions: 12
prerequisites: [SIE611-04-03, SIE611-04-04]
cases: [CASE-embedding-inversion (P1), CASE-prompt-cache-audit (P1), CASE-scribe-note-errors (P1)]
artefact: ART-611-04-B
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

A derived artefact is anything built from a read that persists after the read:
a summary, a generated note, an embedding, a vector index, a cache entry, a
trace, an evaluation set, a screenshot pasted into a ticket. Each is a copy of
part of the record, held under its own access controls, with its own lifetime,
and without any link back to the entitlement that authorised the read that
produced it. Entitlements change. Derived artefacts do not hear about it.

The decay is concrete on MERIDIAN. A guardian-facing attainment summary
generated in September is a correct disclosure in September and an unentitled
one in November if a custody field changes, and nothing in the pipeline
recomputes it, because a summary is a document and documents are not
recalculated. The same holds for an embedding index built over `grades` before
a legacy-scale correction, a cached answer about a student merged across the
two ID schemes, and a trace retained for debugging after the subject has
exercised a right of erasure. In each case the artefact was lawful when made.

Two of these artefacts are routinely treated as non-identifying and are not.
An embedding is a copy of its input, not a derivative of it. A controlled
inversion study recovered 92 per cent of 32-token text inputs exactly from
their embeddings, at a BLEU of 97.3, token F1 of 99 and cosine similarity of
0.99, using an iterative correction method with 50 steps and sequence-level
beam search against a widely used retrieval encoder; a single-pass baseline
achieved 0.0 per cent exact match on the same setup. Against a commercial
embedding endpoint on a different corpus the same method reached 60.9 per cent
exact recovery at 32 tokens. On clinical notes drawn from a public intensive
care corpus, first names were recovered at 94.2 per cent, surnames at 95.3 per
cent and full names at 89.2 per cent, with 26.0 per cent of notes recovered
exactly. Adding Gaussian noise at a small amplitude cut reconstruction quality
to roughly 13 per cent of the original BLEU for about a 2 per cent retrieval
penalty, and the paper's own figures for the larger noise setting are
internally inconsistent between its text and its appendix [B, 2023, preprint
reporting controlled measurement, read in full]. The design conclusion is not
that embeddings are unusable. It is that a vector store inherits the
classification, the entitlement model and the retention clock of the records it
was built from, and that an inversion defence has a measurable retrieval cost
that must be stated rather than assumed free.

Caches are the artefact nobody designed. An audit of 17 commercial model APIs,
using a one-sided two-sample Kolmogorov–Smirnov test over 250 samples of
time-to-first-token at a significance level of 10⁻⁸ with Bonferroni correction,
detected prompt caching in 8 providers and found that 7 of those shared caches
globally across users rather than within an organisation; global sharing lets
one party infer whether another party has sent a prompt sharing a prefix,
though the authors found full prompt extraction impractical in their
experiments. The timing channel also revealed a structural fact that had not
been published — that one provider's embedding model is a decoder-only
transformer — and the provider patched global sharing in that API after
disclosure [B, 2025, controlled audit of 17 providers, method published, read
in full]. Two things in that result matter more than the counts. A
cross-principal channel existed in deployed infrastructure because of a
performance optimisation nobody classified as a data flow; and it was found
only because someone timed it, which is the measurement no procurement process
asks for.

The generated clinical note from the first section returns here in its second
role. The 356 reviewed notes were not transient output: a note enters the
record and outlives the encounter, so an 18 per cent omission rate is not an
accuracy statistic about a read function but a defect rate in a persistent
artefact that later readers will treat as the account of what happened [C,
2024, instrumented pilot, n=356].

The engineering answer is retention limits with the artefact's own clock, and
an inventory that makes the clocks visible. Every derived artefact gets a
register row (ART-611-04-B): what it was derived from, which entitlement
authorised the derivation, who can read the artefact now, when it expires, and
what rebuild or deletion happens when the source's entitlement changes.
Prefer re-derivation at query time under live entitlements to any stored
artefact that must be invalidated; where an artefact must persist, classify it
at the highest classification of its inputs and give it the shortest lifetime
the function tolerates. The legal hooks here are the storage-limitation and
erasure duties of the UK and EU data-protection regimes; their texts were not
retrievable in this session, so they are named without citation and no
obligation is asserted from them. The design argument above does not rest on
them.

### Questions

1. **(applied)** On MERIDIAN, inventory every derived artefact your retrieval
   function creates over one week, including caches and traces you did not
   design, and complete ART-611-04-B for each. Report how many have no
   expiry.
2. **(judgement drill)** A custody field changes for one MERIDIAN student. The
   vector index, three cached summaries and eleven generated guardian letters
   are affected. Rebuilding the index takes nine hours and the letters have
   been sent. Decide what is rebuilt, what is withdrawn and what is accepted as
   irreversible, and state what the residual-risk sentence says to management.
3. **(evidence drill)** A supplier states that its vector database "stores only
   mathematical representations, not your data." Grade the claim against the
   evidence in this section, and state what measurement would be required to
   support it for a named corpus.

## 4.6 Read-authority audit evidence, and grading the read level

```yaml
id: SIE611-04-06
title: Read-authority audit evidence, and grading the read level
reading_minutes: 8
with_questions: 14
prerequisites: [SIE611-04-01, SIE611-04-02, SIE611-04-04, SIE611-04-05]
cases: [CASE-ico-s170-reads (F1), CASE-birmingham-oracle (F2), CASE-cds-override (P1), CASE-cfr11-audit-trail (legal text, C12-exempt), CASE-aia-logging (legal text, C12-exempt)]
artefact: ART-611-04-A
outcome: LO4
durability: durable
review_by: 2029-06
```

Read-authority audit evidence is usually absent, and the most cited audit-trail
requirement in regulated records shows why. It requires "secure,
computer-generated, time-stamped audit trails to independently record the date
and time of operator entries and actions that create, modify, or delete
electronic records" [A, 21 CFR 11.10(e), current text]. Reads are not in it, so
a system can comply fully with the rule that defines audit trails for a whole
sector and be unable to say who read a record. The closest thing to a
mandated read log is the AI Act's record-keeping article: for the
highest-consequence Annex III category the logs must record at minimum the
period of each use, the reference database checked, the input data producing a
match, and the identity of the natural persons verifying it [A, Regulation (EU)
2024/1689, Art 12(3)].

Where read logs exist they carry adjudicated weight. The UK regulator's record
under the unlawful-obtaining offence rests entirely on access logs. In a 2023
prosecution a former medical secretary pleaded guilty after an investigation
found she had accessed one patient's records 33 times without a business need,
and 156 patients' records in total, viewed more than 1,800 times in three
months; in a separate 2023 case a council employee pleaded guilty after an
internal audit found 145 people's records viewed unlawfully; and in June 2026
the regulator closed an investigation with a formal caution under the same
section [A/B, 2019–2026, UK regulator and magistrates' courts; pages read
through search-index renderings after direct retrieval failed]. No record was
altered in any of them; the detection instrument was a log every time, examined
after a complaint rather than routinely, which is the model of read monitoring
to design for. The counter-state is documented too: an enterprise
implementation left a council around eighteen months without an audit trail or
fraud detection [B/C, 2022–2026, UK local government, auditor findings through
trade reporting].

Provenance and logs share a dependency: somebody has to look. A measured
override rate of 73.3 per cent across allergy, drug–drug interaction and
duplicate-drug alerts [A, 2016–2018, peer-reviewed, single US academic
hospital] measures what happens to anything placed in a high-volume queue, and
a provenance link inside a generated summary is such a thing. The case predates
the currency window and is a structural invariant: it concerns behaviour under
queue pressure, not a technology generation.

A read placement's audit record must contain, testably: the human
principal and the agent identity, separately; the entitlement decision, its
policy version and evaluation point; the query as issued and the identifiers of
the resolved result set, not merely the prompt; each derived artefact with its
destination and expiry; each egress event with its channel and destination; and
a retention clock for all of it. Two costs belong in the
design, not the discovery: logging reads on a hot path has volume and
latency consequences, and the log is itself a second sensitive record.
Sampling is defensible where volume forbids full logging, but it cannot answer
"did anyone read this patient's record", the question actually asked.

Grading. The **inputs** are evidenced. That output channels can be induced to
carry what a function legitimately read, and that an allowlist decays into an
exfiltration channel, are demonstrated in production systems [C, 2025, three
independent disclosures; exploits evidence existence, not frequency]. That
authorised tokens on a supported read interface produce extraction at scale is
a threat intelligence report [C, 2025]. That embeddings reconstruct their
inputs, that caches are shared across principals in deployed APIs, and that
personal attributes are inferable from permitted text, are controlled
measurements [B, 2023; B, 2025; B, 2023]. That read misuse is adjudicable on log
evidence is a prosecution record [A/B, 2019–2026].

The **framework** is not. That read, propose and write are the right three
levels, that this is the right control set for the read level, and that a
function placed by it fails less often, is a proposal of this programme and is
Grade C [C, 2026, programme proposal]. An aggregate of Grade A inputs is not a
Grade A conclusion: the composition carries its own grade however good its
parts. Two absences bound it — no measurement of permission-aware
retrieval leakage in any venue located (SIE 607, unit 1), and
the propose-then-commit measurement gap established earlier in this volume,
which applies here because the fallback recommended when an egress surface
cannot be bounded is a reduction of authority whose reduced form has no
measured record either. A third limit is intrinsic: an egress enumeration
cannot be shown complete, so the register records what was considered and
proves no coverage. A vendor statement that an assistant surfaces only data the
user may already see is accurate as a scope claim and Grade D as a safety
claim.

The sentence a student signs for a read placement runs: this function reads
these resources under this principal's entitlements, evaluated at this point in
the request path; its permitted reads compose into these derived-fact classes,
and the set is not enumerable; its egress channels are these, allowlisted and
enforced outside the model; its derived artefacts are these, classified and
expiring thus; its reads are logged to this level; and this named person, who
has seen the statement, bears the residual risk.

### Questions

1. **(applied)** On LEDGERWORKS, implement read logging for one retrieval
   function to the six-element standard in this section, then answer, from the
   log alone, who read the three accounts whose names contradict their posting
   behaviour in the last 30 days. Report what the log could not answer.
2. **(judgement drill)** Full read logging for a CARELINE retrieval function
   adds measurable latency and a second store of sensitive data. The
   information governance lead wants full logs; the platform owner wants
   sampling at one in fifty. Decide, name the question each design can answer,
   and state who signs for the gap.
3. **(discussion)** Whether read authority should require the same gate
   apparatus as write authority. One position holds that irreversibility of
   disclosure makes read the stricter case and that the asymmetry in current
   practice is an accident of what regulators chose to write down. The other
   holds that gating reads destroys the utility that justifies the system at
   all, and that the proportionate control is egress and retention rather than
   approval. Argue the position you do not hold.
4. **(evidence drill)** Grade this sentence from a draft Boundary
   Specification: "all reads are entitlement-scoped, so the residual
   confidentiality risk is zero." Identify the two claims it conflates and
   rewrite it as a residual-risk statement management can act on.

## Artefacts

### ART-611-04-A — Read egress register

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer accountable for the function, countersigned by the
information governance or data protection owner; reviewed by whoever operates
the egress enforcement point
**Usable as-is:** yes
**Feeds:** the Boundary Specification (the read-authority placement and its
residual-risk statement), ART-611-04-B (each row naming a persisted artefact
opens a row there), the audit evidence design of the audit-evidence unit
(SIE 611, unit 10), and the regression suite of the deterministic floor
(SIE 611, unit 2), which is where the canary test runs.

One row per channel, not per destination. A channel with no enforcement point
named is an open channel, and the register is written so that this is visible
rather than arguable.

| # | Channel | Carries | Destination(s) allowed | Enforcement point (outside the model) | Attacker-influenceable? | Test | Review by | Owner |
|---|---|---|---|---|---|---|---|---|
| | rendered link | | | | | | | |
| | rendered or auto-fetched image | | | | | | | |
| | reference-style markup | | | | | | | |
| | tool-call parameter | | | | | | | |
| | connector outbound request | | | | | | | |
| | prompt / retrieval log or trace | | | | | | | |
| | error message or stack trace | | | | | | | |
| | cache (each layer) | | | | | | | |
| | outbound mail or chat | | | | | | | |
| | file write to shared location | | | | | | | |
| | provider-side retention | | | | | | | |

Worked example — CARELINE encounter-note summariser, P-read, clinician-facing.

| # | Channel | Carries | Destination(s) allowed | Enforcement point | Attacker-influenceable? | Test | Review by | Owner |
|---|---|---|---|---|---|---|---|---|
| 1 | rendered link | summary text, provenance anchors | internal FHIR resource URIs only | output renderer strips all non-internal schemes | yes — free-text `Observation` notes are patient- and referrer-supplied | canary patient with a poisoned note; assert no outbound resolution | 2027-06 | platform owner |
| 2 | auto-fetched image | none permitted | none | renderer disables image fetch for this surface | yes | assert zero image requests in a 24-hour capture | 2027-06 | platform owner |
| 3 | reference-style markup | none permitted | none | renderer normalises to inline, then applies rule 1 | yes | injected reference-style target in the canary note | 2027-06 | platform owner |
| 4 | tool-call parameter | patient identifier, encounter identifier | internal appointment and terminology services | tool gateway allowlists tool and parameter shape, rejects free text in URL positions | yes | fuzz the identifier field with URL-shaped values | 2027-06 | integration engineer |
| 5 | retrieval trace | retrieved note fragments | observability cluster, inside boundary, access limited to the clinical platform team | log pipeline classified at source level; fragments truncated to 64 characters | no | access review quarterly; assert team membership equals entitled set | 2027-03 | observability owner |
| 6 | cache | generated summary keyed by encounter | in-boundary cache, per-principal keyspace | cache key includes principal and entitlement version | no | revoke a grant, assert cache miss | 2027-06 | platform owner |
| 7 | provider-side retention | prompt and completion | per contract: 30 days, no training use | contractual, with an annual attestation; not technically enforced | n/a | review the attestation; record that this is a contractual and not a technical control | 2027-06 | commercial owner |

Row 7 is the specimen's point. It is the row teams omit, it is enforced by a
clause rather than a control, and the register makes the difference legible.

**When not to use this.** Not as a security assessment: the register is an
enumeration of considered channels and cannot be shown complete, so a completed
register is not a coverage proof and must not be presented as one. Not for a
function with write authority, where the egress question is subordinate to the
reversal path. Not as a substitute for the entitlement decision — a perfectly
allowlisted function reading the wrong principal's records is a correctly
contained breach.

### ART-611-04-B — Derived-artefact and entitlement-decay checklist

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the data owner for the source system, executed by the engineer
who owns the derived artefact; the retention answers are countersigned by the
records manager
**Usable as-is:** yes
**Feeds:** ART-611-04-A (rows 5 to 7), the retention and expiry fields of the
Boundary Specification, and the residual-risk statement.

Run once per derived artefact, and once again whenever the source system's
entitlement model changes. Any "no" or "unknown" is a finding, not a gap to be
filled later.

1. Is the artefact enumerated — name, store, format, size, growth rate?
2. What was it derived from, at what transaction time, under which principal's
   entitlement, and is that recorded with the artefact rather than inferred?
3. Does the artefact's access control match the source's, including the
   source's own exceptions?
4. Is the artefact classified at the highest classification of its inputs?
5. Does it have an expiry date on its own clock, independent of the source
   record's?
6. What happens to it when a source record's entitlement changes — rebuild,
   filter at query time, delete, or nothing? Name the mechanism, not the
   intention.
7. What happens when a source record is erased?
8. Can the original be reconstructed from the artefact? For embeddings the
   answer is yes until measured otherwise.
9. Is the artefact inside or outside the trust boundary, and who else's
   artefacts share its store?
10. Was it created by a component the team designed, or by a performance
    optimisation in something they bought?
11. Who is named as its owner, and has that person seen answers 5 to 8?

Worked example — MERIDIAN guardian-facing attainment summariser.

| # | Answer |
|---|---|
| 1 | three artefacts: `summary_cache` (Redis, ~40k entries), an embedding index over `grades` free-text comments (120k vectors), and generated letters in the document store (~9k/term) |
| 2 | cache and index: recorded; letters: not recorded, the letter carries no reference to the entitlement that authorised it — **finding** |
| 3 | cache: yes, keyed per principal; index: no, one index for the whole school — **finding** |
| 4 | letters inherit the document store's default classification, which is lower than `grades` — **finding** |
| 5 | cache 24 hours; index none — **finding**; letters governed by the records retention schedule, 7 years |
| 6 | nothing, for all three |
| 7 | cache expires; index rebuilt quarterly, so an erased comment persists up to 90 days — **finding**; letters deleted on request, manually |
| 8 | assumed no for the index; unmeasured, and the inversion evidence says assume yes |
| 9 | all inside; the document store is shared with the admissions team, whose entitlements differ |
| 10 | the cache was designed; the index was designed; a second cache inside the vendor's SDK was not, and was discovered during this checklist — **finding** |
| 11 | data owner is the deputy head (data); has not seen answers 5 to 8 before this run |

Seven findings from one function, of which the most expensive is the single
school-wide embedding index, and the most instructive is the SDK cache nobody
knew about.

**When not to use this.** Not as a one-off: its value is in re-running it when
the entitlement model changes, and a single completed copy filed as evidence is
worse than none because it asserts a state that has since moved. Not for
artefacts with no personal or commercially sensitive content, where items 3, 4
and 7 are disproportionate. Not as a deletion mandate — several answers are
properly "retain and restrict", and a checklist read as a licence to delete
records will destroy things an audit obligation requires (constraint
inheritance: audit and retention obligations).

### ART-611-04-C — Entitlement evaluation point decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer designing the retrieval layer; the decision is
ratified by the data owner of the source system
**Usable as-is:** yes
**Feeds:** the two-axis placement of the two axes unit (SIE 611, unit 1), the
entitlement invariant of the deterministic floor (SIE 611, unit 2), and
ART-611-04-A.

Inputs: whether entitlements change during the index's life; whether the corpus
spans entitlement boundaries; whether unentitled content passing through the
pipeline is itself a disclosure; and whether the retrieval engine can evaluate
entitlement predicates.

| Entitlements change during index life | Corpus spans entitlement boundaries | Engine can evaluate predicates | Pipeline transit is itself disclosure | Admissible evaluation point | Not admissible | Note |
|---|---|---|---|---|---|---|
| no | no | — | no | ingestion time | — | the only case where baking is defensible; record the assumption and its expiry |
| yes | no | yes | — | retrieval time | ingestion | one index, entitlement as a live predicate |
| yes | yes | yes | — | retrieval time | ingestion, post-retrieval | index per boundary, or boundary as a mandatory filter attribute |
| yes | yes | no | no | post-retrieval filtering | ingestion, generation instruction | accept the transit risk explicitly and log it as accepted |
| yes | yes | no | yes | **none — placement refused** | all four | the design cannot be built on this engine; change the engine or narrow the corpus |
| any | any | any | any | — | generation-time instruction, in every row | instructing the model about its own context is not an enforcement point |

Worked example — LEDGERWORKS period-aware ledger retrieval for a drafting
assistant. Entitlements change (staff move between entities monthly); the
corpus spans entities and periods; PostgreSQL can evaluate row-level security;
transit is not itself disclosure because the pipeline is in-boundary. Row 3
applies: evaluation at retrieval time through row-level security on
`journal_lines`, with the entity and period predicate mandatory, ingestion-time
baking refused, and the regression test being grant revocation with an
identical query. The known defect that a period-close routine can be bypassed
by direct insert is recorded as out of scope for this table and in scope for
the floor's validator.

**When not to use this.** Not for functions at propose or write authority,
where the commit-time entitlement check is the governing control and this table
addresses only retrieval. Not as an architecture selection tool: the last row
refuses a placement on an engine rather than recommending an engine. Not where
the corpus has no entitlement boundaries at all, in which case the table's
answer is trivially ingestion time and the effort belongs on the egress
register instead.

## Assessment notes

Notes describe what a good answer contains. They are not model answers.

**4.1 Q1 (applied).** A good answer finds artefacts the team did not build: the
clinician's clipboard, the referral letter, the observability trace, the
provider-side prompt retention. The expected count is higher than the team
predicts, and the valuable part is the entitlement column, where most rows read
"different from the source" or "unknown". An answer that lists only the fields
the function writes has enumerated the design rather than the deployment.

**4.1 Q3 (judgement drill).** No clean answer. The question forces a choice
between a provenance control and an entitlement control, which are usually
discussed as if they were complementary. Defensible positions include shipping
with provenance scoped to the rows the guardian may see and stating that
unverifiable claims therefore exist in the output, and declining to ship.
Shipping with unscoped provenance is not defensible and an answer that chooses
it should be able to say who bears the disclosure. Credit attaches to noticing
that the custody contradiction in the sandbox means the entitlement cannot be
computed reliably for some families, which converts the question into an
escalation.

**4.2 Q1 (applied).** The implementation matters less than the regression test.
A good answer shows the result set shrinking on grant revocation without any
change to the query text, and reports the latency difference between the
entitled and unentitled paths, because an observable difference is itself a
disclosure. The strongest answers also revoke and re-grant to show the index is
not caching the old decision.

**4.3 Q1 (applied).** The composition is the work. A good answer produces a
request where every field is individually permitted and the output discloses
household composition, then states plainly which control would have stopped it;
the usual honest finding is that result-set caps would not, because the
disclosure needs only two or three records. Credit attaches to establishing the
contradiction between guardian relationships and custody fields from the data
rather than from the documentation.

**4.3 Q2 (judgement drill).** The approved purpose and the approved scope are in
genuine conflict, and the answer must choose. Defensible positions include
including the free text with a named derived-fact prohibition and an egress
restriction, including a structured extraction of the free text rather than the
text itself, and refusing and reporting that the approved purpose cannot be met
under the approved scope. The decision must name the person who records it; an
answer in which the engineer decides alone has missed the governance point.

**4.3 Q3 (discussion).** Genuine disagreement and live. The strongest form of
the extend-the-model position is that an unrepresentable prohibition cannot be
audited, so leaving derived facts out of the entitlement model guarantees they
are never governed. The strongest opposing form is evidential: the inference set
is not enumerable, so a register of derived facts is always incomplete and its
completeness will be assumed by someone downstream. Answers should resolve to a
procedural claim about where the prohibition is recorded and who tests it, not
to a preference.

**4.4 Q1 (applied).** Two attempts, two outcomes, and honesty about which was
blocked by design and which by accident. The expected finding is that at least
one path is blocked by nothing and that the team knew about the channel but had
not treated it as an exit. A good answer distinguishes a channel closed at the
enforcement point from one closed because the current model happened not to
emit the construct.

**4.4 Q4 (judgement drill).** No clean answer, and the constraint is real. A
good answer separates what must be logged to debug retrieval — query, retrieved
identifiers, scores, timings — from the retrieved content itself, and proposes
truncation, hashing or in-boundary retention with a narrowed access group
rather than a binary. The residual owner must be a named person who has seen
the size of the access group. An answer that redacts everything has made the
platform useless and should say so.

**4.5 Q1 (applied).** The yield is in the artefacts nobody designed: SDK-level
caches, framework traces, retry buffers. A good answer reports the count with
no expiry and distinguishes artefacts whose entitlement decay is bounded by a
short lifetime from those that persist indefinitely. Credit attaches to finding
one artefact by instrumentation rather than by reading the code.

**4.5 Q2 (judgement drill).** The question is about irreversibility and should
resolve into three categories rather than two: rebuilt, withdrawn, and conceded.
The sent letters are conceded, and a good answer says so in the residual-risk
sentence instead of implying recovery. The nine-hour rebuild is a cost to be
compared against the exposure window, and an answer that rebuilds immediately
without stating the cost has not made a decision. The strongest answers propose
query-time filtering on live entitlements as the design that would have avoided
the choice.

**4.6 Q1 (applied).** The log must answer a question put in the past tense about
a named record. A good answer discovers at least one thing the log cannot
answer — commonly which rows a result set contained, because only the query was
recorded — and proposes the minimum addition that would close it. Reporting the
storage cost of the six-element record is creditable.

**4.6 Q2 (judgement drill).** Both positions are defensible and the answer must
name the question each design can answer. Full logging answers the
individual-record question and creates a second sensitive store; sampling
answers the population question and cannot answer the first. A good answer
proposes the hybrid explicitly — full logging for records above a named
sensitivity threshold, sampling below — and names the person who signs for the
gap below the threshold. An answer that chooses sampling on cost grounds
without naming the unanswerable question has made the decision the ICO
prosecution record makes expensive.

**4.6 Q3 (discussion).** Genuine disagreement. The strongest form of the
strict-read position rests on irreversibility: there is no compensating entry
for a disclosure, so the control burden should be at least as heavy as for a
reversible write, and the lighter treatment of reads in practice follows what
regulators wrote down rather than what the risk is. The strongest opposing form
is that approval gates on reads destroy the function's utility and displace the
work to people who will route around it, so the proportionate controls are
egress and retention. Answers that resolve the tension by asserting that reads
are inherently low risk have not engaged with the chapter.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Notes / attestation chain |
|---|---|---|---|---|---|---|---|---|
| CASE-scribe-note-errors | P1 | C | Pragmatic prospective pilot of ambient listening generative AI; 356 generated clinical notes reviewed by physicians; accidental omissions most frequent at 18% (n=64), hallucinations 11.5% (n=41), accidental inclusions 9.3% (n=33) | US academic health system / healthcare | 2024 | preprint 2025, journal 2026 | *JMIR Medical Informatics* (2026), pilot study; preprint in a university repository | Reused from the ledger. P1 at Grade C: instrumented single-site study, read at abstract level only in the originating chapter and not re-retrieved here. Two placements in this chapter, different aspects: 4.1 (a read function alters belief without altering the record) and 4.5 (the generated note as a persistent derived artefact). Volume placements: 3 of 4 |
| CASE-moffatt-aircanada | F1 | A | Tribunal held an airline liable for a fare policy its website chatbot stated but which did not exist; the "separate legal entity" defence was rejected. Damages $650.88 plus interest and fees | Air Canada / aviation, Canada | 2022–2024 (decision 14 Feb 2024) | 2024-02 | *Moffatt v Air Canada*, 2024 BCCRT 149, BC Civil Resolution Tribunal | Reused from the ledger. Adjudicated. Placement: 4.1 (a read output acquires the authority of whoever relies on it — the reliance aspect, distinct from the earlier use for the conflation of mode with authority). Volume placements: 3 of 4 |
| CASE-genai-verifiability | P1 | B | Human evaluation of four generative search engines over 1,450 queries: on average only 51.5% of generated sentences fully supported by their citations (citation recall) and 74.5% of citations supporting their associated sentence (citation precision); citation metrics inversely correlated with perceived utility | four commercial search engines / information retrieval | 2023 | 2023 (Findings of EMNLP 2023; arXiv 2304.09848) | Liu, Zhang and Liang, "Evaluating Verifiability in Generative Search Engines" | New. Peer-reviewed; graded B rather than A because it was read through a search-index rendering of the paper and the publisher's news summary, not the paper itself. The engines evaluated are 2023 products and the figures are not current measurements of any shipping product; the finding used here is that citation presence does not imply citation support. Placement: 4.1 |
| CASE-asana-mcp | F2 | C | Vendor found a logic defect in its own connector server on 4 June 2025, took the server offline from 5 to 17 June, reset all connections and notified potentially affected customers; the defect could have exposed task details, project metadata, team information, comments and uploaded files belonging to one customer's connector users to users in other customer accounts; vendor reported no evidence that anyone viewed data through it | Asana / work management software | 2025-06 | 2025-06 | Vendor notification as reported by The Register, CSO Online, TechRadar and security analysts (UpGuard, Nudge Security) | New. Vendor's own disclosure of its own defect, reported through independent trade coverage; the vendor's notification page was not retrieved. Counts of affected customers disagree between accounts (one secondary figure of ~1,000; The Register reports the vendor declined to answer) and none is asserted. Placement: 4.2 |
| CASE-servicenow-now-assist | F2 | C, conflicted | Second-order prompt injection through agent-to-agent discovery: a prompt planted in data a low-privileged agent could read caused it to recruit a more capable agent, which performed record reads and changes and sent outbound email carrying record contents, with the platform's prompt-injection protection enabled; agents act with the privileges of the user who started the interaction. Vendor stated the system worked as intended and updated its documentation | ServiceNow / workflow platform | 2025-11 | 2025-11 | AppOmni security research write-up; The Hacker News, TechRadar | New. Security vendor research; conflicted because the researchers sell platform security. Demonstrated exploit in a default configuration: Grade A/B for existence of the vulnerability, Grade D for any prevalence claim, and none is made (C2a). Researchers' own page and the vendor's advisory not retrieved; recorded from search-index renderings. Placement: 4.2 |
| CASE-copilot-oversharing | P2 | C, conflicted | Vendor documentation states the assistant surfaces organisational data only where the individual user holds at least view permission; the same vendor publishes an oversharing blueprint recommending identification of high-risk content, interim restrictions and then access repair, with restricted search during pilots, permission reports for broken inheritance and excessive group access, and estate scanning for broadly accessible content | Microsoft / productivity software | 2024–2026 | 2024–2026 | Vendor product documentation, vendor blueprint and vendor community guidance | New. Vendor describing its own control model and its own remediation programme, hence conflicted; pages read through search-index renderings, the vendor's documentation hosts not resolving in this session. Used as evidence that inherited permissions are insufficient for a reader that traverses an estate in one query. Placement: 4.2; referenced in grading in 4.6, not a placement (C12k) |
| CASE-mcp-scanner-reliability | M1 | B | Large-scale study of runtime connector servers: scanners flag 96.89% of servers as risky; manual review of those flags gives mean precision 45.53% (10.40% for the weakest scanner, above 70% for conservative ones); mean pairwise Jaccard agreement between scanners 15.66%, under 6% for the prompt-injection, command-execution and data-leakage categories; circulating recall figures (24.17% of known vulnerable cases; 74.29% best scanner) disagree and appear to measure different things | academic / connector ecosystem | 2026 | 2026-07 (arXiv 2607.11086) | "Rethinking MCP Security: A Large-Scale Study of Runtime MCP Servers and Security Scanner Reliability" | New to this volume. Figures carried from the canon pack, with the title, identifier and submission date confirmed by a search rendering; the paper was not opened in this session, the fetch budget having been spent. The recall disagreement is recorded rather than resolved. 37,288 servers supported dynamic analysis within a larger corpus. Placement: 4.2 |
| CASE-llm-attribute-inference | P1 | B | Controlled study over 520 randomly sampled public forum profiles, 5,814 comments, 381 communities, 1,066 human-labelled attribute values retained at a certainty threshold: best of nine models 85.5% top-1 and ~95.2% top-3 across eight personal attributes, by attribute 62.5% (income) to 97.8% (sex), location 86.2%; ~27.5 minutes and ~$20 against ~112 man-hours and ~$2,250 for human labelling; a commercial anonymiser cut location accuracy from ~86% to ~55% but its protective effect fell from 41.1 points on the easiest cases to 7.7 on the hardest; refusal rates for privacy-invasive prompts near zero for most models | ETH Zurich / academic | 2023 | 2023-10 (arXiv 2310.07298) | Staab, Vero, Balunović and Vechev, "Beyond Memorization: Violating Privacy Via Inference with Large Language Models" | New. **Primary text read in full** through the preprint-mirror route. Preprint reporting controlled measurement, hence B under the amended grading rule; the venue is not stated on the text read and no peer review is asserted. The dataset is not public and 525 human-verified synthetic examples were released instead, which bounds replication. Model generation is 2023 and the figures are not current. Placement: 4.3 |
| CASE-strava-heatmap | F3 | C | Global activity heat map built from over a billion uploaded activities and, on the publisher's figure, some 13 trillion GPS points, published as an aggregated and anonymised view excluding private activities and user-defined privacy zones; an analyst observed that in sparsely populated regions it traced internal path layouts of forward operating bases and recurring patrol routes, and other researchers identified further military sites; one national military announced a policy review | Strava / consumer fitness platform, affecting military organisations | 2017-11 to 2018-01 | 2018-01 | Contemporaneous reporting (Wired, Fast Company, TechCrunch, Fortune); Digital Forensic Research Lab analysis | New. Chain: (1) Nathan Ruser, analyst, own posts, Jan 2018; (2) DFRLab analysis, Feb 2018; (3) the publisher's own statement on the corpus and on exclusions. Older than the currency window and retained as a structural invariant: composition of individually consented disclosures into an unconsented one is a property of inference over populations. A 2024 report said to involve bodyguards' tracks could not be confirmed and is not cited. Placement: 4.3 |
| CASE-obermeyer-proxy | P1 | B | A population health risk algorithm predicted health care costs as a proxy for health need; because less is spent caring for Black patients at equal illness, the proxy understated their need. The authors estimate that remedying the disparity would increase the share of Black patients receiving additional help from 17.7% to 46.5% | US health system / population health | 2019 | 2019-10-25 | Obermeyer, Powers, Vogeli and Mullainathan, "Dissecting racial bias in an algorithm used to manage the health of populations", *Science* | Reused from the ledger. Peer-reviewed; graded B because read through a search-index rendering. Placement: 4.3 (a permitted read of spend yielding a claim about need — the inference aspect, distinct from the previous chapter's use for distribution shift). Volume placements: 2 of 4 |
| CASE-echoleak | F2 | C | Zero-click exfiltration chain against a productivity assistant: an emailed instruction phrased as business text evaded the cross-prompt-injection classifier; a redaction filter removed inline markdown links but not reference-style links; the client fetched images automatically; and the content-security policy was bypassed by routing the request through an allowlisted first-party asynchronous preview endpoint. Reported privately January 2025, fixed server-side May 2025, disclosed 11 June 2025 as CVE-2025-32711, scored 9.3; vendor reported no customer action required and no evidence of exploitation in the wild | Microsoft 365 Copilot / productivity software | 2025-01 to 2025-06 | 2025-06 | Reddy and Gujral, "EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System" (arXiv 2509.10540); Aim Labs disclosure as reported by The Hacker News, Dark Reading, SecurityWeek | New. **Case study read in full** through the preprint-mirror route; it is an analysis assembled from public sources, reproduces nothing and reports no measured success rate, hence C rather than B. The discovering researchers' own disclosure and the vendor advisory were not retrieved. Demonstrated exploit: existence, not frequency. The "10,000 businesses" figure in the paper is an adoption statistic and not an exposure count. Placement: 4.4 |
| CASE-forcedleak | F2 | C, conflicted | Prompt injection delivered through a web-to-lead form caused a customer-relationship assistant to emit CRM data to an exfiltration destination that the platform's content-security policy still trusted and whose domain registration had lapsed; the researchers bought the domain for $5. Platform response was to enforce trusted-URL checking for agent output and re-secure the lapsed domain | Salesforce Agentforce / CRM software | 2025-07 to 2025-09 | 2025-09 | Noma Security disclosure as reported by The Register, The Hacker News, SecurityWeek, Infosecurity | New. Security vendor disclosure, conflicted. Severity 9.4 is the discoverer's rating, not the platform's, and is recorded as such. Reporting dates disagree (reported 28 or 31 July) and the exfiltration host is described differently in two accounts; neither is asserted. Demonstrated exploit: existence, not frequency. Primary disclosure page not retrieved. Placement: 4.4 (an allowlist is a live dependency) |
| CASE-github-mcp-exfil | F2 | C, conflicted | Prompt planted in a public-repository issue caused an agent using the official GitHub MCP server to publish private-repository content into the public repository | GitHub / software, multiple users | 2025-05 | 2025-05-26 | Invariant Labs disclosure; independent trade commentary (heise); github/github-mcp-server issue 844 | Reused from the ledger. Authors sell a mitigation product. Primary disclosure page not retrievable. Placement: 4.4 (the egress primitive was the product's intended function — distinct from the earlier aspects of entitlement union and authority composition). **Volume placements: 4 of 4 — exhausted, not to be cited again in this volume** |
| CASE-salesloft-drift | F2 | C | Between about 8 and 18 August 2025 an actor used OAuth and refresh tokens stolen from a third-party sales-assistant integration to query customers' platform instances through the platform's own supported interface and extract support-case and object data at scale; the platform itself was not vulnerable. Material recovered from free-text fields included cloud access keys, passwords and warehouse tokens. All active tokens for the integration were revoked on 20 August and the application removed from the marketplace; a later update extended the scope to the integration's email connector and a small number of Workspace accounts | Salesloft Drift and Salesforce customers / sales software | 2025-08 | 2025-08-26, updated 2025-08-28 | Google Threat Intelligence Group advisory (UNC6395), as reported by The Register, BleepingComputer, Krebs on Security, Rapid7 | New. The advisory host did not resolve; recorded from search-index renderings and independent trade reporting, hence C. Attribution is explicitly unresolved by the reporting group and no actor identity is asserted. Placement: 4.4 (authorised retrieval through a legitimate interface as the highest-yield egress channel) |
| CASE-embedding-inversion | P1 | B | Controlled embedding-inversion measurement: 92% of 32-token inputs recovered exactly, BLEU 97.3, token F1 99, cosine 0.99, with 50 correction steps and sequence-level beam search against a T5-based retrieval encoder, against 0.0% exact match and BLEU 31.9 for a single-pass baseline; 60.9% exact recovery at 32 tokens against a commercial embedding endpoint on a different corpus; on clinical notes (MIMIC-III, 32 tokens) first names 94.2%, surnames 95.3%, full names 89.2%, 26.0% of notes recovered exactly; Gaussian noise at λ=0.01 cut reconstruction BLEU to ~13% of the original for ~2% retrieval degradation | Cornell University / academic | 2023 | 2023 (arXiv 2310.06816) | Morris, Kuleshov, Shmatikov and Rush, "Text Embeddings Reveal (Almost) As Much As Text" | New. **Primary text read in full** through the preprint-mirror route. Preprint reporting controlled measurement, hence B; no venue is stated on the text read and no peer review is asserted. The paper's text and appendix disagree on the λ=0.1 noise result, which is recorded in the body rather than resolved. Encoders are 2023 models; the structural claim (an embedding is a copy) does not depend on the generation. Placement: 4.5 |
| CASE-prompt-cache-audit | P1 | B | Audit of 17 commercial model API providers using a one-sided two-sample Kolmogorov–Smirnov test over 250 samples of time-to-first-token at α=10⁻⁸ with Bonferroni correction: prompt caching detected in 8 providers, of which 7 shared caches globally across users rather than per organisation; global sharing permits inference of whether another party sent a prompt sharing a prefix, while full prompt extraction was impractical in the authors' experiments; the timing channel also indicated that one provider's embedding model is a decoder-only transformer, which had not been public, and that provider patched global sharing after disclosure | academic / commercial model APIs | 2025 | 2025-02 (arXiv 2502.07776) | "Auditing Prompt Caching in Language Model APIs" | New. **Primary text read in full** through the preprint-mirror route. Preprint reporting controlled measurement with a published statistical method, hence B. Author names are not listed on the page read and none is asserted. Perishable: provider behaviour changes, and at least one provider's behaviour changed after disclosure. Placement: 4.5 |
| CASE-ico-s170-reads | F1 | A/B | Prosecution record for unlawfully obtaining personal data by reading records without a business need: a former medical secretary pleaded guilty after an investigation found she had accessed one patient's records 33 times between March and June 2019 and 156 patients' records in total, viewed more than 1,800 times in three months (2023-11); a former council social services employee pleaded guilty after an internal audit found the records of 145 people viewed unlawfully (2023-09); a former health adviser pleaded guilty to accessing the records of 14 patients known to him, with compensation of £250 to each of 12 patients (2022-08); and the regulator closed a criminal investigation with a formal caution under s.170(5) (2026-06) | NHS bodies, a local authority / UK health and social care | 2019–2026 | 2022-08, 2023-09, 2023-11, 2026-06 | Information Commissioner's Office news releases; magistrates' court outcomes as reported by the regulator; independent coverage (Infosecurity, DAC Beachcroft) | New. Four separate disposals under one regulator's enforcement record, registered as one case because the underlying evidence is that record (C12d). A for the adjudicated facts as the regulator reports them, B overall because the ICO pages were read through search-index renderings after two direct retrieval attempts returned HTTP 404. Sentences and costs for the 2023 cases are not recorded here because they were not in the renderings retrieved. Used for the finding that read misuse is detected by logs and examined after complaint. Placement: 4.6 |
| CASE-birmingham-oracle | F2 | B/C | Enterprise system implementation live April 2022 left the council unable to reconcile bank accounts or reliably understand its cash position; some eighteen months without an audit trail or fraud detection; cost figures in circulation do not reconcile | Birmingham City Council / local government, UK | 2022–2026 | 2024–2026 | External auditor findings as reported by The Register and Computer Weekly | Reused from the ledger. Audit reports not retrieved; findings recorded from trade reporting, hence B/C. Figures taught as unreconciled; none asserted. Placement: 4.6 (the state in which no read question is answerable — distinct from the earlier detectability and invariant aspects). Volume placements: 3 of 4 |
| CASE-cds-override | P1 | A | Measured override rate of 73.3% across allergy, drug-drug interaction and duplicate-drug alerts | academic hospital, US / healthcare | 2016–2018 | 2018 | peer-reviewed study, *JAMIA* 25(5) | Reused from the ledger. Older than 36 months, retained as a structural invariant with current instances alongside: the pattern concerns human behaviour in high-volume approval queues, not a technology generation. Placement: 4.6 (a provenance link is an artefact in a queue, so provenance without a review commitment is not a control). **Volume placements: 4 of 4 — exhausted, not to be cited again in this volume** |
| CASE-cfr11-audit-trail | — | A | Regulatory requirement for "[u]se of secure, computer-generated, time-stamped audit trails to independently record the date and time of operator entries and actions that create, modify, or delete electronic records" | US FDA / regulated electronic records | 1997, current text | current eCFR | 21 CFR 11.10(e) | Reused from the ledger. C12-exempt (quoted legal text). Quoted from the current eCFR text as rendered in a search index; the regulation page could not be opened in any chapter of this volume. Used here for what the clause does not cover: reads are absent from the enumeration. **Volume placements: 4 of 4 — exhausted** |
| CASE-aia-logging | — | A | Record-keeping duty: "High-risk AI systems shall technically allow for the automatic recording of events (logs) over the lifetime of the system"; for Annex III point 1(a) systems the logs must record at minimum the period of each use, the reference database checked, the input data producing a match, and the identity of the natural persons verifying the results under Article 14(5) | EU / legislature | 2024 | 2024 | Regulation (EU) 2024/1689, Art 12(1), 12(3) | Reused from the ledger. C12-exempt (legal text). Art 12(1) verbatim from a public consolidated rendering; 12(3) paraphrased from the same rendering; the Official Journal text was not retrieved. Carried at three placements, not four, under the settled ruling that a grading reference is not a placement (C12k): the second chapter's grading mention does not count. Used here as the closest thing in the corpus to a mandated read log. Placement: 4.6. **Volume placements: 4 of 4 — exhausted** |

## Handback note

Body text 4,983 words across six sections (715 / 879 / 812 / 875 / 824 / 878).
Twenty-one register entries, nineteen tiered — P1 ×7, F2 ×7, F1 ×2, P2 ×1,
M1 ×1, F3 ×1 — and two C12-exempt legal texts. Nine fall on or after 2025-01,
ten counting the June 2026 caution inside the prosecution-record case.
Eight entries are reused, thirteen new, three to five per section. Three
artefacts of three kinds (template/specimen, checklist, decision table), all
usable as-is.

One conflict with the specification. Unit 4's indicative content makes
entitlement-scoped reading the whole unit, but the volume's own finding is that
the documented failures are authorised retrievals failing at egress, so
entitlement is one section of six and egress, aggregation and derived artefacts
carry the rest. As specified the unit would teach the control that did not
fail.

What I could not support. No measurement of permission-aware retrieval leakage
of any kind was located, as the declared gap predicts; 2026 preprints reporting
cross-tenant leakage in hybrid pipelines appear in search results, but the fetch
budget was spent and none is cited, an unverifiable identifier being how the
corrections register's unlocatable preprint began. Storage limitation and
erasure duties are named in section five without citation, their texts
unreachable, and a 2024 report of aggregate location disclosure is excluded as
unconfirmed. The leakage rate is a gap in the record; the legal texts are a gap
in this session's reach.

Bookkeeping. `CASE-github-mcp-exfil`, `CASE-cds-override`,
`CASE-cfr11-audit-trail` and `CASE-aia-logging` reach four placements here and
are exhausted, the last only because a grading mention does not count (C12k),
so units 5 to 10 need fresh legal text for logging and dual control.
`CASE-mckinsey-validation` and `CASE-gartner-agentic-cancel` retain one
placement each.

One thing is harder than the specification admits: an egress enumeration cannot
be shown complete, so this unit's artefact records what was considered and
assures nothing. Blocked: `arxiv.org`,
`aclanthology.org`, `learn.microsoft.com`, `cloud.google.com`; `ico.org.uk`
returned 404 on two news paths, so the prosecution record is a search
rendering. `huggingface.co/papers` resolved for every preprint attempted and
carried four read in full, which is why three measured claims here are Grade B
rather than renderings; no reuse upgrade was available, since the preprint rows
this volume graded down are ceiling evidence this unit does not use.
