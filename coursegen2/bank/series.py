# -*- coding: utf-8 -*-
"""English for Syrian Banking Professionals - series parameters (practitioner)."""
KIND = 'P'
TITLE = 'English for Banking Professionals'
EDITION = 'First Edition'
SERIES = 'ENGLISH FOR BANKING IN SYRIA'
STRAP = 'The English of the counter, the file and the institution'
FILESTEM = 'English_for_Banking_Professionals'
FIELD_PHRASE = 'banking practice and banking education'
CLINICIAN = 'a bank officer'
FIELD_ADJ = 'about banking'
FIELD_Q = 'a banking'
NONEXPERT_HEAD = 'FOR THE TEACHER WHO HAS NEVER WORKED IN A BANK'
GLOSS_NOTE = ('Syrian branch usage first, where it differs from the standard term.')
ORDER = ['A22', 'B12', 'B22']

CAST = [
 ('Rana Khoury', 'teller, new to the counter'),
 ('Bassel Ayoub', 'senior teller, then operations'),
 ('Araxi Boghossian', 'branch operations officer'),
 ('Mazen Dib', 'branch manager'),
 ('Nour Tannous', 'head of compliance'),
 ('Delal Osman', 'relationship officer'),
]

BANK = 'Barada Bank'
ISLAMIC = 'Qasioun Islamic Bank'
EXCHANGE = 'Orontes Exchange'
INSTITUTE = 'the Institute of Banking Studies'
CORRESPONDENT = 'Meridian Bank'

BOOKS = {
 'A22': dict(code='A22', level='A2', bandge='A2.2', book='BOOK 1', emblem='door',
   cover_lines=['English for', 'Banking Professionals'], sub='At the Window',
   blurb=['Book 1 is the counter, and the person standing at it. Rana',
          'Khoury greets a customer and gives her name, opens a first',
          'account, counts cash aloud, explains one conversion to anybody',
          'who asks, gives card instructions somebody can follow standing',
          'up, says how long the wait is, refuses without closing the',
          'door, describes a transfer while it happens, takes a complaint',
          'and writes it down, and runs a whole day in order.'],
   units=['Good Morning, and Your Name',
          'The First Account',
          'Cash In, Cash Out',
          'The Old Note and the New',
          'The Card, the Machine, the Number',
          'The Queue and the Wait',
          'Not Today: I Cannot, But I Can',
          'The Wallet on the Phone',
          'My Balance Is Wrong',
          'A Day at the Window']),
 'B12': dict(code='B12', level='B1', bandge='B1.2', book='BOOK 2', emblem='form',
   cover_lines=['English for', 'Banking Professionals'], sub='The File and the Transfer',
   blurb=['Book 2 is the officer’s desk: the file you build and the',
          'payment you send.'],
   units=['Taking the File', 'Where the Money Came From',
          'The Transfer That Left', 'The Transfer That Stopped',
          'The Answer You Write Back', 'The Credit, Step by Step',
          'What the Loan File Says', 'A Near Miss, Written Down',
          'A Concern, and Who Holds It', 'A File That Is Ready']),
 'B22': dict(code='B22', level='B2', bandge='B2.2', book='BOOK 3', emblem='globe',
   cover_lines=['English for', 'Banking Professionals'], sub='The Counterparty and the Board',
   blurb=['Book 3 is the institution speaking to other institutions.'],
   units=['The Questionnaire, Answered', 'Across the Table',
          'The Decision Nobody Makes Alone', 'Treasury: Position, Limit, Day',
          'The Visit, and the Finding', 'The Programme, to the Board',
          'When We Are the Ones Who Were Wrong', 'The Long File',
          'The Branch Behind You', 'The Institution’s Written Voice']),
}

