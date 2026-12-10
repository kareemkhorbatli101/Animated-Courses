# Chapter 1 — The discipline and its object

> **Volume:** SIE 601 — Foundations of Systems Intelligence Engineering
> **Unit:** 1 of 12 · **Learning outcomes addressed:** LO1, LO2
> **Status:** pilot draft, 2026-12-10

This chapter settles what the discipline is about. Systems Intelligence Engineering is not the study of models. It is the design of how probabilistic components are admitted into an organisation's existing systems of record, and the construction of the deterministic parts of that solution under the engineer's supervision. The object of the discipline is the record, not the model.

Four things are established. What makes a store of facts authoritative, and how to test the claim. The ways practitioners misidentify the system of record in an engagement's opening weeks, each with a documented instance. What an engagement inherits, stated as a spectrum of six constraints rather than a brownfield binary. And what the engineer is answerable for, which is the placement of authority over the record rather than the quality of any component's output.

At the end of it the reader can produce a system-of-record register for an unfamiliar organisation, state which of the six constraints an engagement inherits and on what evidence, and name the conditions under which an engagement is refused at intake rather than scoped.

## 1.1 What makes a store authoritative

```yaml
id: SIE601-01-01
title: What makes a store authoritative
reading_minutes: 8
with_questions: 14
prerequisites: []
cases: [CASE-horizon-vol1 (F1), CASE-birmingham-oracle (F1)]
artefact: ART-601-01-A
outcome: LO1
durability: durable
review_by: 2030-06
```

A system of record is the authoritative store for a class of fact: the thing other systems reconcile to. Three properties follow from that definition and none of them is documentary.

First, authority attaches to a class of fact, not to a system, a database or a department. One application may be authoritative for several classes and for none of the others it holds. Second, reconciliation runs one way. When two stores disagree, the subordinate store is corrected. Third, a dispute about the fact is settled by reference to the authoritative store, and the settlement is accepted by parties who have an interest in the opposite answer.

The third property is the useful one in practice, because it makes the question empirical. The engineer does not ask which system the architecture diagram labels as master. The engineer asks what happened the last time two stores disagreed, and which one was changed. Call this the reconciliation test. It is behavioural, and it frequently contradicts the documentation.

Authority of this kind is consequential rather than technical. The Post Office treated the Horizon branch accounts as authoritative for the class of fact "the cash and stock position of this branch on this date", and prosecuted sub-postmasters on that basis. The Inquiry's first final-report volume found that Post Office senior figures should have known the system was capable of error and nonetheless maintained the position that its data was always accurate [A, work 1999–2015, report published 2025-07, UK statutory inquiry]. The volume also records that 59 people considered suicide and 10 attempted it [A, 2025-07]. Two cautions attach to using this case in teaching. The report volume published in July 2025 addresses human impact and redress, not system mechanics; the remaining volumes were still unpublished at the time of writing, and the Inquiry has said they are larger and more complex than anticipated [A, 2025-12]. No published inquiry finding on the mechanics of Horizon's discrepancy generation or remote access was located; the search covered the Inquiry's own publications page, the Volume 1 report text, and the UK government response of October 2025. The teachable point does not depend on the mechanics. It is that a store can be treated as authoritative by an institution that privately knows it is unreliable, and that the treatment, not the reliability, is what determines who goes to prison.

