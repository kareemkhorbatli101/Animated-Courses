# -*- coding: utf-8 -*-
"""English for Dental Students - series parameters (academic)."""
KIND = 'S'
TITLE = 'English for Dental Students'
EDITION = 'First Edition'
SERIES = 'ENGLISH FOR THE DENTAL PROFESSIONS'
STRAP = 'The English of the lecture, the laboratory and the first patient'
FILESTEM = 'English_for_Dental_Students'
ORDER = ['A22', 'B11', 'B12', 'B21', 'B22', 'C11']

CAST = [
 ('Leila Mansour', 'first-year dental student'),
 ('Daniel Owusu', 'first-year dental student'),
 ('Dr Petra Nilsen', 'lecturer in oral biology'),
 ('Dr Yusuf Rahman', 'clinical supervisor'),
 ('Mei-Ling Chen', 'dental nurse, in the teaching clinic'),
 ('Tomas Varga', 'dental technician'),
]

SCHOOL = 'Northgate School of Dentistry'

BOOKS = {
 'A22': dict(code='A22', level='A2', bandge='A2.2', book='BOOK 1', emblem='tooth',
   cover_lines=['English for', 'Dental Students'], sub='The Mouth and the Clinic',
   blurb=['Book 1 is the first term. Leila Mansour learns the mouth in English:',
          'its parts, its surfaces, the dentition and how it is numbered and',
          'the instruments on a tray. Then she learns to write a finding in',
          'one sentence, to read what the probe and the film report, and to',
          'carry out a whole examination and write it down.'],
   units=['The Mouth, Part by Part',
          'The Dentition, and How We Number It',
          'The Tooth in Section: From Enamel to Pulp',
          'Surfaces, and How We Name Them',
          'The Instruments on the Tray',
          'The Finding, in One Sentence',
          'The Periodontium, and What the Probe Measures',
          'Caries: What Takes the Mineral Out, and What Puts It Back',
          'The Radiograph, and What It Is Evidence Of',
          'The Whole Examination, from Greeting to Plan']),
 'B11': dict(code='B11', level='B1', bandge='B1.1', book='BOOK 2', emblem='flask',
   cover_lines=['English for', 'Dental Students'], sub='Structure and Material',
   blurb=['Book 2 is oral histology, anatomy and dental materials.'],
   units=['Enamel', 'Dentine and Pulp', 'The Periodontium',
          'The Head and the Neck', 'Saliva',
          'Comparing Two Materials', 'Why a Material Fails',
          'The Laboratory Report', 'A Process, Described',
          'Answering a Short Examination Question']),
 'B12': dict(code='B12', level='B1', bandge='B1.2', book='BOOK 3', emblem='chart',
   cover_lines=['English for', 'Dental Students'], sub='Disease and the Procedures That Answer It',
   blurb=['Book 3 is pathology, and the preclinical procedures that answer it.'],
   units=['How Caries Begins', 'The Periodontal Pocket', 'Pulpitis',
          'Infection, and How It Spreads', 'Reading a Radiograph',
          'A Cavity, Prepared', 'A Filling, Placed',
          'Extraction, in Principle', 'Writing Up a Preclinical Exercise',
          'The Case, Presented']),
 'B21': dict(code='B21', level='B2', bandge='B2.1', book='BOOK 4', emblem='chair',
   cover_lines=['English for', 'Dental Students'], sub='Your First Patients, Under Supervision',
   blurb=['Book 4 is the move from the bench to the chair.'],
   units=['The First Appointment You Run', 'Taking a History Yourself',
          'Explaining to a Patient, Not a Tutor', 'Asking Your Supervisor',
          'Being Corrected in Front of a Patient', 'Writing the Clinical Record',
          'Consent, and Your Part in It', 'When You Are Out of Your Depth',
          'Handing a Patient Over', 'The Clinic Log']),
 'B22': dict(code='B22', level='B2', bandge='B2.2', book='BOOK 5', emblem='book',
   cover_lines=['English for', 'Dental Students'], sub='Evidence, Reading and Judgement',
   blurb=['Book 5 is reading the literature and arguing from it.'],
   units=['What a Paper Claims', 'What the Numbers Show',
          'What the Study Could Not Control', 'Two Papers That Disagree',
          'Guidelines, and Where They Come From', 'Writing a Literature Summary',
          'Citing Without Copying', 'A Poster and Its Three Minutes',
          'Defending a Reading in a Seminar', 'When the Evidence Runs Out']),
 'C11': dict(code='C11', level='C1', bandge='C1.1', book='BOOK 6', emblem='globe',
   cover_lines=['English for', 'Dental Students'], sub='The Case, the Viva and What Comes Next',
   blurb=['Book 6 is the end of the degree and the start of the work.'],
   units=['The Case Report', 'The Long Case', 'The Viva: Being Asked Why',
          'Defending a Treatment Plan', 'Admitting the Limits of Your Case',
          'The Reflective Account', 'Applying for a Post',
          'The Interview', 'Your First Month in Practice',
          'What No System Can Do for a Clinical Judgement']),
}


