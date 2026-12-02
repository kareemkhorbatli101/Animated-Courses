# -*- coding: utf-8 -*-
"""English for Pharmacists, Second Edition - series parameters (practitioner)."""
KIND = 'P'
TITLE = 'English for Pharmacists'
EDITION = 'Second Edition'
SERIES = 'ENGLISH FOR THE PHARMACY PROFESSIONS'
STRAP = 'The English of the counter, the label and the person the medicine is for'
FILESTEM = 'English_for_Pharmacists_2e'
FIELD_PHRASE = 'pharmacy practice and pharmacy education'
CLINICIAN = 'a pharmacist'
ORDER = ['A21', 'A22', 'B11', 'B12', 'B21', 'B22']

CAST = [
 ('Rosa Almeida', 'pharmacist, new to the pharmacy'),
 ('Samir Haddad', 'pharmacy technician'),
 ('Grace Mensah', 'dispensing assistant'),
 ('Petra Horakova', 'pharmacy manager and second pharmacist'),
 ('Dr Anna Lindgren', 'a doctor at Riverside Surgery'),
 ('Tarek Aziz', 'dispensing assistant, from Unit 7'),
]

PHARMACY = 'Millbrook Pharmacy'
SURGERY = 'Riverside Surgery'
WHOLESALER = 'Castlegate Wholesale'

BOOKS = {
 'A21': dict(code='A21', level='A2', bandge='A2.1', book='BOOK 1', emblem='door',
   cover_lines=['English for', 'Pharmacists'], sub='At the Counter',
   blurb=['Book 1 is the patient at the counter, from the first word to the',
          'bag handed over. Rosa Almeida greets the person, takes in a',
          'prescription, finds what is not written on it, asks the three',
          'questions, hands the medicine over so that it can be repeated',
          'back, says that something is not there today, telephones the',
          'surgery, checks a label twice, helps a child and a parent, and',
          'says no when the answer has to be no.'],
   units=['Good Morning. This Is the Pharmacy.',
          'Taking In a Prescription',
          'What Is Written, and What Is Missing',
          'The Three Questions at the Counter',
          'Handing It Over, and Hearing It Back',
          'We Do Not Have It Today',
          'Telephoning the Surgery',
          'The Label, and the Second Check',
          'A Child’s Medicine, and the Parent at the Counter',
          'When You Cannot Supply Today']),
 'A22': dict(code='A22', level='A2', bandge='A2.2', book='BOOK 2', emblem='clock',
   cover_lines=['English for', 'Pharmacists'], sub='The Week, the Stock and the Record',
   blurb=['Book 2 is the week behind the counter.'],
   units=['The Rota and the Second Pharmacist', 'A Repeat That Is Not Due',
          'Ordering, and What Arrives Instead', 'A Stock Count That Does Not Add Up',
          'A Fridge That Went Off in the Night', 'The Register That Must Balance',
          'Somebody’s First Day in the Dispensary', 'A Patient Who Comes Back Angry',
          'A Near Miss, Written Down', 'The Week in One Page']),
 'B11': dict(code='B11', level='B1', bandge='B1.1', book='BOOK 3', emblem='speech',
   cover_lines=['English for', 'Pharmacists'], sub='Explaining, Checking, Advising',
   blurb=['Book 3 is the language of explanation at the counter.'],
   units=['Explaining What a Medicine Is For', 'Explaining How to Take It',
          'The Question Behind the Question', 'Advising Without Prescribing',
          'Explaining a Delay', 'Instructions a Patient Will Follow',
          'Saying No to a Request', 'A Worried Person at the Counter',
          'The Patient Who Does Not Understand', 'The Patient Who Does Not Come Back']),
 'B12': dict(code='B12', level='B1', bandge='B1.2', book='BOOK 4', emblem='form',
   cover_lines=['English for', 'Pharmacists'], sub='Queries, Records and the Written Answer',
   blurb=['Book 4 is the written side of the pharmacy.'],
   units=['A Query to a Prescriber', 'An Intervention, Recorded',
          'Reading a Discharge List', 'Endorsing Without Ambiguity',
          'The Owing Slip and the Promise', 'A Letter to a Surgery',
          'Scope of Practice, in Writing', 'The Incident Form',
          'Notes Somebody Else Must Read', 'A Year of Records']),
 'B21': dict(code='B21', level='B2', bandge='B2.1', book='BOOK 5', emblem='alert',
   cover_lines=['English for', 'Pharmacists'], sub='When Something Goes Wrong',
   blurb=['Book 5 is the worst week.'],
   units=['The First Ten Minutes', 'A Dispensing Error, Found',
          'Telling a Patient Something Went Wrong', 'Correcting a Record',
          'A Complaint at the Counter', 'A Complaint in Writing',
          'The Investigation Interview', 'Causes Without a Culprit',
          'An Inspector in the Pharmacy', 'Telling the Team']),
 'B22': dict(code='B22', level='B2', bandge='B2.2', book='BOOK 6', emblem='globe',
   cover_lines=['English for', 'Pharmacists'], sub='The Pharmacy, the Profession and the Public',
   blurb=['Book 6 is the pharmacy inside a profession and a community.'],
   units=['A Team Meeting That Decides Something', 'A Procedure for the Pharmacy',
          'A Locum and a Shared Problem', 'Answering the Regulator Exactly',
          'The Community Outside the Door', 'Consulting on a Change',
          'A Training Plan for the Team', 'A Figure the Owner Will Not Like',
          'Teaching Somebody Else', 'What No System Can Do for a Judgement']),
}


