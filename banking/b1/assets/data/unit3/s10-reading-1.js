/* Unit 3 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u3-s10', {
  book: { source: 'Banking B1', ref: 'Unit 3 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a bank\'s counter guidelines, find '
  + 'the quantifier that carries each rule, and compare the limits with '
  + 'those where you work.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 3 · 5A',
      visual: { spot: 'bank-counter' },
      type: 'discuss',
      title: 'Teller guidelines',
      instruction: 'Read the counter guidelines. Notice the quantifiers (much, many, a '
  + 'few, a little).<br>Answer the questions.',
      passage: {
      title: 'Harbour Bank — Guidelines for the Counter',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'These guidelines are the same in every Harbour Bank branch. Before '
  + 'you pay out cash, always check two things: the customer’s ID and the '
  + 'balance on the account. If the amount is large, ask a colleague to '
  + 'check with you. It takes a little time, but it prevents mistakes. '
  + 'Count notes twice. Count them once in the drawer and once in front of '
  + 'the customer. Many customers like to see the money counted, and a few '
  + 'will count it again themselves. That is normal, and you should never '
  + 'hurry them. Ask how many large notes the customer would like. Some '
  + 'want large notes because they are easier to carry; others want small '
  + 'notes. Give a receipt for every transaction, even a small one. '
  + 'Finally, remember that not much goes wrong at a quiet counter; most '
  + 'mistakes happen when there is a queue and too little time. If you '
  + 'feel rushed, slow down and say, “One moment, please.” A short pause '
  + 'is better than a wrong amount.',
          say: 'These guidelines are the same in every Harbour Bank branch. Before '
  + 'you pay out cash, always check two things: the customer’s ID and the '
  + 'balance on the account. If the amount is large, ask a colleague to '
  + 'check with you. It takes a little time, but it prevents mistakes. '
  + 'Count notes twice. Count them once in the drawer and once in front of '
  + 'the customer. Many customers like to see the money counted, and a few '
  + 'will count it again themselves. That is normal, and you should never '
  + 'hurry them. Ask how many large notes the customer would like. Some '
  + 'want large notes because they are easier to carry; others want small '
  + 'notes. Give a receipt for every transaction, even a small one. '
  + 'Finally, remember that not much goes wrong at a quiet counter; most '
  + 'mistakes happen when there is a queue and too little time. If you '
  + 'feel rushed, slow down and say, “One moment, please.” A short pause '
  + 'is better than a wrong amount.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What should you do if the amount is large?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'How many times should you count notes?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why do some customers want large notes?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'When do most mistakes happen?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What should you say if you feel rushed?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Who do these guidelines apply to?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 3 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Look back at the guidelines. Find one example of each '
  + 'quantifier.<br>Now complete these sentences about the counter.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. much: [[1]]'
        + '<br>'
        + '2. many: [[2]]'
        + '<br>'
        + '3. a few: [[3]]'
        + '<br>'
        + '4. a little: [[4]]'
        + '<br>'
        + '5. There isn’t [[5]] time when the queue is long.'
        + '</div>',
      answers: {
        '1': ['not much goes wrong at a quiet counter',
  'not much',
  'much'],
        '2': ['Many customers like to see the money counted',
  'many customers',
  'how many large notes',
  'many'],
        '3': ['a few will count it again themselves',
  'a few'],
        '4': ['It takes a little time',
  'a little time',
  'a little'],
        '5': ['much']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>not much goes wrong at a '
          + 'quiet counter, not much, much</b>.',
        '2': 'Any of the text\'s own, for example: <b>Many customers like to see '
          + 'the money counted, many customers, how many large notes</b>.',
        '3': 'Any of the text\'s own, for example: <b>a few will count it again '
          + 'themselves, a few</b>.',
        '4': 'Any of the text\'s own, for example: <b>It takes a little time, a '
          + 'little time, a little</b>.',
        '5': '<b>much</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 3 · 5C',
      type: 'discuss',
      title: 'A customer’s bank statement',
      instruction: 'Read the short statement note. What does each line show?',
      passage: {
      title: 'Reading a Statement',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'A statement is a list of everything that has happened on an account. '
  + 'Each line shows the date, a short description, the amount, and the '
  + 'balance after the transaction. A customer called the branch last week '
  + 'because she could not understand one line. It said “DD — CITY POWER — '
  + '85.00”. DD means direct debit: the customer gave the electricity '
  + 'company permission to collect the payment every month. Another line '
  + 'said “ATM — 14 MAR — 200.00”: a cash withdrawal from a machine. When '
  + 'you explain a statement, start with the date and read across the line '
  + 'slowly.',
          say: 'A statement is a list of everything that has happened on an account. '
  + 'Each line shows the date, a short description, the amount, and the '
  + 'balance after the transaction. A customer called the branch last week '
  + 'because she could not understand one line. It said “DD — CITY POWER — '
  + '85.00”. DD means direct debit: the customer gave the electricity '
  + 'company permission to collect the payment every month. Another line '
  + 'said “ATM — 14 MAR — 200.00”: a cash withdrawal from a machine. When '
  + 'you explain a statement, start with the date and read across the line '
  + 'slowly.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What four things does each line of a statement show?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does DD mean?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why did the customer call the branch?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'How should you explain a line to a customer?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
