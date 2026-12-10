# Chapter 3 — The evidence-grading protocol

> **Volume:** SIE 601 — Foundations of Systems Intelligence Engineering
> **Unit:** 3 of 12 · **Learning outcomes addressed:** LO3 (principal); LO1 and LO2 in part
> **Status:** draft, 2026-12-10

This chapter installs the instrument the rest of the programme runs on. Every claim of fact in every volume carries a grade, a date, a setting and, where it applies, a conflict mark; this is the unit where grading is learned, practised and marked. The protocol is not a citation style. It is a set of decision rules that fix what verb a sentence may use, and therefore which decisions a figure may carry.

Six things are settled. What each grade licenses, and why Grade D supports no assertion. How an annotation is written, and which of its three dates governs. Why the grade follows the method rather than the venue, in both directions. Why a count is not a rate and a demonstration is not a frequency. How a forecast is filed, expired and scored. And how provenance, conflict and outcome-defined categories are recorded, including for this programme's own framework, graded C.

At the end the reader can grade any claim they meet, write the annotation, and defend the grade when an examiner presses on method and setting.

## 3.1 What a grade licenses

```yaml
id: SIE601-03-01
title: What a grade licenses
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-02-01]
cases: [CASE-nanda-95 (M1), CASE-ontario-ag-ai (F1), CASE-fde-postings (P4), CASE-eu-aia-dual-control (legal text)]
artefact: ART-601-03-B
outcome: LO3
durability: durable
review_by: 2030-06
```

A grade states what stands behind a sentence. It is not a verdict on whether the sentence is true, nor on the body that published it. A Grade D claim may turn out to be correct. A Grade A claim may be irrelevant to the engagement in front of you. The grade governs one thing: the verb the engineer is entitled to use, and with it the decision the claim may carry.

Grade A is binding legal or standards text, and peer-reviewed or controlled measurement. It licenses assertion. Grade B is a large structured survey, an audited benchmark, or an operator's own instrumented measurement published with its method. It licenses assertion with the setting attached, because a B is a measurement of somewhere in particular. Grade C is a single non-peer-reviewed report, an analyst forecast, a preprint, or a vendor claim that discloses its method. It licenses reported speech and nothing stronger: "one 2025 report puts the figure near X". Grade D is secondary aggregation, marketing, hiring statistics, and any claim whose method is undisclosed. Grade D supports no assertion at all. It may enter a document only as an object of study — "the vendor claims X; the method is undisclosed" — which is a sentence about the claim, not about the world.

The grade attaches to the claim, not to the document. One report routinely carries claims at three grades. MIT's NANDA initiative published *The GenAI Divide* in July 2025; its own front matter presents the findings as directional and records that sample sizes vary by category and that definitions of success differ between organisations. Read as a directional account of a real difficulty, the headline grades C; read as a prevalence rate for organisations obtaining no return, the same figure grades D, because the derivation is not published and secondary accounts of the sample conflict with one another [C as a directional account, D as a rate, 2025-07, cross-sector, non-peer-reviewed, conflicted]. The buy-versus-build comparison in the same report has no published derivation and grades D outright [D, 2025-07]. The register, however, records one case and not three: one source document is one case, however many claims are drawn from it, and splitting it to inflate a case count is a fabrication of a different kind.

Treating Grade D as sufficient has a documented cost, and it is in the audited record rather than in argument. Ontario's Auditor General published a special report on the provincial government's use of artificial intelligence on 12 May 2026. Contemporaneous reporting quotes the report's finding on the ambient clinical documentation tools procured for physicians: "A comprehensive evaluation of vendors was not conducted to ensure that their AI Scribe systems mitigated the risk of bias", and records that those vendors were approved regardless [B, 2026-05, Ontario provincial government, audit office finding read through press quotation of the report]. Reporting also records limited use of security assessment reports, bias testing and live demonstrations among approved vendors, and the report's warning that inaccurate generated notes could result in inadequate or harmful treatment plans [B, 2026-05]. One secondary summary states that every one of the twenty approved vendors showed at least one critical failure type in procurement testing; that figure rests on a single secondary account and is carried at [C, 2026, secondary] until the report itself is read. The structure of the finding is the lesson: a procurement that accepts vendor performance claims in place of evaluation has graded D evidence as if it were B, and an audit office is the body that eventually says so.

Hiring statistics are Grade D by name, and the forward-deployed engineer market shows why. The traced posting pair is 643 in April 2025 rising to 5,330 in April 2026 on one job board; a separate analytics source reports growth above 1,000 per cent between January and August 2026; circulating salary medians include figures above $188,000, $173,816 at n≈1,000, and $109,561 [D, 2025–2026, job-board and labour-analytics reporting, several sources recruiting content]. No reconciliation is published and the figures cannot all be true of one population; the disagreement is the finding. An engineer describing that labour market reports it and asserts no figure, which is a stronger sentence than any of the numbers.

Grade A behaves differently from the rest, because binding text is cited rather than measured. Regulation (EU) 2024/1689 requires, for outputs of certain high-risk biometric identification systems, that no action be taken unless the output has been separately verified and confirmed by at least two natural persons with the necessary competence, training and authority [A, Regulation (EU) 2024/1689, Art 14(5)]. Nothing about that sentence improves with a larger sample. The grading question for legal text is not method but applicability: which systems the article reaches, on what date, and whether the engagement's system is one of them (the regulatory horizon is taken up in SIE 601, unit 11).

Two questions fix most grades. Who performed the measurement, as distinct from who published or repeated it. And what would have to be true for the claim to be wrong, and who would be in a position to know. A claim for which neither question has an answer is Grade D, and no amount of institutional prestige in the citation changes that.

### Questions

1. **(evidence drill)** Take three claims from a vendor proposal of your choosing and grade each with ART-601-03-B. For any you grade D, write the object-of-study sentence that is the only admissible form.
2. **(applied)** On LEDGERWORKS, a sponsor proposes a bought close-automation module on the strength of the vendor's own published accuracy figure. State the grade of that figure, the sentence you will put in the decision paper, and the one test on LEDGERWORKS that would produce Grade B evidence for the same question.
3. **(judgement drill)** A client's head of procurement asks you to sign a recommendation whose only evidence for a tool's accuracy is the supplier's marketing material. You may not refuse the engagement. State what you sign, what you decline to sign, and what you ask for in writing.

## 3.2 Writing the annotation

```yaml
id: SIE601-03-02
title: Writing the annotation
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-03-01]
cases: [CASE-abridge-scribe (P1), CASE-gartner-poc-2025 (M2), CASE-metr-rct (P1)]
artefact: ART-601-03-A
outcome: LO3
durability: durable
review_by: 2030-06
```

The annotation goes inline, at the end of the sentence or clause it governs, and it carries grade, the year the work happened, and the setting: `[B, 2025, 400-bed hospital, US]`. For legal and standards text it carries the citation instead of a setting: `[A, ISO/IEC 42001:2023 §6.1.2]`. For a disclosed-method vendor claim it says so: `[C, 2024, vendor-disclosed method]`. Where the source has a commercial interest in the finding, `, conflicted` is appended. Where the venue bears on the grade, the venue is named: `[B, 2025, preprint, controlled, n=16]`.

One annotation governs one claim-bearing clause. A paragraph with a single annotation at the end is an annotated paragraph, not an annotated claim, and it is the commonest way grade inflation enters a document: the strongest citation in the paragraph is read as covering the weakest sentence in it.

Three dates attach to a claim, and the date the work happened governs. A 2026 write-up of a 2021 migration is a 2021 case. Gartner's prediction that at least 30 per cent of generative artificial-intelligence projects would be abandoned after proof of concept was published on 29 July 2024; the survey of business leaders underneath it was fielded between September and November 2023; the horizon it named was the end of 2025 [C, forecast issued 2024-07, survey fielded 2023-09/11, assumptions not published]. All three dates belong in the annotation of a forecast, because a reader needs to know that the claim rested on evidence already some months old when it was issued, and that its horizon has since passed. Publication date alone would make the claim look two years younger than its evidence.

Setting is what makes a Grade B transferable or not, and most annotation failures are setting failures. A measured study of ambient clinical documentation illustrates both halves. A quality-improvement study published in *JAMA Network Open* on 2 October 2025 surveyed 263 clinicians — 232 physicians and 29 advanced practice practitioners — across six United States health systems before and after thirty days' use of a named vendor's ambient scribe, and reported burnout, on a single-item measure, falling from 51.9 per cent to 38.8 per cent, with an adjusted odds ratio of 0.26 (95% CI, 0.13–0.54; P < .001) in a multivariable model of 184 clinicians [B, 2025, six US health systems, ambulatory care, pre-post with no control group, conflicted]. The paper is candid about its own limits: a convenience dataset gathered during a quality-improvement initiative rather than a research design, no control group and therefore no adjustment for temporal trends, voluntary participation with probable self-selection toward clinicians already disposed to new technology, self-reported outcomes not paired with record-system efficiency data, and a survey that was not anonymous. Two of its authors were employed by the vendor during the study, one as its chief clinical officer. Each of those facts is a reason the annotation must carry the setting and the conflict mark, and none of them makes the study worthless. What it supports is a sentence about self-reported burnout among self-selected ambulatory clinicians in six US systems over thirty days. It does not support "ambient documentation reduces clinician burnout", and the gap between those two sentences is exactly what the annotation records.

