/* Unit 9 §14 — Management File — Coaching a Savings Goal.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u9-s14', {
  book: { source: 'Banking B1', ref: 'Unit 9 · Part 7 · Management File — Coaching a Savings Goal', part: '7', section: '14',
          track: 'practitioner', label: 'Practitioner track (optional for beginners) · experienced staff', lesson: 'Part 7 · Management File — Coaching a Savings Goal', title: 'Part 7 · Management File — Coaching a Savings Goal' },
  objective: 'By the end of Part 7 you can coach a savings goal as a manager does: '
  + 'ask the questions that uncover what the customer really wants, and '
  + 'set a target they will keep.',
  cards: [
    {
      id: 'c1',
      ref: '7A',
      bookRef: 'Unit 9 · 7A',
      visual: { spot: 'org-chart' },
      type: 'dragmatch',
      title: 'Coaching phrases',
      instruction: 'Match the phrase to its purpose (one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) starting from where the customer is' },
      { id: 'm-b', label: 'b) finding the real obstacle' },
      { id: 'm-c', label: 'c) keeping the goal alive' },
      { id: 'm-d', label: 'd) giving honest encouragement' },
      { id: 'm-e', label: 'e) closing an account (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“How much have you saved so far?”', accept: 'm-a',
          why: '<b>“How much have you saved so far?”</b> &mdash; starting from where '
              + 'the customer is' },
      { id: 't2', num: 2, label: '“What got in the way last time?”', accept: 'm-b',
          why: '<b>“What got in the way last time?”</b> &mdash; finding the real obstacle' },
      { id: 't3', num: 3, label: '“Shall we move the date rather than stop?”', accept: 'm-c',
          why: '<b>“Shall we move the date rather than stop?”</b> &mdash; keeping the '
              + 'goal alive' },
      { id: 't4', num: 4, label: '“You have done better than you think.”', accept: 'm-d',
          why: '<b>“You have done better than you think.”</b> &mdash; giving honest '
              + 'encouragement' }]
    },
    {
      id: 'c2',
      ref: '7B',
      bookRef: 'Unit 9 · 7B',
      type: 'scene',
      scene: 'u9-dlg-7b',
      title: 'Listening — coaching a customer — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Johanna:</b> You have saved two thousand since March. That is '
  + 'better than you think.',
          say: 'You have saved two thousand since March. That is better than you think.',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> It doesn’t feel like it. I wanted three by now.',
          say: 'It doesn’t feel like it. I wanted three by now.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> May I ask what got in the way?',
          say: 'May I ask what got in the way?',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> My car. It cost eight hundred in July and I never '
  + 'caught up.',
          say: 'My car. It cost eight hundred in July and I never caught up.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> Then the plan was missing a buffer, not the '
  + 'discipline. Shall we move the date to February and start a small '
  + 'emergency fund alongside?',
          say: 'Then the plan was missing a buffer, not the discipline. Shall we move '
  + 'the date to February and start a small emergency fund alongside?',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> That feels possible.',
          say: 'That feels possible.',
          role: 'customer',
          who: 'Customer'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c3',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c3',
      ref: '7B',
      bookRef: 'Unit 9 · 7B',
      type: 'discuss',
      title: 'Listening — coaching a customer',
      instruction: 'Answer the questions.',
      questions: [{
            q: 'What got in the way in July?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does Johanna say was missing from the plan?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What two changes does Johanna suggest?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c4',
      ref: '7C',
      bookRef: 'Unit 9 · 7C',
      type: 'cloze',
      title: 'Controlled practice — the coaching summary',
      instruction: 'Complete the coaching summary. Use the present perfect or the past simple.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. She [[1]] (open) the account in March.'
        + '<br>'
        + '2. She [[2]] (save) two thousand so far.'
        + '<br>'
        + '3. Her car [[3]] (cost) eight hundred in July.'
        + '<br>'
        + '4. She [[4]] (not reach) the original target.'
        + '<br>'
        + '5. We [[5]] (agree) a new date today.'
        + '</div>',
      answers: {
        '1': ['opened'],
        '2': ['has saved'],
        '3': ['cost'],
        '4': ['has not reached',
  'hasn\'t reached'],
        '5': ['have agreed',
  'has agreed']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': '<b>opened</b>. “in March” is a finished time, so the past simple.',
        '2': '<b>has saved</b>. “so far” is unfinished, so the present perfect.',
        '3': '<b>cost</b>. “in July” is finished. `cost` does not change in the '
          + 'past simple.',
        '4': '<b>has not reached</b>. The target is still not reached, so the '
          + 'present perfect.',
        '5': '<b>have agreed</b>. “today” is not over yet, so the present perfect.'
      }
    }
  ]
});
