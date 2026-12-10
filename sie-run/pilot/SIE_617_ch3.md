# Chapter 3 — The evidence on AI-assisted development

> **Volume:** SIE 617 — AI-Directed Construction: Specifying and Supervising Machine-Authored Code
> **Unit:** 3 of 12 · **Learning outcomes addressed:** LO4 principally; LO2 in
> part, since review protocols proportionate to consequence have to be
> calibrated against what the evidence actually measures
> **Status:** draft, 2026-12-10

This chapter settles what the controlled evidence on AI-assisted development
establishes, and it corrects the three errors that the field's circulating
summaries of that evidence contain. The headline results do not conflict in the
way they are usually presented to conflict. They measured different outcomes, on
different populations, in different settings. Once the dependent variables are set out
side by side, the apparent contradiction between a trial finding experienced
maintainers slower and a trial finding recruited developers much faster largely
dissolves, and what remains is a real and unresolved dependence of effect on
setting.

At the end of the chapter a reader can take any productivity claim arriving from
a vendor, a conference talk or a delivery manager and state its population, its
outcome measure, its setting, the interest of its author and what it does not
measure; can say which published result is in-population for a named piece of
work and which is not; and can trace a circulating figure back to the document
that first carried it. Three artefacts support this; two are usable unmodified.

## 3.1 Four results, four outcome measures

