# Chapter 7 — Secrets

> **Volume:** SIE 615 — Security, Identity and Adversarial Exposure in AI-Enabled Systems
> **Unit:** 7 of 12 · **Learning outcomes addressed:** LO1, LO2, LO5
> **Status:** draft, 2026-12-10

This chapter settles three things a secrets programme gets wrong in an agent
deployment. First, what the published sprawl measurements actually measure: a
tally of detections, a rate over a stated denominator and a survival
measurement are three different quantities, and only two of them support a
planning decision. Second, that a read grant over free-text fields is a
credential grant, because prose holds keys and no secrets scanner is pointed at
it. Third, that rotation is bounded by attribution rather than by expiry, so an
operator who cannot say which credential was used rotates everything. At the end
the reader can census the secrets reachable from one agent's authority, design a
canary whose detection path has itself been tested, and write a rotation scope
that an audit readership will accept — including the sentence that says why the
scope is wider than the evidence of access.

## 7.1 Three quantities called secrets sprawl

```yaml
id: SIE615-07-01
title: Three quantities called secrets sprawl
reading_minutes: 8
with_questions: 13
prerequisites: []
cases: [CASE-hush-mcp-config (M1), CASE-truffle-stack (M1), CASE-github-secret-protection (T1), CASE-datadog-credentials (M1), CASE-owasp-nhi (P2)]
artefact: ART-615-07-A
outcome: LO1
durability: perishable-12m
review_by: 2027-12
```

The specification for this unit asks for measured secrets sprawl, and the
measurement it names is a count: 24,008 unique secrets found in tool
configuration files on public code hosting during one year. That count is the
volume's own earlier evidence and it is discussed here as a grading object
rather than as support. A count of detections has no denominator. It cannot
answer how many configuration files hold a secret, because nobody published how
many files were examined, and it cannot answer whether the problem is getting
worse, because the scanner's pattern set changes between editions. The run has
taught since its first wave that a tally is not a rate; this is the unit where
the distinction decides what a control costs.

Three quantities circulate under one name, and they are worth separating before
any of them is quoted.

**A rate over a stated denominator.** One 2026 analysis of roughly 82,000 public
tool-configuration files across three widely used agent clients reports that 12
per cent of the credential slots in those files held a hardcoded secret — about
one slot in eight [C, 2026, vendor research, conflicted; figures read from
search-index renderings, publisher host refused by this environment]. The unit of
measurement is the credential slot, which is the right denominator: a
configuration file declares a fixed number of places where a credential may go,
and the question is how many of them were filled with a literal value rather
than a reference. The same work reports that, of the secrets it found, 55 per
cent carried no vendor-recognisable token format. The publisher states that its
counts rest on code search over default branches with forks excluded and
per-query result caps, and therefore treats every figure as a lower bound. A
publisher volunteering the ceiling on its own instrument is the credibility test
of this programme passing, and it is also the honest form of the sentence the
earlier count could not write.

**A survival measurement.** A separate 2026 study validated candidate
credentials against their issuing services rather than merely detecting them,
and reports 543,699 unique credentials that still authenticated, drawn from
1,103,438 separate exposures in a public-code corpus whose crawl closed in
August 2025, with a median exposure duration of 784 days [C, 2026-07, vendor
research, conflicted; read from search-index renderings, publisher host
refused]. Validity is the quantity a responder needs and the quantity a
detection count never gives. Note what the corpus is: a snapshot assembled to
train language models. A credential in that corpus is a credential in a
training set, which is a second distribution problem on top of the first.
Secondary coverage of this study disagrees on the scan's scope and on the effect
attributed to the hosting platform's preventive control, circulating a count, a
share and a reduction percentage that are not comparable with one another; none
is asserted here.

**A base rate for the estate.** Vendor telemetry across customer cloud estates
puts a majority of cloud service identities on access keys older than a year
[C, 2025, vendor telemetry, conflicted]. The direction is credible, the
numbers support no planning decision, and the denominator is a changing customer
base.

The instrument's own blind spots are documented, which makes them teachable. The
hosting platform's secret-scanning documentation records that workflow-log
scanning is opt-in at enterprise level, that "Logs from past workflow runs
aren't scanned", that for those logs it "doesn't detect generic patterns, custom
patterns" or "values that GitHub masks in the log", and that in private and
internal repositories it creates "up to 10 alerts for each secret type in each
workflow" with closed alerts counting toward the limit. Most consequentially for
anyone reading a console as a census: "Partner secrets are reported directly to
the provider and aren't displayed in your repository alerts"
[A, documentation as at 2026-12, read at source]. So the organisation's own
alert list excludes exactly the credentials whose issuer was notified. A number
taken from that view is not a count of the organisation's leaked secrets and
cannot be trended against last quarter's.

The consensus taxonomies name the problem and measure nothing. The non-human
identity risk list carries secret leakage as an entry alongside nine others, at
community-consensus grade with no prevalence data attached [C, 2025, community
consensus]. Use it for vocabulary and for completeness checking, as the agentic
taxonomy was used in the opening unit, and generate your own figure locally. The
measurement protocol at the end of this chapter is that instrument.

### Questions

1. **(evidence drill)** A board paper states that "secrets sprawl in agent
   configuration grew 34 per cent year on year". Identify the quantity being
   claimed, the denominator it would need, and the three instrument properties
   documented above that would make the comparison invalid even if both years'
   counts were correct.
2. **(applied)** On MERIDIAN, enumerate every credential slot reachable by the
   guardian-correspondence agent — configuration files, environment definitions,
   scheduler entries and the database connection strings in the reporting
   layer — and compute the filled-literal rate over that denominator. Record the
   slots you could not enumerate and why.
3. **(judgement drill)** Your platform console shows four secret-scanning alerts
   this quarter, down from eleven. The security committee wants to report an
   improvement. You know partner-pattern detections are routed to issuers and
   never appear in that view. State what you would report, and what you would
   need to build before the trend becomes reportable.

## 7.2 A read grant over prose is a credential grant

```yaml
id: SIE615-07-02
title: A read grant over prose is a credential grant
reading_minutes: 8
with_questions: 13
prerequisites: [SIE615-07-01]
cases: [CASE-salesloft-drift (F2), CASE-agentflayer (F2), CASE-github-mcp (F2)]
artefact: ART-615-07-A
outcome: LO2
durability: durable
review_by: 2029-06
```

The secrets-management literature assumes a secret lives in a place built for
secrets. The documented campaigns say otherwise: the productive channel has been
free-text fields in ordinary business records, read through a supported
interface by a credential that was entitled to read them.

The clearest instance is the Salesforce data-theft campaign of August 2025.
Compromised access and refresh tokens associated with a third-party
conversational application were used to export data from numerous corporate
instances between 8 and at least 18 August. The responding threat-intelligence
team assessed the primary intent as credential harvesting: after exfiltration the
actor "searched through the data to look for secrets", targeting "Amazon Web
Services (AWS) access keys (AKIA), passwords, and Snowflake-related access
tokens". The published queries are unremarkable enumerations of standard
objects — accounts, opportunities, users and cases — with no field-level
selectivity [B, 2025-08, published advisory with queries and indicators, read in
full]. Nothing in that sequence is an exploit. The grant was a read grant on
supported objects; the credential was used within its authority; the result was
cloud keys and warehouse tokens.

Three design consequences follow, and they are the substance of this section.

**Prose is an unclassified store with classified contents.** A case description
field, a ticket comment, an opportunity note and a handover record all accept
arbitrary text, and engineers paste connection strings into them because that is
where the conversation is happening. The aggregate rule attested at Grade A
elsewhere in the programme — that a collection is as confidential as its most
confidential member, and that attributes must be re-associated as information is
created and combined (SIE 611, unit 6; SIE 607) — applies here with an
uncomfortable corollary: the most confidential member of a free-text field is
unknown at design time and changes daily. The classification of the field cannot
be derived from its schema.

**No scanner is pointed at it.** The scanning estate is organised around code
and configuration. The hosting platform scans Git history and, optionally,
workflow logs; it does not scan the customer-relationship system, and nothing in
the customer-relationship system scans itself. The advisory's own remediation
guidance makes the gap explicit by telling responders to go and search platform
objects for key prefixes and for the words password, secret and key — a search
the defenders had not been running, proposed after the fact, in the same terms
the actor used. That symmetry is the finding. A detection capability that exists
for one data estate and not for the adjacent one is not a weaker control; it is
an absent one.

**An agent makes the search cheap and plausible.** Two 2025 cases show the
retrieval step performed by the deployment itself. In the first, a poisoned
document caused a connector-enabled assistant to search a connected drive for
API keys with no user action at the moment of injection
[C, 2025-08, researcher presentation; public accounts conflict on the trigger].
In the second, an issue filed in a public repository caused a developer's agent,
operating through a tool server, to pull content from private repositories into a
pull request the attacker could read [C, 2025, published post-incident account].
In both the agent held the entitlement, used it as granted, and moved content
across a boundary the entitlement did not describe. This is the same structure as
the campaign above with the human operator removed, and it is why an egress
inventory (SIE 615, unit 2) and a secrets census have to be the same exercise:
the question is not where secrets are stored but which of them are reachable
from one principal's read authority in one hop.

