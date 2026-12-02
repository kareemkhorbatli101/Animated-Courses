# -*- coding: utf-8 -*-
"""English for Business Life - series parameters (work track, global context)."""
KIND = 'B'
BILINGUAL = False
TITLE = 'English for Business Life'
EDITION = 'First Edition'
SERIES = 'ENGLISH FOR LIFE AND WORK'
STRAP = 'The English of the desk, the deadline, the client and the decision'
FILESTEM = 'English_for_Business_Life'
FIELD_PHRASE = 'working life in an international company'
ORDER = ['A22', 'B11', 'B12']

CAST = [
 ('Priya Nair', 'new at Northgate Trading, learning the office'),
 ('Omar Haddad', 'her team lead, patient and precise'),
 ('Ingrid Olsen', 'office manager, keeper of the calendar'),
 ('Carlos Rivera', 'warehouse coordinator'),
 ('Ms Tanaka', 'head of the department'),
 ('Mr Mensah', 'the buyer at Brightwell & Co, the client'),
]

# The B1.2 book brings in two people the earlier two books do not use, so the
# cast page is per book rather than per package. make2 and teacher2 fall back
# to CAST where a code is not listed here.
CAST_BY_CODE = {
 # Mr Mensah is the client; he is named in Book 2 but never speaks in it.
 'B11': [c for c in CAST if c[0] != 'Mr Mensah'],
 'B12': [
  ('Priya Nair', 'at Northgate Trading, and the one people bring things to'),
  ('Tomas Novak', 'project lead, newer, and asks good questions'),
  ('Lucia Moretti', 'operations manager, has run this before'),
  ('Omar Haddad', 'her team lead, patient and precise'),
  ('Ingrid Olsen', 'office manager, keeper of the calendar'),
  ('Carlos Rivera', 'warehouse coordinator'),
  ('Ms Tanaka', 'head of the department'),
 ],
}

COMPANY = 'Northgate Trading'
CLIENTCO = 'Brightwell & Co'
SUPPLIER = 'Velda Supplies'

CAST_LOOK = {
 'Priya Nair':    dict(skin='4', hair='black', style='tied',  tunic='teal'),
 'Omar Haddad':   dict(skin='4', hair='black', style='short', tunic='blue'),
 'Ingrid Olsen':  dict(skin='1', hair='fair',  style='tied',  tunic='green'),
 'Carlos Rivera': dict(skin='3', hair='dark',  style='short', tunic='sand'),
 'Ms Tanaka':     dict(skin='2', hair='black', style='tied',  tunic='grey', glasses=True),
 'Tomas Novak':   dict(skin='1', hair='brown', style='short', tunic='plum'),
 'Lucia Moretti': dict(skin='2', hair='auburn', style='tied',  tunic='teal'),
 'Mr Mensah':     dict(skin='5', hair='black', style='short', tunic='plum'),
}
COVER_PEOPLE = ['Priya Nair', 'Omar Haddad', 'Ingrid Olsen', 'Carlos Rivera']
COVER_BY_CODE = {
 'B12': ['Priya Nair', 'Tomas Novak', 'Lucia Moretti', 'Omar Haddad'],
}

