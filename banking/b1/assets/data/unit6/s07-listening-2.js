/* Unit 6 §7 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u6-s07', {
  book: { source: 'Banking B1', ref: 'Unit 6 · Part 3 · Listening (2)', part: '3', section: '7',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening (2)', title: 'Part 3 · Listening (2)' },
  objective: 'By the end of Part 3 you can predict what a customer asks about '
  + 'sending money, follow three transfer conversations, and identify the '
  + 'fee, the rate and the time quoted in each.',
  cards: [
    {
      id: 'c1',
      ref: '3D',
      bookRef: 'Unit 6 · 3D',
      visual: { spot: 'rate-board' },
      type: 'scene',
      scene: 'u6-dlg-3d',
      title: 'Collecting a transfer from abroad (longer) — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Customer:</b> My brother sent me money from abroad last Friday, '
  + 'but nothing has arrived.',
          say: 'My brother sent me money from abroad last Friday, but nothing has arrived.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> Could you tell me the date and the amount?',
          say: 'Could you tell me the date and the amount?',
          role: 'luca',
          who: 'Luca'
        },
        {
          h: '<b>Customer:</b> Friday the fourteenth. Five hundred.',
          say: 'Friday the fourteenth. Five hundred.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> May I ask whether he gave the bank your IBAN, or only '
  + 'your account number?',
          say: 'May I ask whether he gave the bank your IBAN, or only your account number?',
          role: 'luca',
          who: 'Luca'
        },
        {
          h: '<b>Customer:</b> I’m not sure. He gave the number from my card.',
          say: 'I’m not sure. He gave the number from my card.',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> That may be the problem. Money from abroad needs the '
  + 'IBAN and our BIC. Without them it can sit at a correspondent bank for '
  + 'days.',
          say: 'That may be the problem. Money from abroad needs the IBAN and our '
  + 'BIC. Without them it can sit at a correspondent bank for days.',
          role: 'luca',
          who: 'Luca'
        },
        {
          h: '<b>Customer:</b> What should I do now?',
          say: 'What should I do now?',
          role: 'customer',
          who: 'Customer'
        },
        {
          h: '<b>Luca:</b> I will write down your IBAN and our BIC. Send them to '
  + 'your brother today, and if nothing moves by Thursday, come back.',
          say: 'I will write down your IBAN and our BIC. Send them to your brother '
  + 'today, and if nothing moves by Thursday, come back.',
          role: 'luca',
          who: 'Luca'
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
      bookRef: 'Unit 6 · 3D',
      type: 'quizset',
      title: 'Collecting a transfer from abroad (longer)',
      instruction: 'Read and decide: True, False, or Not Given.',
      display: 'cards',
      items: [{
          q: 'The customer is certain her brother used her IBAN.',
          options: [{
            t: 'True',
            ok: false,
            why: '“I’m not sure. He gave the number from my card.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“I’m not sure. He gave the number from my card.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“I’m not sure. He gave the number from my card.”'
          }]
        },
      {
          q: 'A payment can wait at a correspondent bank for several days.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Without them it can sit at a correspondent bank for days.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Without them it can sit at a correspondent bank for days.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“Without them it can sit at a correspondent bank for days.”'
          }]
        },
      {
          q: 'The brother lives in Spain.',
          options: [{
            t: 'True',
            ok: false,
            why: 'The money came “from abroad”; no country is named.'
          },
            {
            t: 'False',
            ok: false,
            why: 'The money came “from abroad”; no country is named.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'The money came “from abroad”; no country is named.'
          }]
        }]
    },
    {
      id: 'c3',
      ref: '3E',
      bookRef: 'Unit 6 · 3E',
      type: 'dragmatch',
      title: 'Match the polite question',
      instruction: 'Match each indirect question from the listenings to what it asks for '
  + '(one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) the price of one currency in another' },
      { id: 'm-b', label: 'b) the account number abroad' },
      { id: 'm-c', label: 'c) the time the transfer needs' },
      { id: 'm-d', label: 'd) the beneficiary’s exact name' },
      { id: 'm-e', label: 'e) “Could you tell me your address?” (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“Could you tell me what the rate is today?”', accept: 'm-a',
          why: '<b>“Could you tell me what the rate is today?”</b> &mdash; the price '
              + 'of one currency in another' },
      { id: 't2', num: 2, label: '“May I ask whether you have her IBAN?”', accept: 'm-b',
          why: '<b>“May I ask whether you have her IBAN?”</b> &mdash; the account '
              + 'number abroad' },
      { id: 't3', num: 3, label: '“Do you know how long it will take?”', accept: 'm-c',
          why: '<b>“Do you know how long it will take?”</b> &mdash; the time the '
              + 'transfer needs' },
      { id: 't4', num: 4, label: '“Could you tell me the full name on the account?”', accept: 'm-d',
          why: '<b>“Could you tell me the full name on the account?”</b> &mdash; the '
              + 'beneficiary’s exact name' }]
    }
  ]
});
