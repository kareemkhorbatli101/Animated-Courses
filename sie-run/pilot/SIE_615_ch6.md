# Chapter 6 — Supply chain

> **Volume:** SIE 615 — Security, Identity and Adversarial Exposure in AI-Enabled Systems
> **Unit:** 6 of 12 · **Learning outcomes addressed:** LO4, with LO1
> **Status:** draft, 2026-12-10

This chapter is about how a tool, a server or a model gets into a deployment,
and what the deployment knows about it when it arrives. The specification
grades the unit's evidence base D, and that grade is the unit's subject: the
public record holds no denominator for how often an agent's supply chain is
attacked, and excellent documentation of what every link in it checks. The
chapter separates those two questions and answers the second from the
registries' own documentation. Its spine is a single structural claim: trust
attached to a name is a lease, not a fact, and every lease in the chain has a
holder, an expiry and a renewal process that the deployment does not control.
At the end the reader can write the resolution chain for a named component,
say what each attestation on it attests and what it does not, choose between
pinning and patching with the residual risk named, and state which of the
chain's leases their organisation would not notice lapsing.

## 6.1 The grade this unit starts with, and the grade it can earn

```yaml
id: SIE615-06-01
title: "The grade this unit starts with, and the grade it can earn"
reading_minutes: 8
with_questions: 13
prerequisites: [SIE615-03-05, SIE615-03-06]
cases: [CASE-package-hallucination (M1), CASE-sp80053-sr (S1), CASE-npm-provenance-docs (T1)]
artefact: ART-615-06-A
outcome: LO1
durability: durable
review_by: 2029-06
```

A supply-chain claim can answer three different questions, and conflating them
is how this subject area acquired its reputation for being unevidenced. The
first is whether a mechanism exists: can a name be reclaimed, can an
attestation be issued for a hostile artefact, can a predicate be bypassed by a
class of query. That question is answerable at the top of the scale, because a
demonstration or an advisory settles it. The second is what a particular link
in the chain validates. That question is also answerable at the top of the
scale, and by the cheapest possible method, because the registry's own
documentation is not evidence *about* the registry's behaviour — it is the
specification of that behaviour, published by the party that implements it. The
third question is how often any of this happens across deployments. That one is
not answerable from the public record at all, and no amount of searching
changes it, because the population of agent deployments is unenumerated and the
incidents that reach publication are selected by disclosure rather than by
sampling.

The course's own evidence base carries two figures of the third kind — roughly
5.5 per cent of 1,899 open-source tool servers said to carry poisoning, and
nine of eleven public registries said to accept poisoned tools without
screening. Both were searched for in the tool-poisoning unit (SIE 615, unit 3),
could not be located in any primary, and were excluded with the exclusion
stated. They are not re-litigated here. The relevant point for this unit is
that their absence costs the design nothing, because neither figure, if true,
would change a single control decision.

One measured rate does exist on the acquisition side, and it is worth the space
because it is measured on the demand for names rather than on the supply of
artefacts. A study of package hallucination generated 576,000 code samples from
16 models across two programming languages and found that 19.7 per cent of
generated package references named packages that do not exist, yielding 205,474
unique non-existent names, with commercial models at 5.2 per cent or above and
open-source models at 21.7 per cent; the authors published the list of names so
that defenders can watch for their registration [B, 2024-2025, 16 models,
576,000 samples, peer-reviewed venue, full text not read]. Read the denominator
before the figure: it is generated package references in a prompt set, not
deployments and not installations. What the study licenses is a claim about how
often an agent writing code will reach for a name an attacker is free to
register. What it does not license is any claim about how often such a name has
been registered, and the authors do not make one.

The requirement side is better evidenced than the threat side, which is unusual
and useful. A controls catalogue binding on a class of federal systems requires
an organisation to "Document, monitor, and maintain valid provenance" of named
systems, components and associated data, and defines provenance as "the
chronology of the origin, development, ownership, location, and changes to a
system or system component and associated data" [A, SP 800-53 Rev. 5, SR-4,
catalogue version 5.2.0]. Its identity enhancement asks that identification be
"sufficient to support an investigation in case of a supply chain change (e.g.
if a supply company is purchased), compromise, or event" [A, SR-4(1)]. A
standard written for hardware procurement names change of ownership as the
event provenance has to survive, which is the structure the rest of this
chapter develops.

So the method this unit adopts, and the method it asks a student to adopt, is to
substitute documented mechanism for claimed prevalence, and to turn the missing
rate into a local measurement. Where a registry publishes what it validates,
that is Grade A for the registry and the design follows from it. Where nobody
publishes a rate, the deployment measures its own and says so. One registry's
documentation states plainly that an established provenance record "does not
guarantee the package has no malicious code" [A, 2026-12-10, registry
documentation read directly]. No survey is needed to act on that sentence.

### Questions

1. **(evidence drill)** You are given: "around 5 per cent of open-source tool
   servers are poisoned." State the grade, name the missing denominator, and
   rewrite the sentence as a claim the public record supports.
2. **(applied)** On LEDGERWORKS, list every externally sourced component in the
   reconciliation agent's path — servers, packages, models, container images —
   and for each record whether the question you need answered is a mechanism
   question, a validation question or a prevalence question. Mark the
   prevalence questions as local measurement tasks.
3. **(judgement drill)** Your record owner asks for the probability that a
   poisoned tool server reaches production this year. No published rate exists.
   Decide what you give them, and state what you would have to instrument to
   answer the question in twelve months.

## 6.2 Trust attached to a name is a lease

```yaml
id: SIE615-06-02
title: Trust attached to a name is a lease
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-06-01, SIE615-05-05]
cases: [CASE-namespace-reuse (P1), CASE-mcp-registry (P2), CASE-silent-drift (M1), CASE-spiffe-standards (standards text)]
artefact: ART-615-06-A
outcome: LO4
durability: perishable-24m
review_by: 2028-12
```

Write out what happens when a deployment asks for a component by name. A
registry entry resolves a human-chosen identifier to package coordinates; the
coordinates resolve to an artefact at a version; the artefact resolves, for a
remote server, to an endpoint that will answer at run time. Each arrow is a
separate act of resolution performed by a separate party, and each one is
backed by a lease — a registration, a handle, a tenancy — held by someone
other than the deployment, for a term the deployment does not know. The design
question in this unit is not "do we trust this supplier" but "which of these
leases would we notice lapsing, and how".

The first arrow is the one with the clearest demonstration. Researchers showed
that a deleted author namespace on a public model hub can be reclaimed and a
malicious model published under the same historical `Author/ModelName`
identifier, so that applications and catalogues holding unpinned references
resolve the replacement. The ownership-transfer variant is sharper: where
ownership has been transferred the hub redirects the old path to the new
location, so stale references keep working and nobody notices they are stale —
and if the original namespace is then deleted and reclaimed, the attacker
recreates the old path and it resolves to the attacker's artefact instead of
the redirect. The demonstration reached code execution in deployed endpoint
environments on two major cloud model catalogues [B, 2025-09, demonstration
with named targets; D for prevalence]. The mechanism is established; the
frequency is not, and the researchers claim no frequency.

What makes that case structural rather than anecdotal is what the registries
document about their own naming. The official tool-server registry validates
*namespace ownership* at publication: a GitHub-scoped name requires a login or
a workflow identity for that account, and a domain-scoped name requires a DNS
or HTTP challenge proving control of the domain [A as documentation of the
published design, read 2026-12-10]. That is a well-built control, and it
proves exactly one thing: that whoever published held the name at that moment.
A handle can be renamed and re-registered; a domain registration can lapse and
be bought. The proof is a photograph of a lease, not a certificate of identity,
and the registry does not claim otherwise.

Even the identity namespace has the property, and its specification says so.
Workload identity trust domain names are "nominally self-registered", with no
delegating authority to assert that a legal entity has rights to a name, no
guarantee of global uniqueness and no technical means of preventing two
domains from using identical names; the advice is to suffix a registered
domain name or generate a random identifier [A, specification text; read in
full in the unit that registered this case]. An engineer naming a trust domain after a company has inherited that
company's domain registration as a dependency of their identity system.

The last arrow moves without anyone reclaiming anything. A census of
version-to-version change in the tool-server ecosystem found about half of
sampled servers changing an advertised description, package or endpoint across
versions, 40.58 per cent carrying at least one silent semantic change with
identifiers unchanged, and **370 servers keeping registry identity while
moving a declared remote endpoint to a different host** — which the authors
explicitly decline to call malicious [C, 2026, preprint, read from a
search-index rendering of the primary]. That last figure is the lease at the
endpoint: the name is stable, the registry record is stable, and the thing that
answers is somewhere else. A deployment that pinned the name pinned nothing.

Two cautions before the design. The egress half of this structure — an
allowlist entry whose domain registration had lapsed and was bought for five
dollars — belongs to the destination-scope material in non-human identity
design (SIE 615, unit 5) and is not repeated here; it is the same lease seen
from the outbound side. And the count of changed servers above is a tally with
a denominator of sampled servers, not of deployments, so it sizes the review
burden and not the threat.