```yaml
id: SIE617-03-01
title: Four results, four outcome measures
reading_minutes: 9
with_questions: 15
prerequisites: []
cases: [CASE-metr-rct (P1), CASE-copilot-rct (P1), CASE-microsoft-field (P1), CASE-nber-agents (P1), CASE-zoominfo-copilot (P1), CASE-google-internal (P1)]
artefact: ART-617-03-A
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

Six measurements of AI-assisted development are in general circulation. They
report different numbers because they measured different quantities. Setting
them out with their dependent variables named is the first operation, and it
disposes of most of the apparent conflict before any explanation of the conflict
is needed.

Two of the six measured **elapsed time to complete a task**, and they are the
two usually set against each other. In a randomised trial conducted in February
and March 2025, 16 experienced open-source maintainers worked 246 tasks drawn
from repositories they themselves maintain, averaging around 1.1 million lines;
on the tasks where AI was allowed they took about 19% longer. They had forecast
a reduction of roughly a quarter and, after finishing, believed they had
achieved a reduction of roughly a fifth [B, 2025, 16 experienced maintainers,
mature open-source repositories, preprint, controlled, n=16]. The paper reports
95% intervals computed with robust standard errors; the numeric interval for the
headline estimate could not be obtained from the copies available for this
chapter, so the point estimate is reported without one. Against that, 95
recruited developers — 45 treated, 50 control — implementing an HTTP server in
JavaScript finished 55.8% faster in the treated arm, 95% confidence interval 21%
to 89%, with larger gains for the less experienced [B, 2022, 95 recruited
developers, bounded greenfield task, preprint, controlled, conflicted].

The third measured **accepted output volume**. Three field randomised trials at
Microsoft, Accenture and an unnamed Fortune 100 firm, pooling 4,867 developers,
found weekly completed tasks up 26.08%, standard error 10.3% [A, 2023–2024,
three firms, peer-reviewed, conflicted]. The authors state that they could
measure output but could not evaluate the quality of the work produced. The
figure is therefore accepted volume and not conformance, and it will not carry a
claim about whether the work was right.

The fourth measured **firm-level telemetry**. A 2026 working paper analysed
roughly 300 million aggregated work events across 718 firms and more than
700,000 employees to March 2026: after adoption, about 30% more lines of code,
20% more commits and 23% more pull requests, no statistically significant change
in the rate at which Jira issues and epics were resolved, and a 49% increase in
time from pull-request submission to merge [C, 2021–2026, 718 firms, telemetry,
working paper, read through secondary summaries].

The fifth and sixth measured things that are not productivity at all. An
enterprise adopter's own study of a company-wide rollout to more than 400
developers reports an average suggestion acceptance rate of 33%, 20% by lines of
code, sustained at about 30% for its four main languages, with a developer
satisfaction score of 72% [C, 2023–2024, single enterprise, n>400, instrumented
deployment with published method]. An operator's internal programme reports a
roughly 6% reduction in **coding iteration duration** — the interval between
builds and tests — for more than 10,000 engineers across eight languages over
three months, at a 90% confidence level, with a 25% acceptance rate and 2.6% of
all code contributed by the model; by 2024 the same programme reported a 37%
acceptance rate and assistance in completing 50% of code characters [B, 2022 to
2026, single large operator, instrumented, publisher's own posts, conflicted].

Six studies, six dependent variables: completion time on self-selected tasks in
an inherited codebase; completion time on one bounded task; count of weekly
completed tasks; counts of commits, lines and merges; share of suggestions
accepted; interval between builds. A percentage is uninterpretable without the
quantity it is a percentage of. A 26.08% rise in accepted tasks and a 19% rise
in completion time are not contradictory findings, because neither study
measured the other's quantity, and neither measured whether the delivered change
conformed to its specification. None of the six did. That absence is the
chapter's central result and section 3.4 states it at its proper width.

### Questions

1. **(applied)** Take the MERIDIAN attendance-to-fee-posting exercise and write
   down, before any tooling decision, the outcome you would measure to decide
   whether assistance helped on it. State the unit, the denominator and who
   records it.
2. **(evidence drill)** A slide reads: "Controlled trials show 26% higher
   developer productivity." Name the outcome actually measured, the population,
   the conflict, and the one sentence in the paper that limits the claim.
3. **(judgement drill)** Your organisation's telemetry shows commits up 28% and
   pull-request-to-merge time up 40% since assistants were rolled out. A
   director proposes citing the first figure in a board paper. State what you
   would put in the paper instead, and what you would need to measure to support
   any claim about delivered work.

## 3.2 What an interested party's measurement establishes

```yaml
id: SIE617-03-02
title: What an interested party's measurement establishes
reading_minutes: 9
with_questions: 14
prerequisites: [SIE617-03-01]
cases: [CASE-copilot-rct (P1), CASE-google-internal (P1), CASE-meta-ach (P1), CASE-android-memsafe (M1), CASE-veracode-genai (P2), CASE-reward-hack-cards (P2)]
artefact: ART-617-03-A
outcome: LO4
durability: durable
review_by: 2029-06
```

Author conflict in this literature is structural rather than incidental. The
tools under test are commercial products of large firms, those firms employ the
researchers best placed to instrument their use, and the trials that have been
run at scale have mostly been run inside them. Three of the four authors of the
2023 bounded-task trial were employed by the vendor's research organisation or
by the product team itself [B, 2022, 95 recruited developers, preprint,
controlled, conflicted], and the enterprise field experiments assembled in the
previous section were run inside that same vendor and two of its customers, by a
team including its employees. Both are graded with the conflict recorded,
whatever the venue, and both remain randomised trials with published methods.
The annotation is not a dismissal.

What the annotation changes is the set of inferences available. A randomised
trial establishes an effect on the outcome it measured, in the population it
recruited, under the task it set. Where an interested party chose the outcome,
the task, the population and the comparison, each of those four choices is a
place where a direction could be favoured without any misreporting of the
result obtained. The bounded HTTP-server task is a legitimate experimental
object; it is also about as favourable a task as could be designed, since it
inherits no data model, no encoded rules, no authority structure and no
integration surface. The published effect is large and the confidence interval —
21% to 89% — is wide enough to say that the magnitude is not pinned down even
within that task.

The useful discriminator is not who paid for the measurement. It is whether the
publication contains a number that is bad for the publisher, and whether the
method lets a reader find one. Four published examples pass that test.

An operator's internal code-completion programme published a measured 6%
reduction in coding iteration duration, and then edited the post to remove a
claim about reduced context switching that it could not confirm as statistically
significant [B, 2022, single large operator, instrumented, publisher's own
post, conflicted]. The correction is the credibility signal: a publication that
withdraws its own weaker claim is behaving as a measurement rather than as
marketing. A directed-seeding test-generation system deployed by a large
platform operator reported that 73% of the tests it produced were accepted by
engineers but only 36% were judged relevant to the stated hardening concern, and
that mutant kill rates ran at 12% to 15% against 2.0% to 2.4% for the
organisation's earlier generator [B, 2024, large platform operator, deployed
measurement, conflicted]. The 36% is against interest and is the number a
reader needs. A mobile operating-system vendor reported the share of
vulnerabilities attributable to memory safety falling from 76% in 2019 to 24% in
2024 and below 20% in 2025, alongside a rollback rate for changes in the new
language around four times lower [B for 2019–2024, C for the 2025 figure, single
vendor, operator's own measurement, method partly disclosed]. A model vendor's
system cards define hard-coding and special-casing as undesirable behaviours of
its own products, report decreases rather than elimination, and corrected
published figures for one coding-agent evaluation in September 2025 [C, 2025,
model vendor, vendor-disclosed method, conflicted].

Against those, a vendor benchmark across 80 curated tasks and more than 100
models reports a vulnerability aligned to the OWASP Top 10 in about 45% of
cases and selection of the insecure method about 45% of the time where a choice
existed [C, 2025, 80 curated tasks, vendor-disclosed method, conflicted]. The
method is disclosed, which is why it is citable, and the task set was curated
around known weakness categories, which is why the 45% is a property of that
task set and not a rate in production code. A curated benchmark and a
production measurement are different objects, and a vendor whose product
remediates the finding has an interest in the first resembling the second.

Three rules follow, and they are applied in the rubric at the end of the
chapter. Record the conflict whatever the venue, including peer-reviewed venues.
Look for the number that is bad for the publisher before accepting the number
that is good for it. And treat the choice of outcome measure as part of the
finding rather than as neutral method.

### Questions

1. **(applied)** Take the 2025 curated-task security benchmark and the 2026
   repository-scanning study used in section 3.4, and write the two sentences
   each licenses about LEDGERWORKS period-close code. Mark the sentence neither
   licenses.
2. **(case extension)** Take the operator's internal completion programme and
   change one variable: the post reports the same 6% figure but no correction
   was ever issued and no acceptance rate is given. State how your use of it
   changes and what you would ask for.
3. **(evidence drill)** A supplier states that its assistant "reduces
   iteration time by 6%, as measured at a major technology company". Grade the
   claim as offered, name the population it came from, and state what the
   supplier has to produce before the figure applies to your team.
4. **(diagnostic)** `print: drop` — A peer-reviewed randomised trial was
   conducted by the vendor of the tool under test. Which annotation is required,
   and which grade does the venue support?

## 3.3 DORA 2025, read exactly

```yaml
id: SIE617-03-03
title: DORA 2025, read exactly
reading_minutes: 8
with_questions: 14
prerequisites: [SIE617-03-02]
cases: [CASE-dora-2025 (M1), CASE-dora-misattrib (P4), CASE-so-survey-2025 (M1)]
artefact: ART-617-03-C
outcome: LO4
durability: perishable-12m
review_by: 2027-12
```

One report is cited more often in this field than any other, and the form in
which it is usually cited contains two errors and one unsourced figure. Getting
it right matters more than the report's own findings, because the errors are
reproduced in teaching material and students arrive carrying them.

What the 2025 report says, as far as it can be established from the publisher's
own announcement and from search-index renderings of the report: a survey of
nearly 5,000 technology professionals, fielded between 13 June and 21 July 2025,
with more than 100 hours of qualitative data alongside it, and around 90% of
respondents reporting AI use at work. Its central framing is amplification — AI
magnifies the strengths and the dysfunctions of the organisation it lands in.
And on the delivery outcomes: **AI adoption is now associated with improved
delivery throughput, a change from the previous year's finding, while still
being associated with increased delivery instability** [B, 2025, large
structured survey, ~5,000 respondents, read through the publisher's
announcement and search-index renderings].

The first error is the summary "throughput up, stability down". It reverses the
year-on-year direction of the first half. The 2025 finding is that throughput
*improved* relative to the previous year's report, with instability as the
counterweight that did not improve. A reader given the short summary will
believe the report found adoption reducing throughput, which is what the
previous edition reported and what this one revised.

The second error is the quotation "AI can make it easier to build the wrong
thing faster", widely attributed to the 2025 report. It was not confirmed in the
report's text. Near-identical phrasing appears in consultancy commentary
published about the report — one firm's perspective piece reads "AI will help
you build the wrong thing, faster", and a developer-intelligence vendor's post
has "AI will help your teams build the wrong things faster" [D, 2025, vendor and
consultancy commentary, method not applicable]. A chapter that attributes the
sentence to the report is citing commentary as primary. The underlying claim —
that amplification can run in the unwanted direction — is supportable from the
report's own amplifier framing. The sentence is not, and the sentence is what
gets quoted.

The unsourced figure is trust. A frequently repeated statement is that around
30% of developers report little or no trust in AI-generated code. It appears in
the publisher's own announcement of the report and in search-index renderings of
the executive summary, neither of which could be opened from this environment,
and the breakdown disagrees across the renderings: one gives 23% trusting it "a
little" and 7% "not at all", another gives 30% "a little" and 5% "not at all",
and a third-party chart reports 49% trusting it "somewhat". The figure is
therefore cited here as [C, 2025, secondary] and no breakdown is asserted. A
further widely reproduced pair — a 1.5% throughput decrease and a 7.2% stability
decrease for every 25% increase in adoption — belongs to the previous year's
edition and could not be verified against either; it is excluded rather than
repeated.

The direction of the trust finding has independent support from a survey with a
different instrument and a different sponsor. A developer platform's 2025 survey
of more than 49,000 respondents across 177 countries, fielded in late May and
June 2025, reports 46% saying they do not trust the accuracy of AI output,
against 31% the year before, about 3% reporting high trust, and 66% naming
almost-correct answers as a leading frustration [B, 2025, >49,000 respondents,
publisher's own survey, read through secondary reporting, conflicted]. Two
cautions travel with it. The sponsor's own business is affected by the tools it
is surveying attitudes to, so the conflict is recorded. And the survey's figures
disagree with each other as they circulate: trust in accuracy is reported as 29%
in the publisher's blog and 33% elsewhere, and adoption as 84% "using or
planning to use" and 78% "using", because the questions differ. Where two
figures from one instrument disagree, the disagreement is taught and no figure
is asserted.

Both surveys are measurements of what practitioners report, not of what
happened. Their adoption and sentiment numbers are the strongest evidence in the
corpus for how widely these tools are used. Their delivery findings are
correlational, including the amplifier framing, so the direction may be reported
and causation may not be implied.

### Questions

1. **(applied)** Run ART-617-03-C on the sentence "DORA found that AI makes it
   easier to build the wrong thing faster" and record the chain you find.
   Classify the result and state what you would write in a CARELINE
   architecture decision record instead.
2. **(evidence drill)** Two renderings of the same report give different
   breakdowns of a trust figure. State what you may write, what grade it
   carries, and which sentence would be a grade inflation.
3. **(discussion)** Whether a correlational survey of delivery outcomes should
   be cited at all in an engineering standard is genuinely contested. Set out
   the case for citing it with the correlational caveat and the case for
   excluding it, and name what would settle the question.

## 3.4 The outcomes nobody put in the headline

```yaml
id: SIE617-03-04
title: The outcomes nobody put in the headline
reading_minutes: 9
with_questions: 15
prerequisites: [SIE617-03-03]
cases: [CASE-ai-debt-wild (M1), CASE-copilot-sec (P1), CASE-anthropic-skill (P1), CASE-curl-slop (F2), CASE-genai-meta-analysis (M2)]
artefact: ART-617-03-B
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The productivity trials measured time and volume. Four other outcomes have been
measured, by other people, on other populations, and they are the outcomes that
bear on a change to a system of record. None of them appears in the headline
summaries, and each is weaker evidence than the trials.