Transfer is then a question the annotation answers rather than invites. CARELINE is a clinic system whose `Observation` units are inconsistent before 2020 and whose appointment cancellations were recorded by deletion before 2018. A proposal to generate visit summaries there cannot borrow the study's finding, because nothing in the study's setting resembles CARELINE's record: different jurisdiction, different documentation obligations, an outcome measured on clinicians rather than on the record, and no measurement at all of what the generated notes contained. The transferable part is the method — a before-and-after measurement with a declared instrument — not the number.

A narrow setting, stated, is a strength. A randomised trial conducted in February and March 2025 had 16 experienced open-source maintainers complete 246 tasks in repositories they themselves maintain, with each task randomly assigned to allow or forbid artificial-intelligence assistance; tasks took approximately 19 per cent longer when assistance was allowed, while the same developers had forecast a 24 per cent speed-up and still believed afterwards that they had been about 20 per cent faster [B, 2025, 16 experienced maintainers, own mature repositories, preprint, controlled, n=16]. The authors state that their developers and repositories are not claimed to represent the majority of software work. An annotation that reproduces that narrowness is doing its job; one that reads `[A, 2025]` has destroyed the information a reader needs.

The last annotation field is not written inline. Every section of this programme carries `durability` and `review_by` in its front matter, because tooling, pricing and model-behaviour claims perish. A Grade B measurement of a 2025 tool is Grade B about 2025 for ever, and is evidence about the present only until the tool changes.

### Questions

1. **(applied)** On CARELINE, write the annotated sentence you would put in a scope document for a proposal to generate visit summaries, citing the ambient-documentation study for whatever it will carry. Then write the sentence you would put in the same document about what is not known.
2. **(evidence drill)** You are given the sentence "ambient AI cuts clinician burnout by a quarter". Reconstruct the claim's unit, population, setting and conflict, and rewrite it at its supportable grade.
3. **(case extension)** Take the 16-developer trial and change one variable: the participants are new joiners working in repositories they have never seen. State what the result would and would not then support, and what the annotation would have to say.

## 3.3 Grade on the method, not the venue

```yaml
id: SIE601-03-03
title: Grade on the method, not the venue
reading_minutes: 9
with_questions: 14
prerequisites: [SIE601-03-01, SIE601-03-02]
cases: [CASE-metr-rct (P1), CASE-abridge-scribe (P1), CASE-copilot-rct (P1), CASE-microsoft-field (P1), CASE-anthropic-skillformation (P1)]
artefact: ART-601-03-B
outcome: LO3
durability: durable
review_by: 2030-06
```

Grade A covers controlled measurement. Grade C covers preprints. A large part of this field's usable evidence is both, and the resulting collision is settled in one direction: grade on the strength of the method, not on the venue. A preprint reporting a controlled experiment with a published method, pre-registration or released data is Grade B. It becomes Grade A on peer review or on independent replication, and the venue is named in the annotation so the reader can see which rule was applied.

The 16-developer randomised trial is the standing example. It is a preprint. Its design is a within-developer randomisation over 246 real tasks with a published method and reported robustness analyses across outcome measures, estimators and subsets. Graded on venue it would be C, which would place a randomised trial below a trade magazine's survey write-up. Graded on method it is B, and the annotation records the venue: `[B, 2025, preprint, controlled, n=16]`. If it is replicated independently, it moves to A without anything about the study changing.

The rule runs in the other direction too, and that half is the one practitioners resist. Peer review is a filter on reporting, not a guarantee of design. The ambient-documentation study appeared in a peer-reviewed journal and is a pre-post survey with no control group, voluntary enrolment, self-reported outcomes and a non-anonymous instrument. Peer review did not convert that design into a controlled measurement; it ensured the limitations were printed. Graded on method the study is B with its setting and design named, and the sentence it supports is correspondingly narrow [B, 2025, six US health systems, pre-post, no control group, conflicted]. A document that cites it as A because of the journal has inflated a grade by one step and widened the claim by much more.

Author conflict is structural rather than discretionary. Where a study's authors are employed by a vendor whose product is under test, or where the trial ran inside that vendor, the annotation carries `, conflicted` regardless of venue, regardless of peer review, and regardless of how carefully the disclosure was written. Three studies in constant circulation in this field are conflicted in exactly this way.

The first is the controlled experiment on an assistive coding tool run between 15 May and 20 June 2022, in which recruited developers implementing an HTTP server in JavaScript completed the task 55.8 per cent faster with the tool than without, 95% confidence interval 21 to 89 per cent; three of its four authors were employed by the vendor's research organisation or by the vendor [B, 2022, recruited developers, single synthetic task, preprint, controlled, conflicted]. The task is one greenfield exercise with a known solution shape, which is a setting almost unlike any engagement this programme prepares for; the age of the case is noted and it is used here as grading material rather than as current evidence.

The second is a set of three field randomised trials pooled across a vendor, a systems integrator and an unnamed large enterprise, reporting a 26.08 per cent increase in weekly completed tasks (standard error 10.3 per cent) across 4,867 developers, published in a peer-reviewed management journal [A, work 2023–2024, three enterprises, field randomised, conflicted]. Two things must travel with that figure. The authors state that they could measure accepted output but could not evaluate the quality of the work produced: the headline is accepted volume, not conformance, and any use of it that implies quality has misread it. And the pooled n differs across versions of the paper — an earlier working draft reports 5,114 developers and a pooled table 5,018, against 4,867 in the published version. Cite the version you read, with its n, and do not merge figures across versions.

The third is a vendor-run randomised trial on skill formation. Fifty-two mostly junior engineers, recruited from people using Python weekly for over a year, learned an unfamiliar concurrency library with or without an assistant; the group without assistance scored 67 per cent on a comprehension quiz against 50 per cent for the assisted group, Cohen's *d* 0.738, p = 0.01, while the difference in completion time was not statistically significant (p = 0.391) [B, 2025–2026, 52 mostly junior engineers, one library, preprint, controlled, conflicted]. The design is controlled and the method published, which earns B; the trial ran inside the vendor whose product domain is under test, which attaches the conflict mark; and the instrument was a sidebar assistant rather than an agentic tool, which bounds the transfer. One trade account gives the participant count as 51 against 52 elsewhere, which is a reminder that even a verified primary is reported inconsistently downstream.

Two cautions complete the rule. Conflict is a disclosure, not a demotion: it does not lower the grade, and writing it as though it did produces a different error, in which an inconvenient controlled trial is dismissed rather than qualified. And the response to a conflicted A is specific — look for independent replication, and say plainly when none exists. For all three studies above, no independent replication outside the interested organisation was located; the search covered the publishing venues' own listings, the authors' institutional pages as rendered in search, and general web search for replications.

### Questions

1. **(evidence drill)** You are handed two sources on the same question: a preprint reporting a randomised trial with a published method, and a peer-reviewed uncontrolled pre-post study. Grade both, write both annotations, and state which one you would put in front of a client and why.
2. **(judgement drill)** A sponsor dismisses the 55.8 per cent figure as vendor marketing and the 19 per cent slowdown as an outlier, and asks you to take neither into account. You think both belong in the paper, annotated. State what you put in the paper and how you handle the disagreement.
3. **(discussion)** Where a vendor is the only organisation able to run a trial at scale inside its own product, the conflict mark will attach to the best available evidence permanently. The field does not agree on what follows. Argue both sides.
4. **(diagnostic)** `print: drop` Four claims are given with their venues and designs. Assign a grade to each and name the rule applied.

## 3.4 Counts, denominators and demonstrations

```yaml
id: SIE601-03-04
title: Counts, denominators and demonstrations
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-03-01]
cases: [CASE-aiindex-incidents (M1), CASE-echoleak (F2), CASE-sp-vote-ai (M1), CASE-midas-michigan (F2)]
artefact: ART-601-03-C
outcome: LO3
durability: perishable-24m
review_by: 2028-06
```

Three transformations turn a defensible number into an indefensible sentence, and all three are arithmetic rather than rhetorical. A tally acquires a percentage sign. A subset acquires the population's name. A demonstration acquires a frequency. Each has a test, and the tests are the most mechanical part of the protocol.