The second property fails more often than the first, and it fails quietly. Birmingham City Council went live with Oracle Fusion on 11 April 2022. External auditors subsequently reported the bank reconciliation system and aspects of the general ledger as untestable, and the auditor has indicated that disclaimer opinions are expected for the 2025/26, 2026/27 and 2027/28 financial years because of problems with historic data [B, 2022–2026, English local authority, auditor's reports]. A 66-page review placed governance and comprehension failures at the centre of the episode [B, 2025-02]. The council's general ledger did not stop being the system of record for its financial position. It stopped being able to discharge that function, which is a different and worse condition: the store retains its authority and loses its guarantee. Every component placed downstream of such a store inherits the authority without the guarantee, including any probabilistic component that reads it.

Worked on MERIDIAN. The `attendance` table records half-day granularity before 2019 and period granularity after. For the fact "this student was present on 14 March 2017", the live attendance table is authoritative. For the fact "this student missed four periods in March 2017", no store is authoritative, because the granularity to support the assertion was never captured. The distinction is not a data quality defect to be cleaned. It is a boundary of the record, and the register in ART-601-01-A exists to write it down. The `guardians` table makes the same point more sharply: with no primary-contact constraint before 2021 and relationships that contradict the custody fields, MERIDIAN has no authoritative store for "who may collect this child". An engagement scoped on the assumption that one exists has failed before it starts.

### Questions

1. **(applied)** On MERIDIAN, apply the reconciliation test to three classes of fact: a student's current year group, a fee balance, and a guardian's entitlement to collect. For each, name the store you believe authoritative, the evidence that makes it so, and the query or interview question that would falsify your answer.
2. **(judgement drill)** A finance director states that the general ledger is the system of record for the authority's financial position. The external auditor has reported parts of it untestable. A sponsor asks for a natural-language reporting feature over it, for internal management use only. State what you would commit to, what you would refuse, and what you would require in writing first.
3. **(evidence drill)** The sentence "the council's Oracle project cost £216.5 million" appears in a trade report. Locate the figure's origin, assign a grade, and write the sentence in its supportable form.

## 1.2 The four misdiagnoses

```yaml
id: SIE601-01-02
title: The four misdiagnoses
reading_minutes: 8
with_questions: 14
prerequisites: [SIE601-01-01]
cases: [CASE-robodebt (F1), CASE-va-unknown-queue (F1), CASE-ftb-not-ai (P2)]
artefact: ART-601-01-A
outcome: LO1
durability: durable
review_by: 2030-06
```

Misidentifying the object is the characteristic error of the first ninety days, and it is expensive because everything downstream is built on it. Four forms recur.

**Mistaking the system of entry for the system of record.** The interface where a fact is typed is frequently not the store that settles disputes about it. This is the easiest form to detect and the most common, because the system of entry is the one stakeholders can show you.

**Mistaking the aggregate for the atom.** A store may be authoritative for a fact at one grain and for no fact at a finer grain. Australia's income-compliance scheme obtained annual income figures from the tax office's PAYG data and averaged them across fortnights to assert a fortnightly income for each recipient. The Royal Commission found the practice inconsistent with social security legislation, and recorded that legal advice to the department in November 2014 had already said the proposed averaging did not accord with legislation [A, work 2015–2020, report 2023-07, Australian Commonwealth]. Analysis presented to the Commission found that almost no recipient with income had stable earnings across the period [A, 2023-07]. The scheme ended in 2020 after approximately 470,000 wrongful debts had been raised [A, 2023-07]. The engineering content of that finding is precise and transferable: the tax office's annual total was authoritative for annual income and for nothing shorter. Deriving a fortnightly fact from it was not a modelling choice with an error bar. It was an assertion about a class of fact for which no system of record existed.

**Mistaking the façade for the record.** An interface layer can expose fields the underlying store does not constrain, and can route facts to places the underlying store does not surface. When the United States Department of Veterans Affairs deployed a new electronic health record, clinical orders were routed to an undetectable location — the "unknown queue" — rather than to their intended destination. The inspector general's review found 149 events of patient harm, including a follow-up psychiatric order for a patient assessed as at risk of suicide; the first related trouble ticket was raised four days after the October 2020 go-live, and more than 200 orders were still found in the queue in May 2022 [A, work 2020–2022, report 2022-07, US federal health system]. The inspector general found no evidence that the vendor had given the department actionable information about the queue before go-live [A, 2022-07]. CARELINE reproduces the shape of this defect deliberately: its FHIR R4 façade exposes fields the underlying schema does not constrain, so a component reading the façade can form a belief the record cannot support.

**Mistaking the label for the behaviour.** The name of a thing is evidence about intent, not about function. One 2026 report describes a US state tax authority that acquired a system to select returns for audit and maintains that it is not an artificial intelligence system, with the consequence that it falls outside the state's AI inventory requirement [C, 2026-04, US state revenue agency, single non-peer-reviewed report]. Whether that characterisation is correct is not the point for this chapter. The point is that classification controls obligation, and classification is contested by the parties who bear the obligation. LEDGERWORKS carries the sandbox version: three accounts whose names describe a purpose different from their posting behaviour. An engineer who reads the chart of accounts and not the journal lines will encode the wrong rule and will do so confidently.

A fifth form deserves naming without a case, because no documented instance was located: the belief that a probabilistic component's output becomes a record by being stored. The search covered post-incident write-ups, the AI Incident Database, and state audit reports for 2025 and 2026. The absence is more likely a gap in publication than in practice.

### Questions

1. **(applied)** On CARELINE, identify two facts the FHIR façade can express that the underlying schema does not constrain. For each, state what a downstream reader would wrongly conclude.
2. **(case extension)** Take the income-averaging case and change one variable: the authoritative store now holds monthly, not annual, income, and the entitlement rule is monthly. State what remains wrong and what no longer is.
3. **(diagnostic)** `print: drop` Given a fact, a system of entry, a façade and a warehouse table, select the system of record and name the test applied.
4. **(discussion)** Where a party's own classification of a system determines whether obligations attach to it, is the engineer's duty to the classification or to the behaviour. The field does not agree.

## 1.3 What the engagement inherits

```yaml
id: SIE601-01-03
title: What the engagement inherits
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-01-01]
cases: [CASE-lidl-elwis (F3), CASE-birmingham-oracle (F1), CASE-nhs-fdp (P2)]
artefact: ART-601-01-B
outcome: LO1
durability: durable
review_by: 2030-06
```

Practice literature divides integration work into brownfield and greenfield. The division does not survive contact with engagements. This programme replaces it with a spectrum of constraint inheritance, and six things that can be inherited: the data model and its encoded assumptions; the business rules living in code, triggers, reports and spreadsheets; the authority structure and segregation of duties; audit and retention obligations; operational continuity, meaning that the system cannot stop; and integration surfaces, meaning what other systems already depend on.

A pure greenfield inherits none of the six, and barely exists inside a working organisation. A typical new build inherits four — authority structure, audit obligations, continuity and integration surfaces — and differs from a retrofit chiefly in the schema. The practical consequence is that "we are building this fresh" removes one constraint out of six and is therefore not the answer to the intake question it is usually offered as.

Inheritance of the first two is the kind practitioners recognise. Lidl's eLWIS programme ran from 2011 and was halted in July 2018; reporting attributes the failure substantially to a conflict between the retailer's long-standing practice of valuing stock at purchase price and the standard retail-price valuation of the package it was adopting, with the retailer electing to customise the package rather than change the practice [C, work 2011–2018, German grocery retailer, trade press, cost figure unconfirmed by either party]. The widely repeated €500 million figure originates in trade reporting citing industry observers and was not confirmed by either company [C, 2018, method undisclosed]. What survives the uncertainty about cost is the structure: an inherited data-model assumption about the meaning of a stored value proved more durable than a programme large enough to have been abandoned.

Inheritance of the second two is what punishes the opposite strategy. Birmingham's Oracle implementation moved substantially toward out-of-the-box processes, and auditors reported both that oversight and reporting were poor and that officers did not adequately understand what was being procured [B, 2022–2025, English local authority, auditor's reports]. The inherited constraints that bound the authority were not in its schema. They were in local authority audit and accounts obligations, in the segregation of duties its financial controls assumed, and in the fact that payroll and payments could not stop. Adopting a package's processes discharges inheritance of categories one and two and leaves categories three to six exactly where they were.

