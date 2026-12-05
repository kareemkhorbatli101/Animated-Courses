/* Unit 7 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u7-s06', {
  book: { source: 'Banking B1', ref: 'Unit 7 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict how a scam call opens, follow '
  + 'three conversations about fraud, and identify what the caller wanted '
  + 'and what gave them away.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 7 · 3A',
      visual: { spot: 'phishing' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think the customer will say that something strange has '
      + 'happened, and that she is frightened.”</p>',
      instruction: 'You will hear three conversations about security. What does a worried '
  + 'customer say first?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 7 · 3B',
      type: 'scene',
      scene: 'u7-dlg-3b',
      title: 'A suspicious message — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I got a text saying my account will be closed in one hour.',
          say: 'I got a text saying my account will be closed in one hour.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Elif:</b> Thank you for calling us instead of clicking. That '
  + 'message is not from us.',
          say: 'Thank you for calling us instead of clicking. That message is not from us.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Customer:</b> How can you be sure?',
          say: 'How can you be sure?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Elif:</b> If a message gives you a deadline of one hour, it is a '
  + 'scam. The bank never does that, in any country.',
          say: 'If a message gives you a deadline of one hour, it is a scam. The bank '
  + 'never does that, in any country.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Customer:</b> Should I do anything?',
          say: 'Should I do anything?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Elif:</b> Delete it. If you clicked the link, tell me now and we '
  + 'will change your password.',
          say: 'Delete it. If you clicked the link, tell me now and we will change '
  + 'your password.',
          role: 'elif',
          who: 'Elif'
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
      bookRef: 'Unit 7 · 3B',
      type: 'quizset',
      title: 'A suspicious message',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: Thank '
  + 'you for calling us instead of clicking. · That message is not from '
  + 'us. · If you clicked the link, tell me now.',
      display: 'cards',
      items: [{
          q: 'The message came from the bank.',
          options: [{
            t: 'True',
            ok: false,
            why: '“That message is not from us.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“That message is not from us.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“That message is not from us.”'
          }]
        },
      {
          q: 'A one-hour deadline is a sign of a scam.',
          options: [{
            t: 'True',
            ok: true,
            why: '“If a message gives you a deadline of one hour, it is a scam.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“If a message gives you a deadline of one hour, it is a scam.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“If a message gives you a deadline of one hour, it is a scam.”'
          }]
        },
      {
          q: 'The customer clicked the link.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Elif says “if you clicked the link, tell me now” and he never answers.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Elif says “if you clicked the link, tell me now” and he never answers.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Elif says “if you clicked the link, tell me now” and he never answers.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 7 · 3C',
      type: 'scene',
      scene: 'u7-dlg-3c',
      title: 'Blocking a lost card — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I can’t find my card. I think I left it in a shop.',
          say: 'I can’t find my card. I think I left it in a shop.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> I can block it now. May I ask when you last used it?',
          say: 'I can block it now. May I ask when you last used it?',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> About an hour ago.',
          say: 'About an hour ago.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> Good. If a payment appears after that time, we will '
  + 'refund it. A new card will be posted today and should arrive in three '
  + 'days.',
          say: 'Good. If a payment appears after that time, we will refund it. A new '
  + 'card will be posted today and should arrive in three days.',
          role: 'grace',
          who: 'Grace'
        },
        {
          h: '<b>Customer:</b> And if I find the old one?',
          say: 'And if I find the old one?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Grace:</b> Once a card is blocked, it cannot be used again. Please '
  + 'cut it up.',
          say: 'Once a card is blocked, it cannot be used again. Please cut it up.',
          role: 'grace',
          who: 'Grace'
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
      bookRef: 'Unit 7 · 3C',
      type: 'quizset',
      title: 'Blocking a lost card',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'The card can be unblocked if the customer finds it.',
          options: [{
            t: 'True',
            ok: false,
            why: '“Once a card is blocked, it cannot be used again. Please cut it up.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“Once a card is blocked, it cannot be used again. Please cut it up.”'
          }]
        },
      {
          q: 'Payments after the lost time will be refunded.',
          options: [{
            t: 'True',
            ok: true,
            why: '“If a payment appears after that time, we will refund it.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“If a payment appears after that time, we will refund it.”'
          }]
        },
      {
          q: 'The new card arrives the same day.',
          options: [{
            t: 'True',
            ok: false,
            why: '“posted today and should arrive in three days.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“posted today and should arrive in three days.”'
          }]
        },
      {
          q: 'Nothing can be spent on a blocked card.',
          options: [{
            t: 'True',
            ok: true,
            why: '“it cannot be used again.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“it cannot be used again.”'
          }]
        }]
    }
  ]
});
