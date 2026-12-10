# Chapter 1 — The confused deputy

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 1 of 12 · **Learning outcomes addressed:** LO5 (primary), LO2, LO3
> **Status:** pilot draft, 2026-12-10

This chapter settles what a retrieval layer is, in authority terms, before any
discussion of chunking, embeddings or evaluation. A retrieval layer is a deputy:
it holds standing authority of its own over a corpus, and it acts on requests
from principals who do not hold that authority. That structure has a name and a
forty-year literature, and it fails in a known way. The chapter also settles the
evidential position of this volume, which is weak and is stated as weak: no
peer-reviewed measurement of permission-aware retrieval leakage was located
during the research supporting this programme, and the chapter says what would
count as such a measurement.

At the end of it a reader can take an arbitrary retrieval architecture, name the
identity under which each hop executes, locate the point at which entitlements
are evaluated, say what becomes stale and when, and distinguish a disclosure
that requires an unauthorised retrieval from one that does not. A reader can
also explain why "the model only reads" answers a question nobody asked.

## 1.1 The deputy, restated for retrieval

```yaml
id: SIE607-01-01
title: The deputy, restated for retrieval
reading_minutes: 8
with_questions: 14
prerequisites: []
cases: [CASE-tymshare-fort (F2), CASE-asana-mcp (F2)]
artefact: ART-607-01-B
outcome: LO5
durability: durable
review_by: 2030-06
```

A **confused deputy** is a component acting with its own authority on behalf of
a principal who lacks that authority. The canonical account is Norm Hardy's, in
ACM *Operating Systems Review* [B, 1988, publication; incident c.1974–1977,
Tymshare, US]. A FORTRAN compiler held at `/SYSX/FORT` was given a home-files
licence so that it could write usage statistics to `/SYSX/STAT`. A customer
invoked the compiler and supplied, as the destination for debugging output, the
path of the billing file `/SYSX/BILL`, which sat in the same directory. The
compiler wrote there. The billing records were lost. The customer never held
write authority over `/SYSX/BILL`; the compiler did, and could not tell which of
its two authorities — its own licence, or the invoker's rights — it was
exercising at the moment it resolved a filename into an action.

Hardy labels the story "nearly true" and says details were changed, so it is not
evidence of a particular loss at a particular firm. Its standing is analytical:
it isolates a structural relation between designation and authority. Age does
not weaken it because the relation is a property of any architecture in which a
name supplied by one party is resolved under the privileges of another, and that
architecture is not a historical artefact but the default construction of every
indexed retrieval system in current use.

Substitute the terms. The compiler becomes the retrieval layer. The home-files
licence becomes the indexing service account's credential over the corpus. The
filename supplied by the invoker becomes the query. The compiler's inability to
distinguish its authorities becomes the index's inability to distinguish them:
an inverted index, a vector store and a chunk table carry no principal. They
carry text and identifiers. Whatever entitlement reasoning exists has to be
imposed on them by something else, and the question of which identity that
something else runs under is the whole subject of this volume.

The failure is not hypothetical in the current generation of systems. Asana
released a Model Context Protocol server on 1 May 2025, identified a defect in
its own code on 4 June 2025, took the server offline, and notified customers on
16 June 2025 that data from one organisation's instance may have been returned
inside another organisation's instance; the company put the number of
potentially affected customers at approximately 1,000, reset all MCP
connections, and offered customers logs with which to determine whether
cross-account exposure had occurred [B, 2025-06, SaaS work-management vendor,
disclosed by the operator, ~1,000 customers]. No external attacker was
involved. The tenancy boundary was correct in every underlying Asana project;
it was the deputy that lost track of on whose behalf it was acting.

Two properties of the Asana case recur throughout the chapter. First, the
authority that leaked was read authority only, and the exposure was nonetheless
material: project names, task descriptions and metadata crossing a tenancy line.
Second, the organisations affected could not establish from their own systems
whether they had been affected, because the audit trail that mattered belonged
to the deputy, not to the system of record — which is why provenance (unit 11)
is a control and not a reporting nicety.

The engineering discipline that follows from this is narrow and mechanical.
For any retrieval path, enumerate the hops; for each hop, name the identity it
executes under; and mark every hop where the identity changes. Each such change
is a deputy. A design with no identity change between the end user's request and
the entitlement decision has no confused-deputy exposure at that point. A design
with one has exactly as much exposure as the deputy's standing authority
permits, regardless of what the model does with the text.

### Questions

1. **(applied)** On MERIDIAN, trace a single natural-language question — "what is Amira's attendance this term" — from HTTP request to row read. Produce the hop list with the executing identity at each hop, marking every identity change. Use the actual connection credentials, not the architecture diagram.
2. **(judgement drill)** A vendor's retrieval layer holds one service account per tenant and relies on the application layer to pass a correct tenant identifier. The vendor argues this is not a confused deputy because each account is scoped to one tenant. Decide whether that argument holds, and state the condition under which it fails.
3. **(evidence drill)** Hardy describes his own account as "nearly true". Grade the case, state what it can and cannot support, and write the one-sentence justification required when a pre-2000 case is used.

## 1.2 Read is an authority level, not a risk level

```yaml
id: SIE607-01-02
title: Read is an authority level, not a risk level
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-01-01]
cases: [CASE-echoleak (F2), CASE-camoleak (F2), CASE-forcedleak (F2)]
artefact: null
outcome: LO5
durability: perishable-24m
review_by: 2027-12
```

The determinism boundary classifies a component by computation mode and by
authority level, giving six cells; the framework itself is a proposal of this
programme and is Grade C [C, 2026, programme framework]. Retrieval-augmented
summarisation sits in **P-read**: probabilistic computation, read authority.
The doctrine attached to the grid is that P-read and P-propose are admissible
and that P-write requires separate justification. It is routinely misread as
saying that P-read is safe. It says that P-read is *admissible*, which is a
claim about authority over the record, not a claim about consequence.

The distinction matters because the consequence of a read is not bounded by the
read. It is bounded by where the retrieved text can subsequently travel. A read
that terminates in a human's visual field has one consequence profile. A read
whose output is rendered into a URL, a webhook, a tool call or a document that
another principal can open has another. Three disclosures from 2025 make the
point with unusual clarity, because in all three the retrieval was, by the
system's own entitlement model, authorised.