**A tally is not a rate, because it has no denominator.** Stanford's AI Index reported 233 artificial-intelligence incidents for 2024 and 362 for 2025 [B as a count of database entries, D as an incidence rate, reporting years 2024–2025, published 2025 and 2026, search-index rendering]. The counts are accurate counts of entries in a database compiled from public media reports, in which multiple reports of one event are consolidated into one entry [C, secondary, 2025–2026]. Nothing in the series states how many systems were in operation, so no rate can be formed from it. A rise is consistent with more incidents, with more journalism, or with more submissions. The test is one question put to any number before it is written as a proportion: what is the denominator, and was it counted by the same instrument as the numerator? Where the answer is that the denominator is unknown, the figure is reported as a count, in units, with the counting rule named.

**A reviewed subset is not the population.** Michigan's automated unemployment-fraud system flagged 53,633 cases between late 2013 and mid-2015. A state agency review reported in December 2016 found determinations wrong in 93 per cent of the reviewed cases that had been adjudicated automatically, and automatic adjudication of potential fraud ceased in August 2015 [C, work 2013–2017, US state benefits administration, agency's own review]. The 93 per cent is a proportion of a reviewed, auto-adjudicated subset. It is not 93 per cent of 53,633, and it is not a system error rate. A later review of 22,427 cases that had been flagged and referred to a human investigator reported 44 per cent overturned in the agency's own 2017 statement, while a separate account of the same period gives 6,872 determinations overturned at a 47.5 per cent reversal rate [C, 2017, two partly incompatible accounts]. Three numbers, three denominators, one system. The engineer writing about it names the denominator in the same clause as the proportion, every time.

