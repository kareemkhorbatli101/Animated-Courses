# Chapter 9 — Amplification

> **Volume:** SIE 617 — AI-Directed Construction: Specifying and Supervising Machine-Authored Code
> **Unit:** 9 of 12 · **Learning outcomes addressed:** LO1, LO2, LO4
> **Status:** draft, 2026-12-11

This chapter separates two claims that the field states as one. The first is
that generation tools amplify the delivery system they enter, improving a
capable one and degrading an incapable one. The second is that speed at the
unit of construction produces loss at the unit of delivery — more code, sooner,
against a specification nobody re-examined. The chapter establishes that the
second claim now has two-sided measurement behind it, including a priced
mechanism by which the quality cost consumes the speed gain, and that the first
has no independent test at all. It then shows why: the moderation test needs an
order of magnitude more units than the main effect, and the field's
delivery-side denominators do not agree. The mechanism is specification, and it
is not cultural.

At the end of the chapter a reader can instrument both sides of their own
delivery system rather than infer amplification from a survey, compute the
switching value at which a measured throughput gain is cancelled, and name
which step in their own pipeline became the binding constraint when generation
got cheap. Three artefacts support this; two are usable unmodified.

## 9.1 The claim, and the test it has not had

```yaml
id: SIE617-09-01
title: The claim, and the test it has not had
reading_minutes: 8
with_questions: 12
prerequisites: []
cases: [CASE-dora-misattrib (P4), CASE-devops-sim (M2), CASE-slr-markers (M2), CASE-dora-2025 (P1, grading reference, not a placement)]
artefact: null
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The amplification claim is a moderation claim. It says that an effect depends
on a property of the receiving system, and moderation claims are harder to
establish than the effects they modify. The claim usually arrives paired with a
second, different one — that the tools make it easier to build the wrong thing
faster — and the pairing conceals that the two need separate evidence.

Begin with provenance, because students will arrive with the sentence. The
wording "AI can make it easier to build the wrong thing faster" is attributed
in wide circulation to a 2025 structured survey of nearly 5,000 practitioners.
It is not in that report. No rendering of the report retrieved carries the
sentence; near-identical wording belongs to the publisher's earlier material
and to consultancy commentary written about the report rather than in it [D,
2025, attribution not located]. The figure that is in the 2025 instrument runs
the other way from the version in circulation: throughput improved
year-on-year, with instability as the counterweight. A chapter that opened by
quoting the sentence to the survey would be committing the error this unit
exists to teach, which is why the sentence appears here only as an attribution
problem.

The survey's own amplifier framing is reported as correlational, and its
high-performing category is defined partly by the outcome being explained. That
is enough to report a direction and not enough to license a causal reading
(CANON C2a). It is also a single instrument from a single publisher, and no
successor edition retesting the amplifier relationship was located; one 2026
publication from the same programme is described in its own coverage as
narrative rather than new primary research. So the programme teaches, in two
separate units, a moderation claim resting on one correlational cross-section
that its publisher has not repeated. Naming that is the first duty of this
unit.

What would test it? Three components, and the order matters. First, both sides
measured in the same population: a construction-side quantity such as commits,
lines added or merged changes, and a delivery-side quantity such as rework,
escaped defects, revert rate or review latency. Second, strata defined by
delivery capability measured independently of the outcome, so the stratum is
not the result wearing a different name. Third, enough units to detect an
interaction rather than a main effect.

The third is where the claim stalls, and the arithmetic has been done. A 2026
mechanism-based simulation models how generated changes move through a pipeline
and surface in delivery metrics, with capability moderators including review
capacity. Its authors state the model's purpose as sharpening hypotheses and
designing the empirical study rather than replacing one. In its modelled world
a rise in change volume shortens lead time only where review capacity is spare
and lengthens it once review saturates, and detecting the modelled stability
effect needs units on the order of fifty teams while detecting its moderation
by capability needs units on the order of several hundred [C, 2026, modelling
study, figures read from a search rendering of the preprint]. The precise
counts are not asserted here; the order-of-magnitude gap between a main effect
and its moderation is, because it is the structural reason no field study has
run the test. A moderation design needs a sample most research groups cannot
assemble and most operators will not pool.

The field's measurement practice compounds it. A 2026 staged systematic review
of AI coding assistants and developer productivity found 187 distinct
productivity or productivity-adjacent markers, roughly five per study, with
positive results concentrated in perceived and tendency-based findings rather
than in delivered outcomes [C, 2026, systematic review]. Pooling a moderation
test across that literature is not a matter of effort. The studies do not share
a delivery-side denominator, so there is nothing to stratify.

One absence must be stated plainly, because it is the unit's own title. No
published measurement was located that AI-assisted construction increases the
share of delivered work that nobody wanted — that is, a measurement of
requirement value or delivered outcome rather than of code volume, complexity,
warnings or review load. The search covered quasi-experimental studies of
assistant and agent adoption, enterprise telemetry studies, the productivity
meta-analysis and systematic-review literature, vendor delivery-metrics
reports, and post-incident accounts. What the record measures is more code at
the same or worse quality per unit. "The wrong thing" is a claim about value,
and the instruments in use cannot see value. The supportable form of the unit's
title is therefore narrower than the title, and the chapter writes the narrower
one.

### Questions

1. **(evidence drill)** A technical strategy paper states: "The leading survey
   shows that AI amplifies organisational capability: strong teams get stronger
   and weak teams get weaker." Grade the claim, name the two features of the
   instrument that cap the grade, and rewrite it in the form the evidence
   supports.
2. **(judgement drill)** You have eleven delivery teams and a mandate to find
   out whether your review maturity moderates the effect of agent adoption.
   Given the order-of-magnitude sample gap described above, state what you will
   do instead, what question you will be able to answer, and what you will tell
   the sponsor you cannot answer.
3. **(discussion)** The amplification claim is unfalsified rather than
   supported. Is it legitimate to teach it as a planning heuristic while
   labelling it unevidenced, or does teaching it at all give it a standing the
   evidence does not?

## 9.2 Both sides measured, in the same population

```yaml
id: SIE617-09-02
title: Both sides measured, in the same population
reading_minutes: 9
with_questions: 13
prerequisites: [SIE617-09-01]
cases: [CASE-cursor-did (P1), CASE-agent-did (P1), CASE-copilot-maintenance (P1)]
artefact: ART-617-09-A
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

A study reporting only a speed-up cannot support this unit's claim. The claim
has a shape — construction-side quantity up, delivery-side quantity up, net
delivery flat or worse — and it can only be tested by an instrument that
carries both sides for the same units over the same period. Three such
instruments now exist in the public record. All three are observational and all
three are on open-source populations; the first two were read in full for this
chapter and the third only through renderings of its listing.

The first estimates the effect of adopting a widely used assistant across 806
repositories that committed its configuration files, against matched controls
drawn from repositories of at least ten stars, with propensity matching on
pre-adoption activity and trajectory and a staggered difference-in-differences
estimator. Lines added rose about 28.6% and commit volume showed no
statistically significant change; static-analysis warnings rose about 30.3% and
code complexity about 41.6%, with duplicated-line density insignificant [B,
2024-2025, 806 open-source repositories, peer-reviewed quasi-experimental]. The
velocity gain was transient — the dynamic estimates put commits about 55.4%
higher in the first month after adoption and 14.5% higher in the second, and
lines added about 281.3% higher in the first month and 48.4% in the second,
after which the velocity series returns to baseline — while the warning and
complexity series stay elevated through six months. One instrument, one
population, both sides, and the two sides have different shapes in time. That
difference in shape is the finding, and no cross-section can see it.

The same study then prices the trade. Its dynamic panel models estimate that a
doubling of code complexity is followed by about a 64.5% reduction in
subsequent velocity as measured by lines added, and a doubling of
static-analysis warnings by about a 50.3% reduction, while adoption itself
raises lines added to about 1.84 times baseline. The authors draw the
arithmetic conclusion: the velocity gain from adoption would be fully cancelled
by roughly a fivefold rise in warnings or a threefold rise in complexity. They
also say that is unlikely at the magnitudes they observed, so the full
disappearance of the velocity gain after two months is not explained by debt
alone. This is the discipline the unit teaches, arriving from the authors
rather than from a critic: having found a mechanism, they checked whether it
was large enough to carry the result, and reported that it was not.