CAST_LOOK = {
 'Rana Khoury':      dict(skin='3', hair='black', style='tied',      tunic='teal'),
 'Bassel Ayoub':     dict(skin='4', hair='black', style='short',     tunic='blue'),
 'Araxi Boghossian': dict(skin='2', hair='dark',  style='long',      tunic='plum'),
 'Mazen Dib':        dict(skin='4', hair='grey',  style='short',     tunic='grey'),
 'Nour Tannous':     dict(skin='3', hair='brown', style='tied',      tunic='green', glasses=True),
 # Recurring customers, each with a look so nobody is drawn twice the same way.
 'Mr Sabbagh':       dict(skin='4', hair='grey',  style='bald',      tunic='sand'),
 'Mrs Zahra Amin':   dict(skin='3', hair='grey',  style='headscarf', tunic='plum'),
 'Hanna Daoud':      dict(skin='2', hair='brown', style='short',     tunic='sand'),
 # Crosses in from the students' book.
 'Delal Osman':      dict(skin='3', hair='dark',  style='tied',      tunic='blue'),
 # Book 3 is the institution speaking to other institutions, so it needs
 # people senior enough to sign for it. They do not appear in Books 1 and 2,
 # where nobody in the room may commit the bank to anything.
 'Lina Haffar':      dict(skin='3', hair='black', style='tied',      tunic='plum', glasses=True),
 'Fadi Khadra':      dict(skin='4', hair='black', style='short',     tunic='grey'),
 'Ghassan Mourad':   dict(skin='3', hair='grey',  style='short',     tunic='blue'),
 'Dr Samar Kheir':   dict(skin='2', hair='grey',  style='long',      tunic='green', glasses=True),
 # Outsiders. They are not on the cast page, because they do not work here,
 # but they recur often enough that they must be drawn the same way twice.
 'Ms Varga':         dict(skin='2', hair='brown', style='short',     tunic='grey',
                          role='officer at a correspondent bank'),
 'Ms Rihab Ajami':   dict(skin='3', hair='black', style='tied',      tunic='sand',
                          glasses=True, role='supervisory inspection team leader'),
 'Mr Rateb Haddad':  dict(skin='4', hair='brown', style='short',     tunic='teal',
                          role='financial journalist'),
 'Mr Wasim Qabbani': dict(skin='3', hair='grey',  style='short',     tunic='green',
                          role='owner of a cement works, and a borrower'),
}
# Nour Tannous is compliance: she appears from Book 2 on, not at the counter.
CAST_BY_CODE = {
 'A22': [(n, r) for n, r in CAST
         if n not in ('Nour Tannous', 'Delal Osman')],
 # Book 2 is the officer's desk: Rana is still at the counter, and Delal
 # Osman joins as the relationship officer whose file the book is about.
 'B12': [(n, r) for n, r in CAST if n != 'Rana Khoury'],
 # Book 3 sits above the branch: the counter does not appear, and four
 # senior people join who can commit the institution in writing.
 'B22': [('Lina Haffar', 'deputy general manager'),
         ('Nour Tannous', 'head of compliance'),
         ('Fadi Khadra', 'head of treasury'),
         ('Ghassan Mourad', 'head of internal audit'),
         ('Araxi Boghossian', 'head of operations'),
         ('Delal Osman', 'senior relationship officer'),
         ('Mazen Dib', 'regional manager'),
         ('Dr Samar Kheir', 'non-executive director')],
}
COVER_PEOPLE = ['Rana Khoury', 'Bassel Ayoub', 'Araxi Boghossian', 'Mazen Dib']