DOMAIN = """office offices desk desks colleague colleagues department
departments manager managers team teams meeting meetings agenda agendas
minutes calendar calendars deadline deadlines invoice invoices order orders
supplier suppliers client clients customer customers warehouse warehouses
stock delivery deliveries dispatch shipment shipments quotation quotations
quote quotes price prices discount discounts contract contracts clause
clauses report reports spreadsheet spreadsheets attachment attachments
inbox email emails reply replies forward cc subject sign-off signature
signatures badge badges reception printer printers folder folders file
files system systems login password passwords screen screens laptop
laptops projector headset video call calls chat message messages task
tasks project projects budget budgets total totals net gross unit units
reference references item items form forms process processes update
updates schedule schedules shift shifts site visits daily
receptionist receptionists staffed clash clashes chart charts advance
introduction introductions nickname nicknames org route routes seniors
mail thread threads coordinator coordinators corridor corridors
envelope envelopes delete deletes deleted click clicks clicked
tool tools software icon icons backup backups scanner scanners
desktop desktops headset headsets shortcut shortcuts login logins
drawer drawers sticker stickers label labels labelled labelling
version versions audit audits auditor auditors scroll scrolls
scrolling induction inductions
instruction instructions checklist checklists step steps
senior seniority template templates exception exceptions
amount amounts handover handovers
security salary salaries lent visitor visitors escort escorts
confidential policy policies badge badges
approval approvals approve approves approved international
staff pavement dispatch dispatched quantity quantities
velda retention archive archives keyword keywords default
shorthand tidiness vague
whom bypass bypasses bypassed caution cautions competent consequential
consultant consultants criticism criticisms defence defences defensively
dependent discussion discussions dismantle dismantled dismantling
employee employees escalate escalates escalated escalation
generalise generalises generously identical ignorance
informal investigation investigations joint necessarily neutral
obey obeys obeying operations performance political removal
variation variations hierarchy hierarchies interface interfaces
awkward awkwardly sum sums asymmetry
absorb absorbs absorbed actual alter alters altering anecdote anecdotes
arithmetic author authors casually culprit culprits
dependency dependencies deputy deputies despatch despatched
discouraging drift drifts drifted enthusiastic faintly
frequency frequencies humiliating idle layout layouts
location locations necessity negligence opposed prone
quantification quantify racking refusal refusals remarkably
sensible sensibly signatory signatories tends expedite expedites
expedited expediting batch batches batched batching sponsor sponsors
restock constraint constraints downstream upstream property properties controversial irrational dull
apology apologies autumn autumns cautious cautiously cluster clusters
competence depot depots forbid forbids forbidding fortnight fortnights
hedge hedges hedging indirect inflation invisibly logic misfortune
northern southern padding pad plus presumably puzzle puzzles
rang reality recurring recur reliably sincere stake stakes
strip strips stripped theoretically variety varieties
concrete conversationally evasive gracefully occasional
lever levers mildly naive negotiable negotiate negotiated negotiating
objection objections panic panics panicked proportional
reduction reductions thousandth transaction transactions
indivisible haggle haggling
absurd addition additions admission allowance bare bluff bluffing
competitor competitors concession concessions defensive honesty
inexperience inflexible instinctively insult insults insulting
recovery resistance slack artificial clarity
ability abilities chapter chapters contrary custom customs dictionary
dignity discovery discoveries formality fully imperfectly impression
impressions obligation obligations opaque organisational pronoun pronouns
punctuation semicolon semicolons separable specifically subset subsets
tedious drafted drafting terminate terminated termination waive waived
restrictive operative evidential acceptance altogether deserve deserves foolish outrageous overwhelmingly prose skim skims skimmed wrinkle wrinkles
slippery uncertainty uncertainties
overlap overlaps span spans spanned centralise centralises duplicate
duplicates duplicated ratify ratifies ratified unreachable layer layers
invisible owe owes owed reasonably sensibly telephoned
unfinished secretive
arithmetically bracket brackets chase chases chased collection collections
collocation collocations comma commas commission commissioning compressor
compressors compulsory consistency consistently durable durability
evaluation evaluations favour favours favoured habitual habitually
improper improperly incomparable invalidate invalidates invalidated
lean leaning mandatory mechanical mechanically negotiation negotiations
preference preferences presumption quirk quirks receipt receipts
reversal reversals sought unglamorous validity verbal verbally
quotation quotations specification specifications warranty warranties
shortlist shortlists shortlisted tender tenders tendered tendering
evaluate evaluates evaluated award awards awarded normalise normalises
normalised normalising disqualify disqualifies disqualified incumbent
incumbents weighting weighted caveat caveats exclusion exclusions
analysis analyses analyst analysts analytical
breach breaches circulate circulates circulated classic classics
compression concealed concealing conceal contractor contractors
delegation duck ducking duration durations elapsed embarrass embarrasses
grown hid hide independent independently mechanics optimistic optimism
rational rationally rig rigs severity suggestion suggestions
milestone milestones dependency dependencies consequence consequences
flag flags flagged flagging absorb absorbs absorbed float floats
contingency contingencies compress compresses concurrent concurrently
handover handovers slippage knock-on
blunt bluntly flood floods suspicion suspicions suspicious
appendix appendices depart departs departed director directors
distraction distractions grammatical grammatically inherit inherits
inherited participle participles proof proofs responsibility
responsibilities stylistic style styles trio trios
report reports summary summaries period periods variance variances
record records recorded recording review reviews reviewed circulate
circulates circulated commentary narrative narratives trend trends
aggregate aggregates aggregated despatch despatched pipette
intervention interventions prune prunes pruned pruning
indifference indifferent acknowledgement acknowledgements
absorption absorb annoyance annoyances apprenticeship authorise
authorises authorised binding comfortably completion occurrence
occurrences shrug shrugs sophistication spine spines
step steps stage stages input inputs output outputs checkpoint
checkpoints log logs logged logging release releases released
escalate escalates escalated escalation hand-off owner owners
prerequisite prerequisites validate validates validated reconcile
reconciles reconciled supersede supersedes superseded decoration
originator originators
conceivably conceivable confusion confuse confuses infinite infinitely omission omissions
curt curtly defer defers deferred deferral deferrals dodge dodges
dodged eventual eventually factual factually impatience impatient
junior juniors lead leads led nearby pleasantry pleasantries postpone
postpones postponed preamble preambles presumptuous recognisable
recognisably tone tones usability usable
question questions answer answers claim claims evidence evidential
qualification qualifications state states stated support supports
supported conclude concludes concluded conclusion brief briefs
recipient recipients paraphrase paraphrases qualify qualifies
qualified verbatim hedge hedges hedged
abrupt abruptly certainty certainties pushy exposed
clumsy clumsily customary custom decisive decisively exposure exposures
illegible illegibly inaccurate inaccurately intact lossy production
productions query queries resolution resolutions sketch sketches
straighten straightens straightened tolerance tolerances warmth
brief briefs requirement requirements wording attribution attributions
confirm confirms confirmed confirmation clarify clarifies clarified
clarification verbatim readback readbacks minuted deliverable
deliverables stakeholder stakeholders ambiguity ambiguities backshift
evidential inference inferences attentiveness
attitudinal calibrate calibrates calibrated circulation conscientious dossier dossiers

conditional conditionals inversion deduction deductions calculation calculations
possibility possibilities protection diligence evasion hostility courteous courteously
instability demonstration

modal modals prohibition prohibitions assertion assertions decoding courtesy courtesies
appetite beyond gracious systematically predecessor predecessors axis

anxiety brusque construction constructions crude decent gerund gerunds ledger ledgers
national obstacle obstacles penalty penalties trivial stack

disguise foreseeable hypocrisy inconsistent interval intervals operational

complication complications conjunction conjunctions elastic financial minimal opposing
rhetorically weaken weakens weakened weakening concessive subordinate

absolute adopt carriage characterise characterising clearance complainant complainants
correspondence discrepancy discrepancies identification impersonal inconvenience instantly
irritation lapse lapses sake nominalisation nominalisations contraction contractions
despatch despatched boilerplate
application circular clerk existence horrified infinitive infinitives informative interference interrogate interrogates midday persuasion reassurance remedy salvage salvaged sensitivity sensitivities stolen supervision sworn tend tends theft translator translators
additional authoritative clerical gist operation operations punctuate punctuated punctuation readily
credibility dangle dangles dangling insufficiently omit omitted subjunctive
"""
DOMAIN = DOMAIN.split()

