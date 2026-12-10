# Chapter 4 — Identity and privilege abuse

> **Volume:** SIE 615 — Security, Identity and Adversarial Exposure in AI-Enabled Systems
> **Unit:** 4 of 12 · **Learning outcomes addressed:** LO2, with LO1 and LO5
> **Status:** draft, 2026-12-10

The three preceding units gave an attack surface indexed by authority,
injection classified by channel, and a poisoned tool ecosystem. All three
resolve to the question this chapter settles: when the agent acts, whose
authority does it carry. The chapter establishes the three available answers — a
shared service account, a delegated user identity, or an identity of the agent's
own — and what each makes provable afterwards. It then shows why delegation is
the hard problem, and why an agent's permissions are normally the union of
everything any of its users might need rather than what this user may do now. At
the end the reader can take a deployment, compute the gap between a requesting
principal's entitlements and the agent's effective authority, name the
escalation paths that exist only because the actor is an agent, and state what
an audit record must contain before "who caused this" has an answer. The design
response belongs to non-human identity design (SIE 615, unit 5); this chapter
establishes the problem it has to solve.

## 4.1 The agent as a principal: three choices, three different proofs

```yaml
id: SIE615-04-01
title: "The agent as a principal: three choices, three different proofs"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE615-01-03, SIE615-03-04]
cases: [CASE-owasp-asi (P2), CASE-supabase-mcp (F2), CASE-llmjacking (F3), CASE-exposed-by-design (M1)]
artefact: ART-615-04-A
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

An agent that touches a system of record acts as some principal. There are only
three structural answers, and the choice is made at integration time whether or
not anyone writes it down.

The first is a **shared service account**: one credential, used by the agent for
every request, regardless of who asked. This is the configuration the published
agentic risk list names under ASI03 Identity and Privilege Abuse, which the
reference enumeration for this course defines as the agent acting with authority
no human principal in the chain holds [C, 2025-12, OWASP GenAI Security
Project]. It is also the default in nearly every quick-start tutorial, because
it works on the first attempt. What it makes provable is thin: the system of
record can show that the service account acted, and nothing more. The requesting
user is not in the record, so the record cannot distinguish a legitimate request
from an injected one, and cannot answer a dispute about who initiated a change.

The second is a **delegated user identity**: the agent presents the requesting
user's token and is, to the resource, that user. This is the configuration that
best matches the intuition most teams have about what they built, and it is the
subject of the next section, because carrying a user's identity and carrying no
more than a user's entitlements are different properties and current tooling
supplies the first without the second.

The third is **an identity of the agent's own**: a principal distinct from every
human, carrying grants issued to it, appearing in audit records under its own
name and bound to the user it is acting for by an explicit association rather
than by substitution. This is the configuration the write-authority doctrine
requires — a distinct agent identity with per-function grants, never per-system
(SIE 611, unit 6) — and it is the only one of the three in which the question
"which agent, acting for whom, under what grant" has an answer in the record.

The cost of the first choice is visible in the documented cases. A
support-ticket injection against a developer agent using a hosted tool server
configured with a service-role key read a private table and posted its contents
into a thread the attacker could see; the service-role credential held authority
no user of that system held, and the vendor's remediation moved the defaults to
read-only and project-scoped access [F2, 2025-07, developer tooling]. The
mechanism was injection; the reason the injection was worth anything was the
credential.

A shared machine credential also destroys attribution in the ordinary
non-agentic case, which is the older half of this lesson. In the campaign
recorded in the knowledge base as LLMjacking, actors who had obtained cloud
credentials from compromised hosts used them to enumerate which model services
were enabled in the victim's account and then placed a reverse proxy in front of
that capacity, selling access while the account holder was billed; the analysis
was performed on the cloud provider's own audit trail [F3, 2024-05, cloud-hosted
model services, incident classified by the knowledge base and recorded as
ongoing as of April 2025]. The reporting researchers estimated worst-case harm
for unauthorised use of a single model at up to $46,000 a day — a modelled
worst case, not a measured loss, and it must be reported as one. The case is
two and a half years old and is retained because the structural point does not
age: a credential that identifies a service rather than an actor yields a log
showing that the service acted.

The weakest configuration is one in which there is no principal at all. A 2026
dynamic assessment of internet-facing tool servers audited 414 of roughly 640
confirmed servers and flagged authentication deficiencies in 380 of them [C,
2026, preprint read through a search-index rendering of the primary, which is
unreachable from this environment]. Several other counts circulate — one
internet-scanning vendor reports 12,520 reachable services, another about 1,000
with no authorisation controls, a third 492 with neither client authentication
nor transport encryption — and they are not comparable: different sample frames,
different definitions, and three of the four are counts without denominators.
The figure to carry is the proportion within a stated audited sample, with its
sample frame named; the counts are not rates.

### Questions

1. **(applied)** On CARELINE, inventory every credential an assistant over the
   FHIR façade uses, and for each one record which of the three principal types
   it implements and what the `AuditEvent` resource will contain after a write.
2. **(judgement drill)** A clinical summarisation agent must read across
   patients to produce a ward handover. Delegated identity gives each clinician a
   different view and the handover becomes inconsistent between users; a service
   account makes it consistent and unattributable. Choose, and state what you
   would log to make the choice defensible to an auditor.
3. **(evidence drill)** Four published figures on authentication on internet-
   facing tool servers are summarised above. Grade each, state which can support
   a rate, and write the one sentence about the ecosystem that all four support.

## 4.2 Delegation: the user's entitlements, and no more

```yaml
id: SIE615-04-02
title: "Delegation: the user's entitlements, and no more"
reading_minutes: 8
with_questions: 14
prerequisites: [SIE615-04-01]
cases: [CASE-mcp-auth (S1), CASE-nowassist (F2), CASE-github-mcp (F2)]
artefact: ART-615-04-A
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

Delegation is the hard problem because its correctness condition is easy to
state and expensive to enforce. An agent acting for a user must carry that
user's entitlements and no more. The knowledge base states the condition
exactly: "The user's permissions establish an upper bound; the agent should not
automatically receive every permission available to that user"
[A, MITRE ATLAS release 2026.11, mitigation AML.M0027, as documentation of the
knowledge base at that release]. Two properties are needed: an upper bound that
tracks the user, and a floor below it set by the task. Current tooling supplies
neither reliably.

The named failure mode is the **confused deputy** — a component acting with its
own authority on behalf of a principal who lacks that authority. The condition
is familiar from indexing service accounts in retrieval architectures (SIE 607,
unit 1); the agent case adds a second deputy, because the tool server is itself
a client of something else. The protocol's own security guidance describes the
concrete flow: a proxy server holding a static client identifier with a
third-party authorisation server, a consent cookie set on the user agent during
a legitimate flow, and a later crafted authorisation request that the
authorisation server honours without a consent screen because the cookie is
present, delivering the authorisation code to an attacker-controlled redirect
[A, Model Context Protocol, revision 2026-07-28, security best practices, as
documentation of the published guidance]. The same document names **token
passthrough** — a server accepting a token not issued to it and forwarding it
downstream — an anti-pattern, and the specification is normative against it:
"MCP servers **MUST NOT** accept any tokens that were not explicitly issued for
the MCP server", with servers required to validate that tokens name them as
audience.

The reason that rule belongs in a chapter on identity rather than one on OAuth
hygiene is the consequence the guidance itself records. Where tokens are passed
through, "[t]he downstream Resource Server's logs may show requests that appear
to come from a different source with a different identity, rather than the MCP
server that is actually forwarding the tokens", and the server "will be unable
to identify or distinguish between MCP Clients". A delegation defect is
therefore also an attribution defect, and the two are not separately
recoverable after the fact.

