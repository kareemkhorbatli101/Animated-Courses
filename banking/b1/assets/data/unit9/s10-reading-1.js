/* Unit 9 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u9-s10', {
  book: { source: 'Banking B1', ref: 'Unit 9 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a savings plan for its goal, its '
  + 'monthly amount and its term, find the perfect and past forms in it, '
  + 'and say whether the plan is realistic.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 9 · 5A',
      visual: { spot: 'savings-goal' },
      type: 'discuss',
      title: 'Simple ways to save',
      instruction: 'Read the customer leaflet. Notice the present perfect and the past '
  + 'simple.<br>Answer the questions.',
      passage: {
      title: 'Harbour Bank — Five Habits That Build Savings',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Most people who have built real savings did not earn more than their '
  + 'neighbours. First, they paid themselves first. They set up a transfer '
  + 'on payday, so the money left the current account before it could be '
  + 'spent. Second, they started small. A customer who began with twenty a '
  + 'month five years ago has saved far more than one who waited for the '
  + 'perfect moment and never started. Third, they kept an emergency fund. '
  + 'A saver without a buffer has to take money from the goal, and often '
  + 'gives up. Fourth, they gave the goal a name and a date. “Six thousand '
  + 'by December” works; “some savings one day” does not. Fifth, they '
  + 'reviewed it twice a year, and they were honest when it was not '
  + 'working. One of our customers has saved for three goals since 2021 '
  + 'and has missed her target twice. She moved the date and carried on, '
  + 'and she has now reached the third. That is the real habit: not '
  + 'perfect saving, but saving that survives a bad month.',
          say: 'Most people who have built real savings did not earn more than their '
  + 'neighbours. First, they paid themselves first. They set up a transfer '
  + 'on payday, so the money left the current account before it could be '
  + 'spent. Second, they started small. A customer who began with twenty a '
  + 'month five years ago has saved far more than one who waited for the '
  + 'perfect moment and never started. Third, they kept an emergency fund. '
  + 'A saver without a buffer has to take money from the goal, and often '
  + 'gives up. Fourth, they gave the goal a name and a date. “Six thousand '
  + 'by December” works; “some savings one day” does not. Fifth, they '
  + 'reviewed it twice a year, and they were honest when it was not '
  + 'working. One of our customers has saved for three goals since 2021 '
  + 'and has missed her target twice. She moved the date and carried on, '
  + 'and she has now reached the third. That is the real habit: not '
  + 'perfect saving, but saving that survives a bad month.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What does “paying yourself first” mean in practice?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why is an emergency fund important for a saver?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is the difference between a good goal and a bad one?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What did the customer do when she missed her target?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does the leaflet say the real habit is?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 9 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Look back at the leaflet. Find two present perfect verbs and two past '
  + 'simple verbs.<br>Now complete these sentences about the customer.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Present perfect: [[1]] , [[2]]'
        + '<br>'
        + '2. Past simple: [[3]] , [[4]]'
        + '<br>'
        + '3. She [[5]] (save) for three goals since 2021.'
        + '<br>'
        + '4. She [[6]] (miss) her target twice.'
        + '</div>',
      answers: {
        '1': ['have built',
  'has saved',
  'has missed',
  'has now reached',
  'has reached'],
        '2': ['have built',
  'has saved',
  'has missed',
  'has now reached',
  'has reached'],
        '3': ['did not earn',
  'paid',
  'set up',
  'left',
  'started',
  'began',
  'waited',
  'kept',
  'gave',
  'reviewed',
  'were',
  'moved',
  'carried on',
  'carried'],
        '4': ['did not earn',
  'paid',
  'set up',
  'left',
  'started',
  'began',
  'waited',
  'kept',
  'gave',
  'reviewed',
  'were',
  'moved',
  'carried on',
  'carried'],
        '5': ['has saved'],
        '6': ['has missed']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>have built, has saved, has '
          + 'missed</b>.',
        '2': 'Any of the text\'s own, for example: <b>have built, has saved, has '
          + 'missed</b>.',
        '3': 'Any of the text\'s own, for example: <b>did not earn, paid, set up</b>.',
        '4': 'Any of the text\'s own, for example: <b>did not earn, paid, set up</b>.',
        '5': '<b>has saved</b>.',
        '6': '<b>has missed</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 9 · 5C',
      type: 'discuss',
      title: 'Saving and investing — the simple idea',
      instruction: 'Read the short note. What is the one question that decides?',
      passage: {
      title: 'One Question Decides',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Customers often ask whether they should save or invest, and they '
  + 'expect a complicated answer. It is simpler than they think. Saving '
  + 'means the amount does not go down, and it grows slowly. Investing '
  + 'means the amount can go up or down, and over many years it has '
  + 'usually grown more. The one question that decides is: when will you '
  + 'need this money? If the answer is within about three years, save it, '
  + 'because a fall in value just before you need it cannot be waited out. '
  + 'If the answer is ten years or more, investing deserves a '
  + 'conversation. And if a customer cannot sleep at night, the answer is '
  + 'saving, whatever the arithmetic says.',
          say: 'Customers often ask whether they should save or invest, and they '
  + 'expect a complicated answer. It is simpler than they think. Saving '
  + 'means the amount does not go down, and it grows slowly. Investing '
  + 'means the amount can go up or down, and over many years it has '
  + 'usually grown more. The one question that decides is: when will you '
  + 'need this money? If the answer is within about three years, save it, '
  + 'because a fall in value just before you need it cannot be waited out. '
  + 'If the answer is ten years or more, investing deserves a '
  + 'conversation. And if a customer cannot sleep at night, the answer is '
  + 'saving, whatever the arithmetic says.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What is the difference between saving and investing, in one line each?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is the one question that decides?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What should the answer be if a customer cannot sleep?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