DOMAIN = """bank banks banking banker bankers branch branches counter counters
teller tellers cashier cashiers window windows queue queues ticket tickets
customer customers depositor depositors account accounts accountholder
deposit deposits deposited depositing withdraw withdraws withdrawal withdrawals
balance balances statement statements entry entries ledger ledgers
debit debits credit credits creditor creditors debtor debtors
cash till tills coin coins banknote banknotes note notes denomination denominations
card cards keypad chip slot machine machines terminal terminals
wallet wallets transfer transfers transferred transferring remittance remittances
cheque cheques clearing settlement settle settled instrument instruments
identity identification register registry extract extracts mukhtar
signature signatures sign signed signing form forms field fields
receipt receipts slip slips voucher vouchers stamp stamps
loan loans lend lends lent lending borrow borrows borrowed borrower borrowers
interest rate rates markup mark-up profit profits sharing
murabaha ijara mudaraba musharaka wakala sukuk riba
compliance compliant officer officers supervisor supervisors manager managers
operations correspondent correspondents beneficiary beneficiaries
ordering intermediary remitter payee payer
reference references authorisation authorisations authorise authorised
limit limits override overrides audit audits auditor auditors
escalate escalates escalated escalation diligence
verify verifies verified verification
liquidity solvency reconcile reconciles reconciled reconciliation
exchange exchanges exchanged conversion conversions convert converts converted
treasury regulator regulators regulatory supervision supervisory
complaint complaints acknowledge acknowledged remedy remedies
documentary applicant issuing advising
institution institutions counterparty counterparties questionnaire questionnaires
inclusion unbanked
"""
DOMAIN = DOMAIN + ' pensioner pensioners shopkeeper shopkeepers trader traders staff colleague colleagues act aside complicated correction corrections correspondence dash demanded draft drafted embarrassing error errors genuine incomplete pension pensions refusal refusals route routes suspect valid whose certified certify photocopy photocopies original originals applicant applicants joint minimum specimen proof residence salary income checklist documentation witness witnessed actions aloud civil collocation collocations defend definition definitions difficulty document documents drills elderly enquiry enquiries file files negatives odd poles skip skipped confirm confirmed procedure procedures process processes routed shift shifts handover float checklist vault vaults transit transaction transactions code codes band bands appointment appointments banknote banknotes conversion conversions zero zeros worth series motif motifs portrait portraits watermark watermarks counterfeit exchange exchanges relabel label labels labelled priced pricing reprice comparative comparatives calmly reassure reassuring panic panicking comparison comparisons quote quotes quoted quoting source sources rumour rumours owe owed owing pin pins keypad keypads chip chips terminal terminals helpline helplines cancellation cancellations retained retain expiry slot slots insert inserted inserting instruction instructions frightened shoulder shoulders confidential imperative imperatives negative interrupt interrupts interrupting interruption interruptions stolen steal steals repair repairs turn turns busy display displays priority seat seats approximate approximately briefing briefings shutter shutters rota rotas jump jumped jumping rush queueing quantifier quantifiers apology apologies apologise apologised blame blamed blaming advance generous noon suggestion suggestions glad fortnight exception exceptions authorisation authorisations authorise authorised deadline deadlines alternative alternatives favour favours instead sorry regular regulars warm warmth plainly attach attached attaching half halves department departments daily rank ranks court courts waive waived colon colons wallet wallets phone phones message messages confirmation confirmations network networks sender senders recipient recipients reversal reversals agent agents enquiry enquiries forward forwarded history screenshot comfort continuous cousin cousins destination destinations digit digits easily evidence grant granted informed instinct instincts narrate narrated narrates narrating observer observers proves semicolon semicolons whom statement statements mistake mistakes complaint complaints complain complained charge charges charged entry entries duplicate duplicates register registers registered reference references explanation explanations correction corrections correct corrected happen happened happens happening wrongly accuse accused accusing blameless shrug shrugged sigh sighed interrupt apologise apologised apology apologies unexplained itemise itemised past simple ordinary ordinarily admission admissions admit admitted asserted description descriptions describe described foolish handled handle handling metre metres paragraph paragraphs query queried queries simply till tills shift shifts handover handovers checklist checklists logbook briefing briefings quiet safe safes spare recount recounted recounting sequence sequencing unlock unlocked lock locked locking alarm alarms grille grilles tidy tidied overnight underneath pocket pockets honest honesty discrepancy bolt bolts failure failures maintenance shortened stiff'
# Book 3 lexis: the register of one institution writing to another.
DOMAIN = DOMAIN + ' ' + '''applicable application applications approval approvals approve approved bind binds binding central centrally chart charts chase chased chasing clarification clarifications clarify clarified clause clauses closure closures completion completions deputy diagram diagrams financial international investigation investigations investigate investigated licence licences licensed licensing notifiable notify notified notifying omit omitted omission omissions operation operations paginate paginated registration registrations retention retain retained senior seniority software supervise supervised supervision supervisor supervisors supervisory actor actors calendar calendars bundle bundles frequency frequencies evasion evasive hedge hedging arithmetic beyond complication complications discussion discussions forbid forbids forbidden forthcoming fully inconvenience logic logical periodic periodically possibility possibilities sake sought seek seeks questionnaires respondent respondents attestation attestations attest attested annex annexes annexe undertaking undertakings undertake undertakes undertaken disclose discloses disclosed disclosing disclosure disclosures nostro vostro ultimate beneficial screening screen screens screened terminate terminated termination terminations governance framework frameworks enhanced diligence refresh escalate escalated escalation escalations reviewer reviewers reconstruct reconstructs reconstructed interpret interprets interpreted interpretation interpretations contradict contradicts contradiction contradictions dare dared funding fund funds funded hypothetical hypothetically improper improperly institutional institutionally lapse lapses lapsed negotiate negotiates negotiated negotiating negotiation negotiations obligation obligations probe probes probed reasonable reasonably regional region regions rid slippery spite trick tricks verbal verbally mandate mandates concession concessions fallback adjourn adjourned adjournment adjournments deadlock deadlocks ratify ratified ratification initial initialled exclusivity collateral reprice repriced repricing conditional conditionals confidentiality confidential defensible defend defended distinction distinctions formality formalities actual actually behalf circulate circulates circulated circulation concentration concentrated paraphrase paraphrased vague vaguely vagueness'''
# LEXADD: words the band list does not carry but these books legitimately
# use. Appended as each unit is gated, reviewed by hand before it goes in.
DOMAIN = DOMAIN + ' ' + '''
abstain abstained abstains advisory attractive author blurs callability creature creditworthiness defence deferral drily dull emphatic essay exposure exposures inherits modals nil permissible prediction quorate rancour referral security subjunctive supportive tone void
absorb absorbed arose blotter bucket buckets circular commentary currencies currency declare dense drifts duration electronic euro excess execution expired historical inflexible inspection log obeyed optimism pedagogical praised procedural responsibly sum tuned tuning
acceptance altered analysis attendance burden conclusive contest contested contesting contests corridor defensive dependency dependent deserve deserves inaccurate independent inspector insufficient interval intervals objections organisational qualification recurring rostered sensible vendor
additional allotted amber automated conceal credibility criticism default director drifting emphasis expenditure impression integration objection obstructive opposed preference reassurance reflex resolution resolutions uptake variety
decisive
automatically deceive hostile hundredth identical insincere journalist patience provisional
addition
absence commissioned consignment consumption contractor delivery disburses dividend dividends embarrasses inherited instalments kiln maturity recovery risen satisfactory site summarised summarises technicality tolerable tonne tonnes unproven
accountant brackets deleted
adverb adverbs appendix awkward bare caution clicks competent counterfoil fades inconsistent instructional keystroke obstacle persuasion persuasive rehearse seminar vigilance
propped
courier verdict
adopted aid appendices breach cement census commissioning competitor competitors compressed covenant departs envisage flag fog foreclose governorate incorporation opposing recur substitute suspicious weaken
autumn foreseeable tenor
'''  # LEXADD
DOMAIN = DOMAIN.split()

