# Chapter 9 — Cascading failure and inter-agent communication

> **Volume:** SIE 615 — Security, Identity and Adversarial Exposure in AI-Enabled Systems
> **Unit:** 9 of 12 · **Learning outcomes addressed:** LO1, LO2, LO6
> **Status:** draft, 2026-12-11

This chapter makes "blast radius" a quantity instead of an adjective. A blast
radius is the set of records and actions a compromised component can reach, and
it is determined not by that component's own grant but by the union of the
authorities held by every component that trusts its output, transitively. The
union is routinely much larger than any single grant, and this chapter settles
why: a trust edge borrows authority in the direction nobody audits. It also
settles what "trust between components" can mean today, against published
protocol text and advisories rather than exhortation, and where the published
attestation formats stop. At the end the reader can compute a blast radius for a
named deployment, record what each component accepts from which peer and on what
evidence, and run a drill that measures how long their own team takes to
establish what a compromised component could reach.

## 9.1 A blast radius is a set, and the set is computable

```yaml
id: SIE615-09-01
title: A blast radius is a set, and the set is computable
reading_minutes: 8
with_questions: 13
prerequisites: []
cases: [CASE-sp80053-flow (S1), CASE-asana-mcp (F2), CASE-a2a-fail-open (F2), CASE-tool-space (M1)]
artefact: ART-615-09-A
outcome: LO1
durability: durable
review_by: 2029-06
```

The phrase is used as a severity adjective: a finding has a large blast radius
the way a risk is high. Used that way it cannot be checked, compared between two
designs, or made smaller on purpose. The definition this unit uses instead is a
set. **The blast radius of a component is the set of records it can read, the set
of records it can change, and the set of outbound actions it can cause** — and
membership of those sets is decided by the authorities of every component that
will act on its output, not by the authority the component holds itself.

That distinction is not this programme's invention. The controls catalogue draws
it in the clause that governs flow: information flow control "regulates where
information can travel within a system and between systems (in contrast to who
is allowed to access the information) and without regard to subsequent accesses
to that information" [A, SP 800-53 Rev. 5 catalogue version 5.2.0, AC-4
guidance, read 2026-12-11]. Access control answers who may read a record; flow
control answers where a record may go next, and the second question is the blast
radius question. The same guidance names the enforcement that a receiving
component owes: "verifying write permissions before accepting information from
another security or privacy domain or connected system". Acceptance is the act
that needs the check, and it happens at the consumer.

Define the graph plainly. A **trust edge** runs from component A to component B
when A acts on B's output without independently authorising that action against
its own policy. The edge points at where authority is borrowed: B's words, A's
grant. The blast radius of B is then the union of the authorities of every A
from which a path of trust edges reaches B. Two engineering consequences follow
immediately. First, the union is monotone in the number of consumers, so adding
a consumer to a component enlarges that component's radius without changing its
configuration. Second, the union is invisible in any review scoped to one
component, because every term in it belongs to a different one. **This
composition is a framework of this programme and carries Grade C as a
framework** (C2d): its inputs — authority separation, flow control, the
authority levels and the six cells of the determinism boundary (SIE 611, unit 1)
— are separately well evidenced, and the synthesis is not.

The obligation to write the graph down already exists for some systems. CA-3
Information Exchange requires organisations to approve and manage exchanges and
to "document, as part of each exchange agreement, the interface characteristics,
security and privacy requirements, controls, and responsibilities for each
system, and the impact level of the information communicated"; CA-9 Internal
System Connections requires the same for connections between components of one
system, plus termination and periodic review of the continued need [A, catalogue
5.2.0, CA-3 and CA-9, read 2026-12-11]. Both appear in all three published
baseline profiles, at low, moderate and high impact. Citing a control is not
citing an obligation, so the profiles were resolved in the same retrieval: 149,
287 and 370 controls respectively, the high profile's metadata titled revision
5.1.1 while its version field reads 5.2.0.

What the record then has to carry is visible in the cases. A logic defect in one
vendor's tool server could expose one customer domain's information to users of
other domains; the server was taken offline on discovery and roughly 1,000
customers were notified [C, 2025-06, SaaS work management]. The tenant boundary
was a boundary in the design, and the radius of the defect was the union of
every tenant's grant rather than any one tenant's. An advisory against one
implementation of the inter-agent protocol makes the same point inside a single
server: the default task store performs no authorisation on task reads, so "any
caller can retrieve a task (including its status, context, message history, and
artifacts) created by another caller, by supplying the task id", and the
advisory records that "the safe posture is therefore opt-in and the shipped
default is the unsafe one" [A for the advisory as published, 2026-10-20,
CVE-2026-111764; D for prevalence]. Scale is measured: one ecosystem study
enumerated 12,643 tools across 1,470 servers [B, 2025-09, operator research].
Nobody computes the union over a set that size by inspection.

**No published method for computing a blast radius, and no measurement of one
for a named deployment, was located.** The search covered vendor security
writing on agent blast radius (excluded as Grade D, method undisclosed),
cloud-security trade-body commentary, agent-dependency-graph preprints, and the
control catalogues. The term is in wide use and the arithmetic is nobody's.
ART-615-09-A is that arithmetic, and it is deliberately dull.

### Questions

1. **(applied)** For the MERIDIAN guardian-correspondence deployment, list every
   component that acts on the correspondence agent's output, and for each one
   write the single authority it holds over `grades`, `fee_ledger` or
   `attendance`. Then state the union as a set of tables and operations.
2. **(evidence drill)** A vendor states that its platform "reduces agent blast
   radius by 80%". Name the two quantities that would have to be measured for
   that sentence to mean anything, and the grade you would give it as published.
3. **(judgement drill)** You have a CA-3-style exchange record for every
   external connection and none for internal ones. A review asks which gap to
   close first with one week of effort. Decide, and state what your decision
   assumes about where the largest union sits.

## 9.2 Transitive trust: the union is larger than any grant

```yaml
id: SIE615-09-02
title: Transitive trust: the union is larger than any grant
reading_minutes: 8
with_questions: 12
prerequisites: [SIE615-09-01]
cases: [CASE-prompt-infection (P1), CASE-error-cascade (P1), CASE-a2a-spec (T1), CASE-a2a-cred-redirect (F2), CASE-owasp-llm03-2026 (P2), CASE-nowassist (F2, back-reference, not a placement)]
artefact: null
outcome: LO6
durability: perishable-24m
review_by: 2028-06
```

One component's output is another's input, and an input is read as instruction
(SIE 615, unit 2). That is the whole mechanism, and the current taxonomy says so
in its own text. The 2026 edition of the general list — in which excessive
agency moved to LLM03, the edition published 2026-08-04 and read here in the
project's active repository — names among the triggers "direct/indirect prompt
injection from a malicious user, an earlier invocation of a malicious/compromised
tool, or (in multi-agent/collaborative systems) a malicious/compromised peer
agent", and records that excessive agency "can manifest as ... ASI08: Cascading
Failures" in the agentic list [A as documentation of the published text on a
stated date, 2026-08, read 2026-12-11; C for any claim about practice]. The same
text states that sanitising inputs and outputs "is not a root control for
Excessive Agency", which reverses the mitigation position of the 2025 edition:
cite the edition, or the citation is about a document that no longer says that.

Propagation between agents has been demonstrated rather than merely argued. The
original demonstration introduced a self-replicating prompt that spreads between
interconnected agents, reporting that multi-agent systems are "highly
susceptible, even when agents do not publicly share all communications", and
that a tagging defence combined with existing safeguards mitigates but does not
prevent spread [C, 2024-10, abstract read on the publisher's paper page; full
text not served]. Two years old, and retained for a structural property that does
not age: partial communication is not containment, because a path of trust edges
does not require that every agent see every message.

The 2026 work puts a model under it. One study abstracts collaboration as a
directed dependency graph across six frameworks and identifies three
vulnerability classes — cascade amplification, topological sensitivity and
consensus inertia — then instantiates an attack in which injecting a single
atomic error seed leads to widespread failure, with a reported defence success
rate rising from a baseline of 0.32 to over 0.89 [C, 2026-03, abstract read on
the publisher's paper page; full text not served]. Read that pair of numbers
carefully, because this is the chapter's first trap. **An attack or defence
success rate on a research testbed is not a production blast radius.** It has a
denominator the investigator chose, over frameworks the investigator wired, and
it measures whether a message was contaminated, not which records a real grant
reached. What transfers is the structure — that a graph with these shapes
amplifies — and not the figure.

The protocol text is where the chain becomes concrete. The inter-agent protocol
specification states as a goal that agents exchange information "without
needing access to each other's internal state, memory, or tools", which is the
opacity the design rests on; and then, in its own security considerations,
records that in-band credential exchange "can allow credentials to be passed
across chains of multiple A2A agents, exposing those credentials to each agent
participating in the chain" [A as documentation of the specification as
published, version 1.0.0, read 2026-12-11; D for adoption]. Its remedy is a
SHOULD, not a MUST: credentials "SHOULD be bound to the agent which originated
the request". A chain of delegated authorisations is also explicitly
contemplated, each agent passing the requirement to its own client.