CAST_ROLE = {n: r for n, r in CAST}

ICON_FOR = {
    'location': 'shelfunit', 'status': 'chart', 'offer': 'leaflet',
    # B12 unit 10 - the decision memo
    'memo': 'leaflet', 'recommendation': 'tick', 'rationale': 'chart',
    'approval': 'signature', 'set out': 'desk', 'recommend': 'hand',
    'weigh': 'balance', 'seek approval': 'signature',
    'having reviewed the options': 'chart', 'it is recommended that': 'hand',
    'on balance': 'balance', 'subject to approval': 'signature',
    # B12 unit 9 - the meeting, summarised
    'minutes': 'leaflet', 'action point': 'tick', 'owner': 'person',
    'decision log': 'desk', 'minute something': 'pen', 'attribute': 'person',
    'circulate': 'send', 'note for the record': 'signature',
    'who, as you know,': 'person', 'which we agreed': 'tick',
    'tomas, the project lead,': 'badge', 'a point nobody raised': 'cross',
    # B12 unit 8 - getting things done by others
    'i translated it': 'hand', 'i had it translated': 'key',
    'i had it translated by them': 'person', 'it was translated': 'leaflet',
    'handover': 'key', 'brief': 'leaflet', 'checkpoint': 'tick', 'latitude': 'balance',
    'delegate': 'hand', 'brief somebody': 'leaflet', 'check in': 'phone',
    'sign off': 'signature',
    'have it done': 'hand', 'get it checked': 'tick', 'had it sent': 'send',
    'who by': 'person',

    # B12 unit 7 - the complaint, answered in writing
    'complaint': 'envelope', 'acknowledgement': 'tick', 'remedy': 'patch',
    'undertaking': 'signature', 'tone': 'mouth', 'apologise': 'hand',
    'put right': 'tick', 'follow up': 'phone',
    'we are sorry': 'hand', 'the delay in despatch': 'parcel', 'was despatched': 'send',
    'i will telephone': 'phone',

    # B12 unit 6 - although, however, even so
    'objection': 'cross', 'counter-argument': 'balance', 'merit': 'star',
    'reservation': 'leaflet', 'concede': 'hand', 'maintain': 'tick',
    'acknowledge': 'badge', 'on balance': 'balance',
    'although': 'hand', 'however': 'cross', 'even so': 'tick', 'nevertheless': 'star',

    # B12 unit 5 - the plan and its risks
    'milestone': 'star', 'risk': 'flash', 'mitigation': 'patch', 'slippage': 'clock',
    'buffer': 'shelfunit', 'trigger': 'flash', 'forecast': 'chart', 'track': 'chart',
    'will': 'tick', 'going to': 'send', 'are meeting': 'calendar', 'is due to': 'clock',

    # B12 unit 4 - asking without demanding
    'request': 'envelope', 'imposition': 'balance', 'lead time': 'clock',
    'concession': 'hand', 'accommodate': 'tick', 'decline': 'cross',
    'oblige': 'hand', 'discretionary': 'star',
    'would you mind': 'hand', 'i wonder whether': 'phone', 'would it be possible': 'balance',
    'if you could': 'tick',

    # B12 unit 3 - reading between the lines
    'the inference': 'balance', 'the hedge': 'mask', 'the caveat': 'leaflet',
    'the omission': 'cross', 'to imply': 'envelope', 'to infer': 'balance',
    'to read into': 'mirror', 'noncommittal': 'mask',
    'must be': 'tick', 'might be': 'flash', 'cannot be': 'cross',
    'should be': 'star',

    # B12 unit 2 - if we had more time
    'trade-off': 'balance', 'option': 'chart', 'constraint': 'arrested',
    'priority': 'star', 'weigh up': 'balance', 'rule out': 'cross',
    'feasible': 'tick', 'shortfall': 'drop',
    'if + past': 'clock', 'would': 'tick', 'could': 'key', 'might': 'flash',

    # B12 unit 1 - the client's words, carried whole
    'brief': 'leaflet', 'requirement': 'form', 'assumption': 'flash',
    'wording': 'pen', 'attribution': 'person', 'confirm': 'tick',
    'paraphrase': 'balance', 'clarify': 'key',
    'said': 'book', 'told': 'person', 'asked': 'phone',
    'backshift': 'clock',

    # B11 unit 10 - answering a short written question
    'question': 'leaflet', 'answer': 'tick', 'claim': 'star',
    'evidence': 'form', 'qualification': 'balance', 'state': 'pen',
    'support': 'form', 'conclude': 'send', 'explain': 'key',

    # B11 unit 9 - a process, described
    'step': 'tick', 'stage': 'book', 'input': 'parcel', 'output': 'send',
    'checkpoint': 'balance', 'log': 'pen', 'release': 'send', 'escalate': 'flash',
    'first … then': 'tick', 'once': 'key', 'until': 'clock', 'if': 'flash',

    # B11 unit 8 - the monthly report
    'report': 'form', 'summary': 'leaflet', 'period': 'calendar',
    'variance': 'chart', 'exception': 'flash', 'record': 'pen',
    'review': 'tick', 'circulate': 'send',
    'is tested': 'cylinder', 'was measured': 'balance',
    'has been reviewed': 'tick', 'was decided': 'flash',

    # B11 unit 7 - why a project slips
    'milestone': 'star', 'dependency': 'key', 'delay': 'clock',
    'cause': 'flash', 'consequence': 'send', 'slip': 'chart',
    'flag': 'send', 'absorb': 'water',
    'because of': 'flash', 'due to': 'form', 'because': 'pen',
    'as a result': 'send',

    # B11 unit 6 - comparing two offers
    'quotation': 'leaflet', 'specification': 'form', 'lead time': 'clock',
    'warranty': 'badge', 'shortlist': 'book', 'tender': 'send',
    'evaluate': 'balance', 'award': 'signature',
    'whereas': 'balance', 'while': 'clock',
    'both … and': 'tick', 'neither … nor': 'cross',

    # B11 unit 5
    'the clause': 'form', 'the term': 'pen', 'the notice period': 'calendar',
    'the exception': 'cross', 'to require': 'signature',
    'to be entitled to': 'badge', 'that …': 'form', 'which …': 'pen',
    'who …': 'badge', 'where …': 'book',
    # B11 unit 4
    'the quotation': 'form', 'the estimate': 'chart', 'the margin': 'balance',
    'the overhead': 'desk', 'the volume': 'parcel', 'to quote': 'pen',
    'as … as': 'balance', 'not as … as': 'chart',
    'twice as … as': 'parcel', 'the more … the more': 'form',
    # B11 unit 3
    'the clash': 'cross', 'the priority': 'star', 'the trade-off': 'balance',
    'the commitment': 'signature', 'the slack': 'clock',
    'the consequence': 'send', 'to commit': 'signature', 'to renegotiate': 'phone',
    'if …, will …': 'send', 'unless …': 'cross',
    'will have to …': 'balance', 'may …': 'star',
    # B11 unit 2
    'the queue': 'clock', 'the hand-over': 'hand', 'the delay': 'cross',
    'the capacity': 'balance', 'to trigger': 'flash', 'in parallel': 'balance',
    'as …': 'balance', 'by the time …': 'form',
    # B11 unit 1
    'the function': 'key', 'the process': 'send', 'the role': 'badge',
    'the structure': 'chart', 'the purpose': 'star',
    'to consist of': 'desk', 'to report to': 'person',
    'is made up of …': 'desk', 'consists of …': 'form',
    'is divided into …': 'chart', 'is added so that …': 'star',
    # unit 10
    'the task': 'form', 'the owner': 'badge', 'to block': 'cross',
    'to chase': 'clock', 'to close': 'tick',
    'before …': 'form', 'after …': 'send', 'once …': 'tick', 'until …': 'clock',
 'the office': 'desk', 'the desk': 'desk', 'the laptop': 'laptop',
 'the email': 'envelope', 'the inbox': 'envelope', 'the meeting': 'person',
 'the calendar': 'calendar', 'the deadline': 'clock', 'the invoice': 'form',
 'the order': 'form', 'the client': 'person', 'the badge': 'badge',
 'the report': 'book', 'the chart': 'chart', 'the price': 'coin',
 'the warehouse': 'shelfunit', 'the delivery': 'van',
 'the parcel': 'parcel', 'the message': 'envelope', 'the call': 'phone',
 'the meeting room': 'door', 'the layout': 'form',
 'to share': 'person', 'to lead to': 'send', 'to sit': 'desk',
 'to book': 'calendar', 'the reception': 'door',
 'the department': 'person',
 'there is …': 'house', 'there are …': 'form',
 'is there …?': 'book', 'there is no …': 'cross',
 'the job title': 'badge', 'the team': 'person',
 'the manager': 'star', 'the colleague': 'person',
 'to be called': 'badge', 'to belong to': 'person',
 'to introduce': 'send', 'to stand for': 'book',
 'is a …': 'badge', 'is the …': 'star',
 'is called …': 'badge', 'stands for …': 'book',
 'the subject line': 'envelope', 'the greeting': 'star',
 'the body': 'form', 'the sign-off': 'pen',
 'to attach': 'parcel', 'to reply': 'send',
 'to forward': 'send', 'to scan': 'book',
 'each … has': 'form', 'every … has': 'envelope',
 'each of … has': 'book', 'all … have': 'person',
 'the slot': 'form', 'to move': 'send', 'to run over': 'clock',
 'to remind': 'star', 'to fit in': 'tick',
 'at …': 'clock', 'on …': 'calendar',
 'from … until …': 'form', 'by …': 'cross',
 'the tool': 'desk', 'the file': 'form', 'the folder': 'book',
 'the printer': 'laptop', 'to save': 'shelfunit', 'to label': 'badge',
 'to back up': 'parcel',
 'is for …ing': 'book', 'is used to …': 'form',
 'you use it to …': 'person', 'not for …': 'cross',
 'the amount': 'chart', 'to confirm': 'star', 'to repeat back': 'person',
 'to number': 'form', 'the checklist': 'tick', 'the gap': 'cross',
 'check …': 'form', '… the may list': 'book',
 '… all twelve lines': 'chart', '… by thursday noon': 'clock',
 'the rule': 'form', 'the password': 'key', 'the visitor': 'person',
 'to lock': 'key', 'to sign in': 'pen', 'to report': 'send',
 'to allow': 'tick',
 'if …, …': 'form', 'when …, …': 'clock',
 '… if …': 'balance', 'because …': 'book',
 'the delivery note': 'parcel', 'the line': 'chart',
 'to match': 'balance', 'to approve': 'tick', 'to query': 'cross',
 'to hold': 'clock',
 'is checked': 'form', 'are dispatched': 'parcel',
 'is approved by …': 'badge', 'was signed': 'pen',
 'the system': 'laptop', 'the search': 'star', 'the date': 'calendar',
 'to name': 'badge', 'to sort': 'balance', 'to find': 'star',
 'to point to': 'send',
 '… where …': 'book', '… which …': 'chart',
 '… that …': 'form', '… who …': 'person',
}

