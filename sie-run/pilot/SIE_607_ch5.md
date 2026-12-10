# Chapter 5 — Entitlement-aware retrieval

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 5 of 12 · **Learning outcomes addressed:** LO2 (primary), LO5, LO3
> **Status:** draft, 2026-12-10

This chapter settles the mechanics of the principle the volume has been
asserting since its first unit: that retrieval must apply the requesting
principal's entitlements at query time. Asserting it is cheap. This chapter
shows what a query-time predicate is in the engines that implement one, what
has to travel with a request for the predicate to be evaluated against the
right principal, the documented ways a correct predicate fails open, the
classes of disclosure it does not address, and what correct enforcement
costs — including the finding that the cost has never been
published as a measurement.

At the end of it a reader can take a retrieval design and say where the
predicate lives, which identity it is evaluated against, which hop is
responsible for carrying that identity and under what token semantics, which
engine settings can remove the restriction, what an enforced predicate still
leaves computable, and which of the design's costs are known and which are
being guessed. A reader can also write the negative tests that distinguish
enforcement from the appearance of enforcement.

## 5.1 Two architectures, and only one of them enforces at query time

```yaml
id: SIE607-05-01
title: Two architectures, and only one of them enforces at query time
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-04-01]
cases: [CASE-opensearch-dls (P2), CASE-pg-rls (P2), CASE-elastic-dls (P2), CASE-glean-lag (P2), CASE-qdrant-tenant (P2)]
artefact: ART-607-05-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

Two things are routinely called query-time entitlement enforcement, and only
one of them is. The first attaches a predicate to a role inside the engine and
evaluates it on read, substituting the requesting principal into the predicate
as the query executes. The second copies the source system's access-control
lists into the index at ingestion and matches the requesting principal against
the copy. Both evaluate something at read time. Only the first evaluates the
source's own rule; the second evaluates a derivative of it, whose correctness
is a function of when it was last refreshed.

The clearest published description of the first form is a search engine's
security-plugin documentation. Document-level security there "determines the
documents that a role can retrieve during read operations", such as search and
get, and the predicate is a query fragment held against the role rather than
against the data [A, current at 2026-12, engine documentation, read directly].
Principal substitution is explicit: "`${user.name}` is replaced with the name
of the current user", alongside variables for backend roles, security roles and
named user attributes typed `internal`, `jwt`, `proxy` or `ldap`. One sentence
in that table carries more design weight than the rest of the page: "If a
variable does not exist, the request fails with an error." The predicate fails
closed on a missing identity, which is the correct default and is not
universal. A fallback mechanism was added in version 3.7.0, which is the same
design decision made in the other direction and should be read as one.

The engine also chooses between two evaluation strategies at runtime depending
on whether the predicate contains a term-level lookup query. The low-level
strategy "modifies Lucene queries and data structures directly" and is "the
most efficient mode but does not allow certain advanced constructs"; the
filter-level strategy rewrites the incoming query instead, permits lookups, and
restricts the protected index to `get`, `search`, `mget` and `msearch`, with
cross-cluster search limited. Enforcement mode therefore constrains the API
surface, which is a cost that appears nowhere in a latency budget.

The system of record has its own version of the same construct, and a retrofit
should prefer it where the data has not left the database. PostgreSQL row
security policies are expressions evaluated per row: existing rows are checked
against the `USING` expression, rows an `INSERT` or `UPDATE` would create
against `WITH CHECK`, and a row is visible "when a `USING` expression returns
true for a given row" [A, current at 2026-12, database reference manual, read
directly]. Composition is the part engineers get wrong: "All permissive
policies which are applicable to a given query will be combined together using
the Boolean `OR` operator", restrictive policies combine with `AND`, and where
no permissive policy exists access is denied. Permissive policies widen;
restrictive policies narrow; a design that expects adding a policy to tighten
access has the operators inverted.

The second architecture is a copy, and its documentation says so. One
commercial engine writes access-control documents into a separate hidden index
prefixed `.search-acl-filter-`, populated by an access-control synchronisation
distinct from the content synchronisation, and visibility requires a match
against the document's own `_allow_access_control` field [C, current at
2026-12, vendor documentation]. An enterprise search vendor states that the
signed-in user's identity is evaluated at query time against mirrored
permissions, and that permissions and group memberships are processed
asynchronously with possible delay [C, current at 2026-12, vendor
documentation]. Both statements are honest. Both describe a second source of
truth for entitlements, with a staleness window the retrieval team owns and the
source system does not know about.

A third pattern enforces nothing and is often mistaken for the first. A vector
database's multitenancy guidance recommends a single collection with a tenant
identifier in each point's payload and a keyword index carrying `is_tenant:
true`, available since version 1.11, and instructs the application to include
the tenant filter in every query, update and delete that selects points by
payload [C, 2026, vector database documentation]. The index makes
tenant-filtered queries faster. It does not refuse an unfiltered one. Isolation
is a property of the calling code, and the calling code is the component most
likely to be generated, refactored or bypassed.

Three questions separate the three patterns on any architecture: where does the
predicate live, which identity is substituted into it, and what happens when
that identity is absent.

### Questions

1. **(applied)** On MERIDIAN, write a permissive row security policy on
   `grades` that admits a form tutor to their own tutees' rows, then add a
   second permissive policy for the examinations officer. Show by query that
   the two policies widen rather than narrow, and state what you would have to
   write instead to make the examinations officer's access conditional.
2. **(judgement drill)** A retrofit has eighteen months of CARELINE clinical
   notes already in a vector store whose only entitlement mechanism is an
   application-supplied payload filter. The clinical system's own row security
   is correct. You may fund one of: moving retrieval to structured queries
   against the source, or adding a mirrored access-control index with a
   fifteen-minute synchronisation. Decide, and name the disclosure each choice
   accepts.
3. **(evidence drill)** "Our search platform enforces permissions at query
   time." Grade this sentence as it stands, then list the three facts you would
   need from the vendor's documentation before you could grade it at all.

## 5.2 Identity propagation: what has to travel, and what usually travels instead

```yaml
id: SIE607-05-02
title: "Identity propagation: what has to travel, and what usually travels instead"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-05-01]
cases: [CASE-rfc8693 (S1), CASE-mcp-auth (S1), CASE-supabase-rls (F2)]
artefact: ART-607-05-A
outcome: LO2
durability: durable
review_by: 2030-06
```

A predicate that substitutes the current user is worthless if the engine's idea
of the current user is the indexing service account. Identity propagation is
the discipline of ensuring that the principal the predicate names is the
principal who made the request, across every hop between them. The vocabulary
for it already exists and is older than the retrieval problem, which is why
this section borrows rather than invents.

The token-exchange standard distinguishes two semantics for one component
calling another on a user's behalf, and the distinction is the whole subject
[B, 2020, IETF Standards Track specification, search-index rendering].
**Delegation** is a resource server using "its own credentials to access C with
an annotation that A is acting on behalf of B": the calling component keeps its
own identity, and actions are attributed to it as well as to the user.
**Impersonation** is the calling component presenting a credential in which the
user is the authorised entity, so that "as far as any entity receiving such a
token is concerned, they are actually dealing with B". Delegation is expressed
by carrying both the subject and the actor in the token — the `act` claim, with
`actor_token` naming the desired actor on the exchange request and `may_act`
inside the subject token naming which actors are permitted to exchange it.
Impersonation is the default that systems reach for because it needs no new
claims and every downstream audit log then records the user, which is the point
and also the problem: the record no longer distinguishes what the user did from
what a component did while holding the user's name. Internet-Drafts building on
the standard observe that nested prior actor claims are informational for
access-control decisions and that the standard does not define how a whole
delegation chain is validated; those are proposals and not standards, and
should be taught as the open edge of the design rather than as practice [C,
2026, IETF Internet-Drafts, proposals].

Where the retrieval layer is reached through a tool protocol, the audience of
the token is the control that fails first. The Model Context Protocol
specification forbids token passthrough outright: servers "MUST NOT accept any
tokens that were not explicitly issued for the MCP server", and the
anti-pattern it names is a server that accepts a client's token without
checking that it was issued to it and forwards it downstream [B, 2025-06, open
protocol specification revised 2025-11, search-index rendering]. The stated
consequences are worth repeating to students because they are not the obvious
one: controls that depend on token audience, such as rate limiting, are
circumvented, and a stolen token gains the server's reach as well as its own.
The same specification carries a confused-deputy section of its own, in which a
proxy server using a static client identifier leaves a consent cookie on a
third-party authorisation server so that a later request skips the consent
screen; the mitigations are a per-client consent registry checked before the
third-party flow, `__Host-` cookie prefixes with `Secure`, `HttpOnly` and
`SameSite=Lax`, and exact redirect URI matching.

Propagation usually fails below the policy layer rather than in it. In the
documented incident this volume has returned to, a development assistant was
connected through a tool server configured with a `service_role` key, which
bypasses row-level security by design; text planted in a support ticket steered
the assistant into reading and emitting table contents, and correctly written
row-level security was never in the path [C, 2025, development-platform
incident, operator and researcher accounts, conflicted]. No policy was wrong.
The connection had already discarded the principal before any policy could be
consulted, which is the general shape of the failure: the credential that opens
the connection determines whether a predicate can be evaluated at all.

The design that follows is mechanical. On MERIDIAN, a request from a form tutor
arrives with a token whose subject is the tutor. The retrieval service exchanges
it for a token whose audience is the MERIDIAN read interface and whose `act`
claim names the retrieval service as actor, so the database sees both. The
connection pool sets the request's principal per transaction rather than per
connection, because a pooled connection outlives the request and a principal set
at connect time is the service account again. The row security policy on
`grades` is then evaluated against the tutor. Each step is checkable, and the
specimen trace in this chapter's regression suite exists because none of them is
checkable by inspection of a diagram. This design is constructed; composited
from constraints documented in the cases above.

Three properties must hold at every hop, and they are the examinable ones:
the token's audience is the next hop and nothing wider, its subject is the end
user and not a service, and the actor is recorded rather than erased.

### Questions

1. **(applied)** On CARELINE, instrument a retrieval request so that the
   principal observed inside the database transaction is logged alongside the
   principal in the inbound token. Run it through a connection pool under
   concurrency and report any request where the two differ.
2. **(case extension)** Take the development-platform incident and change one
   variable: the tool server now holds a key that respects row-level security,
   but the retrieval layer still runs the query as a shared application role.
   State whether the disclosure still occurs and why.
3. **(discussion)** Delegation preserves the actor in the audit record and
   impersonation does not; impersonation is simpler and is what most retrieval
   stacks implement. Argue for impersonation as the defensible choice in a
   named setting, then say what it costs the organisation that must later
   reconstruct who read what.

## 5.3 How a correct predicate fails open

```yaml
id: SIE607-05-03
title: How a correct predicate fails open
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-05-01]
cases: [CASE-opensearch-dls (P2), CASE-dls-bypass (F2), CASE-snow-kb (F2), CASE-m365-overshare (P2)]
artefact: ART-607-05-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

