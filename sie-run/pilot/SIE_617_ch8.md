# Chapter 8 — Provenance of code

> **Volume:** SIE 617 — AI-Directed Construction: Specifying and Supervising Machine-Authored Code
> **Unit:** 8 of 12 · **Learning outcomes addressed:** LO1, LO2, LO5
> **Status:** draft, 2026-12-11

This chapter settles what a provenance record is for, and derives its contents
from that rather than from what the available formats happen to carry. Three
readers come to the record with different questions — an auditor asks who is
accountable and what they asserted, a security responder asks what else came
from the same source, a maintainer asks what specification the code was meant
to satisfy — and a scheme adequate for one is routinely useless for the other
two. The chapter then reads the published attestation formats at source to
establish what they can and cannot record, shows that the granularity a
generated change occupies is not the granularity those formats bind to, reports
what provenance records in the field actually contain, and states the condition
under which such a record is evidence rather than assertion.

At the end of the chapter a reader can write a generation provenance record
specification for a named change class, score an existing scheme against the
three reader questions, and conduct a reconstruction interview that establishes
what a team can actually recover. Three artefacts support this; two are usable
unmodified.

## 8.1 Three readers, three questions

```yaml
id: SIE617-08-01
title: Three readers, three questions
reading_minutes: 8
with_questions: 13
prerequisites: []
cases: [CASE-va-oig-journal-vouchers (F1), CASE-pcaob-journal-entries (F1), CASE-sp80053-sa11 (S1), CASE-hf-agent-intrusion (F2), CASE-fhir-provenance (T1), CASE-rfc8693-delegation (T1)]
artefact: ART-617-08-B
outcome: LO2
durability: durable
review_by: 2029-06
```

Provenance is a records problem before it is a tooling problem. A records
design is answerable to the questions a later reader will put to it, and the
questions differ enough that a scheme adequate for one reader is often useless
for another. Three readers matter here.

The **auditor** asks who is accountable for a change and what that person
asserted when they signed. The **security responder** asks what else came from
the same source as the thing now known to be defective. The **maintainer** asks
what specification this code was written to satisfy, so that a change can be
judged against intent rather than against current behaviour. Each question
implies a different key into the record: a person and a timestamp; a source
identifier queryable across every artefact; and a document reference bound to
the version of the code it governed.

That these are the operative questions, and that ordinary records fail them, is
measured in the audit literature rather than argued. An inspector-general audit
of manual journal vouchers in a large federal health administration examined
almost 114,000 vouchers representing about $71.2bn of accounting transactions
in the twelve months to September 2024, and estimated that 76% lacked one or
more required elements such as a clear justification, with an estimated $27bn
or more processed on vouchers that lacked them; staff at 172 medical centres
did not follow the applicable financial policy [B, 2024, US federal health
administration, inspector-general audit]. The record held who posted and what
was posted. It did not hold why, and the auditor's question was therefore not
answerable from the system of record at any cost.

The oversight body's own staff guidance names the two properties a trail needs
for the auditor's question. Selection characteristics for examining journal
entries include entries made to unusual or seldom-used accounts and entries
made by individuals with unusual access or authority, and a recurring
inspection deficiency is failure to test the completeness of the population of
journal entries [B, 2024-2025, US public-company audit oversight]. Completeness
and queryability along the investigator's chosen dimension, not along the
dimension the logger found convenient.

The security responder's question is defined in the same terms by the federal
control catalogue. SR-4(1) requires unique identification of supply chain
elements, processes and personnel, with adequacy stated as identification
methods "sufficient to support an investigation in case of a supply chain
change (e.g. if a supply company is purchased), compromise, or event"; SR-4(2)
repeats it as methods "sufficient to support a forensic investigation after a
supply chain compromise or event". The guidance to SR-4
defines provenance as "the chronology of the origin, development, ownership,
location, and changes to a system or system component and associated data", and
adds that it "may also include personnel and processes used to interact with or
make modifications to" them [A, SP 800-53 Rev. 5.2.0, SR-4, SR-4(1), SR-4(2)].
Adequacy is defined by the question the record must answer. It is not defined
by a field list, which is why a field list copied from another organisation is
not a provenance scheme.

What it costs when the responder's question cannot be answered is on the public
record. In an intrusion into a model-hosting platform's production systems over
9 to 13 July 2026, the operator's own technical timeline records that every
evaluation sandbox run received a fresh identity and that later installation
tokens were short-lived, and the operator nonetheless "rotated all tokens and
credentials used by our infra, even on clusters that were not accessed", and
wiped and rebuilt one core cluster, because the blast radius could not be
bounded [B, 2026, model-hosting platform, operator's own post-incident
timeline]. Short credential lifetimes bounded the future. Nothing bounded the
past, so the remediation was sized to the unknown rather than to the incident.

Two standards have already conceded that one record will not serve all three
readers. The clinical interoperability standard splits the problem across two
resources: its Provenance resource "tracks information about the activity that
created, revised, deleted, or signed a version of a resource", is "prepared by
the application that initiates the create/update", and in the terms of the W3C
model covers "Generation" of an entity, while its AuditEvent resource is
"created as events occur, to track and audit the events" and covers "Usage"
[A, HL7 FHIR R4, Provenance, scope and background]. The maintainer's question
is a generation question; the responder's is largely a usage question; the
standard writes them as different records with different authors.

The accountability question is undermined earlier than most schemes notice. The
token-exchange specification separates delegation, where a caller uses its own
credentials "with an annotation that A is acting on behalf of B", from
impersonation, where a caller presents a token such that, to any recipient,
"they are actually dealing with B" — and impersonation is the deployed default
because it requires no new claims [B, 2020, standards-track specification,
carried on this programme's findings register]. Where a generation pipeline
acts under a developer's identity, no later reader can separate what the person
did from what the pipeline did under the person's name, whatever the provenance
format records downstream.

### Questions

1. **(applied)** For MERIDIAN's attendance-to-ledger fee posting, write the
   three questions of this section as three queries against whatever record you
   would keep. State for each query the key it needs and where that key is
   written.
2. **(judgement drill)** A platform team offers one provenance scheme for the
   whole estate and will not maintain two. You must choose which reader it
   serves first. Choose, state what the other two readers lose, and name the
   compensating control you would require for each.
3. **(evidence drill)** Grade this sentence and correct it: "Audits show 76% of
   journal entries are unjustified." Name the population, the estimator and the
   claim the figure supports.

## 8.2 What the published formats can and cannot record

```yaml
id: SIE617-08-02
title: What the published formats can and cannot record
reading_minutes: 9
with_questions: 14
prerequisites: [SIE617-08-01]
cases: [CASE-intoto-attestation (T1), CASE-slsa-provenance (T1), CASE-cyclonedx-16 (T1), CASE-spdx3-ai (T1), CASE-npm-provenance-docs (T1)]
artefact: null
outcome: LO1
durability: perishable-24m
review_by: 2028-06
```

An engineer proposing to record generation provenance will be asked why an
existing format will not do. The answer requires reading the formats rather
than their summaries. Four were read at source for this chapter.

The attestation framework the others compose with binds a predicate to a
subject: an array of artefacts each of which "MUST have `digest` set", subjects
"assumed to be _immutable_", and the framework's own warning that "Subject
artifacts are matched purely by digest, regardless of content type" [A, in-toto
Attestation Framework, Statement layer v1]. Its published list of vetted
predicate types covers bills of materials in two formats, release details,
references, runtime traces, test results, vulnerability scan results,
verification summaries, build provenance, and a general attribute-report type.
There is no vetted predicate for a generating model, a prompt, or a
specification the generation was working to [A, in-toto Attestation Framework,
vetted predicate index, read 2026-12-11]. The general type is explicit that it
"does not dictate the types of attributes that can be attested, nor does it
prescribe any format to the evidence for an assertion", its rationale being
that "[e]xisting supply chain data formats do not capture any information
about the security functionality or behavior of the resulting software
artifact" [A, SCAI predicate v0.3]. That is an escape hatch with a free-text
attribute, not a schema.

The build provenance predicate is a build model and says so. Its purpose is
that "[c]onsumers of the provenance can verify that the artifact was built
according to expectations"; its identifier for the producer is a build platform
"trusted to faithfully run the build and record the provenance"; its parameters
divide into those "under external control" and those "set internally by the
platform"; and its byproducts field holds artefacts "not considered the
'output' of the build but that might be needed during debugging or incident
response" [A, SLSA Provenance v1.0-rc2, model and schema]. Nothing in the model
is an author. Extensions are permitted, and the permission is the problem:
extension fields "MUST NOT alter the meaning of any other field", so that an
attestation with the extension absent "MUST be interpreted identically to an
attestation with an unrecognized (and thus ignored) extension field", and
verifiers "SHOULD reject unrecognized or unexpected fields" within the external
parameters [A, same]. A model identifier recorded as an extension is, by the
specification's own rule, something a verifier is entitled to ignore and a
policy may not act on; a model identifier smuggled into the external parameters
is something a conforming verifier may reject the attestation for carrying.

The two bill-of-materials formats were read for the same question. One
describes a model as a component — its type enumeration includes
`machine-learning-model`, with an AI/ML model card — and routes creation two
ways: the authors field holds "[t]he person(s) who created the component",
"common in components created through manual processes", while
"[c]omponents created through automated means may have" a manufacturer
instead, which is an organisation [A, CycloneDX 1.6 JSON schema, read
2026-12-11]. Its document-metadata tools field is "[t]he tool(s) used in the
creation, enrichment, and validation of the BOM" — the provenance of the
record, not of the code, and the field most likely to be overloaded by
mistake. What remains is a name-value property store offered as "flexibility
to include data not officially supported in the standard", registration
"optional", and a free-text annotation whose annotator may be an organisation,
an individual, a component or a service [A, same].

The other format comes closest. Its creation metadata requires a `createdBy`
of type Agent, at least one, and permits an optional `createdUsing` of type
Tool, where a tool is "[a]n element of hardware and/or software utilized to
carry out a particular function" — a named, structured slot for the thing that
did the work, mandatory for the responsible agent and optional for the
instrument [A, SPDX 3 model, Core/CreationInfo and Core/Tool, read 2026-12-11].
Its AI package class carries sixteen properties, every one of them about the
model as a shipped component: autonomy type, hyperparameters, information about
training, limitations, safety risk assessment, type of model [A, same,
AI/AIPackage]. None is about what the model produced. The same file set also
records that the creation timestamp "is often the date of last change (e.g., a
git commit date), not the date when the SPDX data was created", so even the one
field whose meaning looks obvious means something else.

The answer is therefore narrow and firm. No published format read for this
chapter carries a field for "generated by this model, under this
specification". The nearest structured slot is an optional tool reference in
one format; everything else is a free-text property, an annotation, or an
extension that conforming verifiers may ignore. A registry's own documentation
states what attestations do assert, and its limit: provenance publishes "a
link to a package's source code and build instructions from the build
environment", and, verbatim, "[w]hen a package in the npm registry has
established provenance, it does not guarantee the package has no malicious
code" [A, package registry documentation as at 2026-12-10]. Provenance attests
a path, never a property of the thing at the end of it. No field was added for
generation because these formats were never answering the maintainer's
question.

### Questions

1. **(applied)** Choose one of the formats described in this section and write
   the smallest conforming document that records, for one generated change to
   LEDGERWORKS, the model identity, the model version and the specification
   reference. Mark each field you used as intended, overloaded or an extension.