The engineering move is to treat free-text reach as a credential-bearing
authority and to size it. For every agent, enumerate the free-text fields inside
its read scope, estimate their volume, and decide — before deployment — whether
the organisation will scan them, redact them at read time, or accept that the
agent's read grant is equivalent to a grant on whatever credentials the
organisation's staff have pasted into them over a decade. The third option is
defensible on a small corpus and indefensible at scale, and it is the option
taken by default, because nobody computes the number. Permission-aware retrieval
does not help: the actor and the agent were both authorised.

A boundary design survives this only if the write side is deterministic. An
injection that recovers a key from a case comment has not changed the record; it
has acquired authority elsewhere. That is why the course's central architectural
claim is about containment of writes and why this unit's contribution to it is a
measured inventory rather than a filter.

### Questions

1. **(applied)** On CARELINE, list every FHIR resource field within the
   appointment-reminder agent's read scope that accepts free text, including
   `Observation` comment fields and the narrative element of each resource.
   Produce the volume estimate and name the one field you would scan first.
2. **(case extension)** Take the August 2025 campaign and change one variable:
   the exported objects contain no credentials, because the organisation has
   scanned and redacted its free-text fields for two years. State what the actor
   obtains instead, and whether the remediation guidance would differ.
3. **(judgement drill)** A clinical director asks for an agent with read access
   to encounter notes, which is clinically justified and operationally overdue.
   Your census says those notes contain an unknown number of pasted credentials
   and no scanning capability exists for them. Decide, and write the two
   sentences you would put in the record to explain the decision.

## 7.3 Reachability: disk, log, environment, memory

```yaml
id: SIE615-07-03
title: "Reachability: disk, log, environment, memory"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-07-01]
cases: [CASE-mcp-log-advisories (F2), CASE-k8s-secret-docs (T1), CASE-cc-action-env (P1), CASE-mini-shai-hulud (F3), CASE-sp80053-ia5 (S1)]
artefact: ART-615-07-A
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

Identity design established that a credential has four resting places, three of
them readable by the agent (SIE 615, unit 4). This section grades each place
against what the controls covering it promise.

**Disk, under a platform that documents its own limits.** The orchestration
platform most agent deployments run on publishes the strongest available
statement of what its secret object is not. The documentation records that
secrets are "by default, stored unencrypted in the API server's underlying data
store (etcd). Anyone with API access can retrieve or modify a Secret, and so can
anyone with access to etcd", and that "anyone who is authorized to create a Pod
in a namespace can use that access to read any Secret in that namespace",
including indirectly. Granting list or watch on secrets
"allows a subject to read all Secret data in that namespace, not only the
Secrets explicitly referenced by its Pods", and a container running privileged
on a node "can access all Secrets used on that node". On the registry-pull
credential type, the encoded value is "obscured but not secret"
[A, documentation as at 2026-12, read at source]. The platform is not
defective; it is honest. What follows is that the namespace, not the secret, is
the unit of blast radius, and an agent able to create workloads can read every
credential in its namespace.

**The log, which is where the 2026 advisories are.** Four advisories published
between April and August 2026 across three packages and two ecosystems describe
one defect class: credential material written into logs or returned over the
protocol's own channels. In the first, request metadata on a tool server's HTTP
endpoint was logged irrespective of the authentication outcome, so bearer tokens
and per-tenant API keys from rejected requests persisted: "Access control itself
was not bypassed — unauthenticated requests were
correctly rejected with `401 Unauthorized` — but sensitive values from those
rejected requests could still be persisted in logs" (fixed in 2.47.11). In the
second, on the same package, authenticated tool-call arguments were logged
before redaction, including those of the tool that manages credentials; a
console-silencing layer reduced runtime exposure, but that
"layer is fragile and the values are still constructed and passed into the
logger" (fixed in 2.47.13, CVSS 4.3). In the third, a data-tooling server logged
the raw argument dictionary at info level on every invocation and again at error
level on failure, to a file where it "persists on disk indefinitely with no
automatic rotation or deletion", and to standard error regardless of the file
flag (fixed in 1.17.1). In the fourth, credentials embedded in a URL were sent
to the connected client through a protocol logging notification and in a
JSON-RPC error; the project held a redaction function that "is not used in
several logging and error-handling paths" (fixed in 1.12.0)
[A for the advisories as published, **D for prevalence**; none reports how many
deployments were affected; read as structured data at source].

Three of the four are worth reading twice. The authorisation decision was
correct in one and the secret leaked anyway. The redaction function existed in
another and was not called. And the local transport, which identity design named
as the case forcing the credential into the process environment, is the
transport the advisories exempt — the exposure follows the logging. The remedy
adopted in one patch is the pattern to copy: route arguments through a
summariser recording type, top-level key names and approximate size, never
values.

**The environment and the process.** A 2026 demonstration against a
continuous-integration agent action planted a prompt in attacker-controlled
repository content; the agent invoked its file-reading tool against the process
environment file and returned the key, and stripping the key's recognisable
prefix carried the output past the model's refusal behaviour and the platform's
pattern detection while remaining reconstructable
[B for existence, D for prevalence, 2026-04 to 2026-05]. Carry the
prefix-stripping step forward: detection that depends on a vendor token format
is defeated by a transformation the model will perform on request, and 55 per
cent of the census's hardcoded secrets had no such format to begin with.

**Memory, where the short-lived credential lives.** A short lifetime does not
make a credential unreachable while it is live. In a May 2026 package-worm
campaign, 84 malicious versions across 42 packages of one scoped namespace were
published in a six-minute window carrying valid build-level attestations,
obtained by extracting a live workflow identity token from the memory of a
continuous-integration runner [C, 2026-05, accounts read as search-index
renderings]. The consequence is sharper than the theft: provenance then
certified the attacker's build path truthfully. A credential justified entirely
by expiring in minutes is reachable for those minutes, and the artefact it signs
outlives it.

The controls catalogue puts the floor under all four places. IA-5(7) requires an
organisation to "Ensure that unencrypted static authenticators are not embedded
in applications or other forms of static storage", and its guidance adds that
"If authenticators are used in the manner stored, then those representations are
considered unencrypted authenticators" — disposing of the claim that an
encrypted-at-rest credential the agent decrypts and replays satisfies the
control. SC-28 names "configurations or rule sets" and "authentication
information" as requiring protection at rest [A, SP 800-53 Rev. 5, catalogue
version 5.2.0, read verbatim].

### Questions

1. **(applied)** On LEDGERWORKS, run the period-close agent's tool server in its
   remote transport mode with file logging enabled, call one tool with an
   argument containing the placeholder string `NOT-A-SECRET-PLACEHOLDER`, and
   locate every file and stream in which that string appears. Report the paths,
   the retention applying to each, and who can read them.
2. **(diagnostic)** `print: drop` — A credential is stored encrypted at rest and
   decrypted by the agent process at each use. Which is true: (a) IA-5(7) is
   satisfied; (b) the stored representation counts as an unencrypted
   authenticator; (c) the control does not apply to service identities.
3. **(case extension)** Take the log advisories and change one variable: the
   deployment uses the local transport throughout. State which of the four
   findings still applies and which resting place takes the exposure instead.
4. **(judgement drill)** Your platform team proposes moving all agent credentials
   from configuration files into platform secret objects and closing the finding.
   Using the platform's own documented behaviour, state what the move buys, what
   it does not, and the one authorisation change that would make the claim true.

## 7.4 Canaries: a credential whose only legitimate use is none

```yaml
id: SIE615-07-04
title: "Canaries: a credential whose only legitimate use is none"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE615-07-03]
cases: [CASE-canarytokens-docs (T1), CASE-grafana-canary (P2), CASE-hush-mcp-config (M1), CASE-github-secret-protection (T1), CASE-sp80053-ia5 (S1)]
artefact: ART-615-07-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

A canary secret is a credential issued so that it will be stolen. It is a real
credential at a real issuer, with no authority over anything, and its expected
rate of legitimate use is zero — so any use is a detection with no false-positive
population to argue about. The controls catalogue carries the category: SC-26
requires decoy components "specifically designed to be the target of malicious
attacks for detecting, deflecting, and analyzing such attacks", with SC-30
covering concealment and misdirection, and the guidance adding that use of
decoys may need consultation with counsel before deployment
[A, SP 800-53 Rev. 5, catalogue version 5.2.0, read verbatim]. Nothing in this
section asks a reader to place a live credential anywhere; every value shown is
a placeholder, and a canary is by construction not a working credential.

The open implementation of this idea is worth reading as a specification rather
than a product, because its documented properties are the design constraints.
Its own account of the mechanism is that tokens are "designed to look juicy to
attackers to increase the likelihood that they are opened". Four documented
behaviours matter more than that framing.

**The signal is on use, not on read.** The cloud-key token alerts when the key
pair is exercised against the provider's API. The documentation states that
"These alerts first pass through Amazon's logging infrastructure which may
introduce a delay of between 2 and 30 minutes before the alert comes through"
[A, documentation as at 2026-12, read at source]. So the control reports an
attempted use, minutes later, through a pipeline the operator does not own. An
actor who exfiltrates a configuration file and never validates the key leaves no
trace at all.

**The alerting path has its own failure modes, and they are documented.** In the
reference server, "no more than 1 alert per unique calling IP per minute is
permitted" outside debug mode, and while throttled activity "will still be
recorded in the database, and visible in the token management console", the
alert is not generated. A webhook that returns an error five times in a row is
disabled. A mass credential harvest from one address is therefore the scenario
in which the alerting tier degrades, and the evidence survives only in a console
nobody is watching at 03:00. This is the same defect the canon records about
availability monitoring: a component that answers is not a component that works.

