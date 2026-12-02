# -*- coding: utf-8 -*-
"""English for Dentists, Second Edition - series parameters (practitioner)."""
KIND = 'P'
TITLE = 'English for Dentists'
EDITION = 'Second Edition'
SERIES = 'ENGLISH FOR THE DENTAL PROFESSIONS'
STRAP = 'The English of the chair, the record and the person in front of you'
FILESTEM = 'English_for_Dentists_2e'
ORDER = ['A21', 'A22', 'B11', 'B12', 'B21', 'B22']

CAST = [
 ('Nadia Haddad', 'dentist, new to the practice'),
 ('Mei-Ling Chen', 'dental nurse'),
 ('Hugo Lindqvist', 'dental hygienist'),
 ('Beatriz Alves', 'practice manager'),
 ('Tomas Varga', 'dental technician, at the laboratory'),
 ('Amara Okonkwo', 'receptionist'),
 ('Dr Yusuf Rahman', 'principal dentist'),
]

PRACTICE = 'Fairgate Dental Practice'
LAB = 'Northgate Dental Laboratory'

BOOKS = {
 'A21': dict(code='A21', level='A2', bandge='A2.1', book='BOOK 1', emblem='chair',
   cover_lines=['English for', 'Dentists'], sub='In the Chair',
   blurb=['Book 1 is the patient visit, from the first word to the last.',
          'Nadia Haddad meets the patient, seats them, looks in the mouth,',
          'says what she is going to do, agrees how the patient stops her,',
          'asks about pain while she works, gives after-care the patient can',
          'repeat back, calms somebody who is frightened, treats a child with',
          'a parent beside the chair, and says no when the answer has to be no.'],
   units=['Good Morning. My Name Is.',
          'Open Wide: Looking in the Mouth',
          'Taking a History Before You Look',
          'Saying What You Are Going to Do',
          'Agreeing How the Patient Stops You',
          'Asking About Pain While You Work',
          'Afterwards: What Is Normal and When to Telephone',
          'The Patient Who Is Afraid',
          'A Child in the Chair, and an Adult Beside It',
          'When You Cannot Treat Today']),
 'A22': dict(code='A22', level='A2', bandge='A2.2', book='BOOK 2', emblem='tray',
   cover_lines=['English for', 'Dentists'], sub='The Procedure and the Week',
   blurb=['Book 2 is the work itself and the week around it.'],
   units=['The Tray for the Job', 'A Filling, Step by Step',
          'Isolation and Suction', 'The Decontamination Cycle',
          'The Appointment Book', 'A Written Estimate',
          'Stock, and What Ran Out', 'A Patient Who Cannot Pay Today',
          'The Record That Must Be Complete', 'The Week in One Page']),
 'B11': dict(code='B11', level='B1', bandge='B1.1', book='BOOK 3', emblem='speech',
   cover_lines=['English for', 'Dentists'], sub='Explaining, Consenting, Instructing',
   blurb=['Book 3 is the language of explanation and agreement.'],
   units=['Explaining What You Found', 'Explaining the Options',
          'The Cost, and What It Covers', 'Consent, and What It Is Not',
          'Explaining a Radiograph', 'Instructions a Patient Will Follow',
          'Saying No to a Request', 'Breaking Bad News Gently',
          'The Anxious Patient', 'The Patient Who Does Not Come Back']),
 'B12': dict(code='B12', level='B1', bandge='B1.2', book='BOOK 4', emblem='form',
   cover_lines=['English for', 'Dentists'], sub='Referrals, the Laboratory and the Record',
   blurb=['Book 4 is the written side of the practice.'],
   units=['A Referral Letter', 'A Laboratory Prescription',
          'Reading a Report Back', 'Charting Without Ambiguity',
          'The Treatment Plan in Writing', 'A Letter to a Medical Colleague',
          'Scope of Practice, in Writing', 'The Radiograph Report',
          'Notes Somebody Else Must Read', 'A Year of Records']),
 'B21': dict(code='B21', level='B2', bandge='B2.1', book='BOOK 5', emblem='alert',
   cover_lines=['English for', 'Dentists'], sub='When Something Goes Wrong',
   blurb=['Book 5 is the worst week.'],
   units=['The First Ten Minutes', 'A Medical Emergency in the Chair',
          'Telling a Patient Something Went Wrong', 'Correcting a Record',
          'A Complaint at the Desk', 'A Complaint in Writing',
          'The Investigation Interview', 'Causes Without a Culprit',
          'An Inspector in the Practice', 'Telling the Team']),
 'B22': dict(code='B22', level='B2', bandge='B2.2', book='BOOK 6', emblem='globe',
   cover_lines=['English for', 'Dentists'], sub='The Practice, the Profession and the Public',
   blurb=['Book 6 is the practice inside a profession and a community.'],
   units=['A Practice Meeting That Decides Something', 'A Policy for the Practice',
          'An Associate and a Shared Problem', 'Answering the Regulator Exactly',
          'The Community Outside the Door', 'Consulting on a Change',
          'A Training Plan for the Team', 'A Figure the Partners Will Not Like',
          'Teaching Somebody Else', 'What No System Can Do for a Clinical Judgement']),
}