**Persistence of introduced defects.** A 2026 study identified 302,600 verified
AI-authored commits across 6,299 public repositories and five assistants, ran
static analysis before and after each commit, and tracked each introduced issue
forward. It found 484,366 introduced issues, 89.3% of them code smells; more
than 15% of commits from every assistant introduced at least one; and 22.7% of
the tracked issues were still present at the latest revision [C, 2026, 6,299
public repositories, large-scale scanning, preprint with disclosed method]. Code
smells are not defects and public repositories are not systems of record. What
the study establishes is persistence: in the ordinary case the introduced issue
is not removed by subsequent work. A tally of detected issues also has no
denominator in delivered changes, so it is not a rate.

**Security of the default completion.** The foundational measurement remains a
2021 scenario study: 89 security-relevant completion scenarios, 1,689 generated
programs, approximately 40% assessed as vulnerable, published with a
distinguished-paper award and later reprinted as a research highlight [A, 2021,
89 scenarios, peer-reviewed]. It is more than 36 months old and is carried
because the mechanism — completion towards the common pattern rather than the
safe one — is structural rather than tied to a model generation, and because
the 2026 scanning study above and the 2025 curated benchmark in section 3.2 are
current instances of the same direction. A demonstrated vulnerability is
evidence that the vulnerability exists; it is not a frequency, and none of these
three studies yields one for production code.

**Comprehension of the delivered code.** A randomised trial assigned 52 mostly
junior engineers, all Python users and none familiar with the asynchronous
library in the task, to work with or without a sidebar assistant. On an
immediate comprehension quiz the assisted arm averaged 50% against 67%, Cohen's
d 0.738, p = 0.01, with the largest gap on debugging questions; the assisted arm
finished about two minutes faster, which was not statistically significant at
p = 0.391 [B, 2026, 52 mostly junior engineers, single library, preprint,
controlled, n=52]. At its measured width: on one unfamiliar library, with no
time saved, immediate comprehension was lower. A 2026 pre-registered
meta-analysis found no statistically significant effect on learning outcomes
across the studies it pooled, Hedges' g 0.14 with a 95% confidence interval from
−0.18 to 0.47 [B, 2026, 23 studies pooled, pre-registered meta-analysis]. What
these two license, and what they do not, is the subject of skill formation
(SIE 617, unit 10); they are reported here as outcome measures that exist.

**Cost of reviewing what arrives.** The best-documented operator account is a
single project's: low-quality AI-generated security submissions surged to around
eight times the usual weekly rate in one week of 2025, with secondary reporting
of the maintainer's own figures putting AI-generated noise at roughly 20% of
incoming reports by mid-2025, and the project closed its bug-bounty programme in
January 2026 after paying about $86,000 for 78 confirmed vulnerabilities over
its life [B/C, 2025–2026, single project, operator's own published account plus
independent press]. Review capacity is the scarce input, and no trial in this
corpus measured it.

The outcome that a retrofit engineer actually needs is conformance of the
delivered change to its specification, and the rate at which defects escape
review into production. **No controlled measurement of either, for AI-assisted
changes to a production system of record, was located.** The search covered the
trials and surveys named in this chapter, the 2025 and 2026 systematic reviews
and meta-analyses of AI-assisted development, the preprint literature on
AI-generated code quality and on AI-assisted code review, and the operator
engineering publications of four large platform organisations. The gap is in the
public record rather than in the search: the organisations holding the data are
the ones with a commercial interest in the result, and the defect-escape data
that exists sits under commercial confidentiality. This programme's pooled
cohort productivity log is a small, honest answer to that gap and is the reason
the log is assessed (the productivity log, SIE 617, unit 4).

### Questions

1. **(applied)** For a generated change to the CARELINE `Observation`
   unit-normalisation path, define the two outcome measures you would record
   from today: one for conformance, one for escape. State the denominator for
   each and how long you must run them before the numbers mean anything.
2. **(case extension)** Take the 2026 persistence study and change one
   variable: the repositories are internal, with mandatory review on every
   change. State which of its three findings you would expect to hold, which to
   weaken, and what you would measure to find out.
3. **(evidence drill)** Grade this sentence and correct it: "Research shows 45%
   of AI-generated code is insecure." Name the study design it most likely came
   from and the quantity it actually reports.
4. **(diagnostic)** `print: drop` — A study reports 484,366 introduced issues.
   State why this figure is not a rate.

