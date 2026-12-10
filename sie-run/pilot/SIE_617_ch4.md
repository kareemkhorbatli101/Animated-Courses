# Chapter 4 — The perception gap

> **Volume:** SIE 617 — AI-Directed Construction: Specifying and Supervising
> Machine-Authored Code
> **Unit:** 4 of 12 · **Learning outcomes addressed:** LO4, with LO2 and LO3
> in the closing section
> **Status:** draft, 2026-12-10

The evidence on AI-assisted development (SIE 617, unit 3) was assembled with
one result deliberately left unexplained: experienced maintainers forecast
that they would be about 24% faster, took about 19% longer, and afterwards
still believed they had been about 20% faster. This chapter explains that
divergence as far as the evidence allows and marks the point where explanation
stops. Four mechanisms are offered and each is graded separately, because they
are not equally supported: ease mistaken for progress, time to first output
standing in for time to done, verification work discounted because producing
nothing feels like producing nothing, and an asymmetry in what a working day
leaves behind. The chapter then draws the consequence that puts this unit in a
construction course rather than a psychology one.

At the end of the chapter a reader can state what the gap is and is not, grade
a productivity claim by the instrument behind it, and run a perceived-against-
measured protocol on a real engagement with the comparisons correctly licensed.
Three artefacts support this; two are usable unmodified.

## 4.1 A divergence measured on the same people

```yaml
id: SIE617-04-01
title: A divergence measured on the same people
reading_minutes: 8
with_questions: 14
prerequisites: [SIE617-03-05]
cases: [CASE-metr-rct (P1), CASE-jetbrains-logs (M1), CASE-jorgensen-estimation (M2), CASE-genai-meta-analysis (M2)]
artefact: ART-617-04-A
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The perception gap is a within-study quantity. For one person, on one task,
under one set of conditions, it is the difference between what that person
reports about their own speed and what an instrument records of it. It is not
a disagreement between studies, and confusing the two makes the finding
disappear.

The object of the evidence unit (SIE 617, unit 3) was the disagreement between
studies, and that disagreement has been measured: a pre-registered 2026 meta-analysis of 23
studies and 27 effect sizes reports a pooled productivity effect of Hedges'
g 0.33, 95% confidence interval 0.09 to 0.58, with a heterogeneity statistic
of I² = 99% [B, 2026, 23 studies, pre-registered meta-analysis, read through
abstract renderings]. That statistic says the studies are not estimating one
quantity. The gap in this chapter is a different object entirely. It appears
inside a single trial, among people who have just done the work, and it
survives having done the work.

The core measurement is the 2025 maintainer trial. Sixteen experienced
open-source developers took 246 randomly assigned tasks on repositories they
maintain, 136 with AI tooling allowed and 110 with it disallowed. The
AI-allowed tasks took about 19% longer. Before starting, the same developers
forecast a reduction in completion time of about 24%; after finishing, having
lived through the outcome, they estimated they had achieved a reduction of
about 20%. Forecasters outside the trial were further out still, at 39% for
economics experts and 38% for machine-learning experts [B, 2025, 16
experienced maintainers, mature open-source repositories, preprint,
controlled, n=16]. Three of those four numbers are self-assessment and one is
measurement, and all of them were collected from the same people on the same
tasks.

An incorrect forecast is unremarkable; forecasts are hard. The post-hoc
estimate is the finding. It means the experience of doing the work did not
contain the information that the work had been slower, and that a practitioner
with full access to their own day had no usable signal about its length.

A second instance, with a different instrument and a different population,
points the same way. A 2026 longitudinal analysis paired 151,904,543 logged
editor events from 800 devices across four development environments with a
survey of the people using them. Four hundred of the devices belonged to
developers using the vendor's assistant at least monthly between April and
October 2024 and 400 to developers who never used it, over October 2022 to
October 2024; 62 professionals completed the survey and five were interviewed.
On monthly trend, typed characters rose by 587 a month for assistant users
against 75 for non-users, deletions by 102 against 7.6, and editor window
activations by 6.4 against a fall of 7.6. In the survey, 82.3% reported that
the assistant had slightly or significantly increased their productivity,
while 53.2% reported no change in context switching, against a telemetry trend
that ran the other way. The authors state that AI "does not uniformly reduce
developer effort" and that such shifts frequently occur in ways that "elude
developers' conscious awareness" [B, 2022–2024, 800 devices, 151.9m events,
vendor-authored, conflicted]. They are careful that the user and non-user
comparison is descriptive and that self-selection could explain part of it.
The result is carried here because the publisher is the vendor of both the
editors and the assistant and published findings unfavourable to itself, which
is the credibility test this programme applies to interested sources.

None of this is new to AI. Reviews of software effort estimation report an
average effort overrun on the order of 30% to 40% across surveyed projects, a
consistent bias towards over-optimism, no substantial improvement in accuracy
over decades of study, and 90% confidence effort prediction intervals that
contain the actual effort only 60% to 70% of the time [B, 2004–2007, review of
estimation studies, read through search-index renderings]. Age does not weaken
that result: the claim is about the stability of a judgement bias across
changes of tooling, and the 2025 and 2026 measurements sit alongside it as
current instances. What assistance appears to change is the magnitude of the
error and, in at least one controlled setting, its sign.

### Questions

1. **(applied)** Take the MERIDIAN attendance-to-fee posting exercise. Write
   the smallest logging scheme that would detect a perception gap in your own
   work on it, naming the quantity measured, the quantity reported and the
   comparison between them.
2. **(evidence drill)** A manager states: "the published evidence disagrees
   with itself, so my team's own impression is as good a guide as any." Grade
   the two claims inside that sentence separately and say which of the cases
   in this section bears on each.
3. **(diagnostic)** `print: drop` Which of the following is the perception
   gap? (a) two trials reporting opposite signs; (b) a forecast that proved
   wrong; (c) a belief about one's own completed work that diverges from the
   measured record of it; (d) a pooled effect with high heterogeneity.

## 4.2 Ease mistaken for progress

```yaml
id: SIE617-04-02
title: Ease mistaken for progress
reading_minutes: 8
with_questions: 13
prerequisites: [SIE617-04-01]
cases: [CASE-fol-physics (P1), CASE-foresight-bias (P1), CASE-anthropic-skill (P1)]
artefact: null
outcome: LO4
durability: durable
review_by: 2030-06
```

The first mechanism is that the felt quantity is effort, and effort is read as
a signal about progress with the sign inverted. Work that goes easily feels
productive; work that is laborious feels unproductive. Where ease and progress
come apart, perception follows ease.

The cleanest demonstration is not from software. A randomised comparison
inside a large introductory physics course taught the same content twice, once
by active instruction and once by passive lecture from experienced and highly
rated instructors, with identical content and handouts in both arms. Students
in the active arm learned more on the test and rated their own learning lower.
The authors attribute the inversion to students reading the extra cognitive
effort of active work as evidence of poorer learning, and they draw the
institutional conclusion explicitly: evaluating instruction by students'
perception of learning could promote inferior methods [A, 2019, introductory
physics course, randomised, peer-reviewed; the effect sizes were not
recoverable from the copy available here]. Both halves matter. Perception
tracked ease rather than outcome, and in that setting it was wrong in sign,
which is the same failure mode as the maintainer trial in a domain where the
outcome can be marked objectively.

The laboratory mechanism behind it is well characterised. Judgements of
learning made while the material to be tested is still in view are inflated,
an effect named foresight bias; subjective ease of processing raises those
judgements, on the heuristic that what is easily taken in will be easily
retrieved; and procedures that make learners sensitive to the conditions of
the eventual test correct the judgement, with the theory-based correction
transferring to new material and the mnemonic one not [A, 2006, laboratory,
peer-reviewed]. The analogy to reviewing generated code is close enough to be
worth stating and not close enough to be evidence: the diff is in view while
the judgement about having understood it is made, exactly the condition that
inflates the judgement. This is a mechanism with Grade A support in its own
domain and no test in a software setting. It is offered as a candidate
explanation, not as a measured cause.

One controlled software instance does separate fluency from competence. In a
2026 trial, 52 mostly junior engineers worked with an unfamiliar asynchronous
library, half with a sidebar assistant and half by hand. The assisted arm
finished about two minutes faster, which was not statistically significant
(p = 0.391), and scored 50% against 67% on an immediate comprehension quiz
(Cohen's d 0.738, p = 0.01), with the largest gap on debugging [B, 2025–2026,
52 mostly junior engineers, preprint, controlled, n=52]. The assisted
engineers had produced working code and had understood it less well. The two
quantities moved in opposite directions within one session, which is what the
fluency account predicts and what no self-report would have surfaced. Skill
formation is taken up separately (SIE 617, unit 10); the point here is
narrower, that the sensation of competence and the measurement of it are
different readings.

For construction work the consequence is specific. During generation the
engineer's felt signal is produced largely by the rate at which output
appears, and output appears at a rate set by the generator. The quantities the
engineer is accountable for — whether the invariant holds, whether the write
is gated, whether the failure branch is the specified one — do not emit a
comparable signal. A specification clause that was never checked produces no
sensation at all. This is why the specification is the artefact that survives
the generation (SIE 617, unit 1) and why its conformance has to be audited
rather than felt.

Graded honestly, this is the strongest of the four mechanisms and still not
strong. It rests on a randomised cross-domain result in which perceived and
measured outcomes moved in opposite directions, a laboratory account of why,
and one controlled software instance in which fluency and comprehension came
apart. No experiment has manipulated fluency in a software task and measured
the resulting error in perceived speed. The gap between "this explains the
maintainer trial" and "this is consistent with the maintainer trial" is not
closed by anything located for this chapter.

### Questions

1. **(judgement drill)** A team lead proposes to evaluate two candidate
   assistants by giving eight engineers a week with each and asking which felt
   better to work with. Constraints: no budget for a controlled comparison, a
   decision needed in three weeks, and a codebase the engineers know well.
   Decide what to do, and state what your chosen approach cannot establish.
2. **(case extension)** Take the physics-course result and change one
   variable: the test is sat three months later rather than immediately. Say
   which of the two measured quantities you would expect to change, which
   claim in this section would weaken, and what you would need to know to
   settle it.
3. **(evidence drill)** Grade the following as written: "studies show that
   developers who feel more productive with AI are in fact less productive."
   Identify every step in that sentence that the cases in this section do not
   support.

## 4.3 Time to first output, and the work that follows it

```yaml
id: SIE617-04-03
title: Time to first output, and the work that follows it
reading_minutes: 9
with_questions: 14
prerequisites: [SIE617-04-02]
cases: [CASE-google-internal (P1), CASE-nber-agents (P1), CASE-jetbrains-logs (M1), CASE-perceived-shift (M1), CASE-meta-ach (P1), CASE-curl-slop (F2), CASE-linearb-pr (P4)]
artefact: ART-617-04-B
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The second mechanism is substitution of one duration for another. What a
developer can perceive directly is the interval from deciding what to write to
having something to look at. What the organisation pays for is the interval
from accepting a task to having a merged change that holds. Assistance
compresses the first interval reliably, and the first interval is the one that
is felt.

