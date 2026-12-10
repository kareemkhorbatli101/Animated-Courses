# Chapter 2 — The failure evidence

> **Volume:** SIE 601 — Foundations of Systems Intelligence Engineering
> **Unit:** 2 of 12 · **Learning outcomes addressed:** LO1, LO3
> **Status:** draft, 2026-12-10

The field's best-known claim is that enterprise artificial intelligence mostly fails. The claim is defensible in direction and almost never defensible in the form it is repeated. This chapter takes the figures the programme is most often asked to confirm — a 95 per cent failure rate, a forecast of mass cancellation, a survey finding about high performers — and reads each as a claim with a method rather than as a headline.

Four things are established. What each figure counts, which differs in every case and is rarely what the sentence asserts. The difference between a forecast, a survey and an audited finding, and what would falsify each. Why audit offices, regulators and public inquiries are the strongest failure evidence this discipline has, and what they cannot do. And how a figure is traced to the body that produced it, which is the skill the myth audit assesses.

At the end the reader can take any failure statistic they meet, name its numerator and its denominator, grade it, and state the decisions it will and will not support.

## 2.1 What each headline figure counts

```yaml
id: SIE601-02-01
title: What each headline figure counts
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-01-01]
cases: [CASE-nanda-95 (M1), CASE-gartner-agentic-2027 (M2), CASE-sp-vote-ai (M1)]
artefact: ART-601-02-A
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

Three claims circulate as the evidence that enterprise artificial intelligence fails. Read as sentences they appear to say one thing. Read as measurements they count three different objects over three different populations, and one of them counts nothing yet.

The first is the 95 per cent. MIT's NANDA initiative published *The GenAI Divide: State of AI in Business 2025* in July 2025, and the figure taken from it is that roughly 95 per cent of organisations obtain zero return from generative artificial intelligence. Three features of the measurement are established from the available record. Secondary accounts of the method disagree: one describes 150 interviews with leaders, a survey of 350 employees and an analysis of 300 public deployments, while another describes 52 structured interviews, 153 survey responses from senior leaders gathered at four conferences, and a systematic review of more than 300 publicly disclosed initiatives [C, 2025-07, cross-sector, non-peer-reviewed, conflicted]. The report's own front matter is more careful than its coverage, recording that sample sizes vary by category and that definitions of success may differ between organisations, and presenting the work as directionally accurate rather than definitive [C, 2025-07]. The figure attaches, in the report's framing, to custom enterprise solutions rather than to all generative use [C, 2025-07]. How the 95 per cent was derived is not published; the search covered the publisher's distribution pages, a mirror host that could not be opened, and trade and critical coverage from August 2025 onward. The claim therefore grades C as a directional account of a real difficulty and D as a prevalence rate. The conflict rule applies without discretion: the authors include people building and commercialising agent frameworks, which attaches `conflicted` to the annotation whatever the venue.

The second is a forecast. Gartner's press release of 25 June 2025 states that over 40 per cent of agentic artificial-intelligence projects will be cancelled by the end of 2027, attributing this to escalating costs, unclear business value or inadequate risk controls [C, 2025-06, forecast, assumptions not published]. The denominator is projects, not organisations. The numerator is cancellations, and two of the three stated reasons — cost and risk controls — are decisions an organisation takes about a project rather than properties of the technology in it. A cancellation in this forecast's sense can record governance working. The sentence "40 per cent of agentic AI will fail" is not the forecast.

The third is a pair of abandonment figures. S&P Global Market Intelligence's *Voice of the Enterprise: AI & Machine Learning, Use Cases* survey, with 1,006 respondents across North America and Europe fielded between 21 October and 25 November 2024, reports that the share of organisations abandoning most of their artificial-intelligence initiatives before production rose from 17 to 42 per cent, and that the average organisation scrapped 46 per cent of its proof-of-concept projects [C, work 2024-10/11, n=1,006, North America and Europe, search-index rendering of the publisher's research note]. The units differ: organisations in the first figure, projects in the second. Coverage interchanges them, producing the sentence "42 per cent of AI projects are abandoned", which neither figure supports.

Three entries are therefore filled before any such figure enters a document: the unit counted, the population counted over, and the body that decided which units counted as failures. The trace sheet in ART-601-02-A has a column for each, and a claim missing any of the three is not quotable at any grade.

The common property of all three figures is more useful than any of them individually. None measures whether a particular integration into a particular system of record will hold, because none of their populations contains an incumbent school information system, a small-business general ledger or a clinic record. They are evidence about the distribution of outcomes across a market. An engagement is not a draw from that distribution; it is a specific set of inherited constraints (SIE 601, unit 1).

The misuse worth naming is procurement. The NANDA report is also the source of a widely repeated buy-versus-build comparison, in which externally purchased tools are said to succeed roughly twice as often as internal builds [D, 2025-07, derivation not published]. A sponsor who cites the 95 per cent against a proposal to summarise MERIDIAN attendance into a pastoral report, and the buy-versus-build figure in favour of a vendor module, has used two numbers from the same unexplained derivation to settle a question about MERIDIAN's `attendance` table, whose half-day granularity before 2019 is the actual constraint on the proposal. The figures support one decision only: that the proposal's return should be measured rather than assumed.

### Questions

1. **(evidence drill)** Locate three secondary accounts of the NANDA report's method. Tabulate the sample sizes each gives, state which numbers conflict, and write the one sentence about the 95 per cent that all three accounts support.
2. **(applied)** On MERIDIAN, a sponsor cites the abandonment figures to argue that the pastoral-report proposal should be bought rather than built. Complete ART-601-02-A for both figures and state, in one sentence each, the decision they support and the decision they do not.
3. **(diagnostic)** `print: drop` Four sentences are given. Select the one in which both the unit counted and the population counted over are stated, and name the unit in the other three.

## 2.2 A forecast is not a measurement, and a count of reports is not a rate

```yaml
id: SIE601-02-02
title: A forecast is not a measurement, and a count of reports is not a rate
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-02-01]
cases: [CASE-gartner-poc-2025 (M2), CASE-gartner-agentic-2027 (M2), CASE-aiindex-incidents (M1)]
artefact: ART-601-02-A
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

A forecast asserts nothing about the present. Its truth conditions lie in the future, and in practice they are stated loosely enough that nobody returns to score them. On 29 July 2024 Gartner predicted that at least 30 per cent of generative artificial-intelligence projects would be abandoned after proof of concept by the end of 2025, attributing this to poor data quality, inadequate risk controls, escalating costs or unclear business value, and putting the cost of such projects at between $5 million and $20 million; the underlying survey of business leaders was fielded between September and November 2023 [C, forecast published 2024-07, survey 2023-09/11, assumptions not published].

That horizon has passed. No published retrospective scoring the forecast against observed abandonment was located; the search covered the publisher's newsroom listings, trade coverage through 2025 and 2026, and general web search. The absence is instructive rather than scandalous. A forecast that is never scored cannot be wrong, and a claim that cannot be wrong is not evidence. The operational consequence is a column: every forecast filed in an engagement's evidence annex carries its expiry date, and on that date it is either scored against an outcome or struck out. A figure whose expiry has passed unscored is quotable only as an object of study.

The basis of a forecast is separately gradable from the forecast itself. The investment context for the agentic-cancellation prediction comes from a January 2025 poll of 3,412 webinar attendees [C, 2025-01, self-selected sample]. A self-selected sample of people who chose to attend a vendor-adjacent webinar is admissible evidence about that population, stated as such. The same release carries an estimate that of the thousands of vendors claiming agentic capability only around 130 are genuine — the practice it names as "agent washing" — and no method for that count is published [D, 2025-06]. One release can therefore contain a Grade C forecast, a Grade C self-selected poll and a Grade D vendor census, and the three travel together into secondary coverage as a single authority.

