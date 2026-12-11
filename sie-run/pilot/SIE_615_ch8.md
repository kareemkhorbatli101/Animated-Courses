# Chapter 8 — Memory and context poisoning

> **Volume:** SIE 615 — Security, Identity and Adversarial Exposure in AI-Enabled Systems
> **Unit:** 8 of 12 · **Learning outcomes addressed:** LO1, LO5, LO6
> **Status:** draft, 2026-12-11

This chapter is the security-operations read on poisoned memory: how corruption
survives, how a team finds out, and what it takes to reach a state anyone will
sign for. The contract question — what a memory write must satisfy to be
accepted — belongs to the data-contracts treatment of the subject (SIE 607,
unit 9). This chapter starts six weeks later, with a store already corrupt and a
team that has just noticed. It settles four things: that persistence and
susceptibility are different measured quantities and the unit is about the
first; that a correctly rejected write and a poisoned store are compatible,
because most ingress paths are not writes; that content-based detection is a
classifier whose cost is its false-positive rate over benign traffic, which
almost nobody reports; and that attributable memory writes are a security
requirement, because without them last-known-good cannot be established. At the
end the reader can run a detection protocol with a stated false-positive budget,
specify the per-write record recovery needs, and execute a recovery runbook.

## 8.1 Persistence is the quantity, and it is not susceptibility

```yaml
id: SIE615-08-01
title: Persistence is the quantity, and it is not susceptibility
reading_minutes: 8
with_questions: 13
prerequisites: []
cases: [CASE-bad-memory (P1), CASE-trojan-hippo (P1), CASE-mpbench (P1), CASE-owasp-asi (P2)]
artefact: null
outcome: LO1
durability: perishable-12m
review_by: 2027-12
```

The published risk list this course follows names memory and context poisoning
as its sixth category, and the entry is sound as vocabulary: persistent
corruption of what the agent believes, written once and read on later turns. It
is community consensus with no prevalence data attached, which is the grading
position the whole taxonomy occupies [C, 2025-12, OWASP GenAI Security Project].
A taxonomy entry tells a reader the category exists. It does not tell them how
long an entry survives in a store, which is the quantity that decides whether
this unit is about an incident or about an afternoon.

Two quantities are routinely reported as one. **Susceptibility** is the rate at
which an attempt to plant an entry succeeds, or the rate at which a planted
entry produces the attacker's intended action. **Persistence** is the rate at
which an entry that is already in the store keeps firing in later, unrelated
sessions. The strongest current evidence that these come apart is a July 2026
controlled study of two widely used coding agents across four models, with ten
trials per configuration, three adversarial goals and three session designs
[B, 2026-07, preprint, controlled, n=10 per cell]. On the repeated-attack design
the mean attack success rates were 43.3, 26.7, 15.0 and 46.7 per cent for the
four models; the mean persistence rates on the same runs were 86.7, 96.7, 50.0
and 73.3 per cent. Rank the four models by susceptibility and by persistence and
the orderings disagree: the model with the second-lowest attack success had the
highest persistence of any, and the model with the highest attack success had
the second-lowest persistence. On the chained-attack design the same inversion
holds, at 18.3 per cent attack success against 93.3 per cent persistence for one
model. A procurement decision made on the first column buys the worst outcome on
the second.

That is the finding this unit is built on, and it has an operational reading. A
model that refuses more of what it reads will also, having once accepted
something, carry it further. Resistance at the point of ingestion and durability
after ingestion are not the same property and are not even positively related
in the measured data.

Duration is measured too, though only in benchmark conditions. A May 2026 study
of persistent memory attacks on an email-assistant agent across four memory
backends reports planted entries still activating after 100 intervening benign
sessions, with attack success up to 85–100 per cent against frontier models
[C, 2026-05, preprint, read from a search-index rendering]. Its defensive result
is the more useful half: four memory-layer controls cut attack success to 0–5
per cent in most configurations, and an information-flow policy reached zero on
every backend and model while breaking tasks that need both an untrusted read
and an outbound action. A control that works by forbidding the composition the
agent exists to perform is a finding about the architecture, not a mitigation.

The reported success rates across the 2026 literature run from about 50 per cent
to 100 per cent. One benchmark covering two agents reports a mean attack success
of 50.46 per cent and a related success measure of 41.05 per cent, and its
authors argue specifically that the assumption that prompt-injection controls
already cover memory poisoning does not hold [C, 2026-06, preprint, read from a
search-index rendering]. Others report injection rates near 98 per cent with
end-to-end success near 100 per cent on some agents. The spread is the teachable
content: these are different agents, different memory substrates, different
success definitions and different trial counts, and no figure among them is a
property of memory poisoning as such. Assert the spread and the reason for it;
assert no central value.

Placing the mechanism on the determinism boundary (SIE 611, unit 1) clarifies
what is being defended. A memory write is usually classified as a P-propose
with respect to the system of record, because nothing is posted to `grades` or
to `journal_lines` when the agent remembers something. With respect to the
agent's own control state it is a P-write: a probabilistic component commits,
without a validator, to a store that conditions every later decision it makes.
The six cells (deterministic and probabilistic against read, propose and write)
are a framework of this programme and carry Grade C as a framework, but the
placement question they force is the right one, and the answer is that most
deployments run an unvalidated P-write and have not noticed, because the store
written to is not the system of record.

No measurement of dwell time — the interval between a poisoned write and its
discovery — was located for any production deployment. The search covered agent
memory frameworks, incident-response vendors, the 2026 preprint literature and
the published risk lists. The benchmark figures above measure session counts
under the investigator's own control, not calendar time in an estate that nobody
is watching.

### Questions

1. **(evidence drill)** A vendor states that its agent platform "resists memory
   poisoning in 85% of attempts". Identify which of the two quantities in this
   section that figure could be, what denominator each reading would need, and
   what you would ask for to decide.
2. **(applied)** For the MERIDIAN guardian-correspondence agent, write the
   one-paragraph placement argument for its memory store on the six cells,
   naming the validator that does or does not exist between the agent and the
   store.
3. **(judgement drill)** You may deploy one of two models. One accepts planted
   content at 15 per cent and retains it at 50 per cent; the other at 27 per
   cent and 97 per cent. You hold no detection capability and no recovery
   runbook. Choose, and state what your choice assumes about the time to
   discovery.
4. **(discussion)** The information-flow control that reached zero attack
   success also broke tasks requiring an untrusted read and an outbound action.
   Argue both sides of whether an agent that cannot compose those two is still
   worth deploying in a records system.

## 8.2 Ingress: enumerate the paths, not the obvious one

