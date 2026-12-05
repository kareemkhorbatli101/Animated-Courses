/* Unit 8 §7 — Listening.

   Built by tools/bank_build_unit.py from the raised book. Every
   question, item, option and model is the book's own text. */
BNK.page('u8-s07', {
  book: { source: 'Banking B1', ref: 'Unit 8 · Part 3 · Listening (2)', part: '3', section: '7',
          track: 'operator', label: 'Pre-class input · scripts printed below', lesson: 'Part 3 · Listening (2)', title: 'Part 3 · Listening (2)' },
  objective: 'By the end of Part 3 you can predict what a customer objects to in a '
  + 'check, follow three compliance conversations, and identify what was '
  + 'required and what was produced.',
  cards: [
    {
      id: 'c1',
      ref: '3D',
      bookRef: 'Unit 8 · 3D',
      visual: { spot: 'kyc-check' },
      type: 'scene',
      scene: 'u8-dlg-3d',
      title: 'Escalating something unusual (longer) — the script',
      instruction: 'Press play and watch the conversation. Each person speaks in their '
  + 'own voice; use العربية for the Arabic. Every word is the book\'s own.',
      passage: {
      title: 'The recording',
      listenLabel: 'Play the whole recording',
      paras: [{
          h: '<b>Ana:</b> A customer has deposited nine thousand in cash on three '
  + 'days this week.',
          say: 'A customer has deposited nine thousand in cash on three days this week.',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Elif:</b> Each one below the reporting threshold.',
          say: 'Each one below the reporting threshold.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Ana:</b> Exactly. Each on its own is normal. Together they are not.',
          say: 'Exactly. Each on its own is normal. Together they are not.',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Elif:</b> You were right to bring it to me. We call that '
  + 'structuring — breaking a large amount into smaller ones so each stays '
  + 'below the line. It must be escalated either way.',
          say: 'You were right to bring it to me. We call that structuring — breaking '
  + 'a large amount into smaller ones so each stays below the line. It '
  + 'must be escalated either way.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Ana:</b> Do I say anything to him?',
          say: 'Do I say anything to him?',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Elif:</b> No. You mustn’t tell a customer that a report has been '
  + 'made. That is a rule in every country we work in.',
          say: 'No. You mustn’t tell a customer that a report has been made. That is '
  + 'a rule in every country we work in.',
          role: 'elif',
          who: 'Elif'
        },
        {
          h: '<b>Ana:</b> What happens now?',
          say: 'What happens now?',
          role: 'ana',
          who: 'Ana'
        },
        {
          h: '<b>Elif:</b> I file the report today. Write down exactly what you saw.',
          say: 'I file the report today. Write down exactly what you saw.',
          role: 'elif',
          who: 'Elif'
        }]
    },
      doneLabel: 'I have listened',
      lockScript: {
      untilCard: 'c2',
      why: 'What you need is in the recording. Play it as many times as you like '
  + '— the script opens as soon as you have tried the task below, which is '
  + 'the order the book asks for.'
    }
    },
    {
      id: 'c2',
      ref: '3D',
      bookRef: 'Unit 8 · 3D',
      type: 'quizset',
      title: 'Escalating something unusual (longer)',
      instruction: 'Read and decide: True, False, or Not Given.',
      display: 'cards',
      items: [{
          q: 'Each single deposit was above the reporting threshold.',
          options: [{
            t: 'True',
            ok: false,
            why: '“Each one below the reporting threshold.”'
          },
            {
            t: 'False',
            ok: true,
            why: '“Each one below the reporting threshold.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: '“Each one below the reporting threshold.”'
          }]
        },
      {
          q: 'Ana must tell the customer that a report has been made.',
          options: [{
            t: 'True',
            ok: false,
            why: 'The opposite is the rule: “You mustn’t tell a customer that a report '
            + 'has been made.”'
          },
            {
            t: 'False',
            ok: true,
            why: 'The opposite is the rule: “You mustn’t tell a customer that a report '
            + 'has been made.”'
          },
            {
            t: 'Not Given',
            ok: false,
            why: 'The opposite is the rule: “You mustn’t tell a customer that a report '
            + 'has been made.”'
          }]
        },
      {
          q: 'The customer knew about the threshold.',
          options: [{
            t: 'True',
            ok: false,
            why: 'Nothing is said about what the customer knew.'
          },
            {
            t: 'False',
            ok: false,
            why: 'Nothing is said about what the customer knew.'
          },
            {
            t: 'Not Given',
            ok: true,
            why: 'Nothing is said about what the customer knew.'
          }]
        }]
    },
    {
      id: 'c3',
      ref: '3E',
      bookRef: 'Unit 8 · 3E',
      type: 'dragmatch',
      title: 'Match the rule to the reason',
      instruction: 'Match each rule to the reason behind it (one is extra).',
      poolLabel: 'Click a meaning, then click the item it belongs to.',
      cols: 3,
      say: true,
      chips: [{ id: 'm-a', label: 'a) so the bank knows who it is dealing with' },
      { id: 'm-b', label: 'b) so criminal money cannot enter the system' },
      { id: 'm-c', label: 'c) so the bank does not pay a sanctioned person' },
      { id: 'm-d', label: 'd) so the regulator can check later' },
      { id: 'm-e', label: 'e) to make the queue shorter (extra)' }],
      whyTitle: 'What each one means',
      targets: [{ id: 't1', num: 1, label: 'Every customer must have a current document on file', accept: 'm-a',
          why: '<b>Every customer must have a current document on file</b> &mdash; so '
              + 'the bank knows who it is dealing with' },
      { id: 't2', num: 2, label: 'Large cash deposits must be explained', accept: 'm-b',
          why: '<b>Large cash deposits must be explained</b> &mdash; so criminal '
              + 'money cannot enter the system' },
      { id: 't3', num: 3, label: 'Names must be screened before a transfer', accept: 'm-c',
          why: '<b>Names must be screened before a transfer</b> &mdash; so the bank '
              + 'does not pay a sanctioned person' },
      { id: 't4', num: 4, label: 'Records must be kept for five years', accept: 'm-d',
          why: '<b>Records must be kept for five years</b> &mdash; so the regulator '
              + 'can check later' }]
    }
  ]
});