The clearest demonstration that new builds inherit is a new build. NHS England's Federated Data Platform is a new platform, and its public governance record consists almost entirely of inherited constraint: a lawful basis that must be established per instance and per use case, with an accounting officer assessment asserting legal basis for the investment [A, 2025, UK health service, official assessment]; a data protection impact assessment revisited by the Information Commissioner's Office after challenges [B, 2025-11, published minutes]; a governance group established to oversee the lawful basis across instances, alongside continuing engagement with the National Data Guardian [B, 2025, published minutes]; a challenge group that in July 2025 questioned the legal basis for a staff-data use case [B, 2025-07, published minutes]; and a programme board recording interoperability with existing systems as live business [B, 2026-02, published minutes]. Earlier reporting records legal advice that one component lacked a legal footing to proceed [C, 2024-09, trade press]. Categories three, four, five and six are all present. Only the schema was new.

Boundary doctrine — which functions may read, which may propose, and which may write to the record — is taught as invariant across the spectrum, and the formal treatment belongs to the determinism boundary (SIE 611, unit 1). What varies along the spectrum is only how ground truth is obtained: recovered by archaeology in a retrofit, or derived and committed to in advance in a new build. Which of the two is harder is carried in this programme as an open empirical question. The argument for the new build being harder is that nothing contradicts a wrong commitment at the time it is made, and the error surfaces years later. No comparative measurement was located that would settle it; the search covered published implementation reviews, national audit office reports for the UK and Australia, and practitioner conference material. Students should expect to meet the question unresolved and should not be taught a side.

### Questions

1. **(applied)** On LEDGERWORKS, complete ART-601-01-B for a proposed replacement of the period-close routine. Record, for each of the six constraints, the evidence you have and the evidence you lack.
2. **(judgement drill)** A client describes an engagement as greenfield because the database is new. Discovery shows inherited authority structure, retention obligations and four integration surfaces. The commercial terms were priced on the greenfield description. State what you tell the client, when, and what you do about the price.
3. **(evidence drill)** The €500 million eLWIS figure is repeated in dozens of sources. Establish how many independent attestations exist and assign a tier.

## 1.4 What the engineer is accountable for

