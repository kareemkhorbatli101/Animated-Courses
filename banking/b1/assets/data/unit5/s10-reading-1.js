/* Unit 5 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u5-s10', {
  book: { source: 'Banking B1', ref: 'Unit 5 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a digital-service notice for what '
  + 'the system does and when, find the passives that carry it, and say '
  + 'what the customer must do.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 5 · 5A',
      visual: { spot: 'atm' },
      type: 'discuss',
      title: 'The new Harbour app (a leaflet)',
      instruction: 'Read the leaflet. Notice the passive verbs.<br>Answer the questions.',
      passage: {
      title: 'Harbour Bank — Your Money, Everywhere',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'The Harbour app has been rebuilt, and the new version is available in '
  + 'every country where we operate. Your balance is shown as soon as you '
  + 'log in, and your last ten payments below it. Payments are made in '
  + 'three steps: the person is chosen, the amount is typed, and a code is '
  + 'sent to your phone. Nothing is paid until that code is entered. Your '
  + 'details are protected by two-factor authentication. Two different '
  + 'checks are made before you are let in: something you know, and '
  + 'something you have. Transfers abroad are now handled in the app as '
  + 'well. The rate and the fee are shown before you confirm, so nothing '
  + 'is hidden. Payments are usually received within one working day. A '
  + 'lost card can be frozen from the main screen in one tap, and unfrozen '
  + 'later. No data is stored on your phone, so if the phone is lost, your '
  + 'money is not at risk.',
          say: 'The Harbour app has been rebuilt, and the new version is available in '
  + 'every country where we operate. Your balance is shown as soon as you '
  + 'log in, and your last ten payments below it. Payments are made in '
  + 'three steps: the person is chosen, the amount is typed, and a code is '
  + 'sent to your phone. Nothing is paid until that code is entered. Your '
  + 'details are protected by two-factor authentication. Two different '
  + 'checks are made before you are let in: something you know, and '
  + 'something you have. Transfers abroad are now handled in the app as '
  + 'well. The rate and the fee are shown before you confirm, so nothing '
  + 'is hidden. Payments are usually received within one working day. A '
  + 'lost card can be frozen from the main screen in one tap, and unfrozen '
  + 'later. No data is stored on your phone, so if the phone is lost, your '
  + 'money is not at risk.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What three steps are a payment made in?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What are the two checks in two-factor authentication?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is shown before you confirm an international transfer?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What can be done if a card is lost?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why is your money safe if the phone is lost?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 5 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Look back at the leaflet. Find three passive verbs.<br>Now rewrite '
  + 'these active sentences as the leaflet would write them.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Passive verb 1: [[1]]'
        + '<br>'
        + '2. Passive verb 2: [[2]]'
        + '<br>'
        + '3. Passive verb 3: [[3]]'
        + '<br>'
        + '4. We show your balance at once. → [[4]]'
        + '<br>'
        + '5. We send a code to your phone. → [[5]]'
        + '<br>'
        + '6. We do not store any data on your phone. → [[6]]'
        + '</div>',
      answers: {
        '1': ['has been rebuilt',
  'is shown',
  'are made',
  'is chosen',
  'is typed',
  'is sent',
  'is paid',
  'is entered',
  'are protected',
  'are handled',
  'are shown',
  'are received',
  'can be frozen',
  'is stored',
  'are let in'],
        '2': ['has been rebuilt',
  'is shown',
  'are made',
  'is chosen',
  'is typed',
  'is sent',
  'is paid',
  'is entered',
  'are protected',
  'are handled',
  'are shown',
  'are received',
  'can be frozen',
  'is stored',
  'are let in'],
        '3': ['has been rebuilt',
  'is shown',
  'are made',
  'is chosen',
  'is typed',
  'is sent',
  'is paid',
  'is entered',
  'are protected',
  'are handled',
  'are shown',
  'are received',
  'can be frozen',
  'is stored',
  'are let in'],
        '4': ['Your balance is shown at once.',
  'Your balance is shown at once',
  'The balance is shown at once.'],
        '5': ['A code is sent to your phone.',
  'A code is sent to your phone'],
        '6': ['No data is stored on your phone.',
  'No data is stored on your phone',
  'Data is not stored on your phone.']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>has been rebuilt, is shown, '
          + 'are made</b>.',
        '2': 'Any of the text\'s own, for example: <b>has been rebuilt, is shown, '
          + 'are made</b>.',
        '3': 'Any of the text\'s own, for example: <b>has been rebuilt, is shown, '
          + 'are made</b>.',
        '4': 'Any of the text\'s own, for example: <b>Your balance is shown at '
          + 'once., Your balance is shown at once, The balance is shown at '
          + 'once.</b>.',
        '5': 'Any of the text\'s own, for example: <b>A code is sent to your '
          + 'phone., A code is sent to your phone</b>.',
        '6': 'Any of the text\'s own, for example: <b>No data is stored on your '
          + 'phone., No data is stored on your phone, Data is not stored on your '
          + 'phone.</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 5 · 5C',
      type: 'discuss',
      title: 'Should you trust the advert?',
      instruction: 'Read the short note. What is the difference between a bank message '
  + 'and a scam message?',
      passage: {
      title: 'Two Messages, One Difference',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'A customer received two messages one morning. The first: “Your '
  + 'payment of 240 has been received. No action is needed.” The second: '
  + '“Your account has been blocked. Click here within one hour.” Both '
  + 'looked official. The first was from the bank. The second was not. A '
  + 'real message tells you what has happened. A false message tells you '
  + 'to act now, and gives you a link. The bank never asks for a password '
  + 'or a one-time code, and it never gives a deadline of one hour. If a '
  + 'message makes you feel in a hurry, that feeling is the warning.',
          say: 'A customer received two messages one morning. The first: “Your '
  + 'payment of 240 has been received. No action is needed.” The second: '
  + '“Your account has been blocked. Click here within one hour.” Both '
  + 'looked official. The first was from the bank. The second was not. A '
  + 'real message tells you what has happened. A false message tells you '
  + 'to act now, and gives you a link. The bank never asks for a password '
  + 'or a one-time code, and it never gives a deadline of one hour. If a '
  + 'message makes you feel in a hurry, that feeling is the warning.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What did the first message say had happened?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What two things made the second message false?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does a bank never ask for?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
