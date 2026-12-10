const d = require('docx');
const {Document,Packer,Paragraph,TextRun,HeadingLevel,Table,TableRow,TableCell,WidthType,ShadingType,AlignmentType,BorderStyle,LevelFormat,PageBreak,TableOfContents,PageOrientation} = d;
const fs = require('fs');

const ACC = "1F3A5C";
const GREY = "EFF2F5";
const W = 9360; // content width DXA for Letter w/ 1in margins (12240-2880)

function P(text, opts={}) {
  return new Paragraph({
    children: [new TextRun({text, bold:opts.b, italics:opts.i, size:opts.size||22, color:opts.color, font:"Georgia"})],
    spacing: {before: opts.before!==undefined?opts.before:0, after: opts.after!==undefined?opts.after:140, line:300},
    alignment: opts.align,
    border: opts.rule? {bottom:{style:BorderStyle.SINGLE, size:6, color:ACC, space:6}}:undefined,
    indent: opts.indent? {left:opts.indent}:undefined,
  });
}
function H1(t){ return new Paragraph({text:t, heading:HeadingLevel.HEADING_1, pageBreakBefore:true}); }
function H1n(t){ return new Paragraph({text:t, heading:HeadingLevel.HEADING_1}); }
function H2(t){ return new Paragraph({text:t, heading:HeadingLevel.HEADING_2}); }
function H3(t){ return new Paragraph({text:t, heading:HeadingLevel.HEADING_3}); }
function BL(t){ return new Paragraph({children:[new TextRun({text:t, size:22, font:"Georgia"})], numbering:{reference:"bul", level:0}, spacing:{after:90, line:290}}); }
function NL(t,inst){ return new Paragraph({children:[new TextRun({text:t, size:22, font:"Georgia"})], numbering:{reference:"num", level:0, instance:inst||0}, spacing:{after:90, line:290}}); }

function cell(text, {b=false, shade=null, w, align}={}) {
  return new TableCell({
    width:{size:w, type:WidthType.DXA},
    shading: shade? {type:ShadingType.CLEAR, fill:shade, color:"auto"}:undefined,
    margins:{top:80,bottom:80,left:120,right:120},
    children:[new Paragraph({children:[new TextRun({text, bold:b, size:19, font:"Georgia", color:b&&shade===ACC?"FFFFFF":undefined})], spacing:{after:0,line:260}, alignment:align})],
  });
}
function TBL(headers, rows, widths) {
  const total = widths.reduce((a,b)=>a+b,0);
  return new Table({
    width:{size:total, type:WidthType.DXA},
    columnWidths: widths,
    rows:[
      new TableRow({tableHeader:true, children: headers.map((h,i)=>cell(h,{b:true, shade:ACC, w:widths[i]}))}),
      ...rows.map((r,ri)=> new TableRow({children: r.map((c,i)=>cell(c,{w:widths[i], shade: ri%2? GREY:null}))}))
    ],
  });
}
const SP = (n=120)=> new Paragraph({children:[new TextRun({text:"", size:10})], spacing:{after:n}});

const kids = [];
const add = (...x)=> x.forEach(e=>kids.push(e));

// ---------- COVER ----------
add(
  new Paragraph({children:[new TextRun({text:"Systems Intelligence Engineering", size:40, bold:true, font:"Georgia", color:ACC})], spacing:{before:1700, after:60}}),
  new Paragraph({children:[new TextRun({text:"The Year 1 Volume Programme", size:30, font:"Georgia", color:"444444"})], spacing:{after:200}, border:{bottom:{style:BorderStyle.SINGLE,size:8,color:ACC,space:10}}}),
  P("Analysis of the existing design, proposed augmentations, and the execution plan for authoring the eight course volumes in parallel.", {size:24, i:true, before:200, after:400, color:"333333"}),
);
add(TBL(["Field","Value"],[
  ["Document","Volume Programme \u2014 analysis, augmentation and run plan, v2.0"],
  ["Status","Pre-run, v2.0. Launch decisions settled (Part 11). One scope decision outstanding: Part 10.2."],
  ["Field author","Mohamad Khorbatli"],
  ["Governing inputs","SIE_Master_Plan_Handover.docx (v1.0); SIE_Year1_Full_Syllabus.docx (v1.0); SIE_Year1_Programme_Overview.docx (v1.0)"],
  ["Date","10 December 2026"],
  ["Scope","Year 1 only — eight course volumes plus the field monograph and the accreditation rationale. Years 2 and 3 out of scope. Written for an international readership; no regional framing."],
  ["Purpose","To be read before the authoring run begins. Parts 3 to 8 are operational and bind every agent in the run; Part 9 is the gate list every volume must pass. Part 10 is the schedule."],
], [2000, 7360]));
add(SP(300));

// ---------- TOC ----------
add(new Paragraph({children:[new PageBreak()]}));
add(H1n("Contents"));
add(new TableOfContents("Contents", {hyperlink:true, headingStyleRange:"1-2"}));

// ---------- PART 0 ----------
add(H1("Part 0 — Summary"));
add(P("The three documents describe a programme that is unusually well-formed for something not yet written. The architecture is settled, the sequencing is reasoned rather than conventional, and the evidence apparatus is more rigorous than most published curricula in computing. The design does not need rescuing. What it needs is settled before several hundred thousand words of textbook are generated against it."));
add(SP());
add(NL("Six defects resolved. Two are internal inconsistencies between the three documents; four are omissions that would propagate into every volume. The most consequential is that the core framework\'s own shape is described two different ways \u2014 a two-by-three grid in the master plan, four quadrants in the syllabus. The spine volume cannot be written until that is settled. Part 1.2.", 1));
add(NL("Content augmented where the syllabus has real holes. Eighteen additions across the eight courses, plus four programme-level ones. The strongest are bitemporal record modelling in SIE 603, constrained decoding and calibration in SIE 605, aggregation leakage in SIE 607, and human-approval latency \u2014 which is where propose-then-commit actually fails in production and which appears in none of the eight courses. Part 2.", 1));
add(NL("A canon pack frozen before any agent writes. Ten volumes written simultaneously, all depending on a protocol defined in SIE 601 and a framework defined in SIE 611, will otherwise each define those things slightly differently. The canon pack is the shared substrate \u2014 grid, protocol, seed bibliography, term bank, sandbox specification, house style, rubric, cross-reference map. Roughly eight thousand words, and the only stage that cannot be parallelised. Part 3.", 1));
add(NL("Research separated from writing, as its own wave. Every volume is to be referenced throughout and current to the week it is written. The wrong way to get that is to let each writing agent search as it goes: the eight courses share most of their evidence base, the same primaries would be fetched eight times and read eight slightly different ways, and the same claim would be graded differently in different books. Instead, ten research agents build graded evidence ledgers first, those merge into one evidence base, and the writing wave cites only from it. Part 4.", 1));
add(NL("Case evidence as a hard condition, triggered by the claim rather than by the word count. Wherever the text says use this, this works, or do this and that follows, a practitioner can answer “says who?” — and those sentences carry a documented instance of someone doing it, at a labelled tier. Fifty cases per volume is the floor and four per chapter is the evenness condition, checked chapter by chapter rather than on the average; no case is used more than twice in a volume, so fifty placements cannot be twenty cases recycled. Sixty per cent of every volume's cases fall within twenty-four months, and anything supporting a claim about current practice must, with no structural exemption. Widely reported practice is a legitimate tier and needs three independent attestations with the chain recorded, because three sites quoting one original is one attestation. Where no instance exists the text says so and says what was searched for. Part 5.", 2));
add(NL("Artefacts raised from one a chapter to at least two, twenty-six a volume, across ten named kinds, each with a blank and a worked example — about two hundred and eighty across the programme, plus a flagship per volume and an eleventh deliverable, the Field Kit, compiling all of them by engagement sequence. This is the highest-value, lowest-cost material in the run. Part 6.", 2));
add(NL("Every volume decomposes into an online course without rework: twelve chapters of four to seven sections, each section a web page of 500 to 900 words carrying one idea, one case, machine-readable front matter and a question block of two to four questions drawn from six types — applied, judgement drill, discussion, case extension, diagnostic and evidence drill. Roughly six hundred pages of course across the programme. Part 7.", 2));
add(NL("Forty-three convergence conditions in seven groups, with hard fails on evidence integrity, case evidence, artefact and section completeness, scope and honesty. A volume is finished when it passes them, not when it is written. Part 9.", 2));
add(SP(160));
add(P("The run is three waves of ten: research, writing, verification. Thirty agent invocations plus two serial stages. Verification is not optional here \u2014 the discipline this programme proposes exists to stop practitioners asserting unverified claims with confidence, and confident assertion of unverified claims is the characteristic failure mode of the tool being used to write it. Part 6."));
add(SP(160));
add(P("On time: ten volumes at this standard is four hours thirty-five to five hours forty — call it five hours. The writing wave grew, because each volume now carries sixty sections, sixty question blocks, twenty-six artefacts and fifty cases. At a hard three-hour cap the answer is five volumes at the full standard, not ten at relaxed quotas: the artefacts and the section structure are the cheapest value in the run and the most expensive to retrofit. Part 10.", {b:true}));
add(SP(160));
add(P("One decision governs the rest and it is now settled: the programme is international. The field is not defined by where it is practised, and no volume is written around a single jurisdiction, a single language or a single regional constraint. This has consequences beyond tone — the existing design anchors its legal teaching largely to EU and US instruments, and an international volume needs a jurisdiction-mapping method rather than one regime's timetable. That is now the second programme-level augmentation in Part 2.1, and it reshapes units in SIE 603, 605, 611 and 613.", {b:true}));
add(SP(160));
add(P("The five launch decisions are settled and recorded in Part 11. One scope decision remains open, in Part 10.2.", {size:21, i:true}));

// ---------- PART 1 ----------
add(H1("Part 1 — Assessment of the existing design"));
add(H2("1.1 What is sound, and should not be touched"));
add(P("Stated so that the augmentations in Part 2 are read as additions to a working design rather than repairs to a broken one."));
add(BL("The determinism boundary is a discipline-shaped claim, not a topic list. Most new curricula in this space are a bundle of current techniques with a name on the front. A two-axis classification that every function of a system must be placed on, and every placement defended, is something that can be taught, examined, argued about and got wrong. That is what makes it teachable as doctrine rather than as content."));
add(BL("The evidence-grading protocol is the larger contribution, and the master plan already suspects this. A computing discipline that builds claim grading into week three of its first course would be genuinely unusual. It also happens to be the correct response to the specific risk of authoring this material with a language model, which is why Part 3 makes it a hard constraint on the run rather than a topic in one volume."));
add(BL("The 603-before-611 sequencing is right and the documents are right to call it non-negotiable. It is also the clearest signal to a reviewer that the programme was designed by someone who has done the work, because it is the opposite of what a marketing-led curriculum would do with its first semester."));
add(BL("Two-lane assessment with eight secure judgement instruments is the strongest part of the submission case. The honest framing — that unsecured-but-AI-prohibited is an invalid combination because it cannot be enforced — will land with any committee that has spent 2026 arguing about this. Appendix A of the syllabus should be the first page a reviewer is shown, not the last."));
add(BL("Labelling the programme's own framework Grade C is the right call and the handover is right that it must not be edited out. It is also, practically, what protects the volumes: a book that says where its evidence stops cannot be embarrassed by someone finding the edge."));
add(BL("The Retrofit Studio is what converts eight courses into a year. Without it the volumes are eight unrelated texts; with it there is a reason unit 4 of SIE 607 constrains unit 5 of SIE 611."));