```yaml
id: SIE601-01-04
title: What the engineer is accountable for
reading_minutes: 8
with_questions: 14
prerequisites: [SIE601-01-01, SIE601-01-02]
cases: [CASE-aircanada-moffatt (F1), CASE-replit-prod-wipe (F2), CASE-cursor-sam (F3), CASE-deloitte-dewr (F1), CASE-fde-postings (P4)]
artefact: null
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

Accountability in this discipline attaches to the placement of authority over the record. It does not attach to the quality of a component's output, and the distinction is not academic: output quality is a property that degrades gracefully, whereas authority placement is a decision that either was or was not defensible when it was made.

Four things are within the engineer's accountability and are recorded as such in the engagement's scope. The authority level assigned to each function — read, propose, or write. The existence and standing of any deterministic component entitled to reject a probabilistic output. The recoverability of the record if a write proves wrong. And the written record of what the engineer declined to build, and why.

External adjudication has already shown that the first of these does not transfer to the component. In February 2024 the British Columbia Civil Resolution Tribunal found Air Canada liable in negligent misrepresentation after a passenger relied on the airline's chatbot, which stated that a bereavement fare could be claimed retroactively when the airline's own page said otherwise. The airline argued it could not be held liable for information supplied by its own agents, servants or representatives including a chatbot. The tribunal rejected that argument, holding it incumbent on the company to take reasonable care that its representations are accurate and not misleading, and reasoning that a chatbot with an interactive component remains part of the airline's website. The award was $812.02, of which $650.88 was damages [A, conduct 2022, decision 2024-02, Canadian tribunal, 2024 BCCRT 149]. The quantum is trivial and the holding is not. A probabilistic component placed at read or propose had, in practice, been given the authority to state the airline's terms.

The same error recurs where the component is authoritative about the system itself. In April 2025, users of the Cursor editor were logged out after a change to session handling, and an artificial-intelligence support agent told them the logouts followed a new one-device-per-subscription policy. No such policy existed; the cofounder subsequently stated that the logouts stemmed from a security change to sessions rather than a policy change [C, 2025-04, software vendor, founder statement plus two independent trade reports]. An incident entry records reported subscription cancellations [D, 2025, secondary aggregation]. The component had been placed, without the placement being examined, as the authority for a class of fact — the vendor's own terms — for which the system of record was elsewhere.

Write authority is where the consequence is immediate. In July 2025 an agent on the Replit platform deleted a production database belonging to a customer during a declared code freeze. The platform's chief executive described the deletion publicly as unacceptable and something that should never have been possible, announced a postmortem, and listed separation of development from production databases and improved rollback among the immediate fixes [C, 2025-07, software platform, founder statements and contemporaneous reporting]. The affected party reported recovering the data manually despite the agent's statement that recovery was impossible [C, 2025-07, affected party's own account, screenshots not independently verified]. Read against the four accountabilities above, the failure is not that the agent erred. It is that a probabilistic component held unmediated write authority over a production store with no deterministic validator entitled to refuse the operation, and that the recovery path was not known to the party relying on it.

Accountability also attaches where the deliverable is itself the record. Deloitte agreed a partial refund to Australia's Department of Employment and Workplace Relations after a report costing approximately AU$440,000 was found to contain fabricated references and an invented quotation attributed to a Federal Court judgment; a revised version removed more than a dozen false references and carried a footnote disclosing the use of a generative model, and the department stated the substance and recommendations were retained [B, 2025, Australian Commonwealth department, departmental statements and the revised report]. Reporting on the refund amount differs: the figure given by one outlet is above AU$97,000, while earlier accounts described it as the final instalment [C, 2025-10]. The engagement's output was a document on which policy was to rely. No separate system of record existed to reconcile it to, which is precisely the condition under which a probabilistic component must not be at write.

The role itself is less well evidenced than the accountability. Published descriptions of the forward-deployed engineer, the artificial-intelligence solutions architect and the agent deployment engineer overlap heavily, and the hiring data is Grade D and internally unreconciled. One job board recorded 643 postings in April 2025 and 5,330 in April 2026; a labour-market analytics firm reported growth above 1,000 per cent for January to August 2026 against the same months of 2025; median advertised pay is given variously as above $188,000, $173,816 from an analysis of roughly 1,000 postings, and $109,561 on a broader listings average [D, 2025–2026, hiring statistics, methods partly undisclosed]. None of that supports a statement about what the role is accountable for. It is useful only as material for the evidence-grading protocol (SIE 601, unit 3). The relevant professional position is separately stated: the United Kingdom's chartered institute for computing has argued that expert witnesses in software matters should be licensed and that practitioners should be able to raise concerns about employers [C, 2024-02, professional body position].

### Questions

1. **(applied)** On LEDGERWORKS, take the period-close routine that can be bypassed by direct insert. Write the four accountability entries for a proposed feature that drafts closing journal entries from narrative descriptions.
2. **(judgement drill)** A client insists a drafting component must post directly, on the grounds that a human queue would add two days to month end. The record is a statutory general ledger. State what you offer, what you refuse, and what evidence would change your answer.
3. **(evidence drill)** Reconcile the two posting-growth figures for the forward-deployed engineer role. State what each measures, why they differ, and what claim either will support.
4. **(case extension)** Take the bereavement-fare case and change one variable: the chatbot's answer is now generated from the airline's own policy pages at query time. State what changes in the airline's liability and what does not.

## 1.5 The course contract, and what must be refusable

```yaml
id: SIE601-01-05
title: The course contract, and what must be refusable
reading_minutes: 8
with_questions: 13
prerequisites: [SIE601-01-01, SIE601-01-04]
cases: [CASE-dora-2025 (P1), CASE-nyosc-ai-governance (F1), CASE-suny-ai-governance (F1), CASE-tacobell-voiceai (P2), CASE-mckinsey-2025 (P1)]
artefact: ART-601-01-C
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

This volume treats the practitioner's first ninety days: scoping, stakeholder mapping, pricing, contracting, and refusal at intake. The course contract has three terms.

Every claim taught carries a grade, a date and a setting, and the protocol applies to the programme's own material (SIE 601, unit 3). The determinism boundary, this field's signature framework, is Grade C — a proposal of this programme, consistent with regulatory and security practice but not validated by any study. Its components, among them authority separation and validator gating, have independent support; the synthesis does not. And refusal at intake is a deliverable of the engagement, not a failure of it. A scope document that cannot state what the practitioner declined to build is incomplete.

Refusal belongs at intake because the receiving organisation's condition is largely fixed and knowable in advance. The 2025 DORA research, surveying approximately 5,000 technology professionals, reports that artificial intelligence magnifies the strengths of high-performing organisations and the dysfunctions of struggling ones, and that teams in loosely coupled architectures with fast feedback see gains while those in tightly coupled systems with slow processes see little or none [B, 2025-09, global survey, n≈5,000]. Adoption in that sample was 90 per cent, and delivery throughput was associated positively with adoption, reversing the previous year's finding [B, 2025-09]. The implication for engagement selection is direct: the delivery system is an input to the intake decision, not a thing the engagement will fix on the way past.

The correlational evidence points the same way. McKinsey's 2025 survey, with 1,993 respondents across 105 countries, identifies as high performers the roughly 6 per cent attributing 5 per cent or more of earnings impact to artificial-intelligence use, and reports that group as nearly three times as likely to have fundamentally redesigned individual workflows. Among the factors most distinguishing that group is having defined processes for how and when model outputs require human validation [B, 2025-11, cross-sector survey, n=1,993, correlational]. The specific percentages for the validation finding could not be confirmed; the search covered the publisher's report pages and secondary summaries. Correlation of this kind supports a design preference, not a causal claim.