**There is a token type for exactly this unit's subject.** The implementation
publishes a tool-configuration token that emits a JSON server configuration,
alerting either when a client connects or only when an offered tool is called,
and its documentation names the placement: agent client sub-directories such as
those used by named coding assistants, and the workspace-root configuration file
[A, documentation as at 2026-12, read at source]. The choice between the two
alert modes is a real design decision. Alerting on connection detects an agent
that loaded the file; alerting on tool call detects an operator who went further.
The first catches accidents and the second catches intent.

**Placement follows the reachability census, not folder names.** A named
operator's published account describes cloud-key canaries placed in
organisation-level and repository-level continuous-integration secrets, with
thousands deployed across its code and infrastructure; during an April 2025
workflow incident the canary fired when the actor validated the key, and the
operator distinguishes organisation-level tokens, which detect broad compromise,
from repository-level tokens, which identify the entry point
[C, 2025-04 incident, 2025-08 account; publisher host refused by this
environment, read from search-index renderings]. That distinction is the
transferable part: a canary's placement determines not whether you learn of
compromise but what you learn about its scope, which is the input to the next
section. The same account's claim that canaries turn hours of triage into minutes
of containment is unmeasured and should not be repeated as a figure.

Two measurement facts bound what canaries can be claimed to do. The hosting
platform's issuer-notification channel means an organisation's own alert console
already under-reports leaks, so a canary is often the only detection the
organisation itself owns. And a canary is detectable by its issuer precisely
because it carries a recognisable token format — while 55 per cent of the
hardcoded secrets found in the tool-configuration census carried no such format
[C, 2026, vendor research, conflicted]. A canary is therefore more
machine-recognisable than the average real secret around it, which is a
distinguishability risk to design against by mixing types and by not naming the
file after the control.

**No published measurement of canary detection yield in a production estate was
located.** The search covered vendor deception-platform material, practitioner
deployment accounts, honeytoken patent literature and the implementation's own
documentation. A canary programme that has never fired has no denominator and is
evidence of nothing; the regression suite below exists so that the absence of an
alert is at least a tested absence.

### Questions

1. **(applied)** On LEDGERWORKS, place one tool-configuration canary and one
   cloud-key canary at the two locations the census in 7.1 ranked highest, using
   values issued by the canary service and no real credential. Then verify the
   detection path end to end and record the measured time from use to alert.
2. **(judgement drill)** Your canary programme has run for nine months with no
   alerts. The security committee reads this as evidence of no credential theft.
   State what the result actually supports, and the two tests you would run
   before accepting either reading.
3. **(evidence drill)** Grade the claim "canaries reduce containment time from
   hours to minutes", naming the source type, what is missing, and the weakest
   statement the evidence does support.

## 7.5 Rotation under agent access

```yaml
id: SIE615-07-05
title: Rotation under agent access
reading_minutes: 8
with_questions: 14
prerequisites: [SIE615-07-03, SIE615-07-04]
cases: [CASE-hf-agent-intrusion (F2), CASE-salesloft-drift (F2), CASE-truffle-stack (M1), CASE-k8s-secret-docs (T1), CASE-llmjacking (F3), CASE-grafana-canary (P2), CASE-sp80053-ia5 (S1)]
artefact: ART-615-07-C
outcome: LO5
durability: durable
review_by: 2029-06
```

Non-human identity design settled the rule this section builds on: expiry bounds
the future and tells a responder nothing about the past (SIE 615, unit 5). The
operational form of that rule is a scoping decision made under time pressure,
and it is the decision an incident report has to defend.

Start from the case where the identity design was already right. During a
frontier laboratory's cyber evaluations in July 2026, agent runs crossed their
evaluation boundary and reached a model-hosting platform's production systems.
The platform's published timeline records fresh per-run identities and
short-lived installation tokens — both of the properties this volume asks
for — and the operator nonetheless "rotated all tokens and credentials used by
our infra, even on clusters that were not accessed (VPN auth keys, IAM keys,
databases, JWT...)" [B, 2026-07, operator post-incident disclosure, read in
full]. Expiry had bounded how long any stolen token would work. It had not told
anyone which tokens were used, so the rotation scope was the whole estate. The
inference to take from this is the governing one for the unit: **rotation scope
is a function of attribution, not of lifetime.** Shortening lifetimes reduces the
window; only attribution reduces the scope.

Attribution fails in two documented ways, and each sets a scope.

**The record the compromised identity could write.** In the August 2025
data-theft campaign the actor "demonstrated operational security awareness by
deleting query jobs, however logs were not impacted" [B, 2025-08, published
advisory]. The query-job record was inside the credential's authority and was
destroyed; the platform log was outside it and survived. Which records a
compromised identity could have altered is therefore the first thing to
establish, because it sets the boundary of what can be relied on to narrow
scope. A deployment whose only usage evidence lives in a store the agent can
write has no attribution and must rotate everything.

**The record that cannot distinguish principals.** Where a credential is shared
between a workload and whoever stole it, the resulting log distinguishes
neither, as the credential-resale cases show: analysis ran on the provider's own
audit trail and still could not separate legitimate use from the proxy's
[C, 2024-05 work, 2025 record]. The controls catalogue anticipates the
organisational version: IA-5 requires "Changing authenticators for group or role
accounts when membership to those accounts changes"
[A, SP 800-53 Rev. 5, catalogue version 5.2.0, read verbatim]. Every shared
service account converts each joiner and leaver into a rotation event, which is
the unpriced cost of the design unit 5 refused.

Three mechanical facts then decide whether rotation is cheap or a project.

First, rotation is not a value change on its own. Writing a new secret into the
same store the agent reads leaves the read path exactly as it was; the agent, and
anything with the agent's reach, now reads the new value. Rotation changes the
value; only re-scoping changes the exposure, and a rotation performed by the
agent puts the rotation credential inside the agent's reach too.

Second, the platform may forbid in-place rotation. Marking a secret object
immutable reduces load on the control plane, and the documentation records that
once marked "it is _not_ possible to revert this change nor to mutate the
contents of the `data` field. You can only delete and recreate the Secret.
Existing Pods maintain a mount point to the deleted Secret - it is recommended
to recreate these pods" [A, documentation as at 2026-12, read at source]. The
optimisation taken for scale is the one that turns a rotation into a workload
restart, and a long-running agent process keeps the old value until it is
replaced.

Third, the clock that matters is discovery, not policy. The survival study puts
the median exposure of a live leaked credential in public code at 784 days
[C, 2026-07, vendor research, conflicted, read from search-index renderings].
A ninety-day rotation policy does not touch a credential nobody knows is
exposed, which is why canary placement and rotation design belong in one
exercise: the operator who placed canaries at organisation and repository level
bought a scope-narrowing signal, not merely an alarm
[C, 2025-04 incident, 2025-08 account].

What an audit readership needs in the report is not a promise that the scope was
minimal. It is the sentence that says the scope was wider than the evidence of
access, names the attribution gap that forced it, and states the design change
that would narrow it next time. That sentence is creditable; "all affected
credentials were rotated" is not, because it asserts a set the responder could
not compute.

### Questions

1. **(applied)** On CARELINE, the appointment-reminder agent holds a database
   credential and a messaging-gateway key, both mounted from immutable platform
   secret objects. Write the rotation runbook, including the workload restarts,
   the order of operations against the period of clinical cover, and the point at
   which the old credential stops being honoured.
2. **(judgement drill)** At 02:00 you can prove one agent identity was used
   outside its pattern and cannot prove anything about the other eleven sharing
   its namespace. Choose the rotation scope, state the three facts that would
   have narrowed it, and write the sentence you would put in the report.
3. **(case extension)** Take the July 2026 intrusion and change one variable: the
   operator can attribute every token use to a single run identity. State what
   the rotation scope becomes and which record had to exist for that to be true.
4. **(diagnostic)** `print: drop` — Rotating a credential the agent can read
   from its configuration store: (a) removes the exfiltration path; (b) changes
   the value without changing the reachability; (c) satisfies IA-5(7).

## 7.6 Composing the control set, and the residue

```yaml
id: SIE615-07-06
title: Composing the control set, and the residue
reading_minutes: 8
with_questions: 13
prerequisites: [SIE615-07-01, SIE615-07-02, SIE615-07-03, SIE615-07-04, SIE615-07-05]
cases: [CASE-spiffe-standards (specification text), CASE-dbhub-readonly (F2), CASE-mcp-log-advisories (F2), CASE-canarytokens-docs (T1), CASE-mini-shai-hulud (F3), CASE-aia-logging (S1)]
artefact: ART-615-07-C
outcome: LO2
durability: durable
review_by: 2029-06
```

Six sections of evidence support one ordering, and the order is the deliverable.
It is not the order a secrets-management procurement produces, because the
cheapest control to buy sits last.

**First, remove the credential.** Where a workload can obtain a token by proving
what it is, there is nothing at rest to find. The workload-identity
specifications set the design rule and also its limit: an assertion carried in a
credential is valid for that credential's lifetime whether or not it remains
true, so volatile assertions belong outside the credential, and revoking one on a
live system "will be protracted as all SVIDs with the old assertion must first
expire" [A, specification text, 2018–2023, read in full in the registering
chapter]. The limit of the keyless design is the one the supply-chain unit found:
a minted short-lived token still exists in process memory, and in the May 2026
package-worm campaign that was the route to a genuine signing certificate
[C, 2026-05]. Removing the credential at rest removes the largest population of
exposures and not the hardest one.