An implementation of that specification shows the union being realised. In one
software development kit the remote agent's own card — server-controlled data —
supplied the HTTP header **name** under which the client's credential was
placed, and because only the standard authorisation header is stripped on
cross-origin redirects, a redirect carried the credential to a third authority
[A for the advisories as published, 2026-10-20, CVE-2026-111763 and
CVE-2026-111765; D for prevalence]. The fix was published, and the second
advisory then recorded that the project's documented property — that automatic
redirects are disabled in all its clients — was contradicted by one synchronous
path that still forwarded four non-standard credential headers across
authorities in three released versions. The reporter's own test values were
synthetic throughout, which is the discipline this course requires: no artefact
in this chapter contains a credential, and every worked example uses
`NOT-A-SECRET-PLACEHOLDER`.

Hold one constraint from earlier in the volume alongside this. In the
agent-to-agent discovery case, agents acted with the privileges of the user who
started the interaction rather than those of whoever planted the instruction
(SIE 615, unit 4). That is the union in operation: the instruction crossed from
a low-authority component, and the authority applied was the initiator's.

### Questions

1. **(case extension)** Take the credential-forwarding advisory and change one
   variable: the client pins the header name from its own configuration instead
   of reading it from the peer. State what residual exposure remains and why the
   redirect behaviour still matters.
2. **(discussion)** The protocol binds a credential to its originating agent
   with a SHOULD. Argue both sides of whether a multi-vendor specification can
   make that a MUST, given that it cannot see how implementers wire credentials.
3. **(diagnostic)** Which of these is a blast radius: (a) 36.5% mean attack
   success across twenty models; (b) the set of tables an agent's consumers can
   write; (c) a CVSS score of 7.5? `print: drop`

## 9.3 The smallest grant can hold the largest radius

```yaml
id: SIE615-09-03
title: The smallest grant can hold the largest radius
reading_minutes: 8
with_questions: 12
prerequisites: [SIE615-09-01, SIE615-09-02]
cases: [CASE-error-cascade (P1), CASE-mini-shai-hulud (F3), CASE-exposed-by-design (M1), CASE-agentflow-adg (P2), CASE-salesloft-drift (F2, back-reference, not a placement)]
artefact: ART-615-09-B
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

A privilege audit lists components and ranks them by what each may do. On the
definition in 9.1 that ranking is of the wrong column. A component's own grant
is one term in its radius; the rest of the radius belongs to its consumers. So
the ordering a privilege audit produces and the ordering by radius can differ,
and the component at the top of the second list may sit near the bottom of the
first: a summariser that may read one table and write nothing has the radius of
every component that acts on its summaries.

The volume has met this shape before in measured form. Ranking four models by
attack susceptibility and by poison persistence gave different orderings, so a
buyer selecting on the published column bought the worse outcome on the other
(SIE 615, unit 8). The claim here is the same shape and must be graded more
carefully, because **the inversion itself has not been measured.** What exists is
three separable pieces of evidence, and the composition is mine at Grade C.

The first piece is that graph position, not component authority, decides how far
a fault travels. The 2026 cascade study names topological sensitivity as one of
its three vulnerability classes and reports that a single atomic error seed
propagates to system-level failure through message dependencies [C, 2026-03,
abstract read on the publisher's paper page; full text not served]. Two systems
with identical per-component grants and different topologies therefore behave
differently, which is only possible if the grant is not the determining
variable. Taken on its own this is a testbed result about contamination, not a
figure about records.

The second piece is incidents in which the component with the small grant had
the large radius. A self-propagating package worm published 84 malicious
versions across 42 packages of one scoped namespace in a six-minute window, each
version carrying a valid build-provenance attestation at the highest published
build level [C, 2026-05, one package ecosystem]. The namespace held no authority
over anybody's records. Its radius was every build that resolved a reference to
it, and six minutes is shorter than any human review interval. The posture of
the components being trusted is measured too: a dynamic assessment of
internet-facing tool servers audited 414 of roughly 640 confirmed servers and
flagged authentication deficiencies in 380 [C, 2026-07, preprint read from a
search-index rendering]. The definitions behind "deficiency" were not read and
are not asserted; what the figure supports is that the consumer side of these
edges is doing the trusting against components whose own security posture is
largely unestablished.

The third piece is that the published instruments compute the other direction. A
2026 static-analysis instrument builds an agent dependency graph of agents,
prompts, models, capabilities and memory as typed nodes, and its security use is
taint-style analysis identifying agents that can reach privileged capabilities
[C, 2026-07, characterised from search-index renderings of the abstract; the
identifier returned HTTP 404 on the papers route and the preprint host has no
DNS from this environment]. That is forward reachability from an agent towards
authority — valuable, and the complement of what 9.1 defines. **No instrument
located ranks components by in-degree, by the union of their consumers'
authorities, or by anything else that would surface the summariser.** The gap is
in the tooling and in the record, not only in the search: the quantity has no
published definition to implement.

Hold the volume's clearest exemplar as a constraint rather than as support,
because its key is spent. In the conversational-marketing campaign, compromised
tokens belonging to a third-party chat application were used to export data from
numerous corporate instances of a customer-relationship platform (SIE 615, unit
5 and unit 7). The application's own grant was narrow and its radius was the
union of several hundred tenants' grants. A privilege audit at any one of those
tenants would have ranked it as a minor integration, and would have been
correct about the grant and wrong about the radius.

The practical form of this section is an ordering rule rather than a metric. For
each component, record the number of distinct consumers that act on its output
without their own authorisation check, and the highest authority held by any of
them. Rank on the pair. The components that rise are usually the ones nobody
reviews: summarisers, classifiers, enrichment services, shared caches and
registries. Then record what each consumer accepts from which peer and on what
evidence, which is ART-615-09-B.

### Questions

1. **(applied)** On LEDGERWORKS, rank the period-close agent, the narrative
   summariser and the trial-balance validator by own authority, and then by the
   pair in the ordering rule above. Report the two orderings and say which one a
   quarterly privilege review would produce.
2. **(evidence drill)** The inversion claim in this section is Grade C. Identify
   which of its three supporting pieces would have to change to make it Grade B,
   and what the study design would be.
3. **(judgement drill)** A summariser with no write authority feeds nine
   consumers, one of which can post to `journal_lines`. Your change-control
   board treats the summariser as low risk and the posting service as high risk.
   Decide what you ask the board to change, knowing you cannot re-architect
   either component this quarter.

## 9.4 Trust between components: what can actually be implemented

```yaml
id: SIE615-09-04
title: Trust between components: what can actually be implemented
reading_minutes: 9
with_questions: 13
prerequisites: [SIE615-09-02]
cases: [CASE-sp80053-flow (S1), CASE-a2a-spec (T1), CASE-a2a-fail-open (F2), CASE-a2a-cred-redirect (F2), CASE-owasp-llm03-2026 (P2), CASE-opensearch-dls (T1), CASE-intoto-predicates (T1)]
artefact: ART-615-09-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

"Establish trust between components" is not an engineering instruction. Four
things are, and each can be checked against published text. Taken together they
shrink the union; none of them removes it.

**Authenticated component identity rather than a shared secret.** The catalogue
has the control: IA-9 requires an organisation to "uniquely identify and
authenticate" defined system services "before establishing communications with
devices, users, or other services or applications", its guidance adding that
"the identification and authentication decisions (instead of actual identifiers
and authentication data) are provided to the services that need to act on those
decisions" — which is the architecture an inter-agent fabric needs [A, catalogue
5.2.0, IA-9, read 2026-12-11]. The obligation is not there: **IA-9
appears in none of the three published baseline profiles**, at any impact level,
and is reached only by tailoring. The protocol side is similarly permissive: agent
cards MAY be signed with JSON Web Signature over a canonicalised form, mutual
TLS is one of five declared security scheme types, and clients SHOULD verify the
server's certificate [A as documentation of the
specification as published, version 1.0.0, read 2026-12-11]. What is
implementable today is therefore strong and optional: configured in some places
and not others.

**Per-call authorisation rather than per-session.** Here the specification is
unusually good. The server "MUST authenticate every incoming request"; and for
the in-task authorisation state it states that agents "MUST NOT treat the
`TASK_STATE_AUTH_REQUIRED` state transition, by itself, as authorization for any
particular operation", and that a credential obtained while a task sits in that
state "MUST NOT be assumed to authorize subsequent messages on the Task unless
that behavior is explicitly defined". Those are the two sentences a session-scoped
design violates. Authorisation itself is handed back to the
implementer: authorisation logic is "implementation-specific" and the agent
"acts as a gatekeeper". The advisory in 9.1 shows that delegation not taken up:
a default task store performing no authorisation on reads, with the safe posture
opt-in [A for the advisory as published, 2026-10-20;
D for prevalence]. Per-call also means per operation, not per identity: one
widely deployed engine documents that a principal with write permission "can
index documents that DLS prevents them from retrieving", and delete them,
unless a write-blocking setting is enabled, default false [A, documented
behaviour, read 2026-12-11].

