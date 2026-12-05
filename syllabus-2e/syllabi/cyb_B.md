## Book 3 · B1.1 · Call it, or say why you cannot

### What this book does

Book 3 teaches an analyst to **commit**. Books 1 and 2 taught the record; this
book asks what the record is *for*, and the answer is always a decision
somebody else will take on the strength of it. Ten units, ten moments at which
an analyst must say how sure they are, in writing, with the evidence attached —
and then say it again out loud to somebody more senior, under a clock. The
verdict vocabulary of the profession arrives here in full: true positive,
false positive, benign true positive, inconclusive, *consistent with*, *cannot
rule out*. So does its opposite number, the ask: an escalation whose first
sentence is background has already failed.

The arc raises one lever at a time, as Part Six requires. **Units 1 and 2 raise
nothing** — the models are given whole, planning time is full, and the learner
writes about events that are finished and documented. **Units 3 and 4 add
elements**: a second party on the line at two in the morning, then eleven of
them on a bridge. **Units 5 and 6 add reasoning** — the learner must now say
*why* nothing has changed, and *why* five thousand readers should do one thing
and not another. **Units 7 and 8 add displaced reference**: reporting what an
advisory claims about a product nobody has yet confirmed we run, and
forecasting what would happen if a patch went on before a traffic peak.
**Unit 9 removes planning time** — the change board asks for the rollback plan
in the meeting. **Unit 10 adds an unpredictable interlocutor** and runs the
whole genre at once, with a user who has already denied the thing you are
asking her about.

The thread is the **verdict column** of the Dahlat triage queue. It opens the
book with nine of twenty-two tickets reading *inconclusive*, and Hind Ayyash's
second rule — *no ticket closes without a verdict and a next step with a name
beside it* — is the running question of the term: will Yara call it before
somebody makes her?

### The cast

| Name | Role | Personality, in one line | Units they drive |
|---|---|---|---|
| **Yara Mounib** | Tier-1 analyst with verdict authority since the autumn rota; came across from the Qantara service desk | Now writes six words where six are needed, and still hopes somebody else will sign the verdict | 1, 2, 3, 5, 6, 7, 9, 10 |
| **Hind Ayyash** | Shift lead, tier 2, twelve years, formerly a network engineer at Khor Sumra | Keeps the verdict column in front of the room and reads it aloud at 07:05 whether anyone wants her to or not | 1, 3, 4, 5, 10 |
| **Nadia Oueis** | Detection engineer, Dahlat; owns the rules and the data sources behind them | Will defend a noisy rule for exactly as long as it takes someone to show her the evidence, and then rewrites it in an afternoon | 1, 2, 7, 9 |
| **Fadi Haddad** | On-call platform engineer, tier 3; the person the pager reaches at 02:00 | Woken, he is competent and unforgiving: three sentences of background and he asks what you actually want | 3, 4, 8, 9 |
| **Lamia Serhan** | Finance systems administrator, Dahlat; her month-end run is what the rule keeps firing on | Has been patient for four weeks and has stopped being patient in writing | 2, 5, 6, 9 |
| **Ziad Ammar** | IT supervisor, Tilal maintenance depot — one site, four hundred staff, no analyst | Knows every cable in the depot and has never once been asked for a log | 4, 5, 7, 8 |
| **Rima Khalfan** | Internal communications officer, Dahlat head office | Will not send anything to five thousand people that tells them to be afraid without telling them what to do | 4, 5, 6, 10 |
| **Mr Imad Khoury** | IT manager, Khor Sumra crossing — the asset owner at the other end of the advisory | Friendly on the telephone, invisible in writing, and now the owner of four hosts nobody can patch before the holiday | 7, 8, 9, 10 |

Four women and four men; two analysts, a detection engineer, an on-call
engineer, a business administrator, a remote IT supervisor, a communications
officer and a remote asset owner. **Every one appears in at least four of the
ten units**, and the verdict-column thread runs through all ten.

### Unit 1 · "It looks bad" sat in the queue for six hours with nobody's name on it

**The incident.** At 23:40 Yara opens an alert about a travel-card database
account signing in from a network nobody recognises. She gathers four good
pieces of evidence, writes *Looks bad — escalating* in the ticket, and goes off
shift. At 07:05 Hind reads the verdict column aloud: nine of twenty-two tickets
say *inconclusive* and one says *looks bad*. Nobody picked it up overnight,
because *looks bad* told the night shift neither what Yara believed nor what
she wanted done, and the account signed in twice more while the ticket waited.

**Event(s) taught.** Triage note in a ticket — the verdict sentence and the
evidence beneath it (inventory §4, event 2). SOC shift stand-up and handover —
reading a verdict aloud and defending it (event 1).

**Can-do statements.**
1. Can write a one-sentence verdict naming one of the four standard outcomes,
   and place it as the first line of a triage note rather than the last.
2. Can attach three pieces of evidence to a verdict using *indicates*,
   *is consistent with* and *does not rule out*, so that a reader can see which
   part of the claim rests on what.
3. Can say aloud, in under a minute, which verdict was reached, on what
   evidence, and what the next step is and whose it is.

**CEFR scales.** Production — *Sustained monologue: giving information*
(the one-minute verdict statement). Mediation — *Explaining data in writing*
(four enrichment results turned into a claim a non-specialist reader can
follow). Competence — *Propositional precision*.

**Reading 1.** *Four closed triage notes from the Dahlat queue* · 300 words ·
one note per standard verdict, three of them sound and one — the longest —
reaching *false positive* on evidence that only shows the analyst could not
find anything. **The trap:** the weakest note is the most detailed, because
detail about what was searched is not evidence about what happened.

**Reading 2.** *The queue's own verdict guide, one page from the shift folder* ·
210 words · the four verdicts defined, each with the sentence frame it takes
and the evidence it requires, and a closing line requiring a next step with an
owner. **The trap:** it defines *benign true positive* — the alert was right and
the activity was authorised — and three of the four notes above have used
*false positive* for exactly that.

**Conversation A.** Stand-up, Dahlat floor, 07:05, two minutes. Yara and Hind,
run properly: verdict first, then the three pieces of evidence in descending
strength, then the one thing that is not ruled out, then the next step and the
name against it. Longest turn 46 words.

**Conversation B.** The same slot, three minutes, going wrong. Yara's opening
turn is *"So I looked at it for about an hour and there's quite a lot going
on…"*; the verdict never arrives, Hind asks three times what Yara thinks, and
the damaging turn is *"I'd rather someone senior called it."*

**Lexis (14).**
*Set 1 — the four verdicts:* a verdict **P**, a true positive **P**, a false
positive **P**, inconclusive **P**, a benign true positive **R**.
*Set 2 — attaching the evidence:* to indicate **P**, consistent with **P**, to
rule out **P**, an artefact **R**, a data source **R**.
*Set 3 — what the alert did:* to fire **P**, a rule name **R**, enrichment
**R**, reputation **R**.
Eight productive targets, six receptive-only.
*Source:* the verdicts-and-hedging set (brief §6, set 3) and the detection
set's data-source vocabulary (set 10), checked against the standards-body
glossary named in Part Four. Nine of the fourteen sit at B1 or below on the
general-service list; *a benign true positive*, *enrichment*, *an artefact* and
*reputation* are technical, glossed, and three of the four are receptive.

