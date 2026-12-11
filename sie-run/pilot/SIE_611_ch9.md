# Chapter 9 — Regulatory mapping

> **Volume:** SIE 611 — The Determinism Boundary: Designing Probabilistic Capability into Deterministic Systems
> **Unit:** 9 of 12 · **Learning outcomes addressed:** LO1, LO2, LO5, LO6, LO7
> **Status:** draft, 2026-12-11

This chapter settles what three named instruments actually oblige, of whom, and
what a system must be able to produce to evidence each obligation. One is a
binding regulation with a commencement date, a penalty schedule and an
enforcing authority; one is a voluntary framework nobody enforces; one is a
certifiable management-system standard that obliges a documented process rather
than a working one. A practitioner who treats the three as "the regulations"
builds one record set and can evidence none of them. The chapter is organised
around the evidence a deployment must emit, with provisions mapped onto it, and
it reads the human-oversight provision closely enough to show that the
obligation it creates is a property of the deployment rather than of the
software. At the end of it you can classify an instrument by what it obliges,
decide whether a school function is in scope at all, and produce a mapping
table whose last two columns are checkable against a running system.

## 9.1 What each instrument obliges, and who can hold you to it

```yaml
id: SIE611-09-01
title: What each instrument obliges, and who can hold you to it
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-01-02, SIE611-08-06]
cases: [CASE-nist-airmf-voluntary (T1), CASE-nist-si-rmf-draft (T1, rule-making in progress, C12o exemption withheld), CASE-iso42001-renderings (S1), CASE-aia-deployer-regime (S1), CASE-ec-ai-act-standardisation (S1)]
artefact: ART-611-09-A
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

Three instruments, three kinds of thing. The distinction is the whole of this
section, because every later mapping row inherits it.

**A binding regulation.** Regulation (EU) 2024/1689 attaches obligations to
roles — provider and deployer — and it is enforced. Non-compliance with the
deployer obligations of Article 26 carries administrative fines "of up to EUR
15 000 000 or, if the offender is an undertaking, up to 3 % of its total
worldwide annual turnover for the preceding financial year, whichever is
higher" [A, Regulation (EU) 2024/1689 Art 99(4)(e), consolidated text read
2026-12-11]. The enforcing body is the national market surveillance authority,
which is also the recipient of a deployer's suspension notice under Article
26(5) and of the impact-assessment notification under Article 27(3). One
qualification matters for every school in the examples that follow: "Each
Member State shall lay down rules on to what extent administrative fines may
be imposed on public authorities and bodies established in that Member State"
[A, Art 99(8)]. A state school's financial exposure is therefore set by
national law and not by the regulation, and a mapping memorandum that quotes
the 3% figure at a public-authority deployer has overstated its own case.

**A voluntary framework.** The NIST AI Risk Management Framework is described
by its publisher as "intended to be voluntary, rights-preserving, non-sector
specific, and use-case agnostic", published 26 January 2023 as NIST AI 100-1
[B, publisher abstract page read 2026-12-11, abstract not full text]. Nobody
enforces it; no clause of it creates a duty; and its text could not be opened
on any route available here, so this chapter asserts nothing about its internal
structure, its functions or its subcategories. The specification names those
functions; this chapter does not inherit the naming, because the document that
would settle it is unreachable while the binding regulation is not — an
inversion of the usual expectation worth noticing. The publisher's own
programme page records a draft second edition released 9 December 2026, with
public comments invited until 8 February 2027 [A, publisher programme page read
2026-12-11]. That draft is registered here as rule-making in progress with the
statutory exemption expressly withheld: it is evidence of where a voluntary
regime is heading, not of an obligation anyone is under.

**A management-system standard.** ISO/IEC 42001:2023 is certifiable by a third
party, and it is paywalled — the publisher's host is refused by this
container's network policy, so the standard was not read at source. Three
renderings agree that clauses 4 to 10 carry the auditable requirements, that
Annex A carries 38 controls, and that an organisation documents a Statement of
Applicability recording which controls it includes and excludes. They disagree
on whether the controls group under nine objectives or ten, and two pages of
one publisher contradict each other on whether Annex A is normative [C, vendor
and consultancy renderings, 2025–2026]. Assert the agreeing parts, and teach
the disagreement as a fact about a field whose foundations it cannot read.

The consequence of the third category is the one practitioners miss. A
management-system standard obliges that a process exist, be documented and be
operated; it does not oblige that the process produce a correct outcome. That
is not a defect peculiar to certification: the binding regulation's own
quality-management article is built the same way. Article 17(1) requires a
provider to put a quality management system in place "documented in a
systematic and orderly manner in the form of written policies, procedures and
instructions", and its thirteen named aspects are "techniques, procedures and
systematic actions", examination and validation procedures "and the frequency
with which they have to be carried out", data-management procedures, an
accountability framework [A, Art 17(1), read 2026-12-11]. Not one of them names
an error rate. So the correct sentence about all three instruments is that they
oblige process, evidence and traceability, and that the measured performance of
a boundary design is demanded by none of them. That is why this programme
grades placements on measured error rates (SIE 611, unit 1) rather than on
conformity: conformity does not reach the question.

The last trap is the relation between the voluntary and the binding. Article
40(1) confers a presumption of conformity only on systems conforming to
"harmonised standards or parts thereof the references of which have been
published in the Official Journal of the European Union in accordance with
Regulation (EU) No 1025/2012" [A, Art 40(1)]. The Commission states the
corollary in its own words: "The application of standards remains voluntary.
Providers can choose any other framework to demonstrate their compliance with
the AI Act. However, harmonised standards referenced in the Official Journal of
the EU provide legal certainty" [A, Commission standardisation pages read
2026-12-11]. ISO/IEC 42001 is an international standard, not a European
harmonised one. A 42001 certificate is therefore evidence that a documented
management process was audited on a date. It is not a presumption of conformity
with the regulation, and a mapping table that treats it as one has
mis-stated the only thing certification is good for.

### Questions

1. **(applied)** For the MERIDIAN fee-ledger reconciliation assistant, write
   one row for each of the three instruments: what it obliges, of whom, who can
   hold the school to it, and what the school would show. Mark any cell you
   cannot fill from an instrument you have read.
2. **(evidence drill)** Grade this sentence and rewrite it in its supportable
   form: "Our AI management system is certified to ISO/IEC 42001, so our
   high-risk systems are presumed compliant with the AI Act."
3. **(judgement drill)** Your organisation can fund either a 42001
   certification or six months of engineering on the records a deployment emits,
   not both, with an Annex III commencement date twelve months away. Decide, and
   state what the loser of that choice costs you at an audit.

## 9.2 In scope, out of scope, and who decides

```yaml
id: SIE611-09-02
title: In scope, out of scope, and who decides
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-09-01, SIE611-01-02]
cases: [CASE-aia-classification (S1), CASE-ofqual-2020-standardisation (M1), CASE-epic-sepsis (P1)]
artefact: ART-611-09-A
outcome: LO1
durability: durable
review_by: 2028-06
```

Annex III point 3 names four education functions, not three. Read at source,
they are systems intended to be used "to determine access or admission or to
assign natural persons to educational and vocational training institutions at
all levels"; "to evaluate learning outcomes, including when those outcomes are
used to steer the learning process of natural persons"; "for the purpose of
assessing the appropriate level of education that an individual will receive or
will be able to access"; and "for monitoring and detecting prohibited behaviour
of students during tests" [A, Regulation (EU) 2024/1689 Annex III point 3(a)–(d),
read 2026-12-11]. The specification for this unit summarises the domain as
admission, assessment and proctoring, which drops point 3(c) entirely and drops
the steering clause inside 3(b). Both omissions matter: a system recommending
a set or a pathway is caught by 3(c) without evaluating anything, and one
feeding adaptive sequencing is caught by 3(b) even where no grade issues.

Being listed is not the end of the classification. Article 6(2) makes Annex III
systems high-risk; Article 6(3) withdraws that where the system "does not pose
a significant risk of harm to the health, safety or fundamental rights of
natural persons, including by not materially influencing the outcome of
decision making", and where one of four conditions holds: the system performs
"a narrow procedural task"; it is "intended to improve the result of a
previously completed human activity"; it detects decision-making patterns or
deviations and "is not meant to replace or influence the previously completed
human assessment, without proper human review"; or it performs "a preparatory
task to an assessment". The derogation is then taken back for one case: a
system in Annex III "shall always be considered to be high-risk where the AI
system performs profiling of natural persons" [A, Art 6(3), read 2026-12-11].

These four conditions are authority-level statements in legal dress. "A
preparatory task to an assessment" and "improve the result of a previously
completed human activity" describe the propose cell of the grid; "materially
influencing the outcome of decision making" describes what the propose cell
becomes when nobody inspects the proposal. The classification question and the
boundary placement are therefore one question asked by two professions — and
the grid is six cells, computation mode against authority level, Grade C as a
framework because the synthesis is this programme's proposal and no study has
validated it. The regulation supplies no threshold for material influence.

Who decides is the part a deployer gets wrong. "A provider who considers that
an AI system referred to in Annex III is not high-risk shall document its
assessment before that system is placed on the market or put into service",
is subject to the registration obligation of Article 49(2), and "shall provide
the documentation of the assessment" on request of national competent
authorities [A, Art 6(4)]. The determination belongs to the provider; the
consequences of it being wrong land on the school. So the derogation generates
a procurement requirement rather than a design one: ask for the Article 6(4)
assessment by name, and read which of the four conditions it claims. Article 6(5) required Commission guidelines on the article's practical
implementation, with "a comprehensive list of practical examples of use cases
of AI systems that are high-risk and not high-risk", no later than 2 February
2026 [A, Art 6(5)]. No primary for them was located; whether they exist is not
asserted here.

Provider claims about their own systems have a documented failure rate.
External validation of a proprietary sepsis model embedded in a clinical
records system reported a hospitalisation-level AUC of 0.63 across 38,455
hospitalisations, against a vendor-reported 0.76–0.83 [A, 2021, single US
academic health system; the vendor figures C, from the institution's release].
An Article 6(4) assessment is the same object: a supplier's statement about its
own product, which a deployer may read but has not verified.

The scope boundary also cuts the other way, and the strongest education case in
the public record is on the wrong side of it. In summer 2020 an English
awarding regulator standardised teacher-submitted grades with a method applied
to each subject within each centre: it retained the centre's ranking of
candidates and adjusted the grade profile using the centre's historical
performance and the current cohort's prior attainment. Calculated grades were issued on 13 August and
withdrawn on 17 August in favour of the higher of the two grades [B, 2020,
regulator's own evaluation published with method, conflicted]. That is a
deterministic statistical model. Whether it is an "AI system" within Article
3(1) — "a machine-based system ... that, for explicit or implicit objectives,
infers, from the input it receives, how to generate outputs such as
predictions, content, recommendations, or decisions" — is arguable, and it would
place in the deterministic column of the grid in any event. So the most
consequential education-grading failure on the record may sit outside the
instrument that names education as high-risk, while every consequence the
instrument is concerned with occurred. The obligation set is keyed to the
system's character. The harm is keyed to consequence. A boundary specification
that classifies only what the regulation classifies will miss the functions
that hurt people.

### Questions

1. **(applied)** Classify four MERIDIAN functions against Annex III point 3 and
   then against Article 6(3): the admissions ranking job, the grade-draft
   assistant writing to `grades`, the attendance anomaly flag, and the
   set-allocation recommender. For each, name the Annex III point or state why
   none applies, and name the derogation condition claimed or state why none is
   available.
2. **(case extension)** Take the 2020 standardisation method and change one
   variable: the centre's ranking is now produced by a language model from
   teachers' written comments. State what changes in the Annex III
   classification, in the Article 6(3) analysis, and in the cell of the grid.
3. **(diagnostic)** A supplier states that its system is not high-risk because
   it performs "a preparatory task". Which article governs, and which document
   must the deployer request? `print: drop`

## 9.3 Article 14 obliges a capability of the deployment, not a property of the software

```yaml
id: SIE611-09-03
title: Article 14 obliges a capability of the deployment, not a property of the software
reading_minutes: 9
with_questions: 14
prerequisites: [SIE611-09-01, SIE611-08-05, SIE611-01-05]
cases: [CASE-eu-aia-dual-control (S1), CASE-aia-deployer-regime (S1), CASE-cds-override (P1), CASE-metr-acceptance (P1), CASE-jeanselme-draft-replies (P1), CASE-pharmacist-verification (P1), CASE-hallucinated-citations (F3)]
artefact: ART-611-09-A
outcome: LO5
durability: durable
review_by: 2028-06
```

The instrument is weaker as engineering specification than its reputation
suggests. Article 14(1)
requires that high-risk systems "shall be designed and developed in such a way,
including with appropriate human-machine interface tools, that they can be
effectively overseen by natural persons during the period in which they are in
use" [A, Regulation (EU) 2024/1689 Art 14(1), read 2026-12-11]. Article 14(3)
permits discharge by measures "built, when technically feasible, into" the
system by the provider or by measures "appropriate to be implemented by the
deployer": the article contemplates from the outset that part of the duty is
organisational.

Article 14(4) is the operative list, and its grammar is the finding. The system
"shall be provided to the deployer in such a way that natural persons to whom
human oversight is assigned are enabled, as appropriate and proportionate" to:
understand its capacities and limitations and duly monitor it; "remain aware of
the possible tendency of automatically relying or over-relying on the output
produced by a high-risk AI system (automation bias)"; correctly interpret the
output; "decide, in any particular situation, not to use the high-risk AI
system or to otherwise disregard, override or reverse the output"; and
"intervene ... or interrupt the system through a 'stop' button or a similar
procedure that allows the system to come to a halt in a safe state" [A, Art
14(4)(a)–(e)].

Read that as a specification. Points (a), (b) and (c) are states of a person: no
build satisfies them and no test fails them. Points (d) and (e) name mechanisms, and mechanisms are cheap — a flag, a
column, a button. Article 14 therefore yields two deliverables and three
dispositions, and the dispositions belong to the deployment: to training, to
queue design, and to the organisation's willingness to let a person refuse. The regulation says as much. The deployer
"shall assign human oversight to natural persons who have the necessary
competence, training and authority, as well as the necessary support", and
those duties are "without prejudice to ... the deployer's freedom to organise
its own resources and activities for the purpose of implementing the human
oversight measures indicated by the provider" [A, Art 26(2) and 26(3)]. This is
the authority-level doctrine of this volume in legal form: oversight is a
property of the deployment, not of the component, and a well-built system
cannot discharge the obligation alone.

The measured record says the dispositions do not follow from the mechanisms. An
academic hospital measured a 73.3% override rate across allergy, drug-drug
interaction and duplicate-drug alerts [A, 2016–2018; retained as a structural
invariant, since it concerns behaviour in approval queues rather than a
technology generation]. In a controlled trial of
experienced developers on real issues in their own repositories, participants
accepted under 44% of generations — a rejection rate, not an inspection rate, a
distinction the provision never draws [B, 2025, preprint, controlled]. An
observational study of a draft-reply tool across 983,154 first responses found
adoption associated with an 8.6% increase in message turnaround time, while use
of a draft on a given message was associated with a 29.5% decrease, largest for
the simplest messages [B, 2023–2025, one US academic medical centre,
renderings]. The human remained in the
loop and the loop changed shape, which is what (a) to (c) cannot prevent. And where the duty to check was explicit, an estimated 712 court
decisions worldwide on improper generative-AI use in filings had been compiled
by December 2025, roughly 90% issued that year — one database, one attestation,
no denominator [C].

Dual control is the one clause that does specify a procedure, and it does not
reach this volume's domain. For systems in point 1(a) of Annex III, Article
14(5) requires that no action or decision be taken on the basis of the
identification "unless that identification has been separately verified and
confirmed by at least two natural persons with the necessary competence,
training and authority" [A, Art 14(5)]. Point 1(a) is remote biometric
identification; education is point 3. The strongest oversight clause in the
instrument therefore does not apply to a school, and a school that builds dual
verification does so under another duty or none. What a
second pair of eyes produces is also measured: of 2,405 documented pharmacist
interventions in one quarter, against roughly 155,649 inpatient orders, 66.5%
were documented inappropriately [A, 2020, single tertiary hospital]. The verification happened; the record of it did not.

So the provision creates an obligation that software cannot discharge, and the
architectural alternative this volume prefers has its own unresolved objection
(SIE 611, unit 8): a deterministic validator strong enough to refuse what
matters may have to encode the judgement the model was brought in to supply,
and no measured deployment exists in either direction. Article 14 names the
weaker of two unevidenced controls. What a system must be able to produce for
it is nonetheless definite: the interface artefacts; the mechanisms at (d) and (e); the information the assigned person
needs, traced to the instructions for use; and a record that each mechanism was
available and exercisable at the time of each output. The content of that
record, and what an auditor does with it, is the subject of unit 10.

### Questions

1. **(applied)** Specify the Article 14(4)(d) and (e) mechanisms for the
   MERIDIAN grade-draft assistant: where the override lives, who may exercise
   it, what the stop halts, what "a safe state" means for a part-written grade
   batch, and how long after an output the override remains available.
2. **(judgement drill)** Your provider's instructions for use discharge
   14(4)(b) with a training slide on automation bias. You observe an acceptance
   rate above 95% in the first month of live use. State what you do, what you
   can and cannot conclude from that rate, and who you tell.
3. **(discussion)** Is Article 14(4)(a)–(c) an obligation on the system at all,
   or only on the deployment? Argue both readings from the text of 14(3),
   14(4) and 26(2), and say which one a provider's technical documentation
   should be written against.
4. **(evidence drill)** A design document cites a measured 73.3% override rate
   as evidence that human oversight works. State what the figure establishes,
   what it does not, and what measurement would settle the question.

## 9.4 The impact assessment: who owes it, and what the system must emit to fill it

```yaml
id: SIE611-09-04
title: The impact assessment: who owes it, and what the system must emit to fill it
reading_minutes: 9
with_questions: 13
prerequisites: [SIE611-09-02, SIE611-09-03]
cases: [CASE-aia-deployer-regime (S1), CASE-aia-logging (S1), CASE-obermeyer-proxy (P1), CASE-temporal-drift-auroc (P1), CASE-ofqual-2020-standardisation (M1), CASE-rar-wrong-patient (M1), CASE-horizon-inquiry-vol1 (F1)]
artefact: ART-611-09-B
outcome: LO6
durability: durable
review_by: 2028-06
```

The impact assessment is owed by some deployers and not others, and the test is
the deployer's legal character, not the system's function. Article 27(1) binds,
before deploying a high-risk system under Article 6(2), "deployers that are
bodies governed by public law, or are private entities providing public
services", plus deployers of the Annex III 5(b) and (c) credit and insurance
systems, and it excepts systems used in the area at "point 2 of Annex III" [A,
Regulation (EU) 2024/1689 Art 27(1), read 2026-12-11]. A state school is caught; a private tutoring business deploying the same software may not be; the provider is never caught by this article at all, its analogous duties being those of Articles 9 and 17. A
memorandum promising to complete the assessment without naming the deployer's
legal character has skipped the first question.

The six fields read as a data requirement: "the period of time within which,
and the frequency with which" the system is intended to be used; "the categories of natural persons and
groups likely to be affected by its use"; "the specific risks of harm likely to
have an impact on" those categories, taking the provider's Article 13
information into account; "a description of the implementation of human
oversight measures, according to the instructions for use"; and the measures to
be taken if the risks materialise, "including the arrangements for internal
governance and complaint mechanisms" [A, Art 27(1)(a)–(f)]. The duty attaches
to first use, and an element that "has changed or is no longer up to date" must
be updated [A, Art 27(2)]. Results go to the market surveillance authority with
the filled-out template [A, Art 27(3)].

Three of those fields are measurements. Field (b) becomes a monitored quantity
the moment 27(2) bites, so the deployment must emit usage counts per function
and per cohort over time. Field (c) needs a cohort definition the record can
produce, which in MERIDIAN means reconciling two legacy identifier schemes
first. Field (d) needs per-group outcome
distributions, and here systems fail silently. A population-health
algorithm using health-care cost as a proxy for health need understated the
need of Black patients, because less is spent on their care at equal illness;
remedying the disparity would raise the share of Black patients receiving
additional help from 17.7% to 46.5% on the authors' estimate [B, 2019, US health
system, renderings; older than the currency window and retained because
target-variable mismatch is structural]. No record the system kept showed
that harm: it was visible only in a measurement nobody was obliged to take, and
field (d) is now the obligation to take it.

Field (e) is the Article 14 link, and it asks what the deployment does rather
than what the interface offers — override and stop records, not screenshots.
The update duty has a measured mechanism to point at: models left unchanged and
tested annually over a decade fell from AUROC 0.76 to 0.63 for inpatient
mortality and 0.70 to 0.61 for readmission [A, data 2009–2021,
Stanford-affiliated hospitals; structural]. "No longer up to date" is a
monitoring specification.

It can be done, and it has been. The 2020 grading evaluation
modelled the likelihood of a candidate receiving calculated grades three or
more grades below their centre assessment grades, clustering candidates within
centres. It found "no evidence that candidates'
socio-economic background, SEND status or the language spoken at home were
associated with the likelihood of receiving a three-grade gap", with small
effects for sex and ethnicity [B, 2020–2021, regulator's own evaluation,
conflicted].
Students arrive believing the opposite. The regulator also published figures against its own
model — teacher judgement higher in 39% of A level entries, 10.3% of candidates
three grades or more down in total — and stated the limit no template removes:
"it is impossible to know, for any individual candidate, whether the CAG or the
calculated grade more accurately reflected the grade that they would have
achieved ..." Without a reference standard the override can be counted, not
scored.

Two cautions for fields that invite numbers. A derived rate is marked
derived: an incidence of 58 wrong-patient orders per 100,000 is obtained by
dividing flagged retract-and-reorder events by that measure's positive
predictive value of 76.2% [B, measurement 2013, review to 2021]. And field (f) is the field the public record punishes hardest: the first volume of the Post Office Horizon
inquiry's final report, printed 8 July 2025, covers human impact and redress,
the volumes on the system's operation being unpublished, so no finding about its mechanics may be attributed
to the inquiry [A, 2025-07-08]. What it establishes is how an institution
treated people who disputed its records.

Keep the documents apart. The assessment is the deployer's and goes to the
authority; the technical documentation and the logging capability are the
provider's, and the logging article requires only that systems "shall
technically allow for the automatic recording of events (logs) over the
lifetime of the system", enumerating minimum log content solely for Annex III
point 1(a) systems [A, Art 12(1) and 12(3)]. For education the content is
derived from the purposes in Article 12(2), the deployer's duty to keep logs
"of at least six months" [A, Art 26(6)], and the provider's instructions.

### Questions

1. **(applied)** Fill fields (b), (c) and (d) of ART-611-09-B for the MERIDIAN
   set-allocation recommender, using only quantities MERIDIAN can emit today.
   List every field you cannot fill and the schema change each would need.
2. **(evidence drill)** A completed assessment states under field (d): "risk of
   bias: low, mitigated by human review". Grade it, say what measurement would
   be needed to support any entry in that field, and name the denominator.
3. **(case extension)** The 2020 evaluation found no candidate-level
   association with socio-economic background once centres were accounted for.
   Change one variable — the analysis is run without centre clustering — and
   state what the field (d) entry would then say and why both entries can be
   true of the same data.

## 9.5 The timetable, and the grade of a compliance claim

```yaml
id: SIE611-09-05
title: The timetable, and the grade of a compliance claim
reading_minutes: 8
with_questions: 13
prerequisites: [SIE611-09-01, SIE611-09-04]
cases: [CASE-aia-deployer-regime (S1), CASE-ec-ai-act-standardisation (S1), CASE-edri-omnibus-objection (position statement, rule-making in progress), CASE-fria-template-draft (rule-making in progress, C12o exemption withheld), CASE-fr-einvoicing-rejections (M1), CASE-extraction-accuracy-claims (P4), CASE-nist-si-rmf-draft (T1, grading reference)]
artefact: ART-611-09-C
outcome: LO7
durability: perishable-12m
review_by: 2027-12
```

The commencement date for everything in this chapter is twelve months away, and it has moved once already. As the consolidated text stands on 2026-12-11,
Article 113 provides that the Regulation "shall apply from 2 August 2026",
except that "Chapter III, Sections 1, 2, and 3, with the exception of Article
6(5), shall apply from: (i) 2 December 2027 as regards AI systems classified as
high-risk pursuant to Article 6(2) and Annex III; and (ii) 2 August 2028 as
regards ... Article 6(1) and Annex I" [A, Art 113(c), consolidated rendering
read 2026-12-11]. The rendering marks
both sub-points as not present before the amendment and gives the previous
113(c) as "Article 6(1) and the corresponding obligations ... shall apply from
2 August 2027": the article was restructured, not re-dated. Articles 12, 14,
17, 26 and 27 all sit in Chapter III Sections 2 and 3, so for a school the oversight duty, the deployer duties, the logging capability and the impact assessment commence together, on 2 December 2027.

What could not be verified is the amending instrument itself. The Official
Journal host answers HTTP 202 with a zero-byte body on every route tried, so
the amendment's own text was not opened and the identifier this programme's
canon carries for it is not asserted here. Corroboration arrives from the other
side: the Commission's own notice records the Act applying from 2 December 2026
to systems generating non-consensual sexually explicit content, which is what
the amended Article 113(a) provides [A, Commission pages read 2026-12-11]. The
deferral is contested rather than settled: a civil-society coalition published
a joint analysis in June 2026 opposing the reopening of the Act and, later, the
deferral of the Annex III duties to 2 December 2027 [C, search-index
renderings; the coalition's own host is refused here, so no quotation is
taken]. Teach the timetable as a political settlement
that has moved and may move again.

The standards position is unsettled on the Commission's own site. Its policy page states that a quality-management standard for AI Act purposes
entered public enquiry on 30 October 2025 and "was
published in the EU Official Journal as the Commission Implementing Decision
(EU) 2026/2274", designed for Article 17 compliance; its standardisation FAQ,
read the same day, says "the first harmonised standards are expected to be
published by CEN and CENELEC in 2026" and describes the referencing step as
still to come [A, both pages as published, read 2026-12-11]. The two do not
agree on whether any reference is yet in the Journal, and the implementing
decision could not be opened. State both; assert neither. The same FAQ records
the artefact a mapping exercise wants: a referenced harmonised standard "will
be accompanied by an annex which maps the legal requirements in the AI Act to
the clauses in the standard". Until then the mapping table in this chapter
carries the practitioner's own grade.

Two pieces of rule-making in progress bear on the artefacts here. Article 27(5)
requires the AI Office to "develop a template for a questionnaire, including
through an automated tool" [A, Art 27(5), as amended]; a draft notice and
template were reported in November 2026 with feedback open to 15 January 2027,
but no primary was located, so the draft's fields are not used [C, trade and
law-firm renderings]. The voluntary framework is in the same state, with a
draft second edition issued 9 December 2026. Both are registered at the tier
their final form would carry, with the statutory exemption withheld: a proposal
is evidence of where a regime is heading, not of an obligation anyone is under.

Grading, finally, and the pressure this unit exists to resist. That pressure is not to move a boundary; it is
to record the mapping as complete. A binding
instrument cited to its clause is Grade A for what is required and establishes
nothing about what is done: the says-who question survives the citation. A
certificate is evidence that an audit of a documented process occurred on a
date. A supplier's compliance claim with no clause mapping is Grade D and
supports no assertion. The structure is familiar: suppliers advertise 99%
extraction accuracy without stating whether the unit is the character, field,
document or batch, and on a twenty-field invoice a 99% field-level rate implies
roughly 82% of invoices fully correct [D, 2023–2026, vendor pages]. A compliance claim with no unit is the same object, and so is a deadline
figure: four circulating rejection rates for one national invoicing
mandate in September 2026 — from 23% on day one to 43.5% on 10 September — do
not reconcile and collapse to one attestation from one briefing [D, 2026-09].
Students will be offered such numbers for AI Act readiness within the year.

The residual-risk statement that follows is what management can act on: the provision, the evidence the deployment can produce today, the gap,
the date the gap must close against 2 December 2027, and the named owner. A row
with an empty "must be able to produce" cell is a row where nothing has been
built. What an external auditor then does with
those records — agent identity, model version, input provenance, approving
human, reversal record — is the subject of unit 10.

### Questions

1. **(evidence drill)** A supplier's datasheet states "EU AI Act compliant;
   ISO/IEC 42001 certified; aligned to the NIST AI RMF". Grade each of the
   three claims separately, say what each could establish at best, and write the
   three questions you would send back.
2. **(judgement drill)** It is March 2027. Your Annex III system will not emit
   per-cohort outcome distributions before December 2027, and the vendor's
   roadmap puts them in a release after that. Write the residual-risk statement
   for the governing body, including what you recommend doing with the function
   in the meantime.
3. **(applied)** Complete ART-611-09-C for the LEDGERWORKS accrual-drafting
   assistant and for one MERIDIAN function, and state for each which instrument
   you would cite first in a dispute and why.

## Artefacts

### ART-611-09-A — Obligation-to-evidence mapping table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the engineer accountable for the function, countersigned by the
person who holds the organisation's compliance obligation (a data protection
officer, company secretary or governance lead) and by the named refusal holder
**Usable as-is:** yes
**Feeds:** ART-611-09-B (every row whose evidence column names a measurement
becomes a field in the impact assessment), ART-611-09-C (the status column is
the rubric's first dimension), the audit-evidence design (SIE 611, unit 10),
the residual-risk statement in the Boundary Specification, and the individual
regulatory mapping memorandum.

One row per **provision**, not per instrument, and one table per **function**,
not per system. A provision that obliges nothing of this function is recorded
as such and kept: an absent row reads as an omission, a row marked "not
applicable, because" reads as work done.

```
Blank form — columns