A third shape of claim is the count. Stanford's AI Index reported 233 artificial-intelligence incidents for 2024, a 56.4 per cent increase on 2023, and its following edition reported 362 for 2025 [B, 2024–2025 reporting years, published 2025 and 2026, search-index rendering of the report chapter]. The count is accurate and is widely read as something it is not. The underlying incident database is assembled from public media reports, with multiple reports of one event consolidated into one entry; commentary on it records that only a subset of real events is covered by journalists and that not all of those are submitted [C, 2025–2026, secondary]. The series therefore measures reporting. A rise in it is consistent with more incidents, with more journalism, or with more submissions, and the published figure does not separate the three. This is the same rule the grading protocol applies to demonstrated exploits: evidence that a thing exists is not evidence of how often it occurs.

The distinction matters because of what failure figures are used for inside an engagement. A scope document uses a failure rate in two places: to set a contingency, and to justify a control. A measured rate over a comparable population can do the first. A forecast cannot, because it has no population and no measurement; a count of reports cannot, because its denominator is unknown. Only one of the three shapes supports a reserve, and none of the three figures in circulation is of that shape.

The honest position follows, and it is the position this volume takes. No measured base rate for the failure of artificial-intelligence retrofits into incumbent systems of record exists. The search covered national audit offices in the United Kingdom and Australia, United States inspectors general and state audit offices, data-protection authorities, operator engineering write-ups and general web search. What exists instead is a market-level distribution of outcomes from surveys of mixed quality, a set of forecasts whose expiries are not scored, and an adjudicated record of records-system failures that mostly contain no model at all. An engineer who needs a number for a contingency is therefore constructing one from the engagement's own inherited constraints, and must say so.

### Questions

1. **(judgement drill)** A client's finance lead will approve a 10 per cent contingency on an integration if it is justified by published evidence, and asks whether the Gartner cancellation forecast justifies 40 per cent. State what the forecast will support, what number you propose instead, and how you derive it from the engagement rather than the literature.
2. **(case extension)** Take the incident count and change one variable: the database now ingests regulator decisions and audit findings as well as media reports. State what the series then measures, what the year-on-year change then means, and what it still cannot establish.
3. **(evidence drill)** Write the "agent washing" vendor estimate in its supportable form, and state what further information would move it off Grade D.

## 2.3 Correlational survey evidence, read correctly

