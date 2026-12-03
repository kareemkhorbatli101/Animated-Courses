# -*- coding: utf-8 -*-
"""English for Banking and Finance Students - series parameters (student track)."""
KIND = 'S'
TITLE = 'English for Banking Students'
EDITION = 'First Edition'
SERIES = 'ENGLISH FOR BANKING IN SYRIA'
STRAP = 'The English of the institution, the rulebook and the system'
FILESTEM = 'English_for_Banking_Students'
FIELD_PHRASE = 'banking education and banking practice'
CLINICIAN = 'a banking student'
FIELD_ADJ = 'about banking'
FIELD_Q = 'a banking'
NONEXPERT_HEAD = 'FOR THE TEACHER WHO HAS NEVER WORKED IN A BANK'
GLOSS_NOTE = ('Syrian branch usage first, where it differs from the standard term.')
ORDER = ['B11', 'B21', 'C11']

CAST = [
 ('Yara Dalati', 'first-year banking student'),
 ('Omar Saqqal', 'first-year banking student'),
 ('Dr Rim Barakat', 'lecturer in banking'),
 ('Delal Osman', 'final-year student, then relationship officer'),
]

BANK = 'Barada Bank'
ISLAMIC = 'Qasioun Islamic Bank'
INSTITUTE = 'the Institute of Banking Studies'
CORRESPONDENT = 'Meridian Bank'

BOOKS = {
 'B11': dict(code='B11', level='B1', bandge='B1.1', book='BOOK 1', emblem='book',
   cover_lines=['English for', 'Banking Students'], sub='Inside the Bank',
   blurb=['Book 1 is what a bank is, how it is put together, and how to',
          'read it. Yara Dalati and Omar Saqqal work out what happens to',
          'a deposit, who sits at which desk, what a line of a statement',
          'means, the shapes money takes, interest and the other way,',
          'debit and credit, the customer a bank must know, the system',
          'behind the branch, what a complaint reveals, and how to report',
          'a bank’s week in numbers and words.'],
   units=['What a Bank Is For',
          'The Desks and Who Sits at Them',
          'Reading a Statement',
          'The Shapes Money Takes',
          'Interest, and the Other Way',
          'Debit, Credit and the Ledger',
          'The Customer a Bank Must Know',
          'The Branch and the System Behind It',
          'When a Customer Complains',
          'A Bank’s Week']),
 'B21': dict(code='B21', level='B2', bandge='B2.1', book='BOOK 2', emblem='form',
   cover_lines=['English for', 'Banking Students'], sub='Risk, Rules and the Record',
   blurb=['Book 2 is where the rules come from and what they are for.'],
   units=['The Kinds of Risk', 'Who Writes the Rulebook',
          'Shall, Must, May', 'The Anatomy of a Payment Message',
          'A Credit as a Contract', 'Reading a Credit File',
          'Islamic Finance: the Structures', 'The Audit Trail',
          'The Ninety Per Cent', 'A Sector in Numbers']),
 'C11': dict(code='C11', level='C1', bandge='C1.1', book='BOOK 3', emblem='globe',
   cover_lines=['English for', 'Banking Students'], sub='The Bank and the System',
   blurb=['Book 3 reads the sector as a system, and reads it critically.'],
   units=['What a Central Bank Can and Cannot Do',
          'Trust, and the Years the Transfers Stopped',
          'Correspondent Banking and De-risking',
          'The Boundary of a Bank’s Duty',
          'Capital, and What It Absorbs',
          'Islamic Banking as a System',
          'Payments as Infrastructure',
          'A Supervisor’s Report',
          'The Argument You Can Defend',
          'A System Coming Back']),
}