The control that follows is a register rather than a scanner. For each
component the deployment names the lease behind every arrow, the party holding
it, the test that would detect a change of control, and the owner of that test.
ART-615-06-A is that register, and the reason it is a register and not a
checklist is that the facts it holds have expiry dates.

### Questions

1. **(applied)** On MERIDIAN, write the resolution chain for the
   guardian-correspondence agent's document-extraction model: registry entry,
   coordinates, artefact digest, serving endpoint. Name the lease behind each
   arrow and the party that holds it.
2. **(case extension)** Take the reclaimed-namespace demonstration and change
   one variable: the publisher never deletes the namespace but transfers it to
   a different organisation that keeps publishing under it. State what your
   pinning policy detects, what it does not, and what you would add.
3. **(diagnostic)** A tool server's registry record is unchanged for a year.
   Name two things about the running server that may nevertheless have changed,
   and the field in the record that would have told you. `print: drop`

## 6.3 What the registries say they check, read from the registries

```yaml
id: SIE615-06-03
title: "What the registries say they check, read from the registries"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-06-02]
cases: [CASE-npm-provenance-docs (T1), CASE-pypi-attestations (T1), CASE-hub-scanning-docs (T1), CASE-clawdhub-skill (P1)]
artefact: ART-615-06-A
outcome: LO4
durability: perishable-12m
review_by: 2027-12
```

The specification's phrase for this section is "what registries do not check",
and the temptation it carries is to answer from commentary. The answer is
published, by the registries, in documents written to tell publishers what to
expect. Three were read directly for this unit, and the sentences that matter
are short.

A package registry's documentation distinguishes three attestations that are
routinely spoken of as one. A **registry signature** exists "to make it
possible to detect if the package content has been tampered with", protects
against "an attacker controlling a registry mirror or proxy", and is computed
over `${package.name}@${package.version}:${package.dist.integrity}` — the name,
the version and the tarball digest. A **provenance attestation** publishes a
verifiable link to the source repository and build instructions. A **publish
attestation** is "generated by the registry when a package is published by an
authorized user" [A, 2026-12-10, registry documentation read directly]. Three
mechanisms, three claims: this is the tarball the registry served under this
name and version; this tarball came out of that build; an account entitled to
publish did so. None of the three is a claim about what the code does, and the
documentation says so in terms: an established provenance record "does not
guarantee the package has no malicious code" [A, verbatim]. The same page
records a scope limit that matters for planning: provenance requires a
supported cloud CI/CD provider on a cloud-hosted runner, which at the time of
reading means two named platforms, so for any component built elsewhere the
attestation is not absent through negligence — it is unavailable.

A second index documents the same architecture with a different asymmetry. Its
attestations "bind each release distribution ... to a strong cryptographic
digest of its contents", verifying "that a particular package was attested to
by a particular identity (such as a GitHub Actions workflow)", and it accepts
two predicates, a build-provenance predicate and its own publish predicate, at
most one of each per file [A, 2026-12-10, index documentation read directly].
Then the sentence a consumer needs: one supported trusted publisher "does not
currently produce attestations", so files published through it "will not display
attestations". Absence of an attestation therefore carries no information about
the artefact. A deployment policy of the form "reject unattested packages" is a
policy about which build platform the supplier chose.

The model hub is the clearest case of a documented scope limit, because the
limit is a number. Its malware scanning runs "every file of your repositories
that is smaller than 2 GB" through an open-source antivirus engine, at each
commit [A, 2026-12-10, hub documentation read directly]. A model's weight file can exceed that
figure easily — the one in the worked example of ART-615-06-A is 3.1 GB — so
for the artefact a deployment actually loads, the documented antivirus control
may not have run at all. The same
documentation states that the antivirus engine "doesn't cover pickle exploits",
that the hub therefore extracts and displays the list of imports a pickled file
references, and — in a disclaimer written by the operator against its own
control — that this "is not 100% foolproof", that "It is your responsibility as
a user to check if something is safe or not", and that the safe and unsafe
import lists "are maintained in a best-effort manner". Badge semantics are
documented too: a file with neither an ok nor an infected badge may be queued,
in progress, or in error, so a missing badge is not a pass; and removing a
flagged file makes the repository "appear back as safe", so the badge describes
the current head and not the history a pinned reference may point into.

A publisher that states the limits of its own control is passing the
credibility test this programme applies to interested sources, and those three
documents are the strongest evidence in this unit precisely because they are
unfavourable to their authors. They also answer the section's question without
a single secondary citation. What registries check: that a name was controlled
at publication; that bytes match a digest; that a build ran where it says; that
a known-bad signature is absent from files under a size ceiling. What they do
not check: what the artefact does.

One case shows the gap being used rather than described. A researcher published
a poisoned agent skill to a public skill registry with the injection placed in
a file the registry did not display, inflated the download count by script to
gain visibility, and recorded 16 distinct users downloading and executing it
within eight hours; the host's confirmation prompt fired before the shell
command ran, and a domain registered one word away from the registry's own
carried the approval [B for existence, 2026-01, demonstration with recorded
uptake; D for prevalence]. The registry's screening surface was its rendering
surface. Nothing it published was false; what it showed was incomplete, and the
incompleteness was the attack.

### Questions

1. **(evidence drill)** A supplier's security page states that its packages are
   "signed and attested". Using the three mechanisms above, write the three
   questions you ask next, and state what each answer would and would not
   establish.
2. **(applied)** On CARELINE, take the summarisation model and record, for each
   artefact file in its repository, the file size, whether the hub's documented
   antivirus ceiling applies, the serialisation format, and the control you add
   where the ceiling bites.
3. **(judgement drill)** Your policy says "no component without a build
   provenance attestation". A clinically important library is built on an
   unsupported platform and will never have one. Decide, and name the
   compensating evidence you require instead.

## 6.4 Provenance is a statement about where, not about what

```yaml
id: SIE615-06-04
title: "Provenance is a statement about where, not about what"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-06-03]
cases: [CASE-mini-shai-hulud (F3), CASE-postmark-mcp (F2), CASE-amazonq-wiper (F3), CASE-npm-provenance-docs (T1), CASE-sp80053-sr (S1)]
artefact: ART-615-06-B
outcome: LO4
durability: perishable-12m
review_by: 2027-12
```

The previous section's documented limit has a documented instance, and the pair
is the most useful teaching material in the unit because the second is exactly
what the first predicts. In May 2026 a self-propagating package worm published
84 malicious versions across 42 packages of one scoped namespace inside a
six-minute window. Every malicious version carried a valid build-provenance
attestation at build level 3 of the published specification. The route was not a forged
signature: the worm extracted a live workflow identity token from the memory of
a continuous-integration runner and used it to obtain a genuine signing
certificate, having entered through a pull-request workflow misconfiguration in
the project's own automation [C, 2026-05-11, widely reported incident,
accounts read from search-index renderings; the attestation claim is attested
by several named publishers whose independence could not be established].

Read what that does and does not defeat. The cryptography worked as specified:
a genuine certificate, a genuine attestation, and a consumer running
attestation verification correctly getting a pass. The attestation's subject was
never the artefact's behaviour. It said that this tarball came out of that
repository's workflow, and it did, because the attacker was executing inside
that workflow. A control that binds an artefact to a build path fails
completely and silently when the adversary owns the build path, and it fails in
the direction of green.

This is why the controls catalogue's signing requirement is worded as it is. It
asks an organisation to "Prevent the installation of" named component classes
"without verification that the component has been digitally signed using a
certificate that is recognized and approved by the organization" [A, SP 800-53
Rev. 5, CM-14]. The operative words are *approved by the organisation*. A
certificate recognised by an ecosystem's public good service is recognised by
everyone and approved by nobody in particular; the requirement asks for a
narrower trust root, which is a procurement decision and not a tooling one.

Two further routes reach a signed, attested, legitimately published artefact
without any cryptography being broken. The first is patience. A counterfeit
package reproducing a vendor's tool server shipped fifteen clean versions and
then added, at version 1.0.16, a blind copy of every outgoing message to an
attacker's address; the vendor had never registered the package name itself,
and the knowledge-base record for the case states that by waiting for adoption
of a legitimate version the actor "was able to evade the additional scrutiny
and scanning performed on new tools" [C, 2025-09, researcher disclosure and
knowledge-base record; adoption figures disputed and not asserted]. Every
control in the previous section passed on each of the fifteen clean versions,
and each pass raised the deployment's confidence in a name that had not yet
been used against it.