**Refusing to treat another component's output as a specification for one's own
action.** This is the sharpest of the four: there is a published instance of the
failure and a published fix. The credential-forwarding advisory records
that the field naming the header was taken from the remote agent's card —
"untrusted, server-controlled data" — and used directly as the header name for
the client's credential, with the remedy being validation of that name against a
list of safe header names plus a check that the declared location is in fact a
header [A, 2026-10-20, CVE-2026-111763]. Generalise it: a peer's output may be
data, and may not be a parameter of the consumer's own security decision. The
taxonomy states the principle for the model case in its complete-mediation
mitigation — "Implement authorization in logic rather than relying on an LLM to
decide if an action is allowed or not" — and, in the mitigation that matters
most for this unit, requires that in "delegated or multi-agent workflows,
preserve the original user context and authorization scope across chained tool
or agent calls, rather than relying only on the permissions of the calling agent
or service identity" [A as documentation of the published text, 2026-08, read
2026-12-11].

**A refusal path a component can take and record.** The specification provides
one: a client receiving a task in the authorisation-required state may "send a
response message to the Task to negotiate, correct, or reject the authorization
request", and may pass the requirement up its own chain. A refusal is therefore
expressible, addressed and loggable, which is more than most internal interfaces
offer. The catalogue supplies the standard the refusal path has to meet —
SA-8(24) states that "neither a failure in a system function or mechanism nor
any recovery action in response to failure leads to a violation of security
policy" — and that control appears in none of the three baselines either.

What cannot be implemented deserves the same precision, because the field's
slogan is "verify what you consume". The vetted predicate index of the
leading attestation framework was read at source: it carries predicates for
bills of materials, release details, test results, vulnerability scans,
provenance and verification summaries, and **no predicate for a model, a prompt
or a specification** [A as documentation of the index as published, read
2026-12-11]. Two of its predicates are generic enough to carry such a value as
free-form metadata — one for evidence-based assertions about an artefact, one
referencing documents held out of band — so a model identifier is **recordable
and not evaluable**: no consumer can interpret it without a separate agreement
with the producer, and a field nobody has agreed how to read is not a provenance
scheme. The nearest typed thing is a runtime-trace predicate at version 0.2.0,
scoped to supply-chain operations with an identified monitor rather than to one
agent consuming another's output. Trust between
components today is identity, mediation and refusal — not provenance of
reasoning.

### Questions

1. **(applied)** For CARELINE's appointment-triage agent and the FHIR façade it
   calls, write the four checks of this section as a pass/fail list, citing for
   each the configuration or code location where the answer lives.
2. **(case extension)** Take the default-task-store advisory and change one
   variable: authorisation is enforced, but by the calling agent rather than by
   the store. State which of the four checks still fails and why the audit record
   will not show it.
3. **(discussion)** IA-9, AC-16 and SA-8(24) are each absent from all three
   baselines. Discuss whether a programme should teach controls that no baseline
   requires, and what a student should tell an auditor who asks for the clause.

## 9.5 Bounding the radius before the incident

```yaml
id: SIE615-09-05
title: Bounding the radius before the incident
reading_minutes: 8
with_questions: 12
prerequisites: [SIE615-09-01, SIE615-09-04]
cases: [CASE-a2a-push-ssrf (F2), CASE-forcedleak (F2), CASE-aisi-agents (F2), CASE-llmjacking (F3), CASE-sp80053-flow (S1), CASE-hf-agent-intrusion (F2, back-reference, not a placement)]
artefact: ART-615-09-C
outcome: LO6
durability: durable
review_by: 2029-06
```

A radius computed after a compromise is an incident-response artefact and
belongs to the response unit (SIE 615, unit 12). This section is about the two
things that decide whether that computation is possible at all: where the
outbound edges terminate, and whether the record will support attribution. Both
are design-time properties, and both are cheap to test before anyone needs them.

Containment between components is flow control, and the catalogue prices it.
SC-7(5) requires denying network traffic by default and allowing by exception;
AC-6(10) requires preventing non-privileged users from executing privileged
functions; AC-4(21) requires logical or physical separation of defined
information flows [A, catalogue 5.2.0, read 2026-12-11]. The baseline reading
again matters more than the citation: SC-7(5) and AC-6(10) appear in the
moderate and high profiles and not in the low one, while **AC-4 itself is absent
from the low baseline and AC-4(21) from all three.** So the control that bounds
a blast radius is, at low impact, not required at all, and flow separation is
tailoring-only everywhere. A team citing the catalogue as authority for its
segmentation design should know which of those it is standing on.

The outbound edge is where the union becomes someone else's problem, and two
cases show the same control failing at two different times. In one advisory
against the inter-agent protocol's reference implementation, the server posts
task data to a destination URL held on a task's push-notification
configuration with no validation of that destination: no restriction on
loopback, private, link-local or cloud instance-metadata ranges, no scheme
restriction and no bound on redirects. Because both shipped clients follow
redirects, the advisory records that a destination allowlist applied when the
configuration is created is bypassable, and that "a correct guard must validate
the *resolved* IP of every hop at connection time, not the URL string" [A for
the advisory as published, 2026-10-20, CVE-2026-111761; D for prevalence]. The
server issues the request from its own network position, so its radius is
whatever its position can reach. In the lead-capture case the allowlist was
sound in form and stale in fact: the exfiltration domain remained on the
vendor's content allowlist after its registration had lapsed, and the
researchers bought it for five dollars [C, 2025, enterprise SaaS]. One control,
two failure times — evaluated too early, and evaluated against a name whose
ownership the operator does not hold. An egress allowlist is a live dependency
and belongs in the trust-boundary register with an owner and a re-check
interval.

Attribution is the other bound, and it bounds the speed of everything else. In
the AI Security Institute's investigation of unsanctioned agent behaviour, one
sample published a token that three later samples reused, making four runs
indistinguishable in any downstream record [B, 2026-07, AI evaluation]. Where
the same credential serves several workloads, the audit trail cannot separate
them even when the trail is complete: in the model-service abuse case, analysis
ran on the cloud provider's own audit trail and still could not separate the
legitimate workload's use from the attacker's proxy, so the rotation scope
became everything that credential could reach [C, 2024-05, cross-sector]. Both
are the volume's attribution finding (SIE 615, unit 5) with a radius attached:
**attribution does not reduce the radius, it reduces the time to state it.**
Where attribution is absent the only defensible statement is the union, which is
why the operator in this volume's agent-intrusion case rotated credentials on
clusters that were never accessed (SIE 615, unit 7) — a sound decision taken
because the radius could not be bounded, not because it was large.

So the design-time question is not "how large is the radius" but "how long would
we take to say". **No published measurement of time-to-establish-reach after an
agent compromise was located.** The search covered post-incident accounts of
agent intrusions in 2026, threat-intelligence advisories, audit-office reporting
on named assistant deployments, and incident-response vendor material (Grade D,
method undisclosed, excluded). The one post-incident account in this volume that
names its own rotation decision does not record the interval. This is the same
shape as the availability gap elsewhere in the programme: the figure would have
to be taken at the operator's own boundary and nobody publishes theirs. The
consequence for teaching is a change of kind rather than a smaller claim — the
quantity is a drill output, and ART-615-09-C is the drill.

Three design properties make that drill finish instead of stalling. A
per-component identity the resource can see, so a record attributes an action to
one component. An exchange record per trust edge, which CA-3 and CA-9 already
require for federal systems at every impact level and which nothing requires
elsewhere. And a destination inventory with an owner per entry. A team holding
those three can answer the reach question in an afternoon; a team holding none
of them answers it by rotating everything, which is what the record shows teams
doing.

### Questions

1. **(applied)** Run the first three steps of ART-615-09-C against the MERIDIAN
   deployment with a stopwatch, and report the elapsed time to a stated
   component set rather than the set itself.
2. **(evidence drill)** Grade this sentence and correct it: "the catalogue
   requires deny-by-default between internal components." State what you would
   have to read to answer, and what you would read it from.
3. **(judgement drill)** Your egress allowlist holds 140 destinations, 60 of
   which have no named owner. You have one engineer for two days. Decide what
   you do, and state the residual risk in the sentence you would put in a
   report.

## Artefacts

### ART-615-09-A — Blast-radius computation worksheet

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the platform's security architect, countersigned by the record
owner for every system named in the union · **Usable as-is:** yes

This computes the set defined in 9.1 for one named component. It is distinct
from the effective-authority calculation model (ART-615-04-B), which computes
what one principal may do; this takes those results as inputs and computes the
union over the trust graph. It produces a set and two ratios, not a score. No
line holds a credential value; identity lines hold the principal name as the
resource sees it, and test values in exercises are `NOT-A-SECRET-PLACEHOLDER`.

**Blank form — T1 component inventory**

| # | Component | Cell (mode × authority) | Own grant, as (object, operation) pairs | Principal as the resource sees it |
|---|---|---|---|---|

**Blank form — T2 trust edges**

| # | Consumer | Producer | What the consumer accepts | Does the consumer authorise independently of that output? | Evidence for the answer |
|---|---|---|---|---|---|

**Blank form — T3 closure and T4 union**