Operator measurement bears this out at the level of the inner loop. A large
technology operator instrumented its own completion programme and reported a
roughly 6% reduction in coding iteration duration — the interval between
builds and tests — for more than 10,000 engineers across eight languages over
three months at 90% confidence, with suggestion acceptance reported at 25% in
2022 and 37% by 2024 [B, 2022–2026, >10,000 engineers, operator measurement,
conflicted]. The measured quantity is explicitly the inner loop. It is a real
measurement of a real interval, and it is not time to a merged change; it is
carried despite its span because the measure's definition, not its value, is
the teaching point.

Where the longer interval has been measured, it moved the other way. A
firm-level study of roughly 300 million aggregated work events across 718
firms and more than 700,000 employees found that adoption was followed by
about 30% more lines, 20% more commits and 23% more pull requests, with no
statistically significant change in the rate at which issues and epics were
resolved, and a 49% increase in time from pull request submission to merge
[C, 2021–2026, 718 firms, telemetry, working paper, read through secondary
summaries]. The intervals that got shorter and the interval that got longer
are not the same interval, and only one of them is perceptible from inside the
editor.

The editor telemetry shows where the displaced work goes. In the 2026
longitudinal analysis, deletions rose by 102 a month for assistant users
against 7.6 for non-users, and window activations rose where they fell for
non-users; the authors' summary is that AI-assisted workflows appear to
reconfigure where effort occurs rather than how much effort is perceived [B,
2022–2024, 800 devices, vendor-authored, conflicted]. More was produced and
more was thrown away, within a fragmented pattern of attention that the people
living it did not report.

Perception studies describe the same displacement from the inside. A 2026
longitudinal mixed-methods study of professional engineers found 82% reporting
that they spent less time writing code, with the balance of their work tilting
modestly towards verification over the study period, and proposes supervisory
engineering work — directing the tool, evaluating its output, correcting its
errors — as a work category in its own right [C, 2026, professional engineers,
preprint, perception-based, participant count not recovered]. That study
measures perception, which is precisely what makes it evidence about
perception rather than about time.

