/* Unit 8 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u8-s06', {
  book: { source: 'Banking B1', ref: 'Unit 8 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict what a customer objects to in a '
  + 'check, follow three compliance conversations, and identify what was '
  + 'required and what was produced.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 8 · 3A',
      visual: { spot: 'kyc-check' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think the customer will say that he has banked here for years '
      + 'and should not have to prove who he is.”</p>',
      instruction: 'You will hear three conversations about rules. How does a customer '
  + 'feel when asked for ID again?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 8 · 3B',
      type: 'scene',
      scene: 'u8-dlg-3b',
      title: 'Asking for ID politely — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I’ve had this account for fifteen years. Why do you '
  + 'need my passport again?',
          say: 'I’ve had this account for fifteen years. Why do you need my passport again?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Ana:</b> I understand. We have to check the document is still '
  + 'valid, and yours expired in March.',
          say: 'I understand. We have to check the document is still valid, and yours '
  + 'expired in March.',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Customer:</b> Nothing has changed. I’m the same person.',
          say: 'Nothing has changed. I’m the same person.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Ana:</b> Of course. The rule is not about you — every customer '
  + 'must have a current document on file. If you bring it tomorrow, I can '
  + 'update it in two minutes.',
          say: 'Of course. The rule is not about you — every customer must have a '
  + 'current document on file. If you bring it tomorrow, I can update it '
  + 'in two minutes.',
          role: 'ana',
          who: 'Ana'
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
      bookRef: 'Unit 8 · 3B',
      type: 'quizset',
      title: 'Asking for ID politely',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: We '
  + 'have to check the document is still valid. · The rule is not about '
  + 'you. · Every customer must have a current document on file.',
      display: 'cards',
      items: [{
          q: 'The rule applies only to new customers.',
          options: [{
            t: 'True',
            ok: false,
            why: '“every customer must have a current document on file.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“every customer must have a current document on file.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“every customer must have a current document on file.”'
          }]
        },
      {
          q: 'The customer’s document has expired.',
          options: [{
            t: 'True',
            ok: true,
            why: '“yours expired in March.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“yours expired in March.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“yours expired in March.”'
          }]
        },
      {
          q: 'The customer brings the passport the next day.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Ana says “if you bring it tomorrow”; he never says he will.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Ana says “if you bring it tomorrow”; he never says he will.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Ana says “if you bring it tomorrow”; he never says he will.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 8 · 3C',
      type: 'scene',
      scene: 'u8-dlg-3c',
      title: 'Explaining a rule — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I want to deposit fifteen thousand in cash.',
          say: 'I want to deposit fifteen thousand in cash.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Tomasz:</b> Certainly. For an amount like this we must ask about '
  + 'the source of the funds, and complete a short form.',
          say: 'Certainly. For an amount like this we must ask about the source of '
  + 'the funds, and complete a short form.',
          role: 'tomasz',
          who: 'Tomasz'
        },
        {
          h: '<b>Customer:</b> Are you saying I have done something wrong?',
          say: 'Are you saying I have done something wrong?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Tomasz:</b> Not at all. We have to ask everyone the same question '
  + 'above a certain amount. It takes about three minutes, and you don’t '
  + 'have to bring anything extra today.',
          say: 'Not at all. We have to ask everyone the same question above a certain '
  + 'amount. It takes about three minutes, and you don’t have to bring '
  + 'anything extra today.',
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
      bookRef: 'Unit 8 · 3C',
      type: 'quizset',
      title: 'Explaining a rule',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'The bank asks about the source of funds only for suspicious customers.',
          options: [{
            t: 'True',
            ok: false,
            why: '“We have to ask everyone the same question above a certain amount.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“We have to ask everyone the same question above a certain amount.”'
          }]
        },
      {
          q: 'The form takes about three minutes.',
          options: [{
            t: 'True',
            ok: true,
            why: '“It takes about three minutes.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“It takes about three minutes.”'
          }]
        },
      {
          q: 'The customer must bring extra documents today.',
          options: [{
            t: 'True',
            ok: false,
            why: '“you don’t have to bring anything extra today.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“you don’t have to bring anything extra today.”'
          }]
        },
      {
          q: 'A rule applies above a certain amount.',
          options: [{
            t: 'True',
            ok: true,
            why: '“above a certain amount.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“above a certain amount.”'
          }]
        }]
    }
  ]
});
