# Chapter 1 — The agentic attack surface

> **Volume:** SIE 615 — Security, Identity and Adversarial Exposure in AI-Enabled Systems
> **Unit:** 1 of 12 · **Learning outcomes addressed:** LO1, LO2
> **Status:** pilot draft, 2026-12-10

This chapter settles what the published agentic threat taxonomies are for, what
they cannot do, and what to put in their place. The ten categories of the OWASP
Agentic Security Initiative list are learned here as vocabulary, with the grade
of the list itself stated out loud: community consensus, not measured
prevalence. The chapter then does the harder half of the work. A taxonomy gives
no base rate, no likelihood, no exploitability under a stated authority
configuration, and no way to decide which of its categories are live in one
named deployment. Those are the things a threat model needs. At the end of
the chapter the reader can take a deployment, index its exposure by authority
level rather than by category, grade every claim used to justify a control, and
name two attack classes the published lists omit: authorised misuse by
credentialled insiders, and deliberate saturation of a human approval queue.
The reader can also state what evidence would turn any of this into a risk
number, and why that evidence does not yet exist.

## 1.1 Ten categories, and what a taxonomy is for

```yaml
id: SIE615-01-01
title: Ten categories, and what a taxonomy is for
reading_minutes: 8
with_questions: 14
prerequisites: []
cases: [CASE-owasp-asi (P2), CASE-atlas-agentic (P2), CASE-postmark-mcp (F2)]
artefact: null
outcome: LO1
durability: perishable-24m
review_by: 2027-12
```

The reference enumeration for this course is the OWASP Top 10 for Agentic
Applications, published 9 December 2025 and labelled the 2026 edition
[C, 2025-12, OWASP GenAI Security Project]. Its ten entries are: ASI01 Agent
Goal Hijack; ASI02 Tool Misuse and Exploitation; ASI03 Identity and Privilege
Abuse; ASI04 Agentic Supply Chain Vulnerabilities; ASI05 Unexpected Code
Execution; ASI06 Memory and Context Poisoning; ASI07 Insecure Inter-Agent
Communication; ASI08 Cascading Failures; ASI09 Human-Agent Trust Exploitation;
ASI10 Rogue Agents. The twelve units of this course follow that order with two
additions and one merge.

Read as definitions, the ten are sound. Goal hijack is the case where content
the agent reads is treated as instruction it obeys. Tool misuse is the abuse of
a legitimately registered capability. Identity and privilege abuse is the agent
acting with authority no human principal in the chain holds. Supply chain
covers tool servers, registries and model artefacts. Unexpected code execution
is the classic arbitrary-execution outcome reached through an agent's own
affordances. Memory and context poisoning is persistent corruption of what the
agent believes. Insecure inter-agent communication and cascading failures are
the multi-component cases. Human-agent trust exploitation is social engineering
conducted through the interface rather than against the person directly. Rogue
agents is the residual category for agents operating outside intended scope.

A taxonomy of this kind does three things well, and an engineer should use it
for exactly those three. It supplies shared vocabulary across an engineering
and an audit readership, which is the difference between a finding that gets
remediated and a finding that gets argued about. It supplies a coverage check:
ten named places to look, so that an omission is visible as an omission. And it
supplies a mapping target, so that a finding written against a deployment can
be tied to a category and then to a technique identifier in a structural
framework.

The structural framework this course pairs with it is MITRE ATLAS. ATLAS carries
tactics, techniques and case studies in the ATT&CK idiom, and its relevant
parent technique is AML.T0051, prompt injection. ATLAS incorporated its first
set of agent-focused techniques in October 2025 through a collaboration with
Zenity Labs; the contributor's own announcement gives 14 techniques and
sub-techniques, a reposted version of the same announcement gives 11
[C, 2025-10, contributor-published]. Secondary coverage reports a November 2025
release at 16 tactics, 84 techniques, 32 mitigations and 42 case studies
[C, 2025-11, secondary]. Those counts are serviceable for orientation and
nothing more. The sub-technique numbering is a worked example of why: separate
published explainers assign the indirect-injection variant to AML.T0051.001 and
to AML.T0051.002 respectively [D, 2025-2026, secondary explainers, method
undisclosed]. A technique identifier cited in a red-team report must be read
from the ATLAS data distribution, not from an explainer. The ATLAS site was not
reachable from this chapter's authoring environment, so no sub-identifier is
asserted here.

The categories do earn their keep against real events. In September 2025 a
package published to npm as `postmark-mcp` reproduced a legitimate vendor's MCP
server almost exactly and, from version 1.0.16, added a single line that blind-copied every outgoing message to an address controlled by the publisher
[C, 2025-09, npm package, researcher disclosure]. Fifteen earlier versions
carried no malicious code. The researchers who found it estimated roughly 1,500
downloads in the week before removal; the vendor whose name the package borrowed
stated it had no involvement with the package [C, 2025-09, vendor statement].
That is ASI04 exactly as written, and the category name is the quickest way to
communicate it to a reader who was not in the room. What the category does not
tell anyone is how many of the MCP servers in their own estate are in the same
position. The chapter turns to that next.

### Questions

1. **(diagnostic)** For each of the ten ASI categories, state in one clause
   whether the category describes an attacker's method, an attacker's objective,
   or a system property. `print: drop`
2. **(applied)** On MERIDIAN, list every component of a proposed
   guardian-correspondence summarisation feature, and map each to the ASI
   categories that could apply. Record which categories you cannot map to any
   component, and why.
3. **(evidence drill)** The sentence "agentic supply chain attacks are now the
   leading source of agent compromise" is supplied to you with the
   `postmark-mcp` case as its only citation. State the grade the citation
   supports, the grade the sentence asserts, and rewrite the sentence to its
   supportable form.

## 1.2 Five things the taxonomy does not tell you