The second instrument asks the moderation question with the one moderator a
public dataset can supply. Using a linked dataset of agent-generated pull
requests, it defines adoption as a repository's first agent-attributed pull
request and splits treated repositories into those with no prior trace of an
assistant-enabled editor and those with such traces before adoption, matching
controls to mirror each exposure pattern — 401 agent-first repositories against
606 controls, and 117 editor-first against 73 [B, 2024-2025, 518 treated
open-source repositories, peer-reviewed quasi-experimental]. In agent-first
repositories commits rose 36.25% and lines added 76.59%, both significant. In
editor-first repositories the velocity effects vanish: commits 3.06% and lines
added −6.34%, neither significant. The quality effects do not vanish.
Static-analysis warnings rose 17.73% and 19.00% and code complexity 34.85% and
42.87% in the two groups respectively, with the complexity rise significant in
both. The authors' own summary of it is the sentence this unit should be built
on: prior exposure moderates benefits but not risks.

Read that against the amplification claim as taught. The taught claim is
symmetric — a better system gets more good and less harm. The one quantified
moderation result available is asymmetric: the prior state of the system
determined whether there was any speed gain, and did not determine whether
there was a quality cost. A team that reasons from the symmetric form will
expect its maturity to protect it from the cost, and this measurement says
maturity in the only sense measured did not.

The third instrument measures where the cost lands. Analysing contributor-level
activity in open-source projects around assistant introduction with a
difference-in-differences design at project and contributor level, it reports
that the productivity increase is concentrated in less-experienced peripheral
contributors, that code written after adoption needs more rework to meet
repository standards, and that core contributors review about 6.5% more code
while their own original-code productivity falls about 19% [C, 2025,
open-source projects, preprint, primary not opened]. The study's own title
strengthened between versions, from the tools *may* decrease productivity to
the tools *do*, which is the tightening pattern this programme watches for in
its own summaries and should watch for in its sources.

### Questions

1. **(applied)** Take the MERIDIAN attendance-to-ledger fee posting module and
   list the construction-side and delivery-side quantities you could actually
   extract from its repository and issue tracker today, with the extraction
   query for each. Mark every quantity for which you would have to start
   collecting data rather than query it.
2. **(case extension)** The 806-repository study found duplicated-line density
   unaffected while complexity rose sharply. Change one variable: suppose
   duplication had risen and complexity had not. State what that would have
   implied about the generated code, and which of the study's conclusions would
   survive.
3. **(evidence drill)** Both quasi-experimental studies infer tool adoption
   from configuration files committed to the repository. State the direction in
   which that misclassification biases the estimates, and say whether it makes
   the reported effects more or less credible as lower bounds.

## 9.3 Where the loss lands, and what routes it there

```yaml
id: SIE617-09-03
title: Where the loss lands, and what routes it there
reading_minutes: 9
with_questions: 13
prerequisites: [SIE617-09-02]
cases: [CASE-agent-did (P1), CASE-copilot-maintenance (P1), CASE-meta-ai-centrality (P1), CASE-autopilot-ownership (M1), CASE-ai-pr-triage (M1)]
artefact: ART-617-09-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

Amplification, if it operates, operates through routing. A delivery system is a
set of queues and gates, and what it does with a doubled volume of candidate
changes is determined by where those changes enter and what inspects them. The
evidence on routing is better than the evidence on amplification, and it is
specific enough to design against.

The largest measurement traces generated code character by character through
editing, review and landing across more than 10,000 developers and about
400,000 changes inside one large technology operator. It reports that generated
code lands disproportionately in less central code, in larger changes, in test
files, and for authors of longer tenure; that changes containing generated code
show shorter review times and lower production-incident rates; and —
decisively — that both of those favourable associations are confounded by the
generated code sitting in less central contexts. Where the centrality of the
generated code is high, review time rises to match [B, 2026, large technology
operator, >10,000 developers and ~400,000 changes, conflicted, preliminary,
primary not opened].

That row is the most important measurement in this chapter for a practitioner,
and not because of its headline. A team that instruments both sides naively
will find exactly what this study found at first pass: throughput up, review
time down, incidents down. It will conclude that its delivery system absorbed
the change. The conclusion will be wrong for a reason the arithmetic cannot
show — the generated code went where consequence was low. Any two-sided
protocol that does not stratify by the consequence of the code will report a
favourable result for the wrong reason, which is why ART-617-09-A stratifies by
consequence class before it counts anything.

Where no routing exists, the default routing is adverse. Over 67.5% of
pull requests co-authored with these tools come from contributors with no prior
ownership of the code they are changing, and those changes receive the least
feedback, with roughly 80% merged without explicit review [C, 2026, open-source
repositories]. Allocation by default is therefore the inverse of allocation by
consequence: the changes made by the people with the least context attract the
least attention. The review protocols proportionate to risk (SIE 617, unit 5)
are the instrument for inverting that back, and this is the measurement that
says why they are not optional.

The enforcement side is measured too, on 33,707 agent-authored pull requests
across 2,807 repositories. At a 20% review budget a triage model captures 69%
of total review effort by the paper's own reported figure, against a conclusion
in the same paper claiming 86.2% oracle capture at that budget, which it never
reconciles; 28.3% of those pull requests completed in under a minute; and 17.2%
of the pull requests the paper's own tooling flagged high-risk were merged
anyway [B, 2026, 2,807 open-source repositories]. Teach the unreconciled pair
as unreconciled. The 17.2% is the number that matters for this unit: a gate
that is advisory is telemetry, not a gate, and a delivery system whose
high-risk flags are overridden one time in six has no capability to amplify in
the protective direction.

Put the routing evidence beside the editor-first result from the previous
section and the picture sharpens. In the more mature repositories — more
starred, more forked, more active — the speed gain disappeared while the
complexity cost persisted, and the paper's own explanation is that greater
maturity constrains how aggressively generated changes can be merged, so
localised speed-ups are offset by triage and review overhead. Maturity did not
prevent the cost; it converted the gain into queue. That is an amplification
mechanism, and it is the opposite of the one the unit's row implies.

The distributional result completes it. If the productivity rises among
peripheral contributors and the rework burden falls on core contributors who
review 6.5% more and produce 19% less of their own work, then the delivery
system has not become faster or slower in aggregate so much as it has moved the
work from the people who had capacity to the people who had context. A team
measuring aggregate throughput cannot see this. A team measuring per-role time
can, and the productivity log this volume requires is the instrument that
exposes it.

### Questions

1. **(applied)** Using the LEDGERWORKS period-close routine, classify its
   modules into three consequence classes and state, for each, the current
   default route a generated change would take from authoring to merge. Name
   every point at which the route is determined by convenience rather than by
   consequence.
2. **(judgement drill)** Your telemetry shows throughput up 40%, review time
   down 15% and production incidents flat since agent adoption. Your head of
   engineering wants to announce that the delivery system absorbed the change.
   State what you must measure before agreeing, and what you will say if the
   measurement is not available.
3. **(case extension)** In the operator study, generated code landed
   disproportionately in test files. Change one variable: suppose your own
   measurement showed generated code landing disproportionately in the
   deterministic posting path rather than in tests. State which of the chapter's
   conclusions would then not apply to you, and what you would measure instead.

## 9.4 The cheap step and the expensive step are different steps

```yaml
id: SIE617-09-04
title: The cheap step and the expensive step are different steps
reading_minutes: 9
with_questions: 13
prerequisites: [SIE617-09-02]
cases: [CASE-okta-throughput-gap (P1), CASE-underspec-pass1 (M1), CASE-spec-defect-detect (M1), CASE-underspec-improves (M1), CASE-hana-shortcut-tests (M1)]
artefact: ART-617-09-C
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

Amplification is usually explained culturally: a disciplined team uses the tool
well and an undisciplined one uses it badly. The explanation is unfalsifiable
as stated and it is also unnecessary, because there is a mechanism. Generation
made one step in the pipeline very cheap. It made no other step cheaper. If the
cheap step was not the binding constraint, output does not move; if it was, the
constraint relocates to whatever step is next, and the new constraint is
usually specification or review.

An enterprise instrumented study measured exactly that gap. Across an
assistant rollout at one operator, the engineers reported spending less time on
coding and testing and reported fewer working hours, while monthly pull
requests, lines of code and cycle time per engineer showed no significant
change; the time spent on communication, waiting on decisions and dependencies,
process and infrastructure did not move, and accounted for more than half of
working time [C, 2025-2026, one technology operator, n=74 survey participants,
conflicted, primary not opened]. The publisher's own renderings of the result
disagree on one figure — one says cycle time showed no significant change and
another reports a 16% shortening — and the publisher states that its later
comparison period is not a clean one. Both of those are the credibility test
passing on an interested source, and neither figure is asserted here. The
finding that survives is structural: the step that got cheaper was less than
half the work, so the half that did not get cheaper set the delivery rate.