# How each person is drawn, so that the same face appears in every unit.
CAST_LOOK = {
 'Rosa Almeida':     dict(skin='3', hair='brown', style='tied',      tunic='teal'),
 'Samir Haddad':     dict(skin='4', hair='black', style='short',     tunic='blue'),
 'Grace Mensah':     dict(skin='5', hair='black', style='short',     tunic='green'),
 'Petra Horakova':   dict(skin='1', hair='grey',  style='tied',      tunic='grey', glasses=True),
 'Dr Anna Lindgren': dict(skin='1', hair='fair',  style='long',      tunic='plum'),
 'Tomas Vidal':      dict(skin='2', hair='dark',  style='short',     tunic='sand'),
 'Mrs Ayse Demir':   dict(skin='3', hair='grey',  style='headscarf', tunic='plum'),
 'Viktor Petrov':    dict(skin='1', hair='grey',  style='bald',      tunic='sand'),
 'Mr Khalil':        dict(skin='4', hair='black', style='short',     tunic='plum'),
 # Tarek Aziz is Lina's cousin and the new dispensing assistant from A2.2
 # unit 7: four units, and until now no look of his own.
 'Tarek Aziz':       dict(skin='3', hair='dark',  style='short',     tunic='grey'),
 # Mr Price returns in four units of A2.1.
 'Mr Price':         dict(skin='1', hair='grey',  style='short',     tunic='green'),
 # Lina Petrova crosses in from the students' book in A2.2 unit 6, the unit
 # before her cousin starts. Copied from phars so that she is the same person
 # on the page in both books.
 'Lina Petrova':     dict(skin='1', hair='brown', style='tied',      tunic='teal'),
}
# Tarek Aziz arrives in A2.2 unit 7 and is in no part of A2.1, so A2.1's cast
# page does not promise him.
CAST_BY_CODE = {
 'A21': [(n, r) for n, r in CAST if n != 'Tarek Aziz'],
}

COVER_PEOPLE = ['Rosa Almeida', 'Samir Haddad', 'Grace Mensah', 'Petra Horakova']

# Words this series is allowed to use above the band because they are its subject.
DOMAIN = """pharmacy pharmacies pharmacist pharmacists dispensary dispensaries
dispense dispenses dispensed dispensing dispenser dispensers
technician technicians assistant assistants locum locums
counter counters bench shelf shelves fridge fridges cabinet cabinets
wholesaler wholesalers surgery surgeries prescriber prescribers
prescription prescriptions label labels labelled labelling
medicine medicines tablet tablets capsule capsules liquid liquids
cream creams ointment ointments drops inhaler inhalers patch patches
blister blisters pack packs packet packets bottle bottles carton cartons
spoon spoons syringe syringes cylinder cylinders triangle triangles
mortar pestle balance bag bags basket baskets tote totes
supply supplies supplied supplying stock stocks stocked
order orders ordered ordering delivery deliveries deliver delivers delivered
storage store stored storing refrigerate refrigerated refrigeration
expiry batch batches allergy allergies allergic
formulary pharmacopoeia register registers record records
requisition requisitions owing repeat repeats endorse endorsed endorsement
query queries queried
directions warnings signature signatures
dose doses dosage form forms
pharmaceutical pharmaceutics
checker rechecked recheck
identifier identifiers identification appointment
practitioner supervisor receptionist
in-date out-of-date
measuring counting
hatch screen till
collect collects collected collection collecting
sticker stickers
chemist chemists
van vans
strength strengths quantity quantities entry entries
plaster plasters vitamin vitamins crack cracked cracks
"""

DOMAIN = DOMAIN + ' due insulin confirm confirmed procedure procedures process processes routed loop loops millilitre millilitres milligram milligrams plus minus recount recounts recounted scan scans scanned'
DOMAIN = DOMAIN.split()

CAST_ROLE = {n: r for n, r in CAST}
CAST_ROLE.update({'Mrs Ayse Demir': 'patient', 'Viktor Petrov': 'patient',
                  'Mr Khalil': 'parent of a patient'})
for _n, _r in CAST_ROLE.items():
    CAST_LOOK.setdefault(_n, dict(skin='3', hair='black', style='short', tunic='teal'))
    CAST_LOOK[_n]['role'] = _r

