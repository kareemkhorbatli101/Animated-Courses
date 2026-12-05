/* Unit 2 §2 — Vocabulary.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u2-s02', {
  book: { source: 'Banking B1', ref: 'Unit 2 · Part 1 · Vocabulary', part: '1', section: '2',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 1 · Vocabulary', title: 'Part 1 · Vocabulary' },
  objective: 'By the end of Part 1 you can use this unit\'s polite service phrases, '
  + 'sort them by what they do, rewrite a blunt sentence as a professional '
  + 'one, and write about a good service moment using at least five of the '
  + 'words.',
  cards: [
    {
      id: 'c1',
      ref: '1A',
      bookRef: 'Unit 2 · 1A',
      visual: { spot: 'queue' },
      type: 'dragmatch',
      title: 'Match the phrase to the situation',
      instruction: 'Match each polite phrase (1–6) to the situation where a banker uses '
  + 'it (a–g). One is extra.<br>Pronunciation — word stress. Say these '
  + 'words: as·SIST, con·FIRM, VE·ri·fy, in·QUI·ry.',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) greeting a new customer' },
      { id: 'm-b', label: 'b) verifying the customer’s identity' },
      { id: 'm-c', label: 'c) explaining the next step' },
      { id: 'm-d', label: 'd) offering the customer a choice' },
      { id: 'm-e', label: 'e) checking that information is correct' },
      { id: 'm-f', label: 'f) ending the conversation politely' },
      { id: 'm-g', label: 'g) asking the customer to wait (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“How can I help you today?”', accept: 'm-a',
          why: '<b>“How can I help you today?”</b> &mdash; greeting a new customer' },
      { id: 't2', num: 2, label: '“May I see your ID, please?”', accept: 'm-b',
          why: '<b>“May I see your ID, please?”</b> &mdash; verifying the customer’s '
              + 'identity' },
      { id: 't3', num: 3, label: '“You’ll need to fill out this form.”', accept: 'm-c',
          why: '<b>“You’ll need to fill out this form.”</b> &mdash; explaining the next step' },
      { id: 't4', num: 4, label: '“Would you like a receipt?”', accept: 'm-d',
          why: '<b>“Would you like a receipt?”</b> &mdash; offering the customer a choice' },
      { id: 't5', num: 5, label: '“Could you confirm your address?”', accept: 'm-e',
          why: '<b>“Could you confirm your address?”</b> &mdash; checking that '
              + 'information is correct' },
      { id: 't6', num: 6, label: '“I’m sorry, that service is not available.”', accept: 'm-f',
          why: '<b>“I’m sorry, that service is not available.”</b> &mdash; ending the '
              + 'conversation politely' }]
    },
    {
      id: 'c2',
      ref: '1B',
      bookRef: 'Unit 2 · 1B',
      type: 'cloze',
      title: 'Sort the phrases by function',
      instruction: 'Put each phrase from 1A into the correct group.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Offering help: [[1]]'
        + '<br>'
        + '2. Requesting information: [[2]]'
        + '<br>'
        + '3. Explaining a step: [[3]]'
        + '</div>',
      answers: {
        '1': ['How can I help you today?, Would you like a receipt?',
  'Would you like a receipt?, How can I help you today?'],
        '2': ['May I see your ID?, Could you confirm your address?',
  'Could you confirm your address?, May I see your ID?'],
        '3': ['You’ll need to fill out this form.']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>How can I help you today?, Would you like a receipt?</b>.',
        '2': '<b>May I see your ID?, Could you confirm your address?</b>.',
        '3': '<b>You’ll need to fill out this form.</b>.'
      }
    },
    {
      id: 'c3',
      ref: '1C',
      bookRef: 'Unit 2 · 1C',
      type: 'cloze',
      title: 'Complete the bank dialogue',
      instruction: 'Complete the dialogue with the correct word.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Customer: I’d like to open a new [[1]], please.'
        + '<br>'
        + '2. Banker: Certainly. First, may I see your [[2]]? I need it to '
            + 'verify your identity.'
        + '<br>'
        + '3. Banker: Thank you. I just need to [[3]] your details.'
        + '<br>'
        + '4. Banker: The [[4]] is simple. Please complete this application [[5]].'
        + '<br>'
        + '5. Banker: Would you like to make your first [[6]], such as a '
            + 'deposit, today?'
        + '</div>',
      answers: {
        '1': ['account'],
        '2': ['ID'],
        '3': ['confirm'],
        '4': ['procedure'],
        '5': ['form'],
        '6': ['transaction']
      },
      bank: ['ID',
      'account',
      'assist',
      'confirm',
      'form',
      'procedure',
      'transaction',
      'verify'],
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>account</b>.',
        '2': '<b>ID</b>.',
        '3': '<b>confirm</b>.',
        '4': '<b>procedure</b>.',
        '5': '<b>form</b>.',
        '6': '<b>transaction</b>.'
      }
    }
  ]
});