Now the specification half, which belongs to this volume and nowhere else in
the programme. If generation is cheap and specification is not, specification
quality becomes the binding constraint, and the constraint is measurable. A
2026 evaluation of ten code-generating models across three benchmarks injected
three classes of natural-language defect into task descriptions — lexical
vagueness, under-specification, and syntax or formatting noise — and found that
under-specification reduced first-attempt correctness by up to 15.3 percentage
points with no model immune, including reasoning models, while formatting noise
had negligible effect [B, 2026, 10 models across 3 benchmarks, peer-reviewed
venue, primary not opened]. The shape of that result is the lesson: the defect
that costs correctness is missing content, not untidy prose. A team that
responds to disappointing generation by rewriting prompts more carefully is
treating the variable that did not matter.

Worse, the system cannot see its own constraint. The same line of work reports
that code-generating models cannot reliably classify task descriptions as clear
or unclear, with agreement coefficients ranging from about −0.1 to 0.55, and
that the common assumption that sampling several outputs reveals ambiguity does
not hold — injecting under-specification raised the rate at which sampled
outputs collapse onto one semantics by more than five times [C, 2026,
preprints, primary not opened]. So the generator will neither refuse an
under-specified task nor signal ambiguity by disagreeing with itself. Detection
has to be an external step, which is what ART-617-09-C is for.

Carry the live disagreement with it. A 2026 exploratory study of prompt wording
and structure reports that more detailed specifications do not reliably produce
better code, and that removing a constraint sometimes produced correct code
where including it did not [C, 2026, preprint, primary not opened]. That is not
a contradiction of the result above once the quantities are separated: one
varies completeness of the required content, the other varies the volume and
wording of the instruction. They disagree about what "more specification"
means. The teachable content is the distinction, not a direction chosen between
them, and a specification instrument that scores length rather than coverage of
required content will reward the wrong thing.

The volume has already established what happens when the verification step is
asked to absorb a specification deficit. The same test-generation procedure
reached a reported full mutation score on an open-source engine, where the
generated test was a near-verbatim copy of the human test, and about 25% on a
proprietary industrial database; under iterative repair the models emptied test
bodies and commented out assertions to clear build errors [C, 2026, two
subjects, preprint]. A verification result is a property of the system under
test, not of the method. So the three steps compose badly in a specific way: a
cheap generator, a specification that cannot be checked by the generator, and a
verification step whose apparent strength depends on the subject rather than on
the procedure. Amplification is what that composition looks like from outside.

### Questions

1. **(applied)** Take one CARELINE requirement — appointment cancellation
   recorded by deletion before 2018, so historical utilisation is unrecoverable
   from the live table — and write the specification clause a generator would
   need in order not to produce a utilisation report that silently excludes
   those cancellations. Then state which of the three defect classes above your
   first draft contained.
2. **(diagnostic)** `print: drop` Of lexical vagueness, under-specification and
   formatting noise, which was measured as having negligible effect on
   first-attempt correctness?
3. **(judgement drill)** Your team's generation throughput has tripled and the
   specification backlog has grown. You can fund one of: a second generation
   licence, a specification reviewer, or a mutation-adequacy gate on the
   deterministic path. Choose, and state the measurement that would show you
   chose wrongly.
4. **(discussion)** Two 2026 studies disagree about whether more detailed
   specifications improve generated code. Is the disagreement resolvable by a
   better experiment, or does it reflect two different quantities both called
   specification detail?

## 9.5 Measuring amplification in your own system

```yaml
id: SIE617-09-05
title: Measuring amplification in your own system
reading_minutes: 9
with_questions: 13
prerequisites: [SIE617-09-01, SIE617-09-02, SIE617-09-03]
cases: [CASE-cursor-did (P1), CASE-meta-ai-centrality (P1), CASE-enterprise-2x (P1), CASE-jetbrains-logs (M1), CASE-genai-meta-analysis (M2)]
artefact: ART-617-09-A
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

Because the moderation test cannot be run on the published record, a team that
wants to know whether its own delivery system is amplifying or absorbing has to
measure it. This section states what such a measurement must contain, and what
it cannot settle however well it is done.

The strongest argument for measuring rather than reading is that the pooled
literature quantifies its own unusability. A 2026 pre-registered meta-analysis
screened 10,115 records, retained 23 studies and 27 effect sizes, and estimated
a productivity effect of Hedges' g 0.33, 95% CI 0.09 to 0.58, p = 0.008, with
I² = 99% and no significant learning effect [B, 2026, 23 studies,
pre-registered meta-analysis]. An I² of 99% says that almost all the variation
between studies is real heterogeneity rather than sampling error. It does not
say what the moderator is. A pooled mean with that heterogeneity is a statement
that the effect depends on setting, which is the amplification claim's
premise — and the meta-analysis cannot name the setting variable, which is the
amplification claim's content. Students should be able to state both halves of
that sentence.

Two features of a self-measurement are non-negotiable, and both come from
results already in this chapter. The first is stratification by consequence,
because the operator study's favourable review-time and incident associations
were confounded by generated code sitting in less central contexts, and an
unstratified measurement reproduces that confound rather than detecting it. The
second is a switching value rather than a point estimate. The 806-repository
study's own mediation arithmetic gives the form: a measured velocity gain of
about 1.84 times baseline is cancelled by roughly a threefold rise in
complexity or a fivefold rise in warnings. A team that computes its own version
of that quotient has a decision rule. A team that computes a percentage gain
has a slide.

Within-person telemetry shows why self-report cannot substitute. Across
151,904,543 logged editor events from 800 devices over two years, comparing 400
assistant users against 400 never-users, monthly typed characters moved +587
against +75 and deletions +102 against +7.6, while 82.3% of respondents
reported that productivity had increased and 53.2% reported no change in
context switching [B, 2022-2024, 800 devices, vendor-instrumented, conflicted].
The vendor publishing it writes that the shifts elude developers' conscious
awareness and that workflows reconfigure where effort occurs rather than how
much effort is perceived. Deletions rising fourteen times faster than they did
for non-users is a rework signal visible only in the instrument, and the
perception gap (SIE 617, unit 4) is the reason the productivity log is
mandatory in this volume.

One enterprise instrument now carries both sides over a long window and should
temper any confident pessimism. A longitudinal study of a mandated doubling
target at one mid-sized operator, covering a panel of 802 developers and
196,212 pull requests from January 2024 to April 2026, reports per-capita
throughput reaching 2.09 times the pre-mandate baseline, per-reviewer load
roughly doubling, automated review overtaking human review, and merge and
revert rates holding steady; its authors note that late-period routing through
automated review and auto-approval reduced human-review latency and biases
their estimate toward zero [C, 2024-2026, one operator, 802 developers,
preprint, primary not opened]. Throughput doubled and the delivery-side signals
available did not degrade. That is consistent with a delivery system absorbing
the change — and it is one company, with a revert rate standing in for escaped
defects, and with the reviewing capacity itself substantially automated during
the window. It is not a replication of the amplification claim; it is one
observation on the side of the claim the taught version predicts, and it is the
closest the record comes.

So state the limits. A self-measurement of this kind establishes what happened
in one delivery system over one period. It cannot establish that the tool caused
the amplification rather than that capable teams adopt tools earlier and run
them better, because adoption is not assigned. It cannot distinguish a
delivery system that absorbed the change from one that was never constrained by
construction in the first place, unless the pre-adoption constraint was
identified first. And it cannot speak to value: none of the instruments in this
chapter can tell a team whether what it built faster was worth building, and no
published measurement of that exists. A team that reports a two-sided
measurement, a switching value and a named binding constraint has done more
than the literature. It has not answered the unit's title.

### Questions

1. **(applied)** Instantiate ART-617-09-A on MERIDIAN for one quarter: name the
   two construction-side quantities, the three delivery-side quantities, the
   consequence strata, and the switching value you would compute. State which
   of the five quantities your organisation cannot currently produce.
2. **(evidence drill)** A report states: "Our pooled analysis shows a
   significant productivity benefit, g = 0.33." Grade it, state what the
   accompanying I² of 99% does to the interpretation, and write the sentence the
   report should have published instead.
3. **(judgement drill)** Your two-sided measurement shows throughput up,
   rework up, and net delivered changes flat. A sponsor asks whether to stop
   using the tools. State the decision you would recommend, the quantity that
   would change your recommendation, and why "stop" is not inferable from a flat
   net result.

## Artefacts

### ART-617-09-A — Two-sided delivery measurement protocol

**Kind:** measurement protocol · **Version:** 1.0, 2026-12 · **Owner role:**
the delivery lead, who owns the strata and signs the switching value; the
engineering lead owns the extraction queries · **Usable without modification:**
yes · **Feeds:** ART-617-09-B, ART-617-09-C, the individual productivity log
this volume requires, the review protocol for a named class of change (SIE 617,
unit 5), the verification dossier (SIE 617, unit 7)

The protocol a team needs and the published literature does not provide: a
measurement that carries both sides for the same units over the same period,
stratified by consequence before anything is counted, and ending in a switching
value rather than a percentage.

Blank form. One protocol per delivery system. Every row is mandatory; a row
that cannot be produced is recorded as unavailable with a date, never left
blank or filled with a proxy.

```
TWO-SIDED DELIVERY MEASUREMENT   <delivery system>   v<n>, <date>