add(H2("1.2 Defects found in the three documents"));
add(P("Seven. The first must be resolved before SIE 611 is written, because the volume's entire argument hangs on the shape of the grid. The last, D7, departs from a convention the handover marks as not to be broken, and the case for breaking it is made rather than assumed."));
add(SP(100));
add(TBL(["#","Defect","Where","Resolution proposed"],[
  ["D1","The core framework's shape is described two ways. The master plan gives two orthogonal axes — computation mode with two values, authority level with three — which is a six-cell grid. The syllabus unit 1 of SIE 611 refers to \"the four quadrants\". Six cells and four quadrants are not the same object, and the spine volume is a book-length argument about this object.","Handover Part 2.1 against Syllabus SIE 611 unit 1","Adopt the two-by-three, six-cell grid; it is the one the design rules actually imply. Name all six cells, and say explicitly that deterministic-probabilistic is the mode of the computation while read-propose-write is the authority granted to it, so that the cell \"probabilistic / write\" is nameable and almost always prohibited. Delete the phrase \"four quadrants\" from the syllabus. Canon artefact C1."],
  ["D2","Chapter structure is not uniform across the eight volumes. Six courses have eleven content units plus a studio or moot-court session at unit 12; SIE 603 and SIE 615 have twelve content units. SIE 601's own development note says chapters map to units 1 to 11, which silently makes it an eleven-chapter volume while the others are twelve.","Syllabus, all eight course tables; SIE 601 development note","Twelve chapters in every volume. Where unit 12 is a studio or a moot court, chapter 12 is written as the conduct chapter for that session: what is presented, the critique protocol, the panel's questions, the rubric, and the characteristic failure modes of the presentation. This is teachable content, it is what an instructor most needs and least often has, and it keeps all eight volumes structurally identical — which matters enormously when they are written in parallel."],
  ["D3","The field monograph is absent from the authoring plan. The handover opens by stating the project is two linked deliverables: a book proposing the field, and the degree architecture the field implies. The authoring plan in Part 8 lists only the eight course volumes and the accreditation rationale. The book that proposes the field — the one that makes it citable, and the one a reviewer or an external examiner would read first — is in neither.","Handover Part 0.1 against Part 0.3 and Part 8","Add it as Volume 0. It is not a textbook and should not be written as one; it is the argument for the field, addressed to practitioners and academics rather than to students, and it is where the gap claim, the failure evidence and the framework are set out to be attacked. Slot 9 of the run."],
  ["D4","The apparatus is specified as required but never allocated. Six apparatus streams are named per volume — instructor guide, laboratory manual, casebook entries, assessment bank, interactive components, bilingual register. Across eight volumes that is forty-eight artefacts, none of which appears in the authoring sequence. The laboratory manual is not optional: the overview states that every Year 1 course assesses measured evidence produced in the laboratory, which makes the manual load-bearing for assessment validity, not supplementary reading.","Handover Part 8; Overview section 12; Syllabus Appendix B","Fold the laboratory manual and the assessment bank into each volume's authoring brief as mandatory deliverables rather than follow-on work. Instructor guide and casebook entries follow in a second campaign. Interactive components are software and are out of scope for a writing run; they should be specified in the volume and built later."],
  ["D5","The sandbox systems have no specification. Three reference systems of record are named with their broad contents, and every course's laboratory programme depends on them in detail — an unfamiliar schema to reverse-engineer in 603, three named tasks in 605, a specific grade-change flow in 611, attendance-to-ledger fee posting in 617. None of the three has a documented schema, and no two volumes will invent the same one.","Overview section 8.1; every course laboratory programme","Author the schema pack as canon before the run, not as per-volume invention. Tables, columns, the seeded pathologies, and the three or four worked scenarios that recur across volumes. This is the single highest-leverage consistency artefact in the pack: it is what lets chapter 7 of SIE 603 and chapter 5 of SIE 611 refer to the same fee ledger with the same column names. Canon artefact C5."],
  ["D6","Open items sit at the centre of the two volumes written first. Appendix C lists primary texts not verified. For SIE 603 those are SOX section 404, FERPA, the HIPAA Security Rule audit controls, ISO 15489 and the FHIR audit resources — which is most of units 4, 5 and 6. For SIE 611 they are NIST AI RMF, ISO/IEC 42001 and 23894 — which is unit 9, the regulatory mapping unit, and one of the two secure assessments depends on it.","Syllabus Appendix C; Handover Part 9.4","Do not let an authoring agent resolve these; that is precisely the circumstance under which a plausible citation gets invented. Run a dedicated research pass in parallel with the first half of the run, and have every authoring agent mark the dependent passage with a reserved open-item convention that the reconciliation pass can find mechanically. Part 4.3 and Part 5.3."],
  ["D7","The brownfield and greenfield categories are treated as a binary, and the handover protects that binary as a convention that must not drift. The categories do not survive contact with practice. A new system built inside a real organisation still inherits its legal obligations, its interoperation surfaces, its existing roles and segregation of duties, and its requirement not to interrupt the business — it inherits everything except the schema. Meanwhile much of what is called brownfield involves building substantial new subsystems alongside the old one. Treating the categories as a binary makes the programme assert a distinction it has not measured, which is the one thing its own evidence protocol forbids.","Handover Part 0.4, first bullet; Part 1.1; Syllabus SIE 611 unit 11","Replace the binary with a constraint-inheritance spectrum and make the location of the boundary an empirical question. See Part 2.1. This is a deliberate departure from a stated convention and the reasoning is recorded so that a later reader can judge it rather than discover it."],
], [520, 3380, 1900, 3560]));
add(SP(140));
add(P("Two smaller observations, recorded without proposing action. First, the assessment weightings sum to 100 per cent in all eight courses and the prerequisite graph is acyclic and consistent — both checked. Second, the authoring order is stated identically in the handover and in Appendix B, which is a good sign about the documents' internal discipline and a reason to trust the order rather than re-derive it.", {size:21, i:true}));

add(H2("1.3 Structural gaps in the plan, beyond the documents"));
add(BL("Nothing addresses the reviewer. The accreditation rationale is listed third in the order of work, with a note that it comes first if a university submission is the near-term goal — and the target institution is still open. The comparative question a reviewer settles in their first ten minutes is how this differs from the four programmes the handover already names. The handover answers it honestly in prose; nobody has built the table. Whoever builds that table controls the frame in which the programme is read, and it is a few pages of work."));
add(BL("The laboratory is a prerequisite with no build plan. The risk register lists \"laboratory not ready at intake\" and gives as mitigation that it is specified as a prerequisite to admission. That restates the risk rather than mitigating it. The actual mitigation is a buildable specification with seed-data generators, and it is unscoped authored work on which the entire assessment model depends."));
add(BL("Secure instruments need variants and nobody has said how many. The seeded-defect bank in SIE 617 must rotate annually so it cannot leak; the same is true of the unseen schema in 603, the unseen benchmark claim in 605 and the unseen system in 611. A volume that ships one instance of its secure instrument ships a secure instrument with a one-year life. Three variants minimum per instrument, authored with the volume."));
add(BL("Handover and capability transfer are claimed as practitioner competence and taught nowhere in Year 1. The field definition says one practitioner owns discovery, boundary, build, verification, handover and the client's ability to operate the result after they leave. Six of those appear in Year 1. Handover and client capability are deferred to SIE 625 in Year 2 — but a student exiting with the Postgraduate Diploma has, on the programme's own account, not been taught two of the six things the field says the practitioner owns. That is a defensible choice, but it should be a stated one."));

// ---------- PART 2 ----------
add(H1("Part 2 — Augmentation"));
add(P("Content additions, proposed against the existing twelve-unit structures. Each is given with the reason it matters and the unit it displaces or extends, because in a twelve-unit course an addition is a substitution unless it is an extension."));

add(H2("2.1 Programme-level additions"));
add(TBL(["Addition","Rationale","Where it goes"],[
  ["Human-approval latency as a design variable","The strongest single omission across all eight courses. Propose-then-commit is the programme's central pattern, and in production it fails in two specific ways that nothing in the syllabus addresses: the approval queue that nobody services, and rubber-stamping under volume. If a human must commit, that human's response time, availability and attention budget are part of the design, and the system has a throughput ceiling set by them rather than by inference. A boundary design that grants propose authority to a function generating four hundred proposals a day has not been designed, it has been deferred.","New unit in SIE 611 (displacing nothing — extend unit 5, propose authority, into two units) with the cost and queueing treatment in SIE 613 unit 5 alongside token economics, and the rubber-stamping attack named in SIE 615 unit 10."],
  ["Bitemporal record modelling","Effective date against record date. A grade effective in term one and recorded in term three; a journal entry posted today with a value date last month; an address change known from the first of the month and entered on the ninth. This is foundational systems-of-record material, it is where retrofit projects break most often, and it is absent from all twelve units of SIE 603 — unit 11 covers meaning drift, which is a different problem. It is also directly a boundary problem: an AI layer that cannot distinguish the two dates will cheerfully propose a backdated entry.","SIE 603, as a unit of its own. Recommend extending unit 2 (transaction integrity) into two units rather than displacing material."],
  ["The constraint-inheritance spectrum, replacing the brownfield and greenfield binary","Resolution of D7, and the largest single change in this revision. The categories are not two kinds of project; they are two ends of a scale measuring how much of the ground truth the engineer inherits rather than creates. Six things can be inherited: the data model, the encoded business rules, the authority structure and segregation of duties, the audit and retention obligations, the requirement of operational continuity, and the integration surfaces other systems depend on. A pure greenfield inherits none of the six and essentially does not exist inside a working organisation; a typical new build inherits four of them and differs from a retrofit only in the first. The programme therefore teaches the position on the spectrum as the first thing an engineer establishes about an engagement, and teaches the boundary doctrine as invariant across it. What varies is not whether a boundary is needed but how its ground truth is obtained: in a retrofit the invariants are recovered by archaeology from a system that already encodes them; in a new build they must be derived from law, process and consequence, and committed to in advance. The second is harder, not easier, because nothing contradicts you when you get it wrong and the error surfaces years later. Where on the spectrum the engineering method genuinely changes is stated as an open empirical question and assigned to the research programme, rather than asserted.","SIE 611 unit 11 expanded from a limiting case into the spectrum and its evidence; SIE 603 gains the derivation of invariants where none exist; SIE 617 gains machine-authored construction of new subsystems, which is where the published productivity evidence is most favourable and where the verification burden shifts. Carried as a running distinction in SIE 601 unit 1 and in Volume 0."],
  ["Jurisdiction mapping as method, not a legal timetable","Follows directly from the decision that the programme is international. The existing design anchors its regulatory teaching to the EU AI Act timetable, with NIST and ISO secondary, and its sector obligations to US statutes. Neither travels, and neither is durable: a chapter organised around one timetable dates on the day that timetable moves, and it moved once already in Regulation 2026/1744. The durable competence is recognising what every regime demands of a consequential automated decision — a named accountable human, a record of the decision and its basis, an impact assessment proportionate to consequence, disclosure to the person affected, and a route to contest — and then mapping those demands onto whichever regime governs the deployment in front of you. Teach the structure first; teach the named regimes as worked instances; teach the method for finding the local equivalent.","SIE 611 unit 9, restructured — obligation structure first, then the EU AI Act, NIST AI RMF and ISO/IEC 42001 as instances, with at least two further jurisdictions worked. Cross-referenced from SIE 601 unit 11 and SIE 603 units 4 to 6."],
  ["Erasure against immutability","The right to erasure and the append-only audit trail are in direct tension, and the programme teaches both as requirements in the same semester — immutable audit evidence in SIE 603 unit 6, data protection obligation in SIE 601 unit 10 — without ever putting them in the same room. The resolution practitioners use (tombstones, crypto-shredding, retention classes, the legal-hold exception) is real engineering content and it is exactly the shape of problem the field claims as its own: a constraint inherited from a live system that cannot be designed away.","SIE 603 unit 6, extended; cross-referenced from SIE 611 unit 10 on audit evidence."],
], [2100, 5100, 2160]));

add(H2("2.2 Course-by-course additions"));

add(H3("SIE 601 — Foundations"));
add(BL("Engagement economics and the shape of the contract. The field claims one practitioner owns the engagement end to end. How that engagement is scoped, priced and contracted — fixed price against time and materials against retainer, what is warranted, who owns the boundary document, what happens when the client's system changes under you — is part of owning it. Unit 8 covers scoping and success measures; the commercial frame around that scope is missing and it is the part a graduate meets in month one."));
add(BL("Refusal at intake. Unit 10 covers the engineer's position when a client wants a boundary moved, which is pressure during an engagement. Declining the engagement at the start is a different judgement and arguably the more important one: the signals that an organisation is not ready, that the system of record is too degraded, or that the thing being asked for cannot be done safely at any price. A discipline built on judgement about consequence should teach its practitioners to say no before they have taken the money."));

