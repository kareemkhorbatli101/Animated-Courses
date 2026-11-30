# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=6,
level='A2.2',
allow=['register', 'witness', 'cabinet', 'blind', 'trail', 'scar',
       'scars', 'source'],
title='The Register That Must Balance',
strap='CEFR A2.2  ·  Grammar: have to, need to, be allowed to  ·  The book '
      'where every line must balance, every day',
threads={'domain': ['the register', 'the cabinet', 'the balance'],
         'function': ['saying what is a duty', 'saying what is allowed',
                      'checking line by line']},
can_do=['say what you have to do, what you need to do first, and what you '
        'are not allowed to do',
        'read a register line: in, out, and the balance that must match',
        'do the daily balance check out loud, line by line',
        'say who is allowed to open the cabinet, and who is not',
        'write a short note when the balance does not match'],
recycles='Unit 4’s honest counting and Unit 5’s write-first habit. The '
         'register is where both habits live for good.',
prepares='Unit 9, where a near miss is written down. The register note is '
         'the small version of that writing.',

warm=['Some medicines live in a locked cabinet, with their own book. Why do '
      'you think the law watches them so closely?',
      'The book has a balance line: what came in, what went out, what is '
      'left. What happens if the line is wrong?',
      'Who do you think is allowed to open that cabinet? Everyone? One '
      'person? Two?'],
warm_fig=F.mini_table('ONE LINE OF THE REGISTER',
    ['Part', 'What it holds'],
    [['the date', 'when it happened'],
     ['in', 'what arrived, and from where'],
     ['out', 'what went out, and who got it'],
     ['the balance', 'what must be in the cabinet now'],
     ['the names', 'who did it, and who watched']],
    highlight=[3]),
warm_fig_cap='Five parts of one line. The balance is the promise.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE REGISTER',
    [('the register','book'),('the cabinet','shelfunit'),
     ('the balance','balance'),('to check','tick'),('the witness','person')],
    cols=5,
    note='Five words. You will do a whole balance check with them by the '
         'end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table showing the five parts of one register line: the '
             'date, in, out, the balance, and the names.',