**Unit substitution is the quiet version of the same error.** A survey fielded between 21 October and 25 November 2024 with 1,006 respondents in North America and Europe reported that the share of organisations abandoning most of their artificial-intelligence initiatives before production rose from 17 to 42 per cent, and separately that the average organisation scrapped 46 per cent of its proof-of-concept projects [C, work 2024-10/11, n=1,006, North America and Europe, search-index rendering of the publisher's note]. The first figure counts organisations; the second counts projects. The sentence "42 per cent of AI projects are abandoned" is in circulation and is supported by neither.

**A proof of concept is never an incidence rate.** A demonstrated exploit is Grade A or B evidence that a vulnerability exists and says nothing whatever about how often it occurs. In June 2025 a security vendor published a zero-click exfiltration chain against a major enterprise assistant, in which a crafted email caused the assistant to leak data from the user's accessible content without the user taking any action; the affected vendor assigned CVE-2025-32711, rated it critical at CVSS 9.3, and fixed it server-side, having first been contacted in January 2025 [A for the existence of the vulnerability, 2025, enterprise assistant over a document and mail corpus, vendor-assigned CVE and vendor fix; D for any prevalence claim]. The grading consequence is exact. The vulnerability class is established; the frequency of exploitation is not, and no figure in the account supports one.

The symmetric error is to read the absence of reports as a rate of zero. One follow-on analysis records no known exploitation in the wild, which is a statement about what has been reported and submitted, not about what occurred — the denominator problem running in reverse [C, 2025, secondary]. A vendor's disclosure of a flaw in its own product is therefore Grade A for existence and Grade D for prevalence, and the two must not be written in one sentence.

Worked on CARELINE. A student demonstrates that a crafted referral letter, ingested as a FHIR `DocumentReference`, causes a summarisation component to include another patient's observations in a generated note. That demonstration is Grade A evidence about CARELINE that the path exists, and it licenses a control: the summariser reads from a permission-filtered view and every generated note records its source set in `Provenance`. It licenses no number. "This occurs in roughly one in N notes" requires a denominator — notes generated, over a stated period, with a detection method whose own sensitivity is known — and nothing in the demonstration provides one.

### Questions

1. **(applied)** On CARELINE, design the measurement that would convert the demonstrated extraction path into a rate: state the numerator, the denominator, the detection method, the period, and the sensitivity you would have to establish before reporting a figure.
2. **(evidence drill)** Given the sentence "AI incidents rose 56 per cent last year", name what rose, state what the figure cannot establish, and rewrite it in the form the source supports.
3. **(case extension)** Take the Michigan 93 per cent and change one variable: the review covers every one of the 53,633 flagged cases rather than an adjudicated subset. State what the figure then establishes, and what it still does not.

## 3.5 Forecasts: expiry, scoring and what a prediction may carry

```yaml
id: SIE601-03-05
title: "Forecasts: expiry, scoring and what a prediction may carry"
reading_minutes: 8
with_questions: 12
prerequisites: [SIE601-03-01, SIE601-03-04]
cases: [CASE-gartner-poc-2025 (M2), CASE-gartner-agentic-2027 (M2), CASE-hypecycle-review (M2)]
artefact: ART-601-03-A
outcome: LO3
durability: perishable-12m
review_by: 2027-12
```

A forecast asserts nothing about the present. Its truth conditions lie in the future, which means it cannot be checked when it is quoted, and in practice nobody returns to check it afterwards. Grade C is the ceiling, and the protocol adds two obligations that apply to no other claim type: a forecast enters a document with an expiry date, and it leaves the document on that date unless someone has scored it.

The cleanest available lesson in what a Grade C forecast is worth is a forecast that has come due. On 29 July 2024 Gartner predicted that at least 30 per cent of generative artificial-intelligence projects would be abandoned after proof of concept by the end of 2025, citing poor data quality, inadequate risk controls, escalating costs or unclear business value, and putting project costs between $5 million and $20 million; the underlying survey of business leaders was fielded between September and November 2023 [C, forecast issued 2024-07, survey 2023-09/11, assumptions not published]. The horizon passed almost a year before this chapter was written. No published retrospective scoring the forecast against observed abandonment was located; the search covered the publisher's newsroom listings, trade coverage from 2024 to 2026, and general web search, and returned the original release and its repetitions and nothing else.

That absence is the teaching point, and it is not scandalous. It is what forecasts are: a claim that is never scored cannot be wrong, and a claim that cannot be wrong is not evidence. The quantity of secondary coverage the forecast attracted is no evidence either, since every repetition derives from one press release and is therefore one attestation. Note also what the unscored horizon does to the dates. A reader meeting the figure today meets a 2024 publication resting on a 2023 instrument describing a window that closed in 2025, and the sentence in which it usually appears carries none of those three dates.

The operational response is a column, not an opinion. Every forecast filed in an engagement's evidence annex carries the date it becomes scoreable and the name of the person who will score it. On that date one of three things is recorded: an outcome measurement, with its own grade; a statement that no measurement exists, which strikes the forecast out; or an extension with a reason. The forecast of over 40 per cent cancellation of agentic projects by the end of 2027 is still inside its window, so what is written today is the forecast and its expiry, never the outcome [C, forecast issued 2025-06, assumptions not published]. Its accompanying estimate that only around 130 of the thousands of vendors claiming agentic capability are genuine has no published method and grades D, and the two claims travel together into coverage as a single authority [D, 2025-06].

A forecast's basis is graded separately from the forecast. The investment context for that prediction came from a January 2025 poll of 3,412 webinar attendees — a self-selected sample, admissible as evidence about people who chose to attend a vendor-adjacent webinar and about nothing else [C, 2025-01, self-selected sample]. Three claims of three grades in one release is the normal case, and the register still records one case, because one source document is one case.

Does anyone ever score this class of forecast? Once, narrowly, and not in this field. A peer-reviewed review of the hype-cycle model published in *Technological Forecasting and Social Change* in 2016 compared the published progression of three energy technologies against their observed development and reported incongruences with the publisher's own reports [C, 2016, three energy technologies, peer-reviewed review read through a search-index rendering]. The case is old and its subject is not artificial intelligence; it is carried only as the current instance of a structural point, which is that retrospective scoring of analyst forecasts is possible and almost never done. No study systematically scoring information-technology analyst forecasts about artificial intelligence against outcomes was located; the search covered academic forecasting literature, the publishers' own methodology pages and general web search. Whether that is a gap in the public record or in the search, the engineer's position is unchanged: score your own.

What a forecast may carry inside an engagement is therefore narrow and real. It may justify a review date, a monitoring commitment, a staged commercial structure, or a pre-mortem line item (SIE 601, unit 8). It may not justify a contingency percentage, because it has no population and no measurement, and a reserve derived from it is a number with no referent. The three failure figures most often offered for that purpose are read in detail in the failure evidence (SIE 601, unit 2); none of them is of the shape a reserve requires.

### Questions

1. **(applied)** On MERIDIAN, write the forecast register rows for two predictions about assistive marking tools: one whose horizon has passed and one still open. For each, record the three dates, the expiry, the scoring owner, and the decision it may carry.
2. **(judgement drill)** A client will fund an integration only if you confirm that failure rates in the sector justify a 25 per cent contingency, and offers the cancellation forecast as the basis. State what you tell them, what you propose instead, and what you do if they decline it.
3. **(evidence drill)** Score the expired proof-of-concept abandonment forecast as best the public record allows. Report what you found, what you could not find, and what the forecast is now worth as evidence.

## 3.6 Provenance, correlation, and grading this programme

```yaml
id: SIE601-03-06
title: Provenance, correlation, and grading this programme
reading_minutes: 9
with_questions: 14
prerequisites: [SIE601-03-01, SIE601-03-02, SIE601-03-03]
cases: [CASE-midas-michigan (F2), CASE-mckinsey-2025 (P1), CASE-dora-2025 (P1), CASE-deloitte-dewr (F1), CASE-horizon-vol1 (F1)]
artefact: ART-601-03-A
outcome: LO3
durability: durable
review_by: 2030-06
```

A claim is attributed to the body that produced the measurement, never to the most authoritative body that repeated it. The distinction sounds pedantic until a well-known figure arrives with the wrong parentage.

Students arrive believing that Michigan's 93 per cent error finding came from the state's audit office, because current reporting tells them so: a March 2026 trade account attributes the figure to the Auditor General over a denominator of roughly 22,000 cases [C, 2026-03, single trade publication, misattribution]. It did not. The 93 per cent came from the agency's own review, reported in December 2016, over the reviewed cases that had been adjudicated automatically; the Auditor General's own reporting on that system concerned penalty calculation [C, work 2013–2017, agency review]. The provenance is wrong, which changes the grade: an agency's review of itself is not an independent audit office's finding. The denominator is wrong, which changes the claim. The repetition is recent, so the error is live. An engineer citing the figure as an audit finding has inherited a defect from a source they never read, and cannot defend the grade when pressed.

Attestation is counted by origin, not by outlet. Three named and dated attestations support the 93 per cent and the halt in automatic adjudication: regional reporting of the state review in December 2016, the agency's own 2017 statement, and trade coverage. The 2026 account attests only the current use of automation in food-assistance processing, and is not counted toward the 93 per cent it misattributes. Four outlets reporting one database are one attestation: the register records the chain, not the count.

A citation that cannot be opened is not a citation. A consultancy report costing approximately AU$440,000, delivered to an Australian federal department, contained fabricated references and an invented quotation from a Federal Court judgment; a partial refund was agreed and a revised version removed more than a dozen false references and disclosed the use of a generative model [B, 2025, Australian Commonwealth department, departmental statements and the revised report]. The response is procedural: every reference in a deliverable is opened before it is cited, and where a primary could not be opened the row says so and the grade falls accordingly. Marking a rendering as a rendering is the discipline; presenting a second-hand citation as a primary reading is the failure.

A source establishes only what it contains. The Post Office Horizon Inquiry's published final-report volume of July 2025 addresses human impact and redress, the remaining volumes being unpublished at the time of writing. There is no published inquiry finding on Horizon's technical mechanics — discrepancy generation or remote access — and attributing one to the Inquiry is a hard fail [A, work 1999–2015, published 2025-07, UK statutory inquiry; status checked 2026-12]. What the volume establishes is institutional: that an organisation maintained a position that its data was always accurate when senior figures should have known the system was capable of error.

Correlational findings require one additional sentence: where a survey's "high performer" or "leader" category is defined partly by the outcome being explained, the sentence reporting the finding must say so. McKinsey's 2025 survey, n=1,993 across 105 countries, identifies roughly 6 per cent of organisations as high performers, a category defined partly by attributing at least 5 per cent of earnings impact to artificial intelligence, and reports that they are nearly three times as likely to have fundamentally redesigned individual workflows, with defined human-validation processes among the top distinguishing factors [B, 2025, cross-sector global, n=1,993, correlational, category partly outcome-defined]. Direction may be reported. Causation may not: workflow redesign may produce the earnings impact, the earnings impact may fund the redesign, or both may follow from an organisational capability neither measures. The pairs most often quoted alongside it — 55 against 20, and 65 against 23 — were not located in the publisher's own text and are carried as secondary [C, 2025, secondary]. The same discipline applies to the 2025 DORA survey of around 5,000 practitioners, which reports that artificial intelligence amplifies the strengths of high-performing organisations and the dysfunctions of struggling ones, throughput improved year-on-year with instability as the counterweight [B, 2025, global software delivery, n≈5,000]. The much-quoted line about building the wrong thing faster belongs to earlier material from the same programme and was not confirmed in the 2025 report; the figure of around 30 per cent reporting little or no trust in generated code appears only in third-party reviews [C, 2025, secondary].

The protocol applies to this programme without exception. The determinism boundary — the two-axis, six-cell grid of computation mode against authority level — is a proposal of this programme and not a validated result, and it is labelled Grade C every time it is presented as a framework. Its components carry independent support — dual control has Grade A legal backing, segregation of duties is settled accounting doctrine — and the synthesis does not. Likewise, no measured base rate for the failure of such retrofits into incumbent systems of record exists, nor any published measured deployment of propose-then-commit with a deterministic validator in production. Students are told so in week one and invited to challenge any grade an instructor assigns. A programme that graded its own framework A would have taught the defect it exists to correct.

### Questions

1. **(evidence drill)** Trace the 93 per cent to its producing body using only public sources. Record the chain, name the misattributing account, and write the sentence you would use in a report.
2. **(judgement drill)** A client's board paper you are asked to co-sign states that organisations redesigning workflows achieve three times the earnings impact. The survey behind it defines its high-performer category partly by that impact. State what you require to be changed, and what you do if the chair declines.
3. **(discussion)** This programme grades its own central framework C while teaching from it. The field does not agree on whether a proposal should be taught before it is validated. Argue both sides.
4. **(applied)** On LEDGERWORKS, take any claim in this chapter graded B and state what would have to be measured on LEDGERWORKS itself to replace it with local Grade B evidence.

## Artefacts

### ART-601-03-A — Claim-grading rubric for a source document

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who signs the document the claim will appear in; in teaching, the module leader, with a second marker for moderation of the oral examination.
**Feeds:** the myth audit report (SIE 601, unit 3 assessment); the evidence annex of the scope document (SIE 601, unit 8); the boundary placement table (SIE 611, unit 1); ART-601-03-C, which tests the output of this rubric.
**Usable as-is.**

The claim trace sheet (SIE 601, unit 2) grades one claim at a time. This rubric grades a **document** — a vendor proposal, an analyst note, a board paper, a consultancy report — and produces three outputs: a grade and annotation for every claim-bearing sentence, a score for the document, and a verdict on what the document may be cited for.

**Step 0 — register the document as one case.** One source document is one case, however many claims are drawn from it. The register key names the document, and each use is a placement. Splitting one document across several keys to raise a case count is a fabrication.

**Step 1 — enumerate.** List every sentence a practitioner could answer "says who?" to. Definitions, taxonomy, quoted legal or standards text and arithmetic are exempt and are listed separately.

**Step 2 — grade each claim** with ART-601-03-B, and write the annotation.

**Step 3 — score six dimensions, 0 to 3.** The score is of the document's evidence handling, not of its conclusion.

| Dim | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **D1 Unit and denominator** | A tally is written as a rate, or a demonstration as a frequency | Unit stated, denominator absent | Both stated for the headline claims | Both stated for every claim, and subsets named as subsets |
| **D2 Producing body and attestation** | Attributed to a repeater | Producing body named for some claims | Producing body named throughout | Attestation chains recorded, common origins marked |
| **D3 Dates and expiry** | Publication date only | Work date given for some claims | Work date governs throughout | Three dates where available; every forecast carries an expiry and a named scoring owner |
| **D4 Method and venue** | Grade taken from the venue | Method described, not assessed | Graded on method, venue named | Graded on method, design limits reproduced in the claim's own wording |
| **D5 Conflict and category definition** | Conflicts undisclosed | Conflicts listed in a footnote only | `conflicted` attached in the annotation | Conflict attached, and outcome-defined categories declared in the sentence |
| **D6 Transferability** | Claims applied to this engagement without comment | Setting stated, transfer not discussed | Setting stated, transfer argued | Setting stated, transfer argued, and the local measurement that would replace the claim named |

**Verdict bands.** 15–18: citable as annotated. 11–14: citable for direction only, with the restatement from Step 2. 6–10: object of study; quotable only as a claim about a claim. 0–5: struck from the decision.

**Veto rules, which override the total.** Any one of these fails the document regardless of score: a Grade D claim is load-bearing on a decision; a forecast is relied on for a contingency or a reserve; a tally is reported with a percentage sign; a proof of concept is reported as an incidence rate; a correlational finding whose categories are defined by the outcome is written causally.

**Blank form**

```
Document (one case):            Register key:
Producing body:                 Publisher / repeater:
Dates: work __ / published __ / expiry __      Scoring owner (forecasts):
Claim-bearing sentences enumerated: __    Exempt sentences: __

Per claim:
  Claim as stated (verbatim):
  Unit / denominator:
  Grade (+ conflicted) and rule applied:
  Annotation as it will appear:
  Supportable restatement:
  Decision it supports / does not support:

Scores  D1 __  D2 __  D3 __  D4 __  D5 __  D6 __   Total __/18
Veto triggered (list):          Verdict:
Signed:                         Date:
```

**Worked example — LEDGERWORKS, vendor proposal for period-close automation**

Document: a supplier's 14-page proposal, one case, register key `CASE-vendor-close-proposal` (not used in this chapter's register; constructed for the specimen from the five claim shapes documented in the cases above, and labelled as constructed).

