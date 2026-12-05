/* Unit 2 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u2-s10', {
  book: { source: 'Banking B1', ref: 'Unit 2 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a branch\'s service guidelines for '
  + 'what staff must and may do, find the polite modals that carry it, and '
  + 'compare the guidelines with your own bank\'s.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 2 · 5A',
      visual: { spot: 'queue' },
      type: 'quizset',
      title: 'Customer service guidelines',
      instruction: 'Read the branch guidelines. Notice the polite modals (can, could, '
  + 'may).<br>Decide: True or False.',
      display: 'cards',
      items: [{
          q: 'Staff should say “Give me your ID.”',
          options: [{
            t: 'True',
            ok: false,
            why: 'The guidelines say the opposite: “Instead of ‘Give me your ID’, say '
            + '‘Could I see your ID, please?’”'
          },
            {
            t: 'False',
            ok: true,
            why: 'The guidelines say the opposite: “Instead of ‘Give me your ID’, say '
            + '‘Could I see your ID, please?’”'
          }]
        },
      {
          q: '‘Please’ and ‘thank you’ are important.',
          options: [{
            t: 'True',
            ok: true,
            why: '“Small words like ‘please’ and ‘thank you’ make a big difference.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“Small words like ‘please’ and ‘thank you’ make a big difference.”'
          }]
        },
      {
          q: 'Staff should explain the next step to customers.',
          options: [{
            t: 'True',
            ok: true,
            why: '“explain each step clearly … tell them what will happen next.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“explain each step clearly … tell them what will happen next.”'
          }]
        },
      {
          q: 'It is fine to argue with an upset customer.',
          options: [{
            t: 'True',
            ok: false,
            why: '“Never argue with a customer.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“Never argue with a customer.”'
          }]
        },
      {
          q: 'Staff should stay calm if there is a problem.',
          options: [{
            t: 'True',
            ok: true,
            why: '“if there is a problem, stay calm.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“if there is a problem, stay calm.”'
          }]
        },
      {
          q: 'A warm goodbye leaves a good impression.',
          options: [{
            t: 'True',
            ok: true,
            why: '“end the conversation warmly. A simple ‘Have a nice day’ leaves a '
            + 'good final impression.”'
          },
            {
            t: 'False',
            ok: false,
            why: '“end the conversation warmly. A simple ‘Have a nice day’ leaves a '
            + 'good final impression.”'
          }]
        }]
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 2 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Find in the guidelines two polite requests using could or may. Write '
  + 'them below.<br>Now make these commands polite, like the guidelines.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Request 1 (could): [[1]]'
        + '<br>'
        + '2. Request 2 (may): [[2]]'
        + '<br>'
        + '3. “Give me your card.” → [[3]]'
        + '<br>'
        + '4. “Wait here.” → [[4]]'
        + '</div>',
      answers: {
        '1': ['Could I see your ID, please?'],
        '2': ['How may I help you?',
  'Good morning. How may I help you?'],
        '3': ['Could I see your card, please?',
  'May I see your card, please?',
  'Could you give me your card, please?',
  'Could I see your card?'],
        '4': ['Could you wait here, please?',
  'Could you wait a moment, please?',
  'May I ask you to wait here, please?',
  'Could you wait here?']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>Could I see your ID, please?</b>.',
        '2': 'Any of the text\'s own, for example: <b>How may I help you?, Good '
          + 'morning. How may I help you?</b>.',
        '3': 'Any of the text\'s own, for example: <b>Could I see your card, '
          + 'please?, May I see your card, please?, Could you give me your card, '
          + 'please?</b>.',
        '4': 'Any of the text\'s own, for example: <b>Could you wait here, please?, '
          + 'Could you wait a moment, please?, May I ask you to wait here, '
          + 'please?</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 2 · 5C',
      type: 'scene',
      scene: 'u2-dlg-5c',
      title: 'A training dialogue — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Marta:</b> Ana, remember to greet every customer first. A smile '
  + 'helps a lot.',
          say: 'Ana, remember to greet every customer first. A smile helps a lot.',
          role: 'marta',
          who: 'Marta'
        },
        {
          h: '<b>Ana:</b> Of course. And if a customer is angry?',
          say: 'Of course. And if a customer is angry?',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Marta:</b> Stay calm. Apologise, and never argue. You can say, '
  + '“I’m sorry for the wait. How can I help you now?”',
          say: 'Stay calm. Apologise, and never argue. You can say, “I’m sorry for '
  + 'the wait. How can I help you now?”',
          role: 'marta',
          who: 'Marta'
        },
        {
          h: '<b>Ana:</b> What if I don’t know the answer?',
          say: 'What if I don’t know the answer?',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Marta:</b> That’s fine. Say, “Let me check that for you,” and ask '
  + 'a colleague. It is better to be correct than fast.',
          say: 'That’s fine. Say, “Let me check that for you,” and ask a colleague. '
  + 'It is better to be correct than fast.',
          role: 'marta',
          who: 'Marta'
        },
        {
          h: '<b>Ana:</b> Thank you. That’s very helpful.',
          say: 'Thank you. That’s very helpful.',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Marta:</b> You’re welcome. Good service is simple: be polite, be '
  + 'clear, and be honest.',
          say: 'You’re welcome. Good service is simple: be polite, be clear, and be honest.',
          role: 'marta',
          who: 'Marta'
        }]
    },
      doneLabel: 'I have listened'
    },
    {
      id: 'c4',
      ref: '5C',
      bookRef: 'Unit 2 · 5C',
      type: 'discuss',
      title: 'A training dialogue',
      instruction: 'Read the short training dialogue between a manager and a new teller.',
      passage: {
      title: 'Training at the Counter',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Marta: Ana, remember to greet every customer first. A smile helps a lot.',
          say: 'Marta: Ana, remember to greet every customer first. A smile helps a lot.',
          role: 'course'
        },
        {
          h: 'Ana: Of course. And if a customer is angry?',
          say: 'Ana: Of course. And if a customer is angry?',
          role: 'course'
        },
        {
          h: 'Marta: Stay calm. Apologise, and never argue. You can say, “I’m sorry '
  + 'for the wait. How can I help you now?”',
          say: 'Marta: Stay calm. Apologise, and never argue. You can say, “I’m sorry '
  + 'for the wait. How can I help you now?”',
          role: 'course'
        },
        {
          h: 'Ana: What if I don’t know the answer?',
          say: 'Ana: What if I don’t know the answer?',
          role: 'course'
        },
        {
          h: 'Marta: That’s fine. Say, “Let me check that for you,” and ask a '
  + 'colleague. It is better to be correct than fast.',
          say: 'Marta: That’s fine. Say, “Let me check that for you,” and ask a '
  + 'colleague. It is better to be correct than fast.',
          role: 'course'
        },
        {
          h: 'Ana: Thank you. That’s very helpful.',
          say: 'Ana: Thank you. That’s very helpful.',
          role: 'course'
        },
        {
          h: 'Marta: You’re welcome. Good service is simple: be polite, be clear, '
  + 'and be honest.',
          say: 'Marta: You’re welcome. Good service is simple: be polite, be clear, '
  + 'and be honest.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What should Ana do first with every customer?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What should she do if a customer is angry?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What can she say if she does not know the answer?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is more important, being correct or being fast?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