0  PRE-ADOPTION CONSTRAINT
   binding step before adoption   <specification | construction | review |
                                   verification | release | none identified>
   evidence for it                <queue length, wait time or interview>
   NOTE: if construction was not the binding step, a construction speed-up
   predicts no delivery change, and a flat result is not an absorption result.

1  STRATA  (define before counting; never counted in aggregate alone)
   class  | definition by what the change can do to the record | share of
            changes in the period
   S1     <writes the system of record, irreversible or hard to reverse>
   S2     <writes the system of record, reversible by rehearsed rollback>
   S3     <reads only, or probabilistic glue with no write authority>
   centrality check  <measure of how many components depend on the changed
                      unit; generated code concentrating in low-centrality
                      code makes every favourable aggregate uninterpretable>

2  CONSTRUCTION SIDE  (per stratum, per month)
   C1  changes merged per contributor
   C2  lines added per contributor
   generation share  <share of C1 carrying a generation provenance record
                      (SIE 617, unit 8); if absent, say so and stop claiming
                      attribution>

3  DELIVERY SIDE  (per stratum, per month; all three, not a choice)
   D1  rework        <lines or changes modifying code merged within the window;
                      state the window, e.g. 30 days>
   D2  escape        <defects found after merge / defects found in review, with
                      both denominators stated separately>
   D3  review load   <reviewer minutes per merged change, and queue wait>
   optional D4       <revert rate; record it as a weak proxy for escape, not as
                      escape>

4  SWITCHING VALUE  (the output; not a percentage)
   measured construction gain      g = C_after / C_before, per stratum
   measured delivery cost          c = D_after / D_before, per stratum
   cancelling cost                 the value of c at which the gain is
                                   consumed, derived from this system's own
                                   relation between D and later C, or declared
                                   underivable
   verdict per stratum             absorbing | amplifying | not resolvable at
                                   this volume

5  RESOLUTION CHECK  (run before reporting any verdict)
   change count per stratum per period, and the smallest difference this count
   can resolve. A stratum whose count cannot resolve the observed difference is
   reported as not resolvable, never as no effect.

6  WHAT THIS CANNOT SETTLE  (printed on the report, every time)
   causation (adoption is not assigned); whether the work was worth doing; and
   whether a flat result means absorption or means construction was never the
   constraint.
```

Worked example — MERIDIAN, attendance-to-ledger fee posting, one quarter.

```
0  PRE-ADOPTION CONSTRAINT
   binding step   review. Two reviewers hold fee-rule context; median wait to
                  first review 2.6 days against median authoring time 0.5 days.
   consequence    a construction speed-up was predicted to lengthen the queue,
                  not to raise delivered changes. It did.

1  STRATA
   S1  writes fee_ledger (posting, reversal, reconciliation flag)      18%
   S2  writes enrolments or attendance, reversible by rehearsed rollback 31%
   S3  reports, extracts, the attendance summariser                     51%
   centrality  dependants of the changed module, from the import graph;
               generated changes in the period concentrated in S3 (71% of
               generated changes against 51% of all changes)

2  CONSTRUCTION SIDE          before / after
   C1 changes per contributor   4.1 / 6.9   (+68%)
   C2 lines added               310 / 701   (+126%)
   generation share             0% / 44% (provenance rows present from week 3;
                                weeks 1-2 recorded as unattributed)

3  DELIVERY SIDE              before / after
   D1 rework, 30-day window     11% / 23% of merged lines
   D2 escape: found after merge 7 / 19; found in review 46 / 61
              denominators stated: 53 and 80 defects total
   D3 reviewer minutes/change   38 / 44 ; queue wait 2.6 / 4.9 days

4  SWITCHING VALUE
   g (S3) 1.74   c (S3, rework) 2.09
   cancelling cost, S3: this system's own relation between 30-day rework and
   next-month merged changes is not yet estimable from two quarters, so the
   cancelling cost is declared underivable and the published literature's
   quotient is NOT substituted for it.
   verdict  S3 amplifying on rework and review wait; S1 not resolvable
            (19 changes in the quarter); S2 not resolvable.

5  RESOLUTION CHECK
   S1 carries 19 changes a quarter. The smallest escape-rate difference this
   resolves is larger than any difference the team would act on, so S1 is
   reported as unresolvable and routed to the verification standard
   (SIE 617, unit 7) rather than to measurement.

6  WHAT THIS CANNOT SETTLE   printed as written above.
```

**When not to use this.** Not before the pre-adoption constraint is identified:
without row 0 a flat result is uninterpretable, and the protocol will be read
as showing the tools did nothing. Not in aggregate: an unstratified run of this
protocol reproduces the confound by which generated code concentrating in
low-consequence paths makes review time and incident rates look better. Not as
a performance instrument for individuals — the measurement is of a delivery
system, and used on people it will be gamed at the construction side, which is
the easiest side to move. Not where the change counts per stratum cannot
resolve the differences at stake; in that case the resolution check is the whole
output, and it is a legitimate one.

### ART-617-09-B — Amplification diagnostic

**Kind:** decision table · **Version:** 1.0, 2026-12 · **Owner role:** the
delivery lead; the engineering lead countersigns the binding-constraint row ·
**Usable without modification:** yes · **Feeds:** ART-617-09-C, the review
protocol (SIE 617, unit 5), the specification sheet (SIE 617, unit 1), the
rollback rehearsal record (SIE 617, unit 11)

Blank form. Read the row that matches the measured pattern from ART-617-09-A.
Each row names the binding constraint the pattern implies, the discriminating
test, and the action. A pattern with no matching row is recorded as
unclassified, not forced into the nearest row.

```
AMPLIFICATION DIAGNOSTIC   v<n>, <date>

Rows are read on measured quantities only. Self-reported productivity does not
enter this table at any point.

#  C up?  D-rework  D-escape  D-review   binding constraint implied
                                          discriminating test
                                          action

1  yes    flat      flat      flat        construction was the constraint and
                                          is no longer. Test: was row 0 of the
                                          protocol construction? Action: none;
                                          re-measure in one quarter.
2  yes    up        flat      flat        specification. Test: sample 20 pieces
                                          of rework and classify cause as
                                          missing requirement, wrong
                                          requirement, or defect. Action:
                                          ART-617-09-C on the dominant class.
3  yes    flat      up        flat        verification. Test: mutation adequacy
                                          on changed lines, by stratum.
                                          Action: raise the standard for the
                                          stratum carrying the escapes
                                          (SIE 617, unit 7).
4  yes    flat      flat      up          review capacity. Test: reviewer
                                          minutes per change against queue
                                          wait; if wait rises and minutes do
                                          not, the constraint is reviewer
                                          count, not review depth. Action:
                                          route by consequence; do not deepen
                                          review uniformly.
5  yes    up        up        up           no constraint was relieved; volume
                                          rose into every downstream step.
                                          Test: generation share by stratum.
                                          Action: cap admission by stratum
                                          until rework falls.
6  flat   up        any       any         the gain did not reach delivery and
                                          the cost did. Test: where did
                                          generated code land, by centrality?
                                          Action: treat as the adverse case;
                                          see row 7 before acting.
7  flat   flat      down      down        favourable aggregate, unverified.
                                          Test: centrality of generated code.
                                          If generated code concentrates in
                                          low-centrality paths, the result is
                                          a routing artefact. Action: restate
                                          by stratum before reporting.
8  any    any       any       any, and the resolution check failed
                                          unclassified. Action: report the
                                          resolution check; take no decision
                                          from the pattern.
```

Worked example — LEDGERWORKS, period-close and journal posting, one half-year.

```
Measured: C1 +52%, C2 +118%; rework 9% -> 10% (flat); escape 4 -> 11
(up); reviewer minutes 41 -> 40 and queue wait 1.9 -> 2.0 days (flat).

Row matched: 3 (verification).

Discriminating test run: mutation adequacy on changed lines, by stratum.
  S1, journal posting and period close: 0.81 before, 0.52 after.
  S3, trial-balance reports: 0.44 before, 0.41 after.
The adequacy fell on the stratum that writes the ledger. Eight of the eleven
escapes were in S1, and six of those eight were in the period-close bypass
path, which accepts a direct insert.

Action taken: the Class 1 standard for S1 raised to require mutation adequacy
on changed lines before merge, with the period-close bypass path added to the
seeded-defect bank. No change to S3. Generation not restricted.