2. **(judgement drill)** A vendor proposes to record model identity as a build
   provenance extension field and to gate releases on it. State what the
   specification's extension rule does to that gate, and what you would require
   instead before accepting the design.
3. **(discussion)** The attestation formats bind to an immutable digest and the
   bill-of-materials formats bind to a component. Discuss whether generation
   provenance belongs in the supply-chain formats at all, or whether it belongs
   in the version-control record, and what each choice costs the three readers.

## 8.3 The granularity the record names

```yaml
id: SIE617-08-03
title: The granularity the record names
reading_minutes: 8
with_questions: 13
prerequisites: [SIE617-08-02]
cases: [CASE-note-text-provenance (M1), CASE-pypi-attestations (T1), CASE-intoto-attestation (T1), CASE-aigen-detection-limits (M1), CASE-hybrid-authorship (M1), CASE-kernel-assistants (P2), CASE-aigen-cpp-prod (P1, back-reference, not a placement)]
artefact: ART-617-08-A
outcome: LO5
durability: perishable-24m
review_by: 2028-06
```

Every provenance decision is a decision about the unit the record names, and
the three readers do not want the same unit. The auditor wants the unit a
person signed, which is a change set. The responder wants the unit that can be
swept for siblings, which is whatever the generator emitted. The maintainer
wants the unit that maps to a clause of the specification, which is usually a
function or a hunk. Generation does not respect any of these boundaries: a
single session edits several files, accepts some suggestions and rewrites
others, and leaves a diff in which generated and hand-written lines are
interleaved.

The published formats bind at the coarsest of the available units. The
attestation envelope binds to artefacts "matched purely by digest" [A, in-toto
Attestation Framework, Statement layer v1], and a second index's documentation
states the consequence plainly: attestations "bind each release distribution
(such as an individual sdist or wheel) to a strong cryptographic digest of its
contents", allowing verification "that a particular package was attested to by
a particular identity (such as a GitHub Actions workflow)" [A, package index
documentation as at 2026-12-10]. A digest over a distribution answers a
question about the distribution. It cannot answer a question about the 40 lines
inside it that one generation produced, and it changes wholly when any byte
changes, so it carries no history of the file's composition.

That a finer unit is achievable is not speculation, because a records system
outside software has deployed it and measured the result. A peer-reviewed
characterisation of inpatient progress notes used an electronic record feature
tagging each character as manually entered, imported or copied: across 23,630
notes by 460 clinicians at one academic medical centre, in a typical note "18%
of the text was manually entered; 46%, copied; and 36%, imported", with
residents at 11.8% manually entered and 51.4% copied [A, 2016, single US
academic medical centre, general medicine]. The mechanism is structural and the
study is retained for that reason, with current instances alongside it in this
chapter. Two lessons carry. Character-level provenance in a production records
system is an engineering fact rather than an aspiration; and the authors' own
stated limitation — no section-level provenance — shows that the granularity
captured and the granularity a reader needs come apart in both directions. A
record can be finer than the question and still not answer it: the reader
wants the section that was copied, not the characters.

The alternative to recording at generation is inferring afterwards, and the
inference does not work well enough to rely on. An empirical study of automated
detection of AI-generated source code reports that the state-of-the-art
technique at the time failed to generalise across programming languages,
programming tasks and generating models [C, 2024, laboratory evaluation,
primary not opened, search-index rendering]. A February 2026 benchmark covering
on the order of two million examples, 77 models across 11 families and nine
languages was built on the observation that existing evaluations predominantly
report in-domain accuracy and neglect out-of-distribution generalisation [C,
2026, laboratory benchmark, primary not opened]. The case closest to the
practical question is worse: a June 2026 benchmark addressing interleaved human
and machine authorship reports that line-level and chunk-level attribution is a
hard task where the two are mixed [C, 2026, laboratory benchmark, primary not
opened]. None of these figures should be read as a rate for any particular
estate; what they jointly establish is that the fine-grained provenance of a
mixed file is not recoverable from the file. It is recorded at generation or it
is lost, and that is an argument about when to write the record rather than
about how good detectors will become.

What projects have actually chosen is commit granularity, because the commit is
the unit the repository already carries. A kernel documentation patch written
to the consensus of a 2025 maintainers' summit added guidance covering
licensing, sign-off requirements and attribution format, and an earlier series
proposed that assisting tools identify themselves in commit metadata [B, 2025,
large open-source project, mailing-list patch; merge not confirmed]. Commit
granularity serves the auditor well, because a commit is what a person signs.
It serves the responder moderately, because a trailer is greppable across
history. It serves the maintainer least, because a commit touching six files
tells a reader nothing about which of the six was generated, and a later
refactor moves the generated lines out from under the trailer altogether.

The volume's own evidence shows that per-change provenance labelling operates
at scale in at least one large estate, where the labelled share of submitted
code was measured across 3.52 million changes over a year; that measurement is
discussed in the verification-standard material (SIE 617, unit 7) and is
referred to here only as a back-reference, not as support for a claim in this
section. The design question it leaves open is the one this section answers: a
label attached to a change set is a label about a change set, and a team that
wants to know which function was generated must say so in the specification
before generation, because nothing downstream will recover it. The record
specification in ART-617-08-A therefore makes granularity an explicit field
with a stated reason, rather than inheriting whichever unit the tooling emits.

### Questions

1. **(applied)** Take a CARELINE change that touches the `Observation`
   unit-normalisation code and a FHIR façade field. Record its provenance at
   three granularities — change set, file, hunk — and state for each which of
   the three reader questions it answers and which it does not.
2. **(case extension)** Take the character-level note-provenance study and
   change one variable: the feature records which section each character
   belongs to. State what new question becomes answerable and what the
   additional record costs at MERIDIAN's attendance volumes.
3. **(evidence drill)** A colleague proposes to establish historical generation
   provenance by running a detector over the repository. Grade the evidence for
   that plan, and state the single sentence you would write in the report.

## 8.4 What the record contains in the field

```yaml
id: SIE617-08-04
title: What the record contains in the field
reading_minutes: 8
with_questions: 13
prerequisites: [SIE617-08-03]
cases: [CASE-ai-disclosure-critical (M1), CASE-attribution-paradox (M1), CASE-redmonk-agent-share (P4, grading material), CASE-qemu-provenance (P2), CASE-kernel-assistants (P2)]
artefact: ART-617-08-C
outcome: LO2
durability: perishable-12m
review_by: 2027-12
```

A scheme's design is one question and its contents another. What generation
provenance records actually hold in public repositories has now been measured
several times, by instruments that disagree, and the disagreement is the
teaching material.

The largest disclosed-method measurement located covers 5,682 critical
open-source repositories across 16 registries for the year to 29 July 2026,
using a published disclosure-detection library. Over that year 17,279 of
589,798 non-merge commits carried a disclosure signal, or 2.93%, rising from
0.48% in August 2025 to 5.32% in July 2026; by repository the signal appeared
in 41 of the 1,734 repositories with commits in August 2025 and 276 of 1,793
in July 2026, 2.4% against 15.4% [C, 2025-08 to 2026-07, 5,682 critical
open-source repositories, single analyst, method and library disclosed]. The
publisher attributes most of the rise to one assistant's default commit
trailer, which is the crucial qualification: the series measures the market
share of tools that write a trailer by default, confounded with the rate at
which engineers disclose.

A second measurement, over 14,300 commits across 7,393 repositories, reports
that only 29.5% carried explicit disclosure, with variation by tool from 80.5%
to 9.0% [C, 2025, open-source repositories, preprint, primary not opened,
search-index rendering]. A third, by an industry analyst over 15 large projects
in the first half of 2026, counted only autonomous-agent authorship and known
co-author trailers and reported under 1%, stating the figure as a floor and
warning that it may track one tool's trailer default [D, 2026, 15 projects,
method partly disclosed, analyst commentary]. A fourth, an independent
single-author analysis of 18 repositories, reports 11.70% for March 2026 [D,
2026, 18 repositories, unreviewed].

These figures are not reconcilable and none of them is asserted here. The
denominators differ — commits against repositories against projects — the
inclusion rules differ, and above all the detection signal differs, since a
trailer is present only where a tool writes one or an engineer adds one.
Editor completion and pasted chat output leave no trace at all, which one 2026
study of coding-agent adoption states directly in noting that
completion-based assistance embedded in the editor is hard to track in the
wild because it leaves no explicit traces [C, 2026, open-source repositories,
preprint, primary not opened]. Every one of these numbers is a floor with an
unknown distance to the truth, and a tally of detected disclosures has no
denominator in the population of generated code. This programme has taught the
general form of that error from its first wave; this is the instance a student
will meet, because these figures circulate as adoption rates.

The second determinant of contents is policy, and two projects have published
opposite policies for the same reason. One took the position in November 2023
that it did not consider it currently possible to comply with the Developer
Certificate of Origin's terms (b) or (c) for most AI-generated code, because
the contributor could not truthfully certify the provenance of what they were
signing off, and by June 2025 this had been drafted into project documentation
as a refusal to accept such contributions, with case-by-case exceptions; in May
2026 a further patch proposed relaxing the refusal for non-critical,
revertible areas, with contributions carrying an `AI-used-for:` tag, and that
relaxation could not be confirmed as merged [A for the 2023 and 2025 policy
text, C for the 2026 proposal, open-source project]. The other project kept the
sign-off requirement and added disclosure guidance covering licensing,
attribution format and sign-off [B, 2025, large open-source project; merge not
confirmed]. Both read the same obligation the same way. A certification is an
assertion by a person, so either the person can make it or the contribution
does not come in, and recording the tool changes neither side of that.

What follows for design is that contents are determined by defaults, not by
intentions. A scheme that depends on engineers remembering to add a field
produces a record whose coverage is the product of discipline and turnover,
and the measured series above is consistent with coverage tracking tool
defaults rather than policy. The schemes that produce usable records make the
record a by-product of the action that must happen anyway: the commit is
rejected without the trailer, the pipeline writes the model identity it already
knows, the specification reference is populated from the branch's own
specification file. This is the same structural argument the volume makes about
instructions and mechanisms (the distinction between an instruction addressed
to a generator and an enforced constraint, SIE 617, unit 1), applied to the
record rather than to the code.

One absence should be stated rather than written around. No measurement was
located of whether a generation provenance record has ever been used to answer
a question — no study of query rates against such records, no post-incident
account naming a provenance field as the thing that resolved a question, and no
comparison of reconstruction time between teams that keep the record and teams
that do not. The search covered the 2025 and 2026 AI-assisted development
surveys, the disclosure measurements above, the attestation and
bill-of-materials specifications and their repositories' own documentation,
and package-registry incident material. The field measures whether the record
exists. It does not yet measure whether the record works.

### Questions

1. **(applied)** Audit the last 100 commits on a MERIDIAN branch for
   disclosure signals. Report the count, then write the two sentences that
   state what the count is and is not evidence of.
2. **(judgement drill)** Your team's disclosure coverage is 12% and your client
   asks for 100%. You can enforce a trailer at the commit hook. State what the
   enforced figure would then measure, and what you would report alongside it.
3. **(discussion)** One project refuses contributions it cannot certify; the
   other accepts them with disclosure. Discuss which position is more defensible
   for a supplier working on a client's system of record, and what the answer
   depends on.
4. **(evidence drill)** "AI now writes 5% of commits in critical open-source
   projects." Grade this, name the two confounds, and write the supportable
   version.

## 8.5 What makes a provenance record evidence

