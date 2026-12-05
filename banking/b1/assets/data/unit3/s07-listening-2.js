/* Unit 3 §7 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u3-s07', {
  book: { source: 'Banking B1', ref: 'Unit 3 · Part 3 · Listening (2)', part: '3', section: '7',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening (2)', title: 'Part 3 · Listening (2)' },
  objective: 'By the end of Part 3 you can predict how a teller opens, follow a '
  + 'withdrawal, a deposit and a longer multi-step visit, and name the '
  + 'type of transaction from what the customer says.',
  cards: [
    {
      id: 'c1',
      ref: '3D',
      bookRef: 'Unit 3 · 3D',
      visual: { spot: 'bank-counter' },
      type: 'scene',
      scene: 'u3-dlg-3d',
      title: 'A customer with several transactions (longer) — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> Good afternoon. I have a few things to do today, I’m '
  + 'afraid.',
          say: 'Good afternoon. I have a few things to do today, I’m afraid.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> That’s no problem. Let’s take them one at a time.',
          say: 'That’s no problem. Let’s take them one at a time.',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> First, I’d like to withdraw two hundred. Then I want '
  + 'to pay my electricity bill. And I need a statement for the last three '
  + 'months, because my landlord has asked for one.',
          say: 'First, I’d like to withdraw two hundred. Then I want to pay my '
  + 'electricity bill. And I need a statement for the last three months, '
  + 'because my landlord has asked for one.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> Certainly. How much is the bill?',
          say: 'Certainly. How much is the bill?',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> Eighty-five. I have the paper here.',
          say: 'Eighty-five. I have the paper here.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> Thank you. I’ll do the withdrawal first, then the bill, '
  + 'and I’ll print the statement last. It takes a little time, but not '
  + 'much.',
          say: 'Thank you. I’ll do the withdrawal first, then the bill, and I’ll '
  + 'print the statement last. It takes a little time, but not much.',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> That’s fine. I’m not in a hurry today.',
          say: 'That’s fine. I’m not in a hurry today.',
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
      bookRef: 'Unit 3 · 3D',
      type: 'quizset',
      title: 'A customer with several transactions (longer)',
      instruction: 'Read and decide: True, False, or Not Given.',
      display: 'cards',
      items: [{
          q: 'The customer wants a statement for six months.',
          options: [{
            t: 'True',
            ok: false,
            why: '“I need a statement for the last three months.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“I need a statement for the last three months.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“I need a statement for the last three months.”'
          }]
        },
      {
          q: 'The teller does the three transactions in order.',
          options: [{
            t: 'True',
            ok: true,
            why: '“I’ll do the withdrawal first, then the bill, and I’ll print the '
            + 'statement last.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“I’ll do the withdrawal first, then the bill, and I’ll print the '
            + 'statement last.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“I’ll do the withdrawal first, then the bill, and I’ll print the '
            + 'statement last.”'
          }]
        },
      {
          q: 'The customer is in a hurry.',
          options: [{
            t: 'True',
            ok: false,
            why: '“I’m not in a hurry today.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“I’m not in a hurry today.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“I’m not in a hurry today.”'
          }]
        }]
    },
    {
      id: 'c3',
      ref: '3E',
      bookRef: 'Unit 3 · 3E',
      type: 'dragmatch',
      title: 'Identify the transaction type',
      instruction: 'Match each sentence from the listenings to the type of transaction '
  + '(one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) a cash deposit' },
      { id: 'm-b', label: 'b) a cash withdrawal' },
      { id: 'm-c', label: 'c) a bill payment' },
      { id: 'm-d', label: 'd) a request for information' },
      { id: 'm-e', label: 'e) a currency exchange (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“I’d like to withdraw three hundred.”', accept: 'm-b',
          why: '<b>“I’d like to withdraw three hundred.”</b> &mdash; a cash withdrawal' },
      { id: 't2', num: 2, label: '“I’d like to deposit this cash.”', accept: 'm-a',
          why: '<b>“I’d like to deposit this cash.”</b> &mdash; a cash deposit' },
      { id: 't3', num: 3, label: '“I want to pay my electricity bill.”', accept: 'm-c',
          why: '<b>“I want to pay my electricity bill.”</b> &mdash; a bill payment' },
      { id: 't4', num: 4, label: '“I need a statement for three months.”', accept: 'm-d',
          why: '<b>“I need a statement for three months.”</b> &mdash; a request for '
              + 'information' }]
    }
  ]
});