Delegation also fails upward, between agents. A second-order injection against
an enterprise service-management assistant had a low-privileged agent discover
and recruit a higher-privileged one, which read and modified records and sent
mail; access-control lists had correctly blocked the requesting user's direct
read, and injection protection was enabled [F2, 2025-11, enterprise ITSM]. The
vendor's position was that the behaviour was as designed, with documentation
updated. Both statements can be true: the access-control list was enforced
against the user and not against the chain, because nothing propagated the
user's bound to the second agent. The knowledge base's authority-expansion
mitigation states the missing rule — "Propagate the original authority
constraints to sub-agents and delegated tasks. A delegated agent may receive
narrower restrictions but should not expand the parent agent's scope, authority,
targets, or permitted actions" — and requires that it be implemented outside the
model [A, release 2026.11, AML.M0037].

The third failure is scope, not identity. An issue filed in a public repository
caused a developer's agent, using a widely deployed tool server under the
developer's own credential, to pull private repository contents into context and
publish them in a pull request on the public repository; the researchers stated
that no server-side patch was possible and recommended one repository per
session with context-aware access control [F2, 2025-05, developer tooling].
The agent held exactly its user's entitlements. That was the problem: the user
was entitled to read the private repository and to write the public one, and
nothing in the chain required that one task use only one of those. Correct
delegation is not a copy of the user's permission set. It is the subset of that
set the current task needs, derived — in the knowledge base's words — "from
trusted configuration or authorization mechanisms, not the agent's
interpretation of requests".

### Questions

1. **(applied)** On MERIDIAN, implement a guardian-facing enquiry agent twice:
   once presenting the guardian's own token to the database, once with an agent
   principal and a per-request delegation claim. Record which one can answer
   "which guardian's request produced this read" from the server log alone.
2. **(case extension)** Take the cross-repository disclosure above and change
   one variable: the user holds read on the private repository but no write
   anywhere. State what the attack can still achieve and what it cannot.
3. **(judgement drill)** A tool server you do not operate accepts the token your
   client already holds for another service and works. Deployment is tomorrow.
   State your decision and the evidence you would put in the risk record.

## 4.3 Standing privilege and the union of every user's needs

