/* Unit 3 §2 — Vocabulary.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u3-s02', {
  book: { source: 'Banking B1', ref: 'Unit 3 · Part 1 · Vocabulary', part: '1', section: '2',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 1 · Vocabulary', title: 'Part 1 · Vocabulary' },
  objective: 'By the end of Part 1 you can use this unit\'s transaction words '
  + 'correctly, sort them into what money comes in and what goes out, '
  + 'complete a counter sentence with the right one, and pair the verbs '
  + 'and nouns that go together.',
  cards: [
    {
      id: 'c1',
      ref: '1A',
      bookRef: 'Unit 3 · 1A',
      visual: { spot: 'bank-counter' },
      type: 'dragmatch',
      title: 'Match the term to the meaning',
      instruction: 'Match each transaction word (1–7) to the correct meaning (a–h). One '
  + 'meaning is extra.<br>Pronunciation — word stress. Say these words: '
  + 'de·PO·sit, with·DRAW·al, TRANS·fer (noun), trans·FER (verb), '
  + 'BA·lance.',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) money taken out of an account' },
      { id: 'm-b', label: 'b) money paid into an account' },
      { id: 'm-c', label: 'c) money moved from one account to another' },
      { id: 'm-d', label: 'd) the money in an account at this moment' },
      { id: 'm-e', label: 'e) a list of all the transactions on an account' },
      { id: 'm-f', label: 'f) the same payment, sent again and again' },
      { id: 'm-g', label: 'g) permission for a company to collect a payment' },
      { id: 'm-h', label: 'h) a fee the bank charges for a service (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'Deposit', accept: 'm-b',
          why: '<b>Deposit</b> &mdash; money paid into an account' },
      { id: 't2', num: 2, label: 'Withdrawal', accept: 'm-a',
          why: '<b>Withdrawal</b> &mdash; money taken out of an account' },
      { id: 't3', num: 3, label: 'Transfer', accept: 'm-c',
          why: '<b>Transfer</b> &mdash; money moved from one account to another' },
      { id: 't4', num: 4, label: 'Balance', accept: 'm-d',
          why: '<b>Balance</b> &mdash; the money in an account at this moment' },
      { id: 't5', num: 5, label: 'Statement', accept: 'm-e',
          why: '<b>Statement</b> &mdash; a list of all the transactions on an account' },
      { id: 't6', num: 6, label: 'Standing order', accept: 'm-f',
          why: '<b>Standing order</b> &mdash; the same payment, sent again and again' },
      { id: 't7', num: 7, label: 'Direct debit', accept: 'm-g',
          why: '<b>Direct debit</b> &mdash; permission for a company to collect a payment' }]
    },
    {
      id: 'c2',
      ref: '1B',
      bookRef: 'Unit 3 · 1B',
      type: 'cloze',
      title: 'Sort the transactions',
      instruction: 'Put each word from 1A into the correct group.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Money in: [[1]]'
        + '<br>'
        + '2. Money out: [[2]]'
        + '<br>'
        + '3. Information only: [[3]]'
        + '</div>',
      answers: {
        '1': ['deposit'],
        '2': ['withdrawal, standing order, direct debit',
  'withdrawal, direct debit, standing order',
  'standing order, withdrawal, direct debit',
  'standing order, direct debit, withdrawal',
  'direct debit, withdrawal, standing order',
  'direct debit, standing order, withdrawal'],
        '3': ['balance, statement',
  'statement, balance']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>deposit</b>.',
        '2': '<b>withdrawal, standing order, direct debit</b>.',
        '3': '<b>balance, statement</b>.'
      }
    },
    {
      id: 'c3',
      ref: '1C',
      bookRef: 'Unit 3 · 1C',
      type: 'cloze',
      title: 'Complete the sentences',
      instruction: 'Complete the sentences with the correct word.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. I would like to [[1]] 200 in cash, please.'
        + '<br>'
        + '2. Could you check the [[2]] on my current account?'
        + '<br>'
        + '3. The daily [[3]] at the machine is 500.'
        + '<br>'
        + '4. I want to [[4]] this money into my savings account.'
        + '<br>'
        + '5. Please send me a [[5]] for the last three months.'
        + '<br>'
        + '6. There is a small [[6]] for an international transfer.'
        + '</div>',
      answers: {
        '1': ['withdraw'],
        '2': ['balance'],
        '3': ['limit'],
        '4': ['deposit'],
        '5': ['statement'],
        '6': ['fee']
      },
      bank: ['balance',
      'currency',
      'deposit',
      'fee',
      'limit',
      'receipt',
      'statement',
      'transfer',
      'withdraw'],
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>withdraw</b>.',
        '2': '<b>balance</b>.',
        '3': '<b>limit</b>.',
        '4': '<b>deposit</b>.',
        '5': '<b>statement</b>.',
        '6': '<b>fee</b>.'
      }
    }
  ]
});