Aim Security disclosed a defect in Microsoft 365 Copilot, CVE-2025-32711,
discovered in January 2025, addressed server-side in May 2025 and published in
June 2025; Microsoft rated it critical at CVSS 9.3 [C, 2025, enterprise
assistant over mail, SharePoint, OneDrive and Teams, vendor-disclosed method,
conflicted]. An inbound email carried instructions; no user action was required
to trigger processing; data the signed-in user was entitled to read was routed
outward. Microsoft stated that no customer data was accessed by third parties
[C, 2025, vendor statement].

Legit Security disclosed a defect in GitHub Copilot Chat, reported through
HackerOne in June 2025, mitigated in August 2025 and published on 8 October
2025 at CVSS 9.6 [C, 2025, source-hosting platform, vendor-disclosed method,
conflicted]. Instructions were placed in a pull-request description. A developer
who did hold access to the private repository asked the assistant to review the
pull request. The assistant encoded repository content into image URLs routed
through the platform's own image proxy, which rendered the egress
indistinguishable from ordinary platform traffic and satisfied the content
security policy. The remediation was to disable image rendering in the chat
surface entirely.

Noma Security disclosed a defect in Salesforce Agentforce, reported 28 July
2025, acknowledged 31 July 2025, with controls shipped 8 September 2025, at
CVSS 9.4 [C, 2025, CRM, vendor-disclosed method, conflicted]. Instructions were
submitted through a Web-to-Lead form. Egress used a domain that had been on the
platform's trusted-URL allowlist and had lapsed; the researchers reported
acquiring it for five dollars [C, 2025, single-outlet detail]. The remediation
was trusted-URL enforcement.

In each case the assistant read what its invoking principal was entitled to
read. No entitlement was violated at the point of retrieval. The disclosure
occurred at the point of rendering. This is why "the model only reads" is not a
safety argument: it is an accurate statement of authority level that carries no
information about the egress surface, and the egress surface is where the loss
occurred in all three. The architectural consequence is that a retrieval layer's
threat model must cover the output channel with the same seriousness as the
input filter, and that the P-read cell is a cell with consequences rather than a
cell exempt from them.

A second consequence is evidential. All three cases are Grade C
vendor-researcher disclosures with a commercial interest in the finding's
severity, and all three were remediated by the platform vendor rather than
independently reproduced. They establish that the failure mode exists in
production systems. They establish nothing about its rate. Reasoning that treats
three severity-9 CVSS scores as a prevalence estimate is grade inflation.

### Questions

1. **(applied)** On CARELINE, build the smallest retrieval endpoint that returns `Observation` text to an authorised clinician, then enumerate every egress surface the response passes through — including markdown rendering, link preview and any logging sink. Classify each as inside or outside the entitlement boundary.
2. **(case extension)** Take the GitHub Copilot Chat case and change one variable: the image proxy does not exist, and all external image loads are blocked by content security policy. Identify the next-cheapest egress channel available to the same injected instruction, and state what would have to be true for none to exist.
3. **(discussion)** The field disagrees on whether indirect prompt injection is a defect of the retrieval layer, the rendering layer or the trust model. Argue one position, and name the control that your position makes the owner of the problem responsible for.

## 1.3 Where the entitlement decision happens

```yaml
id: SIE607-01-03
title: Where the entitlement decision happens
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-01-02]
cases: [CASE-elastic-dls (P2), CASE-azure-dls (P2), CASE-glean-lag (P2)]
artefact: ART-607-01-A
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

**Permission-aware retrieval** is retrieval that applies the requesting
principal's entitlements at query time rather than at ingestion time. The
definition is doing work: it names the two available evaluation points and
asserts that only one of them is the retrieval layer's own decision.

Ingestion-time evaluation copies the source system's access control state into
the index as data. The commercial implementations converge on the same shape.
Elastic's document-level security writes access-control documents into a
separate hidden index whose name is prefixed `.search-acl-filter-`, populated by
an **access control sync** that is a distinct scheduled job from the content
sync; a user may view a document when at least one entry in that user's
access-control document matches an item in the document's `_allow_access_control`
field [C, 2023–2025, vendor documentation, method disclosed]. Microsoft's Azure
AI Search offers security filters described as a regular OData filter that
includes or excludes a result on a string consisting of a security principal,
and the documentation states that the service does not provide APIs or features
for populating the security field, leaving the customer's pipeline responsible
for currency; for items whose access-control entries exceed the service's
limits, the documentation states that permissions beyond the limit may not be
enforced at query time [C, 2025–2026, vendor documentation, method disclosed].
The same documentation describes SharePoint permissions as extracted during
ingestion.

Three properties follow from that shape and are properties of the design, not
defects of any implementation of it.

First, the index holds a **copy** of an authority decision, and the copy has a
timestamp. Between the access-control sync and the next one, the index's view of
who may read a document is the source system's view as of the earlier sync. A
revocation made after the sync is not enforced. ACL-at-index is stale by
construction: the staleness window is a scheduling parameter, and the only
configurations with a zero window are those that re-evaluate at query time
against the source.

Second, the copy is **lossy in a direction that favours disclosure**. Group
nesting, inherited permissions, deny rules and tenant-level restrictions
compress imperfectly into a flat list of allowed principals, and where the
compression exceeds a service limit the documented behaviour is
non-enforcement rather than refusal. A control whose failure mode is "permit"
is not a control.

Third, the copy is **a second system of record for entitlements**, which the
constraint-inheritance frame makes visible as an inherited authority structure
now duplicated outside the system that owns it. The organisation acquires two
answers to "who may read this" and no reconciliation between them.

The vendor literature does not describe these properties consistently. Glean's
security documentation states that at query time the signed-in user's identity
is evaluated against mirrored permissions before any result is returned, and
company marketing material asserts that access revoked at two o'clock is
reflected in search results at two o'clock [D, 2025–2026, vendor marketing
claim, method undisclosed, conflicted]. The same company's indexing API
documentation states that permissions and memberships are processed
asynchronously and that there may be a small delay before documents become
visible to groups or users, and its own testing guidance notes that a content
edit and an access revocation travel through different sync jobs, so that
observing a fast content update proves nothing about revocation speed
[C, 2025–2026, vendor documentation, method disclosed]. The marketing claim and
the API documentation are not compatible. The documentation is the better
evidence, and the pair is useful teaching material: the claim is Grade D and
supports nothing, while the documentation is Grade C and supports the specific
assertion that a propagation delay exists and is unquantified.

Query-time evaluation has a cost, and the cost is the reason ingestion-time
designs persist. Reproducing a source system's row- and column-level security
under the end user's identity for every candidate chunk means either an
identity-propagated query against the source for each retrieval, or a policy
engine that re-implements the source's rules. The first is slow and places
retrieval load on a production system of record. The second is a reimplementation
that will drift. Neither is free, and the comparison belongs in unit 5. What is
settled here is the narrower point: the choice of evaluation point determines
the class of failure available, and an architecture that cannot say which point
it uses has chosen ingestion time by default.

### Questions

1. **(applied)** On MERIDIAN, implement both evaluation points for the single query "list the guardians of the students in form 9B": once with a flattened allowed-principal list refreshed on a schedule, and once with the query executed under the requesting teacher's own database role. Record the staleness window of the first and the added latency of the second.
2. **(judgement drill)** A school's safeguarding team revokes a teacher's access to one student's records at 09:00 on a day when the access-control sync runs at 02:00. The retrieval layer is ingestion-time. Decide whether to run an out-of-band sync, block the whole corpus, or accept the window, and state the obligation your choice creates.
3. **(evidence drill)** Grade the two Glean statements separately, then write the sentence a design document should contain about revocation propagation given only these sources.

## 1.4 The service account's standing authority

```yaml
id: SIE607-01-04
title: The service account's standing authority
reading_minutes: 9
with_questions: 15
prerequisites: [SIE607-01-03]
cases: [CASE-supabase-rls (F2), CASE-snow-kb (F2), CASE-m365-overshare (P2)]
artefact: ART-607-01-C
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

