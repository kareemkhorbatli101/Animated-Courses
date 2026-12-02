# -*- coding: utf-8 -*-
"""English for Everyday Life - series parameters (life track, global context)."""
KIND = 'E'
BILINGUAL = False
TITLE = 'English for Everyday Life'
EDITION = 'First Edition'
SERIES = 'ENGLISH FOR LIFE AND WORK'
STRAP = 'The English of the street, the shop, the home and the people in them'
FILESTEM = 'English_for_Everyday_Life'
FIELD_PHRASE = 'everyday life in an English-speaking city'
ORDER = ['A21', 'A22', 'B11']

CAST = [
 ('Amal Haddad', 'new in the city, learning it street by street'),
 ('Jonas Weber', 'her neighbour at Maple Court, lived here for years'),
 ('Mei Chen', 'runs the corner shop with her family'),
 ('Tunde Okafor', 'bus driver, knows everyone on the route'),
 ('Sofia Marchetti', 'waiter at the Corner Cafe'),
 ('Mrs Devi', 'the landlady of Maple Court'),
]

CITY = 'Westbridge'
BUILDING = 'Maple Court'
CAFE = 'the Corner Cafe'
SHOP = 'the corner shop'

CAST_LOOK = {
 'Amal Haddad':     dict(skin='4', hair='black', style='tied',  tunic='teal'),
 'Jonas Weber':     dict(skin='1', hair='grey',  style='short', tunic='sand'),
 'Mei Chen':        dict(skin='2', hair='black', style='tied',  tunic='green'),
 'Tunde Okafor':    dict(skin='5', hair='black', style='short', tunic='blue'),
 'Sofia Marchetti': dict(skin='2', hair='brown', style='long',  tunic='plum'),
 'Mrs Devi':        dict(skin='3', hair='grey',  style='tied',  tunic='grey', glasses=True),
}
COVER_PEOPLE = ['Amal Haddad', 'Jonas Weber', 'Mei Chen', 'Tunde Okafor']
# The three books do not all use the whole cast, and a cast page that
# introduces somebody a learner never meets is a small broken promise. Tunde
# Okafor drives the bus in Book 1 only; Mrs Devi is the landlady of Book 1 and
# Book 2. make2 and teacher2 fall back to CAST / COVER_PEOPLE for any code
# not listed here.
CAST_BY_CODE = {
 'A22': [c for c in CAST if c[0] != 'Tunde Okafor'],
 'B11': [c for c in CAST if c[0] not in ('Tunde Okafor', 'Mrs Devi')],
}
COVER_BY_CODE = {
 'A22': ['Amal Haddad', 'Jonas Weber', 'Mei Chen', 'Sofia Marchetti'],
 'B11': ['Amal Haddad', 'Jonas Weber', 'Mei Chen', 'Sofia Marchetti'],
}