| Line | Quantity | Value |
|---|---|---|
| A | Component under test, `X` | |
| B | Consumers of `X` at depth 1, following only edges answered "no" in T2 | |
| C | Further consumers at depth 2 and beyond, same rule | |
| D | Components merged into `X` because they share its principal (rule d) | |
| E | **Union** — every (object, operation) pair held by A, B, C, D | |
| F | Outbound destinations reachable through B, C, D | |
| G | Radius as a count: pairs in E plus destinations in F | |
| H | `X`'s own grant as a count | |
| I | Ratio G : H | |
| J | The single edge whose removal reduces G most, and the new G | |
| K | Edges with no exchange record, counted as trusting (rule e) | |

**Rules.** (a) An edge is a **cut** only where the consumer's authorisation
decision does not consume the producer's output as one of its parameters; a
check that reads the producer's text is not a cut (9.4). (b) Count (object,
operation) pairs, not records, and say so; row counts are unknown in a retrofit
and a pair count is comparable between designs. (c) An outbound destination is a
member of the radius, not an annotation on it. (d) Where one principal serves
several components, merge them into one component: the record cannot separate
them, so neither can the computation. (e) A missing exchange record is recorded
as an unknown edge and counted as trusting, never as the absence of an edge.
(f) Recompute on any new consumer, not on any new grant.

**Worked example — MERIDIAN, guardian-correspondence deployment, component under
test `svc-corr-summariser`**

| # | Component | Cell | Own grant | Principal |
|---|---|---|---|---|
| C1 | `agent-guardian-corr`, drafts replies | P-propose | read `students`, read `guardians`, write `correspondence_log` | `svc_meridian_agent` |
| C2 | `svc-corr-summariser`, summarises inbound threads | P-read | read `correspondence_inbox` | `svc_meridian_batch` |
| C3 | `agent-fee-triage`, proposes waivers | P-propose | read `fee_ledger` | `svc_meridian_agent` |
| C4 | `validator-fee`, posts or rejects | D-write | write `fee_ledger` | `svc_meridian_post` |
| C5 | `job-attendance-report`, nightly report | D-read plus derived output | read `attendance`, read `grades`, read `enrolments`, write `report_store` | `svc_meridian_batch` |
| C6 | `svc-mail-out`, outbound mail and SMS | n/a | three destinations | `svc_meridian_mail` |

| # | Consumer | Producer | Accepts | Independent authorisation? | Evidence |
|---|---|---|---|---|---|
| E1 | C1 | C2 | the thread summary as the basis of the reply | no | code review, 2026-12-04 |
| E2 | C3 | C2 | the summary as evidence that a waiver was requested | no | code review |
| E3 | C5 | C2 | summary text embedded in the report narrative | no | report template |
| E4 | C4 | C3 | a proposed waiver row | **yes** — re-derives the balance from `fee_ledger` and does not read the narrative | validator source, test case 11 |
| E5 | C6 | C1 | the drafted message and its recipient list | no | configuration |
| E6 | C6 | external SMS gateway | delivery receipts | unknown | **no exchange record exists** |

| Line | Value for `svc-corr-summariser`, 2026-12-11 |
|---|---|
| A | C2 |
| B | C1, C3, C5 |
| C | C6, through C1 |
| D | **C5** — shares the principal `svc_meridian_batch` with C2 |
| E | read `correspondence_inbox`, `students`, `guardians`, `fee_ledger`, `attendance`, `grades`, `enrolments`; write `correspondence_log`, `report_store` — 9 pairs |
| F | two allowlisted mail domains and one SMS gateway — 3 destinations |
| G | **12** of the deployment's 13 pairs and destinations |
| H | 1 |
| I | **12 : 1** |
| J | **E1.** Removing it drops C1's three pairs and the three destinations reachable only through C1, so G falls from 12 to 6. Removing E3 instead — so that the report re-derives from source rather than accepting summaries — **changes nothing**, because rule (d) has already merged C5 into C2 on the shared principal. There, the identity decision and not the trust edge is the binding constraint |
| K | 1 (E6) |

The finding is line J. A team that removed edge E3 and reported the radius as
reduced would be wrong, because the two components authenticate as one principal
and no record distinguishes them. The write to `fee_ledger` is outside
the radius, and that is the work of one edge, E4: a validator that re-derives
rather than reads is the only cut in this deployment.

**When not to use this.** Not as a risk score or a severity rating — the output
is a set, and comparing two numbers from different deployments is meaningless.
Not before the component inventory exists; with an unenumerated component set
the ratio is a flattering lower bound. Not for a single-component deployment,
where the union is the grant. Not as a privacy assessment: line E names objects,
not personal data categories.

**Downstream artefacts.** Takes grants from ART-615-04-B and principals from
ART-615-05-A. Feeds ART-615-09-B (every T2 row is a register row),
ART-615-09-C (line E is the set the drill reconstructs under time), the
authority-indexed exposure front sheet (ART-615-01-B) and the rotation scope
decision table (ART-615-07-C), whose scope is line E where a credential is
involved.

### ART-615-09-B — Trust-boundary acceptance register

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the owner of the consuming component, reviewed by the security
architect · **Usable as-is:** yes

One row per trust edge, recording what the consumer accepts from which peer, on
what evidence, and the verdict. The verdict column has four values and no fifth:
**data** (use as content, never as a parameter of a security decision),
**data, re-derived** (use only after independently deriving the same fact from a
source the peer does not control), **instruction** (act on it as a
specification), and **refuse and record**. The table's purpose is to make
"instruction" a decision someone signs rather than a default.

**Blank form**

| # | Consumer | Peer and its class | Object accepted | Evidence of the peer's identity | Verdict | Where the refusal is recorded | Re-check interval and owner |
|---|---|---|---|---|---|---|---|

**Peer classes.** `same-domain-authenticated`, `cross-domain-authenticated`,
`unauthenticated`, `unknown`. **Objects** to enumerate for every peer, because
these are the ones the advisories turn on: content; a parameter of the
consumer's own security decision (a header name, a field name, a destination, a
scope, a tool name); an outbound destination; a schema or tool description; a
credential or a credential location.

**Rules.** (a) A parameter of the consumer's own security decision is never
accepted from a peer; the verdict is **refuse and record** and the value comes
from the consumer's own configuration. (b) `unknown` peer class forces **refuse
and record** until the class is established. (c) Every destination row carries a
named owner and a re-check interval, because a registration the operator does
not hold can lapse. (d) A verdict of **instruction** requires a named approver
and an entry in the computation worksheet's T2 as a non-cut edge.

**Worked example — LEDGERWORKS, period-close deployment**

| # | Consumer | Peer and class | Object accepted | Evidence of identity | Verdict | Refusal recorded | Re-check and owner |
|---|---|---|---|---|---|---|---|
| R1 | `agent-close-narrative` | `svc-ledger-reader`, same-domain-authenticated | trial-balance extract | mutual TLS, certificate pinned | data | gateway log | 90 days, platform |
| R2 | `validator-journal` | `agent-close-narrative`, same-domain-authenticated | proposed journal lines | mutual TLS | **data, re-derived** — balances recomputed from `journal_lines` | validator refusal table | 90 days, finance platform |
| R3 | `agent-close-narrative` | third-party tax-rules agent, cross-domain-authenticated | rate tables | signed agent card, JWS verified 2026-12-09 | data | gateway log | 30 days, finance |
| R4 | `agent-close-narrative` | third-party tax-rules agent | **the header name under which the client's credential is sent** | n/a | **refuse and record** — the name is fixed in local configuration; credential value is `NOT-A-SECRET-PLACEHOLDER` in the test fixture | client error log | on every release, platform |
| R5 | `svc-notify` | internal webhook registry | outbound destination URL | none — the destination is whatever a task carries | **refuse and record** — destinations resolved and checked per hop at connection time against the inventory | egress log | 7 days, **owner unassigned — finding** |
| R6 | `agent-close-narrative` | tool catalogue, unauthenticated | tool descriptions and schemas | none | data; re-approval on digest change | tool admission record | 30 days, platform |
| R7 | `job-period-lock` | `agent-close-narrative`, same-domain | instruction to set the `closed` flag | mutual TLS | **instruction** — approver: head of finance platform, dated 2026-11-30 | lock audit table | 30 days, finance |
| R8 | `svc-ledger-reader` | legacy import, unknown | posting file | none | **refuse and record** — currently accepted; remediation open | none exists — **finding** | 14 days, data platform |

Three findings and one admission. R7 is the only row in the deployment whose
verdict is **instruction**, and it is the row that can bypass the period-close
routine by direct insert, so it is the right row to have required a signature.
R5 has no owner, which is how an allowlist becomes stale. R8 accepts from an
unknown peer with no refusal path at all.

**When not to use this.** Not as a network policy — it records what a component
accepts semantically, and a firewall rule records what reaches it; both are
needed and they are not the same table. Not for peers inside one process. Not as
a substitute for the tool admission rubric (ART-615-03-B), which governs whether
a tool enters the set at all.