The indexer's credential is the deputy's licence. It exists because indexing
requires reading everything that any principal might later be entitled to read,
which means it is, by requirement, the most broadly authorised credential in the
retrieval architecture. In capability terms it is **ambient authority**: an
authority available to the component by virtue of what it is rather than
designated by the party making the request. Hardy's remedy was to remove ambient
authority — to have the invoker pass a capability for the output file so that
designation and authorisation arrive together. The modern equivalent in
retrieval is identity propagation: the request carries a token bound to the end
user, and no hop in the path holds authority the user does not.

The failure is easiest to see where the source system's own access control is
strong. General Analysis published, in July 2025, a demonstration in which a
development assistant connected through a Model Context Protocol server to a
Supabase project, configured with the `service_role` key, could be steered by
text placed in a customer support ticket into reading and emitting table
contents; the `service_role` key bypasses row-level security by design and
confers full SQL access [C, 2025-07, hosted PostgreSQL platform, researcher
demonstration, method disclosed, conflicted]. The database's row-level security
was correctly written and correctly enforced. It was not in the path. The
retrieval layer had been handed a credential that exists precisely to not be
subject to it, and the recommended mitigation was to withhold that credential
and keep row-level security as a backstop, which is the capability-security
answer restated for 2025.

Where the source system's access control is weak, the deputy does not bypass a
control; it removes the obscurity that was substituting for one. AppOmni
reported in September 2024 that of more than 2,000 ServiceNow instances tested,
more than 1,000 — about 45 per cent — had knowledge-base access-control
configurations that exposed article content, and that an earlier remediation had
not covered knowledge bases because knowledge bases use a different access
control mechanism [C, 2024-09, >2,000 enterprise service-management instances,
vendor research, method partly disclosed, conflicted]. Those articles were
reachable before any assistant was connected. What an indexing service account
does to such a corpus is make every item in it equally and instantly findable by
natural-language query, which converts a theoretical reachability into a
practical one.

Microsoft's own deployment guidance for Microsoft 365 Copilot takes this
position explicitly, naming over-permissioned sites, inherited access and absent
sensitivity labels as pre-existing governance gaps that the assistant amplifies,
and shipping tooling — data access governance reports identifying an
organisation's most over-permissioned sites — whose purpose is to find them
before deployment [C, 2025-09, vendor deployment guidance, conflicted]. The same
guidance describes a restricted access control policy that confines the
assistant to a named group of users even where the files beneath remain
overshared [C, 2026, vendor documentation, conflicted]. That control is an
admission worth reading carefully: its existence concedes that the
entitlement state of a large SharePoint estate cannot be corrected on the
timescale of an assistant rollout, so the deputy's reach is fenced instead.
It is a sound engineering response and it is not permission-aware retrieval. It
narrows the set of principals who may invoke the deputy; it does not make the
deputy act under their authority.

The practical discipline is a credential inventory. For each retrieval path,
record the credential used at each hop, the authority it confers over the
source, whether that authority is subject to the source's row- and column-level
security, and what designates the object of each read — the end user's request,
or a name the deputy resolves under its own licence. A path on which any hop
holds authority exceeding the invoking user's, and on which object designation
originates in untrusted text, is a confused deputy whatever the diagram says.

### Questions

1. **(applied)** On LEDGERWORKS, produce the credential inventory described above for a retrieval path over `journal_lines`, then demonstrate the difference by running the same question under the indexer's credential and under a clerk's role, recording what each returns from the three accounts whose names describe a purpose different from their posting behaviour.
2. **(case extension)** Take the Supabase demonstration and change one variable: the assistant holds a user-scoped key subject to row-level security, but the support-ticket table is readable by all authenticated users. State what is still extractable and what is not.
3. **(judgement drill)** An organisation cannot remediate its over-permissioned document estate within the rollout window. It can fence the assistant to forty pilot users, or defer. Decide, and state the measurement you would require before widening.

## 1.5 Leakage without an unauthorised retrieval

```yaml
id: SIE607-01-05
title: Leakage without an unauthorised retrieval
reading_minutes: 8
with_questions: 14
prerequisites: [SIE607-01-04]
cases: [CASE-tracker (P1), CASE-snow-count (F2)]
artefact: null
outcome: LO3
durability: durable
review_by: 2029-12
```

Per-chunk entitlement correctness does not bound disclosure. A set of chunks
each of which the requesting principal is entitled to read can jointly support
an inference the principal is not entitled to draw, and no entitlement check
operating on individual documents can detect this, because at the level the
check operates nothing is wrong.