## 3.5 What a reader may and may not conclude

```yaml
id: SIE617-03-05
title: What a reader may and may not conclude
reading_minutes: 9
with_questions: 15
prerequisites: [SIE617-03-04]
cases: [CASE-genai-meta-analysis (M2), CASE-slr-markers (M2), CASE-metr-rct (P1), CASE-nber-agents (P1)]
artefact: ART-617-03-A
outcome: LO4
durability: perishable-24m
review_by: 2028-06
```

The heterogeneity of this literature has itself been measured, which is what
makes the chapter's argument more than an authorial preference.

A pre-registered meta-analysis published in 2026 screened 10,115 records,
included 23 studies yielding 27 effect sizes, and computed standardised effects
under a random-effects model. Its pooled estimate for productivity is positive
and moderate: Hedges' g 0.33, 95% confidence interval 0.09 to 0.58, p = 0.008.
Its heterogeneity statistic is I² = 99% [B, 2026, 23 studies, 27 effect sizes,
pre-registered meta-analysis, read through abstract renderings]. The second
number governs the first. An I² near 99% is the quantitative statement that the
studies are not estimating a single underlying quantity; almost all the variance
between them is between-study rather than sampling error. A pooled g of 0.33 is
therefore a summary of a distribution, not a prediction for a team. The same
analysis found no statistically significant effect on learning.

A 2026 systematic review of the same field counted the measures in use and found
187 distinct productivity or productivity-related markers across the literature,
with an individual study typically using about five. It also reports that
positive findings are concentrated in perceived and tendency-based results,
while the objective and statistically evaluated results contain substantially
more neutral and negative ones, and concludes that the evidence does not support
context-independent conclusions [C, 2026, systematic review, preprint, read
through search-index rendering]. Those two findings are the mechanism of the
apparent conflict: a field with 187 outcome measures and five per study will
produce studies that cannot be compared, and a field whose positive results
cluster in self-report will produce a folklore more favourable than its
measurements.

**What a reader may conclude.** That on bounded, self-contained tasks carrying
no inherited data model, encoded rules, authority structure or integration
surface, completion time falls substantially for recruited and less experienced
developers. That in enterprise settings, accepted output volume rises. That in
mature repositories held by their own maintainers, the single controlled
measurement available found completion time rising by about 19%. That across the
pooled literature the central tendency is positive, moderate and massively
heterogeneous. And that the direction of effect depends on setting strongly
enough that no published figure is a forecast for a particular team on a
particular codebase.

**What a reader may not conclude.** That the trials contradict one another:
they measured different outcomes on different populations, and only one pair
shares a dependent variable. That any of them measured conformance, defect
escape or maintainability — none did, and the enterprise trial says so in its
own text. That a figure transfers from one population to another: experienced
maintainers on a 1.1-million-line inherited codebase, junior engineers on a
tutorial task and enterprise developers on new features are three populations,
and the retrofit work this volume trains for resembles only the first. That the
self-report literature measures outcomes. And that a reported gain in commits,
lines, merged pull requests or accepted characters is a gain in delivered work:
the firm-level study found three such counts rising with no significant change
in issue and epic resolution and a 49% increase in time to merge [C, 2021–2026,
718 firms, telemetry, working paper, read through secondary summaries].

One result is reported here as a measurement and explained elsewhere. The 2025
maintainer trial collected forecasts before the work and beliefs after it: a
forecast of roughly 24% faster, an outcome of roughly 19% slower, and a post-hoc
belief of roughly 20% faster [B, 2025, 16 experienced maintainers, preprint,
controlled, n=16]. The gap between the forecast and the outcome is a measured
quantity in that trial. Why self-assessment failed in that direction, and what
discipline follows, is the perception gap (SIE 617, unit 4). The consequence for
this unit is narrower: a practitioner's own estimate of their own speed is not
evidence about their own speed, so the productivity log is the only
population-appropriate evidence available to a team.

One folklore claim is named and refused. **No dated, method-disclosed source
was located for the claim that a large share of pull requests are now opened by
agents.** The search covered the surveys and telemetry studies in this chapter,
the 2026 systematic reviews, and the published engineering posts of four
platform operators. The claim is Grade D until such a source exists, and it is
taught as an exercise in provenance rather than as a finding.

### Questions

1. **(applied)** Complete ART-617-03-B for the LEDGERWORKS period-close
   module. Name every published result that is in-population for it, every one
   that is not, and the measurement you must therefore run yourself.
2. **(judgement drill)** A client's chief technology officer cites the pooled
   meta-analytic effect as grounds for a 25% reduction in the delivery estimate
   for a CARELINE retrofit. You have one meeting. State what you would concede,
   what you would refuse, and what you would offer to measure instead.
3. **(evidence drill)** Write the strongest single sentence the whole corpus
   supports about AI-assisted work on a mature system of record, and then the
   sentence most often asserted that it does not support.
4. **(case extension)** Take the 2025 maintainer trial and change one variable:
   the 16 developers work in a repository none of them has seen before. State
   which direction you would expect the effect to move, which published result
   becomes in-population, and why your expectation is not evidence.

## Artefacts

### ART-617-03-A — Rubric for reading a productivity claim

**Kind:** rubric or scoring guide · **Version:** 1.0, 2026-12 · **Owner role:**
the engineer or technical lead receiving the claim; held as a standing
instrument by whoever signs off tooling decisions · **Usable without
modification:** yes · **Feeds:** ART-617-03-B; the productivity log
(SIE 617, unit 4); the verification dossier (SIE 617, unit 7)

Blank form. Score each of the five axes 0, 1 or 2. A claim is **transferable**
only at 9 or 10 with no zero; **directional** at 6 to 8 with no zero;
**not usable for a decision** below 6 or with any zero on any axis.

```
CLAIM AS RECEIVED: <verbatim, with its source as given to you>

1 POPULATION       0 not stated · 1 stated loosely (e.g. "developers")
                   2 stated with n, experience level and relationship to the
                     codebase
                   Note: how does it differ from the people who will do your
                   work?

2 OUTCOME MEASURED 0 not stated, or "productivity" with no quantity
                   1 one named quantity, denominator unclear
                   2 named quantity with unit and denominator, and a stated
                     relationship to delivered work
                   Note: write the quantity in your own words.

3 SETTING          0 not stated · 1 stated in general terms
                   2 task boundedness stated, and which constraints the setting
                     inherited (the constraint-inheritance spectrum, SIE 611)
                   Note: which of the six does your work inherit that the
                   study's did not?

4 INTEREST         0 author interest undisclosed or unexamined
                   1 interest present and disclosed
                   2 interest absent, or present with a published number that
                     is bad for the publisher
                   Note: record ", conflicted" where it applies, whatever the
                   venue.

5 NOT MEASURED     0 the claim implies it measured conformance or quality
                   1 limits acknowledged in general terms
                   2 the source states what it could not evaluate, and you can
                     name it
                   Note: write the sentence the source would have to add.

SCORE: __/10   VERDICT: transferable / directional / not usable
WHAT IT LICENSES (one sentence):
WHAT IT DOES NOT LICENSE (one sentence):
```

