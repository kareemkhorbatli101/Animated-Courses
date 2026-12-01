# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='A2.1',
allow=['topic', 'topics', 'chat', 'chats', 'ball', 'magic', 'thread', 'threads'],
title='Small Talk: The Questions People Ask',
strap='CEFR A2.1  ·  Grammar: questions with do, does and have '
      'you  ·  The two-minute talks at bus stops and doorways, '
      'and the small questions that hold them up',
threads={'domain': ['the weather', 'the weekend', 'the small '
                    'talk'],
         'function': ['opening a chat', 'asking and answering '
                      'lightly', 'closing a chat warmly']},
can_do=['open a small talk with the weather, the day or the '
        'street',
        'ask the small questions: do you live near here? does '
        'the bus come often?',
        'answer lightly and ask something back',
        'keep a chat going for two minutes with a stranger',
        'close a chat warmly: have a good one — see you'],
recycles='Unit 1’s names and greetings, and Unit 3’s '
         'street — small talk lives on both.',
prepares='Unit 8, where the chat sits down to eat, and Unit 9, '
         'where the questions turn to family.',

warm=['Think of a stranger you talked with this week — a queue, '
      'a bus, a lift. Who started it, and with what words?',
      'Small talk is small on purpose. What is it really for, '
      'if not for information?',
      'In your country, what do strangers talk about — and what '
      'do they never ask?'],
warm_fig=F.mini_table('A SMALL TALK, STEP BY STEP',
    ['Step', 'What you say'],
    [['the opener', 'cold today! — it looks like rain'],
     ['the small question', 'do you live near here?'],
     ['the light answer', 'just there — number six. And '
      'you?'],
     ['the back-and-forth', 'one question each, like a small '
      'ball game'],
     ['the warm close', 'this is my bus — have a good '
      'one!']],
    highlight=[3]),
warm_fig_cap='Five steps. The back-and-forth is the heart: one '
             'question each, like a ball passed.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE CHAT',
    [('the weather', 'umbrella'), ('the weekend', 'calendar'),
     ('the small talk', 'speech'), ('to chat', 'person'),
     ('to agree', 'tick')], cols=5,
    note='Five words. You will hold a whole two-minute chat '
         'with them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of a small talk: the '
             'opener, the small question, the light answer, '
             'the back-and-forth, and the warm close.',

preview_intro='Everything in this unit uses these eight terms '
              'and these ten sentences. Read this page first. '
              'Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 4',
set_fig_cap='The eight terms you will be able to use by the '
            'end of this unit.',
set=[
 dict(term='the weather', pos='noun', thread='domain',
      definition='the sky and its moods — everybody’s '
                 'first topic',
      example='The weather opens more doors than any key.',
      collocation='nice weather  ·  talk about the '
                  'weather', recycle=[5, 8]),
 dict(term='the weekend', pos='noun', thread='domain',
      definition='Saturday and Sunday — the second safe '
                 'topic',
      example='Any plans for the weekend?',
      collocation='at the weekend  ·  a quiet weekend', recycle=[8, 9]),
 dict(term='the small talk', pos='noun', thread='domain',
      definition='the light talk between strangers and '
                 'neighbours',
      example='Small talk is small on purpose.',
      collocation='make small talk  ·  two minutes of small '
                  'talk', recycle=[8, 10]),
 dict(term='the question', pos='noun', thread='domain',
      definition='the small ask that keeps a chat alive',
      example='A good question is a ball passed, not a '
              'test.',
      collocation='a small question  ·  ask a question '
                  'back', recycle=[9, 10]),
 dict(term='to chat', pos='verb', thread='function',
      definition='to talk lightly, for the talk itself',
      example='We chat at the bus stop most mornings.',
      collocation='chat with a neighbour  ·  a quick '
                  'chat', recycle=[8, 9]),
 dict(term='to ask', pos='verb', thread='function',
      definition='to put a question to a person',
      example='Ask something light, and ask something '
              'back.',
      collocation='ask about the weekend  ·  ask something '
                  'back', recycle=[9, 10]),
 dict(term='to answer', pos='verb', thread='function',
      definition='to give words back to a question',
      example='Answer lightly: not bad — and you?',
      collocation='answer a question  ·  answer with a '
                  'smile', recycle=[9, 10]),
 dict(term='to agree', pos='verb', thread='function',
      definition='to say yes to what the other person said',
      example='Cold today! — It is! Agreeing starts more '
              'chats than asking.',
      collocation='agree about the weather  ·  nod and '
                  'agree', recycle=[8, 10]),
],
set_note='Eight terms. Say each one out loud twice before '
         'you go on.',
