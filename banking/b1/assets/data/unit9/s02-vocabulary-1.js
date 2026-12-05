/* Unit 9 §2 — Vocabulary.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u9-s02', {
  book: { source: 'Banking B1', ref: 'Unit 9 · Part 1 · Vocabulary', part: '1', section: '2',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 1 · Vocabulary', title: 'Part 1 · Vocabulary' },
  objective: 'By the end of Part 1 you can use this unit\'s saving and investing '
  + 'words correctly, tell a saving product from an investment one, and '
  + 'write about a saving goal using at least five of the words.',
  cards: [
    {
      id: 'c1',
      ref: '1A',
      bookRef: 'Unit 9 · 1A',
      visual: { spot: 'savings-goal' },
      type: 'dragmatch',
      title: 'Match the term to the meaning',
      instruction: 'Match each saving word (1–8) to the correct meaning (a–i). One '
  + 'meaning is extra.<br>Pronunciation — word stress. Say these words: '
  + 'IN·te·rest, in·VEST·ment, in·FLA·tion, e·MER·gen·cy.',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) what the bank pays you for keeping your money' },
      { id: 'm-b', label: 'b) interest paid on your interest as well as on your savings' },
      { id: 'm-c', label: 'c) money kept for something unexpected' },
      { id: 'm-d', label: 'd) the amount you are saving towards' },
      { id: 'm-e', label: 'e) the chance that the value can fall' },
      { id: 'm-f', label: 'f) what your money earns' },
      { id: 'm-g', label: 'g) money put into something that may grow or fall' },
      { id: 'm-h', label: 'h) the way prices rise over time' },
      { id: 'm-i', label: 'i) a charge for sending money abroad (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'Interest', accept: 'm-a',
          why: '<b>Interest</b> &mdash; what the bank pays you for keeping your money' },
      { id: 't2', num: 2, label: 'Compound interest', accept: 'm-b',
          why: '<b>Compound interest</b> &mdash; interest paid on your interest as '
              + 'well as on your savings' },
      { id: 't3', num: 3, label: 'Emergency fund', accept: 'm-c',
          why: '<b>Emergency fund</b> &mdash; money kept for something unexpected' },
      { id: 't4', num: 4, label: 'Goal', accept: 'm-d',
          why: '<b>Goal</b> &mdash; the amount you are saving towards' },
      { id: 't5', num: 5, label: 'Risk', accept: 'm-e',
          why: '<b>Risk</b> &mdash; the chance that the value can fall' },
      { id: 't6', num: 6, label: 'Return', accept: 'm-f',
          why: '<b>Return</b> &mdash; what your money earns' },
      { id: 't7', num: 7, label: 'Investment', accept: 'm-g',
          why: '<b>Investment</b> &mdash; money put into something that may grow or fall' },
      { id: 't8', num: 8, label: 'Inflation', accept: 'm-h',
          why: '<b>Inflation</b> &mdash; the way prices rise over time' }]
    },
    {
      id: 'c2',
      ref: '1B',
      bookRef: 'Unit 9 · 1B',
      type: 'cloze',
      title: 'Sort the words',
      instruction: 'Put each word from 1A into the correct group.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. About saving: [[1]]'
        + '<br>'
        + '2. About investing: [[2]]'
        + '<br>'
        + '3. About the money losing value: [[3]]'
        + '</div>',
      answers: {
        '1': ['interest, compound interest, emergency fund, goal',
  'interest, compound interest, goal, emergency fund',
  'interest, emergency fund, compound interest, goal',
  'interest, emergency fund, goal, compound interest',
  'interest, goal, compound interest, emergency fund',
  'interest, goal, emergency fund, compound interest',
  'compound interest, interest, emergency fund, goal',
  'compound interest, interest, goal, emergency fund',
  'compound interest, emergency fund, interest, goal',
  'compound interest, emergency fund, goal, interest',
  'compound interest, goal, interest, emergency fund',
  'compound interest, goal, emergency fund, interest',
  'emergency fund, interest, compound interest, goal',
  'emergency fund, interest, goal, compound interest',
  'emergency fund, compound interest, interest, goal',
  'emergency fund, compound interest, goal, interest',
  'emergency fund, goal, interest, compound interest',
  'emergency fund, goal, compound interest, interest',
  'goal, interest, compound interest, emergency fund',
  'goal, interest, emergency fund, compound interest',
  'goal, compound interest, interest, emergency fund',
  'goal, compound interest, emergency fund, interest',
  'goal, emergency fund, interest, compound interest',
  'goal, emergency fund, compound interest, interest'],
        '2': ['risk, return, investment',
  'risk, investment, return',
  'return, risk, investment',
  'return, investment, risk',
  'investment, risk, return',
  'investment, return, risk'],
        '3': ['inflation']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>interest, compound interest, emergency fund, goal</b>.',
        '2': '<b>risk, return, investment</b>.',
        '3': '<b>inflation</b>.'
      }
    },
    {
      id: 'c3',
      ref: '1C',
      bookRef: 'Unit 9 · 1C',
      type: 'cloze',
      title: 'Complete the sentences',
      instruction: 'Complete the sentences with the correct word.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Her [[1]] is six thousand by next December.'
        + '<br>'
        + '2. We suggest keeping three months’ expenses as an [[2]] fund.'
        + '<br>'
        + '3. A savings account has almost no [[3]], but the [[4]] is small.'
        + '<br>'
        + '4. [[5]] interest means you earn interest on your interest.'
        + '<br>'
        + '5. If prices rise faster than your interest, [[6]] is taking the difference.'
        + '<br>'
        + '6. A [[7]] transfer on payday is the easiest way to save.'
        + '</div>',
      answers: {
        '1': ['goal'],
        '2': ['emergency'],
        '3': ['risk'],
        '4': ['return'],
        '5': ['compound'],
        '6': ['inflation'],
        '7': ['monthly']
      },
      bank: ['compound',
      'emergency',
      'goal',
      'inflation',
      'interest',
      'monthly',
      'regular',
      'return',
      'risk'],
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>goal</b>.',
        '2': '<b>emergency</b>.',
        '3': '<b>risk</b>.',
        '4': '<b>return</b>.',
        '5': '<b>compound</b>.',
        '6': '<b>inflation</b>.',
        '7': '<b>monthly</b>.'
      }
    }
  ]
});