1  INSTRUMENT and CLAUSE, with the edition or consolidation date and the date
   you read it
2  STATUS: binding | voluntary | management-system standard | rule-making in
   progress | harmonised standard referenced in the Official Journal
3  WHAT IT OBLIGES, in the provision's own verb (shall allow / shall assign /
   shall perform / shall keep). Quote, do not paraphrase
4  OF WHOM: provider | deployer | both | neither
5  ENFORCEABLE BY WHOM, and with what consequence
6  WHAT THE SYSTEM MUST BE ABLE TO PRODUCE (an artefact, a record, a number,
   or NOTHING — "nothing" is a legitimate entry and must be written)
7  WHERE THAT RECORD LIVES: store, retention period, and whether the principal
   whose actions it records can write it
8  EVIDENCE WE CAN PRODUCE TODAY, and the gap
9  DATE THE GAP MUST CLOSE, derived from column 1's commencement
10 GRADE of this row's citation (A for a clause read at source; lower, with
   the route named, for anything read second-hand)
```

Worked example — MERIDIAN grade-draft assistant, which drafts `grades` rows
from marked work for a teacher to commit. Mapping of 2026-12-11.

| Clause | Status | Obliges | Of whom | Enforced by | System must produce | Record lives | Today / gap | Close by | Grade |
|---|---|---|---|---|---|---|---|---|---|
| Annex III 3(b) | binding | classification only: evaluating learning outcomes | — | — | nothing; it fixes the regime | — | classified | — | A |
| Art 6(3)–(4) | binding | provider documents a non-high-risk assessment | provider | national competent authority on request | the supplier's assessment, held by us | procurement file | not requested | 2027-03 | A |
| Art 14(4)(d) | binding | person "enabled ... to disregard, override or reverse" | provider, with deployer measures | market surveillance authority | an override mechanism, and an event per use | `grade_override`, retained per records schedule, not writable by `svc_grade_draft` | mechanism built; events not emitted | 2027-06 | A |
| Art 14(4)(e) | binding | stop "to a halt in a safe state" | provider, with deployer measures | market surveillance authority | a stop flag read per batch, and a defined safe state for a part-written batch | `feature_flags`; drill record | flag exists; safe state undefined for part-written batches | 2027-06 | A |
| Art 14(4)(a)–(c) | binding | person enabled to understand, interpret, and remain aware of automation bias | deployer, on provider information | market surveillance authority | **nothing the software can emit**; instructions for use, training record, queue design | training register (not a system record) | instructions received; no training register | 2027-09 | A |
| Art 26(2) | binding | assign oversight to persons with competence, training, authority, support | deployer | market surveillance authority | a named person per function, with a deputy | authority schedule | named; no deputy | 2027-06 | A |
| Art 26(6) | binding | keep logs "of at least six months" | deployer | market surveillance authority | retention of the automatically generated logs | log store; retention 7 years per records schedule | met | — | A |
| Art 27(1)(d) | binding | assess specific risks of harm to identified groups | deployer, if a public-law body | market surveillance authority | per-group outcome distributions over committed grades | analytics store, derived from `grades` + `students` | cannot produce: two ID schemes unreconciled | 2027-06 | A |
| Art 12(1) | binding | "shall technically allow for the automatic recording of events (logs)" | provider | market surveillance authority | log capability; no content list for this domain | provider's | capability present; content unspecified | 2027-06 | A |
| ISO/IEC 42001 Annex A | management-system standard | a documented control set and Statement of Applicability | the organisation, if certified | certification body | documents, not system records | management-system file | not certified | n/a | C (renderings only) |
| NIST AI RMF | voluntary | nothing | — | nobody | nothing | — | n/a | n/a | B (abstract page) |

The finding of the exercise, which is the one students should be able to
reproduce: of eleven rows, two oblige nothing a system can emit, one obliges a
measurement the schema cannot currently support, and the only row the
organisation can evidence today is the retention period it was already keeping
for another reason.

**When not to use this.** Do not use it as a compliance opinion: it records
what provisions oblige and what evidence exists, and says nothing about whether
an authority would be satisfied. Do not fill column 1 from a brief, a summary
or a secondary explainer — a clause number that has not been read at source is
a lead, and this programme has recorded both a mis-titled control and a moved
commencement date reaching chapters that way. And do not use it for a function
whose classification is unsettled: finish ART-611-09-C first, or the table will
assert a regime that may not apply.

### ART-611-09-B — Fundamental-rights impact assessment record

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the deployer's accountable officer for the affected service (in
a school, the head or an assistant head), with the engineer accountable for
each measurement field named beside it
**Usable as-is:** yes, with the caveat below
**Feeds:** the notification to the market surveillance authority; ART-611-09-A
(each unfillable field is a gap row); the data protection impact assessment,
by cross-reference; the residual-risk statement.

Built from the provision, field by field, because the template the AI Office is
required to develop was in draft and unreadable here. **When that template is
adopted, re-base this form on it and keep this version as the working record of
what the provision itself asked for.**

```
Blank form