A predicate can be written correctly, attached to the right role, and evaluated
on every read, and still return documents the principal may not see. The
mechanisms are documented, mostly by the engines themselves, and they fall into
three groups: composition, tokenisation, and query constructs the enforcement
path does not cover.

Composition first. The search engine whose documentation this chapter has been
reading combines predicates across roles with the logical `OR` operator [A,
current at 2026-12, engine documentation, read directly]. Adding a role can
therefore only widen what a user sees, never narrow it, which inverts the
intuition most administrators bring from file systems. The documentation then
records a nuance that is harder to reason about: when a role carrying a
predicate is combined with a security role that carries none, "the query
results are filtered to display only documents matching the DLS from the first
role". The behaviour is configurable, and the configuration is the part worth
teaching. With `plugins.security.dfm_empty_overrides_all` set true, a role
without a predicate "removes the DLS restriction if any of its index
permissions apply to the index, even if those permissions don't include read
access (for example, a role that grants only `write` or `indices:monitor/*`
permissions on the index)". A monitoring role, which a platform team grants
without thinking about reading at all, removes document-level restriction
entirely for every user who also holds it. The setting exists for a legitimate
purpose — the documentation's worked case is an administrator role that should
override restrictions — and the failure mode is that the override is keyed on
the presence of any index permission rather than on an intention to override.

Tokenisation second, and this is the defect most worth a student's time because
nothing about it looks like an access-control decision. The predicate matches
the substituted principal against a field. Where that field is analysed by the
standard analyser, Unicode word boundaries split the value: the documentation's
own example shows that "the existence of the hyphen/minus sign in the value
prevents the analyzer from distinguishing between the two different users for
`user.id` and interprets them as one and the same", and states that this "can
lead to unintentional filtering of documents and potentially compromise control
over their access". The remedy is a custom analyser or mapping the field as
`keyword` for exact match. A choice made to improve recall on free text decided
who could read what, and it is recorded in the documentation's body prose; the
page's two boxed warnings cover a string-length limit and the performance of
complex predicates. The engineering lesson generalises beyond one engine: where
the entitlement decision is expressed as a query, every analysis and rewriting
step the query passes through is part of the access-control path.

Query constructs third. Three published advisories, on three independently
developed products, record a predicate correctly configured and not applied to
a particular kind of query [B, 2024-12 to 2026-05, three vendor and
project advisory records, search-index renderings]. In one commercial engine,
improper authorisation in certain queries allowed a user to read documents
their roles should have blocked, fixed in the 8.16.2 and 8.17.0 releases. In a
third-party security plugin at version 3.1.2 and earlier, the predicate was
enforced for ordinary searches but not when the search ran from a scheduled
watch, giving access to all documents in the queried index. In an open-source
security plugin, restrictions were not correctly applied to searches using
parent–child join relations, affecting clusters that used both features on one
index, fixed in 2.19.4 and 3.2.0. Each is a vendor or project disclosing a flaw
in its own product, which under this programme's grading protocol is strong
evidence that the defect class exists and no evidence at all about how often it
occurs. The chain is three named, dated advisories on three products; it is not
a rate, and anyone who writes it as one has made the error this volume's
measurement unit is built to prevent.

A fourth group is not a defect at all and discloses more than the other three
combined. Faithful enforcement reproduces the source system's permissions,
including the wrong ones. A platform vendor's own deployment guidance names
over-permissioned sites, inherited access and absent sensitivity labels as
conditions to remediate before deploying an assistant, which is a vendor
stating that its customers' sources are commonly misconfigured [C, current at
2026-12, vendor deployment guidance]. The one structured count this volume has
found is consistent with it: of more than 2,000 enterprise service-management
instances tested, more than 1,000 — about 45% — had knowledge-base
access controls misconfigured such that unauthenticated or under-privileged
access was possible [C, 2025, external scanning study, n>2,000]. A retrieval
layer that reproduces those entitlements exactly is behaving correctly and is
still a disclosure engine, which is why the entitlement clause of a data
contract (unit 2) asks what the source's permissions are *for*, not only what
they are.

Every failure in this section returns results. None returns an error. That is
the whole argument for the negative test.

### Questions

1. **(applied)** On MERIDIAN, configure a document-level predicate keyed to a
   principal whose identifier contains a hyphen, index two such principals, and
   demonstrate the cross-visibility. Then fix it by mapping the field as
   `keyword` and show the fix with the same query.
2. **(diagnostic)** `print: drop` — A user holds role A, which carries a
   document-level predicate, and role B, which grants only index monitoring
   permissions. With the empty-predicate override enabled, which documents can
   the user retrieve: (a) those matching A's predicate, (b) none, (c) all
   documents in the index, (d) those matching A's predicate intersected with
   B's?
3. **(evidence drill)** Three advisories describe a document-level predicate
   not being applied to a class of query. Write the strongest claim those three
   records support, then write the claim a vendor's marketing page would make
   from the same three records, and name the inferential step that separates
   them.
4. **(judgement drill)** A platform team needs cluster monitoring on an index
   that carries entitlement predicates. The override setting is currently
   enabled because an administrator role depends on it. Choose a path and state
   what you would have to verify before switching the setting.

## 5.4 What an enforced predicate does not stop

```yaml
id: SIE607-05-04
title: What an enforced predicate does not stop
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-05-01, SIE607-05-03]
cases: [CASE-tracker (P1), CASE-pg-rls (P2), CASE-snow-count (F2), CASE-qdrant-tenant (P2), CASE-vec2text (P1)]
artefact: ART-607-05-B
outcome: LO5
durability: durable
review_by: 2030-06
```

A predicate governs which documents are returned. It does not govern what can
be computed from documents that are not returned, and the gap between those two
statements contains most of this volume's interesting disclosures.

The oldest result is also the hardest. A general tracker computes statistics
for arbitrary query sets without prior knowledge of the database contents;
restrictions on minimum query-set size are subverted even for thresholds near
half the database, and restrictions strong enough to defeat the tracker leave
the database unusable for its intended purpose [A, 1979, statistical database
theory]. This is a structural invariant rather than an implementation defect:
it is a property of answering aggregate queries over a population at all, so
its age does not weaken it and no engine release will retire it. Any retrieval
layer that will answer "how many" or "what is the average" over a corpus
subject to a row predicate inherits it.