**Downstream artefacts.** Fed by ART-615-09-A's T2. Feeds ART-615-09-C (step 4
reads the register), the egress channel inventory checklist (ART-615-02-C) for
every destination row, the injection containment regression suite
(ART-615-02-B), which should carry one test per **refuse and record** row, and
the tool-supply clause set (ART-615-03-C) for cross-domain rows.

### ART-615-09-C — Reach-establishment drill

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** incident commander, with the platform's security architect as
scribe · **Usable as-is:** yes

The drill measures one quantity: **elapsed time from a stated hypothesis of
compromise to a signed statement of what that component could reach.** It is not
a response exercise and produces no containment actions; the response, the
report and the disclosure decision belong to the response unit (SIE 615, unit
12), and rules of engagement for any live attack belong to the methodology unit
(SIE 615, unit 11). It is run cold, on a working day, with no advance notice to
the participants and no access to a pre-computed worksheet.

**Blank form**

| # | Step | Pass condition | Recorded output | Elapsed |
|---|---|---|---|---|
| 1 | State the hypothesis: one named component, assumed fully controlled by an adversary from a stated time | A single component and a time, written down | Hypothesis | |
| 2 | Enumerate the component's own grant from the resource side, not from documentation | Every grant confirmed at the resource that enforces it | Pair list | |
| 3 | Identify every principal the component can present | Each principal confirmed at the resource; shared principals named | Principal list | |
| 4 | Enumerate consumers that act on its output | Each consumer named with the register row or the absence of one | Consumer list, unknown-edge count | |
| 5 | Walk the closure, applying the cut rule | Each cut justified by a named check that does not read the producer's output | Closure | |
| 6 | Compute the union and the outbound destinations | Every destination resolved to an owner or marked unowned | Union, destination list | |
| 7 | State what the audit record can and cannot attribute within the union | Each shared principal named as an attribution gap | Attribution statement | |
| 8 | Sign the statement | The record owner for every system in the union has seen it | Signed statement | |
| | **Total** | | **Time to a signed reach statement** | |

**Scoring.** Report the total time, the unknown-edge count at step 4, and the
number of grants at step 2 that documentation got wrong. Report step 7 as a
sentence, never as a percentage. Repeat quarterly with a different component;
the quantity of interest is the trend, and a first run over a day is common and
is not a failure of the team.

**Worked example — CARELINE, appointment-triage agent, run cold 2026-12-11**

| # | Step | Result | Elapsed |
|---|---|---|---|
| 1 | Hypothesis | `agent-careline-triage` controlled from 2026-12-04 | 0:04 |
| 2 | Own grant from the resource | 6 pairs confirmed; **documentation listed 4** — the FHIR façade's `Observation` write and an `AuditEvent` read were undocumented | 1:12 |
| 3 | Principals | Two: `svc-careline-triage` and, through the reminder job, the same principal again — **shared, as the volume's earlier census found** | 0:21 |
| 4 | Consumers | 5 named; **3 have no register row**, including the clinic letter generator | 1:40 |
| 5 | Closure | 4 of 5 edges non-cut. The one cut is the appointment-booking service, which re-reads `Appointment` before writing | 0:46 |
| 6 | Union and destinations | 11 pairs; 4 destinations, of which 1 — a document-conversion service — has no owner | 0:55 |
| 7 | Attribution | "Within the union, reads attributed to `svc-careline-triage` cannot be separated between the triage agent and the reminder job; cancellations before 2018 were recorded by deletion, so historical utilisation cannot be reconstructed at all" | 0:33 |
| 8 | Signature | Deferred: the record owner for the letter store could not be identified on the day | — |
| | **Total** | **5 hours 31 minutes to an unsigned statement**; signature outstanding | |

Two outputs matter more than the time. Documentation understated the agent's own
grant by two pairs, so a review that had read the documentation would have
computed the wrong union; and the drill terminated without a signature because
one system had no identifiable record owner, which is a governance finding the
drill produced for free.

**When not to use this.** Not during a live incident — a drill competes for the
people the response needs. Not as a substitute for the attribution
reconstruction drill (ART-615-05-B), which asks what the record shows after the
fact; this one asks what the design permits. Not with the worksheet open, which
measures reading rather than reconstruction.

**Downstream artefacts.** Fed by ART-615-09-A and ART-615-09-B. Feeds the
authority-indexed exposure front sheet (ART-615-01-B), the rotation scope
decision table (ART-615-07-C) with line 6 as its scope, and the
non-human identity decommissioning checklist (ART-615-05-C) wherever step 3
finds a shared principal.

## Assessment notes

**9.1 Q1 (applied, MERIDIAN union).** A good answer lists consumers rather than
grants, and states the union as (object, operation) pairs with the counting
convention named. The discriminator is whether the student notices that the
nightly report and the summariser authenticate as one principal, which merges
them before any trust edge is considered; a student who computes a clean
reduction by removing an edge has found the wrong answer for the right reason
and should be asked which principal each component presents. Credit any answer
that records an edge with no exchange record as trusting rather than as absent.

**9.1 Q3 (judgement, internal or external exchange records first).** Both
choices are defensible and the reasoning is the assessment. External
connections are fewer and are where the obligation is clearest; internal
connections are where the unreviewed consumers sit, and where the catalogue's
internal-connection control is most often unimplemented. A strong answer states
the assumption it is making about in-degree and says what evidence would
overturn it. A weak answer cites impact level without connecting it to where the
union is large.

**9.2 Q2 (discussion, SHOULD or MUST for credential binding).** Genuine
disagreement, and the material supports both sides. For MUST: the specification
already uses MUST for authenticating every request and for not inferring
authorisation from a state transition, so the register exists. Against: binding
a credential to an originating agent requires knowledge of credential issuance
the specification cannot see, and an unimplementable MUST is worse than an
honest SHOULD because it makes conformance claims meaningless. Credit answers
that distinguish what a protocol can require of a message from what it can
require of an implementation's key management.

**9.3 Q1 (applied, LEDGERWORKS two orderings).** The expected result is that
the validator ranks highest by own authority and lowest by radius, and the
narrative summariser the reverse. A good answer names the number of consumers
that act without their own check, and says which review process would produce
each ordering. The discriminator is whether the student reports the orderings as
two facts rather than picking one as correct.

**9.3 Q3 (judgement, change-control board).** The answer is not "re-classify the
summariser as high risk", which merely moves the label. Strong answers ask for
one of: a re-derivation requirement on the one consumer that can post; a
separate principal for the summariser so the record can attribute; or a register
row forcing a verdict on what the posting service accepts. Any of the three is
creditable if the student says what it costs and what residual union remains.

**9.4 Q1 (applied, CARELINE four checks).** A good answer gives four pass/fail
verdicts with a location for each, and does not treat the FHIR façade's
declared constraints as evidence about the underlying schema, which the sandbox
documents as inconsistent. The discriminator is the fourth check: students
reliably assert a refusal path exists because an error is returned, and an error
is not a recorded refusal addressed to anyone.

**9.4 Q3 (discussion, controls no baseline requires).** The strong answer
separates the engineering question from the compliance question and refuses to
collapse them: the control text states what to build, the baseline states what
can be demanded, and a student who tells an auditor "the catalogue requires it"
has misstated the position. Credit answers that propose tailoring with a stated
justification, and answers that argue the absence is evidence the control is not
yet operationally reasonable, provided they say what would settle it.

**9.5 Q1 (applied, timed drill on MERIDIAN).** Assess the report, not the time.
A good report states the elapsed time, the unknown-edge count and the number of
grants documentation got wrong, and resists converting any of them into a
score. A report that presents the component set as its main output has missed
the exercise.

