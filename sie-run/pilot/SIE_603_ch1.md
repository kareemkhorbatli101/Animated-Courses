# Chapter 1 — What makes a record authoritative

> **Volume:** SIE 603 — Anatomy of Systems of Record
> **Unit:** 1 of 12 · **Learning outcomes addressed:** LO2, LO6, with LO1 introduced
> **Status:** pilot draft, 2026-12-10

This chapter settles what the word *authoritative* does, and what it costs to claim it. Authority is not a property of software. It is a commitment an organisation has made about which store settles a dispute, and a commitment the law has separately made about which class of fact must be preserved, produced, amended or logged. The two do not automatically coincide, and most of the engineering risk in an unfamiliar system lives in the gap between them.

By the end of the chapter a reader can take an operational system they have never seen, name the authoritative store for a given class of fact, say which instrument imposes the obligation, and determine whether the store can answer the question an auditor will actually ask: not *what is true now* but *what did this system hold on a past date about the state of affairs on an earlier date*. That second question introduces bitemporality and the collision between retention duties and erasure rights, which this chapter treats as part of what authority means rather than as a later refinement.

## 1.1 The authoritative record and the system of engagement

```yaml
id: SIE603-01-01
title: The authoritative record and the system of engagement
reading_minutes: 8
with_questions: 14
prerequisites: []
cases: [CASE-sec-offchannel (F1), CASE-moffatt-aircanada (F1)]
artefact: ART-603-01-A
outcome: LO2
durability: durable
review_by: 2030-06
```

A system of record is the authoritative store for a class of fact: the thing other systems reconcile to. The definition is operational before it is technical, and the operational part is the part engineers habitually skip. No property of a database makes it authoritative. What makes it authoritative is that when two stores disagree, the organisation corrects the other one.

ISO 15489-1 gives the recordkeeping profession's version of the same idea, expressed as four characteristics an authoritative record must carry: authenticity, reliability, integrity and useability [A, ISO 15489-1:2016 §5.2.2.1–5.2.2.4]. The clause numbering here was confirmed from the contents listing of the Australian adoption of the standard rather than from the ISO text, which was not consulted in preparing this draft [C, 2026, secondary summary of standard structure]. The four characteristics are useful because each one fails differently. Authenticity fails when the record cannot be shown to come from the source it claims. Reliability fails when the record does not fully and accurately represent what it attests to. Integrity fails when the record has been altered without the alteration being marked and traceable. Useability fails when the record exists but cannot be located, retrieved and presented in time to be of use. A store can satisfy three and fail the fourth, and the failure will not announce itself.

Against the system of record sits the **system of engagement**: the interaction surface, the place where people transact rather than where facts settle. The distinction is usually traced to a 2011 white paper published by AIIM, which contrasted systems of record built around transactions and governance with systems of engagement built around interaction and collaboration [C, 2011, industry white paper, not peer-reviewed]. The term is taxonomy, not evidence, and the paper itself supports no claim about frequency or consequence. It is cited here because the vocabulary is in wide use and because the boundary it names is where authority is most often mislaid.

The mislaying is documented. In January 2025 the US Securities and Exchange Commission announced settled charges against nine investment advisers and three broker-dealers for failures to maintain and preserve electronic communications, with penalties between $4m and $12m per firm, $600,000 for one self-reporting firm, and $63.1m in total; the firms admitted that personnel sent and received off-channel communications that were records required to be maintained under the securities laws, and the violations were framed under Exchange Act Rule 17a-4(b)(4) [A, 2025-01, US broker-dealers and advisers, SEC settled orders]. The engineering content of that case is not a compliance lesson. It is that the obligation attached to a *class of fact* — business communications — and followed that fact into whichever channel carried it. The firms had a system of record. The record had moved.

The converse failure is that an engagement surface acquires authority nobody granted it. In *Moffatt v Air Canada* the British Columbia Civil Resolution Tribunal held the airline liable in negligent misrepresentation for information its website chatbot gave about retroactive bereavement fares, rejecting the argument that the airline was not responsible for its chatbot, and observing that customers should not have to check information found on one part of the website against another part of the website; damages were $650.88 plus $36.14 interest and $125 in fees [A, 2024-02, Canadian airline, 2024 BCCRT 149]. The decision is a small-claims tribunal ruling and is not binding precedent, which limits its doctrinal weight but not its diagnostic value [A, 2024-02]. Authority was assigned by the relying party, not by the architecture diagram. The 2025 SEC orders show the same mechanism running in the opposite direction within twenty-four months, which is why this pattern is treated as current rather than historical.

The practical consequence for a retrofit is a single question asked of every store encountered: if this disagreed with its neighbour tomorrow, which one would be corrected. Where the answer is "nobody knows", the system has no authoritative record for that fact class, whatever the documentation says.

### Questions

1. **(applied)** On MERIDIAN, determine the authoritative store for a student's current legal name. Both legacy ID schemes are in play and `preferred_name` is nullable. State which table settles the fact, what reconciles to it, and what evidence you used to decide.
2. **(judgement drill)** An organisation's shift handovers are conducted in a chat product. Operations managers treat the chat history as the record of who was on duty. The HR system holds a roster that is edited retrospectively. A dispute arises about a shift four months ago. Decide which store is authoritative, and state what you would change so that the next dispute has an answer. No option is clean.
3. **(evidence drill)** Grade this claim and name what is missing: "Most organisations have lost control of their records because communication has moved to unmanaged channels." Identify the grade the sentence would need, and the grade of the evidence available in this section.

## 1.2 The obligation runs to the fact, not to the table

```yaml
id: SIE603-01-02
title: The obligation runs to the fact, not to the table
reading_minutes: 8
with_questions: 13
prerequisites: [SIE603-01-01]
cases: [CASE-sec-offchannel (F1), CASE-kpmg-mw-2025 (F1), CASE-dod-fy2025 (F1)]
artefact: ART-603-01-B
outcome: LO6
durability: durable
review_by: 2029-06
```

Legal instruments do not name schemas. They name classes of fact and attach duties to them. This is the structural reason an authority map cannot be derived from a data dictionary, and it is why the engineer's first artefact in an unfamiliar system is a mapping from fact class to store rather than a diagram of tables.

