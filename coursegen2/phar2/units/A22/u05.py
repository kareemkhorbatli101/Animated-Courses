# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=5,
level='A2.2',
allow=['overnight', 'thermometer', 'reset', 'freeze', 'frozen',
       'incident', 'defrost', 'noon'],
title='A Fridge That Went Off in the Night',
strap='CEFR A2.2  ·  Grammar: the past simple — was, went, found, did not  ·  '
      'Telling what happened, in order, without guessing',
threads={'domain': ['the fridge', 'the night', 'the morning after'],
         'function': ['telling what happened', 'keeping order', 'not guessing']},
can_do=['tell what happened last night in the past simple, in order',
        'read the two numbers on the fridge thermometer and say them',
        'say what you did and what you did not do',
        'keep medicines apart and labelled until the pharmacist decides',
        'write a short incident note with times and facts only'],
recycles='Unit 4’s honest numbers: facts first, no stories at the shelf. The '
         'same rule now meets a warm fridge.',
prepares='Unit 6, where the register must balance and the writing gets more '
         'careful. The incident note is the first step.',

warm=['Some medicines live in the fridge. Why do you think cold matters to '
      'them?',
      'The power can go off in the night. Nobody is there. What do you want '
      'to know the next morning?',
      'You find the fridge warm at eight in the morning. What is the first '
      'thing you should NOT do?'],
warm_fig=F.mini_table('THE FRIDGE, AT A GLANCE',
    ['Part', 'What it does'],
    [['the door', 'keeps the cold in — when it is shut'],
     ['the thermometer', 'shows the temperature now'],
     ['the two numbers', 'the lowest and the highest since the last reset'],
     ['the alarm', 'rings when the fridge gets too warm'],
     ['the plug and the power', 'the part that failed last night']],
    highlight=[2]),
warm_fig_cap='Five parts. The two numbers tell the story of the night.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE NIGHT',
    [('the fridge','fridge'),('the power','flash'),('the alarm','flash'),
     ('the reading','form'),('to move','van')], cols=5,
    note='Five words. You will tell the whole night with them by the end of '
         'this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the fridge’s parts: the door, the thermometer, the '
             'two numbers, the alarm, and the power, each with its job.',

preview_intro='Everything in this unit uses these eight terms and these ten '
              'sentences. Read this page first. Say each term out loud. Then '
              'come back to this page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 5',
