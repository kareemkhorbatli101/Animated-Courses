# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=1,
level='A2.1',
allow=['till'],
title='Good Morning. This Is the Pharmacy.',
strap='CEFR A2.1  ·  Grammar: the verb be — I am, this is, we are open '
      'from nine to six  ·  The first words at the counter, and why they '
      'carry the whole visit',
threads={'domain': ['the counter', 'the queue', 'the prescription'],
         'function': ['greeting a person', 'saying who you are',
                      'saying when and where']},
can_do=['greet a person at the counter with a name and a question',
        'say who you are and what your job is',
        'say when the pharmacy is open, with from and to',
        'tell a person where to wait and when it is ready',
        'see the greeting as the start of trust, not just good manners'],
recycles='nothing yet — this is the first unit of the book. Everything '
         'starts here, at the counter, with good morning.',
prepares='Unit 2, where a prescription comes over the counter and you '
         'take it in, line by line.',

warm=['A person walks in. The first thirty seconds decide how the whole '
      'visit feels. What can you say in thirty seconds?',
      'Think of a shop where you felt welcome. What did the person at '
      'the counter do?',
      'A pharmacy is a shop and not a shop. What is different about the '
      'people who walk in?'],
warm_fig=F.mini_table('THE FIRST MINUTE, STEP BY STEP',
    ['Step', 'What you say'],
    [['the greeting', 'good morning — with your name'],
     ['the offer', 'how can I help?'],
     ['the place', 'the queue starts here; the counter is there'],
     ['the time', 'it is ready at four; we are open to six'],
     ['the goodbye', 'see you at four — with their name']],
    highlight=[0]),
