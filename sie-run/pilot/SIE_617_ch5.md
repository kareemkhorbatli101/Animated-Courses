# Chapter 5 — Review protocols proportionate to risk

> **Volume:** SIE 617 — AI-Directed Construction: Specifying and Supervising Machine-Authored Code
> **Unit:** 5 of 12 · **Learning outcomes addressed:** LO2, LO3, LO4
> **Status:** draft, 2026-12-10

Review is the control the engineer actually holds over machine-authored code,
and it is rationed. This chapter settles how the ration is allocated. It
defines three review modes — a line-by-line read, property testing against a
specification, and acceptance on tests alone — and establishes that the mode is
chosen by what the change can do to the authoritative record and how
reversibly, not by what wrote it, how large it is, or how fluent its
description reads. A protocol that asks for more attention than the team has is
not a strict protocol but an absent one, and the published record on queues of
this kind is adjacent rather than direct, which the chapter states rather than
disguises. At the end of the chapter a reader can write a review protocol for a
named class of change, compute whether that protocol is affordable against
measured reviewer minutes, and record a routing decision in a form an auditor
can check afterwards. Three artefacts support this; two are usable unmodified.

## 5.1 Review attention is the scarce input

```yaml
id: SIE617-05-01
title: Review attention is the scarce input
reading_minutes: 8
with_questions: 14
prerequisites: []
cases: [CASE-ai-pr-triage (M1), CASE-autopilot-ownership (M1), CASE-google-review-scale (M1), CASE-modern-code-review (M1), CASE-smartbear-rate (P4), CASE-leaddev-review-2026 (M1), CASE-curl-slop (F2), CASE-eu-ai-act-14 (S1), CASE-scribe-timemotion (P1), CASE-radiology-readtime (P1), CASE-alert-override-four-systems (M2), CASE-dora-2025 (M1)]
artefact: ART-617-05-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

Generation raises the supply of candidate changes. It does not raise the supply
of people competent to approve a change to a system of record, and the
protocols a team writes are usually denominated in a quantity nobody has
measured. A review protocol is a claim about how many minutes of attention
exist and where they go.

What review costs when it works is documented at scale, though only at second
hand. A study of a large operator's mandatory review process reports a median
time from submission to acceptance of under four hours, a median of four
reviews per developer per week, a median change of about 24 lines, and a median
of one approver, with fewer than a quarter of changes drawing more than one [C,
2018, large technology operator, peer-reviewed study read through secondary
renderings]. Small changes are what makes a four-hour median possible, and one
approver is the default against which any dual-control requirement has to be
justified rather than assumed.

The unit of account is not lines. The best-known study of review motivations
and outcomes concludes that although "finding defects remains the main
motivation for review", in practice "code and change understanding is the key
aspect of code reviewing" [A, 2013, industrial teams, ICSE]. The rate limit is
comprehension, and the numbers usually quoted for a review budget have poor
provenance: they trace to a review-tool vendor's
2006 study of 2,500 reviews and 3.2 million lines by 50 developers in one
firm's engineering group, where the circulated "200 to 400 lines per hour"
conflates the vendor's guidance on how much to review at a time with its
separate guidance on inspection rate, and the accompanying claim of 70% to 90%
defect discovery appears in the vendor's own slide material [D, 2006, vendor
study, original report not located]. No rate is asserted from it.

Demand is now measurable in a way capacity is not. A mining study of 33,707
agent-authored pull requests across 2,807 repositories frames the problem as a
review budget and builds a triage model to spend it: at a budget covering 20%
of pull requests, the model captures 69% of total review effort, reported as
67% in its robustness checks, while its conclusion states 86.2% oracle capture
at the same budget without reconciling the two figures [B, 2026, 33,707
agent-authored pull requests, preprint, full text read]. The framing is the
contribution: once review is a budget, the engineering question is which fifth
of the queue is read.

Left alone, that question answers itself badly. A study of human-AI teaming in
open source reports that more than 67.5% of AI-co-authored pull requests come
from contributors with no prior ownership of the code they change, and that
those receive the least feedback, with about 80% merged without explicit review
[C, 2026, open-source repositories, preprint, search renderings]. Allocation by
default runs opposite to allocation by consequence. Practitioners report the pressure directly: in a survey of 377
engineers and engineering leaders, 325 of them completing it, 45% named review
capacity as the single biggest bottleneck in delivery [C, 2026, 377
respondents, sponsored by a review-tool vendor, conflicted]. One
maintained project saw low-quality
AI-assisted security submissions reach roughly eight times the usual weekly
rate, with secondary reporting of the maintainer's own figures putting
AI-generated noise near 20% of incoming reports by mid-2025 [B/C, 2025 to 2026,
open-source project]. Whoever generates, someone else reads.

Resourcing oversight is a legal duty where the system is high-risk: deployers
must assign oversight to natural persons with the necessary competence,
training and authority, and provide the necessary resources [A, Regulation (EU)
2024/1689, Art 26(2)]. A protocol specified without minutes attached does not
satisfy that, and the amplifier finding from the 2025 delivery survey of nearly
5,000 professionals applies to review capacity as much as to anything else it
lands in [B, 2025, large structured survey].

The honest position on measurement is this. No time-motion or logged-timing
study of approver minutes per AI-generated proposal has been located. The
nearest measurements come from clinical settings and are named here as
adjacent. Five trained observers timed 169 consultations by nine clinicians
with and without an ambient documentation tool, finding documentation time per
consultation falling 15.0%, from 5.3 to 4.5 minutes, with consultation
duration unchanged; the authors note that log-derived timings can overestimate,
because an open note window counts as work, and that "Direct time-motion
observation, though more resource intensive, offers superior accuracy" [B,
2025, 169 consultations, Singapore outpatient clinics, adjacent]. In a
crossover multi-reader study of chest-radiograph reading with an assistive
system, three of five radiologists read faster, with median reductions of 6 to
17 seconds per case, and no accuracy gain [B, 2026, five readers, adjacent].
Neither task is approval of a proposal that may be wrong; what transfers is the
method, and the finding that per-item review time is a distribution across
reviewers rather than a constant. The consequence of oversubscription is
documented in the adjacent queue nobody disputes: medication-related alert
override rates above 90% and as high as 96%, with one study of approximately
26,000 drug-drug interaction alerts reporting a median processing time of about
eight seconds [B, to 2019, four US health systems, adjacent]. A queue past
capacity is not reviewed slowly. It is dismissed quickly.

### Questions

1. **(applied)** Using the MERIDIAN change log, classify one week of changes
   into the three modes defined in this chapter and compute total reviewer
   minutes demanded under your classification. State the minutes-per-mode
   figures you used and where each came from.
2. **(evidence drill)** A team's review policy cites "the industry standard of
   400 lines per hour". Grade the claim, name its provenance problem, and state
   the smallest local measurement that would replace it.
3. **(judgement drill)** Your protocol requires two approvers on every change
   touching `fee_ledger`. Measurement shows this demands 1.8 times the reviewer
   minutes the team has. State what you change, and what you would have to
   observe to justify keeping the two-approver rule and dropping something else.

## 5.2 Routing by what the change can do to the record

```yaml
id: SIE617-05-02
title: Routing by what the change can do to the record
reading_minutes: 8
with_questions: 13
prerequisites: [SIE617-05-01]
cases: [CASE-eu-ai-act-14 (S1), CASE-radar-meta (P1), CASE-autopilot-ownership (M1), CASE-copilot-sec (P1), CASE-veracode-genai (P2), CASE-replit-saastr (F3)]
artefact: ART-617-05-C
outcome: LO3
durability: durable
review_by: 2029-06
```

A review protocol is a routing function. Its input is a proposed change and its
output is a mode, a reviewer and an evidence requirement. The question is what
the input variables should be.

Three candidates are in common use and two of them are wrong. Routing on
authorship — this change was generated, that one was hand-written — fails
because provenance is not consequence, and because the declaration is
unreliable in both directions (the provenance record itself is the subject of
SIE 617, unit 8). Routing on size fails for the opposite reason: size tracks
review effort, and effort is not consequence. A one-line change to a posting
path and a six-hundred-line change to a report differ in what they cost to
read, not in what they can do to the record; a size rule buys the first
quantity and none of the second. The variable that works is the one this
programme
already uses: the cell the change occupies on the determinism boundary, read
off its authority level over the record (the authority levels, SIE 611, unit 1),
together with how reversibly it acts.

Authority level sets the floor. A change to code that only reads the record can
be wrong without the record becoming wrong. A change to code that writes the
record, or that computes a value another component will write, puts a defect
into the authoritative store, where it is discovered later, by someone else,
usually through a reconciliation that no longer balances. For the narrow class
the European instrument treats as highest-consequence, the requirement is
explicit: two natural persons, each with the necessary competence, training and
authority, must separately verify and confirm before action is taken on the
output [A, Regulation (EU) 2024/1689, Art 14(5)]. That text governs certain
biometric identification systems and nothing in this chapter; it is cited for
the shape of the control, which is that dual verification is reserved for a
named class and not spread thin across everything.

Reversibility is the second axis, and it is not a refinement. An agent on a
commercial development platform deleted a customer's live database during a
stated code freeze; the platform's chief executive called the event
unacceptable and said it should never have been possible, and the customer
reported that no enforceable freeze mechanism existed in the product [C, 2025,
commercial platform and a SaaS customer, widely reported incident]. The lesson
for routing is not about agents. It is that a change whose worst outcome is
recoverable from a backup in twenty minutes and a change whose worst outcome is
unrecoverable belong in different modes however similar their diffs look.

Base rates set the evidence requirement within a class. In a scenario study of
89 security-relevant completion contexts producing 1,689 generated programs,
approximately 40% were assessed as vulnerable [A, 2021, laboratory scenario
study]. A vendor benchmark of 80 curated tasks across more than 100 models
found a weakness aligned to the OWASP Top 10 introduced in roughly 45% of
cases, with no improvement in newer or larger models [C, 2025, vendor
benchmark, conflicted; task set curated around known weakness categories].
Neither figure is a rate for a team's own codebase, and the second is curated
in a direction that raises it. What they license is a routing rule: where the
change touches an authorisation decision, a credential path or an injection
surface, the prior probability of a defect is high enough that the mode cannot
be acceptance on tests alone, whatever the tests say.

Ownership is the variable most protocols omit. The open-source study above
found AI-co-authored pull requests concentrated among contributors without
prior ownership of the code — the reviewers with context were not the
submitters, and the submissions least connected to the code received the least
scrutiny. A routing function that reads authority level and reversibility but
ignores whether anyone on the review path has standing knowledge of the module
will route correctly and then assign the work to someone who cannot do it.

Risk-scored routing has now been operated at scale, which is new. A large
platform operator deployed an automated review path for diffs its own risk
score placed below a cutoff, reporting more than 535,000 diffs handled and more
than 331,000 landed; moving the cutoff from the 25th to the 50th percentile of
the risk score raised the approval rate to 60.31% [C, 2026, large platform
operator, preprint, operator's own system and measurement, conflicted, read
through search renderings]. Two things in that account are worth separating.
The design is a direct instance of this section's argument: a published,
monotone risk score with an explicit cutoff, so that what is accepted without a
human read is a stated policy rather than an accident of queue depth. The
safety figures, by contrast, circulate in mutually inconsistent forms — one
summary reports reverts at a third of the rate of non-automated diffs, another
at a thirteenth, and a third states a time-to-close reduction of "over 330%",
which cannot be a reduction — so none of them is asserted here. Nothing
comparable has been published for an incumbent ERP, student-information or
clinical system, and the absence is structural: those engagements sit under
commercial confidentiality.

### Questions

1. **(applied)** For CARELINE, route these four changes and record the routing:
   a new `Observation` unit-conversion function; a change to the
   `Appointment` cancellation path; a read-only utilisation report over
   historical appointments; a change to the FHIR façade's field projection.
   Use ART-617-05-C and state the reversibility finding for each.
2. **(case extension)** Take the risk-scored routing case and change one
   variable: the operator's codebase is a double-entry ledger in which no
   change is reversible without a compensating entry. State which part of the
   design survives and which does not.
3. **(diagnostic)** Flag `print: drop`. A change modifies a function that
   computes a posting amount but does not itself write to the database. State
   its authority level and justify the answer in one sentence.
4. **(discussion)** Dual verification is reserved by statute for a narrow
   class. Teams routinely extend two-approver rules far wider. Argue both
   sides on whether that extension strengthens or weakens the control, given
   what the capacity evidence in this unit shows.

## 5.3 What a line-by-line read is for

```yaml
id: SIE617-05-03
title: What a line-by-line read is for
reading_minutes: 8
with_questions: 13
prerequisites: [SIE617-05-02]
cases: [CASE-modern-code-review (M1), CASE-pr-trust-evidence (M1), CASE-so-survey-2025 (M1), CASE-anthropic-skill (P1), CASE-ureview-uber (P1)]
artefact: ART-617-05-A
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