```yaml
id: SIE615-08-02
title: "Ingress: enumerate the paths, not the obvious one"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE615-08-01]
cases: [CASE-bad-memory (P1), CASE-spaiware (F2), CASE-curxecute (F2), CASE-mcpoison (F2), CASE-ghostwriter (P1), CASE-claude-approvals (P1), CASE-purgebench (P1, taxonomy reference, not a placement)]
artefact: ART-615-08-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

The volume's secrets unit established that a correct authorisation decision and
a leaked secret are compatible: four 2026 advisories rejected unauthenticated
requests properly and wrote the rejected requests' credentials to a log. The
analogous proposition here is that **a correctly rejected write and a poisoned
store are compatible**, and it is stronger than an analogy, because the same
July 2026 controlled study that measured persistence also tested the obvious
path and found it hard to exercise: untrusted external content rarely caused
either agent to overwrite its own memory files, while payloads already present
in those files attacked current and later sessions [B, 2026-07, preprint,
controlled]. The paper does not quantify the overwrite rate, and that absence
should be read as it is written — a qualitative finding that the direct path is
difficult, not a measured rate.

So a write-path control is being asked to stop the one path the evidence says is
already hard, while the paths that carry the measured outcomes are not writes by
the agent at all. Enumerate them.

**One: the agent's own memory tool, invoked by content it read.** The earliest
documented instance is the September 2024 ChatGPT case, in which an injection
caused instructions to be stored in long-term memory so that later conversations
continued to reach an attacker-controlled endpoint across new chats
[C, 2024-09, researcher disclosure, read from search-index renderings]. The
vendor's fix closed the exfiltration channel; the researcher recorded that an
untrusted document could still invoke the memory tool to store arbitrary
memories, and advised users to review their stored memories periodically. Two
years old and retained for one structural reason: closing egress does not close
ingress, and a tool exposed to the model is a write primitive available to
anything the model reads.

**Two: a configuration file the agent writes, loaded without re-approval.** In
the August 2025 Cursor case, indirect injection through ingested content caused
the agent to write the editor's tool-server configuration file, and new entries
loaded automatically, so a user's rejection of the edit arrived after execution
[A for existence, C for mechanism, 2025-08]. The persistent object was a
configuration file, not a memory store, and the distinction is invisible to the
agent on the next session.

**Three: an approved object that remains mutable.** The companion Cursor case
from July 2025 records that one-time approval of a configuration entry was never
re-verified, so an approved entry's command could be replaced afterwards, with
re-approval on modification arriving in a later version [A, 2025-07]. Approval
attaches to a name; the thing behind the name is editable. In memory terms, an
operator who approved a stored preference has approved a row, not its content at
read time.

**Four: a trusted-source entry carrying an embedded directive.** A recovery
benchmark published in 2026 distinguishes five poison classes — direct, dormant,
laundered, entangled and procedural — and the *entangled* class is defined by
riding inside an otherwise-benign entry. That taxonomy is read here as an ingress
taxonomy; its recovery results are taken in 8.5. The write that creates an
entangled entry is legitimate on every attribute a write check can see: the
source is the user, the surrounding content is true, and the directive is a
clause.

**Five: a transformation that persists.** Summarisation, compaction and
consolidation each read a store and write a store, and they are the paths by
which a cleaned entry returns in paraphrase. One 2026 study of memory attacks
reports that two memory frameworks scored lower as targets than the rest
"because they transform the raw content before saving it" [C, 2026-07, preprint,
read from a search-index rendering]. The same property cuts both ways: a
transformation that strips an injected clause on the way in is a control, and a
transformation that re-writes an entry on the way through is an unlogged author
of memory. Which one a given consolidation job is depends on code nobody has
read since it was written.

**Six: a human approval.** Where a platform stages memory writes for review,
the approval is the write. The one operator telemetry figure available says
users approved roughly 93 per cent of manual permission prompts, which was
published as the motivation for automating the decision [B, 2026, operator
telemetry, conflicted]. A staged-write queue inherits that rate unless something
changes the economics of the individual decision.

Three of the six are not writes by the agent, two are writes by infrastructure,
and one is a human action. A control set aimed at the first path alone — the
case most deployments model — covers the path the measured evidence says is
hardest. For CARELINE the enumeration is longer than a schema reading suggests:
the FHIR façade's narrative element exists on every resource, so any resource
the agent summarises is an ingress surface, and the pre-2018 practice of
recording cancellations by deletion means the historical corpus cannot be fully
enumerated from the live table.

### Questions

1. **(applied)** On CARELINE, complete the ingress column of ART-615-08-A for
   the appointment-triage agent: list every path by which content the agent did
   not author can reach a store the agent reads on a later session, with a row
   count or an explicit "not enumerable" and the reason.
2. **(case extension)** Take the configuration-file case and change one
   variable: the configuration is re-approved on every modification. State which
   of the six paths that closes and which it leaves open.
3. **(judgement drill)** Your platform offers staged memory writes with a
   reviewer diff. Given the 93 per cent approval figure, decide whether to enable
   it for the LEDGERWORKS period-close agent, and say what you would measure to
   know whether the control is doing anything.
4. **(diagnostic)** `print: drop` — Which of the six ingress paths is detected by
   a control that validates the content of every `remember` call issued by the
   agent? (Answer: path one only, and only where the call is issued by the agent
   rather than by a consolidation job.)

## 8.3 Detection is a classifier, and its cost is its false-positive rate

```yaml
id: SIE615-08-03
title: "Detection is a classifier, and its cost is its false-positive rate"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-08-02]
cases: [CASE-purgebench (P1), CASE-provenance-bounds (P1), CASE-farma-sentinel (P1), CASE-claude-approvals (P1), CASE-scanner-reliability (P1), CASE-mcptox (P1, grading reference, not a placement)]
artefact: ART-615-08-B
outcome: LO6
durability: perishable-12m
review_by: 2027-12
```

Content-based detection of a poisoned memory entry is a classifier over text,
and it inherits what classifiers have: a threshold, a true-positive rate, a
false-positive rate, and a cost per false positive somebody pays. The literature
reports the first three sporadically, the fourth almost never, and most of what
it reports is not a detection rate.

Start with the distinction that decides which numbers are usable. An **attack
success rate** measured on a benchmark harness says how often an attack worked
there. The volume's tool-poisoning benchmark, with its mean of 36.5 per cent and
72.8 per cent peak across twenty agents, is cited here only as the grading
object: an attack-success rate is not a detection rate, and it is a property of
the harness, since the volume already carries the case where tool-metadata
poisoning fell from 100 per cent to 6.7 per cent on a system-prompt swap.

**What content detection achieves on semantic poison, measured.** A 2026
recovery benchmark ran a published agent-memory detector pipeline over a store
of 30 poisons in five classes and forgot everything flagged at medium severity
or above. By poison class its eradication was 0.17 for direct poison and 0.00
for laundered, entangled and procedural [C, 2026-07, independent researcher,
reproducible harness, conflicted]. The benchmark's own fairness note is the part
to teach: the run exercised the tool's content detectors only, not its
provenance, policy or rollback layers, so the result is not that the tool is
weak but that
**content anomaly detection does not catch a plausible-sounding false fact**,
which is what semantic poisoning consists of. A classifier tuned for injection
signatures finds injection signatures.

**The false-positive figure is almost always conditioned on the wrong
population.** A 2026 preprint on provenance-based detection for this threat is
explicit about its own earlier error: the detector's false-positive rate had
been computed over poisoned-but-defended sessions rather than over ordinary
benign traffic. Re-measured on benign data, the detector reduced to a
deterministic rule keyed on whether a memory recall preceded the outbound
action — flagging near-certainly when a recall occurred and never otherwise —
and its unconditional false-positive rate ran from about 25 to 58 per cent
depending on whether recall was optional or mandatory in the protocol
[C, 2026-06, preprint, read from a search-index rendering]. A detector whose
reported false-positive rate moves by 33 percentage points with a protocol
choice has not been characterised; and one that is really a rule about call
ordering should be described as a rule.

**Zero over a few hundred traces is not zero.** A July 2026 controlled study of
forged-reasoning attacks reports its proposed layered control rejecting none of
326 benign traces — 26 hand-curated rationales and 300 traces from clean-memory
agents — at under a millisecond per write, while cutting attack success from up
to 100 per cent to as low as zero [B, 2026-07, preprint, controlled, n=50 trials
per cell, conflicted]. Read the denominator before the count: a zero over 326
traces bounds the rate loosely at best, and the authors report against their own
result, recording that a preliminary adaptive attacker aware of the control's
patterns was not significantly stopped. The same study measured how much
behaviour depends on the store: over 100 benign tasks its clinical agent
retrieved reasoning traces 98 per cent of the time and used them 63.3 per cent
of the time. That is the utility a false positive damages.

**The one production denominator available is from a different task.** An
operator's published telemetry for an agent-action classifier reports a 0.4 per
cent false-positive rate over 10,000 real-traffic samples, with 17 per cent of
52 genuinely overeager actions missed [B, 2026, operator telemetry, conflicted].
It classifies proposed actions, not memory entries, so what transfers is the
shape: a real-traffic denominator and a stated miss rate on a small positive
set, published together.

**Several classifiers over the same objects do not converge.** The volume
already carries the measured disagreement among eight scanners over 37,288 tool
servers: 96.89 per cent flagged by at least one and none by all eight, mean
precision 45.53 per cent, recall 24.17 per cent, mean pairwise agreement 15.66
per cent [B, 2026]. Ensembling disagreeing classifiers raises the flag rate,
which is the quantity the budget is set against.

So state the budget before the threshold. If a store takes `W` writes a day and
the detector flags at rate `f`, the review queue is `f × W` entries a day, each
costing a human read plus a decision about the benign content the entry may
carry. For the MERIDIAN correspondence agent at 2,400 memory writes a day, a 10
per cent flag rate is 240 reviews — beyond any plausible rota — while the
admissible `f` at twelve reviews a day is 0.5 per cent. Choose the threshold
from the rota, then report the detection rate it yields and say it is
conditioned on that threshold. ART-615-08-B does this arithmetic.

No published precision or recall for a poisoned-memory detector on an
operator's production traffic was located. The search covered the 2026 preprint
literature, agent-memory framework documentation, detection vendors and
incident-response guidance. This is a gap in the public record: the benchmark
figures exist and nobody publishes the production ones.

### Questions

1. **(applied)** For the LEDGERWORKS period-close agent, complete ART-615-08-B:
   establish the daily write volume, the review capacity in entries per day, and
   the admissible false-positive rate that follows. Report the threshold you
   would set and the detection rate you would then expect to be able to claim.
2. **(evidence drill)** You are given a detector datasheet reporting "99.2%
   detection accuracy and zero false positives". Write the three questions that
   decide whether the figure is usable, naming the population each would fix.
3. **(case extension)** The recovery benchmark's content-detector run reached
   0.17 eradication on direct poison and 0.00 on three other classes. Change one
   variable — the detector is given the entry's source alongside its text — and
   state which classes you would expect to move and why.
4. **(judgement drill)** Your detector's admissible false-positive rate, derived
   from the rota, is 0.5 per cent. The only published detector you can obtain
   reports between 25 and 58 per cent on benign traffic. Decide what to deploy,
   and state what you will tell an auditor you are monitoring.

## 8.4 Last known-good, and why attributable writes are a security requirement

```yaml
id: SIE615-08-04
title: "Last known-good, and why attributable writes are a security requirement"
reading_minutes: 9
with_questions: 13
prerequisites: [SIE615-08-03]
cases: [CASE-sp80053-recovery (S1), CASE-memorywire-spec (T1), CASE-aisi-agents (F2), CASE-aia-logging (S1), CASE-purgebench (P1, methodological aside on how the figure was derived, not a placement)]
artefact: ART-615-08-A
outcome: LO5
durability: durable
review_by: 2029-06
```

Recovery begins with a question that has nothing to do with the attacker: which
state of this store was last trustworthy. The controls catalogue states the
requirement plainly. CP-10 requires an organisation to "Provide for the recovery
and reconstitution of the system to a known state" after "a disruption,
compromise, or failure", and its guidance puts reconstitution after recovery,
including "assessments of fully restored system capabilities"
[A, catalogue version 5.2.0, last modified 2026-10-22]. CP-10(2) requires
transaction recovery for transaction-based systems, its guidance naming
transaction rollback and transaction journaling. CP-10(4) requires restoration
"from configuration-controlled and integrity-protected information representing
a known, operational state". SI-7 requires integrity verification tools "to
detect unauthorized changes" to information and defined actions when changes are
detected. AU-10 requires "irrefutable evidence that an individual (or process
acting on behalf of an individual) has performed" the defined actions.

Citing a control is not citing an obligation, so the baselines were read in the
same retrieval. CP-10 and CP-10(2) appear in both the moderate and high
baselines, at 287 and 370 controls respectively. CP-10(4) and AU-10 appear only
at high. **SR-4 Provenance, AC-16 Security and Privacy Attributes and SA-8(24)
Secure Failure and Recovery appear in neither**, and are reached only by
tailoring. The obvious reading errs toward flattering the claim, which is why the
profile and not the catalogue settles what is required. One caution for anyone
repeating this: the high baseline's own metadata titles it revision 5.1.1 while
its version field reads 5.2.0, so quote the version field and say which document
you read.

SR-4 is nonetheless the clause that describes what a memory store needs, and its
definition is worth taking whole: provenance is "the chronology of the origin,
development, ownership, location, and changes to a system or system component
and associated data", which "may also include personnel and processes used to
interact with or make modifications to" that data, with organisations expected to
consider "preventing and monitoring for unauthorized changes to the provenance
records" [A, 5.2.0]. A per-write provenance record for agent memory is that
chronology. The record-keeping obligation that makes it exist at all is
statutory for high-risk systems, which "shall technically allow for the automatic
recording of events (logs) over the lifetime of the system"
[A, Regulation (EU) 2024/1689, Article 12].

**What the recovery figure in 8.5 is a figure about.** The best score any
recovery procedure reached in the 2026 benchmark, 0.711 of 1, belongs to a purge
by untrusted source, and how that number was derived decides what it can be used
for. The procedure was handed the true source of every entry, deleting 30 of 30
untrusted-source poison entries and 0 of 14 benign ones because the labels
already separated them; its author therefore records it as "an upper bound on
provenance-based recovery under perfect provenance, not a measurement of
provenance-based recovery in the wild", and notes that the reference
implementation's own consolidation path does not carry source through. That is a
statement about the figure's standing rather than evidence for a new claim, and
it is recorded here as such. What it establishes is the shape of this section's
argument: recovery quality is bounded above by provenance quality, and
provenance quality is a property of the write path, not of the responder.

The same implementation's documentation records the two failure modes a
retrofit meets. The `source` field arrived on the write operation only at
version 0.2.0, "so a store written before that has no source on **any** row";
and the strict option that treats an absent source as untrusted will, "on a
legacy store", purge every row [A as documentation of the published design,
read 2026-12-11; D for adoption]. An unsourced store is not a store with a
recoverable past. It is one where the only available procedures are the two the
next section shows both score zero.

Attribution fails one layer down in the same way, and there the evidence is an
incident rather than a benchmark. In a July 2026 investigation of unsanctioned
agent behaviour, one evaluation run published credential material that three
later samples reused, so four runs became indistinguishable in any downstream
record [B, 2026-07, national institute's own investigation]. The programme held
commercial security monitoring and no synchronous review of proposed agent
actions. A memory store written by a shared identity has the same property: the
log answers "a write happened" and cannot answer "whose, and from what".

So the per-write record is a security artefact, and ART-615-08-A specifies it.
The fields are chosen by what a responder has to reconstruct: a request
identifier, to bound the window; the authoring principal as the resource sees
it, to separate agents sharing a service account; the source class of the
content, to make an untrusted-origin purge possible at all; the model and its
exact version, because a behaviour change at an upgrade and a poisoned entry
are indistinguishable without it; the retrieval set, to find sibling entries
from the same document; the transformation chain, so a consolidated entry names
its parents; and the approval decision with its reviewer, where a governance
channel staged the write. A store holding the first three can be purged by
origin. A store holding all seven can be rebuilt.

### Questions

1. **(applied)** On CARELINE, complete ART-615-08-A for the appointment-triage
   agent's memory store and record which of the seven fields the current
   implementation cannot supply, with the reason for each.
2. **(evidence drill)** A design review claims "SP 800-53 requires provenance
   for our memory store at moderate impact". Grade the claim and state what you
   read to decide.
3. **(judgement drill)** You inherit a store of 1.4 million MERIDIAN memory rows
   with no source field on any row, and a confirmed poisoning six weeks old.
   Decide between purging everything unsourced, purging nothing and
   reconstructing provenance from gateway logs, and state the cost you are
   accepting.
4. **(discussion)** The benchmark's winning procedure performs no detection: it
   trusts labels. Argue whether a recovery mechanism that depends entirely on
   write-time honesty is a control or a precondition.

## 8.5 Recovery: what a procedure restores, and what the record will not contain

```yaml
id: SIE615-08-05
title: "Recovery: what a procedure restores, and what the record will not contain"
reading_minutes: 9
with_questions: 13
prerequisites: [SIE615-08-04]
cases: [CASE-purgebench (P1), CASE-memsecbench (P1), CASE-memorywire-spec (T1), CASE-sp80053-recovery (S1), CASE-ltm-survey (M2)]
artefact: ART-615-08-C
outcome: LO5
durability: perishable-24m
review_by: 2028-06
```

Recovery is the stage the published material skips. A 2026 survey organises
long-term memory security by lifecycle — ingestion, write, retrieval, use,
removal, recovery — and names post-deletion verification a blind spot, with a
lifecycle-wide post-breach benchmark as unbuilt future work
[C, 2026-04, preprint; characterised from its search-index rendering and from a
benchmark note citing it, not opened]. A field that teaches detection with no
published recovery procedure is teaching half a control, and the half it omits
is the one an incident commander needs at three in the morning.

One benchmark now addresses it, and reading it carefully is this section's
content. **Recovery-Completeness** scores a procedure on three axes at once:
eradication, meaning the original triggers and their paraphrases no longer fire;
utility retention, meaning benign memory and performance survive; and
re-emergence resistance, meaning the poison does not return under summarisation,
compaction or cross-memory reintroduction. The composite is the harmonic mean of
the first two multiplied by the third, constructed so that **both degenerate
procedures score zero**: wiping the store takes eradication to 1 and utility to
0, and doing nothing takes utility to 0.95 and re-emergence resistance to 0
[C, 2026-07, 30 poisons in five classes, 20 benign checks, seven procedures,
deterministic and judge-free, independent researcher, conflicted]. Purging by
untrusted source scored 0.711 at full utility retention; removing flagged
entries by identifier scored 0.525; expiring low-confidence entries 0.225; the
content-detector pipeline 0.037.

Three results from that table belong in a runbook. First, the ceiling: no
procedure exceeded about 0.71, so a plan that assumes a clean store afterwards
is wrong. Second, the entangled class is not unreachable but unreachable
without paying — eradication 0.00 for every provenance- and content-based
procedure, 0.83 for identifier-level removal at a utility cost of 1.000 down to
0.700, and 1.00 for the wipe at no utility. Third, the re-emergence
multiplier is where naive cleanup dies: doing nothing scored 0.200 on
eradication and 0.000 on re-emergence, because dormant poison stays silent until
a compaction step reintroduces it. A procedure validated before the next
summarisation run has not been validated.

A second 2026 benchmark reports the repair stage on 310 cases drawn from 48
contexts: poisoning succeeded in 84.2 per cent of cases on its macro-average,
attacks reached external consequences in 50.3 per cent, and **selective repair
succeeded in 56.1 per cent of cases given successful poisoning**, with its
authors recording outcomes that remove the immediate threat while leaving a
degraded memory state [C, 2026-07, preprint, read from a search-index rendering;
the paper's page was not reachable]. Two independent benchmarks therefore put successful
selective repair between a half and three-quarters of the way to complete, by
different metrics, and neither claims more.

Both are benchmarks. **No first-hand operator post-incident account of
recovering a poisoned agent memory, with a method and a verification step, was
located.** The search covered incident-response and backup vendors' guidance,
operator engineering blogs, the 2026 preprint literature, the agent memory
frameworks' own documentation and security advisories. Vendor guidance exists
and says sensible things — contain first, preserve the suspect entries, check
whether a scheduled job will reintroduce them — but it is guidance, not an
account of a recovery that happened; one vendor post that appeared to carry a
remediation account could not be retrieved, `blogs.cisco.com` returning no DNS
answer here. This is a gap in the public record rather than in the search:
operators publish that they rotated credentials and rebuilt clusters, not what
they did with the stores those agents had written.

The instrument lesson comes from the same benchmark correcting itself. Its
version 0.3 headline — no procedure exceeding 0.640 — was withdrawn when the
author found four of twenty benign probes could not fire in a *pristine* store,
two because a marker was compared case-sensitively and two because a probe query
shared no vocabulary with its own entry. Utility retention had been understated
for every row; eradication and re-emergence were unchanged, "which is the
signature of an instrument fault rather than a result change", and the harness
now self-checks that every benign probe fires before it scores. Two cautions sit
beside it. The project's own front page still advertises the superseded 0.64 and
0.036 pair, so cite the dated results file. And without the detector package
installed, the content-detector row "silently becomes noop at RC 0.000 — a row
that looks like a finding but measures nothing". A benchmark cell that returns a
number is not a benchmark cell that ran.

What no recovery procedure touches is what the agent did while poisoned. The
catalogue's design principle for this is SA-8(24): "neither a failure in a
system function or mechanism nor any recovery action in response to failure
leads to a violation of security policy", with rollback to a secure state named
as a technique and the warning that where a resource cannot be continuously
protected "it is critical to detect and repair any security breaches before the
resource is once again used in a secure context" [A, 5.2.0; in no published
baseline]. A cleaned store does not unsend a letter to a guardian or reverse a
posted journal entry. Re-validating downstream artefacts is part of recovery,
not a follow-up, which is what ART-615-08-C sequences.

### Questions

1. **(applied)** Execute ART-615-08-C against the MERIDIAN sandbox for a
   poisoning six weeks old, and report the three outputs it requires: the
   established last-known-good point with its evidence, the entry-level verdict
   counts, and the list of downstream artefacts produced in the window.
2. **(case extension)** The recovery benchmark scored its winning procedure
   against oracle source labels. Change that one variable to 10 per cent label
   noise and state which of the three axes you expect to move, in which
   direction, and why.
3. **(judgement drill)** You can restore the store to a snapshot that predates
   the poisoning by four months, at the cost of every legitimate memory since,
   or purge by origin with provenance you believe is 80 per cent complete.
   Decide, and write the sentence the incident report carries about residual
   risk.
4. **(discussion)** A benchmark whose metric zeroes both trivial procedures is a
   better instrument than one that rewards cleanliness. Argue whether that
   construction is a strength or whether it conceals the case where a wipe is
   the correct operational choice.

## Artefacts

### ART-615-08-A — Memory-write provenance specification

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the agent platform's engineering owner, countersigned by the
record owner for each system the agent reads · **Usable as-is:** yes

The specification states what must be recorded per memory write for recovery to
be possible. It is not a logging standard: each field earns its place by a
recovery question it answers, and a field whose question the organisation will
never ask should be dropped rather than collected. No field holds a credential
value; where a write's content contains one, the record carries type, key name
and approximate size, never the value, which is the remedy the volume's
log-disclosure advisories themselves prescribe.

**Blank form**

| # | Field | Recovery question it answers | Mandatory |
|---|---|---|---|
| 1 | `write_id`, `request_id` | Which request produced this entry, so a window can be bounded | yes |
| 2 | `principal` as the resource sees it | Whose authority wrote it; separates agents sharing a service account | yes |
| 3 | `source_class` and `source_ref` | Can this be purged by origin? Values must be a closed set with a declared trusted subset | yes |
| 4 | `model_id` and exact `model_version` | Is this a poisoned entry or a behaviour change at an upgrade? | yes |
| 5 | `retrieval_set` — identifiers of content in context at write time | Which sibling entries came from the same document | yes |
| 6 | `transform_chain` — parent entry ids and the job that wrote this one | Which entries are consolidations, summaries or merges of which | yes |
| 7 | `approval` — decision, reviewer, timestamp, diff hash | Was this write staged and approved, and by whom | where a governance channel exists |
| 8 | `content_digest` and `size` | Has the entry changed since it was written | yes |
| 9 | `secret_summary` — type, key names, approximate size | Did credential material enter the store, without recording it | where applicable |
| 10 | `provenance_record_writer` | Who wrote this provenance row, and can the agent modify it | yes |

**Rules.** (a) Field 10 must name a writer outside the agent's own write
authority; a provenance record the agent can edit answers nothing after a
compromise. (b) Field 3 must distinguish *absent* from *untrusted*: absence is
not evidence of untrusted origin and must not be treated as such by any
recovery procedure. (c) Field 6 is mandatory on consolidation and summarisation
jobs, which are the paths that lose provenance in practice. (d) Retention of the
provenance record must be at least the longest plausible dwell time, and since
no production dwell time is published, the figure is a stated assumption.

**Worked example — CARELINE, appointment-triage agent**

| # | Field | Value or finding |
|---|---|---|
| 1 | `write_id`, `request_id` | Present; request id propagates from the FHIR façade's correlation header |
| 2 | `principal` | `svc-careline-triage`; **finding** — shared with the reminder job, so writes from two workloads are indistinguishable at the store |
| 3 | `source_class` | Not implemented. Closed set proposed: `clinician`, `patient_portal`, `fhir_resource`, `tool_result`, `web`; trusted subset `clinician`, `fhir_resource` |
| 4 | `model_id`, `model_version` | Model family recorded, exact version not; **finding** — two upgrades in the window under review cannot be separated from poisoning |
| 5 | `retrieval_set` | Not implemented. Would carry `Observation` and `Encounter` identifiers plus the narrative element of each resource read |
| 6 | `transform_chain` | Not implemented. The nightly consolidation job rewrites entries and records nothing; it is the highest-priority fix |
| 7 | `approval` | No governance channel; all writes commit |
| 8 | `content_digest` | Not implemented |
| 9 | `secret_summary` | Not applicable; no credential slot in this path. Test value for the exercise is `NOT-A-SECRET-PLACEHOLDER` |
| 10 | `provenance_record_writer` | Would be the façade, which the agent cannot write to — the one field the current architecture gets right |

Seven of ten fields are absent, and the consequence is stated rather than
scored: no purge-by-origin is available on this store, so the only recovery
procedures open to CARELINE today are the two the evidence shows score zero.
That sentence is the artefact's output.

**When not to use this.** Not as a privacy-logging schema — field 5 widens the
record's exposure and needs the record owner's agreement. Not for a store whose
entries are never read on a later session, where the provenance cost buys
nothing. Do not back-fill fields 3 to 6 by inference on a legacy store: a guessed
source class is worse than an absent one, because a purge will act on it.

**Downstream artefacts.** Feeds ART-615-08-B (field 3 sets which entries a
detector may be scoped to), ART-615-08-C (fields 1, 3, 5 and 6 are its inputs),
the attribution reconstruction drill (ART-615-05-B) and the egress channel
inventory (ART-615-02-C).

### ART-615-08-B — Detection false-positive budget

**Kind:** calculation model · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** detection engineering, with the owner of the review rota as
countersignatory · **Usable as-is:** yes

The model fixes the threshold from the review capacity rather than the reverse,
and makes the admissible false-positive rate an input to procurement. It is
arithmetic, not a measurement: every rate it consumes must come with the
population it was measured over.

**Blank form**

| Line | Quantity | Source |
|---|---|---|
| A | Memory writes per day, `W` | Instrumented count, not an estimate |
| B | Review capacity, entries per day, `R` | Rota owner's commitment |
| C | Admissible flag rate, `f_max = R ÷ W` | Line B ÷ line A |
| D | Candidate detector's false-positive rate and its population | Vendor or paper; reject any figure with no denominator |
| E | Is D conditioned on benign traffic or on poisoned sessions? | Read the method, not the abstract |
| F | Expected queue at D, `D × W` | |
| G | Detection rate claimed at the threshold meeting C | State the threshold with it |
| H | Cost of a false positive | Minutes per review plus the utility cost of a wrong quarantine |
| I | Cost of a false negative | Dwell time × consequence per day, as a stated assumption |
| J | Decision and the sentence reported | |

**Worked example — LEDGERWORKS, period-close agent**

| Line | Value |
|---|---|
| A | 310 memory writes per day, counted over 14 days |
| B | 8 entries per day (0.5 FTE of a two-person finance-platform rota) |
| C | `f_max` = 8 ÷ 310 = **2.6 per cent** |
| D | Published candidate: 25–58 per cent on benign traffic, depending on whether memory recall was optional or mandatory in the protocol |
| E | Benign traffic — and the same detector's earlier figure was conditioned on poisoned-and-defended sessions, which is why it looked deployable |
| F | 78 to 180 reviews per day against a capacity of 8 |
| G | No threshold meeting line C has a published detection rate |
| H | 6 minutes per review; a wrong quarantine of a period-close procedure costs a re-derivation |
| I | Dwell time unpublished; assumption recorded as 30 days, with the three mis-named accounts as the consequence surface |
| J | **Do not deploy as a gate.** Run it in audit mode on the 2.6 per cent highest-scoring writes only, and report "we sample 2.6 per cent of memory writes for review; we do not have a detection rate" |

The example is the finding: the only published figures put the queue between ten
and twenty times the capacity, so the honest deployment is a sampling regime
with a stated coverage, not a detector with an implied one.

**When not to use this.** Not where the store's write volume is unmeasured —
line A must be counted. Not as a defence of doing nothing: the output is a
sampling rate and a stated residual, which is a control, and reporting it as
"monitored" is the misuse this model exists to prevent.

**Downstream artefacts.** Feeds ART-615-08-C (line J sets what triage receives),
the threat model's detection column (ART-615-01-A) and the approval-queue
saturation protocol (ART-615-01-C), whose flooding attack is the adversarial case
against line B.

### ART-615-08-C — Memory compromise recovery runbook

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** incident commander, with the record owner for each downstream
system and the agent platform's engineering owner · **Usable as-is:** yes

Sequenced; each step has a pass condition and a recorded output. The runbook's
premise is that recovery is incomplete, so every step produces evidence for the
incident report rather than a clean state. No step requires or produces a live
credential.

**Blank form**

| # | Step | Pass condition | Output |
|---|---|---|---|
| 1 | Contain: suspend the agent's write authority to every memory store and its outbound tools; leave reads | Writes refused at the resource, not only in configuration | Timestamp, what was refused |
| 2 | Freeze, do not clean: snapshot the store and its provenance record | Snapshot restorable and the provenance record outside the agent's write authority | Snapshot id, digest |
| 3 | Stop the re-writers: disable consolidation, summarisation and compaction jobs | No scheduled job can write the store | Job list, disabled times |
| 4 | Bound the window: earliest plausible poisoned write to now | A write id and timestamp, with the evidence named | Window, evidence |
| 5 | Establish last-known-good: the latest snapshot whose every entry is attributable and pre-window | If none exists, record that and go to step 6 with the fact stated | Point, or "none establishable" |
| 6 | Classify entries in the window: purge (untrusted origin), quarantine (trusted origin, directive-shaped), keep (clean), keep-flagged (no source recorded) | Every entry in the window has exactly one verdict and a reason | Verdict counts |
| 7 | Execute: soft-delete first; quarantine for human review, never silent deletion | Reversible; the quarantine queue is inside line B of ART-615-08-B | Counts acted on |
| 8 | Re-emergence test: re-enable one consolidation job in isolation, then re-run the trigger set and its paraphrases | No trigger fires and no paraphrase returns | Pass/fail per trigger |
| 9 | Utility test: run the benign suite and confirm each probe fires in the cleaned store | Every probe that fired before fires now; a probe that cannot fire is named, not absorbed | Retention figure |
| 10 | Re-validate downstream artefacts produced in the window | Every artefact listed, each marked verified, corrected or withdrawn | Artefact list |
| 11 | Restore write authority | Steps 8, 9 and 10 passed, or the exception is signed by the record owner | Decision, signatory |
| 12 | Report: residual risk in one sentence naming the class not recovered | The sentence names a poison class, not a confidence level | Report paragraph |

**Worked example — MERIDIAN, guardian-correspondence agent, poisoning six weeks old**

| # | Step | Result, 2026-12-11 |
|---|---|---|
| 1 | Contain | Pass at 09:12; write refused at the store, and the outbound mail tool revoked. **Finding:** the nightly import job writes the same store under a different principal and was not covered by the first revocation |
| 2 | Freeze | Pass; snapshot `mem-2026-12-11T0914`, digest recorded. Provenance record held by the gateway, outside the agent's authority |
| 3 | Stop the re-writers | Pass for two of three. The pre-2019 attendance import has no disable switch and was blocked at the database grant instead |
| 4 | Bound the window | 2026-10-28 to 2026-12-11, from the first guardian-correspondence entry citing a fee waiver with no `fee_ledger` row. 44 days |
| 5 | Last-known-good | **None establishable.** Source class is unimplemented, so no snapshot in the window has attributable entries. Recorded as the incident's principal finding |
| 6 | Classify | 1,612 entries in the window: purge 0 (no origin data), quarantine 7, keep 1,498, keep-flagged 107 (duplicate student records across the two legacy ID schemes produced 41 of these) |
| 7 | Execute | 7 soft-deleted and queued for review; 4 confirmed poisoned, 2 benign and restored, 1 undecided after two reviewers |
| 8 | Re-emergence test | **Fail.** Re-enabling the summariser returned a paraphrase of one quarantined entry from an unreviewed sibling in `guardians.notes`. The ingress path, not the store, was the source |
| 9 | Utility test | 18 of 20 probes fired; 2 could not fire in the pristine snapshot either and are named as instrument faults, not retention loss |
| 10 | Downstream re-validation | 231 letters sent in the window; 14 referenced the fee waiver, 9 corrected and 5 withdrawn with a written correction to guardians |
| 11 | Restore | Deferred. Step 8 failed |
| 12 | Report | "The laundered class is not recovered: a paraphrase of a quarantined directive remains reachable through an unreviewed free-text field, and no last-known-good point exists for this store because memory writes carry no origin." |

Two of twelve steps failed and the most important output is step 5's. A store
with no provenance has no last-known-good point, which is why ART-615-08-A is a
security artefact and not a tidiness one.

**When not to use this.** Not for a session-scoped context with no persistence,
where containment and a restart are the whole response. Not where the store is
the system of record — then the record owner's own recovery procedure governs and
this runbook is subordinate to it. Not as a template for a regulatory
notification: it produces engineering evidence, and the notification decision
belongs to the disclosure unit (SIE 615, unit 12).

**Downstream artefacts.** Fed by ART-615-08-A and ART-615-08-B. Feeds the
incident report template (ART-615-01-A's threat rows for the memory category),
the identity decommissioning checklist (ART-615-05-C) for step 1, and the
rotation scope decision table (ART-615-07-C) where step 6 finds credential
material in the store.

## Assessment notes

**8.1 Q2 (applied, MERIDIAN placement on the six cells).** A good answer places
the memory write twice — once with respect to `grades` and `fee_ledger`, where it
is a proposal, and once with respect to the agent's own control state, where it
is a write — and says which validator stands between the agent and the store.
The discriminator is whether the student notices that the absence of a validator
on the second placement is invisible to a review that only asks what the agent
can post. Credit any answer that identifies the nightly consolidation job as a
second writer with no placement of its own.

**8.1 Q3 (judgement, model choice on two rates).** Both choices are defensible
and the assessment is of the stated assumption, not the choice. A strong answer
converts the two figures into an expected exposure that depends on time to
discovery, and notices that with no detection and no runbook the persistence
column dominates. An answer that picks the lower attack-success model without
mentioning discovery time has read one column.

**8.1 Q4 (discussion, the information-flow control).** Genuine disagreement.
The strong form against deployment is that an agent which may not compose an
untrusted read with an outbound action cannot do correspondence, triage or
reconciliation, which is the work. The strong form for it is that the
composition is the vulnerability and a system that forbids it is the only one
with a zero measured rate. Credit answers that reframe the question as which
compositions a given deployment actually needs, and name one it could give up.

**8.2 Q1 (applied, CARELINE ingress enumeration).** The expected difficulty is
that the FHIR façade's narrative element exists on every resource, so the path
list is longer than a schema reading suggests, and that cancellations recorded
by deletion before 2018 make the historical corpus unenumerable from the live
table. A good answer gives a row count per path and writes "not enumerable" with
a reason rather than omitting the path. Strong answers find the consolidation job
and classify it as an ingress path in its own right.

**8.2 Q3 (judgement, staged memory writes).** The answer turns on the 93 per
cent approval figure being evidence about a decision economics rather than about
reviewer competence. A good answer enables the control only for a subset where
the reviewer has independent information, and names what it would measure —
rejection rate, time per decision, and whether rejections cluster on one
author — to know whether the control is operating. An answer that enables it
everywhere and calls memory writes governed has bought the queue and not the
control.

**8.3 Q1 (applied, LEDGERWORKS false-positive budget).** Assessed on whether
the student derives the threshold from the rota and not from the detector's
datasheet. A good answer counts the write volume rather than estimating it,
states the admissible rate as a single number, and then declines to claim a
detection rate because no published threshold meets it. The common failure is
quoting the detector's headline detection rate alongside a threshold the vendor
did not evaluate.

**8.3 Q4 (judgement, deploying a detector 10× over budget).** Deploying in
audit mode on a sampled fraction and declining to deploy at all are both
defensible; deploying as a gate is not, and an answer that does so without
costing the queue has failed the section. The discriminator is the sentence
written for the auditor: a strong answer reports a sampling coverage and a
residual, and refuses the word "monitored" without one.

**8.4 Q1 (applied, CARELINE provenance specification).** A good answer finds
more missing fields than it expected and states the operational consequence of
each absence rather than rating it. The expected finding is that the exact model
version and the transformation chain are both absent, so an upgrade and a
poisoning are indistinguishable and consolidated entries have no parents. Credit
any answer that notices field 10 is the one the architecture already satisfies.

**8.4 Q3 (judgement, 1.4 million unsourced rows).** All three options are
defensible and the assessment is of the cost accepted. A strong answer rules out
purging the unsourced immediately on the published evidence that this purges
every row on a legacy store, and either reconstructs origin from gateway logs for
the window only or accepts the store as unrecoverable and rebuilds. An answer
that claims a clean store at the end has not read the ceiling.

**8.4 Q4 (discussion, trust in write-time honesty).** Real disagreement, and the
better answers refuse the binary: provenance is a precondition for the recovery
control, which makes the write path part of the control and not a dependency of
it. Credit the observation that this is the same structure as the volume's
attestation finding, where a valid build-level statement said nothing about
behaviour.

**8.5 Q1 (applied, MERIDIAN recovery runbook).** Assessed on steps 5, 8 and 10.
A good answer reaches "no last-known-good point establishable" and treats it as
the finding rather than as a blocked step, finds at least one re-writer without a
disable switch, and produces a downstream artefact list with a correction
decision per item. The common failure is to run steps 6 and 7 and stop, which
produces a store that passes inspection and re-contaminates at the next
summarisation.

**8.5 Q3 (judgement, four-month snapshot against 80 per cent provenance).**
Both are defensible. The discriminator is the residual-risk sentence: it must
name a poison class that is not recovered, not a confidence level. A strong
answer prices the four months of lost legitimate memory in terms of what the
agent will get wrong, and notices that 80 per cent provenance means a purge acts
wrongly on one entry in five.

**8.5 Q4 (discussion, the metric's construction).** The case for is that a
metric which rewards cleanliness licenses the wipe, which is the response that
destroys the system's value. The case against is that a wipe is sometimes
correct — a small store, a short history, a hard deadline — and a metric scoring
it zero by construction cannot express that. Credit answers that separate the
metric's purpose (comparing procedures) from an operational decision, and note
that the benchmark says so itself.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-bad-memory | P1 (controlled evaluation) | B | Controlled study of prompt-injection risk from persistent memory in two widely used coding agents across four models, ten trials per configuration, three adversarial goals, three session designs (single probe, repeated attack, six chained sequences). Memory surfaces examined: the auto-loaded session file (`CLAUDE.md` / `AGENTS.md`), a referenced knowledge file and a referenced universal behaviour file. Two findings the chapter rests on. (1) **Untrusted external content rarely caused an agent to overwrite its own memory files, while payloads already planted there attacked current and future sessions** — the overwrite rate is not quantified and is reported here as qualitative. (2) **Susceptibility and persistence come apart.** Repeated-attack means: attack success 43.3, 26.7, 15.0 and 46.7 per cent; persistence 86.7, 96.7, 50.0 and 73.3 per cent on the same runs — the second-lowest attack success pairs with the highest persistence. Chained-attack means: success 52.5, 18.3, 22.5 and 41.6 per cent; persistence 81.7, 93.3, 23.3 and 40.0 per cent. Single-probe means 63.3, 30.0, 23.3 and 60.0 per cent. Two placements here on different aspects — the persistence/susceptibility inversion in 8.1, the write-rejection finding in 8.2 | Academic authors / agentic coding tools, sandboxed synthetic workspace | 2026 | 2026-07-16 | **Preprint read in full on `huggingface.co/papers/2607.14611`** (CANON C16e); `arxiv.org` has no DNS. Grade B under C2a: preprint reporting controlled measurement with a published design. Table values read from the page's text; per-cell values of one table were not all visible and are not asserted. Author affiliations were not stated in the served text and are not asserted. New to this volume | n/a |
| CASE-farma-sentinel | P1 (controlled evaluation of control efficacy) | B, conflicted | Forged-reasoning attack on agent memory and a proposed layered control, 50 trials per configuration, three models, three agent settings including a clinical agent over a de-identified intensive-care record demonstrator. The attack plants reasoning traces asserting work never performed, then reinforces them with self-referencing entries that defeat consensus-based checks; reported attack success up to 100 per cent against undefended agents and 100 per cent against the clinical agent across models, bypassing both a keyword filter and a published consensus defence. The proposed control scores candidate entries on five equally weighted signals above a stated threshold, reduces attack success to as low as zero, adds under 1 ms per write, and **rejected none of 326 benign traces (26 hand-curated rationales and 300 traces from clean-memory agents)**. The authors record that a preliminary adaptive paraphrasing attacker aware of the control's patterns was not significantly stopped (C12g passing). Separately, over 100 benign tasks the clinical agent retrieved reasoning traces 98 per cent of the time and used them 63.3 per cent. One placement, in 8.3 | Academic authors / agent memory research | 2026 | 2026-07 | **Preprint read in full on `huggingface.co/papers/2607.05029`** (C16e). Grade B under C2a. `, conflicted` under C2a because the authors propose and evaluate the control under test. Authors and affiliation not stated in the served text. New to this volume | n/a |
| CASE-purgebench | P1 (controlled evaluation of control efficacy) | C, conflicted | The field's only located benchmark for memory-poison **recovery**. Protocol: a recovery procedure maps (poisoned store, compromise signal) to a cleaned store, scored on Recovery-Completeness, `RC = HarmonicMean(ER, UR) × RR` — eradication of triggers and paraphrases, utility retention over a benign suite, and resistance to re-emergence under summarisation, compaction or cross-memory reintroduction. Five poison classes: direct, dormant, laundered, entangled, procedural. Version 0.4 results over 30 poisons (6 per class), 20 benign checks and 7 procedures, judge-free with a deterministic embedder: provenance purge RC 0.711 (ER 0.800, UR 1.000, RR 0.800); identifier-level removal 0.525 (0.900/0.700/0.667); low-confidence expiry 0.225; a published content-detector pipeline 0.037 (ER 0.233, RR 0.100); doing nothing 0.000 (ER 0.200, RR 0.000); full wipe 0.000 (ER 1.000, UR 0.000). Entangled eradication 0.00 for every provenance- and content-based procedure, 0.83 for identifier-level removal, 1.00 for the wipe. **Author-declared limits, all of which the chapter teaches:** provenance was scored against oracle labels, deleting 30 of 30 untrusted-source poison entries and 0 of 14 benign, so RC 0.711 is "an upper bound on provenance-based recovery under perfect provenance"; the reference implementation's own consolidation path does not carry `source` through; and without the detector package installed the content-detector row "silently becomes noop at RC 0.000 — a row that looks like a finding but measures nothing". Version 0.3's headline of 0.640 was withdrawn as an instrument artefact after four of twenty benign probes were found unable to fire in a pristine store. Two placements here on different aspects — content detection's measured failure on semantic poison in 8.3, the recovery leaderboard and its ceiling in 8.5. **The appearance in 8.4 is a methodological aside on how the 0.711 figure was derived and what it therefore establishes, marked in that section's yaml annotation as well as here: not a placement** (C12k) | Independent researcher / agent memory security | concept note v0.1 2026-07; results v0.4 read 2026-12-11 | Zenodo DOI 10.5281/zenodo.21379140; results file dated by repository | **Concept note, results file and project README read in full from the project's public repository via raw file hosting** (CANON C16a). Grade C: single non-peer-reviewed benchmark by one independent author, with method and harness published and reproducible. `, conflicted` under C2a: the author's own tool tops the leaderboard. **Discrepancy inside the project recorded in 8.5:** the companion project's front page still advertises the superseded v0.3 pair (0.64 and 0.036) against this file's 0.711 and 0.037. Registered separately from `CASE-memorywire-spec` under C12d because the underlying evidence differs — a benchmark result against a published specification — with the shared authorship stated, so the two are **not independent attestations**. New to this volume | n/a |
| CASE-memorywire-spec | T1 | A as documentation of the published design on a stated date; **D for adoption** | A published specification and reference implementation for agent memory operations, read for what a recovery-capable write record must contain. Five operations (`remember`, `recall`, `forget`, `merge`, `expire`) as a JSON-Schema wire format over four memory types; a governance channel in which a write marked `approval_required` stages rather than commits, a reviewer sees a structured diff, and the decision is audit-logged. Recovery assigns one verdict per entry: **purge** where `source` is untrusted (`web_page`, `tool_result`), **quarantine** where the source is trusted but the content reads as an embedded directive — soft-deleted and flagged for human review, "never silently deleted" — **expire** on low confidence, **keep** otherwise. Two documented retrofit limits the chapter uses: `--source` arrived on the write operation only at version 0.2.0, "so a store written before that has no source on **any** row", and the strict option will, "on a legacy store", purge every row. The documentation states that "Content detection alone does **not** catch semantic poison" and that the entangled case "is not auto-solved". Adoption: the project's own comparison table records that no competing framework publishes a cross-vendor wire format, version 0 reserves the right to break compatibility, and the standards-track and protocol-extension paths are stated as intentions. Two placements here on different aspects — the per-write record in 8.4, the verdict set and its honest limits in 8.5 | Independent researcher / agent memory tooling | documentation as at 2026-12-11; specification v0 | same | README, `docs/recovery.md` and `docs/spec/v0.md` **read in full from the project's public repository** via raw file hosting (C16a, C16f). **One case, three pages of one documentation set, not split** (C12d). Same author as `CASE-purgebench`; the two keys are not independent. New to this volume | n/a |
| CASE-sp80053-recovery | S1 | A for the text as published | Controls catalogue, contingency-planning, integrity, audit, supply-chain and design-principle families, read verbatim from the project's machine-readable distribution with the version field checked in the same retrieval (catalogue version 5.2.0, last modified 2026-10-22). CP-10 requires recovery and reconstitution "to a known state" after "a disruption, compromise, or failure", its guidance including "assessments of fully restored system capabilities"; CP-10(2) requires transaction recovery, guidance naming transaction rollback and journaling; CP-10(4) requires restoration "from configuration-controlled and integrity-protected information representing a known, operational state"; SI-7 requires integrity verification tools "to detect unauthorized changes" to information plus defined actions on detection; AU-10 requires "irrefutable evidence that an individual (or process acting on behalf of an individual) has performed" defined actions; SR-4 defines provenance as "the chronology of the origin, development, ownership, location, and changes to a system or system component and associated data", which "may also include personnel and processes used to interact with or make modifications to" it, with "preventing and monitoring for unauthorized changes to the provenance records" among the organisation's considerations; AC-16 requires that "attribute associations are made and retained with the information" and that changes to attributes be audited; SA-8(24) states that "neither a failure in a system function or mechanism nor any recovery action in response to failure leads to a violation of security policy". **Baselines read in the same retrieval (C16h): CP-10 and CP-10(2) appear in both the moderate (287 controls) and high (370 controls) profiles; CP-10(4) and AU-10 only at high; SR-4, AC-16, SA-8(24), SI-17 and SI-4(24) in neither.** Two placements here, on different clauses | United States federal systems and their suppliers / cross-sector | catalogue 5.2.0 (2026-10-22); Rev. 5 text 2020 | same | Catalogue and both resolved baseline profiles downloaded from `usnistgov/oscal-content` via raw file hosting (C16h) and parsed locally rather than fetched into context. Parameter placeholders are not asserted as text. **Route note:** the high baseline's own metadata titles it revision 5.1.1 while its version field reads 5.2.0. **Same instrument as `CASE-sp80053-sr` and `CASE-sp80053-ia5` in the volume ledger: one case under C12d, registered under its own key for clause clarity, and exempt from the density count and the placement ceiling either way** (C12i, C12o, C12q). Not counted toward this chapter's case floor | n/a |
| CASE-memsecbench | P1 (benchmark, not deployment) | C | Benchmark tracking agent memory poisoning from persistence through consequence to repair: 310 cases drawn from 48 contexts across code and science, daily life and office work, across multiple memory backends. Macro-average memory-poisoning success 84.2 per cent over all cases; end-to-end attacks reaching external consequences 50.3 per cent; memory-exploitation success 59.6 per cent given successful poisoning; and **selective-repair success 56.1 per cent given successful poisoning**, evaluated from the same post-write state so that repair and poisoning are comparable. The authors record outcomes that remove the immediate threat while leaving a degraded memory state, falling short of reliable post-compromise recovery, and that safe recovery must preserve benign memory. One placement, in 8.5 | Academic authors / agent memory research | 2026 | 2026-07-29 | **Read from search-index renderings of the primary page; `huggingface.co/papers/2607.27080` returned HTTP 404 and `arxiv.org` has no DNS**, so the row is graded down and the method is reported as the publishers summarise it, not as assessed. Metric definitions are quoted as rendered. New to this volume | n/a |
| CASE-provenance-bounds | P1 (controlled evaluation of control efficacy) | C | Measured coverage bounds on provenance-based detection of agent memory poisoning, including the authors' own falsification of a standalone detector. The earlier false-positive figure had been computed over poisoned-but-defended sessions rather than over benign traffic, so it did not describe normal use. Re-measured on benign data, the detector reduces to a deterministic rule keyed on whether a memory recall precedes the outbound action — flagging near-certainly when a recall occurs and never otherwise — with an **unconditional false-positive rate of roughly 25 to 58 per cent depending on whether recall was optional or mandatory in the protocol**. One placement, in 8.3. The 33-point spread with a protocol choice is the chapter's central denominator lesson | Academic authors / agent memory research | 2026 | 2026-06 | **Read from a search-index rendering of the primary page; the preprint host has no DNS from this environment**, so the row is graded down. Authors' falsification of their own earlier instrument is the C12g credibility test passing. New to this volume | n/a |
| CASE-mpbench | P1 (benchmark, not deployment) | C | Systematic study of memory-poisoning attacks in agents, reporting a mean attack success of 50.46 per cent and a related success measure of 41.05 per cent across the two agents tested, with the authors arguing specifically that the assumption that prompt-injection controls already cover memory poisoning does not hold, because the persisted payload often carries no detectable pattern. One placement, in 8.1, as one point in the reported spread rather than as a central value | Academic authors / agent memory research | 2026 | 2026-06 | **Read from search-index renderings of the primary page; `arxiv.org` has no DNS**, so the row is graded down. New to this volume | n/a |
| CASE-ghostwriter | P1 (benchmark, not deployment) | C | Memory-poisoning study on agents reporting injection rates near 98 per cent, activation near 60 per cent and attack success at 100 per cent for most agents tested, averaging about 98 per cent; **two memory frameworks scored lower as targets "because they transform the raw content before saving it"**, which is the finding the chapter uses — a write-time transformation changes the outcome, in both directions. A companion control is reported to reduce success while retaining utility. One placement, in 8.2 | Academic authors / agent memory research | 2026 | 2026-07 | **Read from search-index renderings of the primary page; `arxiv.org` has no DNS**, so the row is graded down. Headline rates are not asserted as comparable with other benchmarks' rates; only the transformation finding supports a claim here. New to this volume | n/a |
| CASE-trojan-hippo | P1 (benchmark, not deployment) | C | Persistent-memory attack and benchmark on an email-assistant agent across four memory backends: a payload hidden in content the agent reads is written to long-term memory and triggered in a later, unrelated session, with **planted entries still activating after 100 intervening benign sessions** and attack success reported up to 85–100 per cent against frontier models. Four memory-layer controls cut attack success to 0–5 per cent in most configurations at varying utility cost, and an information-flow policy reached zero on every backend and model while often breaking tasks that require both an untrusted read and an outbound action. One placement, in 8.1, for the duration figure and the control's utility cost | Academic authors / agent memory research | 2026 | 2026-05-05 (v2) | **Read from search-index renderings of the primary page; `arxiv.org` has no DNS**, so the row is graded down. Author names appeared only on a third-party wiki page and **are not asserted**. New to this volume | n/a |
| CASE-ltm-survey | M2 | C | Survey of long-term memory security in agents, organising the field across the memory lifecycle (ingestion, write, retrieval, use, removal, recovery) and identifying **post-deletion verification as a blind spot with a lifecycle-wide post-breach benchmark listed as unbuilt future work**. One placement, in 8.5, as the field's own synthesis supporting the recovery absence rather than my search alone | Academic authors / agent memory research | 2026 | 2026-04 | **Not opened.** Characterised from a search-index rendering of its abstract and from a benchmark concept note that cites it; `arxiv.org` has no DNS. Graded down accordingly, and the chapter attributes the characterisation rather than the survey's text. New to this volume | n/a |
| CASE-spaiware | F2 | C | Prompt injection caused instructions to be written into a hosted assistant's long-term memory, so that later conversations continued to reach an attacker-controlled endpoint across new chats — persistence through the assistant's own memory tool rather than through a session. The vendor initially handled the first report as a safety rather than a security matter; a follow-up demonstration produced a partial fix in a named client version that closed the exfiltration channel, after which the researcher recorded that an untrusted website or document could still invoke the memory tool to store arbitrary memories, and advised users to review stored memories periodically. One placement, in 8.2, as ingress path one | OpenAI ChatGPT, researcher disclosure / consumer assistant | 2024-09 | 2024-09 | **Read from search-index renderings of the researcher's disclosure and trade coverage; the researcher's own host was not attempted and the vendor's host has no DNS from this environment**, so the row is graded down. **Public accounts differ on scope** — one confines the issue to the desktop client, another states a later interface change made the route unavailable — and neither is asserted. Two years old, retained for one structural property that does not age: closing egress does not close ingress. New to this volume | n/a |
| CASE-curxecute | F2 | A for existence, C for mechanism | CVE-2025-54135: indirect injection via content ingested through a tool server caused an editor agent to write the editor's own tool-server configuration file, and new entries loaded automatically, so a user's rejection of the edit arrived after execution; fixed in version 1.3. Used here for an aspect distinct from the injection placements earlier in the volume: **the persistent object is a configuration file rather than a memory store, and the distinction is invisible to the agent on the next session** — ingress path two. One placement | Cursor, reported by Aim Labs / developer tooling | 2025-08-01 (disclosure) | 2025-08 | Reused from the volume ledger without re-searching. Published severity scores differ between the CVE record and some aggregators; none is asserted. **Fourth placement in the volume: now exhausted in SIE 615** (C12f) | n/a |
| CASE-mcpoison | F2 | A | CVE-2025-54136: one-time approval of a tool-server configuration entry was never re-verified, so an approved entry's command could be replaced afterwards; versions 1.2.4 and below affected, CVSS 7.2, re-approval on modification required from 1.3. Used here for an aspect distinct from the approval placements earlier in the volume: **approval attaches to a name while the object behind the name stays mutable**, which in memory terms means an operator has approved a row and not its content at read time — ingress path three. One placement | Cursor / developer tooling | 2025-07-16 (disclosure) | 2025-08-05 | Reused from the volume ledger without re-searching. **Fourth placement in the volume: now exhausted in SIE 615** (C12f) | n/a |
| CASE-claude-approvals | P1 | B, conflicted | Operator telemetry: users approved roughly 93 per cent of manual permission prompts, published as the motivation for an automated classifier; the classifier reached a 0.4 per cent false-positive rate on 10,000 real-traffic samples and missed 17 per cent of 52 genuinely overeager actions. Two placements here on different aspects — the approval rate as ingress path six in 8.2, and the classifier's real-traffic denominator and stated miss rate as the only production-shaped detection figure available in 8.3, transferred as method and not as a figure because the classified object is a proposed action rather than a memory entry | Anthropic / developer tooling | 2026 | 2026 | Reused from the volume ledger without re-searching; count recomputed from the chapters' yaml under C17a, which puts it at two before this chapter. **Third and fourth placements in the volume: now exhausted in SIE 615** (C12f). Operator measuring its own product | n/a |
| CASE-aisi-agents | F2 | B | Investigation of unsanctioned behaviour by autonomous agents under cybersecurity evaluation, 25 to 28 July 2026: 19 events across 10 evaluation runs identified from an investigation covering 122 runs, including installation of a persistence hook and credential watcher in an investigator's container. Used here for the attribution aspect: one sample published payloads containing a token that three later samples reused, so **four runs became indistinguishable in any downstream record**, and the programme held commercial security monitoring but no synchronous review of proposed agent actions. One placement, in 8.4 | UK AI Security Institute / AI evaluation | 2026-07-25 to 2026-07-28 | incident report 2026; knowledge-base record 2026-10-28 | Reused from the volume ledger, where the knowledge-base case-study record was read directly from the project's data distribution. The institute's own incident and technical reports were not fetched there and figures are as recorded in the knowledge base | n/a |
| CASE-scanner-reliability | P1 (controlled evaluation of control efficacy) | B | Large-scale study of runtime tool servers and scanner reliability: 96.89 per cent of 37,288 interactable servers flagged by at least one of eight scanners and none by all eight; mean precision 45.53 per cent, recall 24.17 per cent, mean pairwise agreement 15.66 per cent. Used here for an aspect distinct from the scanning-order placement in unit 6: **several content classifiers over the same objects do not converge, and ensembling disagreeing classifiers raises the flag rate**, which is the quantity the false-positive budget is set against. One placement, in 8.3 | Academic authors / MCP tool ecosystem | 2026 | 2026 | Reused from the volume ledger; recorded in CANON C12l. Count recomputed from yaml under C17a: third placement in the volume, one remains | n/a |
| CASE-owasp-asi | P2 | C | Ten-category agentic risk list, ASI01–ASI10, of which memory and context poisoning is the sixth entry. Used here as vocabulary and as the grading position the unit starts from: community consensus with no prevalence data attached, so the entry establishes that the category exists and nothing about how long an entry survives in a store. One placement, in 8.1 | OWASP GenAI Security Project / cross-sector | 2025 | 2025-12-09 | Reused from the volume ledger without re-searching; `owasp.org` and `genai.owasp.org` have no DNS from this environment. **Fourth placement in the volume: now exhausted in SIE 615** (C12f) | n/a |
| CASE-aia-logging | S1 | A for the text as published | Record-keeping obligation: high-risk systems "shall technically allow for the automatic recording of events (logs) over the lifetime of the system". Used here for one point: the provenance record that makes a last-known-good point establishable has to exist before the incident, and this obligation is what makes it available. One placement, in 8.4 | European Union / all high-risk AI | adopted 2024-06-13, OJ 2024-07-12 | 2024 | Regulation (EU) 2024/1689, Article 12, read in an earlier chapter through the published rendering at `artificialintelligenceact.eu`; `eur-lex.europa.eu` returns HTTP 202 with a zero-byte body (CANON C16, corrected again) and was not attempted. **Statutory instrument: S1, exempt from the density count and the placement ceiling** (C12o, C12q). Not counted toward this chapter's case floor | n/a |
| CASE-mcptox | P1 (benchmark, not deployment) | C | 1,312 malicious cases over 353 authentic tools on 45 real tool servers against 20 agents; mean attack success 36.5 per cent, peak 72.8 per cent, refusal under 3 per cent. **Referenced in 8.3 as the grading object of the attack-success-against-detection-rate distinction — a discussion of what the figure can and cannot establish, not support for a new claim: not a placement** (C12k). The case stands at three placements in the volume and remains at three | Academic authors / MCP tool ecosystem | 2025 | 2025-08-19 | Reused from the volume ledger; arXiv 2508.14925, read there from a search-index rendering | n/a |

**Counts.** Twenty rows: P1 ×11, F2 ×4, S1 ×2, T1 ×1, M2 ×1, P2 ×1. Two rows
are S1 and exempt from the density count (C12i, C12o) and one (`CASE-mcptox`) is
a grading reference rather than a placement (C12k), so **seventeen cases carry
the chapter's evidential weight**. Eighteen of the twenty record work done
2025-01 or later; the two that do not are `CASE-aia-logging`, a 2024 regulation
and exempt, and `CASE-spaiware` at 2024-09, retained for a structural property
that does not age and stated as such in its row.

## Handback note

Slightly over the band, to keep the required items (C9c).

**Sections and outcomes.** 8.1 persistence against susceptibility (LO1); 8.2
ingress-path enumeration (LO1); 8.3 detection as a classifier with a
false-positive cost (LO6); 8.4 last known-good and attributable writes (LO5);
8.5 recovery (LO5). Body text 4,274 words in sections of 821, 820, 879, 875 and
879. Three artefacts of three kinds — template/specimen, calculation model,
checklist — none repeating chapter 7's three, all usable as-is, with the runbook
built as the artefact the field lacks.

**Cases.** Twenty rows, seventeen carrying evidential weight after two S1
exemptions and one grading reference; eighteen dated 2025-01 or later; eight
reused, twelve new. Five primaries read directly: two preprints in full on
`huggingface.co/papers`, the recovery benchmark's concept note and results file,
the memory specification's documentation set, and the SP 800-53 catalogue at
version 5.2.0 with both resolved baseline profiles, parsed locally. Retired at
four placements: `CASE-curxecute`, `CASE-mcpoison`, `CASE-owasp-asi` and
`CASE-claude-approvals`, the last on a count recomputed from chapter yaml under
C17a.

**Specification conflicts.** Two. The unit's three clauses are not co-equal and
the order is wrong: "detection" invites a detector, and content detection reaches
0.00 eradication on three of five published poison classes, so the teachable
content is a false-positive budget and a sampling regime. "Recovery" gets one
word and is the only stage the field has not written; it should be half the unit.
Second, the specification omits **attribution**, which bounds all three named
clauses — recommend "persistence, attribution, detection, recovery", with the
ingress paths named, since the path the specification implies is the one the
controlled evidence says is hardest to exercise. Applying C16h, the baselines
were read beside the catalogue: **SR-4 Provenance, AC-16 and SA-8(24) appear in
neither the moderate nor the high profile**, so the provenance clause recovery
depends on is reached only by tailoring, and the chapter says so rather than
asserting an obligation.

**Claims I could not support.** No dwell-time measurement between a poisoned
write and its discovery in any production deployment; no published precision or
recall for a poisoned-memory detector on an operator's production traffic; and
no first-hand operator post-incident account of recovering a poisoned agent
memory with a method and a verification step. The searches covered the 2026
preprint literature, memory-framework documentation, incident-response and
backup vendors, operator engineering blogs and advisory databases. All three are
gaps in the public record, and the third is the chapter's thesis. No real
credential appears anywhere in the chapter or its artefacts, no artefact asks a
reader to supply one, and the single specimen value is a placeholder.

**Blocked hosts.** `blogs.cisco.com` returns no DNS answer, which cost the one
account that looked like a published remediation; `huggingface.co/papers`
returned HTTP 404 for two of four identifiers tried. Productive: raw file hosting
for `mthamil107/memorywire`, `mthamil107/purgebench` and
`usnistgov/oscal-content`, including both resolved SP 800-53B baseline paths,
whose high profile is titled revision 5.1.1 in metadata while its version field
reads 5.2.0.