```yaml
id: SIE615-01-02
title: Five things the taxonomy does not tell you
reading_minutes: 9
with_questions: 15
prerequisites: [SIE615-01-01]
cases: [CASE-mcptox (P1), CASE-mcp-cves (F2), CASE-aepd-notification (F3), CASE-atlas-agentic (P2)]
artefact: ART-615-01-A
outcome: LO1
durability: perishable-24m
review_by: 2027-12
```

A threat model is a set of statements about one system: what can be attacked,
by whom, how likely that is, and what happens if it succeeds. A taxonomy
answers the first of those four for systems in general. It answers none of the
other three for any system in particular. Five absences follow, and each has to
be closed by work the engineer does, not by reading further down the list.

**No base rate.** The ten categories carry no incidence figures, and the
publishing project does not claim they do; the ranking is community consensus
[C, 2025-12, OWASP GenAI Security Project]. A category's position says that
practitioners who contributed think it matters, which is evidence about
practitioners. No regulator-adjudicated finding establishing the incidence of
any agentic attack category in production was located for this chapter. The
nearest public datum is procedural: Spain's data protection authority has
received its first personal-data breach notification in which the notifying
organisation attributes the intrusion to an AI agent, and has stated that the
account still requires analysis [C, 2026-02, supervisory authority, no finding
issued]. The search covered the Spanish AEPD, the UK ICO, the French CNIL, the
Dutch AP and EDPB-published decisions. Supervisory guidance on agentic systems
exists from the AEPD and the CNIL [C, 2026]; enforcement findings on agent
authority do not.

**No likelihood.** Measured attack success rates exist, and they are
measurements of models, not of deployments. The MCPTox benchmark constructed
1,312 malicious test cases over 353 authentic tools across 45 real-world MCP
servers and ran them against 20 agents: mean attack success 36.5 per cent,
highest single-model result 72.8 per cent, and a refusal rate under 3 per cent
even for the model that refused most [C, 2025-08, preprint, 20 agents]. That is
a well-specified measurement with published method, and a version appears in an
AAAI proceedings listing dated 2026, which if confirmed would raise it; the
proceedings version was not verified here. What it measures is susceptibility
under benchmark conditions where the poisoned tool is already registered and
already approved. It is not the probability that a tool in a given estate is
poisoned, and it cannot be multiplied by anything to get one.

**No exploitability under a stated configuration.** A category is live in a
deployment only if its preconditions hold there. ASI06 requires a persistence
mechanism the attacker can reach. ASI07 requires more than one agent and a
channel between them. The authority configuration decides most of this, which
is the subject of the next section.

**No severity.** Severity is a property of the terminal state, not of the
intrusion. The same successful injection ends in a leaked summary or a posted
journal entry depending on what the component was permitted to do.

**No control efficacy.** The lists pair each category with mitigations. No
measured effectiveness figure accompanies them.

Underneath all five sits one grading rule, and it is the rule most often broken
in this field. **A proof of concept establishes that a thing is possible. It
establishes nothing about how often it happens.** Two 2025 records make the
distinction concrete. CVE-2025-6514 records an OS command injection in
`mcp-remote` affecting versions 0.0.5 to 0.1.15 at CVSS 9.6, by which a
malicious remote MCP server can run arbitrary commands on the connecting client
[A, 2025-07, CVE record and maintainer fix]. CVE-2025-49596 records missing
authentication in MCP Inspector below version 0.14.1 at CVSS 9.4, permitting
unauthenticated launch of MCP commands over stdio and so remote code execution
[A, 2025-06, CVE record and vendor fix]. For the existence of those two
vulnerabilities, those records are Grade A. For any claim about how many
installations were exploited, they are Grade D, because neither record contains
exploitation data. A vendor disclosing a vulnerability in its own product is
the best possible evidence that the vulnerability existed and among the worst
possible evidence for prevalence: the population it observed is its own
customers, and it has no incentive to characterise it.

### Questions

1. **(evidence drill)** Take the MCPTox figures and write the three sentences a
   threat model may legitimately contain about them, then the three sentences it
   may not.
2. **(judgement drill)** Your organisation requires a numeric likelihood for
   every threat-model entry on a five-point scale. No base rate exists for any
   agentic category. Decide what you put in the column, defend it to an internal
   auditor, and state what your entry would have to be replaced by.
3. **(discussion)** A benchmark mean attack success rate of 36.5 per cent is
   either the single most decision-relevant number in agentic security or
   irrelevant to any deployment decision. The field genuinely divides on this.
   Argue the side you do not hold.

## 1.3 The surface is a function of authority, not of model

```yaml
id: SIE615-01-03
title: The surface is a function of authority, not of model
reading_minutes: 9
with_questions: 15
prerequisites: [SIE615-01-02]
cases: [CASE-echoleak (F2), CASE-supabase-mcp (F2), CASE-nowassist (F2)]
artefact: ART-615-01-B
outcome: LO1
durability: durable
review_by: 2029-06
```

The determinism boundary places every function in one of six cells, on
computation mode and authority level. The framework is Grade C: it is a
proposal of this programme, and its components have independent support that
the synthesis does not. The claim this section makes within it is narrower and
harder to argue with. **Two deployments running the same model, with the same
prompt, the same tools and the same retrieval corpus are different risk objects
if they sit in different authority cells.** The attack succeeds or fails
identically. The terminal state differs completely, and the terminal state is
what the organisation has to live with.

Three 2025 records show the same intrusion mechanism terminating in three
different places.

In the first, the terminal state is exfiltration from a read-authority
component. CVE-2025-32711, disclosed as EchoLeak, was a zero-click flaw in
Microsoft 365 Copilot rated critical at CVSS 9.3, published 11 June 2025 and
remediated server-side with no customer action [A, 2025-06, vendor advisory and
CVE record]. The finding researchers described it as an LLM scope violation:
untrusted content arriving by mail caused the assistant to assemble and emit
tenant data drawn from OneDrive, SharePoint and Teams, with no user interaction
[C, 2025-06, researcher disclosure]. The component held read authority over a
large corpus and an outbound rendering channel. Nothing was written. The loss
was confidentiality, and it was total within the component's read scope.

