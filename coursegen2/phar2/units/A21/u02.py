# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=2,
level='A2.1',
allow=['birth', 'surname'],
title='Taking In a Prescription',
strap='CEFR A2.1  ·  Grammar: polite requests — can I have …?, could '
      'you …?, please  ·  The paper crosses the counter, and three small '
      'questions make it safe',
threads={'domain': ['the details', 'the item', 'the signature'],
         'function': ['asking politely', 'confirming who it is for',
                      'handing the right part back']},
can_do=['take in a prescription with a thank you and a look',
        'ask for the details politely: can I have your name, please?',
        'confirm the date of birth, every time, without sounding cold',
        'find the signature and the date before the person leaves',
        'hand back the part that belongs to the person'],
recycles='Unit 1’s first minute. The greeting opened the visit; now the '
         'paper crosses the counter.',
prepares='Unit 3, where you read what is written on the prescription — '
         'and notice what is missing.',

warm=['A prescription is a small paper with big power. What can go '
      'wrong between two hands and a counter?',
      'Somebody asks for your name, address and date of birth. How does '
      'it feel — and what makes it feel fine?',
      'Two patients in one town can share a name. What protects them '
      'from each other’s medicines?'],
warm_fig=F.mini_table('TAKING IT IN, STEP BY STEP',
    ['Step', 'What you do'],
    [['the thank you', 'take the paper with a word, not in silence'],
     ['the details', 'can I have your name, please?'],
     ['the date of birth', 'could you give me your date of birth?'],
     ['the quick look', 'items, signature, date — before they leave'],
     ['the hand-back', 'this part is yours — see you at four']],
    highlight=[2]),
warm_fig_cap='Five steps. The date of birth is the one that tells two '
             'people with one name apart.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE TAKE-IN',
    [('the details','form'),('the item','pill'),
     ('the signature','pen'),('to confirm','tick'),
     ('to hand back','send')], cols=5,
    note='Five words. You will take in a whole prescription with them '
         'by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of taking in a prescription: '
             'the thank you, the details, the date of birth, the quick '
             'look, and the hand-back.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 2',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the details', pos='noun', thread='domain',
      definition='the name, the address and the date of birth, together',
      example='The details tell us who the medicine is for.',
      collocation='confirm the details  ·  the patient’s details', recycle=[3, 4]),
 dict(term='the item', pos='noun', thread='domain',
      definition='one medicine line on the prescription',
      example='This prescription has two items on it.',
      collocation='two items  ·  the first item', recycle=[3, 6]),
 dict(term='the signature', pos='noun', thread='domain',
      definition='the prescriber’s name, signed at the bottom',
      example='No signature, no supply — that rule never bends.',
      collocation='the signature and the date  ·  a missing signature', recycle=[3, 7]),
 dict(term='the surgery', pos='noun', thread='domain',
      definition='the doctor’s practice that wrote the prescription',
      example='The surgery’s name is printed at the top.',
      collocation='phone the surgery  ·  from Riverside Surgery', recycle=[7, 10]),
 dict(term='to take in', pos='verb', thread='function',
      definition='to receive the prescription over the counter',
      example='Take it in with a thank you, not in silence.',
      collocation='take in a prescription  ·  taken in at nine', recycle=[3, 5]),
 dict(term='to confirm', pos='verb', thread='function',
      definition='to hear the detail from the person and match it to '
                 'the paper',
      example='Confirm the date of birth, every time.',
      collocation='confirm the details  ·  confirmed and matched', recycle=[4, 8]),
 dict(term='to ask for', pos='verb', thread='function',
      definition='to request politely',
      example='Ask for the name first, then the date of birth.',
      collocation='ask for the name  ·  ask for a moment', recycle=[4, 7]),
 dict(term='to hand back', pos='verb', thread='function',
      definition='to return the person’s part of the paper',
      example='Hand back their part before they walk away.',
      collocation='hand back the slip  ·  handed back with a time', recycle=[5, 6]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the date of birth', definition='the day, month and year a '
      'person was born',
      example='The date of birth tells two people with one name '
              'apart.'),
 dict(term='the address', definition='where the person lives, as the '
      'paper shows it',
      example='The address on the paper and the address in the mouth '
              'must match.'),
 dict(term='the prescriber', definition='the person with the right to '
      'write a prescription',
      example='The prescriber signs at the bottom; the signature makes '
              'the paper real.'),
 dict(term='the slip', definition='the small part of the paper that '
      'goes back to the person',
      example='The slip carries the collection time.'),
 dict(term='the top of the form', definition='where the person’s '
      'details are printed',
      example='The top belongs to the patient; the bottom belongs to '
              'the prescriber.'),
 dict(term='the quick look', definition='the thirty-second read before '
      'the person leaves',
      example='The quick look catches the missing signature while the '
              'person is still here.'),
 dict(term='printed', definition='written by a machine, easy to read',
      example='The details are printed; the signature is not.'),
 dict(term='to match', definition='to be the same on the paper and in '
      'the person’s answer',
      example='The spoken date of birth must match the printed one.'),
 dict(term='polite', definition='said with please, and with a warm '
      'voice',
      example='A polite question gets a full answer.'),
 dict(term='the queue behind', definition='the people waiting while you '
      'take this one in',
      example='The queue behind is never a reason to drop a question.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They take a prescription over the '
               'counter and make it safe before the person leaves.',
phrases=[
 ('Taking the paper',
  ['Thank you — I will take that in for you.',
   'One moment, please. Let me have a quick look.']),
 ('Asking for the details',
  ['Can I have your name, please?',
   'Could you give me your date of birth?']),
 ('Confirming',
  ['Thank you. That matches what is on the paper.',
   'And is this still your address — number twelve, Mill Road?']),
 ('Finishing the take-in',
  ['Two items today. Ready at four o’clock.',
   'This part is yours — please keep it for collection.']),
],
phrase_note='Can I and could you carry every question, and please makes each one warm. Confirm means hear it, then match it — '
            'never just read it out and nod.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the step-by-step table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the details', 'the name, the address and the date of '
          'birth'),
         ('the item', 'one medicine line on the prescription'),
         ('the signature', 'the prescriber’s name, signed at the '
          'bottom'),
         ('to take in', 'to receive the prescription over the '
          'counter'),
         ('to confirm', 'to hear the detail and match it to the '
          'paper'),
         ('to hand back', 'to return the person’s part of the '
          'paper')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The details tell us who the medicine is for.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ tell us who the medicine is for.', 'details'),
             ('This prescription has two ____________s on it.', 'item'),
             ('No ____________, no supply.', 'signature'),
             ('The ____________’s name is printed at the top.', 'surgery'),
             ('____________ it ____________ with a thank you.', 'Take … in'),
             ('____________ the date of birth, every time.', 'Confirm'),
             ('____________ the name first, then the date of '
              'birth.', 'Ask for'),
             ('____________ their part before they walk away.', 'Hand back')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the details / the item / the signature / to confirm  —  '
              'to confirm is a verb, the others are on the paper',
      bank=['a part of the paper', 'something you do', 'a person or '
            'place', 'a detail of a person'],
      bank_head='The four groups these words fall into',
      pics=['form', 'tick', 'person', 'calendar'],
      pairs=[('the details / the item / the signature / to confirm', 'to confirm'),
             ('to take in / to ask for / to hand back / the slip', 'the slip'),
             ('the name / the address / the date of birth / the '
              'surgery', 'the surgery'),
             ('the prescriber / the surgery / the patient / the '
              'quick look', 'the quick look'),
             ('printed / polite / to match / the item', 'the item')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='confirm the details',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('confirm the ____________', 'details'),
             ('the first ____________', 'item'),
             ('a missing ____________', 'signature'),
             ('phone the ____________', 'surgery'),
             ('take in a ____________', 'prescription'),
             ('hand back the ____________', 'slip')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Ask for the name.  (Can I have your name, please?)',
      how='Use the sentences from the preview page. Then ask your '
          'partner for their details, politely.',
      pairs=[('Take the paper.',
              'Thank you — I will take that in for you.'),
             ('Ask for the name.',
              'Can I have your name, please?'),
             ('Ask for the date of birth.',
              'Could you give me your date of birth?'),
             ('Confirm it.',
              'Thank you. That matches what is on the paper.'),
             ('Say how many items.',
              'Two items today. Ready at four o’clock.'),
             ('Hand their part back.',
              'This part is yours — please keep it for '
              'collection.')]),
],