CAST_LOOK = {
 'Yara Dalati':      dict(skin='3', hair='black', style='long',  tunic='teal'),
 'Omar Saqqal':      dict(skin='4', hair='black', style='short', tunic='blue'),
 'Dr Rim Barakat':   dict(skin='3', hair='grey',  style='tied',  tunic='plum', glasses=True),
 'Delal Osman':      dict(skin='3', hair='dark',  style='tied',  tunic='blue'),
 # Cross in from the professionals' book, copied unchanged so that each one
 # is the same person on the page in both books.
 'Araxi Boghossian': dict(skin='2', hair='dark',  style='long',  tunic='plum'),
 'Rana Khoury':      dict(skin='3', hair='black', style='tied',  tunic='teal'),
 'Bassel Ayoub':     dict(skin='4', hair='black', style='short', tunic='blue'),
 'Nour Tannous':     dict(skin='3', hair='brown', style='tied',  tunic='green', glasses=True),
 # Book 3 looks outward at the system, so it needs people who do not work in
 # a branch. They are drawn the same way each time they appear.
 'Dr Hind Azzam':    dict(skin='3', hair='grey',  style='tied',  tunic='sand', glasses=True),
 'Mr Karam Deeb':    dict(skin='4', hair='black', style='short', tunic='grey'),
 # Unit 2 needs the other side of the counter: people whose decisions about
 # where to keep money are the subject of the whole book.
 'Mrs Suad Rifai':   dict(skin='3', hair='grey',  style='tied',  tunic='plum'),
 'Mr Ihsan Mardini': dict(skin='4', hair='grey',  style='short', tunic='sand'),
 # Unit 3 is about a decision taken in another country, so somebody has to
 # take it on the page rather than off it.
 'Mr Daniel Fenner': dict(skin='1', hair='brown', style='short', tunic='blue', glasses=True),
 # Unit 4 needs somebody whose whole job is the boundary of a duty.
 'Ms Ruba Haidar':   dict(skin='3', hair='black', style='tied',  tunic='plum', glasses=True),
 # Unit 6 looks at a whole system of governance, which needs the two people
 # who hold it up: somebody who audits compliance and somebody who rules on it.
 'Ms Sawsan Atassi':  dict(skin='3', hair='dark',  style='tied',  tunic='teal', glasses=True),
 'Dr Bashir Halabi':  dict(skin='4', hair='grey',  style='short', tunic='sand', glasses=True),
 # Unit 7 is about a system seen from two ends, so it needs the person who
 # runs the middle of it.
 'Mr Fuad Zahra':     dict(skin='3', hair='black', style='short', tunic='teal'),
}
COVER_PEOPLE = ['Yara Dalati', 'Omar Saqqal', 'Dr Rim Barakat', 'Delal Osman']