# How each person is drawn, so that the same face appears in every unit.
CAST_LOOK = {
 'Nadia Haddad':    dict(skin='3', hair='black', style='tied',      tunic='teal'),
 'Mei-Ling Chen':   dict(skin='2', hair='black', style='short',     tunic='blue'),
 'Hugo Lindqvist':  dict(skin='1', hair='fair',  style='short',     tunic='green'),
 'Beatriz Alves':   dict(skin='4', hair='brown', style='long',      tunic='plum'),
 'Tomas Varga':     dict(skin='2', hair='grey',  style='short',     tunic='sand'),
 'Amara Okonkwo':   dict(skin='5', hair='black', style='headscarf', tunic='plum'),
 'Dr Yusuf Rahman': dict(skin='4', hair='grey',  style='bald',      tunic='grey', glasses=True),
 'Thandiwe Mabaso': dict(skin='5', hair='black', style='long',      tunic='plum'),
 'Marco Alvarez':   dict(skin='2', hair='dark',  style='short',     tunic='sand'),
 'Mrs Patel':       dict(skin='4', hair='black', style='long',      tunic='plum'),
 # Recurring patients: each returns in three units of A2.2, so each needs a
 # look of their own. Without one build2._who falls back to an empty look and
 # they are drawn as the same default figure every time they come back.
 'Mrs Osei':        dict(skin='5', hair='black', style='long',      tunic='sand'),
 'Mrs Fontaine':    dict(skin='1', hair='brown', style='long',      tunic='blue'),
}
COVER_PEOPLE = ['Nadia Haddad', 'Mei-Ling Chen', 'Amara Okonkwo', 'Hugo Lindqvist']

# Words this series is allowed to use above the band because they are its subject.
DOMAIN = """injection injections drill drills drilled
antibiotic antibiotics surgical specialist specialists
relief relieve relieves relieved
acid acids pressure numb numbness ligament ligaments
cavitation cavitated cavitations
distobuccal distolingual mesiobuccal mesiolingual site sites
diagnosis diagnoses
gauze scale scaled scaling polish polished polishing
excavate excavates excavated cervical dental dentist dentistry dentition hygienist technician receptionist
surgery chair headrest bracket spittoon bowl bib suction aspirator autoclave
sterilise sterilisation decontamination instrument mirror probe explorer tweezers
excavator scaler elevator forceps handpiece bur matrix wedge dam clamp
tooth teeth molar premolar incisor canine quadrant midline mesial distal occlusal
buccal lingual labial palatal enamel dentine pulp cementum gingiva gingival
mucosa mucosal keratinised periodontal periodontium alveolar frenum frena
vestibule palate uvula saliva salivary tongue cheek jaw maxilla mandible
caries decay cavity plaque calculus tartar abscess pulpitis gingivitis
periodontitis stomatitis erosion abrasion attrition bruxism lesion
filling restoration crown bridge veneer inlay onlay denture implant brace
retainer radiograph radiographic bitewing periapical panoramic notation FDI ISO
amalgam composite ionomer anaesthetic anaesthesia fluoride varnish sealant
alginate impression occlusion eruption deciduous permanent primary supervisor
clinician practitioner chairside charting chart identifier identifiers
appointment record notation laboratory prescription referral consent
odont odontics endodontics orthodontics prosthodontics periodontics
interdental interproximal preoperative sublingual orofacial masticatory
palpate palpation bimanual inspection identification examination
shelve shelved shelving urgent urgently expired expire expires loan loans
lend lent sample samples senior seniors debrief debriefs evidence blame
blamed blaming torn spare signature signatures trace traced chase chased
recommend recommends recommended
account accounts adjust adjusts adjusted alternative alternatives decline
declines declining demand demands privacy routine routinely staff tone tones
voluntary settle settles grant grants action actions reminder reminders
arrange arranged arrangement arrangements delivery deliveries owed owing
initialled initialling error errors document documents quote quoted quotes
label labels labelled labelling policy policies handle handled handles
handling honour honoured honours reassure reassured reassures reassuring
schedule scheduled schedules suggestion suggestions act acts acted hide
hidden erasure entry entries
confirm confirmed confirms confirming slot slots steer steered steers
steering propose proposes proposed due deferred defer buffer arrival
arrivals rebalance rebalancing rebalanced continuous visible realistic
correction corrections fail fails failed failure failures skip skipped
skipping
hygiene hygienic occlusally interdentally sterile
finding findings swelling swollen toothpaste toothbrush notation
quadrants surfaces dentures implants braces radiographs
digit digits central lateral anterior posterior
bleed bleeds bleeding bled anatomy anatomical bony chew chews chewed chewing
duct ducts cusp cusps erupt erupts erupted extract extracted extraction
abnormal elastic chin elbow swallow swallows swallowed swallowing
clinic clinics clinical clinically tissue tissues organ organs
crown crowns root roots neck margin margins attached attachment
gum gums rinse rinses rinsed rinsing spit spits allergy allergies
canal canals chamber chambers inflamed inflammation recede recedes
receded recession opposing regrow regrown regrows exposed exposure
tubule tubules histology ligament ligaments mineral minerals
probe probes probed numbness anaesthetise anaesthetised
mask masks gown gowns glove gloves reception receptionist estimate
estimates anaesthetic anaesthetics dressing dressings
allergic painkiller painkillers
sound unsound bite bites biting keratin keratinise keratinised ligament
millimetre millimetres moist muscle muscles opening openings receptor receptors
seal seals sealed tender tough firm firmer stiff crush crushes crushing
grind grinds grinding oral curve curves lip lips
bench benches stock stocks restock restocks restocked procedure procedures indicator indicators ultrasonic batch batches log logs sharps wipe wipes wiped initials packet packets damp bin bins prove proves proved proof shiny shine lab labs hygienist hygienists
""".split()

