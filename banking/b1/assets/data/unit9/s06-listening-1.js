/* Unit 9 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u9-s06', {
  book: { source: 'Banking B1', ref: 'Unit 9 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict what a customer says about their '
  + 'savings, follow three planning conversations, and identify the goal, '
  + 'the amount and the timescale in each.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 9 · 3A',
      visual: { spot: 'savings-goal' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think the customer will ask how much she needs to save each '
      + 'month to reach her goal.”</p>',
      instruction: 'You will hear three conversations about saving. What does a customer '
  + 'want to know first?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 9 · 3B',
      type: 'scene',
      scene: 'u9-dlg-3b',
      title: 'Setting a savings goal — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I would like to save for a deposit on a flat.',
          say: 'I would like to save for a deposit on a flat.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> That is a good goal. How much have you saved so far?',
          say: 'That is a good goal. How much have you saved so far?',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> About two thousand. I started in March.',
          say: 'About two thousand. I started in March.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> Then you have saved two thousand in eight months — '
  + 'two hundred and fifty a month. If you keep that up, you will reach '
  + 'six thousand by next December.',
          say: 'Then you have saved two thousand in eight months — two hundred and '
  + 'fifty a month. If you keep that up, you will reach six thousand by '
  + 'next December.',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> I hadn’t worked it out like that.',
          say: 'I hadn’t worked it out like that.',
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
      ref: '3B',
      bookRef: 'Unit 9 · 3B',
      type: 'quizset',
      title: 'Setting a savings goal',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: How '
  + 'much have you saved so far? · If you keep that up, you will reach… · '
  + 'I hadn’t worked it out like that.',
      display: 'cards',
      items: [{
          q: 'The customer started saving in March.',
          options: [{
            t: 'True',
            ok: true,
            why: '“About two thousand. I started in March.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“About two thousand. I started in March.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“About two thousand. I started in March.”'
          }]
        },
      {
          q: 'She has saved about six thousand so far.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Two thousand so far; six thousand is what she will reach “by next December”.'
          },
            {
            t: 'False',
            ok: true,
            why: 'Two thousand so far; six thousand is what she will reach “by next December”.'
          },
            {
            t: 'Not Given',
            ok: false,
            why: 'Two thousand so far; six thousand is what she will reach “by next December”.'
          }]
        },
      {
          q: 'She will definitely buy the flat next year.',
          options: [{
            t: 'True',
            ok: false,
            why: 'She is saving for a deposit; no purchase date is mentioned.'
          },
            {
            t: 'False',
            ok: false,
            why: 'She is saving for a deposit; no purchase date is mentioned.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'She is saving for a deposit; no purchase date is mentioned.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 9 · 3C',
      type: 'scene',
      scene: 'u9-dlg-3c',
      title: 'Saving experience — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Johanna:</b> Have you ever saved regularly before?',
          say: 'Have you ever saved regularly before?',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> I tried two years ago, but I stopped after four months.',
          say: 'I tried two years ago, but I stopped after four months.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> What happened?',
          say: 'What happened?',
          role: 'johanna',
          who: 'Johanna'
        },
        {
          h: '<b>Customer:</b> My car broke down, and I used all of it. Then I felt '
  + 'I had failed, so I didn’t start again.',
          say: 'My car broke down, and I used all of it. Then I felt I had failed, so '
  + 'I didn’t start again.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Johanna:</b> That is very common. It is why we suggest two '
  + 'accounts: one for the goal, and a small emergency fund so the goal is '
  + 'not touched.',
          say: 'That is very common. It is why we suggest two accounts: one for the '
  + 'goal, and a small emergency fund so the goal is not touched.',
          role: 'johanna',
          who: 'Johanna'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c5',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c5',
      ref: '3C',
      bookRef: 'Unit 9 · 3C',
      type: 'quizset',
      title: 'Saving experience',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'The customer has saved regularly before.',
          options: [{
            t: 'True',
            ok: true,
            why: '“I tried two years ago, but I stopped after four months.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“I tried two years ago, but I stopped after four months.”'
          }]
        },
      {
          q: 'She stopped because of an unexpected cost.',
          options: [{
            t: 'True',
            ok: true,
            why: '“My car broke down, and I used all of it.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“My car broke down, and I used all of it.”'
          }]
        },
      {
          q: 'She started again straight away.',
          options: [{
            t: 'True',
            ok: false,
            why: '“Then I felt I had failed, so I didn’t start again.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“Then I felt I had failed, so I didn’t start again.”'
          }]
        },
      {
          q: 'The adviser suggests keeping two accounts.',
          options: [{
            t: 'True',
            ok: true,
            why: '“we suggest two accounts: one for the goal, and a small emergency fund.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“we suggest two accounts: one for the goal, and a small emergency fund.”'
          }]
        }]
    }
  ]
});