DOMAIN = """bank banks banking banker bankers branch branches
deposit deposits depositor depositors loan loans lend lends lending
borrow borrows borrower borrowers spread spreads liquidity solvency
teller tellers operations compliance officer officers
statement statements entry entries ledger ledgers journal journals
debit debits credit credits reconcile reconciles reconciliation
transfer transfers cheque cheques clearing settlement instrument instruments
interest rate rates riba markup mark-up profit profits sharing
murabaha ijara mudaraba musharaka wakala sukuk
diligence beneficial verify verifies verified verification rating ratings
authorisation authorisations override overrides audit audits auditor auditors
escalate escalates escalation complaint complaints acknowledge remedy remedies
volume volumes trend trends ratio ratios figure figures
risk risks credit market operational liquidity regulatory
rulebook regulator regulators supervision supervisory supervisor
documentary applicant issuing advising beneficiary beneficiaries
correspondent correspondents counterparty counterparties
capital buffer absorb absorbs absorbed
inclusion unbanked infrastructure rail rails
sanction sanctions monitoring remittance remittances
institution institutions mandate mandates
nominalisation segregation
treasury custody custodian
"""
DOMAIN = DOMAIN + ' lecturer seminar coursework posting postings opening closing valuation confirm confirmed procedure procedures process processes routed'
DOMAIN = DOMAIN + ' administrative advance arithmetic authorise axes chapters compatible compensation contingent currency cushion delivery discouraged dull existence exposure favour favourable file files foolish fund funded halt illiquid insolvency insolvent investor investors lira log noon optimistic owe owed owes owing panic participle performance plus postponed predictability predictably punctuated raw refusal refusals regional rhetorical rumour rumours security shrinking signatures steadily sum sums transit vault vaults verifiable whom'
DOMAIN = DOMAIN + ' falsified falsify inspection inspections inspect inspected stole stolen examining examined examine'
DOMAIN = DOMAIN + ' ability altogether apology apologies arithmetical bare comma commas competence courtesy courtesies digit digits distant embarrassing evasion fastened forbidden honesty incompatible instalment instalments insult invisible lapse lapses lapsed loop loops negotiable obey obeyed possession prohibition prohibitions pyramid reasonably responsibility responsibilities rid route routed routing signature suggestion suggestions suspicion temporarily theft thefts tone transaction transactions transposed villain'
DOMAIN = DOMAIN + ' trustworthy entitled hearing'
DOMAIN = DOMAIN + ' addition additions adopt adopts adopted alter altered arrival arrivals availability behalf beyond bracket brackets caution certainty chaotic clue clues cluster clusters clustered confusion construction convenience deserve deserves duplicate duplicates eventual eventually formality formalities hint hints identical inherit inherited location locations minus motor property properties prose query queried queries reversal reversals salary salaries shuffle shuffled staff tend tends theoretical truncate truncated unsatisfactory valuably zero'
DOMAIN = DOMAIN + ' layout layouts laziness objection objections plausible'
DOMAIN = DOMAIN + ' absurd actual application applications approval approvals automatically central competent creditworthiness criticism daily deleted efficiency factual gross incompetent indefensible investigation investigations mailbox mailboxes merchant merchants mnemonic organisational preference preferences quantify rota rotas satisfactory tolerance'
DOMAIN = DOMAIN + ' arise arises arising binds bind bore breach breached comfort communication communications conditional consignment consignments conventional cynic cynics cynical elegant financial greedy growth haulage impression impressions lease leases leased lend lent logic mechanics merit merits modal modals negligence negligent permissibility pious possibility possibilities presentational prominence protection protections recur recurs recurring receipt receipts religious religiously spoilage spoil spoiled stock stocks substantive verdict verdicts'
DOMAIN = DOMAIN + ' actor actors conceal conceals concealed concealment correspondence default defaults defenceless dignity divisible erase erased erasure erasures expiry incorrect independent independently indistinguishable interval intervals invisibly magic motive motives nuisance occasional omit omits omitted omission omissions probable proof proofs sinister slogan slogans spirit successor successors tangled trainee trainees transpose transposes transposition transpositions weaken weakens weakness weaknesses'
DOMAIN = DOMAIN + ' angrily apologetically assurance assurances awkward bewildered certificate certificates certified clerical compassion concrete confidential cousin cue cues declaration declarations defect defects elderly enemy exemplary hedge hedges hedging hinge identification inability inconvenient intrusive obligation obligations operator operators registration registrations rise risen senior suspicious technicality technicalities tenancy unease unhedged vague'
DOMAIN = DOMAIN + ' abuse abused abusing analysis analyses analyst analysts author authors bundle bundles bypass bypassed chase chased chasing defence defences delete deleted distribution distributions improper inconvenience junior necessarily obstruction obstructions recipient recipients sensible software substitution substitutions trail trails visibility'
DOMAIN = DOMAIN + ' annoyance blemish compliant compliance connector connectors defensive deflect deflects deterioration discussion discussions drawee execute executed expression expressions fully grammatical grammatically memorable peak peaks privilege rang regulation regulations sneer upheld uphold upholds'
DOMAIN = DOMAIN + ' abrupt abruptly maintenance'
DOMAIN = DOMAIN + ' admission admissions attend attendance calculate calculated calculation calculations circulate circulated considerably distort distortion distortions grown instructive mass mislead misleading misled numerator numerators resist resistance trick tricks violent violently'
DOMAIN = DOMAIN + ' clerk clerks chief memorandum memoranda solvent solvency mill mills grain'
DOMAIN = DOMAIN + ' licence licences licensed licenses licensing penalise penalised penalty penalties parliament parliaments questionnaire questionnaires retention retain retained exemption exemptions closure closures deletion deletions destruction dependency dependencies depart departs departed oblige obliges obliged international internationally appeal appeals appealed infinitive infinitives agent agents fortnight redraft redrafted redrafting supervisory adopt adopts adopted adoption binding unaltered'
DOMAIN = DOMAIN + ' waive waives waived waiving waiver waivers signatory signatories forbid forbids forbidden exceptional unobtainable noticeboard discretion discretions obligation obligations prohibition prohibitions permission permissions entitlement entitlements modality modal modals'
DOMAIN = DOMAIN + ' circular circulars channel channels absolute absolutely'
DOMAIN = DOMAIN + ' populate populates populated unpopulated mandatory deduct deducts deducted deduction deductions insufficient defective defect defects click clicks clicked clicking tab tabs recovery recoveries removal removals'
DOMAIN = DOMAIN + ' authenticity authentic carriage chamber chambers commerce collection collections conference conferences court courts expire expires expired expiring extension extensions independence independent independently oral orally production productions reduction reductions reliance warehouse warehouses consequential concession concessions calendar calendars'
DOMAIN = DOMAIN + ' honour honours honoured honouring dishonour invoice invoices invoiced joint jointly foresee foresees foreseen praise praises praised'
DOMAIN = DOMAIN + ' acceptance acceptances bond bonds bondholder bondholders chronology chronologies commission commissions commissioned crop crops historical permissible impermissible scholar scholars seasonal execution executions pronoun pronouns critic critics brand brands'
DOMAIN = DOMAIN + ' additional attribution attributable unattributable credentials electronic forge forges forged forgery module modules chapter chapters semicolon semicolons terminal terminals initial initials initialled hourly'
DOMAIN = DOMAIN + ' usage usages rural respondent respondents ministry ministries minister ministers deputy deputies governorate governorates informal formal minority minorities decimal decimals lag lags lagged span spans residential systematic systematically rank ranks ranked ranking proven caution cautious cautiously danger dangers similarity similarities stack stacks stacked stacking motion motions nominal consecutive instrument instruments'
DOMAIN = DOMAIN + ' acquisition acquisitions acquire acquires acquired consolidate consolidates consolidated consolidating consolidation subsidiary subsidiaries competitor competitors concentration concentrations commentary commentaries expansion expansions causal shrink shrinks shrank shrunk shrinking halve halves halved widen widens widened widening prepositional informative login logins arise arises arose arisen operation operations companion companions educational merger mergers portfolio portfolios'
DOMAIN = DOMAIN + ' subject subjects response responses'
# LEXADD: words the band list does not carry but these books legitimately
# use. Appended as each unit is gated, reviewed by hand before it goes in.
DOMAIN = DOMAIN + ' ' + '''
admissible association attractive blunt bluntest bluntness collateral collocation decorative delegation disguise drain drained economist elegance endeavour excess fiscal flourish gently governor governorship gradient impersonal inadmissible injects intervention irrational irritates legible legislature lever levers loosened maturity naive national obstacles operative opposing
paraphrase paraphrased paraphrasing pleaded political precedence qualification readily reluctance risky statute stigma subsection subsidy substitutes tightening timidly wheat
credibility
accidental accountant adverse contested decisive demolish departure director expatriates fatal frozen inaccurate institutional legality median monetary narrate narrated neutral outflow panicked realistically reproach sentimental strain stupidity tins unglamorous vacuum withdrawal withdrawals
catastrophically suppressed
affairs aggregation appetite border correlation declared emphasis generality glamorous imprecisely inconsistent journalist led mechanical outset overwhelmingly paradox participant periodic probability proportional quibble rational rationalisation scatter solution specificity tactical
indifferent prudence sincere
acquaintance ancillary anxiety arbiter asymmetrical asymmetry capped collide complainant curiosity demonstration detriment discretionary enquiries enquiry evasive formula generous hover irregular litigation loyalty permissive quarrel subjective sue suspensive symmetrical trivial trustee upon
pedantry
aside calibrated comfortably composite cosmetic cruder dilution dispersion diverge fiftieth impressively rebuke reducible rigour sensitive
argumentative contestable drift obtuse upside
borne brochure calculable chart contradiction converging creditor crude deception deplored deters domain glossary hollowed importance introduction obligor purified residue residues scandal sincerity steadiness surplus traditional victory
coordinates corridors disbursing dormancy electronically finality flow geography grocer groceries grocery instant instantly interchange logistics machinery mile negotiation obstacle plentiful pretence prolonging proxy reality registry reliably representative superagents tariff tightened
bleak cement overwhelmed pace rung superagent
abdication administers allocation circulation denominator denominators edition estimation obstruct overwhelming preceding responsive scrupulous subset
alphabetically prospectus
afresh arrow ascending avoidance consistency discovery dismissal doomed graceful identifiable impressive incapable indirect invention luxury objector offensive oppose opposed persuasive procedural promotion remedial secrecy site substitute survival systemic viva weapon
ambitious anecdotes communiqu comparative constituency controversial counsel degrading diffuse durable flagged hid interface levy mysterious perfection politics presupposition purse stall template tenure transitional
'''  # LEXADD
DOMAIN = DOMAIN.split()