# How each person is drawn, so that the same face appears in every unit.
CAST_LOOK = {
 'Leila Mansour':   dict(skin='4', hair='black', style='headscarf', tunic='blue'),
 'Daniel Owusu':    dict(skin='6', hair='black', style='short',     tunic='teal'),
 'Dr Petra Nilsen': dict(skin='1', hair='fair',  style='tied',      tunic='plum', glasses=True),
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
}
COVER_PEOPLE = ['Leila Mansour', 'Daniel Owusu', 'Dr Petra Nilsen', 'Dr Yusuf Rahman']

# Words this series is allowed to use above the band because they are its subject.
DOMAIN = """injection injections drill drills drilled
chip chips chipped facial
joint joints click clicks clicking clicked gland glands
carious progression progressions radiography radiographically
superimposition superimpositions abnormality abnormalities
x-ray x-rays
demineralisation demineralise demineralises demineralised
remineralisation remineralise remineralises remineralised
fissure fissures groove grooves bacteria bacterium
intact opaque chalky dissolve dissolves dissolved
radiolucency radiolucencies radiolucent radiopaque
apex apices artefact artefacts
superimpose superimposes superimposed
beam beams angle angles angled distortion distorted
dose doses radiation absorb absorbs absorbed
lymph node nodes asymmetry symmetrical
extraoral intraoral arch arches interval intervals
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
calcium phosphate chemistry biology biological pathology operative
preventive prevention intervention subsurface facet facets cuspal optics
porous fluid vessels grain shield property properties mechanical
concession concessions semicolon prose rod rods lattice packed packing
stain stains stained steel cement shiny shine dull dullness junction junctions prism prisms vessel
channel channels corridor corridors machinery sensitivity defence defences
growth recovery spontaneous lingering lingers irritated comma commas
punctuation brittleness permanence verdict logic physics protocol puzzle pocket pockets socket sockets fibre fibres collar collars anchor anchors anchored mobility recession probing sensor sensors resorbed resorption suspension suspended blanch splint splints graft grafts inflamed inflammation reversible margin margins cushion cushions skull forehead chin cheek cheeks filter filters glide glides glided bulge bulges clench clenches clenching duct ducts territory territories drainage radiate radiates referred symmetry symmetrical tender tenderness swelling node nodes gland glands yawn yawns tingle tingling swell swells infection infections temple temples hinge hinges pea pea-sized proof prove proves proved conditional conditionals zero zeros unless forecast forecasts viva snack snacks snacking tablet tablets dip dips gram grams lubrication molecule molecules isotonic trigeminal athlete athletes coach coaches thirst protection protections kit kits nerve nerves squash flashcard flashcards
appraise appraisal appraiser appraisers appraises appraised axes axis bench carve carved carving carves comparator comparators comparative comparatives conference conferences conservation conserve conserves conserved damp environmental etch etched etching flow flows fund funded funding funds graph graphs lab labs mercury mixture mixtures proven removal repairability representative representatives slogan slogans superlative superlatives survival unproven
shrinkage led plus diagnostic diagnostics humidity batch batches frequency
suggestion suggestions genre genres emphasis identical possibility possibilities
responsibility responsibilities licensed licence license antihypertensive
antihypertensives defensive bin bins
report reports heading headings method methods finding findings observe
observes observed observation conclusion conclusions refer refers referred
referral register registers passive nominal hedge hedges hedged hedging
specimen specimens proforma appendix turnaround legible addressee verbatim
impersonal impersonally foregrounds foreground compress compressed compresses
dense denser antagonist mesiodistal mesiodistally microscope magnification
defect defects secondary contribution contributions file filed filing
retrieved author authors addition certainty uncertainty competence resistance
rigour senior seniors junior juniors outrank outranks systemic template
templates restorative evasive honesty formality omit omits omitted versus
reasonably cautious exclusive behalf usability banished adopt adopts
convicted convicts signature signatures sin
admission admissions clarification clarifications composure construction
demonstration demonstrations dependency dependencies exhale exhales
fabrication fabrications fluency indirect instant instantly invention
inventions logbook log logs logged mock motor pace performance performances
production pulse rapid realistic realistically rehearse rehearsed rehearses
rehearsing rehearsal rehearsals reassurance recognition rumour rumours vague
arousal audible audibly voluntary oxygen physiological physiologically
methodical independent independently actual actually bluff bluffed bluffing
bluffs scroll scrolling mild minority location locations suspicion weaken
weakens weakened twin twins steer steers steered rank ranks ranked danger
dangers loop loops horror
jolt jolts
cohesive cohesively cohere coherence binder binders bind binds binding bound capstone pivot pivots
integration integrate integrates integrated interruption interruptions
bond bonded bonding fracture fractured fractures medication medications
preventability investigation investigations jargon latter discussion
discussions bare wards ward seam seams self frame frames
throughline callback callbacks transition transitions signpost signposted
""".split()

