/* Unit 10 §10 — Reading.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u10-s10', {
  book: { source: 'Banking B1', ref: 'Unit 10 · Part 5 · Reading', part: '5', section: '10',
          track: 'operator', label: 'Pre-class input', lesson: 'Part 5 · Reading', title: 'Part 5 · Reading' },
  objective: 'By the end of Part 5 you can read a meeting note for its decisions '
  + 'and its actions, find the reported speech that carries them, and say '
  + 'what is still unresolved.',
  cards: [
    {
      id: 'c1',
      ref: '5A',
      bookRef: 'Unit 10 · 5A',
      visual: { spot: 'letter-of-credit' },
      type: 'discuss',
      title: 'Banking for business',
      instruction: 'Read the business page. Notice the reported speech.<br>Answer the questions.',
      passage: {
      title: 'Harbour Bank — Banking for Businesses That Trade',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Every business that banks with us is given one contact, a '
  + 'relationship manager, who knows what the company does. That matters '
  + 'most when a business trades across borders. Last year one of our '
  + 'customers, a coffee importer, told us that her supplier had refused '
  + 'to ship before payment, while her buyer would not pay until the goods '
  + 'arrived. She said there were eleven weeks between the two, and she '
  + 'asked whether we could help. We offered two things. The first was a '
  + 'facility: an arrangement to borrow up to an agreed limit and repay '
  + 'when the buyer pays. The second was a letter of credit: a promise by '
  + 'this bank to pay the seller when the shipping documents are '
  + 'presented. Each solves a different problem. A facility helps the '
  + 'customer’s cash flow. A letter of credit reassures a supplier who '
  + 'does not know the buyer. We also run payroll and pay suppliers in '
  + 'nine currencies. Our customers tell us that the useful part is having '
  + 'one person who already knows the business when the difficult week '
  + 'arrives.',
          say: 'Every business that banks with us is given one contact, a '
  + 'relationship manager, who knows what the company does. That matters '
  + 'most when a business trades across borders. Last year one of our '
  + 'customers, a coffee importer, told us that her supplier had refused '
  + 'to ship before payment, while her buyer would not pay until the goods '
  + 'arrived. She said there were eleven weeks between the two, and she '
  + 'asked whether we could help. We offered two things. The first was a '
  + 'facility: an arrangement to borrow up to an agreed limit and repay '
  + 'when the buyer pays. The second was a letter of credit: a promise by '
  + 'this bank to pay the seller when the shipping documents are '
  + 'presented. Each solves a different problem. A facility helps the '
  + 'customer’s cash flow. A letter of credit reassures a supplier who '
  + 'does not know the buyer. We also run payroll and pay suppliers in '
  + 'nine currencies. Our customers tell us that the useful part is having '
  + 'one person who already knows the business when the difficult week '
  + 'arrives.',
          role: 'course'
        }]
    },
      questions: [{
            q: 'What problem did the coffee importer describe?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is a facility, and what problem does it solve?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is a letter of credit, and who does it reassure?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What three other services are mentioned?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What do customers say the useful part is?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c2',
      ref: '5B',
      bookRef: 'Unit 10 · 5B',
      type: 'cloze',
      title: 'Grammar in context (from 5A)',
      instruction: 'Look back at the business page. Find three reported sentences.<br>Now '
  + 'report these sentences as the page would.',
      text: '<div style="font-size:16px;line-height:2.4">'
        + '1. Reported sentence 1: [[1]]'
        + '<br>'
        + '2. Reported sentence 2: [[2]]'
        + '<br>'
        + '3. Reported sentence 3: [[3]]'
        + '<br>'
        + '4. “My supplier will not ship before payment.” → She said [[4]]'
        + '<br>'
        + '5. “We can help.” → We told her [[5]]'
        + '</div>',
      answers: {
        '1': ['she told us that her supplier had refused to ship before payment',
  'told us that her supplier had refused to ship before payment',
  'She said there were eleven weeks between the two',
  'she asked whether we could help',
  'Our customers tell us that the useful part is having one person who '
    + 'already knows the business when the difficult week arrives'],
        '2': ['she told us that her supplier had refused to ship before payment',
  'told us that her supplier had refused to ship before payment',
  'She said there were eleven weeks between the two',
  'she asked whether we could help',
  'Our customers tell us that the useful part is having one person who '
    + 'already knows the business when the difficult week arrives'],
        '3': ['she told us that her supplier had refused to ship before payment',
  'told us that her supplier had refused to ship before payment',
  'She said there were eleven weeks between the two',
  'she asked whether we could help',
  'Our customers tell us that the useful part is having one person who '
    + 'already knows the business when the difficult week arrives'],
        '4': ['her supplier would not ship before payment',
  'that her supplier would not ship before payment',
  'her supplier would not ship before payment.'],
        '5': ['we could help',
  'that we could help',
  'we could help.']
      },
      whyTitle: 'How each gap is decided',
      why: {
        '1': 'Any of the text\'s own, for example: <b>she told us that her supplier '
          + 'had refused to ship before payment, told us that her supplier had '
          + 'refused to ship before payment, She said there were eleven weeks '
          + 'between the two</b>.',
        '2': 'Any of the text\'s own, for example: <b>she told us that her supplier '
          + 'had refused to ship before payment, told us that her supplier had '
          + 'refused to ship before payment, She said there were eleven weeks '
          + 'between the two</b>.',
        '3': 'Any of the text\'s own, for example: <b>she told us that her supplier '
          + 'had refused to ship before payment, told us that her supplier had '
          + 'refused to ship before payment, She said there were eleven weeks '
          + 'between the two</b>.',
        '4': 'Any of the text\'s own, for example: <b>her supplier would not ship '
          + 'before payment, that her supplier would not ship before payment, her '
          + 'supplier would not ship before payment.</b>.',
        '5': 'Any of the text\'s own, for example: <b>we could help, that we could '
          + 'help, we could help.</b>.'
      }
    },
    {
      id: 'c3',
      ref: '5C',
      bookRef: 'Unit 10 · 5C',
      type: 'discuss',
      title: 'The relationship manager',
      instruction: 'Read the short profile. What does a relationship manager actually do?',
      passage: {
      title: 'A Day With Priya',
      listenLabel: 'Hear the whole text',
      paras: [{
          h: 'Priya Raman has eleven business customers, and she has worked with '
  + 'some of them for six years. She says most of her day is not banking '
  + 'at all: she reads, she listens, and she writes things down. In the '
  + 'morning she met a builder who told her that two of his customers had '
  + 'stopped paying. In the afternoon she wrote a short note for the '
  + 'credit team saying exactly what he had said, with the figures and the '
  + 'dates, and nothing else. “My job,” she says, “is to arrive at the '
  + 'credit meeting with the business owner’s own words, not my opinion of '
  + 'them. If I report it well, the decision is fair.”',
          say: 'Priya Raman has eleven business customers, and she has worked with '
  + 'some of them for six years. She says most of her day is not banking '
  + 'at all: she reads, she listens, and she writes things down. In the '
  + 'morning she met a builder who told her that two of his customers had '
  + 'stopped paying. In the afternoon she wrote a short note for the '
  + 'credit team saying exactly what he had said, with the figures and the '
  + 'dates, and nothing else. “My job,” she says, “is to arrive at the '
  + 'credit meeting with the business owner’s own words, not my opinion of '
  + 'them. If I report it well, the decision is fair.”',
          role: 'course'
        }]
    },
      questions: [{
            q: 'How many business customers does Priya have?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What did the builder tell her?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does Priya say her job is?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