warm_fig_cap='Five steps. The first one costs three seconds and sets '
             'the tone for everything after it.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE FIRST MINUTE',
    [('the counter','shelfunit'),('the queue','person'),
     ('the prescription','form'),('to greet','speech'),
     ('to serve','tick')], cols=5,
    note='Five words. You will run a whole first minute with them by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of the first minute at the '
             'counter: the greeting, the offer, the place, the time, '
             'and the goodbye.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 1',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the counter', pos='noun', thread='domain',
      definition='the place where the pharmacy meets the person',
      example='Everything in this book happens at the counter.',
      collocation='at the counter  ·  behind the counter', recycle=[2, 4]),
 dict(term='the queue', pos='noun', thread='domain',
      definition='the line of people waiting for their turn',
      example='The queue starts here, by the window.',
      collocation='in the queue  ·  the front of the queue', recycle=[4, 6]),
 dict(term='the prescription', pos='noun', thread='domain',
      definition='the paper from the prescriber that asks for a medicine',
      example='The prescription says what, how much, and who it is for.',
      collocation='a prescription for  ·  hand in a prescription', recycle=[2, 3]),
 dict(term='the opening hours', pos='noun', thread='domain',
      definition='the times when the pharmacy is open',
      example='The opening hours are on the door: nine to six.',
      collocation='the opening hours  ·  outside opening hours', recycle=[6, 10]),
 dict(term='to greet', pos='verb', thread='function',
      definition='to say good morning, with your name',
      example='Greet every person the same way, busy or not.',
      collocation='greet a person  ·  a warm greeting', recycle=[2, 9]),
 dict(term='to serve', pos='verb', thread='function',
      definition='to help the person whose turn it is',
      example='Serve one person at a time, start to finish.',
      collocation='serve a person  ·  who is served next', recycle=[4, 6]),
 dict(term='to collect', pos='verb', thread='function',
      definition='to pick up a medicine that is ready',
      example='You can collect it at four o’clock today.',
      collocation='collect a medicine  ·  ready to collect', recycle=[5, 6]),
 dict(term='to hand in', pos='verb', thread='function',
      definition='to give the prescription over the counter',
      example='Hand it in here, and we do the rest.',
      collocation='hand in a prescription  ·  handed in at nine', recycle=[2, 3]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the till', definition='where money is taken, away from the '
      'medicines counter',
      example='The till is for the shop; the counter is for the '
              'medicines.'),
 dict(term='the sign', definition='the board that tells people the '
      'hours and the waiting time',
      example='The sign on the door says nine to six.'),
 dict(term='the consultation room', definition='the small room for a '
      'quiet word',
      example='The consultation room is behind the counter, on the '
              'left.'),
 dict(term='the waiting time', definition='how long a person waits for '
      'a medicine today',
      example='The waiting time this morning is twenty minutes.'),
 dict(term='the name badge', definition='the small sign with your name '
      'and your job',
      example='The name badge says who is speaking: Rosa, '
              'pharmacist.'),
 dict(term='ready', definition='finished, checked, and waiting to be '
      'collected',
      example='Ready means checked — not just in the bag.'),
 dict(term='open', definition='the doors are unlocked and the team is '
      'serving',
      example='We are open from nine, but the pharmacist is here from '
              'eight.'),
 dict(term='closed', definition='the doors are locked; the sign says '
      'when to come back',
      example='Closed does not mean gone: the sign says where to go '
              'tonight.'),
 dict(term='the turn', definition='the moment when the next person is '
      'served',
      example='Your turn comes when the person before you is '
              'finished.'),
 dict(term='the regular', definition='a person who comes to this '
      'pharmacy every month',
      example='A regular is greeted by name, and notices when you '
              'forget.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry the first minute at the '
               'counter, from good morning to see you at four.',
phrases=[
 ('Greeting, and saying who you are',
  ['Good morning. My name is Rosa. How can I help?',
   'I am the pharmacist here. This is Samir, our technician.']),
 ('Saying where',
  ['This is the counter for medicines; the till is over there.',
   'The queue starts here, by the window.']),
 ('Saying when',
  ['We are open from nine to six, Monday to Saturday.',
   'Your medicine is ready at four o’clock.']),
 ('Ending well',
  ['Here is your prescription back — this part is for you.',
   'See you at four, Mr Price. Ask for me if there is a queue.']),
],
phrase_note='The verb be does almost all the work: I am, this is, we '
            'are open, it is ready. Add the name — yours and theirs — '
            'and the minute is warm instead of cold.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the first-minute table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the counter', 'the place where the pharmacy meets the '
          'person'),
         ('the queue', 'the line of people waiting for their turn'),
         ('the prescription', 'the paper that asks for a medicine'),
         ('to greet', 'to say good morning, with your name'),
         ('to collect', 'to pick up a medicine that is ready'),
         ('to hand in', 'to give the prescription over the counter')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='Everything in this book happens at the counter.',
      how='The eight terms are on the preview page.',
      pairs=[('Everything in this book happens at the ____________.', 'counter'),
             ('The ____________ starts here, by the window.', 'queue'),
             ('The ____________ says what, how much, and who it is for.', 'prescription'),
             ('The ____________ are on the door: nine to six.', 'opening hours'),
             ('____________ every person the same way, busy or not.', 'Greet'),
             ('____________ one person at a time, start to finish.', 'Serve'),
             ('You can ____________ it at four o’clock today.', 'collect'),
             ('____________ it ____________ here, and we do the rest.', 'Hand … in')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='to greet / to serve / to collect / the counter  —  the counter is a place, the others are things you do',
      bank=['a place in the pharmacy', 'something you do', 'a thing '
            'made of paper', 'a time word'],
      bank_head='The four groups these words fall into',
      pics=['shelfunit', 'tick', 'form', 'clock'],
      pairs=[('to greet / to serve / to collect / the counter', 'the counter'),
             ('the counter / the till / the queue / to hand in', 'to hand in'),
             ('the prescription / the sign / the name badge / to '
              'serve', 'to serve'),
             ('open / closed / ready / the consultation room', 'the consultation room'),
             ('greet / serve / collect / the opening hours', 'the opening hours')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='at the counter',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('at the ____________', 'counter'),
             ('the front of the ____________', 'queue'),
             ('hand in a ____________', 'prescription'),
             ('ready to ____________', 'collect'),
             ('a warm ____________', 'greeting'),
             ('outside opening ____________', 'hours')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Greet a person.  (Good morning. My name is Rosa. How '
              'can I help?)',
      how='Use the sentences from the preview page. Then greet your '
          'partner with your own name.',
      pairs=[('Greet a person.',
              'Good morning. My name is Rosa. How can I help?'),
             ('Say who you are.',
              'I am the pharmacist here.'),
             ('Say where the queue is.',
              'The queue starts here, by the window.'),
             ('Say the opening hours.',
              'We are open from nine to six.'),
             ('Say when it is ready.',
              'Your medicine is ready at four o’clock.'),
             ('End well.',
              'See you at four, Mr Price.')]),
],

g_point='the verb be: I am, this is, we are open from nine to six',
g_source='the greeting sentences on the preview page',
g_rule=['The verb be has three forms in the present: am, is, are.',
        'I am. He is, she is, it is, this is. We are, you are, they '
        'are.',
        'This is introduces a person or a place: this is Samir; this '
        'is the counter.',
        'Open and ready go with be: we are open; it is ready.',
        'From and to carry the hours: we are open from nine to six.'],
g_mnemonic_title='ONE VERB, FOUR JOBS',
g_mnemonic=[('I am', 'who you are',
             'I am Rosa. I am the pharmacist.', 'person'),
            ('this is', 'who or what this is',
             'This is Samir. This is the counter.', 'speech'),
            ('we are open', 'the state of things',
             'We are open. It is ready.', 'tick'),
            ('from … to', 'the hours',
             'From nine to six, Monday to Saturday.', 'clock')],
g_mnemonic_cap='Who you are, what this is, how things stand, and the '
               'hours: one small verb carries the whole first minute.',
g_mnemonic_note='If you only learn one thing, learn to add the name: I '
                'am Rosa beats a plain good morning every time.',
g_fig=('TWO FIRST MINUTES', 'WITHOUT NAMES OR TIMES',
       ['Morning.', 'Yes?', 'Leave it there.',
        'Come back later.'],
       'WITH BE, NAMES AND TIMES',
       ['Good morning. My name is Rosa.',
        'This is the counter for medicines.',
        'Your medicine is ready at four.',
        'We are open to six. See you, Mr Price.'],
       'cold, and the person feels it',
       'warm, and the person remembers it'),
g_fig_cap='The left column is correct and cold. The right column uses '
          'the same minute to build trust.',
g_tasks=[
 dict(kind='gap', rubric='Write am, is or are.',
      example='I ____________ Rosa.  →  am',
      pairs=[('I ____________ the pharmacist here.', 'am'),
             ('This ____________ Samir, our technician.', 'is'),
             ('We ____________ open from nine to six.', 'are'),
             ('Your medicine ____________ ready at four.', 'is'),
             ('The queue ____________ by the window.', 'is'),
             ('You ____________ next, Mrs Abadi.', 'are')]),
 dict(kind='short', rubric='Introduce them. Use this is.',
      example='Samir, technician.  →  This is Samir, our technician.',
      pairs=[('Samir, technician.',
              'This is Samir, our technician.'),
             ('Grace, dispensing assistant.',
              'This is Grace, our dispensing assistant.'),
             ('Petra, the second pharmacist.',
              'This is Petra, the second pharmacist.'),
             ('the counter for medicines.',
              'This is the counter for medicines.'),
             ('the consultation room.',
              'This is the consultation room.'),
             ('Millbrook Pharmacy.',
              'This is Millbrook Pharmacy.')]),
 dict(kind='short', rubric='Answer from the first-minute table at the '
                           'start of this unit.',
      example='What comes first?  (the greeting, with your name)',
      pairs=[('What comes first?', 'the greeting, with your name'),
             ('What is the offer?', 'how can I help?'),
             ('What do you say about the place?', 'the queue starts '
              'here; the counter is there'),
             ('What do you say about the time?', 'it is ready at '
              'four; we are open to six'),
             ('How do you end?', 'with their name — see you at four'),
             ('How long does the greeting cost?', 'three seconds')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='I is the pharmacist here.  →  am',
      pairs=[('I is the pharmacist here.', 'am'),
             ('We is open from nine to six.', 'are'),
             ('This are Samir, our technician.', 'is'),
             ('Your medicine are ready at four.', 'is'),
             ('We are open from nine at six.', 'to'),
             ('The queue start here, by the window.', 'starts')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the task '
             'after. The transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='A first good morning', genre='counter exchange',
      what='Rosa greeting Mr Price, taking in his prescription, and '
           'saying when it is ready',
      speakers=['Rosa Almeida', 'Mr Price'],
      conv_lines=[('L', 'Good morning. My name is Rosa. How can I '
                        'help?'),
                  ('R', 'Good morning. I have a prescription.'),
                  ('L', 'Thank you. Hand it in here.'),
                  ('R', 'When is it ready?'),
                  ('L', 'At four o’clock today. Is that all '
                        'right?'),
                  ('R', 'Four is fine. Thank you.')],
      conv_note='Six turns: the greeting, the prescription, and the '
                'time, all carried by the verb be.',
      conv_cap='A whole first visit, in under a minute.',
      fig=F.step_sequence('THE FIRST VISIT, MOVE BY MOVE',
            ['The greeting: good morning, with a name.',
             'The offer: how can I help?',
             'The prescription: handed in at the counter.',
             'The time: ready at four.',
             'The goodbye: with the person’s name.'],
            note='Five moves. Listen for the two names: hers, and '
                 'his.'),
      fig_cap='The shape of the first visit, before you hear it.',
      script=[('Rosa', 'Good morning. My name is Rosa.'),
              ('Rosa', 'How can I help?'),
              ('Mr Price', 'Good morning. I have a prescription.'),
              ('Rosa', 'Thank you. You can hand it in here.'),
              ('Mr Price', 'Here you are. It is from Riverside '
               'Surgery.'),
              ('Rosa', 'Thank you. And your name, please?'),
              ('Mr Price', 'Price. P, R, I, C, E.'),
              ('Rosa', 'Thank you, Mr Price. One moment.'),
              ('Rosa', 'Yes — this is fine.'),
              ('Mr Price', 'When is it ready?'),
              ('Rosa', 'It is ready at four o’clock today.'),
              ('Mr Price', 'Four o’clock. I am at work until '
               'three.'),
              ('Rosa', 'Four is after three, so that works.'),
              ('Mr Price', 'It does. And you are open until?'),
              ('Rosa', 'We are open until six today.'),
              ('Mr Price', 'Good. Where do I wait at four?'),
              ('Rosa', 'The queue starts here, by the window.'),
              ('Rosa', 'But ask for me if it is long.'),
              ('Mr Price', 'Ask for Rosa. I can remember that.'),
              ('Rosa', 'Here is your paper back. This part is '
               'yours.'),
              ('Mr Price', 'Thank you very much.'),
              ('Rosa', 'One more thing, Mr Price.'),
              ('Mr Price', 'Yes? What is it?'),
              ('Rosa', 'If four is hard, we are open to six.'),
              ('Mr Price', 'That is good to know. Four is fine.'),
              ('Rosa', 'Then your bag is here at four.'),
              ('Mr Price', 'Thank you. You are very kind.'),
              ('Rosa', 'See you at four, Mr Price.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what comes first at the '
                 'counter.',
          how='Think of the warm-up. Decide, then listen.',
          example='The first thing is   a) the money   b) the '
                  'greeting   c) the queue.   Answer: b',
          bank=['the greeting', 'the prescription', 'the time',
                'the goodbye'],
          bank_head='The four parts of the visit',
          pics=['speech', 'form', 'clock', 'tick'],
          pairs=[('Rosa gives her   a) age   b) name   c) address', 'b'),
                 ('The medicine is ready at   a) three   b) four   '
                  'c) six', 'b'),
                 ('The pharmacy is open until   a) four   b) five   '
                  'c) six', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Good morning. My name is Rosa.',
               pairs=[('How can I ____________?', 'help'),
                      ('You can hand it in ____________.', 'here'),
                      ('And your ____________, please?', 'name'),
                      ('It is ready at ____________ o’clock '
                       'today.', 'four'),
                      ('The queue starts here, by the '
                       '____________.', 'window'),
                      ('See you at four, Mr ____________.', 'Price')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does Rosa say first?  (good morning, '
                       'and her name)',
               pairs=[('What does Rosa say first?',
                       'good morning, and her name'),
                      ('What does Mr Price hand in?',
                       'a prescription from the surgery'),
                      ('When is the medicine ready?',
                       'at four o’clock today'),
                      ('Where does the queue start?',
                       'by the window'),
                      ('How does Rosa say goodbye?',
                       'with his name — see you at four, Mr '
                       'Price')])),
 dict(title='The tour on day one', genre='colleague welcome',
      what='Petra showing Rosa the pharmacy on her first morning: '
           'the places, the people, the hours',
      speakers=['Petra Horakova', 'Rosa Almeida'],
      conv_lines=[('L', 'Welcome, Rosa. This is Millbrook '
                        'Pharmacy.'),
                  ('R', 'Thank you. It is bigger than I '
                        'thought.'),
                  ('L', 'This is the counter. That is the till.'),
                  ('R', 'And behind the counter?'),
                  ('L', 'The dispensary. The medicines are '
                        'there.'),
                  ('R', 'So the counter is the door between '
                        'them.')],
      conv_cap='The pharmacy, introduced place by place with this '
               'is and that is.',
      fig=F.mini_table('THE PHARMACY, PLACE BY PLACE',
            ['Place', 'What it is for'],
            [['the counter', 'medicines in, medicines out'],
             ['the till', 'the shop things, and the money'],
             ['the dispensary', 'where medicines are made ready'],
             ['the consultation room', 'a quiet word, with a door'],
             ['the queue', 'who is next — by the window']],
            highlight=[0]),
      fig_cap='Five places. The counter is the one where '
              'everything in this book happens.',
      script=[('Petra', 'Welcome, Rosa. This is Millbrook '
               'Pharmacy.'),
              ('Rosa', 'Thank you, Petra. I am happy to be here.'),
              ('Petra', 'The tour is short. This is the counter.'),
              ('Rosa', 'The counter for medicines?'),
              ('Petra', 'Yes. Medicines in, medicines out. Only '
               'here.'),
              ('Petra', 'That is the till, for the shop things.'),
              ('Rosa', 'So money there, medicines here.'),
              ('Petra', 'Exactly. Behind the counter is the '
               'dispensary.'),
              ('Rosa', 'Where the medicines are made ready.'),
              ('Petra', 'Yes. And this small door is the '
               'consultation room.'),
              ('Rosa', 'For a quiet word.'),
              ('Petra', 'For a quiet word, with a door that '
               'closes.'),
              ('Petra', 'Now the people. This is Samir, our '
               'technician.'),
              ('Samir', 'Good morning, Rosa. Welcome.'),
              ('Petra', 'And this is Grace, our dispensing '
               'assistant.'),
              ('Rosa', 'Good morning. I am Rosa, the new '
               'pharmacist.'),
              ('Petra', 'The hours are on the door. Nine to six.'),
              ('Rosa', 'Monday to Saturday?'),
              ('Petra', 'Monday to Saturday. Sunday we are '
               'closed.'),
              ('Petra', 'One more thing. The name badge.'),
              ('Rosa', 'Rosa, pharmacist. It is already made.'),
              ('Petra', 'Wear it every day. The name is the '
               'greeting.'),
              ('Rosa', 'And where do I stand?'),
              ('Petra', 'Behind the counter, where people can '
               'see you.'),
              ('Rosa', 'Not in the dispensary?'),
              ('Petra', 'The dispensary does the work.'),
              ('Petra', 'The counter does the welcome.'),
              ('Rosa', 'Then I start at the counter.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the counter is '
                 'for.',
          how='Use the place-by-place table. Decide, then listen.',
          example='The counter is for   a) money   b) medicines   '
                  'c) waiting.   Answer: b',
          bank=['the counter', 'the till', 'the dispensary',
                'the consultation room'],
          bank_head='The four places of the tour',
          pics=['shelfunit', 'counttriangle', 'door', 'speech'],
          pairs=[('Money is taken at   a) the counter   b) the till '
                  '  c) the door', 'b'),
                 ('Medicines are made ready in   a) the queue   b) '
                  'the dispensary   c) the till', 'b'),
                 ('On Sunday the pharmacy is   a) open   b) closed   '
                  'c) busy', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Welcome, Rosa. This is Millbrook Pharmacy.',
               pairs=[('This is the ____________.', 'counter'),
                      ('That is the ____________, for the shop '
                       'things.', 'till'),
                      ('Behind the counter is the '
                       '____________.', 'dispensary'),
                      ('And this small door is the consultation '
                       '____________.', 'room'),
                      ('The hours are on the door. Nine to '
                       '____________.', 'six'),
                      ('The name is the ____________.', 'greeting')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What happens only at the counter?  '
                       '(medicines in, medicines out)',
               pairs=[('What happens only at the counter?',
                       'medicines in, medicines out'),
                      ('What is the till for?',
                       'the shop things, and the money'),
                      ('What is behind the counter?',
                       'the dispensary'),
                      ('What is the consultation room for?',
                       'a quiet word, with a door that closes'),
                      ('Why wear the name badge every day?',
                       'the name is the greeting')])),
 dict(title='The greeting that turned a morning', genre='told '
            'experience',
      what='Samir telling Rosa how one warm greeting changed a hard '
           'morning with a long queue',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'One morning the queue was out of the '
                        'door.'),
                  ('R', 'What went wrong?'),
                  ('L', 'The computer was down. Everything was '
                        'slow.'),
                  ('R', 'And people were angry?'),
                  ('L', 'They were. Until Petra did one small '
                        'thing.'),
                  ('R', 'What did she do?')],
      conv_cap='A hard morning, and the small thing that turned '
               'it.',
      fig=F.contrast('TWO WAYS TO MEET A LONG QUEUE',
            'SAY NOTHING', ['The queue grows.',
                            'Nobody knows the waiting time.',
                            'Every minute feels longer.',
                            'People leave angry.'],
            'SAY WHO AND WHEN', ['The queue is greeted.',
                                 'The waiting time is named.',
                                 'Every minute has a number.',
                                 'People wait, and stay calm.'],
            'silence makes it worse', 'a name and a time make it '
            'bearable'),
      fig_cap='The same queue, two mornings. The difference is one '
              'sentence, said early.',
      script=[('Rosa', 'You said one greeting turned a whole '
               'morning. Tell me.'),
              ('Samir', 'It was a Monday, last winter. The '
               'computer was down.'),
              ('Rosa', 'So everything was slow.'),
              ('Samir', 'Everything. The queue was out of the '
               'door.'),
              ('Rosa', 'And nobody said anything?'),
              ('Samir', 'At first, no. We just worked, heads '
               'down.'),
              ('Rosa', 'And the queue?'),
              ('Samir', 'Got angrier. Quiet angry, which is the '
               'worst kind.'),
              ('Rosa', 'So what did Petra do?'),
              ('Samir', 'She came out from behind the counter.'),
              ('Samir', 'She said: good morning, everyone. I am '
               'Petra, the pharmacist.'),
              ('Rosa', 'To the whole queue?'),
              ('Samir', 'To the whole queue. Then: the computer '
               'is down.'),
              ('Samir', 'The waiting time is thirty minutes '
               'today.'),
              ('Rosa', 'She gave them the number.'),
              ('Samir', 'The number, and her name. That was '
               'all.'),
              ('Rosa', 'And it worked?'),
              ('Samir', 'Like a key. People sat down. Two went '
               'for coffee.'),
              ('Samir', 'One man said: thank you for telling '
               'us.'),
              ('Rosa', 'So the greeting is not just for one '
               'person.'),
              ('Samir', 'It is for everybody who is waiting and does not know.'),
              ('Rosa', 'A name and a time.'),
              ('Samir', 'A name and a time. It cost her ten '
               'seconds.'),
              ('Rosa', 'Ten seconds for a whole morning.'),
              ('Samir', 'The cheapest ten seconds in this '
               'shop.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what turned the '
                 'morning.',
          how='Look at the two-queues figure. Decide, then '
              'listen.',
          example='The morning was turned by   a) a faster computer '
                  '  b) a name and a time   c) a bigger team.   '
                  'Answer: b',
          bank=['the computer', 'the queue', 'the greeting',
                'the waiting time'],
          bank_head='The four pieces of the story',
          pics=['flash', 'person', 'speech', 'clock'],
          pairs=[('The computer was   a) new   b) down   c) fast', 'b'),
                 ('Petra spoke to   a) one person   b) the whole '
                  'queue   c) the surgery', 'b'),
                 ('The waiting time she gave was   a) ten   b) '
                  'twenty   c) thirty   minutes', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='It was a Monday, last winter.',
               pairs=[('The queue was out of the '
                       '____________.', 'door'),
                      ('Quiet angry, which is the worst '
                       '____________.', 'kind'),
                      ('She came out from behind the '
                       '____________.', 'counter'),
                      ('The waiting time is ____________ minutes '
                       'today.', 'thirty'),
                      ('The number, and her ____________.', 'name'),
                      ('It cost her ten ____________.', 'seconds')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why was the queue angry?  (slow morning, '
                       'and nobody said anything)',
               pairs=[('Why was the queue angry?',
                       'everything was slow, and nobody said '
                       'anything'),
                      ('What did Petra say first?',
                       'good morning — her name, and her job'),
                      ('What number did she give?',
                       'the waiting time: thirty minutes'),
                      ('What did people do then?',
                       'sat down, stayed calm; two went for '
                       'coffee'),
                      ('What did it cost her?',
                       'ten seconds')])),
],

speaking=[
 dict(title='The first minute, played whole', genre='scripted model',
      rubric='Run a whole first minute: greet, offer, take the '
             'prescription in, give the time, say goodbye with the '
             'name.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and, in your own words, run the minute with your own '
          'names.',
      model=[('You', 'Good morning. My name is Rosa. How can I '
              'help?'),
             ('Patient', 'Good morning. I have a prescription.'),
             ('You', 'Thank you. You can hand it in here.'),
             ('You', 'It is ready at four o’clock today.'),
             ('Patient', 'Four is fine. Thank you.'),
             ('You', 'See you at four, Mr Price.')],
      conv=['Rosa Almeida', 'Mr Price'],
      conv_lines=[('L', 'Good morning. My name is Rosa.'),
                  ('R', 'Good morning. I have a prescription.'),
                  ('L', 'Hand it in here. Ready at four.'),
                  ('R', 'Thank you. See you at four.')],
      frame=[['Change this', 'To this'],
             ['Rosa', 'your own name'],
             ['a prescription', 'what the person brings'],
             ['four o’clock', 'your own time'],
             ['Mr Price', 'the person’s name']],
      fig=F.phrase_box('THE MINUTE, IN FIVE LINES', [
          ('Greet', ['Good morning. My name is Rosa.']),
          ('Offer', ['How can I help?']),
          ('Take in', ['Thank you. Hand it in here.']),
          ('Time', ['It is ready at four o’clock.']),
          ('Goodbye', ['See you at four, Mr Price.'])]),
      fig_cap='A whole first minute in five spoken lines.',
      checklist=['the greeting carried your name',
                 'the offer was a question',
                 'the time used is ready at',
                 'the goodbye carried their name']),
 dict(title='The cold minute, warmed up', genre='register shift',
      rubric='A partner plays a cold counter: no names, no times. '
             'Replay the same minute warm.',
      how='Your partner reads the cold column from the grammar '
          'figure. You give back the warm version, line for line. '
          'Then swap.',
      model=[('Partner', 'Morning.'),
             ('You', 'Good morning. My name is Rosa. How can I '
              'help?'),
             ('Partner', 'Leave it there.'),
             ('You', 'Thank you — you can hand it in here.'),
             ('Partner', 'Come back later.'),
             ('You', 'It is ready at four. We are open to six.')],
      frame=[['Change this', 'To this'],
             ['Morning.', 'a greeting with a name'],
             ['Leave it there.', 'an invitation: hand it in here'],
             ['Come back later.', 'a real time: ready at four'],
             ['silence at the end', 'a goodbye with their name']],
      fig=F.contrast('COLD LINES, WARMED',
            'COLD', ['Morning.', 'Yes?', 'Leave it there.',
                     'Come back later.'],
            'WARM', ['Good morning. My name is Rosa.',
                     'How can I help?',
                     'Hand it in here, thank you.',
                     'Ready at four. See you then.'],
            'correct, and cold', 'the same minute, with trust in '
            'it'),
      fig_cap='Every cold line has a warm version. The grammar is the '
              'same; the names and times are new.',
      checklist=['every cold line got a warm version',
                 'a name appeared in the first line',
                 'a real time replaced later',
                 'the ending was a goodbye, not silence']),
 dict(title='The tour, given by you', genre='role-play with a task',
      rubric='Give a new colleague the one-minute tour: the counter, '
             'the till, the dispensary, the hours.',
      how='Student A gives the tour from the card; Student B is new '
          'and asks one question per place. Then swap cards.',
      model=[('You', 'Welcome. This is the counter — medicines in, '
              'medicines out.'),
             ('New colleague', 'And the till?'),
             ('You', 'That is the till, for the shop things.'),
             ('New colleague', 'Where are the medicines made '
              'ready?'),
             ('You', 'Behind the counter. That is the dispensary.'),
             ('You', 'And the hours are nine to six.')],
      conv=['Rosa Almeida', 'Grace Mensah'],
      conv_lines=[('L', 'This is the counter — medicines in, '
                        'medicines out.'),
                  ('R', 'And the till?'),
                  ('L', 'For the shop things, over there.'),
                  ('R', 'Nine to six, the sign says.')],
      cards=[dict(who='Tour card 1', brief='Show: the counter, the '
                  'till, the queue by the window, the hours nine to '
                  'six. The new colleague asks where to stand and '
                  'when lunch is.'),
             dict(who='Tour card 2', brief='Show: the dispensary, '
                  'the consultation room, the name badges, Sunday '
                  'closed. The new colleague asks what the small '
                  'room is for and who has a badge.')],
      fig=F.step_sequence('THE TOUR, IN FIVE STOPS',
            ['The counter: medicines in, medicines out.',
             'The till: the shop things, and the money.',
             'The dispensary: behind the counter.',
             'The consultation room: a quiet word.',
             'The door: the hours, nine to six.'],
            stop_points=[0],
            note='The marked stop is the counter. Every tour starts '
                 'and ends there.'),
      fig_cap='Five stops, one minute. This is and that is carry '
              'all of it.',
      checklist=['every place got a this is or that is',
                 'the counter came first',
                 'the hours were said with from and to',
                 'the new colleague’s questions got real answers']),
],

reading=[
 dict(title='Why the greeting is work, not politeness',
      genre='textbook extract',
      fig=F.mini_table('WHAT THE GREETING DOES',
            ['In three seconds', 'What the person learns'],
            [['good morning', 'you saw them'],
             ['my name is Rosa', 'a person is responsible'],
             ['how can I help?', 'their turn has started'],
             ['the waiting time is twenty minutes', 'the wait has '
              'a number'],
             ['see you at four, Mr Price', 'they were remembered']],
            highlight=[1]),
      fig_cap='Five small sentences, five real messages. None of '
              'them is just good manners.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which line tells the person that somebody is '
                      'responsible?',
                      'Which line gives the wait a number?']),
      text=[
       'A pharmacy is a shop, and it is not a shop. People walk in '
       'with a cold, with a crying child, with a paper from a '
       'doctor they are worried about. Some are old. Some are in '
       'pain. Almost nobody is there for fun. This is why the '
       'greeting at the counter is not politeness. It is work, and '
       'it does real things.',
       'Start with the name. Good morning is good; good morning, '
       'my name is Rosa is better. The name tells the person that '
       'a real somebody is responsible for them now. A counter '
       'without a name feels like a machine. A counter with a name '
       'feels like a person, and people trust people, not '
       'machines.',
       'Then the offer: how can I help? Four small words, and they '
       'do a big job. They say: your turn has started, and I am '
       'listening. Without them, the person must guess when to '
       'speak. With them, the counter is open, and the visit '
       'begins.',
       'Then the time. Ready at four is a promise with a number. '
       'People can wait a long time if the wait has a number on '
       'it. They cannot wait ten minutes if nobody tells them '
       'anything. The number is the kindness, not the speed.',
       'And at the end, the name again — theirs this time. See '
       'you at four, Mr Price tells the person that they were not '
       'just served. They were remembered. A regular who is '
       'greeted by name comes back for thirty years. Ask any old '
       'pharmacist what built the business. The answer is never '
       'the shelves.',
       'So learn the five lines of this unit the way you learn '
       'the medicines: exactly. Good morning, with your name. How '
       'can I help? Hand it in here. Ready at four. See you then, '
       'with their name. Three seconds each, and together they '
       'are the difference between a counter people use and a '
       'counter people trust.'],
      source=('A clear greeting with a name and a stated waiting '
              'time measurably improves patient experience at '
              'pharmacy counters.',
              'Common service practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Why is a pharmacy not just a shop?  (people '
                       'come worried, or in pain)',
               pairs=[('Why is a pharmacy not just a shop?',
                       'people come worried, old, or in pain'),
                      ('What does the name tell the person?',
                       'a real somebody is responsible for them'),
                      ('What do the four words how can I help do?',
                       'say that their turn has started'),
                      ('Why does the time matter?',
                       'a wait with a number is easy to carry'),
                      ('What does the name at the end do?',
                       'tells them they were remembered'),
                      ('What builds the business?',
                       'the greeting — never the shelves')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why learn the five lines exactly?  (they do '
                       'real work, like the medicines)',
               pairs=[('Why is the greeting called work?',
                       'it does real things: trust, a turn, a '
                       'number'),
                      ('Why is a counter without a name like a '
                       'machine?', 'nobody is responsible'),
                      ('Why can people wait when the wait has a '
                       'number?', 'they can plan; the wait has an '
                       'end'),
                      ('Why does the regular come back?',
                       'they are greeted by name — remembered')])),
 dict(title='One counter, two mornings', genre='annotated scene',
      fig=F.contrast('THE SAME MORNING, TWICE',
            'MORNING ONE', ['Morning.',
                            'Yes?',
                            'Leave it there.',
                            'Come back later.'],
            'MORNING TWO', ['Good morning. My name is Rosa.',
                            'How can I help?',
                            'Hand it in here, thank you.',
                            'Ready at four. See you then, Mr '
                            'Price.'],
            'four lines, no names, no times', 'the same four '
            'lines, with everything in them'),
      fig_cap='The same work, said two ways. Only one of them '
              'builds a pharmacy.',
      pre=dict(rubric='Look at the two mornings. Find three '
                      'things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['which morning has a name in it',
                      'which morning has a time in it',
                      'which morning would bring you back']),
      text=[
       'Here is one counter, on one morning, written out twice. '
       'The same prescription is taken in both times. The same '
       'medicine is ready at the same hour. The difference is '
       'only in the words, and the difference is everything.',
       'Morning one is fast and correct. Morning. Yes? Leave it '
       'there. Come back later. Nothing in it is wrong. The '
       'prescription is taken; the work gets done. But look at '
       'what the person walks away with: no name, no time, no '
       'turn, no goodbye. They know the pharmacy has their paper. '
       'They do not know who has it, or when to come back, or whether somebody saw them at all.',
       'Later is the coldest word at a counter. It is a time with '
       'no number. Is later two o’clock? Five? Tomorrow? The '
       'person comes back too early and waits, or too late and '
       'worries. One missing number makes the afternoon heavy.',
       'Morning two takes perhaps twenty seconds more. Good '
       'morning, my name is Rosa — now somebody is responsible. '
       'How can I help? — now it is their turn. Hand it in here, '
       'thank you — now the paper has a home. Ready at four. See '
       'you then, Mr Price — now the afternoon has a shape, and '
       'the person has a name in their pocket to ask for.',
       'Count what morning two gave: a responsible '
       'person, a started turn, a received paper, a promised '
       'hour, a remembered name. Five real things, carried by the '
       'smallest verb in the language. Was, is, are — the verb be '
       'does not look like much. At a counter, it is the '
       'difference between served and welcomed.',
       'The lesson is short. The work was the same. The words were '
       'different, and the words are the part the person takes '
       'home. Say the warm version until it is a habit, because '
       'on a busy day you will only have time for your habits.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the same in both mornings?  (the '
                       'work and the medicine)',
               pairs=[('What is the same in both mornings?',
                       'the prescription, the work, the hour'),
                      ('What does the person lack after morning '
                       'one?', 'a name, a time, a turn, a goodbye'),
                      ('Why is later the coldest word?',
                       'it is a time with no number'),
                      ('What does ready at four give the '
                       'afternoon?', 'a shape'),
                      ('What five things did morning two give?',
                       'a person, a turn, a received paper, an '
                       'hour, a name'),
                      ('Why practise the warm version now?',
                       'on a busy day you only have your habits')])},
      post=dict(kind='short', rubric='What is cold? Write the warm '
                                     'version.',
               example='“Morning.”  (Good morning. My name is '
                       'Rosa.)',
               pairs=[('“Morning.”',
                       'Good morning. My name is Rosa.'),
                      ('“Yes?”',
                       'How can I help?'),
                      ('“Leave it there.”',
                       'Hand it in here, thank you.'),
                      ('“Come back later.”',
                       'It is ready at four. See you then, Mr '
                       'Price.')])),
 dict(title='The sign on the door is a promise', genre='explainer',
      fig=F.step_sequence('WHAT THE SIGN PROMISES',
            ['Open from nine: somebody is here at nine, ready.',
             'To six: the last person at six is served whole.',
             'Monday to Saturday: the week has a shape.',
             'Closed Sunday: and the sign says where to go '
             'instead.',
             'The waiting time board: today’s number, kept '
             'true.'],
            note='Five promises. A sign that lies once is read '
                 'with doubt for a year.'),
      fig_cap='The sign is the pharmacy speaking while the team is '
              'busy. It must tell the truth.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with the shops you know in your own '
                   'country.',
               items=['What does an opening-hours sign promise, '
                      'exactly?',
                      'What happens to trust when a sign is '
                      'wrong?'],),
      text=[
       'Every pharmacy door carries a small sign: open from nine '
       'to six, Monday to Saturday. It looks like information. It '
       'is really a promise, and this reading is about what it costs when it breaks.',
       'Open from nine does not mean the door is unlocked at '
       'nine. It means that at nine a person is behind the counter, ready. People plan their mornings '
       'around that line. A man comes at ten past nine. If the counter is not really open, the sign '
       'took ten minutes from him, and he remembers it.',
       'To six is the harder promise. It means the person who '
       'arrives at five to six is served — whole, calmly, without '
       'hurry. Closing early turns the sign into a small lie. The '
       'person at the door thinks: the sign is wrong, and maybe '
       'the labels are careless too. Trust in a pharmacy is one '
       'piece, not many.',
       'Closed Sunday is also part of the promise — if the sign '
       'says where to go instead. A closed door with nothing on '
       'it sends a sick person home. A closed door with one line '
       '— tonight, Northgate Pharmacy is open until ten — turns '
       'the same door into help. Closed is allowed. Silent is '
       'not.',
       'Inside, the waiting time board makes a smaller promise: '
       'today the wait is twenty minutes. The number must stay '
       'true, because people decide with it — to wait, or to come '
       'back at four. A board that says twenty when the truth is '
       'forty does the same harm as the wrong hours.',
       'None of this needs long sentences. Open from nine to '
       'six. Ready at four. Twenty minutes today. The grammar is the smallest in the book: be, from, to. '
       'What the unit asks is bigger: that every one of those '
       'little sentences is true. The person outside cannot check '
       'the dispensary. They can check the sign. Let them find '
       'it honest.'],
      source=('Accurate posted hours and stated waiting times are '
              'basic service honesty and drive repeat use.',
              'Common service practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the sign really contain?  (a '
                       'promise, not just information)',
               pairs=[('What is the sign, really?',
                       'a promise, not just information'),
                      ('What does open from nine mean?',
                       'somebody is ready to serve at nine'),
                      ('What does to six promise?',
                       'the person at five to six is served '
                       'whole'),
                      ('What makes a closed door into help?',
                       'one line saying where to go instead'),
                      ('What must the waiting board do?',
                       'the number must stay true'),
                      ('What can the person outside check?',
                       'the sign — so let them find it honest')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the sign-as-promise rule in your own '
              'words.',
          example='The sign is only information.  —  false: it is '
                  'a promise people plan around',
          bank=['open from nine', 'to six', 'closed Sunday',
                'the waiting board'],
          bank_head='The four promises of the reading',
          pics=['clock', 'door', 'calendar', 'counttriangle'],
          pairs=[('Open from nine means ready to serve at nine.',
                  'true'),
                 ('Closing the counter early to be tidy keeps the '
                  'promise.',
                  'false — it turns the sign into a small lie'),
                 ('A closed door needs nothing on it.',
                  'false — it must say where to go instead'),
                 ('The waiting board number can go old.',
                  'false — it must be kept true all day'),
                 ('Trust in a pharmacy is one piece, not many.',
                  'true')])),
],

writing=[
 dict(title='The greeting card by the till', genre='script card',
      rubric='Write the five lines of the first minute on a small '
             'card for a new starter.',
      how='In your own words, one line per move: greet, offer, take '
          'in, time, goodbye.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE LINES',
            [('Greet', 'good morning, with your name'),
             ('Offer', 'how can I help?'),
             ('Take in', 'hand it in here, thank you'),
             ('Time', 'it is ready at — a real hour'),
             ('Goodbye', 'see you then, with their name')],
            callouts=[(0, 'your name goes here — always'),
                      (3, 'a number, never “later”')]),
      fig_cap='Five lines on one card. The names and the number are '
              'what make it work.',
      model=['Good morning. My name is ______. How can I help?',
             'Thank you — you can hand it in here.',
             'It is ready at ______ o’clock today.',
             'We are open until ______ tonight.',
             'See you at ______, Mr / Mrs ______.'],
      scaffold=['The greeting with a name', 'The offer', 'Taking it '
                'in', 'The time, with a number', 'The goodbye with '
                'their name'],
      checklist=['your name was in line one',
                 'the offer was a question',
                 'the time was a number, not later',
                 'their name closed the card']),
 dict(title='The sign for the door', genre='notice',
      rubric='Write the door sign: the hours, the week, and the one '
             'line for when you are closed.',
      how='A person outside reads it in five seconds, in the rain. '
          'Short lines, true numbers.',
      fig=F.contrast('TWO DOOR SIGNS',
            'THE BARE SIGN', ['Open 9–6.',
                              'Closed Sunday.'],
            'THE WORKING SIGN', ['Open from nine to six, Monday to '
                                 'Saturday.',
                                 'Closed Sunday.',
                                 'Tonight after six: Northgate '
                                 'Pharmacy, until ten.'],
            'true, but it leaves you alone', 'true, and it helps '
            'you even when closed'),
      fig_cap='The working sign keeps helping after the door is '
              'locked. That last line is the pharmacy’s manners.',
      model=['MILLBROOK PHARMACY',
             'Open from nine to six, Monday to Saturday.',
             'Closed Sunday.',
             'Tonight after six: Northgate Pharmacy, High Street, '
             'until ten.'],
      scaffold=['The name', 'The hours, with from and to', 'The '
                'closed day', 'Where to go instead'],
      checklist=['the hours used from and to',
                 'the closed day was named',
                 'the sign said where to go instead',
                 'it read in five seconds']),
 dict(title='The waiting time board', genre='board line',
      rubric='Write the three lines of the waiting time board for a '
             'slow morning.',
      how='The truth, a number, and a kindness — nothing else '
          'fits on a board.',
      fig=F.mini_table('THE BOARD, LINE BY LINE',
            ['Line', 'What it carries'],
            [['the fact', 'we are slower than usual today'],
             ['the number', 'the waiting time is thirty minutes'],
             ['the kindness', 'leave your name — we call you when '
              'it is ready']],
            highlight=[1]),
      fig_cap='Three lines. The number is the one people decide '
              'with, so it must stay true.',
      model=['We are slower than usual this morning — sorry.',
             'The waiting time is about thirty minutes.',
             'Leave your name with Samir and come back: we keep '
             'it ready for you.'],
      scaffold=['The honest fact', 'The number', 'The kindness '
                'with a name'],
      checklist=['the fact was honest, no excuses',
                 'the wait had a real number',
                 'the kindness gave people a choice',
                 'the board read in a second']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The first minute, rebuilt',
   kind='order', rubric='Put the five moves of the first minute in '
                        'order.',
   how='Then say which move people miss out when busy, and what it '
       'costs.',
   example='Good morning. My name is Rosa.  —  1',
   bank=['the greeting', 'the offer', 'taking it in', 'the time',
         'the goodbye'],
   bank_head='The five moves these lines belong to',
   pics=['speech', 'tick', 'form', 'clock'],
   pairs=[('Good morning. My name is Rosa.', '1'),
          ('How can I help?', '2'),
          ('Thank you — hand it in here.', '3'),
          ('It is ready at four o’clock.', '4'),
          ('See you at four, Mr Price.', '5')],
   fig=F.step_sequence('THE MINUTE, IN ORDER',
     ['Greet.', 'Offer.', 'Take in.', 'Time.', 'Goodbye.'],
     stop_points=[3],
     note='The marked move is the time. Skip it, and the person '
          'goes home with “later”.'),
   fig_cap='Five moves, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='The computer was   a) new   b) down   c) fast.   '
           'Answer: b',
   bank=['the Monday', 'the coffee', 'the thank you', 'the ten '
         'seconds'],
   bank_head='The four small things to listen for this time',
   pics=['calendar', 'person', 'speech', 'clock'],
   pairs=[('The story happened   a) last winter   b) last week   '
           'c) yesterday', 'a'),
          ('After Petra spoke, two people went   a) home   b) for '
           'coffee   c) to the surgery', 'b'),
          ('One man said   a) hurry up   b) thank you for telling '
           'us   c) nothing', 'b'),
          ('The greeting cost Petra   a) ten seconds   b) ten '
           'minutes   c) nothing', 'a')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'when the story happened'],
      ['the queue', 'what two people did after'],
      ['the moral', 'what one man said']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The whole queue, greeted',
   rubric='The computer is down and the queue is long. Say the '
          'three sentences Petra said — as yourself.',
   how='Student B plays the quiet, angry queue. Say your name, '
       'the problem, and the number. Three minutes, then swap.',
   model=[('You', 'Good morning, everyone. I am ______, the '
           'pharmacist.'),
          ('You', 'Our computer is down, so we are slow today.'),
          ('You', 'The waiting time is about thirty minutes.'),
          ('Queue', '(someone) Thirty minutes? I have a bus at '
           'ten.'),
          ('You', 'Leave your name with me — yours is first '
           'then.'),
          ('You', 'Thank you all for waiting. We are moving.')],
   checklist=['the greeting went to the whole queue',
              'the problem was named honestly',
              'the wait got a number',
              'the person with the bus got an answer'],
   fig=F.conversation('A NAME AND A TIME, FOR EVERYONE',
     dict(name='You', role='greeting the queue', skin='2',
          hair='black', style='short', tunic='teal'),
     dict(name='The queue', role='waiting, quietly angry', skin='4',
          hair='grey', style='short', tunic='plum'),
     [('L', 'Good morning, everyone. I am Rosa, the pharmacist.'),
      ('L', 'Our computer is down, so we are slow today.'),
      ('L', 'The waiting time is about thirty minutes.'),
      ('R', 'Thank you for telling us.'),
      ('L', 'Leave your name if you need to go — we keep it '
       'ready.')],
     note='A name and a number, said early, to everyone at once.'),
   fig_cap='The hardest greeting in the book: the one to a whole '
           'queue.'),
 dict(skill='writing', title='The name badge, written right',
   rubric='Write the two lines of a name badge, and the one '
          'sentence you say while pointing at it.',
   how='The badge is the greeting you wear. First name big, job '
       'under it.',
   model=['ROSA — Pharmacist',
          '“I am Rosa, the pharmacist — ask for me any time.”'],
   scaffold=['The badge: name, then job', 'The sentence that '
             'points at it'],
   checklist=['the name came before the job',
              'the job was one word',
              'the spoken line matched the badge',
              'it invited the person to ask again'],
   fig=F.mini_table('THE BADGE AND THE LINE',
     ['On the badge', 'Out loud'],
     [['ROSA', 'I am Rosa'],
      ['Pharmacist', 'the pharmacist here'],
      ['(worn every day)', 'ask for me any time']],
     highlight=[0]),
   fig_cap='The badge says it all day; the line says it once, '
           'warmly.'),
 dict(skill='reading', title='Warm, or cold?',
   kind='sort', rubric='Write W for a warm counter line and C for a '
                       'cold one.',
   columns=('W', 'C'),
   how='The test: does it carry a name, a number, or an '
       'invitation? Then rewrite one C as a W.',
   example='Good morning. My name is Rosa.  —  W',
   bank=['has a name or number', 'has neither', 'invites the '
         'person', 'leaves them guessing'],
   bank_head='What a counter line can carry',
   pics=['speech', 'cross', 'tick', 'clock'],
   pairs=[('Good morning. My name is Rosa.', 'W'),
          ('Next.', 'C'),
          ('It is ready at four o’clock today.', 'W'),
          ('Come back later.', 'C'),
          ('See you at four, Mr Price.', 'W'),
          ('Leave it there.', 'C')],
   fig=F.contrast('THE TWO KINDS OF LINE',
     'WARM (NAME, NUMBER, INVITE)', ['My name is Rosa.',
                                     'Ready at four.',
                                     'Hand it in here.'],
     'COLD (NONE OF THEM)', ['Next.', 'Come back later.',
                             'Leave it there.'],
     'builds trust in seconds', 'spends trust in seconds'),
   fig_cap='A warm line carries a name, a number, or an '
           'invitation. A cold line carries nothing but the '
           'order.'),
],

fluency=dict(
  title='The first minute, three times',
  rubric='Run the first minute out loud, with three different '
         'partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. The same minute every time. Nothing new '
      'goes in.',
  content=['Good morning. My name is Rosa. How can I help?',
           'Thank you — you can hand it in here.',
           'It is ready at four o’clock today.',
           'We are open until six tonight.',
           'The queue starts here, by the window.',
           'See you at four, Mr Price.'],
  words=['the counter', 'the queue', 'the prescription',
         'the opening hours', 'to greet', 'to serve', 'to collect',
         'to hand in'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can run a whole first minute at the counter — a '
        'greeting with your name, an offer, a received '
        'prescription, a true time, and a goodbye with their name '
        '— on the smallest verb in the language.',
  ask='Which line fell out first when you spoke faster — and '
      'which one, if lost, makes the counter cold again?',
  icons=['speech', 'form', 'clock', 'tick']),

cases_intro='Three short cases from real counters. Each one can be '
            'answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words you '
            'need are under each case.',
cases=[
 dict(tier='B', title='The man at five to six',
  situation=['It is five to six. The team is tidying, the tills '
             'are counted, and a man comes in with a prescription '
             'in his hand. He says: the sign says six. He is '
             'right.',
             'Grace is tired and the bus leaves at ten past. The '
             'sign on the door is still a promise.'],
  who=['Grace Mensah'],
  facts=['The sign says open to six.',
         'The man arrived before six.',
         'The team is tired and nearly closed.',
         'A sign that lies once is doubted for a year.'],
  question='What does Grace say, and what happens to the '
           'prescription?',
  questions=['What exactly does the sign promise this man?',
             'What does it cost to serve him whole — and to turn '
             'him away?',
             'What can Grace say so he knows he is welcome, not a '
             'problem?'],
  words=['the opening hours', 'to serve', 'the counter',
         'to hand in', 'to greet'],
  language=[('Welcoming, even now', ['Good evening — yes, we are '
                                     'open until six.',
                                     'Hand it in here; you are in '
                                     'time.']),
            ('Keeping the promise', ['The sign says six, so six '
                                     'it is.',
                                     'A person at five to six is '
                                     'served whole, not '
                                     'hurried.']),],
  how='In threes. Five minutes. One person plays the tired team; '
      'the greeting must still be warm.',
  point='You can keep the sign honest at the hardest minute of the '
        'day — the last one — because open to six is a promise '
        'about five to six, not about the middle of the day.',
  ask='Say the first sentence to the man at five to six, so he '
      'feels in time and not in the way.',
  note='The team is not lazy; they are tired, and the bus is '
       'real. The case is about what the sign means, not about '
       'who is good.',
  icons=['clock', 'door', 'form', 'tick'],
  guidance=('Common practice', 'Posted opening hours are honoured '
            'to the last minute; late arrivals are served fully',
            'Common service practice, 2025–2026.')),
 dict(tier='C', title='The queue with no number',
  situation=['A slow Saturday. The queue reaches the door, the '
             'waiting board still says ten minutes from the quiet '
             'morning, and the real wait is forty. Nobody has '
             'said anything to the queue yet.',
             'Samir can feel the mood turning. The board, like '
             'the sign, is a promise.'],
  who=['Samir Haddad'],
  facts=['The board says ten minutes; the truth is forty.',
         'Nobody has spoken to the queue.',
         'People are deciding with the wrong number.',
         'The mood is turning quiet and angry.'],
  question='What does Samir change first — the board, or the '
           'silence?',
  questions=['Which does more harm right now: the old number, '
             'or the silence?',
             'What are the three sentences to say to the whole '
             'queue?',
             'How does the board stay true for the rest of the '
             'day?'],
  words=['the queue', 'the waiting time', 'to greet', 'to serve',
         'the sign'],
  language=[('Fixing the number', ['The board says ten; the truth '
                                   'is forty. Change it first.',
                                   'People decide with the '
                                   'number, so the number comes '
                                   'first.']),
            ('Breaking the silence', ['Good morning, everyone — I '
                                      'am Samir.',
                                      'The wait is forty minutes '
                                      'today. Leave your name if '
                                      'you need to go.'])],
  how='In threes. Five minutes. Decide the order: board first or speech first, and say why.',
  point='You can turn a bad queue with a true number and a name — '
        'and the old board must die first, because a wrong '
        'number keeps lying even while you speak.',
  ask='Say the three sentences to the queue, and name what you '
      'change on the board.',
  note='Both answers can be right; what is wrong is leaving both the board and the silence as they are.',
  icons=['counttriangle', 'person', 'speech', 'clock']),
 dict(tier='C', title='The regular who was not greeted',
  situation=['Mrs Abadi has collected her medicines at Millbrook '
             'every month for nine years. Today a new assistant '
             'serves her quickly and correctly — and asks her '
             'name, asks her address, and calls her “next”.',
             'She says nothing, but Rosa sees her face. Correct '
             'is not the same as welcomed.'],
  who=['Rosa Almeida'],
  facts=['Mrs Abadi is a regular of nine years.',
         'The service was fast and correct.',
         'She was treated as a stranger.',
         'Regulars notice when the welcome disappears.'],
  question='What does Rosa do — for Mrs Abadi now, and for the '
           'new assistant after?',
  questions=['What did Mrs Abadi lose today, if nothing went '
             'wrong?',
             'What does Rosa say to her before she leaves?',
             'How is the new assistant taught this without making it her fault?'],
  words=['the regular', 'to greet', 'to serve', 'the counter',
         'the name badge'],
  language=[('Repairing now', ['Mrs Abadi — good morning. How is '
                               'the new knee?',
                               'This is our new colleague; she '
                               'will know you next month.']),
            ('Teaching after', ['Nothing was wrong, and something '
                                'was missing.',
                                'A regular is greeted by name; '
                                'the book at the counter shows '
                                'who they are.'])],
  how='In threes. Five minutes. Play the repair first, then the '
      'quiet word with the new assistant.',
  point='You can repair a cold minute with one warm sentence that '
        'uses the person’s name — and teach the lesson as '
        'something missing, not something wrong.',
  ask='Say the sentence to Mrs Abadi, and then the one to the new '
      'assistant.',
  note='The new assistant did nothing wrong. The lesson is the '
       'difference between correct and welcomed — the whole '
       'lesson of this unit.',
  icons=['person', 'speech', 'tick', 'book']),
],

end_fig_title='THE FIRST MINUTE, IN ONE PICTURE',
end_fig_steps=['The greeting: good morning, with your name — somebody '
               'is responsible.',
               'The offer: how can I help? — the turn has started.',
               'Taking it in: hand it in here — the paper has a '
               'home.',
               'The time: ready at four — a promise with a number.',
               'The goodbye: see you then, with their name — '
               'remembered, not just served.',
               'The sign and the board: the same promises, written '
               'down and kept true.'],
end_fig_note='Six lines. If you only remember one, remember: a name '
             'and a number, early.',
end_fig_cap='The whole of Unit 1 on one page.',

p1_recap=['You have met the five moves of the first minute, and the '
          'idea under them: the greeting is work, not politeness.',
          'You have met the counter, the queue, and the sign — the '
          'places where the words happen.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['speech', 'form', 'clock', 'tick'],
p2_recap=['Eight terms you can now use: the counter, the queue, the '
          'prescription, the opening hours, to greet, to serve, to '
          'collect, to hand in.',
          'Ten sentences that carry the first minute, from good '
          'morning to see you at four.'],
p2_ask='Which three of the eight terms would you need for one '
       'first minute?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['speech', 'form', 'person', 'clock'],
p4_recap=['The verb be carries the minute: I am, this is, we are '
          'open, it is ready.',
          'From and to carry the hours; the names — yours and theirs — carry the welcome.'],
p4_ask='Say who you are, what this room is, and when you are '
       'here — with am, is and are.',
p10_recap=['You can greet, offer, take in, give a true time, and '
           'say goodbye with a name.',
           'You can write the card, the sign, and the board — and '
           'keep all three honest.',
           'Unit 2 takes the prescription you just received and '
           'reads it, line by line.'],
p10_ask='Run the first minute for the person next to you, from '
        'memory, ending with their name.',
)

for _i, _pt in enumerate([
    'You now know the five moves of a first visit, and that two '
    'names and one number carry all of them.',
    'You now know the places of the pharmacy — and that the '
    'counter is where every unit of this book will happen.',
    'You now know the greeting works on a whole queue too: a name '
    'and a true number, said early, for everyone.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What are the two names in the visit, '\
                           'and where does each one come?'
U['listening'][1]['ask'] = 'What is the counter for, and what is '\
                           'the till for?'
U['listening'][2]['ask'] = 'What did Petra say to the queue, and '\
                           'what did it cost her?'

for _i, _pt in enumerate([
    'You can run the whole first minute, with your name at the '
    'start and theirs at the end.',
    'You can warm every cold line with a name, a number, or an '
    'invitation.',
    'You can give the one-minute tour with this is and that is, '
    'ending on the hours.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The greeting is work: it hands over a responsible person, a '
    'started turn, and a wait with a number.',
    'One counter, two mornings: the work was the same, and the '
    'words were the part the person took home.',
    'The sign is a promise — open from nine means ready at nine, '
    'and to six means whole at five to six.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A greeting card holds five lines; the names and the number '
    'make them work.',
    'A door sign keeps helping after the door is locked, if it '
    'says where to go instead.',
    'A waiting board carries a fact, a number, and a kindness — '
    'and the number must stay true.']):
    U['writing'][_i]['point'] = _pt