0  Deployer and legal character (body governed by public law / private entity
   providing public services / neither — and the reason)
   0a If "neither", stop: record why no assessment is owed, and date it
1  (a) Processes in which the system will be used, by name
2  (b) Period and frequency of intended use
   2b MEASURED: uses per function per month, per cohort      [source: ____ ]
3  (c) Categories of natural persons and groups likely to be affected
   3b The record that enumerates each category               [source: ____ ]
4  (d) Specific risks of harm to each category at 3, with the provider's
       Article 13 information taken into account
   4b MEASURED: outcome distribution per category, with interval
                                                             [source: ____ ]
   4c The measurement that would falsify entry 4
5  (e) Implementation of human oversight measures, per the instructions for use
   5b MEASURED: overrides, refusals and stop activations per period
                                                             [source: ____ ]
6  (f) Measures on materialisation: internal governance, and the complaint
       mechanism, with the route by which an affected person reaches a human
       who can reverse the record
7  Update trigger: what change to fields 1–6 obliges a revision, and who checks
8  Cross-references into the data protection impact assessment
9  Date performed, date notified, authority notified, and the person who signed
```

Worked example — MERIDIAN set-allocation recommender, assessment of 2026-12:

| Field | Entry |
|---|---|
| 0 | maintained school, body governed by public law: assessment owed |
| 1 | annual set allocation for mathematics, years 7–9 |
| 2 | once per year per cohort, plus ad-hoc moves; **2b** 3 runs, 612 pupils (2026) |
| 3 | pupils in years 7–9; subgroups: SEND register, free-school-meal eligibility, English as an additional language, looked-after children |
| 3b | `students` joined to the SEND and eligibility registers — **blocked: duplicate records across two legacy ID schemes make the counts unreliable** |
| 4 | risk that attainment proxies in the training data encode prior setting decisions, so the recommender reproduces last year's allocation and the pupil's set becomes a property of their first set |
| 4b | **cannot produce**: no per-subgroup distribution of recommended against final set exists |
| 4c | recommended-set distribution per subgroup against the distribution of a blind re-allocation by a teacher panel on the same evidence |
| 5 | teacher may accept, amend or reject each recommendation; head of department signs the final list; **5b** amendments 41% of recommendations, rejections 6%, stop never exercised |
| 6 | guardian may request a review in writing; review by head of department within 10 school days; reversal recorded as an amendment with the original retained; **no route exists for a pupil to object without a guardian** |
| 7 | change of cohort size by more than 10%, change of model or prompt, any schema change to `grades` or `attendance`, annually in any case; checked by the engineer named at 4b |
| 8 | sections 3 and 5 of the school's existing assessment for the pupil record |
| 9 | performed 2026-12-04; not yet notifiable, as the duty commences 2027-12-02 |

**When not to use this.** Do not use it where the deployer is not within
Article 27(1): completing it anyway creates a document an authority may read as
an admission about the deployer's character, and the effort belongs in
ART-611-09-A instead. Do not use it as a data protection impact assessment —
the instruments overlap and the regulation permits cross-referencing, which is
not the same as substitution. And do not accept an entry at field 4 that names
a risk without naming, at 4c, the measurement that would show it absent; that
pairing is the only thing in the form that resists a fluent answer.

### ART-611-09-C — Instrument-status and compliance-claim rubric

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-11
**Owner role:** the assessor — in teaching, the moot-court panel; in practice,
whoever signs the procurement or the mapping memorandum
**Usable as-is:** yes
**Feeds:** ART-611-09-A (a claim scoring 0 on dimension 1 cannot populate a
status cell), the moot-court submission, the evidence-grading protocol
(SIE 611, unit 1), and the procurement file.

Score each dimension 0, 1 or 2. **A claim scoring 0 on any dimension supports
no assertion, whatever its total.**

| # | Dimension | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Instrument identified and classified | "the regulations", or no instrument named | instrument named, status not stated | instrument, clause, edition or consolidation date, and status (binding / voluntary / management-system / in progress) |
| 2 | What it obliges | paraphrase in the claimant's words | the provision's verb, uncited | quoted to the clause, read at source, with the date read |
| 3 | Of whom, and enforceable by whom | unstated | role named | role, enforcing body, and consequence |
| 4 | Evidence offered | assertion, badge or certificate alone | a document | a record the system emits, identified by store and field |
| 5 | What the claim does not establish | not addressed | acknowledged generally | stated precisely, including that conformity is not performance |
| 6 | Grade of the claim under the protocol | ungraded | graded, no route | graded, with the route and any conflict named |

Worked example — three claims about the same LEDGERWORKS accrual-drafting
assistant, scored 2026-12:

| Claim | 1 | 2 | 3 | 4 | 5 | 6 | Verdict |
|---|---|---|---|---|---|---|---|
| "AI Act compliant" (supplier datasheet) | 0 | 0 | 0 | 0 | 0 | 0 | Grade D; supports nothing. Send back: which instrument, which clauses, and for which role? |
| "ISO/IEC 42001 certified" (supplier, certificate attached) | 2 | 1 | 2 | 1 | 0 | 1 | A documented management process was audited on a date. No presumption of conformity; dimension 5 is the failure |
| "Article 14(4)(d) discharged: override present, events emitted to `je_override`, retained 7 years, not writable by the posting principal" (our own mapping row) | 2 | 2 | 2 | 2 | 2 | 2 | Supports the assertion for what the clause requires of the system; says nothing about whether anyone exercises it |

**When not to use this.** It does not score legal advice and does not decide
whether a system is high-risk — that is the Annex III and Article 6(3) analysis,
and this rubric only records how well the answer is evidenced. Do not use it on
a claim about measured performance; use the evidence-grading protocol, since a
performance claim with a conformity citation attached is the defect the rubric
is most often brought in to bless.

## Assessment notes

**9.1 Q1 (applied).** A good answer puts "nothing" or "no obligation" in cells
rather than leaving them blank, distinguishes the row that binds the school as
deployer from the rows that bind the supplier, and notices that the fee-ledger
assistant is probably not an Annex III function at all, so the binding column
is thin and the standards columns are voluntary. The strongest answers say what
would change the classification.

**9.1 Q3 (judgement drill).** Look for a decision made on who can hold the
organisation to what. Certification is enforceable by a certification body
against a documented process; the deployer duties are enforceable by a market
surveillance authority against the deployment, and commence on a fixed date.
A good answer also prices the thing it declines: the certificate is what a
procurement counterparty will ask for, and an answer that ignores that cost
has not understood why the pressure exists.

**9.2 Q1 (applied).** Four functions, four different answers, and credit for
naming the point rather than the area: 3(a) for admissions, 3(b) for the
grade-draft assistant, 3(c) for set allocation, and — the discriminating
judgement — no Annex III point for attendance anomaly detection unless it is
used to monitor prohibited behaviour during tests. On Article 6(3), the best
answers notice that the derogation conditions describe authority levels, that
profiling removes the derogation outright, and that the determination is the
provider's to document.

**9.2 Q2 (case extension).** The classification analysis should barely move:
the function is unchanged and the Annex III point is unchanged. What changes is
the computation mode, the cell, and the evidence the design must produce — plus
the Article 3(1) question, which now has an easy answer where before it had a
hard one. An answer that says the system "becomes high-risk" has misread
Article 6(2).

**9.3 Q1 (applied).** The discriminating content is the safe state for a
part-written batch and the expiry of the override. A good answer makes the stop
readable without a release, defines the safe state as a committed-or-discarded
boundary rather than a pause, and states who holds the refusal, with a deputy.
Weak answers specify a button and stop.

**9.3 Q2 (judgement drill).** A high acceptance rate is consistent with a good
model and with an unread queue, and nothing in the rate separates them. Look
for an answer that proposes a measurement rather than an inference —
seeded-error injection, sampled re-review, time-on-task — and that identifies
the provider notification duty under Article 26(5) as a live question rather
than a formality.

**9.3 Q3 (discussion).** Both readings are defensible and the field has not
settled it. The provider-side reading rests on 14(4)'s "shall be provided to
the deployer in such a way that", which is a duty on how the system is
supplied; the deployment-side reading rests on 14(3)(b) and 26(2)–(3). The
answer that earns most credit names the practical consequence: whichever
reading is taken, the technical documentation must state what the provider
assumes the deployer will do, or neither party holds the obligation.

**9.4 Q1 (applied).** Expect field 3b to fail on MERIDIAN's two identifier
schemes and field 4b to fail for want of per-subgroup outcome data. The answer
should treat both as schema work with a date, not as drafting problems, and
should notice that field (b) becomes a monitoring requirement through the
update duty rather than through its own words.

**9.4 Q3 (case extension).** Both entries are true of the same data: the
unclustered analysis would show an association, because centres differ and
candidates are not randomly distributed across centres. A good answer explains
that the clustered model answers "for two candidates at the same centre" and
the unclustered one answers "for two candidates in the country", and that the
impact assessment needs whichever question matches the decision being made.

**9.5 Q1 (evidence drill).** Three claims, three different statuses, and the
expected answer grades them separately: D for the first, a process-audit fact
for the second, and nothing at all for the third, since alignment with a
voluntary framework is unenforceable by anyone. The three questions sent back
should ask for clauses, for the role the supplier claims to discharge, and for
the records the system emits.

**9.5 Q2 (judgement drill).** The decision is whether to keep a function whose
impact assessment cannot be completed on time. Strong answers name an interim
placement — the recommender demoted to propose with per-decision human
authorship, or withdrawn for the affected cohort — state the residual risk in
records and pupils rather than in risk scores, and put a named owner and a date
against the schema work. An answer that proposes to document the gap and
proceed without changing the placement has not stated a residual risk; it has
restated the gap.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Notes / attestation chain |
| CASE-aia-classification | S1 | A for the text as published, consulted 2026-12-11; nothing about what is done | Annex III point 3 lists four education functions: systems to "determine access or admission or to assign natural persons to educational and vocational training institutions at all levels"; to "evaluate learning outcomes, including when those outcomes are used to steer the learning process"; "for the purpose of assessing the appropriate level of education that an individual will receive or will be able to access"; and "for monitoring and detecting prohibited behaviour of students during tests". Article 6(2) makes Annex III systems high-risk. Article 6(3) withdraws that where the system "does not pose a significant risk of harm ... including by not materially influencing the outcome of decision making" and one of four conditions holds — "a narrow procedural task", intended "to improve the result of a previously completed human activity", detecting decision-making patterns or deviations and "not meant to replace or influence the previously completed human assessment, without proper human review", or "a preparatory task to an assessment" — but a system "shall always be considered to be high-risk where the AI system performs profiling of natural persons". Article 6(4) obliges a provider claiming the derogation to document its assessment before placing on the market, registers it under Article 49(2), and requires the documentation on request. Article 6(5) required Commission guidelines with practical examples no later than 2 February 2026. Article 3(1) defines an AI system as "a machine-based system ... that, for explicit or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions" | EU / legislature | 2024, as amended | 2024, OJ; consolidated rendering read 2026-12-11 | Regulation (EU) 2024/1689, Annex III point 3 and Articles 3(1), 6(2)–(5), read in full at `artificialintelligenceact.eu/annex/3/` and `/article/6/`; **a secondary rendering of a primary instrument**, the only route this container has for EU law, the Official Journal host answering HTTP 202 with zero bytes | **New.** S1 at Grade A for the text as published; exempt from the density count and the placement ceiling (C12o, C12i). Registered as a key distinct from this volume's other AI Act keys and grouped by obligation object — scope and classification — with every clause listed so a later chapter does not register them separately; under C12d these are placements of one source document, and the density count takes none of them. Annex III point 3 carries no amendment marker in the rendering, so the education entries are unchanged by the 2026 amendment. **Correction to this unit's specification:** it summarises the domain as admission, assessment and proctoring, which omits point 3(c) and the steering clause of 3(b). Placements: 9.2 (the four entries, the derogation as an authority-level statement, and the provider's determination) |
| CASE-aia-deployer-regime | S1 | A for the text as published, consulted 2026-12-11; nothing about what is done | The deployer and enforcement regime read at source. Art 26(2): deployers "shall assign human oversight to natural persons who have the necessary competence, training and authority, as well as the necessary support". Art 26(3): those duties are without prejudice to "the deployer's freedom to organise its own resources and activities for the purpose of implementing the human oversight measures indicated by the provider". Art 26(5): monitor on the basis of the instructions, inform the provider and the market surveillance authority of a risk within Art 79(1) "without undue delay", and "suspend the use of that system". Art 26(6): keep the automatically generated logs "for a period appropriate to the intended purpose ... of at least six months". Art 26(11): inform natural persons subject to decisions made or assisted by an Annex III system. Art 27(1)(a)–(f), 27(2)–(5): the impact assessment, its six fields, its scope (bodies governed by public law, private entities providing public services, and Annex III 5(b)–(c) deployers, excepting Annex III point 2), the first-use and update duties, notification to the market surveillance authority, the data protection overlap, and the AI Office template. Art 17(1): a provider's quality management system "documented in a systematic and orderly manner in the form of written policies, procedures and instructions", with thirteen named aspects, all of them process. Art 40(1): presumption of conformity only from harmonised standards "the references of which have been published in the Official Journal". Art 99(3)–(4) and (8): fines up to EUR 35 000 000 or 7% for Article 5 breaches, up to EUR 15 000 000 or 3% of total worldwide annual turnover for breaches of deployer obligations under Article 26, and Member States deciding "to what extent administrative fines may be imposed on public authorities". Art 113: application from 2 August 2026, with Chapter III Sections 1–3 applying from 2 December 2027 for Annex III systems and 2 August 2028 for Annex I | EU / legislature | 2024, as amended 2026 | 2024, OJ; consolidated rendering read 2026-12-11 | Regulation (EU) 2024/1689, Articles 17, 26, 27, 40, 99 and 113, read in full at `artificialintelligenceact.eu/article/<n>/`; secondary rendering of a primary instrument, with the rendering's amendment markers (new / not present before the amendment) relied on for Articles 27(4), 27(5), 99 and 113 | **New.** S1, Grade A for the text as published; exempt from the density count and the ceiling. One source document under C12d, grouped by obligation object; the clauses are listed so later chapters can cite them without re-registering. **The amending instrument itself was not opened** — the Official Journal host returns HTTP 202 with zero bytes on every route — so the amendment is cited as the consolidated rendering shows it, and the identifier the canon carries for the amending regulation is not asserted. Placements: 9.1 (three kinds of obligation, penalties, presumption of conformity), 9.3 (26(2), 26(3)), 9.4 (Art 27 in full, 26(6)), 9.5 (Art 113, Art 27(5)) |
| CASE-eu-aia-dual-control | S1 | A for the text as published, consulted 2026-12-11; nothing about what is done | Art 14 read in full this session, extending the ledger's row. 14(1): systems "shall be designed and developed in such a way, including with appropriate human-machine interface tools, that they can be effectively overseen by natural persons during the period in which they are in use". 14(3): oversight ensured through measures "built, when technically feasible, into" the system by the provider or measures "appropriate to be implemented by the deployer". 14(4): the system shall be provided so that assigned persons "are enabled, as appropriate and proportionate" to understand capacities and limitations, to "remain aware of the possible tendency of automatically relying or over-relying on the output ... (automation bias)", to correctly interpret the output, to "decide, in any particular situation, not to use ... or to otherwise disregard, override or reverse the output", and to "intervene ... or interrupt the system through a 'stop' button or a similar procedure that allows the system to come to a halt in a safe state". 14(5): for Annex III point 1(a) only, separate verification by at least two natural persons | EU / legislature | 2024 | 2024, OJ; read at source 2026-12-11 | Regulation (EU) 2024/1689 Art 14(1)–(5), read in full at `artificialintelligenceact.eu/article/14/` | Reused from the ledger and extended: the ledger carried 14(4)(d), 14(4)(e) and 14(5); 14(1), 14(2), 14(3) and 14(4)(a)–(c) are read here for the first time in this volume. S1, exempt from the density count and the ceiling (C12o). The article carries **no amendment marker** in the rendering, so only its commencement moved. Placement: 9.3 (the provision as engineering specification, and the finding that three of its five limbs are states of a person) |
| CASE-aia-logging | S1 | A for the text as published, consulted 2026-12-11; nothing about what is done | Art 12 read in full this session. 12(1): systems "shall technically allow for the automatic recording of events (logs) over the lifetime of the system". 12(2): logging capabilities shall enable recording of events relevant for identifying a risk within Art 79(1) or a substantial modification, for post-market monitoring under Art 72, and for the deployer's monitoring under Art 26(5). 12(3): a minimum content list — period of each use, reference database, matching input data, and the identification of the natural persons involved in verification under Art 14(5) — **applies only to Annex III point 1(a) systems** | EU / legislature | 2024 | 2024, OJ; read at source 2026-12-11 | Regulation (EU) 2024/1689 Art 12, read in full at `artificialintelligenceact.eu/article/12/` | Reused from the ledger and extended: 12(2) and the scope limitation in 12(3) are new to this volume. S1, exempt from the density count and the ceiling (C12o); the ledger's earlier exhaustion mark on this key does not survive C12o. The 12(3) limitation is the chapter's sharpest engineering finding about record content and is deliberately left for unit 10 to build on. Placement: 9.4 (the regulation specifies log content for biometric identification and not for education) |
| CASE-ec-ai-act-standardisation | S1 | A for the pages as published, consulted 2026-12-11; D for any inference about compliance | The Commission's own standardisation pages. The standardisation request to CEN and CENELEC covers ten areas: risk management, governance and quality of datasets, record keeping, transparency, human oversight, accuracy, robustness, cybersecurity, quality management, conformity assessment. "The application of standards remains voluntary. Providers can choose any other framework to demonstrate their compliance with the AI Act. However, harmonised standards referenced in the Official Journal of the EU provide legal certainty." A referenced harmonised standard "will be accompanied by an annex which maps the legal requirements in the AI Act to the clauses in the standard", and the presumption of conformity "shifts the regulatory burden of proof on public authorities to disprove conformity". The policy page states that prEN 18286, a quality management system for EU AI Act regulatory purposes, entered public enquiry on 30 October 2025 and "was published in the EU Official Journal as the Commission Implementing Decision (EU) 2026/2274"; **the FAQ on the same domain, read the same day, says "the first harmonised standards are expected to be published by CEN and CENELEC in 2026" and describes the Official Journal referencing as still to come.** A news notice on the same site records the Act applying from 2 December 2026 to AI systems generating non-consensual sexually explicit content | European Commission / EU executive | 2025–2026 | pages read 2026-12-11 | `digital-strategy.ec.europa.eu/en/policies/ai-act-standardisation` and `/en/faqs/understanding-standardisation-ai-act`, read in full at source; **newly confirmed reachable host** | **New.** S1 as a regulator's published guidance, Grade A for the pages' content on the date read and for nothing else. The two pages **do not agree** on whether any harmonised standard is yet referenced in the Official Journal; the implementing decision could not be opened, and neither position is asserted (C12h). Exempt from the density count and the ceiling. Placements: 9.1 (standards remain voluntary; presumption of conformity), 9.5 (the inconsistency, and the mapping annex) |
| CASE-iso42001-renderings | S1 | C — the standard itself was not read; `www.iso.org` is refused by this container's network policy | Three renderings of ISO/IEC 42001:2023 agree that clauses 4 to 10 carry the auditable requirements, that Annex A carries **38 controls**, and that an organisation documents a Statement of Applicability recording the inclusion and exclusion of those controls. They **disagree** on whether the controls group under nine control objectives or ten, and two pages of one publisher contradict each other on whether Annex A is normative | ISO/IEC / international standardisation | 2023 publication; renderings 2025–2026 | renderings retrieved 2026-12-11 | Vendor, consultancy and certification-body renderings only. The standard is paywalled and the publisher's host refused this container | **New.** Tier S1 under C12o, which names ISO/IEC 42001 among the standards catalogues an organisation can be held to by someone other than its supplier — here, a certification body. **Grade C, not A**, because only renderings were read: tier and grade are independent (C12j). Only the agreeing parts are asserted, and the disagreement is taught as a fact about the field's access to its own foundations (C12ac, C14.7). Exempt from the density count. Placement: 9.1 |
| CASE-nist-airmf-voluntary | T1 | B from the publisher's abstract and programme pages, consulted 2026-12-11; not read from the framework text | The NIST AI Risk Management Framework, NIST AI 100-1, published 26 January 2023, author Elham Tabassi, whose publisher abstract states that "the goal of the AI RMF is to offer a resource to the organizations designing, developing, deploying, or using AI systems" and that "The Framework is intended to be voluntary, rights-preserving, non-sector specific, and use-case agnostic". The programme page calls it "a set of guidelines for voluntary use" developed "through an open and consensus-driven process", with a companion Playbook, Roadmap and Crosswalk | NIST / US federal standards agency | 2023 | 2023-01-26 | `www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10` and `www.nist.gov/itl/ai-risk-management-framework`, read at source 2026-12-11. **The framework text could not be opened on any route:** `nvlpubs.nist.gov` has no DNS, `airc.nist.gov` and `tsapps.nist.gov` are refused with HTTP 403 | **New.** T1 rather than S1: it is voluntary guidance that no party other than the adopter holds the adopter to, which fails C12o's test, so it carries no exemption and counts in the density. **Grade B from the abstract, not A from the text** (C16p), and the chapter accordingly asserts nothing about the framework's functions, categories or subcategories; the specification's naming of them is not inherited. One oddity recorded and not resolved: the programme page's prose renames the framework throughout as a "Super Intelligence Risk Management Framework" while the publication record keeps AI RMF 1.0 / NIST AI 100-1. Placement: 9.1 |
| CASE-nist-si-rmf-draft | T1 | A for the announcement as published on the publisher's page, consulted 2026-12-11; the draft text was not read | The publisher's programme page records a draft second edition of the framework released **9 December 2026**, "the first update to the 2023 AI RMF", responding to a July 2025 federal AI action plan and to community feedback, with public comments solicited **before 8 February 2027** and a webinar on 15 December 2026. The draft is identified on the page as a NIST special publication initial public draft | NIST / US federal standards agency | 2026-12-09 | 2026-12-09 | `www.nist.gov/itl/ai-risk-management-framework`, read at source 2026-12-11; the draft document itself sits on `nvlpubs.nist.gov`, which has no DNS here | **New.** Registered under C12x: rule-making in progress, at the tier its final form would carry (T1, since the final form is voluntary), **with the C12o exemption expressly withheld**, so it counts in the density and against the ceiling. Evidence of where a voluntary regime is heading and of no obligation anyone is under. Placements: 9.1 (a voluntary framework in revision); referenced in grading at 9.5, not a placement (C12k) |
| CASE-ofqual-2020-standardisation | M1 | B, conflicted — the regulator's own instrumented evaluation, published with method, consulted 2026-12-11 | Summer 2020 English A level awarding. Examinations were cancelled; centres submitted a centre assessment grade (CAG) and a rank order per subject, each set "signed off by two teachers" with a head-of-centre declaration. A standardisation method applied per subject within centre retained the centre's ranking and adjusted the grade profile using the centre's historical performance and the cohort's prior attainment; cohorts under five candidates were exempt and cohorts of five to 15 received "a linear weighting". Calculated grades were issued 13 August 2020 and, "as a result of the lack of public confidence", on 17 August the regulator instructed awarding bodies to award the higher of the CAG and the calculated grade. Measured: the calculated grade equalled the CAG for 59% of A level entries, was higher in just over 2%, and was lower than teacher judgement in 39%; 68% of candidates saw at least one subject upgraded; 10.3% of candidates received calculated grades three or more grades below their CAGs in total. Multilevel modelling found "no evidence that candidates' socio-economic background, SEND status or the language spoken at home were associated with the likelihood of receiving a three-grade gap", with small effects for sex and for Asian and British Asian candidates (15.7% predicted for a white female candidate at the median centre, 14.5% for a male). The report states: "it is impossible to know, for any individual candidate, whether the CAG or the calculated grade more accurately reflected the grade that they would have achieved had examinations gone ahead" | Ofqual, with Ofsted and the Department for Education / education regulation, England | 2020, with analysis to 2021 | 2021-08-02 (updated) | **Primary read in full** at `www.gov.uk/government/publications/evaluation-of-centre-assessment-grades-and-grading-gaps-in-summer-2020/grading-gaps-in-summer-2020-who-was-affected-by-differences-between-centre-assessment-grades-and-calculated-grades`, read 2026-12-11; authors Noden, Rutherford, Zanini, Stratton and Bowsher-Murray | **New.** M1 at Grade B: the regulator's own instrumented measurement published with method, hence B rather than A, and `, conflicted` because the publisher is evaluating its own model. The C12g credibility test passes — the figures that are bad for the publisher (39%, 10.3%) are in its own executive summary. Older than the 24-month window and retained as a structural case, with current material alongside: the mechanism is a standardisation decision taken against an absent reference standard, which does not age. Two placements, different aspects: 9.2 (classification — a deterministic model in the named high-risk domain, where Article 3(1) is arguable) and 9.4 (impact-assessment fields (c) and (d) done, and the absence of a reference standard for scoring an override) |
| CASE-epic-sepsis | P1 | A — peer-reviewed external validation, primary read in an earlier chapter of this volume | External validation of a proprietary sepsis prediction model embedded in a clinical records system: hospitalisation-level AUC 0.63 (95% CI 0.62–0.64) across 27,697 patients and 38,455 hospitalisations, against a vendor-reported AUC of 0.76–0.83 | Michigan Medicine / healthcare, US | 2018–2021 | 2021-06-21 | Wong et al., *JAMA Internal Medicine* 181(8):1065–1070, read in full through the PubMed Central record in an earlier chapter | Reused from the ledger; not re-retrieved. The vendor figures are Grade C, from the institution's release. Used narrowly here: a supplier's statement about its own system's performance is a claim, which is the same object as an Article 6(4) classification assessment the deployer inherits. Placement: 9.2 |
| CASE-cds-override | P1 | A — peer-reviewed measurement | Measured override rate of 73.3% across allergy, drug-drug interaction and duplicate-drug alerts | academic hospital, US / healthcare | 2016–2018 | 2018 | Peer-reviewed study, *JAMIA* 25(5), as carried in the ledger | Reused from the ledger; not re-retrieved. Older than 36 months and retained as a structural invariant with current instances alongside: the pattern concerns behaviour in high-volume approval queues, not a technology generation. Used for the proposition that Article 14(4)(d)'s disposition does not follow from the mechanism. Placement: 9.3. **Volume placements: 4 of 4 — exhausted by this chapter; do not place again** |
| CASE-metr-acceptance | P1 | B — preprint reporting controlled measurement, re-graded from A under C2a | Randomised controlled trial of experienced open-source developers on real issues in their own repositories: developers accepted under 44% of generations; roughly 9% of AI-allowed time spent reviewing and cleaning output | open-source software development | 2025 | 2025 (arXiv 2507.09089) | Primary read in full through `huggingface.co/papers/2507.09089` in an earlier chapter of this volume | Reused from the ledger; not re-retrieved. Used only for the acceptance figure, and explicitly as a rejection rate rather than an inspection rate. Placement: 9.3. **Volume placements: 4 of 4 — exhausted by this chapter; do not place again** |
| CASE-jeanselme-draft-replies | P1 | B — peer-reviewed measurement at scale, read through renderings | Observational study of an AI draft-reply tool across 983,154 first responses to patient portal messages from 1,542 clinicians and staff: adoption associated with an 8.6% increase in message turnaround time (95% CI 4.6%–12.9%), while use of a draft on a given message was associated with a 29.5% decrease (95% CI −34.5% to −24.1%), largest for laboratory-result messages | Columbia University Irving Medical Center / healthcare, US | 2023-03 to 2025-05 | 2026-10-30 | *JAMA Network Open*, read through search-index renderings in an earlier chapter after the publisher's host failed to resolve | Reused from the ledger; not re-retrieved. The per-message gain is partly a selection effect, drafts being chosen for simpler messages, which the chapter states. Used for the proposition that oversight changes shape rather than disappearing. Placement: 9.3 |
| CASE-pharmacist-verification | P1 | A — peer-reviewed cross-sectional measurement, primary read in an earlier chapter | Pharmacist therapeutic intervention documentation during order verification: 2,405 documented interventions by 52 pharmacists, drawn from 14,144 interventions in one quarter against roughly 155,649 inpatient orders; 66.5% (n=1,600) of interventions documented inappropriately against 33.4% (n=804) appropriate | King Abdulaziz Medical City, Jeddah / healthcare, Saudi Arabia | 2020-01 to 2020-03 | 2021-04-28 | Alwadie et al., *Pharmacy* 9(2):97, read in full through the PubMed Central record in an earlier chapter | Reused from the ledger; not re-retrieved. Older than the currency window, retained as a structural finding about verification records with current instances alongside. Used for the proposition that a second verifier's work happens and its record does not. Placement: 9.3 |
| CASE-hallucinated-citations | F3 | C — one compiled database, several outlets | Compilation of court decisions addressing improper generative-AI use in filings, reported at an estimated 712 worldwide with roughly 90% issued in 2025 | courts worldwide / legal services | 2023–2026 | 2025-12 | Bloomberg Law reporting of one researcher's public database, as carried in the ledger | Reused from the ledger; not re-retrieved and the database not opened. All circulating figures trace to one compilation, so **one attestation, not several**, and there is no denominator, so no rate is asserted. Used for the proposition that an explicit professional duty to check does not produce checking. Placement: 9.3 |
| CASE-obermeyer-proxy | P1 | B — peer-reviewed, read through renderings | A population health risk algorithm predicted health care costs as a proxy for health need; because less is spent caring for Black patients at equal illness, the proxy understated their need. The authors estimate that remedying the disparity would increase the share of Black patients receiving additional help from 17.7% to 46.5% | US health system / population health | 2019 | 2019-10-25 | Obermeyer, Powers, Vogeli and Mullainathan, *Science*, as carried in the ledger | Reused from the ledger; not re-retrieved, and the disputed figures for the algorithm's reach are not asserted. Older than the currency window and retained because target-variable mismatch is a structural property of measurement. Used for Article 27(1)(d): the harm was invisible in every record the system kept and visible only in a measurement. Placement: 9.4 |
| CASE-temporal-drift-auroc | P1 | A — primary text read in an earlier chapter through PubMed Central | Models trained on one year of electronic medical records and tested annually over the following decade declined in discrimination with no change to the model: AUROC 0.76 to 0.63 for inpatient mortality, 0.70 to 0.61 for thirty-day readmission, 0.65 to 0.62 for long length of stay | Stanford-affiliated hospitals and clinics / healthcare, US | data 2009–2021 | 2024-05-31 | *AMIA Joint Summits on Translational Science Proceedings* 2024:95–104, read through the PubMed Central record in an earlier chapter | Reused from the ledger; not re-retrieved. The study reports discrimination only and makes no calibration or clinical-utility claim. Used as the measured mechanism behind Article 27(2)'s "no longer up to date". Placement: 9.4 |
| CASE-rar-wrong-patient | M1 | B — peer-reviewed review read in full in an earlier chapter; the predictive value is the review's report of a 2013 primary | Scoping review of automated detection of wrong-patient order entry records the retract-and-reorder measure with a positive predictive value of 76.2% (95% CI 70.6%–81.9%), and records that the review's own authors derive an incidence of 58 wrong-patient orders per 100,000 by dividing flagged events by that predictive value | Academic medical centres / clinical informatics, US | primary measurement 2013; review searched to 2021 | 2023, *JAMIA Open* 6(3):ooad057 | PubMed Central full text, read at source in an earlier chapter of this volume | Reused from the ledger; not re-retrieved. The 58 per 100,000 is **modelled, not measured**, and is reported as derived wherever used (C12a). Older than the currency window, retained as a structural finding about order-entry semantics. Used for the rule that an impact-assessment field filled with a derived rate must say so. Placement: 9.4. Volume placements: 3 of 4 after this chapter |
| CASE-horizon-inquiry-vol1 | F1 | A — statutory inquiry report | Volume 1 of the statutory inquiry's final report, addressing human impact and redress, ordered to be printed 8 July 2025 | Post Office Horizon IT Inquiry / UK public inquiry | 2022–2025 | 2025-07-08 | Post Office Horizon IT Inquiry, Final Report Volume 1, as carried in the ledger | Reused from the ledger; not re-retrieved. **Findings on the operation of the system fall in later volumes, which are unpublished**, so no finding about the system's technical mechanics is attributed to the inquiry (C13.4). Used only for the institutional-treatment point, which is what Article 27(1)(f)'s complaint mechanisms govern. Placement: 9.4 |
| CASE-edri-omnibus-objection | — (position statement) | C — the position as reported; the coalition's own host is refused by this container | A civil-society coalition published a joint analysis in June 2026 opposing the reopening of the AI Act, and on reporting of the final agreement opposed the deferral of the Annex III high-risk duties to 2 December 2027 and the Annex I duties to 2 August 2028, together with proposals affecting the Article 49(2) registration of systems self-assessed as not high-risk | European Digital Rights and co-signatory organisations / civil society | 2025–2026 | 2026-06 and later | Search-index renderings only; `edri.org` is refused with HTTP 403 through this container's proxy, so no quotation is taken and the document was not read | **New.** Registered as documentation that the timetable is contested, at Grade C, with the text unread. Supports no claim about the regulation's content or effect — only that the deferral was opposed, on the record, by named organisations. Placement: 9.5 |
| CASE-fria-template-draft | — (rule-making in progress) | C — reported, not read; no primary located | A draft explanatory notice and template for the Article 27(5) fundamental rights impact assessment were reported as published for stakeholder feedback in November 2026, with feedback open until 15 January 2027 | European Commission / AI Office | 2026-11 | 2026-11 | Trade and law-firm renderings. **No primary located:** the Commission's own consultation listing was read at source on 2026-12-11 and does not carry it, and `ai-act-service-desk.ec.europa.eu` is refused with HTTP 403 | **New.** Registered under C12x at the tier its final form would carry, **with the C12o exemption withheld**, so it counts in the density. Its contents are not asserted and ART-611-09-B is built from the provision rather than from the draft. Placement: 9.5 |
| CASE-fr-einvoicing-rejections | M1 | D — secondary aggregation, method undisclosed, figures unreconciled | Figures circulating for the rejection rate of the French public invoicing portal at the September 2026 mandate start: 23% on the first day; a daily rate rising from about 7% to 32% across the first week; and 43.5% on 10 September, on 402,423 non-compliant flows of 924,040 submitted | French public invoicing portal / national e-invoicing mandate | 2026-09 | 2026-09 | Vendor and specialist-press analyses citing agency and tax-administration data; no primary publication retrieved, as recorded in the ledger | Reused from the ledger as grading material only. Grade D: the four circulating figures do not reconcile and the chain collapses to **one attestation** — several outlets reporting one set of figures presented at one meeting. No figure is asserted. Used as the object of study for what a compliance-deadline number is worth. Placement: 9.5 |
| CASE-extraction-accuracy-claims | P4 | D — vendor marketing, unit of measurement undisclosed | Document-extraction suppliers advertise 99% accuracy without stating the unit; a critique observes that 99% field-level on a twenty-field invoice implies roughly 82% of invoices fully correct | document-extraction and AP automation vendors / software | 2023–2026 | retrieved 2026-12 | Vendor product and blog pages, and a competing vendor's critique, as recorded in the ledger | Reused from the ledger. Grade D, supports nothing; used as grading material for the proposition that a compliance claim with no clause mapping is the same object as an accuracy claim with no unit. The critique is itself a vendor's and is conflicted in the opposite direction. Placement: 9.5 |

## Handback note

**Sections and outcomes.** 9.1 What each instrument obliges, and who can hold
you to it (LO2); 9.2 In scope, out of scope, and who decides (LO1); 9.3 Article
14 obliges a capability of the deployment, not a property of the software
(LO5); 9.4 The impact assessment: who owes it, and what the system must emit to
fill it (LO6); 9.5 The timetable, and the grade of a compliance claim (LO7).
Header LOs 1, 2, 5, 6, 7, read off the specification. Body 4,346 words across
five sections, each 844–879.

**Cases.** 23 rows: S1 ×6 (all exempt from the density count under C12o), M1
×3, P1 ×6, T1 ×2, F1 ×1, F3 ×1, P4 ×1, plus two in-progress rows and one
position statement. **Counting cases: 17**, of which 9 are dated 2025-01 or
later; every section carries at least two. New keys: `CASE-aia-classification`,
`CASE-aia-deployer-regime`, `CASE-ec-ai-act-standardisation`,
`CASE-iso42001-renderings`, `CASE-nist-airmf-voluntary`,
`CASE-nist-si-rmf-draft`, `CASE-ofqual-2020-standardisation`,
`CASE-edri-omnibus-objection`, `CASE-fria-template-draft`. **Retired:
`CASE-cds-override` and `CASE-metr-acceptance` both reach 4 of 4 here and must
not be placed again.** Artefacts `ART-611-09-A` (decision table, usable as-is),
`ART-611-09-B` (template/specimen, usable as-is), `ART-611-09-C` (rubric);
C10a invoked, since the volume has used all ten kinds.

**Primaries read directly.** Regulation (EU) 2024/1689 Articles 6, 12, 14, 17,
26, 27, 40, 99, 113 and Annex III, each read in full at
`artificialintelligenceact.eu/article/<n>/` and `/annex/3/` on 2026-12-11,
with the rendering's amendment markers used for 27(4), 27(5), 99 and 113; the
Commission's AI Act standardisation policy page, standardisation FAQ and
consultation listing at `digital-strategy.ec.europa.eu`, 2026-12-11 (**newly
confirmed reachable**); two NIST publication pages and the AI RMF programme
page at `www.nist.gov`, 2026-12-11; the Ofqual grading-gaps evaluation at
`www.gov.uk`, 2026-12-11. **Newly confirmed blocked (HTTP 403 through the
proxy):** `www.iso.org`, `airc.nist.gov`, `tsapps.nist.gov` (which closes
C16m's open question and also holds the AI RMF full text),
`ai-act-service-desk.ec.europa.eu`, `edri.org`.

**Specification corrections.** The unit row summarises the education domain as
admission, assessment and proctoring; Annex III point 3 has **four** entries,
and the omitted 3(c) and the steering clause in 3(b) both bite in a school. The
row also names "Article 14-style human oversight and the Article 27 impact
assessment" as though both bound the same party: Article 14 binds the provider,
with deployer-implemented measures; Article 27 binds only public-law and
public-service deployers. No canon entry was contradicted.

**Grade A is justified for the regulation and not for the unit.** Every AI Act
clause is read at source, though through the article-by-article rendering,
EUR-Lex still returning HTTP 202 with zero bytes. The NIST row is Grade B from
an abstract (C16p) and the ISO row Grade C from renderings, so the unit's
Grade A marking holds for one of its three instruments.

**Timetable claims I could not verify.** The amending regulation's own text —
so the consolidated dates are cited as the rendering shows them and the
canon's identifier for the amendment is not asserted; whether any harmonised
standard is yet referenced in the Official Journal, the Commission's own two
pages disagreeing; whether the Article 6(5) guidelines exist; and the contents
of the Article 27(5) draft template.

**What is unteachable as specified.** The unit implies that Article 14 can be
discharged by design. Three of its five limbs are states of a person, and
Article 26(2)–(3) confirm the rest belongs to the deployment, so the honest
lesson is that the provision creates an obligation a well-built system cannot
discharge alone — and the architectural alternative carries unit 8's unresolved
objection, with no measured deployment in either direction. That is the
determinism-boundary point and it should be the unit's named open question.

