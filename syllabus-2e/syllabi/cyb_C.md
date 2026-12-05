## Book 5 · B2.1 · One number, and the board wants it this morning

### What this book does

Book 5 teaches an analyst to **explain risk to people who do not want to hear
it**, and to write sentences that can be corrected later without destroying the
reader's trust. Its ten events are the first in the series that leave the
building or go above the IT director: a twenty-four-hour early warning, a
cardholder letter, a board slot, a certification audit interview, a detection
review, a report that lawyers will annotate, a cloud identity case with missing
telemetry, an automated verdict nobody checked, a business case to a revenue
owner, and a ransomware decision meeting.

The arc moves one lever at a time. **Units 1 and 2 raise nothing**: full
planning time, models given whole, one audience at a time. **Units 3 and 4 add
elements** — a second and third questioner in the room, an evidence set that must
be produced on demand. **Units 5 and 6 add reasoning**: the learner must now
justify a design and grade a belief. **Units 7 and 8 add displaced reference** —
counterfactual reporting of evidence that does not exist, and the reported
reasoning of a non-human actor. **Unit 9 removes planning time.** **Unit 10 adds
an unpredictable interlocutor** and runs the whole genre at once.

One thread runs through all ten: **the correction log** — Qantara's register of
every statement made outside the SOC, and whether it later had to be withdrawn.

### The cast

| Name | Role | Personality, in one line | Units they drive |
|---|---|---|---|
| **Hind Ayyash** | SOC manager, Dahlat fourth floor; the shift lead of Book 1, four years on | Still refuses an open item without a state beside it, and now refuses a sentence without a source beside it | 1, 3, 5, 7, 8, 10 |
| **Yara Mounib** | Senior analyst and detection owner; writes the rules she used to triage | Over-corrected: now writes six careful words where four confident ones are wanted | 1, 5, 6, 7, 8 |
| **Faris Zuhdi** | Head of Information Security, Qantara Group | Signs everything, reads everything, and has learned that the second letter is harder than the first | 1, 2, 3, 4, 6, 10 |
| **Dr Lamia Sarkis** | Chief Risk Officer; takes the cyber item to the Audit and Risk Committee | Wants one number and a decision, and will not be handed a colour | 3, 4, 6, 9, 10 |
| **Rima Sabil** | External counsel, Sabil and Tahan, instructed by the group | Deletes adjectives for a living; her first question is always who else will read this | 1, 2, 6, 10 |
| **Nabil Qattan** | Lead auditor, Mirsal Assurance Registrar; runs the annual certification visit | Courteous, unhurried, and writes down the gap between what you said and what you showed | 4, 5, 8, 9 |
| **Maya Dirani** | Cloud platform engineer; owns the group tenant and its logging configuration | Knows exactly which logs were never switched on, and has said so twice in writing | 5, 7, 8, 9 |
| **Mr Aziz Barakat** | Sales director, travel-card retail; owns the conversion rate on the card portal | Numerate, impatient, and entirely willing to lose an argument about evidence rather than opinion | 2, 3, 9, 10 |

Five women and three men; two from the SOC floor, a security head, a risk
officer, external counsel, an external auditor, a platform engineer and a
revenue owner. **Every one appears in at least four of the ten units**, and the
correction log thread runs through all ten.

### Unit 1 · Twenty-four hours to say something, and three of the five facts will change by Thursday

**The incident.** At 09:40 the bridge agrees that card-portal sign-ins from one
administrative account were not made by its owner. Faris Zuhdi has until the
following morning to send an early warning to the Office of Data Protection, and
of the five facts he has, three rest on a single log line that Maya Dirani has
already said may be incomplete. Hind Ayyash writes the internal line — *"around
forty thousand card records possibly accessed"* — Faris sends it almost
unchanged, and on Thursday the figure turns out to be eleven hundred.

**Event(s) taught.** Regulator notification, at the early-warning stage
(inventory §4, event 19). Hourly situation report as the internal feed the
notification is drawn from (event 7).

**Can-do statements.**
1. Can write a notification of 240 to 300 words that states what is known, what
   is not yet known, and the time at which the assessment was made.
2. Can mark the provisional status of a number so that correcting it later is a
   scheduled step rather than a retraction.
3. Can convert an internal situation-report sentence into an external
   notification sentence without changing the facts in it.

**CEFR scales.** Production — *Written reports and essays*. Mediation —
*Relaying specific information in writing*. Strategy — *Propositional
precision*.

**Reading 1.** *The authority's early-warning form, completed twice* · 520 words
· the same incident submitted by two different organisations: one states its
figures with a scope marker and a time anchor, the other states them flat. **The
trap:** the flat one is shorter, better written and reads as more competent, and
it is the one that will require a retraction.
**Reading 2.** *An internal guidance page on provisional facts* · 300 words · the
group's own rule on what may be sent before verification, including the
instruction to record reasons for delay if the window is missed. **The trap:**
the rule the learner needs is in a parenthesis in the fourth paragraph, and the
heading above it says something else.

**Conversation A.** The 09:40 bridge, six minutes, run properly: Hind gives five
facts, Faris asks of each one *how do we know that*, and Maya marks the two that
rest on one source. Longest turn 90 words.
**Conversation B.** The same bridge, going wrong. Faris asks *"so roughly forty
thousand?"*, Hind answers *"something like that"*, and the damaging turn is the
one in which an estimate is repeated back by a more senior person and becomes a
figure with nobody's name on it.

**Lexis (14).**
*Set 1 — the clock and what starts it:* an early warning **P**, to become aware
**P**, a reportable incident **P**, the awareness determination **R**, a
notifiable breach **R**.
*Set 2 — writing a fact you may have to correct:* at this stage **P**, as
currently understood **P**, to correct the record **P**, a subsequent update
**R**, reasons for delay **R**.
*Set 3 — scope without false precision:* approximate **P**, the affected
population **P**, categories of personal data **R**, cross-border **R**.
Eight productive targets, six receptive-only.
*Source:* the legal-and-regulatory set (brief §6, set 14) and the verdicts-and-
hedging set (set 3); the notification genre moves in §5. The clocks themselves
are **not** printed in this unit: the deadline on the learner's card is a
house figure and the real regimes live in the dated appendix.

**Pattern.** *Evidential scoping with a dated truth-claim* — *on the evidence
available at 09:00 UTC, we assess that…*, *as currently understood*, *this figure
is approximate and will be confirmed in our next update* — taught against two
failures: the bare assertion (*forty thousand records were accessed*) and the
empty hedge (*there may possibly have been some kind of issue*). **Why the event
needs it:** an early warning is a statement made at an hour about facts that will
move, so without a scope marker and a time anchor the writer can only assert what
is not known or say nothing at all, and both are reportable failures.