preview_intro='Everything in this unit uses these eight terms and these ten '
              'sentences. Read this page first. Say each term out loud. '
              'Then come back to this page whenever a task stops making '
              'sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 6',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the register', pos='noun', thread='domain',
      definition='the book where every in and out is written',
      example='The register has to balance every day.',
      collocation='the register line  ·  write it in the register',
      recycle=[6, 9, 10]),
 dict(term='the cabinet', pos='noun', thread='domain',
      definition='the locked cupboard for the watched medicines',
      example='Only two people are allowed to open the cabinet.',
      collocation='the locked cabinet  ·  the cabinet key', recycle=[6, 9, 10]),
 dict(term='the balance', pos='noun', thread='domain',
      definition='the number that says what must be there now',
      example='The balance has to match the cabinet, line by line.',
      collocation='the balance matches  ·  check the balance', recycle=[6, 7, 10]),
 dict(term='the entry', pos='noun', thread='domain',
      definition='one written line: date, in or out, names',
      example='Every entry needs two names: the doer and the witness.',
      collocation='a register entry  ·  the last entry', recycle=[6, 9, 10]),
 dict(term='the witness', pos='noun', thread='domain',
      definition='the second person, who watches and signs',
      example='You are not allowed to count alone; the witness signs too.',
      collocation='the witness signs  ·  ask for a witness', recycle=[6, 8, 9]),
 dict(term='to check', pos='verb', thread='function',
      definition='to look and make sure, before you sign',
      example='You have to check the balance before the shop opens.',
      collocation='check the balance  ·  check line by line', recycle=[6, 7, 10]),
 dict(term='to sign', pos='verb', thread='function',
      definition='to write your name so the line can be trusted',
      example='Both people have to sign, every time.',
      collocation='sign the entry  ·  signed and dated', recycle=[6, 9, 10]),
 dict(term='to lock', pos='verb', thread='function',
      definition='to close with the key, every time',
      example='You have to lock the cabinet after every single visit.',
      collocation='lock the cabinet  ·  locked and checked', recycle=[6, 8, 9]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the watched medicines', definition='the medicines the law '
      'counts one by one',
      example='The watched medicines have their own book and their own '
              'cupboard.'),
 dict(term='the key holder', definition='the person who carries the '
      'cabinet key today',
      example='The key holder is written on the board each morning.'),
 dict(term='the running balance', definition='the balance that changes '
      'with every line',
      example='The running balance must never be a surprise.'),
 dict(term='in ink', definition='written so it cannot be rubbed out',
      example='Register entries are in ink, always.'),
 dict(term='the crossing-out rule', definition='a mistake is crossed out '
      'with one line, never covered up',
      example='The crossing-out rule lets a mistake stay honest.'),
 dict(term='the daily check', definition='the morning count of the '
      'cabinet against the book',
      example='The daily check takes ten minutes and saves whole days.'),
 dict(term='allowed', definition='permitted — the rules say yes',
      example='Only named people are allowed to touch the cabinet.'),
 dict(term='the inspector', definition='the person who may ask to see '
      'the register, any day',
      example='The register is written for the inspector you cannot see '
              'yet.'),
 dict(term='the discrepancy', definition='the difference between the '
      'book and the cabinet',
      example='A discrepancy is reported the same hour, never the same '
              'week.'),
 dict(term='the responsible pharmacist', definition='the person the '
      'register answers to',
      example='The responsible pharmacist has to know about a '
              'discrepancy at once.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry the register from the morning '
               'check to the honest note.',
phrases=[
 ('Saying the duties',
  ['The register has to balance every day.',
   'Every entry needs two names: the doer and the witness.',
   'You have to lock the cabinet after every single visit.']),
 ('Saying what is allowed',
  ['Only two people are allowed to open the cabinet today.',
   'You are not allowed to count alone.',
   'We are allowed to correct a mistake — with one line, in ink.']),
 ('Doing the check',
  ['The book says forty; now we count the cabinet.',
   'The balance matches — sign here, and I sign under you.']),
 ('When it does not match',
  ['The balance does not match. We stop and tell the responsible '
   'pharmacist now.',
   'Nothing goes in or out until the line is explained.']),
],
phrase_note='Have to for the duty, need to for the first step, allowed to '
            'for the permission. The three carry the whole unit.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the register-line table above. Do this before you read anything '
      'else in this unit.',
  pairs=[('the register', 'the book where every in and out is written'),
         ('the cabinet', 'the locked cupboard'),
         ('the balance', 'what must be there now'),
         ('the witness', 'the second person, who watches and signs'),
         ('to sign', 'to write your name so the line can be trusted'),
         ('to lock', 'to close with the key, every time')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The register has to balance every day.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ has to balance every day.', 'register'),
             ('Only two people are allowed to open the ____________.', 'cabinet'),
             ('The ____________ has to match the cabinet.', 'balance'),
             ('Every ____________ needs two names.', 'entry'),
             ('The ____________ watches and signs too.', 'witness'),
             ('You have to ____________ the balance before the shop '
              'opens.', 'check'),
             ('Both people have to ____________, every time.', 'sign'),
             ('You have to ____________ the cabinet after every visit.', 'lock')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does '
             'not, and say why.',
      how='Say your reason out loud. More than one reason can be right.',
      example='the register / the entry / the balance / to lock  —  to '
              'lock is something you do, not a part of the book',
      bank=['a part of the book', 'something you do', 'a person', 'a '
            'place'],
      bank_head='The four groups these words fall into',
      pics=['book', 'tick', 'person', 'shelfunit'],
      pairs=[('the register / the entry / the balance / to lock', 'to lock'),
             ('the witness / the key holder / the inspector / the '
              'cabinet', 'the cabinet'),
             ('to check / to sign / to lock / the balance', 'the balance'),
             ('in ink / signed / dated / the cupboard', 'the cupboard'),
             ('the daily check / the running balance / the register / '
              'the witness', 'the witness')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the locked cabinet',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('the register ____________', 'line'),
             ('the cabinet ____________', 'key'),
             ('the balance ____________es', 'match'),
             ('signed and ____________', 'dated'),
             ('____________ line by line', 'check'),
             ('the daily ____________', 'check')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Say the first duty.  (The register has to balance every '
              'day.)',
      how='Use the sentences from the preview page. Then say two of them '
          'again in your own words, about the rules in your own country.',
      pairs=[('Say the first duty.',
              'The register has to balance every day.'),
             ('Say the two-names rule.',
              'Every entry needs two names: the doer and the witness.'),
             ('Say who may open the cabinet.',
              'Only two people are allowed to open the cabinet today.'),
             ('Say what you may never do.',
              'You are not allowed to count alone.'),
             ('Say what happens to a mistake.',
              'We are allowed to correct it — with one line, in ink.'),
             ('Say what happens when it does not match.',
              'We stop and tell the responsible pharmacist now.')]),
],

g_point='have to, need to, be allowed to',
g_source='the duty sentences on the preview page',
g_rule=['Have to says a duty that comes from outside — the law, the '
        'rules: the register has to balance.',
        'Need to says the necessary step: we need to count before we '
        'sign.',
        'Be allowed to says permission: only two people are allowed to '
        'open the cabinet.',
        'Not allowed to is a wall; do not have to is only a free choice. You '
        'do not have to do the check alone — you are not allowed to.',
        'Questions go with do: Do we have to sign both? Who is allowed '
        'to hold the key?'],
g_mnemonic_title='THREE KEYS TO THE RULES',
g_mnemonic=[('have to', 'the duty from outside',
             'The register has to balance.', 'book'),
            ('need to', 'the necessary first step',
             'We need to count before we sign.', 'counttriangle'),
            ('allowed to', 'the permission',
             'Two people are allowed to open it.', 'tick'),
            ('not allowed to', 'the wall',
             'You are not allowed to count alone.', 'cross')],
g_mnemonic_cap='Duty, step, permission, wall: four shapes carry every rule '
               'in the pharmacy.',
g_mnemonic_note='If you only learn one pair, learn the difference between '
                'do not have to and not allowed to. Mixing them up changes '
                'the law.',
g_fig=('TWO WAYS TO SAY THE SAME RULES', 'MIXED UP',
       ['You do not have to count alone.  (said as the wall)',
        'You are not allowed to do the check.  (said as a free choice)',
        'Everyone can open the cabinet.',
        'Signing is nice, if there is time.'],
       'SAID RIGHT',
       ['You are not allowed to count alone.',
        'You do not have to do the check — today it is my turn.',
        'Only the named people are allowed to open the cabinet.',
        'Both people have to sign, every time.'],
       'a free choice and walls, swapped',
       'every rule with its right strength'),
g_fig_cap='The left column swaps a free choice and walls. The right column '
          'keeps the law.',
g_tasks=[
 dict(kind='gap', rubric='Write have to, need to, allowed to or not '
                         'allowed to.',
      example='The register has to balance every day.',
      pairs=[('The register ____________ balance every day. (has)', 'has to'),
             ('We ____________ count before we sign.', 'need to'),
             ('Only two people are ____________ open the cabinet.', 'allowed to'),
             ('You are ____________ count alone.', 'not allowed to'),
             ('Both people ____________ sign, every time. (have)', 'have to'),
             ('You ____________ check the balance before the shop '
              'opens. (have)', 'have to')]),
 dict(kind='short', rubric='Wall or a free choice? Write the sentence with the '
                           'right strength.',
      example='Counting alone — wall.  →  You are not allowed to count '
              'alone.',
      pairs=[('Counting alone — wall.',
              'You are not allowed to count alone.'),
             ('Doing the morning check when it is my turn — a free choice.',
              'You do not have to do the check today.'),
             ('Opening the cabinet without your name on the list — '
              'wall.',
              'You are not allowed to open the cabinet.'),
             ('Writing the note in your own words — a free choice.',
              'You do not have to use special words.'),
             ('Hiding a mistake with thick ink — wall.',
              'You are not allowed to hide a mistake.'),
             ('Asking the pharmacist a question — a free choice.',
              'You do not have to wait; you are allowed to ask now.')]),
 dict(kind='short', rubric='Answer from the register-line table at the '
                           'start of this unit.',
      example='What does the balance part hold?  (what must be in the '
              'cabinet now)',
      pairs=[('What does the balance part hold?', 'what must be in the cabinet now'),
             ('What does the in part hold?', 'what arrived, and from where'),
             ('What does the out part hold?', 'what went out, and who got it'),
             ('How many names does a line need?', 'two — the doer and the witness'),
             ('What does the date part hold?', 'when it happened'),
             ('Which part is the promise?', 'the balance')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right '
                         'word.',
      example='The register has to balance every day. — correct',
      pairs=[('The register have to balance every day.', 'has'),
             ('You are not allow to count alone.', 'allowed'),
             ('We needs to count before we sign.', 'need'),
             ('Do we has to sign both?', 'have'),
             ('Only two people is allowed to open it.', 'are'),
             ('You do not has to do the check today.', 'have')]),
],

listen_intro='Three recordings. Each one is short. Do the task before you '
             'listen, then the task while you listen, then the task after. '
             'The transcripts are at the back of this book, but do not '
             'read them first.',
listening=[
 dict(title='The morning balance check', genre='working dialogue',
      what='Samir and Rosa doing the daily check, line by line',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Book first. The balance says forty.'),
                  ('R', 'Counting now. Ten, twenty, thirty, forty.'),
                  ('L', 'Matches. Next line: the balance says twelve.'),
                  ('R', 'Twelve in the cabinet. Matches.'),
                  ('L', 'Sign here, and I sign under you.'),
                  ('R', 'Locked, signed, done. Ten minutes.')],
      conv_note='Six turns: a whole daily check, as it really sounds.',
      conv_cap='Book first, cabinet second, two names last.',
      fig=F.step_sequence('THE DAILY CHECK, MOVE BY MOVE',
            ['Read the balance in the book — book first.',
             'Count the cabinet — out loud, in tens.',
             'Say matches, or stop.',
             'Next line, same way.',
             'Two signatures, one lock, done.'],
            note='Five moves. Listen for who reads and who counts.'),
      fig_cap='The shape of the check, before you hear it.',
      script=[('Samir', 'Daily check. Are you ready to be my witness?'),
              ('Rosa', 'Ready. Why do you read and I count?'),
              ('Samir', 'Because the counter must not see the book.'),
              ('Rosa', 'Unit 4 again. Blind counting.'),
              ('Samir', 'Exactly. First line. The balance says forty.'),
              ('Rosa', 'Counting. Ten, twenty, thirty, forty. Forty.'),
              ('Samir', 'Matches. Tick. Next: the balance says twelve.'),
              ('Rosa', 'Twelve boxes. Matches.'),
              ('Samir', 'Next line says eight. Take your time.'),
              ('Rosa', 'Seven... no. Wait. One fell behind the tray.'),
              ('Samir', 'Count it all again, please. From the start.'),
              ('Rosa', 'Eight. It matches. That was close.'),
              ('Samir', 'No — that was the method working. You counted '
               'twice.'),
              ('Rosa', 'What happens if a line truly does not match?'),
              ('Samir', 'Everything stops. We tell the pharmacist the '
               'same hour.'),
              ('Rosa', 'Not the same week.'),
              ('Samir', 'Never the same week. A discrepancy grows old '
               'badly.'),
              ('Rosa', 'And who is allowed to do this check?'),
              ('Samir', 'Named people only. Your name went on the list '
               'yesterday.'),
              ('Rosa', 'So I have to sign now?'),
              ('Samir', 'We both do. Your name, then mine under it.'),
              ('Rosa', 'Signed. And the cabinet?'),
              ('Samir', 'Locked. Say it with me: locked, signed, done.'),
              ('Rosa', 'Locked, signed, done. Ten minutes.'),
              ('Samir', 'Ten minutes that let everyone sleep. Same time '
               'tomorrow.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose who does what.',
          how='Think of Unit 4’s blind counting. Decide, then listen.',
          example='The counter   a) reads the book   b) must not see the '
                  'book   c) signs alone.   Answer: b',
          bank=['the reader', 'the counter', 'the signatures', 'the '
                'lock'],
          bank_head='The four jobs of the check',
          pics=['book', 'counttriangle', 'pen', 'tick'],
          pairs=[('The check needs   a) one person   b) two people   '
                  'c) the inspector', 'b'),
                 ('A line that does not match means   a) wait a week   '
                  'b) stop and tell the pharmacist now   c) write a '
                  'guess', 'b'),
                 ('The check ends with   a) coffee   b) two signatures '
                  'and a lock   c) a phone call', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='The balance says forty.',
               pairs=[('Because the counter must not see the '
                       '____________.', 'book'),
                      ('One fell behind the ____________.', 'tray'),
                      ('That was the method working. You counted '
                       '____________.', 'twice'),
                      ('We tell the pharmacist the same ____________.', 'hour'),
                      ('A discrepancy grows ____________ badly.', 'old'),
                      ('Locked, signed, ____________.', 'done')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why does the counter not see the book?  (blind '
                       'counting)',
               pairs=[('Why does the counter not see the book?', 'blind counting — Unit 4'),
                      ('What did Rosa do when the count said seven?', 'counted it all again'),
                      ('When is a discrepancy reported?', 'the same hour, never the same week'),
                      ('Who is allowed to do the check?', 'named people only'),
                      ('What are the last three words?', 'locked, signed, done')])),
 dict(title='The rules, explained to a new assistant', genre='induction '
            'talk',
      what='Grace walking a new assistant through what is and is not '
           'allowed',
      speakers=['Grace Mensah', 'Lina Petrova'],
      conv_lines=[('L', 'This cupboard has its own law. Three rules.'),
                  ('R', 'Only named people?'),
                  ('L', 'That is rule one. You are not on the list '
                        'yet.'),
                  ('R', 'So what am I allowed to do?'),
                  ('L', 'Watch, learn, and ask. Everything else '
                        'waits.'),
                  ('R', 'Then I will watch the morning check.')],
      conv_cap='The three rules, on the first day.',
      fig=F.mini_table('ALLOWED, OR NOT ALLOWED?',
            ['You', 'The rule'],
            [['watch the daily check', 'allowed — and welcome'],
             ['ask any question', 'allowed — always'],
             ['open the cabinet', 'not allowed — named people only'],
             ['write in the register', 'not allowed — yet'],
             ['be a witness one day', 'allowed — after the training and '
              'the list']],
            highlight=[2, 3]),
      fig_cap='The walls are few and hard; everything else is open.',
      script=[('Grace', 'Welcome. Before anything else: this cupboard '
               'has its own law.'),
              ('Lina', 'The locked one in the corner?'),
              ('Grace', 'That one. The medicines inside are counted one '
               'by one, by law.'),
              ('Lina', 'Why those medicines?'),
              ('Grace', 'Because they can be misused, so the law watches '
               'every single box.'),
              ('Lina', 'Who is allowed to open it?'),
              ('Grace', 'Named people. The list is short.'),
              ('Grace', 'And you are not on it yet.'),
              ('Lina', 'Is that rule one?'),
              ('Grace', 'Rule one. Rule two: nobody counts alone. Ever.'),
              ('Lina', 'The witness.'),
              ('Grace', 'Always two names on every line. The doer and '
               'the witness.'),
              ('Lina', 'And rule three?'),
              ('Grace', 'The book is written in ink.'),
              ('Grace', 'And a mistake is crossed out with one line.'),
              ('Lina', 'Not covered up.'),
              ('Grace', 'Never covered up. A crossed-out mistake is honest. '
               'Thick ink is not.'),
              ('Lina', 'So what am I allowed to do, this month?'),
              ('Grace', 'Watch every daily check. Ask every question '
               'you have.'),
              ('Lina', 'And what do I have to do?'),
              ('Grace', 'Learn the three rules until you can say them asleep.'),
              ('Lina', 'And one day?'),
              ('Grace', 'After the training, your name goes on the list.'),
              ('Grace', 'Then you sign as witness.'),
              ('Lina', 'That feels far away.'),
              ('Grace', 'It is weeks, not years.'),
              ('Grace', 'The cupboard waits well. It is very patient.')],
      pre=dict(kind='choice',
          rubric='Before you listen, guess the three rules.',
          how='Use the allowed-or-not table. Decide, then listen.',
          example='Rule one is about   a) money   b) who may open it   '
                  'c) cleaning.   Answer: b',
          bank=['the list', 'the witness', 'the ink', 'the waiting'],
          bank_head='The four things Grace explains',
          pics=['form', 'person', 'pen', 'clock'],
          pairs=[('Nobody counts   a) fast   b) alone   c) at night', 'b'),
                 ('A mistake is   a) covered up   b) crossed out with one '
                  'line   c) rubbed out', 'b'),
                 ('The new assistant is allowed to   a) open the '
                  'cabinet   b) watch and ask   c) sign entries', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='This cupboard has its own law.',
               pairs=[('The medicines inside are counted one by one, by '
                       '____________.', 'law'),
                      ('And you are not on it ____________.', 'yet'),
                      ('Nobody counts alone. ____________.', 'Ever'),
                      ('A crossed-out mistake is ____________.', 'honest'),
                      ('Learn the three rules until you can say them '
                       '____________.', 'asleep'),
                      ('The cupboard waits well. It is very '
                       '____________.', 'patient')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is rule one?  (named people only)',
               pairs=[('What is rule one?', 'named people only may open it'),
                      ('What is rule two?', 'nobody counts alone — two names'),
                      ('What is rule three?', 'ink, and one honest line through a mistake'),
                      ('What is Lina allowed to do this month?', 'watch every check and ask questions'),
                      ('When does her name go on the list?', 'after the training')])),
 dict(title='The line that did not match', genre='told experience',
      what='Samir telling Rosa about a discrepancy, and what made it '
           'end well',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Once, the book said thirty and the cabinet '
                        'said twenty-nine.'),
                  ('R', 'What did you do first?'),
                  ('L', 'Nothing. That is the hard part.'),
                  ('R', 'Nothing?'),
                  ('L', 'No story, no fix, no quiet borrowing. We '
                        'stopped.'),
                  ('R', 'And then?')],
      conv_cap='The missing one, and the stop that saved the week.',
      fig=F.contrast('TWO ANSWERS TO A MISSING ONE',
            'THE QUIET FIX', ['Change the book to twenty-nine.',
                              'Say nothing; watch next week.',
                              'Borrow one from the new delivery.',
                              'Hope it was a counting slip.'],
            'THE STOP', ['Count again, both of us.',
                         'Tell the pharmacist the same hour.',
                         'Write the facts, in ink, two names.',
                         'Let the search start while the trail is '
                         'warm.'],
            'four quiet fixes, four small crimes',
            'four slow steps, one clean ending'),
      fig_cap='Every quiet fix feels kind. Every one makes it worse.',
      script=[('Samir', 'You asked what happens when a line does not match.'),
              ('Samir', 'It happened to me.'),
              ('Rosa', 'Here?'),
              ('Samir', 'Years ago, yes. The book said thirty. The '
               'cabinet said twenty-nine.'),
              ('Rosa', 'One missing.'),
              ('Samir', 'One. And one is the hardest number.'),
              ('Rosa', 'Why the hardest?'),
              ('Samir', 'Because one invites a quiet fix. Nobody '
               'misses one, you think.'),
              ('Rosa', 'What did you want to do?'),
              ('Samir', 'Honestly? Change the book. One line of the '
               'pen and no trouble.'),
              ('Rosa', 'But you did not.'),
              ('Samir', 'We counted again, together. Still '
               'twenty-nine.'),
              ('Rosa', 'Then?'),
              ('Samir', 'We told the pharmacist within the hour. She '
               'stopped everything.'),
              ('Rosa', 'What did the search find?'),
              ('Samir', 'A patient’s box, made up the day before and '
               'never collected.'),
              ('Rosa', 'So it was written out of the book—'),
              ('Samir', 'But still in the shop.'),
              ('Samir', 'Found in twenty minutes, because the trail was warm.'),
              ('Rosa', 'And if you had changed the book?'),
              ('Samir', 'Then the book lies forever.'),
              ('Samir', 'And the day the inspector counts, the lie is mine.'),
              ('Rosa', 'What did you write in the end?'),
              ('Samir', 'The facts: the numbers, the search, the box, the time.'),
              ('Samir', 'Two names under it.'),
              ('Rosa', 'So the register still shows the bad morning.'),
              ('Samir', 'Proudly.'),
              ('Samir', 'A register with a corrected line is a register you can trust.'),
              ('Rosa', 'Because it shows the method worked.'),
              ('Samir', 'Exactly. Clean books hide things. Honest '
               'books have scars.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what makes one missing box '
                 'dangerous.',
          how='Look at the two-answers figure. Decide, then listen.',
          example='One missing is hard because   a) it is heavy   b) it '
                  'invites a quiet fix   c) it is cheap.   Answer: b',
          bank=['the quiet fix', 'the stop', 'the search', 'the scar'],
          bank_head='The four turns of the story',
          pics=['cross', 'tick', 'flash', 'pen'],
          pairs=[('The missing box was   a) stolen   b) made up and '
                  'never collected   c) broken', 'b'),
                 ('The search worked because   a) the trail was warm   '
                  'b) the shop was small   c) the book was new', 'a'),
                 ('An honest register   a) has no mistakes   b) has '
                  'scars   c) is secret', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='The book said thirty.',
               pairs=[('And one is the hardest ____________.', 'number'),
                      ('One line of the pen and no ____________.', 'trouble'),
                      ('We counted again, ____________.', 'together'),
                      ('Found in twenty minutes, because the trail was '
                       '____________.', 'warm'),
                      ('Then the book lies ____________.', 'forever'),
                      ('Honest books have ____________.', 'scars')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why is one the hardest number?  (it invites a '
                       'quiet fix)',
               pairs=[('Why is one the hardest number?', 'it invites a quiet fix'),
                      ('What did Samir want to do, honestly?', 'change the book'),
                      ('Where was the missing box?', 'made up for a patient, never collected'),
                      ('Why did the search work?', 'the trail was warm — the same hour'),
                      ('What do honest books have?', 'scars')])),
],

speaking=[
 dict(title='The daily check, out loud', genre='scripted model',
      rubric='Do the whole daily check with a partner: reader and '
             'counter, three lines, two signatures, one lock.',
      how='Work in pairs. Read the model twice. Then close the book and '
          'run the check with your own three numbers, as it would sound in your own pharmacy.',
      model=[('Reader', 'Daily check. First line: the balance says '
              'forty.'),
             ('Counter', 'Counting. Ten, twenty, thirty, forty. '
              'Matches.'),
             ('Reader', 'Second line: the balance says twelve.'),
             ('Counter', 'Twelve. Matches.'),
             ('Reader', 'Third line: eight. Take your time.'),
             ('Counter', 'Eight. Matches. Sign, and I sign under you. '
              'Locked, signed, done.')],
      conv=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Book first. The balance says forty.'),
                  ('R', 'Ten, twenty, thirty, forty. Matches.'),
                  ('L', 'Sign here, and I sign under you.'),
                  ('R', 'Locked, signed, done.')],
      frame=[['Change this', 'To this'],
             ['forty', 'your own three numbers'],
             ['Matches.', 'or: Stop — it does not match.'],
             ['Locked, signed, done.', 'the closing words of your own '
              'pharmacy'],
             ['Take your time.', 'what you say when a line is slow']],
      fig=F.phrase_box('THE CHECK, AS WORDS', [
          ('The reader', ['The balance says forty.',
                          'Take your time.']),
          ('The counter', ['Counting. Ten, twenty, thirty, forty.',
                           'Matches. — or — Stop.']),
          ('Both', ['Sign, and I sign under you.',
                    'Locked, signed, done.'])]),
      fig_cap='A whole legal duty, in six spoken lines.',
      checklist=['the reader never counted; the counter never read',
                 'every line got matches or stop — nothing in between',
                 'both names went on, in order',
                 'the lock was said out loud at the end']),
 dict(title='Explaining a wall without offence', genre='register shift',
      rubric='A helpful colleague from the front shop offers to get '
             'something from the cabinet. Refuse the offer and keep the '
             'colleague.',
      how='Your partner plays the colleague and pushes once: “I am only '
          'trying to help.” Answer both lines kindly. Then swap.',
      model=[('Colleague', 'The queue is long — give me the key, I will '
              'get it.'),
             ('You', 'I cannot — and it is not about trust.'),
             ('You', 'That cupboard is named-people-only, by law. My '
              'name is on the list; the key stays with the list.'),
             ('Colleague', 'I am only trying to help.'),
             ('You', 'You are helping. Take the queue, and I will do '
              'the cupboard.'),
             ('You', 'Two minutes and we are both free.')],
      frame=[['Change this', 'To this'],
             ['the queue is long', 'your own busy moment'],
             ['named-people-only, by law', 'your own plain reason'],
             ['Take the queue', 'the job you hand them instead'],
             ['Two minutes', 'your own honest time']],
      fig=F.contrast('TWO REFUSALS',
            'THE COLD ONE', ['No. You are not allowed.',
                             'Rules are rules.',
                             'Do not touch the key.'],
            'THE WARM ONE', ['It is not about trust — the list is the '
                             'law.',
                             'You are helping: take the queue.',
                             'Two minutes and we are both free.'],
            'right, and costly', 'right, and free'),
      fig_cap='Both refusals keep the law. Only one keeps the '
              'colleague.',
      checklist=['the wall stayed a wall — the key never moved',
                 '“not about trust” was said',
                 'the colleague got a real job, not a push away',
                 'the law was named without being waved around']),
 dict(title='Reporting a line that does not match', genre='role-play '
            'with a task',
      rubric='The morning check finds a discrepancy. Report it to the '
             'pharmacist: facts, numbers, times — no story.',
      how='Student A reports; Student B is the pharmacist and asks '
          'three questions from the card. Then swap cards.',
      model=[('You', 'The check stopped on line three. Book says '
              'thirty; cabinet says twenty-nine.'),
             ('Pharmacist', 'Counted how many times?'),
             ('You', 'Twice, both of us, blind. Same number both '
              'times.'),
             ('Pharmacist', 'When was the line last touched?'),
             ('You', 'Yesterday, four o’clock — an out, two names, '
              'signed.'),
             ('Pharmacist', 'Good report. Nothing moves; I am coming '
              'now.')],
      conv=['Rosa Almeida', 'Petra Horakova'],
      conv_lines=[('L', 'The check stopped on line three.'),
                  ('R', 'Numbers first.'),
                  ('L', 'Book thirty, cabinet twenty-nine, counted '
                        'twice.'),
                  ('R', 'Nothing moves. I am coming now.')],
      cards=[dict(who='Pharmacist card 1', brief='Ask: counted how many '
                  'times? last entry when? who held the key '
                  'yesterday?'),
             dict(who='Pharmacist card 2', brief='Ask: which line? any '
                  'made-up boxes waiting? who is your witness?')],
      fig=F.step_sequence('THE REPORT, IN FOUR MOVES',
            ['Where it stopped: the line.',
             'The two numbers, and how often counted.',
             'The last entry: when, what, which names.',
             'Then silence. The questions are theirs.'],
            stop_points=[3],
            note='The marked move is the hardest: stop talking before '
                 'the story starts.'),
      fig_cap='Four moves. The fourth is the discipline.',
      checklist=['numbers came before everything',
                 'no guess and no story was said',
                 'the last entry was read out, with names',
                 'the report ended; the questions began']),
],

reading=[
 dict(title='Why this book is different', genre='textbook extract',
      fig=F.mini_table('TWO BOOKS, SIDE BY SIDE',
            ['The ordinary stock book', 'The register'],
            [['counted when the rota says', 'balanced every day'],
             ['one counter is fine', 'two names on every line'],
             ['pencil is tolerated', 'ink, always'],
             ['a mistake is corrected', 'a mistake is crossed out, '
              'in the open'],
             ['the shop reads it', 'the law reads it']],
            highlight=[4]),
      fig_cap='Same shelves, different law. The last row explains all '
              'the others.',
      pre=dict(rubric='Look at the two books. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which book is the law reading?',
                      'What happens to a mistake in the register?']),
      text=[
       'Unit 4 taught you to count the shop. This unit is about a '
       'smaller book with heavier rules: the register of the watched '
       'medicines. It looks like the stock book. It is not like the '
       'stock book.',
       'The difference is the reader. The stock book is read by the '
       'shop: it serves the ordering and the shelves. The register is '
       'read by the law. Any day, an inspector is allowed '
       'to open it, point at a line, and ask: show me. '
       'Everything strange about the register follows from that one '
       'fact.',
       'The balance has to match the cabinet every day — because a '
       'difference found today has a warm trail, and one found next '
       'month has none. Every entry needs two names — because one '
       'name says trust me, and two names say check us. The ink is '
       'law — because ink cannot quietly become a different number '
       'next week.',
       'Even the mistakes have a rule. You are not allowed to hide '
       'one, and you do not need to. Cross it out with one line, so '
       'the old words still show, write the right words beside it, '
       'and sign. A register with crossed-out lines is not a bad '
       'register. It is an honest one, showing its working.',
       'And the balance line is a promise with a date on it. When '
       'you sign the daily check, you are not saying the book is '
       'probably right. You are saying: on this morning, these two '
       'people counted, and the cabinet and the book agreed. That '
       'sentence, signed, is what the inspector is really reading.',
       'So the register asks more of you than any other page in the '
       'pharmacy: ink, two names, a daily balance, and mistakes worn '
       'openly. In return it gives what no other book can. The whole '
       'shop can trust that cupboard — without having to trust any '
       'one person.'],
      source=('Controlled-drug registers are balanced regularly, '
              'entries made in ink with corrections left legible.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Who reads the register?  (the law)',
               pairs=[('Who reads the register?', 'the law — the inspector'),
                      ('Why must the balance match daily?', 'a difference found today has a warm trail'),
                      ('What do two names say?', 'check us — not trust me'),
                      ('Why ink?', 'ink cannot quietly become a different number'),
                      ('What is a register with crossed-out lines?', 'an honest one, showing its working'),
                      ('What is the signed daily check, really?', 'a promise with a date on it')])},
      post=dict(kind='short', rubric='Why is it built this way? Answer '
                                     'in a few words.',
               example='Why can the inspector come any day?  (so the '
                       'book must be right every day)',
               pairs=[('Why can the inspector come any day?',
                       'so the book must be right every day'),
                      ('Why are mistakes crossed out, not covered up?',
                       'the old words must still show'),
                      ('Why two names and not one?',
                       'one says trust me; two say check us'),
                      ('What does the register buy with all its '
                       'rules?', 'trust without trusting any person')])),
 dict(title='One page of the register, read line by line', genre='annotated record',
      fig=F.form_annotated('ONE PAGE, FIVE ENTRIES', 'READ IT LIKE THE '
            'INSPECTOR',
            [('Monday, in', 'ten received from the wholesaler — two '
              'names'),
             ('Monday, out', 'two to a patient, prescription number '
              'written — two names'),
             ('Tuesday, out', 'one line crossed out, rewritten beside, '
              'signed'),
             ('Wednesday, check', 'daily balance agreed and signed, '
              'both names'),
             ('Thursday, out', 'one out — and only one name')],
            callouts=[(2, 'the honest scar: old words still readable'),
                      (4, 'the fault on this page — find it')]),
      fig_cap='Four good lines and one fault. The inspector finds it '
              'in seconds; so can you.',
      pre=dict(rubric='Look at the page. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['the crossed-out line', 'what Wednesday’s line '
                      'is', 'the fault on the page']),
      text=[
       'Here is one week of a register page, with the shop’s own '
       'names changed. Read it the way the inspector reads: fast, '
       'line by line, looking for the shape of each entry rather '
       'than the story of the week.',
       'Monday has an in: ten received, the wholesaler named, two '
       'signatures. An in needs its source the way an out needs its '
       'patient — a number arriving from nowhere is as strange as '
       'one leaving for nowhere.',
       'Monday also has an out: two boxes to a patient, the '
       'prescription number written next to the names. The register '
       'never holds the patient’s story — that lives in the '
       'prescription — but it has to hold the road back that leads '
       'there.',
       'Tuesday holds the page’s scar. A line is crossed out, with '
       'the old words still readable. The right words sit beside '
       'it, signed. Somebody '
       'wrote three for thirteen, caught it, and fixed it in the '
       'open. This is what the crossing-out rule looks like when it '
       'is kept: nothing beautiful, everything honest.',
       'Wednesday is the daily check: balance agreed, cabinet '
       'counted, two names. Notice that the line records an '
       'agreement, not a number alone. The book and the cupboard '
       'agreed that morning, and two people signed.',
       'And Thursday holds the fault. One box out, prescription '
       'number present, everything in order — except a single name '
       'where there have to be two. Perhaps the witness was called '
       'away; perhaps it was busy. The register does not record '
       'reasons. It records that, for one line, nobody can say '
       'check us.',
       'What happens now is this unit’s whole lesson, in three moves. '
       'The missing witness is told. The line gets its second look '
       'the same day. A short signed note explains the late '
       'signature. Quietly letting it stand would cost nothing this '
       'week — and everything on the day someone asks: and who '
       'watched?'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does an in need?  (its source)',
               pairs=[('What does an in need?', 'its source — the wholesaler named'),
                      ('What thread does an out hold?', 'the prescription number'),
                      ('What is Tuesday’s line?', 'the honest scar — crossed out, rewritten, signed'),
                      ('What does Wednesday record?', 'an agreement — book and cabinet matched'),
                      ('What is Thursday’s fault?', 'one name where there have to be two'),
                      ('What happens to the fault?', 'second look the same day, and a signed note')])},
      post=dict(kind='short', rubric='What is wrong? Write the right '
                                     'move.',
               example='“Leave Thursday; nobody will notice.”  (the '
                       'line gets its second look the same day, with a '
                       'note)',
               pairs=[('“Leave Thursday; nobody will notice.”',
                       'second look the same day, and a signed note'),
                      ('“Rub out Tuesday’s mistake and write it '
                       'cleanly.”',
                       'cross out with one line; the old words must '
                       'show'),
                      ('“An in from nowhere is fine if the count is '
                       'right.”',
                       'every in needs its named source'),
                      ('“The register should tell the patient’s '
                       'story.”',
                       'the register holds the road back — the '
                       'prescription holds the story')])),
 dict(title='Why the rules are heavy on purpose', genre='explainer',
      fig=F.step_sequence('HOW THE RULES PROTECT YOU',
            ['The list says who may open — so any question has a short '
             'list too.',
             'Two names on every line — so no one carries a line '
             'alone.',
             'Ink and open corrections — so nobody can rewrite your '
             'work.',
             'The daily balance — so a problem is hours old, not '
             'months.',
             'The same-hour report — so the trail is warm and the '
             'search is short.'],
            note='Five rules, and every one of them is there to keep you '
                 'safe as much as to bind you.'),
      fig_cap='Read the rules again as protections, and they change '
              'colour.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and compare '
                   'with the rules in your own country.',
               items=['Who do you think the register rules protect '
                      'most?',
                      'Why might a worker WANT the two-names rule?']),
      text=[
       'New assistants meet the register like a test they did not '
       'ask for: rules, lists, signatures, and the feeling of being '
       'watched. This reading argues the other way. Every heavy rule '
       'on that book keeps somebody safe — and most of all, the '
       'people who keep it.',
       'Start with the short list of key holders. It feels cold: '
       'only named people. But turn it around. On the bad day — a '
       'real discrepancy, a real question — the list is what clears '
       'you. If your name is not on it, the question was never about '
       'you. A cupboard everyone may open puts a question over '
       'everyone. A short list keeps the question short too.',
       'The two-names rule is the same safety, worn closer. A line '
       'with one name carries one person’s whole word. A line with '
       'two names is very hard to doubt — and very hard to pin on '
       'one person. The witness is not watching you. The witness is '
       'standing beside you.',
       'Ink, and the open crossing-out, protect your own past work. '
       'Work written in ink cannot be rewritten by any person after '
       'you. Your good Tuesday cannot become somebody’s bad Friday. '
       'The crossed-out line that feels bad today is what shows, '
       'years later, that this book hides nothing — your mistakes '
       'and your honest work alike.',
       'And the daily balance, the heaviest duty of all, is the '
       'kindest. A register balanced daily can only ever be one day '
       'wrong. Whatever happens, the question is about yesterday, '
       'with yesterday’s people and a warm trail. Nobody has to '
       'answer for a silent month.',
       'Where exactly these duties sit is written in each country’s '
       'own law. Your own pharmacy’s rules name the medicines and '
       'the checks. The shape travels everywhere: short lists, two '
       'names, ink, daily balance, same-hour reports. Learn to keep '
       'the rules because you have to. Then notice, slowly, that '
       'they are keeping you.'],
      source=('Controlled-drug custody rules pair access lists, '
              'witnessing and regular balancing.',
              'Common regulatory practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the short list do on the bad day?  '
                       '(clears you)',
               pairs=[('What does the short list do on the bad day?', 'clears you — the question stays short'),
                      ('Who is the witness, really?', 'someone standing beside you, not watching you'),
                      ('What does ink protect?', 'your own past work — nobody can rewrite it'),
                      ('How wrong can a daily-balanced register be?', 'one day'),
                      ('Where are the exact duties written?', 'each country’s own law'),
                      ('What should you notice slowly?', 'the rules are keeping you')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the crossing-out '
                 'in ten words or fewer.',
          how='Then say which rule you would now defend to a tired '
              'colleague, and how.',
          example='The rules mostly protect the medicines.  —  false: '
                  'most of all they protect the keepers',
          bank=['the short list', 'the two names', 'the ink', 'the one '
                'day'],
          bank_head='What keeps you safe, four ways',
          pics=['form', 'person', 'pen', 'calendar'],
          pairs=[('A cupboard everyone may open puts a question over '
                  'everyone.', 'true'),
                 ('The witness is there to watch you.',
                  'false — the witness stands beside you'),
                 ('A crossed-out line weakens the register.',
                  'false — it proves the book hides nothing'),
                 ('A daily-balanced register can be months wrong.',
                  'false — one day at most'),
                 ('The exact duties are the same in every country.',
                  'false — each country’s law names them')])),
],

writing=[
 dict(title='The discrepancy note', genre='incident note',
      rubric='The morning check found book thirty, cabinet twenty-nine. '
             'Write the five-line note that goes to the pharmacist.',
      how='Facts, numbers, names and times. No story — Unit 5’s rules '
          'hold here with the law behind them.',
      fig=F.form_annotated('THE NOTE, LINE BY LINE', 'FIVE LINES',
            [('The line', 'which register line, and the two numbers'),
             ('The counting', 'counted how many times, by which people, '
              'blind'),
             ('The last entry', 'when the line last moved, with its '
              'names'),
             ('What was done', 'stopped, told the pharmacist, the '
              'time'),
             ('The signatures', 'both names, in ink')],
            callouts=[(1, 'twice, two people, blind — or it is not a '
                      'count'),
                      (3, 'the same hour, written as a time')]),
      fig_cap='Five lines in ink. The note is short because the facts '
              'are.',
      model=['Line three of the register: book thirty, cabinet '
             'twenty-nine.',
             'Counted twice, by two people, blind. Same numbers both '
             'times.',
             'Last entry on the line: yesterday at four, one out, two '
             'names, signed.',
             'Check stopped at eight-ten; responsible pharmacist told '
             'at eight-fifteen.',
             'Signed: R. Almeida. Witnessed: S. Haddad.'],
      scaffold=['The line and the numbers:', 'The counting:',
                'The last entry:', 'What was done, with times:',
                'The signatures:'],
      checklist=['both numbers in the first line',
                 'counted twice, blind, two people — stated',
                 'times written as times, not as “quickly”',
                 'no guess anywhere on the page']),
 dict(title='The key-holder board', genre='notice',
      rubric='Write the small board that hangs by the cabinet: who '
             'holds the key today, and the two rules under it.',
      how='A tired colleague reads it in three seconds. Big words, few '
          'of them.',
      fig=F.contrast('TWO BOARDS',
            'THE VAGUE BOARD', ['Key: ask around.',
                                'Authorised personnel only.',
                                'Remember the procedures.'],
            'THE CLEAR BOARD', ['Key today: Samir.',
                                'Named people only. Two names on '
                                'every line.',
                                'Not on the list? Ask — do not '
                                'open.'],
            'reads like furniture', 'reads like a rule'),
      fig_cap='The clear board names a person and draws two lines.',
      model=['KEY TODAY: SAMIR.',
             'Named people only.',
             'Two names on every line — the doer and the witness.',
             'Not on the list? Ask Samir — do not open.'],
      scaffold=['The key holder, by name', 'The list rule',
                'The two-names rule', 'What everyone else does'],
      checklist=['a name, not a job title, holds the key',
                 'the two rules fit in one breath each',
                 'the last line gives the outsider a move, not a '
                 'an angry word',
                 'three seconds is enough']),
 dict(title='The handover paragraph', genre='handover note',
      rubric='You are leaving for a week. Write the register handover '
             'for the colleague who takes over: duties, permissions, '
             'walls.',
      how='Use have to, need to and allowed to at least once each. '
          'The reader has done this before; remind, do not teach.',
      fig=F.mini_table('THE HANDOVER, SORTED',
            ['Kind', 'The line'],
            [['duty', 'the balance has to be checked every morning'],
             ['first step', 'you need to be on the list before '
              'touching the key'],
             ['permission', 'you are allowed to correct in ink, one '
              'line, signed'],
             ['wall', 'nobody is allowed to count alone'],
             ['the same hour', 'a discrepancy goes to the pharmacist '
              'at once']],
            highlight=[3]),
      fig_cap='Five kinds of line. The grammar tells the reader which '
              'is which.',
      model=['The daily check has to happen before opening: book '
             'first, cabinet second, two names.',
             'You need to confirm your name is on this week’s list '
             'before you take the key.',
             'You are allowed to correct a mistake — one line, in '
             'ink, signed beside it.',
             'Nobody is allowed to count alone, including you and '
             'including me.',
             'If a line does not match, everything stops and the '
             'pharmacist hears the same hour. The key lives with the '
             'list. Good week.'],
      scaffold=['The daily duty', 'The first step', 'The permission',
                'The wall', 'The same-hour rule, and the key'],
      checklist=['have to, need to and allowed to each appeared',
                 'walls and free choices were not swapped',
                 'the same-hour rule closed the note',
                 'it reminds without teaching']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The check, rebuilt',
   kind='order', rubric='Put the daily check in order, 1 to 6.',
   how='Then say which step people want to jump over when it is busy, and '
       'what the jumping over costs.',
   example='Read the balance in the book.  —  1',
   bank=['the book', 'the count', 'the match', 'the names'],
   bank_head='The steps these lines belong to',
   pics=['book', 'counttriangle', 'tick', 'pen'],
   pairs=[('Read the balance in the book.', '1'),
          ('Count the cabinet, blind, out loud.', '2'),
          ('Say matches — or stop.', '3'),
          ('Do the next line the same way.', '4'),
          ('Both people sign, in order.', '5'),
          ('Lock, and say it: locked, signed, done.', '6')],
   fig=F.step_sequence('THE CHECK, IN ORDER',
     ['Book.', 'Count.', 'Match or stop.', 'Next line.', 'Two names.',
      'Lock.'],
     stop_points=[2],
     note='The marked step has only two answers. “Close enough” is '
          'not one of them.'),
   fig_cap='Six steps, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 6.3',
   kind='choice', rubric='Listen to 6.3 once more and circle a, b or '
                         'c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='The book said   a) thirty   b) thirteen   c) three.   '
           'Answer: a',
   bank=['the pen', 'the hour', 'the box', 'the scar'],
   bank_head='The four small things to listen for this time',
   pics=['pen', 'clock', 'pbag', 'book'],
   pairs=[('Samir wanted, honestly, to   a) call the police   '
           'b) change the book   c) go home', 'b'),
          ('They counted again   a) alone   b) together   c) next '
           'day', 'b'),
          ('The box was found in   a) twenty minutes   b) a week   '
           'c) a month', 'a'),
          ('Clean books   a) win prizes   b) hide things   c) are '
           'required', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'the exact temptation'],
      ['the happy ending', 'why the trail was warm'],
      ['the moral', 'the sentence about scars']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The borrowed box',
   rubric='A colleague suggests borrowing one box from the new, '
          'unbooked delivery to make the line match. Refuse, with the '
          'reason and the right move.',
   how='Student B says: “The delivery has plenty — move one over and '
       'the book balances. We will sort it Monday.” Three minutes, '
       'then swap.',
   model=[('Partner', 'Move one over from the delivery and the book '
           'balances. We sort it Monday.'),
          ('You', 'Then both lines lie — the register and the '
           'delivery.'),
          ('You', 'And the trail goes cold over the weekend.'),
          ('You', 'We are not allowed to fix a number with a box. '
           'Only with the truth.'),
          ('Partner', 'So what do we do?'),
          ('You', 'Stop, count together, and the pharmacist hears it '
           'this hour. That IS sorting it.')],
   checklist=['both lies were named — register and delivery',
              'the cold trail was named',
              'not allowed to was said, and meant',
              'the right move replaced the shortcut'],
   fig=F.conversation('THE QUIET FIX, REFUSED',
     dict(name='You', role='holding the line', skin='2', hair='black',
          style='short', tunic='teal'),
     dict(name='The colleague', role='offering the easy road', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'Move one over and the book balances. We sort it '
       'Monday.'),
      ('L', 'Then both lines lie, and the trail goes cold by '
       'Monday.'),
      ('L', 'We are not allowed to fix a number with a box.'),
      ('R', 'So what do we do?'),
      ('L', 'Stop, count together, tell the pharmacist this hour.')],
     note='The warm no names the cost; the plan replaces the '
          'shortcut.'),
   fig_cap='The quiet fix, refused with a plan instead of a lecture.'),
 dict(skill='writing', title='The same morning, for the register '
                             'itself',
   rubric='Write the two register lines for the found-box morning: '
          'the stopped check, and the closing line after the box was '
          'found.',
   how='Register language, not note language: short, ink, numbers, '
       'names. Two lines only.',
   model=['08:10 — Daily check stopped, line three: book 30, cabinet '
          '29, counted twice blind. Pharmacist informed 08:15. R.A. / '
          'S.H.',
          '08:40 — One box located: made up for patient (prescription '
          'number written), not collected. Line corrected, balance 30 '
          'agreed. R.A. / S.H.'],
   scaffold=['The stop line: time, numbers, counting, who was told',
             'The closing line: what was found, the crossing-out, the '
             'agreed balance'],
   checklist=['times as times, numbers as numbers',
              'the prescription number line was written',
              'both lines carry both names',
              'nothing in either line needs a story to be understood'],
   fig=F.mini_table('NOTE LANGUAGE AGAINST REGISTER LANGUAGE',
     ['The note says', 'The register says'],
     [['we found it quite quickly', '08:40 — one box located'],
      ['it was for a patient', 'prescription number written'],
      ['everything is fine now', 'balance 30 agreed'],
      ['we both checked', 'R.A. / S.H.']],
     highlight=[3]),
   fig_cap='The register version is shorter and stronger every '
           'time.'),
 dict(skill='reading', title='Duty, step, permission or wall?',
   kind='sort', rubric='Write D for a duty, S for a first step, P for '
                       'a permission and W for a wall.',
   columns=('D', 'W'),
   how='Ds and Ss go in the left column; Ps and Ws in the right. Mark '
       'each line with its letter too. Then rewrite one W as the '
       'warm no.',
   example='The register has to balance every day.  —  D',
   bank=['have to', 'need to', 'allowed to', 'not allowed to'],
   bank_head='The four shapes, as grammar',
   pics=['book', 'counttriangle', 'tick', 'cross'],
   pairs=[('The register has to balance every day.', 'D'),
          ('You need to be on the list before touching the key.', 'D'),
          ('You are allowed to correct in ink, one line, signed.', 'W'),
          ('Nobody is allowed to count alone.', 'W'),
          ('Both people have to sign every entry.', 'D'),
          ('You are not allowed to fix a number with a box.', 'W')],
   fig=F.contrast('THE FOUR SHAPES, ONCE MORE',
     'LEFT COLUMN', ['Duties: have to.', 'First steps: need to.'],
     'RIGHT COLUMN', ['Permissions: allowed to.',
                      'Walls: not allowed to.'],
     'what must happen', 'what may, and may never'),
   fig_cap='If the letter is hard to choose, say the sentence aloud '
           'and listen for its strength.'),
],

fluency=dict(
  title='The register, three times',
  rubric='Explain the register to a new assistant, out loud, three '
         'times.',
  how='Three minutes with the first partner, two with the second, one '
      'with the third. Same explanation every time. Nothing new goes '
      'in.',
  content=['The locked cabinet has its own book, and the law reads '
           'it.',
           'The balance has to match the cabinet every day.',
           'Every entry needs two names: the doer and the witness.',
           'Ink always; a mistake is crossed out, never covered up.',
           'Only named people are allowed to open it — and that list '
           'protects them.',
           'A line that does not match: stop, count together, tell '
           'the pharmacist the same hour.'],
  words=['the register', 'the cabinet', 'the balance', 'the entry',
         'the witness', 'to check', 'to sign', 'to lock'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can hand the whole law of the cupboard to a new '
        'colleague in one minute — duties, permissions and walls, '
        'each with its right strength.',
  ask='Which rule lost its reason first when you spoke faster — and '
      'which reason must never fall out?',
  icons=['book', 'balance', 'person', 'tick']),

cases_intro='Three short cases from real register mornings. Each one '
            'can be answered in more than one way. Work in threes. Say '
            'what you would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The witness who signs without watching',
  situation=['The two-names rule is kept — on paper. In practice, one '
             'colleague counts while the other serves, and the '
             '“witness” signs the line afterwards, from the far side '
             'of the room.',
             'Rosa is asked to sign as witness for a count she did '
             'not see. The counter is older, careful, and almost '
             'certainly right.'],
  who=['Rosa Almeida'],
  facts=['The count is probably correct.',
         'Rosa did not see it.',
         'Her signature says: I watched.',
         'The counter is older and busy, not dishonest.'],
  question='What does Rosa say in the next thirty seconds — and what '
           'does she sign?',
  questions=['What exactly does the witness signature say?',
             'How can Rosa refuse the signature without pointing at '
             'a colleague?',
             'What is the thirty-second fix that keeps everyone’s '
             'day moving?'],
  words=['the witness', 'to sign', 'to count', 'allowed', 'together'],
  language=[('Holding the signature', ['My name there says I watched '
                                       '— and I did not.',
                                       'It is not about your count. '
                                       'It is about my name.']),
            ('The quick fix', ['Count it once more with me watching '
                               '— thirty seconds.',
                               'Then I sign, and it is true.'])],
  how='In threes. Five minutes. One person writes Rosa’s two '
      'sentences, word for word.',
  point='You can protect your signature without pointing at a '
        'colleague: make the line true, then sign it.',
  ask='Say the two sentences at counter speed, kindly.',
  note='The older colleague is not the problem; the habit is. The '
       'thirty-second recount fixes the habit without a fight.',
  icons=['person', 'pen', 'tick', 'clock'],
  guidance=('Common practice', 'Witnessing of controlled-drug '
            'transactions means direct observation',
            'Common regulatory practice, 2025–2026.')),
 dict(tier='C', title='The key left in the lock',
  situation=['Monday afternoon, the shop is loud, and Grace finds '
             'the cabinet key sitting in the lock — cabinet shut, '
             'nothing wrong to see. The key holder today is Samir, '
             'who is with a patient.',
             'The register says the last entry was an hour ago. '
             'Nobody knows how long the key has been there.'],
  who=['Grace Mensah', 'Samir Haddad'],
  facts=['The cabinet is shut; the key was in the lock.',
         'The gap is up to one hour.',
         'Nothing is known to be missing — yet.',
         'Shouting about it teaches everyone to hide the next '
         'mistake.'],
  question='What has to happen in the next ten minutes, and in what '
           'order?',
  questions=['What is checked first, and who by?',
             'What does this become: a register line, a note, or '
             'nothing?',
             'How is it raised with Samir so it never happens '
             'again — and never gets covered up?'],
  words=['the key', 'the balance', 'to check', 'the entry', 'to '
         'report'],
  language=[('The first ten minutes', ['Take the key out first. Then an '
                                       'unplanned balance check, two '
                                       'people, now.',
                                       'The check answers the only '
                                       'question that matters: is '
                                       'everything there?']),
            ('Raising it well', ['A short note, signed by both: the '
                                 'key, the gap, the clean check.',
                                 'Said to Samir straight: it was '
                                 'yours today — and it could have '
                                 'been mine.'])],
  how='In threes. Five minutes. Agree the order of the ten minutes, '
      'then the one sentence said to Samir.',
  point='You can treat a near miss as a gift: take the key, check, write, '
        'and say it straight without hard words.',
  ask='Say the sentence to Samir out loud. If it would make YOU '
      'hide the next mistake, make it kinder and try again.',
  note='The clean check is what makes the honest note cheap. Skip '
       'the check, and next week the note is expensive.',
  icons=['flash', 'balance', 'pen', 'speech']),
 dict(tier='C', title='The inspector at nine in the morning',
  situation=['A quiet Tuesday, and a person at the counter shows a '
             'card: an inspector, asking to see the register and '
             'the cabinet. The responsible pharmacist arrives in '
             'twenty minutes. Rosa is the most older person '
             'present.',
             'The register is in order — yesterday’s check is '
             'signed. Rosa has never met an inspector.'],
  who=['Rosa Almeida'],
  facts=['The inspector may ask, any day, without warning.',
         'The pharmacist is twenty minutes away.',
         'The register is in order and yesterday’s check is '
         'signed.',
         'Fear looks bad; so does blocking the door.'],
  question='What does Rosa do, say, and NOT do in the twenty '
           'minutes?',
  questions=['What is she allowed to show, and what should wait for '
             'the pharmacist?',
             'What does she say in the first minute?',
             'Why is a well-kept register her best friend right '
             'now?'],
  words=['the inspector', 'the register', 'allowed', 'the '
         'pharmacist', 'to show'],
  language=[('The first minute', ['Welcome. The responsible '
                                  'pharmacist is twenty minutes '
                                  'away; I have called her.',
                                  'The register is here, and '
                                  'yesterday’s check is signed. '
                                  'Please sit.']),
            ('Holding the line', ['The book speaks for itself; I do '
                                  'not need to explain it.',
                                  'The cabinet opens when the '
                                  'pharmacist arrives — that is our '
                                  'own rule, and I think a good '
                                  'one.'])],
  how='In threes. Five minutes. One plays the inspector, one plays '
      'Rosa, one listens for fear words.',
  point='You can meet an inspector with a phone call, a chair and '
        'an honest book — and let the register do the talking.',
  ask='Say the first-minute speech once, at real speed, with the '
      'phone call in it.',
  note='The register was written for this exact morning. If it was '
       'kept honestly, today it is the easiest book in the shop.',
  icons=['person', 'book', 'phone', 'tick']),
],

end_fig_title='THE REGISTER, IN ONE PICTURE',
end_fig_steps=['The locked cabinet has its own book, and the law '
               'reads it.',
               'The balance has to match the cabinet, every day.',
               'Two names on every line: the doer and the witness.',
               'Ink, and the honest scar: crossed out, never covered up.',
               'Only named people are allowed — and the short list '
               'protects them.',
               'A line that does not match: stop, count together, '
               'tell the pharmacist the same hour.'],
end_fig_note='Six lines. If you only remember one, remember: the '
             'rules are keeping you.',
end_fig_cap='The whole of Unit 6 on one page.',

p1_recap=['You have met the cabinet with its own law, and the line '
          'where the balance is a promise.',
          'You have guessed at who is allowed — and the unit will '
          'now make the guesses exact.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['book', 'shelfunit', 'balance', 'person'],
p2_recap=['Eight terms you can now use: the register, the cabinet, '
          'the balance, the entry, the witness, to check, to sign, '
          'to lock.',
          'Ten sentences that carry the morning check and the honest '
          'note.',
          'One pair to keep apart: do not have to, and not allowed '
          'to.'],
p2_ask='Which three of the eight terms would you need to explain the '
       'daily check?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['book', 'balance', 'pen', 'tick'],
p4_recap=['Have to for the duty, need to for the first step, allowed '
          'to for the permission, not allowed to for the wall.',
          'Do not have to is a free choice. Swapping it with the wall '
          'changes the law.'],
p4_ask='Say one duty, one step, one permission and one wall from '
       'your own week.',
p10_recap=['You can run the daily check out loud, hold a signature, '
           'refuse a quiet fix, and meet an inspector with a chair '
           'and a phone call.',
           'You can write the discrepancy note and the two register '
           'lines that close it.',
           'Unit 7 is somebody’s first day — and you will be the one '
           'explaining the rules you now own.'],
p10_ask='Explain the register to the person next to you, from '
        'memory, ending with the same-hour rule.',
)

for _i, _pt in enumerate([
    'You now know the daily check: book first, blind count, matches '
    'or stop, two names, one lock.',
    'You now know the three rules of the cupboard — the list, the '
    'witness, the ink — and what a new person may do.',
    'You now know why one is the hardest number, and why honest '
    'books have scars.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Who reads, who counts, and why that way '\
                           'around?'
U['listening'][1]['ask'] = 'Say the three rules, in order, from '\
                           'memory.'
U['listening'][2]['ask'] = 'What was the quiet fix, and what did the '\
                           'stop find instead?'

for _i, _pt in enumerate([
    'You can run a legal duty as six spoken lines, with matches or '
    'stop and nothing in between.',
    'You can hold a wall warmly: the law named, the colleague kept, '
    'the key unmoved.',
    'You can report a discrepancy as facts and then stop talking — '
    'the hardest move in the unit.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The register is strange because its reader is the law — and '
    'every rule follows from that.',
    'One page read like the inspector: the in with its source, the '
    'scar worn openly, and the line with one name.',
    'Every heavy rule is a keeps safe for the keeper: short lists, '
    'paired names, ink, and a book that can only be one day '
    'wrong.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A discrepancy note is five lines of ink: numbers, counting, '
    'the last entry, the times, the names.',
    'A key board works when it names a person and gives the '
    'outsider a move.',
    'A handover tells duties, steps, permissions and walls apart — '
    'and the grammar does the telling.']):
    U['writing'][_i]['point'] = _pt
