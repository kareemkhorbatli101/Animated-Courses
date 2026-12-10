# Chapter 5 — Entitlement-aware retrieval

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 5 of 12 · **Learning outcomes addressed:** LO2 (primary), LO5, LO3
> **Status:** draft, 2026-12-10

This chapter settles the mechanics of the principle the volume has been
asserting since its first unit: that retrieval must apply the requesting
principal's entitlements at query time. Asserting it is cheap. This chapter
shows what a query-time predicate actually is in the engines that implement
one, what has to travel with a request for the predicate to be evaluated
against the right principal, the documented ways a correct predicate fails
open, the classes of disclosure it does not address at all, and what correct
enforcement costs — including the finding that the cost has never been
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