Four instruments illustrate the shape. Sarbanes-Oxley s.404 requires management to assess and report on internal control over financial reporting, with auditor attestation for the filers it covers [A, Sarbanes-Oxley Act 2002 s.404(a)–(b)]. It does not mention a general ledger. It attaches to the assertion that the financial statements are reliable, which in practice means the controls over whatever stores produce them. Exchange Act Rule 17a-4(b)(4) attaches preservation duties to communications relating to the business as such, irrespective of channel [A, 17 CFR 240.17a-4(b)(4)]. FERPA gives a parent or eligible student the right to request amendment of an education record believed to be inaccurate, misleading or in violation of privacy rights, requires a decision within a reasonable time, and on refusal requires notice of the right to a hearing; where the hearing upholds the record, the requester must be notified of the right to place a statement of disagreement in the record [A, 34 CFR §99.20, §99.21]. The HIPAA Security Rule requires audit controls: mechanisms that record and examine activity in systems containing or using electronic protected health information, with the frequency of review determined by the entity's own risk analysis [A, 45 CFR §164.312(b); frequency position attributed to an OCR cybersecurity newsletter quoted in secondary reporting, C, 2025].

Each of those attaches to a fact class: the reliability assertion, the business communication, the education record, the access event. None attaches to a table. The engineer's obligation is therefore to establish, for each class, which store holds it, and whether that store can discharge the duty. These texts were cited from current secondary reporting and from the citation apparatus carried in the course specification; the specification itself records that the primary versions were not re-fetched and must be verified before first delivery, and that open item stands in this draft [C, 2026, course specification open item].

The mapping is not usually discharged well. KPMG's 2025 study of material weaknesses, drawing on Audit Analytics data, counted 238 companies disclosing material weaknesses in that year and found information technology general controls to be the single most frequently cited problem area; its 2024 predecessor counted 279 companies, around 8% of 3,502 annual reports examined, with information technology, software, security and access issues as the leading root-cause theme [B, 2025, US public companies, audit-firm study of Audit Analytics data, conflicted]. The exact share of 2025 material weaknesses attributable to IT general controls could not be confirmed from the published summary and is not asserted here. Deloitte's commentary on Audit Analytics data to December 2025 identifies access and change management specifically [C, 2025, audit-firm commentary, conflicted].

Where the mapping fails at scale, the record stops being usable as evidence. The US Department of Defense Inspector General issued a disclaimer of opinion on the Department's FY 2025 financial statements, being unable to obtain sufficient evidence to form an opinion; among the recurring deficiencies recorded is that the Department lacked sufficient interface controls to ensure timely reconciliation of data and correction of errors, creating the risk that financial system data are incomplete or inaccurate [A, 2025, US federal government, DoD OIG audit report]. A disclaimer is the strongest available statement that a system of record has failed the reliability characteristic: not that the numbers are wrong, but that no one can establish whether they are right.

Two working rules follow. First, an authority claim must name its instrument. A store described as "the system of record for payroll" without a named obligation is an assertion of habit, not of authority. Second, the instrument's fact class is almost always broader than the store, so the map must record the residue: the places that fact also lives, and whether those copies are in scope of the duty. The authority matrix taught later in this volume (SIE 603, unit 7) is built on that residue, not on the tidy part.

### Questions

1. **(applied)** On LEDGERWORKS, produce a four-row fact-class map covering posted journal entries, period-close status, trade receivable balances and inventory unit cost. For each, name the store, the obligation you believe attaches, and every other location the fact is held.
2. **(case extension)** Take the DoD FY 2025 interface-control deficiency and change one variable: the interfaces reconcile correctly but with a 40-day lag. State what the auditor can and cannot now assert, and what you would instrument.
3. **(diagnostic)** `print: drop` Which of the following attaches a duty to a class of fact rather than to a named system: (a) "the ERP must be backed up nightly"; (b) "records of requests for and disclosures of education records must be maintained"; (c) "the finance team uses Oracle"; (d) "the audit log table has a retention trigger".
4. **(evidence drill)** The KPMG figure is annotated `conflicted`. Explain what the conflict is, what it would take to remove it, and whether its presence changes the grade or only the reading.

## 1.3 Authority is a claim about a past point in time

```yaml
id: SIE603-01-03
title: Authority is a claim about a past point in time
reading_minutes: 9
with_questions: 15
prerequisites: [SIE603-01-02]
cases: [CASE-robodebt (F1), CASE-bates-horizon (F1), CASE-birmingham-oracle (F2), CASE-xtdb-claims (P4)]
artefact: ART-603-01-C
outcome: LO6
durability: durable
review_by: 2030-06
```

The question an auditor, a tribunal or a regulator asks is rarely *what is true*. It is *what did this system hold, on the date it acted, about the state of affairs on an earlier date*. A store that can only answer the first question is not authoritative for anything contested.

Two clocks are required. **Valid time** is the period over which the fact was true in the world. **Transaction time** is the period over which the system held that belief. A record carrying both is a **bitemporal record**. The distinction is standardised: SQL:2011 supports transaction time through system-versioned tables carrying a period named `SYSTEM_TIME`, supports valid time through a user-named application-time period, permits at most one of each per table, and names the combination system-versioned application-time period tables [C, 2011, secondary summaries of ISO/IEC 9075:2011; the standard text was not consulted]. Implementation is uneven, which matters for retrofit: MariaDB added system-versioned tables in 10.3 and application-time support in 10.4.3, SAP HANA 2.0 SP03 supports system versioning, and the PostgreSQL proposal is not fully conformant [C, 2024, secondary summaries]. Notably, none of the three sandbox systems in this programme carries native bitemporal support, which is the normal condition.