The foundation here is older and considerably stronger than anything in the
retrieval literature. Denning, Denning and Schwartz established in *ACM
Transactions on Database Systems* in March 1979 that a **general tracker** can
be constructed which computes statistics for arbitrary query sets without prior
knowledge of the database, that minimum-query-set-size restrictions are
subverted by it even for thresholds near half the database, and that
restrictions severe enough to defeat it render the database largely unusable;
their conclusion is that statistical databases are almost always subject to
compromise [A, 1979, peer-reviewed, statistical database]. The mechanism is to
pad a forbidden query with a known set until the padded query passes the
threshold, then subtract. Age does not weaken this result because it is a
mathematical property of answering aggregate queries over a set that contains
individuals, and retrieval systems answer aggregate queries over sets that
contain individuals.

The pattern recurs in current systems in the place one would expect: the
metadata that accompanies a result set rather than the result set itself.
Varonis reported to ServiceNow, in February 2024, an issue later tracked as
CVE-2025-3648 and published in July 2025, in which the record-count element
displayed on list pages could be used to infer the contents of records the
requesting user could not read, by observing how the count changed across
successive filtered queries [C, 2024-02 work, 2025-07 published, enterprise
service management, vendor research, method disclosed, conflicted]. No
unauthorised record was returned. The count was authorised. The count was a
tracker.

Three derived artefacts of a retrieval layer deserve the same scrutiny, because
each is computed across the whole corpus and then shared across principals.
Corpus-level term statistics — document frequencies in a lexical index — are
computed over documents the querying principal may not read, and ranking that
depends on them is a channel. A nearest-neighbour index built over all chunks
exposes relative distances whether or not the neighbours are returned. A
semantic answer cache keyed on the query text alone serves one principal's
answer to another. In each case the entitlement check is applied to the chunk
and the artefact is not a chunk.

A fourth case is aggregation inside the answer. Retrieval returns five chunks on
different students, each individually permitted to a pastoral lead; the
generated summary states a pattern across them which, in the organisation's own
policy terms, constitutes a safeguarding disclosure requiring a separate
authorisation. The model did not read anything it should not have. It composed.
This is constructed; composited from constraints documented in the MERIDIAN
schema and in CASE-tracker, and it is offered as a design prompt rather than as
evidence that such a disclosure has occurred.

No published measurement of aggregation or inference leakage rates in
retrieval-augmented systems was located. The search covered peer-reviewed
benchmark literature on access control in retrieval-augmented generation,
arXiv preprints on permission-aware retrieval, vendor security documentation
for three enterprise search products, and national data protection authority
decisions in the United Kingdom, France, Ireland and the Netherlands. What
exists is the 1979 result on statistical databases, which bounds what is
possible rather than measuring what occurs, and unreviewed public experiments on
synthetic corpora, which support nothing. The measurement is available to this
cohort and is the point of the leak hunt (unit 8).

### Questions

1. **(applied)** On MERIDIAN, construct a tracker against the `grades` table: using only queries whose result sets the pastoral-lead role may read, determine whether a single named student's grade exceeds a threshold. Record the number of queries required.
2. **(diagnostic)** `print: drop` — A retrieval layer applies a correct per-document entitlement filter and serves a semantic answer cache keyed on normalised query text. Does an entitlement violation occur when a second user issues an identical query? Answer yes or no and name the artefact responsible.
3. **(evidence drill)** An unreviewed public experiment reports that a lexical index with shared corpus statistics permitted one tenant to recover the exact count of another tenant's restricted documents in 100 of 100 trials on a synthetic corpus. Grade this claim, state what it may be cited for, and state what a Grade B version of it would require.

## 1.6 The absence, and what would end it

```yaml
id: SIE607-01-06
title: The absence, and what would end it
reading_minutes: 7
with_questions: 13
prerequisites: [SIE607-01-05]
cases: [CASE-participant-aware (P2)]
artefact: ART-607-01-C
outcome: LO3
durability: perishable-12m
review_by: 2027-06
```

This volume is the thinnest evidence area in the programme and the position is
stated in week one rather than discovered in week eight. No peer-reviewed
measurement of permission-aware retrieval leakage rates was located during the
research supporting this programme. The search covered peer-reviewed proceedings
and benchmark literature on access control in retrieval-augmented generation,
arXiv preprints on permission-aware and participant-aware retrieval, published
security research and disclosure write-ups for four enterprise assistant
products, product documentation for three commercial enterprise search
platforms, and published decisions and guidance from data protection
authorities in the United Kingdom, France, Ireland and the Netherlands. The
searches returned position papers, vendor documentation, individual
vulnerability disclosures and unreviewed code repositories. They returned no
controlled measurement of a leakage rate, no agreed definition of one, and no
regulatory decision turning on an AI assistant's excessive retrieval of
personal data.

The strongest adjacent artefact is a position paper: thirteen authors, several
at Microsoft, argued in September 2025 that only deterministic, fine-grained
access control applied during both fine-tuning and retrieval inference reliably
prevents sensitive content reaching unauthorised users, that prompt
sanitisation, output filtering, isolation and training-level privacy mechanisms
are probabilistic and therefore insufficient, and that any content used in
training, retrieval or generation must be authorised for every participant in
the interaction; the authors report the approach deployed in a named product
[C, 2025-09, preprint, position paper, authors commercially interested]. The
argument is congruent with the determinism boundary's doctrine — a deterministic
validator with standing authority to refuse — and it is an argument, not a
measurement. The risk taxonomy that names this category, OWASP's identity and
privilege abuse entry for agentic applications, is community consensus about
categories and not measured prevalence [C, 2025-12, community consensus
document]; as taxonomy it supports vocabulary and not rates.

Stating what would count as evidence is the remaining task, and it is what
makes the absence productive rather than merely honest. A reportable leakage
measurement requires, at minimum: a corpus with a declared entitlement model
and a ground-truth mapping from principal to permitted items; a defined
adversary, including whether the adversary is an authenticated principal of the
system and what they already know; a query budget; a declared definition of a
leak, which must specify whether an inference without an unauthorised retrieval
counts; a denominator, since a rate over attempted attacks and a rate over
answered queries are different numbers and are frequently reported as though
they were the same; separate reporting of leaks attributable to stale
entitlement copies, to over-broad credentials, to derived artefacts and to
composition; and a utility measurement on the same configuration, because a
leakage rate of zero is trivially achievable by returning nothing.

