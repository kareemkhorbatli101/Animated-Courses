/* Unit 8 §2 — Vocabulary.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u8-s02', {
  book: { source: 'Banking B1', ref: 'Unit 8 · Part 1 · Vocabulary', part: '1', section: '2',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 1 · Vocabulary', title: 'Part 1 · Vocabulary' },
  objective: 'By the end of Part 1 you can use this unit\'s compliance words '
  + 'correctly, distinguish an identity check from a source-of-funds '
  + 'check, and write about a procedure using at least five of the words.',
  cards: [
    {
      id: 'c1',
      ref: '1A',
      bookRef: 'Unit 8 · 1A',
      visual: { spot: 'kyc-check' },
      type: 'dragmatch',
      title: 'Match the term to the meaning',
      instruction: 'Match each compliance word (1–8) to the correct meaning (a–i). One '
  + 'meaning is extra.<br>Pronunciation — word stress. Say these words: '
  + 'com·PLI·ance, LAUN·der·ing, SANC·tions, re·gu·LA·tion.',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) following the rules that apply to the bank' },
      { id: 'm-b', label: 'b) knowing who your customer really is' },
      { id: 'm-c', label: 'c) stopping criminal money entering the system' },
      { id: 'm-d', label: 'd) checking a name against official lists' },
      { id: 'm-e', label: 'e) the careful checking the bank must do' },
      { id: 'm-f', label: 'f) to pass something to a more senior person' },
      { id: 'm-g', label: 'g) storing documents for the required period' },
      { id: 'm-h', label: 'h) the body that supervises banks in a country' },
      { id: 'm-i', label: 'i) the money left in an account (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'Compliance', accept: 'm-a',
          why: '<b>Compliance</b> &mdash; following the rules that apply to the bank' },
      { id: 't2', num: 2, label: 'KYC', accept: 'm-b',
          why: '<b>KYC</b> &mdash; knowing who your customer really is' },
      { id: 't3', num: 3, label: 'Anti-money-laundering', accept: 'm-c',
          why: '<b>Anti-money-laundering</b> &mdash; stopping criminal money entering '
              + 'the system' },
      { id: 't4', num: 4, label: 'Sanctions screening', accept: 'm-d',
          why: '<b>Sanctions screening</b> &mdash; checking a name against official lists' },
      { id: 't5', num: 5, label: 'Due diligence', accept: 'm-e',
          why: '<b>Due diligence</b> &mdash; the careful checking the bank must do' },
      { id: 't6', num: 6, label: 'To escalate', accept: 'm-f',
          why: '<b>To escalate</b> &mdash; to pass something to a more senior person' },
      { id: 't7', num: 7, label: 'Record keeping', accept: 'm-g',
          why: '<b>Record keeping</b> &mdash; storing documents for the required period' },
      { id: 't8', num: 8, label: 'Regulator', accept: 'm-h',
          why: '<b>Regulator</b> &mdash; the body that supervises banks in a country' }]
    },
    {
      id: 'c2',
      ref: '1B',
      bookRef: 'Unit 8 · 1B',
      type: 'cloze',
      title: 'Sort the words',
      instruction: 'Put each word from 1A into the correct group.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Before you open an account: [[1]]'
        + '<br>'
        + '2. Every day at the counter: [[2]]'
        + '<br>'
        + '3. After the transaction: [[3]]'
        + '</div>',
      answers: {
        '1': ['KYC, due diligence, sanctions screening',
  'KYC, sanctions screening, due diligence',
  'due diligence, KYC, sanctions screening',
  'due diligence, sanctions screening, KYC',
  'sanctions screening, KYC, due diligence',
  'sanctions screening, due diligence, KYC'],
        '2': ['compliance, escalate',
  'escalate, compliance'],
        '3': ['record keeping, regulator',
  'regulator, record keeping']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>KYC, due diligence, sanctions screening</b>.',
        '2': '<b>compliance, escalate</b>.',
        '3': '<b>record keeping, regulator</b>.'
      }
    },
    {
      id: 'c3',
      ref: '1C',
      bookRef: 'Unit 8 · 1C',
      type: 'cloze',
      title: 'Complete the sentences',
      instruction: 'Complete the sentences with the correct word.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Every name is checked by sanctions [[1]] before a transfer leaves.'
        + '<br>'
        + '2. Please [[2]] anything [[3]] to the compliance officer.'
        + '<br>'
        + '3. We must keep the [[4]] for at least five years.'
        + '<br>'
        + '4. Above the reporting [[5]], a form must be completed.'
        + '<br>'
        + '5. The [[6]] can ask to see any file at any time.'
        + '<br>'
        + '6. For a large cash deposit, we must ask about the [[7]] of the funds.'
        + '</div>',
      answers: {
        '1': ['screening'],
        '2': ['escalate'],
        '3': ['unusual'],
        '4': ['records'],
        '5': ['threshold'],
        '6': ['regulator'],
        '7': ['source']
      },
      bank: ['compliance',
      'escalate',
      'identity',
      'records',
      'regulator',
      'screening',
      'source',
      'threshold',
      'unusual'],
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>screening</b>.',
        '2': '<b>escalate</b>.',
        '3': '<b>unusual</b>.',
        '4': '<b>records</b>.',
        '5': '<b>threshold</b>.',
        '6': '<b>regulator</b>.',
        '7': '<b>source</b>.'
      }
    }
  ]
});