| # | Claim as stated | Grade and rule | Annotation | Restatement | Decision |
|---|---|---|---|---|---|
| 1 | "Our engine reconciles 99.4% of entries without intervention" | D — vendor claim, no method, no population | `[D, 2026, method undisclosed]` | "The supplier states a 99.4 per cent unassisted reconciliation figure; the population and method are undisclosed" | Supports nothing; a 30-day measurement on LEDGERWORKS would support a local B |
| 2 | "Independent research shows developers are 26% more productive" | A, conflicted — peer-reviewed field randomisation inside the vendor; and the outcome is accepted volume | `[A, 2023–2024, three enterprises, field randomised, conflicted]` | "Three field trials pooling 4,867 developers report 26.08 per cent more completed tasks (SE 10.3); the authors state they could not evaluate the quality of the work" | Supports an expectation about task throughput for developers, not about close accuracy |
| 3 | "Analysts predict 40% of agentic projects will be cancelled, so acting now is prudent" | C — forecast; expiry end-2027 | `[C, forecast issued 2025-06, assumptions not published]` | "One 2025 forecast puts cancellation of agentic projects above 40 per cent by end-2027" | Supports a review date; **veto** if cited for the contingency |
| 4 | "Peer-reviewed evidence shows AI reduces practitioner burnout" | B, conflicted — peer-reviewed venue, uncontrolled pre-post, vendor-employed authors; different sector | `[B, 2025, six US health systems, pre-post, no control group, conflicted]` | "One 2025 study of 263 clinicians reports self-reported burnout falling after 30 days' use, without a control group" | Supports nothing about LEDGERWORKS; sector and outcome both differ |
| 5 | "No security incidents have been reported for this product" | D — absence of reports is not a rate | `[D, 2026, absence of reports]` | "The supplier reports no known incidents; no denominator is given" | Supports nothing; a CVE search and a published disclosure policy are the evidence to ask for |

Scores: D1 1, D2 2, D3 2, D4 1, D5 1, D6 1 — total 8, with two vetoes available (claims 1 and 5 are load-bearing on the accuracy case; claim 3 is offered for the contingency). Verdict: object of study. The evidence annex records the proposal as one case at Grade D overall, and the decision reverts to the known LEDGERWORKS constraint — a period-close routine that can be bypassed by direct insert, which no claim in the proposal addresses.

**When not to use this.** Not on legal or standards text, which is cited and tested for applicability rather than graded on method. Not on claims about the engagement's own systems that a query will settle — run the query. Not as a procurement scoring sheet: it scores evidence handling, and a supplier with weak evidence and a sound product will score badly, which is information about the proposal and not about the product. Not as a substitute for the oral defence, which is where a grade is actually tested.

### ART-601-03-B — Grade-assignment decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** module leader for the teaching copy; engagement lead for the project copy. New rows require the owner's sign-off, recorded with a date and a worked instance.
**Feeds:** ART-601-03-A (Step 2); ART-601-03-C (checks 3, 6 and 9); the myth-audit casebook.
**Usable as-is.**

Read the evidence shape, not the publisher. Where two rows apply, the lower grade governs unless the stronger row's conditions are fully met.

| Evidence shape | Grade | Annotation must carry | Supports | Never supports | Re-grade trigger |
|---|---|---|---|---|---|
| Binding legal or standards text | A | Citation and article or clause | The obligation as written on a stated date | Any claim about what organisations do with it | Amendment, repeal, or a date in the instrument's own timetable |
| Peer-reviewed controlled measurement | A | Year of the work, setting, n | The measured effect in that setting | Transfer to a different setting without argument | Retraction; failed replication |
| Peer-reviewed uncontrolled or pre-post study | B | Design named, setting, n, limits | A before-and-after association in that setting | A causal statement; a rate for a wider population | Controlled replication (up); undisclosed conflict found (mark) |
| Preprint reporting controlled measurement, method published | B | `preprint`, `controlled`, n | The measured effect in that setting | Generalisation beyond the sample | Peer review or independent replication → A |
| Preprint without a published method | C | `preprint`, method not published | Direction only | Any figure | Method published → re-assess |
| Large structured survey, instrument and field dates disclosed | B | Field dates, n, population | A distribution over the surveyed population | A rate for any other population | Instrument found vendor-commissioned → C |
| Survey whose instrument is vendor-commissioned or undisclosed | C | n if known, commissioning body | Direction only, attributed | A prevalence figure | Instrument published → B |
| Survey category defined partly by the outcome explained | B or C | `category partly outcome-defined` | Direction, with the definition in the sentence | Causation, in any wording | Category redefined independently of the outcome |
| Operator's own instrumented measurement, method published | B | Setting, period, n | Performance in that operator's system | Comparability with other topologies | Method withdrawn → C |
| Single-site or N=1 instrumented study, method published | C (P1) | n, site, period | Existence and magnitude at that site | Any population figure | Multi-site replication → B |
| Analyst forecast | C | Issue date, basis date, expiry | A review date, a monitoring commitment | A contingency, a reserve, a present-tense fact | Expiry passes unscored → object of study only |
| Poll of self-selected attendees | C | n, how the sample self-selected | A statement about that population | Any wider inference | — |
| Modelled or synthesised figure | B if assumptions published and sensitivity tested, else C | `modelled`, assumption set | The model's output under its assumptions | A measured quantity | Assumptions released → re-assess |
| Vendor claim disclosing method | C | `vendor-disclosed method` | Direction, attributed to the vendor | A verified figure | Independent measurement → B |
| Vendor claim with undisclosed method | D | `method undisclosed` | Nothing; object of study | Anything | Method disclosed → C |
| Demonstrated exploit or proof of concept | A for existence; D for prevalence | What was demonstrated, by whom, date | That the path exists; a control | A frequency or an incidence rate | Instrumented detection with a denominator → separate B case |
| Vendor disclosure of a flaw in its own product | A for existence; D for prevalence | Identifier, severity, fix date | That the flaw existed and was fixed | How often it was exploited | Published exploitation telemetry |
| Absence of reported incidents | D | `absence of reports` | Nothing | A rate of zero | Instrumented monitoring with a denominator |
| Tally from a report-compiled database | B as a count; D as a rate | Counting rule, consolidation rule | A count of entries, in units | Any proportion | Denominator published by the same instrument |
| Hiring, posting or salary statistics | D | Source, date, whether recruiting content | Nothing; grading material | A market size or a trend | — |
| Secondary aggregation of another source | D | `secondary`, and the origin | Nothing; cite the origin instead | Anything | Origin located and opened → origin's grade |
| Primary that could not be opened | one step below the shape's grade | `search-index rendering of the primary` | What the rendering shows, marked | A primary reading | Primary opened → restore |
| Constructed or composited example | none (P5) | `constructed` and the constraints composited | Illustration | Any factual claim | — |

**Blank form** — for a shape not listed:

| Evidence shape | Grade | Annotation must carry | Supports | Never supports | Re-grade trigger | Owner sign-off and date |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

**Worked example — MERIDIAN, five claims in a pastoral-reporting proposal**

| Claim | Row applied | Grade | Annotation |
|---|---|---|---|
| "95 per cent of enterprise AI delivers no return" | Single non-peer-reviewed report, derivation unpublished; read as a rate | C directional / D as a rate, conflicted | `[C as a directional account, D as a rate, 2025-07, cross-sector, non-peer-reviewed, conflicted]` |
| "Schools using AI reporting see attendance improve" | Secondary aggregation; no origin located | D | `[D, 2026, secondary, origin not located]` |
| "Our summariser achieves 97 per cent factual consistency on internal tests" | Vendor claim, method undisclosed | D | `[D, 2026, method undisclosed]` |
| "A randomised trial found experienced developers 19 per cent slower with assistance" | Preprint, controlled, method published | B | `[B, 2025, 16 experienced maintainers, preprint, controlled, n=16]` |
| "Two staff must verify before action, by law" | Binding legal text, applicability to be established | A | `[A, Regulation (EU) 2024/1689, Art 14(5)]`, with the applicability question recorded separately |