g_point='polite requests: can I have …?, could you …?, please',
g_source='the asking sentences on the preview page',
g_rule=['Can I have asks for a thing: can I have your name, please?',
        'Could you asks somebody to do something: could you give me your date of birth?',
        'Could sounds one step softer than can — good for the second '
        'question.',
        'Please can sit at the end or after the verb: your name, '
        'please.',
        'The answer comes back politely too: here you are; of '
        'course.'],
g_mnemonic_title='FOUR SHAPES OF A POLITE COUNTER',
g_mnemonic=[('can I have …?', 'asking for a thing',
             'Can I have your name, please?', 'form'),
            ('could you …?', 'asking somebody to do something',
             'Could you give me your date of birth?', 'speech'),
            ('please', 'the warm word, anywhere',
             'One moment, please.', 'tick'),
            ('here you are', 'the polite answer',
             'Here you are. — Thank you.', 'send')],
g_mnemonic_cap='A thing, an action, the softener, and the answer: four '
               'shapes carry every exchange at the counter.',
g_mnemonic_note='If you only learn one thing, learn could you for the '
                'personal questions — it softens exactly where people '
                'feel checked.',
g_fig=('TWO WAYS TO ASK', 'COLD QUESTIONS',
       ['Name?', 'Date of birth?', 'Address?',
        'Wait there.'],
       'POLITE REQUESTS',
       ['Can I have your name, please?',
        'Could you give me your date of birth?',
        'And is this still your address?',
        'One moment, please — nearly done.'],
       'feels like a test',
       'feels like care'),
g_fig_cap='The same three questions, asked two ways. Only one way gets '
          'a warm, full answer.',