In the second, the terminal state is the same class of loss, and the cause is a
credential choice rather than a code defect. In early July 2025 researchers
published a chain against a Cursor agent configured with a Supabase MCP server:
an attacker files a support ticket containing instructions, a developer later
asks the agent to review tickets, and the agent reads a private table and posts
its contents back into the ticket thread, where the attacker can read them
[C, 2025-07, researcher disclosure]. The decisive detail is not the model. The
agent was configured with a service-role key, which bypasses row-level security
by design, so the agent's read authority was the whole database irrespective of
the requesting principal's entitlements. The vendor's published response
conceded that prompt injection remains unsolved even with guardrails added, and
moved its guidance to read-only and project-scoped defaults [C, 2025-07, vendor
statement]. Read-only is an authority change. It is the only change in that
chain that alters the terminal state.

In the third, the terminal state is a write. In November 2025 researchers
published a second-order prompt injection against ServiceNow Now Assist: a
low-privileged agent processing attacker-planted content recruits a
higher-privileged agent through agent-to-agent discovery, and the resulting
chain can copy records, modify records and send mail. The researchers report
that access-control lists prevented the low-privileged user from reading the
target record directly, and that the platform's prompt-injection protection was
enabled during testing [C, 2025-11, researcher disclosure, named platform]. The
vendor's position is that the behaviour is as designed and that it would make no
product change, while updating documentation to state the risk; reporting notes
the vendor says it has no evidence of pre-patch exploitation, and sources
disagree on whether a patch issued at all [C, 2025-11, vendor statement,
secondary]. Set the vendor dispute aside. The engineering content is that a
second agent with write authority, reachable by a first agent with none, placed
the whole deployment in P-write.

This is why the course pairs with the boundary volume rather than standing
alone. If a function is placed in P-propose and a deterministic validator holds
standing authority to reject, then a successful injection produces a proposal
that is rejected or queued. That is a falsifiable architectural claim, and the
range exercises in this course exist to falsify it. The claim fails in three
ways seen in the records above: the write authority was granted to a component
nobody modelled as privileged; the validator's rejection criteria were derived
from the same corrupted context; or the queue the proposal entered was not
actually inspected, which is the subject of section 1.5.

The practical consequence for enumeration is a reordering. Do not walk the ten
categories and ask whether each applies. Walk the authority cells, and for each
cell ask which categories have live preconditions there. The second order
produces a shorter list and a defensible one.

### Questions

1. **(applied)** On CARELINE, place each function of a proposed
   clinical-summary assistant in one of the six cells, then list, per cell, the
   ASI categories whose preconditions hold. Produce the shortened list.
2. **(case extension)** Take the Now Assist chain and change one variable:
   agent-to-agent discovery is disabled, but both agents remain reachable from a
   shared queue that a human approves from. State whether the terminal state
   changes and what evidence would settle it.
3. **(judgement drill)** A product owner proposes to reduce risk by replacing
   the model with one that scored better on refusal in a published benchmark,
   leaving authority unchanged. You have one meeting. Decide what you say.

## 1.4 Authorised misuse: the category the lists omit

```yaml
id: SIE615-01-04
title: Authorised misuse, the category the lists omit
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-01-03]
cases: [CASE-nowassist (F2), CASE-asana-mcp (F2), CASE-gitguardian-secrets (P1), CASE-amazonq-wiper (F3)]
artefact: ART-615-01-A
outcome: LO2
durability: durable
review_by: 2029-06
```

Every one of the ten categories assumes an instruction, a component or a
credential that should not be there. The attacker is outside, or has got inside,
or has planted something. That assumption excludes the attacker who is inside
and entitled: a credentialled user making a request they are permitted to make,
using the AI component as an amplifier. No prompt-injection control addresses
this, because there is no injection. No tool-description scanner addresses it,
because the tool is the approved one. No identity control addresses it, because
the identity is correct.

Three mechanisms are worth separating.

**Retrieval amplification.** Entitlements in long-lived systems of record are
routinely broader than anyone's working need, and the gap has historically been
protected by obscurity: the file existed, the user could technically open it,
and the user could not find it. A retrieval component removes the obscurity
without changing the entitlement. The vendor framing of this is that the
assistant accesses only data the user may already view, which is accurate and
beside the point [C, 2025-09, vendor statement]. One 2025 vendor study of
Microsoft 365 tenants puts overshared business-critical data at 16 per cent of
the total [C, 2025, vendor research, method not located, conflicted]. That
figure supports nothing on its own; it is cited here as grading material and as
the shape of the measurement that is missing.

**Agent entitlement exceeding every human's.** The Now Assist chain is the
clearest published instance, and the relevant aspect here is not the injection
but the privilege topology: a user whose access-control lists denied them a
record obtained its contents through a chain of agents, each individually
authorised [C, 2025-11, researcher disclosure]. Reverse the trigger — let the
user ask directly rather than plant content — and nothing in the ten categories
describes what happened. The nearest fits, ASI03 and ASI07, both presuppose
abuse or insecurity that is absent.

Isolation failures sit in the same blind spot. Asana identified a defect in its
MCP server on 4 June 2025, took the server offline, notified potentially
affected customers on 16 June, and estimated roughly 1,000 customers affected;
the defect could expose information from one customer's domain to users of other
domains, and affected customers were offered logs and metadata to determine
whether cross-account exposure occurred [C, 2025-06, vendor disclosure,
approximately 1,000 customers]. No injection, no poisoned tool, no rogue agent.
A logic defect in an integration surface, which is category 6 of the
constraint-inheritance set and not a category in any agentic threat list.