Worked example — a claim arriving with the MERIDIAN attendance-to-ledger fee
posting engagement. A tooling supplier's deck reads: "Controlled studies show
developers complete work 55% faster with AI assistance."

```
1 POPULATION       1. Traceable to 95 recruited developers, 45 treated, with
                   larger gains for the less experienced. The MERIDIAN work is
                   a retrofit by two engineers who know the schema and its two
                   legacy identifier schemes. Different population.
2 OUTCOME MEASURED 2. Elapsed time to complete one bounded implementation task.
                   Not tasks per week, not delivered conformance.
3 SETTING          0. The deck states no setting. The study's task inherited
                   none of the six constraints; the MERIDIAN change inherits
                   the data model, the encoded fee rules, the audit duties and
                   the integration surfaces, and cannot stop.
4 INTEREST         1. Three of four authors employed by the vendor of the tool
                   under test; disclosed in the paper, not in the deck.
5 NOT MEASURED     1. The paper is explicit about its task; the deck is not,
                   and neither measures whether the output was correct.
SCORE: 5/10, with a zero on setting. VERDICT: not usable for a decision.
LICENSES: that completion time on bounded greenfield tasks can fall sharply
for less experienced developers.
DOES NOT LICENSE: any estimate for the MERIDIAN fee-posting retrofit, or any
reduction in its delivery estimate.
```

**When not to use this.** Not on legal or standards text, which is graded as
documentation of its terms and not as a performance claim. Not on a security
proof of concept, which establishes existence and not frequency and which this
rubric would mis-score on axis 2. And not as a substitute for measuring your
own team: a claim scoring 10 is still evidence about someone else.

### ART-617-03-B — Evidence applicability decision table

**Kind:** decision table · **Version:** 1.0, 2026-12 · **Owner role:** the
engineer scoping the work, countersigned by whoever owns the delivery estimate ·
**Usable without modification:** yes · **Feeds:** the productivity log
(SIE 617, unit 4); review protocol design (SIE 617, unit 5); the delivery
estimate

Blank form. Classify the work on three axes, then read the row. "In-population"
means a published result whose population and setting resemble the work closely
enough to be directional. No row licenses a point forecast.

```
A CODEBASE:    inherited-mature (4+ of the six constraints, >100k lines)
               inherited-small | new-build-inside-organisation | detached
B PEOPLE:      maintainers of this codebase | experienced, new to it
               early-career | mixed
C TASK:        bounded and self-contained | spans encoded rules
               touches a deterministic write path
```

| A | B | C | In-population evidence | What it licenses | Measure yourself |
|---|---|---|---|---|---|
| inherited-mature | maintainers | spans encoded rules or write path | the 2025 maintainer trial | no time gain should be assumed; a loss is possible | predicted against actual time, per task |
| inherited-mature | experienced, new to it | bounded | none closely | nothing quantitative | time, and review findings per change |
| inherited-small | mixed | bounded | the enterprise field trials, directionally | accepted volume may rise | conformance and escaped defects |
| new-build-inside-organisation | early-career | bounded | the 2023 bounded-task trial, directionally | completion time may fall sharply | comprehension at handover; defect escape |
| any | early-career | any | the 2026 comprehension trial | lower immediate comprehension is plausible | review findings by author experience |
| any | any | touches a deterministic write path | none | nothing | everything: this is the unmeasured case |

Worked example — LEDGERWORKS period-close module, two engineers who have
maintained the ledger for three years, change touches the posting path.

```
A: inherited-mature (data model, encoded rules, authority structure, audit
   duties, operational continuity, integration surfaces: all six).
B: maintainers of this codebase.
C: touches a deterministic write path.
Rows matched: row 1 and row 6. Row 6 governs.
IN-POPULATION: none. The closest is the 2025 maintainer trial, which did not
include deterministic write paths in a financial system of record.
LICENSES: nothing quantitative. The delivery estimate is unchanged by any
published figure and is not reduced on the strength of one.
MEASURE: predicted and actual time per task; defects found in review against
defects found after merge; validator rejection counts for V-LW-CLOSE.
DECISION RECORDED: assistance permitted at propose only, with the posting path
reviewed line by line (review protocols, SIE 617, unit 5).
```

**When not to use this.** Not as a tooling ban or permission: it classifies
evidence, not risk, and the authority placement decision belongs to the boundary
specification (SIE 611, unit 1). Not for work outside a system of record, where
the stakes do not justify the exercise. And it expires: every row is a claim
about the literature as it stood at version date, and a new in-population study
changes the table rather than the method.

### ART-617-03-C — Figure-provenance trace protocol

**Kind:** measurement protocol · **Version:** 1.0, 2026-12 · **Owner role:**
the author of any document that cites a figure; enforced by the reviewer of the
document · **Usable without modification:** yes · **Feeds:** ART-617-03-A, axis
4; the casebook; any architecture decision record citing evidence

Blank form. Run on every figure before it enters a document that someone will
act on. Stop at the first step that resolves.

```
1. Record the figure and the citation exactly as received, including the
   wording, and the document you found it in.
2. Identify the named source. If the citation names a body rather than a
   document ("DORA found", "studies show"), that is a finding: record it.
3. Open the named document. Search it for the figure and for the wording.
   Record: FOUND VERBATIM / FOUND REWORDED / ABSENT / COULD NOT OPEN.
4. If absent or unopenable, search for the earliest document carrying the
   wording. Record every intermediary and its date. Four outlets carrying one
   original is one attestation.
5. Classify: PRIMARY-READ / PUBLISHER-SECONDARY (the publisher's own
   announcement, not the report) / THIRD-PARTY-ONLY / UNLOCATED.
6. Assign the grade the classification supports, not the grade the original
   study would carry. Record the hosts you could not reach.
7. Write the corrected sentence. If the classification is THIRD-PARTY-ONLY or
   UNLOCATED, the corrected sentence names the claim as a claim or drops it.
```

Worked example — a CARELINE retrofit's architecture decision record, drafted by
a supplier, containing the sentence: "DORA found that AI makes it easier to
build the wrong thing faster, and that 30% of developers do not trust AI code."