DOMAIN = """landlord landlady landlords flat flats neighbour neighbours
neighbourhood receipt receipts timetable timetables platform platforms cafe
cafes waiter waiters menu menus parcel parcels delivery deliveries deposit
deposits laundry lift lifts stairs corridor corridors doorbell heating boiler
tap taps plug plugs socket sockets bin bins rubbish recycling pavement
crossing crossings roundabout queue queues till tills cashier cashiers
groceries grocer grocers bakery butcher pharmacy market stall stalls
signpost signposts stop stops route routes fare fares ticket tickets
return returns change kiosk app apps message messages text texts missed
charger chargers password passwords wifi online offline screen screens
appointment appointments account accounts clinic clinics
collection collections voicemail extension extensions
dial dials dialled accent accents
arrange arranges arranged arrangement arrangements apron aprons
tip tips bill bills starter starters main mains dish dishes
dessert desserts spicy allergy allergies nut nuts service
kettle kettles label labels drill drills noon cupboard cupboards
bicycle bicycles lend lends lent borrow borrows borrowed
cousin cousins aunt aunts uncle uncles colleague colleagues
calendar calendars danger apology apologies cancel cancels
cancelled midnight invitation invitations favour favours
fox foxes pan pans pram prams tenant tenants caretaker caretakers
assume assumes assumed attach attaches attached bare brick bricks
caution cautions committee committees concrete decline declines declined
property properties quote quotes quoted relieved simply tolerated
trick tricks whose blame blames blaming ambulance ambulances
actual alarm alarms anger awful battery batteries beyond enormous
entire extinguisher extinguishers gown gowns indoors involve involves
negative negatives odd plumbing rang ridiculous skip skips skipped
torch torches whom woken dialled dial dials
admit admits admitted arithmetic awkward burst bursts chase chases chased
cough coughs culture cultures identical plumber plumbers
reasonably slightly tempting tempt obstacle obstacles
assumption assumptions bet bets correction corrections cure cures
curiosity defensible extremely failure failures hardware laziness
mechanical mechanically metre metres plus split splits
exception exceptions option options forbidden obvious obviously
sensible sensibly politeness argument arguments invisible glad
freezer freezers mend mends mended mending fortnight fortnights
shift shifts confirm confirms confirmed confirmation
differ differs defend defends defended refusal refusals
propose proposes proposed genuinely easily firm undo
alternative alternatives apologise apologises apologised
freedom generous generously genuine genuineness necessity necessities
offence offences paragraph paragraphs prop props propped solution solutions
sought specific specifics specifically urgent urgently rota rotas
priority priorities swap swaps swapped swapping cancel cancels cancelled
cancelling manage manages managed managing childcare overtime flexible
advance advances ban bans banned clash clashes clause clauses defence defences evidence fraction fractions
adverb adverbs alive challenge challenges challenged comparison comparisons
content contents examine examines examined fatal frequency frequencies
midday persuade persuades persuaded possibly ruin ruins ruined tone tones
vague vaguely habit habits routine routines reminder reminders excuse excuses
skip skips skipped skipping streak streaks trigger triggers reward rewards
consistent consistently gradually eventually slip slips slipped
guilt guilty
annoy annoys annoyed annoying annoyance annoyances apparent apparently
consumer consumers deliberate deliberately describe describes description
descriptions entitle entitled file files filing hung justify justified
owe owed reject rejects rejected reluctant reluctantly ring rang rung
shorten shortens shortened transfer transfers transferred
order orders delivery deliveries receipt receipts refund refunds
fault faults arrive arrives arrived replace replaces replaced replacement
promise promises promised courier couriers depot depots damaged missing
complaint complaints deliver delivers delivered return returns returned
proof proofs exchange exchanges tracking
accurate accurately achieve achieves achieved act acts acted aloud
irritate irritates irritated irritating
compensation continuous error errors grow grows grew grown growth
half halves honest honesty interchangeable jar jars mile miles
neglect neglects neglected professional professionals secure secures
secured settle settles settled slab slabs van vans vantage
accident accidents pavement pavements corner corners damage witness
witnesses trip trips tripped tripping drop drops dropped bump bumps
bumped kerb kerbs crossing crossings puddle puddles slippery uneven
swerve swerves swerved notice notices noticed apologise apologises
disappoint disappoints disappointed let-down
absence absences cheerful cheerfully demand demands demanded
discipline dramatic dramatically dread dreads dreading dull funny
horrible horribly irrelevant resist resists resisted warmth
summary summaries point points detail details result results reason
reasons gist ramble rambles rambled rambling thread threads briefly
roughly
elegant elegantly
graceful gracefully
comma commas default defaults discomfort electrician electricians
factual factually introduction introductions intrusion intrusions
logistics native natives prevention pronoun pronouns sentimental trio
trios acquaintance acquaintances colleague colleagues contact contacts
stranger strangers mutual circle circles distant drift drifts drifted
vouch vouches vouched well-connected close-knit biography biographies
rewiring permission permissions
bar bars collocation collocations transaction transactions

conditional conditionals custom customs

comparative comparatives superlative superlatives syllable syllables irregular brackets
verdict verdicts currency currencies omission omissions convention conventions criticism
comfort nearby furnished financial objection insult insults intolerable intrusive decent
delete attraction attractions

application applications applicant applicants passive participle clerk tenancy utility
implication implications suggestion suggestions incompetent

enemy enemies expression expressions interruption interruptions slot slots evasive curt

contradict contradicts contradicted contradicting contribution contributions courtesy
discussion discussions preference preferences senior junior informal indirect tolerance
machinery joint joints reliability pedantic calibrate calibrates foolish cowardly hedge
hedges sake inch inches clause clauses

abrupt allocate allocated allocates allocating ashamed assign assigned assistant
authorise authorises comfortably conjunction consequently distinction distinctions
grammatical lapse lapses memorise memorised merge merges multiply multiplied production
punitive suggestive surname surnames suspicion suspicions tactful culprit culprits
preposition prepositions nominal
certainty deduction deferred deserve deserves deserved necessarily reversibility shrink shrinks shrank
accuracy compress compressed compresses suspicious proportion
"""
DOMAIN = DOMAIN.split()

CAST_ROLE = {n: r for n, r in CAST}

