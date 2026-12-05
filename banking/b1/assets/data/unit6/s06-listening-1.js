/* Unit 6 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u6-s06', {
  book: { source: 'Banking B1', ref: 'Unit 6 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict what a customer asks about '
  + 'sending money, follow three transfer conversations, and identify the '
  + 'fee, the rate and the time quoted in each.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 6 · 3A',
      visual: { spot: 'rate-board' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think the customer will ask about the rate, and then about the '
      + 'fee.”</p>',
      instruction: 'You will hear three conversations about moving money. What does a '
  + 'customer ask first?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 6 · 3B',
      type: 'scene',
      scene: 'u6-dlg-3b',
      title: 'Asking about the rate — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> Good morning. Could you tell me what the rate is today?',
          say: 'Good morning. Could you tell me what the rate is today?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Zeynep:</b> Good morning. We are buying at 4.28 and selling at 4.42.',
          say: 'Good morning. We are buying at 4.28 and selling at 4.42.',
          role: 'zeynep',
          who: 'Zeynep'
        },
        {
          h: '<b>Customer:</b> Why are there two numbers?',
          say: 'Why are there two numbers?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Zeynep:</b> The difference is called the spread. It is how the '
  + 'bank is paid for the service. There is no separate commission for '
  + 'cash.',
          say: 'The difference is called the spread. It is how the bank is paid for '
  + 'the service. There is no separate commission for cash.',
          role: 'zeynep',
          who: 'Zeynep'
        },
        {
          h: '<b>Customer:</b> I see. That is clearer than I expected.',
          say: 'I see. That is clearer than I expected.',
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
      bookRef: 'Unit 6 · 3B',
      type: 'quizset',
      title: 'Asking about the rate',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: Could '
  + 'you tell me what the rate is today? · We are buying at… and selling '
  + 'at… · The difference is called the spread.',
      display: 'cards',
      items: [{
          q: 'There is a separate commission for changing cash.',
          options: [{
            t: 'True',
            ok: false,
            why: '“There is no separate commission for cash.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“There is no separate commission for cash.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“There is no separate commission for cash.”'
          }]
        },
      {
          q: 'The bank buys at a lower number than it sells at.',
          options: [{
            t: 'True',
            ok: true,
            why: '“We are buying at 4.28 and selling at 4.42.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“We are buying at 4.28 and selling at 4.42.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“We are buying at 4.28 and selling at 4.42.”'
          }]
        },
      {
          q: 'The customer changes money today.',
          options: [{
            t: 'True',
            ok: false,
            why: 'He asks the rate and says it is clearer than he expected; he never '
            + 'says he changes any money.'
          },
            {
            t: 'False',
            ok: false,
            why: 'He asks the rate and says it is clearer than he expected; he never '
            + 'says he changes any money.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'He asks the rate and says it is clearer than he expected; he never '
            + 'says he changes any money.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 6 · 3C',
      type: 'scene',
      scene: 'u6-dlg-3c',
      title: 'Sending a transfer — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I would like to send three hundred to my daughter.',
          say: 'I would like to send three hundred to my daughter.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> Certainly. May I ask whether you have her IBAN?',
          say: 'Certainly. May I ask whether you have her IBAN?',
          role: 'luca',
          who: 'Luca'
        },
        {
          h: '<b>Customer:</b> Yes, here it is. Do you know how long it will take?',
          say: 'Yes, here it is. Do you know how long it will take?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> Usually one working day. Could you tell me the full name '
  + 'on the account, exactly as the bank has it?',
          say: 'Usually one working day. Could you tell me the full name on the '
  + 'account, exactly as the bank has it?',
          role: 'luca',
          who: 'Luca'
        },
        {
          h: '<b>Customer:</b> Maria Oliveira. Is the fee the same for any amount?',
          say: 'Maria Oliveira. Is the fee the same for any amount?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> Up to a thousand, yes — a flat twelve.',
          say: 'Up to a thousand, yes — a flat twelve.',
          role: 'luca',
          who: 'Luca'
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
      bookRef: 'Unit 6 · 3C',
      type: 'quizset',
      title: 'Sending a transfer',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'The customer has the beneficiary’s IBAN.',
          options: [{
            t: 'True',
            ok: true,
            why: '“May I ask whether you have her IBAN?” — “Yes, here it is.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“May I ask whether you have her IBAN?” — “Yes, here it is.”'
          }]
        },
      {
          q: 'The transfer usually takes one working day.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Usually one working day.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Usually one working day.”'
          }]
        },
      {
          q: 'The name on the account does not have to match exactly.',
          options: [{
            t: 'True',
            ok: false,
            why: '“the full name on the account, exactly as the bank has it.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“the full name on the account, exactly as the bank has it.”'
          }]
        },
      {
          q: 'The fee is twelve for amounts up to a thousand.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Up to a thousand, yes — a flat twelve.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Up to a thousand, yes — a flat twelve.”'
          }]
        }]
    }
  ]
});
