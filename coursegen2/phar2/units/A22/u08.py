# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=8,
level='A2.2',
allow=['apologise', 'apology', 'complaint', 'complaints', 'mystery',
       'arithmetic', 'blame', 'noon'],
title='A Patient Who Comes Back Angry',
strap='CEFR A2.2  ·  Grammar: I will, I can, let me — offers and '
      'promises  ·  Putting a complaint right, and writing it down',
threads={'domain': ['the complaint', 'the book', 'the follow-up'],
         'function': ['saying sorry well', 'offering now', 'promising '
                      'with a time']},
can_do=['hear a complaint to the end and thank the person for it',
        'say sorry for the right thing, in plain words',
        'offer with I can and let me; promise with I will and a time',
        'write the complaint in the book: facts, times, the promise',
        'keep the promise with a follow-up call, on time'],
recycles='Unit 5’s honest times and Unit 7’s team voice. A complaint '
         'is the team being tested by somebody it let down.',
prepares='Unit 9, the near miss. Some complaints are near misses that '
         'walked in through the front door.',

warm=['A patient comes back unhappy about their visit. What do they '
      'want first: the fix, or to be heard?',
      'Think of a time you complained about a service. What made it '
      'better? What made it worse?',
      'What is the difference between “sorry you feel that way” and '
      '“sorry we kept you waiting”?'],
warm_fig=F.mini_table('A COMPLAINT, PUT RIGHT',
    ['Step', 'What happens'],
    [['the hearing', 'they tell it; you listen to the end'],
     ['the sorry', 'for the right thing, in plain words'],
     ['the facts', 'what really happened, checked in the book'],
     ['the offer', 'what you can do, starting now'],
     ['the promise', 'one thing, with a time — then kept']],
    highlight=[1]),