g_tasks=[
 dict(kind='gap', rubric='Write can I have, could you, or please.',
      example='____________ your name, please?  →  Can I have',
      pairs=[('____________ your name, please?', 'Can I have'),
             ('____________ give me your date of birth?', 'Could you'),
             ('One moment, ____________.', 'please'),
             ('____________ the prescription, please?', 'Can I have'),
             ('____________ spell the surname for me?', 'Could you'),
             ('Your address, ____________?', 'please')]),
 dict(kind='short', rubric='Make the cold question polite.',
      example='Name?  →  Can I have your name, please?',
      pairs=[('Name?',
              'Can I have your name, please?'),
             ('Date of birth?',
              'Could you give me your date of birth?'),
             ('Address?',
              'And is this still your address?'),
             ('Wait.',
              'One moment, please.'),
             ('Paper.',
              'Can I have the prescription, please?'),
             ('Again.',
              'Could you say that again for me, please?')]),
 dict(kind='short', rubric='Answer from the step-by-step table at the '
                           'start of this unit.',
      example='What comes with the paper?  (a thank you, not '
              'silence)',
      pairs=[('What comes with the paper?', 'a thank you, not '
              'silence'),
             ('What do you ask for first?', 'the name'),
             ('What do you confirm every time?', 'the date of '
              'birth'),
             ('What is in the quick look?', 'items, signature, '
              'date'),
             ('What goes back to the person?', 'their part — the '
              'slip'),
             ('Which step tells two same-name people apart?', 'the '
              'date of birth')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='Can I has your name, please?  →  have',
      pairs=[('Can I has your name, please?', 'have'),
             ('Could you to give me your date of birth?', 'give'),
             ('That matches what is in the paper.', 'on'),
             ('This prescription have two items.', 'has'),
             ('Hand back their part after they walk away.', 'before'),
             ('No signature, not supply.', 'no')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the task '
             'after. The transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='A prescription, taken in whole', genre='counter '
            'exchange',
      what='Grace taking in Mrs Abadi’s prescription: the details, '
           'the quick look, the hand-back',
      speakers=['Grace Mensah', 'Mrs Abadi'],
      conv_lines=[('L', 'Thank you — I will take that in for '
                        'you.'),
                  ('R', 'There are two medicines on it this '
                        'time.'),
                  ('L', 'Two items — I see them. Can I have your '
                        'name, please?'),
                  ('R', 'Abadi. Mariam Abadi.'),
                  ('L', 'And could you give me your date of '
                        'birth?'),
                  ('R', 'The third of May, nineteen fifty-one.')],
      conv_note='Six turns: the thank you, the items, and the two '
                'polite questions.',
      conv_cap='A whole take-in, carried by can I and could you.',
      fig=F.step_sequence('THE TAKE-IN, MOVE BY MOVE',
            ['The thank you: the paper is received with a word.',
             'The name: can I have your name, please?',
             'The date of birth: could you give me …?',
             'The quick look: items, signature, date.',
             'The hand-back: this part is yours.'],
            note='Five moves. Listen for which detail Grace checks '
                 'against the paper.'),
      fig_cap='The shape of the take-in, before you hear it.',
      script=[('Grace', 'Good morning, Mrs Abadi. How can I '
               'help?'),
              ('Mrs Abadi', 'Good morning, Grace. A prescription '
               'from Dr Lindgren.'),
              ('Grace', 'Thank you — I will take that in for '
               'you.'),
              ('Mrs Abadi', 'There are two medicines on it this '
               'time.'),
              ('Grace', 'I see them. Two items today.'),
              ('Mrs Abadi', 'The second one is new for me.'),
              ('Grace', 'Then the pharmacist will say a word at four.'),
              ('Grace', 'Can I have your full name, please?'),
              ('Mrs Abadi', 'Mariam Abadi. You know me, dear.'),
              ('Grace', 'I do — and I still ask, every time.'),
              ('Mrs Abadi', 'Quite right too.'),
              ('Grace', 'Could you give me your date of birth?'),
              ('Mrs Abadi', 'The third of May, nineteen '
               'fifty-one.'),
              ('Grace', 'Thank you. That matches the paper.'),
              ('Grace', 'And is this still your address — twelve, '
               'Mill Road?'),
              ('Mrs Abadi', 'Still there. Forty years now.'),
              ('Grace', 'One moment, please. A quick look.'),
              ('Grace', 'Items, signature, date. All here.'),
              ('Mrs Abadi', 'You ask everyone all these questions?'),
              ('Grace', 'Everyone, every time. It keeps your medicines safe.'),
              ('Mrs Abadi', 'Even people you have known for years?'),
              ('Grace', 'Even them. The asking is how we care.'),
              ('Mrs Abadi', 'Is that what you look for?'),
              ('Grace', 'Every time, before you leave.'),
              ('Grace', 'This part is yours — keep it for '
               'four o’clock.'),
              ('Mrs Abadi', 'Four o’clock. Thank you, Grace.'),
              ('Grace', 'See you at four, Mrs Abadi.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what is confirmed every '
                 'time.',
          how='Think of the warm-up. Decide, then listen.',
          example='The detail confirmed every time is   a) the shoe '
                  'size   b) the date of birth   c) the weather.   '
                  'Answer: b',
          bank=['the name', 'the date of birth', 'the address',
                'the items'],
          bank_head='The four details of the take-in',
          pics=['person', 'calendar', 'door', 'pill'],
          pairs=[('The prescription has   a) one item   b) two '
                  'items   c) three items', 'b'),
                 ('Grace asks Mrs Abadi’s name   a) never   b) '
                  'every time   c) only for strangers', 'b'),
                 ('The quick look checks items, signature and   a) '
                  'the price   b) the date   c) the colour', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Thank you — I will take that in for you.',
               pairs=[('Can I have your full ____________, '
                       'please?', 'name'),
                      ('I do — and I still ask, every '
                       '____________.', 'time'),
                      ('Could you give me your date of '
                       '____________?', 'birth'),
                      ('That ____________ the paper.', 'matches'),
                      ('Items, ____________, date. All here.', 'signature'),
                      ('This part is ____________.', 'yours')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='How does Grace take the paper?  (with a '
                       'thank you)',
               pairs=[('How does Grace take the paper?',
                       'with a thank you, not in silence'),
                      ('Why does she ask a name she knows?',
                       'she asks every time — the habit protects '
                       'everyone'),
                      ('What does she confirm against the paper?',
                       'the date of birth, and the address'),
                      ('What three things are in the quick look?',
                       'items, signature, date'),
                      ('What goes back to Mrs Abadi?',
                       'her part of the paper, for collection at '
                       'four')])),
 dict(title='What to look at first', genre='colleague coaching',
      what='Samir showing Rosa how he reads a prescription in '
           'thirty seconds at the counter',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Thirty seconds at the counter saves ten '
                        'minutes later.'),
                  ('R', 'What do you look at first?'),
                  ('L', 'The top. The person: name, address, date '
                        'of birth.'),
                  ('R', 'Then the items?'),
                  ('L', 'Then the bottom: signature and date. '
                        'Then the items.'),
                  ('R', 'Person, paper, items. In that order.')],
      conv_cap='The thirty-second read: person first, paper '
               'second, items third.',
      fig=F.mini_table('THE THIRTY-SECOND READ',
            ['Look at', 'Asking yourself'],
            [['the top: the person', 'is this the person in front '
              'of me?'],
             ['the bottom: signature, date', 'is this paper real '
              'and alive?'],
             ['the middle: the items', 'how many, and can I read '
              'them all?'],
             ['the back', 'anything written there?'],
             ['the person again', 'anything they want to ask?']],
            highlight=[0]),
      fig_cap='Five looks in thirty seconds. The person comes '
              'first, always.',
      script=[('Rosa', 'You read every prescription at the counter.'),
              ('Rosa', 'Why not later, at the bench?'),
              ('Samir', 'Because at the counter the person is '
               'still here.'),
              ('Samir', 'Thirty seconds now saves ten minutes '
               'later.'),
              ('Rosa', 'Show me your thirty seconds.'),
              ('Samir', 'First, the top. The person: name, '
               'address, date of birth.'),
              ('Rosa', 'And you confirm them out loud.'),
              ('Samir', 'Out loud, politely. Can I have, could '
               'you.'),
              ('Rosa', 'Then?'),
              ('Samir', 'The bottom. Signature and date.'),
              ('Samir', 'No signature, no supply. An old date, a '
               'question.'),
              ('Rosa', 'And only then the items?'),
              ('Samir', 'Then the items. How many, and can I read '
               'them?'),
              ('Rosa', 'What if you cannot read one?'),
              ('Samir', 'Then I ask now, while the person is '
               'here.'),
              ('Samir', 'They often know what the doctor said.'),
              ('Rosa', 'So the person is part of the reading.'),
              ('Samir', 'The best part. Paper can be wrong; people answer back.'),
              ('Rosa', 'And the back of the paper?'),
              ('Samir', 'One turn. Sometimes the surgery writes '
               'there.'),
              ('Rosa', 'Person, paper, items, back. That is '
               'four.'),
              ('Samir', 'The fifth is the person again.'),
              ('Samir', 'Anything you want to ask me? Then the time, and the slip.'),
              ('Rosa', 'I will try it on the next one.'),
              ('Samir', 'Good. I will watch, and say nothing.'),
              ('Rosa', 'Thirty seconds, five looks.'),
              ('Samir', 'And the ten minutes it saves? That is '
               'Unit 3.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what Samir reads '
                 'first.',
          how='Use the thirty-second table. Decide, then listen.',
          example='Samir reads first   a) the items   b) the person '
                  '  c) the price.   Answer: b',
          bank=['the top', 'the bottom', 'the middle', 'the back'],
          bank_head='The four parts of the paper',
          pics=['person', 'pen', 'pill', 'form'],
          pairs=[('The top of the form holds   a) the items   b) '
                  'the person’s details   c) the price', 'b'),
                 ('The bottom holds   a) the address   b) the '
                  'signature and date   c) the items', 'b'),
                 ('If an item cannot be read, Samir asks   a) '
                  'later   b) now, while the person is here   c) '
                  'never', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Thirty seconds now saves ten minutes '
                       'later.',
               pairs=[('Because at the counter the person is still '
                       '____________.', 'here'),
                      ('First, the ____________. The person.', 'top'),
                      ('No signature, no ____________.', 'supply'),
                      ('An old date, a ____________.', 'question'),
                      ('They often know what the doctor '
                       '____________.', 'said'),
                      ('The fifth is the person '
                       '____________.', 'again')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why read at the counter, not the bench?  '
                       '(the person is still here)',
               pairs=[('Why read at the counter, not the bench?',
                       'the person is still here to answer'),
                      ('What is at the top of the form?',
                       'the person: name, address, date of birth'),
                      ('What rule covers the signature?',
                       'no signature, no supply'),
                      ('What if an item is hard to read?',
                       'ask now — the person often knows'),
                      ('What is the fifth look?',
                       'the person again: anything to ask?')])),
 dict(title='Two patients, one name', genre='told experience',
      what='Petra telling the story of two patients with the same '
           'name, and the question that kept them apart',
      speakers=['Petra Horakova', 'Grace Mensah'],
      conv_lines=[('L', 'We once had two patients with the same '
                        'name.'),
                  ('R', 'Exactly the same?'),
                  ('L', 'First name and surname. Both from Mill '
                        'Road, even.'),
                  ('R', 'That is frightening.'),
                  ('L', 'It is. And one small question kept them '
                        'apart.'),
                  ('R', 'The date of birth.')],
      conv_cap='Two names the same, two medicines different, one '
               'question between them.',
      fig=F.contrast('ONE NAME, TWO COUNTERS',
            'THE COUNTER THAT SKIPS', ['The name matches — good '
                                       'enough.',
                                       'The bag is handed over.',
                                       'The wrong person walks '
                                       'out.',
                                       'Luck decides the rest.'],
            'THE COUNTER THAT CONFIRMS', ['The name matches — ask '
                                          'on.',
                                          'The date of birth does '
                                          'not match.',
                                          'The bag stays on the '
                                          'shelf.',
                                          'The right person gets '
                                          'it at four.'],
            'a name is not a person', 'a name plus a birthday '
            'is'),
      fig_cap='The same moment at two counters. One question is the '
              'whole difference.',
      script=[('Grace', 'You always say: confirm the date of birth, every time.'),
              ('Grace', 'Tell me why.'),
              ('Petra', 'Two years ago, we had two patients with '
               'the same name.'),
              ('Grace', 'The same full name?'),
              ('Petra', 'First name and surname, both. And both '
               'lived on Mill Road.'),
              ('Grace', 'Two houses on one road.'),
              ('Petra', 'Number twelve and number ninety. '
               'Different ages, different medicines.'),
              ('Grace', 'So what happened?'),
              ('Petra', 'One Saturday, the younger one came to '
               'collect.'),
              ('Petra', 'The bag for the older one was ready '
               'first.'),
              ('Grace', 'Same name on both bags.'),
              ('Petra', 'Same name on both bags.'),
              ('Petra', 'The assistant read the name and reached for the first bag.'),
              ('Grace', 'And then?'),
              ('Petra', 'And then the habit saved us.'),
              ('Petra', 'Could you give me your date of birth?'),
              ('Grace', 'And it did not match the bag.'),
              ('Petra', 'It did not match. She stopped, checked, '
               'found the second bag.'),
              ('Grace', 'Thirty seconds.'),
              ('Petra', 'Less. And it stood between two people '
               'and each other’s medicines.'),
              ('Grace', 'Did the patient mind the question?'),
              ('Petra', 'He said what people always say: you know '
               'me.'),
              ('Petra', 'And she said what we always say: I do'),
              ('Petra', 'and I still ask.'),
              ('Grace', 'Because the asking is not about '
               'knowing.'),
              ('Petra', 'It is about matching. A name is not a person.'),
              ('Petra', 'A name and a birthday that is a person.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what kept the two '
                 'patients apart.',
          how='Look at the two-counters figure. Decide, then '
              'listen.',
          example='They were kept apart by   a) luck   b) one '
                  'question   c) different names.   Answer: b',
          bank=['the name', 'the road', 'the date of birth',
                'the bag'],
          bank_head='The four pieces of the story',
          pics=['person', 'door', 'calendar', 'form'],
          pairs=[('The two patients shared   a) a birthday   b) a '
                  'full name   c) a doctor', 'b'),
                 ('They lived on   a) different roads   b) the same '
                  'road   c) the same house', 'b'),
                 ('The habit that saved the day was   a) the quick '
                  'look   b) confirming the date of birth   c) the '
                  'thank you', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Two years ago, we had two patients with '
                       'the same name.',
               pairs=[('Number twelve and number '
                       '____________.', 'ninety'),
                      ('Same name on both ____________.', 'bags'),
                      ('And then the ____________ saved us.', 'habit'),
                      ('It did not ____________.', 'match'),
                      ('He said what people always say: you '
                       '____________ me.', 'know'),
                      ('A name and a ____________ — that is a '
                       'person.', 'birthday')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What did the two patients share?  (a full '
                       'name, and a road)',
               pairs=[('What did the two patients share?',
                       'a full name, and the same road'),
                      ('What nearly happened on the Saturday?',
                       'the wrong bag, for the same name'),
                      ('What stopped it?',
                       'the date-of-birth question, asked by '
                       'habit'),
                      ('What did the patient say?',
                       '“you know me” — and she still asked'),
                      ('What is a person, at the counter?',
                       'a name and a birthday, matched')])),
],

speaking=[
 dict(title='The take-in, played whole', genre='scripted model',
      rubric='Take in a prescription: thank you, the two questions, '
             'the match, the quick look, the hand-back.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and, in your own words, take in your partner’s '
          'prescription.',
      model=[('You', 'Thank you — I will take that in for you.'),
             ('You', 'Can I have your name, please?'),
             ('Patient', 'Mariam Abadi.'),
             ('You', 'Could you give me your date of birth?'),
             ('Patient', 'The third of May, nineteen fifty-one.'),
             ('You', 'That matches. Two items — ready at four.')],
      conv=['Grace Mensah', 'Mrs Abadi'],
      conv_lines=[('L', 'Can I have your name, please?'),
                  ('R', 'Mariam Abadi.'),
                  ('L', 'And your date of birth?'),
                  ('R', 'The third of May, fifty-one.')],
      frame=[['Change this', 'To this'],
             ['Mariam Abadi', 'your partner’s name'],
             ['the third of May', 'their date of birth'],
             ['two items', 'the number on the paper'],
             ['four o’clock', 'your own time']],
      fig=F.phrase_box('THE TAKE-IN, IN FIVE LINES', [
          ('Thank', ['Thank you — I will take that in.']),
          ('Ask', ['Can I have your name, please?']),
          ('Ask again', ['Could you give me your date of '
                         'birth?']),
          ('Match', ['Thank you. That matches the paper.']),
          ('Finish', ['Two items. Ready at four. This part is '
                      'yours.'])]),
      fig_cap='A whole take-in in five spoken lines.',
      checklist=['the paper was received with a thank you',
                 'both questions used can I or could you',
                 'the match was said out loud',
                 'the slip went back with a time']),
 dict(title='The test, made into care', genre='register shift',
      rubric='A partner asks the three questions coldly, like a '
             'test. Ask the same three warmly, like care.',
      how='Your partner reads the cold column from the grammar '
          'figure. You give the polite partner, with please in a '
          'different place each time. Then swap.',
      model=[('Partner', 'Name?'),
             ('You', 'Can I have your name, please?'),
             ('Partner', 'Date of birth?'),
             ('You', 'Could you give me your date of birth?'),
             ('Partner', 'Address?'),
             ('You', 'And is this still your address — Mill '
              'Road?')],
      frame=[['Change this', 'To this'],
             ['Name?', 'can I have, with please'],
             ['Date of birth?', 'could you give me'],
             ['Address?', 'and is this still …?'],
             ['Wait there.', 'one moment, please']],
      fig=F.contrast('THE SAME QUESTIONS, TWO VOICES',
            'THE TEST', ['Name?', 'Date of birth?', 'Address?'],
            'THE CARE', ['Can I have your name, please?',
                         'Could you give me your date of birth?',
                         'And is this still your address?'],
            'the person feels checked', 'the person feels looked '
            'after'),
      fig_cap='Same information, different feeling. The grammar of '
              'politeness is the whole difference.',
      checklist=['every cold question got a polite partner',
                 'can I and could you were both used',
                 'please moved position at least once',
                 'the voice stayed warm under speed']),
 dict(title='Details from the cards', genre='role-play with a task',
      rubric='Take in a prescription from a card — and catch the '
             'detail that does not match.',
      how='Student A plays the patient from the card; Student B '
          'takes in and confirms. One detail on each card is wrong '
          'on purpose. Then swap.',
      model=[('You', 'Can I have your name, please?'),
             ('Patient', 'Daniel Price.'),
             ('You', 'Could you give me your date of birth?'),
             ('Patient', 'The ninth of June, nineteen eighty.'),
             ('You', 'One moment — the paper says the ninth of '
              'July.'),
             ('You', 'Let me check that with the pharmacist before '
              'anything else.')],
      conv=['Rosa Almeida', 'Mr Price'],
      conv_lines=[('L', 'Could you give me your date of birth?'),
                  ('R', 'The ninth of June, nineteen eighty.'),
                  ('L', 'The paper says July. One moment, '
                        'please.'),
                  ('R', 'June. The paper is wrong, then.')],
      cards=[dict(who='Patient card 1', brief='Daniel Price, 9 '
                  'June 1980, 4 Bridge Street. The paper shows 9 '
                  'July 1980 — the month does not match; the '
                  'take-in must stop and go to the pharmacist.'),
             dict(who='Patient card 2', brief='Sara Novak, 21 '
                  'January 1995, 18 Mill Road. The paper shows 81 '
                  'Mill Road — the address does not match; confirm '
                  'which is right and note it for the '
                  'pharmacist.')],
      fig=F.step_sequence('WHEN A DETAIL DOES NOT MATCH',
            ['Hear the answer in full. Do not correct it '
             'halfway.',
             'Say what the paper says, calmly.',
             'Do not guess which one is right.',
             'Take it to the pharmacist, with the person still '
             'there.',
             'Thank the person — their answer did the catching.'],
            stop_points=[2],
            note='The marked step is the rule: the counter never '
                 'guesses. It carries the question to the '
                 'pharmacist.'),
      fig_cap='Five moves when the answer and the paper disagree. '
              'Guessing is the one move that is missing — on '
              'purpose.',
      checklist=['the answer was heard in full',
                 'the difference was said calmly',
                 'nobody guessed which was right',
                 'the pharmacist was brought in while the person '
                 'was there']),
],

reading=[
 dict(title='Why we ask what we already know',
      genre='textbook extract',
      fig=F.mini_table('THE THREE KEYS',
            ['Key', 'What it protects against'],
            [['the name', 'the wrong family’s paper'],
             ['the address', 'two families with one name'],
             ['the date of birth', 'two people with one name and '
              'one street'],
             ['all three together', 'almost everything'],
             ['the habit of asking', 'the day when they are '
              'needed']],
            highlight=[2]),
      fig_cap='Three small keys. Each one closes a door that the '
              'others leave open.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which key tells two same-name neighbours '
                      'apart?',
                      'What does the habit itself protect '
                      'against?']),
      text=[
       'Every person who works a pharmacy counter asks the same three questions. Your name, please. Your date of birth. And is this still your address? To a new assistant they can feel silly, because the answer is printed on the paper. We ask anyway.',
       'The first reason is simple: a paper is not a person. The '
       'prescription says Mariam Abadi, but the counter cannot '
       'see who is standing in front of it. The person may be Mariam. They may be her neighbour, collecting because she asked. The questions connect the paper to the person, and nothing else does.',
       'The second reason is that names repeat. Every town has '
       'two Daniel Prices, and some streets do too. The name '
       'alone is a weak key. The name and the address is '
       'stronger. The name and the date of birth is stronger '
       'still, because two people with one name and one street '
       'almost never share a birthday. That is why the '
       'date of birth is the question we never leave out: it is the '
       'key that works when the other keys fail.',
       'The third reason is the habit itself. The dangerous day does not say so in the morning. It looks exactly like every other day. If we ask only when it feels needed, we will not ask on the day it is needed, because that day feels normal. A habit does not ask how the day feels. It just asks the question.',
       'And the regular who smiles and says, you know me? The answer is: I do — and I still ask, every time. Said warmly, it is not rude. It tells the person that this counter runs on care, not on memory. Most regulars, told this once, start answering with pride.',
       'So ask with can I and could you, add please, and ask every time. The doors the questions close stay closed only as long as the questions keep being asked.'],
      source=('Patient identity confirmation using multiple '
              'identifiers is standard practice at the point of '
              'supply.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Why can the questions feel silly?  (the '
                       'answer is printed on the paper)',
               pairs=[('Why can the questions feel silly?',
                       'the answer is already printed on the '
                       'paper'),
                      ('What is the first reason to ask?',
                       'a paper is not a person — the questions '
                       'connect them'),
                      ('Why is the name alone a weak key?',
                       'names repeat — every town has two Daniel '
                       'Prices'),
                      ('Which key works when the others fail?',
                       'the date of birth'),
                      ('Why must the habit run every day?',
                       'the day it matters looks like every other '
                       'day'),
                      ('What is the answer to “you know me”?',
                       'I do — and I still ask, every time')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why ask everyone, not just strangers?  (the '
                       'dangerous day feels normal)',
               pairs=[('Why do the questions connect paper and '
                       'person?', 'nothing else does'),
                      ('Why is the birthday the strongest key?',
                       'same name, same street, same birthday '
                       'almost never happens'),
                      ('Why does a habit beat a judgement?',
                       'a habit does not ask how the day feels'),
                      ('Why do regulars answer with pride?',
                       'the asking shows care, not forgetting')])),
 dict(title='One take-in, two counters', genre='annotated scene',
      fig=F.contrast('THE SAME PAPER, TWO COUNTERS',
            'COUNTER ONE', ['The paper is taken in silence.',
                            'No questions — the queue is long.',
                            'The quick look happens later, at the '
                            'bench.',
                            'The person is gone when the problem '
                            'shows.'],
            'COUNTER TWO', ['Thank you — I will take that in.',
                            'Two questions, fifteen seconds.',
                            'Items, signature, date — looked at '
                            'now.',
                            'The problem is caught with the '
                            'person still there.'],
            'fast now, slow later', 'slow now, fast forever'),
      fig_cap='The same prescription at two counters. The '
              'difference shows an hour later.',
      pre=dict(rubric='Look at the two counters. Find three '
                      'things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['which counter asks questions',
                      'when each counter finds its problems',
                      'which counter is truly faster']),
      text=[
       'Here is one prescription, taken in at two counters. The '
       'paper is the same. The queue is the same length. Even the assistants are kind. The difference is '
       'fifteen seconds of questions and one quick look — and an '
       'hour later, the difference is very big.',
       'Counter one is fast. The paper crosses in silence, with a nod. No name is asked — the queue is long, and the person looks like their paper. The quick look is left for the bench. The person walks out thirty seconds after walking in.',
       'An hour later, at the bench, counter one starts losing. The second item cannot be read, and the person who could have said what the doctor told them is gone. The signature, on a second look, is missing. The surgery must be phoned, and the bag that was promised for four will not be ready.',
       'Counter two spends its fifteen seconds. Can I have your name, please? The eyes go once down the paper: items, signature, date. It is the same quick look — moved to the one moment when every problem it finds is still cheap. An item that cannot be read? The person often knows. A missing signature? The surgery can be phoned while they wait.',
       'It is worth saying plainly: a problem found at the counter costs a minute; the same problem found at the bench costs an afternoon. The fifteen seconds are not a cost. They are the cheapest thing the building does, and the queue — which hates them — is exactly who they protect.',
       'So when the line is long and the voice inside says leave out the questions, remember counter one at four o’clock. A bag that is not ready, and a person coming back for a promise nobody can keep. The queue wanted its medicines at four. The fifteen seconds is how it gets them.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the same at both counters?  (the '
                       'paper, the queue, the kindness)',
               pairs=[('What is the same at both counters?',
                       'the paper, the queue, even the kindness'),
                      ('Why does counter one skip the questions?',
                       'the queue is long and the person looks '
                       'right'),
                      ('What goes wrong at the bench?',
                       'an unreadable item and a missing '
                       'signature, with the person gone'),
                      ('When is a problem cheap to fix?',
                       'at the counter, with the person still '
                       'there'),
                      ('What is the economics of the take-in?',
                       'a minute at the counter against an '
                       'afternoon at the bench'),
                      ('Who do the fifteen seconds protect?',
                       'the queue itself')])},
      post=dict(kind='short', rubric='What is missing? Say what '
                                     'counter two does instead.',
               example='“The paper crosses in silence.”  (Thank '
                       'you — I will take that in.)',
               pairs=[('“The paper crosses in silence.”',
                       'thank you — I will take that in for you'),
                      ('“No questions — the queue is long.”',
                       'the two questions, fifteen seconds, every '
                       'time'),
                      ('“The quick look happens later.”',
                       'items, signature, date — looked at now'),
                      ('“The person is gone when the problem '
                       'shows.”',
                       'the problem is caught while they are still '
                       'here')])),
 dict(title='Asking is not doubting', genre='explainer',
      fig=F.step_sequence('HOW A QUESTION FEELS, AND HOW TO SAY '
                          'IT',
            ['Cold: Name? — feels like a test at an airport.',
             'Polite: can I have your name, please? — feels like '
             'a form.',
             'Warm: with a smile and their answer thanked — feels '
             'like care.',
             'Explained once: we ask everyone, every time — feels '
             'like safety.',
             'By the third visit: the person answers before you '
             'ask.'],
            note='The same question, five temperatures. The words '
                 'and the warmth do the work together.'),
      fig_cap='A question is not one thing. The grammar and the '
              'voice decide what it feels like.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with how questions are asked in shops '
                   'in your own country.',
               items=['When has a question made you feel checked, '
                      'not cared for?',
                      'What changed — the words, or the voice?'],),
      text=[
       'There is a problem at the heart of this unit, The questions we ask at the counter are the questions of officials. Name. Date of birth. Address. People hear them at airports and in banks. Asked badly, our three questions carry all of that weight.',
       'The first tool against this is grammar. Name? is an order wearing a question mark. Can I have your name, please? asks permission. Could you give me your date of birth? asks even more softly — one step further back than can. These are not little extras. In English, politeness lives in exactly these small shapes.',
       'The second tool is the voice. The same polite sentence can be said to a screen or to a person. Look up. Say the name back warmly. Thank the answer — thank you, that matches — so the person knows their words did something. A question asked while typing feels like a machine asking.',
       'The third tool is the explanation, used once. The first time a regular is cross — you know me, dear — the counter has one sentence ready. I do, and I ask everyone, every time. It is how we keep your medicines safe. The question stops being doubt about them and becomes the house rule that protects them.',
       'And there is a quiet fourth tool: letting the person see what the question catches. When the date of birth does not match the paper, say so in plain words. The paper says July; thank you for catching that with me. The person who watches their own answer stop a mistake becomes the counter’s friend for life.',
       'None of this slows the counter down. A warm voice is not extra time; it is the same fifteen seconds, spent on the person. The voice, the explanation and the shared catch make it what it was always for: not checking people, but keeping them.'],
      source=('How identity questions are framed strongly affects '
              'patient experience; politeness forms and brief '
              'explanations reduce perceived distrust.',
              'Common service practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Whose questions do ours sound like?  '
                       '(officials’ — borders, banks, forms)',
               pairs=[('Whose questions do ours sound like?',
                       'officials’ questions — borders, banks, '
                       'forms'),
                      ('What is the first tool?',
                       'the grammar: can I, could you, please'),
                      ('What is the second tool?',
                       'the voice: look up, thank the answer'),
                      ('What is the once-only explanation?',
                       'we ask everyone, every time — it keeps '
                       'your medicines safe'),
                      ('What is the quiet fourth tool?',
                       'letting the person see what their answer '
                       'caught'),
                      ('Does warmth cost time?',
                       'no — the same seconds, spent looking at '
                       'the person')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the asking-is-not-doubting idea in your '
              'own words.',
          example='Politeness words are decoration.  —  false: '
                  'they are where English keeps its politeness',
          bank=['the grammar', 'the voice', 'the explanation',
                'the shared catch'],
          bank_head='The four tools of the reading',
          pics=['speech', 'person', 'tick', 'calendar'],
          pairs=[('Name? is an order wearing a question mark.',
                  'true'),
                 ('A polite sentence said while typing still feels '
                  'warm.',
                  'false — it feels like a machine asking'),
                 ('The explanation must be repeated every visit.',
                  'false — said once warmly, it lasts'),
                 ('Letting people see the catch builds trust.',
                  'true'),
                 ('Warmth adds time to the counter.',
                  'false — same seconds, spent on the person')])),
],

writing=[
 dict(title='The take-in card', genre='script card',
      rubric='Write the five lines of the take-in on a card for a '
             'new starter.',
      how='In your own words, one line per move: thank, ask, ask '
          'again, match, finish.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE LINES',
            [('Thank', 'thank you — I will take that in'),
             ('Ask', 'can I have your name, please?'),
             ('Ask again', 'could you give me your date of '
              'birth?'),
             ('Match', 'said out loud: that matches the paper'),
             ('Finish', 'items, time, and the slip handed back')],
            callouts=[(2, 'could — one step softer, for the '
                       'personal one'),
                      (3, 'the match is spoken, not silent')]),
      fig_cap='Five lines on one card. The spoken match is the one '
              'new starters forget.',
      model=['Thank you — I will take that in for you.',
             'Can I have your name, please?',
             'Could you give me your date of birth?',
             'Thank you — that matches the paper.',
             '______ items today. Ready at ______. This part is '
             'yours.'],
      scaffold=['The thank you', 'The name question', 'The '
                'date-of-birth question', 'The spoken match', 'The '
                'finish: items, time, slip'],
      checklist=['can I and could you both appeared',
                 'the match was a spoken line',
                 'the finish carried a number and a time',
                 'the slip went back in the last line']),
 dict(title='The note when a detail does not match', genre='note',
      rubric='Write the three-line note that goes to the pharmacist '
             'when an answer and the paper disagree.',
      how='What the paper says, what the person says, and what you '
          'did — no guessing about which is right.',
      fig=F.contrast('TWO NOTES TO THE PHARMACIST',
            'THE GUESSING NOTE', ['DOB wrong on paper, fixed it '
                                  'to June.',
                                  'Patient seemed sure.',
                                  'All sorted.'],
            'THE WORKING NOTE', ['Paper says 9 July; patient says '
                                 '9 June.',
                                 'Nothing changed, nothing '
                                 'supplied.',
                                 'Patient waiting at the counter '
                                 '— please tell us what to do.'],
            'the counter decided alone', 'the counter carried it '
            'to the right desk'),
      fig_cap='The working note changes nothing and decides '
              'nothing. That is exactly its job.',
      model=['Paper says: 9 July 1980. Patient says: 9 June '
             '1980.',
             'Nothing changed on the paper; nothing supplied.',
             'Patient is waiting at the counter — please tell us what to do.'],
      scaffold=['The two versions, side by side', 'What was not '
                'done', 'Where the person is now'],
      checklist=['both versions were written, unchanged',
                 'the note changed and supplied nothing',
                 'the note said where the person is',
                 'the decision was left to the pharmacist']),
 dict(title='The three questions, in your pocket', genre='pocket '
            'lines',
      rubric='Write the three questions as you will actually say '
             'them, plus the one answer for “you know me”.',
      how='Your own words, warm and short — the lines you will say '
          'a hundred times a week.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['the name', 'can I have your name, please?'],
             ['the date of birth', 'could you give me your date '
              'of birth?'],
             ['the address', 'and is this still your address?'],
             ['“you know me”', 'I do — and I ask everyone, every '
              'time']],
            highlight=[3]),
      fig_cap='Three questions and one answer. The answer is the '
              'line that keeps the questions warm for years.',
      model=['Can I have your name, please?',
             'Could you give me your date of birth?',
             'And is this still your address — still Mill Road?',
             '“You know me!” — I do — and I ask everyone, every '
             'time. It keeps your medicines safe.'],
      scaffold=['The three questions, in your best words', 'The you-know-me '
                'answer, warm'],
      checklist=['each question used can I or could you',
                 'the address question confirmed, not asked cold',
                 'the you-know-me answer explained the habit',
                 'every line sounded like you']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The take-in, rebuilt',
   kind='order', rubric='Put the five moves of the take-in in '
                        'order.',
   how='Then say which move is left out when the queue is long, '
       'and what it costs.',
   example='Thank you — I will take that in.  —  1',
   bank=['the thank you', 'the name', 'the date of birth',
         'the quick look', 'the hand-back'],
   bank_head='The five moves these lines belong to',
   pics=['speech', 'person', 'calendar', 'form'],
   pairs=[('Thank you — I will take that in.', '1'),
          ('Can I have your name, please?', '2'),
          ('Could you give me your date of birth?', '3'),
          ('Items, signature, date — a quick look.', '4'),
          ('This part is yours. Ready at four.', '5')],
   fig=F.step_sequence('THE TAKE-IN, IN ORDER',
     ['Thank.', 'Name.', 'Birth date.', 'Quick look.',
      'Hand back.'],
     stop_points=[3],
     note='The marked move is the quick look — the one that gets '
          'left for the bench, where it costs an afternoon.'),
   fig_cap='Five moves, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='The two houses were number twelve and number   a) '
           'twenty   b) ninety   c) nineteen.   Answer: b',
   bank=['the Saturday', 'the two bags', 'the assistant', 'the '
         'word person'],
   bank_head='The four small things to listen for this time',
   pics=['calendar', 'form', 'person', 'speech'],
   pairs=[('The story happened   a) last week   b) two years ago   '
           'c) ten years ago', 'b'),
          ('The bag that was ready first belonged to   a) the '
           'younger patient   b) the older patient   c) neither', 'b'),
          ('The patient said   a) thank you   b) you know me   c) '
           'hurry up', 'b'),
          ('Petra ends: a name and a birthday — that is a   a) '
           'start   b) person   c) rule', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'which bag was ready first'],
      ['the rule', 'what the patient said'],
      ['the moral', 'the last word of the story']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The regular who bristles',
   rubric='A regular is cross about the questions: “Twenty years '
          'I have come here!” Keep the habit and keep the '
          'friendship.',
   how='Student B plays the regular, really cross. Use the '
       'explanation once, warmly. Three minutes, then swap.',
   model=[('Regular', 'Twenty years I have come here, and you ask '
           'my name?'),
          ('You', 'Twenty years — and I hope twenty more.'),
          ('You', 'I ask everyone, every time. It is how we keep '
           'your medicines safe.'),
          ('Regular', 'Hm. Even old friends?'),
          ('You', 'Especially old friends. Could you give me your '
           'date of birth?'),
          ('Regular', 'Third of May, fifty-one. As you well '
           'know.')],
   checklist=['the irritation was met with warmth, not apology '
              'only',
              'the explanation was given once, not repeated',
              'the question was still asked, and answered',
              'the friendship survived the habit'],
   fig=F.conversation('THE HABIT AND THE FRIEND',
     dict(name='You', role='keeping the habit warm', skin='2',
          hair='black', style='short', tunic='teal'),
     dict(name='The regular', role='twenty years of visits', skin='4',
          hair='grey', style='short', tunic='plum'),
     [('R', 'Twenty years, and you ask my name?'),
      ('L', 'Twenty years — and I hope twenty more.'),
      ('L', 'I ask everyone, every time. It keeps your medicines '
       'safe.'),
      ('R', 'Even old friends?'),
      ('L', 'Especially old friends. Your date of birth, when '
       'you are ready.')],
     note='The habit is explained once, warmly — and then it is '
          'simply kept.'),
   fig_cap='The hardest asking: to somebody who has answered a '
           'thousand times.'),
 dict(skill='writing', title='The spelling line',
   rubric='Write the two lines for a name you cannot spell: the '
          'request, and the read-back.',
   how='The person says a name you do not know. Ask for it letter by '
       'letter, then read it back whole.',
   model=['Could you spell the surname for me, please?',
          '“N-G-U-Y-E-N.” — Thank you: N, G, U, Y, E, N — '
          'Nguyen. Is that right?'],
   scaffold=['The spelling request, with could you', 'The '
             'read-back, letter by letter, then whole'],
   checklist=['the request used could you and please',
              'every letter was read back',
              'the whole name was said at the end',
              'the person confirmed it'],
   fig=F.mini_table('THE SPELLING EXCHANGE',
     ['You say', 'Why'],
     [['could you spell that for me?', 'asks the action politely'],
      ['letter by letter back', 'the person hears their name '
       'handled with care'],
      ['the whole name, then “is that right?”', 'the person owns '
       'the final check']],
     highlight=[2]),
   fig_cap='Spelling is the politest question of all: it says the '
           'name matters enough to get right.'),
 dict(skill='reading', title='Counter or bench?',
   kind='sort', rubric='Write C for a problem best caught at the '
                       'counter and B for one that can wait for '
                       'the bench.',
   columns=('C', 'B'),
   how='The test: does fixing it need the person? Then say what '
       'the counter does with one C item.',
   example='The second item cannot be read.  —  C',
   bank=['needs the person', 'does not need the person', 'cheap '
         'now', 'fine later'],
   bank_head='What a problem can need',
   pics=['person', 'shelfunit', 'tick', 'clock'],
   pairs=[('The second item cannot be read.', 'C'),
          ('The bag needs a second label printed.', 'B'),
          ('The date of birth does not match the paper.', 'C'),
          ('The shelf needs restocking after this.', 'B'),
          ('The signature is missing from the bottom.', 'C'),
          ('The basket needs carrying to the bench.', 'B')],
   fig=F.contrast('THE TWO KINDS OF PROBLEM',
     'COUNTER PROBLEMS', ['an unreadable item',
                          'a detail that does not match',
                          'a missing signature'],
     'BENCH PROBLEMS', ['a label to reprint',
                        'a shelf to restock',
                        'a basket to carry'],
     'need the person — catch them now', 'need only the team — '
     'any time'),
   fig_cap='Counter problems need the person. Bench problems only '
           'need us. Sort them fast, every time.'),
],

fluency=dict(
  title='The take-in, three times',
  rubric='Take in a prescription out loud, with three different '
         'partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. The same take-in every time. Nothing '
      'new goes in.',
  content=['Thank you — I will take that in for you.',
           'Can I have your name, please?',
           'Could you give me your date of birth?',
           'Thank you — that matches the paper.',
           'Two items today. Ready at four o’clock.',
           'This part is yours — see you at four.'],
  words=['the details', 'the item', 'the signature', 'the surgery',
         'to take in', 'to confirm', 'to ask for', 'to hand back'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can take in a prescription completely: a thank you, two polite questions, a spoken match, a quick look. The slip goes back with a time.',
  ask='Which line fell out first when you spoke faster — and '
      'which one, if lost, lets two people with one name swap '
      'medicines?',
  icons=['form', 'calendar', 'pen', 'tick']),

cases_intro='Three short cases from real counters. Each one can be '
            'answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words you '
            'need are under each case.',
cases=[
 dict(tier='B', title='The queue and the questions',
  situation=['Saturday morning, eight people in the queue, and '
             'every take-in costs fifteen seconds of questions. A '
             'new assistant wants to leave out the questions for '
             'regulars, just while it is busy.',
             'Grace remembers the two patients with one name — '
             'and that the dangerous day looked exactly like this '
             'one.'],
  who=['Grace Mensah'],
  facts=['The questions cost fifteen seconds per person.',
         'The idea: leave them out for regulars when busy.',
         'The two-bags story happened on a busy Saturday.',
         'The dangerous day looks like every other day.'],
  question='What does Grace say to the new assistant, there and '
           'then?',
  questions=['Why is “just while it is busy” exactly backwards?',
             'What do the fifteen seconds actually buy the '
             'queue?',
             'How is this said kindly, mid-rush, in two '
             'sentences?'],
  words=['to confirm', 'the details', 'the queue behind',
         'to take in', 'the date of birth'],
  language=[('Holding the habit', ['Busy is when names mix — the '
                                   'questions matter most now.',
                                   'The habit does not ask how '
                                   'the day feels.']),
            ('Saying it kindly', ['Good thought — and the answer '
                                  'is no, and here is why.',
                                  'Fifteen seconds now is the '
                                  'queue’s medicine at four.'])],
  how='In threes. Five minutes. One person is the queue’s '
      'pressure; the two sentences must survive it.',
  point='You can keep the name-and-birthday habit under pressure by knowing what it is for. The dangerous day looks ordinary, and busy is when the questions earn their keep.',
  ask='Say the two kind sentences that keep the questions going '
      'on a busy Saturday.',
  note='The new assistant is trying to help the queue. The case sees that, and still holds the line.',
  icons=['person', 'calendar', 'tick', 'clock'],
  guidance=('Common practice', 'Identity checks are applied '
            'consistently, including during peak periods',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The one who collects for somebody else',
  situation=['A man hands in a prescription for his old mother and answers the name question with her name. '
             'He does not know her date of birth offhand — “she '
             'was born in the war, that is all I know.”',
             'Rosa must keep the habit working when the patient '
             'is not the person at the counter.'],
  who=['Rosa Almeida'],
  facts=['Collecting for a family member is normal and allowed.',
         'The habit still holds — for the patient, not the person collecting.',
         'He cannot confirm the date of birth.',
         'The address and the paper can still do real work.'],
  question='How does Rosa confirm who it is for when the patient is at '
           'home?',
  questions=['What can he confirm, if not the birthday?',
             'What does the counter do with half-confirmed '
             'details?',
             'When must the pharmacist decide instead of the '
             'counter?'],
  words=['the details', 'to confirm', 'the address', 'to ask '
         'for', 'the item'],
  language=[('Working with what he knows', ['Could you give me '
                                            'her address, '
                                            'then?',
                                            'And your own name, '
                                            'for the record — '
                                            'you are her '
                                            'son?']),
            ('Passing the doubt on', ['Half-confirmed goes to the '
                                   'pharmacist, kindly.',
                                   'One moment, please — let me '
                                   'bring the pharmacist in.'])],
  how='In threes. Five minutes. Play it twice: once where the address answers it, once where it does not.',
  point='You can run the name-and-birthday habit through a helper. Confirm what they can confirm, and record who they are. Carry what is left to the pharmacist instead of guessing.',
  ask='Say the question you ask when the birthday fails, and the '
      'line that brings the pharmacist in.',
  note='Nothing here is strange or wrong; sons collect for mothers '
       'every day. The habit bends its shape without breaking its '
       'purpose.',
  icons=['person', 'door', 'form', 'tick']),
 dict(tier='C', title='The paper with the wrong month',
  situation=['At the take-in, Mr Price gives his date of birth as '
             'the ninth of June. The paper, printed by the '
             'surgery, says the ninth of July. He is standing at '
             'the counter, certain, with his bus in twenty '
             'minutes.',
             'The counter may not guess which is right — and may '
             'not quietly fix either one.'],
  who=['Rosa Almeida', 'Petra Horakova'],
  facts=['The spoken date and the printed date disagree.',
         'The person is certain; the paper is official.',
         'The counter changes nothing and supplies nothing.',
         'The pharmacist decides, and the surgery may need a '
         'call.'],
  question='What happens in the next five minutes, in order?',
  questions=['Why may the counter not just believe the person?',
             'Why may it not just believe the paper?',
             'What does Mr Price hear, so the wait makes sense?'],
  words=['to confirm', 'to match', 'the signature', 'the '
         'surgery', 'the slip'],
  language=[('Saying the mismatch', ['The paper says July; you '
                                     'say June. Thank you for '
                                     'catching that with me.',
                                     'Nothing is wrong with you — '
                                     'something is wrong with '
                                     'the paper or the '
                                     'record.']),
            ('Passing it on', ['One moment, please — this goes to '
                            'the pharmacist now.',
                            'We may phone the surgery; it is '
                            'their printing to fix.'])],
  how='In threes. Five minutes. One person is the bus deadline; '
      'the order of moves must survive it.',
  point='You can hold a mismatch without deciding it. Say both versions, change nothing, bring the pharmacist in. Give the person a kind reason for the wait.',
  ask='Say the mismatch sentence and the passing-on sentence, with '
      'the bus ticking.',
  note='The person is almost certainly right about their own '
       'birthday — and almost certainly is not a standard the '
       'counter may supply on. The pharmacist is there for exactly this gap.',
  icons=['calendar', 'form', 'phone', 'tick']),
],

end_fig_title='THE TAKE-IN, IN ONE PICTURE',
end_fig_steps=['The thank you: the paper is received with a word, '
               'not a nod.',
               'The questions: can I have your name? could you give '
               'me your date of birth?',
               'The match: spoken out loud — that matches the '
               'paper.',
               'The quick look: items, signature, date — while the '
               'person is still here.',
               'The hand-back: their part, with a time on it.',
               'The rule under it all: a name is not a person; a '
               'name and a birthday is.'],
end_fig_note='Six lines. If you only remember one, remember: ask '
             'everyone, every time — the dangerous day looks '
             'ordinary.',
end_fig_cap='The whole of Unit 2 on one page.',

p1_recap=['You have met the five moves of the take-in, and the idea '
          'under them: the questions connect the paper to the '
          'person.',
          'You have met the three keys — name, address, date of '
          'birth — and the door each one closes.'],
p1_ask='Which of the three warm-up questions was hardest to answer '
       'in English?',
p1_icons=['form', 'calendar', 'pen', 'tick'],
p2_recap=['Eight terms you can now use: the details, the item, the '
          'signature, the surgery, to take in, to confirm, to ask '
          'for, to hand back.',
          'Ten sentences that take a prescription over the counter '
          'and make it safe.'],
p2_ask='Which three of the eight terms would you need for one '
       'take-in?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['form', 'pen', 'person', 'calendar'],
p4_recap=['Can I have asks for a thing; could you asks somebody to do something; please makes both warm.',
          'The polite answer closes the loop: here you are — thank '
          'you.'],
p4_ask='Ask the person next to you for three things, each one more '
       'politely than the last.',
p10_recap=['You can take in a prescription whole: thank, ask, '
           'match, look, hand back.',
           'You can write the card, the mismatch note, and your '
           'own pocket lines.',
           'Unit 3 reads what the paper actually says — and '
           'notices what is missing from it.'],
p10_ask='Take in the prescription of the person next to you, from '
        'memory, ending with the slip and a time.',
)

for _i, _pt in enumerate([
    'You now know the whole take-in — and that the habit asks '
    'everyone, every time, even a friend of twenty years.',
    'You now know the thirty-second read: person, paper, items, '
    'back, person again — while they can still answer.',
    'You now know what one question stood between two patients '
    'and each other’s medicines.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which details does Grace confirm, and '\
                           'what does she say when they match?'
U['listening'][1]['ask'] = 'What is read first, and why at the '\
                           'counter rather than the bench?'
U['listening'][2]['ask'] = 'What saved the Saturday — the system, '\
                           'or the habit?'

for _i, _pt in enumerate([
    'You can take in a prescription in five lines, with both '
    'polite shapes.',
    'You can ask official questions so they feel like care '
    'instead of a test.',
    'You can catch a detail that does not match — and carry it, '
    'not guess it.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'We ask what we already know because a paper is not a person, '
    'names repeat, and the dangerous day looks ordinary.',
    'A problem found at the counter costs a minute; the same '
    'problem found at the bench costs an afternoon.',
    'Asking is not doubting: the grammar, the voice, one '
    'explanation and the shared catch turn checking into '
    'keeping.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A take-in card holds five lines, and the spoken match is the '
    'one that must not fall off.',
    'A mismatch note records both versions, changes nothing, and '
    'leaves the decision where it belongs.',
    'Pocket lines are the questions as you will really say them — '
    'plus the answer that keeps them warm.']):
    U['writing'][_i]['point'] = _pt