**Pragmatics.** Conceding uncertainty without inviting doubt about competence.
Register pair, shifted inside one task: the internal situation-report line to
Hind (*"one admin account, sign-ins not the owner's, card records in scope,
number soft"*) and the external sentence built from it in the same five minutes.

**Pronunciation.** /v/ in the unit's own words — *evidence*, *provisional*,
*verify*, *severity*, *available* — because /v/ is absent from the learner's
first-language inventory and *provisional* read as *probisional* is the first
word a case officer hears.

**Mediation.** Hind gives the five facts in Arabic on the bridge; the learner
produces the English early warning from them, then summarises the submitted
English text back in Arabic in four sentences for the duty manager at Khor
Sumra. Direction: both ways, with summarising on the return leg.

**Working with AI.** A notification drafting assistant that fills the
authority's template from the incident ticket. Legitimate use: it finds the
fields the learner has not answered and drafts the chronology in order.
**WHAT THIS DOES NOT DO:** the template has no field for *provisional*, so the
assistant resolves every soft number into a settled one — *approximately 40,000,
unconfirmed* comes back as *40,000* — and it does the same to the time anchor,
replacing *as at 09:00* with the time of drafting. The boundary language taught:
*"The draft states as settled what we recorded as provisional."*

**The Decision Room.** The window closes at 09:40 tomorrow; three of five facts
rest on one log line; counsel has advised sending the minimum; and the authority
expects something rather than nothing. **Four competing variables:** the
deadline, the strength of the single source, counsel's advice, and the cost of a
later correction. Decide what goes in the early warning and justify in 230 to 320
words. **Withheld:** one document — Maya's e-mail from last month recording that
sign-in log retention was shortened; and one motive — counsel is also drafting
the insurer notification and needs the two wordings to match.

**The Rehearsal.** Three roles: security head, SOC manager, and the authority's
duty officer. Eight minutes. **Complication (sprung, on the duty officer's
card):** the duty officer telephones within the hour and asks for the number of
affected individuals as a single figure, for her own internal log.

**Performance task.** Write the early warning, 240 to 300 words, and the one
internal line it was built from. Marked on: (1) every figure carries a scope
marker or is absent; (2) the assessment is anchored to a stated time and zone;
(3) what is not yet known is stated as a list, not implied by omission;
(4) a next update is promised with a time; (5) a reader could correct any
sentence next week without the organisation losing credibility.

**Recycling.** From Book 4 unit 9, the explanation of when awareness began; from
Book 4 unit 5, the sentence that answers an executive before the facts are in;
from Book 3 unit 5, the situation report in which nothing has changed. This
unit's eight productive items return in unit 2, unit 4, unit 7 and unit 10.
**Depends on.** Book 4 units 5 and 9.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | The fourth-floor meeting room at 09:40: Faris at the end of the table, Hind standing with five facts on the glass, Maya on the screen from the data hall, a wall clock and a tomorrow date written beside it | After this a learner can name the four pressures on the sentence before reading a word about it |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *the clock* / *the correctable sentence* / *scope* — with productive items solid, receptive dotted, and an arrow from every scope word to the fact it would modify | Shows that this vocabulary is a sentence-building kit, not a glossary |
| F02 | 3 | Contrast pair | Transformational | Six facts written twice: left as flat assertions, right with scope marker and time anchor, the added elements ringed in a second colour | Gives a retrieval route: the learner recalls the right-hand column's two added parts |
| F03 | 4 | Exchange A | Representational | The good bridge as five turns with the function named in the margin: fact / how do we know / source strength / scope / what we will send | Makes the invisible discipline of a six-minute bridge visible |
| F04 | 4 | Exchange B | Transformational | The same bridge with *"so roughly forty thousand?"* boxed, and an arrow tracking the estimate from Hind's mouth to the authority's form with nobody's name on it | The cost of one repeated-back estimate, drawn as a journey |
| F05 | 5 | Genre map | Organisational | The early-warning form with its moves labelled down the margin: what happened / when we became aware / scope so far / measures taken / what we do not yet know / next update | The learner sees the form has a shape before filling one in |
| F06 | 5 | Process chain | Organisational | Detection to early warning to update to final account, with the two points at which a figure may legitimately change and who must be told when it does | Fixes the order and locates the correction points inside it |
| F07 | 6 | Turn frame | Organisational | The spoken version as four slots: *As at ___, we assess that ___. That figure is ___. We will confirm by ___.* | The learner sees the whole turn before saying it |
| F08 | 7 | Build board | Organisational | The notification's six required elements as a checklist that is also the marking rubric | The rubric is visible before the writing, not after |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the ticket's field values with their qualifiers, and the assistant's output with the qualifiers gone, the three deletions marked | Makes a silent deletion visible and arguable |
| F10 | 9 | Evidence set | Interpretational | The five facts, the single log line, counsel's two-sentence advice, and a 24-hour strip with the window marked | Puts all four competing variables where a careful reader finds them, unannounced |
| F11 | 10 | Role cards | Representational | Three cards: the security head's signature duty, the SOC manager's source strengths, the duty officer's internal log and the one figure she needs | Asymmetric information, which is what makes the role-play a task |
| F12 | 11 | Error autopsy | Transformational | *"Something like that."* → the figure on the authority's form → the repair, in three bands | One phrase, its cost and its fix, in a form recalled under pressure |
| F13 | 11 | Recall grid | Organisational | A 4x4 grid: the five facts against *source / strength / scope marker / goes in the warning* — filled from memory | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a sentence on a page with a small date stamp fused into its first clause, and a blank line beneath it headed *next update* | The one idea of the unit, carried out of it |
| F15 | 1 | The correction log | Interpretational | The group's register of external statements: four earlier rows, each showing the original wording, whether it was corrected, and what the correction cost in letters sent | After this a learner can see that the cost of a wrong figure is counted in later work, not in embarrassment |
| F16 | 9 | One source, three facts | Interpretational | The five facts as five boxes, with lines down to the evidence beneath them: three lines converge on the same log line, one on a human account, one on a configuration record | After this a learner can show which facts would move together if one source is wrong |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the four pressures in the scene | Numbered callouts on F00 | Each item points at the exact place in the picture; nothing to search for |
| 1.2 | 1 | On F15, say which earlier statement cost most to correct, and why | Two answer bands inside the log's margin | The judgement belongs beside the row that provokes it |
| 1.3 | 1 | Discuss: is sending nothing an option? | Highlight band on the question | Marks the item that is discussion, not answer |
| 2.1 | 2 | Match each item to the move of the form it belongs in | Numbered callouts on a reduced F05 | Ties vocabulary to its place in the genre |
| 2.2 | 2 | Place the fourteen items into the three clusters | Blank copy of F01 | The learner rebuilds the structure they saw |
| 2.3 | 2 | Attach a scope word to each of six bare facts | Slot frame, one gap before each fact | The gap's position teaches where the marker goes |
| 2.4 | 2 | Which two items would you not use with a cardholder? | Gutter glyph: register | Flags a register question, not a meaning question |
| 3.1 | 3 | Rewrite six flat assertions with scope and time anchor | Contrast rule, two columns | Reproduces F02's geometry so the figure is the scaffold |
| 3.2 | 3 | Remove the empty hedges from a four-sentence draft | Strike-and-repair | The edit is shown, not described |
| 3.3 | 3 | Add the time anchor that each of five sentences is missing | Answer ruling sized to a phrase | A short rule says a phrase is wanted, not a clause |
| 4.1 | 4 | Listen: label the five functions of the good bridge | Move labels, scrambled | The labels are the answer set; ordering them is the task |
| 4.2 | 4 | Listen: whose figure reached the form? | Arrow trace to be completed on F04 | The journey is spatial, so the task is spatial |
| 4.3 | 4 | Mark the turn that did the damage | Highlight band, learner-applied | Marking the page is retrieval |
| 4.4 | 4 | Shadow the five /v/ words from the bridge | Stress and phoneme marks over the printed words | Pronunciation needs the mark on the word |
| 5.1 | 5 | Label the six moves of the better of the two submissions | Move labels, two left blank | The blanks are the finding |
| 5.2 | 5 | Which submission will need a retraction? Give two reasons | Two-column comparison grid | Two texts need a grid, not prose |
| 5.3 | 5 | Find the rule about reasons for delay | Margin flag on the paragraph | Navigation inside a dense text |
| 6.1 | 6 | Build the spoken version on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six facts, one frame | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: say the assessment with the frame removed | Blank box with only the four move names | The scaffold withdraws visibly |
| 7.1 | 7 | Pull apart the model notification | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build one together against the checklist | F08 on the board | The class writes against the visible rubric |
| 7.3 | 7 | Write your own notification, 240 to 300 words | F08 reprinted beside writing space sized to 300 words | Rubric and work on one spread; no page turn |
| 7.4 | 7 | Convert your internal line into the external sentence | Two ruled boxes joined by an arrow | The conversion is the point, so both versions must be visible |
| 8.1 | 8 | Mark the three qualifiers the assistant deleted | Learner-applied strike marks on the right panel of F09 | The deletion is invisible until the learner marks it |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The draft states as settled ___, which we recorded as ___.* | The sentence pattern is the learning |
| 9.1 | 9 | On F16, mark the facts that move together | Learner-drawn ring on the converging lines | The dependency is a shape before it is an argument |
| 9.2 | 9 | Find the four competing variables in F10 | Findings strip beneath the evidence set | Evidence above, findings below, one spread |
| 9.3 | 9 | Decide and justify, 230 to 320 words | Ruled space sized to 320 words with a four-point margin tally | The tally reminds the writer that four variables must each be addressed |
| 10.1 | 10 | Run the submission meeting | F11 role cards, cut-out rules | Physical cards keep the information asymmetric |
| 10.2 | 10 | Answer the duty officer's telephone call | Timer strip plus a single ruled line for the answer given | One line forces the commitment the call demands |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from Book 4 unit 9 | Gutter glyphs, one per skill, with unit numbers in the margin | Coverage and its sources visible at a glance |
| 12.1 | 12 | Rate yourself against the three can-dos | Three-point scale printed as a row of marks | Self-rating needs a visible scale, not a sentence |
| 12.2 | 12 | File the notification and open your row in the correction log | Portfolio flag beside a single ruled row of F15 | The thread is kept, and the learner's own row starts it |

### Unit 2 · The letter legal wants vaguer, the regulator wants clearer, and forty thousand cardholders will read it on a telephone

**The incident.** The cardholder letter goes out on Friday. Rima Sabil returns
the draft with *"unauthorised access to a subset of cardholder records may have
occurred"* in place of Faris Zuhdi's first sentence, and with the instruction to
change the card PIN moved to the fourth paragraph. Mr Aziz Barakat objects that
the retail channel cannot staff a telephone line on Saturday. The letter that
ships is accurate, defensible, and read by nobody past its second sentence.

**Event(s) taught.** Customer or data-subject breach letter (inventory §4, event
20). Briefing a non-technical stakeholder on what the letter will cause (event
12).

**Can-do statements.**
1. Can turn a nominalised legal sentence into a clause with a named actor and a
   named object, without changing what it commits the organisation to.
2. Can write the five moves of a breach letter in 330 words or fewer, with the
   reader's one action stated once and in one place.
3. Can defend a plain-English sentence to a lawyer by naming what it does and
   does not admit.

**CEFR scales.** Production — *Written correspondence*. Mediation — *Processing
text in writing* (a legal draft rendered for a non-specialist readership).
Competence — *Sociolinguistic appropriateness*.

**Reading 1.** *Two versions of the same letter* · 600 words together · the
lawyer's draft and a plain-English draft, paragraph for paragraph. **The trap:**
the plain version is the one that states an obligation the organisation has not
agreed to, in its fourth paragraph, so the learner must find the one place the
lawyer is right.
**Reading 2.** *The authority's published expectation on clarity* · 280 words ·
a page of guidance on communicating with affected individuals, including what a
notice must enable the reader to do. **The trap:** it never uses the words
*plain English*; the requirement is expressed as a test of the reader's ability
to act.

**Conversation A.** Faris, Rima and Aziz in a drafting meeting, nine minutes,
run properly: each disputed sentence is named, its risk stated, and a version
agreed before moving on. Longest turn 95 words.
**Conversation B.** The same meeting going wrong. Faris says *"legal can have
whatever wording they like"*, and the damaging turn is the one in which a
drafting decision is conceded wholesale instead of sentence by sentence, so
nobody can later say who removed the instruction.

**Lexis (14).**
*Set 1 — nouns the letter must turn back into verbs:* unauthorised access **P**,
exposure **P**, disclosure **R**, retention **R**, remediation **R**.
*Set 2 — the five moves in plain words:* to find out **P**, to put right **P**,
to advise **P**, a precaution **P**, a point of contact **P**.
*Set 3 — the softening counsel will ask for:* to appear to **P**, alleged **R**,
without admission **R**, a goodwill measure **R**.
Eight productive targets, six receptive-only.
*Source:* the legal-and-regulatory set (brief §6, set 14) and the customer-letter
genre moves in §5; the plain-English layer checked against the general-service
list, where *to find out*, *to put right* and *a precaution* all sit well below
level and are chosen for exactly that reason.

**Pattern.** *Nominalisation and its reversal* — *unauthorised access to a subset
of records occurred* against *someone signed in to our card system and could see
your name, your card number and your journeys* — taught against two failures: the
noun pile that hides the actor, and the over-plain sentence that loses the scope
(*someone saw your details*). **Why the event needs it:** a breach letter must
tell a reader what to do, and a reader cannot act on a noun; but the same letter
is read by a regulator and by a lawyer, so the verb clause has to carry the
scope the noun was hiding.

**Pragmatics.** Declining a senior drafting instruction sentence by sentence.
Register pair, shifted inside one task: the sentence as counsel wants it and the
sentence as the cardholder needs it, written side by side and then argued.

**Pronunciation.** Stress shift in the unit's nominalisation pairs — *notify /
notification*, *disclose / disclosure*, *expose / exposure*, *advise / advice* —
because the stress moves and the vowel reduces, and a learner who keeps
first-syllable stress on *notification* is heard as hesitating.

**Mediation.** The learner takes the agreed English letter and produces the
Arabic version for the same readership, then reports back in English, in five
sentences, the two places where the Arabic forced a choice the English had
avoided. Direction: both ways, with summarising on the return leg.

**Working with AI.** A plain-language rewriting tool that reports a reading-age
score. Legitimate use: it finds the sentences over thirty words and the passive
constructions worth examining. **WHAT THIS DOES NOT DO:** it raises the score by
deleting modality — *you should change your PIN before Monday* becomes *you can
change your PIN* — and by cutting the conditional that limits the advice to one
group of cardholders, so a shorter letter now advises the wrong people to do
nothing. The boundary language taught: *"It shortened the instruction into an
option."*

**The Decision Room.** Four competing variables: the authority's expectation
that the reader can act; counsel's view of what the letter admits; the retail
channel's inability to answer telephones at the weekend; and a readership that
reads the letter on a telephone, in a second language, in under a minute. Decide
the opening sentence and where the reader's action goes, and justify in 230 to
320 words. **Withheld:** one document — the authority's guidance paragraph in
Reading 2, which nobody in the meeting has read; and one motive — Aziz wants the
letter held until after the weekend campaign.

**The Rehearsal.** Three roles: security head, external counsel, sales director.
Ten minutes. **Complication (sprung, on counsel's card):** counsel proposes a
new final sentence offering a goodwill measure, which commits the organisation
to something the security head cannot deliver.

**Performance task.** Write the cardholder letter, 280 to 320 words, and the
one-paragraph note to counsel naming what each changed sentence does and does not
admit. Marked on: (1) the first sentence contains a verb with an actor; (2) the
reader's single action appears once, early, and in the imperative; (3) scope is
stated without false precision; (4) no sentence commits the group to an action it
has not agreed; (5) a cardholder reading only the first four lines would still do
the right thing.

**Recycling.** From unit 1: *at this stage*, *approximate*, *the affected
population*, *to correct the record*. From Book 4 unit 7, the honest *partial*
answer; from Book 3 unit 6, the all-staff warning that must not cause panic.
This unit's eight productive items return in unit 3, unit 5, unit 8 and Book 6
unit 2.
**Depends on.** Unit 1 of this book; Book 3 unit 6.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | The Dahlat drafting meeting: the draft on the table with one sentence struck through twice, Rima with a pen, Aziz with a staffing roster, Faris between them | After this a learner can name the three readers of one sentence before reading about any of them |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *nouns to unpack* / *plain moves* / *the softening* — with each noun joined by a line to the verb it came from | Shows the vocabulary as a set of conversions, which is what the unit teaches |
| F02 | 3 | Contrast pair | Transformational | Six sentences twice: left nominalised, right as actor-verb-object, with the actor ringed on the right and the empty actor slot ringed on the left | Gives a retrieval route: the learner recalls the missing circle |
| F03 | 4 | Exchange A | Representational | The good drafting meeting as six turns with the function named in the margin: name the sentence / state the risk / propose / test against the reader / agree / record who agreed | Makes sentence-by-sentence negotiation visible as a procedure |
| F04 | 4 | Exchange B | Transformational | The same meeting with *"legal can have whatever wording they like"* boxed, and the three downstream deletions it licensed drawn as falling dominoes with the final letter at the end | The cost of a wholesale concession, made countable |
| F05 | 5 | Genre map | Organisational | The letter with its five moves labelled down the margin — what happened / what information / what we are doing / what you should do / where to get help — and the action's position flagged in both drafts | The learner sees that a move in the wrong place is a defect |
| F06 | 5 | Process chain | Organisational | Draft to legal review to channel review to send to helpline load, with the point at which a wording change creates a telephone call | Links a sentence to its operational consequence |
| F07 | 6 | Turn frame | Organisational | The defence of a sentence as four slots: *This says ___. It does not say ___. The reader needs ___. I can change ___ instead.* | The learner sees the whole turn before saying it to a lawyer |
| F08 | 7 | Build board | Organisational | The letter's five moves as a checklist that is also the marking rubric, with a word budget beside each move | The rubric is visible before the work, and it rations the words |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the sentence before and after the rewriting tool, with the deleted modal and the deleted conditional shown as two small holes and the reading-age score rising above them | Makes a score bought with meaning visible in one image |
| F10 | 9 | Evidence set | Interpretational | The two drafts, the staffing roster, the authority's guidance page and a one-minute reading strip showing how far a telephone reader gets | Puts all four variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Three cards: the security head's deliverable, counsel's exposure, the sales director's Saturday | Asymmetric information across three parties |
| F12 | 11 | Error autopsy | Transformational | *"Unauthorised access may have occurred."* → a cardholder who changed nothing → the repair, in three bands | One sentence, its cost in the world and its fix |
| F13 | 11 | Recall grid | Organisational | A 5x3 grid: the five moves against *the verb I use / the noun I avoid / where it goes* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a telephone screen showing only the first four lines of a letter, with the reader's thumb over the rest | The one idea of the unit, carried out of it |
| F15 | 5 | What the reader can do with it | Interpretational | The same paragraph rendered three ways, each with the action it enables drawn beneath: nothing, the wrong action, the right action | After this a learner can test a draft by what it enables rather than by how it sounds |
| F16 | 9 | The sentence and its three readers | Interpretational | One sentence at the centre with three reading paths leaving it — cardholder, regulator, counsel — each annotated with what that reader takes from it, the three readings deliberately incompatible | After this a learner can show why a single wording cannot be optimised for all three, and must be argued |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the three readers in the scene | Numbered callouts on F00 | Each item points at the person in the picture who holds it |
| 1.2 | 1 | Predict which sentence the lawyer changed first | Answer ruling, one line | A one-line rule says a short answer is wanted |
| 1.3 | 1 | Discuss: who owns the final wording? | Highlight band on the question | Marks the item that is discussion, not answer |
| 2.1 | 2 | Join each noun to the verb it was made from | Linking lines on a blank copy of F01 | The conversion is a line, so the exercise is a line |
| 2.2 | 2 | Place the fourteen items into the three clusters | Blank copy of F01 | The learner rebuilds the structure they saw |
| 2.3 | 2 | Rewrite four noun piles as clauses with actors | Slot frame with a named actor gap first | The actor gap comes first because that is the move |
| 2.4 | 2 | Which three items belong only in counsel's draft? | Gutter glyph: register | A register question marked as one |
| 3.1 | 3 | Unpack six nominalised sentences | Contrast rule, two columns | Reproduces F02's geometry |
| 3.2 | 3 | Repair two over-plain sentences that lost their scope | Strike-and-repair | The over-correction is shown as an edit |
| 3.3 | 3 | Mark which of five sentences admits something | Margin glyph: admission | The distinction is binary, so the mark is binary |
| 4.1 | 4 | Listen: label the six moves of the good meeting | Move labels, scrambled | The labels are the answer set |
| 4.2 | 4 | Listen: what three deletions followed the concession? | Domino spaces to complete on F04 | The consequence is a chain, so the answer space is a chain |
| 4.3 | 4 | Mark the turn that did the damage | Highlight band, learner-applied | Marking the page is retrieval |
| 4.4 | 4 | Say the four nominalisation pairs with the stress moved | Stress dots over both members of each pair | The pair must be printed together to be heard together |
| 5.1 | 5 | Label the five moves in both drafts | Move labels, one left blank per draft | The blanks are the finding |
| 5.2 | 5 | Where is the lawyer right? | Two-column comparison grid with one row ringed | Two texts need a grid; the ring forces a single answer |
| 5.3 | 5 | On F15, write the action each rendering enables | Three answer bands beneath the three renderings | The test is enablement, so the answer sits under the action |
| 6.1 | 6 | Build the defence of one sentence on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six disputed sentences | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: defend a sentence with the frame removed | Blank box with only the four move names | The scaffold withdraws visibly |
| 7.1 | 7 | Pull apart the model letter | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build the opening and the action together | F08 on the board with the word budget showing | The class writes against a visible rubric and a visible ration |
| 7.3 | 7 | Write your own letter, 280 to 320 words | F08 beside ruled space sized to 320 words | Rubric and work on one spread |
| 7.4 | 7 | Write the note to counsel: what it does and does not admit | Two-column ruled box headed *says / does not say* | The two-column shape is the argument |
| 8.1 | 8 | Find what the rewriting tool deleted | Learner-marked holes in the right panel of F09 | The deletion is invisible until marked |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *It shortened ___ into ___.* | The sentence pattern is the learning |
| 9.1 | 9 | On F16, write what each of the three readers takes | Three answer bands on the reading paths | The incompatibility must be written to be felt |
| 9.2 | 9 | How far does a telephone reader get? Mark it | Learner-drawn line on the one-minute reading strip | A spatial claim marked spatially |
| 9.3 | 9 | Decide and justify, 230 to 320 words | Ruled space with a four-point margin tally | The tally keeps all four variables in play |
| 10.1 | 10 | Run the drafting meeting | F11 role cards, cut-out rules | Cards keep the information asymmetric |
| 10.2 | 10 | Answer counsel's new final sentence | Single ruled line plus a tick-box pair *accept / propose instead* | The decision is binary and the alternative must be written |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 1 | Gutter glyphs, one per skill, unit numbers in the margin | Coverage and sources visible at a glance |
| 12.1 | 12 | Rate yourself against the three can-dos | Three-point scale as a row of marks | A visible scale, not a sentence |
| 12.2 | 12 | File the letter and add a row to the correction log | Portfolio flag beside one ruled row of F15 | The thread is kept where the work is filed |

### Unit 3 · Ten minutes, one number, and a heat map the committee has already seen twice

**The incident.** Dr Lamia Sarkis gives Faris Zuhdi ten minutes on the Audit and
Risk Committee agenda and one instruction: *"Do not bring me the colours again."*
Faris brings the colours again, in a new palette, with twenty-six risks on it.
Nine minutes in, a committee member asks what the worst twelve months would cost
the group, and Mr Aziz Barakat answers before Faris does, with a figure he has
made up in the room. Nothing is decided and the item returns next quarter.

**Event(s) taught.** Board cyber-risk update (inventory §4, event 13). Briefing
a non-technical executive, in its board form (event 12).

**Can-do statements.**
1. Can present one aggregate figure with its range and the two assumptions it
   rests on, in ninety seconds.
2. Can structure a ten-minute slot as one number, one option set and one ask,
   and name the decision sought in a single sentence.
3. Can answer a question that attacks the figure by distinguishing the number,
   the method and the assumption.

**CEFR scales.** Production — *Sustained monologue: putting a case*. Mediation —
*Explaining data in speech*. Strategy — *Monitoring and repair*.

**Reading 1.** *Two board papers on the same quarter* · 640 words together · one
built on a twenty-six-risk map, one built on one figure, a range, three options
and an ask. **The trap:** the map paper contains more information and answers
fewer questions, and the learner must find the two facts the map paper has that
the one-number paper has lost.
**Reading 2.** *The committee's own terms of reference, extract* · 300 words ·
what the committee may decide, what it may only note, and the words it uses for
each. **The trap:** three of the four verbs in the extract mean *note*, and only
one means *decide*.

**Conversation A.** The committee room, Faris's slot, eight minutes, run
properly: the figure, its range, the two assumptions, three options, the ask,
then questions. Longest turn 95 words.
**Conversation B.** The same slot going wrong. Faris opens *"I'll take you
through the risk landscape"*, and the damaging turn is the one in which a
senior non-specialist fills a silence with an invented figure that then has to be
displaced rather than corrected.

**Lexis (14).**
*Set 1 — the one number:* risk appetite **P**, aggregate exposure **P**, a loss
estimate **P**, risk tolerance **R**, annualised loss expectancy **R**.
*Set 2 — the shape of the ask:* an option set **P**, a recommendation **P**, to
seek a decision **P**, a mandate **R**, for noting **R**.
*Set 3 — what a colour hides:* to quantify **P**, qualitative **P**, a heat map
**R**, a confidence interval **R**.
Eight productive targets, six receptive-only.
*Source:* the risk-language set (brief §6, set 13) and the board-paper genre
moves in §5. *Risk appetite* and *risk tolerance* are taught as a contrast pair
because the research brief records them as routinely collapsed, and the Arabic
terms for threat, risk and vulnerability collapse further still.

**Pattern.** *It-clefts and wh-clefts for the ask* — *What we need from the
committee this morning is one decision*; *It is the insurance renewal, not the
incident, that sets the date*; *What the figure does not include is…* — taught
against unmarked declarative order and against the agenda sentence (*I will now
talk about our risk position*). **Why the event needs it:** ten minutes allows
one emphasis, and a cleft is the only structure in English that puts the
emphasis where the speaker chooses rather than where the syntax falls, so a slot
without clefts leaves the committee to decide for itself what mattered.

**Pragmatics.** Insisting, upward, without repeating. Register pair, shifted
inside one task: the figure as given to Lamia beforehand (*"central estimate
with a wide range, driven by two assumptions"*) and as given to the committee
(*"a bad twelve months costs the group about this much; here is the one decision
I need"*).

**Pronunciation.** Tonic stress in the cleft — the nucleus on the fronted
element and nowhere else — because a cleft said with even weight is longer than
the plain sentence and emphasises nothing, which is the worst of both.

**Mediation.** The committee's appetite statement exists only in last year's
Arabic minutes; Lamia reads it aloud and the learner renders it in English in two
sentences, then explains the group's current exposure against it in speech.
Direction: both ways, with summarising for a listener who will not read the
minutes.

**Working with AI.** A risk-quantification model that returns a single annual
loss figure from a scenario library. Legitimate use: it makes the arithmetic
repeatable and keeps last quarter's method visible. **WHAT THIS DOES NOT DO:**
the figure is driven by an asset-value field left at its default, which does not
appear anywhere in the output, and the model prints one number with no range —
so a committee member who changes one unseen assumption changes the headline by
a factor of three. The boundary language taught: *"The figure is a single point
from a default assumption; here is the range."*

**The Decision Room.** Four competing variables: ten minutes; a committee that
has seen the map twice and stopped reading it; a central estimate with a range
wide enough to embarrass; and an option that costs the retail channel revenue.
Decide what the ten minutes contains and justify in 230 to 320 words.
**Withheld:** one document — the model's assumption sheet, which names the
default; and one motive — Lamia needs a budget mandate recorded before the
insurance renewal and has not said so.

**The Rehearsal.** Four roles: security head, chief risk officer, a committee
member who asks for the number without one scenario in it, and the sales
director. Twelve minutes. **Complication (sprung, on the committee member's
card):** she asks for the figure recalculated with the ransomware scenario
removed, and wants it before the slot ends.

**Performance task.** Deliver the ten-minute slot, then write the 230-to-280-word
board note that records it. Marked on: (1) one figure, one range, two named
assumptions; (2) the ask is a single sentence naming the decision sought;
(3) each option carries what it costs and who bears it; (4) at least two clefts
used where the emphasis matters, and none where it does not; (5) the committee
could minute the decision from the note without asking a question.

**Recycling.** From unit 1: *approximate*, *as currently understood*. From unit
2: *to advise*, *exposure*. From Book 4 unit 4, the risk register entry that has
sat at high for two years; from Book 4 unit 5, the executive who asks before the
facts are in. This unit's eight productive items return in unit 4, unit 6, unit 9
and Book 6 unit 9.
**Depends on.** Units 1 and 2 of this book; Book 4 unit 4.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | The committee room: the screen showing twenty-six coloured cells, a clock at nine minutes, Aziz leaning forward mid-sentence, Lamia with last year's minutes in front of her | After this a learner can name the four things competing for ten minutes |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *the number* / *the ask* / *what a colour hides* — with *appetite* and *tolerance* drawn as two marks on one scale, not as synonyms | Separates the two items the field most often collapses |
| F02 | 3 | Contrast pair | Transformational | Six asks twice: left unmarked, right as clefts, with the fronted element ringed and the tonic stress marked above it | Gives a retrieval route: the ring and the stress mark recall the structure together |
| F03 | 4 | Exchange A | Representational | The good slot as six turns with the function named in the margin: figure / range / assumptions / options / ask / first question | Makes the shape of a ten-minute slot visible |
| F04 | 4 | Exchange B | Transformational | The same slot with the invented figure boxed, and the three later turns spent displacing it counted in the margin | The cost of a silence filled by somebody else, made countable |
| F05 | 5 | Genre map | Organisational | The one-number board paper with its moves labelled: ask / figure and range / assumptions / options and cost / recommendation / what we are not asking for | The learner sees that the ask comes first in this genre and nowhere else |
| F06 | 5 | Process chain | Organisational | Scenario library to model to figure to paper to minute to mandate, with the one point at which an unseen default enters | Locates the assumption inside the pipeline |
| F07 | 6 | Turn frame | Organisational | The ask as three slots: *What we need from you is ___. The figure is ___, with a range of ___. It assumes ___.* | The learner sees the whole turn before saying it |
| F08 | 7 | Build board | Organisational | The board note's six required elements as a checklist that is also the marking rubric | The rubric is visible before the work |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the model's output as one number, and the same model with the default field exposed and three alternative values fanning out from it | Makes a hidden assumption visible as a fan of outcomes |
| F10 | 9 | Evidence set | Interpretational | The twenty-six-cell map, the one-number paper, the committee's terms of reference and a ten-minute strip with the questions marked on it | Puts all four variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Four cards: the security head's ask, the risk officer's unstated budget need, the committee member's recalculation, the sales director's revenue line | Asymmetric information across four parties |
| F12 | 11 | Error autopsy | Transformational | *"I'll take you through the risk landscape."* → nine minutes used, nothing decided → the repair, in three bands | One opening, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 3x4 grid: *figure / option / ask* against *the structure I use / the word I avoid / what the committee may do with it* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a single figure with a horizontal range bar through it and one tick-box beneath headed *decision sought* | The one idea of the unit, carried out of it |
| F15 | 1 | Twenty-six cells, one decision | Interpretational | The heat map and the one-number paper side by side, each annotated with the decisions a committee can actually take from it, the map's column left almost empty | After this a learner can see that information and decidability are different quantities |
| F16 | 9 | The range and the appetite | Interpretational | The central estimate drawn as a bar with its range, and the appetite statement drawn as a line across it, the overlap shaded | After this a learner can show in one gesture whether the exposure sits inside the appetite or outside it |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the four things competing for ten minutes | Numbered callouts on F00 | Each item points at the place in the room it comes from |
| 1.2 | 1 | On F15, list what the committee can decide from each paper | Two answer columns inside F15 | The comparison is the content |
| 1.3 | 1 | Discuss: was Aziz wrong to answer? | Highlight band on the question | Marks the item that is discussion, not answer |
| 2.1 | 2 | Place appetite and tolerance on the scale | Two markers to position on F01's scale | The distinction is positional, so the task is positional |
| 2.2 | 2 | Place the fourteen items into the three clusters | Blank copy of F01 | The learner rebuilds the structure they saw |
| 2.3 | 2 | Complete six board sentences with the right item | Answer ruling sized to the item | A short rule says one item is wanted |
| 2.4 | 2 | Which three items would you never say to a committee? | Gutter glyph: register | A register question marked as one |
| 3.1 | 3 | Turn six plain asks into clefts | Contrast rule, two columns | Reproduces F02's geometry |
| 3.2 | 3 | Mark the tonic stress on four clefts, then say them | Stress dots over the fronted element | The structure is only audible through the stress |
| 3.3 | 3 | Repair two clefts that emphasise the wrong element | Strike-and-repair | The over-use is shown as an edit |
| 4.1 | 4 | Listen: label the six moves of the good slot | Move labels, scrambled | The labels are the answer set |
| 4.2 | 4 | Listen: count the turns spent displacing the invented figure | Tally boxes beside the transcript | An abstract cost made countable |
| 4.3 | 4 | Mark the turn that did the damage | Highlight band, learner-applied | Marking is retrieval |
| 5.1 | 5 | Label the six moves of the one-number paper | Move labels, one left blank | The blank is the finding |
| 5.2 | 5 | What two facts does the map paper have that the other lost? | Two-column comparison grid | Two texts need a grid |
| 5.3 | 5 | In the terms of reference, find the one verb that means decide | Margin flag plus three struck candidates | The distinction is lexical and must be marked on the text |
| 6.1 | 6 | Build the ask on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six asks, one frame | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: ninety seconds, frame removed | Blank box with three move names and a timer strip | The scaffold withdraws and the clock is visible |
| 7.1 | 7 | Pull apart the model board note | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build the figure-and-range paragraph together | F08 on the board | The class writes against the visible rubric |
| 7.3 | 7 | Write your own board note, 230 to 280 words | F08 beside ruled space sized to 280 words | Rubric and work on one spread |
| 8.1 | 8 | Change the default on F09 and write what happens to the headline | Three answer lines on the fan's three branches | The consequence belongs on the branch that causes it |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The figure is a single point from ___; the range is ___.* | The sentence pattern is the learning |
| 9.1 | 9 | On F16, shade where exposure sits outside appetite | Learner-shaded overlap | A positional claim marked positionally |
| 9.2 | 9 | Find the four competing variables in F10 | Findings strip beneath the evidence set | Evidence above, findings below, one spread |
| 9.3 | 9 | Decide and justify, 230 to 320 words | Ruled space with a four-point margin tally | The tally keeps all four variables in play |
| 10.1 | 10 | Deliver the slot to four parties | F11 role cards, cut-out rules, timer strip | Cards keep the information asymmetric; the timer is the task |
| 10.2 | 10 | Answer the recalculation request without recalculating | Single ruled line plus a tick-box pair *now / by when* | The answer is a commitment, so it needs a date box |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 1 | Gutter glyphs, one per skill, unit numbers in the margin | Coverage and sources visible at a glance |
| 12.1 | 12 | Rate yourself against the three can-dos | Three-point scale as a row of marks | A visible scale, not a sentence |
| 12.2 | 12 | File the board note and add a row to the correction log | Portfolio flag beside one ruled row | The thread is kept where the work is filed |

### Unit 4 · The auditor asks whether the control works, and you already know what the sample will show

**The incident.** Nabil Qattan's certification visit reaches the privileged-access
review. Faris Zuhdi says *"we review privileged accounts monthly"*, which is what
the standard says the group does. Nabil asks to see the last three months. Two of
the three were done by hand, late, by a colleague who has since left, and the
third is a screenshot with no date on it. Faris adds *"we always do it"*, and
what had been a minor finding becomes a question about whether the group knows
what it does.

**Event(s) taught.** ISO 27001 and internal audit interview (inventory §4, event
22). Risk register entry and acceptance request, as the place the gap must land
afterwards (event 14).

**Can-do statements.**
1. Can answer an audit question with a claim whose scope matches the evidence
   available, using a qualified universal.
2. Can distinguish aloud between a statement of intent, a record of performance
   and an attestation, and say which one is being offered.
3. Can agree the wording of a finding and convert it into a corrective action
   with an owner, an artefact and a date.

**CEFR scales.** Interaction — *Information exchange*, in its formal
question-and-answer form. Mediation — *Relaying specific information in speech*.
Competence — *Propositional precision*.

**Reading 1.** *Three audit findings from last year, with their corrective
actions closed out* · 560 words · two written so that a reader can see what
changed, one written so that nothing can be verified. **The trap:** the
unverifiable one has the most confident language and the earliest closure date.
**Reading 2.** *The control description from the group's own statement of
applicability* · 260 words · what the group says the control does, and the
frequency it commits to. **The trap:** the description says *reviewed at least
quarterly*, while everyone in the room has been saying *monthly* for two years,
so the over-claim is the group's own habit, not the auditor's trap.

**Conversation A.** The interview, eleven minutes, run properly: Nabil asks,
Faris answers with scope attached, offers the evidence he has, names what is
missing, and proposes the finding's wording himself. Longest turn 85 words.
**Conversation B.** The same interview going wrong. Faris answers *"we always
do it"*, and the damaging turn is the one in which an unqualified universal is
offered against a sample the speaker has not seen, so the auditor must now test
the speaker rather than the control.

**Lexis (14).**
*Set 1 — the audit register:* a nonconformity **P**, a finding **P**, corrective
action **P**, an observation **R**, the statement of applicability **R**.
*Set 2 — what counts as evidence:* evidence of performance **P**, a sample
**P**, to demonstrate **P**, contemporaneous **R**, an attestation **R**.
*Set 3 — qualifying what you claim:* as a rule **P**, with two exceptions **P**,
to the best of my knowledge **R**.
Eight productive targets, six receptive-only.
*Source:* the governance-and-audit set (brief §6, set 12), whose wording is the
working language of a certification interview. *The commonly quoted control count
and theme structure of the management-system standard are not printed anywhere in
this unit: the research brief records them as unverified.*

**Pattern.** *Qualified universals and exception phrases* — *as a rule, monthly*;
*in every case I have checked*; *with two exceptions, which I can name*; *other
than the two service accounts* — taught against the unqualified universal (*we
always review them*) and against the total retreat (*sometimes, it depends*).
**Why the event needs it:** an auditor tests a claim against a sample, so a claim
wider than the evidence fails on the first document, and a claim narrower than
the evidence reads as a confession; only a quantifier with a stated exception
survives a sample either way.

**Pragmatics.** Conceding a gap while keeping the control's standing. Register
pair, shifted inside one task: the same answer to the auditor (*"as a rule
monthly; two of the last three were manual and late, and I can show you both"*)
and to the chief risk officer an hour later (*"we have a finding coming, and I
would rather we proposed the wording"*).

**Pronunciation.** The *assess / access* pair and final /s/ against /z/ in the
unit's own words — *assess*, *access*, *evidence*, *exceptions*, *samples* —
because the two verbs sit one syllable apart in an audit answer and the wrong one
turns a judgement into an entry.

**Mediation.** Nabil asks in English; the control owner at Khor Sumra answers in
Arabic on the telephone; the learner relays the answer, then summarises the
agreed finding wording in English in three sentences for the auditor's notebook.
Direction: both ways, with summarising on the return leg.

**Working with AI.** An evidence-retrieval assistant over the control library,
asked *show me evidence that privileged access reviews happen*. Legitimate use:
it finds the three artefacts a human would need twenty minutes to locate.
**WHAT THIS DOES NOT DO:** it cannot tell a statement of intent from a record of
performance, so it returns the policy and the standard as evidence that the
control operates, and ranks them first because they match the query wording best.
The boundary language taught: *"That is what we say we do; the record of it being
done is this."*

**The Decision Room.** Four competing variables: a control the sample will show
is not operating; a certificate decision due in three weeks; a departed
colleague who cannot be asked; and the group's own habit of saying *monthly*
when the standard says *quarterly*. Decide what Faris says next and what the
finding should say, and justify in 230 to 320 words. **Withheld:** one document —
the ticket showing two of the three reviews were done manually and late; and one
motive — Nabil has an unresolved finding from another interview that this answer
would either close or corroborate.

**The Rehearsal.** Three roles: security head, lead auditor, control owner on the
telephone. Twelve minutes. **Complication (sprung, on the auditor's card):** he
asks to choose the sample himself, from a list he has brought.

**Performance task.** Take the interview, then write the finding and its
corrective action, 250 to 300 words together. Marked on: (1) every claim carries
a quantifier that matches the evidence; (2) intent, performance and attestation
are distinguished aloud at least once; (3) the finding's wording is proposed, not
received; (4) the corrective action names a person, an artefact and a date;
(5) nothing is claimed that the sample would contradict.

**Recycling.** From unit 1: *to become aware*, *at this stage*. From unit 2: *a
point of contact*. From unit 3: *a recommendation*, *to seek a decision*,
*qualitative*. From Book 4 unit 3, the action with an owner and a date. This
unit's eight productive items return in unit 5, unit 7, unit 10 and Book 6
unit 5.
**Depends on.** Units 1 and 3 of this book; Book 4 unit 3.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | A small meeting room: Nabil with a sample list and a notebook, Faris with a laptop showing an undated screenshot, a wall calendar with three months ringed | After this a learner can name the four things at stake in an audit answer |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *the register* / *evidence* / *qualifiers* — with the three evidence types drawn as a ladder from intent to record | Separates the three things learners routinely offer as one |
| F02 | 3 | Contrast pair | Transformational | Six answers twice: left as unqualified universals, right with quantifier and exception, the quantifier ringed and the exception underlined | Gives a retrieval route: ring plus underline recalls both halves of the move |
| F03 | 4 | Exchange A | Representational | The good interview as six turns with the function named in the margin: question / qualified claim / evidence offered / gap named / wording proposed / date agreed | Makes the shape of an audit answer visible |
| F04 | 4 | Exchange B | Transformational | The same interview with *"we always do it"* boxed, and the auditor's three follow-up questions drawn as widening circles around the claim | The cost of an over-claim, drawn as a widening scope |
| F05 | 5 | Genre map | Organisational | The three old findings with their moves labelled: condition / requirement / evidence seen / corrective action / verification — the weak one showing two empty labels | The learner sees the missing moves instead of being told the entry is poor |
| F06 | 5 | Process chain | Organisational | Interview to finding to corrective action to verification to certificate decision, with the point at which a wording choice fixes a deadline | Links a sentence to a date |
| F07 | 6 | Turn frame | Organisational | The answer as four slots: *As a rule, ___. With ___ exceptions, which are ___. I can show you ___. I cannot show you ___.* | The learner sees the whole answer before giving it |
| F08 | 7 | Build board | Organisational | The finding and corrective action's five required elements as a checklist that is also the marking rubric | The rubric is visible before the work |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the assistant's ranked results, and the same three artefacts re-sorted onto the intent-to-record ladder, with the top result landing on *intent* | Makes a ranking error visible as a position on a ladder |
| F10 | 9 | Evidence set | Interpretational | The sample list, the two late reviews, the undated screenshot, the statement of applicability extract and a three-week strip to the certificate decision | Puts all four variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Three cards: the security head's certificate, the auditor's unresolved finding, the control owner's memory of who did the review | Asymmetric information across three parties |
| F12 | 11 | Error autopsy | Transformational | *"We always do it."* → three follow-up questions and a widened scope → the repair, in three bands | One phrase, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 3x4 grid: *intent / performance / attestation* against *what it is called / what it proves / what it does not prove / an example from this unit* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a claim written across a page with a bracket beneath it holding exactly the documents that support it, and one document left outside the bracket | The one idea of the unit, carried out of it |
| F15 | 2 | The intent-to-record ladder | Interpretational | Four rungs — policy, standard, attestation, contemporaneous record — with the same control described at each rung and the question each rung can answer | After this a learner can say which rung an offered document stands on |
| F16 | 9 | The claim and the sample | Interpretational | A claim drawn as a wide bracket over twelve months, the sample drawn as three ringed months beneath it, and the overlap shaded to show what the sample can and cannot test | After this a learner can show why a wide claim fails on a narrow sample |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the four things at stake in the scene | Numbered callouts on F00 | Each item points at the object in the room that carries it |
| 1.2 | 1 | Predict the auditor's next question | Answer ruling, one line | A one-line rule says a short answer is wanted |
| 1.3 | 1 | Discuss: should Faris have said anything before the sample was chosen? | Highlight band on the question | Marks the item that is discussion, not answer |
| 2.1 | 2 | Put six offered documents on the ladder | Learner-placed markers on F15 | The distinction is a position, so the task is a position |
| 2.2 | 2 | Place the fourteen items into the three clusters | Blank copy of F01 | The learner rebuilds the structure they saw |
| 2.3 | 2 | Complete six audit answers with the right item | Answer ruling sized to the item | A short rule says one item is wanted |
| 2.4 | 2 | Which two items belong to the auditor's register, not yours? | Gutter glyph: register | A register question marked as one |
| 3.1 | 3 | Add a quantifier and an exception to six claims | Contrast rule, two columns | Reproduces F02's geometry |
| 3.2 | 3 | Repair two answers that retreated too far | Strike-and-repair | The over-correction is shown as an edit |
| 3.3 | 3 | On F16, mark what the three-month sample cannot test | Learner-shaded area outside the overlap | The limit of a sample is spatial |
| 4.1 | 4 | Listen: label the six moves of the good interview | Move labels, scrambled | The labels are the answer set |
| 4.2 | 4 | Listen: how many follow-ups did the over-claim cause? | Tally boxes beside the widening circles of F04 | The cost is countable and the figure counts it |
| 4.3 | 4 | Mark the turn that did the damage | Highlight band, learner-applied | Marking is retrieval |
| 4.4 | 4 | Minimal-pair drill: assess and access, in five sentences | Paired phoneme marks over both words in each sentence | The pair must appear in context to be heard in context |
| 5.1 | 5 | Label the five moves in the three old findings | Move labels, two left blank | The blanks are the finding |
| 5.2 | 5 | Which closed finding cannot be verified, and why? | Three-column comparison grid | Three texts need a grid, not prose |
| 5.3 | 5 | Find the frequency the group actually committed to | Margin flag on the paragraph | Navigation inside a dense text |
| 6.1 | 6 | Build the answer on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six questions, one frame | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: answer three questions with the frame removed | Blank box with only the four move names | The scaffold withdraws visibly |
| 7.1 | 7 | Pull apart a model finding and its corrective action | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Draft the finding's wording together | F08 on the board | The class writes against the visible rubric |
| 7.3 | 7 | Write your finding and corrective action, 250 to 300 words | F08 beside ruled space sized to 300 words | Rubric and work on one spread |
| 8.1 | 8 | Re-sort the assistant's three results onto the ladder | Learner-drawn arrows from the right panel of F09 to F15's rungs | The error is a mis-sort, so the repair is a sort |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *That is what we say we do; the record is ___.* | The sentence pattern is the learning |
| 9.1 | 9 | Find the four competing variables in F10 | Findings strip beneath the evidence set | Evidence above, findings below, one spread |
| 9.2 | 9 | Write the sentence you would say next | Single ruled line, ringed | One line forces one sentence |
| 9.3 | 9 | Decide and justify, 230 to 320 words | Ruled space with a four-point margin tally | The tally keeps all four variables in play |
| 10.1 | 10 | Take the interview | F11 role cards, cut-out rules | Cards keep the information asymmetric |
| 10.2 | 10 | Respond when the auditor chooses the sample | Highlight band on the sample list card | Marks the one turn the complication creates |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 1 | Gutter glyphs, one per skill, unit numbers in the margin | Coverage and sources visible at a glance |
| 12.1 | 12 | Rate yourself against the three can-dos | Three-point scale as a row of marks | A visible scale, not a sentence |
| 12.2 | 12 | File the finding and add a row to the correction log | Portfolio flag beside one ruled row | The thread is kept where the work is filed |

### Unit 5 · Your own detection was running the night it missed, and the room wants to know why

**The incident.** Yara Mounib wrote the rule that was supposed to catch
administrative sign-ins from outside the group's own networks. It ran all night.
It did not fire, because the sign-in records it reads stopped being collected in
the group tenant eleven weeks ago, and Maya Dirani said so in a change record
nobody linked to the rule. In the debrief Yara says *"the rule works"*, which is
true and useless, and Nabil Qattan, who is in the room, writes down that the
group could not say whether its own detection operated.

**Event(s) taught.** Purple-team debrief as the defender (inventory §4, event
27). Detection rule rationale and tuning note (event 25).

**Can-do statements.**
1. Can explain why a detection did not fire by separating the rule's logic, its
   data source and its threshold.
2. Can concede a design limitation and counter it in the same turn, without
   either denying the gap or accepting blame for it.
3. Can write a rationale note of 230 to 280 words that states the detection's
   goal, its blind spots and its false-positive sources.

**CEFR scales.** Production — *Sustained monologue: putting a case*. Mediation —
*Explaining data in speech and writing*. Strategy — *Monitoring and repair*.

**Reading 1.** *Two detection rationale notes* · 620 words together · one with
blind spots and false positives stated, one with a validation line that says
*tested in production*. **The trap:** the weaker note is the one with the test
evidence, and the learner must see that the test proves the rule can fire, not
that it would have fired on this data.
**Reading 2.** *The tenant change record* · 240 words · eleven weeks of platform
changes in a table, one of which removed a log category. **The trap:** the entry
is worded as an improvement, in the language of cost reduction, and the log
category is named only by its code.

**Conversation A.** The debrief, ten minutes, run properly: the testers describe
what they did, Yara separates logic from source from threshold, concedes the
blind spot, and counters with what the rule does cover. Longest turn 90 words.
**Conversation B.** The same debrief going wrong. Yara says *"the rule works —
it must be a logging problem"*, and the damaging turn is the one in which a
defender moves the fault to another team in front of an auditor, so that the room
now has two problems and no owner for either.

**Lexis (14).**
*Set 1 — the rule and its reach:* a detection **P**, coverage **P**, a data
source **P**, a blind spot **P**, telemetry **R**.
*Set 2 — why it did not fire:* a false negative **P**, to validate **P**, a
suppression **R**, a threshold **R**, a test case **R**.
*Set 3 — owning the design:* a design decision **P**, a trade-off **P**, by
design **R**, an accepted limitation **R**.
Eight productive targets, six receptive-only.
*Source:* the detection-engineering set (brief §6, set 10) at design level, and
the detection-rationale genre moves in §5, whose own headings — goal, strategy,
blind spots, false positives, validation, priority — are the rationale note's
structure. Tactic names appear in this unit as labels for what the testers did,
never as procedure.

**Pattern.** *Concessive subordination with a contrastive counter* — *While the
rule did fire on the first host, it could not fire on the second, because that
source is no longer collected*; *Granted that the threshold was mine, the gap is
in the data, and both are mine to state* — taught against flat denial (*the rule
was fine*) and flat apology (*my fault, I will fix it*). **Why the event needs
it:** a debrief asks a designer to admit a miss and keep the design's standing in
one turn, and only a concessive clause can carry both; a sentence with one of the
two is heard as defensive or as resignation.

**Pragmatics.** Conceding without transferring blame. Register pair, shifted
inside one task: the same explanation to the testers (*"no source, so no
detection; the logic is sound and I can show the test case"*) and to the auditor
in the room, who needs to hear who now owns the gap.

**Pronunciation.** Contrastive stress for correction on the unit's own words —
*the rule DID fire*, *it was not the LOGIC*, *that source is NOT collected* —
because emphatic stress is the repair tool of a debrief, and a correction said
with flat weight is heard as a contradiction rather than a clarification.

**Mediation.** The tester's written findings are in English; Maya's change record
is annotated in Arabic by the platform team; the learner reconciles the two and
explains in English, in six sentences, what the two documents together show.
Direction: both ways, with summarising for a room that has read neither.

**Working with AI.** A detection-coverage tool that maps rules to tactic names
and returns a coverage percentage. Legitimate use: it finds the tactics with no
rule at all, which is a real and useful gap list. **WHAT THIS DOES NOT DO:** it
counts a rule's existence as coverage, not a rule's ability to fire, and it has
no view of whether the data source behind each rule is still being collected —
so the group's coverage figure rose in the week the logs stopped. The boundary
language taught: *"We have a rule for it; we do not currently have the data for
it."*

**The Decision Room.** Four competing variables: a design decision that was
defensible when made; a data source switched off by another team for cost; an
auditor in the room who is recording the answer; and a backlog in which fixing
this rule displaces two others. Decide what the debrief minute says, and
justify in 230 to 320 words. **Withheld:** one document — the change record
entry naming the removed log category by code only; and one motive — the shift
manager wants the gap recorded as an accepted limitation before the audit closes
rather than as an open action.

**The Rehearsal.** Four roles: detection owner, lead tester, platform engineer,
auditor as observer. Twelve minutes. **Complication (sprung, on the tester's
card):** the tester states that the rule would not have fired even with the
source collected, because of the threshold.

**Performance task.** Give the explanation, then write the rationale note, 230 to
280 words. Marked on: (1) logic, data source and threshold are separated;
(2) at least two concessive-plus-counter turns, each with the counter after the
concession; (3) blind spots and false-positive sources are both stated;
(4) the gap has one named owner and one date; (5) nobody in the room could
reasonably say the explanation blamed another team.

**Recycling.** From unit 1: *a reportable incident*. From unit 3: *a trade-off*
is new, but *aggregate exposure* and *to quantify* return in the coverage
argument. From unit 4: *evidence of performance*, *a sample*, *to demonstrate*.
From Book 3 unit 2, the false positive that annoyed the finance team. This unit's
eight productive items return in unit 6, unit 8, Book 6 unit 1 and Book 6 unit 4.
**Depends on.** Units 3 and 4 of this book; Book 3 unit 2.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | The debrief room: the testers' timeline on the wall, Yara standing at her own rule on a screen, Maya joining late, Nabil at the side with a notebook | After this a learner can name the four audiences a designer answers at once |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *reach* / *why it did not fire* / *owning the design* — with a line from each cluster-two item to the part of a rule it describes | Shows that the vocabulary maps onto the parts of a rule, not onto opinions about it |
| F02 | 3 | Contrast pair | Transformational | Six explanations twice: left as denial or apology, right as concession plus counter, with the concessive clause tinted and the counter ringed | Gives a retrieval route: the two-part shape is recalled as two marks |
| F03 | 4 | Exchange A | Representational | The good debrief as six turns with the function named in the margin: finding / logic / source / threshold / concession and counter / owner | Makes the order of a defence visible |
| F04 | 4 | Exchange B | Transformational | The same debrief with *"it must be a logging problem"* boxed, and two arrows leaving the room towards two teams, neither arrow landing on an owner | The cost of displaced blame, drawn as arrows with no destination |
| F05 | 5 | Genre map | Organisational | The stronger rationale note with its moves labelled: goal / categorisation / strategy / technical context / blind spots / false positives / validation / priority | The learner sees that blind spots are a required move, not a confession |
| F06 | 5 | Process chain | Organisational | Log source to collection to rule to threshold to alert to triage, with the single break point where collection stopped | Locates the break inside the pipeline rather than in a person |
| F07 | 6 | Turn frame | Organisational | The defence as four slots: *While ___, it ___ because ___. The logic ___. The gap is ___, and it is owned by ___.* | The learner sees the whole turn before saying it |
| F08 | 7 | Build board | Organisational | The rationale note's eight moves as a checklist that is also the marking rubric, with blind spots and false positives marked as mandatory | The rubric is visible before the work and names what cannot be omitted |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the coverage figure rising week by week, and beneath it the collection status of each rule's data source, with the week the two diverge ringed | Makes a false measure visible as a divergence |
| F10 | 9 | Evidence set | Interpretational | The tester timeline, the rule, the change record, the backlog list and an eleven-week strip with the collection stop marked | Puts all four variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Four cards: the designer's rule, the tester's claim about the threshold, the engineer's change record, the auditor's silent note-taking | Asymmetric information across four parties |
| F12 | 11 | Error autopsy | Transformational | *"It must be a logging problem."* → two teams, no owner → the repair, in three bands | One phrase, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 3x4 grid: *logic / source / threshold* against *what it is / how it fails / how you say so / who owns it* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a rule drawn as a pipe with a tap upstream of it turned off, and the rule itself intact | The one idea of the unit, carried out of it |
| F15 | 3 | Concede then counter | Interpretational | The same sentence drawn three ways — concession only, counter only, concession then counter — with the room's reaction written beneath each | After this a learner can see that the order of the two clauses changes what the room hears |
| F16 | 9 | Coverage against collection | Interpretational | Two lines on one axis over eleven weeks: rules mapped to tactics rising, data sources collected falling, the crossing unmissable | After this a learner can show why a rising coverage figure can mean a falling defence |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the four audiences in the room | Numbered callouts on F00 | Each item points at the person who holds it |
| 1.2 | 1 | Predict what the auditor will write down | Answer ruling, one line | A one-line rule says a short answer is wanted |
| 1.3 | 1 | Discuss: whose gap is this? | Highlight band on the question | Marks the item that is discussion, not answer |
| 2.1 | 2 | Match each item to the part of the rule it describes | Numbered callouts on a redrawn rule diagram | Ties vocabulary to the part it names; no split attention |
| 2.2 | 2 | Place the fourteen items into the three clusters | Blank copy of F01 | The learner rebuilds the structure they saw |
| 2.3 | 2 | Complete six sentences about a miss with the right item | Answer ruling sized to the item | A short rule says one item is wanted |
| 2.4 | 2 | Which two items would you not use in front of an auditor? | Gutter glyph: register | A register question marked as one |
| 3.1 | 3 | Turn six denials into concession plus counter | Contrast rule, two columns | Reproduces F02's geometry |
| 3.2 | 3 | Reverse two sentences and say what the room now hears | Two answer bands beneath F15 | The order effect must be written to be noticed |
| 3.3 | 3 | Mark the contrastive stress, then say five corrections | Stress dots over the corrected element | The repair is audible only through the stress |
| 4.1 | 4 | Listen: label the six moves of the good debrief | Move labels, scrambled | The labels are the answer set |
| 4.2 | 4 | Listen: where do the two arrows in F04 end? | Arrow completion on F04 | The failure is that they end nowhere; drawing it proves it |
| 4.3 | 4 | Mark the turn that did the damage | Highlight band, learner-applied | Marking is retrieval |
| 5.1 | 5 | Label the eight moves of the stronger note | Move labels, two left blank | The blanks are the finding |
| 5.2 | 5 | Which note's validation line proves less than it claims? | Two-column comparison grid | Two texts need a grid |
| 5.3 | 5 | Find the change-record entry that removed a log category | Margin flag plus a code key printed beside the table | The entry is findable only if the code is decoded on the same spread |
| 6.1 | 6 | Build the defence on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six misses, one frame | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: explain a miss with the frame removed | Blank box with only the four move names | The scaffold withdraws visibly |
| 7.1 | 7 | Pull apart the model rationale note | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Write the blind-spots move together | F08 on the board with the mandatory moves ringed | The class writes against the visible rubric |
| 7.3 | 7 | Write your own rationale note, 230 to 280 words | F08 beside ruled space sized to 280 words | Rubric and work on one spread |
| 8.1 | 8 | On F09, ring the week coverage and collection diverge | Learner-drawn ring on the two-line panel | The error is a divergence, so the task is to find it |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *We have a rule for ___; we do not have ___ for it.* | The sentence pattern is the learning |
| 9.1 | 9 | On F16, write the two sentences the lines support | Two answer lines beneath the figure | The claim must be read off the figure |
| 9.2 | 9 | Find the four competing variables in F10 | Findings strip beneath the evidence set | Evidence above, findings below, one spread |
| 9.3 | 9 | Decide and justify, 230 to 320 words | Ruled space with a four-point margin tally | The tally keeps all four variables in play |
| 10.1 | 10 | Run the debrief | F11 role cards, cut-out rules | Cards keep the information asymmetric |
| 10.2 | 10 | Answer the threshold claim | Single ruled line plus a tick-box pair *accept / test* | The answer must commit to one of two routes |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 2 | Gutter glyphs, one per skill, unit numbers in the margin | Coverage and sources visible at a glance |
| 12.1 | 12 | Rate yourself against the three can-dos | Three-point scale as a row of marks | A visible scale, not a sentence |
| 12.2 | 12 | File the rationale note and add a row to the correction log | Portfolio flag beside one ruled row | The thread is kept where the work is filed |