The proposal's own recommendation rests on rows three and two. Both are Grade D, so the recommendation is unsupported, and the local evidence that would settle it is a measurement on MERIDIAN's own `attendance` table — whose half-day granularity before 2019 is the actual constraint on the proposal.

**When not to use this.** Not where the method cannot be established at all: the table's answer is then D, and treating that as a judgement call reintroduces the inflation the table exists to prevent. Not to grade people, teams or vendors. Not as a reading list filter — a Grade D document can be the only account of an event, and is read, cited as an object of study, and traced upstream.

### ART-601-03-C — Annotation regression suite

**Kind:** test or regression suite · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who will sign the document; in teaching, run by the student before submission and again by the marker. Check 12 is owned by whoever maintains the engagement's case register.
**Feeds:** the myth audit report; the evidence annex of the scope document (SIE 601, unit 8); the instructor's guide to the graded grading workshop.
**Usable as-is.** Checks 1 to 6 and 11 are mechanical and can be run with a text search; 7 to 10 and 12 require a reader.

Run over any document before it ships. The suite catches inflation, not error: a claim that is correctly annotated and wrongly graded passes every check, which is what the rubric and the oral defence are for.

| id | Test | How to run | Pass | A failure means |
|---|---|---|---|---|
| G1 | Every claim-bearing sentence carries an annotation | List sentences containing a digit, a percentage or a comparative; match against bracketed annotations | No unannotated claim | The strongest citation in the paragraph is covering the weakest sentence in it |
| G2 | No annotation without a grade and a date | Search for `[` and inspect each | All carry both | The annotation is decorative |
| G3 | Work date present where it differs from publication | Inspect each annotation with a single date | Both dates, or a note that only one is known | The claim reads younger than its evidence |
| G4 | Every forecast carries an expiry and a scoring owner | Search for "will", "by 20", "predict", "forecast" | Each has both | An unfalsifiable claim is in the document |
| G5 | No Grade C or D claim stated with an assertive verb | Search C and D annotations; inspect the governing verb | Reported speech only | Grade inflation, the characteristic defect |
| G6 | No tally reported as a proportion | Search for `%` within two sentences of a count | Counts in units, rates with denominators | A rate has been manufactured without a denominator |
| G7 | No demonstration reported as a frequency | Locate every proof of concept, exploit or pilot | Existence claims only | A proof of concept has become an incidence rate |
| G8 | Conflicted sources carry the mark | Check each author and publisher against the finding | `conflicted` present wherever it applies | A structural conflict is undisclosed |
| G9 | Preprints and uncontrolled designs name the venue and design | Inspect every A and B annotation | Venue and design named | The grade was taken from the venue |
| G10 | Outcome-defined categories declared in the sentence | Locate every "high performer", "leader", "mature" comparison | Definition in the sentence; no causal verb | A correlational finding is being read causally |
| G11 | Every citation resolves, and renderings are marked | Open each reference; mark any primary not opened | All open or are marked | A second-hand citation is presented as a primary reading |
| G12 | One source document is counted once | Group register keys by underlying document | No document holds two keys | The case count is inflated by splitting |

**Blank form**

| id | Pass / fail | Evidence of the failure (sentence or key) | Fix applied | Re-run result |
|---|---|---|---|---|
| G1–G12 |  |  |  |  |

**Worked example — CARELINE, scope annex for visit-summary generation, first run**

| id | Result | Evidence | Fix |
|---|---|---|---|
| G1 | fail | Three sentences on clinician time carried one annotation at the end of the paragraph | Annotation written per claim; two claims then had no source and were deleted |
| G5 | fail | "Ambient documentation reduces burnout" with a `[B]` annotation | Rewritten as "one 2025 study of 263 clinicians reports self-reported burnout falling after 30 days' use, without a control group" |
| G7 | fail | "Cross-patient leakage occurs rarely" citing the sandbox demonstration | Rewritten as an existence claim; the measurement that would produce a rate specified instead |
| G10 | fail | "Clinics that redesign workflows see three times the benefit" | Rewritten with the outcome-defined category stated and the causal verb removed |
| G2, G3, G4, G6, G8, G9, G11, G12 | pass | — | — |

Re-run: all twelve pass. Two claims were removed rather than fixed, which is the normal outcome of a first run and is recorded in the annex as a reduction in scope rather than as an editorial change.

**When not to use this.** Not as a substitute for reading the sources: a document can pass all twelve checks and still be wrong about every grade. Not on a document whose claims are all exempt — definitions, quoted standards text, arithmetic. Not as a gate on internal working notes, where the cost of the ceremony exceeds the benefit; the suite runs on what leaves the room.

## Assessment notes

**3.1 Q2 (applied).** A good answer grades the vendor figure D on undisclosed method, writes the object-of-study sentence rather than deleting the claim, and names a concrete local measurement on LEDGERWORKS — a stated period, a defined intervention rate, the trial balance as the check — that would produce Grade B evidence for the same question. Credit answers that notice the figure is about the vendor's population and not about this ledger.

**3.1 Q3 (judgement drill).** The decision is what the engineer's signature covers. Strong answers separate the recommendation from the evidence annex, sign the former only with the vendor claim recorded at D and the gap stated, and request in writing either the method or permission to run a bounded local test. Answers that refuse outright, or that sign without qualification, both miss the manoeuvre.

**3.2 Q1 (applied).** Two sentences are wanted. The first cites the ambient-documentation study for a narrow, annotated claim about self-reported clinician burnout in a different jurisdiction and design. The second states what is not known about CARELINE: nothing in the study measured note content, and CARELINE's pre-2020 unit inconsistency and pre-2018 cancellation-by-deletion mean historical comparison is unavailable. Credit answers that decline to transfer the number at all.

**3.3 Q2 (judgement drill).** The sponsor's position compresses two different errors: dismissing a conflicted study and dismissing an inconvenient one. A good answer keeps both studies, annotated, with conflict marked on one and setting narrowness on the other, and puts the disagreement in the paper rather than resolving it privately. The strongest answers state what local measurement would end the argument.

**3.3 Q3 (discussion).** Genuine disagreement. One side: a permanent conflict mark on the best evidence available amounts to discarding it, and replication outside the vendor is often impossible at scale. Other side: a mark is a disclosure, not a demotion, and the asymmetry it records is real. Credit answers that distinguish the grade from the weight given in a decision.

**3.4 Q1 (applied).** The answer must contain all five elements, and the sensitivity element is the discriminator: a rate computed from a detector of unknown sensitivity is not a rate. Strong answers specify the denominator as notes generated in a stated period and propose a sampled manual review to calibrate the detector.

**3.5 Q1 (applied).** Both rows must carry three dates. The expired row must record that no retrospective was located and what was searched, and must then strike the forecast from any decision. The open row must name a person and a date, not a team and a quarter.

**3.5 Q2 (judgement drill).** The forecast cannot support a contingency. A good answer derives a figure from the engagement itself — the number of inherited constraints, the reconciliation debt in the record, the bypassable control — states its own grade honestly as a constructed estimate, and says plainly what happens if the client declines: the scope narrows, or the engagement is refused at intake (SIE 601, unit 1).

**3.6 Q2 (judgement drill).** The required change is one clause: the category is defined partly by the outcome, so the finding is directional. Strong answers offer the chair a replacement sentence rather than an objection, and state what they will do if it is declined — a dissent recorded in the annex, not a resignation.

**3.6 Q3 (discussion).** Genuine disagreement, and the course's own position is at stake. One side: teaching an unvalidated framework manufactures consensus. Other side: the alternative is to teach nothing, and a framework labelled C with its components graded separately is more honest than the unlabelled frameworks in circulation. Credit answers that propose what evidence would move the framework to B.

**3.6 Q4 (applied).** Any B claim will do; the work is in the replacement. A good answer names the instrument, the period, the population on LEDGERWORKS, and who would own the measurement, and concedes that the local study would be N=1 at Grade C until replicated.