The third mechanism follows. Verification is work that produces nothing
visible when it succeeds, and it is discounted accordingly. A directed test
generation system deployed at a large platform operator produced 571 tests
from 4,660 candidate mutants; 73% of the generated tests were accepted by
engineers and 36% were judged relevant to the stated hardening concern [B,
2024, large platform operator, conflicted]. Accepting takes a moment and is
logged; judging relevance is the engineering and is not. The cost is also
transferable: a single maintained project saw low-quality AI-generated
security submissions surge to roughly eight times the usual weekly rate in one
week, with secondary reporting of the maintainer's figures putting AI noise at
about 20% of incoming reports by mid-2025 [B/C, 2025–2026, single project,
maintainer's own account]. The person who generates and the person who
verifies are often not the same person, and only the first has the sensation
of speed.

One widely circulated set of review figures is excluded here, and the
exclusion is instructive. A vendor benchmarks report covering more than 8.1
million pull requests across 4,800 teams in 42 countries is the source of
several multiples now quoted for AI review latency. The publisher's own pages
give a 30-day merge rate of 32.7% for AI pull requests against 84.4%
otherwise, a first-review wait of 17.6 hours against 3.4, and a multiple of
about 5.2; third-party posts quote 4.6 times, 5.25 times and 5.3 times from
the same dataset, and the publisher does not disclose how a pull request is
classified as AI-generated [D, 2026, vendor benchmark, classification method
undisclosed]. One dataset, four circulating multiples and an undisclosed
classifier support no assertion about review burden. The figures are used in
this chapter only as grading material. No rigorous measurement of reviewer
time on AI-authored changes against comparable human-authored ones was
located; the search covered the 2026 pull-request mining literature, the
published engineering posts of four platform operators, and the benchmark
publications of the developer-intelligence vendors themselves.

### Questions

1. **(applied)** On LEDGERWORKS, instrument one delegated change end to end so
   that inner-loop time and time-to-merged are recorded separately, and state
   which of the two your team's current tooling already records.
2. **(judgement drill)** A delivery manager reports that median time from
   first prompt to a working local build has halved since adoption, and asks
   to publish this as a 50% productivity improvement. Decide what may be
   published, and name the one additional measurement that would make the
   stronger claim available.
3. **(case extension)** Take the directed test generation result and change one
   variable: the engineers who accept the generated tests are also the people
   who will be paged when the hardened component fails. Say what you would
   expect to happen to the 73% and the 36%, and why that does not settle
   whether the tests are good.

## 4.4 What the instrument counts, and what self-report is evidence of

```yaml
id: SIE617-04-04
title: What the instrument counts, and what self-report is evidence of
reading_minutes: 9
with_questions: 15
prerequisites: [SIE617-04-03]
cases: [CASE-ziegler-acceptance (M1), CASE-zoominfo-copilot (P1), CASE-so-survey-2025 (M1), CASE-slr-markers (M2), CASE-bny-dx (M1), CASE-dora-2025 (M1), CASE-dora-misattrib (P4)]
artefact: ART-617-04-B
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The fourth mechanism is an asymmetry in what the day leaves behind. A
suggestion that was accepted leaves code, and a memory of a problem solved. A
suggestion that was read, rejected and replaced by hand leaves ordinary work
that would have happened anyway. The accepted case is retrievable and the
rejected case is not, so a retrospective judgement built from retrieval is
built from the favourable half of the record.

The instrumentation reinforces exactly that half. A 2022 study paired 2,631
survey responses from users of a completion assistant with usage measurements
from their editors and reported a mean acceptance rate of 27%. Of the
candidate telemetry measures, the acceptance rate of shown suggestions was the
best predictor of perceived productivity, better than counts of accepted
suggestions, volume of code contributed, or the persistence of accepted
completions in the codebase [C, 2022, 2,631 respondents, vendor-authored,
conflicted; correlation coefficients not recoverable here]. Read as the
authors read it, that is a result about monitoring a completion system. Read
as a result about people, it is sharper: the strongest available predictor of
how productive a developer feels is how often they said yes, and not what
became of the code afterwards. A single-organisation rollout to more than 400
developers measured the same family of quantities — 33% acceptance, 20% by
lines of code, developer satisfaction 72% — and no measure of time to done at
all [C, 2023–2024, >400 developers, instrumented deployment, n>400].

The near-miss is where the asymmetry costs money, and it is invisible to an
acceptance counter. In a developer survey of more than 49,000 respondents
across 177 countries, 46% reported not trusting the accuracy of AI output
against 31% the year before, about 3% reported high trust, and 66% named
almost-correct answers as a leading frustration [B, 2025, >49,000 respondents,
conflicted]. An almost-correct suggestion is accepted — it is nearly right —
and then consumes review and debugging time that the acceptance event has
already scored as a success.

Behind all of this sits the measurement-instrument problem established with the
evidence base (SIE 617, unit 3). A 2026 systematic review of this literature counted 187
distinct productivity or productivity-related markers in use, with an
individual study typically using about five, and found positive results
concentrated in perceived and tendency-based findings while objective and
statistically evaluated results contained substantially more neutral and
negative ones [C, 2026, systematic review, preprint, read through search-index
rendering]. The consequence for a practitioner is immediate: with 187 markers
available and no convention about which to use, the choice of instrument
substantially predicts the sign of the answer, and the instruments that
flatter are the ones that are cheapest to run.

Cheapest of all is asking. A 2026 study at a large bank collected 2,989
developer responses and 11 interviews using a developer-experience survey
framework, found satisfaction with coding assistants high but reported time
savings relatively modest, and argued that perception-based measures need to
be weighed against objective ones such as changes in commit frequency [C,
2026, 2,989 responses, operator's own survey, read through search-index
rendering]. The 2025 industry survey of nearly 5,000 technology professionals,
fielded 13 June to 21 July 2025 with around 90% reporting AI use at work,
frames AI as an amplifier of the delivery system it lands in and reports that
framing as correlational, with delivery throughput improved year on year and
instability as the counterweight; the figure of around 30% expressing little
or no trust in AI-generated code is carried as [C, publisher-secondary], and
its breakdowns disagree as they circulate — 23 against 7, 30 against 5, and a
49% "somewhat" in one rendering — so no breakdown is asserted here. The
sentence about building the wrong thing faster, widely attributed to that
report, is consultancy and vendor commentary and is not report text [D, 2025,
commentary, provenance exercise]. Amplification is unit 9's subject (SIE 617,
unit 9); the relevance here is that a survey instrument measures what
respondents believe about their delivery system.

The ruling this chapter asks a student to apply is therefore narrow and
absolute. Self-report is not evidence of productivity. It remains valid
evidence of satisfaction, of acceptance, of sentiment and of retention risk,
and those are real claims that a vendor or a platform team may legitimately
make and that an employer may legitimately care about. The defect is
substitution: taking a satisfaction instrument's output and reporting it as a
time or a quality result. "Our developers report that the assistant makes
their work more enjoyable" is supportable from a survey. "Our developers are
20% faster" is not, and the maintainer trial is the demonstration that the two
can point in opposite directions in the same people.

### Questions

1. **(evidence drill)** A vendor page states: "90% of surveyed developers
   report completing tasks faster." Write the strongest claim this supports,
   the grade it carries, and the single additional instrument that would be
   needed before a speed claim could be made.
2. **(applied)** On CARELINE, pick one delegated change and list every
   productivity marker your tooling could emit for it. Classify each as
   perceived, volume, interval or outcome, and identify which ones your
   current dashboard would show a director.
3. **(discussion)** The field has 187 markers and no standard. One position is
   that a programme should adopt a single instrument and enforce it; another is
   that any single instrument will be gamed and the honest response is a small
   panel of disagreeing measures. Both positions are held by credible
   practitioners. Take one and say what it costs.

## 4.5 Measuring instead of judging

```yaml
id: SIE617-04-05
title: Measuring instead of judging
reading_minutes: 9
with_questions: 14
prerequisites: [SIE617-04-04]
cases: [CASE-ai-debt-wild (M1), CASE-gruschke-feedback (P1), CASE-metr-rct (P1, grading reference), CASE-jorgensen-estimation (M2)]
artefact: ART-617-04-A
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

Here is the reason this unit sits in a construction course. An engineer who
cannot tell whether they are faster also cannot tell whether they are more
careful. The two judgements are made by the same faculty from the same
material: a recollection of how the work felt. Carefulness is, if anything,
the more treacherous of the two, because the review that felt thorough is the
review that went fluently, and a review goes fluently when the code reads
plausibly. Plausible-and-wrong is the characteristic defect class of
machine-authored code (SIE 617, unit 6), which is to say the defect class best
adapted to producing a comfortable review.

What can be measured is where defects are found. A 2026 scanning study
examined 302,600 verified AI-authored commits across 6,299 repositories and
five assistants, running static analysis before and after each commit: 484,366
introduced issues, 89.3% of them code smells, more than 15% of commits from
every assistant introducing at least one issue, and 22.7% of the introduced
issues still present at the latest revision [C, 2026, 6,299 repositories,
preprint, large-scale scanning]. The last figure is the one that bears on
carefulness. It is not a measure of what was generated but of what nobody
caught, which is the only direction from which a review protocol can be
evaluated from outside the reviewer's head.

That is the connection to the two units that follow this one in the delivery
order. The review protocols proportionate to risk (SIE 617, unit 5) decide
what is read line by line, what is property-tested and what is accepted on
tests alone; the verification standards by consequence (SIE 617, unit 7) fix
the floor for deterministic system-of-record code. Neither can be calibrated
by the reviewer's confidence that enough was read, because that confidence is
produced by the same mechanism that produced the 20% belief. They have to be
instrumented: defects found in review against defects found later, counted by
class of change, with the escape window stated. A protocol that cannot produce
those two counts cannot be shown to be working, and an engineer who reports
that their reviews are thorough has reported a feeling.

The honest limit on all of this is that logging does not repair judgement. In
two experiments with students and professionals, estimators who were
over-confident in the accuracy of their effort estimates remained
over-confident in spite of repeated and timely outcome feedback, and the
authors note an earlier study in which estimators given explicit
estimate-against-actual feedback were no more accurate than a group given none
[B, 2007, students and professionals, controlled, read through search-index
renderings]. Taken with the estimation-accuracy reviews above, the implication
is that the productivity log is not a cure for the gap. No published
measurement of whether such a log improves calibration under AI assistance was
located; the search covered the estimation-research literature, the 2026
reviews of AI-assisted development and this volume's own evidence base. What
the log produces is a record that does not depend on the belief. The belief
may well persist; the decision no longer has to rest on it.

Three comparisons and three licences follow, and the artefacts below enforce
them. Within-person assignment of comparable tasks to AI-allowed and
AI-disallowed, randomised at the point of starting, licenses a causal
statement about that person on that codebase for tasks of that class.
Before-and-after adoption licenses a description of a trend and nothing
causal, because adoption coincides with every other thing that changed.
Forecast against actual licenses a statement about calibration only, and
belief against actual licenses a statement about the size and sign of the gap.
None of the three licenses a transfer to another team.

Where explanation runs out should be said plainly. The four mechanisms in this
chapter have not been tested jointly, none has been experimentally manipulated
in a software setting, and their relative contributions to the maintainer
trial's 39-point swing between forecast and outcome are unknown. The trial's
own authors reviewed 21 candidate properties of their setting and judged the
evidence supportive for five — over-optimism about the usefulness of AI, high
developer familiarity with the repositories, large and complex repositories,
low tool reliability, and implicit repository context — with evidence against
six, including the objection that the outcome measure or the estimator was not
robust. That inventory is reported here as a methodological aside about how
the trial assessed itself, not as support for any mechanism above; it is an
inventory of candidates, not a decomposition. One further detail is worth
recording because two chapters of this volume have failed on it: the trial's
numeric 95% interval for its headline estimate is absent from the paper's
prose. The method is stated — 95% intervals from HC3 standard errors, formed
around the coefficient and transformed to a speedup ratio, with clustered and
bootstrap standard errors reported as somewhat wider — and the bounds
themselves appear only in the figures. The number was not missed; it is not
written down. Finally, the four-mechanism account assembled here is a
composition of separately evidenced parts and carries its own grade as a
framework: **Grade C**, whatever the grades of its components.

### Questions

1. **(applied)** On MERIDIAN, run ART-617-04-A over five tasks from the
   attendance-to-ledger fee posting exercise and report your calibration hit
   rate against the 90% intervals you recorded, with the one task where the
   sign was wrong written up in full.
2. **(judgement drill)** Your team's log shows a 14% median reduction in time
   to done with AI allowed, over 23 tasks on one service, and the reviewer
   escape count is unchanged. A director asks whether the organisation should
   adopt the tool across eleven teams. Decide what you say, and name the
   quantity whose absence most limits your answer.
3. **(evidence drill)** A colleague argues that because outcome feedback did
   not improve estimation accuracy in the controlled studies, the productivity
   log required by this course is pointless. Identify the step in that
   argument that does not follow, and name what the log is for.

## Artefacts

### ART-617-04-A — Perceived-against-measured instrument

**Kind:** measurement protocol · **Version:** 1.0, 2026-12 · **Owner role:**
the engineer, for their own log; the aggregate held by an engineering manager
who is contractually barred from using it in appraisal · **Usable without
modification:** yes, for a team that already works in discrete tasks ·
**Feeds:** ART-617-04-B, ART-617-04-C, the review protocol (SIE 617, unit 5),
the verification dossier (SIE 617, unit 7)

Blank form. One row per task. Fields T1 to T5 are sealed at the point of
starting and are not visible again until A2 has been written.

```
BEFORE STARTING (sealed)
  T1  task id; one sentence in terms of the record, not the code
  T2  forecast minutes to DONE, where DONE = merged and acceptance test green
  T3  90% interval for T2: low / high, in minutes
  T4  mode, assigned by coin toss after T2 and T3 are written:
      AI-ALLOWED / AI-DISALLOWED
  T5  class: deterministic record-write / probabilistic glue / tooling
DURING
  D1  elapsed minutes, timer started and stopped; interruptions over 5 minutes
      excluded and logged separately
  D2  minutes by activity: specifying, prompting, waiting, reading or
      searching, writing by hand, reviewing generated output, testing, idle
  D3  generations shown / accepted / accepted-then-reverted
AT DONE
  A1  actual minutes to DONE
  A2  belief: how much faster or slower than without the tool, per cent,
      written before T2, T3 or D1 are reopened
  A3  defects found in review, by class, with reviewer named
AFTER THE ESCAPE WINDOW
  E1  defects traced to this change after merge, by class
  E2  reverted or amended, and why
PERIOD RULES
  P1  no comparison of A1 across modes below 20 tasks per person per mode
  P2  no defect comparison before 90 days of escape window have elapsed
  P3  sealed fields are never edited; a mistaken entry is annotated, not
      replaced
```

What each comparison licenses.

| Comparison | Licenses | Does not license |
|---|---|---|
| A1 across modes, same person, tasks randomised at T4 | a causal statement about this person, this codebase, this task class | transfer to other people, codebases or classes |
| A1 before and after adoption | a description of a trend | any causal claim |
| T2 and T3 against A1 | calibration: bias and interval hit rate | productivity |
| A2 against A1 | the size and the sign of the perception gap | productivity |
| D3 against A2 | whether the feeling tracks acceptance | anything about time or defects |
| A3 against E1 | review effectiveness for this task class | reviewer skill in general |
| A3 alone | nothing; a count of findings has no denominator | a defect rate |

Worked example — MERIDIAN, attendance-to-ledger fee posting, one engineer, 24
tasks over nine weeks.

```
Tasks:            24 (12 AI-ALLOWED, 12 AI-DISALLOWED by coin toss at T4)
Median T2:        95 min (ALLOWED) / 120 min (DISALLOWED)
Median A1:        138 min (ALLOWED) / 125 min (DISALLOWED)
Median A2:        "about 25% faster" (ALLOWED arm, self-reported)
Measured:         +10% median time in the ALLOWED arm
Gap (A2 vs A1):   wrong in sign on 9 of 12 ALLOWED tasks
90% interval hit: 14 of 24 (58%); expected 90%; the field benchmark for
                  estimation intervals is 60-70%
D2, ALLOWED arm:  specifying 18%, prompting 11%, waiting 7%, reviewing
                  generated output 24%, writing by hand 12%, testing 21%,
                  idle 7%
D3:               412 shown / 121 accepted (29%) / 23 accepted-then-reverted
A3 vs E1:         review found 11 defects; 4 escaped in 90 days, of which 3
                  were in the two tasks touching fee_ledger reconciled rows
Licensed:         this engineer was slower on this task class on MERIDIAN with
                  AI allowed; their calibration is poor in both arms and worse
                  in the ALLOWED arm; their reviews missed a disproportionate
                  share on the reconciled-rows class
Not licensed:     that the tool is slower for the team; that acceptance rate
                  of 29% means anything about time
```

**When not to use this.** Not below 20 tasks per mode: the comparison will be
noise and will be quoted anyway. Not where tasks are not interchangeable, so
that the coin toss at T4 cannot be honoured — a log of self-selected modes
measures task choice, not the tool. Not where the log can reach appraisal or a
performance review: a forecast that will be read as a commitment stops being a
forecast, and the instrument destroys its own input. Not as a measure of a
team's output to report upward; it measures one person's calibration and one
person's review effectiveness.

### ART-617-04-B — Claim-to-instrument decision table

**Kind:** decision table · **Version:** 1.0, 2026-12 · **Owner role:** the
engineer or reviewer assessing a productivity claim; held for a team by
whoever signs off tooling decisions · **Usable without modification:** yes ·
**Feeds:** the evidence-grade apparatus carried from SIE 601, unit 1;
ART-617-04-C

Blank form. Read the claim, find its row, apply the degradation.

| Claim as made | Instrument that could support it | What that instrument must show | Degrades to, without it |
|---|---|---|---|
| "We are N% faster" | time to done, within person, modes randomised per task | median A1 by mode over at least 20 tasks per mode | "we feel faster"; a satisfaction claim |
| "The tool saves N hours a week" | logged time by activity, before and after, same task classes | D2 totals by activity with the task mix held constant | an estimate of a belief, not of hours |
| "Acceptance is high, so it is working" | nothing | — | a statement about the tool's suggestion quality as perceived in the moment |
| "Quality improved" | escaped defects per change, by class, over a stated window | A3 and E1 with the window and the class named | "fewer review comments were raised" |
| "The team is more productive" | delivered change count on a constant definition, plus an instability measure | both, over equal periods either side | volume counts, which have moved without delivery moving |
| "Review is faster" | first-review wait and review duration, measured separately | both, with the AI classification rule disclosed | an unclassified latency figure |
| "Developers are happier" | a satisfaction survey | the instrument and the response rate | nothing further is needed; this is the claim the instrument supports |
| "Onboarding is faster for juniors" | time to first merged change, cohort by cohort | cohort definition and the task mix | an impression formed from the salient cases |

Worked example — LEDGERWORKS, assessing a vendor pitch.

```
Claim 1: "Teams using our assistant ship 40% more."
  Row:    "the team is more productive"
  Shown:  merged pull request counts, two quarters, no change definition,
          no instability measure
  Ruling: volume count. Degrades to a volume claim. Grade D as a performance
          claim; the method of attribution is undisclosed.
Claim 2: "92% of users say it saves them time."
  Row:    "developers are happier" / self-report
  Shown:  vendor survey, response rate not stated
  Ruling: supportable as satisfaction only. Not a time claim at any grade.
Claim 3: "Defect rates fell 18% in pilot teams."
  Row:    "quality improved"
  Shown:  defects per release, window not stated, no class breakdown
  Ruling: insufficient. Ask for the escape window and whether the
          deterministic posting path is separated from glue; a fall
          concentrated in glue would not license the pilot's conclusion for
          journal_lines work.
Action:  pilot accepted on Claim 2 only, scoped to developer satisfaction,
         with ART-617-04-A run on the period-close routine for the rest.
```

**When not to use this.** Not as a way to refuse all claims: the last row is
there because satisfaction is a legitimate finding and a table that grades
everything to zero will be ignored. Not for claims about model capability on
benchmarks, which is a different apparatus (SIE 605, unit 1).

### ART-617-04-C — Perception-gap analysis rubric

**Kind:** rubric or scoring guide · **Version:** 1.0, 2026-12 · **Owner
role:** the unit's assessor; shared with students before the log period opens
· **Usable without modification:** needs the local mark scale attached ·
**Feeds:** the individual productivity log assessment; the verification
dossier (SIE 617, unit 7)

Blank form. Marks honesty and inference, not estimation accuracy. A log whose
forecasts were accurate and whose analysis is thin scores below a log whose
forecasts were poor and whose analysis is exact.

```
1. INTEGRITY OF THE RECORD            weight 25
   Sealed fields completed before start; T4 assigned after T2 and T3; A2
   written before the sealed fields were reopened; corrections annotated
   rather than replaced. Any evidence of back-filling caps the whole log.
2. CALIBRATION COMPUTED, NOT ASSERTED weight 20
   Bias and 90% interval hit rate computed and reported with n. Hit rate
   compared against the stated expectation of 90%.
3. THE GAP IDENTIFIED AND SIZED       weight 20
   A2 against A1 reported per task with sign. At least one task where the
   sign was wrong written up: what the day felt like, and what the log says.
4. LICENSING CORRECT                  weight 20
   Every conclusion traced to a comparison the protocol licenses. Any
   transfer to another person, codebase or class is a fail on this criterion
   regardless of the rest.
5. WHAT THE LOG CANNOT SETTLE         weight 15
   Named explicitly: escape window not yet elapsed, task non-equivalence,
   small n, unmeasured defect classes.
```

Worked example — CARELINE, `Observation` unit normalisation, student log of
21 tasks.

```
1. INTEGRITY            22/25  Two tasks had T3 completed after starting;
                               annotated and declared by the student.
2. CALIBRATION          18/20  Bias -34% (optimistic), hit rate 11/21 (52%),
                               n reported. Compared with the 90% expectation.
3. GAP IDENTIFIED       20/20  Reported per task. The written-up task is the
                               pre-2020 unit quarantine: believed 30% faster,
                               measured 22% slower, and the student traces the
                               belief to the speed of the first draft.
4. LICENSING            12/20  Concluded that "the team should adopt the
                               assistant for FHIR facade work." Not licensed:
                               one person, one task class, 21 tasks.
5. CANNOT SETTLE        14/15  Escape window open; two task classes absent;
                               says so.
Total                   86/100 Distinction band. The licensing failure is the
                               single corrective, and it is the failure this
                               unit exists to prevent.
```

**When not to use this.** Not for marking the delivered module or the
verification dossier, which are assessed on the artefact and not on the
reflection. Not as a self-assessment form: criterion 1 cannot be marked by the
person who wrote the record.

## Assessment notes

**4.1 Q1 (applied).** A good answer separates the measured quantity from the
reported one and specifies when each is captured, with the forecast sealed
before the work. The strongest answers note that the belief must be recorded
before the log is reopened, because otherwise the instrument measures
arithmetic rather than perception. Answers that propose a satisfaction survey
have reproduced the defect the section describes.

**4.1 Q2 (evidence drill).** A good answer treats the two claims separately:
the heterogeneity of the published literature is measured and real, and the
inference from it to the adequacy of a team's impression does not follow,
because the impression's unreliability has itself been measured on the same
kind of people. The meta-analysis bears on the first claim and the maintainer
trial and the editor telemetry on the second. An answer that grades the whole
sentence once has missed the structure.

**4.2 Q1 (judgement drill).** A good answer does not pretend a controlled
comparison is available and does not accept a preference poll as evidence
about speed. It proposes a bounded within-person comparison on real tasks over
the three weeks, accepts that the result will be about those engineers on that
codebase, and states plainly that the outcome licenses an adoption decision
for that team only. The strongest answers note that on a well-known codebase
the published evidence predicts the smallest or negative effect, so the prior
is not neutral. Answers that recommend running the preference poll and acting
on it should say why the result is a satisfaction finding.

**4.2 Q2 (case extension).** A good answer predicts that the measured
advantage of active instruction persists or widens on a delayed test while the
perceived-learning gap is unlikely to invert, and recognises that a delayed
test strengthens rather than weakens the inversion claim. The strongest
answers identify what would settle it — a delayed measurement paired with a
contemporaneous rating — and note that the analogous software measurement does
not exist.

**4.2 Q3 (evidence drill).** The sentence fails in three places: "studies
show" overstates a single controlled trial and one cross-domain result;
"developers who feel more productive" imputes a correlation across individuals
that no located study measures; and "in fact less productive" transfers a
setting-specific result to developers in general. A good answer rewrites it to
the supportable form, which concerns one trial, one population and one
codebase class.

**4.3 Q1 (applied).** A good answer records a start event at task acceptance
and an end event at merge with the acceptance test green, keeps the inner-loop
interval as a separate series, and notes which of the two the existing tooling
emits by default. The expected finding is that the inner loop is instrumented
and time-to-merged is not, which is the asymmetry the section explains.

**4.3 Q2 (judgement drill).** A good answer permits publication of the
inner-loop figure as what it is, refuses the productivity framing, and names
time to merged change with a constant change definition as the missing
measurement. The strongest answers add that the published firm-level evidence
shows those two intervals moving in opposite directions, so the stronger claim
is not merely unsupported but implausible without the measurement.

**4.3 Q3 (case extension).** A good answer expects acceptance to fall and
judged relevance to rise, and then refuses the conclusion that the tests
improved: both figures are engineers' judgements, and a change in who bears
the consequence changes the judgement without changing the tests. The
strongest answers propose the mutant kill rate or an escaped-defect measure as
the quantity that would settle it.

**4.4 Q1 (evidence drill).** The supportable claim is that in a vendor-run
survey a stated proportion of respondents reported a perception of faster
completion, with no response rate disclosed; Grade D as a performance claim
and usable only as sentiment. The missing instrument is time to done on
comparable tasks with mode assignment. Answers that soften the claim to "most
developers are faster" have inflated it.

**4.4 Q2 (applied).** A good answer produces a classified list and then
identifies that the markers reaching the dashboard are the perceived and
volume ones, because those are the cheap ones. The strongest answers note
which of the outcome markers would require a stated escape window before it
could be reported at all.

**4.4 Q3 (discussion).** This is a genuine disagreement and both positions are
defensible. A good answer takes one and pays its cost: the single-instrument
position must say what it loses when the instrument is gamed and name the
instrument it would accept; the panel position must say how a decision gets
made when the measures disagree, and who adjudicates. Answers that recommend a
panel without an adjudication rule have deferred the problem.

**4.5 Q1 (applied).** A good answer reports the hit rate with n and does not
round it into a claim about the tool. The written-up task should trace the
belief to a specific experience — the speed of a first draft, a fluent review
— rather than to a general statement about optimism. Honest reporting of a bad
hit rate scores above a good hit rate reported without n.

**4.5 Q2 (judgement drill).** A good answer declines to recommend
organisation-wide adoption on one person's or one team's log, states what the
log does license, and names the missing quantity: the escaped-defect count
over a completed window, or equivalently whether the unchanged review count
reflects unchanged escapes. The strongest answers offer to run the same
protocol in two or three unlike teams rather than to generalise from this one.

**4.5 Q3 (evidence drill).** The argument equivocates between two purposes:
the controlled studies tested whether feedback improves the accuracy of
estimates, and the log exists to produce a record that does not depend on the
estimate. A good answer separates them and states the log's purpose as
decision evidence and defect-location measurement, not as calibration
training.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source |
|---|---|---|---|---|---|---|---|
| CASE-metr-rct | P1 | B | Randomised trial: 16 experienced maintainers, 246 tasks (136 AI-allowed, 110 disallowed) in repositories they maintain, ~1.1M lines; AI-allowed tasks ~19% longer; forecast ~24% faster, post-hoc belief ~20% faster; external forecasters at 39% (economics) and 38% (ML) | Open-source maintainers / software | 2025-02 to 2025-03 | 2025-07 | Becker, Rush, Barnes, Rein (METR), arXiv 2507.09089. Full text read this cycle through `huggingface.co/papers/2507.09089` per C16e; arxiv.org and metr.org blocked. Grade B under C2a (preprint, controlled, not peer-reviewed), not the A in the syllabus and the unit 1 register. **Fourth and final permitted placement in the volume**, on the perceived-against-measured aspect; the trial's internal time-allocation and 21-factor material is reported inside that single placement and the 95%-interval finding in section 4.5 is a methodological aside, marked here as referenced in grading, not a placement (C12k) |
| CASE-jetbrains-logs | M1 | B, conflicted | 151,904,543 logged editor events from 800 devices (400 using the vendor's assistant at least monthly April–October 2024, 400 never), four IDEs, October 2022 to October 2024, plus 62 completed surveys from 1,231 invitations and five interviews; monthly trend: typed characters +587 against +75, deletions +102 against +7.6, window activations +6.4 against −7.6, external pastes +1 against +0.4 (p=0.03), debugging instances no significant trend against −0.46 (p<0.001); 82.3% reported productivity increased, 56.5% reported less time coding, 53.2% reported no change in context switching; authors state AI "does not uniformly reduce developer effort", that workflows "reconfigure where effort occurs, rather than how much effort is perceived", and that shifts occur in ways that "elude developers' conscious awareness" | JetBrains / IDE vendor and its users | 2022-10 to 2024-10 | 2026-01 | Vorobev et al., "Evolving with AI: A Longitudinal Analysis of Developer Logs", arXiv 2601.10258, accepted ICSE 2026 per the conference programme listing. Full text read through `huggingface.co/papers/2601.10258`. Publisher is the vendor of both the IDEs and the assistant, so conflicted; authors state the user/non-user comparison is descriptive and self-selection may explain part of it. Two placements here, on the perception-against-telemetry divergence and on effort redistribution |
| CASE-jorgensen-estimation | M2 | B | Reviews of software effort estimation studies: average effort overrun on the order of 30–40% across surveyed projects; consistent bias towards over-optimism; no substantial improvement in estimation accuracy across the period reviewed; 90% confidence effort prediction intervals contain the actual effort only 60–70% of the time; expert judgement dominates practice and formal models are not substantially more accurate | Software projects, cross-sector | 1994 to 2007 | 2004 (Empirical Software Engineering); 2007 (review of 16 studies) | Jørgensen, "A review of studies on expert estimation of software development effort" and the 2007 review of estimation-accuracy studies, Simula-hosted copies; read through search-index renderings only, so graded down from the A the peer-reviewed venues would otherwise carry. Carried despite age under the structural provision: the claim is about the stability of a judgement bias, with 2025–2026 instances alongside |
| CASE-genai-meta-analysis | M2 | B | Pre-registered meta-analysis: 10,115 records screened, 23 studies, 27 effect sizes; productivity Hedges' g 0.33 (95% CI 0.09–0.58, p = 0.008) with I² = 99%; no significant effect on learning | Evidence synthesis across the published literature | 2026 | 2026-05 | Maier et al., arXiv 2605.04779; pre-registered with published method, so M2 at Grade B; abstract read through search-index renderings. Reused from the unit 3 register; used here for the between-study quantity against which the within-person gap is defined; third placement in the volume |
| CASE-fol-physics | P1 | A | Randomised comparison inside a large introductory physics course: identical content and handouts, active instruction against passive lecture by experienced and highly rated instructors; students in the active arm scored higher on the test and rated their own learning lower; authors attribute the inversion to extra cognitive effort being read as poorer learning, and warn that evaluating instruction by students' perception of learning could promote inferior methods | Undergraduate physics teaching, US university | 2016 to 2019 | 2019-09, PNAS 116(39) 19251–19257, DOI 10.1073/pnas.1821936116 | Deslauriers, McCarty, Miller, Callaghan, Kestin; peer-reviewed, so Grade A. Primary not opened from this session (PNAS, PubMed cookie wall, and a university-hosted PDF copy did not resolve); design, direction and the authors' institutional conclusion read through search-index renderings and the publishing institution's own account, and the effect sizes are therefore not reported. Mechanism evidence from outside software engineering, flagged as such in the body; carried despite age with 2025–2026 software instances alongside |
| CASE-foresight-bias | P1 | A | Judgements of learning made while the material to be tested is in view are inflated (foresight bias), with subjective ease of processing raising them; mnemonic-based and theory-based procedures both corrected the illusion as reflected in judgements and in self-regulated study time, and only the theory-based correction transferred to new material | Laboratory, cognitive psychology | 2004 to 2006 | 2006, Journal of Experimental Psychology: Learning, Memory and Cognition | Koriat and Bjork, "Mending metacognitive illusions"; peer-reviewed, so Grade A for the mechanism in its own domain. Abstract and the laboratory's own posted copies read through search-index renderings. Used in the body as a candidate mechanism with no software-setting test, and explicitly not as evidence about engineers |
| CASE-anthropic-skill | P1 | B | Randomised trial: 52 mostly junior engineers, Python users, none familiar with the asynchronous library used; assisted arm averaged 50% on an immediate comprehension quiz against 67% hand-coding (Cohen's d 0.738, p = 0.01), largest gap on debugging; assisted arm ~2 minutes faster, not significant (p = 0.391) | Laboratory, mostly junior engineers | 2025 to 2026 | 2026-01-29 | Shen and Tamkin, arXiv 2601.20245; sidebar assistant, not agentic. Preprint reporting controlled measurement: Grade B under C2a. Reused from the unit 1 and unit 3 registers; used here on the fluency-against-competence aspect; third placement in the volume |
| CASE-google-internal | P1 | B, conflicted | Operator's internal completion programme: ~6% reduction in coding iteration duration (the interval between builds and tests) for >10,000 engineers across eight languages over three months at 90% confidence; 25% acceptance for suggestions visible >750ms in 2022, 37% by 2024; 2.6% of all code model-contributed in 2022 | Large technology operator | 2022 to 2026 | 2022-07; 2024-06; 2026-01 | Google Research posts and Tabachnyk et al., arXiv 2601.19964 (LLM4Code '26 at ICSE '26); hosts did not resolve, read through search-index renderings. Operator is also the tool's vendor. Reused from the unit 3 register; used here on the inner-loop measure; third placement in the volume |
| CASE-nber-agents | P1 | C | ~300m aggregated work events, 718 firms, >700,000 employees; after adoption +30% lines, +20% commits, +23% pull requests, no significant change in Jira issue and epic resolution, +49% pull-request-to-merge time | Cross-sector software organisations | 2021 to 2026-03 | 2026 | Chen and Stratton, NBER working paper w35275; nber.org blocked, read through secondary summaries only. Reused from the unit 1 and unit 3 registers; used here on the divergence between the compressed and the lengthened interval; **fourth and final permitted placement in the volume** |
| CASE-perceived-shift | M1 | C | Longitudinal mixed-methods study of professional software engineers: 82% reported spending less time writing code, the balance of work tilting modestly towards verification over the study period, and the authors propose supervisory engineering work — directing the tool, evaluating output, correcting errors — as a work category | Professional software engineers | 2025 to 2026 | 2026-05 | Vella and Blincoe, "The Impact of AI Coding Assistants on Software Engineering: A Longitudinal Study", arXiv 2605.23135; preprint, perception-based instrument, hosts did not resolve and `huggingface.co/papers` was not attempted within the fetch budget, so figures are from search-index renderings and the participant count was not recovered. Grade C |
| CASE-meta-ach | P1 | B, conflicted | Directed seeding: deployment late October to 31 December 2024 produced 571 tests from 4,660 candidate mutants; 73% of tests accepted by engineers but only 36% judged relevant to the stated hardening concern; mutant kill rates 12–15% against 2.0–2.4% for the earlier coverage-driven generator | Large platform operator (Messenger, WhatsApp) | 2024-10 to 2024-12 | 2025, FSE Companion; arXiv 2501.12862 | Foster et al.; read through search-index rendering; authors are the operator's own engineers and the system is its own. Reused from the unit 2 and unit 3 registers; used here on the accept-against-judge distinction; third placement in the volume |
| CASE-curl-slop | F2 | B/C | Low-quality AI-generated security submissions surged to ~8x the usual weekly rate in one week; secondary reporting of the maintainer's figures puts AI-generated noise at ~20% of incoming reports by mid-2025; bounty closed January 2026 having paid ~$86,000 for 78 confirmed vulnerabilities | curl project | 2025-05 to 2026-01 | 2025-05; 2026-01 | Maintainer's own published account plus independent press; the 20% share is secondary reporting of his figures. Reused from the unit 1 and unit 3 registers; used here on the transfer of verification cost to a party that did not generate; third placement in the volume |
| CASE-linearb-pr | P4 | D | Vendor benchmarks report covering >8.1 million pull requests across 4,800 teams in 42 countries; publisher's own pages give a 30-day merge rate of 32.7% for AI pull requests against 84.4% otherwise, a first-review wait of 17.6 hours against 3.4, and a multiple of about 5.2; third-party posts quote 4.6x, 5.25x and 5.3x from the same dataset; how a pull request is classified as AI-generated is not disclosed | Developer-intelligence vendor | 2025 to 2026 | 2026 | LinearB 2026 Software Engineering Benchmarks Report and the publisher's own summary pages, located through search-index renderings; third-party multiples traced to DEV Community and aggregator posts. Grade D: classification method undisclosed and the circulating figures are mutually unreconciled. Used only as grading material and as a provenance exercise; supports no assertion about review burden |
| CASE-ziegler-acceptance | M1 | C, conflicted | 2,631 survey responses from users of a completion assistant matched to usage measurements from their editors; mean acceptance rate 27%; of the candidate telemetry measures, the acceptance rate of shown suggestions was the best predictor of perceived productivity, better than counts of accepted suggestions, volume of code contributed, or persistence of accepted completions | GitHub / completion assistant users | 2022 | 2022-06, MAPS '22; reprinted 2024, Communications of the ACM, DOI 10.1145/3633453 | Ziegler et al., "Productivity Assessment of Neural Code Completion", arXiv 2205.06537. `huggingface.co/papers/2205.06537` returned 404 and arxiv.org is blocked; figures read through search-index renderings of the preprint and the CACM reprint, and the correlation coefficients were not recovered, so the strength of the central comparison could not be assessed: Grade C rather than the B a full reading of the method would support. Authors are employed by the tool's vendor. Carried despite age because the instrument it validates is still the one in production use, with 2023–2026 instances alongside |
| CASE-zoominfo-copilot | P1 | C | Company-wide assistant rollout to more than 400 geographically dispersed developers, evaluated with telemetry and satisfaction surveys: average suggestion acceptance 33%, 20% by lines of code, developer satisfaction 72%; no measure of time to completion reported | ZoomInfo / enterprise software | 2023 to 2024 | 2025-01 | Bakal et al., arXiv 2501.13282; P1 at Grade C per C12a, n>400; preprint host did not resolve, read through search-index rendering. Reused from the unit 3 register; used here on what the instrument set omitted; second placement in the volume |
| CASE-so-survey-2025 | M1 | B, conflicted | Developer platform's annual survey, >49,000 respondents across 177 countries, fielded late May to June 2025: 46% do not trust the accuracy of AI output against 31% the previous year; ~3% report high trust; 66% name almost-correct answers as a leading frustration; circulating figures from the same instrument disagree | Cross-sector developers | 2025-05 to 2025-06 | 2025-07 | Stack Overflow 2025 Developer Survey; survey and publisher hosts blocked, read through search-index renderings and independent reporting. Publisher has a commercial interest in developer sentiment. Reused from the unit 3 register; used here on the near-miss asymmetry; second placement in the volume |
| CASE-slr-markers | M2 | C | Staged systematic review of AI coding assistants and developer productivity: 187 unique productivity or productivity-related markers across the literature, individual studies typically using about five; positive findings concentrated in perceived and tendency-based results while objective and statistically evaluated results contain substantially more neutral and negative ones; concludes the evidence does not support context-independent conclusions | Evidence synthesis across the published literature | 2026 | 2026-11 | Wittig, Mailach, Siegmund, "Fragmented Markers, Mixed Results", arXiv 2611.21632; preprint, hosts did not resolve, figures read through search-index renderings. Reused from the unit 3 register; used here on the instrument-choice consequence for a practitioner; second placement in the volume |
| CASE-bny-dx | M1 | C | Developer-experience survey framework deployed across a large bank: 2,989 developer responses and 11 in-depth interviews; satisfaction with coding assistants high while reported time savings were relatively modest; authors argue perception-based measures must be weighed against objective ones such as commit-frequency change, and call for holistic evaluation | BNY Mellon / financial services | 2025 to 2026 | 2026-02, ICSE-SEIP '26 | Chen (CMU) with BNY Mellon co-authors and Talwalkar, "Beyond the Commit: Developer Perspectives on Productivity with AI Coding Assistants", arXiv 2602.03593; venue confirmed from the ICSE 2026 programme listing. `huggingface.co/papers/2602.03593` returned 404 and arxiv.org is blocked, so the figures beyond the sample are from search-index renderings: Grade C. Work date inferred from the submission date and not stated in the renderings |
| CASE-dora-2025 | M1 | B | Structured survey of nearly 5,000 technology professionals, fielded 13 June to 21 July 2025; ~90% report AI use at work; AI framed as an amplifier of existing strengths and dysfunctions, reported as correlational; delivery throughput improved year-on-year with instability as the counterweight; ~30% reported as expressing little or no trust in AI-generated code, with renderings disagreeing on the breakdown (23/7 against 30/5, and a 49% "somewhat" in one rendering) | Cross-sector | 2025 | 2025 | DORA / Google, 2025 State of AI-assisted Software Development Report; dora.dev and the publisher's announcement blocked, read through search-index renderings. Trust figure carried as [C, publisher-secondary] and no breakdown asserted, per C13.3 revised; the "throughput up, stability down" summary is corrected in the body. Reused from the unit 1 and unit 3 registers; third placement in the volume |
| CASE-dora-misattrib | P4 | D | The sentence about building the wrong thing faster, widely attributed to the 2025 survey report, could not be found in any rendering of it; near-identical wording appears in a consultancy's perspective piece and a developer-intelligence vendor's post | Consultancy and vendor commentary | 2025 | 2025 | Thoughtworks perspective article and a vendor engineering blog post, located through search-index renderings. Reused from the unit 3 register; used here on provenance only; supports no assertion about the report; second placement in the volume |
| CASE-ai-debt-wild | M1 | C | 302,600 verified AI-authored commits across 6,299 GitHub repositories and five assistants, static analysis before and after each commit; 484,366 introduced issues, 89.3% code smells; >15% of commits from every assistant introduced at least one issue; 22.7% still present at the latest revision | Public GitHub repositories | 2026 | 2026-03 | Liu, Widyasari, Zhao, Irsan, Chen, Lo, arXiv 2603.28592; large-scale scanning study, M1 per C12a, grade held at C because the preprint is unreviewed and the host did not resolve. Reused from the unit 1 and unit 3 registers; used here on the persistence figure as a carefulness measurement; **fourth and final permitted placement in the volume** |
| CASE-gruschke-feedback | P1 | B | Two experiments with students and professionals: estimators over-confident in the accuracy of their effort estimates remained over-confident in spite of repeated and timely outcome feedback; the authors cite an earlier study in which estimators given explicit estimate-against-actual feedback were no more accurate than a no-feedback group; they suggest feedback can help calibrate intervals but is not sufficient alone | Students and software professionals | 2005 to 2007 | 2007; subsequent journal publication | Gruschke and Jørgensen, Simula-hosted copy; read through search-index renderings, so graded down from the peer-reviewed venue's A. Carried despite age under the structural provision: it is the only located controlled evidence on whether outcome feedback repairs estimation over-confidence, and no AI-setting replication was found |

## Handback note

**Counts.** Body 3,847 words in five sections (694, 694, 808, 792, 859), all
inside the band. Twenty-two cases: P1 nine, M1 seven, M2 three, P4 two, F2
one; thirteen dated 2025-01 or later; thirteen reused, nine new. Nothing is
placed more than twice here, and three cases reach the volume's ceiling and
are marked final: `CASE-metr-rct`, `CASE-nber-agents`, `CASE-ai-debt-wild`.
Three artefacts, three kinds, two usable unmodified.

**Canon against specification.** Two conflicts, resolved for canon. The
specification grades this unit's evidence Grade A; the maintainer trial is a
preprint reporting controlled measurement, so it is carried at B under C2a and
C2c and the A in the unit 1 register is not inherited. The two exhausted vendor
trials (C12f) are cited nowhere here; the meta-analysis, the systematic review
and three new telemetry cases do that work.

**The METR interval, closed.** C16e works: `huggingface.co/papers/2507.09089`
served the full paper. The numeric 95% interval is not in its prose at all.
The method is stated - 95% intervals from HC3 standard errors, formed around
the coefficient and exponentiated to a ratio, clustered and bootstrap errors
noted as somewhat wider - and the bounds appear only in figures. Two chapters
recorded the number as unrecoverable; unwritten is the better description. The
same reading yielded the 136/110 task split, the 39% and 38% expert forecasts,
acceptance of under 44% of generations, and the authors' 21-factor
self-assessment.

**Absences.** No experiment has manipulated fluency or salience in a software
setting, so all four mechanisms are candidates and the composition carries
Grade C (C2d). No measurement was found of whether a predicted-against-actual
log improves calibration under AI assistance; the nearest evidence says
outcome feedback did not repair over-confidence. No rigorous measurement of
reviewer time on AI-authored changes exists; the vendor figures circulating in
its place are excluded and said to be.

**Blocked.** arxiv.org, metr.org, nber.org, dora.dev, pubmed, pnas, one
university mirror. `huggingface.co/papers` 404s for two arXiv papers: a gap in
that route, not in the record.

**On the unit.** Teachable and correctly placed. One objection: the
specification's "wrong in sign in one controlled trial" understates it - the
sign error is in the post-hoc belief, not only the forecast.