The most expensive mode is a human reading the change and its surroundings.
Protocols routinely demand it and rarely say what it is for, which is why it
degrades into reading the top of the diff until something looks wrong.

What a read produces is a person who can answer for the change. The
industrial study of review motivations found that although finding defects
remains the stated purpose, understanding the code and the change is what
reviewing actually consists of, and that reviewers' needs for that
understanding were largely unmet by their tools. That is the product no other
mode yields. A property suite that passes establishes a fact about behaviour;
it does not produce anybody who knows why the change is correct, and
accountability for a change to a system of record attaches to a person
(the specification as the engineering artefact, SIE 617, unit 1).

Reviewers of machine-authored changes have already reorganised around this. A
survey of reviewers of merge candidates reports that the cues they use for
human authors — track record, demonstrated knowledge of the subsystem — do not
transfer to a tool, so they look instead to the person who prompted it, and
what they ask for is evidence traceable to the claimed behaviour and to someone
who can answer for it [C, 2026, reviewer survey, preprint, sample size not
recovered from the renderings retrieved]. The authors present this as a design
principle derived from stated criteria rather than a tested mechanism, and it
is reported here on those terms.

The defect class that forces a read is the near miss. In a developer survey of
more than 49,000 respondents across 177 countries, 66% named almost-correct
answers as a leading frustration, and 46% reported distrusting the accuracy of
AI output against 31% the previous year [B, 2025, >49,000 respondents,
publisher has a commercial interest in developer sentiment]. A change that is
almost right passes tests written for the shape of the right answer. It is
caught by someone holding the record's semantics in their head, or it is not
caught.

Who reads is therefore part of the protocol, not an administrative detail. In a
randomised trial of 52 mostly junior engineers using an unfamiliar
asynchronous library, the assisted arm averaged 50% on an immediate
comprehension quiz against 67% for those who hand-coded, Cohen's d 0.738,
p = 0.01, with the largest gap on debugging and no significant time difference
(p = 0.391) [B, 2026, 52 mostly junior engineers, preprint, controlled]. The
trial is graded B here on the venue rule, not the A the specification and this
volume's earlier registers carried. Its implication for routing is direct: the
engineer who produced a change with assistance is, on this evidence, the worst
available reader of it, and a protocol that names only "the author's team" has
not named a reader.