receptive=[
 dict(term='it looks like rain', definition='the sky says '
      'rain is coming — a perfect opener',
      example='It looks like rain. — It does!'),
 dict(term='not bad', definition='the light answer that '
      'means fine',
      example='How is the day going? — Not bad, not bad.'),
 dict(term='fine, thanks', definition='the standard answer '
      'to how are you',
      example='How are you? — Fine, thanks. And you?'),
 dict(term='and you?', definition='the two words that pass '
      'the ball back',
      example='Not bad. And you?'),
 dict(term='how was your weekend?', definition='the Monday '
      'question — learn it as one piece',
      example='How was your weekend? — Quiet, thanks.'),
 dict(term='any plans?', definition='the Friday question',
      example='Any plans for the weekend?'),
 dict(term='have a good one', definition='the warm close '
      'for any day',
      example='This is my bus — have a good one!'),
 dict(term='see you around', definition='the goodbye that '
      'expects another chat',
      example='See you around, Tunde.'),
 dict(term='busy', definition='full of things to do',
      example='Busy day? — Very. And yours?'),
 dict(term='quiet', definition='calm, with little '
      'happening',
      example='A quiet weekend, thanks. Just the flat and '
              'the market.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They open, carry and close a '
               'two-minute chat with anybody.',
phrases=[
 ('Opening',
  ['Cold today! — It is!',
   'It looks like rain. — It does!']),
 ('The small questions',
  ['Do you live near here?',
   'Does this bus come often?']),
 ('Answering, and passing back',
  ['Not bad, thanks. And you?',
   'Quiet weekend — just the market. Any plans for '
   'yours?']),
 ('Closing warmly',
  ['This is my bus — have a good one!',
   'Good to chat. See you around!']),
],
phrase_note='Do opens questions about you and I; does about '
            'he, she and it; have you had asks about the day '
            'so far. And learn the two magic words: and '
            'you? — they keep every chat alive.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the small-talk table above. Do this before you '
      'read anything else in this unit.',
  pairs=[('the weather', 'the sky and its moods — the first '
          'topic'),
         ('the weekend', 'the second safe topic'),
         ('the small talk', 'the light talk between '
          'strangers'),
         ('to chat', 'to talk lightly, for the talk '
          'itself'),
         ('to answer', 'to give words back to a question'),
         ('to agree', 'to say yes to what was said')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term '
                         'is used once.',
      example='The weather opens more doors than any key.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ opens more doors than any '
              'key.', 'weather'),
             ('Any plans for the ____________?', 'weekend'),
             ('____________ ____________ is small on '
              'purpose.', 'Small talk'),
             ('A good ____________ is a ball passed, not a '
              'test.', 'question'),
             ('We ____________ at the bus stop most '
              'mornings.', 'chat'),
             ('____________ something light, and '
              '____________ something back.', 'Ask'),
             ('____________ lightly: not bad — and '
              'you?', 'Answer'),
             ('Cold today! — It is! To ____________ starts '
              'more chats than asking.', 'agree')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the '
             'one that does not, and say why.',
      how='Say your reason out loud. More than one reason '
          'can be right.',
      example='the weather / the weekend / the street / to '
              'chat  —  to chat is a verb, the others are '
              'topics',
      bank=['a topic', 'something you do', 'an answer', 'a '
            'goodbye'],
      bank_head='The four groups these words fall into',
      pics=['umbrella', 'person', 'speech', 'door'],
      pairs=[('the weather / the weekend / the street / to '
              'chat', 'to chat'),
             ('to ask / to answer / to agree / the '
              'question', 'the question'),
             ('not bad / fine, thanks / and you? / the '
              'weekend', 'the weekend'),
             ('have a good one / see you around / good to '
              'chat / do you live near here?', 'do you '
              'live near here?'),
             ('ask / answer / agree / weather', 'weather')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='nice weather',
      how='These are the words that live together. Learn '
          'them in pairs.',
      pairs=[('nice ____________', 'weather'),
             ('at the ____________', 'weekend'),
             ('make small ____________', 'talk'),
             ('a quick ____________', 'chat'),
             ('ask something ____________', 'back'),
             ('____________ a good one', 'have')]),
 dict(kind='short', rubric='Say these out loud to your '
                           'partner. Then write them.',
      example='Open with the sky.  (It looks like rain. — '
              'It does!)',
      how='Use the sentences from the preview page. Then '
          'open three chats about the weather in your own '
          'town this week.',
      pairs=[('Open with the sky.',
              'It looks like rain. — It does!'),
             ('Ask where they live.',
              'Do you live near here?'),
             ('Ask about the bus.',
              'Does this bus come often?'),
             ('Answer and pass back.',
              'Not bad, thanks. And you?'),
             ('Ask the Friday question.',
              'Any plans for the weekend?'),
             ('Close warmly.',
              'This is my bus — have a good one!')]),
],

g_point='questions with do, does and have you',
g_source='the small-talk sentences on the preview page',
g_rule=['You and I take do: do you live near here?',
        'He, she and it take does: does this bus come '
        'often?',
        'The day so far takes have you: have you had '
        'lunch?',
        'The short answers stay short: yes, I do; no, it '
        'does not.',
        'The best answers add one small thing, then pass '
        'back: just there — and you?'],
g_mnemonic_title='FOUR SHAPES OF THE SMALL QUESTION',
g_mnemonic=[('do you …?', 'the question to a person',
             'Do you live near here?', 'person'),
            ('does it …?', 'the question about a thing',
             'Does this bus come often?', 'bus'),
            ('have you …?', 'the question about the day so '
             'far',
             'Have you had lunch?', 'cup'),
            ('and you?', 'the ball, passed back',
             'Not bad. And you?', 'send')],
g_mnemonic_cap='A person, a thing, the day so far, and the '
               'pass-back: four shapes keep any chat '
               'alive.',
g_mnemonic_note='If you only learn one thing, learn and '
                'you? — the smallest question in English, '
                'and the one that makes all the others '
                'work.',
g_fig=('TWO WAYS TO WAIT FOR A BUS', 'THE WALL',
       ['(silence)',
        '(a look at the sky)',
        '(a look at the phone)',
        '(the bus comes; nothing happened)'],
       'THE CHAT',
       ['Cold today! — It is!',
        'Does this bus come often? — Every ten minutes.',
        'Do you live near here? — Just there. And you?',
        'This is mine — have a good one!'],
       'two strangers, four metres, zero words', 'two '
       'minutes, and the stop has one more face in it'),
g_fig_cap='The same bus stop, twice. The chat costs four '
          'questions and buys a face you know.',
g_tasks=[
 dict(kind='gap', rubric='Write do, does, or have.',
      example='____________ you live near here?  →  Do',
      pairs=[('____________ you live near here?', 'Do'),
             ('____________ this bus come often?', 'Does'),
             ('____________ you had lunch?', 'Have'),
             ('____________ she work at the cafe?', 'Does'),
             ('____________ you know Mei’s '
              'shop?', 'Do'),
             ('____________ you been here long?', 'Have')]),
 dict(kind='short', rubric='Rewrite each wall moment as a '
                           'chat line.',
      example='(silence)  →  Cold today!',
      pairs=[('(silence)',
              'Cold today!'),
             ('(a look at the sky)',
              'It looks like rain. — It does!'),
             ('(a look at the phone)',
              'Does this bus come often?'),
             ('(the bus comes; nothing happened)',
              'This is mine — have a good one!'),
             ('(a nod, nothing more)',
              'Do you live near here?'),
             ('(the queue stands in silence)',
              'Busy day? — Very. And yours?')]),
 dict(kind='short', rubric='Answer from the small-talk '
                           'table at the start of this '
                           'unit.',
      example='What opens the chat?  (the weather: cold '
              'today!)',
      pairs=[('What opens the chat?', 'the weather: cold '
              'today!'),
             ('What comes after the opener?', 'the small '
              'question'),
             ('What makes an answer light?', 'short, warm, '
              'and passed back'),
             ('What is the back-and-forth like?', 'a small '
              'ball game — one question each'),
             ('What closes the chat?', 'the warm close: '
              'have a good one'),
             ('Why is the heart the back-and-forth?',

              'because a chat is passing, not '
              'testing')]),
 dict(kind='gap', rubric='Find what is wrong in each line '
                         'and write the right word.',
      example='Do she work at the cafe?  →  Does',
      pairs=[('Do she work at the cafe?', 'Does'),
             ('Does you live near here?', 'Do'),
             ('Have you have lunch?', 'had'),
             ('Yes, I does.', 'do'),
             ('No, it do not.', 'does'),
             ('Not bad. And yours you?', 'And you?')]),
],

listen_intro='Three recordings. Each one is short. Do the '
             'task before you listen, then the task while '
             'you listen, then the task after. The '
             'transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='Two minutes at the bus stop', genre='street '
            'exchange',
      what='Amal and Tunde, off duty, waiting for the same '
           'bus — a whole small talk, opener to close',
      speakers=['Tunde Okafor', 'Amal Haddad'],
      conv_lines=[('L', 'Cold today!'),
                  ('R', 'It is! Does this bus come '
                        'often?'),
                  ('L', 'Every ten minutes. Do you live '
                        'near here?'),
                  ('R', 'Just there — Maple Court. And '
                        'you?'),
                  ('L', 'Two streets over. I drive the '
                        'nine, usually.'),
                  ('R', 'Then I will see you around!')],
      conv_note='Six turns: the opener, two small '
                'questions, the pass-back, the close.',
      conv_cap='A whole small talk, passed like a ball and '
               'closed warm.',
      fig=F.step_sequence('THE CHAT, MOVE BY MOVE',
            ['The opener: the weather, agreed with.',
             'The first small question: about the thing '
             'you share — the bus.',
             'The second: about the person, lightly — do '
             'you live near here?',
             'The pass-back, every time: and you?',
             'The close, warm and free: have a good '
             'one!'],
            note='Five moves. Listen for the two magic '
                 'words that keep it going.'),
      fig_cap='The shape of the chat, before you hear '
              'it.',
      script=[('Amal', 'Oh — hello, Tunde! No bus for you today?'),
              ('Tunde', 'Day off. Today the bus carries '
               'me.'),
              ('Amal', 'Cold today!'),
              ('Tunde', 'It is! Winter is coming the '
               'slow way.'),
              ('Amal', 'Does this bus come often? I '
               'usually walk.'),
              ('Tunde', 'Every ten minutes. Eight, on '
               'good days.'),
              ('Amal', 'That is better than my old '
               'city.'),
              ('Tunde', 'Do you miss it? Your old '
               'city?'),
              ('Amal', 'Some days. The sea, mostly.'),
              ('Amal', 'And you — do you live near here?'),
              ('Tunde', 'Two streets over, by the '
               'school. Fifteen years now.'),
              ('Amal', 'Fifteen! So you know '
               'everything.'),
              ('Tunde', 'I know the buses and the '
               'bakeries. The rest changes.'),
              ('Amal', 'Have you had breakfast? The '
               'bakery smell is everywhere.'),
              ('Tunde', 'I have. Two of those rolls — I '
               'am a regular.'),
              ('Amal', 'Mei says everyone is a regular '
               'somewhere.'),
              ('Tunde', 'And where are you a regular, '
               'after one month?'),
              ('Amal', 'Mei’s shop, the bakery — '
               'and this bus stop, now.'),
              ('Tunde', 'Fast work. The city likes '
               'you.'),
              ('Tunde', 'Mei is right. Ah — here it '
               'comes.'),
              ('Amal', 'Well! That was a very fast ten minutes.'),
              ('Tunde', 'Good chats always make fast buses. After you.'),
              ('Amal', 'Have a good day off, Tunde!'),
              ('Tunde', 'Have a good one, Amal. See you '
               'around!')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the two magic '
                 'words.',
          how='Use the move-by-move figure. Decide, then '
              'listen.',
          example='The magic words are   a) cold today   '
                  'b) and you?   c) ten minutes.   '
                  'Answer: b',
          bank=['the opener', 'the questions', 'the '
                'pass-back', 'the close'],
          bank_head='The moves of the chat',
          pics=['umbrella', 'speech', 'send', 'door'],
          pairs=[('Tunde is at the stop because   a) it is '
                  'his day off   b) his bus broke   c) he '
                  'is working', 'a'),
                 ('The bus comes every   a) five minutes   '
                  'b) ten minutes   c) hour', 'b'),
                 ('Tunde has lived there for   a) five '
                  'years   b) fifteen years   c) a '
                  'year', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='Day off. Today the bus carries '
                       'me.',
               pairs=[('Winter is coming the slow '
                       '____________.', 'way'),
                      ('Every ten minutes. Eight, on good '
                       '____________.', 'days'),
                      ('Some days. The ____________, '
                       'mostly.', 'sea'),
                      ('I know the buses and the '
                       '____________.', 'bakeries'),
                      ('Good chats make fast '
                       '____________.', 'buses'),
                      ('Have a good one, Amal. See you '
                       '____________!', 'around')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What opens the chat?  (the cold — '
                       'agreed with at once)',
               pairs=[('What opens the chat?',
                       'the cold — cold today! — agreed '
                       'with at once'),
                      ('What two small questions does Amal '
                       'ask?',
                       'does the bus come often; do you '
                       'live near here'),
                      ('What does Amal miss, some days?',
                       'the sea, mostly'),
                      ('What does Tunde know after '
                       'fifteen years?',
                       'the buses and the bakeries — the '
                       'rest changes'),
                      ('What makes fast buses?',
                       'good chats')])),
 dict(title='The three safe doors', genre='friendly '
            'coaching',
      what='Jonas telling Amal which topics open strangers, '
           'and which questions stay shut',
      speakers=['Jonas Weber', 'Amal Haddad'],
      conv_lines=[('L', 'Three doors are always open: '
                        'the weather, the place, the '
                        'day.'),
                  ('R', 'And the shut ones?'),
                  ('L', 'Money, age, and anything a '
                        'doctor would ask.'),
                  ('R', 'Open doors first, then.'),
                  ('L', 'And one question at a time. A '
                        'chat is not a form.'),
                  ('R', 'Passed, not tested.')],
      conv_cap='Three open doors, three shut ones, and one '
               'question at a time.',
      fig=F.mini_table('THE DOORS OF SMALL TALK',
            ['Door', 'Example'],
            [['the weather — always open', 'cold today! — '
              'it looks like rain'],
             ['the place you share — open', 'does this '
              'bus come often?'],
             ['the day and the weekend — open', 'busy '
              'day? any plans?'],
             ['money and age — shut', 'how much do you '
              'earn? how old are you?'],
             ['the body and the heart — shut', 'questions '
              'a doctor would ask']],
            highlight=[0]),
      fig_cap='Five doors. Strangers walk through the open '
              'three; friends, much later, may knock on '
              'the others.',
      script=[('Amal', 'Jonas, my words all left me at the market today.'),
              ('Amal', 'A man chatted to me, and I had no questions at all.'),
              ('Jonas', 'Because you looked for a clever '
               'one. Small talk hates clever.'),
              ('Amal', 'What does it like?'),
              ('Jonas', 'Three doors, always open.'),
              ('Jonas', 'The weather. The place you share. The day or the weekend.'),
              ('Amal', 'That is all?'),
              ('Jonas', 'That is all. Cold today. Busy day?'),
              ('Jonas', 'Pick any door; they all open.'),
              ('Amal', 'And the shut doors?'),
              ('Jonas', 'Money. Age. And anything a doctor would ask.'),
              ('Jonas', 'Those doors open from inside, much later, or never.'),
              ('Amal', 'In my old city, people ask about '
               'family in the first minute.'),
              ('Jonas', 'And here that door opens slower.'),
              ('Jonas', 'Every country draws the line in its own place.'),
              ('Amal', 'How do I find the line?'),
              ('Jonas', 'Watch what they ask you.'),
              ('Jonas', 'The questions people ask are the questions they welcome.'),
              ('Amal', 'So I can follow, like with the '
               'names.'),
              ('Jonas', 'Follow, and pass. One question, then let one come back.'),
              ('Jonas', 'A chat is not a form to fill.'),
              ('Amal', 'One at a time. Passed, not '
               'tested.'),
              ('Jonas', 'And when in doubt, agree with the sky.'),
              ('Jonas', 'Cold today! It never, ever fails.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what small '
                 'talk hates.',
          how='Use the doors table. Decide, then listen.',
          example='Small talk hates   a) the weather   b) '
                  'clever questions   c) buses.   Answer: '
                  'b',
          bank=['the open doors', 'the shut doors', 'the '
                'line', 'the pass'],
          bank_head='The parts of the coaching',
          pics=['door', 'cross', 'balance', 'send'],
          pairs=[('The three open doors are the weather, '
                  'the place, and   a) money   b) the day '
                  '  c) age', 'b'),
                 ('The shut doors open   a) from inside, '
                  'later   b) with better questions   c) '
                  'never, anywhere', 'a'),
                 ('You find the line by   a) asking '
                  'directly   b) watching what they ask '
                  'you   c) a book', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='Because you looked for a clever '
                       'one.',
               pairs=[('Small talk hates '
                       '____________.', 'clever'),
                      ('Three doors, always '
                       '____________.', 'open'),
                      ('Those doors open from '
                       '____________, much later, or '
                       'never.', 'inside'),
                      ('Every country draws the '
                       '____________ in its own '
                       'place.', 'line'),
                      ('The questions people ask are the '
                       'questions they '
                       '____________.', 'welcome'),
                      ('And when in doubt, agree with the '
                       '____________.', 'sky')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What are the three open doors?  '
                       '(the weather, the shared place, '
                       'the day)',
               pairs=[('Why did Amal freeze at the '
                       'market?',
                       'she looked for a clever question '
                       '— and small talk hates clever'),
                      ('What are the three open doors?',
                       'the weather, the place you share, '
                       'the day or weekend'),
                      ('What are the shut ones?',
                       'money, age, and anything a doctor '
                       'would ask'),
                      ('How do you find each '
                       'country’s line?',
                       'watch what they ask you — asked '
                       'questions are welcome '
                       'questions'),
                      ('What never fails?',
                       'agreeing with the sky: cold '
                       'today!')])),
 dict(
      title='Ten years of two minutes', genre='told '
            'experience',
      what='Mrs Devi on her oldest neighbour — and what ten '
           'years of doorway chats quietly built',
      speakers=['Mrs Devi', 'Amal Haddad'],
      conv_lines=[('L', 'Mr Petrov and I have talked for '
                        'ten years. Never more than two '
                        'minutes.'),
                  ('R', 'Two minutes a day, for ten '
                        'years.'),
                  ('L', 'The weather, the stairs, the '
                        'birds. Small things '
                        'only.'),
                  ('R', 'And yet you know him.'),
                  ('L', 'When his light stays off, I '
                        'knock. That is what the two '
                        'minutes built.'),
                  ('R', 'A rope, made of small '
                        'threads.')],
      conv_cap='Ten years of small talk, and what it '
               'quietly built.',
      fig=F.contrast('TWO MINUTES A DAY, TWO WAYS',
            'WITHOUT THE CHATS', ['Ten years on one '
                                  'landing.',
                                  'Nods only; names '
                                  'unknown.',
                                  'A light stays off; '
                                  'nobody notices.',
                                  'Help cannot find a '
                                  'door it does not '
                                  'know.'],
            'WITH THE CHATS', ['Ten years of two-minute '
                               'talks.',
                               'The weather, the '
                               'stairs, the birds.',
                               'A light stays off; Mrs '
                               'Devi knocks.',
                               'The small threads held '
                               'a real weight.'],
            'nothing was built, so nothing holds', 'small '
            'threads, woven long, hold real weight'),
      fig_cap='The same ten years, two ways. Small talk is '
              'how neighbours quietly build the rope.',
      script=[('Amal', 'Mrs Devi, how long have you known '
               'Mr Petrov upstairs?'),
              ('Mrs Devi', 'Ten years. And we have never '
               'talked for more than two minutes.'),
              ('Amal', 'Two minutes?'),
              ('Mrs Devi', 'At the door. On the stairs.'),
              ('Mrs Devi', 'The weather, the birds, the broken step.'),
              ('Amal', 'Small talk only, for ten '
               'years.'),
              ('Mrs Devi', 'Small talk only. And listen '
               'to what it made.'),
              ('Mrs Devi', 'I know his tea is black.'),
              ('Mrs Devi', 'I know his daughter rings on Sundays.'),
              ('Mrs Devi', 'I know his knee hates the rain.'),
              ('Amal', 'He told you all that?'),
              ('Mrs Devi', 'Two minutes at a time.'),
              ('Mrs Devi', 'Nobody tells you their life. They hand it over in small pieces.'),
              ('Amal', 'And you kept the pieces.'),
              ('Mrs Devi', 'That is the job of the two minutes.'),
              ('Mrs Devi', 'Now — last winter, his light did not come on one evening.'),
              ('Amal', 'You noticed the light?'),
              ('Mrs Devi', 'Ten years of chats teaches you a building’s habits.'),
              ('Mrs Devi', 'I went up and knocked.'),
              ('Amal', 'Was he all right?'),
              ('Mrs Devi', 'A fall. Nothing broken.'),
              ('Mrs Devi', 'But a long night on the floor, if nobody had come.'),
              ('Amal', 'The two minutes saved him.'),
              ('Mrs Devi', 'The two minutes knew to knock.'),
              ('Mrs Devi', 'Help cannot find a door it does not know.'),
              ('Amal', 'So small talk is not small.'),
              ('Mrs Devi', 'It is small the way threads are small.'),
              ('Mrs Devi', 'Weave them long enough, and you have a rope.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the two '
                 'minutes built.',
          how='Look at the two-ways figure. Decide, then '
              'listen.',
          example='The chats built   a) nothing   b) a '
                  'rope of small threads   c) a '
                  'friendship of dinners.   Answer: b',
          bank=['the chats', 'the pieces', 'the light',

                'the knock'],
          bank_head='The four parts of the story',
          pics=['speech', 'form', 'star', 'door'],
          pairs=[('The chats were never longer than   a) '
                  'two minutes   b) an hour   c) ten '
                  'minutes', 'a'),
                 ('Mrs Devi noticed   a) a sound   b) a '
                  'light that stayed off   c) a letter', 'b'),
                 ('Behind the door was   a) nobody   b) a '
                  'fall   c) a party', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='Ten years. And we have never '
                       'talked for more than two '
                       'minutes.',
               pairs=[('The weather, the birds, the '
                       'broken ____________.', 'step'),
                      ('I know his tea is '
                       '____________.', 'black'),
                      ('They hand it over in small '
                       '____________.', 'pieces'),
                      ('Ten years of chats teaches you a '
                       'building’s '
                       '____________.', 'habits'),
                      ('Help cannot find a door it does '
                       'not ____________.', 'know'),
                      ('Weave them long enough, and you '
                       'have a ____________.', 'rope')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='How long were the chats, and for '
                       'how long?  (two minutes, for ten '
                       'years)',
               pairs=[('What did Mrs Devi learn, two '
                       'minutes at a time?',
                       'his black tea, the Sunday calls, '
                       'the knee that hates rain'),
                      ('How do people tell you their '
                       'life?',
                       'they hand it over in small '
                       'pieces'),
                      ('What did ten years of chats '
                       'teach her?',
                       'the building’s habits — so '
                       'she noticed the light'),
                      ('What was behind the door?',
                       'a fall — and a long night, if '
                       'nobody had come'),
                      ('What is small talk, in the last '
                       'line?',
                       'threads — woven long enough, '
                       'they make a rope')])),
],

speaking=[
 dict(title='The chat, run whole', genre='scripted model',
      rubric='Run a whole two-minute chat: opener, two '
             'questions, pass-backs, warm close.',
      how='Work in pairs. Read the model twice. Then run it '
          'again at a different place: a queue, a lift, a '
          'school gate.',
      model=[('You', 'Cold today!'),
             ('Partner', 'It is! It looks like rain.'),
             ('You', 'Does this bus come often?'),
             ('Partner', 'Every ten minutes. Do you live '
              'near here?'),
             ('You', 'Just there — number six. And '
              'you?'),
             ('You', 'Ah, this is mine — have a good '
              'one!')],
      conv=['Amal Haddad', 'Tunde Okafor'],
      conv_lines=[('L', 'Cold today!'),
                  ('R', 'It is! Winter is coming.'),
                  ('L', 'Busy day?'),
                  ('R', 'Very. And yours? — Ah, here is '
                        'the bus.')],
      frame=[['Change this', 'To this'],
             ['the bus stop', 'your own queue or lift'],
             ['cold today', 'your real sky'],
             ['number six', 'your own street'],
             ['have a good one', 'your own warm '
              'close']],
      fig=F.phrase_box('THE CHAT, IN FIVE LINES', [
          ('Opener', ['Cold today! — It is!']),
          ('The thing', ['Does this bus come often?']),
          ('The person', ['Do you live near here?']),
          ('The pass', ['Just there. And you?']),
          ('Close', ['This is mine — have a good '
                     'one!'])]),
      fig_cap='A whole chat in five spoken lines, passed '
              'like a ball.',
      checklist=['the opener was agreed with, not '
                 'corrected',
                 'one question at a time, passed back',
                 'the answers stayed light and short',
                 'the close was warm and free']),
 dict(title='The wall, opened', genre='register shift',
      rubric='A partner plays the silent wall; you open it, softly, three times.',
      how='Your partner gives only nods and short answers '
          'at first, then warms one degree per good '
          'question. Then swap.',
      model=[('Partner', '(a nod)'),
             ('You', 'Cold today!'),
             ('Partner', 'Mm. It is.'),
             ('You', 'Does this queue always move this '
              'slowly?'),
             ('Partner', 'Always. — You live round '
              'here?'),
             ('You', 'Just there. And you?')],
      frame=[['Change this', 'To this'],
             ['silence', 'the sky, agreed with'],
             ['a short answer', 'a thing question'],
             ['a warmer answer', 'a person question, '
              'light'],
             ['any answer', 'the pass-back']],
      fig=F.contrast('THE SAME QUEUE, TWO VOICES',
            'THE WALL', ['(a nod)',
                         'Mm.',
                         '(the phone again)'],
            'THE OPENING', ['Cold today! — It is.',
                            'Slow queue! — Always.',
                            'You live round here? — '
                            'Just there. And you?'],
            'the wall stays a wall', 'one degree warmer '
            'per question'),
      fig_cap='Walls open one degree at a time. The sky '
              'first, the thing second, the person '
              'third.',
      checklist=['the sky came before the person',
                 'no question pushed a shut door',
                 'each answer earned one more '
                 'question',
                 'a wall that stayed shut was left in '
                 'peace']),
 dict(title='Chats from the cards', genre='role-play with '
            'a task',
      rubric='Run a chat from a card — and close it warmly '
             'the moment it is done.',
      how='Student A starts from the card; student B '
          'plays the stranger. Every chat must end with a '
          'warm close before it runs dry. Then swap.',
      model=[('You', 'It looks like rain.'),
             ('Stranger', 'It does. My washing is '
              'out.'),
             ('You', 'Oh no. Do you live far?'),
             ('Stranger', 'Two minutes. I may run.'),
             ('You', 'Run! Have a good one!'),
             ('Stranger', '(laughing) See you '
              'around!')],
      conv=['Amal Haddad', 'Sofia Marchetti'],
      conv_lines=[('L', 'Busy shift?'),
                  ('R', 'Very. Good tips, though. And '
                        'your day?'),
                  ('L', 'Quiet. The market and the '
                        'flat.'),
                  ('R', 'The good kind of quiet. — '
                        'Table three is waving. Have a '
                        'good one!')],
      cards=[dict(who='Chat card 1', brief='The lift, '
                  'four floors, with the neighbour from '
                  'number nine. You have ninety seconds. '
                  'Open with the building — the slow '
                  'lift — ask one light question, and '
                  'close warm at your floor.'),
             dict(who='Chat card 2', brief='The market '
                  'queue, with a stranger holding the '
                  'same cheese as you. Open with the '
                  'cheese, ask one question about the '
                  'market, pass back once, and close '
                  'before the till.')],
      fig=F.step_sequence('CLOSING BEFORE IT RUNS DRY',
            ['Feel the chat begin to slow — answers get '
             'shorter.',
             'Do not push a new topic at a tired chat.',
             'Close while it is still warm: good to '
             'chat!',
             'Add the free goodbye: have a good one — '
             'see you around.',
             'Leave them glad it happened. That is the '
             'whole win.'],
            stop_points=[2],
            note='The marked move is the skill: a chat '
                 'closed warm at two minutes beats one '
                 'dragged to four.'),
      fig_cap='Five moves of the warm close. Ending well '
              'is half of small talk.',
      checklist=['the opener fitted the shared place',
                 'one pass-back happened',
                 'the close came before the chat ran '
                 'dry',
                 'the goodbye expected another chat: see '
                 'you around']),
],

reading=[
 dict(title='What small talk is actually for', genre=
      'textbook extract',
      fig=F.mini_table('WHAT THE SMALL WORDS CARRY',
            ['The words', 'What they really say'],
            [['cold today!', 'I see you, and I am '
              'friendly'],
             ['does this bus come often?', 'we share '
              'this place — let us share it '
              'warmly'],
             ['and you?', 'this is a game for two — '
              'your turn'],
             ['have a good one!', 'this cost you '
              'nothing, and meant something'],
             ['see you around', 'I would do this '
              'again']],
            highlight=[2]),
      fig_cap='Five small lines, translated. None of them '
              'is about the weather.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every '
                   'word yet.',
               items=['What does cold today! really '
                      'say?',
                      'Which line means: this is a game '
                      'for two?']),
      text=[
       'Learners often ask why English spends so many '
       'words on nothing. Cold today. Not bad. And '
       'you? No information moves. Nobody learns '
       'anything about the weather they could not see '
       'with their own eyes. So what is all this talk '
       'for?',
       'It is for exactly one thing. It says I see you, and I am friendly, in words so light that nobody must do anything about them. '
       'That is why the topics are small on purpose. '
       'The weather asks nothing of you. The bus asks '
       'nothing. Big topics ask for opinions and '
       'time; small ones ask only for company.',
       'This is also why you agree with the opener. '
       'Cold today! — It is! The point is not the '
       'cold. The point is the agreeing: two '
       'strangers saying one true thing together. '
       'Correcting an opener — actually, it is quite '
       'warm for the season — wins the fact and '
       'kills the chat.',
       'The engine of it all is the pass-back. Not '
       'bad — and you? Those two words turn an '
       'answer into an invitation. A chat without them becomes a test, one person asking, one '
       'person answering, both tired. With them, it '
       'is a small ball game: throw, catch, throw '
       'back. Two minutes of that, and strangers '
       'stand easier next to each other.',
       'And the close matters as much as the open. '
       'Have a good one. See you around. The warm '
       'close says: that cost nothing, and meant '
       'something, and can happen again. A chat '
       'that just stops leaves a small hole; a '
       'chat closed warm leaves a small door.',
       'So do not look for clever questions. Small '
       'talk hates clever. Look for the three open '
       'doors — the sky, the shared place, the day '
       '— agree, pass back, and close warm. It is '
       'the easiest English there is, and it does '
       'the biggest job: it turns the people around you from strangers into neighbours.'],
      source=('The social-bonding function of phatic '
              'talk is standard ground in language '
              'teaching and pragmatics.',
              'Common usage, described for learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='What moves in small talk, if not '
                       'information?  (friendliness — I '
                       'see you)',
               pairs=[('What is all this talk for?',
                       'it says I see you, and I am '
                       'friendly — lightly'),
                      ('Why are the topics small on '
                       'purpose?',
                       'small topics ask only for '
                       'company, not opinions'),
                      ('Why agree with the opener?',
                       'two strangers saying one true '
                       'thing together'),
                      ('What is the engine of it all?',
                       'the pass-back: and you?'),
                      ('What does a warm close leave?',
                       'a small door — not a small '
                       'hole'),
                      ('What does small talk turn '
                       'scenery into?',
                       'neighbours')])},
      post=dict(kind='short', rubric='Why is it built '
                                     'this way? Answer in '
                                     'a few words.',
               example='Why does correcting an opener '
                       'kill the chat?  (it wins the '
                       'fact and loses the point)',
               pairs=[('Why does correcting an opener '
                       'kill the chat?',
                       'it wins the fact and loses the '
                       'agreeing'),
                      ('Why does a chat without '
                       'pass-backs tire?',
                       'it becomes a quiz — one asks, '
                       'one answers'),
                      ('Why is the close as big as the '
                       'open?',
                       'it decides what the chat '
                       'leaves: a door or a hole'),
                      ('Why does small talk hate '
                       'clever?',
                       'clever asks for effort; small '
                       'talk asks for company')])),
 dict(title='The question too far', genre='annotated '
            'scene',
      fig=F.contrast('THE SAME CHAT, TWO TURNS',
            'TURN ONE', ['A good chat at the market '
                         'stall.',
                         'Then: and how much do you '
                         'pay for your flat?',
                         'The air goes still for a '
                         'second.',
                         'The chat limps, and '
                         'ends.'],
            'TURN TWO', ['The same chat, the same '
                        'question coming.',
                        'The answer: oh, too much — '
                        'everyone pays too much! And '
                        'you — do you come to this '
                        'market often?',
                        'The door closes softly; a '
                        'better one opens.',
                        'The chat lives on, warmer '
                        'than before.'],
            'the shut door, pushed, stops the chat',

            'the shut door, smiled past, saves it'),
      fig_cap='The same question too far, met two ways. '
              'The soft deflection is a skill, not a '
              'lie.',
      pre=dict(rubric='Look at the two turns. Find three '
                      'things.',
               how='Twenty seconds. You will read about '
                   'each one next.',
               items=['what the question too far is '
                      'about',
                      'what the soft answer actually '
                      'answers',
                      'what happens to each chat '
                      'after']),
      text=[
       'Every learner meets the question too far. You are having a good chat — the market, the weather, the new bakery. And then it comes, friendly as anything: how much do you pay for your flat? Or: how much do you earn?',
       'Here is the first thing to know: the asker '
       'is almost never rude. The line between open '
       'and shut doors runs in a different place in '
       'every country. Where the asker grew up, '
       'money talk may be as light as weather talk. '
       'They walked through a door that is open at home — nobody said it is shut here.',
       'The second thing: you do not have to answer, '
       'and you do not have to make a point of not '
       'answering. There is a third way, and warm '
       'people in every country use it every day: the soft answer and the turn. Oh, too much — '
       'everyone pays too much! And you — do you '
       'come here often? The first half answers '
       'without answering. The second half opens a '
       'better door and invites them through it.',
       'Watch what that little move does. Nobody is corrected. Nobody is hurt. The '
       'asker gets an answer-shaped answer and a '
       'new question to play with. The chat keeps its warm feeling — often gains some, because '
       'both of you just felt the small skill of '
       'it working.',
       'And if a question truly crosses your own line — some do — the longer soft answer exists too. That is a long story for another coffee. Said with a smile, it '
       'closes the door completely and promises '
       'nothing, and no chat has ever died of '
       'it.',
       'So keep two gifts ready for the question '
       'too far: the laughing non-answer with its '
       'turn, and the long-story line. They cost '
       'two sentences of practice. They save a '
       'hundred chats — and they let you stay '
       'warm in a world where everybody’s '
       'doors are drawn in different places.'],
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='Is the asker rude?  (almost never '
                       '— their door is open at home)',
               pairs=[('What is the question too far?',
                       'a friendly question through a '
                       'door that is shut here'),
                      ('Why is the asker almost never '
                       'rude?',
                       'the line runs differently in '
                       'every country'),
                      ('What is the third way?',
                       'the soft answer and the turn'),
                      ('What does the soft answer do?',
                       'answers without answering, and '
                       'opens a better door'),
                      ('What is the longer soft '
                       'answer?',
                       'that is a long story for another '
                       'coffee'),
                      ('What do the two gifts cost and '
                       'save?',
                       'two practised sentences; a '
                       'hundred chats')])},
      post=dict(kind='short', rubric='What is missing? '
                                     'Write what turn two '
                                     'does instead.',
               example='The air goes still.  (the soft '
                       'answer keeps it moving)',
               pairs=[('The air goes still.',
                       'the soft answer keeps the chat '
                       'moving'),
                      ('The question is met with '
                       'silence.',
                       'it is met with a laugh and an '
                       'answer-shaped answer'),
                      ('The chat limps and ends.',
                       'a better door opens: do you come '
                       'here often?'),
                      ('Somebody is embarrassed.',
                       'nobody is — the skill protects '
                       'both')])),
 dict(title='Silence, and where it is polite', genre=
      'explainer',
      fig=F.step_sequence('SMALL TALK AROUND THE WORLD',
            ['Some places chat with every stranger; some '
             'save words for friends.',
             'The safe doors move: weather everywhere, '
             'food most places, money in some.',
             'Silence is rude in some countries and '
             'polite in others.',
             'Watch the bus stop for one week: it will '
             'teach you the local way.',
             'When unsure: smile, agree with the sky, '
             'and follow.'],
            note='Five facts. The fourth is the homework '
                 'that never fails.'),
      fig_cap='Small talk changes shape everywhere. The '
              'smile under it does not.',
      pre=dict(rubric='Before you read: one minute with '
                      'your partner.',
               how='Answer in your own words. Then read, '
                   'and compare with your own country.',
               items=['Do strangers chat in your country '
                      '— and where?',
                      'Is silence between strangers '
                      'comfortable or heavy, where you '
                      'come from?']),
      text=[
       'Ride one bus in three countries and you meet three kinds of quiet. In one, the woman beside you tells you her morning by the second stop. In another, a nod at boarding '
       'is a whole conversation, and more would be '
       'strange. In a third, people chat warmly — '
       'but only once something small has happened '
       'first: a dropped glove, or a late bus.',
       'None of these is the right way. Each one is just the local answer to the same '
       'question: when do strangers need to give each other words? Talking-country learners find quiet countries cold at first; quiet-country learners find talking countries hard work. Both feelings pass. Say it to yourself: it is not cold — it is just quiet here.',
       'The doors move too. The weather is open '
       'everywhere on earth — the one truly world-wide topic. Food is open '
       'almost everywhere. The day and the '
       'journey are usually safe. But money, family, age, the reasons a person lives alone — these doors are different. Open in some countries, half-open in others, and shut tight in the rest.',
       'And silence itself changes meaning. In some places a silent queue is a failed queue. In others, the silence is the politeness: each person giving the others their peace. A learner who '
       'understands this stops hearing silence as a closed door. Sometimes it is the local form '
       'of respect.',
       'The good news: the local rules are on '
       'free display, every day. Watch one bus '
       'stop, one queue, one lift for a week. Who speaks first? To who? About what? How long? The street teaches its own rules to '
       'anybody who watches — faster than any book.',
       'And until the watching is done, the four that work everywhere: a smile, the sky agreed with, one light question, and a warm close. Carried in any voice, in any country, those four things have '
       'never once been the wrong thing.'],
      source=('Variation in phatic norms and silence '
              'across cultures is standard ground in '
              'intercultural pragmatics.',
              'General practice, described for '
              'learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='What is the one world-wide topic?  '
                       '(the weather)',
               pairs=[('What are the three kinds of bus '
                       'quiet?',
                       'the talker, the nod, and the '
                       'chat-after-something-happens'),
                      ('What question does each country '
                       'answer its own way?',
                       'when do strangers need to give each other words?'),
                      ('What is the one truly world-wide '
                       'topic?',
                       'the weather'),
                      ('What can silence be, besides '
                       'cold?',
                       'the local politeness — giving '
                       'others their peace'),
                      ('What is the free display?',
                       'one bus stop, watched for a '
                       'week'),
                      ('What are the four that work everywhere?',
                       'a smile, the sky, one light '
                       'question, a warm close')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write '
                 'the correction in ten words or fewer.',
          how='Then say the watch-one-week homework in '
              'your own words.',
          example='Silence always means coldness.  —  '
                  'false: sometimes it is the local '
                  'respect',
          bank=['the three quiets', 'the moving doors',

                'the silence', 'the kit'],
          bank_head='The four ideas of the reading',
          pics=['bus', 'door', 'balance', 'star'],
          pairs=[('The weather may be the one world-wide '
                  'topic.', 'true'),
                 ('Quiet countries are unfriendly '
                  'countries.',
                  'false — quiet is just the local '
                  'answer'),
                 ('The shut doors are the same '
                  'everywhere.',
                  'false — the doors move from country '
                  'to country'),
                 ('A silent queue is always a failed '
                  'queue.',
                  'false — in some places silence is '
                  'the politeness'),
                 ('The street teaches its rules to '
                  'anybody who watches.', 'true')])),
],

writing=[
 dict(title='The chat card', genre='script card',
      rubric='Write your own five-line chat card for one '
             'real place in your week.',
      how='One line per move: opener, thing question, '
          'person question, pass-back, warm close.',
      fig=F.form_annotated('THE CARD, LINE BY LINE',

            'FIVE LINES',
            [('Opener', 'cold today! — it looks like '
              'rain'),
             ('The thing', 'does this bus come '
              'often?'),
             ('The person', 'do you live near here?'),
             ('The pass', 'just there. And you?'),
             ('Close', 'this is mine — have a good '
              'one!')],
            callouts=[(3, 'the two magic words ride '
                          'here'),
                      (4, 'warm, and free')]),
      fig_cap='Five lines for one real place. The card '
              'fits in a pocket and opens a street.',
      model=['Cold today!',
             'Does this queue always move this '
             'slowly?',
             'Do you live round here?',
             'Just there, by the lights. And you?',
             'Good to chat — have a good one!'],
      scaffold=['The opener, from the sky or the '
                'place', 'The thing question', 'The '
                'person question, light', 'The '
                'pass-back', 'The warm close'],
      checklist=['every line fitted one breath',
                 'the questions used do, does or have '
                 'you',
                 'the pass-back was there: and you?',
                 'the close expected another chat']),
 dict(title='The two soft answers', genre='reply card',
      rubric='Write your two ready answers for the '
             'question too far.',
      how='One laughing non-answer with its turn, and '
          'one long-story line. Make them yours — you '
          'will say them for years.',
      fig=F.mini_table('THE TWO GIFTS',
            ['Gift', 'The shape'],
            [['the laughing non-answer', 'oh, too much '
              '— everyone pays too much!'],
             ['the turn that rides with it', 'and you — '
              'do you come here often?'],
             ['the long-story line', 'that is a long '
              'story for another coffee'],
             ['the rule under them', 'soft, smiling, and nobody hurt']],
            highlight=[3]),
      fig_cap='Two practised sentences that save a '
              'hundred chats.',
      model=['Oh, too much — everyone pays too much! '
             'And you — do you come to this market '
             'often?',
             'That is a long story for another coffee!',
             'Who knows! Life is full of surprises. '
             'Any plans for the weekend?'],
      scaffold=['The non-answer with its turn', 'The '
                'long-story line', 'One more of your '
                'own'],
      checklist=['the non-answer answered nothing, '
                 'warmly',
                 'the turn opened a better door',
                 'the long-story line closed with a '
                 'smile',
                 'you could say each one tomorrow']),
 dict(title='The week of openers', genre='pocket lines',
      rubric='Write five openers for five real places in '
             'your own week.',
      how='One per place: the lift, the queue, the bus, '
          'the gate, the till. The sky and the shared '
          'place are always allowed.',
      fig=F.mini_table('THE POCKET LINES',
            ['Place', 'The opener'],
            [['the lift', 'this lift takes its time!'],
             ['the market queue', 'the good cheese '
              'went fast today'],
             ['the bus stop', 'it looks like rain'],
             ['the school gate', 'they are loud today!'],
             ['the rule under them', 'one true small '
              'thing, said warmly']],
            highlight=[4]),
      fig_cap='Five openers for five doors. One true '
              'small thing, said warmly, opens them '
              'all.',
      model=['This lift takes its time!',
             'The good bread went early today.',
             'It looks like rain again.',
             'Busy morning down there.',
             'That bag looks heavier than mine!'],
      scaffold=['Two from the sky', 'Two from the '
                'shared place', 'One free choice'],
      checklist=['each opener was one true small '
                 'thing',
                 'none pushed a shut door',
                 'each could be agreed with in two '
                 'words',
                 'you will really stand in all five '
                 'places']),
],

review_intro='Five activities, one for each skill. None of '
             'them repeats a task you have already done: '
             'the terms are the same, the sentences are '
             'new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The chat, rebuilt',
   kind='order', rubric='Put the five moves of the chat in '
                        'order.',
   how='Then say why the sky comes before the person.',
   example='Cold today! — It is!  —  1',
   bank=['the opener', 'the thing', 'the person', 'the '
         'pass', 'the close'],
   bank_head='The five moves these lines belong to',
   pics=['umbrella', 'bus', 'person', 'send'],
   pairs=[('Cold today! — It is!', '1'),
          ('Does this bus come often?', '2'),
          ('Do you live near here?', '3'),
          ('Just there. And you?', '4'),
          ('This is mine — have a good one!', '5')],
   fig=F.step_sequence('THE CHAT, IN ORDER',
     ['The sky.', 'The thing.', 'The person.', 'The '
      'pass.', 'The close.'],
     stop_points=[3],
     note='The marked move is the pass-back — the two '
          'magic words that make it a game for two.'),
   fig_cap='Five moves, once they are in the right '
           'order.'),
 dict(skill='listening', title='Four small things from '
                               '5.3',
   kind='choice', rubric='Listen to 5.3 once more and '
                         'circle a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part '
       '5.',
   example='The chats were about   a) work   b) the weather and the birds   c) money.   '
           'Answer: b',
   bank=['the tea', 'the Sundays', 'the knee', 'the '
         'winter night'],
   bank_head='The four small pieces to listen for',
   pics=['cup', 'calendar', 'person', 'star'],
   pairs=[('Mr Petrov’s tea is   a) green   b) black '
           '  c) sweet', 'b'),
          ('His daughter rings on   a) Mondays   b) '
           'Sundays   c) holidays', 'b'),
          ('His knee hates   a) stairs   b) the rain   '
           'c) winter', 'b'),
          ('Behind the door was   a) a fall   b) a '
           'party   c) nobody', 'a')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the moral', 'the colour of his tea'],
      ['the rope', 'the day his daughter rings'],
      ['the lesson', 'what his knee hates']]),
   fig_cap='The same story, listened to for the small '
           'pieces — which is the story’s own '
           'point.'),
 dict(skill='speaking', title='The ninety-second test',
   rubric='Hold three tiny chats in ninety seconds each: '
          'the lift, the queue, the bus stop.',
   how='Student B plays all three strangers — one warm, one cool, one quiet. Close each chat warm, '
       'whatever its weather. Then swap.',
   model=[('Warm one', 'Cold today! — It is! You live '
           'near?'),
          ('You', 'Number six. And you? — Ah, my floor. '
           'Have a good one!'),
          ('Neutral one', 'Mm. It is.'),
          ('You', 'Slow queue! — Always. — Good to '
           'chat.'),
          ('Quiet one', '(a nod)'),
          ('You', '(a smile, the sky, and peace) — Have '
           'a good one.')],
   checklist=['each stranger got the right size of '
              'chat',
              'the quiet one was left in warm peace',
              'every chat closed before it ran dry',
              'and you? appeared at least twice'],
   fig=F.conversation('THREE STRANGERS, THREE WEATHERS',
     dict(name='You', role='opening gently', skin='4',
          hair='black', style='tied', tunic='teal'),
     dict(name='The stranger', role='warm, neutral, or '
          'quiet', skin='2', hair='grey', style='short',
          tunic='sand'),
     [('L', 'Cold today!'),
      ('R', 'It is! You live near?'),
      ('L', 'Slow queue! — Always.'),
      ('R', '(a nod, returned with a smile)')],
     note='Three weathers of stranger: the skill is '
          'matching their size, not changing it.'),
   fig_cap='The ninety-second test: three chats, three '
           'sizes, all closed warm.'),
 dict(skill='writing', title='The Monday line',
   rubric='Write your Monday line and your Friday line — '
          'ready for every week of your life.',
   how='Monday asks about the weekend past; Friday asks '
       'about the weekend coming. One line each, with a '
       'pass-back built in.',
   model=['How was your weekend? Mine was quiet — the '
          'market and the flat.',
          'Any plans for the weekend? I am trying the '
          'new cafe at last.'],
   scaffold=['The Monday line, with your own small '
             'answer ready', 'The Friday line, with '
             'your own small plan ready'],
   checklist=['each line carried its chunk whole',
              'your own small answer rode with it',
              'both could open a chat at any door',
              'both fit in one breath'],
   fig=F.mini_table('THE WEEK’S TWO LINES',
     ['Day', 'The line'],
     [['Monday', 'how was your weekend?'],
      ['Friday', 'any plans for the weekend?'],
      ['the rule', 'carry your own small answer, '
       'ready']],
     highlight=[2]),
   fig_cap='Two lines, fifty-two weeks a year. The '
           'best-value English you will ever learn.'),
 dict(skill='reading', title='Open or shut?',
   kind='sort', rubric='Sort the questions: write O for '
                       'an open door and S for a shut '
                       'one.',
   columns=('O', 'S'),
   how='The test: could a stranger ask it at a bus stop? '
       'Then meet one shut one with the two gifts.',
   example='Does this bus come often?  —  O',
   bank=['the sky and the place', 'the day', 'money and '
         'age', 'the doctor’s questions'],
   bank_head='Where each question belongs',
   pics=['umbrella', 'calendar', 'cross', 'door'],
   pairs=[('Does this bus come often?', 'O'),
          ('How much do you earn?', 'S'),
          ('Any plans for the weekend?', 'O'),
          ('How old are you?', 'S'),
          ('It looks like rain, no?', 'O'),
          ('Why are you not married?', 'S')],
   fig=F.contrast('OPEN AND SHUT',
     'OPEN', ['the sky, the bus, the day',
              'any plans for the weekend?',
              'do you live near here?'],
     'SHUT', ['money, age, the heart',
              'how much do you earn?',
              'why are you not married?'],
     'strangers may knock', 'friends, much later, may '
     'knock — or nobody'),
   fig_cap='Open doors for strangers; shut ones for '
           'never, or for much later. Sort them fast, '
           'every time.'),
],

fluency=dict(
  title='The chat, three times',
  rubric='Run the whole two-minute chat out loud, with '
         'three different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same chat every '
      'time. Nothing new goes in.',
  content=['Cold today! — It is!',
           'Does this bus come often?',
           'Do you live near here?',
           'Just there — number six. And you?',
           'Any plans for the weekend?',
           'This is mine — have a good one!'],
  words=['the weather', 'the weekend', 'the small talk',

         'the question', 'to chat', 'to ask', 'to '
         'answer', 'to agree'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can hold a two-minute chat with any stranger '
        'at any stop: the sky agreed with, one question '
        'at a time, the ball passed back, and a close '
        'that leaves a door.',
  ask='Which move fell out first when you spoke faster — '
      'and what does the chat lose when it goes?',
  icons=['umbrella', 'speech', 'send', 'star']),

cases_intro='Three short cases from real queues and '
            'doorways. Each one can be answered in more '
            'than one way. Work in threes. Say what you '
            'would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The question too far, live',
  situation=['A warm chat at the market. The woman is friendly, warm, full of questions — and '
             'then, mid-smile: so how much is your rent '
             'at Maple Court? In her country, you '
             'remember, this is weather talk.',
             'Her face is open. The question, here, is '
             'not.'],
  who=['Amal Haddad'],
  facts=['The asker is warm, not rude — her door is '
         'open at home.',
         'A flat no would hurt a friendly person.',
         'The soft answer and the turn exist for '
         'exactly this.',
         'The chat is worth more than the fact she '
         'asked for.'],
  question='What do you say in the next three seconds?',
  questions=['Why would “that is private” be true but '
             'wrong here?',
             'What does the laughing non-answer protect — and who for?',
             'Where does the turn send the chat next?'],
  words=['the question', 'to answer', 'to chat', 'the '
         'small talk'],
  language=[('The soft answer', ['Oh, too much — '
                                 'everyone pays too '
                                 'much in this city!',
                                 'Said with a laugh, '
                                 'answering '
                                 'nothing.']),
            ('The turn', ['And you — do you come to '
                          'this market every week?',
                          'A better door, opened at '
                          'once.'])],
  how='In threes. Five minutes. The asker stays warm '
      'throughout; the skill must work without one cold '
      'note.',
  point='You can meet the question too far with the two '
        'gifts — the laughing non-answer and the turn — '
        'and keep both the fact and the friendship, '
        'which is the whole trade of small talk.',
  ask='Say the soft answer and the turn, in one breath, '
      'with the smile in your voice.',
  note='Nobody is wrong in this case. Two countries '
       'drew one door in two places, and the skill is '
       'standing warmly in the gap.',
  icons=['speech', 'balance', 'star', 'tick']),
 dict(tier='C', title='The chat your English cannot '
                      'finish',
  situation=['A lovely chat at the bus stop — and then it speeds up. The man is telling a long '
             'story, fast, with jokes. You understood '
             'the first half. The second half is a '
             'river, and your English is swimming '
             'hard.',
             'He laughs. He waits for your answer. You have nothing.'],
  who=['Amal Haddad'],
  facts=['Half-understanding is normal for years; '
         'nobody warns learners enough.',
         'A false laugh in the wrong place can go very '
         'wrong.',
         'Honesty about language is its own warm '
         'move.',
         'The chat can be saved at a smaller size.'],
  question='What do you do when the river is too fast?',
  questions=['What is the risk of laughing along with nothing understood?',
             'How can the truth be said warmly in six words?',
             'How do you make the chat smaller without ending it?'],
  words=['to chat', 'to ask', 'to answer', 'the '
         'question'],
  language=[('The honest stop', ['Wait, wait — my '
                                  'English is still '
                                  'slow. The ending '
                                  'again?',
                                  'Said smiling: a request, not a sorry speech.']),
            ('The smaller chat', ['A dog did WHAT on '
                                  'the bus?',
                                  'One detail asked back makes the river small.'])],
  how='In threes. Five minutes. The storyteller is '
      'kind but fast; the stop must come mid-laugh.',
  point='You can stop a too-fast chat with the honest stop — my English is still slow; the ending '
        'again? — and make it a size you can swim in, because the warm truth beats laughing at nothing understood.',
  ask='Say the honest stop with a real smile, then '
      'ask one small detail back.',
  note='Every learner lives this weekly for years. The '
       'case makes the honest stop normal — because '
       'it is.',
  icons=['speech', 'cross', 'person', 'tick']),
 dict(tier='C', title='The real answer to a small '
                      'question',
  situation=['You ask the Monday question — how was '
             'your weekend? — lightly, at the gate. '
             'And the neighbour stops, and answers '
             'truly: it was hard. My mother is ill '
             'again. The light question has opened a '
             'real door.',
             'Small talk has ended. Something else '
             'has begun, and you are in it.'],
  who=['Amal Haddad', 'Jonas Weber'],
  facts=['Sometimes the small question finds a person '
         'on a hard day.',
         'Rushing back to lightness would close a '
         'door on a hand.',
         'You do not need clever words; you need two minutes of standing there.',
         'A small kindness fits in very little '
         'English.'],
  question='What does the next minute look like?',
  questions=['Why would “oh dear — anyway, have a good '
             'one!” be a small wound?',
             'What can you say with very little '
             'English that is enough?',
             'What does tomorrow’s chat with this '
             'neighbour sound like?'],
  words=['to answer', 'to ask', 'the question', 'the '
         'small talk'],
  language=[('Standing there', ['I am sorry. That is '
                                'hard.',
                                'Is she in hospital, '
                                'or at home? — and '
                                'then: listening.']),
            ('The small offer', ['If you need '
                                 'anything — I am at '
                                 'number six.',
                                 'Tomorrow: how is '
                                 'your mother today? '
                                 '— the question '
                                 'remembered.'])],
  how='In threes. Five minutes. The neighbour needs no answers from you — only two minutes of a person not leaving.',
  point='You can meet a real answer with very little '
        'English: I am sorry, that is hard; one caring '
        'question; two minutes of staying — and '
        'tomorrow, the question remembered, which is '
        'what turns a neighbour into something '
        'more.',
  ask='Say the standing-there sentence, and '
      'tomorrow’s remembered question.',
  note='The case is the quiet last step of the unit: '
       'small talk’s real job was always to be '
       'the thread that can, one day, hold this.',
  icons=['person', 'star', 'door', 'tick']),
],

end_fig_title='THE SMALL TALK, IN ONE PICTURE',
end_fig_steps=['The opener, agreed with: cold today! — it '
               'is!',
               'The three open doors: the sky, the shared '
               'place, the day.',
               'The questions: do you …? does it …? have '
               'you …? — one at a time.',
               'The two magic words, every time: and '
               'you?',
               'The warm close: have a good one — see you '
               'around.',
               'The rule under it all: small talk is '
               'small the way threads are small — woven '
               'long, it is a rope.'],
end_fig_note='Six lines. If you only remember one, '
             'remember and you? — the smallest question '
             'in English, and the one that keeps every '
             'chat alive.',
end_fig_cap='The whole of Unit 4 on one page.',

p1_recap=['You have met the five moves of the chat, and '
          'the three doors that are always open.',
          'You have met the idea under it all: small '
          'talk says I see you, in words light enough '
          'to carry nothing.'],
p1_ask='Which of the three warm-up questions was hardest '
       'to answer in English?',
p1_icons=['umbrella', 'speech', 'send', 'star'],
p2_recap=['Eight terms you can now use: the weather, the '
          'weekend, the small talk, the question, to '
          'chat, to ask, to answer, to agree.',
          'Ten sentences that open, carry and close a '
          'chat with anybody.'],
p2_ask='Which three of the eight terms would you need at '
       'your own bus stop tomorrow?',
p3_recap=['You have gone from knowing a term when you '
          'see it to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at '
       'the page.',
p4_recap=['Do for you and I; does for he, she and it; '
          'have you for the day so far.',
          'And the two magic words that pass the ball: '
          'and you?'],
p4_ask='Ask the person next to you three small '
       'questions — one do, one does, one have you — '
       'and pass each answer back.',
p10_recap=['You can hold a two-minute chat: opened, '
           'passed, and closed warm.',
           'You can write the chat card, the two soft '
           'answers, and the week of openers.',
           'Unit 5 takes the chat walking — directions, '
           'and getting around the city.'],
p10_ask='Run one whole chat with the person next to '
        'you, closing warm before it runs dry.',
)

for _i, _pt in enumerate([
    'You now know a whole chat from the inside — and '
    'the two magic words that carry it.',
    'You now know the three open doors, the shut ones, '
    'and how to find each country’s line.',
    'You now know what ten years of two minutes can '
    'build — and when it knocks.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What are the two magic words, '\
                           'and where do they appear?'
U['listening'][1]['ask'] = 'Name the three open doors and '\
                           'two shut ones.'
U['listening'][2]['ask'] = 'What did the light that '\
                           'stayed off lead to — and '\
                           'why did she notice it?'

for _i, _pt in enumerate([
    'You can run the chat whole, passed like a ball.',
    'You can open a wall one degree at a time — and '
    'leave a shut one in peace.',
    'You can close a chat warm before it runs dry.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Small talk moves no information — it moves I see '
    'you.',
    'The soft answer and the turn save the chat and '
    'the friendship.',
    'The doors move by country; the smile under them '
    'does not.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The chat card fits a pocket and opens a street.',
    'The two soft answers will serve you for years.',
    'The week of openers makes five doors out of five '
    'places.']):
    U['writing'][_i]['point'] = _pt