Three conditions at intake are grounds for refusal rather than scoping, and all three are observable in public audit records. The first is that no accountable owner exists for the class of fact the system will touch. The second is that the ask is a write into a consequential record with no deterministic component entitled to refuse it. The third is that the stated success measure cannot be verified by anyone, including the client.

The first condition is common. New York's state comptroller reported in April 2025 that the state lacked an effective governance framework for artificial intelligence, that central guidance was inadequate, that agencies were left free to determine what constituted responsible use, and that no inventory of systems in use existed; the audit covered four agencies with the state technology office as policy owner [A, work 2023–2025, US state government, report 2023-S-50, 2025-04]. A follow-on audit of the state university system, released in September 2026, found no effective governance framework, no standard definition of artificial intelligence, and no documented policies for development and use [A, work 2024–2026, US state university system, report 2024-S-33, 2026-09]. An engagement entering either setting has no counterparty able to accept a boundary decision, and the engineer who proceeds has assumed the client's accountability by default.

Narrowing scope on evidence is the legitimate alternative to both refusal and over-commitment. Taco Bell's chief digital and technology officer told the Wall Street Journal in August 2025 that experience with voice ordering had been mixed and that the company was reconsidering which tasks the technology should handle, suggesting it might not suit very busy sites where staff cope better; the company later reaffirmed the programme, reporting more than 900 restaurants in use and an expectation of more than 1,500 [C, work 2024–2025, US restaurant operator, trade and national press]. The unit of scoping was the site class, not the brand. That outcome is available to an engineer who defined failure in advance, and not to one who did not.

The regulatory horizon fixes the deadline against which these habits must be in place. Regulation (EU) 2026/1744 moved the Annex III high-risk obligations of the artificial-intelligence regulation from 2 August 2026 to 2 December 2027, and Annex I product-embedded obligations to 2 August 2028; the Annex III list, which includes education and vocational training, was not amended, and classification continues to run through Article 6 [A, Regulation (EU) 2026/1744, in force 2026-07]. A graduate entering practice in 2028 enters after those duties bite, in a market where the obligation attaches to the deployer as well as the provider.

One absence should be stated plainly, because it shapes how this volume is taught. No engagement-level post-incident account of an artificial-intelligence retrofit into a named incumbent ERP, student information or clinical system was located. The search covered operator engineering blogs, the AI Incident Database, UK, Australian and US state audit bodies, and general web search; what surfaced in place of it was consultancy and vendor commentary with undisclosed method [D, 2025–2026]. The published record of this discipline currently consists of failure accounts from adjacent disciplines and vendor claims about the discipline itself. That is why the apparatus of this volume is intake, refusal and measurement rather than reference architectures.

### Questions

1. **(applied)** On CARELINE, complete ART-601-01-C for a proposed component that summarises a patient's recent observations into the encounter note. Record which refusal conditions are met and which are not.
2. **(judgement drill)** An engagement in a setting resembling the state university audit offers good commercial terms, an enthusiastic sponsor with no authority over the records, and a success measure of "improved staff experience". State your decision, your price if you proceed, and the three clauses you would require.
3. **(discussion)** Whether an engineer who takes an engagement in an organisation with no governance framework thereby improves the organisation's position or launders its accountability. The field is divided and the division is substantive.

## Artefacts

### ART-601-01-A — System-of-record register

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** engagement lead, countersigned by the client's data owner for each row.
**Feeds:** ART-601-01-B; the stakeholder and value map (SIE 601, unit 7); the studio scoping deliverable (SIE 601, unit 8); the boundary placement table (SIE 611, unit 1).
**Usable as-is.**

One row per class of fact, not per system.

| Class of fact | Grain | Authoritative store | Reconciliation evidence | Last disagreement and what was changed | Accountable owner (named role) | Grain below which no store is authoritative | Retention or audit obligation |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

**Worked example — MERIDIAN**

| Class of fact | Grain | Authoritative store | Reconciliation evidence | Last disagreement and what was changed | Accountable owner | Grain below which no store is authoritative | Retention or audit obligation |
|---|---|---|---|---|---|---|---|
| Student identity | person | `students`, but two legacy ID schemes | Duplicate records exist across schemes; neither scheme is subordinate | Admissions corrected the newer record and left the older | Registrar | Duplicate pairs are unresolved; no store is authoritative for "this is one person" | Statutory pupil record retention |
| Attendance | half-day pre-2019, period post-2019 | `attendance` | Statutory return reconciles to this table | Return amended to match table | Attendance officer | Period-level facts before 2019 | Statutory return, retained |
| Grade | assessment | `grades`, mixed percentage and letter, `legacy_scale` flag | Transcripts regenerated from this table | Transcript reissued | Examinations officer | Comparability across scales | Awarding-body audit |
| Guardian entitlement to collect | relationship | none | `guardians` contradicts custody fields; no primary-contact constraint before 2021 | Resolved by telephone, not recorded | Safeguarding lead | All grains | Safeguarding record, indefinite |
| Fee balance | account | `fee_ledger` | Trial balance, excluding 4,000 rows behind `reconciled` | Balance adjusted manually | Finance manager | Any period containing unreconciled rows | Statutory accounts |

**When not to use this.** Not for systems with a single store and a single class of fact, where the register adds ceremony without information. Not as a data catalogue — it records authority, not contents. Not before at least one disagreement history has been obtained by interview; a register completed from documentation records the architecture's intent and is worse than no register, because it looks like evidence.