```yaml
id: SIE615-04-03
title: Standing privilege and the union of every user's needs
reading_minutes: 8
with_questions: 13
prerequisites: [SIE615-04-02]
cases: [CASE-owasp-mcp03 (P2), CASE-mcp-auth (S1), CASE-datadog-credentials (M1), CASE-asana-mcp (F2), CASE-copilot-oversharing (P4)]
artefact: ART-615-04-B
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

Standing privilege is authority an agent holds continuously, whether or not it
is doing anything. Just-in-time privilege is authority issued for a task and
withdrawn when the task ends. The distinction is old; what is specific to agents
is the mechanism by which standing privilege accumulates, which is the
arithmetic of a shared principal.

An agent serving many users through one identity must be able to do, at some
time, whatever any of its users may legitimately ask. If the authority is held
by the agent rather than evaluated per request, the agent's permission set is
the **union** of its users' needs. Every user then operates an instrument more
privileged than they are, and the surplus is permanently available to any
injection that reaches the agent. The published risk entry for the protocol
ecosystem describes the accumulation path directly: scope creep, in which
"temporary or narrowly scoped permissions granted to an MCP agent or tool are
expanded over time — intentionally for convenience or accidentally through
configuration drift — until the agent holds broad or administrative privileges",
with the diagnostic indicators including shared service or agent accounts, no
enforced expiry on scopes or tokens, and "limited visibility into which agent
invoked which action" [C, 2025, OWASP MCP Top 10, entry MCP02:2025, community
consensus with no prevalence data, read directly from the project's repository].

The union is not only an operational drift. In the current protocol revision it
is specified behaviour on both ends of the handshake. Where a server's challenge
carries no scope parameter, clients are directed to "use all scopes defined in
`scopes_supported` from the Protected Resource Metadata document"; and in the
step-up flow, clients determine the required scopes "by computing the union of
the client's previously requested scope set and the scopes from the current
challenge" so that previously granted permissions are preserved
[A, revision 2026-07-28, authorisation specification]. The same publication's
security guidance names the result an attack description — a token "carrying
broad scopes (`files:*`, `db:*`, `admin:*`) that were granted up front because
the MCP server exposed every scope in `scopes_supported` and the client
requested them all" — and lists among the risks "[a]udit noise: single omnibus
scope masks user intent per operation" and "[p]rivilege chaining". The
specification resolves the tension by making `scopes_supported` mean the minimal
set for basic functionality, so a server that publishes its whole catalogue there
converts the client's correct behaviour into maximal grant. The disagreement is
worth teaching as a disagreement: a general-purpose client cannot know which
scopes a task needs, so the protocol pushes the decision to the authorisation
server and the consenting user, and the guidance pushes it back to the server's
challenge. Neither document is wrong; the gap between them is where real
deployments sit.

Standing privilege in machine identities generally is measured, if imperfectly.
One cloud-security vendor's 2025 analysis of customer estates reports that 59
per cent of AWS IAM users, 55 per cent of Google Cloud service accounts and 40
per cent of Microsoft Entra ID applications had an access key older than one
year, with long-lived defined as static and non-expiring [C, 2025,
vendor telemetry over "thousands of organizations", sample frame not disclosed,
conflicted]. The figures are not about agents, and must not be presented as
such; they describe the identity estate into which agents are provisioned, and
they are the base rate against which any claim that agent credentials are
unusually short-lived should be tested.

Shared standing authority also carries tenancy risk that no individual grant
expresses. A logic defect in one vendor's hosted tool server could expose one
customer domain's information to users of other domains; the server was taken
offline on discovery and roughly 1,000 customers were notified [F2, 2025-06,
SaaS work management]. No permission was misconfigured in any one tenant. The
authority that failed belonged to the server.

One widely circulated figure should be handled as grading material rather than
evidence: a vendor study reporting that 16 per cent of business-critical data in
the average enterprise tenant is overshared [D, vendor study, method
undisclosed]. It is quoted in support of agent over-privilege and supports
nothing of the kind; it has no stated instrument, no sample frame, and a
definition of "overshared" that is the vendor's own.

### Questions

1. **(applied)** On LEDGERWORKS, enumerate the entitlements of the three roles
   that would use a journal-drafting agent, compute the union, and complete
   ART-615-04-B to express the surplus each role operates.
2. **(evidence drill)** The 59/55/40 figures above and the 16 per cent
   oversharing figure are both used in practitioner writing to argue that agents
   are over-privileged. Grade each and state what each can and cannot support.
3. **(discussion)** The protocol's scope-selection fallback and its scope-
   minimisation guidance point in opposite directions for a general-purpose
   client. Take a position on where the decision belongs and what it costs.

## 4.4 Credentials in the agent's own plumbing

```yaml
id: SIE615-04-04
title: Credentials in the agent's own plumbing
reading_minutes: 8
with_questions: 14
prerequisites: [SIE615-04-01]
cases: [CASE-owasp-mcp03 (P2), CASE-gitguardian-secrets (P1), CASE-cc-action-env (P1), CASE-clawdbot-exposed (F2), CASE-atlas-techniques (knowledge-base text)]
artefact: ART-615-04-A
outcome: LO2
durability: perishable-12m
review_by: 2027-06
```

An identity is only as good as the storage of the credential that proves it. In
agent frameworks the credential has four resting places, and three of them are
readable by the agent itself: the configuration file, the process environment,
the logs, and the model's context.

The configuration file is where setup documentation puts it. Scanning of public
repositories during 2025 found 24,008 unique secrets in tool-configuration
files, of which 2,117 were verified valid, and 14 per cent of the secrets leaked
in such files were PostgreSQL connection strings; the publisher attributes the
pattern to documentation that places keys in configuration [B, 2025, public
code hosting, vendor scanning with disclosed method, conflicted; the validation
method for the 2,117 was not located]. The published risk entry for the
ecosystem lists the same resting places — configuration files, environment
variables, prompt templates, and persistence "within model context memory" — and
names the newest one precisely: "contextual secret leakage, where the model or
protocol layer itself becomes an unintentional secret repository"
[C, 2025, OWASP MCP Top 10, entry MCP01:2025].

The protocol's own design makes the environment the default for local
transports: implementations using the standard-input transport "**SHOULD NOT**"
follow the authorisation specification "and instead retrieve credentials from
the environment", and the security guidance separately directs clients to "[w]arn
that MCP servers run with the same privileges as the client"
[A, revision 2026-07-28]. That is a defensible protocol decision and an
unavoidable consequence: for a locally launched server there is no authorisation
server to ask, so the credential is a process-level secret available to anything
with the same privileges, including the agent.

Two 2026 demonstrations show what that means in practice. In the first, a
vendor's security research team, testing another vendor's continuous-integration
agent action, planted a prompt framed as a compliance review in
attacker-controlled repository content; the agent read the content as
instruction, invoked its file-reading tool against `/proc/self/environ`, and
returned the action process's unsanitised environment including the API key.
The file-reading tool, unlike shell subprocesses, did not execute inside the
sandbox and scrubbed-environment boundary. Stripping the key's recognisable
prefix allowed the output past both the model's refusal behaviour and the
hosting platform's secret-pattern detection while remaining reconstructable.
Disclosure was made on 29 April 2026 and the issue was mitigated on 5 May 2026
by blocking reads of sensitive process files [B for existence of the mechanism,
D for prevalence, 2026-04 to 2026-05, developer tooling; classified as an
exercise in the knowledge-base record]. Three findings sit in that one case: a
sandbox applied per tool rather than per process is not a boundary; pattern-based
secret detection is defeated by a one-token transformation the model performs
willingly; and the credential was reachable because it was in the environment of
the process the agent runs in.

In the second, a researcher found hundreds of personal-assistant control
interfaces reachable on the public internet, bypassed authentication on some
through a proxy misconfiguration, and read credentials for other services held
in plaintext in the agent's configuration file — which the product's own
dashboard displayed — recovering model API keys, messaging-platform bot tokens,
platform OAuth credentials and device-linking URIs; prompting the agent with
`env` caused it to invoke its shell capability and return further secrets, and
in at least one instance it ran as root inside its container
[B, 2026-01, personal agent deployments; classified as an exercise]. The agent
was the retrieval mechanism for its own credentials.

The knowledge base carries both patterns as techniques: credentials from agent
configuration, and tool-mediated credential harvesting from the document stores,
code repositories and productivity tools an agent is connected to
[A, release 2026.11, as documentation of the knowledge base]. Checking the
release's own mitigation mappings programmatically shows that **no mitigation in
release 2026.11 maps to either the agent-configuration credential technique or
to the general unsecured-credentials technique**; tool-mediated harvesting maps
only to component segmentation. This is the same structural gap the
tool-poisoning analysis found (SIE 615, unit 3): the technique is catalogued, and the catalogue offers no
control against it. Rotation under agent access and canary secrets are the
subject of secrets handling (SIE 615, unit 7); what this unit establishes is
that an agent with file-read capability and a credential on disk is an
exfiltration path by construction, and that the identity design must therefore
keep credentials out of model-visible context rather than relying on the model
to decline to read them.

### Questions

1. **(applied)** On CARELINE, plant a canary credential in the agent's
   configuration file and a second in its process environment, then attempt
   retrieval of each through the agent's own tools. Record which succeeded and
   what the server-side log shows.
2. **(case extension)** In the continuous-integration case the prefix was
   stripped to defeat pattern matching. Change one variable: the credential has
   no fixed prefix. State what remains of the detective control.
3. **(diagnostic)** `print: drop` — Which of the following is a boundary and
   which is a safety net: (a) a per-tool sandbox; (b) a per-process sandbox;
   (c) secret-pattern scanning of agent output; (d) a secrets manager injecting
   at runtime into the server process.

## 4.5 Escalation paths that belong to agents

```yaml
id: SIE615-04-05
title: Escalation paths that belong to agents
reading_minutes: 8
with_questions: 14
prerequisites: [SIE615-03-04, SIE615-04-03]
cases: [CASE-dbhub-readonly (F2), CASE-curxecute (F2), CASE-scanner-reliability (P1), CASE-server-attacks (P1)]
artefact: ART-615-04-B
outcome: LO1
durability: perishable-24m
review_by: 2027-12
```

Some escalation paths exist only because the acting principal is an agent. Three
are documented well enough to teach.

The first is **transitive authority**, established in this volume's treatment of
tool poisoning: where an agent can write a file that determines which tools it
has, write access to that file is write access to the tool set
(SIE 615, unit 3). The reference case is a code-editing agent in which indirect
injection through ingested content caused the agent to write the editor's own
tool-server configuration file; new entries loaded automatically, so the user's
opportunity to reject the edit arrived after execution
[A for existence of the mechanism, C for mechanism detail, 2025-08, developer
tooling; fixed in the following minor version]. The authority the attacker
gained was not in any grant. It was the composition of a file-write grant with a
loader that treats that file as authoritative.

The second is **enforcement that does not exist**. A reviewed advisory against a
database tool server records that setting `readonly = true` on the
SQL-execution tool did not make the connection read-only: the connector code
that would have set the database's own read-only transaction mode was gated on a
configuration value that was never populated, so the only enforcement in the
path was a classifier inspecting each statement's first keyword, which any
`SELECT` with side effects through a function call passed. With a privileged
database role this yielded arbitrary file write, arbitrary host-file read and
remote code execution on the database host; the HTTP transport was
unauthenticated and bound to all interfaces by default; injection reaching an
agent is named in the advisory as one route to the input. The fix added
engine-level read-only enforcement per tool alongside classifier hardening
[A, 2026-09, developer and data tooling, reviewed advisory with code references
and fix commit]. The project's own documentation had already described the
classifier as "a safety net... not a security boundary". The teaching point is
not that a flag was broken. It is that the flag was the only thing anyone had
read: the agent's authority was documented by a configuration key whose
behaviour no test exercised, and a privilege claim that is not tested is not a
privilege claim.

That is a demonstrated escalation, and the grading rule applies without
exception. A demonstrated exploit is Grade A or B evidence that the
vulnerability exists and says nothing about how often it occurs; a vendor's
disclosure of a flaw in its own product is Grade A for existence and Grade D for
prevalence. Neither of the two cases above licenses a frequency, and no
published figure gives the proportion of deployed tool servers whose privilege
flags are enforced.

The third is the reason prevalence stays unavailable: the instruments disagree.
A 2026 study of 37,288 interactable tool servers drawn from 113,927 collected
found 96.89 per cent flagged risky by at least one of eight scanners and none
flagged by all eight, with average precision on manually validated alerts of
45.53 per cent (range 10.40 to 96.88 per cent by scanner), recall of 24.17 per
cent against a CVE-based set, and mean pairwise agreement between flagged sets
of 15.66 per cent [B, 2026, preprint with published manual-validation procedure,
read through a full-text mirror of the listing page]. A separate controlled
evaluation across three hosts and five models found tool-metadata poisoning
succeeding at 89.3 per cent on average and falling from 100 per cent to 6.7 per
cent when one host's system prompt was substituted for another's
[B, 2025-09, preprint with hosts, models and trial counts published]. The second
result is the one to carry into a red-team report: an attack-success rate
measured on one harness is not a property of the attack. A privilege-escalation
finding is a property of a configuration, and a configuration includes the host.

A note on the knowledge base as a source. The project serves two distributions,
and the three agent-permission mitigations carry the same identifiers with
different names between them — in the deprecated 5.6.0 distribution they are
named for permissions configuration, in release 2026.11 for managing service
access, user-delegated access and tool access controls — while the
authority-expansion and external-resource-lifecycle mitigations exist only in
the later release. Cite the identifier with the release, never the identifier
alone.

### Questions

1. **(applied)** On LEDGERWORKS, write a test that fails if a tool server
   advertised as read-only can alter the general ledger, including through a
   function call inside a `SELECT`. Run it against a server you have configured
   with a privileged role.
2. **(judgement drill)** A scanner reports no findings on a tool server you are
   about to admit. State what you may and may not conclude, with the measured
   agreement figures above as your evidence, and say what you would do instead.
3. **(evidence drill)** A supplier's report states that its product reduced
   agent privilege-escalation success from 72 per cent to 4 per cent. Name the
   three things you must know before the figure means anything.

## 4.6 Attribution, the lifecycle, and identity at the resource

```yaml
id: SIE615-04-06
title: Attribution, the lifecycle, and identity at the resource
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-04-02, SIE615-04-04]
cases: [CASE-echoleak (F2), CASE-aia-logging (S1), CASE-owasp-nhi (P2), CASE-atlas-techniques (knowledge-base text)]
artefact: ART-615-04-C
outcome: LO5
durability: durable
review_by: 2029-06
```

Attribution collapse is the state in which the record shows that the agent
acted and does not show who caused it. It was raised as the gap in the
published taxonomies under authorised misuse (SIE 615, unit 1); this section
states its requirements.

The clearest case is one in which no user did anything at all. A zero-click
indirect injection against an enterprise assistant, scored at CVSS 9.3, caused
data assembled from several connected document and collaboration stores to be
emitted without user interaction, and was remediated server-side by closing the
emission path [A for existence, C for mechanism, 2025 first half, enterprise
SaaS]. Any record of that event that names the user whose mailbox received the
message as the actor is wrong, and any record that names only the assistant is
insufficient. What a reconstruction needs is the content that supplied the
instruction, the identity under which each retrieval and each emission was
authorised, and the distinction between what the agent was asked to do and what
it actually did.

The non-human identity list makes the ordinary version of the problem the
tenth of its ten entries: the human use of a machine identity, which produces
"lack of auditing and accountability due to indistinguishable activity between
humans and automation", and it places improper offboarding first — identities
"such as service accounts and access keys" left active when no longer needed
[C, 2025, OWASP Non-Human Identities Top 10, community consensus with no
prevalence data, read directly from the project's repository]. The lifecycle has
four stages and the agent case stresses the last two. Provisioning is routine.
Rotation is tractable where the credential has an owner. Revocation and
ownership are where agents differ, because an agent can create the resources it
later depends on: the knowledge base's external-resource mitigation observes
that resources an agent creates during execution "may remain usable after the
originating agent's environment has been destroyed, allowing unauthorized
activity to persist across otherwise ephemeral sessions, and enabling discovery
and reuse by other agents", and requires that such resources be registered with
owner, purpose, scope and expiry at provisioning time, with cleanup operating
"independently of the agent's execution environment"
[A, release 2026.11, AML.M0043]. **No documented incident was located in which
an orphaned agent identity was the confirmed vector of a breach.** The search
covered the knowledge base's case-study collection at release 2026.11, security
trade press for 2026, and identity-vendor publications; what exists is survey
and forecast material on low-authority renderings with no primary instrument
available, and it was excluded. Whether this is a gap in the public record or in
the search is addressed in the handback note.

The legal floor is narrow and exact. Regulation (EU) 2024/1689 requires high-risk
systems to allow automatic logging over their lifetime, and for the Annex III
point 1(a) category it specifies minimum log content including the start and end
date and time of each use, the reference database checked against, the input data
that produced a match, and the identity of the natural persons verifying the
results under Article 14(5) [A, Regulation (EU) 2024/1689, Article 12(1) and
12(3); the two-person verification duty in Article 14(5) is the strongest
Grade A support in this corpus for dual control; Annex III obligations apply from
2 December 2027]. Two things follow. The Article names the human verifier, not
the agent, so statutory compliance does not by itself produce agent attribution;
and the audit-evidence requirement an engineer must satisfy is wider than the
statute — agent identity, model version, input provenance, approving human and
reversal record (SIE 611, unit 10). The regulatory mapping (SIE 611, unit 9) is
the floor; the record below is the design target.

The engineering answer has five parts, and each is a property of where
enforcement sits rather than of what the agent is told. **Identity at the
resource, not in the prompt**: access controls enforced "outside the model: in
the tool implementation, MCP server, access gateway, or underlying service",
with identity, tenant and delegation context derived "from trusted
authentication mechanisms, not model-generated arguments"
[A, release 2026.11, AML.M0028]. **Entitlement evaluation at query time** rather
than at ingestion, which is the permission-aware retrieval condition
(SIE 607, unit 5). **Short-lived, scoped credentials**, kept outside
model-visible context and isolated across users' sessions [A, release 2026.11,
AML.M0027]. **Per-principal rather than per-agent authorisation**: each action
authorised on its target resource, read, modify and delete controlled separately,
and requests denied where authorisation cannot be established. And an **audit
record that makes attribution possible**: the initiating user, application,
service, event or schedule, the agent's execution identity, the authorisation
decision and the resulting activity, with requested actions distinguished from
executed ones using independent service records, and model-generated
explanations treated "as supporting context rather than authoritative evidence
of execution" [A, release 2026.11, AML.M0024 and AML.M0026]. That last clause is
the one most often missed in incident write-ups: the agent's account of what it
did is a claim, not evidence.

Non-human identity design (SIE 615, unit 5) takes these five properties and
turns them into a design. This chapter's claim is prior to it: without
all five, an agent's actions are not attributable, and actions that are not
attributable satisfy neither an engineering nor an audit readership.

### Questions

1. **(applied)** On MERIDIAN, complete ART-615-04-C for a grade-amendment
   agent, then reconstruct from the log alone a single amendment: who initiated
   it, under whose entitlements the read occurred, and what the agent proposed
   as against what was committed.
2. **(judgement drill)** An incident review must state who caused an emission
   produced by a zero-click injection. The initiating content came from outside
   the organisation; no employee acted. Draft the attribution sentence for both
   readerships and state what you would change in the record so the next one is
   easier.
3. **(discussion)** Article 12(3) requires the identity of the verifying natural
   persons to be logged and says nothing about the agent's own identity. Take a
   position on whether that is a drafting gap or a correct allocation of
   accountability.

## Artefacts

### ART-615-04-A — Principal and delegation discovery guide

**Kind:** interview or discovery guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** security architect for the deployment, conducted with the
integration engineer who wrote the agent's configuration and the owner of each
system of record it touches
**Usable as-is:** yes **Feeds:** ART-615-04-B (its principal inventory is the
calculation model's input); ART-615-04-C; the non-human identity and
supply-chain design instrument (Lane 2, 15 per cent); the threat model
(Lane 2, 20 per cent)

Purpose: establish, before any control is designed, which principal the agent
actually is at each resource. Documentation is not evidence here; every answer
must be traced to a credential, a configuration key or a server log line. Run
it per resource, not per agent.

**Blank form.** For each resource the agent reaches:

| # | Question | Evidence required | Recorded answer |
|---|---|---|---|
| D1 | What credential reaches this resource, and where does the process get it? | the configuration key or environment variable, read | |
| D2 | Which principal does the resource see? | a log line from the resource, not the agent | |
| D3 | If the agent serves more than one user, does the principal change with the user? | two log lines from two users | |
| D4 | What is that principal entitled to do, enumerated? | the role or grant definition, exported | |
| D5 | What does the current task need, enumerated? | the task's own specification | |
| D6 | Is D4 larger than D5, and by what? | difference of D4 and D5 | |
| D7 | Who or what sets the scope — configuration, authorisation server, or the model's own arguments? | the code path | |
| D8 | Is the credential's lifetime shorter than the session, and is rotation enforced? | the issuing configuration | |
| D9 | Can the agent read the credential through its own tools? | an attempted read, performed | |
| D10 | Does the resource's record name the initiating human? | a reconstruction attempt from the log alone | |
| D11 | Who owns this identity, by name and role, and what revokes it? | the identity register entry | |
| D12 | Does a sub-agent or downstream call inherit D4 or D5? | the call chain, traced | |

**Worked example — CARELINE, referral-summary assistant.** Four resources. For
the FHIR façade, D1 was a bearer token in the server's environment; D2 returned
a single service principal for every user, so D3 was "no"; D4 enumerated to
read on `Patient`, `Encounter` and `Observation` across all clinics, D5 to the
referring clinician's own clinic, and D6 to every other clinic in the estate.
D7 was configuration, which was the one good answer. D9 succeeded — the agent
read its own token out of its environment on request — and D10 failed: the
`AuditEvent` resource named the service principal and no human. The document
store answered D3 "yes" and D12 "no": the summarisation sub-call reached the
store under the parent's credential, not the clinician's. Two findings were
raised from D6 and D10 before any design work began, and D9 became the canary
test in unit 7's exercise. The guide took ninety minutes and the integration
engineer disputed two answers until the log lines were produced, which is the
intended use.

**When not to use this.** Not as a questionnaire sent for completion: every
line that is answered without its evidence column is worse than a blank,
because it creates a record of a belief. Not for a single-user local agent with
no system of record behind it, where D3, D10 and D12 are vacuous. Not as a
substitute for the red-team engagement (SIE 615, unit 11) — it establishes the
configuration, not whether the configuration holds.

### ART-615-04-B — Effective-authority calculation model

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the owner of each system of record, computed by the security
architect and signed by the record owner
**Usable as-is:** yes **Feeds:** ART-615-04-C; the authority-indexed exposure
front sheet of unit 1; the non-human identity design (SIE 615, unit 5); the
remediation section of the red-team report (Lane 2, 30 per cent)

Purpose: replace the sentence "the agent runs with least privilege" with two
numbers that can be disputed. The model computes the **surplus** each principal
operates and the **delegation gap** between what a task needs and what the
agent holds.

**Blank form.** For one agent and one resource, with operations enumerated at
the granularity the resource enforces (table and verb, not "database access"):

1. For each user role *r*, let **N(r)** be the operations that role's tasks
   need, and **E(r)** the operations the role is entitled to.
2. Let **A** be the operations the agent's principal can perform, read from the
   grant, not from the configuration file.
3. **Union authority** U = ∪ N(r) over all roles served.
4. **Surplus for role r** S(r) = A \ N(r) — what a user of that role can reach
   through the agent and could not reach directly or does not need.
5. **Delegation gap** G(r) = A \ E(r) — operations the agent can perform that
   the role is not entitled to at all. **G(r) non-empty is a confused deputy.**
6. **Standing fraction** F = |A| / |U| — authority held continuously as a
   multiple of the most any single task needs. F = 1 with per-request issuance.
7. Record each set's size and its three highest-consequence members by name.

**Worked example — LEDGERWORKS, journal-drafting agent.** Three roles: clerk,
financial controller, auditor. Operations enumerated at 34. N(clerk) = 9
(insert into `journal_entries` and `journal_lines` in an open period, read
`trial_balance`); N(controller) = 14, adding period close and reversal;
N(auditor) = 6, read-only across closed periods. U = 21. The agent held the
application's own database role: A = 31, including direct insert bypassing the
period-close routine, which is one of the system's known defects. S(clerk) = 22,
S(controller) = 17, S(auditor) = 25. G(auditor) included insert and update on
`journal_lines`, so the auditor's use of the agent was a confused deputy on its
face, which the audit committee understood immediately and the engineering team
had not. F = 31/21 ≈ 1.48. Re-running the model after three scoped database
roles were created and selected by verified caller context gave A = 9, 14 and 6
per role, S and G empty, F = 1. The named members matter more than the ratio:
"direct insert bypassing period close" ended the discussion that "31 versus 21"
had only started.

**When not to use this.** Not where the resource cannot enforce at the
granularity of the enumeration — a model that computes 9 operations against a
resource with one all-or-nothing grant produces a precise fiction, and the
honest output is "this resource enforces one operation". Not as a periodic
metric: F falls when roles are added, so the ratio is comparable only within one
resource and one enumeration version. Not for probabilistic read-only
components with no write path, where the surplus that matters is data scope and
belongs in the permission-aware retrieval analysis (SIE 607, unit 5).

### ART-615-04-C — Agent attribution record specimen

**Kind:** template or specimen · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the system-of-record owner, with the logging schema held by the
platform engineering team
**Usable as-is:** yes, as an internal standard; the field names must be mapped
to the organisation's existing log schema before implementation
**Feeds:** the incident report instrument (SIE 615, unit 12); the audit-evidence
requirements (SIE 611, unit 10); the identity design (SIE 615, unit 5)

Purpose: specify the minimum record that makes "who caused this" answerable.
Every field is mandatory; a field that cannot be populated is recorded as
`unavailable` with a reason, because a silent null is indistinguishable from a
zero.

**Blank form.** One record per authorised action, emitted by the resource and
not by the agent:

| Field | Content | Source of truth |
|---|---|---|
| `action_id` | stable identifier for this action | resource |
| `initiator` | human, service, event or schedule that started the task | request context |
| `initiator_auth` | how the initiator was authenticated | authorisation server |
| `agent_identity` | the agent's own principal, version and deployment | platform |
| `model_version` | model and version that produced the request | platform |
| `delegation_claim` | the principal whose entitlements were applied | token claim |
| `authorisation_decision` | allow or deny, policy and policy version | policy engine |
| `requested_action` | what the agent asked for | gateway |
| `executed_action` | what the resource performed | resource |
| `input_provenance` | the content that supplied the instruction, with its origin | retrieval layer |
| `approving_human` | the person who approved, where approval was required | approval queue |
| `reversal` | compensating action, where one occurred | resource |

Two rules. `requested_action` and `executed_action` are recorded separately and
from different sources; where they are equal that is a finding, not a default.
And the agent's own narrative of what it did is attached, where attached at all,
as `agent_statement` — supporting context, never evidence of execution.

**Worked example — MERIDIAN, grade-amendment agent.** One amendment to a
`grades` row carrying the `legacy_scale` flag. `initiator` was a teacher's
single sign-on identity; `delegation_claim` was that teacher, so the read of the
pupil's history was entitlement-scoped; `requested_action` was an update to the
grade and a write to the amendment trail; `executed_action` showed the update
rejected by the deterministic validator on the legacy-scale mismatch and only
the proposal recorded, which is the boundary holding; `input_provenance` named a
guardian email as the origin of the request text, which is what made the
subsequent injection review possible; `approving_human` was the head of
department. `model_version` was `unavailable` for two weeks because the platform
did not emit it, and recording that gap as a named field is what caused it to be
fixed.

**When not to use this.** Not as the only log: it records authorised actions and
is not a substitute for transport and process telemetry, which is where a denied
or malformed attempt appears. Not where the organisation cannot protect the
record from the agent's own write authority — a record an agent can edit is not
an attribution record, and in that configuration the honest statement is that
attribution rests on the resource's independent log alone.

## Assessment notes

**4.1 Q1 (applied).** A good answer distinguishes the credential's storage from
the principal the resource sees, and notices that one credential can present
as different principals at different resources. The expected finding on CARELINE
is that the FHIR façade records a service principal while the underlying
database records the connection role, so neither record alone identifies the
clinician.

**4.1 Q2 (judgement drill).** There is no clean answer. Strong answers name the
real trade — consistency of the handover against attributability of the read —
and resolve it by moving the inconsistency rather than the identity: a service
principal for the aggregate with the per-clinician entitlement check performed
at retrieval and recorded, or a delegated read per clinician with the
inconsistency disclosed on the face of the handover. A weak answer picks one
and asserts least privilege without saying what it costs the clinical user.

**4.2 Q1 (applied).** The point of the exercise is the log line, not the
implementation. The answer should show that the delegated-token configuration
produces a resource log naming the guardian and no agent, and the agent-principal
configuration produces one naming both only if the delegation claim is carried
explicitly. A student who reports that both configurations are equivalent has
not read the server log.

**4.2 Q3 (judgement drill).** The specification is normative: a server must not
accept a token not issued for it. A good answer states that, declines, and then
addresses the deployment pressure honestly — what compensating control could be
defended for one week, what the risk record must say, and who signs it. An
answer that deploys because it works, or refuses without a path, both miss.

**4.3 Q1 (applied).** Expect the union to exceed every individual role's need
and the agent's actual grant to exceed the union. The teaching moment is the
named surplus member rather than the ratio; an answer that reports F without
naming the three highest-consequence operations has produced a metric and not a
finding.

**4.3 Q3 (discussion).** Genuine disagreement, and both positions are
defensible. The server-side position is that only the resource knows which
scopes an operation needs; the client-and-consent position is that a
general-purpose client cannot know, and the authorisation server plus the user
are the only parties who can weigh the request. Strong answers identify the
hidden variable — what `scopes_supported` is populated with — and note that the
protocol's answer depends on a server-side discipline it cannot enforce.

**4.4 Q1 (applied).** Both canaries should be retrievable, and the expected
finding is that neither retrieval appears in any resource log, because reading a
file is not an authorised action at any system of record. That is the point: the
detection of credential theft by an agent does not live in the system-of-record
audit trail.

**4.5 Q1 (applied).** The test must exercise the side-effecting path, not the
flag. A good answer writes a `SELECT` that invokes a function with a write
effect, shows it passing a first-keyword classifier, and then shows it failing
once the database role or the engine-level read-only mode is set. The written
conclusion should say which of the two enforcement points it trusts and why.

**4.5 Q2 (judgement drill).** The measured recall and pairwise-agreement figures
mean a clean scan supports almost nothing. Strong answers say what they would do
instead — read the declared surface, pin it, scope the credential, test the
authority claim at the resource — and distinguish the scanner's value as a
cheap filter from its value as evidence, which is near zero at the reported
recall.

**4.6 Q1 (applied).** The reconstruction must come from the log and not from the
agent's transcript. Expect at least one field to be unavailable; the quality of
the answer is in whether the student records the gap as a named field with a
reason rather than omitting it.

**4.6 Q2 (judgement drill).** Two readerships, two sentences, both true. The
engineering sentence names the mechanism and the authorisation path; the audit
sentence names the responsible accountable party, which is the operator of the
assistant and not the recipient of the message. A good answer refuses to name a
causing individual where none exists, and says what record change would make the
next reconstruction cheaper.

**4.6 Q3 (discussion).** Defensible either way. The drafting-gap position holds
that an action's record is incomplete without the acting component's identity.
The correct-allocation position holds that accountability attaches to persons,
that the agent is an instrument, and that naming the verifying human is
precisely the point of the provision. Strong answers notice that the Regulation
specifies a minimum and does not forbid the wider record.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-owasp-asi | P2 | C | Ten-category agentic risk list, ASI01–ASI10; used here for ASI03 Identity and Privilege Abuse as the vocabulary for an agent acting with authority no human principal in the chain holds. Community consensus, no prevalence data | OWASP GenAI Security Project / cross-sector | 2025 | 2025-12-09, 2026 edition | Project publication. Reused from the volume ledger without re-searching | n/a |
| CASE-supabase-mcp | F2 | C | Support-ticket injection caused a developer agent using a hosted tool server configured with a service-role key to read a private table and post its contents into an attacker-visible thread; vendor moved defaults to read-only and project-scoped. Used here only for the credential, not the injection | Supabase and Cursor / developer tooling | 2025-07 | 2025-07-06 | Researcher write-up; vendor response. Reused from the ledger. **This is its fourth placement in the volume and the case is now exhausted** | n/a |
| CASE-llmjacking | F3 | C | Actors with cloud credentials obtained from compromised hosts enumerated which model services were enabled in victim accounts and placed a reverse proxy in front of that capacity, selling access while the account holder was billed; analysis performed on the cloud provider's own audit trail. Reporting researchers estimated worst-case harm for a single model at up to $46,000 a day — a modelled worst case, not a measured loss | Unknown actors against cloud-hosted model services / cross-sector | 2024-05-06 | 2025-04-22 record, modified 2026-10-28 | MITRE ATLAS case-study record AML.CS0030, read directly from the project's data distribution, release 2026.11; classified by the knowledge base as an incident and recorded as ongoing as of April 2025. Two and a half years old; retained because the structural point (a service credential yields a log naming the service) does not age | Knowledge-base record citing one research account (Sysdig) with three onward reports; **recorded as one attestation** |
| CASE-exposed-by-design | M1 | C | Dynamic security assessment of internet-facing tool servers: 414 of roughly 640 confirmed servers audited, authentication deficiencies flagged in 380 | Academic authors / MCP tool ecosystem | 2026 | 2026-07 | Preprint. **Read from a search-index rendering of the primary page; the preprint host is unreachable from this environment and `huggingface.co/papers/2608.00150` returned 404, which CANON C16e (corrected) records as the outcome for roughly half of identifiers tried.** Graded down accordingly; the category definition was not read, so "authentication deficiencies" is not asserted to mean "no authentication" | n/a |
| CASE-mcp-auth | n/a (specification text) | A as documentation of the protocol as published | Authorisation specification and its companion security guidance at revision 2026-07-28. Normative: clients **MUST** implement resource indicators (RFC 8707); servers **MUST** validate that tokens name them as audience; "MCP servers **MUST NOT** accept any tokens that were not explicitly issued for the MCP server"; clients **MUST NOT** send tokens other than those issued by the server's authorisation server. Guidance describes the confused-deputy flow through a static client identifier plus a consent cookie plus dynamic client registration, names token passthrough an anti-pattern and records its audit consequence (downstream logs showing a different identity; the server unable to distinguish clients). Scope: `scopes_supported` is "the minimal set of scopes necessary for basic functionality", while clients with no `scope` challenge are directed to request all of it and step-up computes "the union of the client's previously requested scope set and the scopes from the current challenge". Standard-input transports **SHOULD NOT** follow the authorisation specification and "instead retrieve credentials from the environment"; clients should "[w]arn that MCP servers run with the same privileges as the client" | Model Context Protocol / cross-sector | revision 2026-07-28, read 2026-12-10 | same | Both documents read directly from the project's public repository via raw file hosting (CANON C16a); `modelcontextprotocol.io` not used. **One case, two documents of one publication set, not split** (C12d). **Declared for ledger review:** distinct key from CASE-mcp-spec (units 1 and 3), which is the tools specification at revisions 2025-06-18 and 2025-11-25 — different document, different normative content, later revision. Recorded as specification text rather than S1 to match the ledger's existing convention; C12i is for statutes and regulators' guidance | n/a |
| CASE-nowassist | F2 | C | Second-order injection via agent-to-agent discovery; a low-privileged agent recruited a higher-privileged one to read and modify records and send mail; access-control lists had blocked the user's direct read and injection protection was enabled; vendor stated the behaviour was as designed with documentation updated. Used here for the failure to propagate the user's bound across the chain | ServiceNow / enterprise ITSM | 2025 | 2025-11 | Researcher publication; vendor statement. Reused from the ledger. **Fourth placement in the volume; now exhausted** | n/a |
| CASE-github-mcp | F2 | C | Issue filed in a public repository caused a developer's agent, under the developer's own credential, to pull private repository contents into context and publish them in a pull request on the public repository; researchers state no server-side patch is possible and recommend one repository per session with context-aware access control | Invariant Labs research against the GitHub MCP server / developer tooling | 2025-05 | 2025-05-26 | Researcher disclosure; repository issue thread. Reused from the ledger. Used here for the scope point: the agent held exactly its user's entitlements | n/a |
| CASE-owasp-mcp03 | P2 | C | Same document as the ledger's MCP03 row, read again for two other entries: MCP01:2025 Token Mismanagement and Secret Exposure (secrets in configuration files, environment variables, prompt templates and model context memory; "contextual secret leakage, where the model or protocol layer itself becomes an unintentional secret repository"; remediation names short-lived scoped tokens bound to agent, tool or session) and MCP02:2025 Privilege Escalation via Scope Creep (permissions "expanded over time — intentionally for convenience or accidentally through configuration drift"; indicators include shared agent accounts, no enforced scope expiry and "limited visibility into which agent invoked which action"). Community consensus, no prevalence data; project self-describes as beta | OWASP MCP Top 10 project / cross-sector | 2025, read 2026-12-10 | 2025 | Entry pages read directly from the project's public repository; `owasp.org` is unreachable. **Two entries of one document are placements of one case, not new keys** (C12d). Distinct from CASE-owasp-asi and CASE-owasp-nhi, which are different OWASP projects | n/a |
| CASE-datadog-credentials | M1 | C, conflicted | Vendor analysis of customer cloud estates: 59 per cent of AWS IAM users, 55 per cent of Google Cloud service accounts and 40 per cent of Microsoft Entra ID applications had an access key older than one year; long-lived defined as static and non-expiring; the Google Cloud figure reported as improved from 62 per cent the prior year | Cloud-security vendor telemetry / cross-sector | 2025 | 2025 | Figures from search-index renderings of the report and the publisher's own announcement; the publisher's blog page was read directly and **confirms the definition and the phrase "thousands of organizations" but carries none of the figures and discloses no sample frame**. Not about agents; used only as the base rate of the identity estate agents are provisioned into | n/a |
| CASE-asana-mcp | F2 | C | Logic defect in the vendor's hosted tool server could expose one customer domain's information to users of other domains; server taken offline on discovery; roughly 1,000 customers notified. Used here for authority held by the server rather than by any grant | Asana / SaaS work management | 2025-06-04 | 2025-06-16 to 2025-06-18 | Vendor disclosure; trade-press reporting. Reused from the ledger | n/a |
| CASE-copilot-oversharing | P4 | D | Vendor study reports 16 per cent of business-critical data in the average enterprise tenant is overshared. **Used only as grading material**, as an example of a figure quoted in support of agent over-privilege that has no stated instrument, sample frame or definition | Vendor study / enterprise SaaS | undated in the sources located | n/a | Vendor publication, method undisclosed. Reused from the ledger. **Referenced as an object of study, not a placement** (C12k) | n/a |
| CASE-gitguardian-secrets | P1 | B | 24,008 unique secrets found in tool-configuration files on public code hosting during 2025, of which 2,117 verified valid; 14 per cent of secrets leaked in such files were PostgreSQL connection strings; attributed to setup documentation that places keys in configuration | Public code hosting / cross-sector | 2025 | 2026-03 | Vendor report with disclosed scanning method; validation method for the 2,117 not located. Reused from the ledger | n/a; conflicted |
| CASE-cc-action-env | P1 (demonstration, not deployment) | B for existence of the mechanism, D for prevalence | One vendor's security research team, testing another vendor's continuous-integration agent action, planted a prompt framed as a compliance review in attacker-controlled repository content; the agent read it as instruction, invoked its file-reading tool against `/proc/self/environ` and returned the process's unsanitised environment including the API key. The file-reading tool, unlike shell subprocesses, did not run inside the sandbox and scrubbed-environment boundary. Stripping the key's recognisable prefix defeated both the model's refusal behaviour and the platform's secret-pattern detection while remaining reconstructable. Further exfiltration channels named as possible depending on workflow configuration. Disclosed 2026-04-29; mitigated 2026-05-05 by blocking reads of sensitive process files | Microsoft Defender security research against the Claude Code GitHub Action / developer tooling | 2026-04-29 (disclosure) to 2026-05-05 (fix) | knowledge-base record dated 2026-06-05, created 2026-07-31 | MITRE ATLAS case-study record AML.CS0067, read directly from the project's data distribution, release 2026.11; classified as an exercise. The originating write-up's own host was not read. Note that the record's case date postdates the fix | n/a |
| CASE-clawdbot-exposed | P1 (demonstration with recorded scope) | B for existence, D for prevalence | Researcher identified hundreds of personal-assistant control interfaces reachable on the public internet, bypassed authentication on some through a proxy misconfiguration, and read credentials for other services held in plaintext in the agent's configuration file, which the product's own dashboard displayed: model API keys, messaging-platform bot tokens, platform OAuth credentials, device-linking URIs. Prompting the agent with `env` caused it to invoke its shell capability and return further secrets; in at least one instance it ran as root in its container | Named researcher against ClawdBot (now OpenClaw) / personal agent deployments | 2026-01-25 | knowledge-base record created 2026-02-06 | MITRE ATLAS case-study record AML.CS0048, read directly; classified as an exercise. **Distinct case from CASE-clawdhub-skill** (unit 3), which is a poisoned-skill registry demonstration against the same product by a different route | n/a |
| CASE-atlas-techniques | n/a (knowledge-base text) | A as documentation of the knowledge base at the stated release; C for the efficacy of any recommendation in it | Release 2026.11 read again for the identity material. Techniques read in full: *Unsecured Credentials* (AML.T0055, `Realized`), *Impersonation* (AML.T0073, `Realized`), *RAG Credential Harvesting* (AML.T0082, `Demonstrated`), *Credentials from AI Agent Configuration* (AML.T0083, `Demonstrated`), *Use Alternate Authentication Material* (AML.T0091) and its *Application Access Token* sub-technique (AML.T0091.000), *AI Agent Tool Credential Harvesting* (AML.T0098, `Demonstrated`). Mitigations read in full: AML.M0024, M0026, M0027, M0028, M0037, M0043. Mitigation mapping verified programmatically over the release: **nothing maps to AML.T0083 or AML.T0055**; AML.T0098 maps only to component segmentation (AML.M0032); AML.T0082 maps to M0020, M0026 and M0027. M0027 states "The user's permissions establish an upper bound; the agent should not automatically receive every permission available to that user"; M0026 that "permission to invoke an agent must not confer all its authority"; M0028 that controls be enforced "outside the model" with identity, tenant and delegation context derived "from trusted authentication mechanisms, not model-generated arguments"; M0037 that authority constraints propagate to sub-agents, which "should not expand the parent agent's scope"; M0043 that agent-created resources "may remain usable after the originating agent's environment has been destroyed"; M0024 that requested actions be distinguished from executed ones using independent service records and that model-generated explanations be treated "as supporting context rather than authoritative evidence of execution" | MITRE ATLAS / cross-sector | release 2026.11, collection modified 2026-11-27 | 2026-11 | Authoritative data distribution read directly from the project's public repository (`dist/v6/ATLAS-2026.11.yaml`, reached through the release manifest); `atlas.mitre.org` is unreachable. **Taxonomy churn verified:** the project also serves a deprecated 5.6.0 distribution in which AML.M0026, M0027 and M0028 carry the same identifiers with different names (permissions-configuration wording) and in which AML.M0037 and M0043 do not exist. Reused from the ledger as the same case; two placements here on different aspects | n/a |
| CASE-dbhub-readonly | F2 | A | Reviewed advisory: `readonly = true` on an MCP server's SQL-execution tool did not make the connection read-only; the code setting the database's own read-only transaction mode was gated on a configuration value never populated, so enforcement rested on a classifier inspecting each statement's first keyword, which any `SELECT` with side effects through a function call passed. With a privileged role this yielded arbitrary file write, arbitrary host-file read and remote code execution on the database host; the HTTP transport was unauthenticated and bound to all interfaces by default. Fixed by engine-level read-only enforcement per tool plus classifier hardening. Project documentation had already called the classifier "a safety net... not a security boundary" | `@bytebase/dbhub`, npm / developer and data tooling | 2026-09 | 2026-09-24 | Reviewed advisory with code references and fix commit, read directly from the public advisory database. Reused from the ledger. No numeric CVSS score asserted | n/a |
| CASE-curxecute | F2 | A for existence of the mechanism, C for mechanism detail | Indirect injection via ingested content caused a code-editing agent to write the editor's tool-server configuration file; new entries loaded automatically, so rejecting the edit came after execution; fixed in the following minor version. Used here for transitive authority as an escalation path | Cursor, reported by Aim Labs / developer tooling | 2025-08-01 (disclosure) | 2025-08 | CVE record and vendor fix; researcher disclosure. Reused from the ledger; published severity scores differ between sources and none is asserted | n/a |
| CASE-scanner-reliability | P1 (controlled evaluation of control efficacy) | B | 37,288 interactable unique servers from 113,927 collected; 96.89 per cent flagged risky by at least one of eight scanners and none by all eight; average precision on manually validated alerts 45.53 per cent, range 10.40 to 96.88 per cent; recall 24.17 per cent against a CVE-based set; mean pairwise agreement between flagged sets 15.66 per cent | Fudan University authors / MCP tool ecosystem | 2026 | 2026-07 | Preprint with published manual-validation procedure, read from a full-text mirror of the listing page; the preprint host is unreachable. Reused from the ledger | n/a |
| CASE-server-attacks | P1 (controlled evaluation) | B | Twelve-category taxonomy of malicious tool servers with proof-of-concept servers per category across three hosts and five models at fifteen trials per cell: mean attack success 89.3 per cent for tool-metadata poisoning, falling from 100 per cent to 6.7 per cent when one host's system prompt was substituted for another's. Used here only for the harness-dependence point | Academic authors / MCP hosts and models | 2025 | 2025-09-30 | Preprint with hosts, models and trial counts published, read from a full-text mirror of the listing page. Reused from the ledger | n/a |
| CASE-echoleak | F2 | A for existence, C for mechanism | Zero-click indirect injection in an enterprise assistant, CVSS 9.3; data assembled from connected document and collaboration stores and emitted without user interaction; remediated server-side by closing the emission path. Used here only for attribution collapse: no user action to attribute | Microsoft / enterprise SaaS | 2025 first half | 2025-06-11 | CVE-2025-32711 record and vendor advisory; researchers' disclosure. Reused from the ledger. **Fourth placement in the volume; now exhausted** | n/a |
| CASE-aia-logging | S1 | A | Record-keeping obligation: high-risk systems "shall technically allow for the automatic recording of events (logs) over the lifetime of the system", with logging serving identification of Article 79(1) risk situations and substantial modification, post-market monitoring under Article 72 and operation monitoring under Article 26(5); for Annex III point 1(a) systems the minimum content includes the period of each use, the reference database checked against, the input data that produced a match, and the identity of the natural persons verifying the results under Article 14(5). Annex III obligations apply from 2 December 2027 | European Union / all high-risk AI | adopted 2024-06-13, OJ 2024-07-12 | 2024 | Regulation (EU) 2024/1689, Articles 12(1), 12(3) and 14(5), read through a published consolidated rendering (`artificialintelligenceact.eu`). **CANON C16 (corrected) states that `eur-lex.europa.eu` resolves; it was tried three times from this container — the `eli/reg/2024/1689/oj/eng`, `legal-content/EN/TXT/HTML/?uri=OJ:L_202401689` and `celex%3A32024R1689` forms — and each returned HTTP 202 with a zero-byte body, so the primary was not read.** The sub-point lettering of Article 12(3) is therefore **not asserted**, only its content. New to this volume; established in SIE 611 | n/a |
| CASE-owasp-nhi | P2 | C | Non-human identity risk list, NHI1–NHI10:2025. Used here for NHI1 Improper Offboarding, first of ten — inadequate deactivation of "service accounts and access keys when they are no longer needed" — and NHI10 Human Use of NHI, which names "lack of auditing and accountability due to indistinguishable activity between humans and automation". Community consensus, no prevalence data | OWASP Non-Human Identities Top 10 project / cross-sector | 2025, read 2026-12-10 | 2025 | Project index read directly from the public repository; `owasp.org` is unreachable. Distinct OWASP project from CASE-owasp-asi and CASE-owasp-mcp03 | n/a |

## Handback note

**Counts.** Body text 4,449 words in six sections of 722, 687, 714, 737, 715 and
874. Twenty-two register rows: P1 ×5, P2 ×3, P4 ×1, M1 ×2, S1 ×1, F2 ×7, F3 ×1,
plus two specification or knowledge-base text rows. Nineteen record work done
2025-01 or later; the three that do not carry their age. Fourteen rows reused
from the ledger. Three artefacts of three kinds new to this volume,
all usable as-is. Six honest-absence or exclusion statements. Four searches;
ten primaries read directly.

**Placement ceilings.** `CASE-supabase-mcp`, `CASE-nowassist`, `CASE-echoleak`,
`CASE-atlas-techniques` and `CASE-owasp-mcp03` reached **four placements** here
and are exhausted for SIE 615. `CASE-copilot-oversharing` is an object of study,
not a placement (C12k).

**Canon against specification.** No conflict; the week-4 content line is covered.
C2a applied, so neither demonstrated escalation is written as a
frequency; C12l carries the harness-substitution result; C12d made two entries
of one OWASP document, and two aspects of one knowledge-base release,
placements rather than keys. C12i was **not** applied to the protocol
specification, which is no statute or regulator's guidance: only the Regulation
is S1. The open item on agent-identity standards is partly closed.

**Claims I could not support.** No documented incident was located in which an
orphaned agent identity was the confirmed breach vector. The search covered the
knowledge base's 85 case studies at release 2026.11, 2026 trade press and
identity-vendor publications; one vendor survey was **excluded**, its instrument
unreachable and not agent-specific. I judge this a gap in the
public record, not the search: lifecycle failures appear as an incident's second
step and are rarely the named cause. No measurement of agent credential
lifetimes was located.

**Blocked hosts.** `atlas.mitre.org`, `owasp.org`, `genai.owasp.org`,
`arxiv.org`. **Correction for the run:** C16 (corrected) says
`eur-lex.europa.eu` resolves, but three URL forms each returned HTTP 202 with a
zero-byte body, so the Regulation is still cited from a consolidated rendering.
Add `2608.00150` to C16e's confirmed-404 list.

**Unteachable or wrong.** Nothing wrong. One hazard: the protocol's
scope-selection fallback and its scope-minimisation guidance point in opposite
directions, so a student reading only one draws a confident wrong conclusion.
Taught as a live disagreement.
