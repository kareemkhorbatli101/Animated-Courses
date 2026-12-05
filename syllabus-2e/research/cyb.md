# Research brief — English for Cybersecurity (2nd edition)

**Series:** 6 books — A2.1, A2.2, B1.1, B1.2, B2.1, B2.2 — 10 units each.
**Learners:** SOC analysts, IT security staff, and people moving into security
roles from helpdesk, network or audit work; mostly Arabic L1.

> **Scope and safety rule — binding on every unit.** This is a **defensive,
> blue-team and communication** course. It teaches detection, triage, reporting,
> defence, compliance, and explaining risk to other people. It does **not**
> gather, teach, model or recommend offensive tradecraft, intrusion technique,
> malware construction, evasion, exploit development or any step-by-step attack
> procedure. Attacker frameworks appear only as **shared reporting vocabulary**
> (e.g. MITRE ATT&CK tactic names used to label what was observed) and as
> **detection and data-source** material. Where a unit touches a live hostile
> topic — ransomware, phishing, prompt injection, supply chain — the learner's
> role is always analyst, defender, writer, briefer or decision-maker, never
> operator. Every text and task in the syllabus must pass that test. Say so in
> the book's front matter too: it is a selling point to employers, and it keeps
> the course usable in regulated and government training budgets.

**Headline finding:** there is **no ESP course for cybersecurity**. The IT-English
shelf gives at most **two units out of twenty-five** (Oxford, written c.2006) or
**about one unit out of forty** (Cambridge, 2007). Those units predate cloud, the
SOC as a function, MITRE ATT&CK (2013), the NIST CSF (2014), ransomware-as-a-
service, GDPR, NIS2, and everything AI. This is the clearest greenfield in the
sixteen-series programme.

---

## 1. Benchmark courses

**1. OUP — *Oxford English for Information Technology*** (Glendinning & McEwan).
2nd ed. Student's Book, 2006, ISBN 9780194574921. **25 topic-based units**, with
Teacher's Book and audio. Verified sequence around security: **Unit 17 Computing
Support → Unit 18 Data Security 1 → Unit 19 Data Security 2 → Software
Engineering**, plus an ex-hacker interview in the same stretch; Unit 19 opens on
"how could computer disasters be prevented?" with a problem-solving task on
**eye scanning**. **Strong:** real reading-skills pedagogy, good task-to-text
fit. **Thin:** two units of twenty-five; biometrics as novelty; the ex-hacker
framing is precisely what a blue-team course must avoid; nothing on incident
reporting, risk or compliance. (Also *Basic English for Computing*, lower level.)

**2. CUP — *Professional English in Use: ICT*** (Remacha Esteras & Marco Fabré,
2007, ISBN 9780521685436). **40 two-page units**, B1–C1, vocabulary builder.
Verified: Unit 20 **Networks** (LANs, topology, WANs), Unit 21 Faces of the
Internet; **Units 33–36 word formation and collocation**, **Units 37–40 typical
ICT language functions**; the publisher notes learners may focus on units "like
Internet security and online banking". **Strong:** the word-formation and
functions units are useful and rarely imitated. **Thin:** security is about one
unit in forty, from 2007.

**3. CUP — *Infotech: English for Computer Users*, 4th ed.** (Esteras), B1, a
course rather than a reference. Verified fragments: Unit 29 Video games, Unit 30
New technologies, plus glossary and **acronyms list**. The **Teacher's Book went
out of print December 2020**. General, student-facing, dated.