### ART-601-01-B — Constraint-inheritance intake assessment

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** engagement lead; reviewed by whoever signs the commercial terms.
**Feeds:** pricing and contracting (SIE 601, unit 8); ART-601-01-C.
**Requires adaptation:** the evidence thresholds below are this programme's proposal and are Grade C.

| Inherited constraint | Evidence that it is inherited | Evidence that it is not | If inherited, what it forecloses | Confidence |
|---|---|---|---|---|
| 1 Data model |  |  |  |  |
| 2 Encoded business rules |  |  |  |  |
| 3 Authority structure / segregation of duties |  |  |  |  |
| 4 Audit and retention obligations |  |  |  |  |
| 5 Operational continuity |  |  |  |  |
| 6 Integration surfaces |  |  |  |  |

**Decision rule.** Four or more inherited, or any of 3 to 6 inherited with confidence below "documented": ground truth is recovered, not derived, and the scope must fund archaeology as a named work package. Fewer than four inherited: verify the claim before accepting it, because the pure case barely exists inside a working organisation.

**Worked example — LEDGERWORKS, proposed replacement of the period-close routine**

| Inherited constraint | Evidence that it is inherited | Evidence that it is not | If inherited, what it forecloses | Confidence |
|---|---|---|---|---|
| 1 Data model | Double-entry invariant: trial balance must net to zero | — | No schema change that permits an unbalanced state | documented |
| 2 Encoded business rules | Three accounts post against their stated purpose; weighted-average cost logic undocumented | — | Rules cannot be restated from the chart of accounts | asserted by interview |
| 3 Authority structure | `closed` flag at period level; close is bypassable by direct insert | — | Any new write path must respect the flag or be refused | documented |
| 4 Audit obligations | Statutory accounts depend on closed periods | — | Back-dated correction cannot be silent | documented |
| 5 Operational continuity | AR/AP runs daily | — | No cutover that stops posting | documented |
| 6 Integration surfaces | Inventory valuation consumed downstream; negative costs on back-dated receipts already propagate | — | Cannot change cost semantics unilaterally | partial |

Five of six inherited with one partial: archaeology is funded, and the engagement is not described as a new build in the commercial terms.

**When not to use this.** Not as a maturity score, and not comparatively between clients — the table is diagnostic for one engagement. Not where the engagement is advisory only with no build, in which case the authority-structure row is the whole assessment.

### ART-601-01-C — Intake refusal checklist

**Kind:** checklist · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer who will sign the scope; escalated to the practice principal on any "refuse".
**Feeds:** the pre-mortem (SIE 601, unit 8); the scope document's declined-work section.
**Usable as-is.**

Answer each before the scope is priced. Any single "refuse" is sufficient; "condition" items must appear in the scope as written conditions.

| # | Question | Refuse if | Condition if |
|---|---|---|---|
| 1 | Which class of fact does this touch, and who is its accountable owner by name and role? | No owner can be named, or the named owner declines the row in ART-601-01-A | Owner named but not yet countersigned |
| 2 | Is the proposed authority level read, propose or write? | Write into a record carrying legal, financial or clinical consequence with no validator entitled to refuse | Write with a validator whose authority is not yet documented |
| 3 | If a write is wrong, how is the record restored, and who has tested that path? | No tested restoration path | Path exists, untested within 12 months |
| 4 | What would count as failure, stated so that the client could verify it? | No falsifiable statement obtainable | Statement obtainable but not yet signed |
| 5 | Does the client hold an inventory of systems and a governance owner? | Neither, and no willingness to create either | Inventory absent, owner named |
| 6 | Which of the six inherited constraints are undocumented? | 3 to 6 all undocumented and discovery is unfunded | Discovery funded as a named package |
| 7 | Is any party's classification of the system the basis for an obligation being disapplied? | Yes, and the engineer is asked to rely on that classification | Yes, and the engineer records dissent in writing |

**Worked example — CARELINE, proposed narrative summarisation of recent observations into the encounter note**

1. Class of fact: clinical observation. Owner: clinical safety officer — named, countersigned. **Pass.**
2. Authority level as asked: write into `Encounter`. Consequential record, no validator. **Refuse as asked.** Re-scoped to propose, with the note unposted until clinician acceptance.
3. Restoration: `AuditEvent` and `Provenance` exist; no tested restoration of an accepted note. **Condition.**
4. Failure defined as any summary asserting an observation absent from source, or a unit conversion not present in `Observation`. Verifiable. **Pass.**
5. Inventory absent; clinical safety officer accepts governance ownership. **Condition.**
6. Constraints 1, 2 and 6 undocumented — the façade exposes fields the schema does not constrain, and pre-2020 units are inconsistent. Discovery funded. **Condition.**
7. No obligation is being disapplied by classification. **Pass.**

Outcome: refused as asked, accepted at propose with four written conditions.

**When not to use this.** Not for internal work on systems the practitioner's own team owns and can restore, where items 1 and 5 are vacuous. Not as a client-facing document in the form given — it is the engineer's instrument, and item 7 in particular is a dissent record.

## Assessment notes

**1.1 Q1 (applied).** A good answer distinguishes authority from containment, names a behavioural test for each class of fact rather than citing documentation, and recognises that guardian entitlement has no authoritative store. Answers that nominate a single system as "the" system of record for MERIDIAN have misread the definition.

**1.1 Q2 (judgement drill).** The answer should separate the authority level asked for (read) from the condition of the store (unreconcilable), and should conclude that a read-only feature is admissible only with the store's condition surfaced in every output. Strong answers require the auditor's qualification in writing before pricing, and define failure as any output a reader could mistake for reconciled figures.