```
1. Two figures, one document, no citation beyond "DORA".
2. A body, not a document. Recorded as a finding; resolved to the 2025
   State of AI-assisted Software Development report.
3. Report PDF host did not resolve from this environment. COULD NOT OPEN for
   both figures.
4. Quotation: earliest carriers located are a consultancy perspective piece on
   the report ("AI will help you build the wrong thing, faster") and a vendor
   blog post ("build the wrong things faster"), both 2025, both commentary.
   No rendering of the report carrying the sentence was found.
   Trust figure: carried by the publisher's own announcement of the report and
   by search-index renderings of the report's executive summary; breakdowns
   disagree (23/7, 30/5, and a separate 49% "somewhat").
5. Quotation: THIRD-PARTY-ONLY. Trust figure: PUBLISHER-SECONDARY.
6. Quotation: Grade D, commentary. Trust figure: Grade C, secondary.
7. Corrected: "The 2025 report frames AI as an amplifier of existing strengths
   and dysfunctions [B, 2025, survey, correlational]. The phrase 'build the
   wrong thing faster' is commentary on the report, not its text [D]. Around
   30% of respondents are reported as expressing little or no trust in
   AI-generated code [C, 2025, secondary]; the breakdown is not asserted."
```

**When not to use this.** Not on figures internal to your own instrumented
measurement, which need a method note rather than a trace. Not as a reason to
exclude a figure you could not open: the protocol grades it down and marks it,
and a marked secondary citation is honest where an unmarked one is not.

## Assessment notes

**3.1 Q1 (applied).** A good answer names a quantity with a denominator and a
recorder, and notices that the obvious choices are unavailable: the task is not
repeatable, so a before-and-after comparison on the same task is impossible.
Strong answers propose predicted-against-actual time per task plus a
conformance count from the drift audit, accept that n will be small, and say so.
Answers proposing lines of code or commits have reproduced the error of
section 3.1.

**3.1 Q3 (judgement drill).** A good answer refuses the board paper as framed,
offers the pair of figures together, and identifies that the merge-time rise is
the finding that bears on delivered work. The best answers name what would have
to be measured before any claim about delivery — issue resolution rate,
escaped-defect rate — and state that the firm-level study found exactly this
pattern with no significant change in resolution. Answers that propose
measuring developer satisfaction instead have changed the subject.

**3.2 Q1 (applied).** A good answer licenses, from the curated benchmark, a
claim about model behaviour on tasks designed to probe weakness categories, and
from the scanning study, a claim about persistence of introduced issues in
public repositories. The sentence neither licenses is any rate of insecure code
in LEDGERWORKS, or any claim about the posting path. Credit answers that notice
the benchmark's task curation makes its 45% a property of the task set.

**3.2 Q2 (case extension).** A good answer identifies that the correction was
the main reason the figure was usable, and that without it the post is a vendor
claim with an undisclosed denominator. It asks for the method, the control group
and the confidence level, and declines to use the figure until then. Answers
that treat the absence of a correction as neutral have missed the axis.

**3.3 Q1 (applied).** A good answer produces a chain with dates, distinguishes
the publisher's own announcement from the report, and does not present either as
the primary. The discriminating move is the corrected sentence: it must preserve
the amplifier finding, drop the quotation to commentary, and carry the trust
figure as secondary without a breakdown. An answer that simply deletes all three
has lost supportable content.

**3.3 Q3 (discussion).** The disagreement is real. The case for citing rests on
the alternative being silence about the only large-scale measurement of adoption
and delivery outcomes. The case against rests on correlational findings
hardening into causal ones as they are repeated, which this unit documents
happening to this report. A good answer names what would settle it — a
longitudinal or instrumented study with the same outcome measures — and notices
that the report's own authors describe the construct as amplification rather
than cause.

**3.4 Q1 (applied).** A good answer gives conformance a denominator in clauses
or changes, not in defects, and gives escape a window with a stated length.
Strong answers note that an escape rate needs enough merged changes to be
meaningful and propose how long that will take at the team's actual rate; the
honest answer for a small team is often "longer than this engagement".

**3.4 Q2 (case extension).** A good answer expects the persistence finding to
weaken most, because mandatory review is the mechanism that would remove the
issue, and expects the introduction finding to hold, because it is a property of
generation rather than of the repository. It proposes measuring issue
introduction and issue survival separately. Answers asserting that review
removes all of it should be marked down: no measurement supports that.

**3.5 Q1 (applied).** A good answer reaches row 6 and reports that no
in-population evidence exists, which is the correct and uncomfortable result.
Answers that find in-population evidence by relaxing the classification should
be marked down; answers that then propose their own measurement, with
denominators, should be credited highly.

**3.5 Q2 (judgement drill).** A good answer concedes the direction and refuses
the number, and does it in one meeting without lecturing. It names the
heterogeneity statistic as the reason a pooled effect is not a forecast, offers
a measured pilot with predicted-against-actual logging on the first two
modules, and states plainly that a reduced estimate accepted now will become a
commitment. Answers that accept a smaller reduction as a compromise have made
the error the drill is testing; answers that refuse without offering the pilot
have lost the engagement for no gain.