CAST_ROLE = {n: r for n, r in CAST}
CAST_ROLE.update({'Mrs Patel': 'patient', 'Thandiwe Mabaso': 'patient'})
for _n, _r in CAST_ROLE.items():
    CAST_LOOK.setdefault(_n, dict(skin='3', hair='black', style='short', tunic='teal'))
    CAST_LOOK[_n]['role'] = _r

# Per-series icon choices: histology meanings that must beat the shared map.
ICON_FOR = {
    'hardness': 'bone', 'repair': 'remin', 'wear': 'occlusal',
    'crystal': 'star', 'white spot': 'demin', 'sensitive': 'flash',
    'respond': 'hand', 'blood supply': 'drop', 'lay down': 'superimposed',
    'story': 'book', 'irreversible': 'cross',
    'socket': 'root', 'attach': 'attachment', 'probe': 'perioprobe',
    'cuff': 'gum', 'recession': 'root', 'sling': 'ligament',
    'jaw': 'bone', 'joint': 'ear', 'muscle': 'person', 'nerve': 'flash',
    'gland': 'bowl', 'node': 'gum', 'artery': 'drop', 'supply': 'send',
    'referred pain': 'cross', 'territory': 'card', 'maxilla': 'tooth',
    'mandible': 'bone', 'drainage': 'drop', 'duct': 'cylinder',
    'saliva': 'drop', 'flow': 'water', 'lubricate': 'lips',
    'acid': 'demin', 'neutralise': 'balance', 'minerals': 'remin',
    'dry': 'cross', 'protect': 'tick', 'frequency': 'clock',
    'curve': 'counttriangle', 'medication list': 'form',
    'material': 'cylinder', 'property': 'counttriangle', 'strength': 'occlusal',
    'wear': 'demin', 'bond': 'superimposed', 'shrink': 'cavity',
    'trade-off': 'balance', 'conditions': 'drop', 'composite': 'restoration',
    'amalgam': 'patch', 'evidence': 'book', 'sinus': 'root',
    'slogan': 'plabel', 'graph': 'counttriangle', 'load': 'occlusal',
    'crack': 'patch', 'chain': 'superimposed', 'night grinder': 'person',
    'grinder': 'person', 'secondary decay': 'demin', 'failure': 'cross',
    'cause': 'root', 'history': 'form', 'leak': 'drop',
    'presentation': 'form', 'thread': 'superimposed', 'cohesion': 'send',
    'reference': 'book', 'discourse marker': 'flash', 'marker': 'flash',
    'summarise': 'tick', 'performance': 'star', 'integrate': 'superimposed',
    'substitution': 'send', 'coherence': 'superimposed', 'transition': 'send',
    'callback': 'book', 'throughline': 'superimposed',
}