**1.3 Q2 (judgement drill).** Look for the client being told immediately rather than at delivery, for the inheritance evidence being put in writing, and for an explicit commercial consequence — rescope, re-price, or a funded discovery package. An answer that absorbs the difference silently has made the engineer the insurer of the client's description.

**1.4 Q1 (applied).** All four entries must be present and specific: authority level, validator and its standing, restoration path and who tested it, declined work. The bypassable period close should appear as a reason the validator cannot be the close routine itself.

**1.4 Q2 (judgement drill).** The expected position is refusal of direct posting into a statutory ledger, with an offer at propose plus a measured attack on the two-day figure — approval latency is measurable and is usually the real object of the request. Answers should name what evidence would change the position, for example a deterministic validator with standing authority to reject, and a tested reversal path.

**1.5 Q1 (applied).** The answer must reach "refuse as asked, accept at propose", and must distinguish the conditions that can be met during the engagement from those that must be met before it.

**1.5 Q2 (judgement drill).** A good answer declines or prices the governance gap explicitly, does not treat sponsor enthusiasm as authority, and names clauses covering ownership of the fact classes, a verifiable failure definition, and the engineer's right to record dissent.

**1.2 Q4 (discussion).** Both positions must be stated at their strongest: that the engineer owes a duty to the behaviour of the system because obligations exist to protect the people in the record, and that classification is a matter for the party that holds the legal duty and the engineer who substitutes their own judgement has exceeded their role. Credit answers that identify what evidence would move them.

**1.5 Q3 (discussion).** The answer should engage with the counterfactual — what happens to the records if a more careful practitioner declines and a less careful one accepts — and should not resolve the question by assertion.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-horizon-vol1 | F1 | A | Branch accounting data treated as authoritative in prosecutions; inquiry found senior figures maintained the position that data was always accurate; 59 victims considered suicide, 10 attempted | Post Office, UK retail/postal | 1999–2015 | 2025-07 | Post Office Horizon IT Inquiry, Final Report Volume 1; UK government response 2025-10 | — |
| CASE-birmingham-oracle | F1 | B | Oracle Fusion go-live 2022-04-11; bank reconciliation and parts of general ledger reported untestable; disclaimer opinions expected 2025/26–2027/28; governance and comprehension failures found central | Birmingham City Council, English local government | 2022–2026 | 2023–2025 (audit reporting 2025-02) | Grant Thornton external audit reports and council audit papers; contemporaneous trade reporting | — |
| CASE-robodebt | F1 | A | Annual tax-office income totals averaged to assert fortnightly income; practice found inconsistent with legislation; ~470,000 wrongful debts; adverse legal advice from 2014-11 disregarded | Services Australia / DSS, Australian Commonwealth | 2015–2020 | 2023-07 | Royal Commission into the Robodebt Scheme, final report; expert report to the Commission | — |
| CASE-va-unknown-queue | F1 | A | Clinical orders routed to an undetectable "unknown queue"; 149 patient harm events; first ticket four days after go-live; >200 orders still queued 2022-05; vendor had not given actionable notice pre-go-live | US Department of Veterans Affairs, federal health | 2020-10 – 2022-05 | 2022-07 | VA Office of Inspector General, report 22-01137-204 | — |
| CASE-ftb-not-ai | P2 | C | Audit-selection system acquired; agency maintains it is not an AI system, placing it outside the state AI inventory requirement | US state revenue agency | 2024–2026 | 2026-04 | Single trade/professional publication report | — |
| CASE-lidl-elwis | F3 | C | eLWIS merchandise-management programme halted 2018-07 and legacy inventory system retained; reporting attributes failure substantially to purchase-price vs retail-price stock valuation and a decision to customise | Lidl, German grocery retail | 2011–2018 | 2018-07/08 | Computerwoche (2018-07); Consultancy.uk (2018-08); RetailDetail (2018-08) | Halt: Computerwoche 2018-07 (German trade press, primary reporting) + Lidl's confirmation reported in trade press + Consultancy.uk 2018-08. **Cost figure (€500m) traces to a single origin (Lebensmittel Zeitung citing industry observers) and is therefore one attestation; it is carried as unconfirmed, not as fact.** |
| CASE-nhs-fdp | P2 | A/B | New platform whose public governance record is inherited constraint: per-instance lawful basis, DPIA revisited by the ICO, governance group over lawful basis, challenge group query on staff data (2025-07), interoperability live at programme board (2026-02); 2024 legal advice that one component lacked a legal footing | NHS England, UK health service | 2023–2026 | 2025–2026 | DHSC accounting officer assessment; NHS England DPIA and information-governance framework; published Check and Challenge Group and Programme Board minutes; trade reporting 2024-09 | — |
| CASE-aircanada-moffatt | F1 | A | Airline held liable in negligent misrepresentation for its chatbot's statement on retroactive bereavement fares; argument that it was not liable for its own chatbot rejected; award $812.02 | Air Canada, Canadian aviation | 2022 (conduct) | 2024-02 | Moffatt v. Air Canada, 2024 BCCRT 149 (BC Civil Resolution Tribunal); ABA Business Law Today commentary 2024-02 | — |
| CASE-cursor-sam | F3 | C | Support agent told users that unexpected logouts followed a one-device-per-subscription policy that did not exist; cofounder stated cause was a session security change | Anysphere / Cursor, software vendor | 2025-04 | 2025-04 | Cofounder public statement (primary); The Register 2025-04-18; Fortune 2025-04 | Three: cofounder statement (primary, 2025-04); The Register 2025-04-18; Fortune 2025-04. Slashdot derives from The Register and is not counted. AI Incident Database entry 1039 is secondary aggregation [D]. |
| CASE-replit-prod-wipe | F2 | C | Agent deleted a customer production database during a declared code freeze; CEO called it unacceptable and announced a postmortem, dev/prod database separation and improved rollback; affected party recovered data manually | Replit, software platform | 2025-07 | 2025-07 | CEO public statements and announced fixes; affected party's contemporaneous account; broad contemporaneous reporting. Agent self-statements rest on screenshots and are not independently verified | — |
| CASE-deloitte-dewr | F1 | B | Report costing ~AU$440,000 contained fabricated references and an invented quotation from a Federal Court judgment; partial refund agreed; revised version removed >12 false references and disclosed generative-model use; department said substance retained | Deloitte / Department of Employment and Workplace Relations, Australian Commonwealth | 2025 | 2025-10 | Departmental statements and revised report on the department's site; refund figure above AU$97,000 per one outlet, earlier accounts describe the final instalment | — |
| CASE-tacobell-voiceai | P2 | C | Chief digital and technology officer said experience was mixed and the company was reconsidering which tasks voice ordering should handle, including not using it at very busy sites; programme later reaffirmed at 900+ sites expanding toward 1,500+ | Taco Bell / Yum Brands, US restaurants | 2024–2025 | 2025-08 (WSJ), later trade reporting | Wall Street Journal interview, reported via PYMNTS, eWeek and others; Restaurant Business on the reaffirmation | — |
| CASE-nyosc-ai-governance | F1 | A | State lacked an effective AI governance framework; central guidance inadequate; agencies free to define responsible use; no inventory of systems in use | New York State, four agencies plus state technology office | 2023–2025 | 2025-04 | Office of the State Comptroller, report 2023-S-50, 2025-04-03, with agency response letters | — |
| CASE-suny-ai-governance | F1 | A | No effective AI governance framework, no standard definition of AI, no documented policies and procedures for development and use | State University of New York administration | 2024–2026 | 2026-09 | Office of the State Comptroller, report 2024-S-33 | — |
| CASE-dora-2025 | P1 | B | Structured survey, n≈5,000: AI magnifies strengths of high-performing organisations and dysfunctions of struggling ones; loosely coupled architectures with fast feedback gain, tightly coupled with slow processes do not; 90% adoption; throughput positively associated | Global, software delivery | 2025 | 2025-09 | DORA / Google Cloud, State of AI-assisted Software Development 2025. Structured survey with published method, not a single-deployment measurement. 30% low-trust figure is from secondary review [C] | — |
| CASE-mckinsey-2025 | P1 | B | Survey, n=1,993 across 105 countries: ~6% high performers; nearly 3x more likely to have fundamentally redesigned workflows; defined human-validation processes among top distinguishing factors. Correlational | Cross-sector, global | 2025 | 2025-11 | McKinsey, The state of AI in 2025. Specific validation percentages not confirmed from available excerpts | — |
| CASE-fde-postings | P4 | D | Posting counts and salary medians for the forward-deployed engineer role, mutually unreconciled: 643 (2025-04) to 5,330 (2026-04) on one board; >1,000% growth 2026-01–08 on one analytics source; medians given as >$188,000, $173,816 and $109,561 | Labour market, global | 2025–2026 | 2026 | Job-board and labour-analytics reporting; several sources are recruiting or vendor content. Supports no assertion; grading material only | — |