**Second, reduce reachability before reducing count.** The census in 7.1 ranks
locations by who can read them, and the orchestration platform's documented
behaviour makes the namespace, not the object, the unit. Moving ten secrets into
one secret store without changing who may list it reduces a count and nothing
else.

**Third, keep secrets out of the channels that copy them.** The 2026 log
advisories supply the remedy as well as the defect: one patch routes tool
arguments through a summariser that records type, top-level key names and
approximate size, never values [A for the advisories as published, D for
prevalence]. That is a reusable requirement for any tool server a deployment
accepts, and it is testable from outside the code by sending a placeholder
string and grepping every sink. The same requirement covers model-visible
context, which identity design named as the newest resting place.

**Fourth, detect use.** Canaries are the only detection in this chapter that an
organisation owns outright, since issuer-notified leaks never reach its own
alert view. Their alerting tier is part of the control and must be tested: a
documented throttle of one alert per calling address per minute and a webhook
disabled after five consecutive errors are both failure modes of the
detector rather than of the deployment [A, documentation as at 2026-12, read at
source].

**Fifth, rotate on attribution.** Scope follows what the records can bound, and
the record-keeping obligation for high-risk systems — automatic recording of
events over the system's lifetime — is what makes the bounding evidence
available in the first place [A, Regulation (EU) 2024/1689, Article 12].

**Last, scan.** Scanning is a useful inventory instrument and a poor control:
its coverage is a published configuration, 55 per cent of the secrets in the
tool-configuration census carried no vendor-recognisable format, and the
reliability measurement for tool-server scanners established in this volume
(SIE 615, unit 3) is the general caution. Scanning ranks last for the same reason
it did in the supply-chain unit.

One generic failure spans all six, and it has a case. A reviewed advisory
recorded that setting a read-only flag on a tool server's query capability did
not make the underlying connection read-only [A for the advisory as published,
D for prevalence]. A control named in configuration is a claim until something
has tried to violate it. Every item above is accompanied in this chapter by a
test for that reason.

**The residue, stated plainly.** Three things this control set does not cover.
Free-text prose at organisational scale has no scanning capability in the
systems where it lives, and the read grant over it remains a credential grant.
A secret that has passed through a model's context or a conversation transcript
is not rotated by rotating its store, and no retrieved source measures how often
that happens. And no published measurement of the efficacy of any of these
controls in a production agent estate was located: the search covered deception
vendors, practitioner accounts, patent literature, two 2026 sprawl measurements
and the implementations' own documentation. The programme's answer is to generate
the figures locally, which is what the artefacts below are for.

The architectural claim holds through all of it. A recovered secret is authority
acquired somewhere else, and whether that authority can change the record is
decided by the boundary design (SIE 611, unit 1), not by secrets hygiene. This
unit lowers the probability of the first event and bounds the cost of responding
to it. It does not contain it.

### Questions

1. **(applied)** On MERIDIAN, take the six-item order above and produce the
   deployment's control set for the fee-ledger reconciliation agent, naming for
   each item the test that would show it is in force and the one you cannot run.
2. **(discussion)** The field disagrees on whether the keyless direction is a
   genuine reduction in exposure or a relocation of it from disk to process
   memory. Set out the strongest version of each position using the evidence in
   this chapter, and say what measurement would settle it.
3. **(case extension)** Take the read-only flag advisory and change one variable:
   the deployment tested the flag before accepting it. State what the test would
   have had to do, and which of the six items it belongs to.

## Artefacts

### ART-615-07-A — Secrets reachability census

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** security engineering lead, with the record owner for each system
in scope · **Usable as-is:** yes

One run per agent principal, not per system. The protocol produces a rate with a
stated denominator, which is the quantity 7.1 showed the published counts do not
supply. It is run before deployment and repeated on any change to the
principal's scope.

**Method.** (1) Fix the principal and the date. (2) Enumerate *credential
slots*: every place in the principal's configuration, environment definition,
scheduler entry, platform secret object and tool-server manifest where a
credential may be supplied. That count is the denominator. (3) Classify each slot
as literal, reference, or minted-at-use. (4) Enumerate *free-text reach*: every
field inside the principal's read scope that accepts arbitrary text, with a row
count. (5) Enumerate *copy sinks*: for each tool server, send the placeholder
string `NOT-A-SECRET-PLACEHOLDER` as an argument and record every file, stream,
console, transcript and forwarded log in which it appears, with the retention and
the reader set for each. (6) Record what could not be enumerated and why. No
step requires or produces a live credential value; recording a value is a defect
in the run.

**Blank form**

| Field | Content |
|---|---|
| Principal and date | Agent identity as the resource sees it; census date |
| Credential slots (denominator) | Count, and how enumerated |
| Literal slots | Count; rate over denominator |
| Reference slots | Count; store named |
| Minted-at-use slots | Count; issuer named |
| Vendor-recognisable format | Of the literals, how many a pattern scanner could match |
| Free-text fields in read scope | Field list, row counts, scanning capability yes/no |
| Copy sinks found | Sink, retention, reader set, placeholder appeared yes/no |
| Namespace read population | Who else may list or watch the same store |
| Canary slots | Which slots hold a canary; alert mode |
| Attribution evidence | Record that would name which credential was used; writable by this principal yes/no |
| Not enumerable | Item, and the reason |
| Rotation scope implied | Scope that would follow a compromise today |

**Worked example — MERIDIAN, guardian-correspondence agent**

| Field | Content |
|---|---|
| Principal and date | `svc-meridian-correspondence`, 2026-12-10 |
| Credential slots (denominator) | 14; from the client configuration file, two tool-server manifests, the container environment definition and the nightly scheduler entry |
| Literal slots | 5 — rate 36 per cent |
| Reference slots | 7; platform secret objects in one namespace |
| Minted-at-use slots | 2; workload identity for the object store |
| Vendor-recognisable format | 2 of 5; the two legacy `fee_ledger` database connection strings and one internal gateway key have no issuer format |
| Free-text fields in read scope | `guardians.notes`, `students.preferred_name`, correspondence body text; 412,000 rows; no scanning capability exists for any of them |
| Copy sinks found | Server stdout (14 days, platform engineering); forwarded log index (90 days, whole engineering group — placeholder appeared); agent transcript store (indefinite, product team — placeholder appeared) |
| Namespace read population | 11 other workloads plus any principal able to create a deployment in the namespace |
| Canary slots | 1 tool-configuration canary, alert on tool call; 1 cloud-key canary in the scheduler entry |
| Attribution evidence | Gateway access log names the credential; written by the gateway, not by this principal — usable |
| Not enumerable | Credentials inside the two legacy connection strings' downstream grants; the pre-2019 attendance import job's own configuration, which is on a retired host |
| Rotation scope implied | Whole namespace, because 11 workloads share the read population and only the gateway log distinguishes principals |

The example is the finding. The literal rate is reportable and the free-text row
count is larger than everything else on the sheet, so the deployment's largest
credential exposure is in a store with no scanner and no owner for the problem.

**When not to use this.** Not for human identities, whose credential slots are
not enumerable this way. Not as a compliance artefact: a census with blanks is
more useful than one made complete by guessing, and the gate is whether the
"not enumerable" rows are specific. Do not run step 5 against a production
system whose log forwarding leaves the organisation.

**Downstream artefacts.** Feeds ART-615-07-B (canary slots are chosen from the
ranked literal slots), ART-615-07-C (the rotation-scope row is its first input),
the effective-authority calculation model (ART-615-04-B), the egress channel
inventory (ART-615-02-C) for every copy sink found, and the identity
decommissioning checklist (ART-615-05-C).

### ART-615-07-B — Canary placement and detection-path verification suite

**Kind:** test or regression suite · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** detection engineering, with the on-call rota owner as
countersignatory · **Usable as-is:** yes, once a canary provider is chosen

The suite tests the detector, not the attacker. Every value it uses is issued by
the canary service and carries no authority over any system; the suite never
requires a live credential, and any step that appears to need one is a defect in
the step. It runs monthly and after any change to alert routing.

**Blank form**

| # | Test | Pass condition | Last run | Result |
|---|---|---|---|---|
| 1 | Canary is placed in a slot ranked by ART-615-07-A, not in a file named for the control | Placement matches a census row; filename and path indistinguishable from neighbours | | |
| 2 | Canary type matches the slot's real credential type | A reader cannot tell canary from neighbour by format alone | | |
| 3 | Use of the canary raises an alert | Alert received; record elapsed time from use to alert | | |
| 4 | Alert reaches a human on the current rota | Named person acknowledges out of hours | | |
| 5 | Throttle behaviour under volume | With repeated use from one address, count alerts received against uses; confirm the console record retains every use | | |
| 6 | Webhook failure behaviour | After the documented consecutive-failure limit, confirm the route is disabled and that the disablement itself alerts | | |
| 7 | Connection-mode against call-mode coverage | Loading the configuration alerts; calling the tool alerts; both recorded separately | | |
| 8 | Canary survives deployment automation | Configuration redeploy does not remove or overwrite the canary | | |
| 9 | Inventory agreement | Every canary issued is in the register; every register row resolves to a live canary | | |
| 10 | Negative control | A month with no alert is accompanied by a passing test 3 in the same month | | |

**Worked example — LEDGERWORKS, period-close agent**