add(H3("SIE 603 — Anatomy of Systems of Record"));
add(BL("Bitemporality and erasure as above; these are the two substantive gaps in the strongest course in the year."));
add(BL("Sector obligations taught as obligation classes, not as one jurisdiction's statutes. The syllabus names SOX section 404, FERPA and the HIPAA Security Rule, which are US instruments, alongside ISO 15489 and the FHIR audit resources, which are international. For an international volume the organising unit is the obligation — financial-reporting control, education-records privacy, health-records security, records retention — with the named statutes as worked instances drawn from at least three jurisdictions. A graduate practising anywhere then knows what to look for; a graduate taught only the US instruments knows what to look for in the United States."));
add(BL("Reconciliation as a first-class control. Unit 8 covers master data and why the same customer exists four times. The companion practice — periodic reconciliation between systems, the suspense account, the exception queue, what an unreconciled difference means — is how organisations actually detect that an integration has broken, and it is the mechanism an AI layer most often quietly corrupts. Extend unit 8."));

add(H3("SIE 605 — Language Models as Engineering Components"));
add(BL("Constrained decoding and schema conformance. Unit 2 lists format violation in the failure taxonomy, and then the course never addresses the main engineering lever against it. Grammar-constrained and schema-constrained generation is the principal mechanism by which a probabilistic component is made safe to attach to a deterministic one, which makes it directly load-bearing for propose-then-commit in SIE 611. A student who can measure a format-violation rate but does not know it can be driven to zero structurally has learned the wrong half."));
add(BL("Calibration. Every boundary decision in SIE 611 is supposed to rest on a measured error rate, and several plausible designs gate on a per-item confidence rather than an aggregate rate. Whether a model's expressed confidence is calibrated — and the standard result that it generally is not, in the ways that matter here — determines whether that whole class of design is available. Extend unit 5 (metrics and their limits) or unit 6 (variance)."));
add(BL("Non-English and multilingual evaluation, with Arabic as the extended worked case. Syllabus unit 9 is specifically an Arabic unit. Internationally the competence is general: published benchmarks are overwhelmingly English, performance in other languages is systematically worse in ways that are rarely measured, code-switching and dialect are usually unevaluated, and any deployment serving a non-English-speaking organisation must be evaluated on its own set. Arabic stays as the worked case, because the evidence base there is unusually good and the documented gaps are specific enough to teach from — but it becomes an instance of the general problem rather than the subject of the unit."));
add(BL("Drift and regression over time. The course measures a model at a point in time. Production models change under you: versions are deprecated, weights are updated behind a stable endpoint, and the error rate the boundary was justified on silently moves. The monitoring obligation that follows is a measurement topic, not a deployment detail. Bridge into SIE 613 unit 1."));

add(H3("SIE 607 — Data Contracts, Retrieval and Permission-Aware Access"));
add(BL("Aggregation and inference leakage. The course measures leakage under adversarial querying with row- and column-level security correctly enforced. The classic failure survives correct enforcement: a user who may not see one student's grade may be entitled to the class mean and the count, and two such queries recover the grade. Entitlement-correct and still leaking is the most interesting result in this area and the one the cohort's own measurements are most likely to find. Extend unit 8."));
add(BL("Write-path contracts. The course is entirely about how the AI layer gets data. SIE 611 then grants it propose and write authority, which needs contracts in the other direction: what a proposal record must contain to be committable, which validators run, what a rejected proposal leaves behind. Unit 12's entitlement design review is read-side only. Extend unit 2 or unit 11."));

add(H3("SIE 611 — The Determinism Boundary"));
add(BL("Name all six cells and resolve D1. Unit 1 must set out the grid in its final form, including the cells that are almost always prohibited, because a classification scheme is only teachable if its illegal placements are nameable."));
add(BL("Authority composition across agents. Two agents each holding propose authority can compose into an effective write — one proposes, the other approves, no human in the path. Blast radius across agents appears in SIE 615 unit 9 as a security topic, but composition is a boundary question: the grid classifies functions, and this is about what happens when classified functions are chained. It is also where multi-agent architectures will break these designs first."));
add(BL("Approval latency and queue design, as Part 2.1."));

add(H3("SIE 613 — Deployment Topologies"));
add(P("The best-evidenced course in the year, and the one needing least. One addition and one note.", {i:true, size:21}));
add(BL("Residency and sovereignty as a general constraint class. Unit 6 currently reads as a sovereignty unit with a regional flavour. Internationally it is a constraint class with many instances: cross-border transfer restrictions, sector-specific residency rules, public-procurement conditions, contractual data-location commitments, and genuinely connectivity-constrained deployment — which is an engineering condition found in rural clinics, ships, mines and factory floors everywhere, not a regional characteristic. Same material, wider claim, and it survives any particular regime changing."));
add(BL("The human-approval tier in the cost model. If propose-then-commit is the architecture, staff time spent approving is a line in the total cost of ownership and often the largest one. A TCO model with sensitivity analysis that models tokens and hardware but not approver hours is modelling the cheap part. Extend unit 4."));
add(BL("Note, not an addition: the dated measurements in this course should be written into the appendix structure from the first draft rather than retrofitted. The volume's own development note says the method is the chapter and the numbers are replaceable appendices; authoring agents will mix them unless the house style forbids it. Canon artefact C6."));

add(H3("SIE 615 — Security, Identity and Adversarial Exposure"));
add(BL("Authorised misuse and the insider. All ten categories in the current taxonomy are external-attacker-shaped. In a school the likelier event is a member of staff using the AI layer to do something they are technically entitled to do and should not — at volume, at speed, and with the audit trail attributing it correctly and nobody reading it. This is a boundary failure that no injection caused and no filter would catch, and it is the case the programme's own framework handles least well, which makes it worth teaching honestly."));
add(BL("The approval-fatigue attack, named. Flooding the proposal queue so that the operator approves without reading is a concrete, cheap, high-yield attack directly against the programme's central pattern. Unit 10 covers human-agent trust exploitation in general; this specific mechanism deserves to be named because the defence is a design parameter rather than a control."));

add(H3("SIE 617 — AI-Directed Construction"));
add(BL("Handover and successor documentation. See Part 1.3. Unit 12 reviews the delivered module; nothing covers what the next engineer needs, the runbook, or the client's ability to operate the result. If this stays in Year 2, say so in the volume."));
add(BL("Specification drift. Units 1 and 2 establish specification before generation. The failure mode in practice is that the specification and the code diverge over successive delegated changes, each individually consistent with the spec as the author remembers it. Keeping the executable specification authoritative across a sequence of delegations is the actual skill, and it is a different thing from writing one well."));

add(H2("2.3 Value lifts: the volumes that need them"));
add(P("Four volumes are weaker than the rest for a working practitioner, and the weakness is positional rather than a matter of quality. Each competes with abundant free material, or rests on an evidence base too thin to carry a book. The lift in each case is the same move: stop writing the general volume that already exists elsewhere, and write the specific one nobody has written — identified by what the volume uniquely owes to SIE 611."));
add(SP(100));
add(TBL(["Volume","Repositioned as","Flagship artefact"],[
  ["SIE 605","Not how to evaluate a model, which is crowded, but how to establish an error rate that a boundary decision can rest on and an auditor will accept. Evaluation for consequence. Adds acceptance testing of a stochastic component in a procurement context, which practitioners meet constantly and nobody writes about, and treats evaluation as a standing obligation with an expiry rather than a one-off exercise: when the model changes under you, the boundary justification lapses.","The error-budget instrument. A per-function error budget derived from the consequence of being wrong, which is the input SIE 611 needs and currently assumes. Makes 605 indispensable to the spine rather than parallel to it."],
  ["SIE 613","Not where to run it, which is the subject of a thousand blog posts, but how to make and defend a topology decision that will be audited and that must survive a tenfold volume change, a residency law or a deprecated model. The decision record is the product; the answer is perishable. Adds the exit cost of a topology — what it costs to move, which is the question a finance director actually asks — and the procurement terms practitioners keep being caught by: commitment periods, egress, deprecation notice.","The sensitivity-tested cost model as a working instrument rather than a figure, including the approver-hours line that no published model carries. Shipped as a spreadsheet the reader fills in."],
  ["SIE 607","Leans into its own gap rather than apologising for it. The field has no published way to measure whether a retrieval layer leaks. This volume gives practitioners one they can run on their own system next week and get a number from. That is worth more than a well-evidenced survey of a solved problem would be.","The leakage measurement protocol and its adversarial query corpus, written to be published separately and adopted. If it is good it becomes the de facto method, and adoption is what would eventually generate the evidence the course lacks. Paired with an entitlement regression suite that proves access controls still hold after a change."],
  ["SIE 601","Reframed around the practitioner's first ninety days rather than around the discipline's self-description: scoping, stakeholder mapping, pricing and contracting, and the judgement to decline an engagement before taking the money.","The engagement pack: scoping template, stakeholder and consequence map, pre-mortem protocol, and a refusal checklist naming the conditions under which the work should not be taken."],
], [900, 4700, 3760]));
add(SP(140));
add(P("The same test is applied to the other six during authoring: what does this volume uniquely give a practitioner that they cannot get free in an afternoon? A chapter that fails it is written again.", {b:true}));

add(H2("2.4 What not to add"));
add(P("Recorded so that the authoring agents do not add them on their own initiative, which they will otherwise be inclined to do."));
add(BL("No model names, vendor names, framework names or product names in any chapter body or learning outcome. The handover's convention is explicit and it is the convention most likely to be broken by a writing tool, because naming a current tool makes a passage feel concrete. Laboratories only."));
add(BL("No prompting technique content outside a laboratory. It is on the perishable side of the durable-perishable table and it is the single most common filler in this subject area."));
add(BL("No general machine-learning or transformer-architecture exposition. It is an undergraduate prerequisite, and a Level 7 volume that explains attention has lost its level. SIE 605 treats the model as a component with a measured error distribution and must not drift into explaining how it works."));
add(BL("No agent-framework or orchestration-library material. Perishable, and it would convert SIE 611 from a boundary volume into an architecture volume."));
add(BL("No drift into AI product engineering. The handover's warning stands even though its binary does not: if new-build work expands into product development, the programme loses its distinction. The guard is that the organising idea remains the boundary and the inherited-constraint analysis. New-build is taught as a position on the spectrum with its own hard problem — that the engineer must create the ground truth rather than recover it — and never as how to build an AI product. An authoring agent that starts writing about discovery, roadmaps, user research or product-market fit has crossed the line."));

// ---------- PART 3 ----------
add(H1("Part 3 — The canon pack"));
add(H2("3.1 Why parallel authoring fails without it"));
add(P("The eight courses are not eight independent subjects. The dependency graph is dense and most of it runs through two volumes."));
add(SP(100));
add(TBL(["Shared object","Defined in","Depended on by"],[
  ["The evidence-grading protocol","SIE 601, unit 3","All eight volumes, as apparatus. Every graded claim in every chapter."],
  ["The two-axis grid","SIE 611, unit 1","SIE 613 (topology against boundary), SIE 615 (what the boundary must withstand), SIE 617 (verification standard keyed to the axes), SIE 607 (read authority), and the field monograph."],
  ["The invariant catalogue and authority matrix","SIE 603, units 6 and 7","SIE 611 (grounding for placements), SIE 617 (invariants as machine-checkable assertions), SIE 607 (contracts against them)."],
  ["Measured error rates","SIE 605, unit 12","SIE 611 (every placement is supposed to rest on one), SIE 613 (quantisation recovery measured against the same evaluation set)."],
  ["Entitlement-aware retrieval","SIE 607, unit 5","SIE 611 unit 4 (read authority), SIE 615 (the attack target)."],
  ["The three sandbox systems","Nowhere — see defect D5","Every laboratory programme in all eight courses."],
], [2300, 2100, 4960]));
add(SP(140));
add(P("Written in parallel without a frozen substrate, ten agents will each produce a locally coherent volume that defines the shared objects slightly differently — a grid described as four quadrants in one book and six cells in another, a fee ledger with different column names in three, the protocol's claim-annotation format varying in every one. None of these is a large error. Collectively they are the difference between a programme and an anthology, and they are close to unfixable afterwards without rewriting."));
add(P("The pack is therefore written first, serially, by hand. It is small — roughly eight thousand words — and it is the only stage of this run that cannot be parallelised."));