CAST_ROLE = {n: r for n, r in CAST}
CAST_ROLE.update({'Mr Sabbagh': 'a customer', 'Mrs Zahra Amin': 'a customer',
                  'Hanna Daoud': 'a customer', 'Delal Osman': 'relationship officer'})
# The four people who join in Book 3. Only the new names are added here: the
# roles of the people who were already in Books 1 and 2 must not be rewritten
# globally, or Araxi would be labelled head of operations on the cast page of
# the book where she is still a branch operations officer.
CAST_ROLE.update({n: r for n, r in CAST_BY_CODE['B22'] if n not in CAST_ROLE})
for _n, _r in CAST_ROLE.items():
    CAST_LOOK.setdefault(_n, dict(skin='3', hair='black', style='short', tunic='teal'))
    CAST_LOOK[_n]['role'] = _r

ICON_FOR = {
 'the counter': 'tellerwindow', 'counter': 'tellerwindow',
 'the window': 'tellerwindow', 'window': 'tellerwindow',
 'the customer': 'person', 'customer': 'person',
 'the branch': 'door', 'branch': 'door',
 'the name badge': 'badge', 'name badge': 'badge',
 'to greet': 'person', 'greet': 'person',
 'to serve': 'tick', 'serve': 'tick',
 'to help': 'hand', 'help': 'hand',
 'the account': 'openform', 'account': 'openform',
 'to open an account': 'openform', 'open an account': 'openform',
 'the identity card': 'card', 'identity card': 'card',
 'the civil register extract': 'civilextract', 'civil register extract': 'civilextract',
 'the form': 'openform', 'form': 'openform',
 'to sign': 'pen', 'sign': 'pen',
 'the signature': 'signcard', 'signature': 'signcard',
 'the address': 'house', 'address': 'house',
 'cash': 'tillcash', 'the deposit': 'depositslip', 'deposit': 'depositslip',
 'to deposit': 'depositslip', 'the withdrawal': 'atm', 'withdrawal': 'atm',
 'to withdraw': 'atm', 'withdraw': 'atm',
 'the balance': 'balance', 'balance': 'balance',
 'to count': 'counttriangle', 'count': 'counttriangle',
 'the receipt': 'slip2', 'receipt': 'slip2',
 'the banknote': 'banknote', 'banknote': 'banknote',
 'the old note': 'notepair', 'old note': 'notepair',
 'the new note': 'banknote', 'new note': 'banknote',
 'to change money': 'notepair', 'change money': 'notepair',
 'the conversion': 'notepair', 'conversion': 'notepair',
 'the value': 'balance', 'value': 'balance',
 'the denomination': 'banknote', 'denomination': 'banknote',
 'to be worth': 'balance', 'be worth': 'balance',
 'the card': 'bankcard', 'card': 'bankcard',
 'the machine': 'atm', 'machine': 'atm',
 'the pin': 'keypad', 'pin': 'atm',
 'to insert': 'bankcard', 'insert': 'bankcard',
 'to enter': 'atm', 'enter': 'atm',
 'the screen': 'screen', 'screen': 'screen',
 'the slot': 'atm', 'slot': 'atm',
 'to take': 'hand', 'take': 'hand',
 'the queue': 'person', 'the ticket': 'ticketdisplay', 'ticket': 'ticketdisplay',
 'the number': 'ticketdisplay', 'to wait': 'clock', 'wait': 'clock',
 'the turn': 'ticketdisplay', 'turn': 'ticketdisplay',
 'busy': 'person', 'the desk': 'desk', 'desk': 'desk', 'about': 'clock',
 'to be sorry': 'person', 'be sorry': 'person',
 'the rule': 'book', 'rule': 'book',
 'to need': 'form', 'need': 'form',
 'to come back': 'door', 'come back': 'door',
 'tomorrow': 'calendar', 'the manager': 'person', 'manager': 'person',
 'to ask': 'person', 'ask': 'person', 'instead': 'balance',
 'the phone': 'phonewallet', 'phone': 'phonewallet',
 'the wallet': 'phonewallet', 'wallet': 'phonewallet',
 'to send': 'send', 'send': 'send',
 'to receive': 'hand', 'receive': 'hand',
 'the message': 'phonewallet', 'message': 'phonewallet',
 'to add money': 'phonewallet', 'add money': 'phonewallet',
 'to check': 'tick', 'check': 'tick',
 'wrong': 'cross', 'the mistake': 'cross', 'mistake': 'cross',
 'the statement': 'statement', 'statement': 'statement',
 'last week': 'calendar', 'to happen': 'flash', 'happen': 'flash',
 'the complaint': 'form', 'complaint': 'form',
 'to write down': 'pen', 'write down': 'pen',
 'to open the branch': 'door', 'open the branch': 'door',
 'to close': 'door', 'close': 'door',
 'the shift': 'clock', 'shift': 'clock', 'the day': 'calendar',
 'the till': 'tillcash', 'till': 'tillcash',
 'to count the till': 'tillcash', 'count the till': 'tillcash',
 'the key': 'key', 'key': 'key', 'ready': 'tick',
 # grammar mnemonic labels
 'name, then need': 'person', 'ask, write, check back': 'pen',
 'say it, then show it': 'counttriangle',
 'one new for one hundred old': 'notepair',
 'insert, enter, wait, take': 'atm',
 'how many, how long': 'ticketdisplay',
 'cannot — but can': 'balance',
 'now, while you watch': 'clock',
 'what happened, in order': 'flash',
 'open, serve, close': 'door',
 'i can …': 'tick', 'i cannot …': 'cross', 'but i can …': 'tick',
 'there is …': 'tick', 'there are …': 'counttriangle',
 'do you …?': 'book', 'does she …?': 'person',
 'escalate': 'escalladder', 'the officer': 'person', 'compliance': 'kycfolder',
}
