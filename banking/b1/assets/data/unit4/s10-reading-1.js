/* Unit 4 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u4-s10', {
  book: { source: 'Banking B1', ref: 'Unit 4 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a product sheet for its rates, fees '
  + 'and conditions, find the comparisons it makes, and say which customer '
  + 'it is for.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 4 · 5A',
      visual: { spot: 'bank-card' },
      type: 'discuss',
      title: 'Our products, compared',
      instruction: 'Read the product page. Notice the comparatives and '
  + 'superlatives.<br>Answer the questions.',
      passage: {
      title: 'Harbour Bank — Savings Products Compared',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Harbour Bank offers three savings accounts, and the right one depends '
  + 'on when you need your money. The Everyday Saver is the most flexible '
  + 'of the three. You can withdraw any day, and there is no fee. However, '
  + 'it pays the lowest rate. The Step Saver pays more than the Everyday '
  + 'Saver, but you may make only two withdrawals a year. The Fixed 12 '
  + 'pays the highest rate we offer. The money is locked for twelve '
  + 'months, and you cannot take it out early without losing the interest. '
  + 'It is the best choice for money you are sure you will not need. All '
  + 'three accounts are available in every country where we operate, and '
  + 'the rate is set locally. Many customers use more than one account: '
  + 'some money where they can reach it quickly, and the rest where it '
  + 'earns more. If you are not sure, start with the Everyday Saver. It is '
  + 'easier to move money later than to take it out early.',
          say: 'Harbour Bank offers three savings accounts, and the right one depends '
  + 'on when you need your money. The Everyday Saver is the most flexible '
  + 'of the three. You can withdraw any day, and there is no fee. However, '
  + 'it pays the lowest rate. The Step Saver pays more than the Everyday '
  + 'Saver, but you may make only two withdrawals a year. The Fixed 12 '
  + 'pays the highest rate we offer. The money is locked for twelve '
  + 'months, and you cannot take it out early without losing the interest. '
  + 'It is the best choice for money you are sure you will not need. All '
  + 'three accounts are available in every country where we operate, and '
  + 'the rate is set locally. Many customers use more than one account: '
  + 'some money where they can reach it quickly, and the rest where it '
  + 'earns more. If you are not sure, start with the Everyday Saver. It is '
  + 'easier to move money later than to take it out early.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'Which account is the most flexible, and why does it pay less?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'How many withdrawals a year does the Step Saver allow?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What happens if you take money out of the Fixed 12 early?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why is the rate not the same in every country?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does the page suggest if a customer is not sure?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 4 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Look back at the product page. Find two comparatives and two '
  + 'superlatives.<br>Now complete these sentences about the accounts.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Comparatives: [[1]] , [[2]]'
        + '<br>'
        + '2. Superlatives: [[3]] , [[4]]'
        + '<br>'
        + '3. The Fixed 12 pays a [[5]] (high) rate than the Step Saver.'
        + '<br>'
        + '4. The Everyday Saver is the [[6]] (flexible) of the three.'
        + '<br>'
        + '5. The Step Saver is [[7]] (good) than the Everyday Saver for '
            + 'two-year savings.'
        + '</div>',
      answers: {
        '1': ['more',
  'pays more',
  'more than the Everyday Saver',
  'easier',
  'easier to move money later'],
        '2': ['more',
  'pays more',
  'more than the Everyday Saver',
  'easier',
  'easier to move money later'],
        '3': ['the most flexible',
  'most flexible',
  'the lowest',
  'lowest',
  'the highest',
  'highest',
  'the best',
  'best'],
        '4': ['the most flexible',
  'most flexible',
  'the lowest',
  'lowest',
  'the highest',
  'highest',
  'the best',
  'best'],
        '5': ['higher'],
        '6': ['most flexible'],
        '7': ['better']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>more, pays more, more than '
          + 'the Everyday Saver</b>.',
        '2': 'Any of the text\'s own, for example: <b>more, pays more, more than '
          + 'the Everyday Saver</b>.',
        '3': 'Any of the text\'s own, for example: <b>the most flexible, most '
          + 'flexible, the lowest</b>.',
        '4': 'Any of the text\'s own, for example: <b>the most flexible, most '
          + 'flexible, the lowest</b>.',
        '5': '<b>higher</b>.',
        '6': '<b>most flexible</b>.',
        '7': '<b>better</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 4 · 5C',
      type: 'discuss',
      title: 'Meet a customer',
      instruction: 'Read the short customer profile. Which account would you recommend?',
      passage: {
      title: 'Meet a Customer — Rafael Lima',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Rafael Lima runs a small printing shop in São Paulo. He has about '
  + 'nine thousand saved, and he adds three hundred most months. Next year '
  + 'he wants to buy a second printer, but he is not sure exactly when. He '
  + 'also keeps two thousand for emergencies, because a machine can break '
  + 'at any time. Rafael does not like risk. He says, “I would rather earn '
  + 'a little less and sleep well.” His bank has suggested one account for '
  + 'everything, but Rafael thinks that two accounts might suit him '
  + 'better: one he can reach quickly, and one that pays more.',
          say: 'Rafael Lima runs a small printing shop in São Paulo. He has about '
  + 'nine thousand saved, and he adds three hundred most months. Next year '
  + 'he wants to buy a second printer, but he is not sure exactly when. He '
  + 'also keeps two thousand for emergencies, because a machine can break '
  + 'at any time. Rafael does not like risk. He says, “I would rather earn '
  + 'a little less and sleep well.” His bank has suggested one account for '
  + 'everything, but Rafael thinks that two accounts might suit him '
  + 'better: one he can reach quickly, and one that pays more.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What does Rafael do, and where?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Why does he keep two thousand separate?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does Rafael think would suit him better than one account?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