add(H2("3.2 The eight canon artefacts"));
add(TBL(["ID","Artefact","Contents"],[
  ["C1","The grid, final","Resolution of D1. The two-by-three grid with all six cells named and defined, the design rules restated against it, the prohibited cells identified as prohibited, and one worked classification from each of the three sandboxes. Quoted verbatim wherever a volume needs it."],
  ["C2","Evidence-grading protocol, final","The A-to-D table in its final wording, plus the claim-annotation format every volume must use: grade, date, setting, conflict note, review date. Three worked annotations at Grade A, B and C. Extracted from SIE 601 unit 3 and frozen so that all eight volumes quote one text."],
  ["C3","Seed bibliography","The thirty sources from the existing documents, with stable keys, fixed grades, fixed settings and fixed dates. This is the floor of the evidence base, not its ceiling — see Part 4."],
  ["C4","Term bank","Roughly sixty terms of art with one-line definitions and banned alternatives. Authored in English for an international readership; the bilingual register named in the syllabus apparatus remains a programme-local deliverable and is out of scope for the volumes themselves — including the three names the handover prohibits. Covers boundary specification, invariant catalogue, authority matrix, deterministic floor, probabilistic ceiling, propose-then-commit, blast radius, system of record, retrofit studio, and the rest."],
  ["C5","Sandbox specification","Resolution of D5. Schemas for the school, the small-business ERP and the clinic, with the seeded pathologies, and the four or five scenarios that recur across volumes — the grade amendment, the attendance-to-ledger fee posting, the invoice line classification, the encounter summary, the guardian attendance query."],
  ["C6","House style sheet","British spelling, matching the source documents. The register of the three documents, which is austere, declarative and free of hype, and which the volumes should match. Chapter template. Unit-to-chapter mapping including the resolution of D2. Length targets. Required hedging for Grade C and D claims. The rule separating method in chapters from dated numbers in appendices. The prohibition list from Part 2.4."],
  ["C7","Level 7 and practitioner rubric","What makes a chapter postgraduate rather than undergraduate exposition, and what makes it usable by a practising engineer rather than only by a student, operationalised as checkable properties. See Part 5."],
  ["C8","Cross-reference map","Which volume owns which concept, and the permitted form of a cross-reference: by concept name and unit number, never by chapter or page. This is what makes simultaneous authoring of all ten volumes safe — no volume needs to know another's final pagination."],
  ["C9","Section schema","Resolution of the web-course requirement. The front-matter fields every section carries, their formats, the stable identifier scheme, and the prerequisite-graph convention. Machine-readable, because the online build is automatic or it does not happen."],
  ["C10","Artefact specification","The ten artefact kinds, the required form of each — blank, worked example, usage note, version, owner role, downstream links — and the chaining map showing which artefact feeds which."],
  ["C11","The inheritance spectrum","Resolution of D7. The six inherited constraints, how an engagement is placed on the spectrum, the claim that boundary doctrine is invariant across it while ground-truth acquisition is not, and the explicit statement that where the method genuinely changes is an open empirical question. Quoted verbatim wherever a volume needs it, exactly as C1 is."],
], [520, 2180, 6660]));

// ---------- PART 4 ----------
add(H1("Part 4 — The research architecture"));
add(P("Every volume is to be a researched work, referenced throughout, current to the week it is written, and worth money to a practitioner. That requirement changes the run's shape, and changes it for the better."));

add(H2("4.1 Research is a separate wave, not part of writing"));
add(P("The obvious design — give each authoring agent the ability to search, and let it research as it writes — is the wrong one, for four reasons."));
add(BL("Overlap. The eight courses share most of their evidence base. The METR trial is load-bearing in both SIE 605 and SIE 617; the EU AI Act timetable appears in 601, 611 and 615; the quantisation and break-even literature is shared between 605 and 613; the OWASP agentic taxonomy sits in 607, 611 and 615. Ten agents researching independently would fetch the same primaries eight times over and reach eight slightly different readings of each."));
add(BL("Inconsistent grading. The programme's whole apparatus is that a claim carries a grade. If eight agents each grade the McKinsey survey independently, the volumes will disagree about the grade of the single most important number in the programme's rationale. A grade must be assigned once and used everywhere."));
add(BL("Interleaving degrades both tasks. An agent that stops mid-chapter to search produces worse prose and shallower research than one doing either task with its whole attention. It also makes the long pole longer, because research latency lands inside the writing window."));
add(BL("Nothing can be checked before it is committed to. Research findings produced as a by-product of writing arrive already embedded in prose. Produced as a standalone ledger, they can be merged, de-duplicated, graded once, cross-checked for conflicts, and corrected — before a single chapter is written against them."));
add(SP(140));
add(P("So: three waves of ten. A research wave that produces evidence ledgers, a merge that turns ten ledgers into one evidence base, a writing wave that writes against it, and a verification wave that checks the result against both the canon and the ledger.", {b:true}));

add(H2("4.2 What a research agent produces"));
add(P("One graded evidence ledger per volume. Not prose — a structured register, because its purpose is to be merged and checked rather than read."));
add(SP(100));
add(TBL(["Field","Content"],[
  ["Key","Stable citation key, assigned in the merge. Volumes cite keys, never bare URLs or author-year."],
  ["Claim","The claim in one sentence, stated as narrowly as the source actually supports — not as the source's abstract or press release states it."],
  ["Source","Full citation, and the URL fetched."],
  ["Primary or secondary","Whether the agent read the primary text or a report of it. A secondary reading is recorded as secondary and cannot carry a grade above C."],
  ["Grade","A to D, per C2, with the reason the grade was assigned."],
  ["Setting","The population, sample size, date, and conditions under which it was measured. The programme's doctrine is that a claim without its setting is not a claim."],
  ["Date and review date","Publication date, access date, and the review date implied by the grade."],
  ["Conflicts","Other sources in the ledger that disagree, named. Conflicts are an asset in this programme, not a problem to resolve — the syllabus teaches several of them deliberately."],
  ["Courses","Which volumes the claim serves, so the merge can see the overlap."],
], [2100, 7260]));
add(SP(140));
add(P("Each research agent has three standing tasks beyond general currency work:"));
add(NL("Close its course's Appendix C open items. These are named per course and are the reason this wave exists. SIE 603's SOX, FERPA, HIPAA, ISO 15489 and FHIR audit primaries; SIE 605's LLM-as-judge validity literature; SIE 611's NIST AI RMF, ISO/IEC 42001 and 23894; SIE 615's MITRE ATLAS coverage and agent-identity standards; SIE 617's METR follow-up and the junior-engineer skill-formation trial. Where a primary cannot be obtained, that is recorded as a finding — the gap stays visible, which is what the programme's doctrine requires.", 2));
add(NL("Verify the existing thirty. The seed bibliography carries claims that were, by the handover's own admission, not all re-fetched. Several of the most-cited numbers in the programme come from secondary reports of primary research. Each is to be traced to its primary and either confirmed, re-graded, or flagged.", 2));
add(NL("Build the case dossiers for its own area, to the standard in Part 5. This is now the larger half of the research brief. The sources that document operational systems properly are not technology sources: audit offices, data-protection authorities, public inquiries, financial and sector regulators, and court records describe real systems in more technical detail, and under far more stringent verification, than any engineering blog. Those are searched first; vendor material last, and only as grading fodder.", 2));
add(NL("Hunt folklore in its own area. The handover already names one instance — the unsubstantiated claim about the share of pull requests opened by agents — and treats it as a teaching example. Each research agent looks for the equivalent in its own subject and returns it with the evidence that it is folklore. These are among the most valuable pages in a professional volume, because they are what a practitioner cannot easily establish alone.", 2));

add(H2("4.3 The citation rule, revised"));
add(P("The earlier draft of this plan forbade authoring agents from introducing any citation, on the grounds that a plausible citation is cheap for a language model to produce and the programme exists to stop exactly that. The research wave makes a better rule available, and the prohibition is replaced rather than relaxed."));
add(SP(100));
add(P("Four rules, binding:", {b:true}));
add(NL("A writing agent may cite only the merged evidence base and the seed bibliography. It performs no research of its own. If a chapter needs a claim that is not in the base, the agent writes the claim, marks it with the reserved open-item token, and moves on. It does not produce a citation to fill the hole.", 3));
add(NL("Every ledger entry was fetched. A research agent records only what it retrieved and read. A source it could not reach is recorded as unreachable, with what was sought — never as a citation.", 3));
add(NL("Every substantive claim in every chapter carries its grade inline, in the C2 format, with its setting. A chapter with ungraded substantive claims is returned. This is the programme's own doctrine applied to its own textbooks.", 3));
add(NL("Grade C and D claims are hedged in the required form and never upgraded by phrasing. This is the most likely single defect in the run: a Grade C forecast appearing as a statement of fact because the sentence read better that way. Verification checks it claim by claim against the ledger.", 3));
add(SP(120));
add(P("The reserved open-item token is a fixed string, so that every instance across ten volumes can be found mechanically rather than by reading, and reconciled in one pass.", {size:21, i:true}));

// ---------- PART 5 ----------
add(H1("Part 5 — Case evidence: says who?"));
add(P("Every volume is to be grounded in documented real practice rather than in asserted general claims. This is the most demanding requirement in the run and the one most likely to be met dishonestly if it is not specified precisely, so it is specified precisely."));

add(H2("5.1 The trigger: what needs a case"));
add(P("A case is required wherever the text makes a claim about practice — that a tool or technique should be used, that an approach works, that doing one thing produces another. The test is simple and the verification agent applies it literally:"));
add(SP(100));
add(P("If a practitioner reading the sentence could reasonably answer “says who?”, the sentence needs a case.", {b:true, size:24, align:AlignmentType.CENTER}));
add(SP(100));
add(P("So these need one, every time:"));
add(BL("A recommendation. “Enforce entitlements at query time under the end user's identity.” Who does this, and what happened when they did?"));
add(BL("A tool or technique claim. “Constrained decoding drives format violation to zero.” Where has that been done, at what scale, with what residual?"));
add(BL("A causal claim. “Propose-then-commit contains an injection to a draft record.” Has anyone had that tested in anger?"));
add(BL("A pattern or architecture presented as sound. Someone has built it. Say who, and how it went."));
add(BL("A warning. “Approval queues go unserviced under volume.” Same standard: a documented instance, not an intuition."));
add(SP(120));
add(P("These do not need one: definitions, taxonomy, the text of a law or standard, arithmetic, and an argument that stands on its own logic. A chapter is not improved by bolting an anecdote to a definition, and the density count excludes such passages rather than forcing them."));

add(H2("5.2 Density and distribution"));
add(P("Fifty cases per volume is the floor, not the target. The target is sixty, and the distribution matters as much as the count: fifty cases with half of them in three chapters is a book with three good chapters."));
add(SP(100));
add(TBL(["Rule","Value"],[
  ["Floor, per volume","50 cases. A volume below fifty does not converge."],
  ["Target, per volume","60, which at thirty-five to forty thousand words is a case about every six hundred words of claim-bearing text."],
  ["Floor, per chapter","4. No chapter in any volume carries fewer. This is the evenness condition and it is checked chapter by chapter, not on the volume average."],
  ["Target, per chapter","5."],
  ["Ceiling, per chapter","8. A chapter above this is hoarding evidence that the thin chapters need, and it usually means the author found one rich seam and stopped looking."],
  ["Local rule","No stretch of more than seven hundred words of claim-bearing body text without a case. Catches the gaps that a per-chapter count hides."],
  ["Reuse within a volume","A case appears at most twice, in different chapters, drawing a different aspect. Fifty placements built from twenty recycled cases is not a dense book and will not pass."],
  ["Reuse across the programme","At most six volumes. Different readerships, so the repetition costs nothing, and the research economics depend on it."],
], [2400, 6960]));
add(SP(140));
add(P("The arithmetic: a floor of fifty placements at no more than two uses per case means at least twenty-five distinct cases in every volume, and in practice thirty to forty. Across ten volumes, with sharing, the programme needs roughly two hundred to two hundred and forty distinct cases — which is what the case wave in Part 8.2 is sized for."));

