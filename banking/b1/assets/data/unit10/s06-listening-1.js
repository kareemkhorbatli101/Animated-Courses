/* Unit 10 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u10-s06', {
  book: { source: 'Banking B1', ref: 'Unit 10 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict what a business customer asks '
  + 'for, follow three meetings, and identify what each customer asked and '
  + 'what the bank undertook to do.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 10 · 3A',
      visual: { spot: 'letter-of-credit' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think the customer will ask to open a business account, and '
      + 'then about borrowing.”</p>',
      instruction: 'You will hear three business conversations. What does a company ask a '
  + 'bank for first?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 10 · 3B',
      type: 'scene',
      scene: 'u10-dlg-3b',
      title: 'Opening a business account — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I have just registered my company and I need a '
  + 'business account.',
          say: 'I have just registered my company and I need a business account.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> Congratulations. May I ask what the company does?',
          say: 'Congratulations. May I ask what the company does?',
          role: 'luca',
          who: 'Luca'
        },
        {
          h: '<b>Customer:</b> We import coffee and sell it to cafés.',
          say: 'We import coffee and sell it to cafés.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> Then you will be paying suppliers abroad. We should set '
  + 'the account up for international payments from the start. Could you '
  + 'bring the registration documents and the ID of every owner?',
          say: 'Then you will be paying suppliers abroad. We should set the account '
  + 'up for international payments from the start. Could you bring the '
  + 'registration documents and the ID of every owner?',
          role: 'luca',
          who: 'Luca'
        },
        {
          h: '<b>Customer:</b> There are two of us.',
          say: 'There are two of us.',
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
      bookRef: 'Unit 10 · 3B',
      type: 'quizset',
      title: 'Opening a business account',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: May I '
  + 'ask what the company does? · We should set the account up for… · '
  + 'Could you bring the registration documents?',
      display: 'cards',
      items: [{
          q: 'The company sells only inside the country.',
          options: [{
            t: 'True',
            ok: false,
            why: 'They import coffee and sell it to cafés; where those cafés are is '
            + 'never said.'
          },
            {
            t: 'False',
            ok: false,
            why: 'They import coffee and sell it to cafés; where those cafés are is '
            + 'never said.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'They import coffee and sell it to cafés; where those cafés are is '
            + 'never said.'
          }]
        },
      {
          q: 'The bank needs the ID of each owner.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Could you bring the registration documents and the ID of every owner?”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Could you bring the registration documents and the ID of every owner?”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“Could you bring the registration documents and the ID of every owner?”'
          }]
        },
      {
          q: 'The account will be opened today.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Documents are still to be brought in.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Documents are still to be brought in.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Documents are still to be brought in.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 10 · 3C',
      type: 'scene',
      scene: 'u10-dlg-3c',
      title: 'Reporting a meeting — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Priya:</b> How did the meeting go?',
          say: 'How did the meeting go?',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Diego:</b> Well. She said she needed a facility of fifty thousand.',
          say: 'Well. She said she needed a facility of fifty thousand.',
          role: 'diego',
          who: 'Diego'
        },
        {
          h: '<b>Priya:</b> Did she say why?',
          say: 'Did she say why?',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Diego:</b> She told me that three invoices were overdue by more '
  + 'than sixty days, and that the payroll runs on the 25th.',
          say: 'She told me that three invoices were overdue by more than sixty days, '
  + 'and that the payroll runs on the 25th.',
          role: 'diego',
          who: 'Diego'
        },
        {
          h: '<b>Priya:</b> And the decision?',
          say: 'And the decision?',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Diego:</b> She asked whether we could decide by Friday. I said I '
  + 'would call her tomorrow.',
          say: 'She asked whether we could decide by Friday. I said I would call her '
  + 'tomorrow.',
          role: 'diego',
          who: 'Diego'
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
      bookRef: 'Unit 10 · 3C',
      type: 'quizset',
      title: 'Reporting a meeting',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'The customer asked for fifty thousand.',
          options: [{
            t: 'True',
            ok: true,
            why: '“She said she needed a facility of fifty thousand.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“She said she needed a facility of fifty thousand.”'
          }]
        },
      {
          q: 'Two invoices are overdue.',
          options: [{
            t: 'True',
            ok: false,
            why: '“three invoices were overdue by more than sixty days.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“three invoices were overdue by more than sixty days.”'
          }]
        },
      {
          q: 'The payroll runs on the 25th.',
          options: [{
            t: 'True',
            ok: true,
            why: '“the payroll runs on the 25th.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“the payroll runs on the 25th.”'
          }]
        },
      {
          q: 'Diego promised a decision on Friday.',
          options: [{
            t: 'True',
            ok: false,
            why: 'She asked for a decision by Friday; Diego said he would call her tomorrow.'
          },
            {
            t: 'False',
            ok: true,
            why: 'She asked for a decision by Friday; Diego said he would call her tomorrow.'
          }]
        }]
    }
  ]
});