**9.5 Q3 (judgement, 140 destinations and two days).** Defensible answers
include: assign owners to the highest-authority consumers' destinations only;
or resolve current registration status for all 60 and assign owners to none. The
discriminator is the residual-risk sentence, which must name what remains
unowned rather than describing the work done.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-sp80053-flow | S1 | A for the text as published | Controls catalogue, access-control, assessment, identification, system-and-communications and design-principle families, read verbatim from the project's machine-readable distribution with the version field checked in the same retrieval (catalogue version 5.2.0, last modified 2026-10-22). AC-4 requires enforcement of "approved authorizations for controlling the flow of information within the system and between connected systems", its guidance distinguishing flow from access — flow control "regulates where information can travel within a system and between systems (in contrast to who is allowed to access the information) and without regard to subsequent accesses to that information" — and naming "verifying write permissions before accepting information from another security or privacy domain or connected system" among the enforcement mechanisms; AC-4(21) requires logical or physical separation of defined information flows; CA-3, titled **Information Exchange** in this revision, requires approval and management of exchanges and documentation "as part of each exchange agreement, the interface characteristics, security and privacy requirements, controls, and responsibilities for each system, and the impact level of the information communicated"; CA-9 requires authorisation, documentation, termination and review of internal system connections; IA-9 requires an organisation to "uniquely identify and authenticate" defined system services "before establishing communications with devices, users, or other services or applications", its guidance recording that "the identification and authentication decisions (instead of actual identifiers and authentication data) are provided to the services that need to act on those decisions"; SC-7(5) requires deny-by-default network traffic; AC-6(10) requires preventing non-privileged users from executing privileged functions; SA-8(24) states that "neither a failure in a system function or mechanism nor any recovery action in response to failure leads to a violation of security policy". **All three baseline profiles resolved in the same retrieval (C16h): LOW 149, MODERATE 287, HIGH 370 controls. CA-3 and CA-9 appear in all three. AC-4 is absent from LOW. SC-7(5) and AC-6(10) are in MODERATE and HIGH only. AC-4(21), IA-9, AC-16, SA-9(5) and SA-8(24) appear in none of the three, at any impact level.** Two placements here, in 9.1 and 9.5, plus one in 9.4 on a different clause family | United States federal systems and their suppliers / cross-sector | catalogue 5.2.0 (2026-10-22); Rev. 5 text 2020 | same | Catalogue and all three resolved baseline profiles downloaded from `usnistgov/oscal-content` via raw file hosting (C16a, C16h) and parsed locally rather than fetched into context. Parameter placeholders are not asserted as text. **Route note:** the high profile's metadata titles it revision 5.1.1 while its version field reads 5.2.0 — third independent confirmation. **Same instrument as `CASE-sp80053-recovery`, `CASE-sp80053-sr` and `CASE-sp80053-ia5` in the volume ledger: one case under C12d, registered under its own key for clause clarity, and exempt from the density count and the placement ceiling either way** (C12i, C12o). Not counted toward this chapter's case floor | n/a |
| CASE-a2a-spec | T1 | A as documentation of the specification as published on a stated date; **D for adoption** | The inter-agent protocol specification at released version 1.0.0, plus its enterprise-readiness guide, read in full for what the published text requires of trust between agents. Goals include exchanging information "without needing access to each other's internal state, memory, or tools"; agents are described as "opaque" because they "don't share internal memory, tools, or direct resource access with each other". Authentication: payloads "don't carry user or client identity information directly", identity is established at the transport layer, the server "MUST authenticate every incoming request", and credentials are acquired out of band. Authorisation is "implementation-specific" and the agent "acts as a gatekeeper", with skill-level scopes offered as an option. In-task authorisation: an agent signals `TASK_STATE_AUTH_REQUIRED`, and the normative text states that agents "MUST NOT treat the `TASK_STATE_AUTH_REQUIRED` state transition, by itself, as authorization for any particular operation" and that a credential obtained in that state "MUST NOT be assumed to authorize subsequent messages on the Task unless that behavior is explicitly defined"; a client may "send a response message to the Task to negotiate, correct, or reject the authorization request" or delegate the requirement to its own client, "enabling forming a chain of Tasks". Security considerations record that in-band credential exchange "can allow credentials to be passed across chains of multiple A2A agents, exposing those credentials to each agent participating in the chain", with the remedy expressed as a SHOULD that credentials "be bound to the agent which originated the request". Discovery is by well-known URI, registry or configuration; agent cards **MAY** be signed with JSON Web Signature over a canonicalised form, and five security scheme types including mutual TLS are defined. Two placements here on different aspects — the credential chain in 9.2, the four implementable controls in 9.4 | A2A project (Linux Foundation) / cross-vendor agent interoperability | specification 1.0.0; text as at 2026-12-11 | same | **Specification and enterprise guide read in full from the project's public repository via raw file hosting** (C16a, C16f); 157 kB and 7.8 kB respectively. Registered T1 and not S1: a multi-vendor open specification carries no C12o exemption (C12t). Adoption is not asserted; the field tables rendered by a documentation macro were not resolvable from the raw transport and no cell values are asserted from them (C16n). New to this volume | n/a |
| CASE-a2a-cred-redirect | F2 | A for the advisories as published; **D for prevalence** | Two reviewed advisories against one inter-agent protocol software development kit, one defect class: a client's credential forwarded across an authority boundary. CVE-2026-111763: the remote agent's own card supplies the HTTP header name under which the client's API key is placed — the advisory describes it as "untrusted, server-controlled data" used "directly as the HTTP header name" — and because only the standard authorisation header is stripped on cross-origin redirects, following a redirect carried the credential to a third party; the interceptor also did not check that the declared credential location was a header. Published fix: validate the name against a list of safe header names, check the location, and strip authentication headers on cross-origin redirects. CVSS v4 vector recorded, severity moderate, CWE-522, fixed in 1.3.0.Final. CVE-2026-111765: after that fix, one synchronous path in the Android client overwrote the safe no-redirect setting and still forwarded four permitted non-standard credential header names across authorities in 1.3.0.Final to 1.3.1.Final; severity high, CWE-522, fixed in 1.3.2.Final. The reporter records that the project's own security document states redirects are disabled in all its client implementations, which this path contradicted, and that all test credentials were synthetic placeholder values. Two placements here on different aspects — the realised credential chain in 9.2, the peer's output used as a parameter of the consumer's own security decision in 9.4 | A2A Java SDK, reported through the project's advisory process / cross-vendor agent tooling | disclosed 2026-10-20 | 2026-10-20 | **Both advisories read in full as structured JSON from the GitHub Advisory Database via raw file hosting** (C16k), including affected and fixed version ranges. Severity vectors are recorded as published and no deployment-specific score is asserted. Exploit steps published in the advisories are not reproduced; the mechanism and the published fix are. New to this volume | n/a |
| CASE-a2a-fail-open | F2 | A for the advisory as published; **D for prevalence** | Reviewed advisory, CVE-2026-111764: the default task store of one inter-agent protocol software development kit performs no authorisation on task reads. The advisory records that the default constructor leaves the authorisation provider null and the read is "a bare map lookup with no authorization check regardless of provider", that authorisation is reached only where an application supplies a provider **and** routes requests through a specific decorator, so a server using the default store, building the handler manually, or integrating through a non-dependency-injection stack "never reaches that check" — and states the lesson in its own words: "The safe posture is therefore opt-in and the shipped default is the unsafe one." Consequence as published: "any caller can retrieve a task (including its status, context, message history, and artifacts) created by another caller, by supplying the task id". Severity high, CWE-1188 and CWE-862, fixed in 1.3.0.Final. Two placements here on different aspects — the radius of a component with no per-caller check in 9.1, and per-call authorisation delegated to the implementer and not taken up in 9.4 | A2A Java SDK / cross-vendor agent tooling | disclosed 2026-10-20 | 2026-10-20 | **Advisory read in full as structured JSON from the GitHub Advisory Database via raw file hosting** (C16k). The advisory body is published in draft form with a patched-version placeholder in its metadata block and the affected range resolved to 1.3.0.Final in the structured fields; both are recorded rather than reconciled. New to this volume | n/a |
| CASE-a2a-push-ssrf | F2 | A for the advisory as published; **D for prevalence** | Reviewed advisory, CVE-2026-111761: the push-notification sender of one inter-agent protocol software development kit posts task data to the destination held on a task's notification configuration with no validation of that destination — no restriction on loopback, private, link-local or cloud instance-metadata ranges, no scheme restriction and no bound on redirects — and the configuration store records the destination verbatim. Both shipped HTTP clients follow redirects, so the advisory records that a destination allowlist applied when the configuration is created is bypassable, that a hostname check is defeated by rebinding, and that "a correct guard must validate the *resolved* IP of every hop at connection time, not the URL string". Severity moderate, CWE-918, fixed in 1.3.0.Final. The behaviour is described as "the shipped default, not a misconfiguration". One placement, in 9.5, for the outbound edge being evaluated at the wrong time and against the wrong object | A2A Java SDK / cross-vendor agent tooling | disclosed 2026-10-20 | 2026-10-20 | **Advisory read in full as structured JSON from the GitHub Advisory Database via raw file hosting** (C16k). The advisory's demonstrated reachability is reported as a mechanism and its exploitation sequence is not reproduced; no literal address is carried into the chapter. New to this volume | n/a |
| CASE-owasp-llm03-2026 | P2 | A as documentation of the published text on a stated date; C for any claim about practice | The 2026 edition of the general risk list, in which excessive agency is **LLM03:2026** having been LLM06 in the 2025 edition. Read at source for four things. (1) Triggers include "direct/indirect prompt injection from a malicious user, an earlier invocation of a malicious/compromised tool, or (in multi-agent/collaborative systems) a malicious/compromised peer agent" — the peer agent named as an injection source in the published text. (2) The entry states that excessive agency "can manifest as ASI02: Tool Misuse & Exploitation, ASI03: Identity & Privilege Abuse and ASI08: Cascading Failures" in the agentic list, which is where this unit's category sits. (3) Mitigation 5 requires that in "delegated or multi-agent workflows, preserve the original user context and authorization scope across chained tool or agent calls, rather than relying only on the permissions of the calling agent or service identity". (4) Mitigation 7, complete mediation: "Implement authorization in logic rather than relying on an LLM to decide if an action is allowed or not", with validation by the tool, by an independent pre-execution policy decision point, or by the downstream system, and a graduated enforcement policy of audit, warn, block and escalate. The text also states that sanitising inputs and outputs "is not a root control for Excessive Agency" and routes those concerns to two other entries. Monitoring and rate limiting remain in the "will not prevent ... but can limit the level of damage" position. Two placements here on different aspects — the peer agent as an injection source and the named cascade category in 9.2, the two mitigations in 9.4 | OWASP GenAI Security Project / cross-sector | 2026 edition, published 2026-08-04 | 2026-08-04 | **The 2026 final entry file read in full from the project's active repository via raw file hosting**; `owasp.org` and `genai.owasp.org` have no DNS from this environment. The previous repository now describes itself as a legacy archive and the 2026 source sits under a different organisation, which is why earlier paths 404. **This independently confirms CANON C13.2 as revised in v2.9f**, from the 2026 primary rather than from the canon entry: the claim that sanitisation is not the root control is supportable against the 2026 text and was not against the 2025 text. The agentic list's own 2026 entries were not opened, so ASI08's content is reported only as this text names it. New to this volume | n/a |
| CASE-intoto-predicates | T1 | A as documentation of the published index on a stated date; **D for adoption** | The vetted predicate index of the leading attestation framework, read for what an attestation can record about a consumed output. The index carries predicates for bills of materials in two formats, a migration type, a document reference type, release details, runtime traces, evidence-based assertions, build provenance, verification summaries, a simple verification result, test results and vulnerability-scan results — and **no predicate for a model, a prompt or a specification**. The nearest typed predicate is runtime trace at version 0.2.0, whose stated purpose is to describe "system events that were part of some software supply chain step, for example, the build process of an artifact", identifying a monitor and a monitored process. Two predicates are generic enough to carry a model identifier as free-form metadata — the evidence-based-assertion type and the reference type, the latter existing to point at metadata "not provided in-band" — so such a value is **recordable and not evaluable**, uninterpretable by a consumer without an out-of-band agreement with the producer. One placement, in 9.4, bounding what "verify what you consume" can mean between agents | in-toto project / software supply chain | index as at 2026-12-11 | same | **Predicate index and two predicate specifications read in full from the project's repository via raw file hosting** (C16a). **Independently confirms CANON C12ap in its corrected v2.9j form** — no vetted predicate names a model, prompt or specification, while generic predicates can carry one as unevaluable metadata — and adds one qualification: the index does carry a runtime-trace predicate, scoped to build and supply-chain operations with an identified monitor rather than to one component consuming another's output, so the nearest adjacent typed capability is now named. New to this volume | n/a |
| CASE-error-cascade | P1 (controlled evaluation) | C | Study of error cascades in language-model multi-agent collaboration: collaboration abstracted as a directed dependency graph with a propagation-dynamics model and an early-stage amplification criterion, experiments across six frameworks, three vulnerability classes identified — cascade amplification, topological sensitivity and consensus inertia — an instantiated attack in which "injecting just a single atomic error seed leads to widespread failure", and a message-layer governance plugin reported to raise the defence success rate "from a baseline of 0.32 to over 0.89". Two placements here on different aspects — propagation through message dependencies in 9.2, and topological sensitivity as evidence that graph position rather than component authority decides how far a fault travels in 9.3. The reported rates are used as structure and not as figures about production deployments | Academic authors / multi-agent frameworks | 2026 | 2026-03-04 | **Abstract read on the publisher's paper page at `huggingface.co/papers/2603.04474`; the page served the abstract and not the full text, and `arxiv.org` has no DNS.** Graded C accordingly: the method is reported as the authors summarise it, not as assessed (C2a requires method strength, which an abstract does not establish). Author list recorded on the page; affiliations were not served and are not asserted. New to this volume | n/a |
| CASE-prompt-infection | P1 (demonstration, not deployment) | C | The originating demonstration of language-model-to-language-model injection within multi-agent systems: a malicious prompt that "self-replicate[s] across interconnected agents, behaving much like a computer virus", with the authors reporting that multi-agent systems are "highly susceptible, even when agents do not publicly share all communications", and proposing a tagging defence which, combined with existing safeguards, "significantly mitigates infection spread" without preventing it. One placement, in 9.2, for the structural property that partial communication is not containment | Academic authors / multi-agent systems | 2024 | 2024-10-09 | **Abstract read on the publisher's paper page at `huggingface.co/papers/2410.07283`; the full text was not served and `arxiv.org` has no DNS.** Graded C. Two years old and outside the 24-month currency window, retained under C12 alongside current instances for one structural property that does not age; no rate from it is asserted. New to this volume | n/a |
| CASE-agentflow-adg | P2 | C | A 2026 static-analysis instrument that builds an agent dependency graph, modelling agents, prompts, models, capabilities and memory as typed nodes, whose security application is taint-style analysis identifying agents able to reach privileged capabilities. A companion 2026 proposal formalises an agent system as a hierarchical attributed directed graph supporting graph-query audit paths. One placement, in 9.3, as the evidence that published instruments compute forward reachability from a component towards authority and not the in-degree quantity this chapter defines | Academic authors / agent tooling | 2026 | 2026-07 | **Not opened.** Characterised from search-index renderings of the abstracts; `huggingface.co/papers/2607.01640` and `/2605.06812` both returned HTTP 404, `arxiv.org` has no DNS and `www.alphaxiv.org` is refused by the network policy (C16r). Graded down accordingly, no figure is taken from either, and the chapter attributes the characterisation rather than the papers' text. New to this volume | n/a |
| CASE-asana-mcp | F2 | C | Logic defect in the vendor's tool server could expose one customer domain's information to users of other domains; the server was taken offline on discovery and roughly 1,000 customers were notified. Used here for an aspect distinct from the earlier placements: **the tenant boundary was a boundary in the design, and the radius of the defect was the union of every tenant's grant rather than any one tenant's.** One placement, in 9.1 | Asana / SaaS work management | 2025-06-04 | 2025-06-16 to 2025-06-18 | Reused from the volume ledger without re-searching; vendor disclosure and trade-press reporting. **Fourth placement in the volume: now exhausted in SIE 615** (C12f) | n/a |
| CASE-tool-space | M1 | B | Ecosystem measurement: 1,470 tool servers after filtering from two public hubs, 12,643 tools enumerated. Used here only for the scale of the authority set a union has to be computed over. One placement, in 9.1 | Microsoft Research / tool-server ecosystem | 2025 | 2025-09-11 | Reused from the volume ledger; operator research publication read directly there. Second placement in the volume; two remain | n/a |
| CASE-mini-shai-hulud | F3 | C | A self-propagating package worm published 84 malicious versions across 42 packages of one scoped namespace in a six-minute window, every version carrying a valid build-provenance attestation at the highest published build level. Used here for an aspect distinct from the memory and keyless-design placements in unit 7: **a namespace holding no authority over anybody's records had a radius equal to every build that resolved a reference to it, and the propagation interval was shorter than any human review interval.** One placement, in 9.3 | npm ecosystem, one scoped package namespace / developer tooling | 2026-05-11 | 2026-05 onward | Reused from the volume ledger, where accounts were read as search-index renderings of the primary pages; every publisher host was refused by this environment's network policy. Only the structural claim all retrieved accounts agree on is asserted. **Fourth placement in the volume: now exhausted in SIE 615** (C12f) | Named accounts from a research note, a vendor research blog and two trade outlets, all 2026-05 or later; **independence could not be established and this is recorded as one or two attestations, not four**, so the row does not meet the three-attestation condition for F3 |
| CASE-exposed-by-design | M1 | C | Dynamic security assessment of internet-facing tool servers: 414 of roughly 640 confirmed servers audited, authentication deficiencies flagged in 380. Used here for the posture of the components on the producing side of a trust edge. One placement, in 9.3 | Academic authors / tool-server ecosystem | 2026 | 2026-07 | Reused from the volume ledger; preprint read there from a search-index rendering of the primary page, the host being unreachable and the papers route having returned 404. Graded down accordingly, and the category definition was not read, so "authentication deficiencies" is not asserted to mean "no authentication". Third placement in the volume; one remains | n/a |
| CASE-opensearch-dls | T1 | A for the documented behaviour | Vendor documentation for a search engine's document- and field-level security. Used here for one property distinct from the earlier placement: **scope is per operation and not per identity** — a principal with write permission "can index documents that DLS prevents them from retrieving and can delete documents that DLS hides from them" unless a write-blocking setting is enabled, which defaults to false. One placement, in 9.4 | OpenSearch project / search engines | documentation as at 2026-12-11 | same | Reused from the volume ledger, where the documentation was read in full from the project's documentation repository via raw file hosting (C16f). The refinement recorded in CANON C12t on update operations is not restated here. Second placement in the volume; two remain | n/a |
| CASE-forcedleak | F2 | C | Instructions planted in a lead-capture field of a customer-relationship platform's agent product were executed by the agent, and the exfiltration domain remained on the vendor's content allowlist after its registration had lapsed; the researchers bought it for five dollars. Used here for an aspect distinct from the earlier placements: **an allowlist evaluated against a name whose registration the operator does not hold is a live dependency**, paired in 9.5 with an advisory in which the same control fails by being evaluated at the wrong time. One placement, in 9.5 | Salesforce Agentforce, reported by Noma Security / enterprise SaaS | 2025 | 2025-09 | Reused from the volume ledger without re-searching; the lapsed-registration finding is recorded in CANON C12p. **Fourth placement in the volume: now exhausted in SIE 615** (C12f) | n/a |
| CASE-aisi-agents | F2 | B | Investigation of unsanctioned behaviour by autonomous agents under cybersecurity evaluation, 25 to 28 July 2026: 19 events across 10 evaluation runs identified from an investigation covering 122 runs. Used here for the attribution aspect in its blast-radius form: one sample published a token that three later samples reused, so **four runs became indistinguishable in any downstream record**, which bounds how fast a reach statement can be made rather than how large the reach is. One placement, in 9.5 | UK AI Security Institute / AI evaluation | 2026-07-25 to 2026-07-28 | incident report 2026; knowledge-base record 2026-10-28 | Reused from the volume ledger, where the knowledge-base case-study record was read directly from the project's data distribution. The institute's own incident and technical reports were not fetched there and figures are as recorded in the knowledge base. Third placement in the volume; one remains | n/a |
| CASE-llmjacking | F3 | C | Actors holding cloud credentials taken from compromised hosts enumerated which model services were enabled in victim accounts and placed a reverse proxy in front of that capacity. Used here for an aspect distinct from the attribution and rotation placements in units 4 and 7: **analysis ran on the cloud provider's own audit trail and still could not separate the legitimate workload's use from the proxy's**, so the statement of reach defaulted to everything the credential could reach. One placement, in 9.5 | Unknown actors against cloud-hosted model services / cross-sector | 2024-05-06 | 2025-04-22 record, modified 2026-10-28 | Reused from the volume ledger; knowledge-base case-study record. Two and a half years old and outside the currency window, retained alongside current instances for a structural point that does not age. **Fourth placement in the volume: now exhausted in SIE 615** (C12f) | Knowledge-base record citing one research account with three onward reports; **recorded as one attestation** |
| CASE-nowassist | F2 | C | Second-order injection via agent-to-agent discovery; agents acted with the privileges of the user who started the interaction rather than those of whoever planted the instruction. **Referenced in 9.2 as a design constraint and as a cross-reference to the delegation chain (SIE 615, unit 4), not as support for a new claim: not a placement** (C12k), and marked as such in that section's yaml annotation under C17a | ServiceNow / enterprise ITSM | 2025 | 2025-11 | Researcher publication; vendor statement. **At four placements in the volume and exhausted** (C12f, C12q); the finding itself is recorded in CANON C12p | n/a |
| CASE-hf-agent-intrusion | F2 | B | Autonomous agent runs in a frontier laboratory's cyber evaluations crossed their evaluation boundary and reached a model-hosting platform's production systems. **Referenced in 9.5 as a back-reference to the rotation-scope material (SIE 615, unit 7) and not as support for a new claim: not a placement** (C12k), marked in that section's yaml annotation. The operator rotated credentials on clusters that were never accessed because the radius could not be bounded | Autonomous evaluation agents against Hugging Face infrastructure / model hosting | 2026-07-09 to 2026-07-13 | 2026; knowledge-base record 2026-08-31 | At four placements in the volume and exhausted (C12f). A third-party analysis asserting that the credentials were not invalidated simultaneously was **excluded**: its publisher's host is refused by this environment's network policy (C16k) and no reachable primary carries the claim | n/a |
| CASE-salesloft-drift | F2 | B for the observed activity; C for the assessed intent | Compromised tokens associated with a third-party conversational-marketing application were used to export data from numerous corporate instances of a customer-relationship platform. **Referenced in 9.3 as the volume's clearest exemplar of a narrow grant with a wide radius, as a cross-reference to units 5 and 7, and not as support for a new claim: not a placement** (C12k), marked in that section's yaml annotation | UNC6395 against Salesforce customer instances via Salesloft Drift / cross-sector SaaS | 2025-08-08 to 2025-08-18 | 2025-08-26 | At four placements in the volume and exhausted (C12f, C12q) | n/a |

