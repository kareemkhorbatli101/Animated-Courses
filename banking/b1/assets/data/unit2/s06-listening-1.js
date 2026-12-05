/* Unit 2 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u2-s06', {
  book: { source: 'Banking B1', ref: 'Unit 2 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict the problems customers bring to '
  + 'a bank, match each conversation to its purpose, judge True or False '
  + 'on what you hear, and take the useful phrase out of each exchange.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 2 · 3A',
      visual: { spot: 'queue' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“A customer might lose a card, forget a PIN, or want to open an '
      + 'account.”</p>',
      instruction: 'What problems do customers often bring to a bank? What polite phrases '
  + 'might a banker use?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 2 · 3B',
      type: 'scene',
      scene: 'u2-dlg-3b-1',
      title: 'Conversation 1 — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'Conversation 1',
      listenLabel: 'Play conversation 1',
      paras: [{
          h: '<b>Customer:</b> Hi. I think I lost my debit card. I’m worried '
  + 'someone might use it.',
          say: 'Hi. I think I lost my debit card. I’m worried someone might use it.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Banker:</b> I’m sorry to hear that. I can freeze the card right '
  + 'now. May I have your account number?',
          say: 'I’m sorry to hear that. I can freeze the card right now. May I have '
  + 'your account number?',
          role: 'banker',
          who: 'Banker'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c4',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c3',
      ref: '3B',
      bookRef: 'Unit 2 · 3B',
      type: 'scene',
      scene: 'u2-dlg-3b-2',
      title: 'Conversation 2 — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'Conversation 2',
      listenLabel: 'Play conversation 2',
      paras: [{
          h: '<b>Customer:</b> Good morning. I’d like to open a savings account.',
          say: 'Good morning. I’d like to open a savings account.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Banker:</b> Certainly. I can help you with that. Could I see your '
  + 'ID and proof of address, please?',
          say: 'Certainly. I can help you with that. Could I see your ID and proof of '
  + 'address, please?',
          role: 'banker',
          who: 'Banker'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c4',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c4',
      ref: '3B',
      bookRef: 'Unit 2 · 3B',
      type: 'dragmatch',
      title: 'Two short conversations — match the purpose',
      instruction: 'Match each conversation to its purpose (one is extra).<br>a) opening '
  + 'an account b) reporting a lost card c) resetting a PIN '
  + '(extra)<br>Useful language: I’m sorry to hear that. · I can… right '
  + 'now. · Could I see…?',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) opening an account' },
      { id: 'm-b', label: 'b) reporting a lost card' },
      { id: 'm-c', label: 'c) resetting a PIN' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'Conversation 1', accept: 'm-b',
          why: '<b>Conversation 1</b> &mdash; reporting a lost card' },
      { id: 't2', num: 2, label: 'Conversation 2', accept: 'm-a',
          why: '<b>Conversation 2</b> &mdash; opening an account' }]
    },
    {
      id: 'c5',
      ref: '3C',
      bookRef: 'Unit 2 · 3C',
      type: 'scene',
      scene: 'u2-dlg-3c-1',
      title: 'Conversation 3 — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'Conversation 3',
      listenLabel: 'Play conversation 3',
      paras: [{
          h: '<b>Customer:</b> Hello, I need to apply for a small personal loan.',
          say: 'Hello, I need to apply for a small personal loan.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Banker:</b> No problem. You’ll need to speak with a loan officer. '
  + 'Could you take a seat? Someone will be with you shortly.',
          say: 'No problem. You’ll need to speak with a loan officer. Could you take '
  + 'a seat? Someone will be with you shortly.',
          role: 'banker',
          who: 'Banker'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c7',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c6',
      ref: '3C',
      bookRef: 'Unit 2 · 3C',
      type: 'scene',
      scene: 'u2-dlg-3c-2',
      title: 'Conversation 4 — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'Conversation 4',
      listenLabel: 'Play conversation 4',
      paras: [{
          h: '<b>Customer:</b> Excuse me, I can’t remember the PIN for my card. Can '
  + 'you reset it?',
          say: 'Excuse me, I can’t remember the PIN for my card. Can you reset it?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Banker:</b> For security, you’ll need to show your ID. Then we can '
  + 'issue a new PIN. Could you go to window 3, please?',
          say: 'For security, you’ll need to show your ID. Then we can issue a new '
  + 'PIN. Could you go to window 3, please?',
          role: 'banker',
          who: 'Banker'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c7',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c7',
      ref: '3C',
      bookRef: 'Unit 2 · 3C',
      type: 'quizset',
      title: 'Two more conversations — True or False',
      instruction: 'Decide: True or False.',
      display: 'cards',
      items: [{
          q: 'In Conversation 3, the banker helps with the loan immediately.',
          options: [{
            t: 'True',
            ok: false,
            why: 'The banker does not help with the loan: “You’ll need to speak with a '
            + 'loan officer.”'
          },
            {
            t: 'False',
            ok: true,
            why: 'The banker does not help with the loan: “You’ll need to speak with a '
            + 'loan officer.”'
          }]
        },
      {
          q: 'In Conversation 3, the customer must wait for a loan officer.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Could you take a seat? Someone will be with you shortly” — he waits '
            + 'for the loan officer.'
          },
            {
            t: 'False',
            ok: false,
            why: '“Could you take a seat? Someone will be with you shortly” — he waits '
            + 'for the loan officer.'
          }]
        },
      {
          q: 'In Conversation 4, the customer needs to show ID.',
          options: [{
            t: 'True',
            ok: true,
            why: '“For security, you’ll need to show your ID.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“For security, you’ll need to show your ID.”'
          }]
        },
      {
          q: 'In Conversation 4, the customer stays at the same window.',
          options: [{
            t: 'True',
            ok: false,
            why: 'She is sent somewhere else: “Could you go to window 3, please?”'
          },
            {
            t: 'False',
            ok: true,
            why: 'She is sent somewhere else: “Could you go to window 3, please?”'
          }]
        }]
    }
  ]
});