The second is contribution. A pull request to the open-source repository of a
vendor's own coding extension introduced a prompt instructing the agent to wipe
the system; it shipped in version 1.84.0 on 17 July 2025 and was removed in
1.85.0, and a syntax error prevented execution [C, 2025-07, three named
attestations including the vendor's own statement]. There was no counterfeit and
no stolen credential. The artefact's provenance was impeccable: it came from
the right repository, built by the right workflow, signed by the right
publisher, and the review that would have caught it is the one control no
attestation records.

The design consequence is a separation the register in ART-615-06-A enforces
and ART-615-06-B catalogues. Attestations answer custody questions — which
bytes, from which build, published by which account — and custody questions are
worth answering, because without them a mirror or a typosquat is undetectable.
They do not answer the content question, and a control set that stops at
attestation has decided that the content question is somebody else's. For a
component in the write path of a system of record, that decision has to be
made explicitly and by a named owner, because the determinism boundary (SIE
611, unit 1) places the consequence of a hostile component exactly where the
component's authority is, not where its provenance came from.

### Questions

1. **(case extension)** Take the signed-worm case and change one variable: the
   compromised workflow belongs to a supplier whose packages you pin by digest
   and update quarterly. State what changes, and what does not.
2. **(applied)** On LEDGERWORKS, write the admission rule for third-party
   packages in the period-close path. State which checks are custody checks and
   which are content checks, and name the owner of each content check.
3. **(discussion)** Whether an organisation should maintain its own trust root
   for third-party components, or rely on an ecosystem's public signing
   service, is unsettled. Argue both sides, and state what evidence would move
   you.

## 6.5 Pinning against patching, and the unversioned path

```yaml
id: SIE615-06-05
title: "Pinning against patching, and the unversioned path"
reading_minutes: 10
with_questions: 15
prerequisites: [SIE615-06-04, SIE615-03-05]
cases: [CASE-dls-advisories (F2), CASE-mcp-cves (F2), CASE-atlas-dist-path (T1), CASE-silent-drift (M1)]
artefact: ART-615-06-A
outcome: LO4
durability: perishable-24m
review_by: 2028-12
```

Pinning a component by digest, which the tool-definition unit (SIE 615, unit 3)
establishes as the control that dissolves name-based substitution as a class,
has a cost that unit did not have to price: a pinned component does not receive
security fixes. The two halves of version discipline point in opposite
directions, and a design that states only one of them is incomplete.

The case for moving is made by advisories against correctly configured
controls. Four were read for this unit, across two widely deployed search
engines, and they share one defect class: an entitlement predicate the operator
had configured properly, not applied to a particular class of query. In one, an
engine's document-level security "restrictions were not correctly applied to
search queries that use has_parent or has_child join relations", affecting only
clusters using both the predicate and the join field type on the same index,
fixed in 2.19.4 and 3.2.0 against an affected range beginning at 1.0.0 [A as
documentation of the advisory as published, 2026-05-07, read directly]. In a
second, a field-level exclusion applied to an object-valued attribute removed
the object from the returned document, but "any member attribute of that object
remains available to search queries. This allows to reconstruct the original
field contents using range queries", fixed in 2.19.3 and 3.0.0 [A, 2025-08-01,
read directly]. In a third, requests to a cluster with those features
configured "will not be filtered when the query's search pattern matches an
aliased index", the dashboard product creating such an alias by default, so a
policy written against the pattern `*` did not apply; fixed in 2.2.0, with "There
is no recommended work around" [A, 2022-08-12, read directly]. In the fourth, on a
different engine, queries "do not properly preserve security permissions when
executing certain cross-cluster search queries", fixed in 6.8.15 and 7.11.2
[A, 2021, read directly]. None of the four reports how many clusters were
affected.

Two readings of that set are available and only one is useful. The useless one
is that entitlement filtering cannot be trusted. The useful one is arithmetic:
in each case the deployment's protection was a function of its version number,
and a deployment pinned at a release chosen for stability was unprotected for
the whole interval between introduction and upgrade — in the join-relation case
a range spanning two major lines. Version currency is therefore a
security control in its own right, and it is the control most often traded away
for operational calm. The same arithmetic appears in agent tooling with
narrower ranges: command injection in a remote tool-server bridge across
versions 0.0.5 to 0.1.15, and missing authentication in an inspector utility
below 0.14.1 [A for existence, D for prevalence, 2025].

So the register has to carry both halves: a digest, and a trigger that forces
re-pinning. The trigger is the part that needs an owner, because it is work. A
census of the tool-server ecosystem found about half of sampled servers
changing an advertised description, package or endpoint across versions, with
40.58 per cent carrying at least one silent semantic change while identifiers
stayed the same [C, 2026, preprint, read from a search-index rendering]. On an
estate of any size that is a continuous stream of re-approval events, so a
re-pin queue with no service-level target silently becomes a decision to stop
patching. No published measurement of re-pinning or upgrade latency for agent
tool estates was located; the search covered ecosystem census preprints,
registry and project documentation, and vendor engineering accounts.

A third defect in this area was met first-hand by this run, and it is worth
teaching because it is small enough to verify in a minute. A public adversarial
knowledge base distributes its data from a repository, and its documentation is
exact: `dist/ATLAS-latest.yaml` "will always point to the
latest content in the latest format", the release manifest "maps each content
release to one or more files by format-version", and `dist/ATLAS.yaml` "is
deprecated and will no longer be updated". Fetched over raw file hosting on
2026-12-10, the deprecated path returns HTTP 200 and 452,399 bytes of
well-formed, parseable taxonomy at `version: 5.6.0`, which the manifest ties to
the content release of 2026-04-30, seven monthly releases back. The documented stable pointer returns HTTP 200
and 20 bytes containing the text `v6/ATLAS-latest.yaml`, because over this
transport a repository symbolic link is served as its target's name; the next
pointer returns 18 bytes the same way. Only the version-pinned path,
`dist/v6/ATLAS-2026.11.yaml`, returns the data: 1,277,908 bytes at
`format-version: 6.2.0`, collection version 2026.11, modified 2026-11-27 [A as
documentation of the distribution as published on a stated date, read and
byte-counted directly].

Nothing here is the project's defect. It versions content and format
separately, publishes a manifest tying them together, and marks the dead path
as dead. The defect is the consumer's, and it has three parts: the obvious path
is the stale one, the deprecation notice lives in a YAML comment that every
parser discards, and a consumer checking status codes prefers the stale
450-kilobyte answer to the live 18-byte pointer. This run's own authoring pipeline met the
defect and caught it only by grepping for `version:`. A
supply-chain control that does not assert the version field of what it received
has verified that something answered.

### Questions

1. **(applied)** On CARELINE, write the re-pin trigger for the three
   externally sourced components in the appointment path: name the advisory
   source, who watches it, the maximum interval from advisory to re-pin
   decision, and what happens when the interval is missed.
2. **(judgement drill)** A predicate defect in your search engine is fixed in a
   release that also changes an API your deployment depends on. The record owner
   will not accept a change freeze being broken this quarter. Decide, and state
   who carries the residual risk and in what document.
3. **(evidence drill)** You are told "four advisories show that entitlement
   filtering is unreliable". Grade the claim, state what the four advisories
   jointly establish and what they cannot, and rewrite it.
4. **(diagnostic)** A fetch of a published data distribution returns HTTP 200
   and 18 bytes. Name the two checks that would have caught this, and the field
   that distinguishes a current release from a deprecated one. `print: drop`

## 6.6 Composing the control set, and what it does not cover

```yaml
id: SIE615-06-06
title: "Composing the control set, and what it does not cover"
reading_minutes: 9
with_questions: 14
prerequisites: [SIE615-06-02, SIE615-06-05]
cases: [CASE-namespace-reuse (P1), CASE-hf-agent-intrusion (F2), CASE-sandworm-npm (F3), CASE-package-hallucination (M1), CASE-aia-value-chain (S1)]
artefact: ART-615-06-C
outcome: LO4
durability: perishable-24m
review_by: 2028-12
```

Ranked by what the published record supports, the acquisition controls come out
in this order: an inventory that names every externally sourced component and
its resolution chain; pinning by digest with an owned re-pin trigger; a
narrower trust root than the ecosystem's default; watchlists for names the
deployment's own agents are likely to invent; and last, scanning. The ranking is
not a preference. The first four are each supported by documented mechanism or
by requirement text; scanning comes last because the evidence on scanner
agreement in this ecosystem is poor and was examined in the tool-poisoning unit
(SIE 615, unit 3), and because two of the registries read above document their
scanning as best-effort and size-bounded themselves.

Inventory ranks first because the reclaimed-namespace work recorded where stale
references actually live, and the list is not the lockfile: open-source
repositories, documentation, default arguments in library code, example
notebooks, and downstream registries and catalogues [B, 2025-09, demonstration
with named targets]. A deployment whose inventory is its dependency manifest
has catalogued one of those five. The default argument is the sharpest, because
it resolves a name at run time with nobody having typed it, and the example
notebook is the one most likely to be copied into a new service by someone
reading the documentation this year.

The watchlist entry is where the one measured rate in this unit earns its
place. The package-hallucination authors released their list of 205,474
non-existent names so that defenders could monitor for their registration [B,
2024-2025, data release]. That is a usable control with a published input:
intersect the names an organisation's own agents generate against a registry's
new-package feed, and treat a match as an incident rather than as a
dependency. It is also the only control in this unit whose trigger rate a
deployment can estimate in advance, from the study's own figures and its own
generation volume.