ICON_FOR = {
    'owner': 'key',
    # B11 unit 10 - a problem, solved and told
    'talk it through': 'mouth',
    'problem': 'flash', 'turning point': 'door', 'fix': 'patch', 'outcome': 'star',
    'look back': 'mirror', 'work out': 'chart', 'sort out': 'tick',
    'put it right': 'hand',
    'what was happening': 'clock', 'what happened': 'flash',
    'what had happened before': 'mirror', 'what has happened since': 'star',
    # B11 unit 9 - what they said
    'message': 'envelope', 'version': 'mirror', 'gist': 'leaflet',
    'wording': 'signature', 'pass on': 'send', 'get it wrong': 'cross',
    'check back': 'phone', 'quote': 'mouth',
    'he said that': 'mouth', 'he told me that': 'send', 'he asked whether': 'phone',
    'his exact words': 'signature',
    # B11 unit 8 - what you should do
    'advice': 'leaflet', 'option': 'chart', 'risk': 'flash', 'worst case': 'cross',
    'weigh up': 'balance', 'be worth a try': 'tick', 'think it over': 'mirror',
    'go ahead': 'door',
    'should': 'leaflet', 'could': 'chart', 'might': 'flash', 'would have to': 'arrested',

    # B11 unit 7 - why things happen
    'cause': 'key', 'effect': 'flash', 'delay': 'clock', 'mix-up': 'cross',
    'be held up': 'arrested', 'put something down to': 'balance', 'make up for': 'hand',
    'come to light': 'light',
    'because': 'key', 'because of': 'key', 'due to': 'leaflet', 'so that': 'flash',

    # B11 unit 6 - saying what you think
    'opinion': 'mouth', 'point of view': 'mirror', 'reason': 'key', 'example': 'leaflet',
    'agree with': 'tick', 'disagree': 'cross', 'change your mind': 'mirror',
    'see what you mean': 'balance', 'see what somebody means': 'balance',
    'i think that': 'mouth', 'it seems to me': 'mirror', 'i am not sure': 'balance',
    'i am not sure that': 'balance', 'the reason is': 'key', 'the reason is that': 'key',

    # B11 unit 5 - the story of the move
    'landlord': 'person', 'notice': 'leaflet', 'van': 'van', 'handover': 'key',
    'turn up': 'door', 'run out of': 'cross', 'fall into place': 'tick',
    'look back on': 'mirror',
    'had packed': 'parcel', 'by the time': 'clock', 'already': 'tick',
    'and then': 'van',

    # B11 unit 4 - how things are done here
    'procedure': 'form', 'appointment': 'calendar', 'proof': 'leaflet',
    'queue': 'person', 'apply': 'pen', 'be turned down': 'cross',
    'sort out': 'tick', 'office hours': 'clock',
    'is kept': 'shelfunit', 'are sent': 'send', 'is checked': 'tick',
    'by whom': 'person',

    # B11 unit 3 - two cities, compared
    'cost of living': 'coin', 'rent': 'house', 'wage': 'coin', 'commute': 'bus',
    'pace': 'clock', 'make ends meet': 'balance', 'be worth it': 'balance',
    'put up with': 'hand',
    'bigger': 'chart', 'as big as': 'balance', 'not as big as': 'cross', 'the biggest': 'star',
    'the more': 'chart',

    # B11 unit 2 - if the plan changes
    'plan': 'calendar', 'arrangement': 'calendar', 'postpone': 'clock',
    'call off': 'cross', 'let somebody know': 'phone', 'backup': 'key',
    'depend on': 'balance', 'short notice': 'flash',
    'if': 'balance', 'unless': 'cross', 'will': 'tick', 'might': 'flash',

    # B11 unit 1 - the people you know
    'acquaintance': 'person', 'colleague': 'desk', 'contact': 'phone',
    'stranger': 'cross', 'get on with': 'hand', 'lose touch': 'cross',
    'introduce': 'hand', 'rely on': 'badge',
    'who': 'person', 'where': 'house', 'whose': 'van', 'nothing': 'tick',

    # A22 unit 10 - the week, told whole
    'summary': 'leaflet', 'point': 'star', 'detail': 'pen',
    'result': 'tick', 'reason': 'key', 'leave out': 'cross',
    'sum up': 'hand', 'make sense': 'balance',
    'first': 'tick', 'then': 'clock', 'after that': 'calendar',
    'in the end': 'star',

    # A22 unit 9 - the small accident on the way
    'accident': 'flash', 'pavement': 'house', 'corner': 'cross',
    'damage': 'cylinder', 'witness': 'person', 'trip': 'flash',
    'drop': 'parcel', 'bump into': 'hand',
    'was crossing': 'house', 'came': 'flash', 'when': 'tick', 'while': 'clock',

    # A22 unit 8 - the order that did not arrive
    'order': 'parcel', 'delivery': 'van', 'receipt': 'leaflet',
    'refund': 'coin', 'fault': 'cross', 'arrive': 'house',
    'replace': 'send', 'promise': 'hand',
    'i will': 'send', 'i can': 'house', 'let me': 'hand', 'shall i': 'phone',

    # A22 unit 7 - habits, good and bad
    'habit': 'tick', 'routine': 'calendar', 'reminder': 'phone', 'excuse': 'cross',
    'keep up': 'tick', 'give up': 'cross', 'skip': 'flash', 'stick to': 'hand',
    'always': 'tick', 'hardly ever': 'flash', 'never': 'cross',
    'twice a week': 'calendar',

    # A22 unit 6 - what I have to do this week
    'priority': 'star', 'priorities': 'star',
    'swap': 'balance', 'cancel': 'cross',
    'be allowed to': 'badge', 'allowed to': 'badge',
    'manage': 'hand',
    'have to': 'clock', 'need to': 'calendar', 'do not have to': 'tick',

    # A22 unit 5
    'the list': 'book', 'the errand': 'send', 'done': 'tick',
    'to tick off': 'tick', 'to hand in': 'form', 'to pick up': 'parcel',
    'to put off': 'clock', 'i have paid it': 'tick',
    'i paid it on tuesday': 'calendar', 'not … yet': 'cross',
    # A22 unit 4
    'the rent': 'house', 'enough': 'tick', 'to owe': 'cross',
    'to afford': 'coin', 'to split': 'balance', 'to put aside': 'calendar',
    'some / any': 'coin', 'much / many': 'form',
    'too much / too few': 'balance',
    # A22 unit 3
    'the night': 'clock', 'the cold': 'water', 'the repair': 'hand',
    'the heating': 'water', 'to fix': 'tick', 'to wake up': 'clock',
    'to knock': 'hand', 'was / were': 'water', 'knocked': 'hand',
    'went': 'send', 'did not': 'cross',
    # A22 unit 2
    'the rule': 'form', 'the notice': 'leaflet', 'allowed': 'tick',
    'broken': 'cross', 'to report': 'send', 'to be in charge of': 'badge',
    'must …': 'form', 'must not …': 'cross', 'never …': 'flash',
    'not until …': 'clock',
    # A22 unit 1
    'the day': 'calendar', 'the hour': 'clock', 'free': 'tick',
    'to fit in': 'balance', 'to move': 'send',
    'from … until …': 'balance', 'by …': 'tick',
 'the flat': 'house', 'home': 'house', 'the building': 'house',
 'the shop': 'door', 'the market': 'basket', 'the bus': 'bus',
 'the stop': 'bus', 'the cafe': 'cup', 'coffee': 'cup', 'tea': 'cup',
 'the parcel': 'parcel', 'the delivery': 'van', 'money': 'coin',
 'the key': 'key', 'the keys': 'key', 'rain': 'umbrella',
 'the weather': 'umbrella', 'the suitcase': 'suitcase',
 'the message': 'envelope', 'the phone': 'phone', 'the street': 'door',
 'the name': 'badge', 'the neighbour': 'person',
 'the greeting': 'star', 'to meet': 'person', 'to live': 'house',
 'to come from': 'suitcase', 'to spell': 'pen',
 'I am …': 'badge', 'i am …': 'badge',
 'you are …': 'person', 'this is …': 'send',
 'is this …?': 'book',
 'the till': 'desk', 'the price': 'coin', 'to pay': 'send',
 'to ask for': 'star', 'to look for': 'book',
 'to cost': 'coin', 'the change': 'coin', 'the bag': 'basket',
 'can I have …?': 'basket', 'can i have …?': 'basket',
 'could you …?': 'person', 'how much …?': 'coin',
 'here you are': 'send',
 'the corner': 'door', 'the window': 'house', 'to stand': 'house',
 'to see': 'star', 'to miss': 'cross', 'to show': 'send',
 'the street': 'door', 'the flat': 'house',
 'there is …': 'house', 'there are …': 'cup',
 'there is no …': 'cross', 'is there …?': 'book',
 'the weekend': 'calendar', 'the small talk': 'cup',
 'the question': 'book', 'to chat': 'person', 'to ask': 'send',
 'to answer': 'tick', 'to agree': 'star', 'the weather': 'umbrella',
 'do you …?': 'person', 'does it …?': 'bus',
 'have you …?': 'cup', 'and you?': 'send',
 'the map': 'book', 'to turn': 'send', 'to cross': 'door',
 'to take': 'bus', 'to get off': 'door', 'the ticket': 'form',
 'the stop': 'bus', 'the bus': 'bus',
 'Turn …': 'send', 'turn …': 'send', 'Go …': 'door', 'go …': 'door',
 'Take …': 'bus', 'take …': 'bus', 'every …': 'clock',
 'the shelf': 'shelfunit', 'the order': 'form', 'the size': 'badge',
 'the day after': 'calendar', 'to wait': 'clock', 'to offer': 'send',
 'to try': 'star', 'to come back': 'door',
 'When …?': 'clock', 'when …?': 'clock',
 'Can you …?': 'form', 'can you …?': 'form',
 'Can I …?': 'star', 'can i …?': 'star',
 'No, thank you': 'tick', 'no, thank you': 'tick',
 'the call': 'phone', 'the reason': 'book', 'to ring': 'phone',
 'to repeat': 'send', 'to write down': 'pen', 'to check': 'tick',
 'this is …': 'badge',
 'calling about …': 'house', 'calling to ask …': 'book',
 'say that again': 'send',
 'the table': 'desk', 'the menu': 'book', 'the dish': 'basket',
 'the bill': 'form', 'to book': 'calendar', 'to order': 'send',
 'to meet': 'person', 'to be late': 'clock',
 'at …': 'clock', 'on …': 'calendar', 'in …': 'house',
 'before / after': 'send',
 'the family': 'person', 'the friend': 'star', 'the neighbour': 'house',
 'the cousin': 'person', 'to belong to': 'key', 'to borrow': 'send',
 'to lend': 'send', 'to give back': 'door',
 'amal’s key': 'key', 'my key': 'badge', 'it is mine': 'star',
 'for mei': 'send',
 'the favour': 'star', 'the plan': 'calendar', 'the week': 'calendar',
 'to change': 'send', 'to let down': 'cross', 'to make up for': 'star',
 'i cannot …': 'cross', 'because …': 'book',
 'but i can …': 'star', '… at seven': 'clock',
 'instead': 'balance',
}

