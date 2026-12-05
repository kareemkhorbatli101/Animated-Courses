/* Unit 10 §14 — Management File — Relationship Management.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u10-s14', {
  book: { source: 'Banking B1', ref: 'Unit 10 · Part 7 · Management File — Relationship Management', part: '7', section: '14',
          track: 'practitioner', label: 'Practitioner track (optional for beginners) · experienced staff', lesson: 'Part 7 · Management File — Relationship Management', title: 'Part 7 · Management File — Relationship Management' },
  objective: 'By the end of Part 7 you can manage a relationship as a manager does: '
  + 'prepare for a review meeting, raise a difficult point without '
  + 'damaging the relationship, and agree what both sides will do.',
  cards: [
    {
      id: 'c1',
      ref: '7A',
      bookRef: 'Unit 10 · 7A',
      visual: { spot: 'org-chart' },
      type: 'dragmatch',
      title: 'Relationship-management phrases',
      instruction: 'Match the phrase to its purpose (one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) checking you have understood' },
      { id: 'm-b', label: 'b) being honest about a decision' },
      { id: 'm-c', label: 'c) asking a question that opens up' },
      { id: 'm-d', label: 'd) taking responsibility' },
      { id: 'm-e', label: 'e) closing an account (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“Let me read my notes back to you.”', accept: 'm-a',
          why: '<b>“Let me read my notes back to you.”</b> &mdash; this pairing is '
              + 'not in the key yet; check it against the unit\'s glossary.' },
      { id: 't2', num: 2, label: '“I cannot promise it, but I will put the case.”', accept: 'm-a',
          why: '<b>“I cannot promise it, but I will put the case.”</b> &mdash; this '
              + 'pairing is not in the key yet; check it against the unit\'s glossary.' },
      { id: 't3', num: 3, label: '“What would worry you most about next year?”', accept: 'm-a',
          why: '<b>“What would worry you most about next year?”</b> &mdash; this '
              + 'pairing is not in the key yet; check it against the unit\'s glossary.' },
      { id: 't4', num: 4, label: '“I will take that to the credit meeting myself.”', accept: 'm-a',
          why: '<b>“I will take that to the credit meeting myself.”</b> &mdash; this '
              + 'pairing is not in the key yet; check it against the unit\'s glossary.' }]
    },
    {
      id: 'c2',
      ref: '7B',
      bookRef: 'Unit 10 · 7B',
      type: 'scene',
      scene: 'u10-dlg-7b',
      title: 'Listening — reporting a client meeting — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Marta:</b> How did it go with Okafor Coffee?',
          say: 'How did it go with Okafor Coffee?',
          role: 'marta',
          who: 'Marta'
        },
        {
          h: '<b>Priya:</b> She said she needed fifty thousand, and she told me '
  + 'three invoices were overdue by sixty days.',
          say: 'She said she needed fifty thousand, and she told me three invoices '
  + 'were overdue by sixty days.',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Marta:</b> Did she say what had changed?',
          say: 'Did she say what had changed?',
          role: 'marta',
          who: 'Marta'
        },
        {
          h: '<b>Priya:</b> She said her largest buyer had moved to ninety-day '
  + 'terms without asking her.',
          say: 'She said her largest buyer had moved to ninety-day terms without asking her.',
          role: 'priya',
          who: 'Priya'
        },
        {
          h: '<b>Marta:</b> That is the real story, then. Put that in the note, in '
  + 'her words.',
          say: 'That is the real story, then. Put that in the note, in her words.',
          role: 'marta',
          who: 'Marta'
        },
        {
          h: '<b>Priya:</b> I will. She also asked whether we could decide by '
  + 'Friday, and I said I would put the case but could not promise it.',
          say: 'I will. She also asked whether we could decide by Friday, and I said '
  + 'I would put the case but could not promise it.',
          role: 'priya',
          who: 'Priya'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c3',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c3',
      ref: '7B',
      bookRef: 'Unit 10 · 7B',
      type: 'discuss',
      title: 'Listening — reporting a client meeting',
      instruction: 'Answer the questions.',
      questions: [{
            q: 'What had the largest buyer done?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What does Marta say should go in the note?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What did Priya promise, and what did she not promise?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c4',
      ref: '7C',
      bookRef: 'Unit 10 · 7C',
      type: 'discuss',
      title: 'Controlled practice — the relationship report',
      instruction: 'Report each sentence for the credit file. Use said, told or asked.',
      questions: [{
            q: '“Three invoices are overdue.”',
            minWords: 6,
            rows: 2
          },
      {
            q: '“My largest buyer has moved to ninety-day terms.”',
            minWords: 6,
            rows: 2
          },
      {
            q: '“We have never missed a payment.” (she, to me)',
            minWords: 6,
            rows: 2
          },
      {
            q: '“Can you decide by Friday?”',
            minWords: 6,
            rows: 2
          },
      {
            q: '“I will send the statements today.” (she)',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