The cost of collapsing the two clocks is documented at national scale. Australia's Robodebt Royal Commission found that the scheme's use of income averaging — taking employer-reported annual income, dividing it evenly and allocating it across fortnights — was inconsistent with social security legislation, and that the Department of Social Services had been advised in November 2014 that the method did not accord with legislation [A, 2015–2019 operation, 2023-07 report, Australian federal government, Royal Commission final report]. The Commission's formulation of the defect is precise: a state of satisfaction as to any given past fortnight cannot be reached by looking at an annual figure and averaging it across the year [A, 2023-07]. An ANU analysis of departmental data supplied to the Commission found that almost nobody receiving income had completely stable earnings over the period the scheme operated [B, 2023, Australian welfare recipients, academic analysis of departmental data]. The record was accurate at annual valid-time granularity and was used to assert a fortnightly fact it could not carry. This case is older than thirty-six months and is retained because the defect is a property of temporal record semantics rather than of any tooling generation; a current instance is placed alongside below.

The same failure in transaction time removes the ability to reconstruct a past position at all. Birmingham City Council's Oracle implementation left the council, on the external auditor's reported assessment, unable to reconcile its bank accounts or reliably understand its cash position, with reporting in February 2025 stating that reliable, auditable accounts were not expected until the reimplementation completed in 2026 [C, 2022–2025, UK local government, press reporting of external audit findings]. One report states that the auditor expected disclaimer opinions for 2025/26, 2026/27 and 2027/28 because of problems with historic data; the page carried no date and the underlying audit documents were not consulted [C, undated reporting, single source]. The structure of that consequence is worth stating plainly: a transaction-time gap in one period propagates forward, because every later period's opening position is an assertion about a past state the system can no longer evidence.

The disputed-record case is where both clocks are tested at once. In *Bates & Ors v Post Office Ltd (No 6: Horizon Issues)* the High Court determined fifteen issues concerning the operation of the Horizon system over twenty-one hearing days in 2019; the Criminal Cases Review Commission's referral statement records the court's finding that there were numerous bugs, errors or defects in the system capable of causing, and which did in fact cause, shortfalls in Post Office branches [A, 1999–2019 operation, 2019-12 judgment, UK postal network, [2019] EWHC 3408 (QB); the finding is quoted from the CCRC referral statement, the judgment text itself was not retrieved in preparing this draft]. The claim the organisation had been making for two decades was a bitemporal claim: that the branch account as the system held it on a past date was a reliable statement of the branch's position on that date. The Post Office Horizon IT Inquiry's Final Report Volume 1 was published on 8 July 2025 with nineteen recommendations to the Minister and a government response requested by 10 October 2025; that volume addresses human impact and redress, and the volume on causes and accountability was not published at the time of writing, so no technical finding is attributed to it here [A, 2025-07, UK statutory inquiry].

Vendor claims in this area should be graded before being read. One bitemporal database vendor's materials assert that immutable bitemporal trade records make auditable corrections possible and "compliance easy", and that without them knowledge-time data is lost forever [D, 2025, vendor marketing, method undisclosed]. The architectural observation is unobjectionable and is made independently in the standards work cited above. The compliance claim is unsupported, discloses no method, and supports nothing.

### Questions

1. **(applied)** On CARELINE, appointment cancellations before 2018 were recorded by deletion, so historical utilisation is unrecoverable from the live table. Establish what can still be reconstructed from the FHIR `AuditEvent` and `Provenance` resources, and write a one-page statement of what cannot be reconstructed and why.
2. **(judgement drill)** A grades table holds a single `score` column with no history. An appeal is lodged about a mark issued fourteen months ago; the mark has since been amended twice. Decide what you would tell the appeals panel, and decide whether to reconstruct from backups, from application logs, or to state that reconstruction is not possible. Each option carries a cost you must name.
3. **(case extension)** Take the Robodebt averaging defect and change one variable: the department holds genuine fortnightly employer reporting for 60% of recipients and annual data for the rest. State what changes about the authority of the resulting debt record, and what changes about the engineering.
4. **(evidence drill)** The vendor claim in this section is graded D. Rewrite it as the strongest sentence the available evidence would support, and say what measurement would raise it to B.

## 1.4 Retention and erasure pull in opposite directions

```yaml
id: SIE603-01-04
title: Retention and erasure pull in opposite directions
reading_minutes: 8
with_questions: 14
prerequisites: [SIE603-01-03]
cases: [CASE-imy-boozt (F1), CASE-edpb-cef-erasure (F1), CASE-edpb-blockchain (F1), CASE-ocr-audit-controls (F1)]
artefact: ART-603-01-B
outcome: LO6
durability: perishable-24m
review_by: 2028-06
```

An authoritative record is one whose past states can be proved. A subject-rights regime grants individuals the power to require that certain past states be destroyed. These two requirements are both binding, and in a single store they are not jointly satisfiable. Treating this as a legal problem to be routed elsewhere is the characteristic error; it is a data-model decision taken at design time or taken by default.

The statutory architecture is explicit about the collision. The GDPR grants a right to erasure of personal data in Article 17(1), and removes it in Article 17(3)(b) where processing is necessary for compliance with a legal obligation [A, Regulation (EU) 2016/679 Art 17(1), Art 17(3)(b)]. The Swedish supervisory authority applied exactly that structure in a decision of 4 April 2025 concerning Boozt Fashion AB: the authority found the complainant's request had been complied with, and accepted that order data was retained because a statutory accounting duty applied, with deletion to follow the end of the Swedish accounting retention period [A, 2025-04, Swedish online retailer, IMY decision]. The outcome is instructive precisely because it is unremarkable. Erasure did not fail. It was *scoped* by a retention duty attaching to a different fact class held in the same rows.

Scoping it is harder than the decision makes it sound, and the regulators have now measured how often it is done badly. Through 2025, 32 EEA supervisory authorities ran a coordinated enforcement action on the right to erasure; the report was adopted on 10 February 2026, drew on responses from 764 controllers ranging from small enterprises to multinationals and public bodies, and arose from nine formal enforcement investigations alongside twenty-three fact-finding exercises [B, 2025, EEA controllers across sectors, EDPB coordinated enforcement report; the 764 and 9/23 figures are taken from law-firm and IAPP summaries rather than the report text]. Among the recurring issues identified: controllers relying on inefficient anonymisation techniques as an alternative to deletion, and difficulty assessing and applying the conditions for the right, particularly where erasure must be balanced against other rights [B, 2026-02]. The report recommends that controllers specify, in their records of processing activities, the legal obligations justifying each retention period [B, 2026-02]. That recommendation is an engineering instruction in regulatory clothing: it requires a per-fact-class retention register, which is the artefact this chapter supplies.