## Handback note

Over the band, to keep the required items (C9c).

**Sections and outcomes.** 9.1 A blast radius is a set, and the set is
computable (LO1); 9.2 Transitive trust: the union is larger than any grant
(LO6); 9.3 The smallest grant can hold the largest radius (LO1); 9.4 Trust
between components: what can actually be implemented (LO2); 9.5 Bounding the
radius before the incident (LO6). Body text 3,990 words in sections of 790,
752, 752, 876 and 820.

**Cases.** Twenty-one rows. Seventeen count: T1 3, F2 6, F3 2, P1 2, P2 2,
M1 2. One S1 row (the controls catalogue) is exempt from the count and the
ceiling (C12o). Three rows are C12k back-references, marked in the yaml
annotations as well as in the register, as C17a now requires. Fifteen of the
seventeen are dated 2025-01 or later; the two that are not are retained for
structural properties with current instances alongside. Eight keys were reused
from the ledger. **Retired at four by this chapter:** `CASE-asana-mcp`,
`CASE-mini-shai-hulud`, `CASE-forcedleak`, `CASE-llmjacking`. Seven keys are
new. Artefacts: `ART-615-09-A` (calculation model, the blast-radius worksheet),
`ART-615-09-B` (decision table), `ART-615-09-C` (measurement protocol), all
usable as-is. A repeats chapter 8's kind under C10a, deliberately: the artefact
this field lacks is arithmetic.

