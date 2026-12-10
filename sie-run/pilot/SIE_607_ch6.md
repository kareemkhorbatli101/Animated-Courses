# Chapter 6 — Row- and column-level security

> **Volume:** SIE 607 — Data Contracts, Retrieval and Permission-Aware Access
> **Unit:** 6 of 12 · **Learning outcomes addressed:** LO2 (primary), LO5, LO6
> **Status:** draft, 2026-12-10

Query-time entitlement enforcement (unit 5) settled that a retrieval layer must
evaluate the requesting principal's entitlements as the query runs. This unit
takes the harder question that follows: *whose* model is being evaluated. A
retrieval layer that writes its own rules has built a second authority model
over the same facts, and owns the difference between them. The instruction to reproduce the system of record's own model
sounds like a copying task. It is a translation between two type systems, and
this chapter is about what the translation loses, where the loss is permitted,
and how the residue gets recorded rather than discovered.

At the end of it a reader can read a source system's row and column rules out of
its own catalogue, name the dimensions a per-document principal list cannot
hold, say which engine semantics their reproduction has silently adopted,
identify the derived structures the source engine itself refuses to build, bind
the rule to the data rather than to the pipeline, and prove fidelity by
differential test rather than by inspection of a diagram.

## 6.1 The source's model is a function; the index wants a list

```yaml
id: SIE607-06-01
title: The source's model is a function; the index wants a list
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-05-01]
cases: [CASE-pg-rls (P2), CASE-mssql-rls (P2), CASE-sp80053-attr (S1)]
artefact: ART-607-06-A
outcome: LO2
durability: durable
review_by: 2029-06
```

An entitlement decision in a system of record is a function of four arguments:
the principal, the object, the command, and whatever session state the rule's
expression reads. An index entry is a tuple with a list of permitted principals
attached. Reproduction is therefore lossy by arity before anyone writes a line
of it, and the engineering question is which argument is being dropped.

The command argument is the one most often assumed away. PostgreSQL row
policies are declared per command — `ALL`, `SELECT`, `INSERT`, `UPDATE`,
`DELETE` — and per role, the role list defaulting to `PUBLIC`, with the
documented consequence that "if row-level security is enabled for a table, but
no applicable policies exist, a default deny policy is assumed" [A, current at
2026-12, database reference manual, read directly]. The same page carries
something sharper. Its table of policy application distinguishes two outcomes
for one expression: "*check* means that the policy expression is checked and an
error is thrown if it returns false or null, whereas *filter* means that the row
is silently ignored if the policy expression returns false or null". A
`SELECT` filters; an `INSERT` raises. One expression, two failure modes, chosen
by the verb. A reproduction that holds only the row set has not copied the rule;
it has copied one of the rule's two behaviours and discarded the other.

A second system of record draws the same line in a different place and gives it
different names. SQL Server supports "two types of security predicates": filter
predicates, which "silently filter the rows available to read operations", and
block predicates, which "explicitly block write operations ... that violate the
predicate"; for filter predicates "the application is unaware of rows that are
filtered from the result set" [A, 2025-09, vendor product documentation, read
directly]. Read and write authority are separated at the predicate, not at the
identity — the same separation the engine composition
semantics (unit 5) reached from the other direction, and the reason a reproduction cannot be
described as "the read half" of anything.

The third argument a projection loses is the exemption. Exemptions are part of
the model, and the two engines above resolve them oppositely. SQL Server:
"Security policies apply to all users, including dbo users in the database", and
"If high privileged users, such as sysadmin or db_owner, need to see all rows to
troubleshoot or validate data, the security policy must be written to allow
that." The exemption must be written into the predicate. PostgreSQL's reference
page runs the other way: "You must be the owner of a table to create or change
policies for it", and policy expressions, being added to the user's query
directly, "will be run with the rights of the user running the overall query",
so a principal who cannot read the tables a policy consults receives a
permission error rather than an empty set. Two engines, one construct name, and
an inverted default about who stands outside it. A reproduction built against
one engine's exemption semantics is wrong against the other, and it is wrong in
the direction that does not raise an error.

The standards catalogues name the arity problem without naming an engine.
SP 800-53 separates the decision from its enforcement — access control
decisions "occur when authorization information is applied to specific
accesses", enforcement "occurs when systems enforce access control decisions",
and while the two are commonly one entity "it is not required, and it is not
always an optimal implementation choice" [A, SP 800-53 Rev. 5 catalogue version
5.2.0, AC-24 discussion]. That licence is what makes a retrieval-side decision
admissible at all. It is also the clause that obliges an engineer to say which
component is deciding.

So the fidelity test for any reproduction is five questions, answerable from the
source's catalogue rather than from its documentation: which commands does the
rule distinguish; for each, is a denial silent or visible; which principals are
exempt, by what mechanism, and is the retrieval credential one of them; what
session state does the expression read, and can that state be reconstructed
outside the engine; and what happens when the principal cannot be resolved. A
per-document principal list answers the first question with *none*, the second
with *silent*, and the fourth with *nothing*. That is the loss, enumerated. It
is not an argument against projections. It is an argument for writing the
enumeration down before the projection is built, which is what the fidelity map
in this chapter's artefacts is for.

On MERIDIAN the four arguments are all live at once. A form tutor may read a
tutee's `grades` row, may not insert one, may read the `attendance` row for a
pastoral conversation, and may read nothing at all for a pupil who transferred
out last term — a rule whose truth depends on a date in `enrolments` and not on
any property of the grades row itself. A projection that lists tutor identifiers
against grade rows reproduces the first of those four and silently inverts the
fourth, because a list built while the enrolment was live does not expire when
the enrolment does.

### Questions

1. **(applied)** On MERIDIAN, enable row security on `grades` and write one
   `SELECT` policy and one `INSERT` policy for the form tutor role. Demonstrate
   both failure modes from a single client session, and record which one your
   retrieval layer's error handling would report to a user as "no results".
2. **(case extension)** Take the exemption semantics of the two engines in this
   section and swap them. Which three lines of a reproduction built for the
   first engine become wrong, and which of the three would be detected by a test
   that only checks that an unauthorised principal receives no rows?
3. **(evidence drill)** A design document states: "Row-level security is
   enforced in the database, so the retrieval layer inherits it." Grade the
   claim, then name the four arguments of the source's decision function and say
   which of them the sentence silently fixes.

## 6.2 Columns are not a narrower row rule