## Case register

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|---|
| CASE-nanda-95 | M1 | C as a directional account; D as a prevalence rate; conflicted | 3.1 | Front matter presents findings as directional and records that sample sizes vary by category and success definitions differ between organisations; derivation of the 95 per cent not published; secondary accounts of the method conflict; buy-versus-build comparison has no published derivation; authors build and commercialise agent frameworks | Cross-sector, global | 2025 | 2025-07 | MIT NANDA, *The GenAI Divide: State of AI in Business 2025*. Reused from the volume ledger; search-index rendering of the primary. Placement here is the one-document-many-grades point | — |
| CASE-ontario-ag-ai | F1 | B (A as an audit-office report, graded down under C16: the report was not opened) | 3.1 | Provincial audit of government AI use: quoted finding that "A comprehensive evaluation of vendors was not conducted to ensure that their AI Scribe systems mitigated the risk of bias", with those vendors approved regardless; limited use of security assessment reports, bias testing and live demonstrations among approved vendors; warning that inaccurate generated clinical notes could result in inadequate or harmful treatment plans. One secondary summary states all twenty approved vendors showed at least one critical failure type in procurement testing — single account, carried at C | Ontario provincial government, health procurement | audit work to 2026 | 2026-05-12 | Office of the Auditor General of Ontario, special report on the use of artificial intelligence in the Ontario government. **auditor.on.ca unreachable in this container**; read through press quotation of the report (wire copy carried 2026-05-12) and trade reporting 2026-05-13 | Two origins for the bias finding: the Canadian Press wire quotation of the report (2026-05-12, carried by several outlets — one attestation) and Canadian Healthcare Technology's trade account (2026-05-13). The twenty-vendor figure rests on one secondary summary and is not counted |
| CASE-fde-postings | P4 | D | 3.1 | Posting counts and salary medians for the forward-deployed engineer role, mutually unreconciled: 643 (2025-04) to 5,330 (2026-04) on one board; growth above 1,000 per cent 2026-01–08 on one analytics source; medians given above $188,000, at $173,816 (n≈1,000) and at $109,561 | Labour market, global | 2025–2026 | 2026 | Job-board and labour-analytics reporting; several sources are recruiting content. Reused from the volume ledger. Placement here is hiring statistics as a named Grade D class | — |
| CASE-eu-aia-dual-control | — (C12-exempt: legal text) | A | 3.1 | Dual-control requirement: no action on certain high-risk biometric identification outputs unless separately verified and confirmed by at least two natural persons with the necessary competence, training and authority; oversight duties on deployers | European Union legal text | 2024 | OJ 2024 | Regulation (EU) 2024/1689, Art 14(5), with Arts 14(4)(d), 14(4)(e) and 26(2) adjacent. New to this volume. Article text as verified in the programme's research record; **EUR-Lex not retrievable in this container** | — |
| CASE-abridge-scribe | P1 | B, conflicted | 3.2, 3.3 | Quality-improvement study: 263 clinicians (232 physicians, 29 advanced practice practitioners) across six US health systems, surveyed before and after 30 days' use of a named vendor's ambient scribe; single-item burnout fell 51.9% → 38.8%, adjusted odds ratio 0.26 (95% CI, 0.13–0.54; P < .001) in a model of 184 clinicians. Stated limits: convenience dataset from a QI initiative, no control group, voluntary participation with probable self-selection, self-reported outcomes not paired with record-system data, non-anonymous survey, one site (69 respondents) did not answer the burnout item. Participating institutions funded the intervention; the vendor facilitated data collection; two authors were vendor employees during the study, one its chief clinical officer | Six US health systems, ambulatory care | 2025 | 2025-10-02 | *JAMA Network Open* 2025;8(10):e2534976, doi 10.1001/jamanetworkopen.2025.34976. **Full text read directly in this session via PubMed Central** — one of two primaries opened for this chapter | — |
| CASE-metr-rct | P1 | B (re-graded under CANON C2a: preprint reporting controlled measurement; the figures were not re-derived here) | 3.2, 3.3 | Randomised trial: 16 experienced open-source maintainers, 246 tasks in repositories they maintain, each task randomly assigned to allow or forbid AI assistance; tasks took approximately 19 per cent longer when assistance was allowed; participants had forecast a 24 per cent speed-up and believed afterwards they had been about 20 per cent faster; authors state no claim that the developers or repositories represent the majority of software work | Open-source maintainers, software | 2025-02 to 2025-03 | 2025-07-10 | METR, early-2025 developer-productivity trial, arXiv 2507.09089, with the authors' own summary. **arxiv.org and metr.org unreachable in this container**; search-index renderings of the preprint and the summary. Confidence interval not recovered | — |
| CASE-copilot-rct | P1 | B, conflicted (re-graded from A: the study is a preprint, not peer-reviewed) | 3.3 | Controlled experiment: recruited developers implementing an HTTP server in JavaScript completed the task 55.8 per cent faster with the assistive tool, 95% CI 21–89 per cent; larger gains for the less experienced; three of four authors employed by the vendor or its research organisation. The participant count of 95 (45 treated, 50 control) is from the programme's research record and was not confirmed from the renderings available here | Recruited developers, software | 2022-05-15 to 2022-06-20 | 2023-02 | Peng, Kalliamvakou, Cihon, Demirer, arXiv 2302.06590. Search-index rendering plus a mirror listing. Older than the 36-month window and used only as grading material for the conflict rule | — |
| CASE-microsoft-field | P1 | A, conflicted | 3.3 | Three field randomised trials pooled across a software vendor, a systems integrator and an unnamed large enterprise: 26.08 per cent increase in weekly completed tasks (SE 10.3%) across 4,867 developers; gains of 27–39 per cent for recent hires and juniors against 8–13 per cent for seniors. The authors state they could measure accepted output but could not evaluate quality — recorded in the programme's corrections register; the exact wording was not confirmed from the renderings available here. Pooled n differs by version: 5,114 in an earlier draft, 5,018 in a pooled table, 4,867 as published | Microsoft, Accenture, unnamed Fortune 100 | 2023–2024 | Management Science, DOI 10.1287/mnsc.2025.00535 (earlier SSRN working paper) | Cui, Demirer, Jaffe, Musolff, Peng, Salz. **pubsonline.informs.org and economics.mit.edu unreachable in this container**; search-index renderings of the abstract and the working-paper listing | — |
| CASE-anthropic-skillformation | P1 | B, conflicted | 3.3 | Randomised trial: 52 mostly junior engineers, recruited from people using Python weekly for over a year, learned an unfamiliar concurrency library with or without a sidebar assistant; the unassisted group scored 67 per cent on a comprehension quiz against 50 per cent assisted, Cohen's *d* 0.738, p = 0.01, with no significant difference in completion time (p = 0.391). Comprehension was measured immediately rather than as retention; the instrument was not an agentic tool. One trade account gives the participant count as 51 | AI vendor's own research, recruited engineers | 2025–2026 | 2026-01/02 | Shen and Tamkin (Anthropic), arXiv 2601.20245 and the vendor's research page; figures as verified in the programme's corrections register (CANON C13, closed item). **anthropic.com and arxiv.org unreachable in this container**; search-index rendering plus trade coverage (InfoQ 2026-02 and others) | — |
| CASE-aiindex-incidents | M1 | B as a count of database entries; D as an incidence rate | 3.4 | 233 AI-related incidents reported for 2024, a 56.4 per cent rise on 2023; 362 for 2025 in the following edition. The database is compiled from public media reports, consolidating multiple reports of one event into one entry; only a subset of real events is covered and not all of those are submitted | Global, cross-sector | reporting years 2024 and 2025 | 2025 and 2026 editions | Stanford HAI AI Index responsible-AI chapters; database method per secondary commentary [C]. Reused from the volume ledger; search-index rendering. Placement here is the denominator test | — |
| CASE-echoleak | F2 (a published technical account of a demonstration, not an incident) | A for the existence of the vulnerability; D for any prevalence claim | 3.4 | Zero-click indirect prompt-injection chain against an enterprise assistant: a crafted email caused exfiltration of data from content accessible to the user with no user action; the assistant's cross-prompt-injection classifiers were evaded by addressing the wording to the human recipient; the vendor assigned CVE-2025-32711, rated it critical at CVSS 9.3 and fixed it server-side. Researcher first contact January 2025, fix finalised May 2025, disclosure June 2025. One follow-on analysis reports no known exploitation in the wild — a statement about reports, not a rate | Microsoft 365 Copilot, enterprise productivity | 2025-01 to 2025-06 | 2025-06 | Aim Labs (Aim Security) disclosure; CVE-2025-32711; independent academic analysis arXiv 2509.10540 (2025-09); trade reporting 2025-06. **Vendor advisory and NVD entry not opened**; search-index renderings | Three named and dated for the chain and the fix: the researchers' disclosure (primary, 2025-06); the vendor's CVE assignment and server-side fix as reported in trade coverage (2025-06); the independent academic analysis (2025-09). The no-exploitation statement rests on one secondary account and is one attestation |
| CASE-sp-vote-ai | M1 | C | 3.4 | Share of organisations abandoning most AI initiatives before production reported up from 17 to 42 per cent; separately, the average organisation scrapped 46 per cent of proof-of-concept projects. The two figures have different units and are routinely interchanged | Cross-sector, North America and Europe, n=1,006 | fielded 2024-10-21 to 2024-11-25 | 2025-10 | S&P Global Market Intelligence, *Voice of the Enterprise: AI & Machine Learning, Use Cases*. Reused from the volume ledger; search-index rendering. Placement here is unit substitution | — |
| CASE-midas-michigan | F2 | C | 3.4, 3.6 | 53,633 cases flagged as fraud between late 2013 and mid-2015; a state agency review reported 2016-12 found determinations wrong in 93 per cent of the reviewed cases that had been auto-adjudicated; auto-adjudication of potential fraud ceased 2015-08; a later review of 22,427 flagged and referred cases gave 44 per cent overturned in the agency's 2017 statement, while another account of the period gives 6,872 overturned at 47.5 per cent. A 2026-03 trade account attributes the 93 per cent to the state Auditor General over a roughly 22,000-case denominator; the Auditor General's own reporting on the system concerned penalty calculation | Michigan Unemployment Insurance Agency, US state benefits | 2013–2017 | 2016-12 to 2026-03 | Michigan Public 2016-12-16; Michigan UIA statement 2017-05-03; GovTech; Route Fifty 2026-03 (the misattributing account). Reused from the volume ledger. Placements here are the subset-denominator point (3.4) and the misattribution (3.6) | Three, named and dated, for the 93 per cent and the halt: Michigan Public 2016-12-16; the agency's own 2017-05-03 release (primary); GovTech trade reporting. The 2026-03 account is not counted toward the 93 per cent, which it misattributes |
| CASE-gartner-poc-2025 | M2 | C | 3.2, 3.5 | Forecast that at least 30 per cent of generative AI projects would be abandoned after proof of concept by end-2025, on poor data quality, inadequate risk controls, escalating costs or unclear business value; project cost put at $5m–$20m; underlying survey of business leaders fielded 2023-09 to 2023-11. **The horizon passed at the end of 2025 and no published retrospective scoring the forecast was located as at 2026-12** | Analyst forecast, global | survey 2023-09/11; forecast issued 2024-07 | 2024-07-29 | Gartner newsroom press release; search-index rendering of the primary release plus trade coverage 2024-08. Reused from the volume ledger and re-checked for a retrospective in this session. Placements: the three dates (3.2) and the expired-forecast lesson (3.5) | Every secondary account derives from the one press release: one attestation |
| CASE-gartner-agentic-2027 | M2 | C for the forecast; C for the self-selected poll; D for the vendor census | 3.5 | Forecast that over 40 per cent of agentic AI projects will be cancelled by end-2027; investment context from a January 2025 poll of 3,412 webinar attendees; estimate that only around 130 of thousands of vendors claiming agentic capability are genuine, method not published | Analyst forecast, global | poll 2025-01; forecast issued 2025 | 2025-06-25 | Gartner newsroom press release; search-index rendering plus trade reporting 2025-06/07. Reused from the volume ledger. Placement here is an open expiry and the separate grading of a forecast's basis | — |
| CASE-hypecycle-review | M2 | C (peer-reviewed review, but read only through listing renderings; subject outside this field) | 3.5 | Review of the hype-cycle model which compared the publisher's reported progression for three energy technologies — tidal power, integrated gasification combined cycle, photovoltaic generation — against their observed development and reported incongruences with the publisher's own reports | Academic, technology forecasting | 2016 | 2016, *Technological Forecasting and Social Change* 108:28–41 | Dedehayir and Steinert, "The hype cycle model: a review and future directions". **Publisher host unreachable**; RePEc and IDEAS listing renderings. Carried only as the one located instance of retrospective scoring, alongside a current unscored forecast | — |
| CASE-mckinsey-2025 | P1 | B, correlational | 3.6 | Survey, n=1,993 across 105 countries: roughly 6 per cent high performers, a category defined partly by attributing at least 5 per cent of earnings impact to AI; nearly three times as likely to have fundamentally redesigned individual workflows; defined human-validation processes among the top distinguishing factors. The circulating pairs 55/20 and 65/23 were not located in the publisher's own text and are carried as secondary [C] | Cross-sector, global | 2025 | 2025-11-05 | McKinsey, *The state of AI in 2025*. Reused from the volume ledger. Placement here is the outcome-defined category rule | — |
| CASE-dora-2025 | P1 | B | 3.6 | Structured survey, n≈5,000: AI amplifies the strengths of high-performing organisations and the dysfunctions of struggling ones; 90 per cent adoption; throughput improved year-on-year with instability as the counterweight. The "wrong thing faster" line belongs to earlier material from the same programme and was not confirmed in the 2025 report; the ~30 per cent low-trust figure appears only in third-party reviews [C, secondary] | Global, software delivery | 2025 | 2025-09 | DORA / Google Cloud, *State of AI-assisted Software Development 2025*. Reused from the volume ledger. Placement here is the corrected framing of a widely misquoted finding | — |
| CASE-deloitte-dewr | F1 | B | 3.6 | Report costing approximately AU$440,000 contained fabricated references and an invented quotation from a Federal Court judgment; partial refund agreed; a revised version removed more than a dozen false references and disclosed generative-model use; the department said the substance was retained | Deloitte / Department of Employment and Workplace Relations, Australian Commonwealth | 2025 | 2025-10 | Departmental statements and the revised report. Reused from the volume ledger. Placement here is the unopenable citation in the engineer's own deliverable | — |
| CASE-horizon-vol1 | F1 | A | 3.6 | Branch accounting data treated as authoritative in prosecutions; the published final-report volume covers human impact and redress and records that senior figures maintained the position that the data was always accurate. **No published inquiry finding on the system's technical mechanics exists**; the remaining volumes were unpublished at the time of writing | Post Office, UK retail/postal | 1999–2015 | 2025-07 (volume 1); status checked 2026-12 | Post Office Horizon IT Inquiry, Final Report Volume 1, and the Inquiry's publications listing. Reused from the volume ledger; search-index renderings for the status check. Placement here is the limit of what a source establishes | — |
| CASE-vendor-close-proposal | P5 | none — constructed | ART-601-03-A | A specimen vendor proposal built from the five claim shapes documented in the cases above, used as the rubric's worked example. **Constructed; composited from constraints documented in CASE-microsoft-field, CASE-gartner-agentic-2027, CASE-abridge-scribe and CASE-nanda-95.** Supports no assertion and is excluded from the case count | LEDGERWORKS sandbox | — | — | Constructed for this chapter | — |