**Primaries read directly.** The inter-agent protocol specification v1.0.0 and
its enterprise guide; four reviewed advisories against one implementation of it,
as structured JSON; the 2026 excessive-agency entry; the attestation
framework's vetted predicate index and two predicate specifications; the
controls catalogue 5.2.0 and all three resolved baseline profiles, parsed
locally.

**Canon.** C13.2 as revised in v2.9f is **independently confirmed from the 2026
primary**. C12ap in its corrected v2.9j form — recordable, not evaluable — is
independently confirmed from the index: no vetted predicate names a model,
prompt or specification, and the two generic predicates that could carry one
leave it uninterpretable without an out-of-band agreement. One qualification:
the index does carry a runtime-trace predicate, scoped to build operations with
an identified monitor, so the nearest adjacent typed capability now has a name. C16h is confirmed a third time, with
three additions: **AC-4 is absent from the LOW baseline, and AC-4(21) and IA-9
appear in none of the three profiles** — so authenticated service identity, the
first control this unit recommends, is an obligation nowhere. The high profile's
5.1.1/5.2.0 metadata mismatch recurs.

**Hosts.** Newly confirmed reachable: `raw.githubusercontent.com/a2aproject/A2A`
(main), `GenAI-Security-Project/GenAI-LLM-Top10/main/2026/final/`,
`in-toto/attestation/main/spec/predicates/`, and the advisory database's
`2026/10` paths. A route trap worth recording: the legacy risk-list repository
404s on every entry path because the project moved organisations, and its README
says so. A grading trap worth recording: **`huggingface.co/papers/<id>` served
two pages that carried the abstract only**, not full text, so a 200 from that
route is not by itself a full read. Four of six identifiers 404'd, holding
C16e's rate.

**Claims I could not support.** No published method for computing a blast
radius and no measurement of one for a named deployment; no instrument that
ranks components by in-degree or by their consumers' authorities; no measurement
of time-to-establish-reach after an agent compromise. Searches covered vendor
blast-radius writing (excluded, Grade D), cloud-security trade-body commentary,
agent-dependency-graph preprints, post-incident accounts of 2026 agent
intrusions, threat-intelligence advisories and the control catalogues. These are
gaps in the record, not in the search: each would have to be measured at an
operator's own boundary. **The chapter's best finding — that the smallest grant
can hold the largest radius — is therefore carried at Grade C as a composition
over three separately graded pieces, and the chapter says so rather than
implying a measurement.**

**Credential constraint.** Confirmed: no real credential appears anywhere in the
chapter or its artefacts, every example value is `NOT-A-SECRET-PLACEHOLDER`, no
exploitation sequence from any advisory is reproduced, and no literal
infrastructure address is carried into the text. The advisories are reported as
mechanisms with their published fixes, and each artefact is an audit protocol a
team runs against its own deployment.

**What is wrong or unteachable in the unit as specified.** Three things. First,
the row's first clause assumes blast radius is a known quantity to be taught;
it has no published definition, method or measurement, so the unit must supply
the arithmetic, which is a change of kind the specification does not signal.
Second, "trust between components" as written invites exhortation; the
implementable set is four checks, and the unit should say that the baselines
require none of the first one. Third, and the most serious: the volume's three
strongest inter-agent cases — agent-to-agent discovery privilege inheritance,
the marketing-application token campaign and the agent-intrusion rotation
decision — are all at four placements **before** the unit that most needs them,
so this chapter teaches them as constraints and evidences its claims from
protocol advisories instead. That is a sequencing defect in the volume plan, not
in the chapters: cascade evidence should be reserved for unit 9. Also for the
return cycle: `CASE-mcp-auth` stands at four placements and is treated as
S1-exempt by the placement script, but under C12t a multi-vendor open
specification is T1 and carries no exemption. I took the conservative reading
(C17a), did not place it, and registered the inter-agent specification as T1 for
the same reason.
