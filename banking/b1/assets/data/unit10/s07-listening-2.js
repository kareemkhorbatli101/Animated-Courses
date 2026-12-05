/* Unit 10 §7 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u10-s07', {
  book: { source: 'Banking B1', ref: 'Unit 10 · Part 3 · Listening (2)', part: '3', section: '7',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening (2)', title: 'Part 3 · Listening (2)' },
  objective: 'By the end of Part 3 you can predict what a business customer asks '
  + 'for, follow three meetings, and identify what each customer asked and '
  + 'what the bank undertook to do.',
  cards: [
    {
      id: 'c1',
      ref: '3D',
      bookRef: 'Unit 10 · 3D',
      visual: { spot: 'letter-of-credit' },
      type: 'scene',
      scene: 'u10-dlg-3d',
      title: 'A business loan inquiry (longer) — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> We have an order from a buyer abroad, the largest we '
  + 'have ever had.',
          say: 'We have an order from a buyer abroad, the largest we have ever had.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Priya:</b> When do you have to pay your supplier?',
          say: 'When do you have to pay your supplier?',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Customer:</b> That is the problem. He wants paying before '
  + 'shipping, and the buyer will not pay until the goods arrive. Eleven '
  + 'weeks in between.',
          say: 'That is the problem. He wants paying before shipping, and the buyer '
  + 'will not pay until the goods arrive. Eleven weeks in between.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Priya:</b> Common in trade. One answer is a facility: you borrow '
  + 'for eleven weeks and repay when the buyer pays. The other is a letter '
  + 'of credit, where our bank pays the seller against the shipping '
  + 'documents.',
          say: 'Common in trade. One answer is a facility: you borrow for eleven '
  + 'weeks and repay when the buyer pays. The other is a letter of credit, '
  + 'where our bank pays the seller against the shipping documents.',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Customer:</b> Which is better?',
          say: 'Which is better?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Priya:</b> A facility helps your cash flow. A letter of credit '
  + 'reassures a supplier who does not know you.',
          say: 'A facility helps your cash flow. A letter of credit reassures a '
  + 'supplier who does not know you.',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Customer:</b> They have already asked for one.',
          say: 'They have already asked for one.',
          role: 'customer',
          who: 'Customer'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c2',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c2',
      ref: '3D',
      bookRef: 'Unit 10 · 3D',
      type: 'quizset',
      title: 'A business loan inquiry (longer)',
      instruction: 'Read and decide: True, False, or Not Given.',
      display: 'cards',
      items: [{
          q: 'The buyer pays before the goods are shipped.',
          options: [{
            t: 'True',
            ok: false,
            why: '“the buyer will not pay until the goods arrive” — it is the SUPPLIER '
            + 'who wants paying before shipping.'
          },
            {
            t: 'False',
            ok: true,
            why: '“the buyer will not pay until the goods arrive” — it is the SUPPLIER '
            + 'who wants paying before shipping.'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“the buyer will not pay until the goods arrive” — it is the SUPPLIER '
            + 'who wants paying before shipping.'
          }]
        },
      {
          q: 'A letter of credit reassures a supplier who does not know the buyer.',
          options: [{
            t: 'True',
            ok: true,
            why: '“A letter of credit reassures a supplier who does not know you.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“A letter of credit reassures a supplier who does not know you.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“A letter of credit reassures a supplier who does not know you.”'
          }]
        },
      {
          q: 'The supplier has already asked for a letter of credit.',
          options: [{
            t: 'True',
            ok: true,
            why: '“They have already asked for one.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“They have already asked for one.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“They have already asked for one.”'
          }]
        }]
    },
    {
      id: 'c3',
      ref: '3E',
      bookRef: 'Unit 10 · 3E',
      type: 'dragmatch',
      title: 'Match the report',
      instruction: 'Match each direct sentence to its correct report (one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) She said she needed a facility.' },
      { id: 'm-b', label: 'b) He said they had paid.' },
      { id: 'm-c', label: 'c) She asked whether we could decide by Friday.' },
      { id: 'm-d', label: 'd) She told me the payroll ran on the 25th.' },
      { id: 'm-e', label: 'e) She said she will call us. (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“I need a facility.”', accept: 'm-a',
          why: '<b>“I need a facility.”</b> &mdash; She said she needed a facility.' },
      { id: 't2', num: 2, label: '“We have paid.”', accept: 'm-b',
          why: '<b>“We have paid.”</b> &mdash; He said they had paid.' },
      { id: 't3', num: 3, label: '“Can you decide by Friday?”', accept: 'm-c',
          why: '<b>“Can you decide by Friday?”</b> &mdash; She asked whether we could '
              + 'decide by Friday.' },
      { id: 't4', num: 4, label: '“The payroll runs on the 25th.”', accept: 'm-d',
          why: '<b>“The payroll runs on the 25th.”</b> &mdash; She told me the '
              + 'payroll ran on the 25th.' }]
    }
  ]
});