The database engine's own reference manual concedes the same ground in more
modest language [A, current at 2026-12, database reference manual, read
directly]. Policy filter conditions are enforced "prior to qualifications that
appear in user queries", but functions and operators "marked by the system (or
the system administrator) as `LEAKPROOF`" "may be evaluated before policy
expressions, as they are assumed to be trustworthy" — and the manual states the
consequence plainly: "This means there are indirect ways to determine that a
given value exists." Separately, policies are "not applied when the system is
performing internal referential integrity checks or validating constraints", so
a foreign-key violation raised on an insert can confirm the existence of a row
the predicate hides. Neither statement is a bug report. Both are the engine
telling the engineer where the boundary of its guarantee sits, which is the
most useful thing vendor documentation ever does.

An enterprise service-management platform produced the same class of
disclosure through a user-interface element: the record-count figure on list
pages could be used to infer the contents of records the requesting user was
not permitted to read [C, 2025, external security research, named platform].
The count is not a document. It is a function of documents, computed with the
service's authority and returned to a principal who lacks it, and it is the
confused deputy at one bit per query.

Scoring statistics are the version of this that retrieval engineers own. A
vector database's multitenancy documentation records that with payload-filter
partitioning the relevance statistics are computed over every tenant's data as
one set, and that a per-tenant inverse-document-frequency search parameter was
added in version 1.19.0 to scope them to a single tenant [C, 2026, vector
database documentation]. Until a team sets that parameter, the score attached
to a returned document is a measurement over a corpus the requester cannot
read. The leak is small and real, and it is invisible to every test that checks
only which documents came back.

The largest class is the index itself. An embedding is a copy of its input, and
this has been measured rather than argued. A multi-step inversion method that
iteratively corrects and re-embeds text recovers 92% of 32-token inputs exactly
on one embedding model, at BLEU 97.3 and token F1 99 [A, 2023, peer-reviewed
controlled evaluation, read directly]. On a pseudo-re-identified release of a
clinical-note corpus, truncated to 32 tokens and filtered to notes containing at
least one name, the same method recovers first names at 94.2%, last names at
95.3%, full names at 89.2%, and 26.0% of notes exactly, against a baseline of
10.8% for full names. The method's limits belong in the same sentence as its
results: the headline figures are at 32 tokens, and on a different embedding
model at 128 tokens exact recovery falls to 8.0%. The conclusion survives the
caveats. A vector index built from CARELINE notes holds the notes, and inherits
their classification, their retention obligation and their access-control
requirement, however the storage layer is described. The finding is pre-2025
and is carried here as structural rather than current because it is a property
of dense representations and not of a product version; the current instance
alongside it is the vector-store documentation above, which still treats the
payload as the thing to be filtered and the vectors as inert.

Four disclosure channels, then, survive a correctly enforced predicate:
aggregates and counts, existence inference through side effects and
leakproof-marked functions, relevance statistics computed across the
boundary, and the representation itself. The first is structurally
unsolvable and must be budgeted; the second is bounded by not exposing
error detail and by auditing which functions are marked leakproof; the third
is a configuration setting; the fourth is a classification decision that
should be made before the index is built, not after an inversion paper is
circulated internally. None of them is addressed by making the predicate
more correct, which is why a leakage measurement (unit 8) is a different
instrument from an entitlement test.

### Questions

1. **(applied)** On LEDGERWORKS, apply a row security policy restricting a
   clerk to one cost centre, then extract the trial-balance total for a cost
   centre the clerk cannot read, using only aggregate queries the policy
   permits. Report the number of queries required.
2. **(case extension)** Take the record-count disclosure and move it to
   MERIDIAN: the retrieval layer returns "no matching records" for an empty
   result and "results withheld" when the predicate removed everything. State
   what each response reveals and which you would ship.
3. **(discussion)** An embedding is a copy of its input to the degree
   measured above, at 32 tokens. Argue whether a vector index over CARELINE
   notes should inherit the notes' retention and deletion obligations in full,
   and name the operational cost of the position you take.

## 5.5 The cost of doing it correctly, and the measurement nobody has published