## Handback note

**Counts.** Body text 5,026 words in six sections (873, 812, 871, 806, 786, 878). Twenty cases, plus one labelled constructed specimen excluded from the count: P1 ×7, M1 ×3, M2 ×3, F1 ×3, F2 ×2, P4 ×1, legal text (C12-exempt) ×1. Twelve are dated 2025-01 or later by work date; eleven are reused from the ledger with placement notes, nine are new. Three artefacts of three kinds, all usable as-is.

**Conflicts.** Three. CANON's instruction not to restate the canon pack collides with a unit whose content *is* the protocol; I taught the grades as decision rules with worked gradings and put the mechanics into the artefacts. The NANDA, Gartner, McKinsey and DORA evidence is written in its corrected form per C13.1 and C13.3. Third, and for the run's attention: C2a makes a preprint reporting controlled measurement Grade **B** until peer review or independent replication, yet the METR trial and Peng et al. are carried at **A** elsewhere in the run. I re-graded both to B under C12e. If A is intended, C2a needs amending; if B is intended, other volumes carry the inflation this unit teaches against.

**Unsupported claims.** No published retrospective scoring the 2024 proof-of-concept abandonment forecast exists; the search covered the publisher's newsroom listings, trade coverage 2024–2026 and web search. No study systematically scoring analyst AI forecasts against outcomes was located; the only one found reviews three energy technologies, in 2016. No independent replication outside the interested organisation was located for any conflicted trial. Both look like gaps in the public record. The Cui et al. quality caveat and the Peng et al. participant count are gaps in my retrieval: both rest on the programme's research record, not a primary I opened.

**Caution.** The Ontario twenty-vendor figure rests on one secondary summary; re-check when the report can be opened. Nothing in the unit is wrong or unteachable.

**Blocked hosts.** arxiv.org, economics.mit.edu, pubsonline.informs.org, auditor.on.ca, metr.org, anthropic.com, sciencedirect; pubmed.ncbi.nlm.nih.gov served a cookie wall. **pmc.ncbi.nlm.nih.gov resolved and served full text**, so the ambient-documentation study is a primary actually read; PMC is worth adding to C16a as a route to biomedical primaries.