Where immutability is architectural rather than chosen, the tension becomes structural. The EDPB's Guidelines 02/2025 on the processing of personal data through blockchain reached version 2.0 on 7 July 2026 and devote a section to the rights of erasure and objection; the consultation report records concerns regarding erasure and immutability as a recurring theme, and records that some respondents argued blockchain immutability supersedes GDPR obligations [A, 2025–2026, EEA, EDPB guidelines and consultation report; the content of the erasure section was not retrieved and is not summarised here]. The respondents' argument does not need adjudication to be useful teaching material: it is the clearest available statement of the belief that a technical property can discharge a legal duty.

The retention side of the collision is enforced independently. In 2025 the US Office for Civil Rights settled a series of HIPAA matters whose corrective action plans required audit controls to record and examine information system activity and a written process to regularly review audit logs, access reports and security incident tracking reports; the settlements include Deer Oaks on 7 July 2025, Vision Upright MRI on 15 May 2025 with a $5,000 payment and two years of monitoring, and Northeast Radiology as the sixth action in the Risk Analysis Initiative [A, 2025, US healthcare providers, OCR resolution agreements]. Whether failure to review logs stood as a discrete violation in each matter could not be confirmed from the published summaries and is not asserted. One 2025 ransomware settlement records a finding of failure to regularly review records of information system activity alongside impermissible disclosure of the protected health information of 248,359 individuals [A, 2025, US healthcare provider, OCR resolution agreement].

The resolution available to an engineer is a separation, and it is the programme's proposal rather than a settled result: hold the *fact that an event occurred, by whom, against which record* in an append-only store with no erasure path, and hold the *erasable payload* in a referenced store that can be destroyed without breaking the trail [C, 2026, proposal of this programme]. HL7 FHIR encodes something close to this on the audit side, stating that servers supporting `AuditEvent` would not generally accept update or delete operations because doing so would compromise the integrity of the audit record, with access typically limited to security, privacy and administration purposes [A, HL7 FHIR R4, AuditEvent resource, Boundaries and Relationships]. Separation does not dissolve the conflict. It moves it to a single declared boundary where it can be argued about with a regulator rather than discovered in a breach.

### Questions

1. **(applied)** On CARELINE, a patient requests erasure of a 2019 `Observation` whose units are known to be inconsistent. The `AuditEvent` and `Provenance` resources reference it. Specify precisely what is deleted, what is retained, and what the audit trail will read like afterwards.
2. **(judgement drill)** A retention duty requires seven years. A deletion request arrives in year two. The data is held in one table that also carries the fields the duty attaches to, and the table feeds a nightly extract to three downstream systems you do not control. Decide what you do in the next thirty days, and name what you are accepting.
3. **(discussion)** The claim that an immutable architecture cannot be made to comply with an erasure right is contested, and both positions are held by serious practitioners. Set out the strongest version of each and identify what evidence would settle it.

## 1.5 Establishing authority in a system nobody documented

```yaml
id: SIE603-01-05
title: Establishing authority in a system nobody documented
reading_minutes: 8
with_questions: 13
prerequisites: [SIE603-01-01, SIE603-01-02, SIE603-01-03]
cases: [CASE-hgtc-grades (F2), CASE-ocr-audit-controls (F1), CASE-dod-fy2025 (F1)]
artefact: ART-603-01-A
outcome: LO1
durability: durable
review_by: 2030-06
```

The preceding sections define authority. This one is about obtaining it as a finding, in a system whose documentation is partial and whose institutional memory sits with one person who half-remembers. The determination rests on four probes, each of which can be run against a live system in a working week, and none of which depends on documentation being correct.

**Probe one: who reconciles to it.** Not who reads it. Reconciliation is the observable behaviour of authority: find the job, report, spreadsheet or human routine that compares two stores and corrects one of them. The direction of correction is the answer. Where no such routine exists for a fact class held in two places, there is no authoritative store for it, and that finding is itself reportable.

**Probe two: what instrument names the fact.** Covered in the fact-class map. The probe's output is an obligation, a retention floor, and a named party who can demand production.

**Probe three: what the trail can reconstruct.** The test is adversarial and is run against a specific disputed record rather than in general. A trail that records that a row changed, without recording the prior value, the actor and the stated reason, cannot discharge an amendment regime such as the FERPA hearing provisions, under which a record upheld at hearing must be capable of carrying the requester's statement of disagreement alongside it [A, 34 CFR §99.21]. FERPA also carries a recordkeeping section titled "What recordkeeping requirements exist concerning requests and disclosures?" at §99.32; its text was not retrieved in preparing this draft and nothing is asserted about its contents here, which is a gap in this search rather than in the public record [A, 34 CFR §99.32, text not consulted].

**Probe four: what cannot be deleted, and by whom.** The erasure and retention map from the previous section, applied as a privilege question: who holds `DELETE`, who holds direct-insert paths that bypass the application, and what the trail shows when they are used. LEDGERWORKS carries a period-close routine that can be bypassed by direct insert, which is the seeded form of this pathology.

The failure mode the probes are designed to catch is a trail that exists and is not read. The South Carolina Technical College System reviewed grading at Horry-Georgetown Technical College and identified 86 grade changes across the summer 2024 and autumn 2024 semesters, most of them raising grades; the college stated it became aware of the issue in March 2025 and conducted an internal investigation with the state system's human resources division and legal counsel, three long-serving administrators including the president subsequently departed, and a faculty member complained to the state Inspector General in January 2026 [B, 2024 changes, 2025 investigation, 2026-07 publication, US two-year college, state system review reported in trade press; the review document itself was not consulted]. The sequence matters more than the count. The anomaly was noticed by an instructor who saw a mark on her own class list change, not by a control that read the amendment trail. The data to detect eighty-six unauthorised amendments was present throughout.

This is the same shape as the regulatory finding in the previous section, viewed from the other end: the OCR corrective action plans of 2025 require not merely that audit controls record activity but that a written process exist to review the records regularly, with frequency set by the entity's own risk analysis [A, 2025, US healthcare providers, OCR resolution agreements]. A recording mechanism without a reading mechanism produces evidence nobody has seen, which is indistinguishable from no evidence until a dispute arrives.