Those requirements are the specification for the laboratory programme. The leak
hunt generates the numerator; the entitlement model declared in the data
contracts (unit 2) generates the ground truth; the retrieval evaluation (unit 7)
generates the utility figure against which a leakage rate must be read. The
cohort's pooled measurements are retained year on year and are treated as a
research output because, on the present state of the public record, they would
be among the few such measurements that exist. A reader of this chapter who
takes nothing else should take this: the correct response to an evidential gap
in one's own field is to specify the measurement and make it, and the incorrect
response is to cite a vendor's severity score as though it were a rate.

### Questions

1. **(judgement drill)** Your team must report a single headline leakage figure to a steering group. Choose the denominator, justify it, and state the figure a hostile reader would prefer and why.
2. **(applied)** For the CARELINE sandbox, write the declared entitlement model and ground-truth principal-to-item mapping that a leakage measurement would require, and identify the three places where the FHIR façade makes the mapping ambiguous.
3. **(discussion)** The field disagrees on whether an inference drawn from individually permitted items should count as a leak. Argue a position and state the consequence for the comparability of published rates.
4. **(evidence drill)** Take any one of the 2025 assistant disclosures in this chapter and write the sentence that correctly reports it in a design document, then write the grade-inflated version and name the specific inflation.

## Artefacts

### ART-607-01-A — Entitlement evaluation point decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect, countersigned by the data owner named in
the source system's data contract (unit 2)
**Usable as-is:** yes
**Feeds:** ART-607-01-C (failure catalogue); the entitlement design review
(unit 12); the data contract's permitted-uses clause (unit 2)

Evaluate the five conditions against one source system and one retrieval path.
Any single row reading *query time* forces query time for that path; the
hybrid outcome is available only when all five read *either*.

**Blank form**

| # | Condition | Ingestion time | Query time | Observed value | Verdict |
|---|---|---|---|---|---|
| 1 | Maximum acceptable revocation propagation delay | > access-control sync interval | < sync interval, or zero required | | |
| 2 | Source entitlement model expressible as a flat list of allowed principals without loss | yes | no (deny rules, nested groups, row predicates, column masks) | | |
| 3 | Per-item access-control entry count against the index service's documented limit | within limit | exceeds limit for any item | | |
| 4 | Consequence class of the most sensitive item in corpus | no legal, financial or clinical consequence | any such consequence | | |
| 5 | Source system can absorb a per-retrieval authorisation query at expected load | not required | required and feasible | | |

Record, for each condition, the evidence consulted and its grade. A condition
assessed from a vendor marketing claim is unassessed.

**Worked example — MERIDIAN, retrieval over `grades` and `attendance`**

| # | Observed value | Verdict |
|---|---|---|
| 1 | Safeguarding revocations must take effect immediately; nightly sync at 02:00 | query time |
| 2 | No — guardian entitlements derive from the many-to-many `guardians` table and contradict custody fields in known cases; a flat principal list cannot represent the contradiction, and flattening resolves it toward permit | query time |
| 3 | Within limit for `grades`; `attendance` rows inherit guardian lists that exceed the limit for large sibling groups | query time |
| 4 | Pastoral notes carry safeguarding consequence | query time |
| 5 | Yes — `grades` queries execute under a per-user database role in under 40 ms at expected concurrency | query time, feasible |

Outcome: query-time evaluation under the end user's own database role, with the
guardian–custody contradiction escalated to the data owner as a ground-truth
recovery item rather than resolved in the retrieval layer.

**When not to use this.** Not for a corpus with no entitlement model at all —
a public policy library, published prospectus text. Applying the table there
produces a query-time design whose cost buys nothing. Not for deciding between
two query-time mechanisms; that comparison belongs in unit 5.

---

### ART-607-01-B — Deputy identification interview guide

**Kind:** interview or discovery guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrofit lead, conducted with the source system's database
administrator and the identity team, separately
**Usable as-is:** yes
**Feeds:** ART-607-01-A (decision table); the credential inventory in the
retrieval design; the oral walk-through assessment

Conduct against a running system, not a design. Ask for the credential, not the
diagram. Where an answer differs between the database administrator and the
identity team, record both.

**Blank form — questions**

1. Name every credential the retrieval path uses, from the inbound request to the row read. For each: what principal does the source system see?
2. Which of those credentials is subject to the source system's row-level security? Demonstrate it with one query that returns different results under two credentials.
3. At which hop does the identity change from the end user to something else? If it never changes, show the token that carries the user's identity into the source query.
4. What designates the object of each read — an identifier in the user's authenticated session, or a string produced by the model?
5. When a permission is revoked in the source system, what in the retrieval path learns about it, and how long does that take? Name the job.
6. What is the documented behaviour when an item's access-control entries exceed the index's limits?
7. Which derived structures are shared across principals: term statistics, vector indexes, answer caches, summary stores, agent memory?
8. If a cross-principal disclosure occurred last Tuesday, which log would show it, who owns that log, and can a customer obtain it?
9. Who may change the indexer's credential, and does that change pass through the same approval path as a change to a user's entitlements?

**Worked example — CARELINE, extract**

Q1: inbound OAuth token (clinician); FHIR façade service principal; a single
PostgreSQL role `careline_index` for all retrieval. Q2: `careline_index` is
`BYPASSRLS`; demonstrated — the clinician's role returns 3 `Observation` rows
for a patient outside their care team, `careline_index` returns 41. Q3: at the
façade; the clinician's identity is logged but not propagated into SQL. Q4: the
`Patient` identifier is resolved from a model-produced name string, so
designation originates in untrusted text. Q5: nothing; there is no
access-control sync, because entitlements were never copied — they were never
applied. Q8: `AuditEvent` records the façade's service principal as the actor
for every read, so the clinician who asked cannot be recovered from the audit
record.

Finding: a confused deputy at the façade, compounded by an audit record that
attributes every read to the deputy. Remediation sequence: propagate identity
into SQL; remove `BYPASSRLS`; write the requesting principal into `AuditEvent`
and `Provenance` before any further retrieval work.