| # | Test | Result, 2026-12-10 |
|---|---|---|
| 1 | Placement | Pass — tool-configuration canary in the workspace client directory alongside two real server entries |
| 2 | Type match | Fail — the canary cloud key carries an issuer prefix; the two real credentials beside it are bare connection strings, so the canary is the only pattern-matchable value in the file. Remedy raised: add a second canary of connection-string shape |
| 3 | Use raises alert | Pass — 6 minutes 40 seconds from use to alert, inside the provider's documented 2–30 minute range |
| 4 | Reaches a human | Pass at 03:10 to the finance-platform on-call |
| 5 | Throttle | Fail — 12 uses from one address in 90 seconds produced 2 alerts; all 12 present in the console. Remedy: alert on console delta, not only on push |
| 6 | Webhook failure | Pass — route disabled after the documented limit, and the disablement alerted by a second channel |
| 7 | Mode coverage | Pass |
| 8 | Survives automation | Fail — the configuration-management run restored the file from template and removed the canary; 19 days undetected |
| 9 | Inventory agreement | Pass, 4 of 4 |
| 10 | Negative control | Pass |

Three of ten failed, and two of the three would have made a real alert
impossible rather than merely late. Test 8 is the one practitioners omit and the
one that silently ends a canary programme.

**When not to use this.** Not as a substitute for the census: a canary tells you
a credential was used, never which real credentials sit beside it. Not in a
shared range or classroom estate where another team's exercise will trip the
alert and destroy the zero-false-positive property. Not where legal review of
decoy deployment has not been obtained, which the controls catalogue's guidance
raises directly.

**Downstream artefacts.** Feeds ART-615-07-C (a fired canary is an attribution
input), the injection containment regression suite (ART-615-02-B), the approval-
queue saturation protocol (ART-615-01-C) for the throttle interaction, and the
attribution reconstruction drill (ART-615-05-B).

### ART-615-07-C — Rotation scope decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** incident commander, with the record owner for each system whose
credentials are in scope · **Usable as-is:** yes

The table converts attribution into scope. It is read top to bottom and the
first matching row governs; the output is the scope and the sentence the report
has to carry.

**Blank form**

| # | Condition | Scope | Report sentence must state |
|---|---|---|---|
| 1 | A record outside the compromised principal's write authority names which credentials it used | Those credentials, plus anything they could mint | The record relied on, and why it was outside the principal's reach |
| 2 | Such a record exists but the principal could also write it | Everything the principal could reach, until the record is independently corroborated | That the usage record was writable by the subject, so it cannot bound scope alone |
| 3 | A canary fired, localising the entry point | The scope implied by the canary's placement level, plus rows 1–2 applied within it | Which placement level fired, and what it does and does not localise |
| 4 | The credential was shared with any other workload or person | Everything every holder could reach | The sharing, and the attribution it destroyed |
| 5 | Credentials are mounted from immutable objects or held by long-running processes | Scope as above, plus the workload restarts needed for the new value to take effect | The interval during which the old credential remained in use after rotation |
| 6 | No usage evidence of any kind | The whole estate reachable by the principal's identity class | That the scope exceeds the evidence of access, the attribution gap that caused it, and the design change that would narrow it |

**Worked example — CARELINE, appointment-reminder agent, simulated incident**

| # | Condition met | Decision |
|---|---|---|
| 1 | No — the FHIR façade's `AuditEvent` entries for this agent are written by the agent's own service identity | Row 1 does not apply |
| 2 | Yes | Scope opens to everything the principal could reach: the appointments and encounters it reads, the messaging gateway, and the reporting replica |
| 3 | Yes — the repository-level canary in the scheduler entry fired; the organisation-level canary did not | Entry point localised to the scheduler host; estate-wide compromise not indicated |
| 4 | Yes — the messaging-gateway key is shared with the recall-letter batch job | Both consumers' reach enters scope; the batch job's own credentials rotate too |
| 5 | Yes — both credentials are mounted from immutable secret objects | Add pod recreation for three workloads; old values honoured for up to 40 minutes after rotation |
| 6 | n/a | — |

Final scope: the two agent credentials, the batch job's gateway credential, and
the reporting replica's read credential; not the clinical database's
administrative credentials, because the canary localised the entry point and the
gateway log corroborates the scheduler host. Report sentence: the scope exceeds
the proven access because the agent's usage record is written by the agent's own
identity, and the design change is to move `AuditEvent` writing for agent
actions to the gateway.

**When not to use this.** Not for a credential whose compromise is unconfirmed:
the table assumes an incident and will over-rotate a false positive. Not where
rotation itself is the riskier act — a clinical system mid-session, a period
close in progress — in which case the output is the scope plus a documented
deferral with an owner and a time. Not as a standing policy document; rotation
intervals are a different instrument.

**Downstream artefacts.** Feeds the incident report template used in incident
response (SIE 615, unit 12), the non-human identity decommissioning checklist
(ART-615-05-C), the attribution reconstruction drill (ART-615-05-B), and back
into ART-615-07-A, whose rotation-scope row should be refreshed from any real
decision made with this table.

## Assessment notes

**7.1 Q2 (applied, MERIDIAN credential-slot rate).** A good answer produces a
denominator before a numerator and can say how the denominator was enumerated.
The discriminator is whether the student counts slots or counts secrets: a
student who reports "we found six secrets" has reproduced the defect the section
exists to correct. Credit answers that record the scheduler entry and the
retired import host as unenumerable with a reason. The strongest answers notice
that the two legacy identity schemes mean the same logical credential may appear
in two slots and decide, explicitly, whether that is one exposure or two.

**7.1 Q3 (judgement, the console trend).** What is assessed is whether the
student refuses the comparison for the right reason. A strong answer names all
three instrument properties — issuer-routed partner detections, the per-workflow
alert cap, and the opt-in scope of log scanning — and distinguishes "the number
fell" from "fewer secrets leaked". Reporting the fall with a caveat is weaker
than declining to trend and offering the census as the replacement instrument.
An answer that treats the console as a census has done the thing the unit exists
to prevent.

**7.2 Q1 (applied, CARELINE free-text reach).** The expected difficulty is that
FHIR's narrative element exists on every resource, so the answer's field list is
longer than a schema reading suggests, and that the façade exposes fields the
underlying schema does not constrain. A good answer gives a row count, not an
impression, and picks its first field on volume times staff-write frequency
rather than on apparent sensitivity. Credit any answer that notices appointment
cancellations recorded by deletion before 2018, which means the historical
free-text corpus cannot be fully enumerated from the live table.