**4. Express — *Career Paths: Information Technology*** (Student's Book, 2nd ed.).
Career Paths format is 15 units × 3 one-page lessons with a glossary. Verified
fragments from an unofficial scan: Unit 5 Peripherals, Unit 8
Communications/Email, Unit 11 Banking, Unit 14 Videoconferencing; blurb topics
begin "computer components, accessories…". **No security pathway identifiable
and no Career Paths cybersecurity title found.** *Software Engineering* and
*Computer Engineering* exist; **their unit lists are unverified**. **Strong:**
cheap, picture-led, wide VET reach. **Thin:** one-page lessons are word lists
plus a model dialogue; nothing resembling an incident report.

**5. Pearson Longman — *Vocational English: English for Information Technology*
Levels 1–2.** Part of the same series as English for Nursing / Banking & Finance
/ Oil & Gas / Construction, "written by industry practitioners". **Pearson's own
catalogue states the Vocational English series is no longer distributed**,
directing teachers to *Step Up*. The vocational ESP shelf is contracting.

**6–7. Garnet and Delta.** Garnet's ESAP series is the right model for a B2
reading/seminar strand, but **no Garnet computing/ICT/security title could be
verified** here, and **no Delta title was found**. Absence of evidence, not
evidence of absence; check before citing.

**8. The real curriculum learners already sit:** CompTIA, ISC2 and SANS/GIAC
objectives, vendor documentation, NIST and ISO text — all English-medium, all at
professional-native reading speed, none offering language support.

**Market position to claim:** the first six-level ESP course in cybersecurity;
benchmarkable against Oxford and Cambridge on reading pedagogy, and against
nothing at all on content, because no competitor teaches the genres.

## 2. Tests, certifications and gate-keeping standards

No English test is specific to security. **The certification exams are the de
facto English test**, and their English load is the syllabus's reading target.

- **CompTIA Security+ SY0-701.** Five domains with published weights: General
  Security Concepts **12%**, Threats, Vulnerabilities & Mitigations **22%**,
  Security Architecture **18%**, Security Operations **28%**, Governance, Risk &
  Compliance **20%**. Max **90 questions in 90 minutes**, multiple-choice plus
  **performance-based questions (PBQs)**; pass **750** on a 100–900 scale.
  Launched 7 Nov 2023; English retirement reported as 11 June 2027, with
  **SY0-801** reported due around 17 Nov 2026 (General Security Concepts rising
  to 16%) — *version dates unverified; check CompTIA*. **English load:** 40–80-word
  scenario stems; heavy nominal compounds ("least-privilege service account
  credential rotation"); distractors separated by a single qualifier; PBQs that
  require reading a config or log excerpt and labelling it.
- **CompTIA CySA+ (CS0-003)** — analytics, incident response and **reporting and
  communication** weighted; very PBQ-heavy. *Domain weights unverified this session.*
- **ISC2 SSCP** and **CISSP** (adaptive, eight domains; management-level stems
  with embedded negation — "which is the BEST **first** step"). *Format
  unverified.* **GIAC (GSEC, GCIH, GCIA, GCFA)** — long scenarios, open-book, so
  building and using an index is itself an English skill worth a unit.
- **IELTS/TOEFL** for study abroad; **Linguaskill/TOEIC** for employer screens.
- **Employer gates that are pure language:** "walk me through an incident you
  handled"; a written sample ticket or report; an on-call test of "explain this
  alert to a non-technical manager".

## 3. Professional competency frameworks

*(The frameworks below are not optional background: in this field their wording
is the working language of the job.)*

- **NIST Cybersecurity Framework 2.0** (published 26 Feb 2024). **Six** concurrent
  Functions: **GOVERN, IDENTIFY, PROTECT, DETECT, RESPOND, RECOVER**. Govern is
  the new one — establishing and monitoring the risk-management strategy,
  expectations and policy — and much of the old Identify moved into it. New
  categories include **ID.IM (Improvement)**, **PR.PS (Platform Security)** and
  **PR.IR (Technology Infrastructure Resilience)**. Also: **Organizational
  Profiles** (Current vs Target) and Tiers; SP 1299 is the resource guide.
  **Teach the citation syntax** (Function.Category-NN, e.g. GV.OC-01): quoting a
  subcategory ID correctly is a professional literacy skill.
- **NIST SP 800-61 Revision 3** (final, **April 2025**), *Incident Response
  Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0
  Community Profile*. Supersedes SP 800-61r2. It uses a **new incident-response
  life-cycle model**, and states that preparation activities in Govern, Identify
  and Protect are **not** part of the IR life cycle but broader risk-management
  activities that support it. **Consequence for the book:** the familiar
  four-phase vocabulary (Preparation / Detection & Analysis / Containment,
  Eradication & Recovery / Post-Incident Activity) is now **legacy**. Teach it as
  legacy, name the new model, and keep the figure in the dated appendix.
- **MITRE ATT&CK.** Enterprise **v18 (28 October 2025): 14 tactics, 216
  techniques, 475 sub-techniques**, with updated Detections, Mobile and ICS. A
  later release reportedly moves Enterprise to **15 tactics / 227 techniques /
  479 sub-techniques**, splitting Defense Evasion into **Stealth** and **Defense
  Impairment**, with some old sub-technique IDs redirecting (*secondary source;
  verify*). ID convention — TAxxxx for a tactic, Txxxx for a technique,
  Txxxx.0nn for a sub-technique — *not verified in a primary source this
  session*. **Defensive use only:** tactic names as a shared label for what was
  observed, and the detection/data-source side.
- **CIS Controls v8.1.** CIS published v8.1 mappings to **ISO/IEC 27001:2022** and
  **PCI DSS v4.0** on **18 July 2024**, and to NIST CSF 2.0, SP 800-53 Rev 5,
  SOC 2 and COBIT 2019. Language to teach: Control, Safeguard, **Implementation
  Group (IG1–IG3)**, and the verb-first phrasing of a safeguard.
- **ISO/IEC 27001:2022** — the audit register: Statement of Applicability, risk
  treatment plan, **nonconformity (major/minor)**, finding, observation,
  corrective action, internal audit, management review. *The commonly cited "93
  Annex A controls in four themes" could not be verified here.*
- **Breach-notification clocks — a language point with a deadline.**
  **NIS2:** **early warning within 24 hours**, **notification within 72 hours**,
  **final report within one month**; where the incident is still open at one
  month, a **progress report** instead (Luxembourg's ILR and Belgium's guidance
  both say so), with national variation.
  **GDPR Art. 33:** **72 hours** from the controller **becoming aware**, and a
  late notification must state the **reasons for the delay**.
  **DORA** (finance, from Jan 2025): secondary sources give an initial notice at
  ~4 hours after major classification (and normally within 24 hours of
  awareness), intermediate at 72 hours, final at one month — *figures conflict
  between sources; verify against the regulation.*
  **PCI DSS 4.x** with its future-dated requirements (**v4.0.1** believed current,
  *unverified*). **Also name but verify:** SEC Item 1.05 (four business days
  after a materiality determination), CIRCIA, Saudi NCA ECC, UAE IA standards,
  Egypt Law 175/2018. **None of these five was verified in this session.**

## 4. Communicative event inventory

| Event | Who with | Mode | Typical length | What goes wrong |
|---|---|---|---|---|
| SOC shift stand-up and handover | Incoming/outgoing analysts | spoken | 10–15 min | Open items described without state; "I think it's fine" instead of a verdict |
| Triage note in a ticket | Next analyst, auditor | written | 80–200 w | No verdict sentence; evidence missing; next step unowned |
| Escalation call to tier 2/3 or on-call | Senior analyst, engineer | spoken | 3–10 min | First sentence is background, not the ask; severity unstated |
| Phishing report triage and reply | Reporting staff member | written | 3–6 lines | No thanks, no headers requested, no outcome told |
| All-staff phishing warning | 500–50,000 staff | written | 150 w | Vague cues; fear without an action; teaches helplessness |
| Incident bridge / war room | Exec, IT, legal, comms | spoken | 30–180 min | Overlapping speech; facts and assumptions not separated |
| Hourly situation report | Command, execs | written | 100–200 w | Nothing has changed and nobody says so clearly |
| Containment decision meeting | Service owner, exec | spoken | 15–30 min | Business impact of the containment not stated; decision not recorded |
| Incident report | IR lead, audit, legal | written | 3–10 pp | Timeline gaps; mixed time zones; root cause asserted not shown |
| Post-incident review | Whole team | spoken | 60–90 min | Individual named; action items that are not actions |
| Tabletop exercise facilitation | Execs, legal, comms | spoken | 2–4 h | Injects read aloud without challenge; senior people disengage |
| Briefing a non-technical executive | CIO, CFO, CEO | spoken | 5–10 min | Acronyms; no "so what"; no ask |
| Board cyber-risk update | Board / audit committee | both | 10 min + 2 pp | A heat map where the board wants one number and a decision |
| Risk register entry and acceptance request | Risk owner | written | 150 w | Threat, vulnerability and asset conflated; residual rating unexplained |
| Vulnerability advisory triage and internal note | Platform owners | written | 200 w | Severity copied from CVSS with no local context or deadline |
| Patch exception request / pushback | Service owner, CAB | both | 1 p | No compensating control; no expiry date on the exception |
| Chasing an unpatched asset owner | Business owners | written | thread | Tone escalates before the escalation path is used |
| Supplier assurance call and questionnaire | Vendor security team | both | 45 min + form | "Partial" answered as "yes"; certificate scope not checked |
| Regulator / DPA notification | Supervisory authority | written | forms | Clock start misidentified; facts stated too firmly too early |
| Customer or data-subject breach letter | Customers | written | 1 p | Legal wants it vaguer, the regulator wants it clearer |
| Cyber-insurance notification and broker call | Insurer, broker | both | 30 min + form | Wording that prejudices the claim; last year's answers contradicted |
| ISO 27001 / internal audit interview | Auditor | spoken | 30–60 min | Over-claiming; "we always" when the evidence shows otherwise |
| Policy and standard writing | All staff, auditors | written | 2–8 pp | shall/must/should/may collapse; no exception or review clause |
| Runbook / playbook authoring | Night-shift colleague | written | 1–3 pp | Steps without an actor; no rollback; no escalation point |
| Detection rule rationale and tuning note | Detection engineers | written | 150 w | Blind spots and false-positive sources not stated |
| Threat-intel read and internal "so what" note | Team, management | written | 200 w | Report summarised instead of localised; confidence not graded |
| Purple-team / red-team debrief as defender | Testers | spoken | 60 min | Defensiveness; findings not converted into detections |
| Ransomware decision meeting | Exec, legal, insurer, counsel | spoken | 60–120 min | What may and may not be said is not understood; disclosure duties missed |
| "Are we affected?" email from an exec | CIO and up | written | 60 w | Hedged into uselessness, or over-committed within the hour |
| Cross-time-zone handover of an open incident | Follow-the-sun team | written | 200 w | Context lost; actions repeated |

## 5. Genre and text-type inventory

- **Triage note:** alert ID and source → what fired and why → enrichment (asset,
  user, geolocation, reputation) → **verdict** (true positive / false positive /
  benign true positive / inconclusive) → evidence → actions taken → next step
  with an owner. *The verdict sentence is a whole hedging lesson.*
- **Escalation (spoken):** the SBAR-style frame adapted — what, where, since when,
  blast radius, what I need from you and by when. Ask first, background second.
- **Incident report:** executive summary → timeline (single stated time zone,
  normally UTC) → detection → scope and impact → cause and contributing factors →
  containment / eradication / recovery → indicators → lessons → actions with
  owners and dates.
- **Post-incident review (blameless):** framing statement → timeline →
  **contributing factors** (preferred over a single root cause) → what went well →
  action items. The industry test: *"We should improve our deployment pipeline"*
  is not an action item; *"Sarah adds query performance checks to the staging
  deploy step by 19 March"* is.
- **Regulator notification:** what happened → when we became aware (the clock) →
  categories and approximate numbers affected → cross-border scope → measures
  taken and proposed → contact point; then the 72-hour update and the one-month
  final or progress report. Teach "at this stage we assess…" and the duty to
  state **reasons for delay**.
- **Customer breach letter:** what happened → what information → what we are
  doing → what you should do → where to get help. Plain English, no hedging.
- **Risk register entry:** threat → vulnerability → asset → inherent likelihood
  and impact → existing controls → **residual** rating → treat / tolerate /
  transfer / terminate → owner → review date.
- **Vulnerability advisory:** affected products and versions → CVE and CVSS vector
  → exploitation status → impact in local terms → workaround → fixed version →
  deadline.
- **Phishing warning to staff:** three concrete cues → the one action to take →
  the one thing not to do → who to contact. Short, repeatable, non-shaming.
- **Executive summary / board paper:** the ask → risk in money or time → options
  → recommendation → what you need from them.
- **Policy / standard:** purpose → scope → roles → requirements (*shall / must /
  should / may*) → exceptions → enforcement → review cycle.
- **Runbook / playbook:** preconditions → numbered imperative steps, one actor
  each → decision points → rollback → escalation path.
- **Supplier assurance response:** yes / no / **partial** + the evidence + any
  compensating control.
- **Threat-intel note:** assessment first, then a graded confidence expression
  ("almost certainly", "highly likely", "likely", "a realistic possibility",
  "unlikely") and source reliability — the probability-yardstick register.
- **Detection rationale (ADS-style):** goal → ATT&CK categorisation → strategy
  abstract → technical context → **blind spots** → false positives → validation →
  priority → response.
- **Spoken genres:** stand-up, escalation call, bridge/war room, tabletop,
  executive briefing, supplier assurance call, audit interview, awareness talk.

## 6. Lexis and phraseology

**Where the vocabulary is defined.** No published cybersecurity word list exists
— build one from CSF 2.0, SP 800-61r3, ATT&CK names, ISO/IEC 27001 and the
Security+ objectives. Available: the **NIST CSRC Glossary**; **ISO/IEC 27000**
vocabulary; the **ENISA** threat taxonomy; **CVE/CWE/CAPEC** (CWE names are a
ready-made lexical set); **CVSS v4.0** metric names; the **NCSC glossary**;
CompTIA/ISC2 acronym lists; and the **VERIS** schema (actor, action, asset,
attribute), itself a sentence frame for describing an incident. General layer:
**NGSL** (2,801 words, >90% coverage), **NAWL**, **AWL**.

**Seventeen highest-value lexical sets**
1. **CSF functions and their verbs:** govern, identify, protect, detect, respond, recover; establish, communicate, prioritise, monitor, maintain.
2. **Incident lifecycle:** event, alert, incident, breach, triage, escalate, declare, contain, eradicate, recover, stand down.
3. **Verdicts and hedging:** true positive, false positive, benign true positive, inconclusive, "assessed with high/moderate/low confidence", "consistent with", "cannot rule out".
4. **Severity and timing:** P1–P4, Sev1, SLA, MTTD, MTTR, dwell time, blast radius, scope, likelihood, impact.
5. **Identity and access:** *authentication vs authorisation*, MFA, phishing-resistant, passkey/FIDO2, SSO, federation, token, session, least privilege, standing privilege, just-in-time, conditional access.
6. **Cloud:** tenant, subscription, workload identity, IAM role, key vault, misconfiguration, *control plane vs data plane*, shared responsibility, posture management.
7. **Social engineering, defensively framed:** sender spoofing, display-name deception, lookalike domain, BEC, SPF/DKIM/DMARC, quarantine, external banner, report button, QR-code phishing, MFA prompt fatigue, help-desk impersonation.
8. **Malware behaviour as reported:** ransomware, infostealer, loader, wiper, double extortion, data exfiltration, leak site, dwell.
9. **Vulnerability management:** CVE, CVSS base/temporal/environmental, exploited-in-the-wild, exploit prediction, patch SLA, compensating control, exception, end-of-life, exposure.
10. **Detection engineering:** telemetry, log source, data source, coverage, tuning, threshold, suppression, enrichment, correlation, *signature vs behavioural*, detection-as-code.
11. **Controls and architecture:** segmentation, allow-list, EDR/XDR, SIEM, SOAR, WAF, proxy, DLP, PAM, immutable backup, 3-2-1-1-0.
12. **Governance and audit:** policy, standard, procedure, control objective, Statement of Applicability, *major vs minor nonconformity*, finding, observation, corrective action, management review, evidence.
13. **Risk language:** *inherent vs residual*, *appetite vs tolerance*, treat/tolerate/transfer/terminate, qualitative vs quantitative, annualised loss expectancy.
14. **Legal and regulatory:** controller, processor, personal data, data subject, supervisory authority, notification, materiality, attestation, chain of custody, legal hold, privilege.
15. **Supply chain:** third party, fourth party, SBOM, provenance, attestation, dependency, typosquatting, build pipeline, code signing.
16. **AI-era terms:** prompt injection, indirect prompt injection, jailbreak, hallucination, guardrails, human-in-the-loop, tool use, autonomy level, shadow AI.
17. **Operational idiom:** stand up, hand over, pick up, loop in, flag, chase, park, de-dupe, close out, swarm, bridge, page, on call, out of hours.

**Arabic-L1 trouble spots** (practitioner knowledge, not a cited contrastive
study — pilot it)
- /p/–/b/: **patch / batch** (the costliest pair in this field), port/board,
  payload, bypass, proxy, compromise; **phishing** mis-said as *fishing*.
  /v/ absent: vulnerability, vector, server, privilege, severity, device, verify,
  evidence, vendor.
- Clusters: *threats, scripts, exploits, assets, logs, sixth, strength*.
- Confusable pairs to drill: access/assess, affect/effect, breach/break/bridge,
  **incident/accident**, insurance/assurance, principal/principle, ensure/insure/
  assure, device/devise, advice/advise, compromise/comprise.
- Countability: **malware, ransomware, spyware, software, hardware are
  uncountable** — "\*a malware", "\*malwares" is the single commonest error; also
  \*informations, \*staffs, \*evidences, \*trainings, \*feedbacks.
- **Timeline tense discipline** (teach as a rule): past simple for events ("the
  account **was** compromised at 03:12"), present perfect for status to date
  ("we **have** contained"), present for current state ("the host **is**
  isolated"). "\*has been compromised at 03:12" is the classic error.
- Time and date: always state the zone ("03:12 UTC / 06:12 AST"); 24-hour clock;
  DD/MM vs MM/DD ambiguity is a genuine incident-report hazard; the Sunday-start
  working week versus a Monday-based international deadline.
- Hedging and assertion: Arabic-L1 writers tend to over-assert ("it is a virus")
  or over-apologise; teach the graded confidence register instead.
- Passive overuse hiding the actor in reports — and the opposite error, naming an
  individual in a blameless review.
- Regional business English that fails with regulators and vendors: "kindly do
  the needful", "revert back to me", "the same", over-deferential openings.
- Mistranslation: *اختراق* covers breach, intrusion and hack; *ثغرة* covers
  vulnerability, gap and loophole; *حادث* covers **incident and accident**;
  *تهديد / خطر / ثغرة* collapse **threat, risk and vulnerability** into one idea —
  this distinction is the heart of a risk register and must be taught explicitly;
  *رقابة / تحكم* pulls *control measure*, *to control*, *audit* and *monitoring*
  together.
- Acronym pronunciation: SIEM /siːm/, SOAR /sɔː/, SOC (letters, not /sɒk/), EDR,
  IOC, TTP, CVE, MFA, IAM — mis-saying these marks a speaker as an outsider on a
  bridge call.

## 7. Currency: what changed in the last 24 months

- **NIST CSF 2.0 (Feb 2024)** added **GOVERN**. Any material still teaching five
  functions is dated on its face.
- **NIST SP 800-61r3 (April 2025)** replaced the four-phase incident lifecycle
  and reframed incident response as part of CSF risk management. The old phase
  names are now legacy vocabulary.
- **MITRE ATT&CK v18 (Oct 2025)** — 14 tactics, 216 techniques, 475
  sub-techniques, with a detections overhaul; a 2026 release reportedly splits
  Defense Evasion into Stealth and Defense Impairment (15 tactics) and redirects
  some IDs. A printed matrix will date within a year: print the **tactic names**
  and teach learners to cite a version.
- **CIS Controls v8.1** mappings to ISO/IEC 27001:2022 and PCI DSS v4.0
  (18 July 2024) make cross-framework reading a real task.
- **NIS2** reporting clocks are in force with national variation; **GDPR**'s
  72-hour duty runs in parallel when personal data is involved; **DORA** applies
  to EU finance from January 2025.
- **AI in the SOC — real, documented mostly in vendor and practitioner sources.**
  Microsoft Security Copilot and comparable "AI SOC analyst" products are in
  production triage use. **Failure modes practitioners are warned about:**
  **analyst over-trust** (confident AI verdicts get rubber-stamped); **blind spots
  from filtered telemetry**; **explainability gaps**; **prompt injection into the
  triage workflow** — a crafted string in a log line attempting to steer a verdict
  to "benign" (described as *not yet a widespread documented pattern*); fluent,
  well-formatted but **wrong** verdicts; **incorrect causal reasoning**, such as
  linking two unrelated alerts because they share a username; **probabilistic
  hedging** instead of a true/false-positive call; **no access to analyst notes or
  prior investigation history** held outside the SIEM; and **no audit trail** of
  invocations. One source claims a February 2026 Cline CLI supply-chain attack
  exploited an AI triage workflow — **unverified; do not print.**
  **Recommended mitigations, which are themselves language tasks:** treat model
  inputs as untrusted; keep response actions human-gated; sample the cases the AI
  auto-closes; run shadow mode where the AI investigates but closes nothing.
- **Still to verify (search budget exhausted):** 2025–26 ransomware disclosure
  and payment regulation, named npm/package supply-chain compromises, cloud
  identity attack trends, the Verizon DBIR's AI-phishing findings, and Gulf/Egypt
  regulators (Saudi NCA ECC, UAE IA, Egypt Law 175/2018).
- **What will date the book fastest:** product names; CSF and ATT&CK version
  numbers; CVE examples; "five functions"; the Security+ version (SY0-701 →
  SY0-801); any breach statistic. **Mitigation:** build tasks around genres and
  verbs, and put every version number, clock and threshold into one dated
  appendix that can be reprinted without touching a unit.

## 8. Where existing materials fail

1. **Twenty years stale on security.** Oxford's two Data Security units (c.2006)
   treat eye scanning as futuristic and include an ex-hacker interview; Cambridge
   gives security roughly one unit of forty, in 2007. Neither mentions a SOC, an
   alert, a ticket, MFA, ransomware, cloud, or a regulator.
2. **Zero coverage of the genres that are the job.** Across every benchmark there
   is not one incident report, triage note, risk register entry, regulator
   notification, post-incident review, advisory, or executive briefing. These are
   roughly 80% of an analyst's English output.
3. **Vocabulary without register.** The ICT books teach *what a firewall is*; the
   job needs *how to say you are 70% confident it was not exfiltration*. Graded
   confidence language — the field's most distinctive register — appears nowhere.
4. **No governance or audit English at all.** Policy modality (shall/must/should/
   may), nonconformity language, and framework citation syntax are absent, yet
   they decide whether a learner survives an ISO audit interview.
5. **Hacker-mystique framing.** Where security does appear, it is framed around
   the attacker as a character. A blue-team course should frame every text around
   the defender, the writer and the decision-maker — better pedagogy and better
   procurement positioning.
6. **The listening is wrong.** Real SOC audio is a degraded conference bridge
   with Egyptian, Indian, Filipino, Romanian and American accents, overlapping
   speech, and very high acronym density. No coursebook audio resembles it. Record
   bridge-quality, multi-accent audio deliberately.
7. **Market contraction.** Pearson's Vocational English is withdrawn and
   *Infotech*'s Teacher's Book went out of print in 2020, so teachers improvise
   from certification material.
8. **No visual pedagogy for the field's own diagrams.** Nothing teaches a learner
   to read, let alone narrate, an ATT&CK heat map, an incident timeline, a CVSS
   vector, a log excerpt with highlighted fields, a network or identity diagram,
   a risk heat map, or an alerts→incidents funnel. With ~15 purpose-drawn figures
   per unit, make every figure a text to be read aloud.

## 9. Sixty unit-topic candidates

All framed defensively: the learner is analyst, defender, writer or briefer.

**A2.1**
1. The alert fired at 03:12 and your shift ends at 07:00 — times, dates and zones
2. "My computer is slow" — the five questions that make a ticket usable
3. Writing the first line of a ticket so nobody reopens it
4. Spelling a hostname, a username and an IP address over a bad line
5. A password-reset request that may not be from the person it claims to be
6. A laptop left in a taxi: the form, the deadline, and who to tell
7. Reading an alert dashboard: counts, colours, and what "high" means here
8. The out-of-office handover note before a two-day weekend
9. A colleague forwards a suspicious email: thanking them and asking for headers
10. Saying no, politely, to a manager who wants your admin password

**A2.2**
11. Two analysts, one incident: who picks it up and who writes it down
12. The same alert fifty times — describing duplicates and asking for a fix
13. Explaining multi-factor authentication to a manager who finds it annoying
14. A phishing email in Arabic and English: writing three cues for staff
15. The ticket that says "fixed" and nothing else
16. Asking a vendor for a status update on a case that has gone quiet
17. Reading a patch notice: affected versions, severity and the deadline
18. What you did while the server was down: a short chronology
19. Someone in the server room without a badge: writing what you saw
20. Chasing an asset owner for the fourth time, still politely

**B1.1**
21. Turning "looks bad" into a true positive with evidence attached
22. A false positive that has annoyed the finance team for a month
23. Escalating at 02:00: what belongs in the first sentence
24. The ransomware note is on one file share: the first thirty minutes on the bridge
25. Writing the hourly situation report when nothing has changed
26. Four hundred mailboxes hit: the all-staff warning that does not cause panic
27. Reading a CVE advisory and deciding whether it affects you
28. A patch that cannot be applied in time: requesting an exception
29. The change request rejected because the rollback plan was one line
30. A user who clicked, denied it, then told you three days later

**B1.2**
31. Writing the incident report when the timeline has a two-hour hole in it
32. A post-incident review that keeps naming the on-call engineer
33. Rewriting "improve monitoring" into an action with an owner and a date
34. The risk register entry that has sat at "high" for two years
35. An executive asks "are we affected?" and you do not yet know
36. Labelling what you saw with ATT&CK tactics so another team understands it
37. A supplier questionnaire where the honest answer is "partial"
38. The vendor's certificate covers a different scope from the service you bought
39. Explaining to a regulator's officer why the 72-hour clock started when it did
40. Facilitating a tabletop exercise in which the CFO stops participating

**B2.1**
41. The 24-hour early warning: writing facts you may have to correct later
42. A customer letter legal wants vaguer and the regulator wants clearer
43. The board wants one number for cyber risk; you have a heat map
44. An ISO 27001 interview about a control you know is not working
45. Defending a detection you built that missed the incident
46. "Probably" in a report that lawyers will read: grading your confidence
47. A cloud identity compromise where the logs you needed were never collected
48. The AI assistant auto-closed the alert that mattered: writing the review
49. Making the case for phishing-resistant authentication to a sales director
50. A ransomware decision meeting: what you can and cannot say about paying

**B2.2**
51. A compromise in a dependency nobody knew the product had
52. Two regulators, two clocks, one incident, and a press enquiry
53. Writing an AI-in-the-SOC governance standard your team will actually follow
54. A prompt-injection string in a log line steered an automated verdict: explaining it upward
55. The insurer's questionnaire implies last year's answers were wrong
56. A fourth-party breach: your supplier's supplier, and your customers' questions
57. Negotiating a security exception with a business that loses revenue either way
58. Running a blameless review in a culture where someone must be blamed
59. The annual report paragraph on cyber risk: material, immaterial, and who decides
60. Handing the detection backlog to a managed service in another time zone

## 10. Sources

All URLs seen **5 December 2026**. Research was by web search only: this
session's network allowlist blocked direct retrieval of expresspublishing.co.uk,
assets.cambridge.org, csrc.nist.gov, attack.mitre.org and cisecurity.org, and
the web-search budget was exhausted before the planned queries on ransomware
regulation, supply-chain incidents, cloud-identity trends and Gulf/Egypt
regulators.

**Verified from sources seen** (publisher and body pages, plus the scanned
contents copies named)
- OUP *English for IT*: 25 units; Computing Support / Data Security 1 & 2 sequence; ex-hacker interview; Unit 19 starter and eye-scanning task; 2nd ed. 2006 ISBN 9780194574921 — studfile.net/preview/7356997/ ; scribd.com/document/546589903/Contents ; hive.co.uk/Product/Eric-Glendinning/Oxford-English-for-Information-Technology-Students-Book/15193888
- CUP *PEIU ICT*: 40 two-page units; 2007; ISBN 9780521685436; B1–C1; Unit 20 Networks, Unit 21 Internet; Units 33–36 word formation; 37–40 functions; "Internet security and online banking" — cambridge.org/elt/ictinuse ; cambridge.es/en/catalogue/business-english/other-titles/professional-english-in-use/ict ; langcen.cam.ac.uk/resources/lange/data/en_913.html
- CUP *Infotech* 4th ed.: Units 29–30, glossary, acronyms list, Teacher's Book out of print Dec 2020 — cambridge.org/hr/cambridgeenglish/catalog/business-professional-and-vocational/infotech-4th-edition/infotech-4th-edition-teachers-book
- Express *Career Paths: IT* 2nd ed. blurb and partial units — scribd.com/document/725261064/it-ss-second-edition
- Pearson Vocational English titles and **"no longer distributing this course"** — pearson.com/nl/en_NL/english-language-teaching/business-english-courses/vocational-english-series.html ; pearson.com/english/catalogue/business-english/vocational-english.html
- NIST CSF 2.0: six functions, Govern, ID→GV migration, ID.IM/PR.PS/PR.IR, 26 Feb 2024, SP 1299 — nist.gov/cyberframework/faqs ; nist.gov/news-events/news/2024/02/nist-releases-version-20-landmark-cybersecurity-framework
- NIST SP 800-61r3: April 2025 final, CSF 2.0 Community Profile, supersedes r2, new lifecycle, preparation outside the lifecycle — csrc.nist.gov/pubs/sp/800/61/r3/final ; csrc.nist.gov/projects/incident-response
- ATT&CK v18 (28 Oct 2025) 14/216/475 and the later 15/227/479 figures — attack.mitre.org/resources/updates/updates-october-2025/ ; attack.mitre.org/resources/updates/ ; securityweek.com/mitre-unveils-attck-v18-with-updates-to-detections-mobile-ics/ ; deepstrike.io/blog/mitre-attack-framework
- CIS Controls v8.1 mappings to ISO 27001:2022 and PCI DSS v4.0, 18 July 2024, plus CSF 2.0 / 800-53r5 / SOC 2 / COBIT — cisecurity.org/insights/white-papers/cis-controls-v8-1-mapping-to-iso-iec-27001-2022 ; cisecurity.org/insights/white-papers/cis-controls-v8-1-mapping-to-pci-dss-v4-0
- NIS2 24h/72h/one month plus progress report; GDPR 72h and reasons for delay; DORA table — enisa.europa.eu/topics/cybersecurity-education/awareness-campaigns/network-and-information-systems-directive-2-nis2/files/enisa_nis2_infogr05_incident-reporting.pdf ; ilr.lu/en/?p=32569 ; cms.law/en/bel/legal-updates/belgian-nis-2-cybersecurity-authority-releases-guidelines-on-incident-reporting-obligations ; bastion.tech/learn/nis2/incident-reporting ; kennedyslaw.com/en/thought-leadership/article/2025/comparative-overview-of-reporting-requirements-under-eu-data-protection-and-cybersecurity-laws
- Security+ SY0-701 weights, 90 Q / 90 min, PBQs, pass 750, launch 7 Nov 2023, reported SY0-801 date — comptia.org/en/blog/comptia-security-601-vs-701-whats-the-difference/ ; destcert.com/resources/security-plus-exam-objectives/ ; open-exam-prep.com/exams/comptia-security-plus/introduction/domain-weighting-and-study-plan
- AI-in-the-SOC failure modes and mitigations — futureofsecops.com/blog/alert-triage ; secbyte.in/microsoft-copilot-for-security-real-soc-insights-2026/ ; protego.me/blog/microsoft-copilot-for-security-review-2026 ; thehackernews.com/2026/07/thinking-fast-and-slow-in-soc-case-for.html ; agency1987.com/ai-security-copilot-deployment-soc-guide/
- Blameless post-incident review structure and the action-item test — atlassian.com/incident-management/postmortem/templates ; support.atlassian.com/jira-service-management-cloud/docs/post-incident-review-best-practices/ ; incident.io/blog/sre-incident-postmortem-best-practices
- NGSL / NAWL figures — eapfoundation.com/vocab/wordlists/overview/

**Inferred or unverified — check before printing**
Express Career Paths IT/Software Engineering/Computer Engineering unit lists and
CEFR levels; any Garnet or Delta computing title; ATT&CK's TAxxxx/Txxxx ID
pattern; the 15-tactic ATT&CK release and the Defense Evasion split; CySA+
CS0-003 and CISSP formats; SY0-801's date and weights; ISO/IEC 27001:2022's "93
Annex A controls in four themes"; PCI DSS v4.0.1 currency; DORA's 4-hour clock;
SEC Item 1.05, CIRCIA, Saudi NCA ECC, UAE IA standards, Egypt Law 175/2018
(**not researched**); the February 2026 Cline CLI claim (**do not print**); the
Arabic-L1 error inventory in §6 (practitioner knowledge, pilot it); "80% of an
analyst's output" in §8 (an estimate from the event inventory, not a measured
figure).