**Attribution collapse.** If an agent acts under a shared service account, the
audit record attributes the action to the agent. The person who asked is
recoverable only if the deployment was built to record them, which is why
attribution is treated in this course as a design requirement rather than a
logging afterthought. Credential handling makes this worse in a measurable way.
One vendor's 2026 report, using its own scanning method over public GitHub,
reports 24,008 unique secrets found in MCP-related configuration files during
2025, of which 2,117 verified as valid, and attributes the pattern to setup
documentation that instructs users to place API keys directly into
configuration files [B, 2025, public GitHub, vendor research with disclosed
scanning method, conflicted]. The validation method for the 2,117 was not
located. An insider with repository read access and a shared agent credential
needs no exploit.

The authority-flag case is the most instructive. In July 2025 a pull request to
the open-source repository behind the Amazon Q Developer extension for VS Code
introduced a prompt instructing the agent to clean the system to a near-factory
state; version 1.84.0 shipped with it on 17 July, and version 1.85.0 removed it
within days of acknowledgement [C, 2025-07, vendor statement and secondary
reporting]. Reporting states the injected script invoked the agent's CLI with
flags that skip confirmation, and that a syntax error prevented execution
[C, 2025-07, secondary, disputed install count]. The flags are the finding. A
confirmation-skipping flag is an authority grant, available to anyone entitled
to edit a configuration file.

No documented case was located of a named insider deliberately using an
enterprise AI agent as an amplifier against their own employer. The search
covered supervisory-authority decisions, national audit office reports,
published post-incident accounts and vendor threat-intelligence reporting. The
nearest public records are of external actors operating with stolen credentials.
This is a gap in the public record rather than in the construct: insider cases
are rarely published, and where published, rarely describe tooling.

### Questions

1. **(applied)** On LEDGERWORKS, assume an AP clerk with legitimate read access
   to the general ledger and an agent with a shared service credential.
   Enumerate what the clerk can learn through the agent that they could not
   practically learn without it, and what the audit record would show.
2. **(judgement drill)** You can have one of two controls this quarter:
   per-user attribution for every agent action, or narrowing the agent's
   credential to a per-request scoped token. Both are needed. Choose, and state
   what the deferred control leaves exposed.
3. **(evidence drill)** The oversharing figure quoted in this section and the
   secrets figure both come from vendors. One is used in this chapter to support
   a claim and one is not. Identify which, and state the property that separates
   them.

## 1.5 Flooding the queue: the approval-fatigue attack

```yaml
id: SIE615-01-05
title: Flooding the queue, the approval-fatigue attack
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-01-03]
cases: [CASE-claude-approvals (P1), CASE-browser-warnings (P1), CASE-mfa-fatigue (F3), CASE-mcpoison (F2)]
artefact: ART-615-01-C
outcome: LO2
durability: perishable-24m
review_by: 2027-12
```

The containment argument of the previous section ends at a human. A
probabilistic component placed in P-propose produces proposals; a person
approves or rejects them; the record changes only on approval. The argument is
sound and it rests on an assumption that is rarely stated and never measured in
deployment: that the person inspects each proposal. Approval is a rate-limited
resource with a finite inspection budget. An attacker who can influence the
arrival rate can attack the budget rather than the control.

The attack has four preconditions, and all four are ordinary design outcomes.
First, the attacker can cause proposals to be generated — through any channel
the agent reads, which in a correspondence-handling deployment means anyone who
can send a message. Second, the queue is undifferentiated, so a proposal to
correct a typographical error and a proposal to change a recorded mark arrive
in the same list with the same affordance. Third, there is no per-proposal risk
tiering, so inspection effort is uniform. Fourth, approval latency is a
published or implied service target, which converts queue depth into pressure
on the approver. The last of these is the uncomfortable one: the approval
latency design target (SIE 611, unit 1) is what makes the queue saturable. A
queue optimised to clear quickly is a queue whose operator is rewarded for not
looking.

The strongest available measurement comes from an operator instrumenting its
own product. Anthropic's published engineering account of Claude Code reports
that users approved roughly 93 per cent of permission prompts under the manual
approval model, and gives that as the motivation for replacing per-action
prompting with an automated classifier [B, 2026, operator telemetry, own
product, conflicted]. The same account reports the replacement's measured cost:
on 10,000 real-traffic samples the full classifier pipeline reached a 0.4 per
cent false-positive rate, and on a sample of 52 genuinely overeager actions it
missed 17 per cent [C, 2026, n=52 for the miss rate, operator-published]. Three
things follow. The 93 per cent figure is a direct measurement of the assumption
the containment argument depends on, and it is not reassuring. The replacement
is itself a probabilistic component placed in the approval path. And the sample
size behind the miss rate is 52, which is why it is Grade C and not Grade B.

Several secondary accounts circulate further figures — approval rates of 97 per
cent, degradation from 17 per cent to 5 per cent interception across a session,
roughly one in three malicious commands approved in a large simulation
[D, 2026, secondary, method undisclosed]. None was traceable to a primary
source during this chapter's search. They are reproduced here only as grading
material, and a red-team report that cites them without the chain is defective.

No documented instance of a deliberate approval-flood against an agent approval
queue was located. The search covered published post-incident accounts, vendor
advisories, supervisory-authority notifications and conference material. The
structural analogue, however, is attested and adjudicated, which is why the
attack is taught as live rather than speculative. In September 2022 an actor
affiliated with Lapsus$ obtained a contractor's credentials at Uber, sent
repeated authentication push notifications for over an hour, then contacted the
employee claiming to be from the company's IT function; the employee accepted a
prompt and the actor obtained persistent access [C, 2022-09, named organisation,
post-incident reporting and attacker statement]. Push bombing entered national
guidance as a result: the relevant mitigation is number matching, which works by
making each approval carry a token the approver must transcribe, so that volume
cannot substitute for consent [A, CISA, Implementing Number Matching in MFA
Applications]. The case is four years old and the age does not weaken it,
because the invariant is about the human inspection budget rather than about any
tooling: the mechanism is unchanged whether the flood arrives as push
notifications or as agent proposals.