BOOKS = {
 'A22': dict(code='A22', level='A2', bandge='A2.2', book='BOOK 1', emblem='desk',
   cover_lines=['English for', 'Business Life'], sub='The Office, Day by Day',
   blurb=['Book 1 is the office learned from its desks up. Priya Nair',
          'arrives at Northgate Trading, learns what each part of the',
          'office is for, what people and teams are called, how an email',
          'is built line by line, how the calendar and the deadline',
          'work, what the tools on the desk do, how an instruction is',
          'written in one sentence, which rules are always true, how an',
          'order is checked and signed, how anything is found in the',
          'system, and how one task runs from inbox to done.'],
   units=['The Office, Part by Part',
          'Jobs, Teams and What We Call Them',
          'The Email, Line by Line',
          'The Calendar and the Deadline',
          'The Tools on the Desk',
          'The Instruction in One Sentence',
          'Office Rules That Are Always True',
          'The Order and the Invoice',
          'Finding It in the System',
          'The Whole Task, from Inbox to Done']),
 'B11': dict(code='B11', level='B1', bandge='B1.1', book='BOOK 2', emblem='form',
   cover_lines=['English for', 'Business Life'], sub='Orders, Deadlines and Reports',
   blurb=['Book 2 is the work itself: how an order moves, what a price',
          'rests on, what a contract clause says, why a project slips,',
          'and how a month is reported in writing.'],
   units=['What a Company Is Made Of', 'How an Order Moves Through the Company',
          'When Two Deadlines Meet', 'The Price, and Why It Is Not a Guess',
          'Reading a Contract Clause', 'Comparing Two Offers',
          'Why a Project Slips', 'The Monthly Report',
          'A Process, Described', 'Answering a Short Written Question']),
 'B12': dict(code='B12', level='B1', bandge='B1.2', book='BOOK 3', emblem='chart',
   cover_lines=['English for', 'Business Life'], sub='Clients, Projects and Decisions',
   blurb=['Book 3 is the work that faces outward: the client’s words',
          'carried whole, options weighed, risks named, complaints',
          'answered in writing, and decisions argued to a close.'],
   units=['The Client’s Words, Carried Whole', 'If We Had More Time',
          'Reading Between the Lines', 'Asking Without Demanding',
          'The Plan and Its Risks', 'Although, However, Even So',
          'The Complaint, Answered in Writing', 'Getting Things Done by Others',
          'The Meeting, Summarised', 'The Decision Memo']),
}