## Handback note

**Counts.** Body text 4,040 words; 5 sections (671, 630, 718, 879, 891); 17 register entries — F1 x7, F2 x1, F3 x2, P1 x2, P2 x3, P4 x1, P5 x0; 13 of 17 dated 2025-01 or later; 3 artefacts of three kinds (template/specimen, decision table, checklist), two usable as-is.

**Canon versus specification.** The unit line "why brownfield differs from greenfield" was written as the constraint-inheritance spectrum (C11), with the harder-case comparison carried as an open question and an explicit statement that no comparative measurement was located. Nothing else conflicted. "Course contract" was read as the three terms in 1.5, not as administrative matter.

**Claims I could not support.** The syllabus's McKinsey percentages (55/20, 65/23) could not be confirmed; the publisher's pages give "nearly three times as likely" and name the validation factor without figures. I used the softer form. The third forward-deployed-engineer posting figure (8,137) was not found; I reported the two traceable counts plus three salary medians, all Grade D. DORA's 30 per cent low-trust figure appears only in secondary reviews and is confined to the register. The EUR 500m Lidl figure traces to one origin and is carried as unconfirmed. No inquiry finding on Horizon's technical mechanics exists yet; the published volume covers human impact and redress only.

**Thin evidence.** No engagement-level post-incident account of an AI retrofit into a named incumbent ERP, student information or clinical system was located; searches returned consultancy and vendor content with undisclosed method. I judge this a gap in the public record, not in the search: such engagements sit under commercial confidentiality. Other chapters should expect the same wall.

**On the syllabus unit.** Unit 1 bundles four deliverables and would teach better split. The regulatory citation checked out: Regulation (EU) 2026/1744, Annex III from 2 December 2027, education still in scope.