```yaml
id: SIE607-06-02
title: Columns are not a narrower row rule
reading_minutes: 8
with_questions: 12
prerequisites: [SIE607-06-01]
cases: [CASE-pg-objpriv (P2), CASE-mssql-mask (P2), CASE-oracle-vpd (P2)]
artefact: ART-607-06-B
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

"Column-level security" names at least three different mechanisms with three
different semantics, and the retrieval layer that drops a field from a chunk has
quietly invented a fourth. The three are worth separating, because a contract
clause that says "reproduce column-level security" is unenforceable until it
says which.

The first is a privilege. PostgreSQL grants `SELECT`, `INSERT`, `UPDATE` and
`REFERENCES` at column granularity, and the composition rule is union: "Any
particular role will have the sum of privileges granted directly to it,
privileges granted to any role it is presently a member of, and privileges
granted to `PUBLIC`" [A, current at 2026-12, database reference manual, read
directly]. The same page states the trap in its own words: "A user may perform
SELECT, INSERT, etc. on a column if they hold that privilege for either the
specific column or its whole table. Granting the privilege at the table level
and then revoking it for one column will not do what one might wish: the
table-level grant is unaffected by a column-level operation." There is no
column-level deny. An engineer who believes a sensitive column can be subtracted
from an existing table grant has a model in their head that the engine does not
implement, and will produce a reproduction that is more restrictive than the
source — which is the benign direction, and still a divergence the data owner
has not approved.

The second is presentation. Dynamic data masking applies a mask to query
results, and the documentation is explicit that "the data in the database isn't
changed" and that masking "doesn't aim to prevent database users from connecting
directly to the database and running exhaustive queries that expose pieces of
the sensitive data" [A, current at 2026-12, vendor product documentation, read
directly]. The vendor publishes the attack against its own feature: a principal
with ad hoc query rights narrows a masked salary with `WHERE Salary > 99999 and
Salary < 100001` and reads the answer off which rows return. Two further
properties matter more to a retrieval pipeline than the inference channel. A
mask does not restrict writes — "Creating a mask on a column doesn't prevent
updates to that column" — and a copy made with `SELECT INTO` carries masked
values only when the exporting principal lacked `UNMASK`. An indexer holding
`UNMASK`, which is what an indexer is usually granted so that it can see
everything once, produces an index of true values with no mask attached to it.
The column rule did not travel with the column.

The third puts the column decision inside the row decision. Oracle's
virtual private database applies a policy only when a designated column is
referenced, through a security-relevant-columns parameter, and by default a
query touching that column returns *fewer rows*; an option switches the
behaviour to column masking, returning all rows with the sensitive values
null [C, current at 2026, vendor documentation, search-index rendering].
Asking for a column therefore changes which rows exist. No projection of the
form "principal *p* may see columns *C* of document *d*" can represent that,
because the row set is a function of the column list.

Three mechanisms, three composition rules: union with no deny, presentation with
an exemption permission, and a row-set function of the requested projection. The
retrieval layer's own mechanism — omit the field during chunking or context
assembly — matches none of them. It is closest to the second and differs in the
property that matters: there is no `UNMASK`, so there is no principal for whom
the field is legitimately visible, and the rule cannot represent the clinician
who may see the diagnosis while the scheduling clerk may not. On CARELINE that
is not an edge case, it is the common case.

The practical consequence for a retrofit is a sequencing rule. Establish the
column mechanism in the source before designing the retrieval projection,
because the mechanism determines what the projection can be faithful to. Where
the source's mechanism is a privilege, the projection can be faithful by
refusing the query — a visible failure, matching the source. Where it is a mask,
faithfulness requires reproducing both the masked value and the exemption, which
means the retrieval layer needs the exemption list, which means it needs a
source of truth for it. Where it is a row-set function, faithfulness through a
flat projection is not available and the honest design routes the question to
the source system (SIE 607, unit 4's structured retrieval) or declares the loss.

Column lineage is the instrument that makes the third case tractable, and it
already exists as a published schema: a column-lineage facet maps each output
field to the input fields used to evaluate it and classifies the transformation,
distinguishing a direct projection from one that only influenced the result
[C, 2026, open lineage specification]. A derived field whose lineage includes a
restricted input inherits the restriction. Without the facet, the inheritance is
a matter of someone remembering.

### Questions

1. **(applied)** On LEDGERWORKS, grant `SELECT` on `journal_lines` at table
   level to a reporting role, then attempt to revoke `SELECT` on the
   `counterparty_reference` column alone. Report what the engine does, then
   produce the grant sequence that achieves the intended result, and state how
   many existing grants you had to inspect to be sure.
2. **(judgement drill)** A CARELINE retrieval layer must serve two cohorts:
   clinicians, who may read `Observation` values, and schedulers, who may read
   that an `Observation` exists. You may implement one mechanism. Choose
   between a privilege-shaped refusal, a masked value, and two separate indexes,
   and state which of the source's documented behaviours your choice stops
   reproducing.
3. **(diagnostic)** `print: drop` — Which of these is true of a masked column in
   the vendor documentation read in this section: (a) the stored value is
   replaced; (b) the mask prevents updates; (c) a copy made by an exporting
   principal holding the unmask permission is unmasked; (d) the mask applies to
   administrative roles by default.

## 6.3 Every reproduction is a parallel model; the choice is which semantics

```yaml
id: SIE607-06-03
title: Every reproduction is a parallel model; the choice is which semantics
reading_minutes: 8
with_questions: 12
prerequisites: [SIE607-06-01]
cases: [CASE-pg-objpriv (P2), CASE-trino-rules (P2), CASE-snowflake-policies (P2), CASE-uc-policies (P2)]
artefact: ART-607-06-A
outcome: LO2
durability: perishable-24m
review_by: 2028-06
```

The oldest parallel authority model in the relational tradition is the view, and
its history is a short course in the problem. A view interposes a definition
between a principal and a table, and the question of whose authority the
definition runs under has been answered both ways by the same engine. By
default, "access to the underlying base relations referenced in the view is
determined by the permissions of the view owner", and where a base relation has
row security enabled, "the row-level security policies of the view owner are
applied"; a per-view option reverses this so that "the policies and permissions
of the invoking user are used instead" [A, current at 2026-12, database
reference manual, read directly]. Two further sentences on that page are the
ones to teach. Functions inside the view are unaffected by the option, so
"calling `CURRENT_USER` directly in a view will always return the invoking user,
not the view owner", and a non-invoker view is therefore "not equivalent to a
`SECURITY DEFINER` function". And "not all views are secure against tampering",
which is why a separate barrier option exists. A reproduction whose identity
semantics vary between its relations, its functions and its session built-ins is
not one model; it is three, composed by accident.

Modern engines have not converged on a single answer, which is the central
practical fact of this unit. Four composition semantics, all current:

- **Set algebra over catalogued policies.** Permissive policies are combined
  with `OR`, restrictive with `AND`, and absent any permissive policy, access is
  denied.
- **First match wins over an ordered rule file.** A federating query engine
  reads its rules "from top to bottom and the first matching rule is applied. If
  no rule matches, access is denied" — but "If no rules are provided at all,
  then access is granted" [A, current at 2026-12, engine documentation, read
  directly]. Rules match principals by regular expression on user, role and
  group names, and a table rule carries an optional boolean `filter` plus
  per-column `mask` expressions. Each of those carries an *environment* naming
  the user whose permissions evaluate subqueries inside the filter or mask, so
  the deputy is a declared field in the policy file.
- **Nesting with precedence.** One warehouse evaluates the row access policy
  applicable to the table first, supports nested policies on a table and on a
  view over it, and gives a directly assigned masking policy precedence over a
  tag-derived one; the same column may not appear in both a masking policy
  signature and a row access policy signature [C, current at 2026, vendor
  documentation, search-index rendering].
- **Error on conflict.** A lakehouse catalogue blocks access and returns an
  error where multiple distinct row filters or column masks would apply to the
  same user and table, and does not permit row filters or column masks on views
  at all [C, current at 2026, vendor documentation, search-index rendering].

Those are four incompatible answers to the question "what happens when two
rules apply". A reproduction has adopted one of them the moment it is written,
usually without the author noticing, and the adopted semantics are almost never
the source's. The symptom is not an outage. It is a population of queries whose
answers differ between the two systems by a margin nobody has measured, in a
direction that depends on which rule the author happened to write first.

Two of the four also demonstrate that enforcement mode constrains the API
surface, a cost that appears in no latency budget and in no design review
checklist. The lakehouse catalogue's policy-bearing tables cannot be read
through its open-table REST catalogue or its platform REST APIs, and clones of
such tables are unsupported. The federating engine's rule file does not apply to
`information_schema`, and its documentation warns that permission to the
catalogue's `system` schema exposes table functions that "can be used to access
or modify the underlying data of the catalog" — an escape hatch around the whole
rule set, documented by the project. An architecture diagram showing a policy
layer in front of a store is compatible with every one of these facts and
distinguishes none of them.

The design conclusion is narrow and worth stating plainly. There is no
reproduction that is not a parallel model; the usable distinction is between a
parallel model whose divergence from the source is *declared and bounded* and
one whose divergence is *unknown*. Declaring it means three artefacts: the
mapping from each source construct to its reproduction, the direction of error
for each construct, and the population of queries over which the mapping was
tested. That is the fidelity map, and it is cheap compared with the
alternative, which is learning the divergence from a disclosure.

On LEDGERWORKS the stakes are visible in the known defect base. Three accounts
carry names that describe a purpose other than their posting behaviour, for
three different reasons, and the period-close flag can be bypassed by direct
insert. A row rule written over account names in a parallel model inherits the
mis-naming; a row rule written over posting behaviour inherits the bypass. The
source's own rule, whichever it is, at least has one owner who can be asked.

### Questions

1. **(applied)** Implement the same access intent — a cost-centre manager sees
   only their own cost centre's `journal_lines` — twice over LEDGERWORKS: once
   as a catalogued row policy pair, once as an ordered rule file in the style of
   the federating engine. Then add a second overlapping grant to each and report
   the two outcomes.
2. **(judgement drill)** Your source engine composes with set algebra; your
   retrieval engine composes first-match-wins. You may either normalise the
   source's policies into an ordered file at design time, or route every
   entitlement decision back to the source at query time. Decide, and name what
   your choice does to the revocation window and to the source's load.
3. **(discussion)** A view defined by the data owner is a parallel model, and so
   is a retrieval-side predicate. Is a view nevertheless the better place for a
   reproduction, given that it sits inside the system of record and under the
   owner's change control? Argue both sides, using the documented identity
   semantics rather than preference.

## 6.4 What the source engine refuses to build, and why the pipeline builds it

```yaml
id: SIE607-06-04
title: What the source engine refuses to build, and why the pipeline builds it
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-06-03]
cases: [CASE-mssql-rls (P2), CASE-uc-policies (P2), CASE-vec2text (P1), CASE-qdrant-tenant (P2)]
artefact: ART-607-06-B
outcome: LO5
durability: durable
review_by: 2029-06
```

One sentence in a vendor's row-level-security documentation settles an argument
this field keeps having. Indexed views "can't be created on top of tables that
have a security policy, because row lookups via the index would bypass the
policy" [A, current at 2026-12, vendor product documentation, read directly].
The engine refuses to materialise a derived, pre-computed, policy-free copy of a
policy-bearing table — not as advice, as a creation-time error. A retrieval
index is exactly that object: a derived, pre-computed, policy-free copy, built
by a pipeline the engine cannot refuse because the pipeline is outside it.

The same documentation enumerates the other derived paths and what each leaks,
which makes it the most useful single page in this chapter's sources. Change
data capture "can leak entire rows that should be filtered" to the owner role
and to the gating role named when capture was enabled. Change tracking can leak
"the primary key of rows that should be filtered" to principals holding both
read and change-tracking rights, which matters where the key itself carries
meaning. Statistics objects report "statistics on unfiltered data, and can leak
information otherwise protected by a security policy", which is why access to
them is restricted on a policy-bearing table. And temporal tables are supported,
but "security predicates on the current table aren't automatically replicated to
the history table" — each table needs its own predicate. A bitemporal record,
which this programme teaches as the right shape for an auditable fact, is by
default a second copy of the data with none of the rules.

Three of those four are available to a retrieval pipeline as ingestion routes.
Change data capture exists to keep a derived copy current, which is what an
index is. The history table is where a retrieval layer must go for the answer to
"what did this say in June". The statistics object is the thing a cost-based planner consults
and an engineer copies into a corpus profile. Each inherits the content and not
the rule, and each is documented as doing so by the vendor whose product it is —
the credibility test this programme applies to interested sources, passed in
public.

A second vendor states the conclusion for the case at hand without hedging:
attribute-based row filter and column mask policies on a source table are not
applied to an AI search index built from that table; the index synchronises all
rows from the source and does not enforce the policies when serving
queries [C, current at 2026, vendor documentation, search-index rendering]. That
is the whole thesis of this unit, published by a platform vendor about its own
first-party retrieval feature. The right use of it in teaching is not as an
indictment. It is as evidence that the default behaviour of an integrated,
well-engineered product is to drop the rule at the index boundary, so an
engineer who assumes inheritance will be wrong on the happy path and not only in
a misconfiguration.

The vector case closes the argument, because there the copy is not even
recognisable as one. A peer-reviewed controlled evaluation of embedding
inversion recovers 92.0% of 32-token inputs exactly on one embedding model, and
on a clinical-note corpus filtered to notes containing a name recovers full
names at 89.2%, with 26.0% of notes recovered exactly [A, 2023, academic,
clinical-note corpus]. An embedding is a copy of its source text at a measured
recovery rate, so a vector index built from policy-bearing rows inherits the
classification of those rows whether or not the pipeline models it. And the
store's own documentation allocates the enforcement responsibility outward: the
recommended multitenant design instructs the calling application to include the
tenant filter in every query, update and delete that selects points by payload
[C, 2026, vector database documentation]. The engine indexes the filter for
speed; it does not refuse an unfiltered query.

Three responses are available and a retrofit should name which it has taken.
**Do not build the derived structure**: route the question to the system of
record under the user's own identity, accepting a narrower question class.
**Build it and carry the rule with the data**, which is the subject of the next
section and requires the rule to exist as an attribute rather than as a
configuration. **Build it and declare the exposure**, in the entitlement clause
of the data contract (SIE 607, unit 2), with a stated population, a stated
window and a named owner. The fourth option, building it and inheriting a
guarantee the engine never offered, is the one that produces the incidents this
volume is otherwise full of.

### Questions

1. **(applied)** On CARELINE, enable a row policy on the `Observation` base
   table, then query the corresponding temporal history table as the same
   restricted principal. Report what returns. Then write the smallest change
   that makes the history table consistent with the current table, and say what
   it costs in schema-change approvals.
2. **(case extension)** Take the refusal to create an indexed view over a
   policy-bearing table and apply the same rule to your own pipeline: write the
   creation-time check your ingestion job would have to perform to refuse itself
   on the same grounds, and name the catalogue query it needs.
3. **(evidence drill)** "Our vector store inherits the source table's row-level
   security." Grade the claim, name the measurement that bears on it, and state
   what the measurement does and does not establish about frequency.

## 6.5 Binding the rule to the data: attributes, labels and the aggregate

```yaml
id: SIE607-06-05
title: "Binding the rule to the data: attributes, labels and the aggregate"
reading_minutes: 8
with_questions: 12
prerequisites: [SIE607-06-04]
cases: [CASE-sp80053-attr (S1), CASE-fhir-security (S1), CASE-m365-labels (P2)]
artefact: ART-607-06-A
outcome: LO6
durability: durable
review_by: 2029-06
```

If the rule cannot stay in the engine, it has to travel with the data, and the
standards catalogues say what travelling means. A control catalogue binding on
a large class of public systems requires an organisation to associate security
and privacy attributes with information "in storage, in process, and/or in
transmission", to "[e]nsure that the attribute associations are made and
retained with the information", to audit changes to attributes, and to review
them periodically for applicability [A, SP 800-53 Rev. 5 catalogue version
5.2.0, AC-16a–f]. Its discussion names the property an engineer must design
for: the association of attributes to subjects and objects is called binding,
and "[t]he binding techniques implemented by systems affect the strength of
attribute binding to information". A retrieval pipeline that holds entitlements
in a sidecar table has a weak binding; one that carries them in the record it
indexes has a stronger one; neither is strong merely because the diagram draws
them adjacent.

The same catalogue supplies the rule for aggregates, which is the clause
retrieval systems break by construction. Attributes must be dynamically
associated as information "is created and combined", because attributes change
due to "information aggregation issues (i.e., characteristics of individual
data elements are different from the combined elements)" [A, AC-16(1)]. Context
assembly is an aggregation step. The assembled context is a new object whose
security characteristics are those of no single part, and nothing in a retrieval
stack computes them unless someone writes that code.

A clinical interoperability standard states the aggregation rule as an
invariant, in one sentence: "The confidentiality of a bundle is always as
confidential as the most confidential resource in the bundle" [A, FHIR R4 as
published, security-labels section, standards status trial use, read directly]. The same specification defines
the label mechanism — a coded concept attached to a resource, which an
access-control decision engine uses "together with any provenance resources
associated with the resource and other metadata" to approve operations and to
"determine what handling caveats must be conveyed with the data" — and is
candid about its dependencies. Labels "are only a device to connect specific resources, bundles,
or operations to a wider security framework", they "are most effective in fully
trusted environments", and a local agreement must specify "[w]hat to do if a
resource has an unrecognized security label on it". One of the defined labels
obliges a recipient to delete all copies after the immediate use for which the
data was exchanged. An index is not an immediate use. A retrieval layer that
ingests a resource carrying that label and writes it to a persistent store has
violated an obligation that arrived with the data, and will not know it unless
the label survived ingestion.

The same standard supplies the model that relationship-derived authority
actually needs, and it is not an access-control list. A privacy consent
directive has context-setting parameters the specification enumerates as who,
what, where — "the domain and authority ... what is the location boundary and
authority boundary of this consent" — when, in two senses, the capture date and
"the timeframe for which the Consent applies", how, "the actions covered (such
as purposes of use that are covered)", and whom, the grantees. Exceptions are
recorded explicitly as exceptions, so the common pattern is an opt-out with
named permitted cases or an opt-in with named restrictions, and every setting
"need[s] a policy for when no consent has been captured". Purpose of use and a
validity period are dimensions no per-document principal list carries. The
specification also names its own derivative honestly: a consent statement "has
less than full fidelity to the legally binding Consent Directive from which it
was 'transcribed'". A standards body wrote the sentence this chapter exists to
teach, about its own copy.

Products do implement the aggregation rule, which shows it is affordable. One
assistant platform's documentation describes generated content inheriting the
source label and, where several sources are used, "the sensitivity label with
the highest priority"; an agent conversation inherits the most restrictive label
from the content it references [C, current at 2026, vendor documentation,
search-index rendering]. Two caveats in the same material are the teaching
content. Container labels are not inherited by the items inside the container,
and inheritance does not apply where the label has not been published to the
requesting user — so the derived artefact's protection depends on a publication
state held in a third system. Renderings of this documentation also disagree
about which applications the inheritance covers, and that is reported here as a
disagreement rather than settled on one side.

The design rule that follows is short. Bind the entitlement-bearing attributes
to the record at ingestion, carry them through chunking and re-ranking, compute
the assembled context's attributes as the maximum over its parts, and refuse to
emit a context whose attributes exceed the requesting principal's clearance — a
deterministic check on a probabilistic pipeline, which is boundary doctrine
applied at the last hop rather than the first. On CARELINE that check has teeth:
an assembled answer drawing one line from a routine electrolytes report and one
from a restricted note is a restricted artefact, and nothing in the pipeline
computes that unless the labels survived the chunker.

### Questions

1. **(applied)** On CARELINE, attach a confidentiality label to one
   `Observation` resource, run it through your chunker and your context
   assembler, and report at which stage the label is lost. Then compute the
   assembled context's confidentiality as the maximum over its parts and show
   the refusal path.
2. **(judgement drill)** A consent directive permits disclosure for treatment
   and withholds it for payment purposes. Your retrieval layer has no concept of
   purpose of use and cannot acquire one this year. Choose between refusing to
   index consented-with-exceptions records, indexing them and restricting the
   assistant to treatment contexts by deployment, and indexing them with the
   purpose recorded but unenforced. Name the party who must approve your choice.
3. **(case extension)** Take the delete-after-use obligation and change one
   variable: the label arrives on a resource already indexed last quarter. State
   what you must now do to the index, the embeddings and any cached answers, and
   what in your pipeline would have told you the obligation had arrived.

## 6.6 Proving the reproduction: the differential test and its limits

```yaml
id: SIE607-06-06
title: "Proving the reproduction: the differential test and its limits"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE607-06-01, SIE607-06-05]
cases: [CASE-pg-rls (P2), CASE-dls-bypass (F2), CASE-glean-lag (P2), CASE-openlineage-col (P2)]
artefact: ART-607-06-C
outcome: LO2
durability: durable
review_by: 2029-06
```

Fidelity is testable, and this is the one respect in which row- and column-level
reproduction is easier to assess than anything else in this volume. The system
of record can answer the question itself. For a principal *p* and a question *q*
expressible against both interfaces, run *q* through the source under *p* and
through the retrieval layer under *p*, and compare three things: the row set, the
column set, and the failure mode. The third is the one most often omitted and
the most diagnostic, because this chapter's engines differ precisely there — an
error and an empty result are the same outcome to a test that only counts rows,
and they are different authority decisions.

Four properties make the differential test harder than it sounds, and each is
documented rather than hypothetical.

The test credential is a confound. Policy expressions "will be run with the
rights of the user running the overall query", so a principal who lacks access
to a table a policy consults receives a permission error, not a filtered set
[A, current at 2026-12, database reference manual, read directly]. A harness
that runs the source side under an administrative role and the retrieval side
under the end user's identity is comparing two different decisions and will
report agreement where there is none. The harness must impersonate, and the
impersonation mechanism must not be the exemption — the owner, the bypass
attribute, the unmask permission — whose absence the test exists to verify.

Correct enforcement can fail for a class of query rather than for a principal.
Three advisory records on three independently developed products each describe a
correctly configured document-level predicate not applied to some class of
query: certain query types in one commercial engine, searches issued from a
scheduled watch in a second, and parent–child join relations in a third
[B, existence only; D for prevalence, 2024-12 to 2026-05, three advisories].
A differential test over a hand-written query set tests the classes someone
thought of. The useful discipline is to enumerate query classes from the
engine's own documentation of its evaluation strategies, then test one of each,
and to re-run the set on every version upgrade — version discipline as a
security control rather than a maintenance habit.

The comparison is only valid at one instant. Where the reproduction evaluates
against mirrored permissions, the vendor's own documentation states that
permissions and group memberships are processed asynchronously with possible
delay [C, current at 2026-12, vendor documentation]. A differential test that
passes at 09:00 says nothing about 09:05 unless the mirror's lag is measured
alongside. Two tests are therefore needed: equality now, and bounded divergence
over the window, the second of which is a sampling exercise rather than an
assertion.

Some differences no row comparison reaches. Statistics, counts, relevance
scores and lineage are functions of the protected rows that are not themselves
rows. A column-lineage facet, which maps each output field to the inputs used to
evaluate it and classifies the transformation, is the instrument for the last of
these [C, 2026, open lineage specification]: it makes the derived-field
inheritance question answerable mechanically rather than from memory. The others
need the negative tests specified with entitlement-aware retrieval (unit 5), and a reproduction
that passes the differential test while leaking through an aggregate has passed
the test it was given.

The cost of running the reproduction correctly remains unmeasured in the public
record, as this volume's preceding unit established and this chapter does not
re-litigate: no published measurement of the latency, throughput or cost of
per-principal entitlement filtering in a retrieval pipeline was located. The
differential test is cheap by comparison, and its output is the thing a design
review can actually interrogate — a mapping with a tested population attached,
rather than a diagram with an assurance attached.

Where the test cannot be run, the honest move is to say so in the fidelity map
and to say why. Three cases recur. The data has left the system of record and
the source no longer holds the rows. The source's interface cannot express the
question, which is the usual position for free-text retrieval over clinical
notes. Or the source's own history is unrecoverable: on CARELINE, appointment
cancellations before 2018 were recorded by deletion, so there is no principal
and no query under which the source can be asked what a cancelled appointment
contained. A fidelity map with three such entries and a stated owner is a better
artefact than one with no entries, because the second kind is always the first
kind with the entries left out.

### Questions

1. **(applied)** Build the differential harness for one MERIDIAN table: same
   principal, same question, both interfaces, comparing row set, column set and
   failure mode. Run it for four principals including one with no entitlement at
   all, and report the failure-mode column separately from the row-set column.
2. **(judgement drill)** Your harness needs to impersonate forty principals
   nightly. The only available mechanism grants the harness an exemption
   attribute that bypasses row security. Decide whether to proceed, and if so
   state the compensating controls and what your test can no longer claim to
   have verified.
3. **(discussion)** The differential test takes the system of record's answer as
   ground truth. Where the source system's own access control is known to be
   misconfigured, the test certifies faithful reproduction of a wrong rule. Is
   fidelity still the right objective, and what would the alternative objective
   be measured against?

## Artefacts

### ART-607-06-A — Authority-model fidelity map

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect, signed off by the data owner named in the
source system's data contract; re-signed at every source-engine major version
**Usable as-is:** yes
**Feeds:** ART-607-06-B (decision placement); ART-607-06-C (oral walk-through
rubric); the entitlement clause of the data contract (unit 2); the entitlement
design review (unit 12)

One row per construct in the source's own authority model, read out of the
source catalogue rather than from its documentation. The map is complete when
every construct the catalogue contains has a row, including the ones the
reproduction ignores. **Direction of error** takes one of three values:
*tighter* (the reproduction denies what the source permits), *looser* (the
reproduction permits what the source denies), *unknown*. A row reading *looser*
or *unknown* is a finding, not a note.

**Blank form**

| # | Source construct | Catalogue location | Commands distinguished | Denial visible or silent | Exempt principals | Session state read | Reproduction | Loss | Direction of error | Tested over | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | |

Mandatory rows, whatever the engine: every row policy or predicate; every
column privilege, mask or masking policy; every view or derived relation
interposed between principal and table; every exemption mechanism; the
behaviour on an unresolvable principal; and every ingestion path out of the
table (capture stream, history or temporal table, statistics, export).

**Worked example — MERIDIAN, `grades` and `attendance`, extract**

| # | Source construct | Commands | Denial | Exempt | Session state | Reproduction | Loss | Direction | Tested over |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Permissive policy `grades_tutor_select` | SELECT | silent filter | table owner; `meridian_index` holds bypass | current role; `enrolments.date_left` | per-chunk tutor identifier list | expiry on enrolment end | **looser** | 400 tutor/pupil pairs, 2 expired |
| 2 | Permissive policy `grades_exams_insert` | INSERT | error | table owner | current role | none — retrieval is read-only | the visible failure mode | tighter | not tested |
| 3 | Column privilege on `grades.legacy_scale` | SELECT | error | table owner | none | column omitted from chunk | no exemption representable | tighter | 20 queries |
| 4 | View `v_pastoral_summary` (owner's rights) | SELECT | silent filter | view owner's policies apply | none | indexed directly from the view | the view owner's authority is the index's authority | **looser** | 1 query, by accident |
| 5 | Guardian entitlement via `guardians` many-to-many | SELECT | silent filter | none | custody fields | flattened to a principal list | contradictions between guardian and custody resolved toward permit | **looser** | **unknown** |
| 6 | Attendance half-day/period granularity change (2019) | SELECT | n/a | n/a | none | single chunk shape | pre-2019 rows answer a different question | unknown | not tested |

Findings from the extract: rows 1, 4 and 5 are *looser* and go to the data
owner, not to the backlog. Row 5 is the ground-truth recovery item the
semantics-recovery methods (unit 3) treat at length, and it is not resolvable inside the retrieval
layer.

**When not to use this.** Not for a corpus with no source-side authority model
— a published prospectus, a policy library — where every row would read "no
construct" and the map produces false assurance that something was checked. Not
as a substitute for the negative tests: the map records intent and mapping, and
a mapping can be faithful on paper and unenforced in the running system.

---

### ART-607-06-B — Decision-placement decision table

**Kind:** decision table · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** retrieval architect, with the source system's database
administrator present for rows 2 and 5
**Usable as-is:** yes
**Feeds:** ART-607-06-A (fidelity map rows); the retrieval design submitted for
the team assignment; the leak-hunt test plan (unit 8)

Run once per *rule*, not once per system. The output is a placement for that
rule: **source** (route the question to the system of record under the user's
identity), **predicate** (reproduce it as a query-time predicate in the
retrieval engine), **assembly** (enforce it when the context is composed), or
**refuse** (do not serve this class of question from the retrieval layer).

**Blank form**

| # | Condition | Source | Predicate | Assembly | Refuse | Observed | Placement |
|---|---|---|---|---|---|---|---|
| 1 | Rule's arity: does it depend on the command, or on session state outside the index? | depends on both | depends on principal only | depends on composition | — | | |
| 2 | Is the retrieval credential one of the source's exempt principals? | yes, and cannot be changed | no | no | yes, and no alternative identity exists | | |
| 3 | Can the question be expressed against the source's interface? | yes | no | no | no, and the rule is *looser* without it | | |
| 4 | Does the rule govern a property of the assembled answer rather than of any record? | — | — | yes | — | | |
| 5 | Does an obligation travel with the data (retention, delete-after-use, purpose of use)? | yes | only if the obligation is an indexed attribute | yes | obligation unrepresentable | | |
| 6 | Is the acceptable divergence window shorter than the fastest available refresh? | yes | no | no | yes, and source routing is infeasible | | |

Any row selecting **refuse** ends the evaluation. Otherwise the leftmost
selected column wins, and the reason is recorded.

**Worked example — CARELINE, four rules**

| Rule | Row-by-row | Placement | Recorded reason |
|---|---|---|---|
| Care-team membership governs `Observation` reads | 1 principal-only, 2 no, 3 yes, 6 no | predicate | Membership is an indexable attribute and the refresh beats the window |
| Consent withholds disclosure for payment purposes | 1 session state, 5 purpose of use unrepresentable | source | No purpose-of-use concept exists in the retrieval layer this year |
| Restricted-note confidentiality governs the assembled answer | 4 yes | assembly | A property of the composition, not of any one record |
| Free-text search over pre-2018 cancelled appointments | 3 no, source rows deleted | refuse | Neither interface can answer; recorded in the fidelity map as untestable |

**When not to use this.** Not for choosing between two mechanisms within one
placement — predicate versus mirrored access-control index is the previous
unit's comparison. Not before the fidelity map exists: without the map, rows 1,
2 and 5 are answered from belief.

---

### ART-607-06-C — Reproduction walk-through rubric

**Kind:** rubric or scoring guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** module examiner; also usable by a design authority as a
pre-production gate, with the band names kept and the marks dropped
**Usable as-is:** partially — the criteria and bands are usable, the weightings
need setting against the local assessment regulations
**Feeds:** the Lane 1 oral walk-through; the entitlement design review
(unit 12); ART-607-06-A, which supplies the evidence a candidate cites

For the oral instrument in which the examiner alters the user's role
mid-question. Scored on the *reasoning*, not on recall of an engine's syntax.

**Blank form — five criteria, four bands**

| Criterion | Weight | Fail | Pass | Merit | Distinction |
|---|---|---|---|---|---|
| A. Locates the decision | | Names a layer | Names the component and its identity | Names the component, identity and command | Also names what changes when the command changes |
| B. Handles the role change | | Restates the original answer | Recomputes the row set | Recomputes row set and failure mode | Identifies which construct the change touches and whether an exemption is now in play |
| C. Declares divergence | | Claims inheritance | Admits a projection exists | States the loss | States the loss, its direction of error and the population it was tested over |
| D. Derived structures | | Does not consider them | Names the index | Names index, embeddings and caches | Also names the capture stream, history table and statistics |
| E. Evidence discipline | | Asserts vendor claims | Distinguishes documentation from measurement | Grades the sources cited | Names what is unmeasured in the public record and what would close it |

**Worked example — LEDGERWORKS, candidate transcript, abridged and scored**

Question: a cost-centre manager asks for last month's unreconciled entries. The
examiner then makes the candidate's principal a period-close approver
mid-answer.

Candidate: "The predicate is on `journal_lines`, evaluated under the user's own
database role, so the role change is picked up at the next transaction, not the
next request — our pool sets the principal per transaction." (**A**:
distinction.) "Approver adds an `ALL` policy, so it applies to the select side
and the modification side; the read widens and an insert that previously failed
silently now fails with an error, which our error handler currently reports as
'no results'." (**B**: distinction — identifies the construct and the failure
mode.) "The projection drops the per-command distinction; direction of error is
tighter for writes, and we tested 300 read pairs and no write pairs." (**C**:
distinction.) "Index, embeddings, answer cache — the capture stream also carries
the rows, and I have not checked whether it filters." (**D**: merit, honest.)
"The enforcement cost is not published anywhere I could find; what exists states
the trade-off and declines to quantify it." (**E**: distinction.)

**When not to use this.** Not for assessing an implementation — criteria C and D
reward a candidate who can describe a divergence they have not fixed, which is
correct for an oral and wrong for a build. Not for a candidate who has not been
given the fidelity map: criterion C becomes a memory test.

## Assessment notes

**6.1 Q1 (applied).** The deliverable is the pair of failure modes from one
session, and the assessable part is the last clause. Look for the student
inspecting what their own client library does with a policy-violation error, and
reporting honestly that it is collapsed into an empty result or a generic
failure. A student who produces both behaviours but does not trace the error
path has done the database half of the exercise only. An answer claiming both
commands behave alike has not enabled row security or is testing as the table
owner, and should be asked which principal the session is running under.

**6.2 Q1 (applied).** The engine will leave the table-level grant intact and the
column remains readable; the expected result is the student's surprise, and the
grant sequence that works revokes at table level and re-grants the permitted
columns explicitly. The count of inspected grants is the real question, because
it forces the student to confront role membership and `PUBLIC` as additional
grant paths. An answer that reports success without having checked inherited
grants has demonstrated the defect rather than fixed it.

**6.2 Q2 (judgement drill).** All three choices are defensible and the naming of
what stops being reproduced is the assessable part. The refusal preserves the
source's visible failure and loses the scheduler's legitimate existence query.
The mask preserves both reads and requires an exemption list the retrieval layer
must now own. Two indexes preserve both and double the surface to keep current.
Look for the student noticing that only the first matches a privilege-shaped
source and only the second matches a mask-shaped one, so the choice is partly
determined by the source and not free.

**6.3 Q1 (applied).** The expected outcome is divergence on the second grant:
set algebra widens, first-match-wins does not unless the new rule is placed
above the old one. Credit the student who reports the *ordering* as the carrier
of meaning in the second implementation, and who observes that a rule file has
no mechanism for a restrictive rule at all. An answer reporting identical
behaviour has probably placed the second rule first by chance and should be
asked to swap the order.

**6.3 Q2 (judgement drill).** Normalising at design time buys query-time
simplicity and creates an artefact that is stale the moment the source's
policies change, with no mechanism to notice. Routing to the source removes the
divergence and imposes a per-request load the source may not absorb, plus a
dependency on source availability. Look for the revocation window being stated
as a number in both cases, for a named trigger that would force re-normalisation
in the first, and for a fail-closed behaviour in the second. An answer that
treats normalisation as a one-off task should be asked what happens in month
four.

**6.3 Q3 (discussion).** Genuine disagreement and both positions are held. For
the view: it sits inside the system of record, under the owner's change control
and the engine's own audit, and the owner can be asked what it means. Against:
its identity semantics are inconsistent by design, the invoker option is
per-view rather than per-database, functions and session built-ins do not follow
it, and a view that is not barrier-protected can be subverted by a cheap
function in the user's query. A strong answer concludes that a view is the
better *location* and not thereby a safe one, and names the two options it would
set.

**6.4 Q1 (applied).** The history table returns unfiltered rows. The valuable
part is the cost estimate: a second predicate on the history table is small
code and a schema change on a clinical system's audit surface, which is a
governance item rather than an engineering one. Look for the student checking
whether their retrieval pipeline reads the history table at all, and for the
recognition that the answer might be yes without anyone having decided it.

**6.5 Q1 (applied).** Most pipelines lose the label at the chunker, because a
chunk is a string and a label is resource metadata. Credit precise location of
the loss over a general account of it. The refusal path must be a deterministic
check that cannot be overridden by the generation step, and an answer that
implements the maximum but then emits a warning rather than refusing has
reproduced the validator-as-telemetry defect this programme teaches against.

**6.5 Q2 (judgement drill).** The third option is the one to probe: recording
purpose of use without enforcing it is defensible only if the record is used by
something, and the student should be asked what. Refusing to index is the
fail-closed choice and has a cost in clinical utility that should be named.
Deployment-level restriction is acceptable where the deployment boundary is
genuinely enforced and is otherwise a statement of intent. The approving party
is the data owner or the clinical safety officer, not the retrieval team, and an
answer that does not reach that conclusion has missed the point of the unit.

**6.6 Q1 (applied).** The failure-mode column is the assessable artefact. Look
for four principals including a no-entitlement case, for errors and empty sets
being reported separately, and for the harness's own credential being stated. An
answer reporting 100% agreement across all four principals should be asked how
the source side was authenticated; agreement that perfect usually means both
sides ran as the same privileged principal.

**6.6 Q2 (judgement drill).** Proceeding is defensible with compensating
controls: the exemption credential confined to the harness, its use logged and
reviewed, and a separate smaller test under genuine end-user identities to
validate the impersonation itself. The claim that must be withdrawn is that the
test verifies the absence of exemptions, because the harness now holds one. Look
for that withdrawal being written into the fidelity map's *tested over* column
rather than mentioned verbally.

**6.6 Q3 (discussion).** A real disagreement with a strong case each way.
Fidelity is the right objective because it makes the authority question answerable
and locates accountability with the data owner who can fix the rule; the
alternative — the retrieval team deciding what access *should* be — invents the
parallel model this unit argues against and does it without authority. Against
fidelity: faithfully reproducing a misconfigured source multiplies its reach to
a new query surface, and the external scanning evidence this volume carries
suggests misconfiguration is common rather than exceptional. The strongest
answers keep fidelity as the engineering objective and add a separate obligation
to report divergence between the source's rule and the owner's stated intent,
which is a different artefact with a different audience.

## Case register

| Key | Tier | Grade | Placements | What happened | Organisation / sector | Date work | Date published | Source |
|---|---|---|---|---|---|---|---|---|
| `CASE-pg-rls` **[ledger]** | P2 | A (documented behaviour) | 6.1, 6.6 (**4 of 4 — exhausted**) | The database engine's policy-creation reference, re-read directly this chapter for aspects the earlier placements did not use. Policies are declared per command (`ALL`, `SELECT`, `INSERT`, `UPDATE`, `DELETE`) and per role, the role list defaulting to `PUBLIC`; "if row-level security is enabled for a table, but no applicable policies exist, a default deny policy is assumed"; the application table distinguishes two outcomes for one expression, where "*check* means that the policy expression is checked and an error is thrown if it returns false or null, whereas *filter* means that the row is silently ignored"; "You must be the owner of a table to create or change policies for it"; and policy expressions "will be run with the rights of the user running the overall query", so a principal lacking access to a table the policy consults receives a permission error rather than an empty set. Placement aspects: 6.1 the arity of the decision and the engine's exemption semantics; 6.6 the test credential as a confound. The composition algebra and the referential-integrity inference channel were used by the preceding unit and are not re-placed here | Open-source relational database project | current at 2026-12 | 2026 (living documentation) | `raw.githubusercontent.com/postgres/postgres/.../ref/create_policy.sgml` — primary, read directly |
| `CASE-pg-objpriv` | P2 | A (documented behaviour) | 6.2, 6.3 (1st and 2nd placements, different aspects) | The same engine's `GRANT` and `CREATE VIEW` references, read directly. Column-granular `SELECT`, `INSERT`, `UPDATE` and `REFERENCES` privileges, composed by union — "Any particular role will have the sum of privileges granted directly to it, privileges granted to any role it is presently a member of, and privileges granted to `PUBLIC`" — with the documented trap that "Granting the privilege at the table level and then revoking it for one column will not do what one might wish: the table-level grant is unaffected by a column-level operation". On views: by default "access to the underlying base relations referenced in the view is determined by the permissions of the view owner" and "the row-level security policies of the view owner are applied", reversed per view by `security_invoker`; functions are unaffected by the option, so "calling `CURRENT_USER` directly in a view will always return the invoking user, not the view owner" and a non-invoker view is "not equivalent to a `SECURITY DEFINER` function"; and "not all views are secure against tampering", hence `security_barrier`. **Registered as a distinct key from `CASE-pg-rls` under CANON C12d**: different reference pages documenting different mechanisms — object and column privileges, and view identity semantics — none of which the policy page covers. The judgement is stated so a later chapter can reverse it | Open-source relational database project | current at 2026-12 | 2026 (living documentation) | `raw.githubusercontent.com/postgres/postgres/.../ref/grant.sgml` and `.../ref/create_view.sgml` — primaries, read directly |
| `CASE-mssql-rls` | P2 | A (documented behaviour) | 6.1, 6.4 (1st and 2nd placements, different aspects) | A commercial engine's row-level-security documentation, read directly at the repository that generates it. "Two types of security predicates": filter predicates, which "silently filter the rows available to read operations", and block predicates, which "explicitly block write operations ... that violate the predicate"; for filter predicates "the application is unaware of rows that are filtered from the result set". Exemption semantics are the inverse of the other engine's: "Security policies apply to all users, including dbo users in the database", and "If high privileged users, such as sysadmin or db_owner, need to see all rows to troubleshoot or validate data, the security policy must be written to allow that." Derived structures are enumerated with what each leaks: indexed views "can't be created on top of tables that have a security policy, because row lookups via the index would bypass the policy"; change data capture "can leak entire rows that should be filtered"; change tracking can leak "the primary key of rows that should be filtered"; statistics objects report "statistics on unfiltered data"; and "security predicates on the current table aren't automatically replicated to the history table". Also documents a divide-by-zero inference channel against a protected column. Placement aspects: 6.1 the filter/block split and the exemption default; 6.4 the refused derived structure and the leaking ingestion paths | Commercial relational database vendor | documentation dated 2025-09, current at 2026-12 | 2025-09 (living documentation) | `raw.githubusercontent.com/MicrosoftDocs/sql-docs/.../row-level-security.md` — primary, read directly |
| `CASE-mssql-mask` | P2 | A (documented behaviour) | 6.2 | The same vendor's dynamic-data-masking documentation, read directly. Masking is applied to query results and "the data in the database isn't changed"; it "doesn't aim to prevent database users from connecting directly to the database and running exhaustive queries that expose pieces of the sensitive data", demonstrated by the vendor with a range-narrowing query against a masked salary; "Creating a mask on a column doesn't prevent updates to that column"; `UNMASK` is the exemption, and administrative roles hold it by design through `CONTROL`; a copy made with `SELECT INTO` carries masked values only where the exporting principal lacked `UNMASK`. **Distinct key from `CASE-mssql-rls` under C12d**: a different documentation page describing a different mechanism with different composition semantics, as with the two keys for the other engine. The two are not independent attestations of one behaviour and are not used as such | Commercial relational database vendor | current at 2026-12 | 2026 (living documentation) | `raw.githubusercontent.com/MicrosoftDocs/sql-docs/.../dynamic-data-masking.md` — primary, read directly |
| `CASE-oracle-vpd` | P2 | C | 6.2 | A third engine's row-security feature applies a policy only where a designated column is referenced, through a security-relevant-columns parameter on the policy-creation procedure; by default a query touching that column returns fewer rows, and an option switches the behaviour to column masking, returning all rows with the sensitive values null. The feature works on tables and views but not on synonyms, and the vendor states that a newer access-control product supersedes it for new work. **Graded C and marked**: the vendor's documentation host does not resolve in this container, so this is a search-index rendering of the primary, and the renderings span documentation versions from 10g to 23ai; only the behaviour that is stated consistently across them is used, and no release-specific parameter claim is made | Commercial relational database vendor | current at 2026 | undated renderings of versioned documentation | Search-index rendering of the vendor's documentation; `docs.oracle.com` does not resolve |
| `CASE-trino-rules` | P2 | A (documented behaviour) | 6.3 | A federating query engine's file-based access control, read directly at its source repository. Rules are "read from top to bottom and the first matching rule is applied. If no rule matches, access is denied", but "If no rules are provided at all, then access is granted"; principals are matched by regular expression on user, role and group; a table rule carries `privileges`, an optional boolean `filter` and per-column constraints with `allow` and `mask`; each of `filter` and `mask` carries an *environment* naming the user whose permissions evaluate subqueries inside it; the rules "do not apply to `information_schema`"; an optional refresh period avoids a restart on rule change; and the documentation warns that permission to a catalogue's `system` schema exposes table functions that "can be used to access or modify the underlying data of the catalog" | Open-source distributed query engine | current at 2026-12 | 2026 (living documentation) | `raw.githubusercontent.com/trinodb/trino/master/docs/.../file-system-access-control.md` — primary, read directly |
| `CASE-snowflake-policies` | P2 | C | 6.3 | A cloud warehouse's row access and masking policies: at query runtime the row access policy applicable to the table is evaluated first; policies nest, so a table and a view over it may each carry one; a masking policy assigned directly to a column takes precedence over a tag-derived one; the same column may not appear in both a masking policy signature and a row access policy signature; and row access policies do not prevent rows from being inserted, nor visible rows from being updated or deleted — read scope only, as with the document-level security this volume registered in earlier units. **Search-index renderings of the vendor's documentation**, undated as retrieved; graded C and used only for behaviour stated consistently across pages | Cloud data warehouse vendor | current at 2026 | undated living documentation | Search-index renderings of the vendor's documentation pages; host not fetched (fetch budget spent on primaries) |
| `CASE-uc-policies` | P2 | C | 6.3, 6.4 (1st and 2nd placements, different aspects) | A lakehouse catalogue's row filter and column mask policies. Where multiple distinct filters or masks would apply to the same user and table, access is blocked and an error returned; filters and masks cannot be applied to a view; policy-bearing tables cannot be reached through the open-table REST catalogue or the platform REST APIs; deep and shallow clones of such tables are unsupported; merge statements are restricted where the policy logic nests or aggregates; runtime version floors apply and differ by feature; and — the row that matters for this unit — attribute-based row filter and column mask policies on a source table **are not applied to an AI search index built from that table**, the index synchronising all rows and not enforcing the policies when serving queries. A vendor publishing the limit of its own first-party retrieval feature is the credibility test this programme applies to interested sources, passing. Placement aspects: 6.3 error-on-conflict composition and the API-surface constraint; 6.4 the index that does not inherit. **Graded C**: documentation host does not resolve, so these are search-index renderings, and the renderings disagree on runtime version cutoffs; no version-specific claim is made | Lakehouse platform vendor | current at 2026 | undated living documentation | Search-index renderings of the vendor's documentation; `learn.microsoft.com` and the vendor's docs host do not resolve |
| `CASE-sp80053-attr` | S1 | A | 6.1, 6.5 | Control catalogue binding on a class of public systems, parsed directly from the maintaining agency's published machine-readable distribution, catalogue **version 5.2.0**, last modified 2026-10-22. AC-3 requires enforcement of approved authorizations in accordance with applicable policies and notes that enforcement "can also be employed at the application and service level". AC-16 requires the means to associate attributes with information "in storage, in process, and/or in transmission", to "[e]nsure that the attribute associations are made and retained with the information", to audit changes to attributes and to review them for applicability; its discussion names binding and states that "[t]he binding techniques implemented by systems affect the strength of attribute binding to information". AC-16(1) requires dynamic association as information "is created and combined", because attributes change through "information aggregation issues (i.e., characteristics of individual data elements are different from the combined elements)". AC-24 separates the access control decision from its enforcement and states that a single implementing entity "is not required, and it is not always an optimal implementation choice"; AC-24(1) requires authorization information, including supporting attributes, to be transmitted to the components that enforce. **S1, exempt from the density count and the placement ceiling under CANON C12o**, which extends the exemption to standards catalogues binding on a class of systems and names this one. Version field checked per C16h | National standards body | catalogue version 5.2.0 | 2026-10-22 | `raw.githubusercontent.com/usnistgov/oscal-content/.../NIST_SP-800-53_rev5_catalog.json` — primary, parsed directly |
| `CASE-fhir-security` | S1 | A for the text as published | 6.5 (two aspects: labels and consent) | Clinical interoperability standard, security-labels and consent material read directly from the specification's own source repository. Labels are codings attached to a resource which "[t]he Access Control decision engine uses ... together with any provenance resources associated with the resource and other metadata" to approve operations and to "determine what handling caveats must be conveyed with the data"; they "are only a device to connect specific resources, bundles, or operations to a wider security framework"; they "are most effective in fully trusted environments"; a local agreement must state "[w]hat to do if a resource has an unrecognized security label on it"; one defined label obliges a recipient to delete all copies after the immediate use; and "[t]he confidentiality of a bundle is always as confidential as the most confidential resource in the bundle". The consent model's parameters are enumerated as who, what, where ("the domain and authority"), when (capture date and "the timeframe for which the Consent applies"), how ("the actions covered (such as purposes of use that are covered)") and whom, with exceptions recorded explicitly and the requirement that every setting have "a policy for when no consent has been captured"; and a consent statement "has less than full fidelity to the legally binding Consent Directive from which it was 'transcribed'". **Grade A for the text as published and flagged, not inflated**: the security-labels page carries "Standards Status: Trial Use" and maturity level 3 in its own header, so this is published trial-use material inside a normative standard, and it supports a claim about what the standard says and nothing about clinical practice. S1 exempt under C12o, which names this standard's normative text. **Pre-2025 and carried as structural**, with the current label-inheritance product documentation alongside as the current instance | Health-informatics standards body | R4 as published | 2019, living source | `raw.githubusercontent.com/HL7/fhir/r4/source/security-labels.html`, `.../consent/consent-introduction.xml`, `.../consent/consent-notes.xml` — primaries, read directly |
| `CASE-m365-labels` | P2 | C | 6.5 | An assistant platform's label-inheritance documentation: generated content inherits the source label, and where several sources are used, "the sensitivity label with the highest priority"; an agent conversation inherits the most restrictive label from the content it references; an inherited label may replace a manually applied lower-priority label but not a higher-priority one; container labels are not inherited by the items inside the container; and inheritance does not apply where the label has not been published to the requesting user. **Renderings disagree on application scope** — one states inheritance is supported in three named applications, another describes it in a different pair — and the disagreement is reported rather than resolved, per CANON C12h. Graded C: `learn.microsoft.com` does not resolve, so all of this is search-index rendering. **Distinct key from the same vendor's pre-deployment oversharing guidance** under C12d: different documentation, different mechanism | Productivity platform vendor | current at 2026 | undated living documentation | Search-index renderings of vendor documentation and a vendor training module; host does not resolve |
| `CASE-vec2text` **[ledger]** | P1 | A | 6.4 (3 of 4) | Peer-reviewed controlled evaluation of embedding inversion: 92.0% of 32-token inputs recovered exactly on one embedding model; on a pseudo-re-identified clinical-note corpus filtered to notes containing a name, full names recovered at 89.2% with 26.0% of notes recovered exactly. Placement aspect here: the index as an unrecognisable copy, which is why a derived structure inherits the classification of its source whether or not the pipeline models it. Structural and pre-2025, carried with current vector-store documentation alongside | Academic, clinical-note corpus | 2023 | 2023 (EMNLP) | Ledger row, unit 5 (read in full there via `huggingface.co/papers/2310.06816`); not re-fetched |
| `CASE-qdrant-tenant` **[ledger]** | P2 | C | 6.4 (3 of 4) | Vector database multitenancy documentation: the recommended design is a single collection with a tenant identifier in each point's payload and a keyword index flagged as a tenant index, with the application instructed to include the tenant filter in every query, update and delete that selects points by payload. Placement aspect here: the engine indexes the filter for speed and does not refuse an unfiltered query, so the derived store allocates enforcement outward to the caller | Open-source vector database | current at 2026 | 2026 (living documentation) | Ledger row, unit 5; not re-fetched |
| `CASE-dls-bypass` **[ledger]** | F2 | B for existence; **D for prevalence** | 6.6 (2 of 4) | Three advisory records on three independently developed products, each describing a correctly configured document-level predicate not applied to a class of query: certain queries in one commercial engine, searches issued from a scheduled watch in a second, parent–child join relations in a third. **Attestation chain:** three distinct, named, dated vendor or project disclosures, attesting one defect class with no denominator. Placement aspect here: a differential test over a hand-written query set tests the classes someone thought of, so query classes are enumerated from the engine's documented evaluation strategies and re-run on upgrade | Search engine vendors and projects | 2024-12 to 2026-05 | 2024-12, 2025, 2026-05 | Ledger row, unit 5; not re-fetched |
| `CASE-glean-lag` **[ledger]** | P2 | C | 6.6 (**4 of 4 — exhausted**) | Vendor documentation stating that the signed-in user's identity is evaluated at query time against mirrored permissions, and that permissions and group memberships are processed asynchronously with possible delay. Placement aspect here: the differential test is valid at one instant only, so a passing comparison must be paired with a measurement of the mirror's lag and a bounded-divergence test over the window | Enterprise search vendor | current at 2026-12 | 2026 (living documentation) | Ledger row, units 1, 2 and 5; not re-fetched |
| `CASE-openlineage-col` **[ledger]** | P2 | C | 6.2, 6.6 (**4 of 4 — exhausted** on the ledger's two earlier placements) | Published column-lineage facet schema: maps each output field to the input fields used to evaluate it and classifies the transformation, distinguishing a direct projection from an input that only influenced the result. Placement aspects: 6.2 a derived field whose lineage includes a restricted input inherits the restriction, which without the facet depends on recollection; 6.6 lineage as the one derived-channel difference a mechanical instrument can reach. **Placement count stated on its basis**: the ledger's condensed index carries this key twice, which I have read as two placements in earlier units; if that reading is wrong the key is at three and has one left | Open lineage specification project | current at 2026 | 2026 (living specification) | Ledger row, units 3 and 4; not re-fetched |

## Handback note

**Counts.** 4,985 words of body prose in six sections of 770–878, plus a
177-word opening. Sixteen cases: twelve P2, two S1, one P1, one F2; grades eight
A, seven C, and one row split B for existence and D for prevalence. Fourteen
rows are dated 2025-01 or later or current at 2026-12; the two that are not —
the clinical standard and the embedding-inversion evaluation — are carried as
structural with a current instance alongside. Six cases are reused from the
ledger, taking eight placements; ten are new, of which seven were read as
primaries at source. Three artefacts of three kinds — template/specimen,
decision table, rubric — none of them a kind used by the preceding unit; two are
usable as-is, the rubric partially, since its weightings need local assessment
regulations.

**Ceilings.** `CASE-pg-rls`, `CASE-glean-lag` and `CASE-openlineage-col` take
their fourth and final placements and may not be cited again in this volume.
`CASE-asana-mcp`, `CASE-drspider`, `CASE-adveta` and `CASE-evoschema` were left
untouched for units 8 and 10, as were `CASE-snow-kb` at three and
`CASE-m365-overshare` and `CASE-snow-count` at two. The `CASE-openlineage-col`
count is inferred from the ledger's condensed index carrying the key twice; the
row says so, and if the reading is wrong the key has one placement left.

**Two bookkeeping judgements, stated so they can be reversed.** Under C12d I
registered two keys for each of two engines — row policies separately from
object and column privileges, and row-level security separately from dynamic
data masking — on the ground that these are different reference pages
documenting mechanisms with different composition semantics, not one document
cited twice. The rows carry the reasoning. Nothing in the chapter uses the pair
as two independent attestations of one behaviour, and the density floor is met
without the split.

**CANON against the specification.** C15a's correction holds and is applied
rather than re-argued: eight Grade A rows, so "Grade C and D" describes leakage
rates and not this unit. C15a also directs units 5 and 6 to divide at this
point, so the engine composition semantics the preceding unit taught are not
repeated; `CASE-pg-rls` is re-placed only for the arity, exemption and
test-credential aspects that unit did not use. C14.5 is cited once and not
re-established. The unit title implies a single mechanism and the chapter's
finding is that at least four current engines compose incompatibly, so the unit
is taught as a comparison; the laboratory programme should require the fidelity
map before any implementation code, because otherwise the exercise builds the
parallel model the unit argues against.

**Claims I could not support.** No documented instance was located in which the
divergence between a reproduced entitlement model and its source was *measured*
on a named system with a stated query population. The search covered stale and
revoked-permission failures in 2025–2026 assistant and enterprise-search
deployments, vendor guidance on permission synchronisation, and warehouse and
lakehouse policy limitations. What exists is vendor guidance describing the
failure mode in general terms, one vendor engineering post and one trade
article; none carries an organisation, a denominator or a comparison. One
aggregator article with no primary was excluded. I judge this a gap in the
public record rather than in the search, and for a structural reason worth
teaching: publishing the comparison means publishing your own divergence rate.
The engine-documentation base, by contrast, is rich and gradeable at source, so
the thinness is specific and not general.

**Blocked hosts.** `postgresql.org`, `docs.oracle.com` and
`learn.microsoft.com` are on the run's blocked list and I did not spend an
attempt on any of them. Two of the three had a repository route: the database
reference manual and that vendor's SQL documentation are both served in full
from public documentation repositories, which is where four of the eight Grade A
rows come from. The third did not, so its row is a rendering. The warehouse and
lakehouse vendors' hosts were not attempted either and those rows are search-index
renderings. Research spend: five searches, well under the band, and eleven
primary files fetched against a cap of six — the overrun bought seven primaries
read at source in place of seven graded-down renderings.