set_fig_cap='The eight terms you will be able to use by the end of this unit.',
set=[
 dict(term='the fridge', pos='noun', thread='domain',
      definition='the cold cupboard where some medicines must live',
      example='The fridge went off in the night.',
      collocation='the medicines fridge  ·  in the fridge', recycle=[5, 6, 9]),
 dict(term='the temperature', pos='noun', thread='domain',
      definition='how warm or cold something is',
      example='The right temperature is between two and eight.',
      collocation='the right temperature  ·  take the temperature', recycle=[5, 6, 8]),
 dict(term='the power', pos='noun', thread='domain',
      definition='the electricity that keeps the fridge running',
      example='The power went off at about two in the morning.',
      collocation='the power went off  ·  the power came back', recycle=[5, 7, 9]),
 dict(term='the alarm', pos='noun', thread='domain',
      definition='the sound or light that says something is wrong',
      example='The alarm rang, but nobody was there to hear it.',
      collocation='the alarm rang  ·  set the alarm', recycle=[5, 7, 10]),
 dict(term='to go off', pos='verb', thread='domain',
      definition='to stop working; for an alarm, to start ringing',
      example='The fridge went off; later, the alarm went off too.',
      collocation='the power went off  ·  the alarm went off', recycle=[5, 6, 10]),
 dict(term='the reading', pos='noun', thread='function',
      definition='the number the thermometer shows you',
      example='I wrote both readings down before I touched anything.',
      collocation='take a reading  ·  write the reading down', recycle=[5, 8, 10]),
 dict(term='to move', pos='verb', thread='function',
      definition='to take something from one place to another',
      example='We moved the medicines to the back-up fridge.',
      collocation='move the stock  ·  moved to one shelf', recycle=[5, 8, 9]),
 dict(term='to label', pos='verb', thread='function',
      definition='to put a clear note on something',
      example='We labelled the shelf: DO NOT USE.',
      collocation='label the shelf  ·  clearly labelled', recycle=[5, 9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the power cut', definition='a time when the electricity stops',
      example='The power cut lasted about four hours.'),
 dict(term='the minimum', definition='the lowest number since the last reset',
      example='The minimum tells you the coldest moment of the night.'),
 dict(term='the maximum', definition='the highest number since the last reset',
      example='The maximum tells you how warm the night got.'),
 dict(term='the thermometer', definition='the small screen that shows the '
      'temperature',
      example='The thermometer remembers the night for you.'),
 dict(term='to reset', definition='to make the thermometer start counting '
      'again',
      example='Reset the thermometer only after you write the readings down.'),
 dict(term='the back-up fridge', definition='the second fridge, for exactly '
      'this day',
      example='The back-up fridge was cold and almost empty.'),
 dict(term='overnight', definition='through the night, while nobody is there',
      example='The readings tell you what happened overnight.'),
 dict(term='the cold chain', definition='the unbroken cold from the maker to '
      'the patient',
      example='A warm night can break the cold chain.'),
 dict(term='do not use', definition='the label that stops a mistake',
      example='DO NOT USE is a full sentence. It needs no explaining.'),
 dict(term='the responsible pharmacist', definition='the pharmacist who '
      'decides what happens to the stock',
      example='The readings go to the responsible pharmacist. The decision '
              'is theirs.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a bad night from the fridge door to '
               'the written note.',
phrases=[
 ('Telling what happened',
  ['The power went off at about two in the morning.',
   'The alarm rang, but the shop was empty.',
   'I found the fridge warm at eight.']),
 ('Saying what you did',
  ['First I wrote both readings down.',
   'Then I moved the stock to the back-up fridge.',
   'After that, I labelled the shelf: DO NOT USE.']),
 ('Saying what you did not do',
  ['I did not use anything from that fridge.',
   'I did not reset the thermometer before I wrote the numbers.']),
 ('Passing it on',
  ['The readings are on your desk, with the times.',
   'Nothing from the warm fridge goes out until you decide.']),
],
phrase_note='The order words — first, then, after that — hold the story '
            'together. Use them every time.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the fridge table above. Do this before you read anything else in '
      'this unit.',
  pairs=[('the fridge', 'the cold cupboard for some medicines'),
         ('the power', 'the electricity that keeps it running'),
         ('the alarm', 'the sound that says something is wrong'),
         ('the reading', 'the number the thermometer shows'),
         ('to move', 'to take stock to another place'),
         ('to label', 'to put a clear note on something')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The fridge went off in the night.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ went off in the night.', 'fridge'),
             ('The right ____________ is between two and eight.', 'temperature'),
             ('The ____________ went off at about two in the morning.', 'power'),
             ('The ____________ rang, but nobody was there.', 'alarm'),
             ('The power ____________ ____________ during the storm.', 'went off'),
             ('I wrote both ____________s down first.', 'reading'),
             ('We ____________ the stock to the back-up fridge.', 'moved'),
             ('We ____________ the shelf: DO NOT USE.', 'labelled')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does '
             'not, and say why.',
      how='Say your reason out loud. More than one reason can be right.',
      example='the fridge / the alarm / the thermometer / to move  —  to '
              'move is something you do, not a thing',
      bank=['a thing on the wall or shelf', 'something you do', 'a number', 'a '
            'person'],
      bank_head='The four groups these words fall into',
      pics=['fridge', 'van', 'form', 'person'],
      pairs=[('the fridge / the alarm / the thermometer / to move', 'to move'),
             ('the minimum / the maximum / the reading / the door', 'the door'),
             ('to move / to label / to reset / the power', 'the power'),
             ('the power cut / the night / overnight / the pharmacist', 'the pharmacist'),
             ('write / check / decide / the back-up fridge', 'the back-up fridge')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the power went off',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('set the ____________', 'alarm'),
             ('take a ____________', 'reading'),
             ('the right ____________', 'temperature'),
             ('____________ the stock', 'move'),
             ('clearly ____________', 'labelled'),
             ('the back-up ____________', 'fridge')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write '
                           'them.',
      example='Say what the alarm did.  (The alarm rang, but the shop was '
              'empty.)',
      how='Use the sentences from the preview page. Then say two of them '
          'again in your own words.',
      pairs=[('Say what the power did.',
              'The power went off at about two in the morning.'),
             ('Say what you found.',
              'I found the fridge warm at eight.'),
             ('Say what you did first.',
              'First I wrote both readings down.'),
             ('Say what you did next.',
              'Then I moved the stock to the back-up fridge.'),
             ('Say what you did not do.',
              'I did not use anything from that fridge.'),
             ('Pass it to the pharmacist.',
              'The readings are on your desk, with the times.')]),
],

g_point='the past simple: was and were, went and found, did not',
g_source='the night sentences on the preview page',
g_rule=['Was and were tell the state: the shop was empty; the doors were '
        'shut.',
        'Many verbs change their shape: go went, find found, write wrote, '
        'ring rang.',
        'Regular verbs take -ed: the power failed; we moved; we labelled.',
        'Say no with did not and the plain verb: I did not use it — '
        'never did not used.',
        'First, then, after that and at eight put the story in order. A '
        'story in order needs no guessing.'],
g_mnemonic_title='FOUR SHAPES OF LAST NIGHT',
g_mnemonic=[('was / were', 'the state of things',
             'The shop was empty.', 'door'),
            ('went, found, rang', 'the changed verbs',
             'The power went off.', 'flash'),
            ('-ed', 'the regular verbs',
             'We moved and labelled.', 'van'),
            ('did not + verb', 'what did not happen',
             'I did not use anything.', 'cross')],
g_mnemonic_cap='State, change, regular, not: four shapes tell any night.',
g_mnemonic_note='If you only learn one line, learn did not + plain verb. It '
                'is the shape most often said wrong.',
g_fig=('TWO WAYS TO TELL THE SAME NIGHT', 'A GUESSED STORY',
       ['The fridge is probably fine.', 'It maybe went off for a minute.',
        'Someone must have left the door open.', 'We can use the stock, I '
        'think.'],
       'A TOLD STORY',
       ['The power went off at about two.', 'The maximum reading was '
        'eleven.', 'I moved the stock and labelled the shelf.', 'Nothing '
        'goes out until the pharmacist decides.'],
       'four guesses, no facts',
       'four facts, in order, in the past simple'),
g_fig_cap='The left column guesses. The right column tells.',
g_tasks=[
 dict(kind='gap', rubric='Write the past simple of the verb shown.',
      example='The power went off at two. (go)',
      pairs=[('The power ____________ off at two. (go)', 'went'),
             ('I ____________ the fridge warm at eight. (find)', 'found'),
             ('The alarm ____________, but the shop was empty. (ring)', 'rang'),
             ('I ____________ both readings down. (write)', 'wrote'),
             ('We ____________ the stock to the back-up fridge. (move)', 'moved'),
             ('The doors ____________ shut all night. (be)', 'were')]),
 dict(kind='short', rubric='Say no: rewrite the sentence with did not.',
      example='I used the warm stock.  →  I did not use the warm stock.',
      pairs=[('I used the warm stock.', 'I did not use the warm stock.'),
             ('She reset the thermometer first.', 'She did not reset the thermometer first.'),
             ('We guessed the times.', 'We did not guess the times.'),
             ('He moved the labelled shelf.', 'He did not move the labelled shelf.'),
             ('They opened the fridge again and again.', 'They did not open the fridge again and again.'),
             ('I threw the readings away.', 'I did not throw the readings away.')]),
 dict(kind='order', rubric='Put the night in order, 1 to 6.',
      how='Use the time words to help you: at two, at eight, first, then, '
          'after that, last.',
      example='The power went off at about two.  —  1',
      pairs=[('The power went off at about two.', '1'),
             ('The alarm rang in the empty shop.', '2'),
             ('I found the fridge warm at eight.', '3'),
             ('First I wrote both readings down.', '4'),
             ('Then I moved the stock and labelled the shelf.', '5'),
             ('After that, I put the readings on the pharmacist’s desk.', '6')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right '
                         'word.',
      example='The power went off at two. — correct',
      pairs=[('I did not used anything from that fridge.', 'use'),
             ('The shop were empty all night.', 'was'),
             ('I finded the fridge warm at eight.', 'found'),
             ('The alarm ringed for an hour.', 'rang'),
             ('We did not moved the labelled shelf.', 'move'),
             ('I writed the reading down.', 'wrote')]),
],

listen_intro='Three recordings. Each one is short. Do the task before you '
             'listen, then the task while you listen, then the task after. '
             'The transcripts are at the back of this book, but do not read '
             'them first.',
listening=[
 dict(title='The morning phone call', genre='phone call',
      what='Rosa calls Samir after she finds the fridge warm',
      speakers=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'Samir? The fridge went off in the night.'),
                  ('R', 'Is it running now?'),
                  ('L', 'Yes. But the maximum reading was eleven.'),
                  ('R', 'Did you touch the stock?'),
                  ('L', 'I moved it and labelled it. Nothing went out.'),
                  ('R', 'Good. Keep the readings for me.')],
      conv_note='Six turns: the whole morning in half a minute.',
      conv_cap='The call that starts the day the right way.',
      fig=F.step_sequence('THE CALL, MOVE BY MOVE',
            ['The news: the fridge went off.',
             'The state now: running again.',
             'The numbers: the maximum was eleven.',
             'What was done: moved, labelled, nothing out.',
             'What is kept: the readings, with times.'],
            note='Five moves. Listen for the two numbers.'),
      fig_cap='The shape of the call, before you hear it.',
      script=[('Rosa', 'Samir? Sorry to call early. It is Rosa.'),
              ('Samir', 'Morning, Rosa. What happened?'),
              ('Rosa', 'The fridge went off in the night.'),
              ('Samir', 'Is it running now?'),
              ('Rosa', 'Yes, it came back on its own.'),
              ('Samir', 'Do you know when it went off?'),
              ('Rosa', 'The clock on the oven said two.'),
              ('Samir', 'So the power cut hit the whole shop.'),
              ('Rosa', 'Yes. The till clock stopped at two as well.'),
              ('Samir', 'What do the readings say?'),
              ('Rosa', 'The minimum was three. The maximum was eleven.'),
              ('Samir', 'Eleven. So it got too warm for a while.'),
              ('Rosa', 'Yes. I wrote both numbers down with the time.'),
              ('Samir', 'Did you reset the thermometer?'),
              ('Rosa', 'Only after I wrote everything down.'),
              ('Samir', 'Perfect. And the stock?'),
              ('Rosa', 'I moved it all to the back-up fridge.'),
              ('Samir', 'On its own shelf?'),
              ('Rosa', 'Yes, one shelf, labelled: DO NOT USE.'),
              ('Samir', 'Was the back-up fridge cold enough?'),
              ('Rosa', 'Yes, it said four. I checked before I moved anything.'),
              ('Samir', 'Did anything go out to a patient?'),
              ('Rosa', 'No. Nothing went out. I checked the book.'),
              ('Samir', 'Then we are fine. The rest is my job.'),
              ('Rosa', 'The readings are on your desk, with the times.'),
              ('Samir', 'Thank you, Rosa. You did the morning exactly '
               'right.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what Rosa should do first.',
          how='Think of Unit 4: facts first. Decide, then listen.',
          example='First she should   a) guess   b) write the readings down  '
                  ' c) reset.   Answer: b',
          bank=['the readings', 'the stock', 'the label', 'the call'],
          bank_head='The four things the call puts in order',
          pics=['form', 'fridge', 'pen', 'phone'],
          pairs=[('The thermometer is reset   a) first   b) never   c) after '
                  'the numbers are written', 'c'),
                 ('The stock goes   a) in the bin   b) to the back-up '
                  'fridge   c) out to patients', 'b'),
                 ('The decision about the stock belongs to   a) Rosa   '
                  'b) the driver   c) the pharmacist', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='The fridge went off in the night.',
               pairs=[('The clock on the oven said ____________.', 'two'),
                      ('The minimum was three. The maximum was ____________.', 'eleven'),
                      ('Only after I ____________ everything down.', 'wrote'),
                      ('One shelf, labelled: DO NOT ____________.', 'USE'),
                      ('Nothing went out. I checked the ____________.', 'book'),
                      ('You did the morning exactly ____________.', 'right')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='When did the power go off?  (at about two)',
               pairs=[('When did the power go off?', 'at about two'),
                      ('What was the maximum reading?', 'eleven'),
                      ('When did Rosa reset the thermometer?', 'after she wrote the numbers down'),
                      ('Where did the stock go?', 'to the back-up fridge, one labelled shelf'),
                      ('Whose job is the decision?', 'the pharmacist’s — Samir’s')])),
 dict(title='Reading the two numbers', genre='bench teaching',
      what='Petra shows Rosa how the thermometer remembers the night',
      speakers=['Petra Horakova', 'Rosa Almeida'],
      conv_lines=[('L', 'This screen shows three numbers, not one.'),
                  ('R', 'Now, minimum and maximum?'),
                  ('L', 'Yes. Now is five. That looks fine.'),
                  ('R', 'But the maximum says eleven.'),
                  ('L', 'So the night was warm. The now lies.'),
                  ('R', 'That is why we never trust one number.')],
      conv_cap='The thermometer remembers what the door cannot tell you.',
      fig=F.mini_table('THREE NUMBERS, THREE JOBS',
            ['Number', 'What it tells you'],
            [['now', 'this minute only'],
             ['minimum', 'the coldest moment since the reset'],
             ['maximum', 'the warmest moment since the reset']],
            highlight=[2]),
      fig_cap='The now can look fine while the maximum tells the truth.',
      script=[('Petra', 'Come and look at this screen with me.'),
              ('Rosa', 'The fridge thermometer?'),
              ('Petra', 'Yes. It shows three numbers, not one.'),
              ('Rosa', 'I only ever looked at the big one.'),
              ('Petra', 'The big one is now. Now is five.'),
              ('Rosa', 'Five is fine. Between two and eight.'),
              ('Petra', 'Right. Now press this small button once.'),
              ('Rosa', 'Minimum three. Maximum eleven.'),
              ('Petra', 'There is the night, in two numbers.'),
              ('Rosa', 'So it got up to eleven while we slept.'),
              ('Petra', 'Yes. The now looked fine this morning.'),
              ('Rosa', 'But the maximum remembered the warm hours.'),
              ('Petra', 'That is the whole lesson. The now can lie.'),
              ('Rosa', 'When do the two numbers start again?'),
              ('Petra', 'When somebody resets them. Which is why we wait.'),
              ('Rosa', 'Write first, reset after.'),
              ('Petra', 'Always. A reset takes the night away.'),
              ('Rosa', 'And if someone reset it before writing?'),
              ('Petra', 'Then the night is gone. Nobody can read it back.'),
              ('Rosa', 'So the readings are like Unit 4’s counts.'),
              ('Petra', 'Exactly. Numbers first, stories later, names '
               'always.'),
              ('Rosa', 'Shall I write the back-up fridge numbers too?'),
              ('Petra', 'Yes. Both fridges, every day, in the same book.'),
              ('Rosa', 'I wrote mine down with the time and my name.'),
              ('Petra', 'Then the pharmacist can trust them. That is the '
               'point.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what each number does.',
          how='Use the three-numbers table. Decide, then listen.',
          example='The now shows   a) the night   b) this minute   c) the '
                  'week.   Answer: b',
          bank=['now', 'minimum', 'maximum', 'reset'],
          bank_head='The four words of the screen',
          pics=['clock', 'counttriangle', 'flash', 'cross'],
          pairs=[('The night lives in   a) the now   b) the minimum and '
                  'maximum   c) the door', 'b'),
                 ('A reset   a) saves the night   b) takes the night away   '
                  'c) cools the fridge', 'b'),
                 ('You reset   a) before writing   b) after writing   '
                  'c) never', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='It shows three numbers, not one.',
               pairs=[('The big one is now. Now is ____________.', 'five'),
                      ('Minimum three. Maximum ____________.', 'eleven'),
                      ('The now can ____________.', 'lie'),
                      ('A reset ____________ the night away.', 'takes'),
                      ('Numbers first, stories later, ____________ always.', 'names'),
                      ('I wrote mine down with the time and my ____________.', 'name')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does the now show?  (this minute only)',
               pairs=[('What does the now show?', 'this minute only'),
                      ('Where does the night live?', 'in the minimum and the maximum'),
                      ('Why wait before resetting?', 'a reset takes the night away'),
                      ('What goes with the written readings?', 'the time and a name'),
                      ('Which unit does Rosa remember?', 'Unit 4 — numbers first, stories later')])),
 dict(title='The night it happened before', genre='a colleague’s story',
      what='Grace tells the story of an older power cut, and its lesson',
      speakers=['Grace Mensah', 'Samir Haddad'],
      conv_lines=[('L', 'This happened before, you know. Years ago.'),
                  ('R', 'What went wrong that time?'),
                  ('L', 'Nothing — and that was the problem.'),
                  ('R', 'How can nothing be a problem?'),
                  ('L', 'The fridge looked fine. So nobody checked.'),
                  ('R', 'And the maximum?'),],
      conv_cap='A story from before: the fridge that looked fine.',
      fig=F.contrast('TWO MORNINGS, YEARS APART',
            'THE OLD MORNING', ['The fridge looked fine.',
                                'Nobody pressed the small button.',
                                'The stock went out as normal.',
                                'The warm night stayed secret.'],
            'THIS MORNING', ['The fridge looked fine.',
                             'Rosa pressed the small button.',
                             'The stock waited, labelled.',
                             'The night was written down.'],
            'the same start, no check', 'the same start, one check'),
      fig_cap='Two mornings that began the same and ended differently.',
      script=[('Grace', 'Rosa did well today. It was not always like '
               'this.'),
              ('Samir', 'You mean the old story?'),
              ('Grace', 'Years ago, before the alarm, we had a cut.'),
              ('Samir', 'A long one?'),
              ('Grace', 'Most of a night. We learned that much later.'),
              ('Samir', 'What did the morning look like?'),
              ('Grace', 'Normal. The fridge was cold. The now said four.'),
              ('Samir', 'So nobody looked further.'),
              ('Grace', 'Nobody pressed the small button. Why would we?'),
              ('Samir', 'And the stock went out.'),
              ('Grace', 'All week, as normal. Then the van driver talked.'),
              ('Samir', 'The driver?'),
              ('Grace', 'He said half the street was dark that night.'),
              ('Samir', 'So you checked the thermometer.'),
              ('Grace', 'Too late. Someone reset it on the Tuesday.'),
              ('Samir', 'So the night was gone.'),
              ('Grace', 'Gone. We never learned the maximum. Never.'),
              ('Samir', 'What did the pharmacist do?'),
              ('Grace', 'The only safe thing. She treated it as warm.'),
              ('Samir', 'That cost money.'),
              ('Grace', 'It cost a lot. Not knowing is the dearest thing.'),
              ('Samir', 'And that is why we write before we reset.'),
              ('Grace', 'That is why. The rule is not for the good '
               'nights.'),
              ('Samir', 'It is for the nights nobody saw.'),
              ('Samir', 'Did the sheet change after that?'),
              ('Grace', 'Two lines a day, both fridges, always signed.'),
              ('Grace', 'Tell Rosa her boring numbers saved us all that.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what you think went wrong, '
                 'years ago.',
          how='Look at the two-mornings figure. Decide, then listen.',
          example='The old problem was   a) a fire   b) a secret warm night '
                  '  c) a thief.   Answer: b',
          bank=['the look', 'the button', 'the reset', 'the cost'],
          bank_head='The four turns of the old story',
          pics=['fridge', 'form', 'cross', 'balance'],
          pairs=[('The old morning looked   a) warm   b) normal   c) dark', 'b'),
                 ('The night was lost because of   a) a reset   b) a fire   '
                  'c) a holiday', 'a'),
                 ('The pharmacist treated the stock as   a) cold   b) warm   '
                  'c) new', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='It was not always like this.',
               pairs=[('Most of a night. We learned that much ____________.', 'later'),
                      ('Nobody pressed the small ____________.', 'button'),
                      ('He said half the street was ____________ that night.', 'dark'),
                      ('Someone reset it on the ____________.', 'Tuesday'),
                      ('Not knowing is the ____________ thing.', 'dearest'),
                      ('The rule is not for the good ____________.', 'nights')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Who finally told them about the cut?  (the van '
                       'driver)',
               pairs=[('Who finally told them about the cut?', 'the van driver'),
                      ('Why was the night lost for good?', 'someone reset the thermometer'),
                      ('What did the pharmacist decide?', 'to treat the stock as warm'),
                      ('What is the dearest thing?', 'not knowing'),
                      ('Who is the rule really for?', 'the nights nobody saw')])),
],

speaking=[
 dict(title='The night, told in six sentences', genre='scripted model',
      rubric='Tell the whole night in order: the cut, the alarm, the find, '
             'the readings, the move, the hand-over.',
      how='Work in pairs. Read the model twice. Then close the book and '
          'tell it again, in order, in the past simple.',
      model=[('You', 'The power went off at about two in the morning.'),
             ('You', 'The alarm rang, but the shop was empty.'),
             ('You', 'I found the fridge warm at eight.'),
             ('You', 'First I wrote both readings down, with the times.'),
             ('You', 'Then I moved the stock and labelled the shelf.'),
             ('You', 'After that, the decision went to the pharmacist.')],
      conv=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'The power went off at about two.'),
                  ('R', 'How do you know the time?'),
                  ('L', 'The oven clock and the till clock both stopped.'),
                  ('R', 'Good. Go on, in order.')],
      frame=[['Change this', 'To this'],
             ['at about two', 'the time your own clocks showed'],
             ['the back-up fridge', 'where your own pharmacy would move it'],
             ['the pharmacist', 'the name of your own responsible '
              'pharmacist'],
             ['at eight', 'your own opening time']],
      fig=F.phrase_box('THE SIX SENTENCES', [
          ('The night', ['The power went off at about two.',
                         'The alarm rang, but the shop was empty.']),
          ('The morning', ['I found the fridge warm at eight.']),
          ('The work', ['First I wrote both readings down.',
                        'Then I moved the stock and labelled the shelf.']),
          ('The hand-over', ['After that, the decision went to the '
                             'pharmacist.'])]),
      fig_cap='Six sentences. A whole night, in under a minute.',
      checklist=['every verb was in the past simple',
                 'the story kept its order: first, then, after that',
                 'the readings came before the move',
                 'the decision went to the pharmacist, by name']),
 dict(title='Explaining the wait to a colleague', genre='register shift',
      rubric='A new assistant asks why the labelled stock just sits there. '
             'Explain the wait kindly, without big words.',
      how='Your partner plays the new assistant and pushes once: “but the '
          'fridge is cold now!” Answer both questions. Then swap and run '
          'it again in your own words.',
      model=[('Assistant', 'Why is that shelf labelled? The fridge is cold '
              'now.'),
             ('You', 'It was warm in the night. The maximum said eleven.'),
             ('You', 'Cold now does not change a warm night.'),
             ('Assistant', 'So is the stock bad now?'),
             ('You', 'Maybe not. That is not our question.'),
             ('You', 'The pharmacist decides. Until then, the label '
              'speaks.')],
      frame=[['Change this', 'To this'],
             ['eleven', 'the maximum from your own story'],
             ['the pharmacist', 'the name of your own responsible '
              'pharmacist'],
             ['the label', 'the words your own pharmacy uses'],
             ['Maybe not.', 'your own honest version']],
      fig=F.contrast('TWO ANSWERS TO THE NEW ASSISTANT',
            'THE SHRUG', ['It is just a rule.',
                          'Do not ask me.',
                          'We always do this.'],
            'THE REASON', ['The night was warm; the readings say so.',
                           'Cold now does not change a warm night.',
                           'The pharmacist decides; the label holds the '
                           'door.'],
            'rules without reasons get broken', 'reasons get remembered'),
      fig_cap='The shrug teaches nothing. The reason teaches the next '
              'night.',
      checklist=['the warm night was named, with its number',
                 '“cold now does not change a warm night” was said',
                 'the decision was left with the pharmacist',
                 'the assistant could repeat the reason back']),
 dict(title='The morning discovery', genre='role-play with a task',
      rubric='One of you opens up and finds the warm fridge. The other is '
             'the pharmacist on the phone. Do the whole morning.',
      how='Student A opens up; Student B answers the phone as the '
          'pharmacist. Use the card. Then swap cards and roles.',
      model=[('You', 'Morning. The fridge went off in the night.'),
             ('Pharmacist', 'Is it running now? And the readings?'),
             ('You', 'Running. Minimum three, maximum eleven. I wrote them '
              'down.'),
             ('Pharmacist', 'Reset after writing?'),
             ('You', 'Yes. Stock moved, shelf labelled, nothing went '
              'out.'),
             ('Pharmacist', 'Perfect morning. Leave the rest to me.')],
      conv=['Rosa Almeida', 'Petra Horakova'],
      conv_lines=[('L', 'The fridge went off in the night.'),
                  ('R', 'Readings first. What do they say?'),
                  ('L', 'Minimum three, maximum eleven, written down.'),
                  ('R', 'Good. Now the stock.')],
      cards=[dict(who='Morning card 1', brief='Power cut at two; maximum '
                  'eleven; till clock stopped; nothing went out. The '
                  'pharmacist asks for times.'),
             dict(who='Morning card 2', brief='Door left open, not a power '
                  'cut; maximum ten; one bag went out at nine. The '
                  'pharmacist asks what went out, and when.')],
      fig=F.step_sequence('THE MORNING, IN FIVE MOVES',
            ['Say what happened, with the time.',
             'Give both readings, written down.',
             'Say what you did: moved, labelled.',
             'Say what did not happen: nothing went out.',
             'Hand the decision over, and keep the papers.'],
            stop_points=[4],
            note='The marked step is the hand-over. The morning ends there '
                 'for you — not for the pharmacist.'),
      fig_cap='Five moves. The last one is the one new staff forget.',
      checklist=['the readings came before everything else',
                 'what you did and did not do were both said',
                 'card 2’s bag that went out was reported, not kept quiet',
                 'the hand-over was clear: the decision is theirs']),
],

reading=[
 dict(title='When a fridge goes off: the wall card', genre='wall '
            'instructions',
      fig=F.form_annotated('THE WALL CARD', 'WHEN THE FRIDGE WAS OFF',
            [('1', 'Do not use anything from this fridge yet.'),
             ('2', 'Write the now, the minimum and the maximum, with the '
              'time.'),
             ('3', 'Only then reset the thermometer.'),
             ('4', 'Move the stock to the back-up fridge, one shelf, '
              'labelled.'),
             ('5', 'Tell the responsible pharmacist. The decision is '
              'theirs.'),
             ('6', 'Keep your notes. Sign them.')],
            callouts=[(1, 'the numbers before anything else'),
                      (2, 'the step that must wait')]),
      fig_cap='Six steps on the wall. The order is the lesson.',
      pre=dict(rubric='Look at the wall card. Find two things before you '
                      'read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which step must wait until the numbers are written?',
                      'Who makes the decision about the stock?']),
      text=[
       'Every pharmacy has a card like this near the fridge. Read it on a '
       'good day. On the bad morning, you will not want to read; you will '
       'want to move fast. The card is for that morning.',
       'The first step is a stop. Do not use anything from the fridge, '
       'and do not sell anything from it. Not because the stock is bad — '
       'you do not know that yet. Because you do not know. The stop buys '
       'time to find out.',
       'The second step is the numbers. The screen shows the now. A small '
       'button shows the minimum and the maximum. Write all three down, '
       'with the time and your name. These numbers are the night’s only '
       'witness. Nothing else saw what happened.',
       'The third step is the reset — and it waits. A reset takes away the '
       'minimum and the maximum. Reset before you write, and the night is '
       'gone for good. Write first. Reset after. Always in that order.',
       'Then move the stock to the back-up fridge. One shelf. One label: '
       'DO NOT USE. The label is not for you; you already know. It is for '
       'the colleague who comes in at nine and sees a full shelf.',
       'Last, tell the responsible pharmacist, and give them your notes. '
       'The decision about the stock is theirs, not yours. Your job was '
       'the facts, the order and the label — and if you did those, you '
       'did the morning right.'],
      source=('Cold-chain incidents call for recorded readings and '
              'quarantine pending a pharmacist’s decision.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Who is the card really for?  (you, on the bad '
                       'morning)',
               pairs=[('Why does the first step stop everything?', 'because you do not know yet'),
                      ('What are the night’s only witness?', 'the numbers'),
                      ('What does a reset do to the numbers?', 'takes away the minimum and the maximum'),
                      ('Who is the label for?', 'the colleague who comes in at nine'),
                      ('Whose decision is the stock?', 'the responsible pharmacist’s'),
                      ('What was your job?', 'the facts, the order and the label')])},
      post=dict(kind='short', rubric='Why is it built this way? Answer in '
                                     'a few words.',
               example='Why write before resetting?  (a reset takes away the '
                       'night)',
               pairs=[('Why write before resetting?', 'a reset takes the night away'),
                      ('Why stop before you know anything?', 'the stop buys time to find out'),
                      ('Why one shelf and one label?', 'so a colleague cannot use it by mistake'),
                      ('Why sign the notes?', 'so the numbers can be trusted and asked about')])),
 dict(title='One night, written down the next day', genre='incident note',
      fig=F.form_annotated('THE INCIDENT NOTE', 'WRITTEN THE NEXT DAY',
            [('What happened', 'power cut, about two until about six'),
             ('How we know', 'oven clock and till clock stopped at two'),
             ('The readings', 'now five; minimum three; maximum eleven; '
              'written at eight'),
             ('What was done', 'stock moved and labelled; thermometer '
              'reset after writing'),
             ('What went out', 'nothing — the book was checked'),
             ('Who decides', 'the responsible pharmacist, with these '
              'notes')],
            callouts=[(2, 'numbers, times, a name'),
                      (4, 'the sentence that lets everyone sleep')]),
      fig_cap='A whole night on one page, in the past simple.',
      pre=dict(rubric='Look at the note. Find three things.',
               how='Twenty seconds. You will read about each one next.',
               items=['how they knew the time of the cut',
                      'when the readings were written',
                      'what went out to patients']),
      text=[
       'This is the note Rosa wrote the day after the power cut. It is '
       'short, and everything in it is a fact. That is what makes it '
       'good.',
       'It begins with what happened: the power went off at about two '
       'and came back at about six. The word about is honest. Nobody was '
       'there. The clocks stopped at two; the fridge was running '
       'at six when the shop next door opened. About is what the facts '
       'support, and no more.',
       'Then how we know. Two clocks stopped at the same minute. That is '
       'not a guess; that is two witnesses that agree. Rosa did not '
       'write “probably a storm”. The cause was not her question.',
       'Then the readings, with the time she wrote them and her name '
       'under them. Now five. Minimum three. Maximum eleven. The '
       'maximum is the line that matters: for some hours, the fridge '
       'was warmer than eight.',
       'Then what was done, in order: moved, labelled, reset after '
       'writing. And then the best sentence in the note: nothing went '
       'out. She did not remember that — she checked the book and then '
       'wrote it. A checked fact lets everyone sleep.',
       'The note ends where the job ends: with the hand-over. The '
       'pharmacist read it, rang the maker of the medicines, and '
       'decided shelf by shelf. Some stock went back. Some did not. '
       'The note never had to guess, because the decision was never '
       'the note’s job.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Why is the word “about” honest?  (nobody was there)',
               pairs=[('Why is the word “about” honest?', 'nobody was there; the facts support no more'),
                      ('What were the two witnesses?', 'the two stopped clocks'),
                      ('Which reading is the line that matters?', 'the maximum — eleven'),
                      ('Why is “nothing went out” the best sentence?', 'it was checked in the book, not remembered'),
                      ('Who decided shelf by shelf?', 'the pharmacist, after ringing the maker'),
                      ('What was never the note’s job?', 'the decision')])},
      post=dict(kind='short', rubric='What is wrong? Write the honest '
                                     'version.',
               example='“The power went off at exactly two.”  (at about '
                       'two — the clocks say two, nobody saw it)',
               pairs=[('“The power went off at exactly two.”',
                       'at about two — the clocks stopped at two; nobody saw it'),
                      ('“It was probably the storm.”',
                       'the cause was not her question; write what is known'),
                      ('“I think nothing went out.”',
                       'the book was checked: nothing went out'),
                      ('“The stock is fine now.”',
                       'that is the pharmacist’s decision, not the note’s')])),
 dict(title='Why the fridge keeps two and eight', genre='explainer',
      fig=F.mini_table('THE WINDOW ON THE DOOR',
            ['Number', 'What it means'],
            [['below two', 'too cold — some medicines freeze and break'],
             ['two to eight', 'the safe window — the cold chain holds'],
             ['above eight', 'too warm — some medicines get weaker with time'],
             ['the maximum', 'how far above eight the night went'],
             ['the hours', 'how long it stayed there — the second '
              'question']],
            highlight=[1]),
      fig_cap='Two and eight are a window, not a wish.',
      pre=dict(rubric='Before you read: two guesses.',
               how='One minute with your partner. Then read and check '
                   'yourselves.',
               items=['Why is too cold also a problem?',
                      'Why does the pharmacist ask how long, not only how '
                      'warm?']),
      text=[
       'The fridge door says two to eight. Most people read it as “cold '
       'is good”. The truth is more careful, and more interesting.',
       'Some medicines are soft things that heat and cold can hurt. Made too warm, they '
       'slowly get weaker. Made too cold, some of them freeze — and a frozen '
       'medicine can break inside, even after it looks normal again. So '
       'the window has two walls, not one. Below two is a problem too.',
       'Between two and eight, the medicine rests. This is the cold '
       'chain: an unbroken line of cold from the maker, through the van, '
       'through our fridge, to the patient. One warm night anywhere on '
       'the line can break it. The line is only as strong as its '
       'weakest hour.',
       'That is why the pharmacist asks two questions, not one. How '
       'warm did it get — the maximum. And for how long — the hours. '
       'Eleven for ten minutes is one story. Eleven for four hours is '
       'another. The makers write down what each medicine can bear, and '
       'the pharmacist reads that, not a feeling.',
       'And that is why your written readings matter so much. Without '
       'them, nobody can ask the makers anything. With them, the '
       'question has numbers in it, and numbers get answers.',
       'So: two to eight is not a wish on a door. It is a promise to '
       'the patient, kept hour by hour by a quiet machine — and, on the '
       'bad morning, by whoever writes the numbers down before touching '
       'anything.'],
      source=('Cold-chain medicines are stored between two and eight '
              'degrees; excursions are assessed against the maker’s '
              'stability data.',
              'Common cold-chain practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='How many walls does the window have?  (two)',
               pairs=[('Why is below two a problem?', 'some medicines freeze and break inside'),
                      ('What is the cold chain?', 'an unbroken line of cold from maker to patient'),
                      ('What two questions does the pharmacist ask?', 'how warm, and for how long'),
                      ('Who writes down what a medicine can bear?', 'the makers'),
                      ('What do numbers get that feelings do not?', 'answers'),
                      ('Who keeps the promise on the bad morning?', 'whoever writes the numbers down')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in '
                 'ten words or fewer.',
          how='Then say the window sentence once more, in your own words.',
          example='The window has two walls.  —  true',
          bank=['two walls', 'the weakest hour', 'two questions', 'numbers '
                'get answers'],
          bank_head='What the reading said, in four lines',
          pics=['fridge', 'clock', 'counttriangle', 'tick'],
          pairs=[('Colder is always better for fridge medicines.',
                  'false — below two, some freeze and break'),
                 ('The cold chain is as strong as its weakest hour.', 'true'),
                 ('The maximum alone decides everything.',
                  'false — the hours matter too'),
                 ('The pharmacist decides by feeling.',
                  'false — by the maker’s published numbers'),
                 ('Written readings let the makers be asked real '
                  'questions.', 'true')])),
],

writing=[
 dict(title='The incident note', genre='incident note',
      rubric='Write the night as a six-line note: what happened, how you '
             'know, the readings, what was done, what went out, who '
             'decides.',
      how='Use Morning card 2 from speaking 6.3: the open door, the '
          'maximum of ten, the one bag that went out at nine.',
      fig=F.form_annotated('THE NOTE, LINE BY LINE', 'SIX LINES',
            [('What happened', 'past simple, with about where it is '
              'honest'),
             ('How we know', 'the witnesses: clocks, the door, the book'),
             ('The readings', 'all three numbers, the time, your name'),
             ('What was done', 'moved, labelled, reset after writing'),
             ('What went out', 'checked in the book — named if anything '
              'did'),
             ('Who decides', 'the responsible pharmacist, with this '
              'note')],
            callouts=[(2, 'numbers, time, name — the line they will '
                      'trust'),
                      (4, 'never hide the bag that went out')]),
      fig_cap='Six lines. The hard one is the honest fifth.',
      model=['What happened: the fridge door was left open overnight, '
             'from closing until about eight.',
             'How we know: the door stood open a hand wide when I '
             'opened up.',
             'The readings: now nine; minimum four; maximum ten. Written '
             'at eight, signed.',
             'What was done: stock moved to the back-up fridge, one '
             'shelf, labelled; thermometer reset after writing.',
             'What went out: one bag at nine, before the fridge was '
             'checked. Patient’s name is in the book.',
             'Who decides: the responsible pharmacist, with this note '
             'and the book.'],
      scaffold=['What happened:', 'How we know:', 'The readings:',
                'What was done:', 'What went out:', 'Who decides:'],
      checklist=['every verb in the past simple',
                 'about used where nobody saw',
                 'all three readings, with time and name',
                 'the bag that went out was written, not kept quiet']),
 dict(title='The shelf label and the door note', genre='notice',
      rubric='Write the two short notices: the label for the shelf, and '
             'the note for the fridge door.',
      how='Big letters, few words. A tired colleague must understand '
          'each one in three seconds.',
      fig=F.contrast('TWO NOTICES, TWO JOBS',
            'THE SHELF LABEL', ['DO NOT USE.',
                                'Warm night — waiting for the '
                                'pharmacist.',
                                'Ask Rosa or Samir.'],
            'THE DOOR NOTE', ['This fridge went off last night.',
                              'Readings written at eight.',
                              'Use the back-up fridge today.'],
            'stops a hand', 'redirects a habit'),
      fig_cap='The label stops a hand. The door note redirects a habit.',
      model=['DO NOT USE.',
             'Warm night — waiting for the pharmacist.',
             'Ask Rosa or Samir before touching this shelf.',
             'This fridge went off last night.',
             'Readings written at eight. Use the back-up fridge today.'],
      scaffold=['The label: the stop', 'The label: the reason',
                'The label: who to ask', 'The door: what happened',
                'The door: what to do instead'],
      checklist=['the stop came first, in big letters',
                 'each notice gives one reason',
                 'a name to ask is on the label',
                 'three seconds is enough to understand each one']),
 dict(title='The message to the pharmacist', genre='short message',
      rubric='Write the message you send the pharmacist at ten past '
             'eight, before they arrive.',
      how='Five sentences at most. Facts, times, and what waits for '
          'them. No guesses.',
      fig=F.step_sequence('THE MESSAGE, IN FOUR MOVES',
            ['What happened, with the time.',
             'The maximum — the one number they need first.',
             'What is done and safe: moved, labelled, nothing out.',
             'What waits for them: the readings, on the desk.'],
            note='Four moves, five sentences, no guesses.'),
      fig_cap='The message that lets a pharmacist plan the drive in.',
      model=['Morning. The fridge went off in the night — a power cut at '
             'about two.',
             'It is running again. The maximum reading was eleven.',
             'I moved the stock to the back-up fridge and labelled it.',
             'Nothing went out; I checked the book.',
             'All three readings are on your desk, with times and my '
             'name.'],
      scaffold=['What happened + time', 'The maximum', 'What is done',
                'What did not happen', 'What waits on the desk'],
      checklist=['the maximum appeared in the first two sentences',
                 'every fact had its time',
                 'no guess about whether the stock is fine',
                 'the message ends at the desk, not at a decision']),
],

review_intro='Five activities, one for each skill. None of them repeats a '
             'task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The wall card, rebuilt from memory',
   kind='order', rubric='Put the six steps of the wall card in order.',
   how='Then say which step people do too early, and what it costs.',
   example='Do not use anything yet.  —  1',
   bank=['the stop', 'the numbers', 'the reset', 'the move', 'the call',
         'the notes'],
   bank_head='The six steps these lines belong to',
   pics=['cross', 'form', 'fridge', 'phone'],
   pairs=[('Do not use anything from this fridge yet.', '1'),
          ('Write all three numbers, with the time.', '2'),
          ('Only then reset the thermometer.', '3'),
          ('Move the stock: one shelf, one label.', '4'),
          ('Tell the responsible pharmacist.', '5'),
          ('Keep your notes and sign them.', '6')],
   fig=F.step_sequence('THE MORNING, IN ORDER',
     ['Stop.', 'Write the numbers.', 'Reset after.', 'Move and label.',
      'Tell the pharmacist.', 'Keep the notes.'],
     stop_points=[2],
     note='The marked step is the one people do too early — and it takes away '
          'the night.'),
   fig_cap='Six steps, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These '
       'are not the questions you answered in part 5.',
   example='The old cut happened   a) last week   b) years ago   c) '
           'twice.   Answer: b',
   bank=['the shop', 'the driver', 'the Tuesday', 'the cost'],
   bank_head='The four small things to listen for this time',
   pics=['person', 'van', 'calendar', 'balance'],
   pairs=[('The old cut lasted   a) an hour   b) most of a night   c) two '
           'days', 'b'),
          ('The now said   a) four   b) eleven   c) two', 'a'),
          ('The street was dark — who said so?   a) the shop   b) the '
           'van driver   c) the police', 'b'),
          ('The stock was treated as   a) cold   b) new   c) warm', 'c')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'the little facts that carry it'],
      ['the reset rule', 'the day the reset happened'],
      ['the moral', 'what the pharmacist actually did']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The colleague who wants to stop the '
                              'alarm',
   rubric='A colleague says the alarm rings too often and wants it '
          'quieter. Answer with the old story.',
   how='Student B says: “That alarm went off twice this month for '
       'nothing. Let us turn it down.” Use Grace’s story. Three '
       'minutes, then swap.',
   model=[('Partner', 'That alarm went off twice this month for '
           'nothing.'),
          ('You', 'Twice for nothing — and once, one day, for '
           'everything.'),
          ('You', 'Years ago there was no alarm. The warm night stayed '
           'secret.'),
          ('You', 'The stock went out all week. Then it all had to be '
           'treated as warm.'),
          ('Partner', 'So we live with the noise?'),
          ('You', 'We answer the noise. Check, write, reset. Ten '
           'minutes.')],
   checklist=['the old story was used, not just a rule',
              'the cost of not knowing was named',
              'the answer was a routine, not a shrug',
              'the alarm stayed on'],
   fig=F.conversation('THE ALARM STAYS ON',
     dict(name='You', role='the one who remembers', skin='2', hair='black',
          style='short', tunic='teal'),
     dict(name='The colleague', role='tired of the noise', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'That alarm went off twice this month for nothing.'),
      ('L', 'Twice for nothing — and once, one day, for everything.'),
      ('L', 'Years ago the warm night stayed secret. It cost a lot.'),
      ('R', 'So we live with the noise?'),
      ('L', 'We answer it. Check, write, reset. Ten minutes.')],
     note='The story does the arguing; the routine does the living.'),
   fig_cap='The answer that keeps the alarm plugged in.'),
 dict(skill='writing', title='The same night, as a message to the '
                             'wholesaler',
   rubric='Write four sentences asking the wholesaler one thing: an '
          'early delivery of replacement stock, if the pharmacist says '
          'some is lost.',
   how='Not the incident note again. A different reader: they were not '
       'there, and they need only what matters to them.',
   model=['Good morning. Our medicines fridge failed in the night and '
          'some stock may be lost.',
          'The pharmacist decides this morning, shelf by shelf.',
          'If we order replacements by eleven, can they arrive '
          'tomorrow?',
          'I will confirm the list the moment the decision is made.'],
   scaffold=['What happened, in one line', 'Who decides, and when',
             'The one question', 'What you will send next'],
   checklist=['no readings, no drama — only what the reader needs',
              'the question is one sentence with a time in it',
              'nothing is ordered before the decision',
              'the follow-up is promised, with a condition'],
   fig=F.mini_table('ONE NIGHT, TWO READERS',
     ['The pharmacist’s note', 'The wholesaler’s message'],
     [['all three readings', 'no readings at all'],
      ['every time and name', 'one time: by eleven'],
      ['what was done', 'what may be needed'],
      ['the decision waits', 'the question waits on the decision']],
     highlight=[3]),
   fig_cap='Same night, two readers, two very different pages.'),
 dict(skill='reading', title='Fact or guess?',
   kind='sort', rubric='Write F for a fact from the night and G for a '
                       'guess.',
   columns=('F', 'G'),
   how='A fact has a witness: a clock, a reading, the book, your own '
       'eyes. Then rewrite one G line as an F line.',
   example='The till clock stopped at two.  —  F',
   bank=['a clock', 'a reading', 'the book', 'nobody'],
   bank_head='The witnesses a fact can have',
   pics=['clock', 'form', 'book', 'cross'],
   pairs=[('The till clock stopped at two.', 'F'),
          ('It was probably the storm.', 'G'),
          ('The maximum reading was eleven.', 'F'),
          ('The stock is surely fine; it was only a few hours.', 'G'),
          ('Nothing went out; the book was checked.', 'F'),
          ('Someone must have left the door open.', 'G')],
   fig=F.contrast('THE SAME NIGHT, TWICE',
     'GUESSES', ['Probably the storm.', 'Surely fine.', 'Someone must '
                 'have.'],
     'FACTS', ['The clocks stopped at two.', 'The maximum was eleven.',
               'The book shows nothing went out.'],
     'No witness; just comfort.', 'A witness for every line.'),
   fig_cap='Guesses comfort. Facts decide. Only one belongs in the '
           'note.'),
],

fluency=dict(
  title='The night, three times',
  rubric='Tell the whole night out loud, to three different partners.',
  how='Three minutes with the first partner, two with the second, one '
      'with the third. Say the same night every time. Nothing new goes '
      'in.',
  content=['The power went off at about two; the clocks stopped.',
           'The alarm rang in the empty shop.',
           'I found the fridge warm at eight.',
           'I wrote all three readings down, then reset.',
           'I moved the stock, one shelf, labelled.',
           'Nothing went out — the book says so. The pharmacist '
           'decides.'],
  words=['the fridge', 'the temperature', 'the power', 'the alarm',
         'to go off', 'the reading', 'to move', 'to label'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can tell a whole bad night from memory, in order, in the '
        'past simple — which is exactly what the pharmacist, the maker '
        'and the record will all ask you for.',
  ask='Which sentence lost its time word first when you spoke faster — '
      'and why is that the dangerous loss?',
  icons=['fridge', 'flash', 'form', 'tick']),

cases_intro='Three short cases from real mornings. Each one can be '
            'answered in more than one way. Work in threes. Say what you '
            'would do, and give a reason every time. The words you need '
            'are under each case.',
cases=[
 dict(tier='B', title='“It is cold now — can we just use them?”',
  situation=['Nine in the morning, a queue at the counter, and the '
             'warm-night stock sits labelled in the back-up fridge. A '
             'patient needs one of those medicines today.',
             'A colleague says: “The fridge is cold now. The pharmacist '
             'is in a meeting until noon. It was only a few hours. Can '
             'we just use one?”'],
  who=['Rosa Almeida'],
  facts=['The maximum reading was eleven, written and signed.',
         'The pharmacist decides, and is reachable by phone.',
         'The wholesaler can send stock today for an order before '
         'eleven.',
         'The patient is waiting now.'],
  question='What does Rosa do in the next ten minutes — and what does '
           'she not do?',
  questions=['Why does “cold now” change nothing?',
             'Who can be phoned, and with which numbers ready?',
             'What can the patient honestly be told, right now?'],
  words=['the reading', 'the label', 'to decide', 'the back-up fridge',
         'to phone'],
  language=[('Holding the label', ['Cold now does not change a warm '
                                   'night.',
                                   'The label waits for the pharmacist, '
                                   'not for the meeting to end.']),
            ('Acting anyway', ['I can phone the pharmacist now, with '
                               'the readings in front of me.',
                               'And I can ask the wholesaler about '
                               'today’s van at the same time.'])],
  how='In threes. Five minutes. One person writes Rosa’s two phone '
      'calls as one line each.',
  point='You can hold a label under pressure by replacing “wait” with '
        'two phone calls.',
  ask='Say the sentence to the patient out loud — the honest one that '
      'makes no promise.',
  note='The pressure is real and the answer is not “no”. It is “not '
       'this shelf — and here is what I am doing instead.”',
  icons=['fridge', 'phone', 'person', 'tick'],
  guidance=('Common practice', 'Quarantined cold-chain stock is not '
            'supplied until a pharmacist assesses the excursion',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The Sunday readings nobody wrote',
  situation=['The readings book has a gap: nobody wrote the '
             'fridge numbers on Sunday. The week sheet goes to the '
             'pharmacist on Friday.',
             'A colleague says: “Sunday was fine — the now was five on '
             'Monday morning. Just write five for Sunday and the sheet '
             'is clean.”'],
  who=['Grace Mensah'],
  facts=['The Sunday line is empty; Monday’s reading was five.',
         'A written number says: somebody checked. Nobody did.',
         'The minimum and maximum on Monday covered the whole '
         'weekend.',
         'The sheet is signed at the bottom by whoever fills it.'],
  question='What does Grace write on the Sunday line, and why?',
  questions=['What does a filled-in five actually say?',
             'What do Monday’s minimum and maximum honestly cover?',
             'Which is worse on a sheet: a gap, or a guess?'],
  words=['the reading', 'the gap', 'to sign', 'honest', 'the maximum'],
  language=[('Refusing the tidy lie', ['A written five says somebody '
                                       'checked on Sunday. Nobody '
                                       'did.',
                                       'The gap is true. The five '
                                       'would be a story.']),
            ('Writing it well', ['Write: not checked — covered by '
                                 'Monday’s minimum and maximum.',
                                 'And sign it. An honest gap can be '
                                 'signed.'])],
  how='In threes. Five minutes. Write the Sunday line exactly as Grace '
      'would write it.',
  point='You can leave an honest gap on a sheet — and make it carry '
        'real information anyway.',
  ask='Say why Unit 4’s empty story line and this empty Sunday line '
      'are the same rule.',
  note='This is Unit 4 again, wearing Sunday’s clothes: no stories at '
       'the shelf, no stories on the sheet.',
  icons=['form', 'calendar', 'pen', 'tick']),
 dict(tier='C', title='The alarm that cried too often',
  situation=['The new fridge alarm rang four times last month. Twice '
             'the door was just shut too slowly. Once it was a '
             'minute of defrost. Once nobody found a reason.',
             'Now when it rings, people look up, say “that thing '
             'again”, and finish serving first. Yesterday it rang for '
             'six minutes before somebody walked over.'],
  who=['Samir Haddad', 'Rosa Almeida'],
  facts=['Four rings last month; one had no found reason.',
         'The team now answers slowly, or not at all.',
         'The alarm settings can be changed by the engineer.',
         'Grace’s old story happened before there was any alarm.'],
  question='What should change: the alarm, the people, or both — and '
           'who decides?',
  questions=['What did the slow answers already cost yesterday?',
             'Which of the four rings needs another look, and why?',
             'What is a fair rule for “the alarm rings while you are '
             'serving”?'],
  words=['the alarm', 'to go off', 'to answer', 'the reason', 'to '
         'change'],
  language=[('Naming the real problem', ['The alarm is not the problem. '
                                         'The slow walk is.',
                                         'One ring last month still '
                                         'has no reason. That one '
                                         'matters.']),
            ('Making a rule', ['Whoever is free answers within one '
                               'minute: look, note, come back.',
                               'If the settings ring false, the '
                               'engineer changes them — the team does '
                               'not turn them off.'])],
  how='In threes. Five minutes. Agree one team rule of one sentence, '
      'and say who talks to the engineer.',
  point='You can fix alarm tiredness without silencing the alarm: '
        'answer fast, note every ring, change through the engineer.',
  ask='Say your one-sentence team rule out loud, at counter speed.',
  note='An alarm nobody answers is the old story waiting to happen '
       'again — with a witness this time.',
  icons=['flash', 'clock', 'person', 'speech']),
],

end_fig_title='THE NIGHT, IN ONE PICTURE',
end_fig_steps=['The power went off at about two; the clocks stopped.',
               'The alarm rang in the empty shop.',
               'The morning found the fridge warm — and stopped.',
               'The readings were written first: now, minimum, maximum.',
               'The stock moved to one labelled shelf: DO NOT USE.',
               'The pharmacist decided, with the numbers on the desk.'],
end_fig_note='Six lines. If you only remember one, remember: write '
             'first, reset after.',
end_fig_cap='The whole of Unit 5 on one page.',

p1_recap=['You have met the fridge’s parts and the two numbers that '
          'remember the night.',
          'You have met the first rule of the bad morning: do nothing '
          'before you know.'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['fridge', 'flash', 'form', 'clock'],
p2_recap=['Eight terms you can now use: the fridge, the temperature, the '
          'power, the alarm, to go off, the reading, to move, to label.',
          'Ten sentences that carry a bad night from the door to the '
          'note.',
          'One order to keep: write first, reset after.'],
p2_ask='Which three of the eight terms would you need on the phone to '
       'the pharmacist?',
p3_recap=['You have gone from knowing a term when you see it to using it '
          'yourself.',
          'Every term in this part comes back in the listening, so say '
          'them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['fridge', 'flash', 'van', 'pen'],
p4_recap=['Was and were for the state; went, found, rang for the '
          'changes; -ed for the regulars; did not + verb for what never '
          'happened.',
          'First, then, after that — the order words that keep a story '
          'from becoming a guess.'],
p4_ask='Tell last Saturday in four past-simple sentences, in order.',
p10_recap=['You can tell a bad night in order, write it as a note, and '
           'hold a label under pressure.',
           'You can read the two numbers, and you know why the reset '
           'waits.',
           'Unit 6 brings the register that must balance — the writing '
           'gets more careful, and the honest habits come with us.'],
p10_ask='Tell the person next to you the whole night from memory, '
        'ending at the pharmacist’s desk.',
)

for _i, _pt in enumerate([
    'You now know the morning call: what happened, the numbers, what '
    'was done, what waits.',
    'You now know the three numbers and the one rule: write first, '
    'reset after.',
    'You now know what not-knowing costs — and why the boring numbers '
    'are the cheap ones.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which number did Samir ask for, and what '\
                           'did he say was his job?'
U['listening'][1]['ask'] = 'Why can the now lie, and what tells the '\
                           'truth instead?'
U['listening'][2]['ask'] = 'What was lost on the Tuesday, and what did '\
                           'it cost?'

for _i, _pt in enumerate([
    'You can tell the whole night in six ordered sentences, hands '
    'free.',
    'You can turn a rule into a reason a new colleague will remember.',
    'You can run the whole morning on the phone, and end it at the '
    'hand-over.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The wall card is an order of steps, and the order is the lesson: '
    'stop, write, reset after.',
    'A good incident note is all facts, each with its witness — and it '
    'never does the deciding.',
    'Two and eight is a promise kept hour by hour — and the written '
    'numbers are how the promise is checked.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'An incident note is six lines of facts, and the honest fifth line '
    'is the one that shows the writer is honest.',
    'A notice works in three seconds or it does not work at all.',
    'A message to the pharmacist leads with the maximum and ends at '
    'the desk, not at a decision.']):
    U['writing'][_i]['point'] = _pt