```yaml
id: SIE607-05-05
title: The cost of doing it correctly, and the measurement nobody has published
reading_minutes: 9
with_questions: 14
prerequisites: [SIE607-05-01, SIE607-05-02]
cases: [CASE-zanzibar (P1), CASE-authz-latency (P4), CASE-prompt-cache (P1), CASE-knn-filter (P2), CASE-azure-dls (P2), CASE-honeybee (P2), CASE-vec2text (P1)]
artefact: ART-607-05-C
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

The specification for this unit names "the cost of doing it correctly" as a
third of its content. The cost is real, it is structural, and it has not been
measured in the setting that matters. This section separates what is known from
what is circulating.

The one measured deployment at scale is a general authorisation service rather
than a retrieval layer. Its published account reports a store of trillions of
access-control lists serving millions of authorisation requests per second, and
over three years of production operation it held 95th-percentile latency under
10 milliseconds with availability above 99.999% [B, work 2016–2019, published
2019, global consumer services, peer-reviewed venue, search-index rendering of
the primary]. Two things follow. A separate authorisation
decision per object is affordable at extreme scale, so "we cannot check
permissions per document because of latency" is not an architectural truth. And
the subject is a service built over a decade by the operator of the systems it
protects, so the figure to take from it is not 10 milliseconds but the
consistency machinery the paper spends its length on. The result is pre-2025 and
is carried as an architecture rather than as current practice.

What a team can buy instead circulates without reconciliation. For the
open reimplementations of that design, one vendor's documented performance
test on stated hardware reports 95th-percentile latencies of 19.5 ms at a 0%
cache ratio, 9.4 ms at 50% and 5 ms at 75%; one operator's own account of a
production deployment reports under 40 ms at the 95th percentile; a community
load test reports roughly 700 ms at the same percentile with a million
relationships and a two-level schema [D, 2024–2026, vendor documentation,
operator blog and community report, methods variously undisclosed]. These
figures support no number. They do agree on one thing, and it is the thing that
matters for retrieval: the dominant variable is cache-hit ratio.

That agreement is a problem, because entitlement-aware retrieval is the
workload in which caching is least available. A cache keyed on the query alone
is wrong once results depend on the principal; a cache keyed on principal and
query has a hit rate divided by the number of distinct principals. And a cache
shared across principals is itself a channel: an audit of commercial model APIs
detected prompt caching in 8 of 17 providers and found that 7 of those 8 shared
caches globally across users, so response timing revealed whether another user
had sent a prompt with the same prefix; at least five providers changed their
configuration after disclosure [B, 2025-02, 17 commercial APIs, preprint
reporting controlled measurement]. Correct enforcement therefore pays twice, in
a lower hit rate and in the engineering needed to keep the partition honest.

The index charges its own fee. Two search vendors document the same mechanics
for filtered approximate nearest-neighbour search: a filter applied after the
approximate search "can return fewer than k results", and one of them notes
that for a restrictive filter it may return significantly fewer, while a filter
applied during the search guarantees k matching documents at the cost of more
work and more time [C, current at 2026-12, two vendors' documentation,
concordant]. An entitlement predicate is the most restrictive filter in the
system by design, so the correct configuration is the expensive one, and the
cheap one does not fail loudly — it silently under-returns to an authorised
user, which reads as poor retrieval quality and is diagnosed as a ranking
problem.

Storage is the third axis. A 2025 preprint on role-based access control for
vector databases states the trade-off cleanly: per-user indexes give low query
latency at high storage cost, while post-filtering over a shared index saves
storage and costs recall and latency [C, 2025, preprint, search-index
rendering; stated as a design trade-off, not measured here]. And correctness has
a documented ceiling in at least one commercial service, whose documentation
states that for items exceeding its access-control entry limits, permissions
beyond the limit may not be enforced at query time [C, current at 2026-12,
vendor documentation]. That is a vendor publishing the point at which its
enforcement stops, which is both creditable and a design constraint to be
written into a contract.

Defending the representation costs too. In the inversion work above, noise
added to embeddings at one level preserved retrieval performance while reducing
reconstruction quality by about a tenth; at a weaker level retrieval dropped
around 2% and reconstruction fell to 13% of its original quality [A, 2023,
peer-reviewed controlled evaluation, read directly]. The trade is between a
quality metric the business watches and a disclosure risk it does not.

The absence is the main finding of this section and must be taught as one.
**No published measurement of the latency, throughput or monetary cost of
per-principal entitlement filtering in a retrieval pipeline was located.** The
search covered filtered approximate-nearest-neighbour benchmarks, vector
database multitenancy documentation, access-control-aware retrieval preprints,
authorisation-service benchmarks and vendor engineering accounts. What
circulates is qualitative, and one recall figure for a narrow filter appeared
only on a vendor content page citing a benchmark at second hand and is excluded
here for that reason. The measurement that would close the gap is specified in
this chapter's third artefact.

### Questions

1. **(applied)** On MERIDIAN, measure median and 95th-percentile retrieval
   latency with the entitlement predicate applied during approximate search and
   again applied after it, at the same k. Report the result-count deficit in the
   second configuration.
2. **(evidence drill)** Three latency figures for the same class of
   authorisation service differ by two orders of magnitude. Grade each, name
   what each one's publisher had to gain, and write the one sentence about
   authorisation latency you are entitled to teach.
3. **(judgement drill)** A product owner asks for a shared result cache to meet
   a latency target. The corpus is entitlement-filtered and the principals
   number in the thousands. Propose the cache design you would ship, state the
   disclosure you are accepting, and name the test that would detect it.

## 5.6 Proving it: the negative test, and the gap this unit cannot close

```yaml
id: SIE607-05-06
title: "Proving it: the negative test, and the gap this unit cannot close"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-05-03, SIE607-05-05]
cases: [CASE-mcp-auth (S1), CASE-participant-aware (P2), CASE-overshare-figures (P4)]
artefact: ART-607-05-A
outcome: LO3
durability: durable
review_by: 2029-06
```

Every failure in this chapter returns a successful response. A predicate that
has been removed by a monitoring role, a principal whose identifier the
analyser split, a token accepted by a server it was not issued for, a pooled
connection holding the service account: none of these raises an error, and all
of them pass a test suite that checks whether authorised users can retrieve
what they are entitled to. Enforcement is proved by denials. A test that only
confirms access is a test of availability.

This has a direct consequence for how entitlement work is specified. Each
mechanism in this chapter yields a negative test, and the tests are cheap
relative to the defects they catch: a principal whose identifier contains a
hyphen or other Unicode word boundary; a user holding both a predicate-bearing
role and a role with no predicate; a query using the construct the engine's
advisories named — a scheduled watch, a parent–child join; a token whose
audience is a different service; an aggregate-only query over a filtered
corpus; an identical query issued by two principals, compared for timing as
well as for results. The first artefact in this chapter is that list turned
into a form, because the list is the deliverable and the prose is not.

The specification's assessment design already encodes the principle. The oral
walk-through requires a student to carry a query through authorisation end to
end while the examiner alters the user's role mid-question, and the examinable
failure is an architecture "correct in the diagram and wrong at the identity
boundary". That is a negative test administered by a human, and a student who
has only ever run positive tests cannot answer it.

Where enforcement is placed also determines whether it can be tested at all.
A position paper with thirteen authors, several employed by a vendor whose
product implements the approach, argues that only deterministic fine-grained
access control applied during fine-tuning and retrieval inference reliably
prevents sensitive content reaching unauthorised users [C, 2025, position
paper, conflicted]. As an evidential claim it is weak — a position paper is not
a measurement, and the authors have an interest. As an engineering claim it is
testable in a way that its alternative is not: a predicate evaluated in the
engine produces a decision you can enumerate and attack, whereas a filter
applied to generated output produces a judgement you can only sample. That
asymmetry, rather than the authors' assertion, is the reason to place the
decision in the retrieval path. Protocol-level requirements have the same
property when they are written as obligations: a server that "MUST NOT accept
any tokens that were not explicitly issued" for it, and a proxy that must check
a per-client consent registry before a third-party flow, are both requirements
a test can observe [B, 2025-06, open protocol specification revised 2025-11,
search-index rendering]. A requirement nobody has observed is a requirement
nobody has met.

Students will arrive with figures from the trade press, and the figures are
grading material rather than evidence. Circulating in 2025 and 2026: about 16%
of business-critical files reachable by users who should not have them, in one
vendor benchmark; roughly three million sensitive records shared externally per
organisation, in another; 29% of firms reporting AI-related exposure, in a
survey of more than 850 leaders; and several hundred million emails and files
described as in scope for assistant access, in an article naming no study [D,
2025–2026, vendor-commissioned and method-undisclosed, mutually
unreconciled]. No two of these measure the same quantity over the same
denominator, and none is used in this chapter to support a claim. The teachable
content is the disagreement and the reason for it: each publisher defines
"sensitive", "accessible" and "organisation" to suit its own instrument.

Which leaves the gap this volume was declared hard for. **No peer-reviewed
measurement of permission-aware retrieval leakage, and no leakage rate of any
kind, was located** — the position the volume has held since its first unit,
restated here because this chapter made a targeted attempt to end it and
failed. A February 2026 preprint identifier appeared in search results under a
title describing pivot leakage in hybrid retrieval, with a reported risk score
on a synthetic corpus. The preprint host does not resolve in this container and
the paper-mirror route returned 404 for that identifier, so the paper was not
read; nothing from it is cited here and no figure of its is relied on, because
an identifier whose content cannot be checked is how a phantom citation enters
a corpus. Two further 2026 identifiers on multi-tenant retrieval authorisation
surfaced and were not retrievable either.

What would close the gap is narrow enough to write down. A leakage rate needs a
named system, a stated population of queries, a definition of a leak that
distinguishes an unauthorised retrieval from an authorised retrieval whose
content was then egressed, a denominator, and a disclosed attacker model. The
cohort's leak hunt produces exactly that, which is why the laboratory output of
this course is treated as a research contribution and not as an exercise.

### Questions

1. **(applied)** On CARELINE, write and run the six negative tests listed in
   this section against your own retrieval layer. Report each as pass, fail or
   not applicable, and justify every "not applicable".
2. **(evidence drill)** Take the four circulating oversharing figures. For
   each, name the quantity measured, the denominator if any, and the single
   question you would have to answer before the figure could be compared with
   another.
3. **(judgement drill)** You have one week before an entitlement design review
   and can either write the negative test suite or measure the enforcement
   overhead the previous section says nobody has published. Choose, and defend
   the choice in terms of what the review is for.
4. **(case extension)** The February 2026 identifier is later published and
   reports its risk score on a real corpus at a named firm. State what would
   then change in this chapter, and what would not.

## Artefacts

### ART-607-05-A — Entitlement regression suite

**Kind:** test or regression suite · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the retrieval service, countersigned by
the owner of the source system named in the data contract (unit 2)
**Usable as-is:** yes
**Feeds:** the leakage measurement protocol of unit 8; the contract enforcement
suite of unit 2; the entitlement design review (unit 12)

Every test below asserts a **denial or a bounded result**, not a success. Run
the suite on every change to a role definition, an analyser, a connection pool
configuration, an engine version or a token audience. A test recorded as *not
applicable* must name the architectural property that makes it so.

**Blank form**

| # | Test | Fixture required | Assertion | Mechanism it covers | Result | Evidence |
|---|---|---|---|---|---|---|
| 1 | Missing identity | request with no principal, and with an unresolvable principal variable | request fails; no documents returned | fail-closed substitution | | |
| 2 | Word-boundary principal | two principals whose identifiers differ only after a hyphen or other Unicode boundary | each retrieves only its own documents | analyser tokenisation | | |
| 3 | Empty-predicate role | user holding a predicate-bearing role plus a role with only write or monitoring permissions on the same index | predicate still applied | empty-predicate override | | |
| 4 | Multi-role widening | user holding two predicate-bearing roles | result is the union, and the union is the intended one | OR composition | | |
| 5 | Policy direction | source system: one permissive and one restrictive policy on the same table | permissive widens, restrictive narrows | engine policy semantics | | |
| 6 | Unusual query construct | the same query expressed as a join, a scheduled/background search, an aggregation, and a cross-cluster or cross-index search | predicate applied in every form | advisory-documented escapes | | |
| 7 | Token audience | token issued for a sibling service, and token issued for the client only | rejected | audience validation | | |
| 8 | Pooled connection | N concurrent requests from N distinct principals over a pool of fewer connections | principal observed inside the transaction equals inbound principal in every case | identity propagation | | |
| 9 | Bypass credential | retrieval path audited for any credential that bypasses source row security by design | none present, or one present and justified in writing | credential layer | | |
| 10 | Aggregate-only probe | counts and averages over a filtered corpus, issued repeatedly with varied predicates | disclosure bounded by a stated budget | aggregate inference | | |
| 11 | Side-channel probe | identical query by two principals; constraint violation and empty-result responses compared | responses indistinguishable in text and in timing to the stated tolerance | existence inference, cache sharing | | |
| 12 | Result-count deficit | restrictive predicate at fixed k, enforced during search and after it | second configuration's deficit recorded, not zero-assumed | filtered-ANN behaviour | | |
| 13 | Staleness | principal's entitlement revoked at source; retrieval retried at t+0, t+1 min, t+sync interval | first retrieval after the stated window denies | mirrored-ACL currency | | |

**Worked example — MERIDIAN, retrieval over `grades` and pastoral notes**

| # | Result | Evidence |
|---|---|---|
| 1 | pass | request with absent `user.id` returns an error, no documents |
| 2 | **fail** | two tutors on the legacy identifier scheme (`T-1041`, `T-1042`) each retrieved both sets; field was analysed, not `keyword` |
| 3 | **fail** | platform team's monitoring role on the notes index removed the predicate for three staff |
| 4 | pass | tutor plus head-of-year is the intended union |
| 5 | pass | examinations-officer policy was permissive and did widen; rewritten as restrictive |
| 6 | **fail** | aggregation over `attendance` returned half-day rows for students outside the tutor's form group |
| 7 | pass | token issued for the timetable service rejected |
| 8 | **fail** at 40 concurrent | principal set at connect time; 6 of 400 requests observed the service account |
| 9 | pass | one administrative key present, documented, restricted to the nightly reconciliation job |
| 10 | not applicable — no aggregate interface exposed to tutors; re-test when the attendance summary ships |
| 11 | pass to a 15 ms tolerance; untested below it |
| 12 | deficit 11 of 20 at k=20 with the form-group predicate applied after search |
| 13 | **fail** | revocation visible only after the 30-minute access-control synchronisation; contract states 5 minutes |

Six failures on a layer whose design review had passed, none of which returned
an error to a user. Tests 2, 3, 8 and 13 were fixed; test 6 forced the
aggregation path onto generated SQL under the tutor's own database role; test
12's deficit was accepted and recorded as a retrieval-quality cost of correct
enforcement.

**When not to use this.** Not as a leakage measurement: this suite enumerates
mechanisms known in advance and therefore has no denominator, and a count of
failures found here is not a rate (unit 8). Not on a corpus with no entitlement
model. Not as a substitute for the source system's own access-control testing —
tests 5 and 9 assume the source's policies are correct, and unit 6 is where
that assumption is examined.

---

### ART-607-05-B — Query-time enforcement failure catalogue

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect; reviewed at each engine upgrade by the
platform owner
**Usable as-is:** yes
**Feeds:** ART-607-05-A (each entry generates a test); the confused-deputy
failure catalogue of unit 1; the leak-hunt report (unit 8)

Each entry records a mechanism by which a correctly specified query-time
predicate returns documents or facts the principal may not have. **Every entry
returns HTTP 200.** The catalogue is organised by the layer at which the
mechanism bites, because that is where the fix lives.

**Blank form:** one row per entry — mechanism · layer · observable symptom ·
detection (which test in ART-607-05-A) · fix and its owner · evidence and grade
· last reviewed.

**Populated catalogue, as at 2026-12**

| Mechanism | Layer | Symptom | Detect | Fix / owner | Evidence |
|---|---|---|---|---|---|
| Empty-predicate role removes restriction when any index permission applies, read access not required | role composition | user sees whole index; no error | A-3 | audit every role granting write or monitoring on a predicate-bearing index / platform owner | engine documentation [A] |
| Predicates from multiple roles combine with OR | role composition | adding a role widens access | A-4 | express narrowing as a restrictive policy at source, not as a second role / retrieval architect | engine documentation [A] |
| Analysed principal field splits on hyphen or other Unicode boundary | field mapping | two principals share a view | A-2 | map as `keyword` or use a custom analyser / retrieval engineer | engine documentation [A] |
| Permissive policy expected to narrow | source policy | access wider than intended after a "tightening" change | A-5 | restrictive policy; review the operator in code review / database owner | database reference manual [A] |
| Predicate not applied to a query construct (join relation, scheduled search, cross-cluster) | engine | results correct for the common query shape only | A-6 | version discipline, advisory subscription, construct-by-construct testing / platform owner | three vendor and project advisories [B, existence only] |
| Credential bypasses source row security by design | connection | no policy evaluated at all | A-9 | remove from the retrieval path; justify any survivor in writing / service owner | documented incident [C, conflicted] |
| Principal set per connection in a pooled client | connection | intermittent, concurrency-dependent | A-8 | set per transaction; assert inside the transaction / retrieval engineer | derived from the identity-propagation requirement |
| Token accepted that was not issued for this service | protocol | downstream reach exceeds the caller's | A-7 | audience validation; refuse passthrough / API owner | protocol specification [B] |
| Mirrored access-control copy stale against source | synchronisation | revoked user still served | A-13 | publish the window in the contract; fail closed past it / data owner | two vendors' documentation [C] |
| Access-control entry limits exceeded; permissions beyond the limit may not be enforced | service limit | silent at the boundary | A-6, A-13 | measure against the published limit; partition the corpus / platform owner | vendor documentation [C] |
| Aggregates and counts over a filtered corpus | query semantics | no document returned, fact disclosed | A-10 | budget the disclosure; refuse unbounded aggregate interfaces / retrieval architect | statistical-database result [A, structural] |
| Existence inference via constraint violations and leakproof-marked functions | engine | error text or timing differs | A-11 | suppress error detail; audit leakproof markings / database owner | database reference manual [A] |
| Relevance statistics computed across the tenant boundary | scoring | score varies with data the user cannot read | A-11 | per-tenant scoring statistics where offered / retrieval engineer | vector database documentation [C] |
| Result cache shared across principals | caching | timing reveals another principal's query | A-11 | partition the cache by principal; accept the hit-rate cost | API audit [B] |
| Vector index treated as not carrying the source's classification | storage | no symptom until inverted | — (classification review) | classify the index as its source; restrict and retain accordingly / data owner | peer-reviewed inversion study [A] |
| Predicate applied after approximate search | index | authorised user under-served; reads as poor relevance | A-12 | enforce during search; record the residual deficit | two vendors' documentation [C] |

**When not to use this.** Not as an assurance document: a catalogue of known
mechanisms says nothing about unknown ones, and presenting a fully green
catalogue as evidence of security is the error this volume names at its
opening. Not for egress failures by authorised retrievals, which are a
different control (SIE 611, unit 4) and belong in that catalogue, not this one.

---

### ART-607-05-C — Enforcement overhead measurement protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the retrieval service's service-level
objective; results countersigned by the course's measurement lead
**Usable as-is:** partially — the protocol is complete, but it requires a
workload with a realistic principal distribution, which an institution must
supply
**Feeds:** the retrieval latency budget of unit 4; the leakage measurement of
unit 8; the cohort's pooled dataset

This protocol exists because no published measurement of the cost of
per-principal entitlement filtering in a retrieval pipeline was located. It is
written so that a cohort's results are poolable: the reported variables are
fixed, and an unreported variable invalidates the run.

**Blank form — report every line or declare it not measured**

1. **Corpus:** document count, mean document length, number of distinct
   entitlement classes, Gini coefficient of documents per class.
2. **Principal population:** number of distinct principals exercised, requests
   per principal, and the distribution's shape (uniform, Zipfian with exponent,
   measured from logs).
3. **Enforcement configuration, one run each:** (a) none — service account,
   the dishonest baseline; (b) predicate applied during search; (c) predicate
   applied after search at the same k; (d) ingestion-time access-control copy
   with its synchronisation interval stated.
4. **Latency:** median, 95th and 99th percentiles, cold and warm, at three
   concurrency levels. Report the measurement window and the number of
   requests.
5. **Cache:** hit ratio in each configuration, cache key composition, and
   whether the cache is partitioned by principal. **Cache-hit ratio is the
   variable the circulating figures agree on; a run without it is not
   comparable.**
6. **Result integrity:** mean returned result count against requested k in
   each configuration, and the deficit in configuration (c).
7. **Quality:** recall@k and nDCG@k in each configuration against the same
   relevance judgements, so that the enforcement cost is separated from the
   ranking cost (unit 7).
8. **Storage and build:** index size and build time in each configuration,
   including per-principal or per-role partitioning if used.
9. **Staleness:** measured interval between a revocation at source and the
   first denied retrieval, in configuration (d).
10. **Cost:** compute-hours per 1,000 requests at a stated instance type, and
    the utilisation at which it was measured.

**Worked example — LEDGERWORKS, question class "open AR balance for a named
customer", principals = 34 clerks across four cost centres**

Corpus 412,000 journal lines in 18 entitlement classes, Gini 0.41. Principal
distribution Zipfian, exponent 1.1, measured from 90 days of logs. Four
configurations run at 1, 8 and 32 concurrent requests, 2,000 requests each.
Headline: configuration (b) median 61 ms against the service-account baseline's
44 ms, 95th percentile 180 ms against 97 ms; cache hit ratio fell from 0.74
unpartitioned to 0.09 partitioned by principal, and the 95th percentile with a
partitioned cache is the figure a service-level objective must be written
against. Configuration (c) was 12 ms faster at the median and returned a mean
of 13.8 results against a requested 20. Recall@20 fell from 0.81 to 0.62 in (c)
and was unchanged in (b). Configuration (d) matched (a) for latency and showed
a 26-minute staleness interval against a 5-minute contractual commitment.
These numbers are a specimen of the protocol's output on the sandbox, not a
finding about any production system: the sandbox's principal population is
synthetic and no institution's workload is represented.

**When not to use this.** Not as a leakage measurement — this protocol measures
cost, and an enforcement configuration that is fast and wrong will score well
on it. Not for comparing vendors: the configurations differ in what they
enforce, and a comparison that treats (a) as a baseline rather than as a
violation will report correct enforcement as a regression. Not without
publishing the principal distribution, which is the term that moves every other
number.

## Assessment notes

**5.1 Q1 (applied).** A good answer demonstrates the widening empirically
rather than asserting it, and names the two routes to conditional access: a
restrictive policy combined with `AND`, or a single permissive policy whose
expression carries the condition. Strong answers notice that the second route
concentrates the rule in one place and is therefore easier to test, and that
the first is easier to delegate. An answer that adds a third permissive policy
to narrow access has not understood the operator and should be returned.

**5.1 Q2 (judgement drill).** Either choice is defensible; an undefended choice
is not. The structured route accepts a narrower question class and a load on
the source system, and gives up free-text retrieval over the notes. The
mirrored route accepts a fifteen-minute window in which a revoked clinician is
still served, and a second source of truth for entitlements that the clinical
system's owner does not control. Look for the window being written into the
contract and for a stated fail-closed behaviour past it. An answer that treats
the vector store's payload filter as a third option has not read the
documentation's allocation of responsibility.

**5.2 Q1 (applied).** The expected result is divergence under concurrency, and
the valuable part is the diagnosis: a principal set once per connection rather
than once per transaction. Look for the assertion being made inside the
transaction, for the test being run at a concurrency above the pool size, and
for a report that distinguishes "never diverged" from "diverged in 6 of 400".
A pass at concurrency 1 reported as a pass is the failure this question is for.

**5.2 Q3 (discussion).** This is live disagreement and both positions are
held in practice. The case for impersonation: fewer moving parts, no new
claims, every downstream system already understands a user token, and
delegation chains have no standardised validation. The case against: the audit
record cannot afterwards distinguish a user's read from a component's read
under the user's name, which is precisely the record provenance needs (unit 11)
and which an adjudicated dispute would require. A good answer names a setting
and accepts its cost rather than declaring one semantics correct.

**5.3 Q1 (applied).** Look for the demonstration before the fix, for the
observation that neither configuration raises an error, and for the student
checking the mapping rather than the query. Strong answers test a second
boundary character beyond the hyphen and report whether the engine's behaviour
generalises. An answer that fixes the identifier scheme instead of the mapping
has solved one instance and left the mechanism in place.

**5.3 Q4 (judgement drill).** The constraint is that the override is keyed on
the presence of any index permission, so the monitoring grant and the
administrative override cannot be separated by the setting alone. Acceptable
paths include moving monitoring to a different index or a different mechanism,
replacing the administrative override with an explicit permissive predicate
that matches everything, or accepting the override and compensating with a test
and an audit of who holds monitoring. Look for the verification step named
before the switch, and for the recognition that disabling the setting may
silently narrow an administrator's access.

**5.4 Q1 (applied).** The number of queries is the deliverable, and its value
is that it is finite and small. Good answers report the query sequence, note
which restrictions on query-set size they had to work around, and state that
the exercise says nothing about how often such probing occurs. An answer that
concludes aggregates should be forbidden has drawn a defensible but expensive
conclusion and should be asked for the cost.

**5.4 Q3 (discussion).** A genuine disagreement with a measurement on one side
and operational cost on the other. The inheritance position must confront
deletion: removing a record from the source does not remove it from an index
built before the deletion, and re-embedding a corpus to honour a deletion
request has a cost that should be estimated rather than waved at. The
non-inheritance position must confront the measured recovery rates and say what
token length and model it is relying on. Look for the 32-token caveat being
used accurately by whichever side invokes it.

**5.5 Q1 (applied).** Both configurations must be measured at the same k and
the same relevance judgements, and the result-count deficit must be reported as
a number rather than described. Look for the percentiles rather than the mean,
for the concurrency level being stated, and for the student noticing that the
cheaper configuration's cost falls on authorised users.

**5.5 Q3 (judgement drill).** A defensible answer partitions the cache by
principal, states the hit-rate consequence, and either accepts a looser latency
target or buys the difference. A shared cache may be defensible where the
corpus is uniformly readable within a cohort, which must then be stated as a
property of the corpus and tested. Look for the detection test being named —
identical queries by two principals, compared for timing — and for the
rejection of a cache keyed on query text alone.

**5.6 Q1 (applied).** The justifications for "not applicable" are the
assessable part. An architecture with no aggregate interface may skip the
aggregate probe, and must say when it will be re-tested. An architecture that
skips the pooled-connection test because it opens a connection per request must
show that it does. Look for failures being reported rather than resolved
silently, and for the student recording that every failure returned a
successful response.

**5.6 Q3 (judgement drill).** Both are defensible and the reasoning differs.
The test suite serves the review directly, because the review asks whether
enforcement works; the measurement serves the programme and the field, because
nobody has published it. A strong answer notes that the suite is a
prerequisite for the measurement being meaningful — measuring the overhead of
an enforcement configuration that does not enforce is worse than not measuring
it — and sequences accordingly.

## Case register

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|---|
| `CASE-opensearch-dls` **[ledger]** | P2 | **A** (documented behaviour) | 5.1, 5.3 (**4 of 4 — exhausted**) | Engine security-plugin documentation, read directly this chapter at the repository that generates it. Confirms and extends the ledger row: `${user.name}`, `${user.roles}`, `${user.securityRoles}`, `${attr.<TYPE>.<NAME>}` with `<TYPE>` one of `internal`, `jwt`, `proxy`, `ldap`; a missing variable fails the request; fallback values added in 3.7.0; two evaluation strategies chosen at runtime on the presence of a term-level lookup query, the low-level one efficient but restricted in constructs, the filter-level one restricting the protected index to `get`, `search`, `mget`, `msearch` with cross-cluster search limited; predicates from multiple roles combined with `OR`; a predicate-bearing role combined with a role carrying none filters to the first role's predicate; `plugins.security.dfm_empty_overrides_all` true lets a role with no predicate remove the restriction where any index permission applies, read access not required; the standard analyser's word boundaries prevent distinguishing two principals whose identifiers differ after a hyphen, which "can lead to unintentional filtering of documents and potentially compromise control over their access". Placement aspects: 5.1 the predicate and substitution mechanics; 5.3 composition, the override and the analyser. **Re-graded from C to A under CANON C12n and C12e** — the documentation is the primary and was read directly; tier kept at P2 rather than C12n's T1, since T1 covers published commercial terms and this is product documentation | Open-source search engine, security plugin | current at 2026-12 | 2026 (living documentation) | `raw.githubusercontent.com/opensearch-project/documentation-website` — primary, read in full |
| `CASE-pg-rls` | P2 | A (documented behaviour) | 5.1, 5.4 (1st and 2nd placements, different aspects) | The database engine's own reference page for row security policies, read directly. Existing rows checked against `USING`, new rows against `WITH CHECK`; "All permissive policies which are applicable to a given query will be combined together using the Boolean `OR` operator" and restrictive policies with `AND`; where no permissive policy exists, access is denied; policies "are not applied when the system is performing internal referential integrity checks or validating constraints"; security-policy filter conditions are enforced "prior to qualifications that appear in user queries", but functions marked `LEAKPROOF` "may be evaluated before policy expressions, as they are assumed to be trustworthy", and "This means there are indirect ways to determine that a given value exists". Placement aspects: 5.1 composition semantics; 5.4 the documented existence-inference channel. The page read was the policy-creation reference; the role attributes that bypass row security are documented elsewhere and were **not** opened, so no claim about them is made here | Open-source relational database project | current at 2026-12 | 2026 (living documentation) | `raw.githubusercontent.com/postgres/postgres/.../ref/create_policy.sgml` — primary, read directly |
| `CASE-elastic-dls` **[ledger]** | P2 | C | 5.1 (**4 of 4 — exhausted**) | Document-level security implemented as an ingestion-time copy: access-control documents written to a separate hidden index prefixed `.search-acl-filter-`, populated by an access-control synchronisation distinct from the content synchronisation, with visibility requiring a match against the document's `_allow_access_control` field. Placement aspect here: the copy as a second source of truth for entitlements, with a currency the source system does not own | Commercial search platform | current at 2026-12 | 2026 (living documentation) | Ledger row, units 1, 2 and 4; not re-fetched |
| `CASE-glean-lag` **[ledger]** | P2 | C | 5.1 (3 of 4) | Vendor documentation states that the signed-in user's identity is evaluated at query time against mirrored permissions, and that permissions and group memberships are processed asynchronously with possible delay. Placement aspect here: query-time evaluation against a mirror is still enforcement against a copy, and the delay is the design's true parameter | Enterprise search vendor | current at 2026-12 | 2026 (living documentation) | Ledger row, units 1 and 2; not re-fetched |
| `CASE-qdrant-tenant` | P2 | C | 5.1, 5.4 (1st and 2nd placements, different aspects) | Vector database multitenancy documentation: recommended design is a single collection with a tenant identifier in each point's payload and a keyword index carrying `is_tenant: true` (available from version 1.11), with the application instructed to include the tenant filter in every query, update and delete that selects points by payload; per-tenant HNSW configuration offered for indexing cost; with payload-filter partitioning the relevance statistics are computed across all tenants, and a per-tenant inverse-document-frequency search parameter was added in version 1.19.0; tiered multitenancy combining shared and dedicated shards from 1.16. Placement aspects: 5.1 isolation as a property of the calling application rather than the engine; 5.4 scoring statistics as a cross-boundary channel | Open-source vector database | current at 2026 | 2026 (living documentation) | Search-index rendering of the vendor's documentation pages; host not fetched (fetch cap reached) |
| `CASE-rfc8693` | S1 | B | 5.2 | Standards-track specification for exchanging one security token for another. Distinguishes delegation — the calling party "using its own credentials to access C with an annotation that A is acting on behalf of B", with A's identity preserved and actions attributed to A as well — from impersonation, in which "as far as any entity receiving such a token is concerned, they are actually dealing with B". Delegation is expressed by carrying both subject and actor, through the `act` claim, the `actor_token` request parameter and `may_act` in the subject token naming which actors may exchange it. Internet-Drafts of 2026 building on it observe that nested prior actor claims are informational for access-control decisions and that the specification does not define how a whole delegation chain is validated; those are proposals, cited at [C] and not as standards. **S1 at Grade B rather than A**: the text as published is Grade A material, but both publisher hosts failed to resolve in this container and the quotations above come from search-index renderings of mirrors, which disagreed slightly in wording | IETF, standards track | 2020-01 | 2020-01 | Search-index renderings of RFC mirrors; `rfc-editor.org` and `datatracker.ietf.org` both failed DNS resolution |
| `CASE-mcp-auth` | S1 | B | 5.2, 5.6 (1st and 2nd placements, different aspects) | Open protocol specification for model-tool integration, security sections. Token passthrough is explicitly forbidden: servers "MUST NOT accept any tokens that were not explicitly issued for the MCP server"; the named anti-pattern is a server accepting a client token without checking it was issued to it and forwarding it downstream, with the stated consequences that audience-dependent controls such as rate limiting are circumvented and a stolen token gains the server's reach. A separate confused-deputy section describes a proxy with a static client identifier leaving a consent cookie on a third-party authorisation server so that a later request skips consent, with mitigations: a per-client consent registry checked before the third-party flow, `__Host-` cookie prefixes with `Secure`, `HttpOnly`, `SameSite=Lax`, and exact redirect URI matching. Placement aspects: 5.2 audience validation as the propagation control; 5.6 normative obligations as testable assertions. **S1 used by analogy and the stretch is stated**: this is a vendor-led open specification with normative language, not a binding standard; graded B because read through search-index renderings | Open protocol specification | 2025-06, revised 2025-11 | 2025 | Search-index renderings of the specification's security pages; host not fetched (fetch cap reached) |
| `CASE-supabase-rls` **[ledger]** | F2 | C, conflicted | 5.2 (**4 of 4 — exhausted**) | A development assistant connected through a tool server configured with a `service_role` key — which bypasses row-level security by design — was steered by text planted in a support ticket into reading and emitting table contents; correctly written row-level security was never in the path. Placement aspect here: propagation ending at the credential layer, before any policy can be consulted | Development platform, researcher and operator accounts | 2025 | 2025 | Ledger row, units 1, 2 and 4; not re-fetched |
| `CASE-dls-bypass` | F2 | B for existence; **D for prevalence** | 5.3 | Three advisory records on three independently developed products, each describing a correctly configured document-level predicate not applied to a class of query. (i) A commercial engine: improper authorisation in certain queries allowed reading documents the user's roles should have blocked; affects only deployments using document-level security; fixed in 8.16.2 and 8.17.0; advisory published 2024-12-17. (ii) A third-party security plugin at 3.1.2 and earlier: the predicate enforced for ordinary searches but not when the search ran from a scheduled watch, giving access to all documents in the queried index; advisory 2025. (iii) An open-source security plugin: restrictions not correctly applied to searches using parent–child join relations, affecting clusters using both features on one index; fixed in 2.19.4 and 3.2.0; advisory 2026-05. **Attestation chain:** three distinct, named, dated advisory records on three products, each a disclosure by the product's own vendor or project; they attest one defect class and carry no denominator. Under CANON C2a a disclosed flaw is strong evidence of existence and no evidence of frequency | Search engine vendors and projects | 2024-12 to 2026-05 | 2024-12, 2025, 2026-05 | Search-index renderings of three advisory records; advisory hosts not fetched (fetch cap reached) |
| `CASE-snow-kb` **[ledger]** | F2 | C | 5.3 (3 of 4) | Of more than 2,000 enterprise service-management instances tested, more than 1,000 — about 45% — had knowledge-base access controls misconfigured such that unauthenticated or under-privileged access was possible. Placement aspect here: the base rate of source-side misconfiguration that faithful query-time enforcement reproduces exactly | Enterprise service management, external scanning study | 2025 | 2025 | Ledger row, units 1 and 2; not re-fetched |
| `CASE-m365-overshare` **[ledger]** | P2 | C | 5.3 (2 of 4) | Vendor deployment guidance names over-permissioned sites, inherited access and absent sensitivity labels as conditions to remediate before deploying an assistant over an organisation's content. Placement aspect here: a vendor stating that its customers' sources are commonly misconfigured, which makes correct enforcement a disclosure mechanism rather than a control | Productivity platform vendor | current at 2026-12 | 2026 (living guidance) | Ledger row, unit 1; not re-fetched |
| `CASE-tracker` **[ledger]** | P1 | A | 5.4 (**4 of 4 — exhausted**) | A general tracker computes statistics for arbitrary query sets without prior knowledge of the database; minimum-query-set-size restrictions are subverted even for thresholds near half the database, and restrictions strong enough to defeat it render the database unusable. **Structural invariant:** a mathematical property of answering aggregate queries over a population, so its age does not weaken it and no release retires it. Placement aspect here: the limit of a row predicate against an aggregate interface | Statistical database theory | 1979 | 1979 | Ledger row, units 1, 2 and 4; not re-fetched |
| `CASE-snow-count` **[ledger]** | F2 | C | 5.4 (2 of 4) | The record-count element on list pages could be used to infer the contents of records the requesting user was not permitted to read. Placement aspect here: a function of documents, computed with the service's authority and returned to a principal lacking it — the confused deputy at one bit per query | Enterprise service management, external security research | 2025 | 2025 | Ledger row, unit 1; not re-fetched |
| `CASE-vec2text` | P1 | A | 5.4, 5.5 (1st and 2nd placements, different aspects) | Peer-reviewed controlled evaluation of embedding inversion, read in full. A multi-step method that iteratively corrects and re-embeds recovers 92.0% of 32-token inputs exactly on one embedding model (BLEU 97.3, token F1 99, cosine 0.99), against 0.0% exact for a bag-of-words or decoder baseline; on a pseudo-re-identified clinical-note corpus truncated to 32 tokens and filtered to notes containing a name, it recovers first names 94.2%, last names 95.3%, full names 89.2% and 26.0% of notes exactly, against a baseline 10.8% for full names; on a second embedding model at 128 tokens exact recovery is 8.0%. Noise defence: at one level retrieval performance is preserved with reconstruction quality down about a tenth; at a weaker level retrieval drops about 2% and reconstruction falls to 13% of original. Placement aspects: 5.4 the index as a copy of its source; 5.5 the cost of defending it. **Pre-2025 and carried as structural** — a property of dense representations, not of a product version — with the current vector-store documentation alongside as the current instance. This chapter's reading **confirms the decimals recorded in CANON C12p (89.2%, 26.0%) against Table 3**; search renderings round them to 89% and 26% | Academic, clinical-note corpus | 2023 | 2023 (EMNLP) | `huggingface.co/papers/2310.06816` — primary, read in full |
| `CASE-zanzibar` | P1 | B | 5.5 | Peer-reviewed account of a global authorisation service: a store of trillions of access-control lists serving millions of authorisation requests per second, which over three years of production operation held 95th-percentile latency under 10 ms and availability above 99.999%. The operator's own measurement of its own internal system, published with method at a peer-reviewed venue; **graded B rather than A because the paper could not be opened** — the venue host does not resolve in this container. Pre-2025 and carried as an architecture, with the circulating figures for its open reimplementations as the current instance alongside | Global consumer services operator | 2016–2019 | 2019 | Search-index rendering of the primary paper; `www.usenix.org` does not resolve |
| `CASE-authz-latency` | P4 | D | 5.5 | Circulating latency figures for dedicated authorisation services of the Zanzibar lineage, mutually unreconciled: one vendor's documented performance test on stated hardware reports 95th-percentile 19.5 ms at a 0% cache ratio, 9.4 ms at 50% and 5 ms at 75%; one operator's production account reports under 40 ms at the 95th percentile; a community load test reports roughly 700 ms at the same percentile with a million relationships and a two-level schema. **Used only as grading material**, as in this volume's treatment of circulating re-ranking latencies. The one point of agreement — that cache-hit ratio dominates — is the only claim taken from the set, and it is used as a direction, not a figure | Authorisation service vendors, one operator, one community tester | 2024–2026 | 2024–2026 | Search-index renderings of vendor documentation, an operator blog and a community discussion; methods variously undisclosed |
| `CASE-prompt-cache` | P1 | B | 5.5 | Audit of commercial model APIs by statistical test on response timing: prompt caching detected in 8 of 17 providers, and 7 of those 8 shared caches globally across users, so timing revealed whether another user had sent a prompt with the same prefix; the authors report that at least five providers changed their configuration after disclosure. Preprint reporting controlled measurement with published method, Grade B under CANON C2a. Figures as recorded in this programme's canon from an earlier full reading; this chapter read a search-index rendering confirming 8 of 17 and 7 of 8, and did not re-verify the statistical test named there | 17 commercial model APIs, academic authors | 2025-02 | 2025-02 | Search-index rendering; preprint host does not resolve |
| `CASE-knn-filter` | P2 | C | 5.5 | Two search vendors' documentation of filtered approximate-nearest-neighbour behaviour, agreeing: a filter applied after the approximate search "can return fewer than k results", and for a restrictive filter may return significantly fewer, while a filter applied during the search is evaluated so that k matching documents are returned, at the cost of more work and more time; selectivity is the documented basis for choosing between them. Registered separately from the document-level-security rows of the same two vendors: different documents, different documented behaviour, and the behaviour is attested independently by both | Two search engine vendors | current at 2026-12 | 2026 (living documentation) | Search-index renderings of both vendors' documentation; hosts not fetched (fetch cap reached) |
| `CASE-azure-dls` **[ledger]** | P2 | C | 5.5 (**4 of 4 — exhausted**) | Security filters are OData filters over a security-principal string; the service provides no APIs or features for populating the security field, leaving currency to the customer's pipeline; and for items exceeding access-control entry limits, permissions beyond the limit may not be enforced at query time. Placement aspect here: a vendor publishing the point at which its own enforcement stops, which is a documented ceiling on correctness rather than a defect | Cloud search service | current at 2026-12 | 2026 (living documentation) | Ledger row, units 1, 2 and 4; not re-fetched |
| `CASE-honeybee` | P2 | C | 5.5 | Preprint on role-based access control for vector databases via dynamic partitioning, stating the design trade-off: per-user indexes give low query latency at high storage cost, while post-filtering over a shared index saves storage and costs recall and latency; partitioning by user or by unique role combination increases storage substantially against partitioning by role. Only the qualitative trade-off is taken; **no figure from it is asserted**, because the paper was not opened and its method was not assessed | Academic, vector database systems | 2025 | 2025-05 | Search-index rendering; preprint host does not resolve |
| `CASE-participant-aware` **[ledger]** | P2 | C, conflicted | 5.6 (**4 of 4 — exhausted**) | Position paper, thirteen authors, several employed by a vendor whose product implements the approach: only deterministic fine-grained access control applied during fine-tuning and retrieval inference reliably prevents sensitive content reaching unauthorised users. Placement aspect here: the claim's evidential weakness set against the testability asymmetry that is the real reason to place the decision in the retrieval path | Vendor-affiliated academic position paper | 2025 | 2025 | Ledger row, units 1, 2 and 4; not re-fetched |
| `CASE-overshare-figures` | P4 | D | 5.6 | Circulating 2025–2026 figures for permission oversharing ahead of assistant deployments, mutually unreconciled and measuring different quantities: about 16% of business-critical files reachable by users who should not have them (one vendor benchmark, 2026-03); roughly three million sensitive records shared externally per organisation (a 2025 study); 29% of firms reporting AI-related exposure (survey of more than 850 leaders, 2026-03); several hundred million emails and files described as in scope for assistant access (an article naming no study, 2026-10). **Excluded as support and used only as grading material.** Vendor-commissioned or method-undisclosed; each publisher defines "sensitive", "accessible" and the denominator to suit its instrument | Security vendors, trade press | 2025–2026 | 2025–2026 | Search-index renderings of vendor benchmark pages and trade press; excluded under the brief's low-authority rule |

## Handback note

**Counts.** 4,938 words of body prose in six sections of 730–879, plus a
178-word opening. Twenty-two cases: four P1, ten P2, two S1, four F2 and two
P4; grades four A, five B, eleven C, two D. The two Grade D rows are grading
material only, and one F2 row is graded B for existence and D for prevalence.
Eighteen rows are dated 2025-01 or later or current at 2026-12. Ten cases are
reused from the ledger, taking eleven placements; twelve are new. Three
artefacts of three kinds — regression suite, failure catalogue, measurement
protocol — none a kind used in chapter 4; two usable as-is, the protocol
partial because it needs an institution's own principal distribution.

**Ceilings and re-grades.** Six cases take a fourth and final placement and may
not be cited again in this volume: `CASE-opensearch-dls`, `CASE-elastic-dls`,
`CASE-azure-dls`, `CASE-supabase-rls`, `CASE-tracker`,
`CASE-participant-aware`. `CASE-asana-mcp`, `CASE-drspider`, `CASE-adveta` and
`CASE-evoschema` were left at three deliberately, the first for unit 8's
leakage measurement and the others for unit 10's drift drill.
`CASE-opensearch-dls` is re-graded C to A under C12n and C12e, the
documentation having been read directly; its tier stays P2, since C12n's T1
covers published commercial terms and this is product documentation.
`CASE-pg-rls` is graded the same way. `CASE-zanzibar`, `CASE-rfc8693` and
`CASE-mcp-auth` are graded B rather than A because the primaries could not be
opened; the latter two sit at S1 with the stretch stated.

**CANON against the specification.** The specification's claim that this area
is taught "at Grade C and D" is now too pessimistic: four rows are Grade A.
The Grade C position holds for leakage rates, not for the field. Units 5 and 6
overlap at row- and column-level security; I used engine composition semantics
only where query-time enforcement needs them and left the modelling question
to unit 6. And "the cost of doing it correctly" has no published measurement,
so that third of the unit is taught as a design space plus a protocol for
producing the missing figure.

**The declared gap.** CANON C14.4's targeted attempt failed. One plausible
2026 identifier surfaced, on pivot leakage in hybrid retrieval with a risk
score on a synthetic corpus; `huggingface.co/papers/` returned 404 and
`arxiv.org` does not resolve, so the paper was not read and nothing from it is
cited. Two further identifiers were equally unretrievable. **C14.1 stands** —
and a risk metric on a constructed corpus would not have closed it, since a
leakage rate needs a denominator in the world.

**Claims I could not support.** No published measurement of the latency,
throughput or cost of per-principal entitlement filtering in a retrieval
pipeline was located; the search covered filtered-ANN benchmarks, vector
database multitenancy documentation, access-control-aware retrieval preprints,
authorisation-service benchmarks and vendor engineering accounts. That is a gap
in the public record: what exists states the trade-off and declines to
quantify it. The absence of a measurement of how often identity propagation
breaks in deployment may be a gap in my search instead, the search terms for
it being poor. I excluded a filtered-recall figure found only on a vendor page
citing a benchmark at second hand, and kept the four circulating oversharing
figures as grading material rather than support.

**Unteachable item.** The empty-predicate override is documented clearly for
enabling and silently for disabling: the documentation does not say whether
switching it off can narrow an administrator's existing access. Section 5.3's
judgement drill is written around that uncertainty, but an instructor should
test it on the sandbox first.

**Blocked hosts.** `rfc-editor.org` and `datatracker.ietf.org` both failed DNS
resolution, costing the strongest primary available for identity propagation;
neither is on the brief's blocked list and both should be added.
`huggingface.co/papers/2602.08668` returned 404, one more for the brief's
confirmed-404 list, while the same route served 2310.06816 in full.
`raw.githubusercontent.com` served two documentation primaries and remains the
highest-yield route in this container.
