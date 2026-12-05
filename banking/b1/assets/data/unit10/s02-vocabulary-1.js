/* Unit 10 §2 — Vocabulary.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u10-s02', {
  book: { source: 'Banking B1', ref: 'Unit 10 · Part 1 · Vocabulary', part: '1', section: '2',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 1 · Vocabulary', title: 'Part 1 · Vocabulary' },
  objective: 'By the end of Part 1 you can use this unit\'s corporate-banking words '
  + 'correctly, name what a business customer needs that a personal one '
  + 'does not, and write about a business account using at least five of '
  + 'the words.',
  cards: [
    {
      id: 'c1',
      ref: '1A',
      bookRef: 'Unit 10 · 1A',
      visual: { spot: 'letter-of-credit' },
      type: 'dragmatch',
      title: 'Match the term to the meaning',
      instruction: 'Match each business-banking word (1–8) to the correct meaning (a–i). '
  + 'One meaning is extra.<br>Pronunciation — word stress. Say these '
  + 'words: IN·voice, PAY·roll, fa·CI·li·ty, sup·PLI·er.',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) a bank account for a company' },
      { id: 'm-b', label: 'b) a bill asking a customer to pay' },
      { id: 'm-c', label: 'c) the money a company pays its staff' },
      { id: 'm-d', label: 'd) money coming in and going out of a business' },
      { id: 'm-e', label: 'e) an arrangement to borrow up to a limit' },
      { id: 'm-f', label: 'f) a company that sells goods to a business' },
      { id: 'm-g', label: 'g) a bank promise to pay a seller when documents are shown' },
      { id: 'm-h', label: 'h) one bank contact who knows the business' },
      { id: 'm-i', label: 'i) a card used only inside one country (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'Business account', accept: 'm-a',
          why: '<b>Business account</b> &mdash; a bank account for a company' },
      { id: 't2', num: 2, label: 'Invoice', accept: 'm-b',
          why: '<b>Invoice</b> &mdash; a bill asking a customer to pay' },
      { id: 't3', num: 3, label: 'Payroll', accept: 'm-c',
          why: '<b>Payroll</b> &mdash; the money a company pays its staff' },
      { id: 't4', num: 4, label: 'Cash flow', accept: 'm-d',
          why: '<b>Cash flow</b> &mdash; money coming in and going out of a business' },
      { id: 't5', num: 5, label: 'Facility', accept: 'm-e',
          why: '<b>Facility</b> &mdash; an arrangement to borrow up to a limit' },
      { id: 't6', num: 6, label: 'Supplier', accept: 'm-f',
          why: '<b>Supplier</b> &mdash; a company that sells goods to a business' },
      { id: 't7', num: 7, label: 'Letter of credit', accept: 'm-g',
          why: '<b>Letter of credit</b> &mdash; a bank promise to pay a seller when '
              + 'documents are shown' },
      { id: 't8', num: 8, label: 'Relationship manager', accept: 'm-h',
          why: '<b>Relationship manager</b> &mdash; one bank contact who knows the business' }]
    },
    {
      id: 'c2',
      ref: '1B',
      bookRef: 'Unit 10 · 1B',
      type: 'cloze',
      title: 'Sort the words',
      instruction: 'Put each word from 1A into the correct group.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Money coming in: [[1]]'
        + '<br>'
        + '2. Money going out: [[2]]'
        + '<br>'
        + '3. The bank’s part: [[3]]'
        + '</div>',
      answers: {
        '1': ['invoice, cash flow',
  'cash flow, invoice'],
        '2': ['payroll, supplier',
  'supplier, payroll'],
        '3': ['business account, facility, letter of credit, relationship manager',
  'business account, facility, relationship manager, letter of credit',
  'business account, letter of credit, facility, relationship manager',
  'business account, letter of credit, relationship manager, facility',
  'business account, relationship manager, facility, letter of credit',
  'business account, relationship manager, letter of credit, facility',
  'facility, business account, letter of credit, relationship manager',
  'facility, business account, relationship manager, letter of credit',
  'facility, letter of credit, business account, relationship manager',
  'facility, letter of credit, relationship manager, business account',
  'facility, relationship manager, business account, letter of credit',
  'facility, relationship manager, letter of credit, business account',
  'letter of credit, business account, facility, relationship manager',
  'letter of credit, business account, relationship manager, facility',
  'letter of credit, facility, business account, relationship manager',
  'letter of credit, facility, relationship manager, business account',
  'letter of credit, relationship manager, business account, facility',
  'letter of credit, relationship manager, facility, business account',
  'relationship manager, business account, facility, letter of credit',
  'relationship manager, business account, letter of credit, facility',
  'relationship manager, facility, business account, letter of credit',
  'relationship manager, facility, letter of credit, business account',
  'relationship manager, letter of credit, business account, facility',
  'relationship manager, letter of credit, facility, business account']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>invoice, cash flow</b>.',
        '2': '<b>payroll, supplier</b>.',
        '3': '<b>business account, facility, letter of credit, relationship manager</b>.'
      }
    },
    {
      id: 'c3',
      ref: '1C',
      bookRef: 'Unit 10 · 1C',
      type: 'cloze',
      title: 'Complete the sentences',
      instruction: 'Complete the sentences with the correct word.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. We run the [[1]] on the 25th of every month.'
        + '<br>'
        + '2. The customer has asked for a [[2]] of fifty thousand.'
        + '<br>'
        + '3. Three of her [[3]] are now [[4]] by more than sixty days.'
        + '<br>'
        + '4. A letter of [[5]] is used when the buyer and the seller are in '
            + 'different countries.'
        + '<br>'
        + '5. Her [[6]] is good in summer but weak in January.'
        + '<br>'
        + '6. We pay our main [[7]] in another currency.'
        + '</div>',
      answers: {
        '1': ['payroll'],
        '2': ['facility'],
        '3': ['invoices',
  'invoice'],
        '4': ['overdue'],
        '5': ['credit'],
        '6': ['cash flow'],
        '7': ['supplier']
      },
      bank: ['cash flow',
      'credit',
      'facility',
      'invoice',
      'limit',
      'overdue',
      'payroll',
      'supplier',
      'trade'],
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>payroll</b>.',
        '2': '<b>facility</b>.',
        '3': '<b>invoices</b>.',
        '4': '<b>overdue</b>.',
        '5': '<b>credit</b>.',
        '6': '<b>cash flow</b>.',
        '7': '<b>supplier</b>.'
      }
    }
  ]
});