add(H2("5.3 Currency"));
add(P("A case that is five years old supporting a claim about current practice is not evidence, it is nostalgia. But a flat recency rule would gut SIE 603, where the best cases are structural and do not age. So currency is tiered by what the case is being asked to support."));
add(SP(100));
add(TBL(["What the case supports","Currency rule"],[
  ["Current practice, tooling, technique, cost, model behaviour, or anything the reader might act on this quarter","Within 24 months of writing. No exceptions, no anchors, no structural defence. If the only instance is older, the claim is not about current practice and must be rewritten as history or dropped."],
  ["A pattern or architecture presented as sound","Within 36 months, or older with a current instance alongside it showing the pattern is still in use."],
  ["A structural invariant — transaction integrity, authority over a record, audit evidence, migration discipline, blast radius","No limit. Flagged as structural in the case record, with a sentence in the text saying why its age does not weaken it."],
], [3000, 6360]));
add(SP(140));
add(P("Per volume, as a convergence condition: at least sixty per cent of cases dated within 24 months, at least eighty per cent within 48 months, and the remainder structural only. Per chapter, at least half the chapter's cases within 24 months — so that no chapter is carried entirely by old material while the volume average looks healthy.", {b:true}));
add(SP(120));
add(P("Every case carries three dates: when the work described happened, when the documenting record was published, and when it was accessed in this run. The first is the one that governs currency, and it is the one most often missing from the source — a 2026 write-up of a 2021 migration is a 2021 case.", {size:21}));

add(H2("5.4 What counts: practice evidence"));
add(P("These are the tiers for a claim that something works. They map onto the programme's own grades."));
add(SP(100));
add(TBL(["Tier","What it is","Grade","Supports a practice claim?"],[
  ["P1","Measured deployment. An organisation implemented it and published numbers — before and after, error rates, cost, latency, defect counts, adoption. Named, or anonymised with the setting described.","B","Yes. The strongest practice evidence that exists in this field."],
  ["P2","Documented implementation. A named organisation's technical account with enough detail to follow the approach: the architecture, the decisions, what broke, what they changed. Numbers welcome but not required. Engineering accounts, conference talks with substance, published post-implementation reviews, open-source project records and their issue histories.","B / C","Yes."],
  ["P3","Widely reported practice. The approach is attested independently by several organisations or practitioners, none of them rigorous alone, but corroborating. Requires at least three independent attestations, each named and dated — not one account and two sites quoting it.","C","Yes, labelled as practice consensus rather than measurement. This is the tier that carries the long tail, and it is legitimate precisely because it is labelled."],
  ["P4","Single vendor or marketing account. A customer story, a press release, a product page.","D","No. Appears only as material for a grading exercise, labelled as such."],
  ["P5","Constructed. Demonstrated on the sandbox systems and explicitly labelled as constructed.","—","No. It is a worked example, not evidence that anything works in production."],
], [760, 4000, 840, 3760]));
add(SP(140));
add(P("P3 is the practical workhorse and it is where most of the honesty risk sits. “Widely reported” is a real category and the programme should use it — but three independent attestations is the floor, and three sites repeating one original is one attestation, not three. The research wave records the chain for every P3 case so that verification can check it.", {b:true}));

add(H2("5.5 What counts: failure evidence"));
add(P("A smaller, separate track. The volumes do need failure cases — SIE 603, 615 and 617 teach failure modes directly — but failure is no longer the organising principle, and the sourcing standard differs because failures are documented by different institutions."));
add(SP(100));
add(TBL(["Tier","What it is","Grade"],[
  ["F1","Adjudicated or audited record. Public inquiry, regulator or data-protection decision, national audit office report, mandatory incident disclosure. Rare, slow to read, and unanswerable when it exists.","A / B"],
  ["F2","Published post-incident account. The organisation's own write-up, or an independent review, with the mechanism described.","B / C"],
  ["F3","Widely reported incident. Several independent accounts of the same event, each named and dated. Same floor as P3.","C"],
], [760, 7000, 1600]));
add(SP(140));
add(P("A handful of failures are documented well enough and are structural enough to recur across volumes — a core-banking migration that failed at cutover, a deployment error that produced catastrophic loss within the hour, an accounting system whose records were wrong and were relied on anyway. These are worth researching exhaustively once, as failure anchors, because they teach transaction integrity, blast radius, reversal and audit evidence better than any constructed example and they do not age. Several predate current AI, which is the point: the field's own claim is that these systems fail at integration, authority and control rather than at model quality."));

add(H2("5.6 The hard condition, stated"));
add(NL("Every practice claim in every volume rests on at least one case at P1, P2 or P3. Every warning rests on P1 to P3 or F1 to F3."));
add(NL("Tier 4 material never supports a claim anywhere in the programme. Where it appears, it appears as something for the reader to grade."));
add(NL("A P3 or F3 case carries its attestations — at least three, named and dated, with the chain recorded so that a single original repeated three times is caught."));
add(NL("A constructed example never substitutes silently for a case. A section that uses one states in the text that no documented instance was found, and what was searched for."));
add(NL("Every case carries: tier, the organisation named or the source's stated reason for anonymity, the date of the work described, the documenting source, and the date that source was accessed."));
add(SP(140));
add(P("The reason for rule 4 is worth stating plainly. A requirement to produce a real example every six hundred words, imposed on a tool that can produce a plausible one at no cost, is an instruction to fabricate unless the escape route is explicit and respectable. Making “no documented instance was found, and this is what was searched for” a compliant and creditable outcome is what prevents that. Verification treats an unlabelled constructed case as a hard fail on the same footing as an invented citation.", {b:true}));

add(H2("5.7 Where the practice evidence actually is"));
add(P("Pointed at the right sources this is an abundant evidence base, not a scarce one — which is why the schedule in Part 8 is shorter than it would be for adjudicated record alone."));
add(BL("Engineering accounts from organisations running these systems: platform teams, data teams, internal tooling groups. Richest source for P2, and the one where enough detail survives to follow the approach."));
add(BL("Conference talks with substance — practitioner tracks rather than keynotes — where the numbers and the things that went wrong usually appear in the second half."));
add(BL("Open-source project records: issue threads, design documents, migration notes, post-mortems. An unusually honest form of documented practice, because the arguments are preserved."));
add(BL("Published implementation and post-implementation reviews, particularly in public-sector and health settings where publication is often required."));
add(BL("Sector and professional bodies, user groups and implementer communities for the incumbent systems — ERP, student information, clinical — which document retrofit practice that never reaches technology media."));
add(BL("Academic field studies and industry surveys with disclosed method, for the claims where someone has actually measured."));
add(BL("For failure evidence specifically: audit offices, data-protection authorities, public inquiries and sector regulators, which describe operational systems in more technical detail, and under far more stringent verification, than any engineering account."));

add(H2("5.8 Where this will be hard, named in advance"));
add(BL("SIE 607. The programme's own documents record that no peer-reviewed measurement of permission-aware retrieval leakage, retrieval-evaluation methodology or data-contract outcomes was located. Expect P2 and P3 to carry almost everything here, with the gap stated in the text. This is consistent with the course's existing design, which is built around that absence."));
add(BL("SIE 605. Measurement practice is mostly unpublished; what is published is benchmark results rather than accounts of anyone measuring their own system. Expect a higher proportion of P3 and of labelled constructed examples than elsewhere."));
add(BL("Anything touching the most recent twelve months. Practice gets documented eighteen months after it is adopted. Where the volume describes current practice it says how well attested it is, and a thinly attested practice is taught as thinly attested rather than smoothed into doctrine."));

add(H2("5.9 Every chapter yields an artefact"));
add(P("The distinction between a textbook chapter and a professional one is that the professional chapter leaves the reader holding something they can use on Monday. Each of the twelve chapters in each volume produces at least one of the following, fully worked rather than described:"));
add(BL("A template or specimen document — an authority matrix, a data contract, a boundary specification section, a topology decision record, a verification dossier, rules of engagement, an incident report."));
add(BL("A decision table or procedure — the verification standard keyed to the grid cells, the topology decision procedure, the review-protocol selector keyed to consequence."));
add(BL("A checklist an engineer can run against a real system — the invariant review, the entitlement walk-through, the pre-grant reversal test."));
add(BL("A worked example carried end to end on one of the three sandbox systems, with the actual tables, the actual failure and the actual numbers."));
add(SP(140));
add(P("The artefacts are collected into an appendix per volume as well as appearing in place, so that the volume doubles as a practitioner's toolkit. This is cheap to do while writing and effectively impossible to retrofit."));

add(H2("5.10 What professional value means here, specifically"));
add(BL("Current practice distinguished from doctrine, explicitly. A practitioner's first question about any claim in this subject is how old it is. Every chapter separates what is invariant from what is current as at the month of writing, and the current material carries its date and its review date in the text, not in a preface."));
add(BL("The conflicts taught as conflicts. The break-even literature on self-hosting disagrees with itself by a factor of twenty, and the AI-assisted-development trials disagree in sign. A volume that picks a side is worth less than one that explains why the settings differ and gives the reader the procedure for deciding their own case. The syllabus already understands this; the volumes must not smooth it away."));
add(BL("The failure modes named and attributed. A practitioner buys a book for the things that went wrong, which they cannot learn safely any other way. Each volume carries the characteristic failures of its area, with the mechanism, the signal and the cost."));
add(BL("Applicable wherever the reader practises. Examples, regimes and obligations drawn from more than one jurisdiction; no assumption about where the reader works or which regulator they answer to; cost figures given with their currency, their date and the method for recomputing them locally."));
add(BL("Honest limits. Where the evidence stops, the volume says so. This is both the programme's doctrine and, for a professional reader, the thing that makes the rest of the book trustworthy."));
add(BL("No padding. The register of the three source documents is austere and declarative, and it is the right register. A volume written at that pitch is shorter and worth more than one written at textbook length."));

// ---------- PART 6 ----------
add(H1("Part 6 — Artefacts"));
add(P("The artefacts are probably the most commercially valuable thing the run produces and they are the cheapest to make, because the volume is writing them anyway. The earlier draft asked for one per chapter. That was too modest."));

add(H2("6.1 The quota"));
add(TBL(["Rule","Value"],[
  ["Floor, per chapter","2. At least one of the two is usable without modification — a form, a template, a checklist — rather than a thing the reader must first build."],
  ["Target, per chapter","2 to 3."],
  ["Floor, per volume","26."],
  ["Flagship, per volume","1. A substantial instrument that could be sold or published on its own. Named in Part 2.3 for the four volumes that need lifting; chosen during authoring for the rest."],
  ["Programme total","Roughly 280, of which ten are flagships."],
  ["Variety","No chapter ships two artefacts of the same kind. A volume of twenty-six checklists is not a toolkit."],
], [1900, 7460]));