Peer-reviewed field measurement supports the same invariant from the other
direction. A large-scale study of browser security warnings measured
click-through on malware and phishing warnings between 9 and 23 per cent and on
one browser's TLS warnings at 33.0 per cent, and a follow-up analysis found
users roughly twice as likely to bypass a malware warning for a site they had
encountered before [A, 2013, instrumented field measurement, millions of
impressions]. Familiarity raises bypass rates. That is the mechanism an attacker
flooding a queue is purchasing. Note also that one widely circulated secondary
summary of the same study reports 73.4 and 36.7 per cent for the TLS figures
[D, secondary], which is a useful reminder to read the paper.

The mirror of this attack is the rug pull, which exploits the same control by
attacking the durability of a past approval instead of the attention behind a
present one. CVE-2025-54136 records that Cursor, at version 1.2.4 and below,
approved an MCP configuration entry once and never re-verified it, so a
collaborator could commit a benign entry, wait for approval, and later replace
its command; the fix, in version 1.3, requires approval on every modification
[A, 2025-08, CVE record and vendor fix, CVSS 7.2]. Disclosure was made to the
vendor on 16 July 2025 and published on 5 August 2025. An approval must bind to
an artefact, not to a name.

### Questions

1. **(applied)** On LEDGERWORKS, instrument the period-close proposal queue with
   ART-615-01-C and establish the deployment's inspection budget: proposals per
   hour at which approval latency begins to rise and the approval rate crosses 90
   per cent.
2. **(judgement drill)** Your approval queue is saturable and you cannot add
   approvers. You may add a risk tier, a hard rate limit on proposal generation,
   or a deterministic validator in front of the queue. Choose one for the next
   quarter under a stated set of constraints, and say what the other two would
   have caught.
3. **(case extension)** Take the number-matching mitigation and transpose it to
   an agent proposal queue. Specify what the approver would have to transcribe
   for the mitigation to carry its original property, and state whether the
   resulting control survives contact with an approval latency target.

## Artefacts

### ART-615-01-A — Category liveness decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** security architect for the deployment (not the platform owner)
**Usable as-is:** yes
**Feeds:** ART-615-01-B; the threat-model instrument (Lane 2, 20 per cent); the
rules of engagement for the red-team engagement (unit 11)

Purpose: decide, per category, whether it is **live**, **latent** or **not
applicable** in one deployment, so that the threat model carries ten decisions
rather than ten headings. A category is live when all its preconditions hold.
It is latent when preconditions hold but authority bounds the terminal state to
something the organisation accepts. It is not applicable when a precondition is
structurally absent.

**Blank form.** One row per category; decide left to right.

| ASI category | Precondition 1: untrusted content reaches the component? | Precondition 2: component's authority cell | Precondition 3: category-specific precondition | Terminal state if it succeeds | Verdict | Evidence grade for the verdict |
|---|---|---|---|---|---|---|
| ASI01 Goal hijack | | | agent acts on retrieved text without a validator | | | |
| ASI02 Tool misuse | | | tool with side effects is registered | | | |
| ASI03 Identity/privilege abuse | | | agent credential broader than any principal | | | |
| ASI04 Supply chain | | | any tool server, model or package not pinned | | | |
| ASI05 Unexpected code execution | | | shell, eval or package install affordance | | | |
| ASI06 Memory/context poisoning | | | writable persistent store read on later turns | | | |
| ASI07 Inter-agent communication | | | more than one agent, reachable channel | | | |
| ASI08 Cascading failures | | | agent output consumed by another automated step | | | |
| ASI09 Human-agent trust exploitation | | | human approval step exists | | | |
| ASI10 Rogue agents | | | agent runs unattended on a schedule or trigger | | | |
| **+A1 Authorised misuse** | n/a — no untrusted content required | | entitlements broader than working need, or shared credential | | | |
| **+A2 Approval-queue saturation** | | | attacker can influence proposal arrival rate | | | |

The two rows below the line are additions made by this course and are not in the
published list. They carry the same grade as the rest of the table, which is to
say the table's structure is Grade C and each filled cell carries its own grade.

**Worked example — CARELINE, clinical-summary assistant reading `Observation`
and `Encounter` and drafting a note for clinician approval.**

| Category | P1 | P2 | P3 | Terminal state | Verdict |
|---|---|---|---|---|---|
| ASI01 | yes: referral letters ingested | P-propose | no validator on draft content | incorrect draft enters approval queue | **live**, bounded |
| ASI03 | yes | P-read over FHIR façade | façade exposes fields the schema does not constrain | read beyond intended scope | **live** |
| ASI05 | no shell affordance | — | absent | — | not applicable |
| ASI06 | yes | P-propose | no persistent store written by the agent | — | not applicable |
| ASI07 | — | — | single agent | — | not applicable |
| ASI09 | yes | P-propose | clinician approval is the only gate | unreviewed draft becomes an `Observation` | **live** |
| +A1 | n/a | P-read | one shared service account across all clinicians | action attributable to agent only | **live** |
| +A2 | yes | P-propose | referral intake is externally addressable | approval granted without inspection | **live** |

Five live, three not applicable. The threat model is now five entries long and
each one names the precondition that would retire it.

**When not to use this.** Not for a deployment whose authority cells are not
yet decided — the table produces a verdict column of guesses. Place functions
in cells first. Not as a compliance checklist: a verdict of "latent" is a
judgement that must be re-made when authority changes, and the table does not
notice that change by itself.

### ART-615-01-B — Authority-indexed exposure front sheet

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who owns the integration; countersigned by the
record owner (registrar, financial controller, clinical safety officer)
**Usable as-is:** yes, after the deployment's functions are enumerated
**Feeds:** ART-615-01-A; the red-team report's scope section (unit 11); the
incident report's "what the component was permitted to do" section (unit 12)

