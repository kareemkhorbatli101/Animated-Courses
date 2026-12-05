/* Unit 4 §6 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u4-s06', {
  book: { source: 'Banking B1', ref: 'Unit 4 · Part 3 · Listening', part: '3', section: '6',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening', title: 'Part 3 · Listening' },
  objective: 'By the end of Part 3 you can predict what a customer asks about a '
  + 'product, follow three product conversations, and identify which '
  + 'product was recommended and on what grounds.',
  cards: [
    {
      id: 'c1',
      ref: '3A',
      bookRef: 'Unit 4 · 3A',
      visual: { spot: 'bank-card' },
      type: 'study',
      title: 'Before you listen (predict)',
      html: '<p>“I think they will ask about the rate, the fees, and how soon they '
      + 'can take the money out.”</p>',
      instruction: 'You will hear customers choosing products. What questions do '
  + 'customers ask before they choose?',
      doneLabel: 'I have read this'
    },
    {
      id: 'c2',
      ref: '3B',
      bookRef: 'Unit 4 · 3B',
      type: 'scene',
      scene: 'u4-dlg-3b',
      title: 'Choosing an account — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> I’d like to open a savings account, but I don’t know '
  + 'which one.',
          say: 'I’d like to open a savings account, but I don’t know which one.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Diego:</b> Of course. How soon might you need the money?',
          say: 'Of course. How soon might you need the money?',
          role: 'diego',
          who: 'Diego'
        },
        {
          h: '<b>Customer:</b> Maybe in a year. Maybe not.',
          say: 'Maybe in a year. Maybe not.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Diego:</b> Then the Step Saver is probably better than the Fixed '
  + '12. It pays a little less, but you can take money out twice a year.',
          say: 'Then the Step Saver is probably better than the Fixed 12. It pays a '
  + 'little less, but you can take money out twice a year.',
          role: 'diego',
          who: 'Diego'
        },
        {
          h: '<b>Customer:</b> That sounds safer for me.',
          say: 'That sounds safer for me.',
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
      bookRef: 'Unit 4 · 3B',
      type: 'quizset',
      title: 'Choosing an account',
      instruction: 'Read and decide: True, False, or Not Given.<br>Useful language: How '
  + 'soon might you need the money? · It pays a little less, but… · That '
  + 'sounds safer for me.',
      display: 'cards',
      items: [{
          q: 'The Fixed 12 pays less than the Step Saver.',
          options: [{
            t: 'True',
            ok: false,
            why: 'The other way round: the Step Saver “pays a little less” than the Fixed 12.'
          },
            {
            t: 'False',
            ok: true,
            why: 'The other way round: the Step Saver “pays a little less” than the Fixed 12.'
          },
            {
            t: 'Not Given',
            ok: false,
            why: 'The other way round: the Step Saver “pays a little less” than the Fixed 12.'
          }]
        },
      {
          q: 'The customer may need the money within a year.',
          options: [{
            t: 'True',
            ok: true,
            why: '“How soon might you need the money?” — “Maybe in a year.” That is why '
            + 'Diego steers her away from the twelve-month fix.'
          },
            {
            t: 'False',
            ok: false,
            why: '“How soon might you need the money?” — “Maybe in a year.” That is why '
            + 'Diego steers her away from the twelve-month fix.'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“How soon might you need the money?” — “Maybe in a year.” That is why '
            + 'Diego steers her away from the twelve-month fix.'
          }]
        },
      {
          q: 'The customer already has an account at this bank.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Nobody says whether she already banks here.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Nobody says whether she already banks here.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Nobody says whether she already banks here.'
          }]
        }]
    },
    {
      id: 'c4',
      ref: '3C',
      bookRef: 'Unit 4 · 3C',
      type: 'scene',
      scene: 'u4-dlg-3c',
      title: 'A product recommendation — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> My shop is growing. I need to buy a van, about eight '
  + 'thousand.',
          say: 'My shop is growing. I need to buy a van, about eight thousand.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Priya:</b> Then a business loan is better than an overdraft for '
  + 'that amount. An overdraft is more expensive over a long period.',
          say: 'Then a business loan is better than an overdraft for that amount. An '
  + 'overdraft is more expensive over a long period.',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Customer:</b> How long would I repay it?',
          say: 'How long would I repay it?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Priya:</b> Up to five years. The longer the term, the smaller the '
  + 'monthly instalment — but the more interest you pay in total.',
          say: 'Up to five years. The longer the term, the smaller the monthly '
  + 'instalment — but the more interest you pay in total.',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Customer:</b> I see. I’d like the shortest term I can manage.',
          say: 'I see. I’d like the shortest term I can manage.',
          role: 'customer',
          who: 'Customer'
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
      bookRef: 'Unit 4 · 3C',
      type: 'quizset',
      title: 'A product recommendation',
      instruction: 'Read and decide: True or False.',
      display: 'cards',
      items: [{
          q: 'An overdraft is cheaper than a loan over a long period.',
          options: [{
            t: 'True',
            ok: false,
            why: '“An overdraft is more expensive over a long period.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“An overdraft is more expensive over a long period.”'
          }]
        },
      {
          q: 'The customer wants to buy a vehicle for the business.',
          options: [{
            t: 'True',
            ok: true,
            why: '“My shop is growing. I need to buy a van.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“My shop is growing. I need to buy a van.”'
          }]
        },
      {
          q: 'A longer term means a smaller monthly payment.',
          options: [{
            t: 'True',
            ok: true,
            why: '“The longer the term, the smaller the monthly instalment.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“The longer the term, the smaller the monthly instalment.”'
          }]
        },
      {
          q: 'The customer prefers a long term.',
          options: [{
            t: 'True',
            ok: false,
            why: '“I’d like the shortest term I can manage.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“I’d like the shortest term I can manage.”'
          }]
        }]
    }
  ]
});