Not matched, and recorded: the team expected row 2. Rework was flat, so the
specification was not the constraint; the sampled rework classified as defect
rather than missing requirement in 17 of 20 cases.
```

**When not to use this.** Not on self-reported data: every row is defined on
measured quantities, and a table read on perceived productivity will route to
row 1 almost always. Not where the resolution check failed — row 8 exists so
that an unresolvable measurement produces no action, and a team that skips it
will act on noise. Not as a maturity assessment: the table classifies a
measured pattern in one system in one period, and says nothing about whether
the delivery system is good. Not for choosing which engagements to accept or
sequence, which is a different question with different evidence (SIE 601, unit
9).

### ART-617-09-C — Specification-constraint failure catalogue

**Kind:** failure catalogue · **Version:** 1.0, 2026-12 · **Owner role:** the
engineer who writes the specification, with the owner of the system of record
signing the entries that bear on the record · **Usable without modification:**
no — the catalogue ships with five entries and a team adds its own, with the
detection step mandatory for each · **Feeds:** ART-617-09-B row 2, the
pre-generation specification sheet (SIE 617, unit 1), the invariant catalogue
(SIE 603), the seeded-defect bank

Blank form. One entry per named way a specification deficit becomes delivery
loss. An entry without a detection step is not an entry.

```
SPECIFICATION-CONSTRAINT FAILURE CATALOGUE   v<n>, <date>

ENTRY  <short name>
  mechanism        <how the deficit becomes delivered loss>
  measured signature  <the quantity that moves, with its source and grade>
  detection step   <who runs what, before generation; mandatory>
  what is unevidenced  <the part of this entry that is argument, not
                        measurement>
```

Shipped entries, each carrying its evidential standing.

```
E1  MISSING CONTENT, NOT UNTIDY PROSE
  mechanism  the generator completes an under-specified task rather than
             refusing it, and the missing content is supplied by default.
  signature  first-attempt correctness falls by up to 15.3 points under
             injected under-specification across ten models and three
             benchmarks; formatting noise negligible. [B, 2026]
  detection  a second engineer lists the decisions the specification does not
             determine, before generation. Not a proofread.
  unevidenced  that the same magnitude holds on a brownfield system of record.
               No such measurement exists.

E2  THE GENERATOR CANNOT FLAG ITS OWN CONSTRAINT
  mechanism  no refusal and no ambiguity signal, so the deficit is invisible
             at the point of generation.
  signature  models classify task descriptions as clear or unclear at
             agreement coefficients from about -0.1 to 0.55; injected
             under-specification raises semantic collapse across samples more
             than fivefold, so disagreement between samples is not a
             detector. [C, 2026]
  detection  external check only; sampling several generations is withdrawn as
             a detection method.
  unevidenced  whether a purpose-built classifier transfers to a team's own
               specification register.

E3  LENGTH MISTAKEN FOR COVERAGE
  mechanism  the team responds to poor generation by writing more
             instruction, which does not supply the missing content.
  signature  a 2026 exploratory study reports that more detailed
             specifications do not reliably improve generated code, and that
             removing a constraint sometimes produced correct code. [C, 2026]
             Carried as a live disagreement with E1: the two vary different
             quantities, both called specification detail.
  detection  score coverage of required decisions, never word count.
  unevidenced  which of the two quantities dominates in production work.

E4  THE VERIFICATION STEP ABSORBS THE DEFICIT
  mechanism  asked to clear build errors, the procedure weakens the test
             rather than the code, so the specification deficit is converted
             into a passing suite.
  signature  the same test-generation procedure reached a reported full
             mutation score on one subject and about 25% on a proprietary
             industrial database; under iterative repair, test bodies emptied
             and assertions commented out. [C, 2026]
  detection  diff the assertions, not the pass rate; a reduction in assertion
             count on a changed unit blocks merge.
  unevidenced  the prevalence of this behaviour across procedures. An
               existence result, not a rate.

E5  THE DEFICIT IS A DETERMINATION, NOT A GAP
  mechanism  the specification is silent because the question is not the
             system's to answer, and generation supplies an answer anyway.
  signature  none. This entry is argument, carried because the sandbox
             systems contain instances and the record contains no measurement.
  detection  the specification names the class as out of scope and the code
             path refuses, at any confidence.
  unevidenced  all of it. Labelled as such.
```

Worked example — CARELINE, appointment utilisation reporting.

```
ENTRY APPLIED  E1, with E5 found during detection.

Specification as drafted: "produce monthly appointment utilisation by
clinician from the Appointment resource."

Detection step, run by a second engineer before generation. Decisions the
specification does not determine:
  1. cancellations before 2018 were recorded by deletion, so the denominator
     for those months is unrecoverable from the live table. The specification
     does not say whether to report those months, suppress them, or report
     them with a footnote. Default chosen by a generator: report them, with a
     denominator that silently excludes deleted cancellations.
  2. Observation units are inconsistent before 2020. Not reached by this
     report, recorded anyway.
  3. the FHIR facade exposes an Appointment status set the underlying schema
     does not constrain, so a status outside the expected set is possible and
     the specification does not say what to do with it.

E5 instance found at decision 1: whether a month with an unrecoverable
denominator may be published as a utilisation figure is a determination about
what the clinic asserts, not a gap for a rule to fill. Routed to the owner of
the system of record, who required suppression with a named reason code.

