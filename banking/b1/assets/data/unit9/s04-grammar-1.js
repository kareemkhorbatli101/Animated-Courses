/* Unit 9 §4 — Grammar — Present Perfect and Past Simple.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u9-s04', {
  book: { source: 'Banking B1', ref: 'Unit 9 · Part 2 · Grammar — Present Perfect and Past Simple', part: '2', section: '4',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 2 · Grammar — Present Perfect and Past Simple', title: 'Part 2 · Grammar — Present Perfect and Past Simple' },
  objective: 'By the end of Part 2 you can tell what a customer has done from what '
  + 'they did, choose present perfect or past simple correctly, correct '
  + 'the commonest mistake, and ask about a customer\'s saving history in '
  + 'both.',
  cards: [
    {
      id: 'c1',
      ref: '2A',
      bookRef: 'Unit 9 · 2A',
      visual: { spot: 'savings-goal' },
      type: 'scene',
      scene: 'u9-dlg-2a',
      title: 'Notice the grammar — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Johanna:</b> How long have you been saving?',
          say: 'How long have you been saving?',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> I opened the account in March, so about eight months.',
          say: 'I opened the account in March, so about eight months.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> And how much have you saved so far?',
          say: 'And how much have you saved so far?',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> Two thousand. I added three hundred last month, '
  + 'which was a good month.',
          say: 'Two thousand. I added three hundred last month, which was a good month.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> You have done better than you think.',
          say: 'You have done better than you think.',
          role: 'johanna',
          who: 'Johanna'
        }]
    },
      doneLabel: 'I have listened'
    },
    {
      id: 'c2',
      ref: '2A',
      bookRef: 'Unit 9 · 2A',
      type: 'cloze',
      title: 'Notice the grammar',
      instruction: 'Read the short dialogue. Underline the present perfect and the past '
  + 'simple. Which one gives a finished time?<br>Remember: a finished time '
  + 'word — yesterday, last month, in March, in 2023 — takes the past '
  + 'simple. so far, already, yet, ever and since take the present '
  + 'perfect.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. “I opened the account in March” — why the past simple? [[1]]'
        + '<br>'
        + '2. “How much have you saved so far?” — is the saving finished? [[2]]'
        + '<br>'
        + '3. “I added three hundred last month” — finished or continuing? [[3]]'
        + '</div>',
      answers: {
        '1': ['March is a finished time',
  'it is a finished time',
  'finished time',
  'because March is finished',
  'the time is finished'],
        '2': ['no',
  'it is not finished',
  'not finished',
  'it continues',
  'no it is not'],
        '3': ['finished']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>March is a finished time, it '
          + 'is a finished time, finished time</b>. A finished time word takes the '
          + 'past simple.',
        '2': '<b>no</b>.',
        '3': '<b>finished</b>.'
      }
    },
    {
      id: 'c3',
      ref: '2B',
      bookRef: 'Unit 9 · 2B',
      type: 'cloze',
      title: 'Controlled practice (which tense?)',
      instruction: 'Write the correct form of the verb in brackets.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. She [[1]] (open) the account last March.'
        + '<br>'
        + '2. We [[2]] (not reach) the goal yet.'
        + '<br>'
        + '3. How much [[3]] you [[4]] (put) aside this year?'
        + '<br>'
        + '4. He [[5]] (add) three hundred last month.'
        + '<br>'
        + '5. I [[6]] (save) for this since January.'
        + '<br>'
        + '6. They [[7]] (never invest) in anything before.'
        + '</div>',
      answers: {
        '1': ['opened'],
        '2': ['have not reached',
  'haven\'t reached',
  'haven’t reached'],
        '3': ['have'],
        '4': ['put'],
        '5': ['added'],
        '6': ['have saved',
  'have been saving'],
        '7': ['have never invested']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>opened</b>.',
        '2': '<b>have not reached</b>.',
        '3': '<b>have</b>.',
        '4': '<b>put</b>.',
        '5': '<b>added</b>.',
        '6': '<b>have saved</b>.',
        '7': '<b>have never invested</b>.'
      }
    },
    {
      id: 'c4',
      ref: '2C',
      bookRef: 'Unit 9 · 2C',
      type: 'editor',
      title: 'Error correction',
      instruction: 'Find and correct the mistake in each sentence.',
      write: true,
      items: [{ wrong: 'She has reached her goal last week.',
          accept: ['She has reached her goal last week.'],
          why: '' },
      { wrong: 'I save since January.',
          accept: ['I save since January.'],
          why: '' },
      { wrong: 'We didn’t reached the target yet.',
          accept: ['We didn’t reached the target yet.'],
          why: '' },
      { wrong: 'How long do you save for this?',
          accept: ['How long do you save for this?'],
          why: '' },
      { wrong: 'He has added three hundred yesterday.',
          accept: ['He has added three hundred yesterday.'],
          why: '' }],
      whyTitle: 'The fault in each sentence'
    }
  ]
});