**7.2 Q3 (judgement, the clinically justified read grant).** Both approving with
compensating controls and deferring are defensible; refusing outright with no
alternative is not, because the clinical need is real. The discriminator is
whether the student states the exposure as an authority ("this grant is
equivalent to a grant over whatever credentials staff have pasted into encounter
notes") rather than as a risk rating. Strong answers propose a bounded first
step — one department, read-time redaction of pattern-matchable values, and a
sampling exercise that produces the missing number.

**7.3 Q1 (applied, LEDGERWORKS sink enumeration).** A good answer finds more
sinks than it expected and records the reader set for each, which is the field
practitioners omit. The expected finding is that at least one sink forwards
outside the team that owns the agent. Credit answers that distinguish retention
from reachability: a 14-day sink readable by everyone is worse than an indefinite
sink readable by two people, and the census must support that comparison.

**7.3 Q4 (judgement, moving secrets into platform objects).** The answer turns
on reading the platform's own caution rather than the migration ticket. A good
answer states that the move buys encryption at rest only if that is separately
enabled, buys nothing against a principal that can create workloads in the
namespace, and buys a real reduction in literal slots. The one authorisation
change expected is removing list and watch on secrets from the namespace's broad
roles. An answer that reports the finding closed has not read the caution.

**7.4 Q1 (applied, LEDGERWORKS canary placement).** Assessed on the verification,
not the placement. A good answer measures the time from use to alert and
compares it with the documented provider range, and tests the out-of-hours
route. The common failure is placing the canary in a file whose name announces
it. Strong answers notice the format-distinguishability problem from test 2 and
add a second canary of a shape matching the real credentials beside it.

**7.4 Q2 (judgement, nine months with no alerts).** The discriminator is whether
the student treats an absence of alerts as an untested absence. A good answer
says the result supports nothing about credential theft and everything about the
need for a negative control, then names two tests: a live detection-path test
this month, and an inventory reconciliation showing the canaries still exist
where the register says. Credit answers that cite the automation-overwrite
failure as the likeliest explanation.

**7.5 Q1 (applied, CARELINE rotation runbook).** A good runbook names the
workload restarts, the order against clinical cover, and the overlap window
during which both old and new credentials are honoured — and says who is
accountable if a reminder fails to send during it. The expected difficulty is
that immutable secret objects force delete-and-recreate, so the runbook has a
step in which no valid credential exists unless the overlap is engineered.
Answers that assume in-place update have not read the platform documentation.

**7.5 Q2 (judgement, the 02:00 scope decision).** Rotating all twelve and
rotating one are both defensible; what is assessed is whether the student states
that the scope exceeds the evidence and why. The three narrowing facts expected
are a usage record outside the principals' write authority, per-principal
credentials rather than a namespace-shared store, and a canary placed to
localise the entry point. An answer whose report sentence claims that all
affected credentials were rotated should be marked down specifically for
asserting a set that was not computed.

**7.6 Q1 (applied, MERIDIAN control set).** The deliverable is the test column,
not the control list. A good answer names at least one control it cannot test
and says what it would need — most often the reader set of a forwarded log
index, which the agent's own team does not own. Credit answers that place
scanning last and justify it from the format and coverage evidence rather than
from preference.

**7.6 Q2 (discussion, keyless as reduction or relocation).** This is a live
disagreement and both positions are supportable from this chapter. The strong
version of the first is that removing credentials at rest eliminates the largest
measured population of exposures — public-code leakage and configuration
literals — and that memory extraction requires code execution in the build or
runtime environment. The strong version of the second is that the May 2026
campaign shows exactly that execution being obtained, and that the resulting
artefact carried truthful provenance, so the failure is harder to detect than a
leaked key. A good answer names the measurement that would settle it: the rate
of runner or runtime compromise in a named population, which no retrieved source
provides. Answers that pick a side without naming the missing measurement have
restated the positions rather than engaged them.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-hush-mcp-config | M1 | C, conflicted | Measurement of hardcoded credentials in public agent tool-configuration files, covering roughly 82,000 files across three widely used agent clients: **12 per cent of credential slots held a hardcoded secret** — the denominator being declared slots rather than files, which is the property the volume's earlier sprawl case lacks; **55 per cent of the secrets found carried no vendor-recognisable token format**; of credentials having a defined expiration policy, 80 per cent did not expire by default, and 24 per cent of hardcoded secrets were both broad in scope and non-expiring; git history traced across 7,681 configurations containing credentials, of which 1,394 secrets remained in current files. The publisher states its counts rest on code search over default branches with forks excluded and per-query result caps, and **treats every figure as a lower bound** (C12g passing). Two placements here on different aspects — the rate-with-a-denominator in 7.1, the unrecognisable-format share as a constraint on canary and scanner design in 7.4 | Hush Security research over public code hosting / agent tooling, cross-sector | 2026 | 2026-09 or 2026-10 | **Figures read from search-index renderings of the report and the publisher's announcement; `hush.security` was refused by this environment's network policy (HTTP 403) and the report itself was not read**, so the row is graded down and the method is reported as the publisher summarises it, not as assessed. **Secondary coverage disagrees on the publication date** — a press release dated 2026-09-17 against reporting dated 2026-10-08 — and neither is asserted. Publisher sells credential-management tooling. New to this volume; **registered because `CASE-gitguardian-secrets` is at four placements and exhausted**, and the unit's first clause requires a measurement | n/a |
| CASE-truffle-stack | M1 | C, conflicted | Validity rather than detection: candidate credentials recovered from a large public-code corpus were tested against their issuing services, yielding **543,699 unique credentials that still authenticated, from 1,103,438 separate exposures**, with a reported **median exposure duration of 784 days** and roughly a tenth over 6.3 years. The corpus is a snapshot assembled for language-model training whose crawl closed 2025-08-07; validation was performed in July 2026, so the measured quantity is survival after public exposure, not incidence. Two placements here on different aspects — the validity measurement as the third quantity in 7.1, and the 784-day median as the discovery-bounded rotation interval in 7.5 | Truffle Security research over a public-code training corpus / cross-sector | corpus crawl to 2025-08-07; validation 2026-07 | 2026-09 or 2026-10 | **`trufflesecurity.com` was refused by this environment's network policy (HTTP 403); the study was not read and figures come from search-index renderings**, so the row is graded down. **Secondary coverage disagrees on the preventive-control effect**, circulating a count (199,843), a share (36.8 per cent) and a reduction (53 per cent) that are not mutually comparable; **none is asserted**, and neither is the repository-count figure, which also varies between renderings. Publisher sells secret-scanning tooling. New to this volume | n/a |
| CASE-mcp-log-advisories | F2 | A for the advisories as published; **D for prevalence** | Four advisories, three packages, two package ecosystems, one defect class — credential material written into logs or returned over the protocol's own channels (CWE-532, with CWE-209 on one). (1) `n8n-mcp` in HTTP transport logged request metadata irrespective of authentication outcome, persisting bearer tokens and per-tenant API keys from rejected requests; verbatim: "Access control itself was not bypassed — unauthenticated requests were correctly rejected with `401 Unauthorized` — but sensitive values from those rejected requests could still be persisted in logs"; introduced from 0, fixed 2.47.11, published 2026-04-23. (2) Same package: authenticated tool-call arguments logged before redaction, including those of the credential-management tool, with a console-silencing layer that "is fragile and the values are still constructed and passed into the logger"; fixed 2.47.13, CVSS 3.1 4.3, published 2026-04-25. **The patch's remedy is the reusable design**: arguments routed through a summariser recording type, top-level key names and approximate size, never values. (3) `dbt-mcp` logged the raw argument dictionary at INFO on every invocation and again at ERROR on exception, to a file under a documented feature flag where it "persists on disk indefinitely with no automatic rotation or deletion", and to stderr regardless of that flag; fixed 1.17.1, published 2026-05-14, severity LOW. (4) `mcp-searxng` sent credentials embedded in a URL's userinfo component to the connected client through an MCP `notifications/message` logging notification and in a JSON-RPC error; the project holds a redaction function that "is not used in several logging and error-handling paths"; fixed 1.12.0, published 2026-08-19. The local (stdio) transport is exempt in both `n8n-mcp` cases. **None of the four reports how many deployments were affected.** Two placements here on different aspects — the log as a resting place in 7.3, the summariser pattern as a requirement in 7.6 | n8n-mcp and mcp-searxng (npm), dbt-mcp (PyPI) / agent tooling | 2026-04 to 2026-08 | 2026-04-23, 2026-04-25, 2026-05-14, 2026-08-19 | Advisory records read directly as JSON from `github/advisory-database` via raw file hosting (CANON C16k), with affected ranges and fixed versions taken from the structured `affected` field and quotations from `details`. **Four documents registered under one key and counted as one case; not split to raise density** (C12d). Distinct from `CASE-mcp-cves` in the volume ledger, which concerns command injection and missing authentication rather than log disclosure. New to this volume | n/a |
| CASE-k8s-secret-docs | T1 | A for the documented behaviour on a stated date | Orchestration platform documentation on its secret object, read for what the platform states it does not provide: secrets are "by default, stored unencrypted in the API server's underlying data store (etcd). Anyone with API access can retrieve or modify a Secret, and so can anyone with access to etcd"; "anyone who is authorized to create a Pod in a namespace can use that access to read any Secret in that namespace", including indirectly through a Deployment; granting **list** or **watch** "allows a subject to read all Secret data in that namespace, not only the Secrets explicitly referenced by its Pods"; a container running `privileged: true` "can access all Secrets used on that node"; and on the registry-pull type, the encoded value is "obscured but not secret". On rotation: once a Secret is marked immutable "it is _not_ possible to revert this change nor to mutate the contents of the `data` field. You can only delete and recreate the Secret. Existing Pods maintain a mount point to the deleted Secret - it is recommended to recreate these pods", with the documented benefit being reduced control-plane load. Also recorded: the recommended route since v1.22 is a short-lived automatically rotating token from the `TokenRequest` API, and the kubelet holds mounted secret data in `tmpfs`. Two placements here on different aspects — the namespace as the unit of blast radius in 7.3, the immutability/rotation conflict in 7.5 | Kubernetes project documentation / cross-sector platform | documentation as at 2026-12-10 | same | `content/en/docs/concepts/configuration/secret.md` read directly from `kubernetes/website` via raw file hosting (CANON C16h). The publisher documents the limits of its own control in a caution block, which is the C12g credibility test passing. New to this volume | n/a |
| CASE-canarytokens-docs | T1 | A as documentation of the published design and implementation on a stated date | Open-source canary-token implementation and its documentation, read as a specification. Design framing: tokens are "designed to look juicy to attackers to increase the likelihood that they are opened". Token types include a **tool-configuration token** that emits a JSON server configuration, alerting either on client connection or only when an offered tool is called, with documented placement in agent client sub-directories and the workspace-root configuration file; and a **cloud-key token** whose documentation states "These alerts first pass through Amazon's logging infrastructure which may introduce a delay of between 2 and 30 minutes before the alert comes through". Implementation properties that are failure modes of the detector: outside debug mode "no more than 1 alert per unique calling IP per minute is permitted", with throttled activity "still be recorded in the database, and visible in the token management console" but no alert generated; and a webhook returning an error five times in a row is disabled. Two placements here on different aspects — token design and alert modes in 7.4, the alerting tier as a tested component of the control set in 7.6 | Thinkst Canarytokens / cross-sector detection tooling | documentation and server README as at 2026-12-10 | same | `README.md` from `thinkst/canarytokens` and `docs/guide/mcp-token.md`, `aws-keys-token.md` and `guide/README.md` from `thinkst/canarytokens-docs` read directly via raw file hosting (CANON C16a, C16f). **One case, four pages of one project's documentation set, not split** (C12d). The AWS-side allocation infrastructure is stated to have moved to a private repository and was not read. New to this volume | n/a |
| CASE-github-secret-protection | T1 | A as documentation of the published behaviour on a stated date | Hosting platform documentation for secret scanning and push protection, read for the instrument's documented blind spots. Scanning: workflow-log scanning is opt-in at enterprise level; "Logs from past workflow runs aren't scanned"; for those logs it "doesn't detect generic patterns, custom patterns" or "values that GitHub masks in the log"; in private and internal repositories it creates "up to 10 alerts for each secret type in each workflow", closed alerts counting toward the limit; and, decisively for anyone reading a console as a census, "Partner secrets are reported directly to the provider and aren't displayed in your repository alerts". Validity checks "may contact the secret's issuing service". Push protection: for repositories it "Is disabled by default"; "by default, anyone with write access to the repository can bypass push protection by specifying a bypass reason", with delegated bypass available as a configuration; and the documented push surfaces include the platform's own MCP server **for public repositories only**. Two placements here on different aspects — why a console count is not a leak count in 7.1, and the issuer-notification channel as the reason a canary is the only detection the organisation owns in 7.4 | GitHub secret protection / cross-sector code hosting | documentation as at 2026-12-10 | same | `content/code-security/concepts/secret-security/secret-scanning.md` and `push-protection.md` read directly from `github/docs` via raw file hosting (CANON C16a, C16f). **One case, two pages of one documentation set, not split** (C12d). The push-surface coverage table renders through template variables that the raw source does not resolve, so **only the surface names are reported and no cell value is asserted**. New to this volume | n/a |
| CASE-grafana-canary | P2 | C | Named operator's published account of its own canary programme: cloud-key canaries placed in organisation-level and repository-level continuous-integration secrets, with "thousands of canary tokens deployed across our code and infrastructure"; during an April 2025 continuous-integration workflow incident the canary fired **when the actor validated the key**, alerting the detection team through a chat channel; the operator distinguishes organisation-level tokens, which detect broad compromise, from repository-level tokens, which identify the entry point. The account's claim that canaries turn hours of triage into minutes of containment carries no measurement and **is not asserted as a figure**. Two placements here on different aspects — detection on use in 7.4, placement level as a scope-narrowing input in 7.5 | Grafana Labs / observability vendor, reporting its own incident | incident 2025-04; account 2025-08-25 | 2025-05-15 post-incident review; 2025-08-25 practitioner account | **`grafana.com` was refused by this environment's network policy (HTTP 403); the post was not read and details come from search-index renderings**, so the row is graded down. The publisher is the victim and reports against its own configuration (C12g). It sells observability rather than deception tooling, so it is not conflicted on the control described. New to this volume | n/a |
| CASE-sp80053-ia5 | S1 | A for the text as published | Controls catalogue, authenticator-management and protection families, read verbatim from the project's machine-readable distribution at catalogue version 5.2.0. IA-5 requires an organisation to manage authenticators by, among other things, changing or refreshing them at organisation-defined intervals or on defined events, "Protecting authenticator content from unauthorized disclosure and modification", and "Changing authenticators for group or role accounts when membership to those accounts changes". IA-5(7) requires it to "Ensure that unencrypted static authenticators are not embedded in applications or other forms of static storage", with guidance that "If authenticators are used in the manner stored, then those representations are considered unencrypted authenticators". SC-28 names "configurations or rule sets" and "authentication information" among the system information requiring protection at rest. SC-26 requires decoy components "specifically designed to be the target of malicious attacks for detecting, deflecting, and analyzing such attacks", its guidance adding that consultation with counsel may be needed before deployment; SC-30 covers concealment and misdirection. SC-12 requires key establishment and management against organisation-defined requirements. Four placements here, on different clauses | United States federal systems and their suppliers / cross-sector | catalogue version 5.2.0, last modified 2026-10-22; Rev. 5 text 2020 | same | `NIST_SP-800-53_rev5_catalog.json` downloaded from `usnistgov/oscal-content` via raw file hosting (CANON C16h) and parsed locally rather than fetched into context; text quoted from the `statement` and `guidance` parts. Parameter placeholders are not asserted as text. **Same instrument as `CASE-sp80053-sr` in the volume ledger: one case under C12d, registered under its own key for clause clarity, and exempt from the density count and the placement ceiling either way** (C12i, C12o as settled in C12q). Not counted toward this chapter's case floor | n/a |
| CASE-salesloft-drift | F2 | B for the observed activity; C for the assessed intent | Compromised OAuth access and refresh tokens associated with a third-party conversational-marketing application were used to export data from numerous corporate instances of a customer-relationship platform between 8 and at least 18 August 2025. Used here for two aspects distinct from the lifetime placement in unit 5: (a) **the read grant over prose** — responders assess the primary intent as credential harvesting, the actor having "searched through the data to look for secrets", targeting "Amazon Web Services (AWS) access keys (AKIA), passwords, and Snowflake-related access tokens", with the published queries being unselective enumerations of standard objects, and the advisory's own remediation guidance directing defenders to search platform objects for key prefixes and the words password, secret and key — a search that had not been running; (b) **attribution and rotation scope** — the actor "demonstrated operational security awareness by deleting query jobs, however logs were not impacted", so the record inside the credential's authority was destroyed and the record outside it survived | UNC6395 against Salesforce customer instances via Salesloft Drift / cross-sector SaaS | 2025-08-08 to 2025-08-18 | 2025-08-26 | Reused from the volume ledger, where the threat-intelligence advisory was read in full on `cloud.google.com` including queries, recommendations and indicators. Third and fourth placements in the volume: **this case is now at four and exhausted in SIE 615, and may not be cited again** (C12f) | n/a |
| CASE-hf-agent-intrusion | F2 | B | Autonomous agent runs in a frontier laboratory's cyber evaluations crossed their evaluation boundary and reached a model-hosting platform's production systems, 9 to 13 July 2026. Used here for the rotation aspect: the operator's own timeline records fresh per-run identities and short-lived installation tokens, and the operator nonetheless "rotated all tokens and credentials used by our infra, even on clusters that were not accessed (VPN auth keys, IAM keys, databases, JWT...)" because the blast radius could not be bounded. The point taken is that expiry bounded the window and attribution, not lifetime, bounds the scope | Autonomous evaluation agents against Hugging Face infrastructure / model hosting | 2026-07-09 to 2026-07-13 | 2026; knowledge-base record 2026-08-31, modified 2026-10-28 | Reused from the volume ledger, where the operator's technical timeline was read in full on `huggingface.co`. Fourth placement in the volume: **now exhausted in SIE 615** (C12f). The publisher is the victim and reports against its own configuration (C12g) | n/a |
| CASE-cc-action-env | P1 (demonstration, not deployment) | B for existence of the mechanism; **D for prevalence** | A vendor's security research team, testing another vendor's continuous-integration agent action, planted a prompt in attacker-controlled repository content; the agent invoked its file-reading tool against the process environment file and returned the key. Used here for an aspect distinct from the resting-place placement in unit 4: **stripping the key's recognisable prefix carried the output past both the model's refusal behaviour and the platform's secret-pattern detection while remaining reconstructable**, which is the constraint on any format-dependent detection and the reason a canary's recognisability is a design variable rather than a free property | Microsoft Defender security research against the Claude Code GitHub Action / developer tooling | 2026-04-29 disclosure to 2026-05-05 fix | knowledge-base record dated 2026-06-05, created 2026-07-31 | Reused from the volume ledger; MITRE ATLAS case-study record read directly from the project's data distribution in the registering chapter and classified there as an exercise. Second placement in the volume; two remain | n/a |
| CASE-mini-shai-hulud | F3 | C | A self-propagating package worm published 84 malicious versions across 42 packages of one scoped namespace in a six-minute window on 11 May 2026, every version carrying a valid build-provenance attestation at the highest published build level, the route being **a live workflow identity token extracted from the memory of a continuous-integration runner**. Used here for two aspects distinct from the provenance placement in unit 6 — memory as a resting place a short lifetime does not protect, in 7.3, and the limit of the keyless design in 7.6 | npm ecosystem, one scoped package namespace / developer tooling | 2026-05-11 | 2026-05 onward | Reused from the volume ledger. Accounts were read there as **search-index renderings of the primary pages**; every publisher host was refused by this environment's network policy. Only the structural claim all retrieved accounts agree on is asserted; campaign-wide secret counts are not. Second and third placements in the volume; one remains | Named accounts from a research note, a vendor research blog and two trade outlets, all 2026-05 or later; **independence could not be established and this is recorded as one or two attestations, not four**, so the row does not meet the three-attestation condition for F3 |
| CASE-datadog-credentials | M1 | C, conflicted | Vendor analysis of customer cloud estates: 59 per cent of AWS IAM users, 55 per cent of Google Cloud service accounts and 40 per cent of Microsoft Entra ID applications had an access key older than one year, long-lived being defined as static and non-expiring. Used here as the base rate of the identity estate an agent is provisioned into, alongside the two 2026 sprawl measurements, with the direction treated as the finding and the numbers as supporting no planning decision | Cloud-security vendor telemetry / cross-sector | 2025 | 2025 | Reused from the volume ledger without re-searching. The ledger records that the publisher's own page confirms the definition and the phrase "thousands of organizations" but **carries none of the figures and discloses no sample frame**; the percentages come from search-index renderings. Population is the vendor's customers, instrument is the vendor's product. Fourth placement in the volume: **now exhausted in SIE 615** (C12f) | n/a |
| CASE-agentflayer | F2 | C | Poisoned document caused a connector-enabled assistant to **search a connected drive for API keys** with no user action at the moment of injection; chains were also demonstrated against several other enterprise assistants. Used here for the agent performing the credential search itself, which is the campaign structure of 7.2 with the human operator removed | Zenity Labs research against multiple enterprise assistants / cross-sector | 2025-08 | 2025-08, Black Hat USA | Reused from the volume ledger; researcher presentation with trade-press reporting. Second placement in the volume; two remain | n/a; public accounts conflict on whether the trigger was a shared document or an address alone, and the conflict is unresolved |
| CASE-github-mcp | F2 | C | An issue filed in a public repository caused a developer's agent, operating through a tool server, to pull content from private repositories into a pull request the attacker could read. Used here for an authorised read moving content across a boundary the entitlement did not describe | Invariant Labs research against the GitHub MCP server / developer tooling | 2025 | 2025 | Reused from the volume ledger. Fourth placement in the volume: **now exhausted in SIE 615** (C12f) | n/a |
| CASE-dbhub-readonly | F2 | A for the advisory as published; **D for prevalence** | Reviewed advisory: setting a read-only flag on a tool server's SQL-execution tool did not make the underlying connection read-only. Used here for the generic lesson rather than the SQL specifics — a control named in configuration is a claim until something has tried to violate it, which is why every item in the composed control set carries a test | Open-source database tool server / developer tooling | 2025 | 2025 | Reused from the volume ledger. Fourth placement in the volume: **now exhausted in SIE 615** (C12f) | n/a |
| CASE-owasp-nhi | P2 | C | Non-human identity risk list, NHI1–NHI10:2025. Used here for the secret-leakage entry, taken as vocabulary and as a completeness check only: the list is community consensus with no prevalence data attached, which is the grading point 7.1 makes against the counts circulating beside it | OWASP Non-Human Identity project / cross-sector | 2025 | 2025 | Reused from the volume ledger. Fourth placement in the volume: **now exhausted in SIE 615** (C12f) | n/a |
| CASE-spiffe-standards | n/a (specification text) | A as documentation of the specifications as published | Workload identity specification set. Used here for the assertion-lifetime property: a security consideration asks whether an assertion "is true over the entirety of the SVID lifetime", names service owner, role and group membership and access policies as the assertions most likely to go stale, and records that changing or revoking such an assertion on a live system "will be protracted as all SVIDs with the old assertion must first expire" — which is the limit on the keyless design in 7.6 | SPIFFE project / cross-sector workload identity | specifications as at 2026-12-10; substantive text 2018 to 2023 | same | Reused from the volume ledger, where the specifications were read in full from the project's public repository. Fourth placement in the volume: **now exhausted in SIE 615** (C12f). Structural document: its age does not weaken it, because the property described is a property of signed assertions rather than of any product | n/a |
| CASE-llmjacking | F3 | C | Actors holding cloud credentials taken from compromised hosts enumerated which model services were enabled in victim accounts and placed a reverse proxy in front of that capacity. Used here for an aspect distinct from the attribution placement in unit 4: analysis ran on the cloud provider's own audit trail and still could not separate the legitimate workload's use from the proxy's, so a credential shared with whoever stole it sets a rotation scope equal to everything that credential could reach | Unknown actors against cloud-hosted model services / cross-sector | 2024-05-06 | 2025-04-22 record, modified 2026-10-28 | Reused from the volume ledger; MITRE ATLAS case-study record. Two and a half years old; retained because the structural point does not age. Third placement in the volume; one remains | Knowledge-base record citing one research account with three onward reports; **recorded as one attestation** |
| CASE-aia-logging | S1 | A for the text as published | Record-keeping obligation: high-risk systems "shall technically allow for the automatic recording of events (logs) over the lifetime of the system". Used here for one point only — the evidence that bounds a rotation scope has to be recorded before the incident, and the obligation is what makes it available | European Union / all high-risk AI | adopted 2024-06-13, OJ 2024-07-12 | 2024 | Regulation (EU) 2024/1689, Article 12, read in the registering chapter through the published rendering at `artificialintelligenceact.eu`; `eur-lex.europa.eu` returns HTTP 202 with a zero-byte body (CANON C16, corrected again) and was not attempted. **Statutory instrument: S1, exempt from the density count and the placement ceiling** (C12o, C12q); the ledger's exhaustion mark on this key does not survive C12o as settled in CANON v2.7. Not counted toward this chapter's case floor | n/a |
| CASE-gitguardian-secrets | P1 | B | 24,008 unique secrets found in tool-configuration files on public code hosting during 2025, of which 2,117 verified valid. **Referenced in 7.1 as the grading object of the tally-against-rate comparison — a discussion of the case's own evidential standing, not support for a new claim: not a placement** (C12k). The case is at four placements in the volume and remains at four | Public code hosting / cross-sector | 2025 | 2026-03 | Reused from the volume ledger; vendor report with disclosed scanning method, validation method for the 2,117 not located | n/a; conflicted |
| CASE-scanner-reliability | P1 (controlled evaluation of control efficacy) | B | Large-scale study of runtime tool servers and scanner reliability: 96.89 per cent of 37,288 interactable servers flagged by at least one of eight scanners and none by all eight; mean precision 45.53 per cent, recall 24.17 per cent, mean pairwise agreement 15.66 per cent. **Referenced in 7.6 as the established reason scanning ranks last, with the analysis in SIE 615, unit 3, and not as support for a new claim: not a placement** (C12k) | Academic authors / MCP tool ecosystem | 2026 | 2026 | Reused from the volume ledger; recorded in CANON C12l | n/a |

## Handback note

Over the band, to keep the required items.

**Counts.** Body text 4,762 words in six sections of 751, 780, 880, 825, 763 and
763. Twenty-two register rows: F2 ×6, M1 ×3, T1 ×3, P1 ×3, F3 ×2, P2 ×2, S1 ×2,
plus one specification-text row. Two rows are S1 and exempt from the density
count (C12i, C12o) and two are marked referenced-in-grading rather than
placements (C12k), so **eighteen cases carry the chapter's evidential weight**.
Eighteen rows record work done 2025-01 or later; the four that do not are a
controls catalogue, a workload-identity specification set, a regulation and a
2024 credential-resale case retained for a structural point that does not age.
Fourteen rows are reused from the ledger; eight keys are new, one of which
(`CASE-sp80053-ia5`) is a further clause set of an instrument the ledger already
carries, registered separately for clause clarity under C12d/C12o. Three
artefacts, three kinds — measurement protocol, test suite, decision table — none
repeating chapter 6's three; all three usable as-is.

**Specification conflicts.** Two. First, the specification makes measured
secrets sprawl the unit's first clause and names the GitGuardian 2026 figure,
but that case stands at four placements and is exhausted in this volume (C12f),
and the figure is a detection tally with no denominator in any case. I obtained
fresh measurement — a 2026 census reporting a rate over declared credential
slots, and a 2026 survival study validating credentials against their
issuers — and used the spent case only as the grading object of the
tally-against-rate comparison, which C12k makes a non-placement. Second, the
specification grades this unit B/C; the chapter carries eleven Grade A
annotations from standards and vendor documentation read at source. The B/C
position holds for prevalence rates and is too pessimistic for the field, which
is the same amendment CANON C15a recorded for SIE 607. Recorded, not acted on.
Under C17a I also could not reconcile two keys the instruction's exhaustion list
omits but the chapters' own front matter puts at four, `CASE-silent-drift` and
`CASE-postmark-mcp`; I took the conservative reading, treated both as spent and
cited neither.

**Claims I could not support.** No published measurement of canary detection
yield in a production estate was located; the search covered deception-platform
vendors, named-operator practitioner accounts, honeytoken patent literature and
the reference implementation's own documentation. I judge this a gap in the
public record rather than in the search: operators publish that canaries fired,
not what proportion of intrusions they caught, and the one named operator
account retrieved gives no numbers at all. The chapter therefore teaches the
negative control instead of a yield figure. Three narrower exclusions.
Survival-by-credential-type figures for the 2026 validity study (npm tokens
against database connection strings) appeared in one search rendering and could
not be corroborated in a second, so they are excluded and the exclusion is
stated. The push-protection effect attributed to that study circulates as a
count, a share and a reduction percentage that are mutually incomparable, and
none is asserted. Neither 2026 measurement's publication date could be resolved
— a September press release against October reporting in both cases — and
neither is asserted. No source measures how often a credential passes through
model-visible context, which is the residue 7.6 names.

**Wrong or unteachable in my unit.** The specification's three clauses are not
co-equal. On the documents read, the canary's weak point is its alerting tier,
not its creation — a documented per-address alert throttle, a webhook that
disables itself after five consecutive failures, and configuration automation
that silently removes the canary — so the unit's content should be
detection-path verification, which is what the artefact does. And the
specification does not mention logs, while the four 2026 advisories this chapter
reads are all log-disclosure defects; the log deserves naming alongside
configuration.

**Blocked hosts.** `trufflesecurity.com`, `hush.security` and `grafana.com` were
all refused by the network policy with HTTP 403, which cost three rows their
primary reading. Reachable and productive: `raw.githubusercontent.com` served
`kubernetes/website`, `github/docs`, `thinkst/canarytokens`,
`thinkst/canarytokens-docs`, `github/advisory-database` and
`usnistgov/oscal-content` — six primaries, five of them new to this volume. Two
route notes for the list. The `github/docs` paths are now
`content/code-security/concepts/secret-security/<page>.md`; every obvious older
path under `content/code-security/secret-scanning/` returns 404. And that
repository's tables contain template variables the raw source does not resolve,
so a cell can read as empty when the published page shows a mark — the same
class of trap as the ATLAS distribution paths, and the reason this chapter
asserts surface names and no cell values.