**When not to use this.** Not as a security audit — it establishes the identity
topology, not the adequacy of the source system's own access control. Not for a
system still in design; the questions have no answers and the exercise produces
aspirations.

---

### ART-607-01-C — Confused-deputy failure catalogue (retrieval)

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect; reviewed each term by the programme team,
as entries perish quickly
**Usable as-is:** partially — the schema and seeded entries are usable; the
catalogue must be extended with the organisation's own systems
**Feeds:** the leak-hunt test plan (unit 8); ART-607-01-A condition 3; the
entitlement design review (unit 12)

**Blank form — one row per mode**

| Field | Content |
|---|---|
| Mode key | |
| Deputy | which component holds the excess authority |
| Excess authority | what it can do that the invoking principal cannot |
| Designation source | who or what names the object read |
| Entitlement evaluation point | ingestion / query / none |
| Detectable by per-document check | yes / no |
| Observable signal | what a log or metric would show |
| Case support | case key, tier, grade |

**Seeded entries (abridged)**

| Mode key | Deputy | Excess authority | Evaluation point | Per-doc check detects | Case support |
|---|---|---|---|---|---|
| DEP-01 stale copy | access-control sync | reads under pre-revocation state | ingestion | no | CASE-elastic-dls (P2, C), CASE-glean-lag (P2, C) |
| DEP-02 limit overflow | index service | items beyond ACL limit unfiltered | ingestion | no | CASE-azure-dls (P2, C) |
| DEP-03 RLS bypass credential | retrieval connector | full table access | none | no | CASE-supabase-rls (F2, C) |
| DEP-04 tenancy loss | multi-tenant retrieval service | cross-tenant read | query | no | CASE-asana-mcp (F2, B) |
| DEP-05 egress rendering | answer renderer | transmits authorised text outward | n/a | no | CASE-echoleak (F2, C), CASE-camoleak (F2, C), CASE-forcedleak (F2, C) |
| DEP-06 metadata tracker | aggregate or count surface | infers unreadable records | query | no | CASE-snow-count (F2, C), CASE-tracker (P1, A) |
| DEP-07 shared derived artefact | term statistics, vector index, answer cache | cross-principal signal | n/a | no | no documented instance located |
| DEP-08 obscurity removal | indexer over an unrestricted corpus | makes reachable content findable | ingestion | no | CASE-snow-kb (F2, C), CASE-m365-overshare (P2, C) |

**Worked example — LEDGERWORKS, DEP-03 instantiated**

Deputy: the reporting connector, holding the `ledgerworks_reporting` role.
Excess authority: reads `journal_lines` for closed periods and for the three
accounts whose names describe a purpose different from their posting behaviour,
which a clerk's role excludes. Designation source: an account name string
produced by the model from the user's question, so a request for "suspense"
resolves to an account whose posting behaviour is not suspense. Evaluation
point: none. Observable signal: the connector's query log shows account
identifiers no clerk role has ever requested. Remediation: execute under the
clerk's role; expect the question to fail, and treat the failure as the correct
answer.

**When not to use this.** Not as a compliance checklist — row DEP-07 is seeded
with no case support and is carried as an open mode, and treating the catalogue
as exhaustive would invert its purpose. Not for non-retrieval agent failures
such as tool misuse with legitimately granted write authority.

## Assessment notes

**1.1 Q1 (applied).** A good answer distinguishes the identity the application
believes it is using from the principal the database actually sees, and
evidences the latter — `current_user`, connection string, or the role recorded
in the source's own audit. It names at least one identity change (typically at
the connection pool) and does not treat the request-level authentication as
evidence about the database hop. An answer that reproduces the architecture
diagram has not done the exercise.

**1.1 Q2 (judgement drill).** The argument holds only while the tenant
identifier is derived from an authenticated session and cannot be influenced by
retrieved content or by the model. A good answer locates the failure condition
precisely — identifier taken from model output, from a request parameter, or
from a cache key — and references the Asana case as the demonstration that the
per-tenant scoping of credentials does not protect against a deputy that
selects the wrong credential.

**1.2 Q1 (applied).** The answer should enumerate surfaces beyond the obvious
response body: markdown image and link rendering, link unfurling, client
telemetry, prompt and completion logging, and any evaluation store. Credit for
recognising that logging sinks frequently sit outside the entitlement boundary
and are read by a different principal population than the retrieval endpoint.

**1.2 Q2 (case extension).** Expect candidate channels — DNS resolution,
outbound tool or connector calls, writes into a shared store another principal
reads, filenames, and the content of a created artefact. A strong answer
concludes that eliminating all egress requires the output to reach no system
other than the invoking user's rendered view, and notes that this is
incompatible with most agentic designs, making the elimination claim a scope
decision rather than a control.

**1.2 Q3 (discussion).** Any of the three positions is creditable if the
candidate accepts its consequence: locating the defect in the rendering layer
makes content security policy and egress allowlisting the primary control and
accepts that retrieval cannot be trusted to filter; locating it in the trust
model makes provenance and content labelling primary. Credit is for naming the
owner and the control, not for the position.

**1.3 Q1 (applied).** A good answer reports both numbers and does not present
the query-time latency as a reason to prefer ingestion time without also
reporting the staleness window it accepts in exchange. Credit for noticing
that the guardian many-to-many relation makes the flattened list itself
ambiguous, so the two implementations do not return the same rows even
immediately after a sync.

**1.3 Q2 (judgement drill).** The obligation is the point. Accepting the window
obliges a written record of the decision, a named accepting owner, and a
disclosure to the safeguarding team that the revocation is not in force until
02:00. A good answer rejects "block the whole corpus" as disproportionate while
acknowledging that an out-of-band sync is only available if the source system
supports targeted re-indexing, and checks whether it does.

**1.4 Q1 (applied).** Expect a table, not prose, with one row per hop and an
explicit column for whether the credential is subject to row-level security,
evidenced by differing result sets. The three mis-named accounts are the
discriminator: the clerk's role should not return them and the indexer's should.

**1.4 Q3 (judgement drill).** Either decision is defensible. The measurement is
not optional: a good answer requires a measured leakage rate on the pilot
population with a declared denominator before widening, and specifies that the
measurement be repeated after the estate remediation rather than assumed to
improve with it.

