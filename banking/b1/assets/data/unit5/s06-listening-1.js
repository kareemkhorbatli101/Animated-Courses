/* Unit 5 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u5-s06', {
  book: { source: 'Banking B1', ref: 'Unit 5 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict what a customer asks about an '
  + 'app, follow three support conversations, and identify the step where '
  + 'each customer is stuck.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 5 · 3A',
      visual: { spot: 'atm' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think customers forget their password, or the code does not '
      + 'arrive.”</p>',
      instruction: 'You will hear three app conversations. What goes wrong most often '
  + 'with online banking?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 5 · 3B',
      type: 'scene',
      scene: 'u5-dlg-3b',
      title: 'A login problem — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I can’t log in. It says my password is wrong.',
          say: 'I can’t log in. It says my password is wrong.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Petra:</b> I’m sorry about that. Has the password been changed recently?',
          say: 'I’m sorry about that. Has the password been changed recently?',
          role: 'petra',
          who: 'Petra'
        },
        {
          h: '<b>Customer:</b> My daughter changed it for me last month.',
          say: 'My daughter changed it for me last month.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Petra:</b> That explains it. Your account is not blocked — the old '
  + 'password is simply no longer accepted. A reset link can be sent to '
  + 'your email now.',
          say: 'That explains it. Your account is not blocked — the old password is '
  + 'simply no longer accepted. A reset link can be sent to your email '
  + 'now.',
          role: 'petra',
          who: 'Petra'
        },
        {
          h: '<b>Customer:</b> Please do that.',
          say: 'Please do that.',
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
      bookRef: 'Unit 5 · 3B',
      type: 'quizset',
      title: 'A login problem',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: Has '
  + 'the password been changed recently? · Your account is not blocked. · '
  + 'A reset link can be sent to your email.',
      display: 'cards',
      items: [{
          q: 'The customer’s account has been blocked.',
          options: [{
            t: 'True',
            ok: false,
            why: '“Your account is not blocked.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“Your account is not blocked.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“Your account is not blocked.”'
          }]
        },
      {
          q: 'The password was changed last month.',
          options: [{
            t: 'True',
            ok: true,
            why: '“My daughter changed it for me last month.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“My daughter changed it for me last month.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“My daughter changed it for me last month.”'
          }]
        },
      {
          q: 'The customer’s email address is out of date.',
          options: [{
            t: 'True',
            ok: false,
            why: 'A reset link can be sent to the email, and nobody says the address is '
            + 'out of date.'
          },
            {
            t: 'False',
            ok: false,
            why: 'A reset link can be sent to the email, and nobody says the address is '
            + 'out of date.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'A reset link can be sent to the email, and nobody says the address is '
            + 'out of date.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 5 · 3C',
      type: 'scene',
      scene: 'u5-dlg-3c',
      title: 'A delayed transfer — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I sent money to my brother yesterday and it hasn’t arrived.',
          say: 'I sent money to my brother yesterday and it hasn’t arrived.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Mei:</b> Let me look. The payment was sent at 18:40.',
          say: 'Let me look. The payment was sent at 18:40.',
          role: 'mei',
          who: 'Mei'
        },
        {
          h: '<b>Customer:</b> So where is it?',
          say: 'So where is it?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Mei:</b> It was received by his bank this morning, and it is being '
  + 'checked now. Transfers over a certain amount are always checked.',
          say: 'It was received by his bank this morning, and it is being checked '
  + 'now. Transfers over a certain amount are always checked.',
          role: 'mei',
          who: 'Mei'
        },
        {
          h: '<b>Customer:</b> How long does that take?',
          say: 'How long does that take?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Mei:</b> Usually a few hours. You will be notified as soon as it '
  + 'is released.',
          say: 'Usually a few hours. You will be notified as soon as it is released.',
          role: 'mei',
          who: 'Mei'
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
      bookRef: 'Unit 5 · 3C',
      type: 'quizset',
      title: 'A delayed transfer',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'The payment left this customer’s account.',
          options: [{
            t: 'True',
            ok: true,
            why: '“The payment was sent at 18:40.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“The payment was sent at 18:40.”'
          }]
        },
      {
          q: 'The money has not reached the other bank.',
          options: [{
            t: 'True',
            ok: false,
            why: '“It was received by his bank this morning.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“It was received by his bank this morning.”'
          }]
        },
      {
          q: 'Large transfers are always checked.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Transfers over a certain amount are always checked.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Transfers over a certain amount are always checked.”'
          }]
        },
      {
          q: 'The customer must call again to find out.',
          options: [{
            t: 'True',
            ok: false,
            why: '“You will be notified as soon as it is released.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“You will be notified as soon as it is released.”'
          }]
        }]
    }
  ]
});