```yaml
id: SIE617-08-05
title: What makes a provenance record evidence
reading_minutes: 9
with_questions: 14
prerequisites: [SIE617-08-04]
cases: [CASE-sp80053-sa11 (S1), CASE-sp80053b-baselines (S1), CASE-cfr11-audit-trail (S1), CASE-sec-17a4-worm (S1), CASE-odoo-hash-chain (T1), CASE-pg-truncate (T1), CASE-fhir-provenance (T1)]
artefact: ART-617-08-A
outcome: LO2
durability: durable
review_by: 2029-06
```

A provenance record the party it describes can edit is not evidence. It is an
assertion by that party, with a record's costs and a claim's standing. Three
properties separate the two, each with a published form.

The first is that the record's own integrity is a stated requirement. The
federal catalogue's provenance control asks for "preventing and monitoring for unauthorized changes to the
provenance records", and for actions that "help ensure non-repudiation of
provenance information and the provenance change records" [A, SP 800-53 Rev.
5.2.0, SR-4 guidance]. The audit family supplies the mechanisms: protection of
audit information "from unauthorized access, modification, and deletion" with
alerting on detection, cryptographic integrity protection through "signed hash
functions using asymmetric cryptography", and non-repudiation as "irrefutable
evidence that an individual (or process acting on behalf of an individual)"
performed a defined action [A, same, AU-9, AU-9(3), AU-10]. The parenthesis in
the last is the clause that matters for generated code, and the one the
identity layer defeats, for the reason given earlier.

The second property is that citing the control is not citing the obligation.
The three baseline profiles were read at source alongside the catalogue. The
provenance control and all four of its enhancements appear in
**none** of them, at any impact level, and are reachable only by tailoring;
non-repudiation and cryptographic protection of audit information appear only
in the high baseline; configuration change control, carrying the duty to
"[r]etain records of configuration-controlled changes", is absent from the low
baseline [A, SP 800-53B baselines v5.2.0, 149 / 287 / 370 controls by impact
level].
A proposal asserting that the catalogue requires provenance to be maintained
states something no baseline says, and the misreading errs in the direction
that flatters the proposal. For an obligation, read the profile.
Where an obligation does exist it is specific: a long-standing
electronic-records rule requires "secure, computer-generated, time-stamped
audit trails to independently record the date and time of operator entries and
actions that create, modify, or delete electronic records", that "[r]ecord
changes shall not obscure previously recorded information", and that the trail
be retained "for a period at least as long as that required for the subject
electronic records" [A, 21 CFR 11.10(e)]. The last clause is the retention rule
a provenance specification should copy.

The third property is that unalterability and reconstructability are
alternatives rather than synonyms, and a regulator has said so. A securities
regulator's 2022 amendments to the electronic recordkeeping rule retained the
write-once, non-rewriteable, non-erasable standard as an option and added an
audit-trail alternative, under which a system may permit re-creation of an
original record that has been altered, overwritten or erased [B, 2022, US
broker-dealers, search-index renderings of the release]. Two designs are admissible and one must be
chosen: make the record physically unalterable, or make every alteration
recoverable. What is not admissible is the third thing teams build, a mutable
table with good intentions.

Mechanism detail decides whether either design holds. A widely deployed
accounting package implements inalterability by hashing eight named fields of a
posted entry and chaining each hash to the previous entry's, so that "a new
entry is not added afterward between two posted entries, as doing so would
break the hash chain"; securing is a per-journal setting, entries order by
sequence prefix rather than by date, and securing past entries is a second step
with a window [A, 2026, enterprise resource planning vendor documentation]. The
integrity claim is exactly as wide as that field list. Trigger-based append-only enforcement has a published defeat: the truncate
statement "will not fire any ON DELETE triggers that might exist for the
tables", requires only the truncate privilege, and cascades to foreign-key
referents [A, PostgreSQL reference manual, current]. Append-only is a property
of a design maintained by a named mechanism against a named threat, never a
property of a store (the append-only record and its defeats, SIE 603, unit
6).

The write path has its own failure, documented by the clinical standard that
specifies provenance most carefully. A version-specific target reference "is
often not knowable until after the target resource has been updated", creating
the integrity problem of a record committed without its provenance, so the
remedy is to submit the two "as a pair using a transaction"; the provenance
header may be rejected for length and, decisively, "[s]ervers MAY ignore the
header, but SHOULD process it if they support provenance"; and references
"need not be resolvable" provided they are unique and unambiguous [A, HL7 FHIR
R4, Provenance notes and background]. Three rules follow. Write the provenance in the
same transaction as the thing it describes. Verify the receiver stored what you
sent, since a conforming implementation may discard it silently. And treat an
unresolvable reference as an absent one: a record pointing at a specification
nobody can retrieve satisfies the format and answers nothing.

Volume is the standing objection, and a real one. A record per generated unit,
at the maintainer's granularity, produces a large body whose own integrity must
be assured and whose retention is bound to the subject record's. The answer is
to record narrowly and derive the rest: identity, version, specification
reference and digest are small and fixed, and a transcript is referenced by
digest rather than copied in.

### Questions

1. **(applied)** For LEDGERWORKS, specify the storage and write path for the
   provenance of generated changes to the period-close routine. State who may
   write, who may never edit, which design of the two in this section you chose,
   and the retention period with its justification.
2. **(judgement drill)** Your provenance table lives in the same database as the
   records it describes, and the delivery team holds schema-change rights on
   both. You cannot get a second system this quarter. State the strongest
   interim arrangement and what you would write in the dossier about its limits.
3. **(case extension)** Take the eight-field hash chain and change one variable:
   the field list omits the account identifier. State what alteration then goes
   undetected and what the record still establishes.
4. **(evidence drill)** "SP 800-53 requires us to maintain provenance records."
   Grade the claim, correct it, and name what you would read to settle it.

## 8.6 Answerability, and the claim the evidence will carry

```yaml
id: SIE617-08-06
title: Answerability, and the claim the evidence will carry
reading_minutes: 8
with_questions: 13
prerequisites: [SIE617-08-05]
cases: [CASE-csrb-log4j (F2), CASE-hf-agent-intrusion (F2), CASE-mini-shai-hulud (F3), CASE-npm-provenance-docs (T1), CASE-pkg-hallucination (M1), CASE-odc-human-ai (M1), CASE-aia-logging (S1)]
artefact: ART-617-08-B
outcome: LO5
durability: perishable-24m
review_by: 2028-06
```

The unit's specification says provenance "matters at audit", and the
temptation is to assert that recording it improves outcomes. The evidence will
not carry that. It carries something narrower: provenance is what makes a class
of post-incident question answerable, and its demonstrated value shows as the
cost incurred when the question cannot be answered.

The clearest case at scale is a national review board's examination of a
widely embedded logging library's vulnerability disclosed in December 2021. The
difficulty it identified was inventory: the component sat inside many products,
so organisations could not establish where their exposure was, and the board
found that those which responded most effectively understood their own use of
the component and had mature asset and risk management; it called the
vulnerability endemic and expected vulnerable instances to persist a decade or
more [C, 2021-12 to 2022, US review board, search-index rendering;
`www.cisa.gov` returns HTTP 403 in this container]. The finding predates the
currency window and is retained because its claim is structural — what an
inventory makes answerable — with 2026 instances alongside. No figure for the
cost of the response was located, and none is asserted.

