/* Unit 4 §2 — Vocabulary.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u4-s02', {
  book: { source: 'Banking B1', ref: 'Unit 4 · Part 1 · Vocabulary', part: '1', section: '2',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 1 · Vocabulary', title: 'Part 1 · Vocabulary' },
  objective: 'By the end of Part 1 you can use this unit\'s product words '
  + 'correctly, tell one account type from another, and write about a '
  + 'product using at least five of the words.',
  cards: [
    {
      id: 'c1',
      ref: '1A',
      bookRef: 'Unit 4 · 1A',
      visual: { spot: 'bank-card' },
      type: 'dragmatch',
      title: 'Match the product to the definition',
      instruction: 'Match each product (1–8) to the correct definition (a–i). One '
  + 'definition is extra.<br>Pronunciation — word stress. Say these words: '
  + 'MORT·gage, O·ver·draft, de·PO·sit, in·TE·rest, in·STAL·ment.',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) money you keep and do not spend every day' },
      { id: 'm-b', label: 'b) an account for everyday payments and bills' },
      { id: 'm-c', label: 'c) money locked away for a fixed time at a fixed rate' },
      { id: 'm-d', label: 'd) a card that spends your own money' },
      { id: 'm-e', label: 'e) a card that spends the bank’s money, repaid later' },
      { id: 'm-f', label: 'f) money you borrow and repay in monthly amounts' },
      { id: 'm-g', label: 'g) a long loan to buy a property' },
      { id: 'm-h', label: 'h) permission to go below zero on a current account' },
      { id: 'm-i', label: 'i) a charge for sending money abroad (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'Current account', accept: 'm-b',
          why: '<b>Current account</b> &mdash; an account for everyday payments and bills' },
      { id: 't2', num: 2, label: 'Savings account', accept: 'm-a',
          why: '<b>Savings account</b> &mdash; money you keep and do not spend every day' },
      { id: 't3', num: 3, label: 'Fixed deposit', accept: 'm-c',
          why: '<b>Fixed deposit</b> &mdash; money locked away for a fixed time at a '
              + 'fixed rate' },
      { id: 't4', num: 4, label: 'Debit card', accept: 'm-d',
          why: '<b>Debit card</b> &mdash; a card that spends your own money' },
      { id: 't5', num: 5, label: 'Credit card', accept: 'm-e',
          why: '<b>Credit card</b> &mdash; a card that spends the bank’s money, repaid later' },
      { id: 't6', num: 6, label: 'Personal loan', accept: 'm-f',
          why: '<b>Personal loan</b> &mdash; money you borrow and repay in monthly amounts' },
      { id: 't7', num: 7, label: 'Mortgage', accept: 'm-g',
          why: '<b>Mortgage</b> &mdash; a long loan to buy a property' },
      { id: 't8', num: 8, label: 'Overdraft', accept: 'm-h',
          why: '<b>Overdraft</b> &mdash; permission to go below zero on a current account' }]
    },
    {
      id: 'c2',
      ref: '1B',
      bookRef: 'Unit 4 · 1B',
      type: 'cloze',
      title: 'Sort the products',
      instruction: 'Put each product from 1A into the correct group.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. For keeping money: [[1]]'
        + '<br>'
        + '2. For spending money: [[2]]'
        + '<br>'
        + '3. For borrowing money: [[3]]'
        + '</div>',
      answers: {
        '1': ['savings account, fixed deposit',
  'fixed deposit, savings account'],
        '2': ['current account, debit card',
  'debit card, current account'],
        '3': ['credit card, personal loan, mortgage, overdraft',
  'credit card, personal loan, overdraft, mortgage',
  'credit card, mortgage, personal loan, overdraft',
  'credit card, mortgage, overdraft, personal loan',
  'credit card, overdraft, personal loan, mortgage',
  'credit card, overdraft, mortgage, personal loan',
  'personal loan, credit card, mortgage, overdraft',
  'personal loan, credit card, overdraft, mortgage',
  'personal loan, mortgage, credit card, overdraft',
  'personal loan, mortgage, overdraft, credit card',
  'personal loan, overdraft, credit card, mortgage',
  'personal loan, overdraft, mortgage, credit card',
  'mortgage, credit card, personal loan, overdraft',
  'mortgage, credit card, overdraft, personal loan',
  'mortgage, personal loan, credit card, overdraft',
  'mortgage, personal loan, overdraft, credit card',
  'mortgage, overdraft, credit card, personal loan',
  'mortgage, overdraft, personal loan, credit card',
  'overdraft, credit card, personal loan, mortgage',
  'overdraft, credit card, mortgage, personal loan',
  'overdraft, personal loan, credit card, mortgage',
  'overdraft, personal loan, mortgage, credit card',
  'overdraft, mortgage, credit card, personal loan',
  'overdraft, mortgage, personal loan, credit card']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>savings account, fixed deposit</b>.',
        '2': '<b>current account, debit card</b>.',
        '3': '<b>credit card, personal loan, mortgage, overdraft</b>.'
      }
    },
    {
      id: 'c3',
      ref: '1C',
      bookRef: 'Unit 4 · 1C',
      type: 'cloze',
      title: 'Complete the sentences',
      instruction: 'Complete the sentences with the correct word.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Our savings account pays a higher [[1]] than our current account.'
        + '<br>'
        + '2. There is no monthly [[2]] on a student account.'
        + '<br>'
        + '3. You repay a personal loan in equal monthly [[3]].'
        + '<br>'
        + '4. A fixed deposit has a [[4]] of one, two or three years.'
        + '<br>'
        + '5. Your credit card has a [[5]] of 2,000.'
        + '<br>'
        + '6. You can [[6]] for a loan online or at the branch.'
        + '</div>',
      answers: {
        '1': ['rate'],
        '2': ['fee'],
        '3': ['instalments',
  'instalment'],
        '4': ['term'],
        '5': ['limit'],
        '6': ['apply']
      },
      bank: ['apply',
      'balance',
      'fee',
      'instalment',
      'interest',
      'limit',
      'rate',
      'repay',
      'term'],
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>rate</b>.',
        '2': '<b>fee</b>.',
        '3': '<b>instalments</b>.',
        '4': '<b>term</b>.',
        '5': '<b>limit</b>.',
        '6': '<b>apply</b>.'
      }
    }
  ]
});