```yaml
id: SIE601-02-03
title: Correlational survey evidence, read correctly
reading_minutes: 8
with_questions: 14
prerequisites: [SIE601-02-01]
cases: [CASE-mckinsey-2025 (P1), CASE-dora-2025 (P1), CASE-sp-vote-ai (M1)]
artefact: ART-601-02-A
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

Two large structured surveys carry most of the positive evidence for this discipline's central assertion — that value depends on integration, workflow redesign and control rather than on model capability. Both are correlational, both are Grade B, and both are routinely overstated by one step. The step is identifiable and the correction is mechanical.

McKinsey's *The state of AI in 2025*, published 5 November 2025 with 1,993 respondents across 105 countries, identifies as high performers the roughly 6 per cent of organisations attributing 5 per cent or more of earnings impact to artificial-intelligence use, and reports that group as nearly three times as likely to have fundamentally redesigned individual workflows. Among the factors most distinguishing that group is having defined processes for how and when model outputs require human validation [B, 2025-11, cross-sector, n=1,993, correlational]. The specific percentage pairs that circulate alongside this finding — 55 against 20 for workflow redesign, 65 against 23 for defined validation — were not located in the publisher's own text by this programme's searches, which covered the report pages, the publisher's summary material and secondary aggregations; they are carried as secondary and nothing is built on them [C, secondary].

The category is the thing to watch. "High performer" is defined partly by the outcome being explained: the group is constituted by its reported earnings impact, and the finding then describes what that group does. The sentence "redesigning workflows produces earnings impact" is therefore not available from this survey, and neither is any effect size. What is available is a direction, and the direction is the evidential basis for the design preference this programme teaches: a defined human-validation process is a property of organisations that report value from artificial intelligence. Direction may be asserted. Causation may not be implied, and magnitude may not be quoted.

The 2025 DORA research, a structured survey of approximately 5,000 technology professionals published in September 2025, reports adoption at 90 per cent and the finding this volume relies on: artificial intelligence amplifies the characteristics of the system it lands in, magnifying the strengths of high-performing organisations and the dysfunctions of struggling ones, with teams in loosely coupled architectures and fast feedback loops gaining while those in tightly coupled systems with slow processes gain little [B, 2025-09, global, n≈5,000]. On delivery outcomes the 2025 report records throughput improved year-on-year, with instability as the counterweight rather than as a joint decline [B, 2025-09].

Two corrections attach to the way that research is usually cited. The sentence that artificial intelligence makes it easier to build the wrong thing faster belongs to earlier DORA material and was not confirmed in the 2025 report; it is a serviceable aphorism and it is not this finding. The frequently quoted figure that about 30 per cent of respondents report little or no trust in artificial-intelligence-generated code appears only in third-party reviews of the report and is carried as secondary or not at all [C, secondary]. The amplifier finding survives both corrections intact, and it is the one with consequences for engagement selection (SIE 601, unit 9).

Dates are the third routine error, and the abandonment survey demonstrates it. Its figures were fielded between 21 October and 25 November 2024, published in 2025, and circulated through 2025 and 2026 as a description of the current state [C, work 2024-10/11, n=1,006]. The date the work happened governs. An engagement in late 2026 citing it is citing the position of late 2024, during which the entire agentic tooling layer the engagement is being asked about changed. The register row carries three dates for this reason, and the middle one is the one that counts.

What this body of evidence licenses in a scope document is narrow and genuinely useful. On LEDGERWORKS, a proposal to draft closing journal entries from narrative descriptions can be scoped with two sentences the survey evidence supports: that the engagement will define, before build, the conditions under which a drafted entry requires human validation before posting; and that the engagement's delivery arrangements — feedback latency, coupling to the period-close routine — are treated as determinants of outcome rather than as background. A third sentence, projecting a percentage improvement in close duration, is supported by nothing in either survey and is deleted. The distinction between those two uses is the whole of the practical difference between reading correlational evidence correctly and reading it as a forecast of one's own performance.

### Questions

1. **(evidence drill)** The pair "65 per cent against 23 per cent" appears on a client slide, attributed to the 2025 McKinsey survey. Attempt to trace it to the publisher's own text, record what you find, and write the sentence in the strongest form the publisher's own material supports.
2. **(discussion)** Whether a consistent correlational direction across two independent large surveys is a sufficient basis for a mandatory design standard, given that neither can establish an effect size. The field is genuinely divided, and the division is about what a standard is for.
3. **(applied)** On LEDGERWORKS, write the evidence annex entry for the journal-drafting proposal: the two claims the survey evidence supports, each with grade, date and setting, and the one claim you removed, with the reason.

## 2.4 The adjudicated record

```yaml
id: SIE601-02-04
title: The adjudicated record
reading_minutes: 9
with_questions: 14
prerequisites: [SIE601-02-01]
cases: [CASE-ssa-oig-sanctions (F1), CASE-va-unknown-queue (F1), CASE-robodebt (F1), CASE-dutch-toeslagen-ap (F1), CASE-birmingham-oracle (F1)]
artefact: ART-601-02-B
outcome: LO1
durability: durable
review_by: 2030-06
```

The strongest failure evidence available to this discipline is produced by bodies with powers of compulsion: audit offices, inspectors general, data-protection authorities, royal commissions and statutory inquiries. Three properties distinguish their output from everything in the preceding sections. They obtain records the operator would not publish. They state a method and a period, so the reader can see what was sampled. And a named respondent answers, which means the finding has survived contradiction by the party it describes.

The shape of such a finding is worth reading closely once. In a report whose memorandum is dated 29 June 2026, the United States Social Security Administration's Office of Inspector General examined administrative sanctions cases referred between June 2017 and May 2022 and found, in the sample it reviewed, that agency employees and systems made errors on 75 per cent of administrative sanctions; the causes it gives include complex manual processes, inconsistent documentation practices and limitations in the systems used to process sanctions and overpayment recoveries, and it made seven recommendations, which the agency accepted [B, work 2017-06–2022-05, report 2026-06, US federal benefits administration, audit report read through a search-index rendering]. Two readings follow, and only one of them is in the headlines. The figure is a sampled error rate in one defined process over one defined period, not an agency-wide rate. And the finding attributes error jointly to people and to systems at their seams, which the compressed form — "the system was wrong 75 per cent of the time" — silently converts into a claim about software.

Counts and dates are what make this evidence usable. The United States Department of Veterans Affairs' inspector general found that clinical orders in a new electronic health record were routed to an undetectable location, identified 149 events of patient harm, recorded that the first related trouble ticket was raised four days after the October 2020 go-live, found more than 200 orders still in the queue in May 2022, and found no evidence that the vendor had given the department actionable information about the queue before go-live [A, work 2020–2022, report 2022-07, US federal health system]. Each of those is a testable property of a design: detectability, time-to-first-signal, backlog persistence, pre-go-live disclosure. The failure catalogue in ART-601-02-B is built from exactly this material, because an adjudicated finding converts into a test and a vendor narrative does not.

The most transferable findings are about the relation between a record's grain and a decision taken on it. Australia's income-compliance scheme averaged annual tax-office income totals across fortnights to assert a fortnightly income; the Royal Commission found the practice inconsistent with social security legislation, recorded that legal advice to that effect had been given in November 2014 and disregarded, and the scheme ended in 2020 after approximately 470,000 wrongful debts [A, work 2015–2020, report 2023-07, Australian Commonwealth]. No model was involved. The mechanism — a derived fact asserted at a grain no store supported, then treated as authoritative against the person it described — is the mechanism this discipline exists to control, and it is the reason non-artificial-intelligence audit findings are not a second-best substitute here but the primary evidence.

Regulators supply the second mechanism: an attribute that may not lawfully bear on a determination being used to select who is examined. The Dutch data-protection authority fined the Netherlands tax administration €2.75 million in a decision of December 2021, finding that it had for years processed childcare-allowance applicants' dual nationality in a manner the regulator described as "unlawful, discriminatory, and therefore improper", nationality having functioned as a risk indicator in selection; a separate fine of €3.7 million followed in April 2022 concerning a fraud-suspect list covering a wider population [B, decisions 2021-12 and 2022-04, Netherlands, regulator statements as reproduced in secondary reporting]. The two decisions, two amounts and two populations are frequently blended into one sentence in secondary accounts, and a myth audit on this case is largely an exercise in separating them.

Three limits apply to the whole category and must be taught with it. Lag: between the work and the finding, these five cases run from two to eight years, so the adjudicated record describes the systems of the recent past. Selection: audit attention follows harm, political salience and jurisdiction, so the record is a sample of scandals rather than of systems, and nothing in it supports a rate. Composition: almost none of it concerns a system containing a probabilistic component, which is a limit on what it can prove and not on what it can teach. The condition it documents best has no model in it at all — Birmingham City Council's general ledger, reported by external auditors as untestable in parts following its 2022 Oracle Fusion go-live, with disclaimer opinions expected across several financial years [B, work 2022–2026, English local authority, auditors' reports]. A store that retains its authority and loses its guarantee is the environment into which most retrofits are proposed.

### Questions

1. **(applied)** On CARELINE, complete three rows of ART-601-02-B from the adjudicated findings in this section, giving for each the detection signal you would instrument and the query that would evidence it in the FHIR façade or the underlying schema.
2. **(judgement drill)** A client asks for the base rate of failure for the class of system they are about to commission, and will treat refusal to give a number as evasion. State what you provide, what you decline, and the single document you produce instead.
3. **(evidence drill)** The sentence "an audit found the system made errors in three-quarters of cases" is offered in support of a control. Restate it from the source, with sample, period and attribution of cause intact, then state whether it still supports the control.

## 2.5 What the audited record says the barrier is

```yaml
id: SIE601-02-05
title: What the audited record says the barrier is
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-02-04]
cases: [CASE-nao-ai-government (M1), CASE-pac-legacy-2025 (F1), CASE-nyosc-ai-governance (F1), CASE-suny-ai-governance (F1)]
artefact: ART-601-02-B
outcome: LO1
durability: perishable-24m
review_by: 2029-06
```

The assertion that enterprise artificial-intelligence value depends on integration, data and control rather than on model capability is usually supported from consultancy surveys. It does not need to be. The same assertion is available at Grade A from bodies that audited the question, and the audited version is both narrower and more useful, because it names the specific constraints and counts them.

The United Kingdom's National Audit Office published *Use of artificial intelligence in government* on 15 March 2024, catalogued as HC 612. Its survey of government bodies found that artificial intelligence was not yet widely used but that 70 per cent of respondents were piloting or planning use cases, and it identified legacy systems and data access and sharing as fundamental barriers that would otherwise limit the extent to which the potential of the technology could be exploited; limited access to good-quality data was reported as a barrier to implementation [A/B, work 2023–2024, report 2024-03, UK central government, search-index rendering of the report summary]. The finding is not that models underperform. It is that the estate into which models are being placed cannot supply them with records.

The parliamentary follow-up put numbers on the estate. The Public Accounts Committee reported in March 2025 that an estimated 28 per cent of central government information-technology systems were, in 2024, out of date in the sense of being impossible to update, that government data was too often of poor quality and locked inside those systems, and that 21 of the 72 highest-risk legacy systems had not been awarded the remediation funding promised in the 2022–25 digital and data roadmap, with the committee not identifying which [A, work 2024–2025, report 2025-03, UK central government, search-index rendering of the committee report]. Two of those three findings are structural facts about inheritance (SIE 601, unit 1). The third — funding promised and not awarded for named high-risk systems — is the kind of fact that determines whether a retrofit has a floor to stand on, and it is available only from a body with the power to ask.

Governance audits establish a different absence, and the distinction matters when they are cited. New York's state comptroller reported in April 2025 that the state lacked an effective governance framework for artificial intelligence, that central guidance was inadequate, that agencies were left free to determine what constituted responsible use, and that no inventory of systems in use existed, across four agencies with the state technology office as policy owner [A, work 2023–2025, US state government, report 2023-S-50, 2025-04]. An audit of the state university system released in September 2026 found no effective governance framework, no standard definition of artificial intelligence, and no documented policies and procedures for development and use [A, work 2024–2026, US state university system, report 2024-S-33, 2026-09]. Neither audit found harm. Both found that nobody was in a position to know whether harm had occurred, which is a different and, for intake purposes, more actionable finding: there is no counterparty able to accept a boundary decision.

Three cautions govern the use of this material. First, an audit finding of absent governance is not evidence that projects fail; it is evidence about the conditions under which they are undertaken, and the two are run together constantly in secondary writing. Second, the percentage of systems described as legacy is an estimate produced within government and reported by the committee, not a measurement by the committee, and the wording of the estimate — impossible to update — is doing substantial work that looser restatements such as "out of date" discard. Third, this material has a short shelf life: remediation funding, inventories and frameworks are the things most likely to have changed by the time a cohort reads this, and the section carries a two-year review date for that reason.

Taken together with the survey evidence, the audited record supports a sharper version of the claim this course opens with. The barrier that bodies with compelled access actually identify is not that models are insufficiently capable, and not that organisations lack enthusiasm — 70 per cent of surveyed bodies were piloting or planning. It is that the records are held in systems that cannot be changed and cannot supply good data, and that no one holds the authority to decide what a model may do to those records. Both halves of that sentence are engineering problems, and they are the two halves of this discipline: the determinism boundary and the authority placement on one side (SIE 611, unit 1), and the archaeology of inherited constraint on the other.

### Questions

1. **(applied)** On MERIDIAN, write the three-row evidence annex that would support the claim "the barrier here is the record, not the model" for a school trust, using the audited material in this section plus one property of MERIDIAN's schema for each row.
2. **(evidence drill)** The sentence "a third of government IT is obsolete" is offered in a proposal. Trace it to the committee report, state what the report's own wording was, what body produced the estimate, and what the difference changes.
3. **(judgement drill)** An engagement is offered by an organisation whose published audit position resembles the state university finding, with a sponsor who has budget but no authority over the records. The audited evidence says nothing about whether the project will fail. State what you conclude from it, and what you would need in writing before pricing.

## 2.6 Provenance, and what the record does not hold

```yaml
id: SIE601-02-06
title: Provenance, and what the record does not hold
reading_minutes: 9
with_questions: 14
prerequisites: [SIE601-02-01, SIE601-02-04]
cases: [CASE-midas-michigan (F2), CASE-michigan-snap-ai (P2), CASE-lidl-elwis (F3), CASE-fde-postings (P4), CASE-horizon-vol1 (F1), CASE-deloitte-dewr (F1)]
artefact: ART-601-02-C
outcome: LO3
durability: durable
review_by: 2029-06
```

Tracing a figure to the body that produced it is the highest-yield single check, because the commonest defect is not invention but migration: a real number produced by one body over one population drifts into attribution to a more authoritative body over a larger one.

Michigan's unemployment system is the worked case: its automated system flagged 53,633 cases as fraud between late 2013 and mid-2015. A state review reported in December 2016 found that in the cases it examined where determination had been automatic, the system's fraud findings were wrong 93 per cent of the time, and the agency ceased auto-adjudicating potential fraud in August 2015 [C, work 2013–2016, US state benefits agency, agency review reported in regional and trade press]. A later agency review of 22,427 cases flagged and referred to a human investigator reported 44 per cent overturned in the agency's own 2017 statement, while a separate account of a review in that period gives 6,872 determinations overturned at a 47.5 per cent reversal rate [C, 2017, agency statement and contemporaneous reporting]. A March 2026 account attributes the 93 per cent to the state Auditor General and gives its denominator as 22,000 cases [C, 2026-03, single trade publication]. Both attributions are wrong: the 93 per cent came from the agency's own review of the automatically adjudicated subset, and the Auditor General's separate reporting on the system concerned penalty calculation. Three errors in one repeated sentence — producing body, denominator, reviewer independence — each detectable in under an hour.

The case is old enough to need a current instance alongside it, and has one: reporting in March 2026 records Michigan using artificial intelligence in processing food-assistance applications, with concerns raised by reference to the earlier automation [C, 2026-03, US state benefits agency, single trade publication]. The pattern is live, which is why the 2013–2016 material is carried rather than retired.

Attestation counting is the second discipline, and it is arithmetic rather than judgement. The widely repeated figure that Lidl's halted merchandise-management programme cost €500 million traces to trade reporting citing industry observers, and was confirmed by neither party; dozens of citations downstream of one origin are one attestation, not dozens, and the figure is carried as unconfirmed, while the halt itself, independently attested, is carried as fact [C, work 2011–2018, German grocery retail]. A single-origin chain defeats the three-attestation rule, and establishing it has a right answer.

Where sources disagree irreconcilably, the disagreement is the finding. Published counts of forward-deployed-engineer postings run from 643 in April 2025 to 5,330 in April 2026 on one job board, while a labour-analytics source reports growth above 1,000 per cent for January to August 2026, and median advertised pay is given variously as above $188,000, as $173,816 from an analysis of roughly 1,000 postings, and as $109,561 on a broader listings average [D, 2025–2026, hiring statistics, methods partly undisclosed, some sources recruiting or vendor content]. These cannot all be measuring one object, and no reconciliation was located. The teachable act is to display the spread and assert no figure, which is what the role unit does with it (SIE 601, unit 4).

Provenance applies to the engineer's own output. Deloitte agreed a partial refund to an Australian Commonwealth department after a report costing approximately AU$440,000 was found to contain fabricated references and an invented quotation attributed to a Federal Court judgment; the revised version removed more than a dozen false references and disclosed the use of a generative model [B, 2025, Australian Commonwealth department]. The defect was found by a reader performing the trace this section teaches.

Two absences close the chapter. The first concerns the Post Office Horizon inquiry, the case most often reached for. The only final-report volume published addresses human impact and redress; the Inquiry has stated that the remaining volumes will be published together, that they are substantially larger and more complex than anticipated, and that the process of warning those criticised is under way. No volume addressing the system's mechanics had been published when this chapter was written; the search covered the Inquiry's publications listing, its progress update and the government response of October 2025, each through search-index renderings [A for the published volume, 2025-07; status checked 2026-12]. Any sentence attributing a finding about discrepancy generation or remote access to the Inquiry is unsupported. What the published record carries is the institutional finding, which is the one this programme uses: an organisation prosecuted people on data its senior figures should have known was capable of error, while maintaining that the data was always accurate.

The second absence is the shape of the field's evidence base. No engagement-level post-incident account of an artificial-intelligence retrofit into a named incumbent enterprise resource planning, student information or clinical system was located, and no published measured deployment of propose-then-commit with a deterministic validator in a production system of that kind; these engagements sit under commercial confidentiality. Two things would close the gap: an operator publishing a post-incident account with dates, counts and the component's authority level, in the form the inspectors general use; or an audit body applying to an assisted determination process the powers it already applies to a payments process. Until then the honest substitute is the catalogue of mechanisms in ART-601-02-B.

### Questions

1. **(applied)** On MERIDIAN, run the trace sheet in ART-601-02-A over the claim "automated fraud detection in benefits systems has a 93 per cent error rate", then write the two-sentence version you would put in a safeguarding-risk paper for a school trust considering automated attendance-anomaly flagging.
2. **(evidence drill)** Establish the attestation chain for the €500 million figure: list each citation you find, mark which derive from a common origin, and assign the tier the chain supports.
3. **(judgement drill)** A bid team asks for one failure statistic for the executive summary, and says a range or a refusal will lose the bid. State what you supply, what you insist appears alongside it, and what you do if the sentence is published without that.
4. **(discussion)** Whether the absence of published engagement-level accounts in this field is best explained by commercial confidentiality or by the absence of the engagements themselves. The two explanations imply different curricula, and the evidence does not currently separate them.

## Artefacts

### ART-601-02-A — Claim trace sheet and grading rubric

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who signs the document the claim appears in; in teaching, the module leader who marks the myth audit.
**Feeds:** the myth audit report (SIE 601, unit 3); the evidence annex of the scope document (SIE 601, unit 8); ART-601-02-C.
**Usable as-is.**

One row per claim. A claim with any of columns 2, 3, 4 or 6 empty is not quotable at any grade.

| # | Column | What it records |
|---|---|---|
| 1 | Claim as stated | The sentence as the engineer met it, verbatim |
| 2 | Unit counted | What the numerator counts: organisations, projects, incidents, postings |
| 3 | Population | What the denominator is, and whether it contains systems comparable to the engagement's |
| 4 | Producing body | Who made the measurement, as distinct from who published or repeated it |
| 5 | Document and date of publication | Title, identifier, date |
| 6 | Date the work happened | Field dates, audit period, or forecast issue date |
| 7 | Method stated | Yes / partly / no; where the derivation is not published, say so |
| 8 | Sample and selection | n, and how units entered the sample |
| 9 | Conflict | Commercial interest of author or publisher in the finding |
| 10 | Expiry | For forecasts: the date the claim becomes scoreable, and whether it has been scored |
| 11 | Independent attestations | Each named and dated; mark those deriving from a common origin |
| 12 | Grade | A–D per the protocol, with `conflicted` where column 9 is non-empty |
| 13 | Supportable restatement | The sentence the evidence will carry |
| 14 | Decision it supports / does not support | One clause each |

**Blank form** — one block per claim, transcribed into the engagement's evidence annex:

```
1  Claim as stated (verbatim):
2  Unit counted:
3  Population:
4  Producing body:
5  Document, identifier, date of publication:
6  Date the work happened:
7  Method stated (yes / partly / no):
8  Sample and selection (n, how units entered):
9  Conflict (and whether the publisher sells a remedy):
10 Expiry (forecasts only) / scored? :
11 Independent attestations (named, dated; common origins marked):
12 Grade (+ conflicted):
13 Supportable restatement:
14 Decision it supports / decision it does not:
```

**Marking bands** (for the myth audit, and for the engineer's own review):

| Band | Condition |
|---|---|
| 4 — defensible | Columns 1–13 complete; the restatement is weaker than the original and the weakening is justified by a named defect in method, sample, date or attestation |
| 3 — sound | Complete, grade correct, but restatement reproduces the original's unit or population error |
| 2 — partial | Producing body traced, method not examined, or publication date used where the work date governs |
| 1 — repeated | Claim attributed to its most authoritative repeater rather than its producing body |
| 0 — inflated | A Grade C or D claim restated as fact, or a forecast restated as a measurement |

**Worked example — MERIDIAN, pastoral-report proposal**

| Claim | Unit | Population | Producing body | Work date | Method | Grade | Restatement | Supports / does not |
|---|---|---|---|---|---|---|---|---|
| "95% of AI pilots fail" | Organisations reporting zero return | Cross-sector enterprises; no school information system in it | MIT NANDA initiative, not MIT centrally | 2025, published 2025-07 | Partly; derivation of 95% not published; secondary accounts of sample conflict | C directional, D as a rate, conflicted | "One 2025 non-peer-reviewed report, presenting its findings as directional, puts the share of organisations obtaining no measurable return from custom generative-AI solutions near 95%" | Supports measuring return rather than assuming it; does not support buy-versus-build, and does not bear on MERIDIAN |
| "Buying succeeds about twice as often as building" | Initiatives | Same report, same population | MIT NANDA initiative | 2025 | Derivation not published | D | "The same report reports a buy-versus-build difference; its derivation is not published" | Supports nothing; grading material |
| "42% of AI projects are abandoned" | Stated as projects; the source's 42% counts organisations | 1,006 respondents, North America and Europe | S&P Global Market Intelligence | Fielded 2024-10-21 to 2024-11-25 | Instrument and field dates disclosed; read through a search-index rendering | C | "In a survey fielded in late 2024, the share of organisations abandoning most of their AI initiatives before production was reported at 42%, up from 17%; separately the average organisation scrapped 46% of proofs of concept" | Supports an intake caution about proof-of-concept discipline; does not give a project failure rate |

**When not to use this.** Not for claims internal to the engagement that can be checked directly against the system — where a query will settle it, run the query. Not as a substitute for the grading protocol itself (SIE 601, unit 3); the sheet is the instrument, the protocol is the authority. Not on legal or standards text, which is cited rather than graded.

### ART-601-02-B — Failure-mode catalogue from the adjudicated record

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** engagement lead, with the client's safety or control owner for the sector — clinical safety officer, finance director, safeguarding lead.
**Feeds:** the pre-mortem (SIE 601, unit 8); the intake refusal checklist (SIE 601, unit 1); the boundary placement table (SIE 611, unit 1).
**Usable as-is.**

Every row is sourced to an adjudicated or audited finding, and every row carries what the finding does *not* establish. New rows are admitted only on F1 or F2 evidence.

| Mode | Adjudicated source | What the finding establishes | What it does not establish | Detection signal | Test on the sandbox |
|---|---|---|---|---|---|
| Derived fact asserted at a grain no store supports | Royal Commission into the Robodebt Scheme, 2023-07 (work 2015–2020) | That averaging an annual total to assert a shorter-period fact was inconsistent with the governing legislation, at scale | Any rate; any claim about model-assisted derivation | Any output whose grain is finer than the source table's grain | |
| Routing to a destination no operator can see | VA Office of Inspector General 22-01137-204, 2022-07 | 149 harm events; first signal four days post go-live; backlog persisting 19 months; no actionable pre-go-live vendor notice | Frequency across other deployments of the same product | Queue depth with no owner; absence of a zero-item assertion | |
| Selection attribute that may not lawfully bear on the determination | Dutch data-protection authority, decisions 2021-12 and 2022-04 | That nationality operated as a risk indicator, held unlawful and discriminatory; two fines, two populations | That similar selection is prevalent elsewhere | Any feature correlated with a protected attribute in a selection path | |
| Automated determination with no verified human check | Michigan state agency review reported 2016-12; auto-adjudication ceased 2015-08 | That the automatically adjudicated subset was wrong in 93% of reviewed cases, on the agency's own review | An audit-office finding; a rate over all flagged cases | Determinations with no recorded reviewer identity | |
| Error concentrated at the manual-system seam | SSA Office of Inspector General 042303, memo 2026-06-29 (work 2017–2022) | Errors on 75% of sampled administrative sanctions, attributed jointly to employees and system limitations | That the software erred in 75% of cases; an agency-wide rate | Processes whose controls assume documentation that is optional | |
| Store retains authority, loses its guarantee | External audit reporting on Birmingham City Council, 2023–2025 (work from 2022) | Parts of the ledger reported untestable; disclaimer opinions expected over several years | That the package or the model was the cause | Reconciliations that cannot be completed; manual balance adjustment | |

**Blank form** — a new row is admitted only on F1 or F2 evidence:

| Mode | Adjudicated source | What the finding establishes | What it does not establish | Detection signal | Test on the sandbox |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

**Worked example — CARELINE, narrative summarisation of recent observations**

| Mode | Detection signal instrumented | Test |
|---|---|---|
| Grain | Summary asserts a trend over a period containing pre-2020 `Observation` rows with inconsistent units | Reject any summary whose source set spans the 2020 unit change unless units are normalised in a logged step |
| Invisible destination | Note drafted but never surfaced to a clinician queue | Daily assertion that drafted-unaccepted count equals zero for notes older than 24 hours |
| Unlawful selection | Patients selected for summarisation by a feature correlated with a protected attribute | Enumerate the selection predicate and record it in `Provenance` for every generated note |
| No verified check | Note accepted with no `AuditEvent` naming an acceptor | Refuse write where acceptor identity is absent; the façade does not constrain this, so the check is deterministic and outside the façade |
| Manual-system seam | Cancellations recorded by deletion before 2018, so historical utilisation cannot be derived | Any summary referencing pre-2018 attendance or utilisation is blocked, not caveated |
| Authority without guarantee | Façade exposes fields the schema does not constrain | Enumerate those fields; mark each unusable as a summary source until constrained |

**When not to use this.** Not as a risk register — it carries mechanisms, not likelihoods, and attaching probabilities to these rows would manufacture the base rate the chapter says does not exist. Not as a compliance checklist for a regulator. Not without the middle two columns: a catalogue that records what a finding establishes and omits what it does not will be read as a rate within one reporting cycle.

### ART-601-02-C — Headline-claim interrogation script

**Kind:** interview or discovery guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** engagement lead; usable by any engineer in a sponsor meeting.
**Feeds:** ART-601-02-A (the answers populate the trace sheet); the stakeholder and value map (SIE 601, unit 7).
**Requires adaptation:** the wording assumes a sponsor who introduced the figure in good faith. Where the figure came from a competing bidder, questions 6 and 8 are put in writing instead.

Put to whoever introduces a statistic into a decision. The purpose is not to win the exchange; it is to establish which decision the figure can carry.

| # | Question | What the answer discriminates |
|---|---|---|
| 1 | "Where did you first see that figure?" | Repeater versus producing body |
| 2 | "What does it count — organisations, projects, or something else?" | Whether the unit is known to the person relying on it |
| 3 | "Out of what population?" | Whether the denominator contains anything resembling this organisation |
| 4 | "When was the underlying work done, as against when it was published?" | Staleness; the work date governs |
| 5 | "Is it a measurement or a prediction?" | Whether it can set a contingency at all |
| 6 | "If it is a prediction, when does it come due, and has anyone scored it?" | Unfalsifiable claims |
| 7 | "Who paid for the research, and do they sell a remedy?" | Conflict, which is recorded regardless of venue |
| 8 | "What decision are we taking on the strength of it, and what would we do if it were half the size?" | Whether the figure is load-bearing or decorative |

**Blank form** — one line per question, completed in the meeting:

| Q | Answer as given | Named source | Changes the grade? |
|---|---|---|---|
| 1–8 |  |  |  |

**Worked example — LEDGERWORKS, period-close automation**

A sponsor proposes buying a vendor close-automation module rather than building, citing "95 per cent of AI projects fail" and a vendor-reported saving.

1. Seen in a vendor deck, attributed to MIT. 2. Sponsor believes it counts projects; the source counts organisations reporting no return. 3. Cross-sector enterprises; the sponsor accepts no small-business ERP is identifiable in it. 4. Work 2025, publication 2025-07; current, which nothing else in the deck is. 5. Measurement, of a kind, with an unpublished derivation. 6. Not applicable. 7. The report is non-commercial; its authors build agent frameworks, which is recorded. 8. The decision is buy-versus-build on the close routine. At half the size the sponsor would make the same decision, which establishes that the figure is decorative and that the real argument is the bypassable period close.

Outcome: the figure is struck from the decision paper; the buy-versus-build question is re-grounded on the inherited constraints (SIE 601, unit 1), and the vendor saving is entered on the trace sheet at Grade D pending method.

**When not to use this.** Not where the sponsor's figure is already correctly graded and caveated — running the script then reads as theatre. Not in a first meeting where establishing the authority structure matters more than the arithmetic. Not as a written questionnaire: questions 7 and 8 fail in writing.

## Assessment notes

**2.1 Q2 (applied).** A good answer fills the unit and population columns differently for the two figures and notices that one counts organisations and the other projects. It should conclude that the figures support measuring return rather than assuming it, and nothing about buy-versus-build. Strong answers name MERIDIAN's attendance granularity change as the constraint the figures are being used to avoid discussing.

**2.2 Q1 (judgement drill).** The expected position is that a forecast supports no contingency, and that the number must be derived from the engagement: count of inherited constraints that are undocumented, number of integration surfaces, whether a tested restoration path exists. Credit answers that offer the client a method rather than a figure, and that record the forecast on the trace sheet with its expiry rather than discarding it.

**2.3 Q2 (discussion).** Both positions at strength: that a design standard exists to make the defensible choice the default, so consistent direction across independent samples is sufficient; and that a standard imposes cost on every engagement, so imposing it on correlational evidence whose categories are outcome-defined substitutes fashion for measurement. Credit answers that state what evidence would settle it, and that notice both surveys would survive the standard being wrong.

**2.3 Q3 (applied).** The two admissible sentences concern the defined validation condition and the treatment of delivery arrangements as determinants. The deleted sentence is any projected percentage improvement. Look for correct annotation, including `correlational` and the work date, and for the student noticing that LEDGERWORKS' bypassable period close makes the validation condition harder to site than the survey language suggests.

**2.4 Q1 (applied).** Rows must distinguish what the source finding establishes from what it does not; the commonest failure is a detection signal that assumes a rate. Strong answers place the acceptor-identity check outside the FHIR façade, on the grounds that the façade exposes fields the schema does not constrain.

**2.4 Q2 (judgement drill).** The answer should refuse the base rate, state plainly that none exists for this class of system and why, and substitute a document: the failure-mode catalogue with the engagement's own detection signals and tests. An answer that produces a number by combining the survey figures has done the thing this chapter exists to prevent.

**2.5 Q1 (applied).** Each row needs an audited source, a grade and a MERIDIAN property — for example the two legacy identifier schemes against the audited finding on data quality. Credit answers that distinguish the audited finding of absent governance from any claim about failure rates.

**2.5 Q3 (judgement drill).** Look for the student concluding that the audited evidence bears on intake conditions rather than on likely project outcome, and requiring a named records owner and a verifiable failure definition in writing before pricing. Sponsor budget without records authority should be treated as the refusal condition it is (SIE 601, unit 1).

**2.6 Q1 (applied).** The trace must reach the producing body — a state agency review, not an audit office — and must correct the denominator to the automatically adjudicated subset. The two-sentence version should state the limit of transfer: a benefits fraud determination and an attendance anomaly flag differ in consequence and in the record they write to.

**2.6 Q3 (judgement drill).** A good answer supplies a graded, restated figure with its unit and population, insists on the restatement appearing in the same sentence rather than a footnote, and states what it does if the caveat is dropped — which, for a document carrying the engineer's name, is a written objection on the file. Credit answers that distinguish the bid team's interest from the client's.

**2.6 Q4 (discussion).** Both explanations must be stated with their consequences: confidentiality implies the practice exists and the curriculum should teach it from adjacent evidence, while absence implies the curriculum is teaching an anticipated discipline and should say so. Credit answers that identify the observation that would distinguish them, for instance an audit body examining such a system and finding one.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-nanda-95 | M1 | C as a directional account; D as a prevalence rate; conflicted | ~95% of organisations reported as obtaining zero return from generative AI; the report's own front matter presents findings as directional, records that sample sizes vary by category and that success definitions differ between organisations; the figure attaches to custom enterprise solutions; the derivation of 95% is not published; secondary accounts of the method conflict (150 leader interviews / 350-employee survey / 300 public deployments, against 52 structured interviews / 153 survey responses / 300+ disclosed initiatives); a buy-versus-build comparison from the same report has no published derivation; authors build and commercialise agent frameworks | Cross-sector, global | 2025 | 2025-07 | MIT NANDA, *The GenAI Divide: State of AI in Business 2025*. The report PDF could not be opened (mirror host blocked): **search-index rendering of the primary document**, plus trade and critical coverage 2025-08 onward | — |
| CASE-gartner-agentic-2027 | M2 | C for the forecast; D for the vendor census | Forecast that over 40% of agentic AI projects will be cancelled by end-2027 on escalating costs, unclear business value or inadequate risk controls; investment context from a January 2025 poll of 3,412 webinar attendees; estimate that only ~130 of thousands of vendors claiming agentic capability are genuine ("agent washing"), method not published; separate expectation of ≥15% of day-to-day work decisions taken autonomously by 2028, from 0% in 2024 | Analyst forecast, global | poll 2025-01; forecast issued 2025 | 2025-06-25 | Gartner newsroom press release: **search-index rendering of the primary press release**; corroborating trade reporting 2025-06/07 | — |
| CASE-gartner-poc-2025 | M2 | C | Forecast that at least 30% of generative AI projects would be abandoned after proof of concept by end-2025, on poor data quality, inadequate risk controls, escalating costs or unclear business value; project cost put at $5m–$20m; underlying survey of business leaders fielded 2023-09 to 2023-11. The horizon has now passed and no published retrospective scoring the forecast was located | Analyst forecast, global | survey 2023-09/11 | 2024-07-29 | Gartner newsroom press release: **search-index rendering of the primary press release**; trade coverage 2024-08 | — |
| CASE-sp-vote-ai | M1 | C (instrument and field dates disclosed; would support B on a direct reading) | Share of organisations abandoning most of their AI initiatives before production reported up from 17% to 42%; average organisation scrapped 46% of proof-of-concept projects. The two figures have different units — organisations and projects — and are routinely interchanged in coverage | Cross-sector, North America and Europe, n=1,006 | fielded 2024-10-21 to 2024-11-25 | 2025-10 | S&P Global Market Intelligence, *Voice of the Enterprise: AI & Machine Learning, Use Cases*: **search-index rendering of the publisher's research note**; CIO Dive and other trade coverage 2025 | — |
| CASE-aiindex-incidents | M1 | B as a count of database entries; D as an incidence rate | 233 AI-related incidents reported for 2024, a 56.4% rise on 2023; 362 reported for 2025 in the following edition. The underlying database is compiled from public media reports, consolidating multiple reports of one event into one entry; commentary records that only a subset of real events is covered by journalists and not all of those are submitted | Global, cross-sector | reporting years 2024 and 2025 | 2025 and 2026 editions | Stanford HAI AI Index, responsible-AI chapters: **search-index rendering** (hai.stanford.edu blocked); AI Incident Database method as described in secondary commentary [C] | — |
| CASE-ssa-oig-sanctions | F1 | B (A as an audit-office report; graded down because the primary was not opened) | Sampled review of administrative sanctions cases referred 2017-06 to 2022-05 found that agency employees and systems made errors on 75% of the sanctions reviewed; causes given as complex manual processes, inconsistent documentation practices and limitations in the systems used to process sanctions and overpayment recoveries; seven recommendations, all accepted by the agency. Sample size not located | US Social Security Administration, federal benefits administration | 2017-06 – 2022-05 | memo 2026-06-29; release 2026-07-02 | SSA Office of Inspector General, report 042303, *Administrative Sanctions and Benefit Withholding*: **search-index rendering of the primary report and of the OIG news release** (oig.ssa.gov blocked) | — |
| CASE-dutch-toeslagen-ap | F1 | B (regulator decisions read through secondary reporting) | Tax administration fined €2.75m (decision 2021-12) for having for years processed childcare-allowance applicants' dual nationality in a manner the regulator described as "unlawful, discriminatory, and therefore improper", nationality having functioned as a risk indicator in selection; a second fine of €3.7m followed (2022-04) over a fraud-suspect list covering a wider population. Secondary accounts blend the two decisions, amounts and populations | Netherlands tax and customs administration | processing to 2019; decisions 2021–2022 | 2021-12 and 2022-04 | Autoriteit Persoonsgegevens decisions as reported by IAPP, Pinsent Masons, DutchNews, NOS and netzpolitik: **search-index renderings**; the regulator's own decision pages were not opened | — |
| CASE-midas-michigan | F2 | C | Automated system flagged 53,633 cases as fraud between late 2013 and mid-2015; a state agency review reported 2016-12 found determinations wrong in 93% of the reviewed cases that had been adjudicated automatically; the agency ceased auto-adjudicating potential fraud in 2015-08; a later review of 22,427 cases flagged and referred to a human investigator reported 44% overturned in the agency's 2017 statement, while a separate account of that period gives 6,872 determinations overturned at a 47.5% reversal rate. A 2026-03 trade account attributes the 93% to the state Auditor General over a 22,000-case denominator; the Auditor General's own reporting on the system concerned penalty calculation | Michigan Unemployment Insurance Agency, US state benefits | 2013–2017 | 2016-12 to 2026-03 | Michigan Public 2016-12-16; GovTech; Michigan UIA statement 2017-05-03; Route Fifty 2026-03 (the misattributing account) | Three, named and dated, for the 93% and the halt: Michigan Public 2016-12-16 (regional reporting of the state review); Michigan UIA release 2017-05-03 (primary, the agency's own figures); GovTech trade reporting. Route Fifty 2026-03 attests only the current food-assistance use and is not counted toward the 93%, which it misattributes |
| CASE-michigan-snap-ai | P2 | C | Reporting records the state using artificial intelligence in processing food-assistance applications, with concerns raised by reference to the earlier automated fraud system | Michigan, US state benefits | 2026 | 2026-03 | Single trade publication (Route Fifty): **search-index rendering** | — |
| CASE-nao-ai-government | M1 | A for the audit conclusions; B for the survey component | Survey of government bodies found AI not yet widely used but 70% of respondents piloting or planning use cases; legacy systems and data access and sharing identified as fundamental barriers; limited access to good-quality data reported as a barrier to implementation; adoption strategy not finalised and no implementation plan published at the time | UK central government | 2023–2024 | 2024-03-15 | National Audit Office, *Use of artificial intelligence in government*, catalogued as HC 612: **search-index rendering of the report summary** (nao.org.uk blocked). The HC number is from the catalogue listing, not from a cover page read directly | — |
| CASE-pac-legacy-2025 | F1 | A | Committee reported an estimated 28% of central government IT systems were, in 2024, out of date in the sense of being impossible to update; government data too often of poor quality and held inside those systems; 21 of the 72 highest-risk legacy systems had not been awarded the remediation funding promised in the 2022–25 digital and data roadmap, and the report did not identify which | UK central government | 2024–2025 | 2025-03-26 | House of Commons Public Accounts Committee report on the use of AI in government: **search-index rendering of the committee report** (committees.parliament.uk blocked); corroborating contemporaneous trade reporting 2025-03 | — |
| CASE-horizon-vol1 | F1 | A | Branch accounting data treated as authoritative in prosecutions; inquiry found senior figures maintained the position that data was always accurate; 59 victims considered suicide, 10 attempted. Placement here is the evidence-status aspect: the published volume covers human impact and redress, the remaining volumes are to be published together and were unpublished when this chapter was written, the Inquiry having recorded them as substantially larger and more complex than anticipated and having begun warning those criticised | Post Office, UK retail/postal | 1999–2015 | 2025-07 (volume 1); status checked 2026-12 | Post Office Horizon IT Inquiry, Final Report Volume 1; Inquiry publications listing and progress update; UK government response 2025-10. Reused from the volume ledger; all status checks are **search-index renderings** | — |
| CASE-robodebt | F1 | A | Annual tax-office income totals averaged to assert fortnightly income; practice found inconsistent with legislation; ~470,000 wrongful debts; adverse legal advice from 2014-11 disregarded. Placement here is the grain-of-record mechanism as an adjudicated finding | Services Australia / DSS, Australian Commonwealth | 2015–2020 | 2023-07 | Royal Commission into the Robodebt Scheme, final report; expert report to the Commission. Reused from the volume ledger | — |
| CASE-va-unknown-queue | F1 | A | Clinical orders routed to an undetectable "unknown queue"; 149 patient harm events; first ticket four days after go-live; >200 orders still queued 2022-05; vendor had not given actionable notice pre-go-live. Placement here is the convertibility of an audited finding into testable design properties | US Department of Veterans Affairs, federal health | 2020-10 – 2022-05 | 2022-07 | VA Office of Inspector General, report 22-01137-204. Reused from the volume ledger | — |
| CASE-birmingham-oracle | F1 | B | Oracle Fusion go-live 2022-04-11; bank reconciliation and parts of general ledger reported untestable; disclaimer opinions expected 2025/26–2027/28. Placement here is the condition of a store that retains authority and loses its guarantee, as the environment most retrofits enter | Birmingham City Council, English local government | 2022–2026 | audit reporting 2025-02 | Grant Thornton external audit reports and council audit papers; contemporaneous trade reporting. Reused from the volume ledger (2 prior placements; 3 of a permitted 4) | — |
| CASE-lidl-elwis | F3 | C | eLWIS programme halted 2018-07 and legacy inventory retained. Placement here is attestation counting: the €500m cost figure traces to one origin and is one attestation, carried as unconfirmed, while the halt is independently attested | Lidl, German grocery retail | 2011–2018 | 2018-07/08 | Computerwoche 2018-07; Consultancy.uk 2018-08; RetailDetail 2018-08. Reused from the volume ledger | Halt: Computerwoche 2018-07 (German trade press, primary reporting) + Lidl's confirmation reported in trade press + Consultancy.uk 2018-08. **Cost figure (€500m) traces to a single origin (Lebensmittel Zeitung citing industry observers) and is therefore one attestation** |
| CASE-deloitte-dewr | F1 | B | Report costing ~AU$440,000 contained fabricated references and an invented quotation from a Federal Court judgment; partial refund agreed; revised version removed >12 false references and disclosed generative-model use. Placement here is provenance failure in the engineer's own deliverable | Deloitte / Department of Employment and Workplace Relations, Australian Commonwealth | 2025 | 2025-10 | Departmental statements and the revised report. Reused from the volume ledger | — |
| CASE-nyosc-ai-governance | F1 | A | State lacked an effective AI governance framework; central guidance inadequate; agencies free to define responsible use; no inventory of systems in use. Placement here is the distinction between an audited absence of governance and evidence of failure | New York State, four agencies plus state technology office | 2023–2025 | 2025-04 | Office of the State Comptroller, report 2023-S-50, 2025-04-03. Reused from the volume ledger | — |
| CASE-suny-ai-governance | F1 | A | No effective AI governance framework, no standard definition of AI, no documented policies and procedures for development and use. Placement here is the same distinction, with a 2026 date | State University of New York administration | 2024–2026 | 2026-09 | Office of the State Comptroller, report 2024-S-33. Reused from the volume ledger | — |
| CASE-dora-2025 | P1 | B | Structured survey, n≈5,000: AI amplifies the strengths of high-performing organisations and the dysfunctions of struggling ones; loosely coupled architectures with fast feedback gain, tightly coupled with slow processes do not; 90% adoption; throughput improved year-on-year with instability as the counterweight. The "wrong thing faster" line belongs to earlier DORA material and was not confirmed in the 2025 report; the ~30% low-trust figure appears only in third-party reviews [C, secondary] | Global, software delivery | 2025 | 2025-09 | DORA / Google Cloud, *State of AI-assisted Software Development 2025*. Reused from the volume ledger | — |
| CASE-mckinsey-2025 | P1 | B, correlational | Survey, n=1,993 across 105 countries: ~6% high performers, defined by attributing ≥5% of earnings impact to AI; nearly three times as likely to have fundamentally redesigned individual workflows; defined human-validation processes among the top distinguishing factors. The circulating pairs 55/20 and 65/23 were not located in the publisher's own text and are carried as secondary [C]; "high performer" is partly defined by the outcome being explained | Cross-sector, global | 2025 | 2025-11-05 | McKinsey, *The state of AI in 2025*. Reused from the volume ledger | — |
| CASE-fde-postings | P4 | D | Posting counts and salary medians for the forward-deployed engineer role, mutually unreconciled: 643 (2025-04) to 5,330 (2026-04) on one board; >1,000% growth 2026-01–08 on one analytics source; medians given as >$188,000, $173,816 (n≈1,000) and $109,561. Placement here is irreconcilable disagreement as the finding | Labour market, global | 2025–2026 | 2026 | Job-board and labour-analytics reporting; several sources are recruiting or vendor content. Reused from the volume ledger. Supports no assertion | — |

## Handback note

**Counts.** Body text 4,692 words across 6 sections (765, 716, 739, 823, 769, 880). 22 register entries — F1 x10, F2 x1, F3 x1, P1 x2, P2 x1, P4 x1, M1 x4, M2 x2; 12 of 22 dated 2025-01 or later by the date the work happened. 11 entries are new; 11 are reused from the volume ledger, each with a placement note recording the aspect used. No case exceeds 2 placements in this chapter (CASE-gartner-agentic-2027 and CASE-sp-vote-ai have 2, on different aspects) and none exceeds 4 in the volume (CASE-birmingham-oracle now stands at 3). Three artefacts of three kinds — rubric, failure catalogue, interview guide — all three usable as-is, none duplicating the kinds used in the discipline-and-object unit (SIE 601, unit 1).

**Canon versus specification.** Four conflicts, all resolved to C13. The specification's McKinsey pairs (55/20, 65/23) are written as direction with the percentages attributed as secondary, and "high performer" is stated as partly outcome-defined. The specification's DORA line "throughput up, stability down" is written as throughput improved with instability as the counterweight, and its ~30% low-trust figure is confined to the register as secondary. The specification's FDE figure of 8,137 is not used; the disagreement is taught and no figure asserted. Horizon is used only for institutional treatment, with the technical volumes stated as unpublished as at 2026-12. The specification also grades the NANDA report C without qualification; I added the author-conflict annotation required by C2a and separated the 95% as a prevalence rate (D) from the report as a directional account (C).

**Claims I could not support.** The derivation of the 95% figure is not published and I did not find it. No retrospective scoring of the 2024 Gartner forecast against observed end-2025 abandonment was located. The SSA OIG sample size was not located. No measured base rate for AI-retrofit failure into incumbent systems of record exists, and I state that in the body with the search recorded.

**Thin evidence.** C14.3 held exactly as declared: the usable failure base is regulator and audit accounts of non-AI records systems. I judge this a gap in the public record rather than in the search. The adjudicated cases are necessarily older than 24 months because of audit lag, which is flagged in the body and paired with current instances (SSA 2026, SUNY 2026, Michigan 2026).

**Unteachable or wrong in the unit.** Nothing wrong, but the unit's own evidence line is the chapter's hardest problem: a unit that teaches scepticism about three figures must not leave students with no figures, so the chapter substitutes the adjudicated record and says what it cannot do. The widely circulated "93% error rate" for Michigan's MiDAS is misattributed to an audit office in current 2026 reporting; instructors should expect students to arrive with the wrong provenance.

**Blocked hosts.** Every primary I tried to open was unreachable: webberwentzel.com (NANDA mirror), oig.ssa.gov, hai.stanford.edu, www.nao.org.uk, committees.parliament.uk. Gartner, S&P Global and the regulator decisions were not opened either. All affected rows are marked "search-index rendering" and graded down. 14 web searches used.