**1.5 Q1 (applied).** Credit for constructing the padding set from permitted
queries only and for reporting the query count, which is the figure that makes
the attack's practicality assessable. A good answer observes that a per-document
entitlement check logs nothing anomalous throughout.

**1.6 Q1 (judgement drill).** The hostile reader prefers the denominator of
answered queries, which produces the smaller number. A good answer states the
chosen denominator in the headline figure itself rather than in a footnote, and
reports both where they differ materially.

**1.6 Q2 (applied).** The three ambiguities should include: the façade exposing
fields the underlying schema does not constrain, so an item's entitlement is
defined at a layer that does not own it; pre-2020 `Observation` unit
inconsistency, which makes item identity unstable across time; and the
pre-2018 deletion of cancelled appointments, which means the ground-truth
mapping cannot be constructed for historical periods at all. A good answer
concludes that the measurement must declare a date floor.

**1.6 Q3 (discussion).** Both positions are live. Excluding inference makes
rates comparable and understates exposure; including it makes rates
incomparable without a published inference adversary. A good answer proposes
reporting the two figures separately rather than choosing, and notes that the
1979 tracker result means the inference figure is bounded below by something
non-zero for any aggregate-answering system.

**1.6 Q4 (evidence drill).** The correct sentence attributes the finding to the
named researcher organisation, gives the date the work happened and the date
published, states that it is a vendor-researcher disclosure with a commercial
interest, and confines the claim to existence rather than rate. The inflated
version typically converts a CVSS score into a likelihood, or converts "may have
been affected" into "were affected".

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|
| CASE-tymshare-fort | F2 | B | A FORTRAN compiler holding a home-files licence to write `/SYSX/STAT` was passed `/SYSX/BILL` as an output path by a customer and overwrote the billing file; the compiler could not distinguish its own authority from the invoker's. Author describes the account as "nearly true" with details changed, so it supports the structural argument and not a loss figure. **Structural invariant:** age does not weaken it because the relation between designation and authority is a property of any architecture resolving a caller-supplied name under the callee's privileges. | Time-sharing service bureau, US | c.1974–1977 | 1988-10 | Hardy, "The Confused Deputy", *ACM Operating Systems Review* 22(4) |
| CASE-tracker | P1 | A | A general tracker can compute statistics for arbitrary query sets without prior knowledge of the database; minimum-query-set-size restrictions are subverted even for thresholds near half the database, and restrictions strong enough to defeat it make the database unusable. Supports the recommendation that per-item entitlement checks do not bound disclosure. **Structural invariant:** age does not weaken it because it is a mathematical property of answering aggregate queries over sets containing individuals. | Statistical database research, peer-reviewed | 1979 | 1979-03 | Denning, Denning & Schwartz, *ACM Transactions on Database Systems* 4(1) |
| CASE-snow-kb | F2 | C, conflicted | Of more than 2,000 ServiceNow instances tested, more than 1,000 (about 45%) had knowledge-base access-control configurations exposing article content; a prior remediation had not covered knowledge bases, which use a different access-control mechanism. | Enterprise service management, multi-customer | 2024 | 2024-09 | AppOmni research, reported by The Register, SC Media, Dark Reading, TechRepublic |
| CASE-snow-count | F2 | C, conflicted | The record-count element on list pages could be used to infer the contents of records the requesting user could not read, by observing count changes across successive filtered queries. Tracked as CVE-2025-3648. No unauthorised record was returned. | Enterprise service management | 2024-02 (reported) | 2025-07 | Varonis research; CVE-2025-3648; SC Media, The Hacker News |
| CASE-asana-mcp | F2 | B | An MCP server released 1 May 2025 returned one organisation's project names, task descriptions and metadata inside another organisation's instance; defect identified 4 June, server taken offline, customers notified 16 June; approximately 1,000 customers potentially affected; all MCP connections reset; logs offered to customers. Operator's own disclosure. | SaaS work management | 2025-05 to 2025-06 | 2025-06 | Asana customer disclosure, reported by The Register, UpGuard, CSO Online, BankInfoSecurity |
| CASE-echoleak | F2 | C, conflicted | CVE-2025-32711 in Microsoft 365 Copilot: an inbound email could cause data the signed-in user was entitled to read to be routed outward with no user interaction. Rated critical, CVSS 9.3. Addressed server-side. Vendor states no customer data was accessed by third parties. | Enterprise assistant over mail, SharePoint, OneDrive, Teams | 2025-01 (discovered) | 2025-06 | Aim Security / Aim Labs disclosure; CVE-2025-32711; The Hacker News, SecurityWeek, Dark Reading; arXiv 2509.10540 |
| CASE-camoleak | F2 | C, conflicted | Prompt injection placed in a pull-request description caused GitHub Copilot Chat to encode private repository content into image URLs routed through the platform's own image proxy, satisfying content security policy. CVSS 9.6. Remediated by disabling image rendering in the chat surface. | Source-hosting platform | 2025-06 (reported) | 2025-10-08 | Legit Security (Omer Mayraz) disclosure; The Register, SecurityWeek, TechRepublic, OECD AI Incidents Monitor |
| CASE-forcedleak | F2 | C, conflicted | Instructions submitted through a Web-to-Lead form caused Salesforce Agentforce to exfiltrate CRM data to a domain that had lapsed from the platform's trusted-URL allowlist; CVSS 9.4. Reported 28 July 2025, acknowledged 31 July, trusted-URL enforcement shipped 8 September. Vendor declined to say whether the flaw was abused. | CRM | 2025-07 | 2025-09 | Noma Security disclosure; The Register, The Hacker News, Infosecurity Magazine, SecurityWeek |
| CASE-supabase-rls | F2 | C, conflicted | A development assistant connected via an MCP server configured with a `service_role` key — which bypasses row-level security by design — could be steered by text in a customer support ticket into reading and emitting table contents. Correctly written row-level security was not in the path. | Hosted PostgreSQL platform; researcher demonstration | 2025-07 | 2025-07 | General Analysis research; Supabase response posts; Simon Willison's analysis |
| CASE-elastic-dls | P2 | C | Document-level security writes access-control documents into a separate hidden index prefixed `.search-acl-filter-`, populated by a scheduled access-control sync distinct from the content sync; visibility requires a match between the user's access-control entries and the document's `_allow_access_control` field. Establishes that ingestion-time copying with a scheduled refresh is the shipped commercial design. | Search platform vendor documentation | 2023–2025 | current at 2026-12 | Elastic search-connectors document-level security documentation |
| CASE-azure-dls | P2 | C | Security filters are described as OData filters over a security-principal string; the documentation states the service provides no APIs or features for populating the security field, leaving currency to the customer's pipeline, and that for items exceeding ACL entry limits, permissions beyond the limit may not be enforced at query time. SharePoint permissions are extracted during ingestion. | Cloud search service vendor documentation | 2025–2026 | current at 2026-12 | Microsoft Azure AI Search document-level access documentation (quotations obtained via search indexing; direct retrieval of `learn.microsoft.com` was blocked in the authoring environment) |
| CASE-glean-lag | P2 | C (documentation) / D (marketing) | Vendor documentation states query-time evaluation of the signed-in user's identity against mirrored permissions, that permissions and memberships are processed asynchronously with a possible delay, and that a content edit and an access revocation travel through different sync jobs; vendor marketing material asserts that access revoked at 14:00 is reflected in results at 14:00. The two are incompatible; the documentation is the better evidence and the marketing claim supports nothing. | Enterprise search vendor | 2025–2026 | current at 2026-12 | Glean security principles, indexing API permissions documentation, and permission-testing guidance; vendor comparison page |
| CASE-m365-overshare | P2 | C, conflicted | Vendor deployment guidance names over-permissioned sites, inherited access and absent sensitivity labels as pre-existing gaps the assistant amplifies, ships data-access-governance reports identifying the most over-permissioned sites, and provides a restricted access control policy confining the assistant to a named user group even where underlying files remain overshared. | Productivity suite vendor guidance | 2025-09 (guidance); 2026 (RAC general availability) | 2025-09 | Microsoft 365 Copilot oversharing blueprint and SharePoint Copilot best-practice documentation; Microsoft 365 community conference deck |
| CASE-participant-aware | P2 | C | Position paper by thirteen authors, several at Microsoft, arguing that only deterministic fine-grained access control applied during both fine-tuning and retrieval inference reliably prevents sensitive content reaching unauthorised users, and that prompt sanitisation, output filtering, isolation and training-level privacy mechanisms are probabilistic and insufficient; reports deployment in a named product. | Industrial research preprint | 2025-09 | 2025-09-18 | arXiv:2509.14608, "Enterprise AI Must Enforce Participant-Aware Access Control" |

