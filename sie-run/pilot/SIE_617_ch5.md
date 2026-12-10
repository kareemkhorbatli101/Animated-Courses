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
comprehension, and the numbers usually quoted
for a review budget have poor provenance: they trace to a review-tool vendor's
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
SIE 617, unit 8). Routing on size fails for the opposite reason: size predicts
review effort well, which is precisely why it does not discriminate risk. In
the triage study above, a size-only heuristic reached an AUC of 0.933 against
the full model's 0.9571 at predicting which pull requests would consume review
effort, so a size rule buys most of the effort prediction and none of the
consequence judgement. The variable that works is the one this programme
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