Scale does not help. The DoD Inspector General's recurring-deficiency record identifies absent interface controls for timely reconciliation and error correction as a condition under which financial system data may be incomplete or inaccurate [A, 2025, US federal government, DoD OIG]. Probe one, run at departmental scale, returns the finding directly: reconciliation was not happening, so authority was not established, so no opinion could be formed.

The output of the four probes is not a diagram. It is three documents: a fact-class authority register, an authority matrix of role against record against action, and an invariant catalogue in enforceable language. This chapter supplies the first. The second and third are built in later units of this volume (SIE 603, units 7 and 2), and the authority levels that constrain any later AI component (SIE 611, unit 1) are stated against the register produced here, not against the schema.

### Questions

1. **(applied)** Run probe one on MERIDIAN for the fact "a student's enrolment status in the current term". Identify every reconciliation routine, state the direction of correction, and name the authoritative store or report that none exists.
2. **(judgement drill)** Probe three returns the result that a disputed fee ledger entry cannot be reconstructed, because 4,000 historical unbalanced rows sit behind a `reconciled` flag whose setting is not itself logged. The client wants a written opinion on the entry. Decide what you write.
3. **(case extension)** Take the Horry-Georgetown grade-change case and change one variable: the amendment trail is read monthly by an automated exception report. State what the report would need to contain to have caught the pattern, and what it would have missed.
4. **(diagnostic)** `print: drop` Probe one establishes authority by observing: (a) which store has the most rows; (b) which store the documentation names; (c) which store is corrected when two disagree; (d) which store has the audit trigger.

## Artefacts

### ART-603-01-A — Authority determination decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10 · **Owner role:** lead systems engineer on the engagement (not the data owner; the determination must be independent of the store's custodian) · **Usable as-is:** yes
**Feeds:** ART-603-01-B (authority register); the authority matrix (SIE 603, unit 7); the invariant catalogue (SIE 603, unit 2)

For one fact class in one candidate store, answer the four probes, then read the verdict.

| # | Condition | Values |
|---|---|---|
| C1 | Does a reconciliation routine exist that corrects another store from this one? | yes / no / routine exists but direction is contested |
| C2 | Is this fact class named by a retention, production or amendment obligation? | yes, instrument named / yes, instrument not identified / no |
| C3 | Can the store answer: what did it hold on date D about the state on date E < D? | both clocks / transaction time only / valid time only / neither |
| C4 | Is there a path that changes this fact without an entry in the trail? | none found / yes, named / not established |

| C1 | C2 | C3 | C4 | Verdict |
|---|---|---|---|---|
| yes | yes, named | both clocks | none found | **Authoritative.** Record in register; no remediation. |
| yes | yes, named | transaction time only | none found | **Authoritative for present-state assertions only.** Flag: cannot evidence a past valid-time fact. |
| yes | yes, named | any | yes, named | **Authority claimed but not defensible.** Close the path or stop claiming authority. Blocking finding. |
| yes | no | any | any | **Operationally authoritative, no legal duty identified.** Re-run C2 with counsel before concluding "no". |
| no | yes, named | any | any | **Obligation without an owner.** Highest-priority finding: a duty attaches to a fact nobody settles. |
| contested | any | any | any | **Contested.** Do not proceed to design. Escalate to the obligation owner for a decision. |
| any | any | neither | any | **Not a system of record.** Treat as a system of engagement regardless of its name. |

**Worked example — LEDGERWORKS, fact class "posted journal entry".**
C1: the trial balance routine nets `journal_lines` to zero and is the correcting authority over the AR and AP sub-ledger summaries — **yes**. C2: internal control over financial reporting attaches to the reliability assertion the ledger produces — **yes, instrument named (Sarbanes-Oxley s.404)**. C3: `journal_entries` carries a posting date and an effective date, so both clocks are present in principle; however, back-dated receipts drive inventory cost negative, which demonstrates that valid-time back-dating is accepted without a transaction-time correction record — **both clocks, degraded**. C4: the period-close routine can be bypassed by direct insert — **yes, named**.
**Verdict: authority claimed but not defensible.** Blocking finding. The remediation is not a report; it is closing the direct-insert path or revoking the authority claim, and the finding is recorded in ART-603-01-B with the bypass named.

**When not to use this.** Not for fact classes whose only consumer is analytical and whose errors have no operational or legal consequence; the table will return "not a system of record" at the cost of a day's work. Not as a substitute for legal advice on C2 — a "no" at C2 is a provisional finding, never a conclusion. Not on a store mid-migration, where C1 is unstable by construction; wait for cutover or run it against both stores separately.

### ART-603-01-B — Fact-class authority register

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10 · **Owner role:** records or information governance owner, countersigned by the system owner · **Usable as-is:** yes
**Feeds:** the retention schedule; the integration-surface inventory (SIE 603, unit 9); subject-rights response runbooks

Blank form, one row per fact class:

| Fact class | Authoritative store | Other locations | Instrument | Retention floor | Valid-time source | Transaction-time source | Erasure exposure | Reconciles from | Owner role | Verdict (ART-603-01-A) | Date assessed |
|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |

**Worked example — CARELINE, two rows.**

| Fact class | Authoritative store | Other locations | Instrument | Retention floor | Valid-time source | Transaction-time source | Erasure exposure | Reconciles from | Owner role | Verdict | Date assessed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Access to a patient's clinical data | `AuditEvent` (FHIR façade over the access log) | application server logs (90 days); reverse-proxy logs | HIPAA Security Rule §164.312(b) | per entity risk analysis; not set in CARELINE | `recorded` instant | none; resource is append-only by server policy | none for the event fact; subject-identifying payload only | n/a — origin store | security officer | Authoritative for present-state assertions only | 2026-12-10 |
| Whether an appointment occurred | `Encounter` | `Appointment`; clinic-level utilisation extract | contractual reporting; no statutory instrument identified | 6 years (assumed, unverified) | `period.start` / `period.end` | `meta.lastUpdated` only | high: cancellation pre-2018 removed by deletion | utilisation extract corrected from `Encounter` | clinic operations manager | Authority claimed but not defensible | 2026-12-10 |