**Pattern.** *Verbs of evidence with a* that*-clause, and the prepositional
frame* consistent with — *the sign-in location **indicates that** the session
did not come from the office range; the user agent **is consistent with** the
finance team's own laptops; the absence of a download **does not rule out**
access* — taught against the bare assertion (*"it is an attack"*, *"it is a
virus"*) and against the bare negative (*"nothing happened"*). **Why the event
needs it:** a verdict is a claim about something nobody watched happen, so every
part of it has to be visibly fastened to a piece of evidence or to nothing; the
structure is what lets the next reader see which of the two it is, and the
research brief records over-assertion as the characteristic first-language
habit this profession punishes hardest.

**Pragmatics.** Committing without over-claiming. Register pair: the same
judgement said across the desk to another analyst (*"I'd call that a true
positive, the location's wrong"*) and written in the verdict field for an
auditor to read six weeks later (*"Verdict: true positive. The sign-in
originated outside any Qantara range."*)

**Pronunciation.** Final consonant clusters on this unit's own plurals —
*positives*, *artefacts*, *alerts*, *hosts*, *data sources* — because the
cluster is reduced to a single consonant by default and *two false positives*
heard as *two false positive* makes a count unusable on a bridge.

**Mediation.** The Mina Bassam duty supervisor rings in Arabic to ask what the
ticket means for his till staff; Yara explains the verdict and its one
uncertainty in Arabic without using the English verdict word, then writes the
English evidence line for the ticket. Direction: L2→L1 spoken, then L1→L2
written.

**Working with AI.** A triage assistant that reads the alert and its enrichment
and returns a ranked judgement with a percentage. Legitimate use: it assembles
the four enrichment results in one place, which saves Yara nine minutes of
tab-switching. **WHAT THIS DOES NOT DO:** it never produces a verdict. It
returns *likely benign, 72%* — a number on a scale, not one of the four words
the queue will accept — and a ticket closed on a percentage cannot be defended
to an auditor who asks which verdict was reached. The boundary language taught:
*"The assistant gave me a score, not a verdict; the verdict is mine."*

**The Decision Room.** The account is a shared finance service account; the
sign-in came from a residential network in the right country at 23:12; and
there is no evidence of any query being run afterwards. **Three competing
variables:** the strength of the location evidence, the absence of follow-on
activity, and the cost of locking an account that runs the month-end.
Decide which of the four verdicts to write, and justify it in four sentences
(110–150 words). **Withheld (one fact):** the finance team's remote-working
arrangement for the month-end week is not in any document on the table, and
nobody has asked Lamia Serhan.

**The Rehearsal.** Two roles: analyst and shift lead. Six minutes. **Complication
(announced in advance, printed on both cards):** the shift lead will ask, once,
*"and if you are wrong?"* — and the verdict must survive being restated.

**Performance task.** Write the triage note (110–150 words) and then deliver it
aloud in one minute. Marked on: (1) the verdict is one of the four words and is
the first line; (2) three pieces of evidence, each attached by an evidence verb
or *consistent with*; (3) one thing explicitly not ruled out; (4) a next step
with a person's name against it; (5) the spoken version reaches the verdict in
the first sentence.

**Recycling.** From book 1: *an alert*, *a ticket*, *the host*, *an account*,
*the next step*, *a summary line*, *to close*, *the status*. From book 2: the
closure vocabulary of the ticket that said "fixed", and the ownership question
of two analysts on one incident. This unit's eight productive items return in
units 2, 4, 7 and the integrated unit 10.
**Depends on.** Book 2, the units on ticket closure and on incident ownership.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | The Dahlat floor at 07:05: the triage queue projected with its verdict column visible, nine rows reading *inconclusive* and one reading *looks bad*, Yara's coat still on a chair, Hind standing at the screen | After this a learner can see that the column, not the investigation, is what the next shift reads |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *the verdict* / *the evidence* / *the alert* — productive boxed solid, receptive dotted, with an arrow from each verdict to the evidence type it demands | Shows that the verdict words are not synonyms but four different evidential claims |
| F02 | 3 | Contrast pair | Transformational | Six judgements twice: left as bare assertion, right with an evidence verb and its source named, the verb ringed in a second colour | Gives a retrieval route — the learner recalls two columns and recovers the fastening |
| F03 | 4 | Exchange A | Representational | The good stand-up slot as five turns with the function named in the margin: verdict / evidence / evidence / not ruled out / next step and owner | Makes the shape of a one-minute verdict statement visible |
| F04 | 4 | Exchange B | Transformational | The same slot gone wrong, with *"I'd rather someone senior called it"* boxed and the six hours of queue time drawn beside it as a bar with two further sign-ins marked on it | The cost of a withheld verdict, made countable |
| F05 | 5 | Genre map | Organisational | One triage note with its seven moves labelled down the margin — alert and source / what fired / enrichment / verdict / evidence / actions taken / next step with owner — and the weak note beside it with *verdict* and *next step* labelled on empty space | The learner sees the missing moves instead of being told the note is poor |
| F06 | 5 | Process chain | Organisational | Fire → enrich → assess → call it → record → hand over, with the one point at which the four verdicts are still all available and the point after which changing the verdict needs a reason | Fixes the order and locates the moment of commitment inside it |
| F07 | 6 | Turn frame | Organisational | The spoken verdict as five slots: *Verdict: ___. The ___ indicates ___. It's consistent with ___. I can't rule out ___. Next step is ___, and that's ___'s.* | The learner sees the sentence before saying it; the weaker learner has something to hold |
| F08 | 7 | Build board | Organisational | The triage note's five required elements as a checklist which is also the marking rubric, with the word count printed against the whole | The rubric is visible before the work, not after |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the assistant's output — a ranked judgement with *72%* — and beside it the queue's verdict field as a drop-down of four words, with no cell the number can be written into | Makes an abstract limitation concrete: the output and the field do not fit each other |
| F10 | 9 | Evidence set | Interpretational | The sign-in record, the account's own description from the asset list, and a one-line query-activity summary, laid out at readable size with a 24-hour strip beneath | Puts three competing variables where a careful reader finds them, without saying which wins |
| F11 | 10 | Role cards | Representational | Two cards: the analyst's goal and limit; the shift lead's goal and the *"and if you are wrong?"* question she will ask once, at a moment of her choosing | Asymmetric information, which is what makes a role-play a task |
| F12 | 11 | Error autopsy | Transformational | *"Looks bad — escalating."* → the three readings the night shift could have taken from it → the repair, in three bands | One sentence, its cost and its fix, in a form recalled under pressure |
| F13 | 11 | Recall grid | Organisational | A 4×3 grid: the four verdicts against *what it claims / what evidence it needs / what you must still say you cannot rule out* — filled from memory before checking | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a queue row with the verdict cell drawn as an empty doorway, and a name written on the far side of it | The one idea of the unit, carried out of it |
| F15 | 1 | The four doors | Interpretational | The same alert drawn once at the top, with four labelled routes leading from it — true positive, false positive, benign true positive, inconclusive — each route carrying the one question that sends an alert down it | After this a learner can see that the four verdicts answer two different questions: was the alert right, and was the activity allowed |
| F16 | 9 | What the evidence can and cannot carry | Interpretational | Three pieces of evidence drawn as three beams of different thickness, each supporting the part of the verdict it can hold, with one part of the verdict resting on nothing | After this a learner can show which part of a claim is unsupported, instead of asserting the whole of it |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Count the verdicts in the projected column and say what each tells the next shift | Numbered callouts on F00 | Each item points at the exact row in the picture; nothing to search for |
| 1.2 | 1 | On F15, write the question that sends an alert down each of the four routes | Four labelled answer boxes inside F15 | The answer belongs inside the figure, not beside it |
| 1.3 | 1 | Discuss: who owned the ticket between 23:40 and 07:05? | Highlight band on the question | Marks the one item that is discussion, not answer |
| 2.1 | 2 | Match each verdict to the claim it makes | Slot frame, two columns | The matching is the point; the frame removes layout noise |
| 2.2 | 2 | Place the fourteen items in the three clusters | Blank copy of F01 | Same picture, emptied — the learner rebuilds the structure they saw |
| 2.3 | 2 | Three notes use *false positive* wrongly. Replace each | Strike-and-repair on the printed notes | The replacement is shown on the text itself, where the error lives |
| 2.4 | 2 | Mark the four items you will never have to write | Dotted-box key from F01 reused on a plain list | Teaches the productive/receptive split as a usable distinction |
| 3.1 | 3 | Fasten six bare assertions to a named piece of evidence | Contrast rule, two columns | Reproduces F02's geometry, so the figure is the scaffold |
| 3.2 | 3 | Which of these sentences claims more than its evidence allows? | Beam-thickness glyph borrowed from F16 | The same visual logic judges the sentence |
| 3.3 | 3 | Gap-fill: evidence verbs inside a six-line note | Slot frame inside a note extract | Keeps the form in its event |
| 4.1 | 4 | Listen: order the five moves of the good slot | Move labels, scrambled | The labels are the answer set; ordering them is the task |
| 4.2 | 4 | Listen: at what second does the verdict arrive in each version? | Two parallel timer strips under the transcripts | A time-to-verdict comparison needs two clocks, not prose |
| 4.3 | 4 | Mark the turn that cost six hours | Highlight band, learner-applied | The learner marks the page; marking is retrieval |
| 4.4 | 4 | Say the plural clusters in the transcript; partner marks any you drop | Cluster marks printed over the words | Pronunciation needs the mark on the word, and a listener to notice the loss |
| 5.1 | 5 | Label the seven moves of the model note | Move labels, two left blank | The blanks are the finding |
| 5.2 | 5 | Which of the four notes could the night shift have acted on? | Comparison grid, four columns | Four texts need a grid, not prose |
| 5.3 | 5 | Mark on F06 the last point at which the verdict is free | Margin flag on the process chain | Navigation inside a procedure |
| 6.1 | 6 | Build the spoken verdict on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six alerts, one verdict each | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round, frame removed, one minute each | Blank box with only the five move names, and a one-minute timer strip | The scaffold withdraws visibly and the clock stays |
| 7.1 | 7 | Pull apart the model triage note | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build one together against the checklist | F08 on the board | The class writes against the visible rubric |
| 7.3 | 7 | Write your own note, 110–150 words | F08 reprinted beside ruled space sized to 150 words | Rubric and work on the same spread; the ruling states the length |
| 8.1 | 8 | What did the assistant produce, and what does the field require? | Two-panel split of F09 | The mismatch is the content |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The assistant gave me ___, not ___.* | The sentence pattern is the learning |
| 8.3 | 8 | Convert the assistant's percentage into one of the four verdicts, and say what extra fact you needed | Four-way routing glyph reused from F15 | The conversion is a routing decision, and the figure already teaches the routes |
| 9.1 | 9 | Find the three variables in the evidence set | F10 with a findings strip beneath | Evidence above, findings below, one spread |
| 9.2 | 9 | On F16, mark the part of the verdict resting on nothing | Learner-drawn beam inside F16 | Forces the claim to be shown rather than asserted |
| 9.3 | 9 | Decide, and justify in four sentences | Four ruled lines, numbered | Four lines means four sentences |
| 9.4 | 9 | Name the one question nobody has asked | Single ruled line under a question glyph | The withheld fact is reachable by one question, and the ruling says so |
| 10.1 | 10 | Run the stand-up slot | F11 role cards, cut-out rules | Physical cards keep the information asymmetric |
| 10.2 | 10 | Re-run after *"and if you are wrong?"* | Timer strip with the question marked on it | The complication must be visible on the clock it costs |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from book 2 | Gutter glyphs, one per skill | Teacher and learner see the coverage at a glance |
| 12.1 | 12 | Rate yourself against the three can-dos; file the triage note | Three-point scale as a row of marks, portfolio flag in the margin | A visible scale, and a mark on what is kept |

### Unit 2 · Four weeks of the same false positive, and Lamia Serhan has stopped being polite

**The incident.** A rule fires every time the finance month-end run signs in
after 22:00. It has fired twenty-three times in four weeks, every one closed as
a false positive, and each closure asked Lamia Serhan to confirm it was her.
Her fourth e-mail is one line long: *"Please stop asking me this."* Nadia will
not switch the rule off, because it caught something real in the spring. Nobody
has written down what the rule is for, so the argument is about temper rather
than about coverage.

**Event(s) taught.** Detection rule rationale and tuning note (inventory §4,
event 25). Triage note in a ticket — the recurring false-positive verdict and
the reason recorded with it (event 2).

**Can-do statements.**
1. Can describe in the present simple what a detection rule watches for and
   under what condition it fires, separating that from the past-simple account
   of any single occasion it fired.
2. Can write a 150-word rationale note that states the rule's purpose, its
   known false-positive sources and one blind spot it leaves.
3. Can reply to an annoyed business colleague in four lines that explain the
   change being made, when it takes effect, and what will still reach her.

**CEFR scales.** Production — *Writing reports and essays* (the short technical
rationale). Mediation — *Explaining data in speech* (a rule's behaviour
explained to the person it keeps flagging). Competence — *Sociolinguistic
appropriateness* (answering a complaint without conceding the control).

**Reading 1.** *A detection rationale note from the rule library* · 290 words ·
a sound example for a different rule: goal, what it watches, known
false-positive sources, blind spots, how it was validated, priority. **The
trap:** its blind-spot section is the shortest and the most valuable, and a
learner skimming for the "answer" skips it.

**Reading 2.** *Four closure comments on the same recurring alert, and Lamia's
four e-mails* · 240 words · the closures get shorter as the e-mails get
sharper, and the last closure says only *"FP as before"*. **The trap:** nothing
in the thread records why the rule exists, so a reader cannot tell whether
switching it off would be safe.

**Conversation A.** Dahlat floor, Yara and Nadia, three minutes, run properly.
Yara describes the rule's behaviour in the present simple, then the twenty-three
occasions in the past simple, then asks what the rule would stop seeing if the
account were excluded. Longest turn 48 words.

**Conversation B.** The same conversation, going wrong. Yara opens *"Your rule
is wrong, it keeps firing on finance"*; Nadia defends the rule as a whole, the
exchange becomes about the spring incident, and the damaging turn is the one in
which a single occasion is used to describe standing behaviour.

**Lexis (14).**
*Set 1 — the rule and what it watches:* a detection rule **P**, a condition
**P**, a service account **P**, a baseline **R**.
*Set 2 — the honest limits:* a blind spot **P**, a false-positive source **P**,
coverage **R**, telemetry **R**, a log source **R**.
*Set 3 — what changes:* a rationale **P**, an exclusion **P**, to narrow **P**,
suppression **R**, to validate **R**.
Eight productive targets, six receptive-only.
*Source:* the detection-engineering set (brief §6, set 10) and the detection
rationale genre in §5, with *a service account* from the identity set (set 5).
Ten of the fourteen are B1 or below on the general-service list; *telemetry*,
*a baseline*, *suppression* and *coverage* are technical, glossed, and all four
are receptive.

**Pattern.** *Present simple with a* when*-clause for standing behaviour, against
past simple for a single occasion* — *the rule **fires** when a service account
signs in outside its declared window*; *on 2 March it **fired** at 22:14 and
Lamia **confirmed** it was her* — taught against the learner's default of
narrating everything in the past, and against the present continuous (*"it is
firing on finance"*), which describes a nuisance rather than a design.
**Why the event needs it:** a rationale note is a description of a machine's
standing logic, and if its tenses collapse into the past the reader cannot tell
what the rule will do tomorrow — which is the only question the note exists to
answer.

**Pragmatics.** Conceding the nuisance without conceding the control. Register
pair: the same decision written to the detection engineer (*"Narrowing the
condition to sign-ins outside the declared window; exclusion not applied"*) and
written to Lamia (*"We have changed the rule so your month-end run no longer
raises an alert. You will not be asked again. One case a month will still be
checked, and that will not involve you."*)

**Pronunciation.** Stress shift from verb to noun on this unit's own words —
*to supˈpress / supˈpression*, *to ˈvalidate / valiˈdation*, *to exˈclude /
exˈclusion*, *to ˈnarrow* — because the nominalised forms carry the technical
meaning in writing and are mis-stressed into unintelligibility when read aloud.

**Mediation.** Lamia's four e-mails are in Arabic; Yara summarises the
substance of all four for Nadia in English in three sentences, without the
temper, and then explains the agreed change to Lamia in Arabic over the
telephone. Direction: L1→L2 written summary, then L2→L1 spoken.

**Working with AI.** A tuning assistant that reads thirty days of closures and
recommends an exclusion in one click. Legitimate use: it finds the repeated
pattern faster than anyone will by reading the queue. **WHAT THIS DOES NOT DO:**
it optimises for the number of alerts, not for what is still seen. Its
recommendation excludes every service account in the finance group, which also
removes the one sign-in pattern the rule was written for in the spring — and the
recommendation text does not say what would stop being detected. The boundary
language taught: *"The assistant counted the alerts; it did not tell me what we
would stop seeing."*

**The Decision Room.** Three options are on the table and the month-end runs
again on Thursday. **Three competing variables:** the coverage the rule gives,
the twenty-three hours of analyst time it has cost, and Lamia's willingness to
answer the next e-mail at all. Decide — exclude the account, narrow the
condition, or change nothing and write the rationale — and justify it in four
sentences (110–150 words). **Withheld (one fact):** the service account is also
used out of hours by a contractor doing data corrections, which appears in no
document on the table and is known only to the application owner nobody has
rung.

**The Rehearsal.** Two roles: analyst and detection engineer. Six minutes.
**Complication (announced in advance, on both cards):** the engineer will agree
to a change only if the analyst can say what the rule would no longer see.

**Performance task.** Write the rationale note (110–150 words) and the four-line
reply to Lamia. Marked on: (1) the rule's behaviour is in the present simple
with a *when*-clause; (2) one named false-positive source; (3) one named blind
spot; (4) the reply says what changes, when, and what will still happen;
(5) the reply concedes the nuisance without withdrawing the control.

**Recycling.** From unit 1: *a false positive*, *a verdict*, *a data source*,
*to rule out*. From book 1: *to close*, *to reopen*, *the status*, *to chase*.
From book 2: the tuning request that read like a complaint, and the closure
comment that said only "fixed". This unit's eight productive items return in
units 3, 5, 8 and the integrated unit 10.
**Depends on.** Unit 1; book 2, the units on duplicate alerts and on ticket
closure.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | Two desks in one frame: Lamia at 22:10 on the month-end run with the lane-revenue screens behind her, and the Dahlat queue showing the twenty-third identical row | After this a learner can see that both people are doing their jobs correctly, which is what makes the problem a language problem |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *what it watches* / *what it misses* / *what you change* — productive solid, receptive dotted, with an arrow showing that no change may be proposed without naming something in cluster two | Shows the vocabulary encodes an obligation: a change costs coverage, and the words make the cost sayable |
| F02 | 3 | Contrast pair | Transformational | Six statements twice: left as past-simple narrative of one night, right as present-simple standing behaviour with a *when*-clause, the tense ringed in a second colour | Gives a retrieval route for a tense choice that looks optional and is not |
| F03 | 4 | Exchange A | Representational | The good conversation as four turns labelled in the margin: behaviour / occasions / cost / what we would lose | Makes the shape of a three-minute tuning conversation visible |
| F04 | 4 | Exchange B | Transformational | The same conversation gone wrong, with *"your rule is wrong"* boxed and the spring incident drawn as the siding the argument is shunted into | The cost of generalising from one night, made visible as a detour |
| F05 | 5 | Genre map | Organisational | The rationale note with its six moves labelled down the margin — goal / what it watches / false-positive sources / blind spots / validation / priority — beside the four closure comments with four empty labels | The learner sees which moves the queue's own comments have never contained |
| F06 | 5 | Process chain | Organisational | Propose → state the loss → agree → change → validate → record, with the one point at which the change becomes invisible to the next analyst if nothing is written | Fixes the order and marks where the record is the only surviving evidence |
| F07 | 6 | Turn frame | Organisational | The spoken proposal as four slots: *The rule fires when ___. In four weeks it has fired ___. If we ___, we would no longer see ___.* | The learner sees the sentence before saying it |
| F08 | 7 | Build board | Organisational | The rationale note's five required elements as a checklist which is also the marking rubric, with the reply's four lines as a second short panel | Two deliverables, one rubric, both visible before the writing |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the assistant's recommendation with its alert-count saving, and beside it the set of sign-in patterns the exclusion would also remove, drawn as shapes falling outside a narrowed box | Makes a volume-versus-coverage trade-off visible rather than asserted |
| F10 | 9 | Evidence set | Interpretational | The rule's definition in plain words, a four-week strip of its firings, Lamia's shortest e-mail and the spring ticket, laid out at readable size | Puts the three competing variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Two cards: the analyst's goal and limit; the engineer's goal and her condition — she will not agree without hearing what would be lost | Asymmetric information, which is what makes a role-play a task |
| F12 | 11 | Error autopsy | Transformational | *"FP as before."* → what the next analyst cannot tell from it → the repair, in three bands | One sentence, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 3×4 grid: *exclude / narrow / change nothing* against *what it costs in coverage / what it saves in time / what you must write / who must agree* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a net with one mesh square cut open and a labelled arrow passing cleanly through the gap | The one idea of the unit, carried out of it |
| F15 | 2 | The window the rule watches | Interpretational | A 24-hour band with the account's declared working window shaded, the twenty-three firings plotted as marks, and the spring incident plotted as a single mark outside the shading | After this a learner can see why the same rule produced both the nuisance and the catch |
| F16 | 9 | Three changes, three losses | Interpretational | The same rule drawn three times under the three proposed changes, with what each version would no longer see shown as a shaded absence | After this a learner can argue a tuning decision by what it gives up, not by how much quieter it is |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Say what each of the two people in the scene is being measured on | Numbered callouts on F00 | Each callout points at the evidence in the picture, not at a caption |
| 1.2 | 1 | On F15, mark the one firing that was not the month-end run | Learner mark inside F15 | The exception is the whole argument, and it belongs inside the figure |
| 1.3 | 1 | Discuss: was any of the twenty-three closures wrong? | Highlight band on the question | Marks the one item that is discussion, not answer |
| 2.1 | 2 | Match each item to the question it answers about a rule | Slot frame, two columns | The matching is the point; the frame removes layout noise |
| 2.2 | 2 | Place the fourteen items in the three clusters | Blank copy of F01 | Same picture, emptied — the learner rebuilds the structure they saw |
| 2.3 | 2 | Write the two sentences a change proposal cannot omit | Two ruled lines under the cluster-two heading | The ruling is positioned where the obligation lives |
| 2.4 | 2 | Which five items will you only ever read? | Dotted-box key from F01 reused on a plain list | Teaches the productive/receptive split as a usable distinction |
| 3.1 | 3 | Rewrite six past-simple sentences as standing behaviour | Contrast rule, two columns | Reproduces F02's geometry, so the figure is the scaffold |
| 3.2 | 3 | Correct four sentences that describe a design in the past | Strike-and-repair | The edit is shown, not described |
| 3.3 | 3 | Gap-fill: tense choice inside a rationale paragraph | Slot frame inside the paragraph | Keeps the form in its genre |
| 4.1 | 4 | Listen: label the four moves of the good conversation | Move labels, scrambled | The labels are the answer set; ordering them is the task |
| 4.2 | 4 | Listen: which turn moved the talk to the spring incident? | Highlight band, learner-applied | The learner marks the page; marking is retrieval |
| 4.3 | 4 | Say the four noun/verb pairs; partner writes the one they heard | Stress marks over both forms in a two-column strip | A stress contrast needs both forms printed to be heard as a choice |
| 5.1 | 5 | Label the six moves of the rationale note | Move labels, two left blank | The blanks are the finding |
| 5.2 | 5 | Which closure comment would let you decide anything? | Comparison grid, four columns | Four short texts need a grid, not prose |
| 5.3 | 5 | Mark on F06 the point after which the change is invisible | Margin flag on the process chain | Navigation inside a procedure |
| 6.1 | 6 | Build the proposal on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six rules, six losses | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round, frame removed | Blank box with only the four move names | The scaffold withdraws visibly |
| 7.1 | 7 | Pull apart the model rationale note | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build the blind-spot sentence together | F08 on the board, cluster two lit | The class writes the hardest move first, in public |
| 7.3 | 7 | Write your own note, 110–150 words | F08 beside ruled space sized to 150 words | Rubric and work on the same spread |
| 7.4 | 7 | Write the four-line reply to Lamia | Four ruled lines with the register pair printed above | The register contrast is the model, and four lines state the length |
| 8.1 | 8 | What did the assistant count, and what did it not? | Two-panel split of F09 | The comparison is the content |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The assistant counted ___; it did not tell me ___.* | The sentence pattern is the learning |
| 9.1 | 9 | Find the three variables in the evidence set | F10 with a findings strip beneath | Evidence above, findings below, one spread |
| 9.2 | 9 | On F16, shade what each option would stop seeing | Learner shading inside F16 | The loss must be drawn before it can be argued |
| 9.3 | 9 | Decide, and justify in four sentences | Four ruled lines, numbered | Four lines means four sentences |
| 9.4 | 9 | Name the person nobody has rung | Single ruled line under a telephone glyph | The withheld fact is one call away, and the glyph says so |
| 10.1 | 10 | Run the tuning conversation | F11 role cards, cut-out rules | Physical cards keep the information asymmetric |
| 10.2 | 10 | Re-run under the engineer's condition | Timer strip with the condition printed on it | The complication is a condition, so it belongs on the clock face |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 1 | Gutter glyphs, one per skill | Coverage visible at a glance |
| 12.1 | 12 | Rate yourself; file the rationale note | Three-point scale as a row of marks, portfolio flag | A visible scale, and a mark on what is kept |

### Unit 3 · 02:14, and the first sentence of the call was background

**The incident.** At 02:14 Yara pages Fadi Haddad, who is asleep and on call.
She begins with how the alert came in, which rule fired, and what she has
already checked. Ninety seconds later Fadi says, *"Yara. What do you want me to
do?"* By the time he understands that a card-processing host is talking to
something it has never talked to before, and that she needs it taken off the
network before the 03:00 settlement run, it is 02:21 and the run is seven
minutes closer.

**Event(s) taught.** Escalation call to tier 2 or 3 and the person on call
(inventory §4, event 3).

**Can-do statements.**
1. Can open an out-of-hours escalation with the ask, the severity and the
   deadline in the first two sentences, before any background.
2. Can state what is needed using *I need you to…* with a named action and a
   time by which it must happen.
3. Can hold the ask through one interruption and one request for background
   without losing it or restating it from the beginning.

**CEFR scales.** Interaction — *Telephone and online conversation*. Mediation —
*Relaying specific information in speech* (an English instruction passed to an
Arabic-speaking site supervisor who must act on it). Strategy — *Taking the
floor (turntaking)*.

**Reading 1.** *The out-of-hours paging standard, one page* · 230 words · what
must be in a page: severity, what you need, by when, and your callback number;
with a worked example and a note that background is given only when asked for.
**The trap:** the standard's example is four lines long, and a learner reads it
as a script rather than as an order of priority.

**Reading 2.** *Two paging messages for the same event* · 180 words · one
opening with the ask, one opening with the rule name and the investigation so
far. **The trap:** the second is better written as English prose, and worse as
a page.

**Conversation A.** Telephone, 02:14, Yara to Fadi, two minutes, run properly.
Severity, ask, deadline, then one line of background only because Fadi asks for
it; the call closes with Fadi restating what he will do and by when. Longest
turn 49 words.

**Conversation B.** The same call, four minutes, going wrong. Yara's opening
turn is the rule name and three checks she has already done; Fadi interrupts
twice; the damaging turn is the one in which, asked directly what she wants,
she answers *"I just wanted to let you know."*

**Lexis (14).**
*Set 1 — the ask, first:* to escalate **P**, to page **P**, the ask **P**, by
when **P**, a paging group **R**.
*Set 2 — how bad and how wide:* a severity call **P**, blast radius **P**, a P1 **R**,
an SLA **R**, scope **R**.
*Set 3 — what you need done:* to isolate **P**, to stand up a bridge **P**, to
authorise **R**, delegated authority **R**.
Eight productive targets, six receptive-only.
*Source:* severity-and-timing (brief §6, set 4) and operational idiom (set 17),
with the escalation frame from §5. The acronym *P1* and the abbreviation *SLA*
are taught with their spoken forms, as the series rule requires, and both are
receptive.

**Pattern.** need *and* want *+ object + infinitive, with* by *+ a time* —
*I need you to take the host off the network by ten to three*; *I need someone
with delegated authority to authorise it before the settlement run* — taught
against the background-first narrative (*"so what happened was…"*) and against
the bare offer of information (*"I just wanted to let you know"*), which
transfers nothing. **Why the event needs it:** an out-of-hours call exists to
move one person to one action before one deadline, and a structure that does not
contain an actor, an action and a time is not an escalation but a report; the
research brief records the missing ask and the unstated severity as the two
standard failures of this event.

**Pragmatics.** Insisting at two in the morning without rudeness. Register pair:
the same request made to the engineer on call (*"I need you to isolate it — can
you be on in five?"*) and written into the incident channel for the morning
(*"02:14 — on-call engineer paged; isolation of the card host requested before
the 03:00 settlement run."*)

**Pronunciation.** The house acronyms as they are actually said — *SOC* letter
by letter, *SIEM* as one syllable, *EDR*, *P1*, *SLA* — because the research
brief records that mis-saying them marks a speaker as an outsider inside thirty
seconds, and a night call has no thirty seconds to spare.

**Mediation.** Fadi cannot reach the Mina Bassam site remotely, so Yara relays
his English instruction in Arabic to the duty supervisor there, who must pull
one cable and confirm which one he pulled; she then writes the English line
recording what was asked, who did it and when. Direction: L2→L1 spoken, then
L1→L2 written.

**Working with AI.** An assistant that drafts the paging message from the
ticket in one line of instruction. Legitimate use: at two in the morning it
produces a complete, correctly ordered page in four seconds. **WHAT THIS DOES
NOT DO:** it can only use what was typed into the ticket, and the two facts
that make this a P1 — what the site supervisor said on the telephone, and the
settlement run at 03:00 — are in Yara's head and in a telephone call. The
generated page is well formed and understates the severity by two levels. The
boundary language taught: *"The draft used what was typed, not what I had been
told."*

**The Decision Room.** It is 02:14; the host is one of four that handle card
settlement; and the on-call engineer has an explicit instruction not to be
woken for anything below P2. **Three competing variables:** the strength of the
evidence at this hour, the cost of isolating a settlement host before the run,
and Yara's own delegated authority, which covers isolation only during the day
shift. Decide — page the engineer, act within her own authority, or hold until
06:00 — and justify it in four sentences (110–150 words).
**Withheld (one fact):** the settlement run can be deferred by ninety minutes
on the duty manager's word, and no document on the table says so.

**The Rehearsal.** Three roles: analyst, on-call engineer, site duty supervisor
who speaks to the analyst in Arabic. Seven minutes. **Complication (announced in
advance, on all three cards):** the engineer will ask for background twice
before agreeing to anything, and the ask must survive both.

**Performance task.** Make the page and write the record line. Marked on:
(1) severity and ask in the first two sentences; (2) a named action with an
actor; (3) a deadline with a time; (4) the ask is restated intact after an
interruption; (5) the written record names who was asked, what for and at what
time.

**Recycling.** From unit 1: *a verdict*, *to indicate*, *to fire*. From unit 2:
*a service account*, *a blind spot*. From book 1: *a time stamp*, *local time*,
*within 24 hours*, *to notify*, *to confirm*, *to read back*. This unit's eight
productive items return in units 4, 6, 9 and the integrated unit 10.
**Depends on.** Units 1 and 2; book 1, the units on spelling over a bad line
and on obligation and deadlines.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | Split frame at 02:14: Yara alone on the Dahlat floor with one lit screen, and Fadi sitting on the edge of a bed with a telephone, the settlement clock drawn between them | After this a learner can see that two people have different amounts of context and the same seven minutes |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *the ask* / *how bad* / *what you need done* — productive solid, receptive dotted, with the spoken form printed beside each acronym | Shows the vocabulary as the three slots of a page, and fixes how the acronyms are said |
| F02 | 3 | Contrast pair | Transformational | Six escalations twice: left opening with background, right opening with *I need you to…* and a time, the actor and the deadline ringed in a second colour | Gives a retrieval route to the ask-first order under pressure |
| F03 | 4 | Exchange A | Representational | The good call as five turns labelled in the margin: severity / ask / deadline / background on request / read-back | Makes the shape of a two-minute night call visible |
| F04 | 4 | Exchange B | Transformational | The same call gone wrong, with *"I just wanted to let you know"* boxed and the seven minutes lost drawn as a shrinking bar against the 03:00 run | The cost of a missing ask, made countable against a deadline |
| F05 | 5 | Genre map | Organisational | The paging message with its four moves labelled down the margin — severity / ask / by when / callback — beside the badly ordered page with the same labels in the wrong order | The learner sees that both pages contain the same facts in a different order |
| F06 | 5 | Process chain | Organisational | Observe → assess → page → agree → act → record, with the one point at which the analyst's own authority ends and somebody else's begins | Fixes the order and locates the authority boundary inside it |
| F07 | 6 | Turn frame | Organisational | The page as four slots: *This is ___, severity ___. I need you to ___ by ___. Call me back on ___.* | The learner sees the sentence before saying it at two in the morning |
| F08 | 7 | Build board | Organisational | The page and the record line as five required elements, which is also the marking rubric | The rubric is visible before the work, not after |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the generated page with its severity, and beside it the two facts that would have changed it, drawn as a telephone handset and a clock standing outside the ticket's border | Makes an abstract limitation concrete: the border of the record is the border of the tool |
| F10 | 9 | Evidence set | Interpretational | The alert, the asset list entry showing four settlement hosts, the on-call instruction and the delegated-authority table, at readable size with a clock strip beneath | Puts three competing variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Three cards: the analyst's goal and limit; the engineer's two requests for background; the site supervisor's goal and the cable he is not sure about | Asymmetric information across three parties, and one of them in another language |
| F12 | 11 | Error autopsy | Transformational | *"I just wanted to let you know."* → what the engineer did next → the repair, in three bands | One sentence, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 4×3 grid: *severity / ask / deadline / callback* against *how you say it / where it goes in the call / what happens if you leave it out* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a telephone receiver with the first spoken sentence printed on the cord, and the background facts coiled below it, unreached | The one idea of the unit, carried out of it |
| F15 | 1 | What each of them can see at 02:14 | Interpretational | Two overlapping panels of the same incident, one drawn with everything Yara knows and one with the three facts Fadi has, with the gap between them shaded | After this a learner can see that the first sentence of a call has to close a gap, not fill a silence |
| F16 | 9 | Four hosts, one run | Interpretational | The four settlement hosts drawn as four channels into a single 03:00 gate, with the affected host marked and the gate's deferral lever drawn greyed out | After this a learner can argue the cost of isolation against the cost of waiting, using the picture as the evidence |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | List what each person in the scene knows | Numbered callouts on F00, two colours | Two knowledge states need two colours, or the comparison is lost |
| 1.2 | 1 | On F15, write the three facts Fadi has | Three answer boxes inside the shaded gap of F15 | The answer belongs inside the gap it describes |
| 1.3 | 1 | Discuss: was Yara right to ring at all? | Highlight band on the question | Marks the one item that is discussion, not answer |
| 2.1 | 2 | Match each item to the slot of the page it fills | Slot frame, two columns | The matching is the point; the frame removes layout noise |
| 2.2 | 2 | Place the fourteen items in the three clusters | Blank copy of F01 | Same picture, emptied — the learner rebuilds the structure they saw |
| 2.3 | 2 | Say the five acronyms; partner marks the ones they could not place | Acronym strip with the spoken form printed beneath each | An acronym is two items — a spelling and a sound — and both must be on the page |
| 2.4 | 2 | Which five items will you only ever read? | Dotted-box key from F01 on a plain list | Teaches the productive/receptive split as a usable distinction |
| 3.1 | 3 | Turn six background-first openings into asks | Contrast rule, two columns | Reproduces F02's geometry, so the figure is the scaffold |
| 3.2 | 3 | Add an actor and a deadline to four incomplete asks | Slot frame with two named gaps per line | The two gaps are the two things a learner omits |
| 3.3 | 3 | Correct four asks that have no time in them | Strike-and-repair | The edit is shown, not described |
| 4.1 | 4 | Listen: order the five moves of the good call | Move labels, scrambled | The labels are the answer set; ordering them is the task |
| 4.2 | 4 | Listen: mark the second at which Fadi understands the ask | Single timer strip with one learner-drawn mark | One mark on one clock is the measurement |
| 4.3 | 4 | Listen: count the interruptions and what each was for | Two-column tally beside the transcript | Attributing a purpose to an interruption is the listening point |
| 4.4 | 4 | Shadow the acronym-dense turns | Stress marks over the printed acronyms | Pronunciation needs the mark on the word |
| 5.1 | 5 | Label the four moves of the good page | Move labels, one left blank | The blank is the finding |
| 5.2 | 5 | Reorder the badly ordered page without changing a word | Cut-line rules between the sentences | Reordering is physical; the rules invite the scissors |
| 5.3 | 5 | Mark on F06 where your own authority ends | Margin flag on the process chain | Navigation inside a procedure, and a boundary worth finding twice |
| 6.1 | 6 | Build the page on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six events, six deadlines | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: page a partner in thirty seconds | Blank box with only the four move names, thirty-second timer strip | The scaffold withdraws and the clock arrives |
| 7.1 | 7 | Pull apart the model page | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build the record line together | F08 on the board | The class writes against the visible rubric |
| 7.3 | 7 | Write your page and your record line, 110–150 words together | F08 beside ruled space sized to 150 words | Rubric and work on the same spread |
| 8.1 | 8 | What was in the ticket, and what was in the call? | Two-panel split of F09 | The border between them is the content |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The draft used ___, not ___.* | The sentence pattern is the learning |
| 9.1 | 9 | Find the three variables in the evidence set | F10 with a findings strip beneath | Evidence above, findings below, one spread |
| 9.2 | 9 | On F16, mark what isolating the host stops | Learner mark inside F16 | The consequence is drawn before it is argued |
| 9.3 | 9 | Decide, and justify in four sentences | Four ruled lines, numbered | Four lines means four sentences |
| 9.4 | 9 | What would you have asked the duty manager? | Single ruled line under a question glyph | The withheld fact is one question away |
| 10.1 | 10 | Run the three-party escalation | F11 role cards, cut-out rules | Physical cards keep the information asymmetric |
| 10.2 | 10 | Re-run after both requests for background | Timer strip with the two interruptions marked | The complication is visible on the clock it costs |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 1 | Gutter glyphs, one per skill | Coverage visible at a glance |
| 12.1 | 12 | Rate yourself; file the page and record line | Three-point scale as a row of marks, portfolio flag | A visible scale, and a mark on what is kept |

### Unit 4 · A note in every folder on the Tilal share, and twelve voices on the bridge

**The incident.** At 05:50 Ziad Ammar rings the Dahlat floor from the Tilal
maintenance depot: every folder on the engineering file share now contains a
short text file with the same name, and nobody can open the drawings. Hind
declares an incident and stands up a bridge. Twelve people join inside eleven
minutes. In the first thirty minutes the bridge establishes four facts and
repeats them nine times, because nobody is writing them down and two of the
four were never actually confirmed — somebody said *"I think the backups are
fine"* at minute six, and by minute twenty it is being quoted as the reason not
to take the share offline.

**Event(s) taught.** Incident bridge and war room (inventory §4, event 6).
Containment decision meeting (event 8).

**Can-do statements.**
1. Can give a thirty-second bridge update that separates what is confirmed from
   what is assumed, using *as of* with a time.
2. Can distinguish, in speech and in the scribe's log, work in progress from a
   state that already holds.
3. Can hand the floor to a named person on a degraded line so that exactly one
   person speaks next.

**CEFR scales.** Interaction — *Conversation and discussion in formal
settings* (the multi-party bridge). Mediation — *Managing interaction* (the
scribe's and the hand-off role). Competence — *Phonological control: prosodic
features*.

**Reading 1.** *The scribe's log for the first thirty minutes* · 340 words ·
twenty-two numbered lines with times, four of them marked *confirmed* and three
marked *assumed*; two lines record the same fact twice under different
speakers. **The trap:** the line that caused the delay is marked neither, and
reads as a fact because it is written in the same voice as the facts.

**Reading 2.** *The bridge discipline card from the shift folder* · 200 words ·
the roles — commander, scribe, communications — the hand-off convention, and the
rule that every statement carries *confirmed*, *assumed* or *unverified*. **The
trap:** it says the commander does not investigate, and in the log above the
commander spends eleven minutes investigating.

**Conversation A.** Bridge audio, 06:20, four speakers of the twelve, three
minutes, run properly. Each update is state first, then work in progress, then
what is still unverified, then a named hand-off. Longest turn 50 words.

**Conversation B.** The same four minutes of the same bridge, going wrong: two
speakers overlap, the depot supervisor is asked a question in English he
answers in Arabic, and the damaging turn is *"I think the backups are fine"* —
offered as an impression and received as a clearance.

**Lexis (14).**
*Set 1 — the room and who runs it:* an incident commander **P**, a scribe **P**,
to declare **P**, to take the roll **R**, to hand over command **R**.
*Set 2 — fact against assumption:* confirmed **P**, unverified **P**, as of
**P**, an assumption **R**.
*Set 3 — the first containment:* to take offline **P**, a file share **P**,
read-only **R**, an immutable backup **R**, double extortion **R**.
Eight productive targets, six receptive-only.
*Source:* the incident-lifecycle set (brief §6, set 2), the controls set for
*an immutable backup* (set 11) and the reported-malware-behaviour set for
*double extortion* (set 8) — the last taught strictly as a term a defender uses
in a report, as the scope rule requires. Nine of the fourteen are B1 or below
on the general-service list.

**Pattern.** *Present continuous for work in progress against present simple
for a state that already holds* — *we **are copying** the drawings to a clean
share; the share **is** read-only as of 06:40; the depot **is** working on
paper* — taught against the learner's default of narrating a live incident
entirely in the past simple (*"we took it offline, we copied the files"*), which
tells a bridge what happened and not what is true now. **Why the event needs
it:** on a bridge, twelve people are deciding on the basis of the present
state, and a sentence that cannot distinguish *we are isolating* from *it is
isolated* makes the difference between a decision and a guess.

**Pragmatics.** Separating fact from impression in front of senior people.
Register pair: the same observation offered on the bridge (*"Unverified, as of
06:12: the depot thinks last night's backup ran"*) and written in the scribe's
log (*"06:12 — depot reports backup completed overnight. UNVERIFIED. Owner:
Z. Ammar to produce the job log."*)

**Pronunciation.** Turn-final fall and the named hand-off — *"…that's all I
have. Over to you, Fadi."* — taught on this unit's own hand-offs, because a
degraded bridge strips the cues that mark a turn as finished, and the two
results are collision and silence, both of which cost a minute.

**Mediation.** Ziad describes in Arabic what he can see on the depot screens
and in the server cupboard; Yara relays it onto the English bridge marked as
confirmed or unverified, and relays the commander's containment decision back
to him in Arabic with the one thing he must not do. Direction: both ways,
spoken, under time pressure.

**Working with AI.** A bridge assistant that transcribes the call and produces
a running summary of agreed facts. Legitimate use: it gives the scribe a
time-stamped transcript nobody has to type. **WHAT THIS DOES NOT DO:** it
cannot hear a hedge. *"I think the backups are fine"* arrives in the summary as
*Backups are fine*, under the heading *Agreed facts*, because the summariser
drops the modal and the speaker attribution when two voices overlap. The
boundary language taught: *"The transcript recorded what was said, not how sure
anyone was."*

**The Decision Room.** The share is one of two in the depot and holds the
maintenance drawings for both crossings; the depot has twenty-two engineers due
on shift at 07:00; and the backup status is unverified. **Three competing
variables:** the risk of further encryption, the cost of stopping depot work for
a day, and the evidence that would be lost by restoring immediately. Decide —
take the share offline, make it read-only, or leave it and monitor — and justify
it in four sentences (110–150 words). **Withheld (one fact):** the share is
replicated nightly to a second copy at Khor Sumra, which appears in no document
on the table and is known to one person who is not on the bridge.

**The Rehearsal.** Four roles: incident commander, analyst, scribe, depot
supervisor who speaks Arabic. Eight minutes of bridge. **Complication (announced
in advance, on all four cards):** at minute four the commander must leave the
bridge for ninety seconds, and command must be handed over and handed back.

**Performance task.** Give two bridge updates and keep the scribe's log for ten
lines (110–150 words). Marked on: (1) every statement marked confirmed, assumed
or unverified; (2) *as of* plus a time on every state; (3) present continuous
and present simple used for the right things; (4) each hand-off names one
person; (5) the log would let somebody joining at minute thirty act without
asking a question.

**Recycling.** From unit 1: *a verdict*, *consistent with*, *an artefact*. From
unit 3: *to escalate*, *a severity call*, *blast radius*, *to stand up a bridge*. From
book 1: *to hand over*, *an open item*, *the status*, *no change*. This unit's
eight productive items return in units 5, 7, 10 and the integrated unit 10.
**Depends on.** Units 1 and 3.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | The Dahlat floor at 06:20: Hind standing with a headset, the bridge participant list at twelve names, Yara with a telephone in one hand and the depot on the other, and the depot drawn small in a corner panel with a dark screen | After this a learner can see that the room contains twelve voices and one record |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *who runs it* / *how sure* / *what we do first* — productive solid, receptive dotted, with the three certainty markers drawn as three stamps | Shows the certainty markers as a closed set of three, which is what makes them usable at speed |
| F02 | 3 | Contrast pair | Transformational | Six bridge lines twice: left in the past simple, right split into present continuous and present simple, the auxiliary ringed in a second colour | Gives a retrieval route for the distinction between doing and done |
| F03 | 4 | Exchange A | Representational | The good bridge round as six turns with the move named in the margin: state / in progress / unverified / hand-off, twice | Makes the shape of a disciplined bridge round visible |
| F04 | 4 | Exchange B | Transformational | The same minutes gone wrong, with *"I think the backups are fine"* boxed and the fourteen minutes it bought drawn as a bar, with the two overlapping turns drawn as crossed waveforms | The cost of one swallowed hedge, made countable |
| F05 | 5 | Genre map | Organisational | The scribe's log with its five columns labelled — time / who / statement / certainty / owner — and three rows shown with the certainty column empty | The learner sees that the log's value is the column everyone leaves blank |
| F06 | 5 | Process chain | Organisational | Declare → stand up → roll call → first containment decision → record → hand over, with the point at which the decision becomes irreversible for evidence | Fixes the order and marks the step that cannot be undone |
| F07 | 6 | Turn frame | Organisational | The bridge update as four slots: *As of ___, ___ is ___. We are currently ___. Still unverified: ___. Over to you, ___.* | The learner sees the sentence before saying it on a bad line |
| F08 | 7 | Build board | Organisational | The scribe's log as five required elements per line, which is also the marking rubric, with a worked line above it | The rubric is visible before the work, in the form the work takes |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the waveform of two overlapping voices with the hedge visible in one of them, and the assistant's summary line under the heading *Agreed facts* with the hedge gone | Makes the loss concrete: the words survive, the certainty does not |
| F10 | 9 | Evidence set | Interpretational | The depot's screenshot described in words, the shift rota showing twenty-two engineers, the backup schedule with last night's job state blank, and a timeline strip of the first thirty minutes | Puts three competing variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Four cards: commander's goal and the ninety-second absence; analyst's limit; scribe's single rule; depot supervisor's goal and the cupboard he has not mentioned | Asymmetric information across four parties, one of them in another language |
| F12 | 11 | Error autopsy | Transformational | *"I think the backups are fine."* → the decision it postponed → the repair, in three bands | One sentence, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 3×4 grid: *confirmed / assumed / unverified* against *what it licenses / who can upgrade it / how you say it / how it is logged* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: three rubber stamps above a single line of text, with only one of them inked | The one idea of the unit, carried out of it |
| F15 | 4 | Twelve voices, one record | Interpretational | The bridge drawn as twelve inward arrows meeting a single narrow log column, with nine of the arrows carrying the same fact and the column showing it once | After this a learner can see why repetition on a bridge is a record failure and not a listening failure |
| F16 | 9 | Three containments, three costs | Interpretational | The share drawn three times — offline, read-only, untouched — each with what stops, what continues and what evidence is lost drawn beneath it | After this a learner can argue a containment option by its three consequences rather than by its safety |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the three roles visible in the scene and the one that is missing | Numbered callouts on F00, one callout on empty space | A callout on nothing is how a missing role is taught |
| 1.2 | 1 | On F15, mark the nine arrows carrying the same fact | Learner marks inside F15 | The repetition must be counted inside the figure to be felt |
| 1.3 | 1 | Discuss: who should have written the first line? | Highlight band on the question | Marks the one item that is discussion, not answer |
| 2.1 | 2 | Match each item to the role or stamp it belongs to | Slot frame, two columns | The matching is the point; the frame removes layout noise |
| 2.2 | 2 | Place the fourteen items in the three clusters | Blank copy of F01 | Same picture, emptied — the learner rebuilds the structure they saw |
| 2.3 | 2 | Stamp twelve statements from the log with one of the three markers | Three-stamp key reused on the log extract | The closed set is applied to real text, which is the only test of it |
| 2.4 | 2 | Which six items will you only ever read? | Dotted-box key from F01 on a plain list | Teaches the productive/receptive split as a usable distinction |
| 3.1 | 3 | Split six past-simple lines into state and work in progress | Contrast rule, two columns | Reproduces F02's geometry, so the figure is the scaffold |
| 3.2 | 3 | Correct four lines that report a state as an action | Strike-and-repair | The edit is shown, not described |
| 3.3 | 3 | Add *as of* and a time to six states | Slot frame with a clock gap | The gap is clock-shaped, so the missing element is unmistakable |
| 4.1 | 4 | Listen: label the moves of one good bridge round | Move labels, scrambled | The labels are the answer set; ordering them is the task |
| 4.2 | 4 | Listen: mark where the two speakers overlap | Twin waveform strip, learner-marked | Overlap is an acoustic event and needs an acoustic picture |
| 4.3 | 4 | Listen: which statements were never upgraded from assumed? | Three-column tally beside the transcript | Three certainty states need three columns |
| 4.4 | 4 | Practise six hand-offs with a named next speaker | Falling-tone arc printed over each hand-off | The prosody is the content, so it is printed as a shape |
| 5.1 | 5 | Fill the certainty column for three log rows | Move labels on the log's fifth column | The genre's missing column is the exercise |
| 5.2 | 5 | Which log line caused the fourteen minutes? | Comparison grid, three columns | Competing candidate lines need a grid |
| 5.3 | 5 | Mark on F06 the irreversible step | Margin flag on the process chain | Navigation inside a procedure |
| 6.1 | 6 | Build the bridge update on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six states, six times | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: thirty-second update, frame removed | Blank box with four move names, thirty-second timer strip | The scaffold withdraws and the clock arrives |
| 7.1 | 7 | Pull apart two model log lines | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build four log lines together from the audio | F08 on the board | The class writes against the visible rubric |
| 7.3 | 7 | Keep the log alone for ten lines, 110–150 words | F08 as a ruled five-column grid sized to ten rows | The rubric and the answer space are the same object |
| 8.1 | 8 | What did the summariser drop? | Two-panel split of F09 | The comparison is the content |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The transcript recorded ___, not ___.* | The sentence pattern is the learning |
| 9.1 | 9 | Find the three variables in the evidence set | F10 with a findings strip beneath | Evidence above, findings below, one spread |
| 9.2 | 9 | On F16, write what each option loses | Three answer boxes inside F16 | The loss belongs under the option it belongs to |
| 9.3 | 9 | Decide, and justify in four sentences | Four ruled lines, numbered | Four lines means four sentences |
| 9.4 | 9 | Who on the bridge has not been asked anything? | Participant strip with ruled space beside each name | The withheld fact sits beside a name, so the list is the prompt |
| 10.1 | 10 | Run the eight-minute bridge | F11 role cards, cut-out rules | Physical cards keep the information asymmetric |
| 10.2 | 10 | Hand over and hand back command | Timer strip with the ninety-second absence shaded | The complication is a gap in time, so it is drawn as one |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 2 | Gutter glyphs, one per skill | Coverage visible at a glance |
| 12.1 | 12 | Rate yourself; file the scribe's log | Three-point scale as a row of marks, portfolio flag | A visible scale, and a mark on what is kept |

### Unit 5 · The 09:00 report on an incident that has done nothing since 06:40

**The incident.** The Tilal share has been read-only since 06:40 and the
drawings are being copied to a clean location. At 08:00 Yara sends a situation
report. At 09:00 nothing has changed, so she sends the 08:00 text again with a
new time on it. At 09:10 Mrs Serhan forwards it to two directors with the words
*"Is this the same report?"*, Ziad rings to ask whether the depot can start
work, and Rima needs something she can put in two sentences for four hundred
staff. The hour in which nothing happened has produced three interruptions,
because the report said nothing had changed and did not say why, or when that
would stop being true.

**Event(s) taught.** Hourly situation report (inventory §4, event 7).

**Can-do statements.**
1. Can write a 150-word situation report for a reporting period in which
   nothing changed, stating what remains true, what is awaited and from whom.
2. Can give the reason for the absence of change, distinguishing *waiting for
   somebody* from *waiting for something to finish*.
3. Can state the time of the next update and the condition under which the
   incident would be stood down.

**CEFR scales.** Production — *Reports and essays* (the short cyclical report).
Mediation — *Relaying specific information in writing* (one report rewritten for
three audiences). Competence — *Propositional precision*.

**Reading 1.** *Three consecutive situation reports from an earlier incident* ·
330 words · the first full, the second properly reporting a quiet hour, the
third a copy of the second with a new time. **The trap:** the second and third
are almost identical in wording and completely different in value, and the
difference is a single clause saying what was awaited and from whom.

**Reading 2.** *The reporting standard, one page from the shift folder* · 190
words · period, state, change, actions in hand, what is awaited, next update,
distribution. **The trap:** it requires a named owner against each awaited item,
and the standard's own example has one item with no name against it.

**Conversation A.** Dahlat floor, Yara and Hind, two and a half minutes, run
properly. Hind asks what has changed; Yara says nothing has, and then gives the
three reasons it has not, each with a name and an expected time. Longest turn
47 words.

**Conversation B.** The same conversation, going wrong. Yara's opening turn is
*"Nothing new, I'll just resend the eight o'clock one"*; Hind asks three
questions in a row that the report cannot answer, and the damaging turn is the
one in which a quiet hour is reported as an uneventful one.

**Lexis (14).**
*Set 1 — stating that nothing changed:* to remain **P**, no further **P**,
unchanged **P**, ongoing **R**, stable **R**.
*Set 2 — why it has not changed:* to await **P**, dependent on **P**, a holding
action **R**, in parallel **R**.
*Set 3 — the report's own furniture:* a situation report **P**, the next update
**P**, to stand down **P**, the reporting period **R**, a distribution list
**R**.
Eight productive targets, six receptive-only.
*Source:* the incident-lifecycle set (brief §6, set 2) for *to stand down*, the
situation-report genre in §5 for the furniture, and the academic word list for
*dependent on*, *to remain* and *ongoing*. All but *a holding action* and *in
parallel* sit at B1 or below on the general-service list.

**Pattern.** *Stative reporting with* remain *and* continue to*, and the
negative quantifier* no further — *the share **remains** read-only*; *the depot
**continues to** work on paper*; ***no further** files have been affected since
06:40* — taught against resending the previous text, and against the bare
negative (*"nothing new"*), which reports the writer's experience of the hour
rather than the incident's state. **Why the event needs it:** an hourly report
exists so that a reader who has done nothing for an hour can be sure that
nothing needed doing, and only an explicit statement of what still holds, with
a time against it, can carry that; a silence and a copy look identical on the
page.

**Pragmatics.** Reporting stasis without sounding either idle or alarming.
Register pair: the same hour written for the incident distribution list
(*"Period 08:00–09:00. No change. The share remains read-only; no further files
affected. Awaiting the restore test from Z. Ammar, expected 10:30."*) and said
to the depot in two sentences (*"The drawings are safe and we are copying them.
You can start on paper at seven; I will ring you by half past ten."*)

**Pronunciation.** Nuclear stress for contrast on this unit's own report
sentences — *no **further** files* against *no files*, *remains **read-only***
against *remains* — because a flat, evenly stressed delivery of a no-change
report is heard as a report of nothing at all, and the whole content sits on
which word is made prominent.

**Mediation.** Rima needs two sentences in Arabic for four hundred depot staff,
and the depot's own supervisor needs the one instruction that matters; Yara
produces both from the English report, then writes the English distribution
note recording which audiences were told what. Direction: L2→L1 written, then
L1→L2 written.

**Working with AI.** A report generator that produces the hourly situation
report from the incident ticket and the previous report. Legitimate use: it
carries forward the furniture — period, distribution, numbering — so the
analyst writes only the state. **WHAT THIS DOES NOT DO:** given an hour with no
new ticket activity it reproduces the previous report's prose with a new period
heading, in fluent and correctly formatted English, so a reader cannot
distinguish an hour in which nothing happened from an hour in which nobody
worked. The boundary language taught: *"The draft repeated the hour; it did not
report it."*

**The Decision Room.** It is 09:55, the 10:00 report is due, the restore test
is still running, and the distribution list has grown overnight. **Three
competing variables:** the value of a report that says nothing, the cost of
three interruptions when one is not sent, and the risk of writing an expected
time that may be missed. Decide — send a full report, send a four-line
no-change report with reasons, or announce that the next report will be at
12:00 — and justify it in four sentences (110–150 words). **Withheld (one
fact):** the distribution list now includes the Office of Data Protection
liaison, which is visible on no document on the table and is known to Hind.

**The Rehearsal.** Three roles: analyst, shift lead, depot supervisor. Six
minutes. **Complication (announced in advance, on all three cards):** part way
through, the shift lead says the next report will be read by somebody outside
Qantara, and the report must be reworked without being rewritten.

**Performance task.** Write the 09:00 situation report (110–150 words) and the
two Arabic-ready sentences for the depot in English first. Marked on: (1) the
state is asserted, not implied; (2) *no further* used with a time boundary;
(3) every awaited item has a person's name against it; (4) the next update time
is stated; (5) the two-sentence version contains one instruction and no
technical term.

**Recycling.** From unit 1: *a verdict*, *to rule out*. From unit 2: *a
rationale*, *coverage*. From unit 4: *confirmed*, *unverified*, *as of*, *to
take offline*. From book 1: *no change*, *a handover note*, *outstanding*,
*within 24 hours*. This unit's eight productive items return in units 6, 8 and
the integrated unit 10.
**Depends on.** Units 1, 3 and 4.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | 09:10 on the Dahlat floor: Yara with the resent report on screen, three interruptions drawn as three incoming arrows — a forwarded e-mail, a telephone, Rima at the desk | After this a learner can see that a report which says nothing generates work rather than saving it |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *what still holds* / *what we are waiting for* / *the report itself* — productive solid, receptive dotted, with an arrow from cluster two to the name it requires | Shows that the waiting words are incomplete without a person, which is the unit's whole rule |
| F02 | 3 | Contrast pair | Transformational | Six no-change statements twice: left as *nothing new*, right with *remains*, *continues to* or *no further* plus a time, the stative verb ringed in a second colour | Gives a retrieval route from an impulse to a structure |
| F03 | 4 | Exchange A | Representational | The good conversation as four turns labelled in the margin: state / what is awaited / from whom / next update | Makes the shape of a no-change briefing visible |
| F04 | 4 | Exchange B | Transformational | The same conversation gone wrong, with *"nothing new, I'll just resend it"* boxed and Hind's three unanswerable questions listed in the margin | The cost of a copied report, made countable as three questions |
| F05 | 5 | Genre map | Organisational | The situation report with its seven moves labelled down the margin, and the third report of the set printed beside it with two labels pointing at identical text | The learner sees that a genre can be complete in form and empty in content |
| F06 | 5 | Process chain | Organisational | Period opens → check state → check awaited items → write → distribute → set next update, with the point at which a missing owner stops the chain | Fixes the cycle and shows where it breaks |
| F07 | 6 | Turn frame | Organisational | The no-change report as five slots: *Period ___. No change. ___ remains ___. No further ___ since ___. Awaiting ___ from ___, expected ___. Next update ___.* | The learner sees the whole report before writing it |
| F08 | 7 | Build board | Organisational | The report's five required elements as a checklist which is also the marking rubric, with the two-sentence staff version as a second panel | Two deliverables, one rubric, both visible before the writing |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the 08:00 and 09:00 generated reports printed in full with the four identical paragraphs tinted, and the one clause that would have differed drawn in the margin | Makes the failure visible by printing the duplication rather than describing it |
| F10 | 9 | Evidence set | Interpretational | The three previous reports, the restore-test job still running, the grown distribution list and a clock at 09:55, at readable size | Puts three competing variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Three cards: the analyst's goal and limit; the shift lead's goal and the outside reader she will mention part way through; the depot supervisor's one question | Asymmetric information, which is what makes a role-play a task |
| F12 | 11 | Error autopsy | Transformational | *"Nothing new."* → the three interruptions it caused → the repair, in three bands | One sentence, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 4×3 grid: *state / awaited / owner / next update* against *the words you use / what breaks if you leave it out / where it goes in the report* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: two identical envelopes side by side, one with a single extra line visible through the window | The one idea of the unit, carried out of it |
| F15 | 1 | The quiet hour and the unworked hour | Interpretational | Two hour-long strips drawn identically at first glance; one carries three small marks of work done and nothing found, the other is genuinely empty, with the report text that would describe both printed beneath | After this a learner can see why a quiet hour must be asserted rather than left to be inferred |
| F16 | 9 | One hour, three readers | Interpretational | The same hour drawn as a central block with three outward channels — incident list, depot staff, an external reader — each channel narrowing to what that reader may be given | After this a learner can see that rewriting for an audience is a decision about what to leave out |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the three interruptions and what each wanted | Numbered callouts on F00 | Each callout points at the arrow it names |
| 1.2 | 1 | On F15, mark which strip the 09:00 report describes | Learner mark inside F15 | The ambiguity is the point and lives inside the figure |
| 1.3 | 1 | Discuss: should the 09:00 report have been sent at all? | Highlight band on the question | Marks the one item that is discussion, not answer |
| 2.1 | 2 | Match each item to the move of the report it belongs to | Slot frame, two columns | The matching is the point; the frame removes layout noise |
| 2.2 | 2 | Place the fourteen items in the three clusters | Blank copy of F01 | Same picture, emptied — the learner rebuilds the structure they saw |
| 2.3 | 2 | Add the missing owner to four awaited items | Name-shaped slot after each item | A gap shaped like a name teaches what the gap is for |
| 2.4 | 2 | Which six items will you only ever read? | Dotted-box key from F01 on a plain list | Teaches the productive/receptive split as a usable distinction |
| 3.1 | 3 | Rewrite six *nothing new* lines as stative statements | Contrast rule, two columns | Reproduces F02's geometry, so the figure is the scaffold |
| 3.2 | 3 | Add a time boundary to six *no further* statements | Slot frame with a clock-shaped gap | The gap states what kind of answer is wanted |
| 3.3 | 3 | Correct four sentences that report the writer rather than the incident | Strike-and-repair | The edit is shown, not described |
| 4.1 | 4 | Listen: label the four moves of the good briefing | Move labels, scrambled | The labels are the answer set; ordering them is the task |
| 4.2 | 4 | Listen: write Hind's three unanswerable questions | Three ruled lines in the margin of the transcript | The questions belong beside the turn that caused them |
| 4.3 | 4 | Say six report sentences, stressing the word that carries the news | Prominence dots over the candidate words | The learner must choose the stressed word, so all candidates are printed |
| 5.1 | 5 | Label the seven moves of the model report | Move labels, two left blank | The blanks are the finding |
| 5.2 | 5 | Which of the three reports reports a quiet hour? | Comparison grid, three columns | Three near-identical texts need a grid, not prose |
| 5.3 | 5 | Mark on F06 where a missing owner stops the cycle | Margin flag on the process chain | Navigation inside a procedure |
| 6.1 | 6 | Build the no-change report on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six quiet hours, six awaited items | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: brief a partner on a quiet hour in forty seconds | Blank box with the four move names, forty-second timer strip | The scaffold withdraws and the clock arrives |
| 7.1 | 7 | Pull apart the model report | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build the awaited-items section together | F08 on the board, cluster two lit | The class writes the move that is always omitted |
| 7.3 | 7 | Write the 09:00 report, 110–150 words | F08 beside ruled space sized to 150 words | Rubric and work on the same spread |
| 7.4 | 7 | Write the two sentences for depot staff | Two ruled lines with a no-jargon glyph beside them | The constraint is visual, so it is not forgotten mid-sentence |
| 8.1 | 8 | Mark every identical paragraph across the two generated reports | Tinted overlay on F09 | Duplication is seen, not described |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The draft repeated ___; it did not ___.* | The sentence pattern is the learning |
| 9.1 | 9 | Find the three variables in the evidence set | F10 with a findings strip beneath | Evidence above, findings below, one spread |
| 9.2 | 9 | On F16, write what each reader may not be given | Three answer boxes inside F16 | Each omission belongs in its own channel |
| 9.3 | 9 | Decide, and justify in four sentences | Four ruled lines, numbered | Four lines means four sentences |
| 9.4 | 9 | Who is on the distribution list that you have not checked? | Distribution list printed with ruled space beside each line | The withheld fact sits in a list, so the list is the prompt |
| 10.1 | 10 | Run the briefing round | F11 role cards, cut-out rules | Physical cards keep the information asymmetric |
| 10.2 | 10 | Rework the report for an outside reader | Two-column rework sheet, original left, revision right | A rework is a comparison and must be laid out as one |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 2 | Gutter glyphs, one per skill | Coverage visible at a glance |
| 12.1 | 12 | Rate yourself; file the situation report | Three-point scale as a row of marks, portfolio flag | A visible scale, and a mark on what is kept |

### Unit 6 · Four hundred mailboxes were hit, five thousand people will read the warning

**The incident.** A wave of messages carrying a credential-harvesting link
reaches four hundred and twelve Qantara mailboxes between 07:30 and 08:10.
Eleven people entered a password. Rima Khalfan needs a notice, and the first
draft Yara sends her begins *"All staff are warned that the organisation has
been attacked"* and ends with *"please be vigilant"*. Rima will not send it: it
tells five thousand people to be frightened, tells four hundred nothing they can
act on, and tells the eleven who actually clicked nothing at all. Meanwhile the
depot's shift has started and forty of the four hundred do not read e-mail at
work.

**Event(s) taught.** All-staff phishing warning (inventory §4, event 5).
Phishing report triage and reply — the replies the notice will generate
(event 4).

**Can-do statements.**
1. Can state the scope of an incident to a general audience using
   approximation and restriction, so that a reader can tell in one sentence
   whether it concerns them.
2. Can write one instruction with a deadline, and one statement of what not to
   do, in language a non-technical reader cannot misread.
3. Can tell the unaffected majority that no action is required without implying
   that nothing happened.

**CEFR scales.** Production — *Written production: writing to an audience*
(the mass notice). Mediation — *Explaining data in writing* (a count of
affected mailboxes turned into a statement each reader can apply to
themselves). Competence — *Sociolinguistic appropriateness* (instructing five
thousand people without shaming eleven of them).

**Reading 1.** *Three all-staff notices from the Qantara archive* · 320 words ·
one vague and alarming, one precise and cold, one that works; each printed with
the number of help-desk calls it generated in the margin. **The trap:** the
alarming notice generated the fewest calls, because nobody could think of
anything to ask.

**Reading 2.** *The internal communications standard for security notices* ·
200 words · one audience statement, one action, one prohibition, one contact,
and a prohibition of its own: no notice may tell staff to "be vigilant".
**The trap:** it requires the notice to say who is *not* affected, which every
one of the three notices above omits.

**Conversation A.** Rima's desk, Yara and Rima, three minutes, run properly.
Yara gives the bounded count, the one action, the deadline and the people for
whom nothing is required; Rima asks what the forty staff without e-mail will
see. Longest turn 48 words.

**Conversation B.** The same conversation, going wrong. Yara's opening turn is
*"We should tell everyone to change their passwords, to be safe"*; Rima asks
how many mailboxes were affected and the answer is *"a lot"*; the damaging turn
is the one in which an unbounded instruction is proposed as caution.

**Lexis (14).**
*Set 1 — bounding the scope:* approximately **P**, fewer than **P**, only those
who **P**, not all **P**, a subset **R**.
*Set 2 — the one action and its deadline:* to quarantine **P**, to reset **P**,
before the end of today **P**, no action is required **R**.
*Set 3 — keeping five thousand people calm:* affected **P**, unaffected **R**,
to reassure **R**, a wave **R**, a credential-harvesting page **R**.
Eight productive targets, six receptive-only.
*Source:* the social-engineering set, framed strictly as what a defender
describes and warns about (brief §6, set 7), with the approximators and
restrictors from the general-service and academic lists. *A
credential-harvesting page* is the only item above level and is glossed and
receptive, in line with the scope rule: the notice describes what staff saw,
never how it was built.

**Pattern.** *Quantification and restriction:* approximately*,* fewer than*,*
not all*,* only those who — *approximately four hundred mailboxes received the
message*; ***not all** of them opened it*; ***only those who** entered a
password need to do anything* — taught against the unbounded plural (*"staff
have been attacked"*) and against the absolute instruction (*"everyone must
change their password"*). **Why the event needs it:** five thousand readers each
ask one question — *is this me?* — and a notice that cannot answer it either
produces five thousand help-desk calls or produces none, which is worse; the
restrictor is the only device that lets one text address two populations at
once.

**Pragmatics.** Instructing a majority and a minority in the same text without
blame. Register pair: the same facts in the all-staff notice (*"Approximately
four hundred mailboxes received this message. Only those who entered a password
need to act."*) and in the line to the eleven who clicked (*"You did the right
thing by telling us. Your password has been reset; here is what to do next."*)

**Pronunciation.** Stress in the approximators and the numbers as they are read
aloud at a shift briefing — *apˈproximately*, *ˈfewer than*, *four ˈhundred and
ˈtwelve* — because a misplaced stress on a number is heard as a different
number, and these sentences will be read out to the depot rather than read on a
screen.

**Mediation.** Rima needs the notice in Arabic and in English, and the Arabic
version must keep the restriction rather than generalise it; Yara drafts the
English, checks the Arabic for the lost *only*, and then reports back the
substance of the first dozen Arabic replies as a count with two themes.
Direction: both ways, written.

**Working with AI.** A drafting assistant asked to write an all-staff security
notice from the incident ticket. Legitimate use: it produces a clean structure —
heading, action, contact — in plain English at the right reading age. **WHAT
THIS DOES NOT DO:** it cannot see the recipient list, so it defaults to the
widest audience and the safest-sounding instruction: its draft tells all staff
that they *may* have been affected and asks everyone to change every password,
which is both untrue and unachievable before the end of the day. The boundary
language taught: *"The draft told five thousand people what four hundred needed
to do."*

**The Decision Room.** It is 09:20; eleven passwords are already reset; the
help desk opens at 09:30 with four staff on it. **Three competing variables:**
the accuracy of the count, which is still rising, the help-desk capacity, and
the forty depot staff who will hear the notice read aloud rather than read it.
Decide — notify all staff now, notify only the four hundred and send a general
notice tomorrow, or send a two-stage notice — and justify it in four sentences
(110–150 words). **Withheld (one fact):** forty of the four hundred have no
e-mail access at work and will only be reached by the depot's shift briefing,
which happens at 07:00 and has already happened.

**The Rehearsal.** Three roles: analyst, communications officer, depot
supervisor who must read the notice aloud. Six minutes. **Complication
(announced in advance, on all three cards):** the count rises from four hundred
and twelve to five hundred and sixty part way through, and the notice must
survive the change without being rewritten.

**Performance task.** Write the all-staff notice (110–150 words) and the
two-line reply to one of the eleven. Marked on: (1) a scope sentence a reader
can apply to themselves; (2) one action with one deadline; (3) one explicit
statement for those who need do nothing; (4) no instruction to be vigilant and
no word a non-technical reader must look up; (5) the reply to the eleven thanks
before it instructs.

**Recycling.** From unit 1: *a false positive*, *to indicate*. From unit 3:
*a severity call*, *blast radius*, *by when*. From unit 5: *affected* in its bounded
sense, *to await*, *the next update*. From book 1: *suspicious*, *an
attachment*, *the sender*, *to notify*. From book 2: the three cues written for
staff in two languages. This unit's eight productive items return in units 7, 9
and the integrated unit 10.
**Depends on.** Units 3 and 5; book 2, the unit on writing cues for staff.

**Figures.**

| Code | Part | Type | Function | What it shows | The job it does |
|---|---|---|---|---|---|
| F00 | 1 | Scene | Representational | Rima's desk at 09:20 with the rejected draft on screen, the mailbox count on a second screen still rising, and a small panel of the depot muster board where a supervisor reads notices aloud | After this a learner can see that one text has two audiences and one of them is standing in a yard |
| F01 | 2 | Word field | Organisational | The fourteen items as three clusters — *how many* / *what to do* / *who need not worry* — productive solid, receptive dotted, with a line joining each restrictor to the population it carves out | Shows the restrictors as instruments that divide an audience, not as hedges |
| F02 | 3 | Contrast pair | Transformational | Six scope statements twice: left unbounded, right with an approximator and a restrictor, the restrictor ringed in a second colour | Gives a retrieval route from a vague impulse to a bounded sentence |
| F03 | 4 | Exchange A | Representational | The good conversation as four turns labelled in the margin: count / action / deadline / who need do nothing | Makes the shape of a notice-drafting conversation visible |
| F04 | 4 | Exchange B | Transformational | The same conversation gone wrong, with *"we should tell everyone to change their passwords"* boxed and the five thousand resets it implies drawn as a block beside the eleven that were needed | The cost of an unbounded instruction, drawn to scale |
| F05 | 5 | Genre map | Organisational | The working notice with its five moves labelled down the margin — who / what happened / one action / what not to do / contact — beside the alarming notice with three labels on empty space | The learner sees which moves a frightening notice leaves out |
| F06 | 5 | Process chain | Organisational | Count → bound → draft → check the Arabic → approve → send → answer the replies, with the point at which the count stops being allowed to change the text | Fixes the order and marks the freeze point |
| F07 | 6 | Turn frame | Organisational | The notice's opening as four slots: *Approximately ___ ___ received ___. Not all ___. Only those who ___ need ___ by ___.* | The learner sees the sentence before writing it for five thousand readers |
| F08 | 7 | Build board | Organisational | The notice's five required elements as a checklist which is also the marking rubric, with the banned words printed as a short struck-through list beneath | The rubric and the prohibition in one object, visible before the writing |
| F09 | 8 | Tool boundary | Interpretational | Two panels: the assistant's draft with its audience and instruction underlined, and the actual recipient list drawn as a bounded block inside a much larger block | Makes the widening visible as an area rather than as a criticism |
| F10 | 9 | Evidence set | Interpretational | The rising count at three times, the help-desk rota showing four staff, the depot briefing schedule and the eleven reset confirmations | Puts three competing variables where a careful reader finds them |
| F11 | 10 | Role cards | Representational | Three cards: the analyst's goal and limit; the communications officer's veto and her standard; the depot supervisor's goal and the fact that his briefing has already happened | Asymmetric information, which is what makes a role-play a task |
| F12 | 11 | Error autopsy | Transformational | *"Please be vigilant."* → what a reader does with it → the repair, in three bands | One sentence, its cost and its fix |
| F13 | 11 | Recall grid | Organisational | A 3×4 grid: *the affected / the unaffected / the eleven* against *what they are told / what they must do / by when / what they must not do* | Retrieval practice, not re-reading |
| F14 | 12 | Unit close | Interpretational | One image: a single sheet of paper read by two people, one circling a line and one putting it down | The one idea of the unit, carried out of it |
| F15 | 1 | Five thousand readers, one question | Interpretational | A block of five thousand small marks with four hundred tinted and eleven ringed, and the single question *is this me?* printed once across the whole block | After this a learner can see that scope language is the only part of the notice most readers will use |
| F16 | 9 | Two stages or one | Interpretational | Two timelines of the same morning — one notice at 09:30 against a bounded notice now and a general notice tomorrow — with the help-desk load drawn as a shaded height under each | After this a learner can argue the staging decision from the load it creates rather than from caution |

**Exercise visual treatment.**

| Ex | Part | Task | Visual device | Why this device |
|---|---|---|---|---|
| 1.1 | 1 | Name the two audiences visible in the scene | Numbered callouts on F00 | Each callout points at the audience it names |
| 1.2 | 1 | On F15, write the sentence each of the three groups needs | Three answer boxes inside F15 | The answers belong inside the populations they address |
| 1.3 | 1 | Discuss: why did the alarming notice produce fewest calls? | Highlight band on the question | Marks the one item that is discussion, not answer |
| 2.1 | 2 | Match each restrictor to the group it carves out | Slot frame, two columns | The matching is the point; the frame removes layout noise |
| 2.2 | 2 | Place the fourteen items in the three clusters | Blank copy of F01 | Same picture, emptied — the learner rebuilds the structure they saw |
| 2.3 | 2 | Replace four vague quantities with approximators | Strike-and-repair on the draft notice | The edit is shown on the text that will be sent |
| 2.4 | 2 | Which six items will you only ever read? | Dotted-box key from F01 on a plain list | Teaches the productive/receptive split as a usable distinction |
| 3.1 | 3 | Bound six unbounded scope statements | Contrast rule, two columns | Reproduces F02's geometry, so the figure is the scaffold |
| 3.2 | 3 | Rewrite four absolute instructions as restricted ones | Slot frame with *only those who* printed as a fixed opening | Fixing the opening forces the structure, not the vocabulary |
| 3.3 | 3 | Gap-fill: approximators inside a notice paragraph | Slot frame inside the paragraph | Keeps the form in its genre |
| 4.1 | 4 | Listen: label the four moves of the good conversation | Move labels, scrambled | The labels are the answer set; ordering them is the task |
| 4.2 | 4 | Listen: which question did Yara fail to answer? | Highlight band, learner-applied | The learner marks the page; marking is retrieval |
| 4.3 | 4 | Read six numbers and approximators aloud; partner writes them | Digit-and-stress grid with ruled cells | A spoken-to-written number task needs cells, or the pairing is lost |
| 5.1 | 5 | Label the five moves of the working notice | Move labels, two left blank | The blanks are the finding |
| 5.2 | 5 | Which notice would you have sent, and what did each cost? | Comparison grid, three columns with a call-count column | The cost is a number, so the grid carries it |
| 5.3 | 5 | Mark on F06 the point after which the count may not change the text | Margin flag on the process chain | Navigation inside a procedure |
| 6.1 | 6 | Build the scope sentence on the frame | F07 reproduced with blanks | Same shape, now empty |
| 6.2 | 6 | Substitution round: six incidents, six bounded scopes | Six small slot frames in a strip | Repetition with one variable changed |
| 6.3 | 6 | Open round: read your notice aloud as the depot will hear it | Blank box with the four move names, and a loudhailer glyph | The delivery mode changes the writing, so it is marked on the task |
| 7.1 | 7 | Pull apart the working notice | Move labels on the model | Deconstruction stage |
| 7.2 | 7 | Build the "no action required" sentence together | F08 on the board, the banned-word list visible | The hardest move, written in public against the prohibition |
| 7.3 | 7 | Write the notice, 110–150 words | F08 beside ruled space sized to 150 words | Rubric and work on the same spread |
| 7.4 | 7 | Write the two-line reply to one of the eleven | Two ruled lines with the thanks-before-instruction order printed above | The order is the lesson, so it is printed where it is used |
| 8.1 | 8 | Compare the draft's audience with the recipient list | Two-panel split of F09 | The comparison is the content |
| 8.2 | 8 | Write the boundary sentence | Slot frame: *The draft told ___ what ___ needed to do.* | The sentence pattern is the learning |
| 9.1 | 9 | Find the three variables in the evidence set | F10 with a findings strip beneath | Evidence above, findings below, one spread |
| 9.2 | 9 | On F16, shade the help-desk load each option creates | Learner shading inside F16 | The load is an area, and areas are compared by eye |
| 9.3 | 9 | Decide, and justify in four sentences | Four ruled lines, numbered | Four lines means four sentences |
| 9.4 | 9 | Which of the four hundred will never read this? | Population block from F15 with a ruled line beneath | The withheld fact is a subgroup, and the block shows subgroups |
| 10.1 | 10 | Run the drafting conversation | F11 role cards, cut-out rules | Physical cards keep the information asymmetric |
| 10.2 | 10 | Re-run after the count rises | Two-column rework sheet with the count printed twice | A changed number must be seen beside the old one |
| 11.1 | 11 | Fill the recall grid from memory | F13 | Retrieval before checking |
| 11.2 | 11 | Supply the repair in the autopsy | F12 band three left blank | The learner supplies the fix |
| 11.3 | 11 | Six-skill round, including two items from unit 3 | Gutter glyphs, one per skill | Coverage visible at a glance |
| 12.1 | 12 | Rate yourself; file the notice | Three-point scale as a row of marks, portfolio flag | A visible scale, and a mark on what is kept |