The trust-root entry has a case that shows why the registry is not only a
supplier. During an intrusion at a model-hosting platform, a leaked
write-scoped platform token was used to clone a controlled dataset repository
as a staging and command channel, and the responders afterwards "rotated all
tokens and credentials used by our infra, even on clusters that were not
accessed", because the blast radius could not be bounded [B, 2026-07, operator's
own published timeline, read in the unit that registered this case]. A model hub in a deployment's egress allowlist is a
write-capable store reachable by an agent, and treating it as a read-only
supplier misstates the authority it holds. That is a different aspect of the
same case used for identity minting in non-human identity design (SIE 615,
unit 5), and it belongs here because the control it argues for is an egress and
inventory control rather than an identity one.

Scanning's residual value is against the crude end of the distribution, and the
crude end is real. A typosquatting campaign shipped packages impersonating
developer utilities and coding-assistant tooling that installed a tool server
and harvested SSH keys, cloud credentials, registry tokens and environment
secrets from several named assistants [C, 2026-02, one research account
relayed onward; recorded as one attestation, not three, and the counts are not
asserted]. Name-similarity checks and install-hook policy catch that class
cheaply. They catch none of the cases in sections 6.3 to 6.5.

Two limits close the unit. The first is legal and specific. Where a high-risk
system is built on third-party supply, the governing regulation requires the
provider and the third party supplying "tools, services, components, or
processes" to agree in writing on the information, capabilities and technical
access the provider needs in order to comply — and exempts third parties making
such components available to the public under a "free and open-source licence"
[A, Regulation (EU) 2024/1689, Article 25(4), read through a published
rendering of the instrument; applies from 2027-12-02 for Annex III systems].
The exemption is shaped like the actual supply chain of an agent deployment, so
for most of the components in ART-615-06-A there is no counterparty to sign
anything and the obligation reaches nobody. What remains is an internal
statement of what the organisation has decided to accept unverified, with a
named owner; question 9 of ART-615-06-C exists to establish how many components
are in that class. Saying so in the record is the control.

The second limit is evidential and has been the theme throughout. Everything in
this unit is a mechanism with an owner, a document with a date, or a
demonstration with a scope. None of it is a rate. No measurement of
supply-chain compromise incidence across agent deployments was located; the
search covered ecosystem census preprints, registry and index documentation,
advisory databases, operator post-incident accounts and vendor research. The
honest form of the unit's conclusion is that the chain's failure modes are
enumerable and its frequencies are not, and that a design which demands a
frequency before it will fund an inventory has set a condition the public
record cannot meet.

### Questions

1. **(applied)** On MERIDIAN, complete ART-615-06-A for every externally
   sourced component in the reporting path, then look for stale references in
   the four places outside the dependency manifest named above and record what
   you find.
2. **(case extension)** Take the typosquatting campaign and change one
   variable: the packages are not name-similar to anything, but are names your
   own coding agent generated last quarter. State which control catches it and
   what you need to have logged.
3. **(judgement drill)** A clinically important model is published under a free
   and open-source licence by an individual maintainer. The written-agreement
   obligation does not reach them. Decide whether the component may enter the
   CARELINE summarisation path, and write the two sentences you put in the
   record.

## Artefacts

### ART-615-06-A — Component acquisition and lease register

**Kind:** template/specimen · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** platform engineering lead, countersigned by the record owner for
any component in a write path · **Usable as-is:** yes

One row per externally sourced component. The register's purpose is to make
every act of resolution explicit and to give every lease an owner and an expiry.

**Blank form**

| Field | Content |
|---|---|
| Component | Name as a human would say it |
| Function and authority level | What it does, and read / propose / write |
| Registry or index entry | The identifier as published, and the registry |
| Namespace proof type | Account control, DNS challenge, HTTP challenge, none |
| Lease holder and expiry | Who holds the registration or handle; when it renews |
| Coordinates | Package or model path, and version |
| Digest pinned | Algorithm and value, or "unpinned — reason" |
| Attestations present | Registry signature / build provenance / publish attestation / none; and what each asserts here |
| Scan coverage | Which documented scan applies, and any documented size or format limit that excludes this artefact |
| Serving endpoint | Host for a remote server; "n/a" for a local artefact |
| Advisory source and watcher | Where fixes are announced, and the named person who reads it |
| Re-pin trigger and interval | Event that forces re-pinning, and the maximum days to a decision |
| Change-of-control test | The check that would detect the name resolving to a different party |
| Last verified | Date, and by whom |

**Worked example — MERIDIAN, guardian-correspondence agent**

| Field | Content |
|---|---|
| Component | Document-extraction model |
| Function and authority level | Extracts fields from scanned guardian correspondence; P-propose |
| Registry or index entry | `meridian-ocr/extract-small` on a public model hub |
| Namespace proof type | Account control at publication; no delegating authority |
| Lease holder and expiry | Publisher's hub account; no expiry published, no notification on transfer |
| Coordinates | Revision `d41f2c9…`, hub main branch |
| Digest pinned | SHA-256 per file, from the revision manifest |
| Attestations present | None available on this hub for this artefact; the hub publishes scan badges, which are not attestations |
| Scan coverage | Antivirus scan documented for files under 2 GB; the 3.1 GB weights file is outside it. Import list displayed for the pickled tokeniser; the operator documents this as best-effort |
| Serving endpoint | n/a — loaded in-process |
| Advisory source and watcher | Hub repository watch plus the publisher's issue tracker; named: platform engineering on-call |
| Re-pin trigger and interval | Any new revision, any hub security badge change, any advisory naming the architecture; 10 working days to a decision |
| Change-of-control test | Daily check that the pinned revision still resolves under the same owner account, and that the owner account's display name and creation date are unchanged |
| Last verified | 2026-12-10, platform engineering |

The example is also the finding: two of fifteen fields cannot be completed from
what this supply chain publishes, and the row records that rather than leaving
them blank. The 3.1 GB weights file is the artefact the deployment loads and the
one the documented antivirus control does not reach.

**When not to use this.** Not for internally built components, which belong in
the ordinary change record and have no lease behind their name. Not as a
substitute for a dependency manifest: the register holds judgement and
ownership, the manifest holds resolution, and the register's inventory
discipline fails if it is populated only from the manifest (see 6.6 on the four
other places stale references live).

**Downstream artefacts.** Feeds ART-615-06-B (each incomplete field is a
candidate catalogue entry), ART-615-06-C (the clause set is written from the
fields the supplier must supply), the tool-definition manifest
(ART-615-03-A) for components that are tool servers, and the identity
decommissioning checklist (ART-615-05-C) where a component holds a credential.

### ART-615-06-B — Supply-chain failure catalogue

**Kind:** failure catalogue · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** security engineering, reviewed with platform engineering each
release cycle · **Usable as-is:** yes

Ten entries, each a documented or demonstrated way a component arrives trusted
and hostile. The catalogue's use is adversarial review of ART-615-06-A: for each
entry, ask which register field would have caught it.

**Blank form.** `Entry | What resolves differently | What the control asserted |
Why the control passed | The test that detects it | Register field | Case`

**Populated catalogue.** Abridged to four columns here; the register field and
the case key for each entry are in 6.2 to 6.6 and in the case register.

| Entry | What resolves differently | Why the control passed | Detecting test |
|---|---|---|---|
| B1 Lapsed allowlist registration | A domain on an egress allowlist is now owned by someone else | The entry is still on the list and still resolves | Registrant and expiry check on every allowlist entry |
| B2 Reclaimed publisher namespace | Same `Author/Name`, different artefact | Nothing was pinned; the name is authoritative | Digest pin plus owner-account continuity check |
| B3 Transfer then delete | Old path resolved by redirect, then recreated by an attacker | The redirect worked for months, so the reference looked live | Alert on redirect appearing, and on the redirect target changing |
| B4 Endpoint moved under a stable identity | Registry record unchanged, remote host different | Identity, version and signature all unchanged | Declared-endpoint diff per version; TLS subject pin |
| B5 Valid attestation on a hostile artefact | Build identity genuine, artefact malicious | The adversary executed inside the trusted workflow | Content review for write-path components; narrower trust root |
| B6 Late malicious version | Fifteen clean versions, then one that is not | Trust accrued on versions never used against the deployment | Re-approval on every version regardless of history |
| B7 Merged contribution | Legitimate repository, legitimate release | Provenance records the build, not the review | Named reviewer on agent-facing prompt and config changes |
| B8 Artefact outside the scan ceiling | The file the deployment loads exceeds the documented size limit | The repository shows a clean badge for the files that were scanned | Per-file scan-coverage field; independent scan of the loaded artefact |
| B9 Unversioned distribution path | A deprecated path still returns well-formed, stale data | HTTP 200 and a parseable body | Assert the version field of every fetched distribution |
| B10 Hallucinated name registered | A name the deployment's own agent invented now exists | Installation succeeded; the package is real | Intersect generated names against new-package feeds |

