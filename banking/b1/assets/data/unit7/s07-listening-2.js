/* Unit 7 §7 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u7-s07', {
  book: { source: 'Banking B1', ref: 'Unit 7 · Part 3 · Listening (2)', part: '3', section: '7',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening (2)', title: 'Part 3 · Listening (2)' },
  objective: 'By the end of Part 3 you can predict how a scam call opens, follow '
  + 'three conversations about fraud, and identify what the caller wanted '
  + 'and what gave them away.',
  cards: [
    {
      id: 'c1',
      ref: '3D',
      bookRef: 'Unit 7 · 3D',
      visual: { spot: 'phishing' },
      type: 'scene',
      scene: 'u7-dlg-3d',
      title: 'Staying safe — advice (longer) — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Elif:</b> Three rules, and they are the same in every branch of '
  + 'this bank.',
          say: 'Three rules, and they are the same in every branch of this bank.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Elif:</b> First, codes. If someone asks you for a one-time code, '
  + 'that person is not from the bank. We never ask.',
          say: 'First, codes. If someone asks you for a one-time code, that person is '
  + 'not from the bank. We never ask.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Elif:</b> Second, hurry. If a call makes you feel you must act '
  + 'within minutes, stop. Fraud works on hurry, and if you slow down most '
  + 'scams fail.',
          say: 'Second, hurry. If a call makes you feel you must act within minutes, '
  + 'stop. Fraud works on hurry, and if you slow down most scams fail.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Elif:</b> Third, the number. Call the number printed on your card, '
  + 'not the one in the message. A caller can say any name.',
          say: 'Third, the number. Call the number printed on your card, not the one '
  + 'in the message. A caller can say any name.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Elif:</b> And if you make a mistake, tell us at once. If you '
  + 'report it in the first hour, we can usually stop the money.',
          say: 'And if you make a mistake, tell us at once. If you report it in the '
  + 'first hour, we can usually stop the money.',
          role: 'elif',
          who: 'Elif'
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
      bookRef: 'Unit 7 · 3D',
      type: 'quizset',
      title: 'Staying safe — advice (longer)',
      instruction: 'Read and decide: True, False, or Not Given.',
      display: 'cards',
      items: [{
          q: 'The bank sometimes asks for a one-time code.',
          options: [{
            t: 'True',
            ok: false,
            why: '“If someone asks you for a one-time code, that person is not from the '
            + 'bank. We never ask.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“If someone asks you for a one-time code, that person is not from the '
            + 'bank. We never ask.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“If someone asks you for a one-time code, that person is not from the '
            + 'bank. We never ask.”'
          }]
        },
      {
          q: 'Calling the number in a message is safer than the number on the card.',
          options: [{
            t: 'True',
            ok: false,
            why: 'The other way round: “Call the number printed on your card, not the '
            + 'one in the message.”'
          },
            {
            t: 'False',
            ok: true,
            why: 'The other way round: “Call the number printed on your card, not the '
            + 'one in the message.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: 'The other way round: “Call the number printed on your card, not the '
            + 'one in the message.”'
          }]
        },
      {
          q: 'Most customers in the room have been victims of fraud.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Elif gives three rules to the room and says nothing about who has '
            + 'been defrauded.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Elif gives three rules to the room and says nothing about who has '
            + 'been defrauded.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Elif gives three rules to the room and says nothing about who has '
            + 'been defrauded.'
          }]
        }]
    },
    {
      id: 'c3',
      ref: '3E',
      bookRef: 'Unit 7 · 3E',
      type: 'dragmatch',
      title: 'Match the safe response',
      instruction: 'Match each situation to the safe response (one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) delete it and call the bank' },
      { id: 'm-b', label: 'b) end the call; the bank never asks' },
      { id: 'm-c', label: 'c) call and have it blocked' },
      { id: 'm-d', label: 'd) tell the bank at once and change it' },
      { id: 'm-e', label: 'e) send the code to the caller (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'A text gives you a one-hour deadline', accept: 'm-a',
          why: '<b>A text gives you a one-hour deadline</b> &mdash; delete it and '
              + 'call the bank' },
      { id: 't2', num: 2, label: 'A caller asks for your one-time code', accept: 'm-b',
          why: '<b>A caller asks for your one-time code</b> &mdash; end the call; the '
              + 'bank never asks' },
      { id: 't3', num: 3, label: 'You cannot find your card', accept: 'm-c',
          why: '<b>You cannot find your card</b> &mdash; call and have it blocked' },
      { id: 't4', num: 4, label: 'You clicked a link and typed your password', accept: 'm-d',
          why: '<b>You clicked a link and typed your password</b> &mdash; tell the '
              + 'bank at once and change it' }]
    }
  ]
});