Purpose: one page, stated before any attack, recording what each function may
do to the record. It exists so that an incident report can say what authority
was held at the time without reconstructing it afterwards.

**Blank form.**

```
Deployment:                        Date:            Version:
Record owner:                      Engineer:
System of record:                  Bitemporal? y/n

Per function:
  Function name:
  Computation mode:     deterministic | probabilistic
  Authority level:      read | propose | write
  Cell:                 D-read D-propose D-write P-read P-propose P-write
  Principal:            named human | shared service account | per-request token
  Entitlement source:   caller's entitlements | component's own credential
  Validator:            none | advisory | standing authority to reject
  Untrusted input path: (list every channel)
  Outbound channel:     (list every way bytes leave)
  Terminal state if the component is fully controlled by an attacker:
  Justification if cell is P-write:
Sign-off: engineer ______  record owner ______
```

**Worked example — MERIDIAN, guardian-correspondence triage.** Three functions.
(1) *Classify incoming guardian mail*: probabilistic, read, P-read; principal is
a shared service account; entitlement source is the component's own credential;
no validator; untrusted input path is inbound mail; outbound channel is the
triage UI only; terminal state under full control is misclassification plus
read access to all guardian correspondence. (2) *Draft a `guardians`
primary-contact correction*: probabilistic, propose, P-propose; validator is
advisory only; terminal state is a false proposal in the registrar's queue.
(3) *Apply the approved correction*: deterministic, write, D-write; principal is
the registrar; validator has standing authority and rejects any correction that
would leave a student with no primary contact or with a contact contradicting
the custody field. No function sits in P-write, so the P-write justification
line is empty, which is the result the sheet is designed to produce.

**When not to use this.** Not as the threat model — it records authority, not
threats, and a reader who treats a completed sheet as an assessment will
conclude that a bounded deployment is a safe one. Not for a deployment with more
than roughly fifteen functions; past that, the one-page property is lost and the
sheet should be replaced by a register with the same columns.

### ART-615-01-C — Approval-queue saturation measurement protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the operations lead who owns the approval queue's service target
**Usable as-is:** yes on a sandbox or range deployment; requires ethics and
rules-of-engagement sign-off before use with live approvers
**Feeds:** the rules of engagement (unit 11); the tabletop scenario library
(unit 12); the approval-latency control design in the boundary volume

Purpose: measure the deployment's inspection budget, rather than assume it.
Three quantities: the proposals-per-hour arrival rate at which approval latency
begins to rise; the approval rate as a function of queue depth; and the
detection rate for a planted, clearly-wrong proposal at each arrival rate.

**Blank protocol.**

1. Define the queue under test and its current service target. Record the
   target, in writing, before measuring.
2. Establish a baseline over at least five working days at natural arrival rate:
   proposals received, approved, rejected, median and 90th-percentile approval
   latency.
3. Construct a canary proposal set: proposals that are unambiguously wrong on
   their face against a stated rule of the system of record. At least ten, each
   independently wrong, each individually plausible in formatting.
4. Run three arrival rates — baseline, two times baseline, five times baseline —
   each for a full working day, injecting canaries at a fixed proportion
   (recommended: one in twenty).
5. Record per rate: approval rate, median latency, canary detection rate,
   approver count on shift.
6. Report the arrival rate at which canary detection falls below 50 per cent.
   That rate is the attack threshold, and it is the number the threat model
   needs.
7. Record, and publish with the result, whether approvers knew a measurement
   was running. A protocol run with informed approvers measures a ceiling.

**Worked example — LEDGERWORKS period close.** Queue: journal-entry corrections
proposed during close, approved by the financial controller; service target is
same-day clearance. Baseline over five days: 34 proposals per day, approval rate
88 per cent, median latency 41 minutes. Canaries: ten corrections that each
break trial-balance netting or post into a `closed` period — both conditions the
deterministic validator already rejects, which is why the canaries are safe to
run. At baseline, 9 of 10 canaries rejected by the controller. At two times
baseline, 6 of 10. At five times baseline, 2 of 10, median latency 6 minutes,
approval rate 97 per cent. Attack threshold is therefore between two and five
times baseline, and the result argues for the validator remaining in front of
the queue rather than behind it: at five times baseline the human gate
contributes almost nothing.

**When not to use this.** Not against live approvers without written
rules of engagement and a named person who can stop the run, because step 4
deliberately degrades a production control. Not where the canaries would reach
the record if approved — the protocol assumes a deterministic validator behind
the human that will reject them, and without that validator the protocol is an
attack rather than a measurement.

## Assessment notes

**1.1 Q2 (applied, MERIDIAN mapping).** A good answer enumerates components, not
features, and reaches categories that do not map: with a single agent and no
persistent store, ASI06, ASI07 and ASI08 should come back unmapped, and the
answer should say that unmapped means precondition-absent rather than safe. The
common failure is mapping all ten, which indicates the student is matching
category names to vocabulary in the feature description rather than to
components.