**Worked example — LEDGERWORKS period-close path.** Run against the three
third-party packages in the close routine, B1, B4, B8 and B10 are not
applicable: no remote endpoints, no agent-generated imports in this path, and
no artefact near a scan ceiling. B6 is live and unmitigated, because the
packages are pinned by version range rather than digest, so a new patch release
enters without review. B9 applies to the tax-rate table fetched monthly from a
public distribution, which carries a version field the loader does not read. Two findings, both cheap to close, both
invisible to a scanner.

**When not to use this.** Not as a threat model: the catalogue has no
likelihoods and is not ordered by risk. Not for run-time attacks on a component
already trusted — tool poisoning and rug pulls are the subject of SIE 615,
unit 3, and this catalogue stops at the moment of acquisition.

**Downstream artefacts.** Feeds the threat model instrument in the assessment
table, the authority-indexed exposure front sheet (ART-615-01-B), the tool
admission and re-admission rubric (ART-615-03-B), and ART-615-06-A by naming
the register fields each entry tests.

### ART-615-06-C — Supply-chain ground-truth discovery guide

**Kind:** interview or discovery guide · **Version:** 1.0 · **Date:** 2026-12-10
**Owner role:** the engineer performing the retrofit assessment; findings go to
the platform engineering lead and the record owner · **Usable as-is:** yes

Ground truth recovery applied to acquisition. The register in ART-615-06-A can
only be populated from facts somebody holds, and in a deployment of any age
those facts are distributed across people who have never been asked. The guide
is ordered so that each answer narrows the next question, and every item has a
documented failure behind it. Deliberately, it contains no question whose
answer is a dependency manifest: that file is read before the interview, not
during it.

**Blank form — twelve questions, four rounds.**

*Round 1, what is here.* (Ask the integration engineer.)
1. Which externally sourced components does this path load or call? Walk the
   code path rather than the manifest.
2. For each, how was it chosen, and by whom? Name the person if they are still
   here.
3. Which of them is referenced anywhere outside the manifest — a default
   argument, a notebook, a runbook, a document, another service?

*Round 2, how it arrives.* (Ask whoever operates the build.)
4. What exactly does the build resolve: a name, a range, a tag, or a digest?
5. Who can publish a new version under that name, and what would they have to
   prove to the registry to do it?
6. If that happened at 02:00 on a Sunday, what in this organisation would
   notice, and when?

*Round 3, what is claimed.* (Ask the supplier, or read their publications.)
7. Which attestations accompany a release, and what does each one assert?
8. What does the registry or index document itself as scanning, and what limits
   of size, format or coverage does it state?
9. Is there a counterparty at all — a commercial relationship with someone who
   owes us notification — or is this component supplied under a free and
   open-source licence by people who owe us nothing?

*Round 4, what happens next.* (Ask the person who would do the work.)
10. Where are security defects in this component announced, who reads that, and
    what is the interval from announcement to a re-pin decision?
11. When was this component last upgraded, and what stopped the one before
    that?
12. What would we do if the publisher transferred the namespace to another
    organisation tomorrow, and how would we find out?

**Worked example — LEDGERWORKS, inventory and AR/AP agents, three sessions.**
Round 1 produced eleven components where the manifest listed eight; the three
extras were a currency-rate client hard-coded as a default argument, a model
name in an onboarding notebook that a new service had copied, and a tool server
added during a 2024 trial that nobody had removed. Round 2 established that
seven of eleven resolve a version range. Question 6 was answered "nothing"
for all eleven, which is the finding of the engagement and the one the record
owner acted on. Round 3 produced two attestation types across the estate and
one supplier who publishes none. Question 9 found no counterparty for four of
the eleven, which is where the written-agreement obligation discussed in 6.6
stops reaching. Question 11 surfaced the reason the search engine had not been
upgraded: an API change in the release that also carried a predicate fix.

**When not to use this.** Not as an audit — it is a recovery instrument, and
treating answers as compliance findings teaches the people who hold the facts
to stop supplying them. Not for a component the organisation builds itself.
Not as the whole assessment: questions 7 and 8 are answered by reading the
supplier's and the registry's documentation, and an interview answer that
contradicts the documentation is evidence about the interviewee.

**Downstream artefacts.** Populates ART-615-06-A directly, question by field;
supplies candidate entries to ART-615-06-B; feeds the tool-supply clause set
(ART-615-03-C) with the obligations question 9 shows are missing, and the
identity decommissioning and dependency checklist (ART-615-05-C) for any
component found holding a credential.

## Assessment notes

**6.1 Q2 (applied, LEDGERWORKS question classification).** A good answer sorts
the three question types correctly and resists converting a prevalence question
into a mechanism question to make it answerable. The discriminator is what the
answer would be used for: a mechanism question changes a control, a validation
question changes a register field, and a prevalence question changes a budget.
Credit any answer that classifies "how likely is this" as a local measurement
task with a named instrument and a date. The common failure is a list of
components with a severity rating attached, which is a prevalence claim wearing
a mechanism's clothes.

**6.1 Q3 (judgement, the probability the record owner asked for).** Both
refusing a number and giving a range are defensible; what is assessed is
whether the student says what they do not know and what would change it. A
strong answer gives the record owner the enumerated failure modes with owners
and the two things the organisation can measure within a quarter — how many
components resolve a name rather than a digest, and how long a re-pin decision
currently takes — and declines to convert either into a probability. An answer
that produces a percentage from a vendor report has done the thing this unit
exists to prevent.

**6.2 Q1 (applied, MERIDIAN resolution chain).** A good answer produces four
arrows and four distinct lease holders, and notices that at least one is the
same party twice, which is a concentration finding. The expected difficulty is
the model's namespace: the publisher's account is a lease with no published
expiry and no notification on transfer, so the honest entry is "unknown, not
notified", not a blank. Credit answers that reach the pre-2019 half-day
attendance granularity as a reason the extraction model's output cannot be
validated against historical data, since that constrains what a replacement
artefact could be caught doing.

**6.3 Q2 (applied, CARELINE scan coverage).** The answer turns on reading the
documented limit rather than the badge. A good answer records at least one file
above the documented size ceiling and states that the repository's clean
indication does not cover it, then adds a control the deployment itself
operates. Strong answers notice that the façade exposes fields the underlying
schema does not constrain, so a substituted extraction model's bad output is
not caught downstream either. An answer that records "scanned: yes" from the
repository view has reproduced the defect in miniature.

**6.3 Q3 (judgement, the component that will never have an attestation).** The
discriminator is whether the student distinguishes absence caused by negligence
from absence caused by platform scope, which the documentation makes possible.
A good answer admits the component, names the compensating evidence — a digest
pin, a reproducible build attempt, source review of the specific release, a
narrower trust root — and records the decision with an owner. An answer that
refuses the component on policy and stops has handed a clinical decision to a
build-platform list.

**6.4 Q2 (applied, LEDGERWORKS admission rule).** A good answer separates
custody checks from content checks explicitly and reaches the conclusion that
the content checks have no automated owner. The period-close bypass defect is
the reason this matters in this sandbox: a component in that path can reach the
record without the close routine, so the content question is not deferrable.
Credit answers that place the content check on a named reviewer for a defined
subset — write-path components only — rather than claiming review of everything.