CAST_ROLE = {n: r for n, r in CAST}
CAST_ROLE.update({'Araxi Boghossian': 'branch operations officer'})
for _n, _r in CAST_ROLE.items():
    CAST_LOOK.setdefault(_n, dict(skin='3', hair='black', style='short', tunic='teal'))
    CAST_LOOK[_n]['role'] = _r

ICON_FOR = {
 'the deposit': 'depositslip', 'deposit': 'depositslip',
 'the loan': 'openform', 'loan': 'openform',
 'to lend': 'send', 'lend': 'send', 'to borrow': 'hand', 'borrow': 'hand',
 'the spread': 'balance', 'spread': 'balance',
 'the depositor': 'person', 'depositor': 'person',
 'the borrower': 'person', 'borrower': 'person',
 'liquidity': 'tillcash',
 'the teller': 'tellerwindow', 'teller': 'tellerwindow',
 'the branch manager': 'person', 'branch manager': 'person',
 'operations': 'orgchart', 'compliance': 'kycfolder',
 'the relationship officer': 'person', 'relationship officer': 'person',
 'the back office': 'desk', 'back office': 'desk',
 'the front office': 'tellerwindow', 'front office': 'tellerwindow',
 'to report to': 'orgchart', 'report to': 'orgchart',
 'the statement': 'statement', 'statement': 'statement',
 'the entry': 'ledgerentry', 'entry': 'ledgerentry',
 'the debit': 'taccount', 'debit': 'taccount',
 'the credit': 'taccount', 'credit': 'taccount',
 'the opening balance': 'balance', 'opening balance': 'balance',
 'the closing balance': 'balance', 'closing balance': 'balance',
 'the reference': 'slip2', 'reference': 'slip2',
 'the value date': 'calendar', 'value date': 'calendar',
 'the transfer': 'transferchain', 'transfer': 'transferchain',
 'the cheque': 'slip2', 'cheque': 'slip2',
 'the card': 'bankcard', 'card': 'bankcard',
 'the wallet': 'phonewallet', 'wallet': 'phonewallet',
 'the clearing': 'transferchain', 'clearing': 'transferchain',
 'the settlement': 'tick', 'settlement': 'tick',
 'the instrument': 'form', 'instrument': 'form',
 'the rail': 'transferchain', 'rail': 'transferchain',
 'interest': 'balance', 'the rate': 'chart', 'rate': 'chart',
 'riba': 'cross', 'profit-sharing': 'mudaraba',
 'murabaha': 'murabaha', 'ijara': 'ijara', 'mudaraba': 'mudaraba',
 'the mark-up': 'murabaha', 'mark-up': 'murabaha',
 'the ledger': 'ledgerentry', 'ledger': 'ledgerentry',
 'the journal': 'ledgerentry', 'journal': 'ledgerentry',
 'the suspense account': 'taccount', 'suspense account': 'taccount',
 'the contra entry': 'taccount', 'contra entry': 'taccount',
 'to post': 'pen', 'post': 'pen',
 'to reconcile': 'balance', 'reconcile': 'balance',
 'the t-account': 'taccount', 't-account': 'taccount',
 'double entry': 'taccount', 'the trial balance': 'balance',
 'trial balance': 'balance',
 'know your customer': 'kycfolder', 'due diligence': 'kycfolder',
 'the beneficial owner': 'person', 'beneficial owner': 'person',
 'the source of funds': 'transferchain', 'source of funds': 'transferchain',
 'the identity document': 'card', 'identity document': 'card',
 'to verify': 'tick', 'verify': 'tick',
 'the risk rating': 'chart', 'risk rating': 'chart',
 'the file': 'kycfolder', 'file': 'kycfolder',
 'the core system': 'screen', 'core system': 'screen',
 'the field': 'openform', 'field': 'openform',
 'the record': 'statement', 'record': 'statement',
 'the login': 'key', 'login': 'key',
 'the authorisation': 'tick', 'authorisation': 'tick',
 'the limit': 'balance', 'limit': 'balance',
 'the override': 'cross', 'override': 'cross',
 'the audit log': 'statement', 'audit log': 'statement',
 'the complaint': 'form', 'complaint': 'form',
 'the register': 'book', 'register': 'book',
 'to acknowledge': 'hand', 'acknowledge': 'hand',
 'to escalate': 'escalladder', 'escalate': 'escalladder',
 'the root cause': 'flash', 'root cause': 'flash',
 'the remedy': 'tick', 'remedy': 'tick',
 'the deadline': 'calendar', 'deadline': 'calendar',
 'the response': 'send', 'response': 'send',
 'the volume': 'chart', 'volume': 'chart',
 'the trend': 'chart', 'trend': 'chart',
 'to increase': 'chart', 'increase': 'chart',
 'to decline': 'chart', 'decline': 'chart',
 'the ratio': 'balance', 'ratio': 'balance',
 'the figure': 'counttriangle', 'figure': 'counttriangle',
 'the report': 'form', 'report': 'form',
 'the period': 'calendar', 'period': 'calendar',
}