ICON_FOR = {
 'i can …': 'tick', 'i will': 'clock',
 'i will …': 'clock', 'i will not …': 'cross',
 'complaint': 'flash', 'mix-up': 'superimposed', 'fix': 'tick',
 'hear': 'person', 'apologise': 'person', 'offer': 'form',
 'wait': 'clock', 'promise': 'clock',
 'I can …': 'tick', 'let me …': 'person',
 'I will …': 'clock', 'I will not …': 'cross',
 'mentor': 'person', 'walk': 'door', 'question': 'pen',
 'watch': 'person', 'ask': 'phone', 'welcome': 'tick',
 'round': 'clock', 'show': 'person',
 'always': 'tick', 'usually / often': 'clock',
 'sometimes': 'calendar', 'never': 'cross',
 'register': 'book', 'entry': 'pen', 'lock': 'door',
 'have to': 'book', 'need to': 'counttriangle',
 'allowed to': 'tick', 'not allowed to': 'cross',
 'alarm': 'flash', 'go off': 'flash', 'reading': 'form',
 'move': 'van', 'label': 'pen', 'temperature': 'counttriangle',
 'power': 'flash', 'fridge': 'fridge',
 'was / were': 'door', 'went, found, rang': 'flash',
 '-ed': 'van', 'did not + verb': 'cross',
 'swap': 'send', 'on duty': 'tick', 'duty': 'tick',
 'cover': 'person', 'rota': 'calendar', 'handover': 'send', 'shift': 'clock',
 'chase': 'phone', 'follow': 'van', 'order': 'form', 'delivery': 'van',
 'arrive': 'tick', 'missing': 'cross', 'send back': 'van', 'wholesaler': 'van',
 'report': 'form', 'stock': 'shelfunit', 'count': 'counttriangle',
 'difference': 'balance', 'match': 'tick', 'too few': 'cross', 'enough': 'tick',
 'near miss': 'cross', 'catch': 'tick', 'notice': 'flash', 'prevent': 'shelfunit',
 'note': 'pen', 'trap': 'superimposed',
 'was / were + -ing': 'clock', 'the past simple': 'flash',
 'when': 'tick', 'nearly / almost': 'cross',
 'summary': 'pen', 'week': 'calendar', 'total': 'counttriangle',
 'main point': 'tick', 'sum up': 'tick', 'add up': 'counttriangle',
 'list': 'form', 'leave out': 'cross',
 'first, then, finally': 'counttriangle', 'in all, the total': 'counttriangle',
 'next week': 'send',
 'queue': 'person', 'greet': 'person', 'serve': 'tick', 'hand in': 'form',
 'collect': 'door', 'counter': 'shelfunit', 'opening hours': 'clock',
 'I am': 'person', 'i am': 'person', 'this is': 'tick', 'from … to': 'clock',
 'we are open': 'door',
 'details': 'form', 'confirm': 'tick', 'ask for': 'person',
 'hand back': 'send', 'item': 'pill', 'signature': 'pen', 'surgery': 'door',
 'take in': 'form',
 'can I have …?': 'form', 'can i have …?': 'form',
 'could you …?': 'person', 'please': 'tick', 'here you are': 'send',
 'quantity': 'balance', 'read through': 'form', 'find': 'flash', 'mark': 'pen',
 'there is …': 'tick', 'there are …': 'counttriangle',
 'there is no …': 'cross', 'is there …?': 'book',
 'ask about': 'book', 'listen': 'person', 'tell': 'send', 'bring in': 'door',
 'allergy': 'cross', 'answer': 'form', 'note': 'pen', 'pharmacist': 'person',
 'do you …?': 'book', 'does she …?': 'person',
 'have you had …?': 'clock', 'yes, I do / no, I have not': 'tick',
 'yes, i do / no, i have not': 'tick',
 'teachback': 'person', 'gap': 'cross', 'bag': 'send',
 'plan': 'form', 'repeat': 'person', 'hand over': 'door',
 'take one …': 'pill', '… twice a day': 'clock',
 '… with food': 'tick', 'do not …': 'cross',
    'to run out': 'cross', 'to put by': 'shelfunit',
    'to let know': 'phone', 'we do not have …': 'cross',
    'we can …': 'tick', 'can I …?': 'book', 'can i …?': 'book', 'we will …': 'send',
    'the delivery': 'van', 'the other pharmacy': 'door',
    'the promise': 'tick', 'the choice': 'balance',
    'to offer': 'send',
    'to leave': 'door', 'This is …, from …': 'person',
    'this is …, from …': 'person',
    'I am calling about …': 'phone', 'i am calling about …': 'phone',
    'I am calling to ask …': 'book', 'i am calling to ask …': 'book',
    'Not yet …': 'cross', 'not yet …': 'cross',
    'how old': 'calendar', 'calm': 'tick',
    'Who is this one for?': 'person', 'who is this one for?': 'person',
    'And how old are they?': 'calendar', 'and how old are they?': 'calendar',
    'to supply': 'send', 'instead': 'balance', 'to come back': 'door',
    'I cannot …': 'cross', 'i cannot …': 'cross',
    'but I can …': 'tick', 'but i can …': 'tick',
    '… and here it is': 'form',
}