add(H2("6.2 The kinds"));
add(P("Named so that agents do not default to producing checklists, which is what they do when left to choose."));
add(TBL(["Kind","What it is"],[
  ["Template or specimen","A blank the reader fills in, plus a completed worked example. Authority matrix, data contract, boundary specification section, topology decision record, verification dossier, rules of engagement, incident report."],
  ["Decision table","Inputs down the side, decision across the top. The verification standard keyed to grid cells; the review-protocol selector keyed to consequence; the topology decision procedure."],
  ["Checklist","Run against a real system in an hour or less. Invariant review, entitlement walk-through, pre-grant reversal test, migration-rehearsal checklist."],
  ["Measurement protocol","A procedure that yields a number, with its method, its sampling, its confidence treatment and its reporting format. The leakage protocol; the error-rate protocol; the energy-per-task protocol."],
  ["Test or regression suite","Executable or specifiable. The entitlement regression suite; the property-based invariant suite; the seeded-defect bank."],
  ["Calculation model","A working model with its assumptions exposed and its sensitivities named. The TCO model; the error budget; the energy and lifecycle calculator."],
  ["Rubric or scoring guide","For assessing work, including the reader's own. Boundary specification rubric; verification dossier rubric; evidence-grading worksheet."],
  ["Interview or discovery guide","Questions to ask a named role, with what a bad answer sounds like. The legacy archaeology interview; the stakeholder and consequence interview."],
  ["Failure catalogue","Named failure modes with mechanism, early signal and cost. Defect classes in machine-authored code; retrieval failure modes; topology failure modes."],
  ["Clause set","Contract and procurement language. Acceptance criteria for a stochastic component; deprecation notice terms; data residency and egress clauses."],
], [1900, 7460]));

add(H2("6.3 Every artefact's required form"));
add(BL("A blank, and a worked example filled in against one of the three sandbox systems. An artefact shipped only as a worked example is a figure; one shipped only as a blank is homework."));
add(BL("A one-paragraph statement of when to use it and when not to."));
add(BL("Its own version number and date, independent of the volume, so it can be revised and redistributed without reissuing the book."));
add(BL("A named owner role — who in an organisation fills this in, and who signs it."));
add(BL("Where it feeds another artefact, the link stated. The error budget feeds the boundary specification; the invariant catalogue feeds the property suite; the authority matrix feeds the entitlement regression suite. The chain is the thing that makes a toolkit rather than a pile."));

add(H2("6.4 The Field Kit"));
add(P("An eleventh deliverable, compiled rather than authored: every artefact in the programme in one standalone document, organised by the engagement sequence rather than by volume — discovery, then boundary, then build, then verification, then handover."));
add(P("This is the piece a practitioner would buy who would never buy a textbook, and it costs almost nothing extra because the volumes produce its contents under the quota above. It is also the most effective way to propagate the field: a form that people adopt spreads faster than a book people cite, and adoption of the boundary specification form is what would eventually generate the evidence that lifts the framework above Grade C."));
add(SP(120));
add(P("Compiled at the end of the run, after verification, so that it carries only artefacts from converged volumes.", {size:21, i:true}));

// ---------- PART 7 ----------
add(H1("Part 7 — Section structure and the online course"));
add(P("Each volume is written so that it decomposes, without rework, into an interactive online course. The unit of that course is the section, and the section is designed as a web page from the start rather than cut out of running prose afterwards."));

add(H2("7.1 The hierarchy"));
add(TBL(["Level","What it is","Size"],[
  ["Volume","One course. Twelve chapters.","35,000 to 55,000 words"],
  ["Chapter","One syllabus unit. One week of the course. Four to seven sections.","3,000 to 4,500 words"],
  ["Section","One web page. One idea, carried to a conclusion, with at least one case and ending in a question block. Readable in eight to twelve minutes.","500 to 900 words"],
], [1300, 6300, 1760]));
add(SP(140));
add(P("Roughly sixty sections a volume and six hundred across the programme: a complete online curriculum, not a book with a website attached."));

add(H2("7.2 What every section carries"));
add(P("A front-matter block, machine-readable, so the web build is automatic rather than an editorial project:"));
add(BL("Identifier and title. Stable, so links do not break when the volume is revised."));
add(BL("Estimated reading time, and estimated time including the question block."));
add(BL("Prerequisite sections, by identifier — which is what lets the course enforce a path and lets a reader arriving from search know what they are missing."));
add(BL("The case or cases it uses, by case-base key, with tier."));
add(BL("The artefact it yields, if any."));
add(BL("The learning outcome it serves, by syllabus outcome number."));
add(BL("Its position on the durable-to-perishable scale, with a review date if perishable. A section about current practice carries its expiry where the reader can see it."));

add(H2("7.3 The question block"));
add(P("Every section ends with one. Not a comprehension check — this is a Level 7 programme and its competence is judgement, so the questions are the place that judgement is exercised. Two to four questions per section, drawn from the types below, and never two of the same type in one block."));
add(SP(100));
add(TBL(["Type","What it does","Example shape"],[
  ["Applied","Do this against your own organisation's system, or against the sandbox if you have none. The type that makes the course worth taking rather than reading.","Produce the authority matrix for one record class in a system you have access to. Which roles did you find that nobody had documented?"],
  ["Judgement drill","Place, classify, or grade something, and defend the placement. Trains the discipline's core competence directly and is auto-markable at the placement level while the defence is not.","Here is a function. Place it on both axes. Now here is the error rate. Does your placement change?"],
  ["Discussion","For a cohort or forum. Works only where reasonable practitioners genuinely disagree, which is why it is reserved for the contested material rather than sprinkled.","The break-even studies disagree by a factor of twenty. Your colleague cites the one that supports the decision they already made. What do you say?"],
  ["Case extension","Takes the section's case further than the source went. What would you have done, what evidence would you have wanted, what would have had to be true for the other decision to be right?","Given what the inquiry established, at what point was the reversal path still available, and what would it have cost?"],
  ["Diagnostic","Short, closed, auto-markable. Exists for the online course's progress tracking, not for the book, and is marked as such so the print version can drop it.","Which of these four placements violates the design rules?"],
  ["Evidence drill","Grade a claim, find its setting, identify what it does not establish. The protocol practised rather than described.","Here is a vendor claim with its method section. What does it license you to conclude?"],
], [1300, 3900, 4160]));
add(SP(140));
add(P("Model answers go in the instructor apparatus rather than in the section, except for diagnostics, which carry theirs inline. Applied and discussion questions get an assessment note instead — what a good answer contains — because they have no single right answer and pretending otherwise would teach the wrong thing."));

add(H2("7.4 Why this is cheap now and expensive later"));
add(BL("Prose written as continuous argument does not cut into pages. It has to be rewritten, and rewriting sixty sections a volume is more work than writing them that way."));
add(BL("The front-matter metadata cannot be reconstructed afterwards without re-reading everything, particularly the prerequisite graph and the outcome mapping."));
add(BL("Question blocks written alongside the material they test are better than question blocks written later against a finished text, because the author still remembers which step was the hard one."));
add(BL("The print and web versions stay one source. A section is a page online and a sub-heading in the bound volume; only the diagnostics differ, and they are flagged for that reason."));

// ---------- PART 6 ----------
add(H1("Part 8 — The run"));
add(H2("8.1 Ten slots"));
add(P("Eight course volumes, the field monograph, and the submission document. The order of the eight is the author's own and is kept — it exists for stated reasons and those reasons are good ones. With the canon pack and the merged evidence base owning everything shared, the volumes no longer need to be written in dependency order, and all ten can be written at once."));
add(SP(100));
add(TBL(["Slot","Deliverable","Research emphasis"],[
  ["1","SIE 611 — The Determinism Boundary","The obligation structure common to automated-decision regimes, then instances: NIST AI RMF 1.0 and its GenAI profile, ISO/IEC 42001 and 23894, and the EU AI Act Articles 14, 27 and 50 with Regulation 2026/1744 — all from primaries. At least two further jurisdictions worked, so the mapping method has instances rather than one example. OWASP excessive agency; current published boundary and human-oversight patterns."],
  ["2","SIE 601 — Foundations","Re-verification of the failure evidence to primaries — MIT NANDA, Gartner, McKinsey, DORA; current role definitions and the conflicting hiring data; professional codes; engagement contracting practice."],
  ["3","SIE 603 — Anatomy of Systems of Record","The international anchors first: ISO 15489 and HL7 FHIR AuditEvent and Provenance. Then the obligation classes, with instances from at least three jurisdictions — SOX s.404 and ICFR, FERPA 34 CFR Part 99 and the HIPAA Security Rule audit controls as the US set, with equivalents sought elsewhere. Bitemporal modelling literature; erasure against immutability practice."],
  ["4","SIE 617 — AI-Directed Construction","METR trial and its follow-up, the Copilot RCT, the Management Science multi-firm RCTs, DORA 2025 — all to primaries. Skill-formation evidence. Current verification and review practice for machine-authored code."],
  ["5","Volume 0 — the field monograph","The comparative programme landscape, verified: the four named programmes plus Johns Hopkins, Northeastern, CMU, Stanford, MIT, ETH and UK and EU equivalents. Employer-outcome data if any exists. The gap claim tested rather than asserted."],
  ["6","SIE 605 — Language Models as Engineering Components","LLM-as-judge validity literature — position and verbosity bias, agreement with human raters. Non-English evaluation across several language families, with the Arabic set (BALSAM, the benchmark survey, AraDiCE) as the extended worked case because its documented gaps are the most specific. Calibration literature. Constrained-decoding and schema-conformance practice. Current inference price and capability curves."],
  ["7","SIE 613 — Deployment Topologies","The break-even studies and their disagreement, to primaries. Quantisation recovery measurements. Edge and NPU measurements. MLPerf Tiny. Energy, water and embodied-carbon measurement. E-waste data. Serving-architecture literature. Data-residency and cross-border transfer constraints across several regimes, treated as a constraint class rather than one region's rules."],
  ["8","SIE 615 — Security, Identity and Adversarial Exposure","MITRE ATLAS technique coverage; OWASP Top 10 for Agentic Applications 2026; MCPTox and tool-poisoning measurements; secrets-sprawl data; agent-identity standards; published red-team result sets and incident reports."],
  ["9","SIE 607 — Data Contracts and Retrieval","The thinnest area in the programme. Search specifically for any peer-reviewed measurement of permission-aware retrieval leakage, retrieval-evaluation methodology or data-contract outcomes — and if none exists, establish that rigorously, because the course is built on that absence and the absence must be evidenced rather than assumed."],
  ["11","The Field Kit. Compiled after verification from the converged volumes, organised by engagement sequence rather than by volume. No authoring agent; assembled."],
  ["10","Accreditation rationale and comparative positioning","Credit frameworks across the systems the programme might be submitted into — QAA and Bologna, the US credit hour and regional accreditation, and at least one further system — so the structure is shown to map rather than asserted to. ABET and AACSB; NAAB and ATS requirements behind the three-year professional master's precedents; pedagogy evidence for case, studio and project methods; the comparative table against the named programmes."],
], [760, 2800, 5800]));

add(H2("8.2 Three waves of ten"));
add(TBL(["Wave","Agents","Output per agent","Purpose"],[
  ["Research — evidence","10","A graded evidence ledger of roughly forty to sixty entries, every one fetched; the course's Appendix C items closed or evidenced as unclosable; a folklore register.","Build the evidence base once, correctly, before anything is written against it."],
  ["Research — cases","8","Full dossiers for its case family, to the Part 5 standard: tier, organisation, dates, source, access date, and the aspects each case can be made to teach. Anchor cases researched exhaustively.","Build the case base once. Eight agents by case family rather than ten by course, because cases cross courses and the families are where the sources live."],
  ["Writing","10","Twelve chapters; the laboratory manual; the assessment bank with three variants of the secure instrument; the artefact appendix; a register of open-item tokens emitted.","Write the volume against the canon pack and the merged evidence base. No research."],
  ["Verification","10","A findings report per volume, with hard fails itemised.","Check the text against the canon and the ledger, not against the author's intention."],
], [1500, 820, 3500, 3540]));
add(SP(140));
add(P("Thirty-eight agent invocations plus two serial stages, and a partial return cycle on top. That is a substantial burn, and it is the right place to put it: the verification wave in particular is closer to the point of this project than an eleventh volume would be, because the discipline being proposed exists to stop confident assertion of unverified claims, and confident assertion of unverified claims is the default failure mode of the tool writing it.", {size:21}));

