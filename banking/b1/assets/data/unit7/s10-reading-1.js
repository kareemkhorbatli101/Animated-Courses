/* Unit 7 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u7-s10', {
  book: { source: 'Banking B1', ref: 'Unit 7 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a security notice for the rule and '
  + 'the reason behind it, find the conditionals that carry it, and say '
  + 'what a customer should do first.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 7 · 5A',
      visual: { spot: 'phishing' },
      type: 'discuss',
      title: 'Stay safe: security tips',
      instruction: 'Read the customer leaflet. Notice the conditionals.<br>Answer the questions.',
      passage: {
      title: 'Harbour Bank — Six Rules That Keep Your Money Safe',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'If you follow six simple rules, most fraud will never reach you. One: '
  + 'never share a one-time code. If somebody asks you for a code, that '
  + 'person is not from this bank. Two: slow down. If a message or a call '
  + 'makes you feel you must act within minutes, it is almost certainly a '
  + 'scam. Fraud works on hurry. Three: use the number on your card. If '
  + 'you want to check whether a call was real, hang up and call the '
  + 'number printed on it. A caller can claim any name. Four: cover the '
  + 'keypad. If you cover your hand when you type your PIN, a camera above '
  + 'the machine sees nothing. Five: check your statement. If you look at '
  + 'your payments once a week, you will see a wrong one early, while it '
  + 'can still be stopped. Six: tell us at once. If you report something '
  + 'in the first hour, we can usually stop the money; if you wait a week, '
  + 'it is much harder. We would always rather have a false alarm than a '
  + 'late one.',
          say: 'If you follow six simple rules, most fraud will never reach you. One: '
  + 'never share a one-time code. If somebody asks you for a code, that '
  + 'person is not from this bank. Two: slow down. If a message or a call '
  + 'makes you feel you must act within minutes, it is almost certainly a '
  + 'scam. Fraud works on hurry. Three: use the number on your card. If '
  + 'you want to check whether a call was real, hang up and call the '
  + 'number printed on it. A caller can claim any name. Four: cover the '
  + 'keypad. If you cover your hand when you type your PIN, a camera above '
  + 'the machine sees nothing. Five: check your statement. If you look at '
  + 'your payments once a week, you will see a wrong one early, while it '
  + 'can still be stopped. Six: tell us at once. If you report something '
  + 'in the first hour, we can usually stop the money; if you wait a week, '
  + 'it is much harder. We would always rather have a false alarm than a '
  + 'late one.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What does the leaflet say about anyone who asks for a code?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why does fraud work on hurry?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Which number should a customer call to check a call?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why should a customer look at the statement each week?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is the difference between reporting in the first hour and '
              + 'waiting a week?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 7 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Look back at the leaflet. Find two zero conditionals and one first '
  + 'conditional.<br>Now complete these sentences about safety.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Zero conditional 1: [[1]]'
        + '<br>'
        + '2. Zero conditional 2: [[2]]'
        + '<br>'
        + '3. First conditional: [[3]]'
        + '<br>'
        + '4. If you [[4]] (cover) the keypad, nobody can see your PIN.'
        + '<br>'
        + '5. If you report it today, we [[5]] (can) stop the payment.'
        + '</div>',
      answers: {
        '1': ['If somebody asks you for a code, that person is not from this bank.',
  'If a message or a call makes you feel you must act within minutes, it '
    + 'is almost certainly a scam.',
  'If you cover your hand when you type your PIN, a camera above the '
    + 'machine sees nothing.',
  'If you want to check whether a call was real, hang up and call the '
    + 'number printed on it.'],
        '2': ['If somebody asks you for a code, that person is not from this bank.',
  'If a message or a call makes you feel you must act within minutes, it '
    + 'is almost certainly a scam.',
  'If you cover your hand when you type your PIN, a camera above the '
    + 'machine sees nothing.',
  'If you want to check whether a call was real, hang up and call the '
    + 'number printed on it.'],
        '3': ['If you look at your payments once a week, you will see a wrong one early.',
  'If you look at your payments once a week, you will see a wrong one '
    + 'early, while it can still be stopped.',
  'If you follow six simple rules, most fraud will never reach you.'],
        '4': ['cover'],
        '5': ['can']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>If somebody asks you for a '
          + 'code, that person is not from this bank., If a message or a call '
          + 'makes you feel you must act within minutes, it is almost certainly a '
          + 'scam., If you cover your hand when you type your PIN, a camera above '
          + 'the machine sees nothing.</b>.',
        '2': 'Any of the text\'s own, for example: <b>If somebody asks you for a '
          + 'code, that person is not from this bank., If a message or a call '
          + 'makes you feel you must act within minutes, it is almost certainly a '
          + 'scam., If you cover your hand when you type your PIN, a camera above '
          + 'the machine sees nothing.</b>.',
        '3': 'Any of the text\'s own, for example: <b>If you look at your payments '
          + 'once a week, you will see a wrong one early., If you look at your '
          + 'payments once a week, you will see a wrong one early, while it can '
          + 'still be stopped., If you follow six simple rules, most fraud will '
          + 'never reach you.</b>.',
        '4': '<b>cover</b>.',
        '5': '<b>can</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 7 · 5C',
      type: 'discuss',
      title: 'A close call',
      instruction: 'Read the short story. What stopped the fraud?',
      passage: {
      title: 'One Question Saved It',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'A customer in her seventies received a call. The caller knew her '
  + 'name, her bank and the last four digits of her card. He said there '
  + 'had been an unauthorised payment and that her money had to be moved. '
  + 'She almost agreed. Then she asked one question: “Can I call you back '
  + 'on the number on my card?” The caller said no, there was no time. '
  + 'That was the moment she knew. She put the phone down and called the '
  + 'branch. The money was never moved. She says now that the caller knew '
  + 'everything except one thing: a real bank is always happy to be called '
  + 'back.',
          say: 'A customer in her seventies received a call. The caller knew her '
  + 'name, her bank and the last four digits of her card. He said there '
  + 'had been an unauthorised payment and that her money had to be moved. '
  + 'She almost agreed. Then she asked one question: “Can I call you back '
  + 'on the number on my card?” The caller said no, there was no time. '
  + 'That was the moment she knew. She put the phone down and called the '
  + 'branch. The money was never moved. She says now that the caller knew '
  + 'everything except one thing: a real bank is always happy to be called '
  + 'back.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What did the caller already know about her?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What one question did she ask?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What was the caller’s answer, and why did it matter?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