**3.5 Q4 (case extension).** A good answer expects the effect to move towards
the bounded-task results, identifies that no single published result is
in-population for experienced developers new to a mature codebase, and closes by
saying that its own expectation is a forecast of the kind the trial measured to
be wrong in sign. That last move is the one being assessed.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source |
|---|---|---|---|---|---|---|---|
| CASE-metr-rct | P1 | B (re-graded from A under C2a) | Randomised trial: 16 experienced maintainers, 246 tasks in repositories they maintain, ~1.1M lines; AI-allowed tasks ~19% longer; forecast ~24% faster, post-hoc belief ~20% faster | Open-source maintainers / software | 2025-02 to 2025-03 | 2025-07 | Becker, Rush, Barnes, Rein (METR), arXiv 2507.09089. Preprint reporting controlled measurement; no peer-reviewed publication or independent replication located, so Grade B, not the A carried in the unit 1 register. Numeric 95% CI for the headline estimate not recoverable. Second placement in this chapter is on the forecast-versus-outcome aspect; third placement in the volume |
| CASE-copilot-rct | P1 | B, conflicted (re-graded from A under C2a) | Randomised trial: 95 recruited developers (45 treated, 50 control) implementing an HTTP server in JavaScript; treated group 55.8% faster, 95% CI 21–89%; larger gains for the less experienced | Recruited developers / software | 2022-05 to 2022-06 | 2023-02 | Peng, Kalliamvakou, Cihon, Demirer, arXiv 2302.06590; three of four authors employed by Microsoft Research or GitHub, the tool's vendor. Preprint, controlled, not peer-reviewed: Grade B under C2a, against the syllabus's Grade A unqualified. Placed twice here, on the completion-time result and on the authorship structure: **fourth and final permitted placement in the volume** |
| CASE-microsoft-field | P1 | A, conflicted | Three field randomised trials pooling 4,867 developers; 26.08% increase in weekly completed tasks (SE 10.3%); authors state they could measure output but could not evaluate the quality of the work produced, so the figure is accepted volume and not conformance | Microsoft, Accenture, unnamed Fortune 100 | 2023 to 2024 | 2026 | Cui, Demirer, Jaffe, Musolff, Peng, Salz, Management Science, DOI 10.1287/mnsc.2025.00535; several authors employed by the tool's vendor and the trials ran inside it. Peer-reviewed, so Grade A stands, with the conflict recorded per C2a against the syllabus's unqualified A. **Fourth and final permitted placement in the volume** |
| CASE-nber-agents | P1 | C | ~300m aggregated work events, 718 firms, >700,000 employees; after adoption +30% lines, +20% commits, +23% pull requests, no significant change in Jira issue and epic resolution, +49% pull-request-to-merge time | Cross-sector software organisations | 2021 to 2026-03 | 2026 | Chen and Stratton, NBER working paper w35275; read through secondary summaries only, primary not retrievable from this session. Second placement in this chapter on the delivered-work aspect; third in the volume |
| CASE-dora-2025 | M1 | B (re-tiered from P1 under C12a) | Structured survey of nearly 5,000 technology professionals, fielded 13 June to 21 July 2025, with >100 hours of qualitative data; ~90% report AI use at work; AI framed as an amplifier of existing strengths and dysfunctions; delivery throughput improved year-on-year while delivery instability remained increased; ~30% reported as expressing little or no trust in AI-generated code, with renderings disagreeing on the breakdown | Cross-sector | 2025 | 2025 | DORA / Google, 2025 State of AI-assisted Software Development Report. Report PDF and the publisher's announcement hosts did not resolve from this session; read through search-index renderings of both. Trust figure cited as [C, secondary] per C13.3; the "throughput up, stability down" summary and the "build the wrong thing faster" quotation are both corrected in the body. Second placement in the volume |
| CASE-dora-misattrib | P4 | D | The sentence attributed to the 2025 DORA report could not be found in any rendering of it; near-identical wording appears in a consultancy's perspective piece on the report ("AI will help you build the wrong thing, faster") and in a developer-intelligence vendor's post ("AI will help your teams build the wrong things faster") | Consultancy and vendor commentary | 2025 | 2025 | Thoughtworks perspective article and a vendor engineering blog post, both located through search-index renderings. Used in this chapter only as grading material and as a provenance exercise; supports no assertion about the report |
| CASE-so-survey-2025 | M1 | B, conflicted | Developer platform's annual survey, >49,000 respondents across 177 countries, fielded late May to June 2025: 46% do not trust the accuracy of AI output against 31% the previous year; ~3% report high trust; 66% name almost-correct answers as a leading frustration; circulating figures from the same instrument disagree (trust in accuracy 29% in the publisher's blog, 33% elsewhere; adoption 84% "using or planning to use" against 78% "using") | Cross-sector developers | 2025-05 to 2025-06 | 2025-07 | Stack Overflow 2025 Developer Survey; survey host, publisher blog and press release did not resolve from this session, read through search-index renderings and independent reporting. Publisher has a commercial interest in developer sentiment towards AI tools, so `, conflicted` is recorded |
| CASE-google-internal | P1 | B, conflicted | Operator's internal ML code-completion programme: ~6% reduction in coding iteration duration (interval between builds and tests) for >10,000 engineers across eight languages over three months at 90% confidence, 25% acceptance rate for suggestions visible >750ms, 2.6% of all code contributed by the model; the post was edited in September 2022 to remove a context-switch claim that could not be confirmed as statistically significant; by 2024 the programme reported a 37% acceptance rate and assistance in completing 50% of code characters; continued in a 2026 ICSE workshop paper | Large technology operator | 2022 to 2026 | 2022-07; 2024-06; 2026-01 | Google Research blog posts (Tabachnyk and Nikolov 2022; 2024 update) and Tabachnyk et al., arXiv 2601.19964, LLM4Code '26 at ICSE '26. All hosts failed to resolve from this session; read through search-index renderings. Operator is also the tool's vendor. Two placements here, on the outcome measure and on the self-correction; two in the volume |
| CASE-zoominfo-copilot | P1 | C | Company-wide assistant rollout to more than 400 geographically dispersed developers, evaluated with telemetry and satisfaction surveys: average suggestion acceptance rate 33%, 20% by lines of code, ~30% sustained for TypeScript, Java, Python and JavaScript and lower for HTML, CSS, JSON and SQL; developer satisfaction 72% | ZoomInfo / enterprise software | 2023 to 2024 | 2025-01 | Bakal, Dasdan, Katz, Kaufman, Levin, arXiv 2501.13282. Single-organisation instrumented deployment with published method: P1 at Grade C per C12a, n>400. Preprint host did not resolve; read through search-index rendering |
| CASE-meta-ach | P1 | B, conflicted | Directed seeding: deployment late October to 31 December 2024 produced 571 tests from 4,660 candidate mutants; 73% of tests accepted by engineers but only 36% judged relevant to the stated hardening concern; mutant kill rates 12–15% against 2.0–2.4% for the organisation's earlier coverage-driven generator | Large platform operator (Messenger, WhatsApp) | 2024-10 to 2024-12 | 2025, FSE Companion; arXiv 2501.12862 | Foster et al., "Mutation-Guided LLM-based Test Generation at Meta"; read through search-index rendering; authors are the operator's own engineers and the system is its own. Reused from the unit 2 register; second placement in the volume |
| CASE-android-memsafe | M1 | B for 2019–2024; C for the 2025 figure | Share of vulnerabilities attributable to memory safety reported falling from 76% in 2019 to 24% in 2024 as new code moved to a memory-safe language (the 24% a projection at publication); November 2025 update reports the share below 20% for the first time; rollback rate for medium and large changes in the new language ~4x lower, ~20% fewer revisions per change | Mobile operating system vendor | 2019 to 2025 | 2024-09; 2025-11 | Vendor security blog posts read through search-index rendering; operator's own measurement, method partly disclosed. Reused from the unit 2 register; second placement in the volume |
| CASE-veracode-genai | P2 | C, conflicted | 80 curated tasks across >100 models; vulnerability aligned to OWASP Top 10 introduced in ~45% of cases; insecure method selected ~45% of the time where a choice existed; no improvement with newer or larger models | Security vendor benchmark | 2025 | 2025-07-30 | Veracode, 2025 GenAI Code Security Report; vendor with a commercial interest; method disclosed; task set curated around known weakness categories. Reused from the unit 1 register; third placement in the volume |
| CASE-reward-hack-cards | P2 | C, conflicted | Model vendor system cards define hard-coding and special-casing as behaviours of its own products and report average 67% and 69% decreases for two 2025 models against an earlier one; the vendor corrected its own published figures for one coding-agent evaluation in September 2025 | Model vendor | 2025 | 2025-05; corrected 2025-09 | System cards, read through secondary quotation; vendor with a commercial interest. Reused from the unit 1 register; third placement in the volume |
| CASE-ai-debt-wild | M1 | C (re-tiered from P1 under C12a) | 302,600 verified AI-authored commits across 6,299 GitHub repositories and five assistants, static analysis before and after each commit; 484,366 introduced issues, 89.3% code smells; >15% of commits from every assistant introduced at least one issue; 22.7% still present at latest revision | Public GitHub repositories | 2026 | 2026-03 | Liu, Widyasari, Zhao, Irsan, Chen, Lo, arXiv 2603.28592. Large-scale scanning study of what is actually committed, so M1 rather than P1; grade held at C because the preprint is unreviewed and the host did not resolve. Third placement in the volume |
| CASE-copilot-sec | P1 | A | 89 security-relevant completion scenarios, 1,689 generated programs; approximately 40% assessed as vulnerable | Laboratory scenario study | 2021 | 2021-08; IEEE S&P distinguished paper; CACM research-highlight reprint | Pearce, Ahmad, Tan, Dolan-Gavitt, Karri, arXiv 2108.09293; peer-reviewed, so Grade A stands. Carried despite age because the mechanism is structural, with 2025 and 2026 instances alongside. Reused from the unit 1 register; second placement in the volume |
| CASE-anthropic-skill | P1 | B (re-graded from A under C2a) | Randomised trial: 52 mostly junior engineers, Python users, none familiar with the asynchronous library used; AI arm averaged 50% on an immediate comprehension quiz against 67% hand-coding (Cohen's d 0.738, p = 0.01), largest gap on debugging; AI arm ~2 minutes faster, not significant (p = 0.391) | Laboratory, mostly junior engineers | 2025 to 2026 | 2026-01-29 | Shen and Tamkin, arXiv 2601.20245, publisher research page read directly in the unit 1 research cycle; sidebar assistant, not an agentic tool. Preprint reporting controlled measurement: Grade B under C2a. Second placement in the volume |
| CASE-curl-slop | F2 | B/C | Low-quality AI-generated security submissions surged to ~8x the usual weekly rate in one week; secondary reporting of the maintainer's figures puts AI-generated noise at ~20% of incoming reports by mid-2025; bug bounty closed January 2026, having paid ~$86,000 for 78 confirmed vulnerabilities | curl project | 2025-05 to 2026-01 | 2025-05; 2026-01 | Maintainer's own published account plus independent press; the 20% share is secondary reporting of his figures. Reused from the unit 1 register; second placement in the volume |
| CASE-genai-meta-analysis | M2 | B | Pre-registered meta-analysis: 10,115 records screened, 23 studies, 27 effect sizes, random-effects model; productivity Hedges' g 0.33 (95% CI 0.09–0.58, p = 0.008) with I² = 99%; no statistically significant effect on learning (g 0.14, 95% CI −0.18 to 0.47) | Evidence synthesis across the published literature | 2026 | 2026-05 | Maier et al., "A meta-analysis of the effect of generative AI on productivity and learning in programming", arXiv 2605.04779; pre-registered with published method, so M2 at Grade B; arXiv and the institutional page did not resolve, abstract read through search-index renderings. Two placements here, on the learning null and on the heterogeneity statistic; two in the volume |
| CASE-slr-markers | M2 | C | Staged systematic review of AI coding assistants and developer productivity: 187 unique productivity or productivity-related markers identified across the literature, with individual studies typically using about five; positive findings concentrated in perceived and tendency-based results while objective and statistically evaluated results contain substantially more neutral and negative ones; concludes the evidence does not support context-independent conclusions | Evidence synthesis across the published literature | 2026 | 2026-11 | Wittig, Mailach, Siegmund (Leipzig / ScaDS.AI), "Fragmented Markers, Mixed Results", arXiv 2611.21632; preprint, not peer-reviewed, hosts did not resolve, figures read through search-index renderings, so Grade C |

**Placement note.** Two cases reach the volume ceiling with this chapter and may
not be cited again in SIE 617: `CASE-microsoft-field` and `CASE-copilot-rct`,
both at four placements. The two vendor-authored trials are therefore spent, and
later units needing the productivity evidence should cite the meta-analysis and
the systematic review introduced here instead. `CASE-metr-rct`,
`CASE-nber-agents`, `CASE-veracode-genai`, `CASE-reward-hack-cards` and
`CASE-ai-debt-wild` are each at three and have one placement remaining. Section
3.2's sentence about the enterprise field experiments is a back-reference to
their placement in section 3.1, carrying no figure and no annotation, and is not
counted as a fifth placement of `CASE-microsoft-field`.

## Handback note

**Counts.** Body 3,518 words, five sections (634, 714, 727, 718, 725). Nineteen
cases: P1 nine, M1 four, M2 two, P2 two, P4 one, F2 one; fourteen dated 2025-01
or later; thirteen reused, six new. Nothing placed more than twice;
the two vendor trials reach the volume's four-placement ceiling. Three
artefacts, three kinds, all usable unmodified.

**Canon against specification and ledger.** Four conflicts, resolved for canon.
The syllabus grades Peng et al. and Cui et al. A unqualified: both are
vendor-authored with the field trials run inside the vendor, so both carry
`, conflicted`, and Cui's figure is used only as accepted volume, since it
states it could not evaluate quality. Second, C2a's venue rule applied
consistently moves three preprints reporting controlled measurement from A to B
- METR, Peng, and the skill-formation trial - which chapter 1 and the ledger
carry at A. I re-graded and marked each row; the volume needs reconciling. Third, DORA 2025 and the Liu scanning study are re-tiered from P1
to M1 under C12a and C12e. Fourth, unit 9's framing is corrected in full:
throughput improved year-on-year with instability as the counterweight; "build
the wrong thing faster" is vendor and consultancy commentary, not report text;
the trust figure is secondary, with no breakdown asserted.

**Absences.** No controlled measurement of conformance or defect escape for
AI-assisted change to a production system of record; no in-population study for
experienced engineers new to a mature codebase; no dated, method-disclosed
source for the claim that agents open a large share of pull requests. Searched:
the trials and surveys cited, the 2026 meta-analysis and two 2026 systematic
reviews, the preprints on generated-code quality and AI-assisted review, four
operators' engineering publications. The first is a gap in the record: the data
sits with interested parties. The METR interval is a gap in my access; its
withheld-task follow-up stays unlocated and uncited.

**On the unit.** Teachable, but "why setting explains the conflict" overstates:
outcome measure explains more of the divergence than setting does. Its
"(Grade A, multiple)" label is the grade inflation the unit teaches against.

**Blocked hosts.** services.google.com, blog.google, research.google, arxiv.org,
survey.stackoverflow.co, stackoverflow.blog, sws.informatik.uni-leipzig.de.
Every new case rests on marked search-index renderings; no second-hand citation
is presented as primary. No environment change requested.