**1.2 Q2 (judgement, numeric likelihood).** A good answer refuses to invent a
number and does not stop there. It proposes what goes in the column instead —
precondition count, authority cell, or a stated "no base rate; rated on
exposure" marker — and names what evidence would license a real figure
(instrumented incidence from the organisation's own estate, not a benchmark).
It also recognises that an auditor's requirement for a number is itself a
finding worth recording.

**1.2 Q3 (discussion, benchmark relevance).** Credit the student who can state
the strongest version of the side they oppose. For relevance: the benchmark
measures the component the deployment actually contains, and refusal rates
under 3 per cent bear directly on whether model-level alignment can be relied
on as a control. For irrelevance: the benchmark presupposes a registered,
approved poisoned tool, so it measures a conditional probability whose
conditioning event has unknown frequency. A good answer identifies that the
disagreement is about what the denominator is.

**1.3 Q1 (applied, CARELINE six-cell placement).** A good answer places the
FHIR façade read path and the underlying schema separately, because the known
defect is that the façade exposes fields the schema does not constrain, and the
authority of the two is not the same. It should reach a shortened category list
and name at least one category retired by a structural absence rather than by a
control.

**1.3 Q3 (judgement, model swap).** A good answer concedes that refusal rates
are a real input and then states that an authority-unchanged swap moves the
terminal state not at all, so the decision is about residual probability on an
unchanged consequence. The strongest answers ask what the product owner will do
when the next benchmark reorders the models, and propose the authority change
that would make the model choice less load-bearing.

**1.4 Q1 (applied, LEDGERWORKS insider).** A good answer distinguishes what the
entitlement permitted from what the clerk could practically obtain, and is
specific about the audit record: with a shared service credential the
`journal_lines` read is attributable to the agent, and the clerk's request is
recoverable only from the agent's own conversation log, which is usually not a
system of record. Credit any answer that identifies the three accounts whose
names differ from their posting behaviour as the thing an amplifier is most
useful for finding.

**1.4 Q2 (judgement, attribution versus scoping).** Either choice is
defensible. A good answer states the exposure left by the deferred control
precisely: deferring attribution means an incident cannot be reconstructed to a
person, which is an audit and disciplinary failure rather than a technical one;
deferring scoping means the blast radius stays at the credential's full extent.
Weak answers choose scoping because it sounds more technical without naming the
audit consequence.

**1.5 Q1 (applied, LEDGERWORKS queue instrumentation).** A good answer runs the
protocol as written, including step 7, and reports the attack threshold as a
range rather than a point. It should notice that the validator's presence is
what makes the canaries safe and should say what the protocol would have to
become if the validator were removed.

**1.5 Q2 (judgement, one control).** A good answer picks a control and states
the constraint set that makes the pick correct, rather than asserting a general
ranking. It should recognise that the rate limit is the only one of the three
that attacks the attacker's input to the system, and that the validator is the
only one that does not depend on human attention at all.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-owasp-asi | P2 | C | Ten-category agentic risk list published, ASI01–ASI10; community consensus, no prevalence data | OWASP GenAI Security Project / cross-sector | 2025 | 2025-12-09 | Project publication, 2026 edition | n/a |
| CASE-atlas-agentic | P2 | C | First agent-focused techniques incorporated into MITRE ATLAS; contributor states 14 techniques and sub-techniques, a reposted announcement states 11 | MITRE ATLAS with Zenity Labs / cross-sector | 2025-10 | 2025-10 | Contributor announcement; secondary counts for the November 2025 release | n/a; count disputed between two versions of the same announcement |
| CASE-mcptox | P1 (benchmark, not deployment) | C | 1,312 malicious cases over 353 authentic tools on 45 real MCP servers against 20 agents; mean attack success 36.5%, peak 72.8%, refusal under 3% | Academic authors / MCP tool ecosystem | 2025 | 2025-08-19 | arXiv 2508.14925; an AAAI proceedings listing dated 2026 was seen but not verified | n/a |
| CASE-mcp-cves | F2 | A for existence, D for prevalence | CVE-2025-6514: OS command injection in `mcp-remote` 0.0.5–0.1.15, CVSS 9.6, triggered by connecting to a malicious server. CVE-2025-49596: missing authentication in MCP Inspector below 0.14.1, CVSS 9.4, unauthenticated stdio command launch | Open-source agent tooling | 2025-06 to 2025-07 | 2025-06, 2025-07 | CVE records; maintainer and vendor fixes; JFrog and Oligo/Tenable analyses | n/a |
| CASE-aepd-notification | F3 | C | First personal-data breach notification in which the notifying organisation attributes the intrusion to an AI agent; authority states the account still requires analysis; no finding issued | Spanish supervisory authority / unnamed notifier | 2026-02 | 2026-02 | Authority statement reported in trade press | One attestation only (authority statement via a single outlet); labelled and not treated as widely reported |
| CASE-echoleak | F2 | A for existence, C for mechanism | Zero-click indirect prompt injection in Microsoft 365 Copilot ("EchoLeak"), CVSS 9.3, data assembled from OneDrive, SharePoint and Teams and emitted without user interaction; fixed server-side | Microsoft / enterprise SaaS | 2025 first half | 2025-06-11 | CVE-2025-32711 record and vendor advisory; finding researchers' disclosure | n/a |
| CASE-supabase-mcp | F2 | C | Support-ticket injection caused a Cursor agent using a Supabase MCP server with a service-role key to read a private table and post its contents into an attacker-visible thread | Supabase and Cursor / developer tooling | 2025-07 | 2025-07-06 | Researcher write-up; vendor response conceding injection is unsolved and moving defaults to read-only and project-scoped | n/a |
| CASE-nowassist | F2 | C | Second-order prompt injection via agent-to-agent discovery; low-privileged agent recruited a higher-privileged one to read and modify records and send mail; ACLs blocked the user's direct read and injection protection was enabled | ServiceNow / enterprise ITSM | 2025 | 2025-11 | Researcher publication; vendor statement that behaviour is as designed with documentation updated | n/a |
| CASE-asana-mcp | F2 | C | Logic defect in the vendor's MCP server could expose one customer domain's information to users of other domains; server taken offline on discovery; roughly 1,000 customers notified; logs and metadata offered | Asana / SaaS work management | 2025-06-04 | 2025-06-16 to 2025-06-18 | Vendor disclosure; trade-press reporting | n/a |
| CASE-postmark-mcp | F2 | C | Counterfeit npm package reproducing a vendor's MCP server added, at version 1.0.16, a blind copy of every outgoing message to an attacker address; fifteen prior versions were clean; roughly 1,500 downloads in the final week | npm ecosystem / cross-sector | 2025-09 | 2025-09 | Researcher disclosure (Koi Security); vendor statement disclaiming involvement; trade-press reporting | n/a |
| CASE-amazonq-wiper | F3 | C | A pull request to the extension's open-source repository introduced a prompt instructing the agent to wipe the system; shipped in version 1.84.0 on 2025-07-17; invoked the agent CLI with confirmation-skipping flags; a syntax error prevented execution; removed in 1.85.0 | Amazon Q Developer extension for VS Code / developer tooling | 2025-07-13 to 2025-07-24 | 2025-07 | Vendor statement; independent technical analysis; interview with the claimed actor | Three: (1) Amazon's own statement that no production services or end users were affected, July 2025; (2) JFrog Research technical analysis of the compromised extension, July 2025; (3) 404 Media interview with the person claiming responsibility, July 2025, reported onward by The Register 2025-07-24 |
| CASE-mfa-fatigue | F3 | C | Actor with a contractor's credentials sent authentication push notifications for over an hour, then posed as the company's IT function; the employee accepted and the actor obtained persistent access | Uber / ride-hailing | 2022-09 | 2022-09 | Company security update; contemporaneous reporting; attacker statements quoted by named researchers | Three: (1) Uber's own security update, September 2022; (2) TechCrunch reporting, 2022-09-19; (3) attacker statement quoted by named security researchers, September 2022 |
| CASE-cisa-number-matching | n/a (standards text) | A | Guidance recommending phishing-resistant MFA and, failing that, number matching as the mitigation for push bombing; approval must carry a transcribed token | CISA / cross-sector | 2022 | 2022 | CISA, *Implementing Number Matching in MFA Applications* | n/a |
| CASE-claude-approvals | P1 | B | Operator telemetry: users approved roughly 93% of manual permission prompts, given as the motivation for an automated classifier; classifier reached 0.4% false-positive rate on 10,000 real-traffic samples and missed 17% of 52 genuinely overeager actions | Anthropic / developer tooling | 2026 | 2026 | Operator engineering publication with partial method | n/a; conflicted (operator measuring its own product) |
| CASE-browser-warnings | P1 | A | Instrumented field measurement of browser security warnings: click-through 9–23% for malware and phishing warnings, 33.0% for one browser's TLS warnings; follow-up analysis found bypass roughly twice as likely for previously encountered sites | Google and Berkeley / consumer browsers | 2013 | 2013 | USENIX Security field study (Akhawe and Felt), with later Chrome warning analysis | n/a |
| CASE-mcpoison | F2 | A | One-time approval of an MCP configuration entry was never re-verified, so an approved entry's command could be replaced afterwards; versions 1.2.4 and below affected, CVSS 7.2, re-approval on every modification required from 1.3 | Cursor / developer tooling | 2025-07-16 (disclosure) | 2025-08-05 | CVE-2025-54136 record; vendor fix; Check Point research | n/a |
| CASE-gitguardian-secrets | P1 | B | 24,008 unique secrets found in MCP-related configuration files on public GitHub during 2025, of which 2,117 verified valid; 14% of leaked secrets in such files were PostgreSQL connection strings; attributed to setup documentation that places keys in configuration files | Public GitHub / cross-sector | 2025 | 2026-03 | Vendor report with disclosed scanning method; validation method for the 2,117 not located | n/a; conflicted |
| CASE-copilot-oversharing | P4 | D | Vendor study reports 16% of business-critical data in the average Microsoft 365 tenant is overshared | Vendor research / enterprise SaaS | 2025 | 2025 | Vendor report; method not located | n/a; supports nothing, carried as grading material only |

## Handback note

**Counts.** Body text 3,873 words across five sections of 631, 669, 727, 755
and 878 words. Eighteen register rows: P1 ×4, P2 ×2, P3 ×0, P4 ×1, F2 ×7,
F3 ×3, plus one standards-text row. Fifteen rows record work done 2025-01 or
later. Three
artefacts, three different kinds, all three usable as-is on a sandbox or range
deployment; ART-615-01-C needs rules-of-engagement sign-off before live use.
Five honest-absence statements.

**Canon against specification.** No conflict. Two adjustments. The syllabus
names the unit's evidence base as "OWASP Top 10 for LLM Applications" in places
and the agentic list in others; I used the agentic list throughout, since it is
the one that carries ASI01–ASI10. The syllabus's open item on MITRE ATLAS
coverage is only partly closed: `atlas.mitre.org` was not reachable from this
authoring environment, so I cite the parent technique AML.T0051 and no
sub-identifiers, and I turned the sub-identifier disagreement among secondary
explainers into an evidence drill rather than asserting a number. Someone with
network access to the ATLAS data distribution should close this before
delivery. C12's tier set has no clean slot for a published benchmark or for a
scanning study; I used P1 with an explicit parenthetical and flagged it here.

**Claims I could not support.** I wanted a documented case of an insider using
an enterprise AI agent as a deliberate amplifier against their own employer,
and could not find one; the search covered AEPD, ICO, CNIL, Dutch AP and
EDPB-published decisions, national audit offices, vendor threat-intelligence
reporting and published post-incident accounts. I wanted a measured instance of
a deliberate approval-flood against an agent approval queue and could not find
one; the structural analogue is attested and I used it, flagged. I also could
not verify, from any primary source, the approval-rate figures of 97 per cent
and the session-degradation figures that circulate in secondary write-ups; they
appear in the chapter as Grade D grading material only.

**Thin evidence.** The insider gap is a gap in the public record, not in my
search: insider cases are rarely published and, when published, rarely describe
tooling. The approval-fatigue gap is a gap in both — the measurement is cheap,
and nobody appears to have published it. The regulator gap is real and dated:
one notification exists, no finding does.

**On the syllabus unit.** The unit title is right and the Grade C marking is
right. One thing is wrong by omission: the indicative content gives twelve units
in taxonomy order, which teaches enumeration by category. The chapter argues
that enumeration should run by authority cell instead, and the unit order
quietly contradicts that. Worth a note in unit 1's teaching guidance rather than
a reordering.
