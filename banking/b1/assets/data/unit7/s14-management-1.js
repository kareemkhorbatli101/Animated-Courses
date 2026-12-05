/* Unit 7 §14 — Management File — Keeping Customers Safe.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u7-s14', {
  book: { source: 'Banking B1', ref: 'Unit 7 · Part 7 · Management File — Keeping Customers Safe', part: '7', section: '14',
          track: 'practitioner', label: 'Practitioner track (optional for beginners) · experienced staff', lesson: 'Part 7 · Management File — Keeping Customers Safe', title: 'Part 7 · Management File — Keeping Customers Safe' },
  objective: 'By the end of Part 7 you can keep customers safe as a manager does: '
  + 'decide what to tell staff after an incident, what to tell customers, '
  + 'and what must be reported further.',
  cards: [
    {
      id: 'c1',
      ref: '7A',
      bookRef: 'Unit 7 · 7A',
      visual: { spot: 'phishing' },
      type: 'dragmatch',
      title: 'Fraud-awareness phrases',
      instruction: 'Match the phrase to its purpose (one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) giving the team the current picture' },
      { id: 'm-b', label: 'b) giving staff a rule to follow' },
      { id: 'm-c', label: 'c) making it safe to report' },
      { id: 'm-d', label: 'd) setting the line for referral' },
      { id: 'm-e', label: 'e) closing an account (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: '“We have seen four cases this week.”', accept: 'm-a',
          why: '<b>“We have seen four cases this week.”</b> &mdash; this pairing is '
              + 'not in the key yet; check it against the unit\'s glossary.' },
      { id: 't2', num: 2, label: '“If a customer hesitates, slow down.”', accept: 'm-a',
          why: '<b>“If a customer hesitates, slow down.”</b> &mdash; this pairing is '
              + 'not in the key yet; check it against the unit\'s glossary.' },
      { id: 't3', num: 3, label: '“Nobody will be blamed for a false alarm.”', accept: 'm-a',
          why: '<b>“Nobody will be blamed for a false alarm.”</b> &mdash; this '
              + 'pairing is not in the key yet; check it against the unit\'s glossary.' },
      { id: 't4', num: 4, label: '“Escalate anything over five thousand.”', accept: 'm-a',
          why: '<b>“Escalate anything over five thousand.”</b> &mdash; this pairing '
              + 'is not in the key yet; check it against the unit\'s glossary.' }]
    },
    {
      id: 'c2',
      ref: '7B',
      bookRef: 'Unit 7 · 7B',
      type: 'scene',
      scene: 'u7-dlg-7b',
      title: 'Listening — a staff briefing — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Elif:</b> Four cases this week, all the same. A caller says he is '
  + 'from the fraud team and asks the customer to move money to a “safe '
  + 'account”.',
          say: 'Four cases this week, all the same. A caller says he is from the '
  + 'fraud team and asks the customer to move money to a “safe account”.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Tomasz:</b> What should we do if a customer comes in to make that '
  + 'transfer?',
          say: 'What should we do if a customer comes in to make that transfer?',
          role: 'tomasz',
          who: 'Tomasz'
        },
        {
          h: '<b>Elif:</b> If a customer asks to move everything to a new account, '
  + 'slow down and ask who told them. If the answer is a phone call, stop '
  + 'the transfer and call me.',
          say: 'If a customer asks to move everything to a new account, slow down and '
  + 'ask who told them. If the answer is a phone call, stop the transfer '
  + 'and call me.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Tomasz:</b> And if we are wrong?',
          say: 'And if we are wrong?',
          role: 'tomasz',
          who: 'Tomasz'
        },
        {
          h: '<b>Elif:</b> Nobody will be blamed for a false alarm. Escalate '
  + 'anything over five thousand to me directly.',
          say: 'Nobody will be blamed for a false alarm. Escalate anything over five '
  + 'thousand to me directly.',
          role: 'elif',
          who: 'Elif'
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
      bookRef: 'Unit 7 · 7B',
      type: 'discuss',
      title: 'Listening — a staff briefing',
      instruction: 'Answer the questions.',
      questions: [{
            q: 'What does the caller ask the customer to do?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What should staff do if a customer wants to move everything to a new '
              + 'account?',
            minWords: 6,
            rows: 2
          },
      {
            q: 'What is the rule for amounts over five thousand?',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    },
    {
      id: 'c4',
      ref: '7C',
      bookRef: 'Unit 7 · 7C',
      type: 'discuss',
      title: 'Controlled practice — advice with conditionals',
      instruction: 'Rewrite each note as advice for a colleague. Use a zero or first '
  + 'conditional.',
      questions: [{
            q: 'Caller claims to be from the fraud team.',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Customer wants to move everything to a new account.',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Transfer is over five thousand.',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Customer has already shared a one-time code.',
            minWords: 6,
            rows: 2
          },
      {
            q: 'Staff member is not sure whether it is fraud.',
            minWords: 6,
            rows: 2
          }],
      okMsg: 'Your answers are saved — this one is a discussion, so the book prints '
        + 'no single answer.'
    }
  ]
});