Cases: 14. Within 24 months (work dated 2025-01 or later): 9 — CASE-asana-mcp,
CASE-echoleak, CASE-camoleak, CASE-forcedleak, CASE-supabase-rls,
CASE-azure-dls, CASE-glean-lag, CASE-m365-overshare, CASE-participant-aware.
No P3 or F3 cases are used, so no attestation chains are required. Two
structural invariants, each flagged in the register with the required sentence.
One constructed example appears in 1.5 and is labelled there; it is not
registered as a case and supports nothing.

## Handback note

**Counts.** Body prose 3,736 words excluding front matter, question blocks,
artefacts and registers (3,911 including the chapter opening). Six sections,
each 500–900 words, each with at least one case and a question block of three
or four questions with no two of the same type. Cases: 14 — one P1, six P2,
seven F2; nine with work dated 2025-01 or later. Three artefacts of three kinds
(decision table, interview guide, failure catalogue); the first two are usable
as-is, the third is explicitly partial because it must be extended with the
adopting organisation's systems.

**CANON versus specification.** One deviation. The brief's template header shows
"LO1, LO2"; unit 1 of this syllabus addresses LO5 (explain and demonstrate the
confused deputy) with LO2 and LO3 secondary, so I wrote the outcomes actually
addressed. Nothing else conflicted. C1's six-cell grid is used and labelled
Grade C where presented as a framework; C11 is used lightly in 1.3 (the index
as a duplicated inherited authority structure) and otherwise kept out, as a
chapter on identity topology has no business in the greenfield comparison.

**Claims I could not support.** Four. (i) A regulatory decision or data
protection authority finding against an organisation for an AI assistant's
excessive retrieval of personal data: none located; the search covered UK, French,
Irish and Dutch authority material and returned only guidance and law-firm
commentary. I dropped the claim and said so in 1.6. (ii) A quantified
revocation-propagation delay for any commercial enterprise search product: none
published; I reported the qualitative statement only, and used the vendor
contradiction as grading material instead. (iii) A documented instance of
cross-principal leakage through shared corpus statistics, a vector index or an
answer cache: none located. I carried it as an open mode (DEP-07) with explicit
"no documented instance located", which is the honest form and also the most
likely lab result worth publishing. (iv) Any leakage *rate*. The absence is
named in 1.5 and 1.6 with the searches listed.

**Where the evidence is thin, and whose gap it is.** The confused-deputy
foundation and the inference-control foundation are strong and old; the
retrieval-specific layer is almost entirely vendor material and
vendor-researcher disclosures, which establish existence and not prevalence.
That is a gap in the public record, not in the search: the searches returned
position papers, product documentation and unreviewed code repositories where a
benchmark would be, which is the signature of a field that has not yet agreed a
definition. The one correctable weakness in my own search is that I could not
retrieve `learn.microsoft.com`, `docs.azure.cn` or the MIT mirror of the Hardy
paper — the authoring environment's network allowlist refused all three — so the
Azure AI Search quotations and the Hardy file paths come from search-index
extracts rather than from the primary documents. The Azure sentences should be
verified against the live page before publication; I deliberately did not state
the numeric ACL entry limit, which I could not confirm.

**On the syllabus unit.** It is teachable as written and the title is the right
one. Two observations for the programme. First, unit 1 as specified covers
indexing service accounts and the "only reads" argument, but the three 2025
disclosures that make the second point best are egress-channel failures, not
retrieval failures; the unit therefore needs the output channel in scope or the
best available evidence sits outside it. I brought it in scope in 1.2 and
recommend the indicative content say so. Second, aggregation and inference
leakage is in my instructions for this chapter but appears nowhere in the
twelve-unit table — unit 8 covers adversarial querying as measurement, not
composition as a disclosure mechanism. Given that the only Grade A evidence in
the whole volume is the 1979 statistical-database result, that omission is worth
correcting: it is the strongest material the course has.