CAST_ROLE = {n: r for n, r in CAST}
CAST_ROLE.update({'Thandiwe Mabaso': 'patient', 'Marco Alvarez': 'patient',
                  'Mrs Patel': 'patient'})
for _n, _r in CAST_ROLE.items():
    CAST_LOOK.setdefault(_n, dict(skin='3', hair='black', style='short', tunic='teal'))
    CAST_LOOK[_n]['role'] = _r

# Per-series icon choices: dental meanings that must beat the shared map.
ICON_FOR = {
    'isolate': 'tooth', 'suction': 'cylinder', 'dam': 'patch',
    'cotton roll': 'capsule', 'spray': 'water', 'seal': 'lips',
    'throat': 'mouth', 'swallow': 'drop', 'island': 'enamel',
    'pool': 'bowl', 'gag reflex': 'person', 'upright': 'chair',
    'gauze guard': 'mask', 'pause signal': 'hand',
    'set-up card': 'card', 'need': 'basket', 'missing': 'cross',
    'lay out': 'benchtop', 'decay': 'cavity', 'place': 'tweezers',
    'shape': 'bur', 'layer': 'superimposed', 'warn': 'flash',
    'calm': 'balance', 'high spot': 'occlusal', 'tomorrow': 'calendar',
    'blue paper': 'patch', 'dirty': 'cross', 'clean': 'tick',
    'wash': 'bowl', 'check': 'mirror', 'pouch': 'pbag',
    'autoclave': 'fridge', 'cycle': 'clock', 'date': 'calendar',
    'indicator': 'flash', 'batch': 'tray', 'load': 'tray',
    'single-use': 'cross', 'sharps box': 'cylinder', 'log': 'form',
    'store': 'shelfunit', 'gloves': 'gloves',
    'appointment': 'calendar', 'diary': 'book', 'book': 'pen',
    'cancel': 'cross', 'move': 'send', 'gap': 'star',
    'enough': 'tick', 'stock': 'shelfunit', 'shelf': 'shelfunit',
    'entry': 'form', 'write up': 'card', 'look up': 'book',
    'correction': 'pen', 'same day': 'clock', 'detail': 'star',
    'complete': 'tick', 'late entry': 'calendar',
    'offer': 'speech', 'payment': 'card', 'arrangement': 'form',
    'dignity': 'person', 'owe': 'balance', 'parts': 'counttriangle',
    'wait': 'clock', 'fair': 'tick',
    'count': 'counttriangle', 'delivery': 'basket', 'minimum': 'counttriangle',
    'run out': 'cross', 'supplier': 'send', 'bin': 'basket',
    'reminder': 'phone', 'on time': 'clock', 'waiting list': 'card',
    'no-show': 'door', 'estimate': 'form', 'price': 'plabel',
    'cost': 'balance', 'total': 'counttriangle', 'item': 'card',
    'agree': 'tick', 'in writing': 'pen', 'sign': 'signature', 'valid until': 'calendar',
    'deposit': 'pbag', 'receipt': 'form',
    'week ahead': 'calendar', 'week': 'calendar', 'prepare': 'hand',
    'expect': 'clock', 'summary': 'form', 'look-back': 'book',
    'is coming': 'clock', 'coming': 'clock', 'going to': 'send',
    'going': 'send', 'will': 'star', 'plan': 'card', 'confirm': 'tick',
    'slot': 'calendar', 'steer': 'hand', 'buffer': 'balance',
}