The second row is the common result and is the reason the register has a verdict column. Pre-2018 cancellations were recorded by deletion, so the store cannot evidence a past valid-time fact about non-attendance, while the utilisation extract is nevertheless corrected from it. The register records the contradiction rather than resolving it.

**When not to use this.** Not as a data catalogue. The register has one row per fact class, not per table or per field, and a register that has grown past roughly sixty rows for a single system has been filled in at the wrong granularity. Not for systems with no external obligation and no cross-system reconciliation, where the maintenance cost exceeds the finding.

### ART-603-01-C — Audit-evidence reconstruction protocol

**Kind:** measurement protocol · **Version:** 1.0 · **Date:** 2026-12-10 · **Owner role:** internal audit, or the engineer conducting the archaeology where internal audit does not exist · **Usable as-is:** requires one local decision (step 2 tolerance) before first use
**Feeds:** the audit-evidence exercise in this volume's laboratory programme; ART-603-01-B (erasure exposure and transaction-time columns)

Measures whether a trail can reconstruct a disputed record. Run per disputed record, not per system.

1. **Select.** Take one record changed at least twice, at least six months ago, in a fact class with a named instrument. Do not select a convenient record.
2. **State the question.** Write the question in the form a tribunal would ask: "what value did this record hold on date D, and on what authority was it changed on date C?" Record the tolerance accepted locally for date precision before beginning; this is the one decision the protocol does not make.
3. **Reconstruct from the trail alone.** Application logs, backups and personal recollection are excluded at this step. Record elapsed time.
4. **Score each of five elements** as present, partial or absent: prior value; new value; actor identity resolvable to a person; stated reason; timestamp distinguishable as valid time or transaction time.
5. **Score authority.** Was the actor entitled to make this change at the time it was made, evidenced from role data as it stood then rather than as it stands now.
6. **Re-run with the excluded sources admitted.** Record the delta. The delta is the measurement of how much of the organisation's evidence is outside its system of record.
7. **Report.** Five elements plus authority, as a six-cell result; elapsed time for both passes; and an explicit statement where reconstruction was not possible.

**Worked example — MERIDIAN, one grade amendment.** Selected: a `grades` row for a 2024-25 term changed twice, first from a letter grade under `legacy_scale` to a percentage, then from 62 to 68. Pass one, trail only: prior value **partial** (the scale conversion is not recorded, so the original letter is not recoverable); new value **present**; actor **absent** (the change is attributed to a shared integration account); stated reason **absent** (no column exists); timestamp **partial** (one timestamp, not distinguishable as valid or transaction time). Authority: **not established** — role data holds current entitlements only, so entitlement at the time of change cannot be evidenced. Elapsed: 2h10. Pass two, with application logs admitted: actor becomes **present** for the second change only; reason remains absent. Delta: one element, one change out of two. Reported conclusion: the amendment cannot be reconstructed to the standard a FERPA amendment proceeding would require, and the limiting factor is the absence of a reason field and of historical role data, not the absence of logging.

**When not to use this.** Not as a regular control; it is a diagnostic measurement, expensive per record, and three to five records characterise a system. Not on records inside an open dispute or live litigation without instruction from counsel, since the exercise generates discoverable material. Not before ART-603-01-A has been run on the fact class, because the protocol assumes an authority claim exists to be tested.

## Assessment notes

**1.1 Q1 (applied).** A good answer distinguishes the store that settles the fact from the store most systems read. It identifies that MERIDIAN's two legacy ID schemes mean "the student" is not uniquely resolvable, so the authoritative store for the name is conditional on the authoritative store for identity, and says so rather than picking one. Evidence cited should be observed behaviour — a reconciliation job, a correction routine, a registrar's practice — not the schema.

**1.1 Q2 (judgement drill).** The answer must choose and must name what the choice sacrifices. Strong answers notice that the chat history satisfies authenticity and integrity but may fail reliability (it records what people said, not who was on duty), while the roster satisfies reliability for the present and fails integrity for the past because it is retrospectively editable. Weak answers declare the HR system authoritative because it is the HR system. An answer that recommends freezing the roster on shift start, with amendments recorded as events, has solved the right problem.

**1.2 Q1 (applied).** Four rows, each with a named instrument or an explicit "none identified". The expected catch is that period-close status is a fact with an obligation attaching to it and no store that is authoritative for it, because the `closed` flag can be bypassed. Credit for finding the residue: the trial balance, management reports and any extract that re-states a balance are other locations for the same fact.

**1.2 Q4 (evidence drill).** The conflict is that audit firms sell remediation of the weaknesses they count. Removing it requires the same analysis from a party without that interest, or publication of the underlying Audit Analytics dataset and method such that the count is independently reproducible. The grade is unchanged — it remains a large structured survey of audited disclosures — but the interpretive weight given to the ranking of categories should be reduced, because category assignment is the discretionary step.

**1.3 Q1 (applied).** The deliverable is a statement of limits, not a reconstruction. A good answer separates what the `AuditEvent` trail evidences (that a resource was accessed or changed, by whom, when) from what it cannot evidence (that an appointment existed and did not occur), and identifies that deletion before 2018 destroyed the valid-time fact while leaving the transaction-time trail of the deletion itself, which is a different fact.

**1.3 Q2 (judgement drill).** Three paths, each with a stated cost: backups give a value with no actor or reason and may not be legally admissible as a record of the amendment; application logs may give the actor but not the authority; declining to reconstruct is defensible and must be written as a positive finding. The answer that scores highest states what it would tell the panel *and* what it would commit to changing so the next appeal is answerable.

**1.4 Q1 (applied).** The expected answer deletes or tombstones the `Observation` payload, retains the `AuditEvent` and `Provenance` records of its creation and destruction, and states that the trail will afterwards read as a reference to a resource that no longer resolves. Credit for noticing that the FHIR position against updating or deleting `AuditEvent` means the erasure request cannot be satisfied by removing the audit entries, and that this is a designed outcome rather than an obstacle.