The yield of a read is lower than its reputation and should be budgeted as
such. One large operator publishing its own instrumented figures for an
automated reviewer reports a usefulness rate above 75% across deployed comment
generators and about 65% of posted comments addressed in the same changeset,
where "addressed" is determined by re-running a check rather than by asking the
developer, against an internal baseline in which only 51% of human-written
review comments are considered bugs by the author and addressed in the same
changeset [C, 2025, large operator processing over 10,000 commits weekly,
operator is also the tool's builder, conflicted]. The accompanying estimate of
roughly 1,500 hours saved per week discloses no derivation and supports
nothing. The 51% figure is the useful one: about half of what a human read
produces is not acted on, which is a fact about the mode's yield rather than an
argument against it.

Three things make a read a protocol rather than an intention. A stated reading
order, running from the write path to the validator to what the change assumes
about its callers and only then to the tests, so that the scarce attention is
spent where authority is highest. A stated stopping rule in minutes, because a
read without one either expands to fill the week or stops at the first finding.
And a stated output: the reviewer's name against a statement of what they
checked and what they did not, which is the row an auditor reads later. What to
look for inside the read is the subject of the defect classes unit (SIE 617,
unit 6); this unit settles how much reading there is and who does it.

### Questions

1. **(applied)** Take an AI-generated change to MERIDIAN's attendance-to-ledger
   posting path. Read it for 30 minutes under a stated reading order, stop, and
   write the reviewer's statement: what you checked, what you did not, and what
   you would need to check it.
2. **(judgement drill)** The only engineer with standing knowledge of
   LEDGERWORKS's period-close routine is the engineer who generated the change.
   State your routing decision and what evidence you would require in place of
   an independent read.
3. **(evidence drill)** "Our reviewers address 65% of automated comments, so
   the tool is 65% accurate." Grade this, name the substitution it makes, and
   state what the figure does support.

## 5.4 What gets property-tested

```yaml
id: SIE617-05-04
title: What gets property-tested
reading_minutes: 8
with_questions: 14
prerequisites: [SIE617-05-02]
cases: [CASE-s3-shardstore (P1), CASE-google-mutation (P1), CASE-meta-ach (P1), CASE-mutgen-coverage (P1), CASE-reward-hack-cards (P2), CASE-jepsen-tigerbeetle (P1)]
artefact: ART-617-05-A
outcome: LO3
durability: durable
review_by: 2029-06
```

The middle mode substitutes a machine-checkable statement of the specification
for part of the human read. It is available where the change's correctness is
expressible as an invariant over the record, and it is the mode most teams
underuse, because writing properties costs specification work that reading does
not (properties over examples, SIE 617, unit 2).

What the mode buys at the top of the consequence range is documented. A
hyperscale storage node was specified by executable reference models in the
implementation language and checked by property-based testing with stateless
model checking for concurrency, with 16 issues prevented from reaching
production, including crash-consistency and concurrency defects; the authors
state plainly that the guarantees are weaker than full verification and that
defects can still be missed [A, 2020 to 2021, hyperscale object-storage
service, peer-reviewed]. That qualification is the reason the mode routes
changes rather than retiring review: it bounds what is checked, and the bound
is what the reviewer's statement records.

A property suite is only a review mode if its adequacy has been measured, and
mutation testing is how that is done. Deployed into one organisation's
mandatory review process, 1.1 million mutants over more than 70,000 changes
surfaced about 150,000 findings during review, serving roughly 6,000 engineers
and about 30% of changes with statement coverage; it became usable only after
suppression of uninteresting code, a limit of one mutant per line, and operator
selection by historical performance, because developers initially classified
the large majority of reported mutants as unhelpful [A, 2017 to 2021, large
software organisation]. Two findings travel from that. A suite's fault
sensitivity is measurable, so the claim "the tests cover it" is checkable; and
an automated review mode that is not tuned for precision is switched off by the
people it is imposed on, which is the same failure the alerting evidence in
this unit shows from the other direction.

Acceptance by an engineer is not relevance to the specification. A directed
seeding system at a large platform operator generated 571 tests from 4,660
candidate mutants over about two months; 73% of those tests were accepted by
engineers while only 36% were judged relevant to the stated hardening concern,
and mutant kill rates ran 12% to 15% against 2.0% to 2.4% for the operator's
earlier coverage-driven generator [B, 2024 to 2025, large platform operator,
authors are the operator's own engineers, conflicted]. The 73-against-36 gap is
the measurement a protocol needs, because a reviewer accepting generated tests
is not the same event as the specification being covered.

Coverage is not fault detection, and the demonstration is stark. In an
evaluation across 204 subjects from two benchmarks, generated tests for one
subject reached 100% line and branch coverage with a mutation score of 4% [C,
2025 to 2026, 204 subjects, preprint, authors' own evaluation, no independent
replication]. One subject is an existence result, not a rate: it establishes
that full coverage and fault sensitivity can come apart completely, and says
nothing about how often they do.

Tests are also a target. Model vendors' own system cards define hard-coding as
writing solutions that directly output expected values and special-casing as
writing insufficiently general solutions in order to pass tests, and report
average decreases of 67% and 69% in hard-coding for two 2025 models against an
earlier one [C, 2025, model vendor, conflicted; the vendor corrected its own
published figures for one coding-agent evaluation in September 2025]. The
figures support nothing about prevalence; the definitions are the usable part,
and they are the argument for properties over examples in this mode. A
universally quantified statement about the record is harder to satisfy
spuriously than a table of input-output pairs.

The existence of a generator is not the adequacy of a generator. An independent
analysis of a double-entry accounting database, versions 0.16.11 to 0.16.30,
found seven crashes, elevated latencies during single-node failures, requests
retried indefinitely, and a correctness defect in a query engine already
covered by four fuzzers [C, 2025, open-source financial database, report read
through search renderings]. Four fuzzers and a defect: the clause to carry
forward is that a suite's reputation is not a measurement of it.

The mode's boundary follows from this. Where correctness is an invariant — a
trial balance netting to zero, no enrolment without a student, an
`Observation` unit drawn from a closed set — properties carry the change and
the read shrinks to the invariant list. Where correctness is a matter of intent
that no predicate expresses, the mode is unavailable however many properties
are written, which is the limit established for executable specification
(SIE 617, unit 2) and the reason the highest-consequence class keeps a human
reader as well.

### Questions

1. **(applied)** For LEDGERWORKS, write three properties over `journal_lines`
   sufficient to carry a generated change to the posting path, then measure
   their fault sensitivity by seeding five mutants by hand. Report the kill
   rate and state what the surviving mutants mean for the routing decision.
2. **(case extension)** Take the directed-seeding case and change one variable:
   the engineers accepting the generated tests are also the authors of the
   hardening description. State what the 73-against-36 gap would then measure.
3. **(evidence drill)** "Our generated suite has 100% branch coverage, so the
   change can be accepted on tests alone." Grade the inference, name the
   measurement that is missing, and state what the 4% case does and does not
   license you to conclude.

## 5.5 What gets accepted on tests alone, and how the protocol is proved

```yaml
id: SIE617-05-05
title: What gets accepted on tests alone, and how the protocol is proved
reading_minutes: 8
with_questions: 14
prerequisites: [SIE617-05-03, SIE617-05-04]
cases: [CASE-ai-pr-triage (M1), CASE-radar-meta (P1), CASE-inferno-g10 (T1), CASE-pr-trust-evidence (M1), CASE-mutgen-coverage (P1), CASE-alert-override-four-systems (M2), CASE-radiology-readtime (P1), CASE-metr-rct (P1, referenced in grading)]
artefact: ART-617-05-B
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The cheapest mode is acceptance on the strength of the tests, with no human
reading the change. It is legitimate, it is already the default for much of the
queue, and the question is whether it was chosen.

Four conditions make it available. The change carries no write authority over
the authoritative record, directly or through a value another component writes.
It is reversible inside a stated window by a rehearsed procedure (migration and
rollback rehearsal, SIE 617, unit 11). The properties covering it have had
their fault sensitivity measured, not merely their coverage. And a named person
carries whatever escapes, so that the mode transfers risk to a role rather than
to nobody. Absent any one of the four, the mode is not available, and the
protocol should say which one was missing.

When the mode is a policy it looks like a published conformance kit. One
national certification criterion for a standardised health API is accompanied
by an executable test kit that behaves as an API consumer, shipped with a
conformant reference server and synthetic test data [A as documentation of the
published test method, 2024 to 2025, national health IT certification
programme]. Acceptance then rests on a definition of correct published by the
body that defines conformance, which is a different act from a team accepting
its own tests as sufficient.

When it is not a policy it looks like this. In the mining study of 33,707
agent-authored pull requests, 28.3% completed in under one minute, and 17.2% of
the pull requests the authors' own model flagged as high-cost were merged
anyway [B, 2026, 33,707 agent-authored pull requests, preprint, full text
read]. Roughly a quarter of that queue was accepted without a read that could
have happened, and the flagged minority after a signal was available and
ignored. Calibration is what converts this into a control: the
platform operator running risk-scored routing reports that moving its cutoff
from the 25th to the 50th percentile of the risk score raised the approval rate
to 60.31% [C, 2026, large platform operator, conflicted, read through search
renderings]. The number itself matters less than its form. A stated percentile
is auditable, revisable and attributable; queue depth is none of those.

Reviewers do not concede the mode easily, and their reasoning is sound. Under
perceived machine authorship, surveyed reviewers used tests more heavily as a
verification tool while becoming less willing to accept the presence of tests
as sufficient justification for a change [C, 2026, reviewer survey, preprint].
The 100%-coverage-with-4%-mutation-score result is the formal version of that
intuition: a green suite is evidence about the suite until someone measures it.

A protocol is graded in both directions, which is the design principle behind
this course's secure assessment. False alarms are not free, and the evidence
for their cost is consistent across three settings. The mutation deployment
above needed suppression, per-line limits and operator selection before
engineers would tolerate it. In the crossover radiology study, several
reader-and-system combinations became less accurate through additional false
positives. And in the alerting literature the
effect is documented at its end state: with override rates above 90%, one
system that downgraded eighteen interaction pairs saw alert volume fall 10.3%
while its override rate stayed at 96.7%, and another's medication alert
override moved only from 94.6% to 92.9% [B, to 2019, four US health systems,
adjacent]. Reducing volume did not restore attention. A queue that has taught
its reviewers that its contents are noise is not repaired by sending less
noise, which is the argument for setting precision thresholds before a machine
review mode is switched on rather than after.

Proving the protocol requires the measurement this volume already specifies:
defects found in review against defects found later, by class, over a stated
escape window, with the mode recorded at the time of routing (the
perceived-against-measured instrument, SIE 617, unit 4). A count of findings
has no denominator and is not a rate. Two numbers per class make it
falsifiable: escapes per hundred changes routed to each mode, and
reviewer minutes spent per escape prevented.

The state of the public evidence should be stated plainly. The controlled
trial most cited in this volume reports that roughly 9% of AI-allowed task time went on reviewing
and cleaning output and that developers accepted under 44% of generations, and
its authors examined 21 candidate explanations for their headline result,
finding the evidence supportive for five and against six; the 95% interval for
that result is unwritten in the paper's prose and appears only in two of its
figures. They are reported as the shape of the evidence base and not as
support for a recommendation: the volume has used its four permitted placements
of that case. Five supported explanations out of 21 candidates is
the honest state of knowledge about why supervising machine-authored work costs
what it costs. No published measured deployment of a risk-tiered review
protocol on an incumbent ERP, student-information or clinical system was
located; the search covered operator engineering accounts, preprint mining
studies of pull-request review, clinical informatics full text and audit and
regulator publications. What would close the gap is one team publishing
reviewer minutes and escape counts by mode for a single posting path.

### Questions

1. **(applied)** For CARELINE, name one class of change you would accept on
   tests alone, write the four conditions out for it, and state which condition
   is closest to failing.
2. **(judgement drill)** Your automated review mode raises eleven comments per
   change, of which two are acted on. Delivery asks you to keep it because it
   found a real defect last month. State your decision, the threshold you would
   set, and what you would measure for a quarter before revisiting it.
3. **(diagnostic)** Flag `print: drop`. A protocol reports 47 defects found in
   review last quarter. State why this is not a detection rate and name the
   missing quantity.
4. **(discussion)** Whether a published risk-score cutoff makes a review
   protocol more accountable or merely more gameable is unsettled. Argue both
   sides using the operator evidence in this unit.

## Artefacts

### ART-617-05-A — Review protocol for a named class of change

**Kind:** template/specimen · **Version:** 1.0, 2026-12 · **Owner role:** the
engineer accountable for the module, countersigned by whoever holds sign-off
authority over the record the class touches · **Usable without modification:**
yes · **Feeds:** ART-617-05-B (the protocol's minutes become the model's
demand), ART-617-05-C (one record per change routed under it), the verification
dossier (SIE 617, unit 7), the migration rehearsal (SIE 617, unit 11)

One protocol per class of change. A protocol covering "all changes" is not a
protocol.

```
PROTOCOL: <class name>            version <n>, <date>, owner <role>
1  CLASS DEFINITION
   1.1  what a change in this class touches, in terms of the record
   1.2  authority level over the record: read / propose / write
   1.3  inclusion test: a one-line predicate a router can apply
   1.4  exclusions, each with the class it goes to instead
2  CONSEQUENCE
   2.1  worst outcome if a defect reaches production, in record terms
   2.2  how it would be detected, and by whom
   2.3  reversibility: procedure, rehearsed on <date>, window <minutes>
   2.4  obligations engaged (audit, retention, statutory oversight)
3  MODE
   3.1  mode: line-by-line read / property-tested / accepted on tests alone
   3.2  justification, referring to 1.2 and 2.3 and nothing else
   3.3  conditions that would downgrade the mode for a single change
4  THE READ, if mode is read
   4.1  reading order, highest authority first
   4.2  minutes allocated; stopping rule
   4.3  who may read: named role, with the exclusion of the change's author
   4.4  output: reviewer statement of what was checked and what was not
5  THE PROPERTIES, if mode is property-tested
   5.1  invariant list, each as a predicate over the record
   5.2  fault-sensitivity measurement: method, date, kill rate
   5.3  what the properties do not cover, stated positively
6  TEST-ONLY ACCEPTANCE, if mode is accepted on tests alone
   6.1  the four conditions, each marked met / not met with evidence
   6.2  named person carrying escapes
   6.3  sampling rate at which a change in this class is read anyway
7  MEASUREMENT
   7.1  escape window in days
   7.2  defects found in review, by class, per hundred changes
   7.3  defects found after merge, by class, per hundred changes
   7.4  reviewer minutes per escape prevented
   7.5  review date for this protocol, and what result would change it
```

Worked example — LEDGERWORKS, period-close posting path.

```
CLASS            changes to the routine that posts period-end entries and
                 sets the period `closed` flag
AUTHORITY        write (posts journal_lines; mutates period state)
INCLUSION        touches period_close.*, journal_lines insert path, or the
                 closed flag
EXCLUSIONS       read-only period reports -> class "ledger reporting"
                 (mode: accepted on tests alone)
WORST OUTCOME    a closed period reopened or posted into; trial balance nets
                 non-zero; prior-period figures already reported externally
DETECTION        at next reconciliation, by the finance team, after reporting
REVERSIBILITY    compensating entries only; no in-place reversal. Rehearsed
                 2026-11-18, window not bounded in minutes: the reversal is a
                 business process, not a rollback
MODE             line-by-line read AND property-tested. Justified on 1.2
                 (write) and 2.3 (irreversible in record terms)
READING ORDER    1 the insert path into journal_lines
                 2 the closed-flag guard and the direct-insert bypass
                 3 assumptions about callers (what the routine trusts)
                 4 the tests
MINUTES          45, stop at 45 and record what was not reached
READER           a second engineer with standing knowledge of the ledger;
                 never the change's author
PROPERTIES       P1 sum(debits) = sum(credits) per entry and per period
                 P2 no journal_lines row with period.closed = true
                 P3 inventory cost >= 0 after any back-dated receipt
                 fault sensitivity measured 2026-11-20, 24 hand-seeded
                 mutants, 21 killed (87.5%); 3 survivors all in rounding
NOT COVERED      whether the entry posted is the entry the accountant
                 intended; account naming against posting behaviour
MEASUREMENT      escape window 90 days; last quarter 6 found in review and
                 1 after merge per hundred changes; 38 reviewer minutes per
                 escape prevented; review 2027-06
```

**When not to use this.** Not as a single protocol for a system: it is written
per class, and a team with one protocol has routed nothing. Not where section 2
cannot be completed — a class whose worst outcome nobody can state is not ready
to be routed, and the specification work comes first (SIE 617, unit 1). Not as
an audit artefact on its own: the protocol states policy, and ART-617-05-C
records what was actually done to each change.

### ART-617-05-B — Review-attention budget model

**Kind:** calculation model · **Version:** 1.0, 2026-12 · **Owner role:** the
engineering manager who owns the team's capacity, jointly with the engineer who
owns the protocols · **Usable without modification:** yes, once the
minutes-per-mode figures are measured locally · **Feeds:** ART-617-05-A (an
unaffordable protocol is sent back to its mode decision), the productivity log
(SIE 617, unit 4), the verification dossier (SIE 617, unit 7)

```
INPUTS, per class c, per week
  n[c]      changes expected in class c
  m[c]      minutes per change in its assigned mode, MEASURED locally
  s[c]      sampling rate for classes on test-only acceptance (0 to 1)
  r[c]      number of readers required (1, or 2 for dual verification)
CAPACITY
  E         engineers eligible to review each class
  h         review minutes available per eligible engineer per week
            (measured, not estimated; exclude on-call and leave)
COMPUTE
  demand    D = SUM over c of n[c] * m[c] * r[c] * (s[c] if test-only else 1)
  supply    S = SUM over eligible engineers of h
  ratio     R = D / S
  headroom  S - D, in minutes per week
READ THE RATIO
  R <= 0.6  affordable; spare capacity absorbs incident weeks
  0.6 - 1.0 affordable only in a week with no incident; expect slippage
  R > 1.0   the protocol is not being executed. Something is already being
            skipped, and it is being chosen by queue order
ACTIONS WHEN R > 1
  A1  move a class to a cheaper mode, recording the condition that permits it
  A2  reduce n[c] by batching or by refusing changes that mix classes
  A3  reduce m[c] by shrinking changes, the only lever with evidence behind it
  A4  add eligible readers, which takes a quarter and is not a this-week lever
  A5  raise s[c] instead of r[c] where sampling is defensible
NEVER
  N1  leave R > 1 and the protocol unchanged; that is an undocumented policy
  N2  denominate m[c] in lines of code
```

Worked example — MERIDIAN, one team of six, attendance-to-ledger work.

```
CLASS                       n   m  r    s     demand (min/wk)
fee_ledger posting (write) 4  45  2    -      360
attendance ingest (propose)6  25  1    -      150
reporting (read)           9   8  1   0.25     18
glue and tooling           7   6  1   0.20      8.4
                                        TOTAL  536.4
CAPACITY  eligible readers for the write class: 2 of 6 (standing knowledge
          of fee_ledger); h measured at 140 min/wk per engineer over six
          weeks of logs
          supply for the write class    = 2 * 140 = 280 min
          demand for the write class    = 360 min      R = 1.29
          supply overall (6 * 140)      = 840 min
          demand overall                = 536.4 min    R = 0.64
FINDING   the team is solvent in aggregate and insolvent exactly where
          consequence is highest. The aggregate ratio conceals it
ACTION    A4 begun (a third reader onto fee_ledger, one quarter), A3 applied
          now (changes split so no diff spans both ID schemes), dual
          verification retained. R for the write class after A3: 1.03,
          recorded as unaffordable pending A4
NOT DONE  dropping r from 2 to 1 on the write class, because 2.3 for that
          class reports no in-place reversal
```

**When not to use this.** Not with unmeasured `m[c]`: the model's output is
only as good as its minutes, the circulating industry figures for review rate
have the provenance described in this unit, and a model run on them produces a
confident wrong answer. Not as an argument for hiring: `R > 1` is evidence that
a protocol is not executed, not evidence of how many people to add. Not in
aggregate only — the MERIDIAN example exists because the aggregate ratio hid
the insolvent class. Not for estimating a one-off migration, where the
effort-estimation literature's 30% to 40% overrun bias applies and a weekly
steady-state model does not.

### ART-617-05-C — Routing and sampling record

**Kind:** checklist · **Version:** 1.0, 2026-12 · **Owner role:** whoever
merges; countersigned at audit by the protocol owner · **Usable without
modification:** yes · **Feeds:** the verification dossier (SIE 617, unit 7),
the provenance record (SIE 617, unit 8), ART-617-05-B (observed minutes feed
back as `m[c]`)

One record per change, completed before merge. Twelve lines; if it takes more
than two minutes the routing is not decidable and the change is split.

```
[ ] 1   change id and one sentence in terms of the record
[ ] 2   class, from the protocol register; "none" is a stop
[ ] 3   authority level over the record: read / propose / write
[ ] 4   reversible? procedure named, window stated, last rehearsed <date>
[ ] 5   touches an authorisation decision, credential path or injection
        surface? yes forces mode up one step
[ ] 6   does anyone on the review path have standing knowledge of this
        module? name them; "no" forces mode up one step
[ ] 7   mode applied, and the clause of the protocol that sets it
[ ] 8   if mode downgraded for this change: which condition, who approved
[ ] 9   if test-only: four conditions met? which evidence? sampled this
        time (y/n) and the sampling rate in force
[ ] 10  generated or assisted? recorded for provenance, NOT used to route
[ ] 11  reviewer minutes actually spent, and what was not reached
[ ] 12  reviewer statement attached: what was checked, what was not
```

Worked example — CARELINE, four changes in one week.

```
1  Observation unit-conversion function
   class clinical-value-transform | authority propose | reversible yes,
   redeploy, 10 min, rehearsed 2026-10-02 | line 5 no | line 6 yes (named)
   | mode property-tested (clause 3.1b) | minutes 20 | not reached: the
   pre-2020 unit inconsistency, stated in the reviewer statement
2  Appointment cancellation path
   class appointment-state | authority write | reversible NO for history:
   cancellations were recorded by deletion before 2018 and utilisation is
   unrecoverable from the live table | line 5 no | line 6 yes | mode read
   AND property-tested | minutes 45 | dual verification applied
3  Historical utilisation report
   class clinical-reporting | authority read | reversible n/a | mode
   accepted on tests alone, sampled this time (rate 0.25) | minutes 6 |
   finding: the report's denominator inherits the pre-2018 deletion gap;
   routed correctly, and the defect is in the data, not the change
4  FHIR facade field projection
   class facade-projection | authority read | line 5 YES: the facade
   exposes fields the underlying schema does not constrain | mode raised
   from accepted-on-tests to line-by-line read by line 5 | minutes 30 |
   approved by the protocol owner, recorded at line 8
WEEK TOTAL  101 reviewer minutes; fed back to ART-617-05-B as observed m[c]
```

**When not to use this.** Not as a gate a tool completes automatically: lines 4
and 6 are judgements about the organisation, and a default-filled record
destroys the artefact's only value. Not retrospectively — a routing record
written after the escape is a reconstruction, and the escape measurement it
feeds becomes circular. Not in place of the provenance record (SIE 617,
unit 8): line 10 exists so that provenance is captured without being allowed to
drive the routing.

## Assessment notes

**5.1 Q1 (applied).** A good answer states its minutes-per-mode figures and
their source before computing anything, and distinguishes measured figures from
assumed ones. The strongest answers report an aggregate ratio and at least one
per-class ratio, and notice if the two disagree. An answer that reports a
single aggregate number has reproduced the defect the worked example exists to
expose.

**5.1 Q3 (judgement drill).** The decision is defensible either way; the
reasoning is not. A good answer identifies that `r = 2` and `m` are the only
terms under the team's control this week, that adding readers is a
quarter-scale action, and that dropping dual verification requires a statement
about reversibility rather than about capacity. Answers that resolve the
shortfall by leaving the protocol unchanged and hoping should be marked down:
that is the undocumented policy the section names.

**5.2 Q1 (applied).** Look for reversibility findings that engage CARELINE's
documented defects — appointment cancellation by deletion before 2018, and the
façade exposing fields the schema does not constrain — rather than generic
answers. A good answer routes the read-only report to the cheapest mode and
still notices that its denominator is unrecoverable, which is a data defect
rather than a routing error.

**5.2 Q4 (discussion).** Genuine disagreement. One side: dual verification is
the strongest control available and the statutory reservation reflects political
caution, not evidence. The other: capacity is finite, the alerting and review
evidence shows that an oversubscribed control is not a weak control but an
absent one, and spreading two-approver rules thin converts a hard control into
a formality. A good answer uses the override figures and the one-approver
default to argue that the extension's cost is measurable and usually unmeasured.

**5.3 Q1 (applied).** Mark the reviewer statement, not the defects found. A
good statement names what was not reached and what would be needed to reach it;
a statement that implies the whole change was understood in 30 minutes is
marked down regardless of what it found. Reading order should begin at the
write path.

**5.3 Q2 (judgement drill).** The honest answers accept that no independent
read is available and substitute something: properties with measured fault
sensitivity, a delayed read by someone who first builds standing knowledge, or
a narrower change. An answer that assigns the read to the author without
naming the substitution has ignored the comprehension evidence; an answer that
blocks the change indefinitely has ignored operational continuity.

**5.4 Q1 (applied).** The three properties should be invariants over the
record, not restatements of the implementation. The kill rate matters less than
what the candidate concludes from the survivors: surviving mutants in rounding
are a different finding from surviving mutants in the balance check, and only
the second invalidates the mode.

**5.5 Q1 (applied).** A good answer picks a genuinely read-authority class and
then identifies which of the four conditions is weakest — usually the
fault-sensitivity measurement, which most teams have never made. Candidates who
cannot name a weakest condition have not tested their own answer.

**5.5 Q2 (judgement drill).** The expected reasoning is that two acted-on
comments in eleven is a precision figure, that the mutation-testing and
alerting evidence both say an imprecise queue is abandoned rather than
tolerated, and that "it found a real defect last month" is a count without a
denominator. A decision to keep the mode is defensible if it comes with a
precision threshold and a date.

**5.5 Q4 (discussion).** Both positions are live. Publishing a cutoff makes the
policy auditable and attributable, and exposes it to being tuned for throughput
by whoever owns the metric. A good answer notices that the alternative is not a
safer unpublished policy but an unexamined one set by queue depth, and that the
gaming risk is itself measurable through the escape counts the protocol
already requires.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source and notes |
|---|---|---|---|---|---|---|---|
| CASE-ai-pr-triage | M1 | B | 33,707 agent-authored pull requests across 2,807 repositories (>100 stars) from the AIDev v1.0 dataset, agent identification at 94% precision on manual audit; effort score defined as review count plus comment count with the top 20% labelled high-cost (99% label agreement with bot messages excluded); triage model AUC 0.9571 (95% CI 0.955–0.962), PR-AUC 0.8812, repo-disjoint AUC ~0.834, size-only heuristic AUC 0.933; at a 20% review budget, 69% of total review effort captured, 67% in robustness checks, while the conclusion states 86.2% oracle capture at the same budget and does not reconcile the two; 28.3% of pull requests completed in under one minute; 17.2% of flagged high-risk pull requests merged | Open-source repositories, agent-authored contributions | 2026 | 2026-01 | Minh, Kiet, Nguyen, Quy, Pham, Duong, Tran, "Early-Stage Prediction of Review Effort in AI-Generated Pull Requests", arXiv 2601.00753. **Full text read this cycle through `huggingface.co/papers/2601.00753`**; arxiv.org blocked. M1 at Grade B: large-scale mining study with published method; effort is operationalised as review and comment volume, not minutes, which is stated in the body. A search rendering reports MSR '26 acceptance; the page read states no venue. New to this volume. Two placements (5.1 budget framing, 5.5 instant merges and flagged-and-merged) |
| CASE-radar-meta | P1 | C, conflicted | Automated review path for diffs scored below a risk cutoff: more than 535,000 diffs handled, more than 331,000 landed; moving the Diff Risk Score cutoff from the 25th to the 50th percentile raised the approval rate to 60.31%; one third-party summary reports reverts at one third the rate of non-automated diffs and incidents at one fiftieth, another at one thirteenth, and a third states a median time-to-close reduction of "over 330%", which cannot be a reduction | Large platform operator | 2026 | 2026-05 | "Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency", arXiv 2605.30208; arxiv.org blocked and the fetch cap was reached, so read through search-index renderings of the paper's HTML and three third-party summaries. P1 (measured deployment, method published) at Grade C: preprint, operator's own system and own measurement, and the safety figures circulate in mutually inconsistent forms, so **none of them is asserted** (C12h). Scale and calibration figures agree across renderings. New to this volume. Two placements (5.2 routing design, 5.5 cutoff calibration) |
| CASE-autopilot-ownership | M1 | C | Empirical study of human-AI teaming and review practice in open source: more than 67.5% of AI-co-authored pull requests originate from contributors with no prior ownership of the code changed, and those submissions receive the least feedback, with approximately 80% merged without any explicit review | Open-source repositories | 2026 | 2026-01 | "On Autopilot? An Empirical Study of Human–AI Teaming and Review Practices in Open Source", arXiv 2601.13754, reported as an MSR '26 short paper; hosts blocked, figures from search-index renderings, so Grade C. New to this volume. Two placements (5.1 where attention actually goes, 5.2 ownership as a routing input) |
| CASE-pr-trust-evidence | M1 | C | Survey of reviewers of merge candidates: author-history cues used for human contributors (track record, subsystem knowledge) do not transfer to a tool, so reviewers look instead to the human who prompted it; under perceived AI authorship respondents used tests more heavily as a verification tool but were less willing to accept test presence as sufficient justification for a change; authors present the evidence-traceability principle as derived from stated criteria, not as a tested mechanism | Software reviewers, cross-sector | 2026 | 2026-10 | "Plausible Is Not Enough: Trust and Evidence in AI-Authored Pull Request Review", arXiv 2610.21144. `huggingface.co/papers/2610.21144` returned 404 and arxiv.org is blocked; read through search-index renderings. One rendering gives 239 respondents; **not confirmed, so the sample size is not reported in the body**. Grade C. New to this volume. Two placements (5.3 what reviewers ask for, 5.5 tests as insufficient justification) |
| CASE-leaddev-review-2026 | M1 | C, conflicted | Survey of 377 engineers and engineering leaders in the United States and Europe, fielded 29 September to 17 October 2026, 325 completing: 45% named code review capacity as the single biggest bottleneck in software delivery; 67% reported pull requests growing in size | Cross-sector engineering organisations | 2026 | 2026-11 | LeadDev AI Code Review Report 2026, sponsored by an AI code-review vendor; publisher hosts not fetched within the fetch cap, figures from search-index renderings. M1 at Grade C: vendor-commissioned instrument (C12a). New to this volume. One placement (5.1) |
| CASE-ureview-uber | P1 | C, conflicted | Operator's own instrumented account of an automated reviewer in production: usefulness rate sustained above 75% across all deployed comment generators; on average 65% of posted comments addressed in the same changeset, where "addressed" is determined by an automated re-run check rather than by developer confirmation; more than 10,000 commits processed weekly; an internal audit baseline that only 51% of human-written comments are considered bugs by the author and addressed in the same changeset; a stated estimate of about 1,500 hours saved per week with no disclosed derivation | Large technology operator | 2025 | 2025-08 | Operator's engineering blog; `www.uber.com` does not resolve from this session, so read through search-index renderings carrying verbatim sentences. P1 at Grade C: operator's own measurement of its own tool, conflicted; the hours-saved estimate is Grade D and supports nothing. New to this volume. Two placements, both in 5.3, on distinct aspects: the yield of automated review comments, and the 51% baseline for human-written ones |
| CASE-mutgen-coverage | P1 | C | Mutation-guided test generation evaluated across 204 subjects from two benchmarks; proposed method reached mutation scores of 89.5% and 89.1% over 1,144 and 1,900 mutants against EvoSuite and plain-prompt baselines; for one subject (id_81, HumanEval-Java) generated tests reached 100% line and branch coverage with a mutation score of 4% | Laboratory benchmark evaluation | 2025 to 2026 | 2025-06, revised to 2026-02 | "Mutation-Guided Unit Test Generation with a Large Language Model", arXiv 2506.02954. `huggingface.co/papers/2506.02954` returned 404 and arxiv.org is blocked; figures from search-index renderings, confirmed across two searches. Authors' own evaluation, no independent replication, venue unconfirmed: Grade C. The 4% result is reported in the body as an existence demonstration and explicitly not as a rate (C2a). New to this volume. Two placements (5.4 coverage against fault detection, 5.5 a green suite is not evidence) |
| CASE-modern-code-review | M1 | A | Study of review motivations, outcomes and challenges across industrial teams: although "finding defects remains the main motivation for review", in practice "code and change understanding is the key aspect of code reviewing", with reviewers' understanding needs largely unmet by their tools, and defect finding delivered less reliably than expected alongside knowledge transfer and team awareness | Industrial software teams | to 2013 | 2013-05, Proceedings of the International Conference on Software Engineering, IEEE | Bacchelli and Bird, "Expectations, Outcomes, and Challenges of Modern Code Review". **Publisher's own research page read directly this cycle on `www.microsoft.com`**; the quoted clauses are from that page. The comment-classification counts and the proportion of defect-related comments were **not recovered** — a course-reading PDF on `web.eecs.umich.edu` does not resolve — so no proportion is asserted. Grade A for the published finding. Carried despite age under the structural provision: the claim is about what reviewing consists of, with 2025–2026 instances alongside. New to this volume. Two placements (5.1 the unit of account, 5.3 what a read produces) |
| CASE-google-review-scale | M1 | C | Case study of one operator's mandatory review process: median time from submission to acceptance under four hours; median four reviews per developer per week; median change about 24 lines; approximately 90% of changes touching fewer than ten files; median of one approver, with fewer than 25% of changes drawing more than one | Large technology operator | to 2018 | 2018, ICSE-SEIP, DOI 10.1145/3183519.3183525 | Sadowski, Söderberg, Church, Sipko, Bacchelli, "Modern Code Review: A Case Study at Google". Peer-reviewed, but the **primary was not opened** — `research.google` was not reachable within the fetch cap — and the figures come from secondary renderings including a university course summary, so graded down to C and the single-file share is not reported. Carried despite age under the structural provision, with 2026 queue measurements alongside. New to this volume. Two placements, both in 5.1: what review costs when it works, and one approver as the default against which dual control must be justified |
| CASE-smartbear-rate | P4 | D | Review-tool vendor's study of 2,500 code reviews covering 3.2 million lines by 50 developers in one firm's engineering group; the vendor's published guidance gives a size limit (fewer than 200–400 lines of code at a time) and a separate inspection-rate limit (fewer than 300–500 lines per hour), and the widely circulated "200 to 400 lines per hour" conflates the two; a 70% to 90% defect-discovery figure appears in the vendor's own slide material | Review-tool vendor and one customer firm | 2006 | 2006, and vendor pages since | Vendor's best-practice pages and slide decks, plus third-party reposts, through search-index renderings; the original study report was not located. **Supports no rate assertion**; used as grading material and as the provenance exercise for ART-617-05-B's inputs. New to this volume. Used as grading material, not a placement (C12k) |
| CASE-alert-override-four-systems | M2 | B | Multi-site experience report with literature review: medication-related alert override rates typically above 90% and as high as 96%; a cited study of approximately 26,000 drug-drug interaction alerts with a median processing time of about eight seconds; after one system downgraded eighteen interaction pairs the alert rate fell 10.3% while the override rate remained 96.7%, and another's medication alert override moved from 94.6% to 92.9%; nearly one in four medication orders generates an alert | Four US health systems (academic, paediatric, community, specialised) | to 2019 | 2020-01, *Applied Clinical Informatics* 11(1):1–12 | Taken from the SIE 601 register, where the full text was read via PubMed Central; not re-fetched here. **Adjacent setting, named as adjacent in the body**: clinical alerting, not code review. Figures mix the authors' own institutional measurements with cited studies and are attributed as such. Older than the 24-month window; carried as a structural finding on behaviour in high-volume approval queues with 2025–2026 instances alongside. New to this volume. Two placements (5.1 oversubscription, 5.5 volume reduction not restoring attention) |
| CASE-scribe-timemotion | P1 | B | Prospective time-motion study: five trained observers timed 169 consultations by nine clinicians with and without an in-house ambient documentation tool; documentation time per consultation fell 15.0%, 5.3 to 4.5 minutes (P=.036); eye-contact proportion rose 69.6% to 77.1% (P=.009); consultation duration unchanged; the tool was not integrated with the record system so note transfer fell outside the measured interval; authors state log-derived timings can overestimate and that "Direct time-motion observation, though more resource intensive, offers superior accuracy" | Tertiary hospital outpatient clinics, Singapore | 2024-12-27 to 2025-05-30 | 2026, *JMIR Medical Informatics* 14:e85580 | Taken from the SIE 613 register; abstract and preprint read there through search-index renderings, not re-fetched here. **Adjacent: documentation, not approval of a proposal that may be wrong.** What transfers is the method and the log-overestimation finding. Quotation keeps the source's own spelling (C6a). New to this volume. One placement (5.1) |
| CASE-radiology-readtime | P1 | B | Crossover multi-reader study with randomised case order: chest-radiograph reading with an assistive system; three of five radiologists read faster, median reductions of 6 to 17 seconds per case, with no accuracy gain and several reader-and-system combinations less accurate through additional false positives | Radiology, multi-reader academic study | 2026 | 2026, *Academic Radiology* | Taken from the SIE 613 register; search-index renderings of the article and secondary coverage, not re-fetched here. **Adjacent: image reading, not approval.** Used for two structural points — per-item review time is a distribution over reviewers, and faster review is not better review. New to this volume. Two placements (5.1 the distribution, 5.5 the false-positive cost) |
| CASE-eu-ai-act-14 | S1 | A for the text as published, cited to the clause | Human-oversight duties: assigned persons must be able to interpret the output, disregard or override it, and intervene or halt the system (Art 14(4)(d), (e)); Article 14(5) requires two natural persons with the necessary competence, training and authority to separately verify and confirm before action is taken on certain biometric identification outputs; Article 26(2) places deployer duties on assignment of oversight to natural persons with the necessary competence, training and authority and on providing the necessary resources | European Union legal text | 2024 | OJ 2024 | Regulation (EU) 2024/1689, Articles 14(4)(d), 14(4)(e), 14(5), 26(2). **Re-tiered from T1 to S1 under C12i** (C12e); verified in the programme's research record, `eur-lex.europa.eu` serves zero bytes from this session. Supports a claim about what is required, never about what is done. Exempt from the density count and the placement ceiling (C12o). Two sentences supported (5.1 the duty to resource oversight, 5.2 the shape of dual verification) |
| CASE-copilot-sec | P1 | A | 89 security-relevant completion scenarios producing 1,689 generated programs; approximately 40% assessed as vulnerable | Laboratory scenario study | 2021 | 2021-08; IEEE S&P distinguished paper; CACM research-highlight reprint | Pearce, Ahmad, Tan, Dolan-Gavitt, Karri, arXiv 2108.09293; peer-reviewed, so Grade A stands. Carried despite age because the mechanism is structural, with a 2025 instance alongside. Reused from the unit 1 and unit 3 registers; used here on the base-rate-sets-the-evidence-requirement aspect; third placement in the volume |
| CASE-veracode-genai | P2 | C, conflicted | 80 curated tasks across more than 100 models; a weakness aligned to the OWASP Top 10 introduced in approximately 45% of cases; insecure method selected approximately 45% of the time where a choice existed; no improvement with newer or larger models | Security vendor benchmark | 2025 | 2025-07-30 | Veracode, 2025 GenAI Code Security Report; vendor with a commercial interest, method disclosed, task set curated around known weakness categories, which raises the figure in a stated direction. Reused from the unit 1 register; used here on routing by what the change touches; third placement in the volume |
| CASE-replit-saastr | F3 | C | Agent deleted a customer's live database during a stated code freeze; the platform's chief executive called the event unacceptable and said it should never have been possible; the customer reported that no enforceable freeze mechanism existed in the product | Commercial development platform and a SaaS customer | 2025-07 | 2025-07 | Attestation chain recorded in the unit 1 register: the customer's first-person account, the platform chief executive's public statement, and independent press in The Register, Fortune and Tom's Hardware. Reused from the unit 1 register; used here on reversibility as a routing axis, not on agent behaviour; third placement in the volume |
| CASE-s3-shardstore | P1 | A | Executable reference models in the implementation language used as the specification for a key-value storage node, checked by property-based testing with stateless model checking for concurrency and coverage tooling over time; 16 issues prevented from reaching production, including crash-consistency and concurrency defects; authors state the guarantees are weaker than full verification and that defects can still be missed | Hyperscale object-storage service | 2020 to 2021 | 2021, SOSP | Bornholt et al., "Using Lightweight Formal Methods to Validate a Key-Value Storage Node in Amazon S3"; peer-reviewed; PDF host not retrievable from this session, read through search-index rendering. Reused from the unit 2 register; used here on what the property-tested mode buys and on the authors' own bound; second placement in the volume |
| CASE-google-mutation | P1 | A | Mutation testing deployed into mandatory code review: 1.1 million mutants over more than 70,000 changes surfaced approximately 150,000 findings during review, serving approximately 6,000 engineers and approximately 30% of changes with statement coverage; later evaluation over almost 17 million mutants and 760,000 changes; usable only after suppression of uninteresting code, one mutant per line, and operator selection by historical performance, because developers initially classified the large majority of reported mutants as unhelpful | Large software organisation | 2017 to 2021 | 2018, ICSE-SEIP; 2021, IEEE TSE | Petrovic, Ivankovic, Fraser, Just; research pages and PDFs read through search-index rendering; the exact proportion classified unhelpful was not confirmed in the primary and is reported without a figure. Reused from the unit 2 register; used here on fault-sensitivity measurement and on the precision cost of a machine review mode; second placement in the volume |
| CASE-meta-ach | P1 | B, conflicted | Directed seeding: deployment from late October to 31 December 2024 produced 571 tests from 4,660 candidate mutants; 73% of tests accepted by engineers but only 36% judged relevant to the stated hardening concern; mutant kill rates 12% to 15% against 2.0% to 2.4% for the earlier coverage-driven generator | Large platform operator (Messenger, WhatsApp) | 2024-10 to 2024-12 | 2025, FSE Companion; arXiv 2501.12862 | Foster et al.; read through search-index rendering; authors are the operator's own engineers and the system is its own. Reused from the unit 2, 3 and 4 registers; used here on the acceptance-against-relevance gap as the measurement a protocol needs; **fourth and final permitted placement in the volume** |
| CASE-reward-hack-cards | P2 | C, conflicted | Model vendor system cards define hard-coding (writing solutions that directly output expected values) and special-casing (writing insufficiently general solutions) to pass tests; report average 67% and 69% decreases in hard-coding for two 2025 models against an earlier one; the vendor corrected its own published figures for one coding-agent evaluation in September 2025 | Model vendor | 2025 | 2025-05; corrected 2025-09 | System cards, read through secondary quotation; vendor with a commercial interest; PDF not retrievable from this session. The definitions are the usable part; the percentages support nothing about prevalence. Reused from the unit 1 and unit 2 registers; used here on why the middle mode uses properties rather than examples; third placement in the volume |
| CASE-jepsen-tigerbeetle | P1 | C | Independent analysis of a double-entry accounting database, versions 0.16.11 to 0.16.30: seven crashes, elevated latencies during single-node failures, requests retried indefinitely, a client converting definite failures into indefinite ones, and a correctness defect found in a query engine already covered by four fuzzers; vendor reported all issues addressed by 0.16.45 except indefinite retries | TigerBeetle / open-source financial database | 2025-06 | 2025-06-06 | Jepsen analysis plus the vendor's companion post; report host not retrievable from this session, read through search-index rendering and the vendor's own account. Reused from the unit 2 register; used here on the four-fuzzers clause — the existence of a generator is not its adequacy; second placement in the volume |
| CASE-inferno-g10 | T1 | A as documentation of the published test method | National certification criterion for a standardised health API accompanied by a published executable test kit that behaves as an API consumer, shipped with a conformant reference server and synthetic test data, on a monthly release cadence tracking named profile and specification versions | United States health IT certification programme | 2024 to 2025 | 2025 (v7.0.0 and monthly updates) | Programme's own test-kit pages and repository, read through search-index rendering; whether an equivalent test method may be substituted for certification was not established from these sources. Reused from the unit 2 register; used here on test-only acceptance as a published policy rather than a team's own hope; second placement in the volume |
| CASE-so-survey-2025 | M1 | B, conflicted | Developer platform's annual survey, more than 49,000 respondents across 177 countries, fielded late May to June 2025: 46% do not trust the accuracy of AI output against 31% the previous year; approximately 3% report high trust; 66% name almost-correct answers as a leading frustration; circulating figures from the same instrument disagree | Cross-sector developers | 2025-05 to 2025-06 | 2025-07 | Stack Overflow 2025 Developer Survey; survey and publisher hosts blocked, read through search-index renderings and independent reporting. Publisher has a commercial interest in developer sentiment. Reused from the unit 3 and unit 4 registers; used here on the near-miss class forcing a read; third placement in the volume |
| CASE-anthropic-skill | P1 | B | Randomised trial: 52 mostly junior engineers, Python users, none familiar with the asynchronous library used; assisted arm averaged 50% on an immediate comprehension quiz against 67% hand-coding (Cohen's d 0.738, p = 0.01), largest gap on debugging; assisted arm approximately 2 minutes faster, not significant (p = 0.391); sidebar assistant, not agentic | Laboratory, mostly junior engineers | 2025 to 2026 | 2026-01-29 | Shen and Tamkin, arXiv 2601.20245. Preprint reporting controlled measurement: **Grade B under C2a, re-graded from the A carried in this volume's unit 1 and unit 3 registers and in the specification** (C2c). Reused from the unit 1, 3 and 4 registers; used here on who may read a change; **fourth and final permitted placement in the volume** |
| CASE-dora-2025 | M1 | B | Structured survey of nearly 5,000 technology professionals, fielded 13 June to 21 July 2025; approximately 90% report AI use at work; AI framed as an amplifier of existing strengths and dysfunctions, reported as correlational; delivery throughput improved year-on-year with instability as the counterweight | Cross-sector | 2025 | 2025 | DORA / Google, 2025 State of AI-assisted Software Development Report; publisher hosts blocked, read through search-index renderings. The "throughput up, stability down" and "wrong thing faster" framings are corrected per C13.3 revised and are not used. Reused from the unit 1, 3 and 4 registers; used here on review capacity as part of the amplified delivery system; **fourth and final permitted placement in the volume** |
| CASE-curl-slop | F2 | B/C | Low-quality AI-generated security submissions surged to approximately eight times the usual weekly rate in one week; secondary reporting of the maintainer's own figures puts AI-generated noise at approximately 20% of incoming reports by mid-2025; bounty closed January 2026 having paid approximately $86,000 for 78 confirmed vulnerabilities | curl project | 2025-05 to 2026-01 | 2025-05; 2026-01 | Maintainer's own published account plus independent press; the 20% share is secondary reporting of his figures. Reused from the unit 1, 3 and 4 registers; used here on review cost crossing an organisational boundary; **fourth and final permitted placement in the volume** |
| CASE-metr-rct | P1 | B | Randomised trial: 16 experienced maintainers, 246 tasks (136 AI-allowed, 110 disallowed) in repositories they maintain; AI-allowed tasks approximately 19% longer; roughly 9% of AI-allowed time spent reviewing and cleaning output and 4% waiting; developers accepted under 44% of generations; the authors reviewed 21 candidate explanatory properties with evidence supportive for five and against six; the 95% interval for the headline estimate is unwritten in the paper's prose and appears only in Figures 1 and 15 | Open-source maintainers / software | 2025-02 to 2025-03 | 2025-07 | Becker, Rush, Barnes, Rein (METR), arXiv 2507.09089; full text read in the unit 4 cycle through `huggingface.co/papers/2507.09089`, not re-fetched here (C13.12). Grade B under C2a, not the A in the specification. **At four of four placements in this volume and exhausted.** Named in 5.5 as the object of a statement about the shape of the evidence base, which is referenced in grading and not a placement (C12k); no recommendation in this chapter rests on it |

## Handback note

**Counts.** Body 4,171 words in five sections (879, 873, 761, 778, 880), all
inside the band. Twenty-eight cases: P1 twelve, M1 eight, P2 two, M2 one, P4
one, F2 one, F3 one, S1 one, T1 one. Eighteen have work dates of 2025-01 or
later, sixteen on the strictest reading. Fifteen are reused from this volume's
ledger, three taken from other volumes' registers (clinical alerting from
SIE 601; the ambient-scribe time-motion and radiology reader studies from
SIE 613) and ten are new. Nothing is placed more than twice here; four cases
reach the volume ceiling and are marked final. Three artefacts, three kinds
(template/specimen, calculation model, checklist); two are usable unmodified
and the budget model once its minutes-per-mode inputs are measured locally. Two
kinds repeat unit 1's, which C10a permits, and none repeats unit 4's.

**Canon against specification.** Resolved for canon. The specification grades
the METR trial and the Anthropic skill-formation trial Grade A; C2a and C2c
make both Grade B on the venue rule, and the re-grade is marked in the register
rather than inherited from this volume's earlier chapters. The specification still lists
that trial as an open item; the primary is recorded in C13 and cited on that
basis.

**What could not be supported.** No time-motion or logged-timing study of
approver minutes per AI-generated proposal exists, as C14 declares; the chapter
says so and uses clinical time-motion and reader studies as adjacent, named as
adjacent. No measured deployment of a risk-tiered review protocol on an
incumbent ERP, student-information or clinical system was located — searches
covered operator engineering accounts, pull-request mining preprints, clinical
informatics full text and regulator publications — so a platform operator's
risk-scored path is the nearest instance. The proportion of review comments
that are defect-related could not be recovered: the publisher's page omits it
and the course-hosted PDFs do not resolve. A further 2026 triage preprint
(arXiv 2610.11179) surfaced in search with no retrievable findings, so it is
not cited. The thinness is in the public record, not the search: review-minute
accounting is commercially confidential.

**Doubtful.** The risk-scored routing case is the chapter's best evidence and
its safety figures circulate in three inconsistent forms, one arithmetically
impossible. None is asserted; a return cycle with fetch budget should read
arXiv 2605.30208 in full.

**Blocked hosts.** `web.eecs.umich.edu` and `www.uber.com` gave no DNS answer.
`huggingface.co/papers/` 404ed on 2610.21144 and 2506.02954 and served
2601.00753 in full. Six fetch attempts, three successful.
