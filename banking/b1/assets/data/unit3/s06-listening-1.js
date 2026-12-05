/* Unit 3 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u3-s06', {
  book: { source: 'Banking B1', ref: 'Unit 3 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict how a teller opens, follow a '
  + 'withdrawal, a deposit and a longer multi-step visit, and name the '
  + 'type of transaction from what the customer says.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 3 · 3A',
      visual: { spot: 'bank-counter' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think the teller will greet the customer and ask how she can '
      + 'help.”</p>',
      instruction: 'You will hear three counter conversations. What does a teller usually '
  + 'say first?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 3 · 3B',
      type: 'scene',
      scene: 'u3-dlg-3b',
      title: 'A simple withdrawal — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Grace:</b> Good morning. How can I help you?',
          say: 'Good morning. How can I help you?',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> I’d like to withdraw three hundred, please.',
          say: 'I’d like to withdraw three hundred, please.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> Certainly. May I see your card and your ID?',
          say: 'Certainly. May I see your card and your ID?',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> Here you are.',
          say: 'Here you are.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> Thank you. How many large notes would you like?',
          say: 'Thank you. How many large notes would you like?',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> All large, please. And a receipt.',
          say: 'All large, please. And a receipt.',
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
      bookRef: 'Unit 3 · 3B',
      type: 'quizset',
      title: 'A simple withdrawal',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: How '
  + 'can I help you? · May I see your card and your ID? · How many large '
  + 'notes would you like?',
      display: 'cards',
      items: [{
          q: 'The teller asks for one document only.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Grace asks for two: “May I see your card and your ID?”'
          },
            {
            t: 'False',
            ok: true,
            why: 'Grace asks for two: “May I see your card and your ID?”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: 'Grace asks for two: “May I see your card and your ID?”'
          }]
        },
      {
          q: 'The customer wants small notes.',
          options: [{
            t: 'True',
            ok: false,
            why: '“All large, please.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“All large, please.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“All large, please.”'
          }]
        },
      {
          q: 'The customer has used this branch before.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Nothing in the conversation says whether he has been here before.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Nothing in the conversation says whether he has been here before.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Nothing in the conversation says whether he has been here before.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 3 · 3C',
      type: 'scene',
      scene: 'u3-dlg-3c',
      title: 'A cash deposit — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> Hello. I’d like to deposit this cash into my current '
  + 'account.',
          say: 'Hello. I’d like to deposit this cash into my current account.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Tomasz:</b> Of course. How much is it?',
          say: 'Of course. How much is it?',
          role: 'tomasz',
          who: 'Tomasz'
        },
        {
          h: '<b>Customer:</b> Four hundred and fifty. I counted it twice.',
          say: 'Four hundred and fifty. I counted it twice.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Tomasz:</b> Thank you. Could you complete this deposit slip, '
  + 'please? I will count it again in front of you.',
          say: 'Thank you. Could you complete this deposit slip, please? I will count '
  + 'it again in front of you.',
          role: 'tomasz',
          who: 'Tomasz'
        },
        {
          h: '<b>Customer:</b> Will the money be in the account today?',
          say: 'Will the money be in the account today?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Tomasz:</b> Yes. Cash deposits are available at once.',
          say: 'Yes. Cash deposits are available at once.',
          role: 'tomasz',
          who: 'Tomasz'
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
      bookRef: 'Unit 3 · 3C',
      type: 'quizset',
      title: 'A cash deposit',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'The customer is paying money into an account.',
          options: [{
            t: 'True',
            ok: true,
            why: '“I’d like to deposit this cash into my current account.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“I’d like to deposit this cash into my current account.”'
          }]
        },
      {
          q: 'The teller does not count the money again.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Tomasz does count it again: “I will count it again in front of you.”'
          },
            {
            t: 'False',
            ok: true,
            why: 'Tomasz does count it again: “I will count it again in front of you.”'
          }]
        },
      {
          q: 'The customer must complete a slip.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Could you complete this deposit slip, please?”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Could you complete this deposit slip, please?”'
          }]
        },
      {
          q: 'Cash deposits take three days.',
          options: [{
            t: 'True',
            ok: false,
            why: '“Cash deposits are available at once.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“Cash deposits are available at once.”'
          }]
        },
      {
          q: 'The customer counted the money before coming.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Four hundred and fifty. I counted it twice.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Four hundred and fifty. I counted it twice.”'
          }]
        }]
    }
  ]
});