**1.4 Q2 (judgement drill).** A good answer acts within the thirty days on the parts it controls and is explicit about the three downstream systems it does not. It distinguishes suppressing from deleting, states whether suppression is being represented to the data subject as erasure, and names the acceptance: either a known non-compliance with a documented remediation date, or a retention claim made over data for which the instrument has not been identified.

**1.4 Q3 (discussion).** Genuine disagreement. The strongest case for incompatibility is that erasure is a requirement about the data, not about access to it, and an architecture that cannot destroy cannot comply however it is wrapped. The strongest case against is that the regime regulates personal data, and a design holding only non-identifying commitments immutably while keeping identifying payload destructible satisfies both. The evidence that would settle it is an adjudicated decision on a specific separated architecture; a good answer notes that the EDPB consultation record shows the argument being made but does not show it being resolved.

**1.5 Q1 (applied).** Credit for finding more than one reconciliation routine and for noticing they disagree about direction — a timetabling extract corrected from `enrolments` and a fee calculation that corrects `enrolments` from `fee_ledger` activity would be a defensible finding of contested authority. "No routine exists" is a full-credit answer if evidenced.

**1.5 Q2 (judgement drill).** The written opinion must state that the entry cannot be reconstructed, say what was searched, and say what would have been needed. An answer that reconstructs a plausible history from the `reconciled` flag's current state has committed the error the chapter is about. Credit for recommending that the flag's transitions be logged prospectively, and for stating that this does not help the present dispute.