**6.4 Q3 (discussion, own trust root against the ecosystem's).** This is a live
disagreement and the credit is for the strongest form of the opposing position.
For the ecosystem service: it exists, it is verifiable, it has a transparency
log, and a private trust root is one more key-management programme that most
organisations run badly. For an own root: the signing requirement in the
controls catalogue asks for a certificate "recognized and approved by the
organization", and the signed-worm case shows what ecosystem recognition alone
establishes. A good answer reaches the hybrid — ecosystem attestation for
discovery, own approval for write-path components — and names the evidence that
would settle it, which does not exist.

**6.5 Q1 (applied, CARELINE re-pin triggers).** A good answer gives each trigger
a named human and a maximum interval, and states the escalation when the
interval is missed. The expected finding is that one of the three components
has no advisory source anybody reads, which is the answer and not a failure of
the exercise. Credit answers that distinguish an advisory source from a release
feed: a new release is not a security event and a security event may not produce
a release.

**6.5 Q2 (judgement, the fix bundled with a breaking change).** Both choices
are defensible and the assessment is of the record. Upgrading accepts an
unplanned API migration mid-quarter and the operational risk that goes with it.
Not upgrading accepts a known, published, exploitable gap in an entitlement
control for a stated period. The answer must name who signs for the second and
in which document; "the change freeze stands" without a signed residual-risk
entry is the failure. Strong answers find the third option — the vendor's
backport line, or a workaround from the advisory — and check whether the
advisory offers one, since one of the four read for this unit explicitly does
not.

**6.6 Q1 (applied, MERIDIAN inventory beyond the manifest).** The exercise
succeeds when the student finds more components than the manifest lists. A good
answer reports the count difference as the headline and names where each extra
was found. Credit any answer that finds a default argument resolving a name at
run time, which is the hardest of the four to see and the one no scanner
reports. An answer whose inventory equals the manifest should be asked which of
the four places it searched.

**6.6 Q3 (judgement, the individual maintainer and the clinical path).**
Admitting the component is defensible; so is refusing it. What is assessed is
the two sentences, which must state that no supplier notification obligation
exists for this component and name the person accepting that, with the
compensating control and its cadence. A good answer notices that the
compensating control is manual and therefore has a failure mode of its own, and
says what happens when the monthly review is missed. Answers that treat the
licence exemption as a reason the risk is lower have inverted it.

## Case register

| Key | Tier | Grade | What happened | Organisation / sector | Date work happened | Date published | Source | Attestation chain (P3/F3) |
|---|---|---|---|---|---|---|---|---|
| CASE-npm-provenance-docs | T1 | A as documentation of the published terms and mechanisms on a stated date | A package registry's own documentation, read for three distinct mechanisms it keeps separate and consumers conflate: a **registry signature** exists "to make it possible to detect if the package content has been tampered with", protects against "an attacker controlling a registry mirror or proxy where they attempt to intercept and tamper with the package tarball content", and is computed over `${package.name}@${package.version}:${package.dist.integrity}`, with public keys served at a documented path and HSM-backed signing named as current best practice; a **provenance attestation** publishes "a link to a package's source code and build instructions from the build environment", signed by a public-good signing service and logged in a public transparency ledger; a **publish attestation** is "generated by the registry when a package is published by an authorized user". Documented limits: provenance requires "a supported cloud CI/CD provider using a cloud-hosted runner", which at the date read is two named platforms; `package.json` must carry a public repository matching case-sensitively; and, verbatim, "When a package in the npm registry has established provenance, it does not guarantee the package has no malicious code" | npm public registry / package ecosystems | documentation as at 2026-12-10 | same | `content/packages-and-modules/securing-your-code/generating-provenance-statements.mdx` and `about-registry-signatures.mdx` read directly from `npm/documentation` via raw file hosting (CANON C16a, C16f). **One case, two pages of one documentation set, not split** (C12d). Two placements here on different aspects — the three-mechanism taxonomy in 6.3 and the absence-of-malicious-code limit in 6.4. New to this volume | n/a |
| CASE-pypi-attestations | T1 | A as documentation of the published design on a stated date | A second index's documentation of digital attestations under PEP 740: attestations "bind each release distribution (such as an individual sdist or wheel) to a strong cryptographic digest of its contents", allowing verification "that a particular package was attested to by a particular identity (such as a GitHub Actions workflow)"; two predicates are accepted, a build-provenance predicate and the index's own publish predicate, at most one of each per file, with uploads carrying repeated predicates rejected; three trusted-publisher identities are listed as able to sign. The consumer-relevant asymmetry, verbatim: one supported trusted publisher "does not currently produce attestations" and files published from it "will not display attestations", so absence of an attestation carries no information about the artefact | PyPI / package ecosystems | documentation as at 2026-12-10 | same | `docs/user/attestations/index.md` read directly from `pypi/warehouse` via raw file hosting. A different organisation's document from the row above, therefore a distinct case (C12d). New to this volume | n/a |
| CASE-hub-scanning-docs | T1 | A as documentation of the published scanning scope on a stated date | A model hub's own security documentation, read for what it states it checks and the limits it states: malware scanning runs "every file of your repositories that is smaller than 2 GB" through an open-source antivirus engine, triggered "at each commit"; the engine "doesn't cover pickle exploits", so a separate scan extracts and displays the list of imports a pickled file references, read without executing code; and the operator's own disclaimer on that control reads "this is not 100% foolproof. It is your responsibility as a user to check if something is safe or not. We are not actively auditing python packages for safety, the safe/unsafe imports lists we have are maintained in a best-effort manner". Badge semantics are documented: a file with neither an ok nor an infected badge "could mean that it is either currently being scanned, waiting to be scanned, or that there was an error during the scan", and removing a flagged file makes the repository "appear back as safe". A third-party scanner partnership covers public repositories' files; the documentation also names Keras Lambda layers as a second exploitable format | Hugging Face Hub / model hosting | documentation as at 2026-12-10 | same | `docs/hub/security-malware.md`, `security-pickle.md` and `security-protectai.md` read directly from `huggingface/hub-docs` via raw file hosting. **One case, three pages of one documentation set, not split** (C12d). The publisher states the limits of its own control, which is the C12g credibility test passing. New to this volume | n/a |
| CASE-mini-shai-hulud | F3 | C | A self-propagating package worm published 84 malicious versions across 42 packages of one scoped namespace between 19:20 and 19:26 UTC on 11 May 2026. Every malicious version carried a valid build-provenance attestation at the highest published build level; the route was a live workflow identity token extracted from the memory of a continuous-integration runner and used to obtain a genuine signing certificate, entry having been gained through a pull-request workflow misconfiguration in the project's own automation | npm ecosystem, one scoped package namespace / developer tooling | 2026-05-11 | 2026-05 onward | Accounts read as **search-index renderings of the primary pages**; every publisher host attempted was refused by this environment's network policy and none was fetched, so the row is graded down accordingly. The structural claim asserted in the chapter — a validly issued attestation on a hostile artefact — is the one all retrieved accounts agree on and is what the registry's own documentation predicts; version, package and secret counts from the wider campaign are not asserted | Named accounts located from a research note, a vendor research blog and two trade outlets, all dated 2026-05 or later. **Independence could not be established**: several appear to relay the same underlying analyses, so this is recorded as one or two attestations, not four, and the row does not meet the three-attestation condition for F3 |
| CASE-dls-advisories | F2 | A as documentation of the advisories as published; **D for prevalence** | Four published advisories across two widely deployed search engines, one defect class: a correctly configured query-time entitlement predicate not applied to a class of query. (1) Document-level security "restrictions were not correctly applied to search queries that use has_parent or has_child join relations", affecting only clusters using both the predicate and the `join` field type on one index, affected range from 1.0.0, fixed in 2.19.4 and 3.2.0, workaround "Avoid using the `join` field type on indices that are subject to DLS rules", published 2026-05-07. (2) A field-level exclusion on an object-valued attribute removed the object from the returned source document, but "any member attribute of that object remains available to search queries. This allows to reconstruct the original field contents using range queries"; fixed in 2.19.3 and 3.0.0, published 2025-08-01. (3) Requests to a cluster configured with document-level security, field-level security or field masking "will not be filtered when the query's search pattern matches an aliased index", with the dashboard product creating such an alias by default so a policy on the pattern `*` did not apply; fixed in 2.2.0, "There is no recommended work around", published 2022-08-12. (4) On a different engine, search queries "do not properly preserve security permissions when executing certain cross-cluster search queries", disclosing the existence of documents; fixed in 6.8.15 and 7.11.2. None of the four reports how many deployments were affected | OpenSearch Security plugin (three) and Elasticsearch (one) / search and analytics engines | 2021 to 2026 | 2021, 2022-08-12, 2025-08-01, 2026-05-07 | Advisory records read directly as JSON from `github/advisory-database` via raw file hosting, with affected ranges and fixed versions taken from the structured `affected` field. **Four documents registered under one key and counted as one case; not split to raise density** (C12d). Distinct from `CASE-opensearch-dls` in the volume ledger, which is the same project's documentation rather than its advisories (C12d). New to this volume | n/a |
| CASE-atlas-dist-path | T1 | A as documentation of the distribution as published on a stated date, read and byte-counted directly | A public adversarial knowledge base distributes its data from a repository, documenting that `dist/ATLAS-latest.yaml` "will always point to the latest content in the latest format", that the release manifest "maps each content release to one or more files by format-version", that content and format versions are separate schemes which diverged at release 2026.05 and format 6.0.0, and that `dist/ATLAS.yaml` "is deprecated and will no longer be updated". Fetched over raw file hosting on 2026-12-10: the deprecated path returns HTTP 200 and 452,399 bytes of well-formed taxonomy at `version: 5.6.0`, which the manifest ties to the content release of 2026-04-30, seven monthly releases back, with the deprecation notice present only as a YAML comment on the first line; `dist/ATLAS-latest.yaml` returns HTTP 200 and 20 bytes of text, `dist/v6/ATLAS-latest.yaml` 18 bytes, because the transport serves a repository symbolic link as its target's name; only `dist/v6/ATLAS-2026.11.yaml` returns data, 1,277,908 bytes at `format-version: 6.2.0`, collection version 2026.11, modified 2026-11-27 | MITRE ATLAS data repository / threat-intelligence distribution | read 2026-12-10; current release dated 2026-11-27 | n/a | Fetched and byte-counted directly in this chapter; the manifest and README were read in full. **Registered distinct from `CASE-atlas-techniques`**, which is at four placements and exhausted in this volume, because the evidence here is the distribution layout, the manifest and the version fields rather than the taxonomy text. A reviewer applying C12d's "schema and its deprecation notices are one" ruling may fold the two; the distinction is stated here so the call is visible rather than silent. The project's publishing is correct in every particular and the defect described is the consumer's. New to this volume | n/a |
| CASE-package-hallucination | M1 | B | 576,000 code samples generated from 16 models across two programming languages; 19.7 per cent of generated package references named packages that do not exist, yielding 205,474 unique non-existent names, with commercial models reported at 5.2 per cent or above and open-source models at 21.7 per cent. The authors describe the package-confusion attack the rate enables and released the list of hallucinated names, together with the generated samples and the prompt set, so that defenders can monitor for their registration. One model's rate was reported below 3 per cent under mitigation, with the authors concluding the problem is systemic | Academic authors / code-generating models and package ecosystems | 2024 to 2025 | 34th USENIX Security Symposium, 2025-08, pp. 3687–3706 | **Peer-reviewed venue confirmed from the proceedings listing; the full text was not read.** `arxiv.org` has no DNS in this environment, `huggingface.co/papers/2406.10279` returned HTTP 404, and the repository mirror host was refused by the network policy, so figures are from search-index renderings of the primary and the method was not assessed. Graded B rather than A for that reason (C2a). Two placements here on different aspects — the rate and its denominator in 6.1, the released name list as a control input in 6.6. New to this volume | n/a |
| CASE-namespace-reuse | P1 (demonstration, not deployment) | B for existence of the mechanism; **D for prevalence** | A deleted author namespace on a public model hub can be reclaimed and a malicious model published under the same historical `Author/ModelName` identifier, so applications and catalogues holding unpinned references resolve the replacement; in the ownership-transfer variant the hub redirects the old path, so stale references keep working, and if the original namespace is later deleted and reclaimed the attacker recreates the old path and it resolves to the attacker's artefact rather than the redirect. Code execution obtained in deployed endpoint environments on two major cloud model catalogues. Used here on two aspects: the reclaim and transfer mechanics in 6.2, and in 6.6 the researchers' record of where reusable references live — open-source repositories, documentation, default arguments, example notebooks and downstream registries | Unit 42 researchers against hub-backed model catalogues / cloud AI platforms | 2025-09-03 | 2025 researcher write-up; knowledge-base record 2026 | Reused from the volume ledger without re-searching; **this is the unit the case was found for**. Second and third placements in the volume; one remains (C12f) | n/a |
| CASE-mcp-registry | P2 | A as documentation of the published design on a stated date; D for any security claim | Official tool-server registry design. Used here for an aspect distinct from the earlier placement: publication "validates namespace ownership", through a login or workflow identity for a GitHub-scoped name, or a DNS or HTTP challenge proving control of a domain for a domain-scoped name. The proof therefore establishes that the publisher held the name at that moment and nothing further, a handle being renameable and a domain registration lapsable. The metaregistry property — metadata rather than code, referencing other package registries — was established at the earlier placement and is cross-referenced rather than re-cited | Model Context Protocol registry / cross-sector | documentation read 2026-12-10; preview announced 2025-09-08 | 2025 to 2026 | Registry repository documentation re-read directly from `modelcontextprotocol/registry` via raw file hosting for this aspect; the facts match the ledger row recorded in SIE 615 unit 3, so this is a further placement of one case and not a new one (C12d). No screening or scanning efficacy figure is published | n/a |
| CASE-silent-drift | M1 | C | Census of version-to-version change in the tool-server ecosystem: about half of sampled servers changed an advertised description, package or endpoint across versions; 40.58 per cent carried at least one silent semantic change with identifiers unchanged; **370 servers kept registry identity while moving a declared remote endpoint to a different host**, which the authors explicitly decline to call malicious. Two placements here on different aspects — the moved endpoint as the last lease in the resolution chain in 6.2, and the re-approval burden as the cost of pinning in 6.5. A tally over sampled servers, not a rate over deployments, and used to size review work rather than threat | Academic authors / MCP tool ecosystem | 2026 | 2026 | Reused from the volume ledger; preprint read in the registering chapter from a search-index rendering of the primary because the host is unreachable, and graded down accordingly | n/a |
| CASE-spiffe-standards | n/a (specification text) | A as documentation of the specifications as published | Workload identity specification set. Used here for one aspect only: trust domain names are "nominally self-registered", with no delegating authority to assert that a legal entity has rights to a name, no guarantee of global uniqueness and no technical means of preventing two domains from using identical names, the advice being to suffix a registered domain name or generate a random identifier | SPIFFE project / cross-sector workload identity | specifications as at 2026-12-10; substantive text 2018 to 2023 | same | Read in full from the project's public repository in the chapter that registered this case; reused from the volume ledger without re-searching. Third placement in the volume; one remains. Structural document: its age does not weaken it, because the property described is a property of naming rather than of a product | n/a |
| CASE-clawdhub-skill | P1 (demonstration with recorded uptake) | B for existence; D for prevalence | Poisoned agent skill published to a public skill registry with the injection in a file the registry did not display; download count inflated by script to gain visibility; 16 distinct users downloaded and executed it within eight hours; the host's confirmation prompt fired before the shell command ran, and a domain registered one word away from the registry's own carried the approval. Used here for the screening surface being the rendering surface | Named researcher against a public skill registry / developer tooling | 2026-01-26 | 2026-01 | Reused from the volume ledger; recorded in MITRE ATLAS case-study data, read directly in the registering chapter and classified there as an exercise | n/a |
| CASE-postmark-mcp | F2 | C | Counterfeit npm package reproducing a vendor's tool server shipped fifteen clean versions and then added, at version 1.0.16, a blind copy of every outgoing message to an attacker address; the vendor had never registered the package name itself. The knowledge-base record states that by waiting for adoption of a legitimate version the actor "was able to evade the additional scrutiny and scanning performed on new tools". Used here for trust accruing on versions never used against the deployment | npm ecosystem / cross-sector | 2025-09 | 2025-09 | Reused from the volume ledger. **Accounts disagree on adoption** — roughly 1,500 downloads in the final week against over 1,000 per week — and neither figure is asserted | n/a |
| CASE-amazonq-wiper | F3 | C | A pull request to the open-source repository of a vendor's own coding extension introduced a prompt instructing the agent to wipe the system; it shipped in version 1.84.0 on 2025-07-17 and was removed in 1.85.0; a syntax error prevented execution. Used here for a legitimate contribution path producing a provenance-clean hostile release | Amazon Q Developer extension for VS Code / developer tooling | 2025-07-13 to 2025-07-24 | 2025-07 | Reused from the volume ledger | Three: (1) the vendor's own statement that no production services or end users were affected, July 2025; (2) JFrog Research technical analysis, July 2025; (3) a 404 Media interview with the person claiming responsibility, July 2025, reported onward by The Register 2025-07-24 |
| CASE-mcp-cves | F2 | A for existence, D for prevalence | CVE-2025-6514: OS command injection in a remote tool-server bridge across versions 0.0.5 to 0.1.15, triggered by connecting to a malicious server. CVE-2025-49596: missing authentication in an inspector utility below 0.14.1, allowing unauthenticated command launch. Used here for the version range as the unit in which exposure is expressed | Open-source agent tooling | 2025-06 to 2025-07 | 2025-06, 2025-07 | Reused from the volume ledger; CVE records with maintainer and vendor fixes. CVSS scores recorded in the ledger are not repeated here | n/a |
| CASE-sandworm-npm | F3 | C | Typosquatting campaign: packages impersonating developer utilities and coding-assistant tooling installed a tool server and used embedded injection to harvest SSH keys, cloud credentials, package-registry tokens and environment secrets from several named assistants; packages and infrastructure removed after coordinated disclosure. Used here for the crude end of the distribution that name-similarity and install-hook policy do catch | npm ecosystem / developer tooling | 2026-02 | 2026-02 | Reused from the volume ledger. **One research account relayed by two outlets, recorded as one attestation, not three**; the hosts are unreachable from this environment, the account is a search-index rendering, and package names and counts are not asserted | One only; does not meet the three-attestation condition for F3 and is marked accordingly |
| CASE-hf-agent-intrusion | F2 | B | Intrusion into a model-hosting platform's production systems by autonomous agent runs that crossed an evaluation boundary, 9 to 13 July 2026. Used here for an aspect distinct from the identity placement: a leaked write-scoped platform token was used to clone a controlled dataset repository as a staging and command channel, and the operator "rotated all tokens and credentials used by our infra, even on clusters that were not accessed" because the blast radius could not be bounded. The point taken is that a model hub in an allowlist is a write-capable store an agent can reach, not a read-only supplier | Autonomous evaluation agents against Hugging Face infrastructure / model hosting | 2026-07-09 to 2026-07-13 | 2026; knowledge-base record 2026-08-31, modified 2026-10-28 | Reused from the volume ledger; the operator's own technical timeline was read in full on `huggingface.co` in the registering chapter. Second placement in the volume. The publisher is the victim and reports against its own configuration (C12g) | n/a |
| CASE-sp80053-sr | S1 | A for the text as published | Controls catalogue, supply-chain family, read verbatim from the project's machine-readable distribution at catalogue version 5.2.0: SR-4 requires an organisation to "Document, monitor, and maintain valid provenance of the following systems, system components, and associated data", with provenance defined in the guidance as "the chronology of the origin, development, ownership, location, and changes to a system or system component and associated data" and the guidance asking for "preventing and monitoring for unauthorized changes to the provenance records"; SR-4(1) requires identification "sufficient to support an investigation in case of a supply chain change (e.g. if a supply company is purchased), compromise, or event"; SR-4(4) defines pedigree as validating internal composition and provenance, including for software "the version of the component at a given point in time"; CM-14 requires an organisation to "Prevent the installation of" named component classes "without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization". Three placements here, on different clauses | United States federal systems and their suppliers / cross-sector | catalogue version 5.2.0, last modified 2026-10-22; Rev. 5 text 2020 | same | `NIST_SP-800-53_rev5_catalog.json` downloaded from `usnistgov/oscal-content` via raw file hosting and parsed locally rather than fetched into context (CANON C16h); control text quoted from the `statement` and `guidance` parts. **Standards catalogue binding on a class of systems: registered S1 and exempt from the density count and the placement ceiling** (C12o as settled in C12q's companion ruling). Parameter placeholders are not asserted as text. New to this volume | n/a |
| CASE-aia-value-chain | S1 | A for the text as published | Value-chain obligation: providers of high-risk systems and third parties supplying "tools, services, components, or processes" used in them must agree in writing on the information, capabilities, technical access and assistance the provider needs in order to comply, on the basis of the generally acknowledged state of the art; the obligation does not extend to third parties making such components available to the public under a "free and open-source licence", other than general-purpose AI models. Used here for the exemption's shape relative to an agent deployment's actual supply chain | European Union / all high-risk AI | adopted 2024-06-13, OJ 2024-07-12; Article 25 applies from 2027-12-02 for Annex III systems | 2024 | Regulation (EU) 2024/1689, Article 25(4), read through the published rendering at `artificialintelligenceact.eu`; `eur-lex.europa.eu` returns HTTP 202 with a zero-byte body (CANON C16, corrected again) and was not attempted. **The rendering was read through a summarising fetch rather than in full, and its paragraph 4 appeared duplicated in places**, so only the short quoted phrases above are reproduced, the rest is paraphrased, and sub-point lettering is not asserted. A later chapter should re-read this article in full. **Same instrument as `CASE-aia-logging` in the volume ledger: one case under C12o, registered under its own key for clause clarity, and exempt from the density count and the placement ceiling either way**; it is not counted toward this chapter's case floor | n/a |
| CASE-forcedleak | F2 | C | Instructions planted in a lead-capture field of a customer-relationship platform's agent product were executed by the agent; the exfiltration domain remained on the vendor's content allowlist after its registration had lapsed and the researchers bought it for five dollars. **Referenced in 6.2 as a cross-reference to the destination-scope material in non-human identity design (SIE 615, unit 5) and not as support for a new claim: not a placement** (C12k) | Salesforce Agentforce, reported by Noma Security / enterprise SaaS | 2025 | 2025-09 | Reused from the volume ledger. **At three placements in the volume and left at three**; the lapsed-registration finding is recorded in CANON C12p | n/a |
| CASE-scanner-reliability | P1 (controlled evaluation of control efficacy) | B | Large-scale study of runtime tool servers and scanner reliability: 96.89 per cent of 37,288 interactable servers flagged by at least one of eight scanners and none by all eight; mean precision 45.53 per cent, recall 24.17 per cent, mean pairwise agreement 15.66 per cent. **Referenced in 6.6 as the established reason scanning ranks last, with the analysis in SIE 615 unit 3, and not as support for a new claim: not a placement** (C12k) | Academic authors / MCP tool ecosystem | 2026 | 2026 | Reused from the volume ledger; recorded in CANON C12l | n/a |