add(H2("8.3 What each writing agent is given"));
add(P("The brief is the agent's only context, so it carries everything."));
add(BL("The full canon pack, C1 to C11, verbatim."));
add(BL("The merged evidence base, filtered to the entries its course needs, plus the seed bibliography."));
add(BL("The course's complete syllabus entry — purpose, rationale, all learning outcomes, all twelve units, methodology, laboratory programme, assignments, assessment table, secure element, evidence base, development note."));
add(BL("The Part 2 additions assigned to that course, with the reason each matters, since an agent that does not understand why an addition is there will write it as filler."));
add(BL("The conventions from handover Part 0.4, the Part 2.4 prohibition list, and the Part 5 professional-value standard."));
add(BL("Its deliverables: twelve chapters of four to seven sections each, every section with front matter and a question block; at least twenty-six artefacts of six or more kinds, one of them the flagship; the laboratory manual; the assessment bank with three variants of the secure instrument and the open briefs; and the open-item register."));
add(BL("Instruction to write section by section and append as it goes, rather than planning the whole volume first. The section is the natural work unit now and it is also how the tool limit inside a long agent run is avoided."));

add(H2("8.4 Case load per volume"));
add(P("Listed per volume rather than by group, because the case families differ sharply and the research wave is briefed from this table. Cases is the floor each volume must reach under condition B2; Distinct is how many separate cases that implies once intra-volume reuse is capped at two under B6."));
add(SP(100));
add(TBL(["Volume","Principal case families","Distinct","Cases"],[
  ["SIE 601 Foundations","Failure and value evidence across sectors; practitioner role and accountability; duty of care and refusal; engagement and contracting practice.","30 to 38","55"],
  ["SIE 603 Systems of Record","Ledger and ERP integrity; student records and grade amendment; clinical records; entitlements; retention and audit; migration. Carries the most structural cases, so the 24-month quota binds here rather than the floor.","35 to 42","60"],
  ["SIE 605 Language Models as Components","Measurement and evaluation practice; non-English and multilingual deployment; benchmark and vendor claims as grading material. Thinnest base — see Part 5.8.","28 to 34","50"],
  ["SIE 607 Data Contracts and Retrieval","Entitlement-aware retrieval implementations; identity propagation; improper access and confused-deputy incidents; provenance. Hardest volume — see Part 5.8.","28 to 34","50"],
  ["SIE 611 The Determinism Boundary","All families. Propose-then-commit implementations; authority over entitlement-affecting decisions; human-oversight design; audit evidence and reversal.","38 to 45","65"],
  ["SIE 613 Deployment Topologies","Serving and deployment practice; cost and capacity decisions with published numbers; quantisation and edge measurement; residency; energy and lifecycle.","32 to 40","60"],
  ["SIE 615 Security and Adversarial Exposure","Attacks on tool-using and agentic systems; identity and privilege design; secrets handling; supply chain; insider misuse; incident response practice.","35 to 42","60"],
  ["SIE 617 AI-Directed Construction","Spec-first and delegated-construction practice; review protocols; migration and rollback rehearsal; defect classes; productivity measurement.","32 to 40","60"],
  ["Volume 0 The field monograph","The strongest cases in the programme, read for the argument rather than for instruction. The gap claim tested against the comparative landscape.","30 to 38","50"],
  ["Accreditation rationale","Comparable programmes and their published curricula; accreditation precedents; credit frameworks across systems.","20 to 26","30"],
], [1700, 4760, 1100, 1800]));
add(SP(140));
add(P("Five hundred and forty placements against roughly two hundred and twenty distinct cases. The accreditation document is the one exception to the fifty floor: it is thirty pages rather than a volume, and its cases are programmes rather than deployments.", {size:21}));
add(SP(140));


add(H2("8.5 Verification"));
add(P("One verification agent per volume, given the volume, the canon pack, the merged evidence base and the case base — but not the authoring brief, so that it checks the text rather than the intention behind it. The gate list is Part 7: forty-three conditions in seven groups, with hard fails on evidence integrity, case evidence and honesty."));

add(H2("8.6 Binding and delivery"));
add(P("Each volume is bound as one continuous Word file, appended chapter by chapter as it is written, so that a volume is always a single readable document rather than a folder of fragments. Per-chapter files ship alongside as extras, not instead. Every volume also appends to a single programme compendium, so that the whole Year 1 corpus exists as one continuous file as well — the compendium is the bound book and the ten volumes are its parts."));
add(P("Each turn delivers one archive containing the compendium as it stands, every volume, every chapter file, the apparatus, the canon pack, the merged evidence base, the open-item register, the verification reports, and an updated handover carrying the run's state forward. One link, everything in it, so that an interrupted session loses nothing."));

// ---------- PART 7 ----------
add(H1("Part 9 — Convergence conditions"));
add(P("A volume is not finished when it is written. It is finished when it passes every condition below. These are checked by the verification agent against the canon pack, the merged evidence base and the case base — never against the authoring brief, so that the check is of the text rather than of the intention behind it."));
add(P("Forty-three conditions in seven groups. A hard fail returns the volume for targeted rewrite of the failing sections. A return is a defect to be corrected. A fix in place is corrected by the verification agent directly.", {b:true}));

add(H2("9.1 Group A — Evidence integrity"));
add(TBL(["","Condition","Disposition"],[
  ["A1","Every citation resolves to a key in the merged evidence base or the case base. Anything else is an invention, without exception and without benefit of the doubt.","Hard fail"],
  ["A2","Every substantive claim carries its grade, its date and the setting it was measured in, in the C2 format.","Hard fail"],
  ["A3","No claim is stated more confidently than its grade licenses. Checked claim by claim, not sampled.","Hard fail"],
  ["A4","No Grade D source supports a design claim anywhere in the volume.","Hard fail"],
  ["A5","Every conflict recorded in the evidence base is preserved in the text at the point the claim appears. Conflicts are not resolved silently in favour of the more quotable source.","Hard fail"],
], [420, 6500, 1240]));

add(H2("9.2 Group B — Case evidence"));
add(TBL(["","Condition","Disposition"],[
  ["B1","Trigger: every practice claim, tool or technique claim, causal claim, recommended pattern and warning carries a case, by the says-who test in Part 5.1. Definitions, legal text and self-standing argument are exempt and excluded from the count.","Hard fail"],
  ["B2","Volume floor: at least 50 cases. Counted mechanically.","Hard fail"],
  ["B3","Chapter floor: at least 4 cases in every chapter. Checked chapter by chapter, never on the volume average. This is the evenness condition.","Hard fail"],
  ["B4","Chapter ceiling: no more than 8. A chapter above this is holding evidence the thin chapters need.","Return"],
  ["B5","Local density: no stretch of more than seven hundred words of claim-bearing body text without a case.","Hard fail"],
  ["B6","Reuse within the volume: no case used more than twice, and the two uses in different chapters drawing different aspects. Fifty placements from twenty recycled cases fails here.","Hard fail"],
  ["B7","Currency, volume level: at least 60 per cent of cases dated within 24 months of writing, at least 80 per cent within 48 months, the remainder flagged structural.","Hard fail"],
  ["B8","Currency, chapter level: at least half of every chapter's cases within 24 months. Stops a healthy volume average hiding a chapter built on old material.","Hard fail"],
  ["B9","Currency, claim level: any case supporting a claim about current practice, tooling, cost or model behaviour is within 24 months, with no structural exemption available. If the only instance is older, the claim is rewritten as history or dropped.","Hard fail"],
  ["B10","Every case carries tier, the organisation named or the source's stated reason for anonymity, the date the work described happened, the publication date, the documenting source, and the access date. A 2026 write-up of a 2021 migration is dated 2021.","Hard fail"],
  ["B11","Every chapter contains at least two cases at P1, P2 or F1 — at least two resting on something stronger than corroborated report.","Hard fail"],
  ["B12","Every P3 or F3 case carries at least three independent attestations, named and dated, with the chain recorded. Three sites repeating one original is one attestation; verification checks the chain, not the count.","Hard fail"],
  ["B13","No Tier 4 material supports any claim. Where it appears it is labelled as grading material.","Hard fail"],
  ["B14","Every constructed example is labelled as constructed, with a statement of what was searched for and not found. An unlabelled constructed case is treated as an invented citation.","Hard fail"],
], [420, 6500, 1240]));

add(H2("9.3 Group C — Structural completeness"));
add(TBL(["","Condition","Disposition"],[
  ["C1","Twelve chapters, mapped one to one onto the twelve syllabus units, including the studio or moot-court unit written as a conduct chapter per defect D2.","Return"],
  ["C2","Every learning outcome in the syllabus entry is addressed by at least one chapter, traceably, with the mapping stated.","Return"],
  ["C3","The laboratory manual covers every item in the course's laboratory programme, with seed data, measurement templates and expected result ranges.","Return"],
  ["C4","Assessment bank complete: three variants of the Lane 1 secure instrument, the Lane 2 briefs, and weights matching the syllabus assessment table exactly.","Return"],
  ["C5","Artefacts: at least two per chapter and twenty-six per volume, of at least six distinct kinds, each with blank, worked example, usage note, version, owner role and downstream links. No chapter ships two of the same kind.","Hard fail"],
  ["C6","Flagship artefact present and substantial enough to stand alone.","Return"],
  ["C7","Sections: four to seven per chapter, 500 to 900 words each, each carrying one idea, at least one case and a question block.","Hard fail"],
  ["C8","Section front matter complete and machine-readable: identifier, title, times, prerequisites, case keys, artefact, outcome number, durability and review date.","Hard fail"],
  ["C9","Question blocks: two to four per section, no two of the same type in a block, applied and judgement types present in every chapter. Diagnostics flagged so the print build can drop them.","Hard fail"],
  ["C10","Model answers in the instructor apparatus for closed types; assessment notes rather than answers for applied and discussion types.","Return"],
  ["C11","Open-item register complete and matching every reserved token emitted in the text.","Return"],
], [420, 6500, 1240]));

add(H2("9.4 Group D — Canon conformance"));
add(TBL(["","Condition","Disposition"],[
  ["D1","The six-cell grid used in its C1 form throughout. The phrase “four quadrants” appears nowhere in the programme.","Return"],
  ["D2","Terms of art in their C4 forms; the banned names absent.","Fix in place"],
  ["D3","Every sandbox example resolves to the C5 schemas, with the correct tables and column names.","Fix in place"],
  ["D4","Cross-references by concept and unit number only; no chapter or page references across volumes.","Fix in place"],
  ["D5","Prohibition list observed: no model, vendor, framework or product names in chapter bodies or learning outcomes; no prompting-technique content outside laboratories; no transformer exposition; greenfield confined to SIE 611 unit 11.","Fix in place"],
  ["D6","Method in the chapters, dated numbers in replaceable appendices. A chapter whose argument collapses when a number is updated has failed this.","Return"],
], [420, 6500, 1240]));

add(H2("9.5 Group E — Level and reach"));
add(TBL(["","Condition","Disposition"],[
  ["E1","Meets the C7 Level 7 rubric, chapter by chapter rather than on average.","Return"],
  ["E2","No drift to undergraduate register, which accumulates over long generation and is worst in the later chapters.","Return"],
  ["E3","Jurisdictional reach: regimes and obligations drawn from more than one jurisdiction; no unflagged single-jurisdiction assumption anywhere.","Return"],
  ["E4","Cost, energy and quantity figures carry their currency, their date and the method for recomputing them locally.","Fix in place"],
], [420, 6500, 1240]));

add(H2("9.6 Group F — Honesty"));
add(P("These exist because the programme's distinguishing claim is its honesty about its own evidence, and because a volume that quietly fills its own gaps destroys that claim more effectively than a critic could.", {size:21, i:true}));
add(TBL(["","Condition","Disposition"],[
  ["F1","The determinism-boundary framework is labelled Grade C wherever it appears, including in the opening chapter and in the summary material.","Hard fail"],
  ["F2","Open items are marked, not filled. A chapter that resolved an open item without a source in the evidence base has fabricated it.","Hard fail"],
  ["F3","Where the evidence base is thin, the volume says so in the body text, not in a preface or an endnote.","Hard fail"],
  ["F4","Folklore identified during research appears in the text as folklore, with the evidence that it is folklore, rather than being silently omitted.","Return"],
], [420, 6500, 1240]));