**1.5 Q3 (case extension).** A monthly exception report would need: amendments outside a defined window after term end; amendments by actors other than the instructor of record; amendments clustered by actor or by programme; and net-direction skew. What it would miss: amendments made within the permitted window by an entitled actor under pressure, which is most of what the state review appears to have found. The strongest answers reach the conclusion that detection by control and detection by the instructor are catching different populations.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source |
|---|---|---|---|---|---|---|---|
| CASE-sec-offchannel | F1 | A | Nine investment advisers and three broker-dealers settled charges of failing to maintain and preserve electronic communications; $4m–$12m per firm, $600,000 for one self-reporter, $63.1m total; framed under Exchange Act Rule 17a-4(b)(4) | US broker-dealers and investment advisers | 2025-01 (orders); conduct earlier | 2025-01 | SEC press release 2025-6 and settled orders; corroborated by Simpson Thacher and BCLP client notes |
| CASE-moffatt-aircanada | F1 | A | Tribunal held airline liable in negligent misrepresentation for chatbot statements about retroactive bereavement fares; rejected the argument that it was not responsible for its chatbot; $650.88 damages plus interest and fees. Small-claims tribunal, not binding precedent | Canadian airline | 2022–2023 conduct; 2024-02 decision | 2024-02 | Moffatt v Air Canada, 2024 BCCRT 149; summaries by McCarthy Tétrault, McMillan, ABA Business Law Today |
| CASE-kpmg-mw-2025 | F1 | B, conflicted | Study of disclosed material weaknesses using Audit Analytics data: 238 companies in 2025, IT general controls the most frequently cited problem area; 279 companies (c.8% of 3,502 annual reports) in the 2024 study | US public companies | 2025 | 2026 (2025 edition) | KPMG, *Trends in material weaknesses*, drawing on Audit Analytics; Deloitte commentary on Audit Analytics data to 2025-12 |
| CASE-dod-fy2025 | F1 | A | Disclaimer of opinion on FY 2025 financial statements for want of sufficient evidence; recurring deficiency record identifies absent interface controls for timely reconciliation and error correction, with consequent risk that financial system data are incomplete or inaccurate | US federal government (Department of Defense) | FY2025 | 2025–2026 | DoD OIG audit report and DoD OIG recurring-deficiencies summary |
| CASE-robodebt | F1 | A | Royal Commission found income averaging — annual employer-reported income divided evenly across fortnights — inconsistent with social security legislation; department advised in 2014-11 that the method did not accord with legislation | Australian federal government (DSS / Services Australia) | 2015–2019 | 2023-07 | Robodebt Royal Commission final report; APRA overview of final report; ANU analysis of departmental data |
| CASE-bates-horizon | F1 | A | High Court determined fifteen Horizon issues over 21 hearing days; found numerous bugs, errors or defects capable of causing, and which did cause, branch shortfalls | UK postal network | 1999–2019 | 2019-12 | Bates & Ors v Post Office Ltd (No 6: Horizon Issues) [2019] EWHC 3408 (QB); finding quoted from Criminal Cases Review Commission referral statement |
| CASE-horizon-inquiry-v1 | F1 | A | Statutory inquiry published Final Report Volume 1 with nineteen recommendations to the Minister, government response requested by 2025-10-10; volume addresses human impact and redress, volume on causes not yet published | UK statutory inquiry | 2021–2025 | 2025-07-08 | Post Office Horizon IT Inquiry, Final Report Volume 1 |
| CASE-birmingham-oracle | F2 | C | ERP implementation left the council unable to reconcile bank accounts or reliably understand its cash position on the external auditor's reported assessment; reliable auditable accounts not expected until reimplementation completed in 2026; one report states the auditor expects disclaimer opinions for 2025/26 to 2027/28 because of historic data problems | UK local government | 2022–2025 | 2025-02 (and undated follow-up) | The Register (2025-02-03, 2025-02-27); Computer Weekly; Sheffield Audit Reform Lab report. Underlying Grant Thornton documents not consulted |
| CASE-hgtc-grades | F2 | B/C | State system review identified 86 grade changes across summer and autumn 2024, most raising grades; college became aware 2025-03; three long-serving administrators including the president departed; faculty complaint to state Inspector General 2026-01 | US two-year public college | 2024 changes; 2025 investigation | 2026-07-31 | *Chronicle of Higher Education* (Shea Vance); ABC News 4 report on the state system investigation; HGTC Policy 8.6.5. Review document not consulted |
| CASE-ocr-audit-controls | F1 | A | Series of 2025 HIPAA settlements whose corrective action plans require audit controls recording and examining system activity and a written process for regular review of audit logs, access reports and incident tracking; includes Deer Oaks (2025-07-07), Vision Upright MRI (2025-05-15, $5,000 plus two years' monitoring), Northeast Radiology; one ransomware settlement records failure to review activity records alongside impermissible disclosure affecting 248,359 individuals | US healthcare providers | 2025 | 2025 | HHS OCR press releases and resolution agreements; OCR cybersecurity newsletter; Hunton and Saul Ewing client notes |
| CASE-imy-boozt | F1 | A | Supervisory authority found an erasure request complied with; order data retained under a statutory accounting duty, deletion to follow the end of the accounting retention period; Article 17(3)(b) applied | Swedish online retailer | 2024–2025 | 2025-04-04 | Swedish IMY decision, published via EDPB Article 60 register |
| CASE-edpb-cef-erasure | F1 | B | Coordinated enforcement action on the right to erasure across 32 EEA supervisory authorities; 764 controllers responded; nine formal enforcement investigations and twenty-three fact-finding exercises; seven recurring issues identified, including reliance on inefficient anonymisation as an alternative to deletion and difficulty applying the conditions for the right; recommends recording the legal obligation behind each retention period | EEA controllers, all sectors | 2025 | 2026-02-10 | EDPB CEF 2025 report on the right to erasure; figures from Reed Smith and IAPP summaries |
| CASE-edpb-blockchain | F1 | A | Guidelines on processing personal data through blockchain reached v2.0; section 5.2 addresses erasure and objection; consultation report records erasure and immutability as a recurring concern and records respondents arguing that immutability supersedes GDPR obligations | EEA, cross-sector | 2025–2026 | 2026-07-07 (v2.0) | EDPB Guidelines 02/2025 and the accompanying public consultation report. Erasure section text not consulted |
| CASE-xtdb-claims | P4 | D | Vendor materials assert that immutable bitemporal trade records make auditable corrections possible and compliance easy, and that knowledge-time data is otherwise lost; no method disclosed; used in this chapter only as grading material | Database vendor | undated (current at 2025) | undated | XTDB solutions and v1 documentation pages; JUXT blog |

No P3 or F3 cases are used, so no attestation chains are required. CASE-xtdb-claims supports no assertion and is cited as an object of study.

## Handback note

**Counts.** Body text across the five sections: 3,734 words, inside the 3,200–4,200 band. Five sections, each 659–830 words, each with at least one case and a question block of three or four questions with no repeated type. Fourteen distinct cases: eleven F1, two F2, one P4. Ten are dated 2025-01 or later (SEC, KPMG/Audit Analytics, DoD FY2025, Birmingham, HGTC investigation, OCR, IMY, EDPB CEF, EDPB blockchain, Horizon Inquiry Volume 1); four are older (Moffatt 2024-02, Robodebt 2023-07, Bates 2019-12, XTDB undated). Bates and Robodebt are flagged in-text with the reason their age does not weaken them and each has a 2025 case alongside in the same section. Three artefacts of three kinds: decision table, template/specimen, measurement protocol; the first two are usable as-is, the third needs one local tolerance decision.

**Canon against specification.** One conflict. The brief's front-matter template reads "Learning outcomes addressed: LO1, LO2". SIE 603's LO2 and LO6 are what unit 1 actually addresses, with LO1 introduced in 1.5; I wrote the accurate set rather than the template's placeholder. Second, the specification places bitemporality and erasure nowhere in the twelve units; the instruction to introduce both here was followed, and 1.3 and 1.4 will need to be de-duplicated against units 2, 6 and 11 when those are written. Third, the specification says "no AI content appears until the final unit, deliberately" — the Moffatt case in 1.1 and the cross-reference to authority levels in 1.5 come close to that line. I judged them admissible because neither teaches AI integration; Moffatt is used as a case about where authority is assigned, not about chatbots. A reviewer may disagree.

**Claims I could not support.** The session's network allowlist blocked direct fetching of every primary source I tried: ecfr.gov, hl7.org, hhs.gov, sec.gov, judiciary.uk, caselaw.nationalarchives.gov.uk, edpb.europa.eu and kpmg.com all failed DNS resolution, and WebFetch returned nothing throughout. Every primary text in this chapter is therefore cited from search-result extracts, several of which quote the primary verbatim, and each such citation carries a note saying the text itself was not consulted. Specifically unsupported and either softened or dropped: the normative wording of ISO 15489-1:2016 §5.2.2.1–5.2.2.4 (clause numbering confirmed from the Australian adoption's contents listing only); the text of 34 CFR §99.32, which I wanted for the disclosure-log requirement and recorded as an explicit absence in 1.5; the ITGC share of 2025 material weaknesses, where I have the ranking but not the percentage; whether failure to review audit logs was a standalone violation in each 2025 OCR matter; and the content of EDPB Guidelines 02/2025 §5.2, which I name but do not summarise. I searched for an independent, non-vendor measurement of bitemporal implementation in a regulated setting and found none; the only named production claims are the vendor's own, which is why that case is graded D rather than dropped.

**Thin evidence.** Two places. Birmingham is reported through trade press summarising auditor statements, not from the audit documents, and one of its claims (disclaimer opinions for three future years) rests on a single undated page; that is a gap in my access, not in the public record, since the council's audit committee papers exist. The Horry-Georgetown case rests on one trade-press article and one local broadcast report of a state review I did not read; the review may not be public, which would make it a genuine record gap. More broadly, I found no case at all in which an organisation's bitemporal design was tested in an adjudicated dispute and the design held — the literature records failures, not successes, and section 1.3 is weaker for it.

**On the unit itself.** The unit title is sound and the content is teachable, but the syllabus line for unit 1 ("systems of record against systems of engagement; the legal and operational meaning of authority") understates what the unit has to carry. As written it reads as a definitional opener; in practice it has to supply the probe method that units 2 to 11 all presuppose, because none of the later units has a slot for it. I would move the four probes into the unit's indicative content explicitly. One further concern: the specification's evidence note claims transaction integrity, double-entry, audit trails, role-based access and master data are "Grade A as settled engineering and accounting doctrine". That is defensible for the doctrine and not defensible for claims about what organisations actually do with it, and the distinction is not drawn in the specification. It should be, or every volume in this strand will inflate.