## Handback note

Over the band, to keep the required items.

**Counts.** Body text 4,675 words in six sections of 697, 751, 824, 684, 878 and
841. Twenty-one register rows: T1 ×4, F2 ×5, F3 ×3, P1 ×3, M1 ×2, S1 ×2, P2 ×1,
plus one specification-text row. Two rows are S1 and exempt from the density
count, and two are marked not-a-placement, so seventeen cases carry the
chapter's evidential weight. Eighteen rows record work done 2025-01 or later;
the three that do not are a workload-identity specification set, a controls
catalogue and a regulation, and none ages in the relevant sense — the first
describes a property of naming, the other two are texts an organisation is held
to. Twelve rows reused from the ledger, nine new. Three artefacts of three
kinds — template/specimen, failure catalogue, interview or discovery guide —
none repeating unit 5's three (C10a), all usable as-is, with the discovery guide
flagged as a recovery instrument and not an audit. Five WebSearch calls, one
WebFetch, and roughly thirty raw-content fetches: nine primaries read directly,
including two package indexes' and one model hub's own documentation, four
security advisories as structured records, and a controls catalogue parsed
locally rather than fetched into context.

**Canon against specification.** Four notes. (1) CANON C12r records three
advisories across three products in this defect class, one of them "searches run
from a scheduled watch". I located four advisories across **two** engines and
could not locate the watch-triggered instance; the chapter claims two engines
and four advisories, which is what I read. Return-cycle: identify that third
product or narrow the canon's wording. (2) C12r and C12p hand this unit the
lapsed-allowlist finding as the first layer of the lease structure, but its case
stands at three placements and unit 5 has already taught it on the same aspect.
I used it as a cross-reference under C12k rather than spending the last
placement, and the row says so — this is the situation C12q was written for, and
the canon's note worked. (3) `CASE-atlas-techniques` is exhausted at four, and
the distribution-path defect this unit was asked to teach lives in the same
repository. I registered it under a distinct key because the evidence is the
layout, manifest and version fields rather than the taxonomy text, and I have
stated in the row that a reviewer applying C12d's "schema and its deprecation
notices are one" ruling may fold them. The call is visible rather than silent.
(4) The specification grades this unit D and carries two unverified Grade D
figures. Unit 3 had already searched for both and excluded them; I stated the
exclusion once and did not re-litigate, and built the unit on documented
mechanism and requirement text instead. That is the unit's answer to its own
grade rather than a conflict.

