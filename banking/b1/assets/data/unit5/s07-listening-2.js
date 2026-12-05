/* Unit 5 §7 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u5-s07', {
  book: { source: 'Banking B1', ref: 'Unit 5 · Part 3 · Listening (2)', part: '3', section: '7',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening (2)', title: 'Part 3 · Listening (2)' },
  objective: 'By the end of Part 3 you can predict what a customer asks about an '
  + 'app, follow three support conversations, and identify the step where '
  + 'each customer is stuck.',
  cards: [
    {
      id: 'c1',
      ref: '3D',
      bookRef: 'Unit 5 · 3D',
      visual: { spot: 'atm' },
      type: 'scene',
      scene: 'u5-dlg-3d',
      title: 'Learning the app (longer) — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Mei:</b> I understand you would like some help with the app.',
          say: 'I understand you would like some help with the app.',
          role: 'mei',
          who: 'Mei'
        },
        {
          h: '<b>Customer:</b> Yes. My son set it up, but I don’t know what anything does.',
          say: 'Yes. My son set it up, but I don’t know what anything does.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Mei:</b> Let’s start at the first screen. Your balance is shown at '
  + 'the top, and the last ten payments are listed below it.',
          say: 'Let’s start at the first screen. Your balance is shown at the top, '
  + 'and the last ten payments are listed below it.',
          role: 'mei',
          who: 'Mei'
        },
        {
          h: '<b>Customer:</b> And this button?',
          say: 'And this button?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Mei:</b> That is for transfers. When you tap it, you choose the '
  + 'person, you type the amount, and then a code is sent to your phone. '
  + 'The payment is not made until the code is entered.',
          say: 'That is for transfers. When you tap it, you choose the person, you '
  + 'type the amount, and then a code is sent to your phone. The payment '
  + 'is not made until the code is entered.',
          role: 'mei',
          who: 'Mei'
        },
        {
          h: '<b>Customer:</b> So nothing can be sent by accident?',
          say: 'So nothing can be sent by accident?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Mei:</b> Exactly. And your card can be frozen from this screen, '
  + 'and unfrozen later.',
          say: 'Exactly. And your card can be frozen from this screen, and unfrozen later.',
          role: 'mei',
          who: 'Mei'
        },
        {
          h: '<b>Customer:</b> That is a relief.',
          say: 'That is a relief.',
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
      bookRef: 'Unit 5 · 3D',
      type: 'quizset',
      title: 'Learning the app (longer)',
      instruction: 'Read and decide: True, False, or Not Given.',
      display: 'cards',
      items: [{
          q: 'The balance is shown at the bottom of the screen.',
          options: [{
            t: 'True',
            ok: false,
            why: '“Your balance is shown at the top.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“Your balance is shown at the top.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“Your balance is shown at the top.”'
          }]
        },
      {
          q: 'A payment is made before the code is entered.',
          options: [{
            t: 'True',
            ok: false,
            why: '“The payment is not made until the code is entered.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“The payment is not made until the code is entered.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“The payment is not made until the code is entered.”'
          }]
        },
      {
          q: 'The customer has used the app before today.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Her son set it up and she does not know what the buttons do, but '
            + 'nobody says whether she has opened it before.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Her son set it up and she does not know what the buttons do, but '
            + 'nobody says whether she has opened it before.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Her son set it up and she does not know what the buttons do, but '
            + 'nobody says whether she has opened it before.'
          }]
        }]
    },
    {
      id: 'c3',
      ref: '3E',
      bookRef: 'Unit 5 · 3E',
      type: 'dragmatch',
      title: 'Match the passive phrase',
      instruction: 'Match each phrase from the listenings to what it means (one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) you can still use it' },
      { id: 'm-b', label: 'b) the work is happening at this moment' },
      { id: 'm-c', label: 'c) we will tell you' },
      { id: 'm-d', label: 'd) you can stop it yourself' },
      { id: 'm-e', label: 'e) “Your account has been closed.” (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“Your account is not blocked.”', accept: 'm-a',
          why: '<b>“Your account is not blocked.”</b> &mdash; you can still use it' },
      { id: 't2', num: 2, label: '“It is being checked now.”', accept: 'm-b',
          why: '<b>“It is being checked now.”</b> &mdash; the work is happening at '
              + 'this moment' },
      { id: 't3', num: 3, label: '“You will be notified.”', accept: 'm-c',
          why: '<b>“You will be notified.”</b> &mdash; we will tell you' },
      { id: 't4', num: 4, label: '“Your card can be frozen.”', accept: 'm-d',
          why: '<b>“Your card can be frozen.”</b> &mdash; you can stop it yourself' }]
    }
  ]
});