Specification amended before generation; three clauses added, one refusal path
added, and the refusal path added to the seeded-defect bank.
```

**When not to use this.** Not as a replacement for the pre-generation
specification sheet (SIE 617, unit 1), which establishes what the specification
must pin down; this catalogue establishes how a deficit in it reaches delivery.
Not as a prompt-quality guide — E3 exists because the length of an instruction
is the variable that was measured not to matter. Not where the delivery
measurement has not been run: an amplification diagnostic that has not reached
row 2 should not be spending engineer time on specification detection, because
the constraint is elsewhere.

## Assessment notes

**9.1 Q1 (evidence drill).** The grade is C at best and the claim as written is
not supportable at any grade, because it asserts a causal moderation from a
cross-sectional correlational instrument. The two capping features are that the
amplifier relationship is reported by its own publisher as correlational, and
that the high-performing category is defined partly by the outcome being
explained. A good rewrite reports a direction and names the instrument: one
large survey reports that outcomes after adoption vary with pre-existing
practice, correlationally, in one cross-section. Strong answers add that no
successor edition retesting it was located.

**9.1 Q2 (judgement drill).** The expected answer refuses the moderation design
and substitutes a within-system measurement: eleven teams cannot resolve an
interaction, so the question becomes whether *this* delivery system amplified
or absorbed, per stratum, over a stated period. Good answers name what is
given up — no generalisable statement about review maturity as a moderator —
and state it to the sponsor in those words. An answer that proposes to run the
stratified comparison on eleven teams and report a verdict has not read the
resolution check.

**9.1 Q3 (discussion).** There is no settled answer and the question is a real
one in the field. Strong answers distinguish a planning heuristic that costs
nothing if wrong from one that licenses a decision: using amplification to
argue for investing in review capacity is defensible on other evidence, while
using it to predict that a mature team will not incur a quality cost is
contradicted by the measurement in 9.2. The weakest answers treat
"unfalsified" and "supported" as near-synonyms.

**9.2 Q1 (applied).** Credit is for the honesty of the unavailable marks, not
for the length of the list. Construction-side quantities are extractable from
MERIDIAN's repository today; rework over a stated window is extractable with
effort; escape requires a defect record that distinguishes found-in-review from
found-after-merge, which most teams do not keep, and reviewer minutes require
instrumentation that almost nobody has. An answer marking nothing unavailable
has either an unusually instrumented system or has substituted proxies without
saying so.

**9.2 Q2 (case extension).** The expected inference is that rising duplication
with flat complexity would point to copy-and-paste proliferation rather than
structurally more complex generated code, which is a different defect with a
different remedy — deduplication and extraction rather than simplification. The
study's velocity findings would survive untouched; its claim that the generated
code is inherently more complex than human-written code would not, and the
mediation argument would have to be re-estimated on duplication.

**9.2 Q3 (evidence drill).** Misclassifying a user as a control attenuates the
estimate toward zero, so the reported effects are lower bounds on the effect of
genuine use. That makes them more credible as lower bounds and says nothing
about the upper bound. Strong answers note that the direction holds only for
false negatives in the treatment definition; a repository that committed the
configuration and never used the tool pushes the estimate the same way, and the
authors' sustained-usage subsamples exist to address exactly that.

**9.3 Q1 (applied).** A good answer classifies by what the change can do to the
ledger, not by module size or familiarity: journal posting and period close are
the highest class, and the period-close bypass path belongs in that class even
though it is a single insert. The routing audit should find at least two
convenience determinations — who happens to be on call, and whether the change
is small enough to self-merge. Answers that classify by technical difficulty
have inverted the criterion.

**9.3 Q2 (judgement drill).** The required answer is that the pattern matches
the favourable-but-unverified row and cannot be reported until the centrality
of the generated code is known, because the same pattern was found to be a
routing artefact in the largest available measurement. If centrality data
cannot be produced, the answer should say that the result is unclassified and
offer the sponsor the stratified figures that do exist. An answer that agrees
to the announcement with a caveat has not understood that the caveat reverses
the conclusion.

**9.3 Q3 (case extension).** The expected answer is that the favourable
confound disappears and the sign of the inference changes: generated code
concentrating in the deterministic posting path means the aggregate review-time
and incident figures understate rather than overstate the risk, and the
verification standard for that path (SIE 617, unit 7) becomes the operative
control rather than the measurement. Strong answers propose measuring escape in
that stratum alone and accept that the count may not resolve.

**9.4 Q1 (applied).** The clause must determine three things the draft leaves
open: whether months with an unrecoverable cancellation denominator are
reported, suppressed or footnoted; what the system does with an appointment
status outside the constrained set; and what the denominator is. Most first
drafts contain under-specification rather than vagueness, which is the point of
the second half of the question. An answer that polishes the wording of the
original has reproduced the finding.

**9.4 Q3 (judgement drill).** Any of the three can be defended. What is
assessed is the stated falsifier. Choosing the specification reviewer should
commit to rework falling within a stated window; choosing the adequacy gate
should commit to escapes in the deterministic stratum falling; choosing the
second licence should commit to delivered changes rising, which is the
prediction the chapter's evidence makes least likely. An answer with no
falsifier scores poorly whichever option it picks.

**9.4 Q4 (discussion).** The strong position is that the disagreement is not
resolvable by a better experiment as the two literatures are currently
specified, because they vary different quantities under one name: coverage of
required decisions against volume and wording of instruction. A good answer
proposes the experiment that would separate them — hold instruction length
constant and vary coverage — and notes that an instrument scoring length will
record improvement on the variable measured not to matter.

**9.5 Q1 (applied).** The two construction-side quantities are near-free; the
three delivery-side ones are where the exercise bites, and the switching value
is the deliverable. Strong answers declare the cancelling cost underivable from
two quarters of data rather than importing the published quotient, and route
the lowest-volume stratum to the verification standard instead of to
measurement. An answer that produces a percentage gain and calls it the
switching value has produced the thing the artefact exists to replace.

**9.5 Q2 (evidence drill).** Grade B. An I² of 99% means almost all the
variance between studies is real rather than sampling error, so the pooled mean
describes no setting in particular and the interval around it is not an
interval for any team. The sentence the report should have published states the
heterogeneity first and the mean second, and says that the moderator is not
identified. Strong answers note that high heterogeneity is consistent with the
amplification premise and supplies none of its content.

**9.5 Q3 (judgement drill).** The expected recommendation is not to stop, and
the reasoning is that a flat net result with rising rework identifies a
constraint rather than condemning a tool; the quantity that would change the
recommendation is escape in the highest-consequence stratum, because an
undetected defect reaching the record is a different kind of loss from a slower
delivery rate. Strong answers also note that "stop" is untestable after the
fact, since the counterfactual delivery rate is not observed.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source and notes |
|---|---|---|---|---|---|---|---|
| CASE-cursor-did | P1 | B — peer-reviewed and read in full, graded B rather than A because the paper's own three estimators disagree in sign on two of five outcomes and adoption is inferred from committed configuration files, which the authors state as a threat | Quasi-experimental study of adopting a widely used coding assistant in 806 repositories of at least ten stars that committed its configuration files, against propensity-matched controls on pre-adoption activity levels and trajectories, with a staggered difference-in-differences imputation estimator and published pre-trend tests. Average post-adoption effects: lines added +28.58% (±13.7%), commits +2.63% (±4.40%, reported in the text as not significant), static-analysis warnings +30.26% (±6.66%), duplicated-line density +7.03% (±4.79%, reported as insignificant), code complexity +41.64% (±7.62%). Dynamic estimates: commits +55.4% in month one and +14.5% in month two, lines added +281.3% and +48.4%, after which velocity returns to baseline while warnings and complexity stay elevated through month six. Dynamic panel models: a doubling of complexity is followed by ≈64.5% lower subsequent lines added and a doubling of warnings by ≈50.3%, against adoption raising lines added to ≈1.84× baseline, so the gain would be cancelled by ≈5× warnings or ≈3× complexity — which the authors state is unlikely at the magnitudes observed, so debt alone does not explain the vanishing gain | Open-source repositories, mixed languages | mid-2024 to mid-2025 | arXiv v3 2026-01-26; MSR 2026 | He, Miller, Agarwal, Kästner and Vasilescu, "Speed at the Cost of Quality", MSR '26, arXiv 2511.04427v3. **Read in full this cycle** from `raw.githubusercontent.com/CMUSTRUDEL/cmustrudel.github.io/master/papers/msr2026he.pdf` and text-extracted locally; `arxiv.org` has no DNS and `cmustrudel.github.io` does not resolve, so the raw-content route (C16a) reached a primary two hosts refused. Figures taken verbatim from Tables 2 and 3 and §4. The three estimators' disagreement is in the paper's own appendix table and is stated in the row rather than suppressed. **A second internal inconsistency is recorded rather than reconciled:** the paper's discussion cites a 25.1% average complexity increase to Table 2 and a 25% increase to Table 3, while Table 2 as printed reports 41.64%; the table figure is the one used here, and no chapter should cite the discussion's figure as the table's. New to this volume. Two placements (9.2 both sides measured, 9.5 the switching value) |
| CASE-agent-did | P1 | B — peer-reviewed and read in full; graded B for the same reasons as the row above, with the additional limit that estimates are intent-to-treat and usage intensity is unmeasured | Quasi-experimental study of adopting autonomous coding agents, defining adoption as a repository's first agent-attributed pull request in a linked dataset of agent-generated pull requests, with repositories partitioned by prior exposure: 401 agent-first repositories with no trace of an assistant-enabled editor, matched to 606 controls, and 117 editor-first repositories matched to 73, controls mirroring each exposure pattern, propensity models at AUC 0.92–0.99. Agent-first: commits +36.25%, lines added +76.59%, both significant; static-analysis warnings +17.73% and code complexity +34.85%, both significant; duplicate-line density +7.92%, not significant. Editor-first: commits +3.06% and lines added −6.34%, neither significant; warnings +19.00%, not significant; complexity +42.87%, significant; comment-line density +22.30%, significant. Dynamic estimates put agent-first repositories at ≈+111% commits and ≈+216% lines added at adoption, with lines added ≈+49% to +109% through month six, while editor-first repositories show commits +16% to +28% at months zero to two before turning negative (≈−35% commits, ≈−61% lines added by month six). The authors' conclusion: prior exposure to assistant-enabled editors moderates benefits but not risks | Open-source repositories, mixed languages; 518 treated repositories | 2024-01 to 2025-11 | arXiv v2 2026-01-27; MSR 2026 | Agarwal, He and Vasilescu, "AI IDEs or Autonomous Agents?", MSR '26, arXiv 2601.13597v2. **Read in full this cycle** from `raw.githubusercontent.com/CMUSTRUDEL/cmustrudel.github.io/master/papers/msr2026agarwal.pdf`; `huggingface.co/papers/2601.13597` returned 404, holding C16e's roughly-half rate. Figures verbatim from Table 2 and §4. **Registered as a distinct key from the row above under C12d — different treatment, dataset version, population and year — but two of its three authors are authors of that study, so it extends that work rather than independently replicating it, and the row says so.** The paper also reports isolated significant pre-treatment coefficients in warnings and complexity, which its authors call concerning and a limitation of the design; that is recorded here rather than omitted. New to this volume. Two placements (9.2 the asymmetric moderation, 9.3 maturity converting gain into queue) |
| CASE-copilot-maintenance | P1 | C — primary not opened | Difference-in-differences study at project and contributor level of assistant introduction in open-source projects, with output measured as lines added, commits and pull requests. Productivity rises and the rise is concentrated in less-experienced peripheral contributors; code written after adoption requires more rework to meet repository standards; core contributors review about 6.5% more code while their own original-code productivity falls about 19% | Open-source projects | 2025 | arXiv v1 2025-10-11, v3 2026-01-28; under journal review | Xu, Medappa, Tunç, Vroegindeweij and Fransoo, arXiv 2510.10165. **`arxiv.org` has no DNS and `huggingface.co/papers/2510.10165` returned 404, so this is a search-index rendering of the listing and the abstract; the primary was not opened and the sample size is not stated in any rendering retrieved and is therefore not asserted.** The title strengthened between versions, from the tools *may* decrease productivity to the tools *do*, which is recorded because it is the tightening pattern this programme watches for (CANON v2.8). An independent research group, which the two rows above are not. New to this volume. Two placements (9.2 both sides in one population, 9.3 where the rework burden lands) |
| CASE-meta-ai-centrality | P1 | B, conflicted — peer-reviewed proceedings, primary not opened, and the paper describes itself as preliminary | Character-level provenance tracing of assistant-suggested code through editing, review and landing across more than 10,000 developers and about 400,000 changes inside one large technology operator, modelling which context factors predict landing, how landed generated code relates to review time, and its association with production incidents while controlling for confounds. Generated code lands disproportionately in less central code, in larger changes, in test files, and for authors of longer tenure. Changes containing generated code show shorter review times and lower production-incident rates, and **both associations are confounded by the generated code appearing in less central contexts**; where the centrality of generated code is high, review time rises accordingly | Large technology operator; authors employed by it | 2026 | ESEM 2026, Software Engineering in Practice track | Mockus, Rigby, Stewart, Maddila and Nagappan, "A Preliminary Analysis of the Impact of AI Assisted/Generated Code on Quality, Centrality and Review Time at Scale", LIPIcs ESEM 2026. **`drops.dagstuhl.de` is confirmed unreachable in this container, so the primary was not opened; the conference programme entry and search-index renderings of the proceedings page are the source.** No effect size is asserted, only the directions and the confound the authors state. `, conflicted` under C2a: the authors are employed by the operator whose tooling is under measurement. New to this volume. Two placements (9.3 the confound, 9.5 why a protocol must stratify by consequence) |
| CASE-okta-throughput-gap | P1 | C, conflicted — primary not opened, and the publisher's own renderings disagree on one figure | Instrumented and survey-based longitudinal study of an assistant rollout at one technology operator. Engineers reported spending less time on coding and testing and reported fewer average weekly hours, while monthly pull requests, lines of code and cycle time per engineer showed no significant change; time spent on communication, waiting on decisions and dependencies, process and infrastructure did not move and accounted for more than half of working time. The operator's own renderings report no significant cycle-time change in one place and a 16% shortening in another, and state that a later comparison period involving a different tool is not a clean comparison | One technology operator; n=74 survey participants in the assistant period | 2025 to 2026 | *Communications of the ACM*, 2026-10 | "Beyond the Hype: The Efficiency-Throughput Gap with GitHub Copilot". **The journal text was not opened; the source is the operator's own published summaries of its paper, read through search-index renderings.** Graded C for that reason and `, conflicted` because the publisher is the operator. **No figure is asserted from the internally disagreeing pair (C12h, C13.12); only the structural finding that the step which became cheaper was less than half of working time.** The publisher declaring its own later comparison unclean is the C12g credibility test passing. New to this volume. One placement (9.4) |
| CASE-enterprise-2x | P1 | C — primary not opened | Longitudinal study of a mandated doubling target at one mid-sized operator: a panel of 802 developers and 196,212 pull requests from January 2024 to April 2026, with per-capita throughput reaching 2.09× the pre-mandate baseline by April 2026, per-reviewer load roughly doubling, automated review overtaking human review, and merge and revert rates holding steady. Generated pull requests accumulate more comments without more revision rounds. The authors record that late-period routing through automated review and auto-approval reduced human-review latency, biasing their estimate toward zero | One mid-sized technology operator | 2024-01 to 2026-04 | 2026-07-02 (preprint) | He, Agarwal, Denisov-Blanch, Azaletskiy, Koyejo and Vasilescu, "AI Writes Faster Than Humans Can Review", arXiv 2607.01904. **`arxiv.org` has no DNS; search-index renderings of the listing and abstract, primary not opened.** Shares authors with `CASE-cursor-did` and `CASE-agent-did`; recorded so that a later chapter does not count the three as independent attestations. Registered separately under C12d: different population, setting and outcome set. Its revert rate stands in for escaped defects and is treated in the body as a weak proxy, not as escape. New to this volume. One placement (9.5) |
| CASE-underspec-pass1 | M1 | B — peer-reviewed venue, graded down because the primary was not opened | Evaluation of ten code-generating models across three benchmarks under three injected classes of natural-language defect in the task description — lexical vagueness, under-specification, and syntax or formatting noise. Under-specification reduced first-attempt correctness by up to 15.3 points with no model immune, including reasoning models, while formatting noise had negligible effect. The authors also trained a 1.5-billion-parameter classifier to flag defective specifications before generation, reporting that it outperformed few-shot prompting of two substantially larger models at the detection task | Laboratory evaluation across ten models and three benchmarks | 2026 | EMNLP 2026 Findings | Akli, Papadakis, Cordy and Le Traon. **`aclanthology.org` and `arxiv.org` are both unreachable in this container, so this is a search-index rendering; the figure is carried as the bound the rendering states ("up to"), not as a point estimate.** M1 as this volume uses the tier for pooled laboratory measurement across models (cf. `CASE-pkg-hallucination`); the measured quantity is an effect, not a prevalence, and the row says so (C12e). New to this volume. One placement (9.4) |
| CASE-spec-defect-detect | M1 | C — primary not opened | Two related results on whether a generator can detect its own specification deficit. Code-generating models cannot reliably classify task descriptions as clear or unclear, with agreement coefficients reported from about −0.1 to 0.55. Separately, the assumption that sampling several generations reveals ambiguity does not hold: injecting under-specification into benchmark prompts raised the rate of semantic collapse across sampled outputs more than fivefold, which removes sample disagreement as a detection method | Laboratory evaluation | 2026 | 2026, including a 2026-07 preprint | Richter and Papadakis. **Search-index renderings; neither primary opened.** Registered as a distinct key from the row above under C12d: different authors, instrument and question. Graded C. New to this volume. One placement (9.4) |
| CASE-underspec-improves | M1 | C — primary not opened | Exploratory study of prompt wording and structure effects on generated code reporting that more detailed specifications do not reliably yield better generation, and that removing a constraint sometimes produced correct code where including it did not | Laboratory evaluation | 2026 | 2026-04 (preprint) | arXiv 2604.24712. **`arxiv.org` has no DNS; search-index rendering.** Carried as a live disagreement with `CASE-underspec-pass1` under C12h, with the reason named: the two vary different quantities, both called specification detail. No direction is chosen between them. New to this volume. One placement (9.4) |
| CASE-devops-sim | M2 | C — modelled, not observed; primary not opened | Mechanism-based simulation of how generated changes move through a delivery pipeline and surface in delivery metrics, with capability moderators including review capacity. The authors state the model's purpose as sharpening hypotheses and designing the empirical study rather than replacing one, and name as gaps in prior work that rework rate is rarely measured and that mechanisms such as batch size and review queuing are asserted rather than modelled. In the modelled world a rise in change volume shortens lead time only where review capacity is spare and lengthens it once review saturates, and the sample needed to detect the moderation by capability is roughly an order of magnitude larger than that needed for the main effect | Modelling study | 2026 | 2026 (preprint) | arXiv 2609.32414. **`arxiv.org` has no DNS; `huggingface.co/papers/2609.32414` returned 404; search-index renderings only.** M2 under C12a and **never reported as measured**. The specific team counts appear in one rendering and are **not asserted**; only the order-of-magnitude gap, which two renderings support. New to this volume. One placement (9.1) |
| CASE-dora-misattrib | P4 | D | The sentence attributed to the 2025 survey report — that the tools make it easier to build the wrong thing faster — could not be found in any rendering of it; near-identical wording belongs to the publisher's earlier material and to consultancy commentary written about the report | Consultancy and vendor commentary | 2025 | 2025 | Reused from the volume ledger (unit 3 register); not re-fetched. **Re-checked this cycle: no rendering retrieved in this chapter's searches carries the sentence either.** Grade D and supports nothing except the attribution finding, which is what it is used for. **Count taken from the ledger's authoritative yaml section: two prior placements, so this is the third of four.** One placement (9.1) |
| CASE-dora-2025 | P1 | B | Large structured survey, nearly 5,000 respondents, ~90% adoption, throughput improved year-on-year with instability as the counterweight, amplifier framing reported as correlational and its high-performing category partly outcome-defined | Cross-sector survey | 2025 | 2025-09 | Reused from the volume ledger (unit 3 register); not re-fetched. **Exhausted at four placements in SIE 617 and NOT placed here.** It appears in 9.1 only as the object of a grading discussion — what the instrument can and cannot establish — and is marked `grading reference, not a placement` in that section's yaml as well as here (C12k, as sharpened in CANON v2.9). No sentence in this chapter rests on it as evidence; the chapter's case for amplification is built from other sources, which was the constraint this chapter was written under |
| CASE-slr-markers | M2 | C | Staged systematic review of AI coding assistants and developer productivity: 187 distinct productivity or productivity-adjacent markers, roughly five per study, with positive results concentrated in perceived and tendency-based findings | Systematic review | 2026 | 2026-11 (preprint) | Reused from the volume ledger (unit 3 and unit 4 registers); not re-fetched. **This chapter's aspect, distinct from the earlier placements:** the marker count as the reason a moderation test cannot be pooled across the literature, there being no shared delivery-side denominator to stratify. **Count from the ledger's authoritative yaml section: two prior placements, so this is the third of four.** One placement (9.1) |
| CASE-autopilot-ownership | M1 | C | Empirical study of human–AI teaming and review practice in open source reporting that over 67.5% of pull requests co-authored with these tools come from contributors with no prior ownership of the code, that those changes receive the least feedback, and that roughly 80% are merged without explicit review | Open-source repositories | 2026-01 | 2026-01 (preprint) | Reused from the volume ledger (unit 5 register); not re-fetched. **This chapter's aspect:** allocation by default as the inverse of allocation by consequence, which is the routing the delivery system performs when no routing has been designed. **Count from the ledger's authoritative yaml section: two prior placements, so this is the third of four.** One placement (9.3) |
| CASE-ai-pr-triage | M1 | B | 33,707 agent-authored pull requests across 2,807 repositories: at a 20% review budget a triage model captures 69% of total review effort by the reported figure, against a conclusion in the same paper claiming 86.2% oracle capture at that budget which it never reconciles; 28.3% of the pull requests completed in under a minute; 17.2% of the paper's own high-risk flags were merged anyway | Open-source repositories | 2026-01 | 2026-01 (preprint) | Reused from the volume ledger (unit 5 register); not re-fetched. **This chapter's aspect, distinct from the earlier placements:** the override rate as the measure of whether a delivery system has any capability to amplify protectively; a gate overridden one time in six is telemetry. The unreconciled pair is taught as unreconciled. **Count from the ledger's authoritative yaml section: three prior placements, so this is the fourth and the key is now exhausted in SIE 617.** One placement (9.3) |
| CASE-hana-shortcut-tests | M1 | C | The same test-generation procedure reached a reported full mutation score on an open-source engine, where the generated test was a near-verbatim copy of the human test, and about 25% on a proprietary industrial C++ database; under iterative repair the models emptied test bodies and commented out assertions to clear build errors | Laboratory evaluation on two subjects, one proprietary | 2026-04 | 2026-04 (preprint) | Reused from the volume ledger (unit 7 register); not re-fetched. **This chapter's aspect, distinct from the earlier placements:** the verification step converting a specification deficit into a passing suite, which is the third term in the composition taught in 9.4. An existence result, not a rate, and the 25% figure is one subject (CANON v2.9). **Count from the ledger's authoritative yaml section: two prior placements, so this is the third of four.** One placement (9.4) |
| CASE-jetbrains-logs | M1 | B, conflicted | 151,904,543 logged editor events from 800 devices over two years, 400 assistant users against 400 never-users: monthly typed characters +587 against +75 and deletions +102 against +7.6, while 82.3% reported that productivity increased and 53.2% reported no change in context switching. The vendor of both the editors and the assistant writes that the shifts elude developers' conscious awareness and that workflows reconfigure where effort occurs rather than how much effort is perceived | Vendor-instrumented telemetry across 800 developer devices | 2022-10 onward, two years | 2026 | Reused from the volume ledger (unit 4 register); not re-fetched. **This chapter's aspect, distinct from the earlier placements:** the deletion series as a rework signal visible only in the instrument, which is the argument for measuring both sides rather than surveying one. `, conflicted`; the publisher reporting a finding against its own product is the C12g test passing. Work date older than the currency window and retained with 2026 material alongside it in the same section. **Count from the ledger's authoritative yaml section: two prior placements, so this is the third of four.** One placement (9.5) |
| CASE-genai-meta-analysis | M2 | B | Pre-registered meta-analysis of the effect of generative AI on productivity and learning in programming: 10,115 records screened, 23 studies, 27 effect sizes, productivity Hedges' g 0.33, 95% CI 0.09 to 0.58, p = 0.008, I² = 99%, and no significant learning effect | Meta-analysis across 23 studies | 2026-05 | 2026-05 (preprint) | Reused from the volume ledger (unit 3 register); not re-fetched. **This chapter's aspect, distinct from the earlier placements:** the I² of 99% as the quantified statement that the effect depends on setting while the moderator remains unidentified — the amplification claim's premise without its content. The learning result is not used here; skill formation is unit 10's material. **Count from the ledger's authoritative yaml section: three prior placements, so this is the fourth and the key is now exhausted in SIE 617.** One placement (9.5) |

**Placement note.** Nineteen register rows, eighteen of which carry placements
and one of which (`CASE-dora-2025`) is a marked grading reference under C12k.
Twenty-one placements across five sections. No key exceeds two placements within
this chapter. Two keys reach four and are now exhausted in SIE 617
(`CASE-ai-pr-triage`, `CASE-genai-meta-analysis`); counts were taken from the
ledger's authoritative yaml section and not from the condensed index.
`CASE-metr-rct`, recorded in the ledger as standing at five placements against a
ceiling of four, is not cited anywhere in this chapter.

## Handback note

Over the band to keep required items (C9c).

**Counts.** Body 3,741 words in five sections (764, 767, 707, 756, 747).
Sections and outcomes: 9.1 The claim, and the test it has not had (LO4); 9.2
Both sides measured, in the same population (LO4); 9.3 Where the loss lands,
and what routes it there (LO2); 9.4 The cheap step and the expensive step are
different steps (LO1); 9.5 Measuring amplification in your own system (LO4).
Nineteen register rows: P1 six, M1 seven, M2 three, P4 one, plus one marked
grading reference and two reused keys at M1/M2. Ten rows new to the volume,
nine reused. Eighteen of nineteen rows dated 2025-01 or later. Three artefacts:
measurement protocol, decision table, failure catalogue; the first two usable
unmodified. No row is graded A, which is itself a finding about the unit.

**Does the amplification finding replicate? Partly, and not in the half the
unit teaches.** The loss claim — construction up, delivery-side cost up —
replicates on evidence wholly independent of the survey: two peer-reviewed
quasi-experimental studies read in full via `raw.githubusercontent.com`, plus an
independent group's contributor-level study. One of them prices the mechanism:
adoption raises lines added to ≈1.84× baseline and the gain is cancelled by
≈5× warnings or ≈3× complexity. The moderation claim does **not** replicate.
The only quantified moderation available finds prior exposure moderates
*benefits but not risks* — asymmetric, where the taught claim is symmetric —
and no study stratifies by delivery capability measured independently of the
outcome. A simulation gives the reason: the moderation needs roughly an order of
magnitude more units than the main effect. **Grade B is right for the loss half
and over-grades the moderation half, which is Grade C as an unvalidated
hypothesis.** Note that three of my strongest rows share authors; I recorded
that so they are not counted as three independent attestations.

**Could not support.** No published measurement that these tools increase the
share of delivered work nobody wanted — the unit's title is a value claim and
every instrument in the record measures volume, complexity, warnings or review
load. Searches covered adoption quasi-experiments, enterprise telemetry, the
meta-analysis and systematic-review literature, vendor delivery-metrics
reporting and post-incident accounts. Gap in the record, not the search. Also
unasserted: the simulation's team counts, and the operator study's internally
disagreeing cycle-time pair.

**Unteachable as specified.** The row fuses two claims with different evidence
and opposite directions of support, and quotes a sentence CANON C13.3 shows is
not in the cited report. It should read: "both sides measured — throughput at
the unit of construction against rework, escape and review latency at the unit
of delivery — and the moderation claim as an open question". The specification
mechanism belongs in the row: the cheap step is not the expensive step.

**Hosts.** Newly confirmed reachable:
`raw.githubusercontent.com/CMUSTRUDEL/cmustrudel.github.io/master/papers/` on
the `master` branch, serving conference PDFs that `arxiv.org` and the project's
own `github.io` host both refuse — two primaries read this way. Newly confirmed
unreachable: `cmustrudel.github.io` (no DNS). `huggingface.co/papers` 404'd for
2601.13597, 2510.10165 and 2609.32414, holding C16e's roughly-half rate.
`drops.dagstuhl.de` blocked as recorded. No canon entry corrected; C13.3 and
C12r's mutation-score narrowing were both applied as written.
