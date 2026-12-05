/* Unit 8 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u8-s10', {
  book: { source: 'Banking B1', ref: 'Unit 8 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a procedure note for what is '
  + 'mandatory and what is not, find the obligation language that carries '
  + 'it, and say what happens if a step is missed.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 8 · 5A',
      visual: { spot: 'kyc-check' },
      type: 'discuss',
      title: 'A staff compliance guide',
      instruction: 'Read the staff guide. Notice must, mustn’t and don’t have '
  + 'to.<br>Answer the questions.',
      passage: {
      title: 'Harbour Bank — What Every Member of Staff Must Know',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Harbour Bank works in six countries, and each has its own rule book. '
  + 'Some rules are international; others are local. You must follow both, '
  + 'and where they differ, the stricter one. Before an account is opened, '
  + 'you must verify the customer’s identity with a current official '
  + 'document and screen the name against the sanctions lists. You don’t '
  + 'have to ask for two documents if the first is current. Above the '
  + 'local reporting threshold, you must ask about the source of the funds '
  + 'and complete the form. You mustn’t guess: if you are unsure, escalate '
  + 'it to the compliance officer. You don’t have to decide alone. If a '
  + 'report is made, you mustn’t tell the customer. It is a rule in every '
  + 'country where we operate, and it protects you as well as the case. '
  + 'Records must be kept for at least five years, longer in some '
  + 'countries. Nobody has ever been disciplined here for escalating '
  + 'something that turned out to be nothing.',
          say: 'Harbour Bank works in six countries, and each has its own rule book. '
  + 'Some rules are international; others are local. You must follow both, '
  + 'and where they differ, the stricter one. Before an account is opened, '
  + 'you must verify the customer’s identity with a current official '
  + 'document and screen the name against the sanctions lists. You don’t '
  + 'have to ask for two documents if the first is current. Above the '
  + 'local reporting threshold, you must ask about the source of the funds '
  + 'and complete the form. You mustn’t guess: if you are unsure, escalate '
  + 'it to the compliance officer. You don’t have to decide alone. If a '
  + 'report is made, you mustn’t tell the customer. It is a rule in every '
  + 'country where we operate, and it protects you as well as the case. '
  + 'Records must be kept for at least five years, longer in some '
  + 'countries. Nobody has ever been disciplined here for escalating '
  + 'something that turned out to be nothing.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What must you do if an international rule and a local rule differ?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What two things must be done before an account is opened?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'When don’t you have to ask for a second document?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What must you do if you are unsure whether something is unusual?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why mustn’t staff tell a customer that a report has been made?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 8 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Look back at the guide. Find one example of each form.<br>Now '
  + 'complete these sentences about the rules.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. must: [[1]]'
        + '<br>'
        + '2. mustn’t: [[2]]'
        + '<br>'
        + '3. don’t have to: [[3]]'
        + '<br>'
        + '4. You [[4]] keep the records for at least five years.'
        + '<br>'
        + '5. You [[5]] decide alone; you can escalate.'
        + '</div>',
      answers: {
        '1': ['you must verify the customer\'s identity',
  'you must verify the customer’s identity',
  'You must follow both',
  'Records must be kept',
  'you must ask about the source of the funds',
  'must'],
        '2': ['You mustn\'t guess',
  'You mustn’t guess',
  'you mustn\'t tell the customer',
  'you mustn’t tell the customer',
  'mustn\'t',
  'mustn’t'],
        '3': ['You don\'t have to ask for two documents',
  'You don’t have to ask for two documents',
  'You don\'t have to decide alone',
  'You don’t have to decide alone',
  'don\'t have to',
  'don’t have to'],
        '4': ['must'],
        '5': ['don\'t have to',
  'don’t have to',
  'do not have to']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>you must verify the '
          + 'customer\'s identity, you must verify the customer’s identity, You '
          + 'must follow both</b>.',
        '2': 'Any of the text\'s own, for example: <b>You mustn\'t guess, You '
          + 'mustn’t guess, you mustn\'t tell the customer</b>.',
        '3': 'Any of the text\'s own, for example: <b>You don\'t have to ask for '
          + 'two documents, You don’t have to ask for two documents, You don\'t '
          + 'have to decide alone</b>.',
        '4': '<b>must</b>.',
        '5': '<b>don\'t have to</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 8 · 5C',
      type: 'discuss',
      title: 'Why the rules protect you',
      instruction: 'Read the short note. Who do the rules protect?',
      passage: {
      title: 'The Rule Is Your Friend',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'New staff often think the compliance rules are there to protect the '
  + 'bank. They are, but not only. If you follow the rule and complete the '
  + 'form, nobody can later ask why you did not. If you escalate something '
  + 'and it turns out to be nothing, no harm is done. If you do not '
  + 'escalate, and it turns out to be something, the question will be '
  + 'asked. They also protect you from pressure. A customer who is angry '
  + 'is arguing with the rule, not with you, and you can say so politely. '
  + 'In an international bank the rule is the same in every branch, so '
  + 'nobody has to invent an answer alone.',
          say: 'New staff often think the compliance rules are there to protect the '
  + 'bank. They are, but not only. If you follow the rule and complete the '
  + 'form, nobody can later ask why you did not. If you escalate something '
  + 'and it turns out to be nothing, no harm is done. If you do not '
  + 'escalate, and it turns out to be something, the question will be '
  + 'asked. They also protect you from pressure. A customer who is angry '
  + 'is arguing with the rule, not with you, and you can say so politely. '
  + 'In an international bank the rule is the same in every branch, so '
  + 'nobody has to invent an answer alone.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'Who do new staff think the rules protect?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What happens if you escalate something that turns out to be nothing?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'How do the rules protect staff from pressure?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