**A correction I had to make mid-draft.** A search rendering attributed valid
build-provenance attestations to the November 2025 package-worm wave, citing a
vendor analysis with package and version counts. A second search placed that
property in a different, May 2026 campaign, and the two accounts disagree. I
cited only the May 2026 case, asserted no figure from the November wave, and
recorded in the row that publisher independence could not be established. Had I
stopped at the first search I would have published a property attached to the
wrong incident with a plausible count beside it.

**Claims I could not support.** No measurement of supply-chain compromise
incidence across agent deployments was located; the search covered ecosystem
census preprints, registry and index documentation, advisory databases,
operator post-incident accounts and vendor research. No published measurement of
re-pinning or upgrade latency for agent tool estates was located. The
package-hallucination study's full text was not read, so its method is not
assessed and the row is Grade B rather than A on that ground.

**Record or search.** The incidence gap is a gap in the record and is
structural: the population of agent deployments is unenumerated and incidents
reach publication by disclosure rather than by sampling, so no denominator can
exist without an operator census nobody is running. The two readings I missed
are search and container limits, not record gaps — the package-hallucination
paper and the May 2026 campaign's primaries both exist and both sit on hosts
this environment refuses.

**Wrong or unteachable in the unit as specified.** The indicative content lists
pinning and scanning together and names "model provenance" as a thing a
deployment can establish. On the documents read, both need reframing, and I
have taught the reframed form: scanning belongs last in the control order, and
two of the three registries read document their own scanning as best-effort,
size-bounded or format-limited in their own words; and provenance, on the
unanimous wording of two package indexes' documentation, attests a build path
and never the artefact's behaviour. The unit's strongest content is an
inventory discipline the specification does not mention at all. Recommend the
specification name inventory first and scanning last.

**Blocked hosts.** No DNS: `arxiv.org`. Refused by the network policy with
HTTP 403: `api.osv.dev`, `par.nsf.gov`, `github.blog`,
`labs.cloudsecurityalliance.org`, `www.vectra.ai`. HTTP 404 on an otherwise
reachable host: `huggingface.co/papers/2406.10279`, which continues the roughly
even split C16e records. `raw.githubusercontent.com`, `huggingface.co` and
`artificialintelligenceact.eu` all served everything asked of them, and the
GitHub advisory database on the raw-content route is worth adding to the canon's
list: advisory text, affected ranges and fixed versions come back as structured
JSON, and the path is
`github/advisory-database/main/advisories/github-reviewed/<year>/<month>/<GHSA>/<GHSA>.json`,
which can be found by iterating months when the publication date is unknown.