BOOKS = {
 'A21': dict(code='A21', level='A2', bandge='A2.1', book='BOOK 1', emblem='door',
   cover_lines=['English for', 'Everyday Life'], sub='Streets, Shops and Small Talk',
   blurb=['Book 1 is the city met for the first time, in English. Amal',
          'Haddad arrives, says who she is, buys what she needs, finds',
          'her street and her flat, answers the questions people ask,',
          'follows directions and gives them, hears that a thing is not',
          'there today, makes a call and sends a message, orders a meal,',
          'talks about her people, and learns to say no kindly and',
          'offer a plan instead.'],
   units=['Hello. I Am New Here.',
          'In the Shop',
          'The Street and the Flat',
          'Small Talk: The Questions People Ask',
          'Directions, and Getting Around',
          'When They Do Not Have It',
          'On the Phone, and in Messages',
          'Eating Out, and Meeting at Seven',
          'Family, Friends and Whose It Is',
          'Saying No Kindly, and Making a Plan']),
 'A22': dict(code='A22', level='A2', bandge='A2.2', book='BOOK 2', emblem='house',
   cover_lines=['English for', 'Everyday Life'], sub='Home, Money and Plans',
   blurb=['Book 2 is the life behind the front door: the week, the',
          'rules, the money, the night something broke, and the words',
          'that keep a home running in English.'],
   units=['The Week on One Page', 'The Rules of the Building',
          'The Night the Heating Broke', 'Money, and Whether There Is Enough',
          'Done, or Done Already?', 'What I Have To Do This Week',
          'Habits, Good and Bad', 'The Order That Did Not Arrive',
          'The Small Accident on the Way', 'The Week, Told Whole']),
 'B11': dict(code='B11', level='B1', bandge='B1.1', book='BOOK 3', emblem='speech',
   cover_lines=['English for', 'Everyday Life'], sub='People, Problems and Stories',
   blurb=['Book 3 is a life with other people in it: opinions held and',
          'given, plans that change, stories told whole, and problems',
          'talked through to the end.'],
   units=['The People You Know', 'If the Plan Changes',
          'Two Cities, Compared', 'How Things Are Done Here',
          'The Story of the Move', 'Saying What You Think',
          'Why Things Happen', 'What You Should Do',
          'What They Said', 'A Problem, Solved and Told']),
}