warm_fig_cap='Five steps. The sorry names a thing, and the promise '
             'carries a time.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE VISIT',
    [('to hear','person'),('sorry','speech'),('the fix','tick'),
     ('the book','book'),('the promise','clock')], cols=5,
    note='Five words. You will put a whole complaint right with them '
         'by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of putting a complaint right: '
             'the hearing, the sorry, the facts, the offer, and the '
             'promise with a time.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 8',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the complaint', pos='noun', thread='domain',
      definition='the thing the patient says went wrong',
      example='A complaint is free information about your own shop.',
      collocation='make a complaint  ·  hear a complaint',
      recycle=[8, 9, 10]),
 dict(term='the wait', pos='noun', thread='domain',
      definition='the time the patient stood, or came back for '
                 'nothing',
      example='The wait is often the real complaint, under the loud '
              'one.',
      collocation='a long wait  ·  sorry for the wait',
      recycle=[8, 9, 10]),
 dict(term='the mix-up', pos='noun', thread='domain',
      definition='when two things were swapped or confused',
      example='A mix-up with the bags is rare, and it is always ours '
              'to sort.',
      collocation='a mix-up with the bags  ·  sort out a mix-up',
      recycle=[8, 9, 10]),
 dict(term='the fix', pos='noun', thread='domain',
      definition='the thing that puts it right',
      example='Name the fix and the time: I will phone you by four.',
      collocation='a quick fix  ·  the real fix', recycle=[8, 9, 10]),
 dict(term='to hear', pos='verb', thread='function',
      definition='to let them finish, with your eyes on them',
      example='First we hear it, all of it. The fix can wait one '
              'minute.',
      collocation='hear it to the end  ·  thank you for telling us',
      recycle=[8, 9, 10]),
 dict(term='to apologise', pos='verb', thread='function',
      definition='to say sorry for the right thing',
      example='Apologise for what happened, not for how they feel.',
      collocation='apologise for the wait  ·  apologise plainly',
      recycle=[8, 9, 10]),
 dict(term='to offer', pos='verb', thread='function',
      definition='to say what you can do, starting now',
      example='I can check the book right now, and let me call the '
              'wholesaler.',
      collocation='offer a fix  ·  offer to check', recycle=[8, 9, 10]),
 dict(term='to promise', pos='verb', thread='function',
      definition='to say what will happen, with a time',
      example='Promise one thing you can really do: I will phone you '
              'by four.',
      collocation='promise a time  ·  keep a promise',
      recycle=[8, 9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the complaints book', definition='where every complaint is '
      'written, with its times',
      example='The complaints book turns a bad visit into a lesson.'),
 dict(term='the follow-up', definition='the call or note that keeps '
      'the promise',
      example='The follow-up is the promise, kept. Write it down or '
              'lose it.'),
 dict(term='the real complaint', definition='the quiet thing under the '
      'loud thing',
      example='The real complaint is often the wait, or the worry.'),
 dict(term='the empty sorry', definition='a sorry with no thing in it',
      example='“Sorry you feel that way” is an empty sorry; it helps '
              'nobody.'),
 dict(term='the big promise', definition='the promise you cannot keep',
      example='A big promise buys one quiet minute and costs a month '
              'of trust.'),
 dict(term='the hand-over', definition='when the pharmacist takes the '
      'complaint',
      example='Three complaints go straight to the pharmacist: '
              'medicines, money, mix-ups.'),
 dict(term='the refund', definition='money given back — the '
      'pharmacist’s call',
      example='A refund is the pharmacist’s offer, never a counter '
              'promise.'),
 dict(term='the thank-you at the end', definition='what a well-handled '
      'complaint often earns',
      example='A complaint handled well often ends with a thank-you. '
              'Aim for that.'),
 dict(term='to put it right', definition='the whole job, in four '
      'words',
      example='We cannot un-happen it; we can put it right.'),
 dict(term='the pattern', definition='what the book shows when '
      'complaints repeat',
      example='One complaint is a day; three alike are a pattern.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a complaint from the counter '
               'to the kept promise.',
phrases=[
 ('Hearing it',
  ['I am listening. Please tell me everything.',
   'Thank you for coming back and telling us.']),
 ('Saying sorry well',
  ['I am sorry we kept you waiting so long.',
   'I am sorry — the bag was not ready when we said it would be.']),
 ('Offering',
  ['I can check the book right now.',
   'Let me get the pharmacist for you — one minute, no more.']),
 ('Promising',
  ['I will phone you by four today.',
   'I will not promise what I cannot do. This I can do, and I '
   'will.']),
 ('Writing it down',
  ['Your visit is in the book now, with the times.',
   'We read that book every week. It changes how we work.']),
],
phrase_note='I can and let me offer now. I will promises later — and a '
            'promise needs a time. Sorry needs a thing: for the wait, '
            'for the bag.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the complaint table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the complaint', 'the thing the patient says went wrong'),
         ('the wait', 'the time they stood, or came back for nothing'),
         ('the fix', 'the thing that puts it right'),
         ('to hear', 'to let them finish, with your eyes on them'),
         ('to apologise', 'to say sorry for the right thing'),
         ('to promise', 'to say what will happen, with a time')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='A complaint is free information about your own shop.',
      how='The eight terms are on the preview page.',
      pairs=[('A ____________ is free information about your own '
              'shop.', 'complaint'),
             ('The ____________ is often the real complaint, under '
              'the loud one.', 'wait'),
             ('A ____________ with the bags is always ours to sort.',
              'mix-up'),
             ('Name the ____________ and the time.', 'fix'),
             ('First we ____________ it, all of it.', 'hear'),
             ('____________ for what happened, not for how they '
              'feel.', 'Apologise'),
             ('I can check now — that is how we ____________.',
              'offer'),
             ('____________ one thing you can really do.', 'Promise')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='to hear / to apologise / to offer / the wait  —  the '
              'wait is a thing, not something you do',
      bank=['something you do', 'a thing that went wrong', 'a thing '
            'you give or keep', 'a place to write'],
      bank_head='The four groups these words fall into',
      pics=['person', 'cross', 'tick', 'book'],
      pairs=[('to hear / to apologise / to offer / the wait',
              'the wait'),
             ('the wait / the mix-up / the complaint / to promise',
              'to promise'),
             ('the fix / the offer / the promise / the book',
              'the book'),
             ('sorry / the apology / the thank-you / the wholesaler',
              'the wholesaler'),
             ('the follow-up / the promise / the call / the mix-up',
              'the mix-up')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='sorry for the wait',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('sorry for the ____________', 'wait'),
             ('sort out a ____________', 'mix-up'),
             ('keep a ____________', 'promise'),
             ('hear it to the ____________', 'end'),
             ('offer a ____________', 'fix'),
             ('make a ____________', 'complaint')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Start the hearing.  (I am listening. Please tell me '
              'everything.)',
      how='Use the sentences from the preview page. Then say two of '
          'them as they would sound in your own pharmacy.',
      pairs=[('Start the hearing.',
              'I am listening. Please tell me everything.'),
             ('Say sorry for a wait.',
              'I am sorry we kept you waiting so long.'),
             ('Offer to check.',
              'I can check the book right now.'),
             ('Offer the pharmacist.',
              'Let me get the pharmacist for you — one minute, no '
              'more.'),
             ('Make a promise with a time.',
              'I will phone you by four today.'),
             ('Close the visit.',
              'Thank you for coming back and telling us.')]),
],

g_point='I will, I can, let me — offers and promises',
g_source='the offering and promising sentences on the preview page',
g_rule=['I can says what is possible right now: I can check the '
        'book.',
        'Let me offers to do it, politely and at once: let me look; '
        'let me get the pharmacist.',
        'I will promises — and a promise needs a time: I will phone '
        'you by four.',
        'I will not closes a door honestly: I will not promise what I '
        'cannot do.',
        'The short form sounds warmer at the counter: I’ll check; '
        'I’ll call you. Write the full form; say the short one.'],
g_mnemonic_title='THREE KEYS TO THE FIX',
g_mnemonic=[('I can …', 'what is possible, now',
             'I can check the book right now.', 'tick'),
            ('let me …', 'the polite offer, at once',
             'Let me get the pharmacist.', 'person'),
            ('I will …', 'the promise — with a time',
             'I will phone you by four.', 'clock'),
            ('I will not …', 'the honest closed door',
             'I will not promise what I cannot do.', 'cross')],
g_mnemonic_cap='Possible, offered, promised, refused: four shapes '
               'carry the whole fix.',
g_mnemonic_note='If you only learn one rule, learn this: a promise '
                'without a time is only a wish.',
g_fig=('TWO WAYS TO ANSWER A COMPLAINT', 'THE EMPTY WAY',
       ['Sorry you feel that way.', 'These things happen.',
        'Somebody will look into it.', 'It will all be fine.'],
       'THE FULL WAY',
       ['I am sorry we kept you waiting.',
        'Let me check the book right now.',
        'I can see what happened here.',
        'I will phone you by four today.'],
       'no thing, no name, no time',
       'a thing, a doer, and a time'),
g_fig_cap='The left column helps nobody. The right column has hands '
          'and a clock.',
g_tasks=[
 dict(kind='gap', rubric='Write I can, let me, I will or I will not.',
      example='I can check the book right now.',
      pairs=[('____________ check the book right now.', 'I can'),
             ('____________ get the pharmacist for you.', 'Let me'),
             ('____________ phone you by four today.', 'I will'),
             ('____________ promise what I cannot do.', 'I will not'),
             ('____________ look at the book — one minute.', 'Let me'),
             ('____________ hold the bag here until Friday.', 'I can')]),
 dict(kind='short', rubric='Fix the empty answer. Give it a thing, a '
                           'doer and a time.',
      example='Somebody will look into it.  →  I will check this '
              'myself and phone you by four.',
      pairs=[('Somebody will look into it.',
              'I will check this myself and phone you by four.'),
             ('Sorry you feel that way.',
              'I am sorry we kept you waiting so long.'),
             ('These things happen.',
              'This was our mix-up, and I am sorry.'),
             ('It will all be fine.',
              'I can sort this now; let me start with the book.'),
             ('We will see what we can do.',
              'I can do two things today — and I will do both.'),
             ('Come back some time next week.',
              'I will phone you by Tuesday morning.')]),
 dict(kind='short', rubric='Answer from the complaint table at the '
                           'start of this unit.',
      example='What happens in the hearing?  (they tell it; you '
              'listen to the end)',
      pairs=[('What happens in the hearing?',
              'they tell it; you listen to the end'),
             ('What does the sorry need?',
              'the right thing, in plain words'),
             ('Where are the facts checked?', 'in the book'),
             ('What is the offer?', 'what you can do, starting now'),
             ('What does the promise need?',
              'one thing, with a time — then kept'),
             ('Which step comes first?', 'the hearing')]),
 dict(kind='gap', rubric='One word is wrong or missing in each line. '
                         'Write the right sentence.',
      example='I will phone you by four. — correct',
      pairs=[('I will to phone you by four.',
              'I will phone you by four.'),
             ('Let me to get the pharmacist.',
              'Let me get the pharmacist.'),
             ('I can checking the book right now.',
              'I can check the book right now.'),
             ('I will phone you.  (add the missing part)',
              'I will phone you by four.'),
             ('Sorry for that you waited.', 'Sorry for the wait.'),
             ('I not will promise that.', 'I will not promise '
              'that.')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the '
             'task after. The transcripts are at the back of this '
             'book, but do not read them first.',
listening=[
 dict(title='The visit, talked through afterwards', genre='debrief '
            'dialogue',
      what='Grace and Tarek going over a hard visit, an hour later',
      speakers=['Grace Mensah', 'Tarek Aziz'],
      conv_lines=[('L', 'That was a hard visit. Walk me through '
                        'it.'),
                  ('R', 'She came back about her bag. It was not '
                        'ready. Again.'),
                  ('L', 'And what did you do first?'),
                  ('R', 'Nothing. I listened to the end.'),
                  ('L', 'Good. That is the whole first step.'),
                  ('R', 'Then I said sorry — for the second trip.')],
      conv_note='Six turns: a hard visit, reviewed calmly after.',
      conv_cap='The debrief: where a hard visit becomes a lesson.',
      fig=F.step_sequence('THE DEBRIEF, MOVE BY MOVE',
            ['What happened: the bag, not ready, twice.',
             'What came first: the hearing, to the end.',
             'The sorry: for the second trip, by name.',
             'The offer and the promise: book checked, call by '
             'four.',
             'What goes in the book: facts, times, the promise.'],
            note='Five moves. Listen for what the sorry was for, '
                 'exactly.'),
      fig_cap='The shape of the debrief, before you hear it.',
      script=[('Grace', 'That was a hard visit. You did it well.'),
              ('Grace', 'Walk me through it.'),
              ('Tarek', 'She came back about her bag. We told her noon.'),
              ('Tarek', 'It was not ready.'),
              ('Grace', 'The second time this week for her?'),
              ('Tarek', 'The second time. That was the real '
               'problem.'),
              ('Grace', 'What did you do first?'),
              ('Tarek', 'Nothing. I let her tell it, all of it.'),
              ('Grace', 'How long did that take?'),
              ('Tarek', 'It felt like an hour. It was about a '
               'minute.'),
              ('Grace', 'It always is. And then?'),
              ('Tarek', 'I said sorry for the second trip. Not a general sorry.'),
              ('Tarek', 'That one.'),
              ('Grace', 'Why that one?'),
              ('Tarek', 'Because that was the thing.'),
              ('Tarek', 'The bag was late, but the trip was the hurt.'),
              ('Grace', 'Then the offer?'),
              ('Tarek', 'I said: I can check the book right now.'),
              ('Tarek', 'And I did, in front of her.'),
              ('Grace', 'What did the book show?'),
              ('Tarek', 'Our mix-up. The order went in a day late. '
               'Ours, not hers.'),
              ('Grace', 'And you told her that?'),
              ('Tarek', 'Yes. People forgive a mistake faster than '
               'a mystery.'),
              ('Grace', 'The promise?'),
              ('Tarek', 'One thing: I will phone you by four, when '
               'the van comes.'),
              ('Grace', 'Can you keep it?'),
              ('Tarek', 'The van comes at three. So yes.'),
              ('Tarek', 'I wrote the call on my card.'),
              ('Grace', 'And the book?'),
              ('Tarek', 'Her visit is in it: facts, times, and the promise.'),
              ('Tarek', 'Samir reads it Friday.'),
              ('Grace', 'Then you did the whole job.'),
              ('Grace', 'One more thing: how did it end?'),
              ('Tarek', 'She said thank you. Which surprised me.'),
              ('Grace', 'It should not.'),
              ('Grace', 'A complaint put right often ends better than a normal visit.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what comes first in a '
                 'hard visit.',
          how='Think of the warm-up. Decide, then listen.',
          example='First you   a) explain   b) hear it to the end   '
                  'c) promise.   Answer: b',
          bank=['the hearing', 'the sorry', 'the book', 'the '
                'promise'],
          bank_head='The four parts of the visit',
          pics=['person', 'speech', 'book', 'clock'],
          pairs=[('The real problem was   a) the bag   b) the '
                  'second trip   c) the price', 'b'),
                 ('The sorry was   a) general   b) for the second '
                  'trip   c) skipped', 'b'),
                 ('The promise was safe because   a) the van comes '
                  'at three   b) he hoped so   c) Grace said so',
                  'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='That was a hard visit.',
               pairs=[('It felt like an hour. It was about a '
                       '____________.', 'minute'),
                      ('The bag was late, but the trip was the '
                       '____________.', 'hurt'),
                      ('And I did, in front of ____________.', 'her'),
                      ('People forgive a mistake faster than a '
                       '____________.', 'mystery'),
                      ('I wrote the call on my ____________.',
                       'card'),
                      ('She said thank you. Which ____________ me.',
                       'surprised')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What was the real problem?  (the second '
                       'trip)',
               pairs=[('What was the real problem?',
                       'the second trip — not the bag'),
                      ('What did Tarek do first?',
                       'nothing — he let her tell it all'),
                      ('What was the sorry for?',
                       'the second trip, by name'),
                      ('Why was the promise safe?',
                       'the van comes at three; the call was by '
                       'four'),
                      ('How did the visit end?',
                       'with a thank-you')])),
 dict(title='The book that gets read', genre='explaining dialogue',
      what='Samir showing Tarek the complaints book, and what it is '
           'for',
      speakers=['Samir Haddad', 'Tarek Aziz'],
      conv_lines=[('L', 'This book is not for blame. It is for '
                        'patterns.'),
                  ('R', 'Patterns?'),
                  ('L', 'One complaint is a day. Three alike are a '
                        'pattern.'),
                  ('R', 'And then?'),
                  ('L', 'Then we change how we work, not who we '
                        'blame.'),
                  ('R', 'So the book is on our side.')],
      conv_cap='The complaints book, explained as a tool, not a '
               'threat.',
      fig=F.mini_table('ONE LINE OF THE COMPLAINTS BOOK',
            ['Part', 'What it holds'],
            [['the date and time', 'when they came, when it '
              'happened'],
             ['the facts', 'what went wrong, in plain words'],
             ['the sorry and the offer', 'what was said and done'],
             ['the promise', 'what was promised, and by when'],
             ['the follow-up', 'kept? — ticked when done']],
            highlight=[4]),
      fig_cap='Five parts of one line. The last box is the one that '
              'builds trust.',
      script=[('Samir', 'You wrote your first line in the complaints book today.'),
              ('Samir', 'Let me show you what happens to it.'),
              ('Tarek', 'I thought it just... stayed there.'),
              ('Samir', 'No. I read this book every Friday, line '
               'by line.'),
              ('Tarek', 'Looking for what?'),
              ('Samir', 'Patterns. One complaint is a day. Three '
               'alike are a pattern.'),
              ('Tarek', 'Like three late bags?'),
              ('Samir', 'Exactly like that. Look — here, last month.'),
              ('Samir', 'Three late bags in two weeks.'),
              ('Tarek', 'What did you do?'),
              ('Samir', 'We moved the order time one hour earlier. '
               'The late bags stopped.'),
              ('Tarek', 'So the book changed how we work.'),
              ('Samir', 'That is its whole job. It is not for blame.'),
              ('Samir', 'Nobody is written up in it — things are.'),
              ('Tarek', 'Things?'),
              ('Samir', 'The late order. The missing phone call. The unclear label.'),
              ('Samir', 'Things we can change.'),
              ('Tarek', 'And the last box? The tick?'),
              ('Samir', 'The follow-up. The promise, kept. That '
               'box must never stay empty.'),
              ('Tarek', 'Why is it the big one?'),
              ('Samir', 'Because the patient is waiting by a phone.'),
              ('Samir', 'An empty box is a person we forgot twice.'),
              ('Tarek', 'Twice?'),
              ('Samir', 'Once with the bag. Once with the call.'),
              ('Samir', 'The second one is worse.'),
              ('Tarek', 'Because the call was a promise.'),
              ('Samir', 'Yes. Mistakes happen to every shop. '
               'Broken promises are chosen.'),
              ('Tarek', 'So my four o’clock call...'),
              ('Samir', 'Is the most important thing you do today.'),
              ('Samir', 'The van comes at three. Be by the phone at four.'),
              ('Tarek', 'I will. It is on my card and in the '
               'book.'),
              ('Samir', 'Then she will trust us more after the mistake than before it.'),
              ('Samir', 'That is the strange arithmetic of complaints.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the book is for.',
          how='Use the one-line table. Decide, then listen.',
          example='The book is for   a) blame   b) patterns   '
                  'c) decoration.   Answer: b',
          bank=['the pattern', 'the change', 'the tick', 'the '
                'promise'],
          bank_head='The four ideas of the book',
          pics=['book', 'send', 'tick', 'clock'],
          pairs=[('Three alike are   a) bad luck   b) a pattern   '
                  'c) a secret', 'b'),
                 ('Nobody is written up in the book —   '
                  'a) names are   b) things are   c) nothing is',
                  'b'),
                 ('The box that must never stay empty is   a) the '
                  'date   b) the facts   c) the follow-up', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='I read this book every Friday.',
               pairs=[('Three alike are a ____________.', 'pattern'),
                      ('We moved the order time one hour '
                       '____________.', 'earlier'),
                      ('Nobody is written up in it — ____________ '
                       'are.', 'things'),
                      ('An empty box is a person we forgot '
                       '____________.', 'twice'),
                      ('Broken promises are ____________.',
                       'chosen'),
                      ('That is the strange ____________ of '
                       'complaints.', 'arithmetic')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='When is the book read?  (every Friday)',
               pairs=[('When is the book read?',
                       'every Friday, line by line'),
                      ('What did the three late bags lead to?',
                       'the order time moved one hour earlier'),
                      ('What is written up in the book?',
                       'things, not people'),
                      ('Why must the last box never stay empty?',
                       'a person is waiting by a phone'),
                      ('What is chosen, not accidental?',
                       'broken promises')])),
 dict(title='The call at four o’clock', genre='phone call',
      what='Tarek keeping the promise, on time, with the news',
      speakers=['Tarek Aziz', 'Rosa Almeida'],
      conv_lines=[('L', 'Good afternoon — Tarek here, from the '
                        'pharmacy.'),
                  ('R', 'Oh! You really called.'),
                  ('L', 'I said four o’clock. It is four '
                        'o’clock.'),
                  ('R', 'And my bag?'),
                  ('L', 'Here, ready, checked by the pharmacist '
                        'himself.'),
                  ('R', 'Thank you. Truly.')],
      conv_cap='The promise, kept to the minute. Rosa plays the '
               'patient for the practice call.',
      fig=F.step_sequence('THE FOLLOW-UP CALL, MOVE BY MOVE',
            ['Who you are, and why you are calling.',
             'The promise, remembered out loud: I said four.',
             'The news, plainly: ready, or not yet — with the new '
             'time.',
             'One kind extra: we will hold it until Friday.',
             'The tick in the book, the moment you hang up.'],
            stop_points=[2],
            note='The marked move is the hard one: when the news is '
                 'not ready yet, the call still happens.'),
      fig_cap='Five moves. The call happens at four even when the '
              'news is bad.',
      script=[('Tarek', 'Rosa — can we practise the call once? You be her.'),
              ('Rosa', 'Go on then. Ring ring.'),
              ('Tarek', 'Good afternoon, this is Tarek from the pharmacy.'),
              ('Tarek', 'I promised to call by four.'),
              ('Rosa', 'Oh. You really called.'),
              ('Tarek', 'I said four o’clock, and it is four o’clock.'),
              ('Tarek', 'I have good news.'),
              ('Rosa', 'My bag is ready?'),
              ('Tarek', 'Ready and checked. We will hold it for '
               'you until Friday evening.'),
              ('Rosa', 'And if I cannot come before Friday?'),
              ('Tarek', 'Then call us, and we will hold it longer.'),
              ('Tarek', 'It will not go anywhere.'),
              ('Rosa', 'Good. Now stop — let me teach you '
               'something.'),
              ('Tarek', 'I knew there was a catch.'),
              ('Rosa', 'Make the same call, but this time the van was late.'),
              ('Rosa', 'The bag is NOT ready.'),
              ('Tarek', 'Then I would wait until it arrives and '
               'call then.'),
              ('Rosa', 'No. That is the one mistake.'),
              ('Rosa', 'The call happens at four, whatever the news.'),
              ('Tarek', 'Even with bad news?'),
              ('Rosa', 'Above all with bad news. Try it.'),
              ('Tarek', 'Good afternoon, Tarek from the pharmacy.'),
              ('Tarek', 'I promised to call by four, so I am calling.'),
              ('Rosa', 'But is my bag there?'),
              ('Tarek', 'Not yet — the van is late. I am sorry.'),
              ('Tarek', 'It should come by five.'),
              ('Tarek', 'I will call you the moment it does.'),
              ('Rosa', 'Hm. I am not happy. But I believe you.'),
              ('Tarek', 'That is the point, is it not?'),
              ('Tarek', 'The call keeps the promise even when the van breaks it.'),
              ('Rosa', 'That is exactly the point.'),
              ('Rosa', 'A kept call with bad news beats a missed one with good.'),
              ('Tarek', 'Now I make the real one.'),
              ('Rosa', 'Now you make the real one. It is one '
               'minute to four.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose when the call happens.',
          how='Look at the five-move figure. Decide, then listen.',
          example='The call happens   a) when the bag is ready   '
                  'b) at four, whatever the news   c) next day.   '
                  'Answer: b',
          bank=['the time', 'the news', 'the extra', 'the tick'],
          bank_head='The four parts of the call',
          pics=['clock', 'speech', 'tick', 'book'],
          pairs=[('The call opens with   a) the news   b) who you '
                  'are and the promise   c) the weather', 'b'),
                 ('With bad news, the call   a) waits   b) still '
                  'happens at four   c) is skipped', 'b'),
                 ('A kept call with bad news   a) beats a missed '
                  'call with good news   b) is worse   c) is '
                  'rude', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='I promised to call by four.',
               pairs=[('I said four o’clock, and it is four '
                       '____________.', 'o’clock'),
                      ('We will hold it for you until Friday '
                       '____________.', 'evening'),
                      ('The call happens at four, whatever the '
                       '____________.', 'news'),
                      ('Above all with ____________ news.', 'bad'),
                      ('I will call you again the moment it '
                       '____________.', 'does'),
                      ('It is one minute to ____________.', 'four')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='When does the call happen?  (at four, '
                       'whatever the news)',
               pairs=[('When does the call happen?',
                       'at four, whatever the news'),
                      ('What is the one mistake?',
                       'waiting for good news before calling'),
                      ('What was the kind extra?',
                       'we will hold it until Friday evening'),
                      ('What did the bad-news call earn?',
                       'I am not happy — but I believe you'),
                      ('What beats a missed call with good news?',
                       'a kept call with bad news')])),
],

speaking=[
 dict(title='The visit, run whole', genre='scripted model',
      rubric='Run the five steps with a partner: the hearing, the '
             'sorry, the check, the offer, the promise.',
      how='Work in pairs. Your partner reads the patient card '
          'calmly — this is practice for the words, not the noise. '
          'Then swap.',
      model=[('Patient', 'This is my second trip today. The bag was '
              'not ready at noon.'),
             ('You', 'I am listening. Please tell me everything.'),
             ('Patient', 'That is everything. Two trips. One '
              'bag.'),
             ('You', 'I am sorry we made you come back. Let me '
              'check the book right now.'),
             ('You', 'I see it — the order went in late. That was '
              'our mix-up.'),
             ('You', 'The van comes at three. I will phone you by '
              'four today.')],
      conv=['Rosa Almeida', 'Tarek Aziz'],
      conv_lines=[('R', 'Second trip today. No bag at noon.'),
                  ('L', 'I am listening. Please tell me '
                        'everything.'),
                  ('L', 'I am sorry we made you come back.'),
                  ('R', 'And now?')],
      frame=[['Change this', 'To this'],
             ['the bag', 'the thing in your own story'],
             ['noon', 'the time you said'],
             ['by four', 'a time you can really keep'],
             ['the van comes at three', 'the fact that makes your '
              'promise safe']],
      fig=F.phrase_box('THE FIVE STEPS, AS WORDS', [
          ('The hearing', ['I am listening. Please tell me '
                           'everything.']),
          ('The sorry', ['I am sorry we made you come back.']),
          ('The check', ['Let me check the book right now.']),
          ('The truth', ['That was our mix-up.']),
          ('The promise', ['I will phone you by four today.'])]),
      fig_cap='A whole visit in five spoken steps.',
      checklist=['nobody was stopped before the end',
                 'the sorry named a thing',
                 'the book was checked in front of them',
                 'the promise carried a time you can keep']),
 dict(title='The sorry, said three ways', genre='register shift',
      rubric='Say sorry for the same mix-up three ways: to the '
             'patient, to the pharmacist, and in the book.',
      how='Same facts each time; different words for different '
          'ears. Your partner says which version fits which '
          'listener.',
      model=[('To the patient', 'I am sorry we made you come back. '
              'That was our mix-up, and here is what I will do.'),
             ('To the pharmacist', 'My mix-up — I put the order in '
              'a day late. She made two trips. I have promised a '
              'call by four.'),
             ('In the book', 'Order entered one day late (ours). '
              'Patient made two trips. Apologised; promised call '
              'by 16:00; van due 15:00.')],
      frame=[['Change this', 'To this'],
             ['a day late', 'your own fact'],
             ['two trips', 'what it cost the patient'],
             ['a call by four', 'your own promise'],
             ['16:00', 'the time, written as the book writes it']],
      fig=F.contrast('THREE EARS, THREE SORRIES',
            'WHAT STAYS THE SAME', ['The facts.',
                                    'The ownership: ours.',
                                    'The promise and its time.'],
            'WHAT CHANGES', ['The warmth, for the patient.',
                             'The shortness, for the pharmacist.',
                             'The times as numbers, for the '
                             'book.'],
            'truth is constant', 'dress changes with the '
            'listener'),
      fig_cap='One mistake, three tellings — and the facts never '
              'change.',
      checklist=['the facts stayed the same in all three',
                 'the patient version was warmest',
                 'the pharmacist version was shortest',
                 'the book version had times as numbers']),
 dict(title='The follow-up call, with cards', genre='role-play with '
            'a task',
      rubric='Make the four o’clock call twice: once with good '
             'news, once with the van late.',
      how='Student A calls; Student B answers from the card. The '
          'call opens the same way both times. Then swap.',
      model=[('You', 'Good afternoon, this is Tarek from the '
              'pharmacy. I promised to call by four.'),
             ('Patient', 'And my bag?'),
             ('You', 'Ready and checked. We will hold it until '
              'Friday evening.'),
             ('You', '— or, with the other card —'),
             ('You', 'Not yet — the van is late, and I am sorry. '
              'It should come by five.'),
             ('You', 'I will call you again the moment it '
              'arrives.')],
      conv=['Tarek Aziz', 'Grace Mensah'],
      conv_lines=[('L', 'I promised to call by four.'),
                  ('R', 'And my bag?'),
                  ('L', 'Not yet — and I am sorry. By five, and I '
                        'will call again.'),
                  ('R', 'All right. I believe you.')],
      cards=[dict(who='News card 1', brief='The van came at three. '
                  'The bag is ready and checked. You can hold it '
                  'until Friday.'),
             dict(who='News card 2', brief='The van is late. New '
                  'time: five. The patient sounds tired of '
                  'waiting. The second call must be promised, with its when: the moment it arrives.')],
      fig=F.step_sequence('THE CALL, EITHER WAY',
            ['Who you are, and the promise remembered.',
             'The news, plainly — good or not yet.',
             'If not yet: the sorry, the new time, the next '
             'call.',
             'The kind extra: holding it, longer if needed.',
             'The tick in the book.'],
            stop_points=[1],
            note='The marked move is the identity of the call: the '
                 'promise, remembered out loud.'),
      fig_cap='The same call, two kinds of news, one kept '
              'promise.',
      checklist=['the call opened with the promise remembered',
                 'the bad-news call still happened at four',
                 'the new time came with a next call named',
                 'the tick was named at the end']),
],

reading=[
 dict(title='Why a complaint is a gift', genre='textbook extract',
      fig=F.mini_table('TWO PATIENTS, ONE MISTAKE',
            ['The one who complains', 'The one who says nothing'],
            [['comes back and tells you', 'walks to another shop'],
             ['gives you the facts', 'gives you silence'],
             ['can be phoned by four', 'cannot be reached at all'],
             ['often ends with thanks', 'ends with an empty '
              'doorway'],
             ['costs one hard visit', 'costs a patient, quietly']],
            highlight=[4]),
      fig_cap='The complainer is the kinder of the two. They gave '
              'you a chance.',
      pre=dict(rubric='Look at the two patients. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What does the silent one give you?',
                      'Which patient costs more, in the end?']),
      text=[
       'Nobody likes a complaint. The voice is loud, the queue is '
       'watching, and the mistake — often — really was ours. Yet every old hand says the same strange thing: the complaint is a gift.',
       'Think about the patient who does not complain. '
       'Something went wrong for them too — a wait, a mix-up, a broken promise. They said nothing. They just walked, quietly, to another shop, and they are not coming back. '
       'They gave you no facts, no chance, and no four o’clock '
       'phone number. The silence that felt like peace was the '
       'sound of a patient leaving.',
       'The one who comes back angry has done the opposite. They have given you the whole story in time. A complaint is free information about your own shop.',
       'So the first step is only to hear it. Not to '
       'explain, not to argue back, not to fix — to hear it, all of '
       'it, with your eyes on the person. The telling feels like an hour and takes about a minute. A person who has been heard to the end becomes, quite fast, a person you can work with.',
       'Then the sorry, and it must name a thing. Sorry for the '
       'wait. Sorry for the second trip. Sorry the bag was not '
       'ready when we said it would be. An empty sorry — sorry you feel that way — names nothing and makes things worse. The right sorry costs one sentence and buys back most of the trust.',
       'And then the part this unit practises hardest: the offer '
       'now, the promise with a time, and the promise kept. The mistake cost one unhappy patient for one day. The '
       'kept promise often wins back a patient for years — '
       'because now they know what this shop does when something '
       'goes wrong. That is the strange arithmetic of complaints, '
       'and it works only if the call really comes at four.'],
      source=('Service recovery handled well increases loyalty '
              'beyond pre-failure levels.',
              'Common service practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is a complaint, in one phrase?  (free '
                       'information about your own shop)',
               pairs=[('What does the silent patient give you?',
                       'no facts, no chance, no phone number'),
                      ('What was the silence, really?',
                       'the sound of a patient leaving'),
                      ('What is the first step?',
                       'only to hear it — all of it'),
                      ('How long does the telling take?',
                       'it feels like an hour and takes a minute'),
                      ('What must the sorry do?', 'name a thing'),
                      ('When does the arithmetic work?',
                       'only if the call really comes at four')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why is the complainer the kinder patient?  '
                       '(they gave you a chance)',
               pairs=[('Why is the complainer the kinder patient?',
                       'they gave you the facts and a chance'),
                      ('Why hear it before fixing it?',
                       'a fully heard person becomes workable'),
                      ('Why must the sorry name a thing?',
                       'an empty sorry owns nothing'),
                      ('Why can a mistake win back a patient?',
                       'they learn what the shop does when things '
                       'go wrong')])),
 dict(title='One line of the book, read closely', genre='worked '
            'example',
      fig=F.form_annotated('THE LINE, AS WRITTEN', 'TUESDAY, '
            '12:40',
            [('The facts', 'bag promised for noon; not ready; '
              'second trip'),
             ('The cause', 'order entered one day late (ours)'),
             ('What was said', 'apologised for the second trip; '
              'book shown'),
             ('The promise', 'call by 16:00; van due 15:00'),
             ('The follow-up', 'called 16:00 — bag ready; held to '
              'Friday ✓')],
            callouts=[(1, 'ours, written plainly — the book does '
                      'not hide'),
                      (4, 'the tick that makes the line '
                       'complete')]),
      fig_cap='One complete line. The tick at the end is the whole '
              'point of the rest.',
      pre=dict(rubric='Look at the line. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['who the book says made the mistake',
                      'the time the call was promised for',
                      'what the tick means']),
      text=[
       'Here is one line of a complaints book, written the same afternoon. It is worth reading slowly, because a good line teaches more than a good speech.',
       'The facts come first, and only facts: bag promised for noon, not ready, second trip. No adjectives, '
       'no story about how loud anybody was. The book does not '
       'record the weather of the visit; it records what '
       'happened. Unit 5 taught this with the fridge: facts, times, names.',
       'The cause is one line, and it says ours. This is the line new people are most afraid to write and most wrong to change. A book that says “order entered one day late '
       '(ours)” can fix the ordering. A book that says “patient '
       'unhappy about wait” has quietly moved the problem onto '
       'the patient — and nothing about the ordering will ever '
       'change.',
       'What was said comes next, short and checkable: '
       'apologised for the second trip; book shown.  A patient who watches you find the late order in your own records has seen something rare. This is a shop that keeps honest books and reads them in front of people. Mysteries make people angry; '
       'mistakes, honestly shown, mostly do not.',
       'The promise line carries two times, and they explain '
       'each other: call by 16:00; van due 15:00. The promise '
       'was safe when it was made — that is what the second time '
       'is doing there. A promise is not a hope with a smile on '
       'it. It is a fact about the future that you have already '
       'checked.',
       'And the last box: called 16:00 — bag ready; held to '
       'Friday, tick. The tick is small on the page and very large in the world. On one side of it stands a shop that says '
       'things; on the other, a shop that does them. Every other '
       'box in the line exists so that this one can be filled, '
       'on time, with a sure hand.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What do the facts leave out?  (adjectives '
                       '— the weather of the visit)',
               pairs=[('What do the facts leave out?',
                       'adjectives — the weather of the visit'),
                      ('Why must the cause say ours?',
                       'so the ordering can be fixed'),
                      ('What has the patient seen when the book '
                       'is shown?',
                       'a shop that keeps honest books and reads '
                       'them'),
                      ('Why two times on the promise line?',
                       'the second shows the promise was safe'),
                      ('What is a promise, really?',
                       'a checked fact about the future'),
                      ('What stands on either side of the tick?',
                       'a shop that says things; a shop that does '
                       'them')])},
      post=dict(kind='short', rubric='What is wrong? Write the '
                                     'book’s version.',
               example='“Patient was very rude about the wait.”  '
                       '(bag promised for noon; not ready; second '
                       'trip)',
               pairs=[('“Patient was very rude about the wait.”',
                       'bag promised for noon; not ready; second '
                       'trip'),
                      ('“Patient unhappy about wait.” (as the '
                       'cause)',
                       'order entered one day late (ours)'),
                      ('“Will call when the van comes.”',
                       'call by 16:00; van due 15:00'),
                      ('“All sorted.” (as the follow-up)',
                       'called 16:00 — bag ready; held to Friday '
                       '✓')])),
 dict(title='Why the promise beats the mistake', genre='explainer',
      fig=F.step_sequence('HOW TRUST IS REBUILT',
            ['The mistake happens. Trust drops.',
             'The hearing and the honest sorry. The drop slows.',
             'The promise, with a time. Trust waits, watching.',
             'The call comes at four. Exactly at four.',
             'Trust comes back higher than before the mistake.'],
            stop_points=[3],
            note='The marked step is where it is won or lost. Not '
                 'the mistake — the call.'),
      fig_cap='Five steps. The mistake opens the test; the call '
              'answers it.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with shops you know in your own '
                   'country.',
               items=['Why might a kept promise matter more than '
                      'the original mistake?',
                      'Why do shops break small promises so '
                      'often?'],),
      text=[
       'Every shop makes mistakes. The days are long, and somewhere a van is always late. Patients know this. What they do not know is what kind of shop they are standing in. The '
       'mistake is the question. The promise is the answer.',
       'Think about what a patient learns from a mistake alone: '
       'almost nothing. Every shop they have ever used has lost '
       'a bag or missed a noon. One more tells them little. But what happens next tells them everything: it is the part the shop chooses. Mistakes happen to a shop. '
       'The follow-up is done by it.',
       'This is why the call must come at four even when the news is bad. A call that waits for good news serves the shop — it wants to arrive wearing a success. The call that comes on time, with the van still '
       'late and a plain sorry, serves the patient. ',
       'And this is also why the big promise is the real problem. '
       'The counter wants quiet, and “it will all be sorted by '
       'tomorrow, I am sure” buys quiet at once. But a promise is spent the moment it is broken. The honest shape is smaller: I will not promise what I cannot '
       'do. This I can do, and I will — by four.',
       'The facts stay exact, '
       'the book stays honest, the ours stays written. Patients offer every shop one trade, usually only once: I will give you my complaint; show me what you do with it. The shops that answer well keep people for twenty years. Not because they never fail — because their bad days are safe to bring back.',
       'When a visit has gone wrong, remember what is decided in that minute. Not whether the shop makes mistakes — that was answered long ago. Only this: is it a place where a mistake comes with a hearing, a named sorry, one promise, and a call at four?'],
      source=('Service recovery: the response to failure shapes '
              'loyalty more than the failure itself.',
              'Common service practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the mistake, and what is the '
                       'promise?  (the question; the answer)',
               pairs=[('What does a patient learn from a mistake '
                       'alone?', 'almost nothing'),
                      ('What is chosen, and what just happens?',
                       'the follow-up is chosen; mistakes happen'),
                      ('Who does the waiting-for-good-news call '
                       'serve?', 'the shop — it wants to wear a '
                       'success'),
                      ('Why is the big promise the real enemy?',
                       'it is spent the moment it is broken'),
                      ('What trade do patients offer, usually '
                       'once?', 'my complaint — show me what you '
                       'do with it'),
                      ('What is decided in that loud minute?',
                       'what kind of place this is')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the small-and-strong promise shape in '
              'your own words.',
          example='Mistakes tell patients what kind of shop this '
                  'is.  —  false: the follow-up does',
          bank=['the question and the answer', 'the chosen part',
                'the on-time call', 'the small promise'],
          bank_head='The four ideas of the reading',
          pics=['cross', 'tick', 'clock', 'speech'],
          pairs=[('Every shop makes mistakes.', 'true'),
                 ('The call should wait for good news.',
                  'false — it comes at four, whatever the news'),
                 ('A big promise buys lasting quiet.',
                  'false — it is spent the moment it breaks'),
                 ('Failures handled well keep patients for '
                  'years.', 'true'),
                 ('Being honest in the book is being soft.',
                  'false — the facts and the ours stay exact')])),
],

writing=[
 dict(title='The line in the complaints book', genre='record line',
      rubric='Write the complete book line for the two-trips visit: '
             'facts, cause, what was said, the promise with both '
             'times, the follow-up.',
      how='Five short parts, times as numbers, the cause owned '
          'plainly. No adjectives.',
      fig=F.form_annotated('THE LINE, PART BY PART', 'FIVE PARTS',
            [('The facts', 'what happened, with times — no '
              'adjectives'),
             ('The cause', 'owned plainly: (ours) where it is '
              'ours'),
             ('What was said', 'the sorry, named; the book '
              'shown'),
             ('The promise', 'both times: the call, and the fact '
              'that makes it safe'),
             ('The follow-up', 'what happened at four — and the '
              'tick')],
            callouts=[(1, 'the word new staff soften, and must '
                      'not'),
                      (3, 'two times that explain each other')]),
      fig_cap='Five parts. The adjectives stay out; the ours stays '
              'in.',
      model=['Tuesday 12:40 — bag promised for noon; not ready; '
             'patient made a second trip.',
             'Cause: order entered one day late (ours).',
             'Said: apologised for the second trip; checked and '
             'showed the book.',
             'Promised: call by 16:00 (van due 15:00).',
             'Follow-up: called 16:00 — bag ready; held to Friday '
             '✓  T.A.'],
      scaffold=['The facts, with times', 'The cause, owned',
                'What was said', 'The promise, both times',
                'The follow-up and the tick'],
      checklist=['no adjectives anywhere',
                 'the cause says ours, plainly',
                 'the promise carries both times',
                 'the follow-up ends with the tick and a name']),
 dict(title='The note that travels with the bag', genre='notice',
      rubric='Write the short note that goes on the held bag, so '
             'any colleague can finish your promise.',
      how='A colleague who knows nothing about the visit reads it '
          'in ten seconds and does the right thing.',
      fig=F.contrast('TWO NOTES ON ONE BAG',
            'THE PRIVATE NOTE', ['Sort out for that lady from '
                                 'Tuesday.',
                                 'She was upset. Be nice.',
                                 'Ask Tarek if unsure.'],
            'THE WORKING NOTE', ['HELD for [name] — paid, '
                                 'checked.',
                                 'Promised: held to Friday '
                                 'evening.',
                                 'If she calls: we hold it '
                                 'longer, kindly.'],
            'only Tarek can use it', 'anyone on the team can '
            'keep the promise'),
      fig_cap='A promise written so that anyone can keep it has '
              'twice the hands.',
      model=['HELD for Mrs K. — paid and checked.',
             'Promised: held until Friday evening.',
             'If she phones first: we hold it longer — tell her kindly.',
             'Visit is in the complaints book, Tuesday. T.A.'],
      scaffold=['Who it is for, and its state',
                'The promise on it', 'What to say if she calls',
                'Where the story lives'],
      checklist=['a stranger could keep the promise from this '
                 'note',
                 'the promise and its end-date are exact',
                 'the phone answer is written out',
                 'the note points to the book']),
 dict(title='The Friday note for the team', genre='note note',
      rubric='Write the three-line note the pharmacist reads '
             'out on Friday: this week’s complaints, the pattern, '
             'the one change.',
      how='Lines one and two are counts and facts. Line three is '
          'one change, small enough to start Monday.',
      fig=F.mini_table('THE FRIDAY NOTE',
            ['Line', 'What it holds'],
            [['the week', 'how many complaints, and their kinds'],
             ['the pattern', 'what repeats — or “no pattern this '
              'week”'],
             ['the change', 'one thing we do differently from '
              'Monday']],
            highlight=[2]),
      fig_cap='Three lines. The third one is why the book '
              'exists.',
      model=['This week: three complaints — two late bags, one '
             'phone call we never made.',
             'Pattern: both late bags came from Tuesday’s order, '
             'entered after five o’clock.',
             'Change from Monday: all orders in before five; '
             'Rosa checks at four thirty.'],
      scaffold=['The week, counted', 'The pattern, named',
                'The change, with a name on it'],
      checklist=['the counts are real numbers',
                 'the pattern names things, not people',
                 'the change is small enough to start Monday',
                 'somebody’s name is on the change']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The visit, rebuilt',
   kind='order', rubric='Put the five steps of putting a complaint '
                        'right in order, then add the sixth that '
                        'happens on Friday.',
   how='Then say which step people rush, and what the rushing '
       'costs.',
   example='Hear it to the end.  —  1',
   bank=['the hearing', 'the sorry', 'the facts', 'the promise',
         'the follow-up', 'the Friday read'],
   bank_head='The six steps these lines belong to',
   pics=['person', 'speech', 'book', 'clock'],
   pairs=[('Hear it to the end, eyes on them.', '1'),
          ('Say sorry for the named thing.', '2'),
          ('Check the facts in the book, in front of them.', '3'),
          ('Offer now; promise one thing with a time.', '4'),
          ('Make the call at four, whatever the news.', '5'),
          ('Read the book on Friday and change one thing.', '6')],
   fig=F.step_sequence('THE WHOLE JOB, IN ORDER',
     ['Hear.', 'Sorry, named.', 'Facts, shown.', 'Promise, '
      'timed.', 'Call, kept.', 'Friday, read.'],
     stop_points=[0],
     note='The marked step is the one people rush — and rushing '
          'it doubles the length of everything after.'),
   fig_cap='Six steps, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 8.2',
   kind='choice', rubric='Listen to 8.2 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='The book is read   a) every day   b) every Friday   '
           'c) never.   Answer: b',
   bank=['the order time', 'the things', 'the two forgettings',
         'the arithmetic'],
   bank_head='The four small things to listen for this time',
   pics=['clock', 'form', 'cross', 'tick'],
   pairs=[('The fix for the late bags was   a) a new van   '
           'b) moving the order time earlier   c) blame', 'b'),
          ('The book writes up   a) people   b) things   c) '
           'nobody', 'b'),
          ('An empty follow-up box means a person forgotten   '
           'a) once   b) twice   c) never', 'b'),
          ('Broken promises are   a) bad luck   b) chosen   '
           'c) rare', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the book’s five parts', 'what the three late bags led '
       'to'],
      ['the tick', 'why the empty box is a double forgetting'],
      ['the Friday read', 'the strange arithmetic line']]),
   fig_cap='The same talk, listened to for different things.'),
 dict(skill='speaking', title='The promise you cannot make',
   rubric='A patient asks you to promise the medicine will arrive '
          'tomorrow. The wholesaler has not confirmed. Refuse the '
          'big promise and give the small, strong one.',
   how='Student B pushes twice: “just promise me” and “the other '
       'shop would promise.” Three minutes, then swap.',
   model=[('Patient', 'Just promise me it will be here '
           'tomorrow.'),
          ('You', 'I will not promise what I cannot control — the '
           'van is not mine.'),
          ('You', 'Here is what I can promise: I will call the '
           'wholesaler at nine, when they open.'),
          ('Patient', 'The other shop would promise.'),
          ('You', 'And if the van is late, their promise breaks '
           'and mine holds.'),
          ('You', 'I will phone you by ten with a real answer. '
           'That call will happen.')],
   checklist=['the big promise was refused, with its reason',
              'a small promise took its place at once',
              'the small promise had a time and a doer',
              'the other-shop push got the holds-versus-breaks '
              'answer'],
   fig=F.conversation('THE SMALL, STRONG PROMISE',
     dict(name='You', role='keeping promises keepable', skin='2',
          hair='black', style='short', tunic='teal'),
     dict(name='The patient', role='wanting certainty', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'Just promise me it will be here tomorrow.'),
      ('L', 'I will not promise what I cannot control.'),
      ('L', 'But I will call the wholesaler at nine, and you by '
       'ten.'),
      ('R', 'The other shop would promise.'),
      ('L', 'If the van is late, their promise breaks. Mine '
       'holds.')],
     note='The refusal and the replacement arrive in the same '
          'breath.'),
   fig_cap='The big promise refused; the small one made and '
           'kept.'),
 dict(skill='writing', title='The same visit, as a message to the '
                             'patient',
   rubric='The patient left before you could make the promise. '
          'Write the four-sentence message that does the visit’s '
          'last two steps in writing.',
   how='The sorry, the cause owned, the promise with its time, '
       'and the phone line open.',
   model=['I am sorry about this morning — you made a second '
          'trip, and that was our mix-up.',
          'The order went in a day late, on our side.',
          'Your bag will be ready today: the van comes at three, '
          'and I will call you by four.',
          'If anything is unclear before then, phone and ask for '
          'Tarek — I am here until six.'],
   scaffold=['The sorry, named', 'The cause, owned',
             'The promise, both times', 'The open line, with a '
             'name'],
   checklist=['the sorry named the second trip',
              'ours was written, not hinted',
              'the promise carried its times',
              'a name and an end-time closed it'],
   fig=F.mini_table('SPOKEN AND WRITTEN, SIDE BY SIDE',
     ['At the counter', 'In the message'],
     [['I am sorry we made you come back', 'the same sentence, '
       'word for word'],
      ['our mix-up, said', 'our mix-up, written and signed'],
      ['I will phone by four', 'the same promise — now on '
       'paper'],
      ['warmth in the voice', 'warmth in the open line and the '
       'name']],
     highlight=[1]),
   fig_cap='Written apologies are the same sentences, braver — '
           'because they are kept.'),
 dict(skill='reading', title='Full sorry, or empty sorry?',
   kind='sort', rubric='Write F for a full sorry and E for an '
                       'empty one.',
   columns=('F', 'E'),
   how='A full sorry names a thing and owns it. Then rewrite one '
       'E line as an F line.',
   example='I am sorry we kept you waiting.  —  F',
   bank=['names a thing', 'owns it', 'names nothing', 'blames '
         'the weather'],
   bank_head='What a sorry can carry',
   pics=['tick', 'speech', 'cross', 'form'],
   pairs=[('I am sorry we kept you waiting.', 'F'),
          ('Sorry you feel that way.', 'E'),
          ('I am sorry — the bag was not ready when we said.',
           'F'),
          ('Sorry, it has been one of those days.', 'E'),
          ('I am sorry you made a second trip. That was our '
           'mix-up.', 'F'),
          ('Sorry, but the van is not our fault, you know.',
           'E')],
   fig=F.contrast('THE TWO SORRIES',
     'FULL', ['Names the thing.', 'Owns the share that is '
              'ours.', 'Comes with hands: an offer follows.'],
     'EMPTY', ['Names a feeling, not a fact.', 'Owns nothing.',
               'Comes alone, or with an excuse.'],
     'one honest sentence', 'one wasted breath'),
   fig_cap='The full sorry costs more to say and buys everything '
           'back.'),
],

fluency=dict(
  title='The visit, three times',
  rubric='Run the whole put-it-right out loud, to three different '
         'partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. Same visit every time. Nothing new '
      'goes in.',
  content=['I am listening. Please tell me everything.',
           'I am sorry we made you come back — that was the '
           'thing.',
           'Let me check the book right now, here, with you.',
           'It was our mix-up: the order went in a day late.',
           'The van comes at three. I will phone you by four.',
           'And at four, the phone call — whatever the news.'],
  words=['the complaint', 'the wait', 'the mix-up', 'the fix',
         'to hear', 'to apologise', 'to offer', 'to promise'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can take a visit that started badly and end it with a thank-you. The tools: one hearing, one named sorry, one honest book, one call that really happens.',
  ask='Which sentence fell out first when you spoke faster — and '
      'what would the visit lose without it?',
  icons=['person', 'speech', 'book', 'clock']),

cases_intro='Three short cases from real counters. Each one can be '
            'answered in more than one way. Work in threes. Say '
            'what you would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The complaint that is really about money',
  situation=['A patient comes back saying the charge was wrong '
             'last week — they paid for something they never '
             'received. They are polite and clear, and want it sorted today.',
             'Tarek checks the book: the line is there, and it '
             'does look like the charge went through twice. Money '
             'is one of the hand-over things.'],
  who=['Tarek Aziz'],
  facts=['The book supports the patient’s story.',
         'Money questions go to the pharmacist — Unit 7’s rule.',
         'The patient wants it sorted today, and that is fair.',
         'A refund is the pharmacist’s offer, never a counter '
         'promise.'],
  question='What can Tarek do and say — and what must he leave '
           'for Samir?',
  questions=['What can Tarek honestly confirm from the book?',
             'Which words would promise too much?',
             'What is the strongest small promise available?'],
  words=['the complaint', 'the book', 'to promise', 'the '
         'hand-over', 'to offer'],
  language=[('What he can say', ['You are right that the book '
                                 'shows two charges — I can see '
                                 'it here.',
                                 'Money is the pharmacist’s '
                                 'desk, and that is good news: '
                                 'he can actually fix it.']),
            ('The small promise', ['Samir is back at two. I will '
                                   'put this in front of him '
                                   'first, and you will have an '
                                   'answer today.'])],
  how='In threes. Five minutes. One person writes the small '
      'promise, word for word.',
  point='You can confirm the facts and promise the path — '
        'without promising the refund that is not yours to '
        'give.',
  ask='Say the small promise out loud. Does it have a doer, a '
      'thing, and a time?',
  note='Confirming the facts is not promising the money. The '
       'patient needs the first today; the second belongs to '
       'Samir.',
  icons=['book', 'person', 'clock', 'tick'],
  guidance=('Common practice', 'Financial corrections are '
            'authorised by the responsible pharmacist',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The follow-up that got forgotten',
  situation=['Tidying the counter on Thursday, Rosa finds '
             'Monday’s complaints-book line with an empty last '
             'box. Somebody promised a call “by Tuesday noon” — '
             'and nobody made it.',
             'The bag has been sitting, ready, since Tuesday '
             'morning. The patient has not phoned either. Three '
             'days of silence.'],
  who=['Rosa Almeida'],
  facts=['The promise was broken on Tuesday; it is Thursday.',
         'The bag has been ready the whole time.',
         'The silence may mean kind waiting — or a patient already gone.',
         'The call is now harder to make than it was on '
         'Tuesday.'],
  question='What does Rosa do in the next ten minutes, and what '
           'does she say on the phone?',
  questions=['Why does the call get harder every day it waits?',
             'What does the call open with — the good news or '
             'the broken promise?',
             'What goes in the book now, and what changes on '
             'Friday?'],
  words=['the follow-up', 'the promise', 'to apologise', 'the '
         'book', 'the pattern'],
  language=[('Opening the hard call', ['I am calling two days '
                                       'late, and I am sorry — '
                                       'we promised Tuesday and '
                                       'did not call.',
                                       'Your bag has been ready '
                                       'since Tuesday morning. '
                                       'It is waiting for '
                                       'you.']),
            ('The book and Friday', ['The line gets its true '
                                     'follow-up: called '
                                     'Thursday, two days late, '
                                     'apologised.',
                                     'Friday asks: how did a '
                                     'promise fall out of the '
                                     'book? Fix the how, not '
                                     'the who.'])],
  how='In threes. Five minutes. Run the hard call live, once '
      'kindly and once badly, and say what was different.',
  point='You can rescue a broken promise only one way: name it '
        'first, before the good news, and let Friday fix the '
        'system that dropped it.',
  ask='Say the first sentence of the hard call. The broken '
      'promise comes before the good news — did yours?',
  note='The easy road is to lead with “good news, your bag is '
       'ready!” — as if Tuesday never happened. The patient '
       'remembers Tuesday.',
  icons=['phone', 'cross', 'book', 'speech']),
 dict(tier='C', title='The team member who argues back',
  situation=['A new colleague, hurt by a complaint about a wait, answered the patient line by line. The computer was slow, the queue was long, it was not really our fault. Every fact was true.',
             'The patient left colder than they arrived. The '
             'colleague feels they argued well for the shop and '
             'says so in the back room.'],
  who=['Grace Mensah'],
  facts=['Every fact in the argument was true.',
         'The visit still ended badly.',
         'The colleague is proud, not careless.',
         'True facts, used as a wall, read as “we do not '
         'care”.'],
  question='How does Grace show that winning the argument lost '
           'the visit?',
  questions=['What did the patient actually need in minute '
             'one?',
             'When is the right moment for the true facts — if '
             'ever?',
             'What one habit should the colleague try next '
             'time?'],
  words=['to hear', 'the sorry', 'the facts', 'to argue back', 'the '
         'fix'],
  language=[('Crediting first', ['Your facts were right, and you '
                                 'kept calm. That part was '
                                 'good.']),
            ('The turn', ['But the patient did not come to hear who was right. They came to be heard.',
                          'Facts first is for the book. For the '
                          'person, it is hearing first, sorry '
                          'second, facts third — and only if '
                          'they ask.'])],
  how='In threes. Five minutes. Replay the visit twice: '
      'facts-first, then hearing-first. Time how long each '
      'takes.',
  point='You can be completely right and still lose the visit — '
        'the order of the steps is the skill, not the facts.',
  ask='Say the crediting sentence and the turn, back to back, '
      'as Grace would in the back room.',
  note='The colleague’s first move — protect the team — comes from a good place. It only fired at the wrong moment.',
  icons=['person', 'speech', 'clock', 'tick']),
],

end_fig_title='THE COMPLAINT, IN ONE PICTURE',
end_fig_steps=['Hear it to the end — it feels like an hour and '
               'takes a minute.',
               'Say sorry for the named thing, not for how they '
               'feel.',
               'Check the book in front of them; own the ours.',
               'Offer now with I can and let me; promise one '
               'thing with I will and a time.',
               'Make the call at four, whatever the news.',
               'Write the line, tick the follow-up, and let '
               'Friday change one thing.'],
end_fig_note='Six lines. If you only remember one, remember: a '
             'promise without a time is only a wish.',
end_fig_cap='The whole of Unit 8 on one page.',

p1_recap=['You have met the five steps, and the idea under them: '
          'the complaint is a gift.',
          'You have met the difference between an empty sorry and '
          'a full one.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['person', 'speech', 'book', 'clock'],
p2_recap=['Eight terms you can now use: the complaint, the wait, '
          'the mix-up, the fix, to hear, to apologise, to offer, '
          'to promise.',
          'Ten sentences that carry a visit from the counter to '
          'the kept promise.',
          'One rule to keep: sorry needs a thing; a promise needs '
          'a time.'],
p2_ask='Which three of the eight terms would you need in the '
       'first two minutes?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p3_icons=['speech', 'book', 'clock', 'tick'],
p4_recap=['I can for what is possible now; let me for the polite '
          'offer; I will for the promise — with its time.',
          'I will not closes a door honestly, and a small kept '
          'promise beats a big broken one.'],
p4_ask='Make one real offer and one real promise about this '
       'week, each with its time.',
p10_recap=['You can hear a complaint to the end, sorry it by '
           'name, check the book in the open, and keep a promise '
           'to the minute.',
           'You can write the book line, the bag note, and the '
           'Friday note.',
           'Unit 9 writes down the near miss — the complaint '
           'that almost happened.'],
p10_ask='Run the five steps for the person next to you, from '
        'memory, ending with the four o’clock call.',
)

for _i, _pt in enumerate([
    'You now know the five steps as a real visit ran them — and '
    'that the sorry names the trip, not the bag.',
    'You now know what the book is for: patterns, not blame — '
    'and why the last box must never stay empty.',
    'You now know the call happens at four whatever the news — '
    'because the call keeps the promise even when the van breaks '
    'it.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What was the real problem, and what '\
                           'exactly was the sorry for?'
U['listening'][1]['ask'] = 'What did three late bags become, and '\
                           'what changed because of them?'
U['listening'][2]['ask'] = 'What is the one mistake with the '\
                           'four o’clock call?'

for _i, _pt in enumerate([
    'You can run the five steps calmly, with the book open and a '
    'time on the promise.',
    'You can tell one mistake three ways — and the facts never '
    'change their clothes.',
    'You can make the four o’clock call with either kind of '
    'news, and keep the promise either way.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The complaint is a gift: the silent patient gives you '
    'nothing and leaves.',
    'One honest book line — facts, ours, both times, the tick — '
    'teaches more than a speech.',
    'The mistake is the question and the follow-up is the '
    'answer; the call at four is where trust is won.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A book line has no adjectives and owns the ours.',
    'A bag note written for strangers gives the promise twice '
    'the hands.',
    'A Friday note ends with one change small enough to '
    'start Monday.']):
    U['writing'][_i]['point'] = _pt