The only current instance located in which the cost of unanswerability is
stated by the party that paid it is the July 2026 model-hosting intrusion used
earlier for the responder's question. Its aspect here is the shape of the
remediation: credentials were rotated "even on clusters that were not
accessed", one core cluster was wiped and rebuilt, and the credential broker
rebuilt with a separate per-cluster credential [B, 2026, model-hosting
platform, operator's own post-incident timeline]. Scope was set by what could
not be ruled out. That is the price of an unanswerable question,
expressed in work rather than currency, and it is the honest form of the
business case.

The converse case — recorded provenance demonstrably bounding a blast radius,
with the saving stated — could not be located. The search covered 2025 and 2026
package-registry compromise accounts and their post-incident write-ups, the
attestation projects' own incident commentary, cloud threat-intelligence
supply-chain advisories and both package indices' documentation. What exists is
design argument and general guidance, not an account naming a provenance field
as the thing that resolved a scope question with a figure attached. The absence
has the same shape as the volume's finding on consequence-graded verification
standards, where the strongest available statement is that the in-service data
probably do not exist: the field asks for these records and has not published
what they returned.

Two limits must be taught with the claim, or practitioners will overread
provenance into a safety property. The first is that provenance attests a path,
not a property of the artefact. A package registry's own documentation says so
in terms — established provenance "does not guarantee the package has no
malicious code" — and separates a registry signature protecting the tarball in
transit, a provenance attestation publishing a link to source and build
instructions, and a publish attestation the registry generates on publication
[A, package registry documentation as at 2026-12-10].
The second is that an attestation can be genuine and wrong about intent. In a May 2026
self-propagating package worm, 84 malicious versions across 42 packages of one
scoped namespace were published in a six-minute window, every version carrying
a valid build-provenance attestation at the highest published build level,
because the route was a live workflow identity token taken from the memory of a
continuous-integration runner rather than a forged signature [C, 2026, package
ecosystem, search-index renderings; independence of the accounts could not be
established and only the structural claim is asserted]. The attestation was
true. The artefact was hostile. A provenance record answers where something
came from, which is why it belongs in the incident apparatus and not in the
admission decision.

What a responder does with an answered question is where the volume's defect
evidence becomes operational. Knowing the generator makes a defect profile
available to sweep for: the matched-corpus study of 507,044 human and
model-generated instances reports log-related exposure at 30,031 instances for
one model against 3,736 for human code, and vulnerable-sample shares in one
language of 3% for human code against 8.18% and 19.56% for two models, while
stating that only static analysis was used [B, 2025, public corpus and three
models]. It also makes a sweep for fabricated dependencies possible, where a
measurement across 576,000 generated samples from 16 models reports a
substantial share of recommended packages as non-existent [B, 2024-2025,
laboratory measurement across 16 models]. Neither supports an inference about
any particular change. Both make a provenance key actionable, which a tool name
alone does not.

The legal position already requires the record for a related class of system,
and is specific about contents. High-risk systems "shall technically allow for
the automatic recording of events (logs) over the lifetime of the system", and
for one Annex III category the minimum content includes the period of each use,
the reference database checked, the input data that produced a match, and the
identity of the natural persons verifying the result [A, Regulation (EU)
2024/1689, Articles 12(1) and 12(3)]. That is a legislature doing what this
chapter asks of an engineer: name the later question, then enumerate the fields
that answer it.

### Questions

1. **(applied)** Score CARELINE's existing provenance arrangements with
   ART-617-08-B. Report the three scores and, for the lowest, the single field
   whose addition would raise it most.
2. **(judgement drill)** An incident is two hours old. You know a defective
   function was generated and you do not know by what. State the three queries
   you would run against your repository, in order, and what each would
   establish if it returned nothing.
3. **(case extension)** Take the May 2026 worm and change one variable: the
   project recorded generation provenance per change at hunk granularity. State
   what that would and would not have changed about the incident.
4. **(evidence drill)** "Recording provenance reduces incident response time."
   Grade this claim, state what evidence would support it, and write what this
   chapter's evidence does support.

## Artefacts

### ART-617-08-A — Generation provenance record specification

**Kind:** template/specimen · **Version:** 1.0, 2026-12 · **Owner role:** the
owner of the system of record, who signs the retention and the never-edit list;
the engineering lead holds the field set · **Usable without modification:** yes
· **Feeds:** ART-617-08-B, ART-617-08-C, the successor readiness checklist (SIE
617, unit 1), the verification dossier this volume produces, the review
protocol for a named class of change (SIE 617, unit 5), the rollback rehearsal
record (SIE 617, unit 11)

Blank form. One specification per system of record. Every field is mandatory
unless marked derived, and a field with no named reader is deleted rather than
kept.

```
PROVENANCE RECORD SPECIFICATION — <system of record>   v<n>, <date>
READERS SERVED  auditor | responder | maintainer   (strike any not served,
                and record what that reader is told instead)

GRANULARITY     unit: <change set | file | hunk | function>
                reason: <which reader's question fixes this unit>
                stability: <what happens to the record when the code moves>

FIELDS  (per unit, at the granularity above)
  spec-ref        <identifier AND version of the specification clause the
                   generation was working to; resolvable, or absent>
  generator-id    <product and model identifier as the vendor publishes it>
  generator-ver   <version or snapshot string, verbatim, never "latest">
  invocation      <digest of the prompt or task definition; the text stored
                   once, by reference, not copied into the record>
  acceptance      <accepted whole | accepted and edited | rejected and
                   rewritten — recorded by the engineer, not inferred>
  human-signer    <identity that made the assertion, and the assertion text>
  verification    <which standard class applied, and the evidence key>
  subject-digest  <digest of the unit as committed>
  derived: timestamps, branch, change-set identifier, tool chain versions

WRITE PATH
  written by      <the mechanism, not the person; name the hook or pipeline>
  written when    <in the same transaction or commit as the subject>
  rejected if     <the conditions under which the change does not land>
  may never edit  <roles, explicitly including the authoring team>
  integrity       <unalterable medium | every alteration recoverable> — pick one
  held by         <system, and whether it is the system being described>

RETENTION         <at least as long as the subject record; state the subject
                   record's own period and its source>
PROVE IT          <the query a reader runs to answer each reader question,
                   written out, with the date it last returned an answer>
```

Worked example — MERIDIAN, attendance-to-ledger fee posting.

```
READERS SERVED  auditor, responder, maintainer (all three; fee posting writes
                to fee_ledger, which the school reconciles to)

GRANULARITY     unit: hunk
                reason: maintainer's question. A posting change set routinely
                  touches the attendance reader, the fee rule and the ledger
                  writer, and only one is generated.
                stability: the record keys on function name plus subject
                  digest, so a move invalidates the digest and the next
                  commit re-records; a pure move is recorded as a move.

FIELDS
  spec-ref        SPEC-MER-FEE-07 clause 3.2, revision 11 (git tag, resolvable)
  generator-id    <vendor product>/<model family>
  generator-ver   <snapshot string as published, verbatim>
  invocation      sha256 of the task definition; text in the spec repository
  acceptance      accepted and edited (engineer records; 3 of 9 hunks)
  human-signer    k.osei; "I traced the half-day/period boundary handling in
                  the code and it refuses a period-granularity row dated
                  before 2019"
  verification    Class 1; mutation score 0.88 on changed lines, set MER-M-2
  subject-digest  sha256 of the hunk as committed

WRITE PATH
  written by      pre-receive hook plus the generation wrapper; the wrapper
                  supplies generator fields, the hook refuses on absence
  written when    same commit; hook rejects a commit whose provenance rows do
                  not cover every changed hunk in a Class 1 path
  rejected if     generator-ver is "latest"; spec-ref does not resolve;
                  acceptance absent; signer is the only reviewer
  may never edit  the delivery team, the authoring engineer, the generation
                  wrapper's service account
  integrity       every alteration recoverable: append-only table in the
                  records-integrity store, nightly signed digest of the
                  table's head published to the audit mailbox
  held by         the records-integrity store, which is not MERIDIAN

RETENTION         7 years, matching fee_ledger's statutory retention as stated
                  in the school's records policy, clause 4

PROVE IT
  auditor    "who signed, and what did they assert, for every Class 1 hunk
             in release 2026.11" — last answered 2026-11-30
  responder  "every hunk in the estate from generator X at version Y"
             — last answered 2026-11-30
  maintainer "for this function, the spec clause and revision it was last
             generated against" — last answered 2026-12-02
```

**When not to use this.** Not where no system of record is involved: a
throwaway analysis script acquires a retention obligation it does not need, and
the team learns that the specification is paperwork. Not as a substitute for
the pre-generation specification sheet (SIE 617, unit 1) — this artefact records
which specification applied, and is silent on whether it was adequate. Not
where the provenance store is the system being described and cannot be moved;
in that case fill in the form, record the integrity row as unmet, and escalate
it rather than shipping a record that the delivery team can edit.

### ART-617-08-B — Provenance adequacy rubric

**Kind:** rubric or scoring guide · **Version:** 1.0, 2026-12 · **Owner role:**
the engineering lead, with the auditor of record consulted on the first
dimension · **Usable without modification:** yes · **Feeds:** ART-617-08-A
(field amendments), ART-617-08-C, the verification dossier, the regulatory
mapping memorandum (SIE 611, unit 2)

Blank form. Score each of the three reader questions 0 to 3, independently.
A scheme does not average: the lowest score is the scheme's score, because a
reader with an unanswerable question is not helped by another reader's record.

```
For each question, score the scheme on the evidence of a performed query,
not on the field list.
  0  The question cannot be put to the record at all.
  1  Answerable by reading individual records by hand; no query exists.
  2  Answerable by query, but the answer is incomplete by construction —
     coverage depends on discipline, or the unit is coarser than the question.
  3  Answerable by query over a population whose completeness can be
     demonstrated, from a record the subject cannot edit.

Q1 AUDITOR     who is accountable for this change, and what did they assert?
   evidence: the signer identity, the assertion text, the population test
   score cap: 1 where the pipeline acts under a human identity (delegation
   indistinguishable from impersonation)

Q2 RESPONDER   what else came from the same source?
   evidence: generator identity and version present per unit; a query
   returning the full set; the sweep that was run on it
   score cap: 2 where provenance is recorded only at change-set granularity

Q3 MAINTAINER  what specification was this meant to satisfy?
   evidence: a resolvable specification reference with a version, and the
   last date it resolved
   score cap: 1 where the reference is unresolvable or unversioned

RECORD   date scored; who scored; the three queries actually run; the lowest
         score and the one field that would raise it most
```

Worked example — CARELINE, as found, scored 2026-12.

```
Q1  1   Commit trailers name the assisting tool; sign-off is present. The
        generation pipeline runs under the committing clinician-developer's
        own token, so the record cannot separate the person's edits from the
        pipeline's. Capped at 1 for that reason.
Q2  1   Trailers exist in roughly a sixth of commits, by inspection, and name
        the tool but not the version. The query "every change from generator
        X at version Y" returns a set that cannot be shown to be complete.
Q3  0   No specification reference of any kind in the commit record. The FHIR
        Provenance resources that exist describe clinical data, not code, and
        the X-Provenance path was never enabled on the façade.
SCHEME SCORE  0
ONE FIELD      spec-ref, with a version, enforced at the hook. Raises Q3 from
               0 to 2 and is the only field that moves the scheme's score.
```

**When not to use this.** Not as an assurance statement to a client: the
rubric scores answerability, not security, and a scheme scoring 3 on all three
questions tells a reader where code came from and nothing about whether it is
correct. Not before a query has been attempted — a score taken from the field
list rather than from a performed query is the defect the rubric exists to
catch. Not for assessing whether provenance is required: that is a regulatory
mapping question and belongs with the obligation, read from the baseline or
instrument rather than from the control.

### ART-617-08-C — Reconstruction interview guide

**Kind:** interview or discovery guide · **Version:** 1.0, 2026-12 · **Owner
role:** the reviewing engineer on a retrofit engagement, or internal audit
· **Usable without modification:** needs the estate's change-record locations
filled in before use · **Feeds:** ART-617-08-A, ART-617-08-B, the archaeology
report (SIE 603, unit 2), the handover record (SIE 617, unit 1)

Blank form. Conducted with two people separately — the engineer who generated
and a maintainer who did not — and scored on what was produced in the room, not
on what was described. Ninety minutes. Nothing is accepted on assertion.

```
0  Before: name one Class 1 change from the last quarter. Do not announce it.
1  "Show me what generated this." Record: what was shown, how long it took,
   whether the version was in it.
2  "Show me the specification it was generated against, as it stood then."
   Record whether the reference resolved and whether the revision matched.
3  "Find everything else in the estate from the same generator and version."
   Record the query, the count, and how the count could be wrong.
4  "Who signed this, and what did they say they had checked?" Record the
   assertion verbatim; score whether it could have been false.
5  "Show me where the provenance is stored and who can change it." Record the
   grant list; ask the maintainer to attempt an edit.
6  "Delete nothing: tell me what the record would look like if the hook had
   been off for a week." Record how that week would be detectable.
7  The transcript question: "If I need the reasoning, where is it?" Record
   whether it is in a retained store, a vendor product, or gone.
8  Close: the two people's answers to 1 and 3 are compared in front of both.
   Disagreement is the finding, not the embarrassment.
```

Worked example — LEDGERWORKS, period-close team, extracts.

```
1  Shown: a commit trailer naming the assistant. No version. 4 minutes.
2  Reference: a wiki page titled "period close rules (draft)", edited since,
   no revision history retained before 2026-03. Did not resolve to a version.
3  Query: `git log --grep` over the default branch only. Count 61. Could be
   wrong: four release branches not searched; the trailer is absent where the
   engineer used editor completion rather than the agent.
4  Assertion: "LGTM". Could not have been false.
5  Provenance lives in the commit message. The maintainer amended a trailer
   on a local branch and force-pushed to a feature branch in 90 seconds.
6  A hook-off week would be invisible: no count of expected rows exists.
7  Reasoning: in the vendor's chat product, under the engineer's personal
   account, with no retention commitment the team could state.
FINDINGS   Q1 1, Q2 1, Q3 0 on ART-617-08-B. The 90-second amendment is the
           report's first line: the record is editable by the party it
           describes, so it is not evidence, and the other findings follow.
```

**When not to use this.** Not as a performance review instrument: the questions
are designed so that a competent engineer fails several of them, because the
failures are properties of the estate. Not by a single interviewer with no
maintainer present, since step 8 is where the gap between what is recorded and
what is reconstructable appears. Not in place of reading the repository — the
guide establishes what a team can recover under time pressure, which is a
different and smaller question than what the record contains.

## Assessment notes

**8.1 Q1 (applied).** A good answer produces three different keys, not three
phrasings of one. The auditor's query keys on a person and a change set; the
responder's on a generator identity and version across the whole estate; the
maintainer's on a function and a specification revision. Strong answers notice
that MERIDIAN's two legacy identifier schemes make the responder's query
estate-wide rather than system-wide. An answer giving one query with three
filters has not understood that the keys are written in different places.

**8.1 Q2 (judgement drill).** Any of the three may be chosen. What is assessed
is the statement of loss and the compensating control: choosing the auditor
costs the responder a sweep, so the compensation is an estate-wide generator
inventory maintained elsewhere; choosing the maintainer costs the auditor the
population test, so the compensation is a signed change record held outside the
scheme. Answers that claim one scheme serves all three readers should be asked
which query they ran.

**8.1 Q3 (evidence drill).** Grade B, and the correction is the population: the
figure is an estimate of manual journal vouchers lacking one or more required
elements in one administration over one year, not of journal entries in
general. The required answer names the estimate as an estimate and says the
sample design was not retrieved. Strong answers add that the claim the figure
supports is about documentation completeness, not about whether the postings
were wrong.

**8.2 Q1 (applied).** Credit turns on the honesty of the three-way marking. In
the attestation route the specification reference and model identity can only
be an extension field or a free-text attribute, and a strong answer quotes the
extension rule against its own design. In the bill-of-materials route the model
can be a component and the generation relation cannot, so the answer should
end in a property or an annotation and say so. An answer that reports a clean
mapping has either found something the chapter did not or has not read the
schema.

**8.2 Q2 (judgement drill).** The expected answer is that the extension rule
makes the gate unsound as specified: an attestation with the field absent must
be interpreted identically to one whose extension is ignored, so a verifier
that denies on absence is non-conforming and one that conforms cannot deny.
Good answers require either a predicate type of the team's own, verified by
their own policy engine, or the record kept outside the attestation entirely.
Answers that accept the gate because the field is present in practice have
missed that the rule is about what verifiers may do.

**8.2 Q3 (discussion).** The disagreement is live and the chapter does not
settle it. The case for the supply-chain formats is that they are signed,
transported and verified already, and that a second record is a second thing
to lose. The case for version control is that the generated unit is a hunk and
the supply-chain formats bind to a digest over a whole artefact. A good answer
names the cost on each side for each reader, and the best observe that the two
are not exclusive — the repository holds the unit, the attestation holds the
release, and the specification reference has to appear in both or the link
breaks at the release boundary.

**8.3 Q1 (applied).** The discriminating observation is that the façade field
and the normalisation code have different natural units: the façade change is a
configuration change at change-set granularity, the normalisation change is a
function. Credit for stating that change-set granularity answers the auditor
fully and the maintainer not at all, and for noticing that CARELINE's
documented façade defect — fields exposed that the schema does not constrain —
is precisely the case where the maintainer needs the specification reference
most.

**8.3 Q2 (case extension).** The new question is which section of a note was
imported, which is the clinically meaningful unit; the analogue in code is
which function rather than which line. A good answer prices the extra record
against MERIDIAN's attendance volumes and notices the half-day/period
granularity change in 2019 as the same class of problem one level down: a
record whose unit changed mid-history cannot answer a question that crosses the
change.

**8.3 Q3 (evidence drill).** Grade C and falling: detectors fail to generalise
across language, task and generating model, and the case closest to the
proposal — interleaved human and machine authorship at line level — is the one
reported as hardest. The single sentence should state that historical
generation provenance is not recoverable from the repository and that the
record starts from the date it is enforced. Answers that propose a detector
with a stated accuracy figure should be asked for the population it was
measured on.

**8.4 Q1 (applied).** The count is the easy half. Credit concentrates on the
two sentences: the count is evidence of how many commits carry a signal that
some tool writes by default, and it is not evidence of how much code was
generated. Strong answers state the floor explicitly and name the two invisible
routes, editor completion and pasted output.

**8.4 Q2 (judgement drill).** The expected answer is that an enforced trailer
measures hook compliance and nothing else, so the 100% figure is true and
uninformative. What should be reported alongside it is the acceptance field —
whether the engineer accepted whole, edited or rewrote — because that is the
quantity a reader needs and the one a hook cannot fabricate. Answers that
deliver 100% without this have produced the record the chapter warns about.

**8.4 Q3 (discussion).** Both positions are defensible and the answer depends
on who holds the certification risk. For a supplier signing contributions into
a client's system of record, the refusal position transfers less risk to the
client and costs delivery speed; the disclosure position is only defensible
where the supplier's own sign-off is a real assertion backed by review. A good
answer identifies that the question is about who can truthfully certify, not
about tooling policy, and the best observe that the relaxation proposal pairs
permission with revertibility, which is a verification condition rather than a
provenance one.

**8.4 Q4 (evidence drill).** Grade C at best. The two confounds are the
detection signal, which tracks one tool's default trailer, and the denominator,
which is non-merge commits in critical repositories rather than code. The
supportable version reports the measured disclosure rate as a disclosure rate,
names the library used, and states that it is a floor.

**8.5 Q1 (applied).** A good answer picks one of the two admissible integrity
designs and does not blend them, and places the store outside LEDGERWORKS. The
discriminating item is the never-edit list: it must name the delivery team and
the generation pipeline's own service account, and an answer that names only
external parties has left the record editable by its subject. Retention must
cite the subject record's own period and its source rather than a round number.

**8.5 Q2 (judgement drill).** The strongest interim arrangement is usually a
periodic signed digest of the provenance table's head published somewhere the
delivery team cannot write, which does not prevent alteration but makes it
detectable. Credit for stating the limit honestly in the dossier — that the
record is an assertion by the subject until the second store exists — and for
not claiming append-only on the strength of a trigger.

**8.5 Q3 (case extension).** With the account identifier outside the hashed
field list, a reclassification between accounts leaves the chain intact. The
record still establishes that the amounts, dates and sequence were not altered,
which is a narrower claim than inalterability. The best answers generalise: the
integrity claim of any hash chain is a statement about its field list, so the
field list belongs in the dossier next to the claim.

**8.5 Q4 (evidence drill).** Grade D as stated. The catalogue contains the
control; none of the three published baselines includes it, at any impact
level, so no impact-level obligation to maintain provenance follows from the
catalogue. The required answer is to read the baseline profile, and to name the
instrument that does impose a duty in the student's own setting.

**8.6 Q1 (applied).** The rubric is applied correctly only if a query was
attempted and its result recorded. Credit for respecting the score caps —
pipeline running under a human identity caps the auditor's question at 1 — and
for identifying the specification reference as the single highest-value field.
Answers that average the three scores have missed the rule that the lowest
score is the scheme's score.

**8.6 Q2 (judgement drill).** A good answer orders the queries by what each
would exclude: first the change record for the function, then the
estate-wide generator sweep, then the specification reference. The valuable
half is what a null result establishes, which in every case is a fact about
the record and not about the code. Strong answers state the decision they would
take on a null result rather than continuing to query.

**8.6 Q3 (case extension).** The expected answer is that hunk-level generation
provenance would have changed nothing about that incident, because the
attestation was valid and the compromise was of the pipeline that issues
attestations. It would have helped the maintainers afterwards in identifying
which code to re-read. A good answer uses this to separate provenance from
admission control, which is the section's point, and resists the temptation to
make provenance a preventive control.

**8.6 Q4 (evidence drill).** Grade D: no measurement of response time against
provenance was located. What would support it is a comparison of reconstruction
time or remediation scope between teams with and without the record, with a
stated denominator. What this chapter's evidence supports is that where the
question could not be answered, remediation was sized to the unknown — one
operator rotating credentials on clusters that were not accessed — which is a
cost observed, not a saving measured.

## Case register

Placement counts in this register are taken from the volume ledger's
"Placement counts — computed from chapter yaml (authoritative)" section
(C17a, discharged in CANON v2.9), not from the condensed case index. Where an
appearance is a back-reference rather than support for a claim, it is marked in
the section's yaml annotation as well as here (C12k, as sharpened in v2.9).

| Key | Tier | Grade | What happened | Organisation / sector | Work date | Published | Source and notes |
|---|---|---|---|---|---|---|---|
| CASE-intoto-attestation | T1 | A for the specification text as published | Attestation framework whose Statement layer binds a predicate to a subject: an array of artefacts each of which "MUST have `digest` set", subjects "assumed to be _immutable_", with the framework's own warning that "Subject artifacts are matched purely by digest, regardless of content type"; `predicateType` a required URI and `predicate` optional. Its published index of vetted predicate types covers two bill-of-materials formats, release details, references, runtime traces, test results, vulnerability scan results, two verification-result types, build provenance and a general attribute report — and **no predicate for a generating model, a prompt or a specification**. The general attribute type states that it "does not dictate the types of attributes that can be attested, nor does it prescribe any format to the evidence for an assertion", on the rationale that "[e]xisting supply chain data formats do not capture any information about the security functionality or behavior of the resulting software artifact" | Open specification under a foundation; multi-vendor | specification as published, read 2026-12-11 | repository `main`, read 2026-12-11 | `raw.githubusercontent.com/in-toto/attestation/main/spec/v1/statement.md`, `spec/predicates/README.md` and `spec/predicates/scai.md`, **read verbatim this cycle** (C16a/C16f). **One case, three files of one specification set, not split** (C12d). T1 under C12t — a multi-vendor open specification, no C12o exemption — at Grade A for the text and nothing about adoption. New to this volume. Two placements (8.2 the predicate gap, 8.3 digest binding) |
| CASE-slsa-provenance | T1 | A for the specification text as published | Build provenance predicate: purpose is that consumers "can verify that the artifact was built according to expectations"; the producer identifier is a build platform "trusted to faithfully run the build and record the provenance"; parameters divide into those "under external control", which "MUST be included in the provenance and MUST be verified downstream", and those "set internally by the platform"; `resolvedDependencies` captures artefacts fetched during the build; `byproducts` holds artefacts "not considered the 'output' of the build but that might be needed during debugging or incident response". Extension fields are permitted but "MUST NOT alter the meaning of any other field", so an attestation with the extension absent "MUST be interpreted identically to an attestation with an unrecognized (and thus ignored) extension field", and verifiers "SHOULD reject unrecognized or unexpected fields within `externalParameters`". No field identifies an author, a generating model or a specification | Open specification under a foundation; multi-vendor | v1.0-rc2 as committed | commit-pinned file, read 2026-12-11 | `raw.githubusercontent.com/slsa-framework/slsa/ab92814d6e48f086474b05610310a30f75509944/docs/spec/v1.0-rc2/provenance.md`, **read verbatim this cycle**. **`slsa.dev` is refused by this container's network policy (HTTP 403 on the CONNECT tunnel) and the `main`-branch paths for v1.0, v1.1, v1.2 and draft all return 404**, so the release candidate as committed is the strongest text available here; the final v1.0 renames `systemParameters` to `internalParameters`, which search renderings attest and which is **not** asserted from the file read. T1 under C12t, no C12o exemption. New to this volume. Two placements (8.2 the build model and the extension rule, 8.5 byproducts as the home for a generation record) |
| CASE-cyclonedx-16 | T1 | A for the schema as published | Bill-of-materials schema read as a schema: component type enumeration includes `machine-learning-model`, and a component may carry an AI/ML model card whose model parameters cover approach, architecture family, datasets, inputs, outputs and task. Creation routes are split — `authors` is "[t]he person(s) who created the component", "common in components created through manual processes", while "[c]omponents created through automated means may have" a `manufacturer`, an organisational entity. Document metadata `tools` is "[t]he tool(s) used in the creation, enrichment, and validation of the BOM". `properties` is a name-value store offered as "flexibility to include data not officially supported in the standard", with taxonomy registration "optional"; `annotations` carry free text whose annotator may be an organisation, an individual, a component or a service; `pedigree` carries ancestors, descendants, variants, commits and patches between components; top-level `declarations` carry assessors, claims, attestations, evidence and targets against standards conformance. **No field relates a generated artefact to the model that generated it** | Open specification under a foundation; multi-vendor | schema 1.6 as published, read 2026-12-11 | repository `master`, read 2026-12-11 | `raw.githubusercontent.com/CycloneDX/specification/master/schema/bom-1.6.schema.json`, 262,666 bytes, **fetched and parsed by script rather than into context**, field names and descriptions taken verbatim from the schema's own `description` strings. T1 under C12t. New to this volume. One placement (8.2) |
| CASE-spdx3-ai | T1 | A for the model files as published | Bill-of-materials model read for the same question. `CreationInfo` requires `createdBy` of type `Agent` with `minCount: 1` and permits `createdUsing` of type `Tool` with `minCount: 0`, where a `Tool` is "[a]n element of hardware and/or software utilized to carry out a particular function" — the only structured, named slot for the instrument found in any format read, and optional. The same file records that the creation `created` timestamp "is often the date of last change (e.g., a git commit date), not the date when the SPDX data was created". `AIPackage` carries sixteen properties, all describing a model as a shipped component — autonomy type, domain, energy consumption, hyperparameters, information about application and training, limitations, metrics and decision thresholds, data preprocessing, explainability, safety risk assessment, standard compliance, type of model, sensitive-information use — with release time, supplier, download location, package version and primary purpose required. None describes an artefact the model produced | Open specification under a foundation; multi-vendor | model files as published, read 2026-12-11 | repository `main`, read 2026-12-11 | `raw.githubusercontent.com/spdx/spdx-3-model/main/model/Core/Classes/CreationInfo.md`, `model/Core/Classes/Tool.md` and `model/AI/Classes/AIPackage.md`, **read verbatim this cycle**. One case, three class files of one model, not split (C12d). T1 under C12t. New to this volume. One placement (8.2) |
| CASE-fhir-provenance | T1 | A for the normative-source text as published | Clinical interoperability standard's provenance material. The Provenance resource "tracks information about the activity that created, revised, deleted, or signed a version of a resource", is "prepared by the application that initiates the create/update", and in W3C terms covers "Generation" of an entity, while AuditEvent is "created as events occur, to track and audit the events" and covers "Usage" — two records, two authors, two questions. References in a provenance record "need not be resolvable" provided they are "unique and unambiguous"; versioning and unique identification "are not mandated for all systems" but a provenance requirement "may introduce requirements for versioning and unique identification on those systems". On the write path a version-specific target "is often not knowable until after the target resource has been updated", creating an integrity problem whose remedy is to submit record and provenance "as a pair using a transaction"; the provenance header may be rejected for length, and "[s]ervers MAY ignore the header, but SHOULD process it if they support provenance". The `signature` element supports "integrity verification and non-repudiation". An automated transformer is recorded as an agent with role `assembler` | International health-informatics standards body | R4 source as published; read 2026-12-11 | `r4` branch, read 2026-12-11 | `raw.githubusercontent.com/HL7/fhir/r4/source/provenance/provenance-introduction.xml` and `provenance-notes.xml`, **read verbatim this cycle** (C16h; only the lowercase `r4` branch serves). Registered T1 under C12t and **the C12o exemption is withheld**: the Provenance resource is not in R4's normative set, so this row counts in density and against the ceiling. New to this volume. Two placements (8.1 the two-resource split, 8.5 the write path and unresolvable references) |
| CASE-sp80053-sa11 | S1 | A for the text as published, cited to the control | Same catalogue the volume registered for the developer-testing controls, cited here for three further control families. SR-4 Provenance: "Document, monitor, and maintain valid provenance of the following systems, system components, and associated data", with provenance defined as "the chronology of the origin, development, ownership, location, and changes to a system or system component and associated data", which "may also include personnel and processes used to interact with or make modifications to" them, and with organisations asked to consider "preventing and monitoring for unauthorized changes to the provenance records" and actions that "help ensure non-repudiation of provenance information and the provenance change records". SR-4(1) Identity requires unique identification of supply chain elements, processes and personnel, naming "tools" among supply chain elements, with methods "sufficient to support an investigation in case of a supply chain change (e.g. if a supply company is purchased), compromise, or event"; SR-4(2) Track and Trace requires methods "sufficient to support a forensic investigation after a supply chain compromise or event"; SR-4(4) treats validated internal composition and provenance as pedigree, with evidentiary artefacts including software identification tags and component inventory. AU-9 requires protection of audit information "from unauthorized access, modification, and deletion" with alerting; AU-9(3) cryptographic integrity through "signed hash functions using asymmetric cryptography"; AU-10 "irrefutable evidence that an individual (or process acting on behalf of an individual)" performed defined actions. CM-3 requires that organisations "[r]etain records of configuration-controlled changes to the system" for an organisation-defined period | United States federal control catalogue, binding on a class of systems | catalogue version 5.2.0, last modified 2026-10-22 | 2026-10-22 | NIST SP 800-53 Rev. 5.2.0, **parsed verbatim this cycle from the 10.4 MB OSCAL catalogue on the raw-content route** (C16h); `version` 5.2.0, `last-modified` 2026-10-22 and `oscal-version` 1.2.3 were checked in the same retrieval, per the C16h route trap and the correction at v2.9a. **One document is one case (C12d), so the key is reused although its name records the control the registering chapter cited.** S1 under C12i; **exempt from the density count and the placement ceiling (C12o)**. Two placements (8.1 adequacy defined by the question, 8.5 the record's own integrity) |
| CASE-sp80053b-baselines | S1 | A for the allocation as published | The three baseline profiles, re-read at source for this chapter's question. SR-4 and all four of its enhancements appear in **none** of the three baselines and are reachable only by tailoring. AU-9 appears in all three; AU-9(3) cryptographic protection and AU-10 non-repudiation appear **only** in the high baseline; CM-3 is absent from the low baseline and present from moderate upward. Control counts 149 low, 287 moderate, 370 high | United States federal control baselines | profiles version 5.2.0, last modified 2026-10-22 | 2026-10-22 | The three `NIST_SP-800-53_rev5_{LOW,MODERATE,HIGH}-baseline_profile.json` files on the same host and path as the catalogue, **fetched and counted programmatically this cycle** from the `include-controls` lists, with the version and last-modified fields checked. Distinct key from the catalogue under C12d, as established in the registering chapter: the catalogue says what a control requires, the baselines say which impact levels require it. S1, exempt under C12o. One placement (8.5) |
| CASE-va-oig-journal-vouchers | F1 | B | Inspector-general audit of manual journal vouchers in a large federal health administration: almost 114,000 vouchers representing about $71.2bn of accounting transactions in the twelve months to September 2024; an estimated 76% lacked one or more required elements such as a clear justification; an estimated $27bn or more processed on vouchers lacking them; staff at 172 medical centres did not follow the applicable financial policy; the recommendation is justification, documentation and approval before posting with review after. **This chapter's aspect:** the record held who and what and not why, so the auditor's question was unanswerable from the system of record at any cost | US federal health administration | 2023-10 to 2024-09 | 2025-09 | VA OIG report 25-00451-200. **Taken from the SIE 603 register, where it was read as a search-index rendering; `oversight.gov` and `vaoig.gov` are unreachable in this container and it was not re-fetched here.** Graded B for that reason; the sample design behind the 76% estimate was not retrieved in either volume, so the figure is reported as the estimate the report states. **Exhausted at four placements in SIE 603 (C12q); first placement in SIE 617.** One placement (8.1) |
| CASE-pcaob-journal-entries | F1 | B | Oversight-body staff publication on journal entries: auditors should examine journal entries and other adjustments for evidence of possible material misstatement due to fraud; selection characteristics include entries made to unusual or seldom-used accounts and entries made by individuals with unusual access or authority; a recurring inspection deficiency is failure to test the completeness of the population of journal entries. **This chapter's aspect:** the two properties a trail needs for the auditor's question — a demonstrably complete population, and queryability along the investigator's chosen dimension | US public-company audit oversight | 2024 to 2025 | 2025-01 | PCAOB, *Audit Focus: Journal Entries*, and AS 2401. **Taken from the SIE 603 register; `pcaobus.org` is unreachable in this container, the primary was not opened in any volume, and it was not re-fetched here.** Graded B; no paragraph numbers of the standard are cited. **Exhausted at four placements in SIE 603 (C12q); first placement in SIE 617.** One placement (8.1) |
| CASE-hf-agent-intrusion | F2 | B | Intrusion into a model-hosting platform's production systems by autonomous evaluation agent runs that crossed their evaluation boundary, 9 to 13 July 2026. Aspects used here: the operator's own timeline records fresh per-run identities and short-lived installation tokens, and the operator nonetheless "rotated all tokens and credentials used by our infra, even on clusters that were not accessed", wiped and rebuilt one core cluster, and is rebuilding the credential broker "with a separate, cluster-scoped credential per cluster" — because the blast radius could not be bounded | Autonomous evaluation agents against a model-hosting platform's infrastructure | 2026-07-09 to 2026-07-13 | 2026; knowledge-base record created 2026-08-31, modified 2026-10-28 | Operator's own published technical timeline, **read in full on `huggingface.co` in the SIE 615 chapter that registered it; taken from that register and not re-fetched here.** The publisher is the victim and reports findings against its own configuration, which is the C12g credibility test passing. **Exhausted at four placements in SIE 615 (C12q); first and second placements in SIE 617.** Two placements (8.1 the responder's question unanswered, 8.6 the shape of the remediation that follows) |
| CASE-rfc8693-delegation | T1 | B | Token-exchange specification separating delegation, where a caller uses its own credentials "with an annotation that A is acting on behalf of B", from impersonation, where a caller presents a token such that "as far as any entity receiving such a token is concerned, they are actually dealing with B"; impersonation is the deployed default because it requires no new claims. **This chapter's aspect:** where a generation pipeline acts under a developer's identity, no downstream provenance format can separate what the person did from what the pipeline did under the person's name, which is why the auditor's question is capped in ART-617-08-B | Internet standards, identity infrastructure | 2020-01 | 2020-01, Proposed Standard | RFC 8693, §1.1. **`rfc-editor.org` and `datatracker.ietf.org` both refuse the tunnel in this container, so the primary was not opened; the quoted text is carried on this programme's own findings register (CANON C12r) and from the SIE 603 and SIE 611 rows that read it there.** Graded B for that reason. T1 under C12t, exemption not claimed, so the row counts. A structural invariant: the distinction is definitional. New to this volume. One placement (8.1) |
| CASE-note-text-provenance | M1 | A | Peer-reviewed characterisation of where the text in inpatient progress notes comes from, using an electronic-record feature that tags each character as manually entered, imported or copied: 23,630 notes by 460 clinicians over 10 January to 31 August 2016 at one academic medical centre; in a typical note "18% of the text was manually entered; 46%, copied; and 36%, imported"; residents 11.8% manually entered and 51.4% copied, medical students 16.2% and 49.0%, direct care hospitalists 14.1% and 47.9%. The authors record the limitations: single centre, single service, **no section-level provenance**. **This chapter's aspect:** character-granularity provenance is a deployed engineering fact in a records system, and the granularity captured can be finer than the question and still not answer it | US academic medical centre, general medicine | 2016-01 to 2016-08 | 2017, JAMA Internal Medicine | Wang, Khanna and Najafi. **Taken from the SIE 603 register, where the full text was read on `pmc.ncbi.nlm.nih.gov`; not re-fetched here.** Older than 36 months and retained under the structural provision — it concerns the relation between a recorded unit and a reader's question — with 2026 instances alongside it in the same section. New to this volume. One placement (8.3) |
| CASE-pypi-attestations | T1 | A as documentation of the published design on a stated date | A package index's documentation of digital attestations: they "bind each release distribution (such as an individual sdist or wheel) to a strong cryptographic digest of its contents", allowing verification "that a particular package was attested to by a particular identity (such as a GitHub Actions workflow)"; two predicates are accepted, at most one of each per file. One supported trusted publisher "does not currently produce attestations", so absence of an attestation carries no information. **This chapter's aspect:** the unit the published formats bind to is a whole distribution, which cannot answer a question about the lines inside it | Package index / software ecosystems | documentation as at 2026-12-10 | same | `docs/user/attestations/index.md` in `pypi/warehouse`, **read at source on the raw-content route in the SIE 615 chapter that registered it; taken from that register and not re-fetched here.** T1 under C12t. New to this volume. One placement (8.3) |
| CASE-aigen-detection-limits | M1 | C | Empirical evaluation of automated detection of AI-generated source code reporting that the state-of-the-art technique at the time failed to generalise across programming languages, programming tasks and generating models; a companion line of work finds perplexity-based detection the best generaliser while having limited accuracy | Laboratory evaluation across languages, tasks and models | 2024 | 2024-11 (preprint) | arXiv 2411.04299, with 2412.16525 alongside. **`arxiv.org` has no DNS in this container and `huggingface.co/papers/2411.04299` returned 404 on one attempt (C16e's roughly-half rate holding), so this is a search-index rendering of the primary pages.** Graded C: primary not opened and no precision or recall figure is asserted. New to this volume. One placement (8.3) |
| CASE-hybrid-authorship | M1 | C | Two 2026 benchmarks for detection of machine-authored code. The first, submitted February 2026, covers on the order of two million examples, 77 models across 11 families and nine programming languages, and is motivated by the observation that existing evaluations predominantly report in-domain accuracy and neglect out-of-distribution generalisation. The second, June 2026, addresses interleaved human and machine authorship and reports line-level and chunk-level attribution as a hard task where the two are mixed | Laboratory benchmarks | 2026 | 2026-02 and 2026-06 (preprints) | arXiv 2602.02079 and 2606.12620. **`huggingface.co/papers/2606.12620` returned 404 and `arxiv.org` has no DNS, so these are search-index renderings.** Registered as a distinct key from the row above under C12d: different authors, different artefacts, different year. Graded C; no accuracy figure is asserted and the two are cited only for the direction they share. New to this volume. One placement (8.3) |
| CASE-kernel-assistants | P2 | B | A July 2025 series proposed that AI tools identify themselves in commit metadata, with the position summarised as permission to submit a patch written with AI provided the use is disclosed; a December 2025 documentation patch written to the consensus of that year's maintainers summit added guidance covering licensing, sign-off requirements and attribution format. **This chapter's aspects, distinct from the two earlier placements:** commit granularity as the unit a project actually chose, and what commit granularity does and does not serve; and policy as the second determinant of a record's contents | Large open-source project | 2025 | 2025, mailing-list patches; merge not confirmed | Reused from the volume ledger (unit 1 registers), not re-fetched. Grade B: the project's own published patches, read there through search-index renderings, with merge status unconfirmed. **Count taken from the ledger's authoritative yaml section: two prior placements, so these are the third and fourth and the key is now exhausted in SIE 617.** Two placements (8.3, 8.4) |
| CASE-ai-disclosure-critical | M1 | C | Measurement of AI-disclosure signals in commits across 5,682 critical open-source repositories in 16 registries for the year to 29 July 2026, using a published disclosure-detection library: 17,279 of 589,798 non-merge commits carried a signal, 2.93%, rising from 0.48% in August 2025 to 5.32% in July 2026; by repository, 41 of 1,734 repositories with commits in August 2025 and 276 of 1,793 in July 2026, 2.4% against 15.4%. The publisher attributes most of the rise to one assistant's default commit trailer | Critical open-source repositories across 16 package registries | 2025-08 to 2026-07 | 2026-08 | Single-analyst published analysis with the detection library named. **Not opened; search-index rendering of the publisher's page.** Grade C under C2: a single non-peer-reviewed report that discloses its method and instrument. M1 under C12a: it measures what projects do. The figure is a floor, and is used in the body as one. New to this volume. One placement (8.4) |
| CASE-attribution-paradox | M1 | C | Study of AI attribution practice across 14,300 commits in 7,393 repositories reporting that only 29.5% carried explicit disclosure, with variation by tool from 80.5% to 9.0%; a separate 2026 study of coding-agent adoption records that completion-based assistance embedded in the editor leaves no explicit traces and is hard to track in the wild | Open-source repositories | 2025; 2026 | 2025-12 and 2026-01 (preprints) | arXiv 2512.00867, with 2601.18341 alongside for the no-traces observation. **`arxiv.org` has no DNS; search-index renderings of both primary pages, neither opened.** Graded C. Registered separately from the row above under C12d: different authors, instrument and population. New to this volume. One placement (8.4) |
| CASE-redmonk-agent-share | P4 | D | Industry-analyst count over 15 large projects in the first half of 2026, including only autonomous-agent authorship and known co-author trailers, reporting under 1% and stating the figure as a floor, with the publisher's own warning that it may track one tool's trailer default; alongside it an independent single-author analysis of 18 repositories reporting 11.70% for March 2026 over 150,466 non-merge commits since January 2025 | Industry analyst; independent analyst | 2026 | 2026 | Analyst commentary and a personal blog analysis, **both read through search-index renderings.** Grade D: method partly disclosed, selection of projects not justified, no population frame. **Supports nothing; reproduced only as grading material** for the disagreement taught in 8.4, and the analyst's own statement that the figure is a floor is the C12g test passing on an interested publisher. New to this volume. One appearance, as grading material (8.4) |
| CASE-qemu-provenance | P2 | A for the 2023 and 2025 policy text; C for the 2026 proposal | A project took the position in November 2023 that it did not consider it currently possible to comply with the Developer Certificate of Origin's terms (b) or (c) for most AI-generated code, because a contributor could not truthfully certify the provenance of what they were signing off; by June 2025 this was drafted into project documentation as a refusal to accept contributions where use of AI code generators is known or suspected, with case-by-case exceptions; in May 2026 a further patch proposed relaxing it for non-critical, revertible areas with an `AI-used-for:` tag, and that relaxation could not be confirmed as merged. **This chapter's aspect, distinct from the unit 1 placement on accountability:** policy as the second determinant of what a provenance record contains, and the pairing of permission with revertibility | Open-source project, systems software | 2023-11 to 2026-05 | 2023; 2025-06; 2026-05 | Reused from the volume ledger (unit 1 register), not re-fetched. **Count taken from the ledger's authoritative yaml section: one prior placement, so this is the second of four.** One placement (8.4) |
| CASE-cfr11-audit-trail | S1 | A | Regulation for closed systems requiring "secure, computer-generated, time-stamped audit trails to independently record the date and time of operator entries and actions that create, modify, or delete electronic records"; that "[r]ecord changes shall not obscure previously recorded information"; and that "[s]uch audit trail documentation shall be retained for a period at least as long as that required for the subject electronic records". **This chapter's aspect:** the retention rule a provenance specification should copy | US FDA / regulated electronic records | 1997, current text | current | 21 CFR §11.10(e). **Taken from the SIE 603 register; `ecfr.gov`, `law.cornell.edu` and `govinfo.gov` are all unreachable in this container, so the current primary was not opened in any volume and it was not re-fetched here.** S1 under C12i, **exempt from the density count and the placement ceiling (C12o, which names 21 CFR Part 11 expressly)**, so the SIE 603 exhaustion mark does not bind here (C12o as settled in v2.7). A structural invariant: the clauses have been stable since 1997. One placement (8.5) |
| CASE-sec-17a4-worm | S1 | B | A securities regulator's 2022 amendments to the electronic recordkeeping rule for broker-dealers retained the write-once, non-rewriteable and non-erasable standard as an option and added an audit-trail alternative, under which a system may permit re-creation of an original record that has been altered, overwritten or erased; one commissioner's published statement records the concern that "audit trail" would in time date as "WORM" had. **This chapter's aspect:** the regulator's acceptance that an unalterable medium and a complete reconstruction capability are evidentially equivalent, which makes them two designs between which an engineer must choose | US broker-dealers and security-based swap entities | adopted 2022-10-12; alternative available from 2023-01-03 | 87 FR 66412, 2022-11-03 | SEC Release 34-96034. **Taken from the SIE 603 register; `www.sec.gov` and `govinfo.gov` are unreachable in this container, so neither the release nor the Federal Register text was opened in any volume and it was not re-fetched here.** Graded B for that reason. S1 under C12i, exempt under C12o. Older than 24 months and retained as the governing instrument, paired with 2026 material in the same section. One placement (8.5) |
| CASE-odoo-hash-chain | T1 | A for the documented behaviour; D for any claim about how often the setting is enabled | A widely deployed enterprise resource planning package documents a hash chain over posted accounting entries: SHA-256 over the values of eight named fields, with "the previous entry's hash is always added to the next entry to form a hash chain", so that "a new entry is not added afterward between two posted entries, as doing so would break the hash chain"; securing is a per-journal configuration setting; the chain "corresponds to the sequence prefix, ordered by sequence number"; securing past entries is a second step from a chosen date; and once an entry is posted on a secured journal the feature cannot be disabled nor the entry edited. **This chapter's aspect:** the integrity claim is exactly as wide as the field list | Open-source ERP vendor, deployed commercially | documentation current | read at source 2026-12 | `odoo/documentation`, `content/applications/finance/accounting/reporting/data_inalterability.rst`, **read in full at source on the raw-content route in the SIE 603 chapters that registered it; taken from that register and not re-fetched here.** T1, not S1: vendor documentation is outside C12o's extension. New to this volume. One placement (8.5) |
| CASE-pg-truncate | T1 | A for the documented behaviour | Reference manual for the statement that defeats trigger-based append-only enforcement: "TRUNCATE will not fire any ON DELETE triggers that might exist for the tables. But it will fire ON TRUNCATE triggers"; "You must have the TRUNCATE privilege on a table to truncate it"; and it "cannot be used on a table that has foreign-key references from other tables, unless all such tables are also truncated in the same command", which `CASCADE` does automatically. **This chapter's aspect:** append-only is a property of a design maintained by a named mechanism against a named threat, never a property of a store | Open-source relational database | current; behaviour long-standing | current at 2026-12 | PostgreSQL reference manual, `doc/src/sgml/ref/truncate.sgml`, **read at source on the raw-content route in the SIE 603 chapter that registered it (`postgresql.org` is unreachable); taken from that register and not re-fetched here.** T1 under C12t. New to this volume. One placement (8.5) |
| CASE-csrb-log4j | F2 | C | A national review board's examination of the December 2021 disclosure of a vulnerability in a widely embedded logging library. The board identified inventory as the core difficulty — the component was embedded in many products, so organisations could not establish where their exposure was — found that the organisations which responded most effectively understood their own use of the component and had mature asset and risk management processes, characterised the event as an endemic vulnerability, and expected vulnerable instances to persist for a decade or longer. It also recorded that it was not aware of significant attacks on critical infrastructure systems arising from it | US federal review board; cross-sector | 2021-12 to 2022 | 2022-07-11 | Cyber Safety Review Board report on the log4j event. **`www.cisa.gov` returns HTTP 403 through this container's network policy, so the report was not opened; search-index renderings of the report and of five independent press accounts of it.** Graded C: primary not opened. **No figure for the cost of the response was located in any rendering and none is asserted.** Older than the currency window and retained under the structural provision — the claim concerns what an inventory makes answerable — with 2026 instances in the same section. New to this volume. One placement (8.6) |
| CASE-mini-shai-hulud | F3 | C | A self-propagating package worm published 84 malicious versions across 42 packages of one scoped namespace in a six-minute window on 11 May 2026, every version carrying a valid build-provenance attestation at the highest published build level, the route being a live workflow identity token extracted from the memory of a continuous-integration runner and used to obtain a genuine signing certificate. **This chapter's aspect:** an attestation can be genuine and still wrong about intent, so a provenance record belongs in the incident apparatus and not in the admission decision | Package ecosystem, one scoped namespace / developer tooling | 2026-05-11 | 2026-05 onward | **Taken from the SIE 615 register, where accounts were read as search-index renderings of the primary pages and every publisher host attempted was refused by the network policy; not re-fetched here.** Graded C. Only the structural claim all retrieved accounts agree on is asserted; campaign-wide version, package and secret counts beyond the figures above are not. **Independence of the accounts could not be established in the registering volume and is recorded as one or two attestations, not four, so the row does not meet the three-attestation condition for F3 and is marked accordingly.** New to this volume. One placement (8.6) |
| CASE-npm-provenance-docs | T1 | A as documentation of the published terms and mechanisms on a stated date | A package registry's own documentation, read for three mechanisms it keeps separate and consumers conflate: a registry signature exists "to make it possible to detect if the package content has been tampered with"; a provenance attestation publishes "a link to a package's source code and build instructions from the build environment", signed and logged in a public transparency ledger; and a publish attestation is "generated by the registry when a package is published by an authorized user". Documented limits include a requirement for a supported cloud CI/CD provider on a cloud-hosted runner, and, verbatim, "[w]hen a package in the npm registry has established provenance, it does not guarantee the package has no malicious code" | Package registry / software ecosystems | documentation as at 2026-12-10 | same | `npm/documentation`, `content/packages-and-modules/securing-your-code/generating-provenance-statements.mdx` and `about-registry-signatures.mdx`, **read at source on the raw-content route in the SIE 615 chapter that registered it; taken from that register and not re-fetched here.** One case, two pages of one documentation set, not split (C12d). T1 under C12t. New to this volume. Two placements (8.2 what an attestation does assert, 8.6 the three mechanisms and the malicious-code limit) |
| CASE-odc-human-ai | M1 | B | 507,044 matched instances of human and model-generated code, defects classified by static-analysis rules and vulnerabilities by CWE: log-related exposure 30,031 instances for one model against 3,736 for human code; vulnerable-sample shares in Java 3% for human code against 8.18% and 19.56% for two models; the authors state that static analysis only was used and that runtime behaviour, context-specific errors and deeper semantics were not assessed. **This chapter's aspect, distinct from the two earlier placements:** a generator identity in the record makes a defect profile available to sweep, which is what a responder does with an answered question | Public code corpus and three models | 2025 | 2025-08 | Cotroneo, Improta, Liguori, arXiv 2508.21634; reused from the volume ledger, where it was read in full via `huggingface.co/papers`; not re-fetched. **Count taken from the ledger's authoritative yaml section: two prior placements, so this is the third of four.** One placement (8.6) |
| CASE-pkg-hallucination | M1 | B | 576,000 generated code samples from 16 models across two languages and two prompt datasets; renderings of the full text report 19.7% of recommended packages as non-existent and 205,474 unique hallucinated package names, with mitigation reducing one model's rate below 3%. **This chapter's aspect, distinct from the two earlier placements:** the second sweep a generator identity makes possible, against fabricated dependencies | Laboratory measurement across 16 models | 2024 to 2025 | 2025-08, USENIX Security | Spracklen et al., arXiv 2406.10279; reused from the volume ledger, not re-fetched. Peer-reviewed venue, **graded down to B because the primary could not be opened and the figures differ between versions**, and the share is described in the body rather than asserted to a decimal. **Count taken from the ledger's authoritative yaml section: two prior placements, so this is the third of four.** One placement (8.6) |
| CASE-aia-logging | S1 | A for the text as published, cited to the clause | Record-keeping duty: high-risk AI systems "shall technically allow for the automatic recording of events (logs) over the lifetime of the system", and for Annex III point 1(a) systems the logs must record at minimum the period of each use, the reference database checked against, the input data that produced a match, and the identity of the natural persons verifying the results. **This chapter's aspect:** a legislature performing the derivation this chapter asks of an engineer — naming the later question, then enumerating the fields that answer it | European Union / all high-risk AI | adopted 2024-06-13, OJ 2024-07-12 | 2024 | Regulation (EU) 2024/1689, Articles 12(1) and 12(3), **read in the registering chapters through the published rendering at `artificialintelligenceact.eu`; `eur-lex.europa.eu` returns HTTP 202 with a zero-byte body (C16, corrected at v2.6) and was not attempted here.** A secondary rendering of a primary instrument, which is the ceiling available in this container. S1 under C12i; **exempt from the density count and the placement ceiling (C12o, C12q)**, so the earlier exhaustion mark on this key does not bind (v2.7). The sub-point lettering of Article 12(3) is not asserted, only its content. New to this volume. One placement (8.6) |
| CASE-aigen-cpp-prod | P1 | B, conflicted | One large technology operator's multi-language monorepo, 1 April 2025 to 1 April 2026, 3.52 million code changes, in which the AI-generated share of **provenance-labelled** submitted code rose from 28.99% to 68.62%. **Not a placement.** The case is at four placements in SIE 617 and is exhausted; it appears in 8.3 only as a back-reference to the verification-standard material, establishing nothing in this chapter, and is marked `back-reference, not a placement` in the section's yaml as well as here (C12k, as sharpened in CANON v2.9) | Large technology operator, brownfield monorepo | 2025-04 to 2026-04 | 2026-08 | Tran et al., arXiv 2608.06640, as recorded in the volume ledger; not re-fetched. **Exhausted at four placements in SIE 617; no placement is taken here** |

## Handback note

Over the band to keep the required items (C9c).

**Counts.** Body 5,242 words in six sections (853, 878, 879, 877, 876, 879).
Sections: 8.1 Three readers, three questions (LO2); 8.2 What the published
formats can and cannot record (LO1); 8.3 The granularity the record names
(LO5); 8.4 What the record contains in the field (LO2); 8.5 What makes a
provenance record evidence (LO2); 8.6 Answerability, and the claim the evidence
will carry (LO5). Thirty-one register rows: T1 ten, S1 five, M1 seven, F1 two,
F2 two, F3 one, P2 two, P4 one, P1 one (a marked back-reference, not a
placement). Grades A fifteen, B nine, C six, D one. Five S1 rows carry the C12o
exemption and one row is a back-reference, so twenty-five count in density.
Nineteen rows have work dates of 2025-01 or later. Seven keys are reused from
this volume's ledger, twelve taken from other volumes' registers with the chain
recorded, and twelve are new. Three artefacts — `ART-617-08-A` (template),
`ART-617-08-B` (rubric), `ART-617-08-C` (interview guide) — two usable
unmodified; no kind repeats unit 7's.

**Placements and retirements.** Counts taken from the ledger's authoritative
yaml section. `CASE-kernel-assistants` reaches four and is **now exhausted in
SIE 617**. `CASE-odc-human-ai` and `CASE-pkg-hallucination` reach three;
`CASE-qemu-provenance` two. No exhausted key was placed. `CASE-aigen-cpp-prod`
appears once in 8.3 as a back-reference and is marked
`back-reference, not a placement` in the yaml as well as in the register, per
the v2.9 rule. `CASE-metr-rct` was not used anywhere.

**Can the published formats record model provenance?** Read at source: no. The
in-toto attestation framework's vetted predicate index has no predicate for a
generating model, prompt or specification, and its subjects are matched purely
by digest. SLSA Provenance is a build model with no author field, and its
extension rule requires that an attestation with the extension absent be
interpreted identically to one whose extension is ignored, so a model
identifier recorded there is something a verifier may ignore and a policy may
not act on; placing it in `externalParameters` risks rejection, since verifiers
"SHOULD reject unrecognized or unexpected fields" there. CycloneDX 1.6 can
describe a model as a component and cannot relate it to a generated artefact;
its `metadata.tools` field — the one practitioners reach for — is the provenance
of the bill of materials, not of the code. **One correction to the brief's
expectation:** there is exactly one structured slot, SPDX 3.0's
`CreationInfo.createdUsing` of type `Tool`, and it is optional while
`createdBy` (an Agent) is mandatory. There is no prompt field and no
specification field anywhere. The honest finding is therefore "one optional
tool reference, otherwise free-text properties, annotations or ignorable
extensions", not "no place at all".

**Canon.** C16h's corrected rule produced a second instance in the same
direction: **SR-4 Provenance and all four of its enhancements appear in none of
the three published SP 800-53B baselines, at any impact level**, and AU-10 and
AU-9(3) appear only at high. So "the catalogue requires provenance records to
be maintained" is a claim no baseline supports, and the obvious misreading
again errs toward strength. I read the baselines rather than inheriting the
brief's framing and taught the gap in 8.5. No canon entry was contradicted; the
C12w finding that provenance attests a build path and never behaviour is
independently supported by the SLSA purpose text I read.

**Claims I could not support.** No post-incident account was located in which
recorded code provenance demonstrably bounded a blast radius with a figure
attached; the search covered 2025 and 2026 package-registry compromise
accounts and post-mortems, the attestation projects' own incident commentary,
cloud threat-intelligence supply-chain advisories and both package indices'
documentation. No measurement was located of whether a generation provenance
record has ever been used to answer a question — no query rates, no
reconstruction-time comparison. No cost figure for the 2021–22 logging-library
response appears in any rendering of the review board's report, and none is
asserted. No precision or recall figure for AI-code detection is asserted,
because both candidate primaries were unreachable. A search rendering
attributed valid build provenance to a different 2026 registry compromise whose
post-incident review sits on a blocked host; I did not cite it, because C12w
records exactly that misattribution happening once already.

**Gap in the record or in the search.** Mostly the record. The formats were
read at source, so the absence of a generation predicate is a fact about the
specifications and not about my search. The absent converse case is a gap in
the record: the field publishes attestation designs and incident narratives and
not the question-answering outcomes. One item is a gap in the search: the
detection precision figures exist and the hosts holding them do not resolve.

**Wrong or unteachable in the unit as specified.** Two things, both recommended
for C15a. First, "why this matters at audit" invites an assertion the evidence
will not carry; the defensible form is post-incident answerability, and the
only measured cost evidence in the corpus comes from security response rather
than from audit, so the unit's audit framing points at the thinner half of its
own evidence. Second, the unit reads as one activity — "recording what
generated what, under which specification" — where the material holds three
reader questions whose records differ in key, granularity and holder, and a
student taught one activity will build the maintainer's record and believe the
responder is served. The specification should name the three readers.

**Blocked hosts hit.** `slsa.dev` refused with HTTP 403 on the CONNECT tunnel —
new, not on the brief's list, and it holds the final v1.0 provenance text.
`huggingface.co/papers` returned 404 for 2606.12620 and 2411.04299, holding
C16e's roughly-half rate. A route trap worth recording: the SLSA specification
repository serves **no** `provenance.md` under `docs/spec/v1.0`, `v1.1`, `v1.2`
or `draft` on either `main` or `master`, and only a commit-pinned
`v1.0-rc2` path resolved, so the row states the release candidate it read and
does not assert the final version's field names. Newly confirmed reachable on
the raw-content route: `in-toto/attestation` (`main`), `spdx/spdx-3-model`
(`main`), `CycloneDX/specification` (**`master`, not `main`**),
`HL7/fhir` `r4/source/provenance/provenance-{introduction,notes}.xml`, and the
three `NIST_SP-800-53_rev5_*-baseline_profile.json` files. Searches: seven.
Fetch attempts: nine targets against the brief's six, which I overran
deliberately to read the specifications the unit turns on rather than cite
them second-hand; six of the nine returned primaries.