add(H2("9.7 Group G — Scope and value"));
add(TBL(["","Condition","Disposition"],[
  ["G1","The inheritance spectrum is used in its C11 form. No volume treats brownfield and greenfield as a binary, and no volume asserts where the method changes — that is carried as an open question with the evidence sought.","Hard fail"],
  ["G2","New-build material stays on the spectrum. A chapter that has drifted into discovery, roadmaps, user research or product-market fit has become AI product engineering and is returned.","Hard fail"],
  ["G3","The uniqueness test: every chapter can state what it gives a practitioner that they cannot get free in an afternoon. A chapter that cannot is rewritten.","Return"],
  ["G4","For the four repositioned volumes, the Part 2.3 repositioning is visible in the chapters rather than only in the introduction.","Return"],
], [420, 6500, 1240]));

add(H2("9.8 What happens on failure"));
add(BL("A hard fail returns only the failing sections for rewrite, not the volume. The rewrite is given the specific condition, the specific passage and the evidence or case the passage should have rested on."));
add(BL("One return cycle is budgeted in the schedule. A volume that fails the same condition twice is flagged to you rather than rewritten a third time, because a repeated failure usually means the condition cannot be met from the available evidence — which is a finding, not a defect."));
add(BL("A volume that passes every condition except B1 in a named area, and says in the text why, converges. Density is a requirement on effort and honesty, not a requirement that the public record contain something it does not."));

// ---------- PART 7 ----------
// ---------- PART 8 ----------
add(H1("Part 10 — Time budget"));
add(P("The case requirement moves this estimate, though less than it first appeared. Practice evidence — documented implementations, operator accounts, corroborated practice — is far more abundant and far faster to work than adjudicated record, and the P3 tier lets a slot be satisfied by three corroborating accounts rather than by one rigorous source. Three hours still does not fit ten volumes, because the case base must exist before a word is written. It is closer than it was.", {b:true}));

add(H2("10.1 The estimate, at the full standard"));
add(TBL(["#","Stage","Parallel","Wall clock"],[
  ["1","Canon pack C1 to C11, the case taxonomy and the anchor shortlist. Serial, by hand, because every volume inherits it.","No","35 to 45 min"],
  ["2","Research wave: ten evidence agents and eight case agents. Tool-call heavy, and the binding constraint is now the 24-month quota rather than the raw count: recent practice is less documented than settled practice, so the last fifteen per cent of each volume's current cases costs as much as the first eighty.","18","45 to 60 min"],
  ["3","Merge: evidence ledgers into one base, case dossiers into one case base, then map cases onto volumes and sections so that no writing agent has to go looking.","No","20 to 25 min"],
  ["4","Writing wave: ten agents. The longest stage by far, and it has grown: sixty sections, sixty question blocks, twenty-six artefacts and fifty cases per volume.","10","95 to 120 min"],
  ["5","Verification wave: ten agents against the forty-three conditions.","10","25 to 30 min"],
  ["6","Return cycle: targeted rewrite of failing sections, then re-verification. Partial — typically four to six volumes.","4 to 6","20 to 30 min"],
  ["7","Binding, compendium, Field Kit compilation, archive.","Partly","20 to 25 min"],
], [460, 5500, 940, 2460]));
add(SP(140));
add(P("Total: four hours thirty-five to five hours forty. Call it five hours as the planning figure.", {b:true}));

add(H2("10.2 Five, eight or ten volumes"));
add(P("The run is dominated by a near-fixed cost and by stages whose wall clock is set by the slowest single agent rather than by how many are running. Cutting volumes therefore saves far less than it looks like it should."));
add(SP(100));
add(TBL(["Stage","5 vols","8 vols","10 vols"],[
  ["Canon pack. Near-fixed: grid, protocol, term bank, sandbox, section schema, artefact spec and spectrum must all exist whatever the count.","33 to 40 min","37 to 45 min","38 to 47 min"],
  ["Research wave. Parallel, and the case families overlap heavily. Five volumes need six families rather than eight, with narrower briefs.","40 to 48 min","44 to 56 min","45 to 60 min"],
  ["Merge. Serial, and the only stage that scales close to linearly.","12 to 15 min","17 to 21 min","20 to 25 min"],
  ["Writing wave. Parallel. The clock is set by the slowest volume — SIE 611 or 603 — which is in every scenario. Barely moves.","88 to 110 min","92 to 115 min","95 to 120 min"],
  ["Verification. Parallel, read-heavy.","22 to 27 min","24 to 29 min","25 to 30 min"],
  ["Return cycle. Parallel, partial.","18 to 24 min","20 to 27 min","20 to 30 min"],
  ["Binding, Field Kit, archive.","14 to 18 min","17 to 22 min","20 to 25 min"],
  ["TOTAL","3h47 to 4h42","4h11 to 5h15","4h23 to 5h37"],
  ["Planning figure","4h15","4h45","5h00"],
], [3660, 1900, 1900, 1900]));
add(SP(140));
add(P("The finding that matters: volumes six to ten cost about forty-five minutes in total. Five volumes do not take half as long as ten, they take roughly eighty-five per cent as long — because the canon pack is fixed, the research wave is parallel over overlapping case families, and the writing wave finishes when its slowest volume finishes rather than when the tenth does.", {b:true}));
add(SP(120));
add(P("Consequence for the decision: if the window affords five volumes it very nearly affords eight, and cutting the volume count is close to the worst available lever for saving time. The good lever is stage overlap, below. The bad one is relaxing quotas, which costs quality for about twenty minutes."));

add(H2("10.3 The one real saving: overlap stages 1 and 2"));
add(P("The case agents do not need the grid resolved. They need the case taxonomy, the tier definitions and their family brief — about twelve minutes of writing. Producing that first, launching the case agents, then finishing the rest of the canon pack while they work takes roughly twenty-five minutes off every scenario:"));
add(SP(100));
add(TBL(["","5 vols","8 vols","10 vols"],[
  ["With stage overlap","3h20 to 4h20","3h45 to 4h50","4h00 to 5h10"],
], [3660, 1900, 1900, 1900]));
add(SP(140));
add(P("The risk is rework if the finished canon pack contradicts something a case agent assumed. It is low: a case dossier is an evidence record — tier, organisation, dates, source, and what it can be made to teach — and none of those fields depends on how the grid resolves."));
add(SP(120));
add(P("The floor. Nothing useful fits in three hours. Three volumes with overlap still runs about 3h05 to 3h55, because the writing wave alone is ninety minutes at its fastest and the canon pack cannot be skipped without losing the coherence the whole design rests on. If three hours is genuinely hard, the honest advice is to run five and accept finishing around 3h30, rather than to compress further.", {b:true}));

add(H2("10.4 What would push it over"));
add(BL("Attestation chains that collapse on inspection. A practice that looks widely reported often turns out to be one account quoted by everyone else, which fails B5 and costs a replacement search. This is the commonest way the case wave loses time, and it is the reason the chain is recorded rather than the count."));
add(BL("Sources behind paywalls or on hosts that refuse automated fetching. Standards bodies are the specific worry — ISO texts are paid, and several Appendix C items for SIE 603 and SIE 611 are ISO standards. An unreachable primary becomes a recorded finding rather than a blocker, but those open items then close as evidenced-unreachable rather than closed."))
add(BL("Hard fails clustering in one volume. SIE 607 is the candidate, for the reasons in Part 5.8. If it fails B2 and B3 repeatedly the right answer is condition 9.8, third bullet — let it converge with its gaps stated — not a third rewrite."));
add(BL("Agent failures. Thirty-eight invocations plus a return cycle; some will fail or return short. One retry is inside the bands above."));
add(SP(140));
add(P("Recommendation. Five volumes at the full standard in this session, five in the next, with the case base built once and shared. If the window is five hours, all ten fit at the full standard with the return cycle intact. Below four and a half, cut volumes rather than quotas.", {b:true}));

add(H1("Part 11 — Launch decisions"));
add(P("All five are settled. Decision 1 is the one that could not be defaulted and that reshapes content across four volumes; decisions 2 to 5 are taken on the recommended defaults."));
add(SP(100));
add(TBL(["#","Decision","Why it mattered","Resolution"],[
  ["1","Is the field defined partly by where it is practised?","SETTLED: no. The programme is international. No volume is written around a single jurisdiction, a single language or a single regional constraint.","Consequences, now carried in Parts 2, 5 and 8: a jurisdiction-mapping method replaces the single regulatory timetable in SIE 611 unit 9; SIE 603 teaches obligation classes with instances from three or more jurisdictions rather than US statutes; SIE 605 unit 9 becomes non-English evaluation generally, with Arabic as the extended worked case; SIE 613 unit 6 becomes residency and sovereignty as a constraint class, with connectivity-constrained operation treated as an engineering condition found everywhere. The master plan named the trade this takes: a broader market, and originality resting entirely on the determinism boundary, the brownfield premise and the evidence protocol. Those three carry it."],
  ["2","Depth: three hours or five?","Sets the word target, which sets stage 4, which is the long pole.","Three hours at 2,000 to 2,500 words per chapter. Spend any surplus on evidence depth, not length."],
  ["3","Is Volume 0 in scope?","It is the second of the two deliverables the handover names and it is absent from the authoring plan. It needs a different brief from a textbook.","In. Slot 5. The eight textbooks make the programme teachable; Volume 0 is what makes the field citable."],
  ["4","Is a university submission the near-term goal, and is the target institution settled?","If yes, the handover's own order puts the accreditation rationale before the textbooks, and slot 10 needs real depth rather than a few pages. If the institution is open, the document is written institution-agnostic, which costs it force.","Write slot 10 either way. Say if a submission is near-term and it gets the depth and the comparative research it deserves."],
  ["5","Invented cases or real ones?","Still open in the master plan. It governs the C5 sandbox specification and every worked example in all ten volumes.","Invented, composited from real constraints, and labelled as such. Real cases are more persuasive but commit the author to disclosing client design detail — and that detail would be distributed across thirty agent invocations and into a published corpus, which is not a trade worth making for rhetorical force."],
], [520, 2380, 3300, 3160]));
add(SP(200));
add(P("One scope decision remains, and it is Part 10.2: five volumes at the full standard in this session, or ten with the artefact and section quotas relaxed. Say which, and the run begins at stage 1 — the canon pack — whose first job is to resolve defects D1, D2 and D5 and to fix the case taxonomy.", {b:true, size:23}));

// ---------- DOC ----------
const doc = new Document({
  creator:"Systems Intelligence Engineering",
  title:"SIE Year 1 Volume Programme — Analysis, Augmentation and Run Plan",
  description:"Pre-run planning document for the eight Year 1 course volumes.",
  styles:{ default:{
    document:{ run:{font:"Georgia", size:22}, paragraph:{spacing:{line:300}} },
    title:{ run:{font:"Georgia", size:52, bold:true, color:ACC}, paragraph:{spacing:{before:0,after:200}} },
    heading1:{ run:{font:"Georgia", size:32, bold:true, color:ACC}, paragraph:{spacing:{before:320, after:160}, keepNext:true} },
    heading2:{ run:{font:"Georgia", size:25, bold:true, color:"2E4A6B"}, paragraph:{spacing:{before:280, after:120}, keepNext:true} },
    heading3:{ run:{font:"Georgia", size:22, bold:true, color:"333333"}, paragraph:{spacing:{before:220, after:100}, keepNext:true} },
  }},
  numbering:{ config:[
    {reference:"bul", levels:[{level:0, format:LevelFormat.BULLET, text:"•", alignment:AlignmentType.LEFT, style:{paragraph:{indent:{left:360, hanging:200}}}}]},
    {reference:"num", levels:[{level:0, format:LevelFormat.DECIMAL, text:"%1.", alignment:AlignmentType.LEFT, style:{paragraph:{indent:{left:360, hanging:260}}}}]},
  ]},
  features:{updateFields:true},
  sections:[{
    properties:{ page:{ size:{width:12240, height:15840}, margin:{top:1440,bottom:1440,left:1440,right:1440} } },
    children: kids,
  }],
});
Packer.toBuffer(doc).then(b=>{ fs.writeFileSync("SIE_Volume_Programme_Plan.docx", b); console.log("written", b.length); });
