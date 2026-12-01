# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=1,
level='A2.1',
allow=['lift', 'floor', 'floors', 'bow', 'cheek', 'mend', 'mended', 'boss'],
title='Hello. I Am New Here.',
strap='CEFR A2.1  ·  Grammar: the verb be — I am, you are, this '
      'is  ·  The first day in a new city, and the sentences that '
      'open every door in it',
threads={'domain': ['the name', 'the neighbour', 'the building'],
         'function': ['saying who you are', 'meeting a person',
                      'asking and spelling a name']},
can_do=['say who I am and where I am from, with be',
        'greet a person and answer a greeting, with the right warm words',
        'introduce one person to another: this is …',
        'ask a name, spell my own, and say it back',
        'say where I live: the building, the floor, the door'],
recycles='nothing — this is the first unit of Book 1. Everything '
         'here is new, and everything here comes back.',
prepares='Unit 2, where the first shop needs these names and '
         'greetings, and Unit 4, where small talk grows out of '
         'them.',

warm=['Think of the last time somebody new said hello to you. '
      'What did they say first — and what did you say back?',
      'A name said wrong feels small but is not. Why does a name '
      'matter so much?',
      'In your country, what do people do when they meet: shake '
      'hands, nod, kiss, bow? What do the hands and face say?'],
warm_fig=F.mini_table('THE FIRST MINUTE, STEP BY STEP',
    ['Step', 'What you say'],
    [['the hello', 'hello — good morning — good evening'],
     ['the name', 'I am Amal. And you are …?'],
     ['the spelling', 'A-M-A-L. Amal.'],
     ['the place', 'I am new here. I am from far away.'],
     ['the door', 'nice to meet you — see you again']],
    highlight=[1]),
warm_fig_cap='Five steps. The name is the heart of it: say it, '
             'spell it, and say theirs back.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE FIRST DAY',
    [('the name', 'badge'), ('the neighbour', 'person'),
     ('the building', 'house'), ('to meet', 'speech'),
     ('to spell', 'pen')], cols=5,
    note='Five words. You will run a whole first meeting with '
         'them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of a first meeting: the '
             'hello, the name, the spelling, the place, and the '
             'goodbye that keeps the door open.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back to this page whenever '
              'a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 1',
set_fig_cap='The eight terms you will be able to use by the end '
            'of this unit.',
set=[
 dict(term='the name', pos='noun', thread='domain',
      definition='what a person is called — first name and '
                 'family name',
      example='My name is Amal. Amal Haddad.',
      collocation='my first name  ·  say the name back', recycle=[2, 4]),
 dict(term='the neighbour', pos='noun', thread='domain',
      definition='a person who lives next to you or near you',
      example='Jonas is my neighbour on the second floor.',
      collocation='my new neighbour  ·  a good neighbour', recycle=[3, 9]),
 dict(term='the building', pos='noun', thread='domain',
      definition='the house with many flats where people live',
      example='Our building is called Maple Court.',
      collocation='the building door  ·  in our building', recycle=[3, 5]),
 dict(term='the greeting', pos='noun', thread='domain',
      definition='the first words: hello, good morning, good '
                 'evening',
      example='A warm greeting opens the whole day.',
      collocation='a warm greeting  ·  answer a greeting', recycle=[2, 4]),
 dict(term='to meet', pos='verb', thread='function',
      definition='to see and speak with a person for the first '
                 'time',
      example='Nice to meet you, Jonas.',
      collocation='nice to meet you  ·  meet a neighbour', recycle=[4, 8]),
 dict(term='to live', pos='verb', thread='function',
      definition='to have your home in a place',
      example='I live on the second floor, at number six.',
      collocation='live here  ·  live on the second floor', recycle=[3, 9]),
 dict(term='to spell', pos='verb', thread='function',
      definition='to say a word letter by letter',
      example='Can you spell your name for me?',
      collocation='spell it, please  ·  spell the name', recycle=[2, 7]),
 dict(term='to come from', pos='verb', thread='function',
      definition='to have your first home in a country or city',
      example='I come from a city by the sea.',
      collocation='come from far away  ·  where do you come '
                  'from?', recycle=[4, 9]),
],
set_note='Eight terms. Say each one out loud twice before you go '
         'on.',
receptive=[
 dict(term='good morning', definition='the greeting before '
      'twelve',
      example='Good morning, Mrs Devi.'),
 dict(term='good evening', definition='the greeting after the '
      'afternoon',
      example='Good evening — you are home late today.'),
 dict(term='first name', definition='your own name, not the '
      'family one',
      example='My first name is Amal.'),
 dict(term='family name', definition='the name you share with '
      'your family',
      example='Haddad is my family name.'),
 dict(term='new here', definition='in this place for the first '
      'days',
      example='I am new here — I came on Monday.'),
 dict(term='the second floor', definition='two floors up from '
      'the street',
      example='The lift stops at the second floor.'),
 dict(term='next door', definition='in the flat beside yours',
      example='Jonas lives next door, at number five.'),
 dict(term='nice to meet you', definition='the kind words for a '
      'first meeting',
      example='Nice to meet you too.'),
 dict(term='see you', definition='a small warm goodbye',
      example='See you, Amal — good luck today.'),
 dict(term='letter by letter', definition='one letter at a time, '
      'slowly',
      example='Say it letter by letter: A-M-A-L.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a whole first meeting, '
               'from hello to see you.',
phrases=[
 ('Saying who you are',
  ['Hello. I am Amal. I am new here.',
   'I come from a city by the sea.']),
 ('Meeting a person',
  ['You are Jonas, yes? Nice to meet you.',
   'This is Mei. She is our neighbour from the shop.']),
 ('The name, made sure',
  ['Sorry — what is your name again?',
   'Can you spell it for me? A-M-A-L. Amal.']),
 ('The place and the goodbye',
  ['I live on the second floor, at number six.',
   'See you, Jonas. Good morning, Mrs Devi.']),
],
phrase_note='Be carries the whole unit: I am, you are, she is, '
            'this is. Say the name back every time you hear it — '
            'a name said back is a name kept.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the first-minute table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the name', 'what a person is called'),
         ('the neighbour', 'a person who lives near you'),
         ('the building', 'the house with many flats'),
         ('the greeting', 'the first words: hello, good '
          'morning'),
         ('to spell', 'to say a word letter by letter'),
         ('to come from', 'to have your first home in a '
          'place')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is '
                         'used once.',
      example='My name is Amal. Amal Haddad.',
      how='The eight terms are on the preview page.',
      pairs=[('My ____________ is Amal. Amal Haddad.', 'name'),
             ('Jonas is my ____________ on the second '
              'floor.', 'neighbour'),
             ('Our ____________ is called Maple Court.', 'building'),
             ('A warm ____________ opens the whole day.', 'greeting'),
             ('Nice to ____________ you, Jonas.', 'meet'),
             ('I ____________ on the second floor, at number '
              'six.', 'live'),
             ('Can you ____________ your name for me?', 'spell'),
             ('I ____________ ____________ a city by the '
              'sea.', 'come from')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one '
             'that does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the name / the building / the greeting / to meet  '
              '—  to meet is a verb, the others are nouns',
      bank=['a thing or person', 'something you do', 'a '
            'greeting', 'a place'],
      bank_head='The four groups these words fall into',
      pics=['badge', 'person', 'speech', 'house'],
      pairs=[('the name / the building / the greeting / to '
              'meet', 'to meet'),
             ('to live / to spell / to meet / the '
              'neighbour', 'the neighbour'),
             ('good morning / good evening / hello / the '
              'building', 'the building'),
             ('the flat / the floor / the building / the '
              'greeting', 'the greeting'),
             ('meet / live / spell / name', 'name')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='my first name',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('my first ____________', 'name'),
             ('a good ____________', 'neighbour'),
             ('a warm ____________', 'greeting'),
             ('nice to ____________ you', 'meet'),
             ('live on the second ____________', 'floor'),
             ('____________ it, please', 'spell')]),
 dict(kind='short', rubric='Say these out loud to your partner. '
                           'Then write them.',
      example='Say hello and your name.  (Hello. I am Amal.)',
      how='Use the sentences from the preview page. Then say '
          'them again with your own name and your own city.',
      pairs=[('Say hello and your name.',
              'Hello. I am Amal.'),
             ('Say that you are new.',
              'I am new here.'),
             ('Say where you come from.',
              'I come from a city by the sea.'),
             ('Ask a name again, kindly.',
              'Sorry — what is your name again?'),
             ('Ask for the spelling.',
              'Can you spell it for me?'),
             ('Say where you live.',
              'I live on the second floor, at number '
              'six.')]),
],

g_point='the verb be: I am, you are, this is',
g_source='the first-meeting sentences on the preview page',
g_rule=['I takes am: I am Amal. I am new here.',
        'You takes are: you are Jonas. Are you new too?',
        'He, she and it take is: she is my neighbour.',
        'This is introduces: this is Mei, from the shop.',
        'Not makes the no: I am not from here.'],
g_mnemonic_title='FOUR SHAPES OF THE FIRST MEETING',
g_mnemonic=[('I am …', 'who you are',
             'I am Amal. I am new here.', 'badge'),
            ('you are …', 'who they are',
             'You are Jonas, yes?', 'person'),
            ('this is …', 'who somebody else is',
             'This is Mei, our neighbour.', 'speech'),
            ('is this …?', 'the question, turned round',
             'Is this the second floor?', 'book')],
g_mnemonic_cap='Who you are, who they are, who somebody else is, '
               'and the question: four shapes carry the first '
               'day.',
g_mnemonic_note='If you only learn one thing, learn that be '
                'changes with its person: I am, you are, she is. '
                'Three small words, one verb.',
g_fig=('TWO WAYS TO MEET A PERSON', 'THE COLD MEETING',
       ['Hello.',
        '(a nod, no name)',
        'Yes. Bye.',
        '(the door closes)'],
       'THE WARM MEETING',
       ['Hello — I am Amal. I am new here.',
        'You are Jonas, yes? Nice to meet you.',
        'This is my door, number six.',
        'See you, Jonas.'],
       'no name is given, and nothing opens', 'two names are '
       'kept, and a door stays open'),
g_fig_cap='The same stairwell, two meetings. Only one of them '
          'has names in it.',
g_tasks=[
 dict(kind='gap', rubric='Write am, are or is.',
      example='I ____________ new here.  →  am',
      pairs=[('I ____________ new here.', 'am'),
             ('You ____________ Jonas, yes?', 'are'),
             ('She ____________ my neighbour.', 'is'),
             ('This ____________ Mei, from the shop.', 'is'),
             ('We ____________ on the second floor.', 'are'),
             ('____________ this the way to the lift?', 'Is')]),
 dict(kind='short', rubric='Rewrite the cold line as a warm '
                           'line.',
      example='Hello.  →  Hello — I am Amal. I am new here.',
      pairs=[('Hello.',
              'Hello — I am Amal. I am new here.'),
             ('(a nod, no name)',
              'You are Jonas, yes? Nice to meet you.'),
             ('Yes. Bye.',
              'See you, Jonas. Good morning, Mrs Devi.'),
             ('Who?',
              'Sorry — what is your name again?'),
             ('(silence at the lift)',
              'Is this the way to the second floor?'),
             ('(the door closes)',
              'This is my door, number six — come and '
              'knock.')]),
 dict(kind='short', rubric='Answer from the first-minute table '
                           'at the start of this unit.',
      example='What comes first?  (the hello)',
      pairs=[('What comes first?', 'the hello — good morning, '
              'good evening'),
             ('What is the heart of the first minute?', 'the '
              'name — say it, spell it, say theirs back'),
             ('What comes after the name?', 'the spelling, '
              'letter by letter'),
             ('What does “I am new here” tell people?', 'the '
              'place — you are here for the first days'),
             ('What keeps the door open?', 'the goodbye: nice '
              'to meet you, see you'),
             ('Why say a name back?', 'a name said back is a '
              'name kept')]),
 dict(kind='gap', rubric='Find what is wrong in each line and '
                         'write the right word.',
      example='I is new here.  →  am',
      pairs=[('I is new here.', 'am'),
             ('You is Jonas, yes?', 'are'),
             ('She am my neighbour.', 'is'),
             ('This are Mei, from the shop.', 'is'),
             ('I am live on the second floor.', 'live'),
             ('We is at number six.', 'are')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you listen, '
             'then the task after. The transcripts are at the '
             'back of this book, but do not read them first.',
listening=[
 dict(title='Two names on the stairs', genre='street exchange',
      what='Amal meeting her neighbour Jonas for the first time, '
           'at the door of Maple Court',
      speakers=['Amal Haddad', 'Jonas Weber'],
      conv_lines=[('L', 'Hello — I am Amal. I am new '
                        'here.'),
                  ('R', 'Jonas. From number five, next '
                        'door.'),
                  ('L', 'Nice to meet you, Jonas.'),
                  ('R', 'Amal — did I say it right?'),
                  ('L', 'Nearly. A-M-A-L. Amal.'),
                  ('R', 'Amal. Welcome to Maple Court.')],
      conv_note='Six turns: the hello, the names, the spelling, '
                'the welcome.',
      conv_cap='A whole first meeting, with both names kept.',
      fig=F.step_sequence('THE FIRST MEETING, MOVE BY MOVE',
            ['The hello, and your own name first.',
             'Their name, and nice to meet you.',
             'The name made sure: spell it if it slips.',
             'The place: which floor, which door.',
             'The goodbye that keeps the door open.'],
            note='Five moves. Listen for who spells a name, and '
                 'why.'),
      fig_cap='The shape of a first meeting, before you hear '
              'one.',
      script=[('Amal', 'Oh — hello. Sorry, the box is '
               'heavy.'),
              ('Jonas', 'Let me hold the door. There.'),
              ('Amal', 'Thank you. I am Amal. I am new '
               'here.'),
              ('Jonas', 'I thought so. I am Jonas, from '
               'number five.'),
              ('Amal', 'Number five — next door, then.'),
              ('Jonas', 'Next door, yes. Welcome to Maple '
               'Court.'),
              ('Amal', 'Nice to meet you, Jonas.'),
              ('Jonas', 'Nice to meet you too — Amal, is '
               'it?'),
              ('Amal', 'Nearly. A-M-A-L. Amal.'),
              ('Jonas', 'Amal. Good — now I have it.'),
              ('Amal', 'And I have Jonas. That is easy.'),
              ('Jonas', 'Are you on this floor too?'),
              ('Amal', 'Yes — number six. The door by the '
               'lift.'),
              ('Jonas', 'Then we are neighbours twice: '
               'floor and wall.'),
              ('Amal', 'Is the lift always this slow?'),
              ('Jonas', 'Always. The stairs are my '
               'advice.'),
              ('Jonas', 'Where are you from, Amal — if I '
               'may ask?'),
              ('Amal', 'From a city by the sea. Far from '
               'here.'),
              ('Jonas', 'Westbridge is good to new people. '
               'Slow, but good.'),
              ('Amal', 'The people are friendly. You are '
               'the third today.'),
              ('Jonas', 'Third? Then the day is going '
               'well.'),
              ('Amal', 'And is Mrs Devi the landlady?'),
              ('Jonas', 'She is. Ground floor. Say good '
               'evening, not hello.'),
              ('Amal', 'Then the stairs it is. See you, '
               'Jonas.'),
              ('Jonas', 'See you, Amal. Knock if you need '
               'anything.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what gets made '
                 'sure.',
          how='Use the move-by-move figure. Decide, then '
              'listen.',
          example='The thing made sure is   a) the floor   b) '
                  'the name   c) the lift.   Answer: b',
          bank=['the hello', 'the names', 'the spelling', 'the '
                'goodbye'],
          bank_head='The moves of the first meeting',
          pics=['speech', 'badge', 'pen', 'door'],
          pairs=[('Jonas lives at   a) number four   b) number '
                  'five   c) number six', 'b'),
                 ('Amal spells her name because   a) Jonas '
                  'says it nearly right   b) it is long   c) '
                  'he asks twice', 'a'),
                 ('Jonas says the stairs are   a) cold   b) '
                  'his advice   c) closed', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Let me hold the door. There.',
               pairs=[('Thank you. I am Amal. I am '
                       '____________ here.', 'new'),
                      ('I am Jonas, from number '
                       '____________.', 'five'),
                      ('Welcome to Maple '
                       '____________.', 'Court'),
                      ('Nearly. A-M-A-L. '
                       '____________.', 'Amal'),
                      ('Yes — number six. The door by the '
                       '____________.', 'lift'),
                      ('Knock if you need '
                       '____________.', 'anything')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does Jonas do first?  (he holds '
                       'the door)',
               pairs=[('What does Jonas do first?',
                       'he holds the door for Amal'),
                      ('How does Amal make her name sure?',
                       'she spells it: A-M-A-L'),
                      ('Why does Jonas say they are '
                       'neighbours twice?',
                       'same floor, and the flats share a '
                       'wall'),
                      ('What is Jonas’s advice?',
                       'take the stairs — the lift is '
                       'slow'),
                      ('What keeps the door open at the '
                       'end?',
                       'see you, and knock if you need '
                       'anything')])),
 dict(title='Why the name comes first', genre='friendly '
            'coaching',
      what='Mei telling Amal how the shop remembers names, and '
           'why saying a name back keeps it',
      speakers=['Mei Chen', 'Amal Haddad'],
      conv_lines=[('L', 'A name said back is a name '
                        'kept.'),
                  ('R', 'So I say it the moment I hear '
                        'it.'),
                  ('L', 'Say it, use it, and it stays.'),
                  ('R', 'And if it slips away?'),
                  ('L', 'Ask again — asking is not rude.'),
                  ('R', 'Losing the name is the rude '
                        'part.')],
      conv_cap='Say it back, use it, and ask again when it '
               'slips.',
      fig=F.mini_table('HOW A NAME STAYS',
            ['Move', 'What it does'],
            [['hear it', 'the name arrives — once'],
             ['say it back', 'nice to meet you, Jonas'],
             ['use it soon', 'see you, Jonas — within a '
              'minute'],
             ['ask again', 'sorry — what is your name '
              'again?'],
             ['spell it', 'for names that slip: letter by '
              'letter']],
            highlight=[1]),
      fig_cap='Five moves that keep a name. The second is the one most people miss.',
      script=[('Amal', 'Mei, you know every name on this '
               'street. How?'),
              ('Mei', 'Not every name. But I keep the ones '
               'I hear.'),
              ('Amal', 'That is the part I lose.'),
              ('Amal', 'I hear a name, and it is gone.'),
              ('Mei', 'Because you hear it and move on.'),
              ('Mei', 'A name said back is a name kept.'),
              ('Amal', 'Said back — you mean, repeat '
               'it?'),
              ('Mei', 'The moment you hear it. Nice to '
               'meet you, Jonas.'),
              ('Mei', 'Then use it once more, soon. See '
               'you, Jonas.'),
              ('Amal', 'Twice in the first minute.'),
              ('Mei', 'Twice in the first minute, and it '
               'is yours.'),
              ('Amal', 'And when it still slips away?'),
              ('Mei', 'Then ask again. Asking is not '
               'rude.'),
              ('Amal', 'It feels rude. The person just '
               'told me.'),
              ('Mei', 'Losing the name is the rude part. '
               'Asking is care.'),
              ('Mei', 'And for the hard ones, ask for the '
               'letters.'),
              ('Amal', 'Can you spell it for me?'),
              ('Mei', 'That one. People love spelling '
               'their own name.'),
              ('Amal', 'Say it back, use it, ask again, '
               'spell it.'),
              ('Amal', 'And names from other countries? '
               'The long ones?'),
              ('Mei', 'The same five moves. They work in '
               'every language on earth.'),
              ('Mei', 'And smile while you do it. That is '
               'the whole shop.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what is rude and '
                 'what is not.',
          how='Use the how-a-name-stays table. Decide, then '
              'listen.',
          example='Asking a name again is   a) rude   b) care   '
                  'c) strange.   Answer: b',
          bank=['say it back', 'use it soon', 'ask again',
                'spell it'],
          bank_head='The moves that keep a name',
          pics=['speech', 'clock', 'book', 'pen'],
          pairs=[('A name said back is a name   a) lost   b) '
                  'kept   c) wrong', 'b'),
                 ('Mei says to use the name again   a) '
                  'tomorrow   b) within a minute   c) next '
                  'week', 'b'),
                 ('People love   a) spelling their own name   '
                  'b) long forms   c) quiet shops', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Not every name. But I keep the ones I '
                       'hear.',
               pairs=[('Because you hear it and move '
                       '____________.', 'on'),
                      ('A name said back is a name '
                       '____________.', 'kept'),
                      ('Then use it once more, '
                       '____________.', 'soon'),
                      ('Twice in the first ____________, and '
                       'it is yours.', 'minute'),
                      ('Losing the name is the rude part. '
                       'Asking is ____________.', 'care'),
                      ('And for the hard ones, ask for the '
                       '____________.', 'letters')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why do names slip away?  (we hear them '
                       'and move on)',
               pairs=[('Why do names slip away?',
                       'we hear them and move on'),
                      ('What keeps a name?',
                       'saying it back the moment you hear '
                       'it'),
                      ('How soon should you use it again?',
                       'within the first minute'),
                      ('Why is asking again not rude?',
                       'losing the name is the rude part; '
                       'asking is care'),
                      ('What helps with the hard names?',
                       'the letters — can you spell it for '
                       'me?')])),
 dict(title='The day I arrived', genre='told experience',
      what='Tunde telling Amal about his own first day in '
           'Westbridge, years ago, and the one greeting that '
           'changed it',
      speakers=['Tunde Okafor', 'Amal Haddad'],
      conv_lines=[('L', 'My first day here, I knew nobody '
                        'at all.'),
                  ('R', 'So what changed it?'),
                  ('L', 'One driver said: I am Victor. And '
                        'you?'),
                  ('R', 'One greeting, with a name in '
                        'it.'),
                  ('L', 'I gave my name back, and the city '
                        'began.'),
                  ('R', 'So now you greet everyone '
                        'first.')],
      conv_cap='One greeting with a name in it, and a city '
               'opens.',
      fig=F.contrast('ONE FIRST DAY, TWO WAYS',
            'WITHOUT NAMES', ['A new city, and nobody '
                              'knows you.',
                              'You say only thank you and '
                              'sorry.',
                              'The days stay quiet.',
                              'The city stays a map.'],
            'WITH NAMES', ['One person says their name '
                           'to you.',
                           'You give your name back.',
                           'Two more names the next '
                           'week.',
                           'The city becomes people.'],
            'a city without names stays a map', 'a city with '
            'names becomes people'),
      fig_cap='The same first day, two ways. Names are what '
              'turn a map into a city.',
      script=[('Amal', 'Tunde, were you born in Westbridge?'),
              ('Tunde', 'No. I came here years ago, with '
               'one bag.'),
              ('Amal', 'What was the first day like?'),
              ('Tunde', 'Quiet. I knew nobody at all.'),
              ('Tunde', 'For a week I said only thank you '
               'and sorry.'),
              ('Amal', 'A whole week without a name.'),
              ('Tunde', 'Then I started work at the bus '
               'garage.'),
              ('Tunde', 'An old driver came over. He said: '
               'I am Victor. And you?'),
              ('Amal', 'And you said your name.'),
              ('Tunde', 'I am Tunde. Two words. My first '
               'two here.'),
              ('Tunde', 'He said it back: Tunde. Welcome.'),
              ('Amal', 'A name said back is a name kept — '
               'Mei says that.'),
              ('Tunde', 'Mei is right. I felt kept.'),
              ('Amal', 'And after Victor?'),
              ('Tunde', 'After Victor, two more names that '
               'week.'),
              ('Tunde', 'Then the street had faces. The '
               'city began.'),
              ('Amal', 'So now you greet everyone on the '
               'bus first.'),
              ('Tunde', 'First, always, with my name when '
               'there is time.'),
              ('Tunde', 'Somebody on that bus is having '
               'their quiet week.'),
              ('Amal', 'And one greeting can end it.'),
              ('Amal', 'And do you remember Victor '
               'still, after all these years?'),
              ('Tunde', 'Every morning. His photo is still '
               'in the garage, by the door.'),
              ('Tunde', 'Mine did. I am just paying it '
               'back.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what changed the '
                 'first day.',
          how='Look at the two-ways figure. Decide, then '
              'listen.',
          example='The change came from   a) a map   b) a '
                  'greeting with a name   c) a new bag.   '
                  'Answer: b',
          bank=['the quiet week', 'the first name', 'the week '
                'after', 'the bus today'],
          bank_head='The four parts of the story',
          pics=['suitcase', 'badge', 'calendar', 'bus'],
          pairs=[('Tunde came to Westbridge with   a) his '
                  'family   b) one bag   c) a job', 'b'),
                 ('For a week he said only   a) hello and '
                  'bye   b) thank you and sorry   c) '
                  'nothing', 'b'),
                 ('The first name came from   a) a neighbour '
                  '  b) an old driver   c) a shop', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='No. I came here years ago, with one '
                       'bag.',
               pairs=[('Quiet. I knew ____________ at '
                       'all.', 'nobody'),
                      ('He said: I am Victor. And '
                       '____________?', 'you'),
                      ('I am Tunde. Two words. My first two '
                       '____________.', 'here'),
                      ('He said it back: Tunde. '
                       '____________.', 'Welcome'),
                      ('Then the street had '
                       '____________.', 'faces'),
                      ('I am just paying it '
                       '____________.', 'back')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What were Tunde’s first two words?  (I '
                       'am Tunde)',
               pairs=[('What was the first week like?',
                       'quiet — only thank you and sorry'),
                      ('What did Victor say?',
                       'I am Victor. And you?'),
                      ('What were Tunde’s first two words '
                       'here?',
                       'I am Tunde'),
                      ('What happened after that week?',
                       'two more names, and the city '
                       'began'),
                      ('Why does Tunde greet everyone '
                       'first?',
                       'somebody is having their quiet '
                       'week, and he is paying it '
                       'back')])),
],

speaking=[
 dict(title='The first meeting, run whole', genre='scripted '
            'model',
      rubric='Run a whole first meeting: hello, names, '
             'spelling, place, goodbye.',
      how='Work in pairs. Read the model twice. Then close the '
          'book and run it with your own names and your own '
          'doors.',
      model=[('You', 'Hello — I am Amal. I am new here.'),
             ('Partner', 'I am Jonas, from number five.'),
             ('You', 'Nice to meet you, Jonas.'),
             ('Partner', 'Amal — did I say it right?'),
             ('You', 'Nearly. A-M-A-L. Amal.'),
             ('You', 'See you, Jonas — I am at number '
              'six.')],
      conv=['Amal Haddad', 'Jonas Weber'],
      conv_lines=[('L', 'Hello — I am Amal. I am new '
                        'here.'),
                  ('R', 'I am Jonas, from number five.'),
                  ('L', 'Nice to meet you, Jonas.'),
                  ('R', 'Nice to meet you too, Amal.')],
      frame=[['Change this', 'To this'],
             ['Amal', 'your own name'],
             ['number five and six', 'your own doors'],
             ['new here', 'your own first day'],
             ['see you', 'your own goodbye']],
      fig=F.phrase_box('THE FIRST MEETING, IN FIVE LINES', [
          ('Hello', ['Hello — I am Amal. I am new here.']),
          ('Their name', ['Nice to meet you, Jonas.']),
          ('Made sure', ['Nearly. A-M-A-L. Amal.']),
          ('The place', ['I am at number six, by the '
                         'lift.']),
          ('Goodbye', ['See you, Jonas.'])]),
      fig_cap='A whole first meeting in five spoken lines, with '
              'both names kept.',
      checklist=['your own name came first, with I am',
                 'their name was said back at once',
                 'a slipping name was spelled, not dropped',
                 'the goodbye used their name']),
 dict(title='The cold meeting, warmed', genre='register shift',
      rubric='A partner says the cold lines; you warm each one '
             'with a name.',
      how='Your partner reads the cold column from the grammar '
          'figure. You answer each line warmly. Then swap.',
      model=[('Partner', 'Hello.'),
             ('You', 'Hello — I am Amal. I am new here.'),
             ('Partner', '(a nod, no name)'),
             ('You', 'You are Jonas, yes? Nice to meet '
              'you.'),
             ('Partner', 'Yes. Bye.'),
             ('You', 'See you, Jonas. Knock if you need '
              'anything.')],
      frame=[['Change this', 'To this'],
             ['a bare hello', 'a hello with your name'],
             ['a nod', 'their name, asked or said back'],
             ['bye', 'a goodbye with a name in it'],
             ['silence', 'one small question']],
      fig=F.contrast('THE SAME STAIRS, TWO VOICES',
            'COLD', ['Hello.',
                     '(a nod)',
                     'Yes. Bye.'],
            'WARM', ['Hello — I am Amal.',
                     'You are Jonas, yes?',
                     'See you, Jonas.'],
            'no names, nothing opens', 'two names, a door '
            'opens'),
      fig_cap='Every cold line has a warm twin, and the warmth '
              'is always a name.',
      checklist=['every cold line got a warm answer',
                 'a name appeared in every answer',
                 'the question shapes used be: are you …? is '
                 'this …?',
                 'the voice stayed warm at speed']),
 dict(title='First meetings from the cards', genre='role-play '
            'with a task',
      rubric='Run a first meeting from a card — and keep it '
             'going when a name slips.',
      how='Student A plays the new person on the card. Student '
          'B lives in the building. A name must slip once, and '
          'be mended kindly. Then swap.',
      model=[('You', 'Good evening — I am Amal, from number '
              'six.'),
             ('Person', 'Good evening. I am Ana. Or — '
              'Hana?'),
             ('You', 'Sorry — can you say it again?'),
             ('Person', 'Hana. H-A-N-A.'),
             ('You', 'Hana. Nice to meet you, Hana.'),
             ('Person', 'And you said Amal, yes? Nice to '
              'meet you.')],
      conv=['Amal Haddad', 'Mrs Devi'],
      conv_lines=[('L', 'Good evening, Mrs Devi.'),
                  ('R', 'Good evening, Amal. Settling '
                        'in?'),
                  ('L', 'Slowly. The boxes are winning.'),
                  ('R', 'They always do, the first '
                        'week.')],
      cards=[dict(who='Person card 1', brief='You moved into '
                  'number nine today. You are tired, and your '
                  'name is often said wrong. The student '
                  'greets you, gets the name right by asking '
                  'for the spelling, and tells you one useful '
                  'thing about the building.'),
             dict(who='Person card 2', brief='You have lived '
                  'in the building for years and know '
                  'everyone. You test the student kindly: you '
                  'give two names — yours and your dog’s — '
                  'and see which one they keep.')],
      fig=F.step_sequence('WHEN A NAME SLIPS',
            ['Notice it slipping — do not guess.',
             'Say sorry once, and ask again.',
             'Ask for the letters if it is a hard one.',
             'Say it back, right, at once.',
             'Use it again before the goodbye.'],
            stop_points=[0],
            note='The marked step is the honest one: a guessed '
                 'name goes wrong; an asked name goes right.'),
      fig_cap='Five moves when a name slips. Asking beats '
              'guessing, every time.',
      checklist=['the greeting fitted the time of day',
                 'the slipping name was asked, not guessed',
                 'the spelling was used for the hard name',
                 'both names were used again at the '
                 'goodbye']),
],

reading=[
 dict(title='Why the first minute matters', genre='textbook '
            'extract',
      fig=F.mini_table('WHAT EACH MOVE OF THE FIRST MINUTE '
                       'DOES',
            ['Move', 'What it does'],
            [['your name first', 'gives before it asks'],
             ['their name, said back', 'keeps the name, and '
              'honours it'],
             ['the spelling', 'mends a name before it goes '
              'wrong'],
             ['the place', 'turns a stranger into a '
              'neighbour'],
             ['the goodbye with a name', 'leaves the door '
              'open']],
            highlight=[1]),
      fig_cap='Five moves, one job: two people leave the first '
              'minute with both names kept.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which move gives before it asks?',
                      'What does the goodbye with a name '
                      'do?']),
      text=[
       'Every day in a new city begins with strangers. The '
       'bus driver, the person at the till, the neighbour on '
       'the stairs. Most of them stay strangers. The first '
       'minute decides which ones do not.',
       'Think about what an empty hello gives the other person. Almost nothing. It is polite, and it is '
       'empty. They cannot call you anything. They cannot '
       'ask you anything. The meeting is over before it '
       'starts.',
       'Now add one thing: your name. Hello — I am Amal. I '
       'am new here. Six words, and everything changes. You '
       'have given something first. The other person can '
       'now give their own name back. Most people do, '
       'because a given name asks for one.',
       'Then comes the move most people miss: say their name back. Nice to meet you, Jonas. It feels small. '
       'It is not small. A name said back is a name kept — '
       'and the person hears that you kept it. Nothing '
       'warms a stranger faster.',
       'Names go wrong, and that is normal. The mend is '
       'simple and kind: sorry — what is your name again? '
       'Can you spell it for me? Nobody minds the asking. '
       'People mind the guessing, and they mind being '
       'nobody. Asking says: your name matters to me.',
       'End with the name one more time. See you, Jonas. '
       'The door stays open, and the next hello is easy. '
       'That is the whole trade of the first minute: two '
       'names, given and kept. It costs six words. It '
       'turns a map of strangers into a city of people.'],
      source=('Greeting sequences and name repetition are '
              'core politeness routines across English-'
              'speaking settings.',
              'Common usage, described for learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What decides which strangers stay '
                       'strangers?  (the first minute)',
               pairs=[('What decides which strangers stay '
                       'strangers?',
                       'the first minute'),
                      ('What does a bare hello give?',
                       'almost nothing — polite, and '
                       'empty'),
                      ('What changes everything?',
                       'your name, given first'),
                      ('Which move do most people skip?',
                       'saying the other name back'),
                      ('What do people mind?',
                       'the guessing, and being nobody — '
                       'not the asking'),
                      ('What is the whole trade of the '
                       'first minute?',
                       'two names, given and kept')])},
      post=dict(kind='short', rubric='Why is it built this '
                                     'way? Answer in a few '
                                     'words.',
               example='Why does your name come first?  (it '
                       'gives before it asks)',
               pairs=[('Why does your name come first?',
                       'it gives before it asks'),
                      ('Why say their name back at once?',
                       'the person hears that you kept it'),
                      ('Why is asking again kind, not '
                       'rude?',
                       'asking says: your name matters to '
                       'me'),
                      ('What does the first minute turn a '
                       'map into?',
                       'a city of people')])),
 dict(title='Two doors on one landing', genre='annotated scene',
      fig=F.contrast('THE SAME LANDING, TWICE',
            'DOOR ONE', ['A nod on the stairs, for '
                         'weeks.',
                         'No names, ever.',
                         'A parcel waits in the rain.',
                         'Nobody knows whose it is.'],
            'DOOR TWO', ['One hello with a name, week '
                         'one.',
                         'Two names, kept.',
                         'A parcel is taken in, dry.',
                         'A note under the door: it is '
                         'at number five.'],
            'strangers who share a wall', 'neighbours who '
            'share a landing'),
      fig_cap='The same landing, two histories. The difference '
              'was one hello with a name in it.',
      pre=dict(rubric='Look at the two doors. Find three '
                      'things.',
               how='Twenty seconds. You will read about each '
                   'one next.',
               items=['what happened at door one for weeks',
                      'what week one was like at door two',
                      'what happens to each parcel']),
      text=[
       'Here is one landing in one building, told twice. '
       'Same stairs, same two doors, same rain in November. '
       'The difference is a single first minute, months '
       'ago.',
       'At door one, the neighbours nod. They have nodded '
       'for weeks. Both are polite. Neither knows a name, '
       'and every week makes the asking harder. You cannot '
       'say — sorry, who are you? — in week nine. So they '
       'nod, and the wall between the flats stays a wall.',
       'One November day a parcel comes for door one. The '
       'neighbour is out. The driver cannot leave it with '
       'a stranger who has no name to write, so the parcel '
       'waits in the rain, and the evening is spent on the '
       'phone about it.',
       'At door two, the first week went differently. One '
       'hello — I am Hana, from number nine. One name '
       'back. Six words each. Nothing more all month: a '
       'good morning here, a see you there, each one with '
       'a name in it.',
       'The same November day, a parcel comes for door '
       'two. The neighbour is out. But the driver meets '
       'Hana on the stairs, and Hana can say the one sentence that works: I am her neighbour — leave it with me. '
       'The parcel sleeps dry at number nine. A note goes '
       'under the door: your parcel is with me. H.',
       'Nothing in this story needed friendship. Nobody '
       'had dinner together. The whole difference was '
       'names: given once, kept, and used. A name is what '
       'lets a city trust you with small things — a '
       'parcel, a door, a message. Give it early. Week '
       'nine is too late.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the difference between the '
                       'doors?  (a single first minute)',
               pairs=[('What is the difference between the '
                       'doors?',
                       'a single first minute, months '
                       'ago'),
                      ('Why does asking get harder every '
                       'week?',
                       'you cannot ask a name in week '
                       'nine'),
                      ('Why does the first parcel wait in '
                       'the rain?',
                       'the driver cannot leave it with a '
                       'no-name stranger'),
                      ('What was given at door two, and '
                       'when?',
                       'two names, in the first week'),
                      ('What is the one sentence that works?',
                       'I am her neighbour — leave it with '
                       'me'),
                      ('What did the whole difference need?',
                       'names — given, kept, and used; not '
                       'friendship')])},
      post=dict(kind='short', rubric='What is missing? Write '
                                     'what door two does '
                                     'instead.',
               example='A nod, for weeks.  (one hello with a '
                       'name, in week one)',
               pairs=[('A nod, for weeks.',
                       'one hello with a name, in week '
                       'one'),
                      ('No names, ever.',
                       'two names, kept and used'),
                      ('The parcel waits in the rain.',
                       'the neighbour takes it in, dry'),
                      ('Nobody knows whose it is.',
                       'a note under the door: it is at '
                       'number five')])),
 dict(title='Hello around the world', genre='explainer',
      fig=F.step_sequence('ONE GREETING, MANY SHAPES',
            ['Some places shake hands; some bow; some kiss '
             'the air.',
             'Some use first names at once; some wait.',
             'Some ask “how are you?” and want no answer.',
             'Every place gives the name a place of '
             'honour.',
             'When unsure: smile, give your name, and '
             'follow.'],
            note='Five facts about hellos. The last line is '
                 'the travel rule.'),
      fig_cap='Greetings change shape from place to place. The '
              'name inside them does not.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with your own country.',
               items=['How do people greet in your country — '
                      'hands, bow, kiss, words?',
                      'When can a stranger use your first '
                      'name?']),
      text=[
       'Travel far enough and the hello changes shape. In one city, people shake hands, every morning. In another, they bow, and the hands stay '
       'at the sides. In a third, friends kiss the air by '
       'one cheek, or both, or three times — and strangers '
       'do not.',
       'The words change too. Some languages have a '
       'morning greeting, a day greeting and an evening '
       'greeting, and people mind which one you use. '
       'English asks how are you? — and mostly wants two '
       'words back: fine, thanks. The question is a '
       'greeting wearing a question’s clothes.',
       'Names are the part people feel most. In some '
       'places, first names come out in the first minute, '
       'even with a boss. In others, the family name and a '
       'title come first — Mrs Devi, Mr Weber — and the '
       'first name is a gift given later. Using it too early feels too fast; too late feels cold. Locals '
       'feel the line without thinking.',
       'So what does a newcomer do, with all these shapes? '
       'Three things, and they work almost everywhere. '
       'Smile first: every country reads a smile. Give '
       'your own name early, and say the other name back '
       'with care. And then follow: greet the way the '
       'other person greets, use the name the way they '
       'use yours.',
       'Notice what never changes. Nobody, anywhere, '
       'minds hearing their own name said right. Nobody '
       'minds being asked — can you spell it for me? — '
       'and everybody minds being nobody. The shapes of '
       'hello are many. The heart of it is one: I see '
       'you, and I will keep your name.',
       'So learn the local shape, and do not fear it. You '
       'will bow too low or shake too long once or twice, '
       'and people will smile, because you tried. The '
       'name you kept will cover every small mistake '
       'around it.'],
      source=('Greeting customs vary widely across cultures; '
              'name use and address norms are a common focus '
              'of intercultural guidance.',
              'General intercultural practice, described for '
              'learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does “how are you?” mostly want '
                       'back?  (fine, thanks)',
               pairs=[('How does the hello change shape?',
                       'hands, bows, kisses — and different '
                       'words'),
                      ('What does “how are you?” mostly '
                       'want?',
                       'two words back: fine, thanks'),
                      ('What is the first name in some '
                       'places?',
                       'a gift given later'),
                      ('What three things work almost '
                       'everywhere?',
                       'smile first, give your name early, '
                       'then follow'),
                      ('What does nobody anywhere mind?',
                       'hearing their own name said '
                       'right'),
                      ('What covers the small mistakes?',
                       'the name you kept')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the travel rule in your own words.',
          example='Strangers everywhere kiss the air three '
                  'times.  —  false: friends do, in some '
                  'places',
          bank=['the shapes', 'the question', 'the names',
                'the rule'],
          bank_head='The four ideas of the reading',
          pics=['speech', 'book', 'badge', 'tick'],
          pairs=[('Every country reads a smile.', 'true'),
                 ('“How are you?” always wants a long, true '
                  'answer.',
                  'false — mostly two words: fine, thanks'),
                 ('First names come out at the same time '
                  'everywhere.',
                  'false — some places give them later, '
                  'with care'),
                 ('Being asked to spell your name is '
                  'annoying everywhere.',
                  'false — nobody minds; people mind being '
                  'nobody'),
                 ('The heart of every greeting is the same.', 'true')])),
],

writing=[
 dict(title='The hello note', genre='note',
      rubric='Write the small note a new neighbour puts under '
             'the next door.',
      how='Four short lines: hello and your name, your door, '
          'one friendly line, and a greeting to end.',
      fig=F.form_annotated('THE NOTE, LINE BY LINE', 'FOUR '
            'LINES',
            [('Hello', 'hello — I am Amal, your new '
              'neighbour'),
             ('The door', 'I am at number six, by the '
              'lift'),
             ('One line', 'knock if the music is ever too '
              'loud'),
             ('The end', 'nice to meet you — Amal')],
            callouts=[(0, 'your name, given first'),
                      (2, 'one line that opens a door')]),
      fig_cap='Four lines under a door. The name appears twice '
              '— first and last.',
      model=['Hello — I am Amal, your new neighbour.',
             'I am at number six, by the lift.',
             'Knock if the music is ever too loud.',
             'Nice to meet you — Amal.'],
      scaffold=['Hello, and your name', 'Your door', 'One '
                'friendly line', 'The end, with your name '
                'again'],
      checklist=['the name came first, with I am',
                 'the door number was there',
                 'one line opened a door, kindly',
                 'the name closed the note']),
 dict(title='The name card', genre='script card',
      rubric='Write your own first-meeting card: the five '
             'lines you will say.',
      how='One line per move: hello, your name and place, '
          'their name back, the spelling, the goodbye.',
      fig=F.mini_table('THE CARD, LINE BY LINE',
            ['Move', 'Your line'],
            [['the hello', 'hello — good morning — good '
              'evening'],
             ['your name', 'I am …, from number …'],
             ['their name back', 'nice to meet you, …'],
             ['the spelling', 'can you spell it for me?'],
             ['the goodbye', 'see you, … — knock if you '
              'need anything']],
            highlight=[2]),
      fig_cap='Five lines on one card. The said-back name is '
              'the one that keeps.',
      model=['Good morning — I am Amal.',
             'I am new here, at number six.',
             'Nice to meet you, Jonas.',
             'Sorry — can you spell it for me?',
             'See you, Jonas.'],
      scaffold=['The hello', 'Your name and place', 'Their '
                'name, said back', 'The mend, if it slips',
                'The goodbye with a name'],
      checklist=['every line fitted in one breath',
                 'your name and theirs both appeared',
                 'the mend line was ready, kindly',
                 'the goodbye used their name']),
 dict(title='Three people, three lines', genre='pocket lines',
      rubric='Write one line to each of three people you met '
             'this week.',
      how='Three people in your own week, real or invented. One line each: the name, and one true thing. Use is or are in every line.',
      fig=F.mini_table('THE POCKET LINES',
            ['Person', 'The line'],
            [['the neighbour', 'Jonas is my neighbour at '
              'number five.'],
             ['the shopkeeper', 'Mei is at the shop every '
              'morning.'],
             ['the driver', 'Tunde is the driver on the '
              'nine bus.'],
             ['the rule under them', 'one name, one true '
              'thing, one be']],
            highlight=[3]),
      fig_cap='Three lines, three kept names. This is how a '
              'city gets written down.',
      model=['Jonas is my neighbour at number five.',
             'Mei is at the shop every morning, with her '
             'family.',
             'Tunde is the driver on the nine bus, and he '
             'greets everyone first.'],
      scaffold=['The neighbour', 'The shopkeeper or the '
                'cafe', 'The driver or the street'],
      checklist=['each line held a name',
                 'each line held one true thing',
                 'each line used is or are',
                 'the three people were three different '
                 'places']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms '
             'are the same, the sentences are new. Do them in '
             'order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The first minute, rebuilt',
   kind='order', rubric='Put the five moves of the first '
                        'minute in order.',
   how='Then say why your name comes before their name.',
   example='Hello — I am Amal. I am new here.  —  1',
   bank=['the hello and your name', 'their name back', 'the '
         'spelling', 'the place', 'the goodbye'],
   bank_head='The five moves these lines belong to',
   pics=['speech', 'badge', 'pen', 'house'],
   pairs=[('Hello — I am Amal. I am new here.', '1'),
          ('Nice to meet you, Jonas.', '2'),
          ('Nearly. A-M-A-L. Amal.', '3'),
          ('I am at number six, by the lift.', '4'),
          ('See you, Jonas.', '5')],
   fig=F.step_sequence('THE FIRST MINUTE, IN ORDER',
     ['Hello, and your name.', 'Their name, said back.',
      'The spelling, if it slips.', 'The place.',
      'The goodbye with a name.'],
     stop_points=[1],
     note='The marked move is the said-back name — the one most people miss, and the one that keeps.'),
   fig_cap='Five moves, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle '
                         'a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='Tunde works at   a) the shop   b) the bus garage   '
           'c) the cafe.   Answer: b',
   bank=['the bag', 'the week', 'the garage', 'the bus '
         'today'],
   bank_head='The four small things to listen for this time',
   pics=['suitcase', 'calendar', 'door', 'bus'],
   pairs=[('Tunde arrived with   a) one bag   b) his family   '
           'c) two friends', 'a'),
          ('Victor was   a) a neighbour   b) an old driver   '
           'c) a cook', 'b'),
          ('After that week came   a) two more names   b) a '
           'new job   c) a new flat', 'a'),
          ('Tunde greets first because he is   a) the boss   '
           'b) paying it back   c) bored', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'what Tunde carried'],
      ['the feeling', 'who Victor was'],
      ['the moral', 'what came after that week']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The landing test',
   rubric='Meet three people on one landing, fast: a '
          'neighbour, a visitor, and the landlady.',
   how='Student B plays all three, one after another. Three minutes, then swap — then say which greeting people use in your own street.',
   model=[('Neighbour', 'Oh — hello. You must be the new '
           'one.'),
          ('You', 'Yes — I am Amal, from number six. And '
           'you are …?'),
          ('Visitor', 'I am just visiting. Looking for '
           'number nine?'),
          ('You', 'Number nine is one more floor up.'),
          ('Mrs Devi', 'Good evening. Settling in?'),
          ('You', 'Good evening, Mrs Devi. Slowly — but '
           'the neighbours are kind.')],
   checklist=['each person got the right greeting',
              'your name came out in the first breath',
              'each answer used am, are or is',
              'the landlady got the family name, not the '
              'first'],
   fig=F.conversation('THREE HELLOS ON ONE LANDING',
     dict(name='You', role='new at number six', skin='4',
          hair='black', style='tied', tunic='teal'),
     dict(name='The landing', role='three people, one '
          'evening', skin='1', hair='grey', style='short',
          tunic='sand'),
     [('R', 'You must be the new one.'),
      ('L', 'I am Amal, from number six. And you '
            'are …?'),
      ('R', 'Good evening. Settling in?'),
      ('L', 'Good evening, Mrs Devi. Slowly.')],
     note='Three meetings in three minutes: the names must '
          'come fast, and land right.'),
   fig_cap='The landing test: three hellos, three registers, '
           'no notes.'),
 dict(skill='writing', title='The building list',
   rubric='Write the four lines of your building list: who is '
          'where.',
   how='Four lines a guest could use alone: name, door, and '
       'one fact, with is in every line.',
   model=['Amal is at number six, by the lift.',
          'Jonas is at number five, next door.',
          'Mrs Devi is on the ground floor — the landlady.',
          'The lift is slow; the stairs are faster.'],
   scaffold=['You', 'The neighbour', 'The landlady', 'One '
             'thing about the building'],
   checklist=['a guest could find each door from the list',
              'every line used is or are',
              'each person had a name and a place',
              'the list fitted on one small page'],
   fig=F.mini_table('THE BUILDING LIST',
     ['Line', 'Why it is there'],
     [['name and door', 'a guest can knock on the right '
       'one'],
      ['one fact', 'the line is worth reading'],
      ['the building line', 'the one thing every guest '
       'needs']],
     highlight=[0]),
   fig_cap='Four lines, one small page. A building, written '
           'down.'),
 dict(skill='reading', title='Warm or cold?',
   kind='sort', rubric='Sort the lines: write W for a warm '
                       'line and C for a cold one.',
   columns=('W', 'C'),
   how='The test: is there a name in it, or room for one? '
       'Then turn two C lines into W ones.',
   example='See you, Jonas.  —  W',
   bank=['a name is in it', 'no name, no room', 'asks for a '
         'name', 'drops the name'],
   bank_head='What makes each line warm or cold',
   pics=['badge', 'cross', 'speech', 'tick'],
   pairs=[('See you, Jonas.', 'W'),
          ('Hello.', 'C'),
          ('You are Jonas, yes? Nice to meet you.', 'W'),
          ('Yes. Bye.', 'C'),
          ('Sorry — what is your name again?', 'W'),
          ('(a nod)', 'C')],
   fig=F.contrast('WARM AND COLD',
     'WARM', ['see you, Jonas',
              'I am Amal, from number six',
              'can you spell it for me?'],
     'COLD', ['hello (and nothing)',
              'yes. bye.',
              'a nod on the stairs'],
     'a name, given or kept', 'no name, and no room for '
     'one'),
   fig_cap='Warm lines carry names. Cold lines carry nothing. '
           'Sort them fast, every time.'),
],

fluency=dict(
  title='The first meeting, three times',
  rubric='Run the whole first meeting out loud, with three '
         'different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same meeting every '
      'time. Nothing new goes in.',
  content=['Hello — I am Amal. I am new here.',
           'I come from a city by the sea.',
           'You are Jonas, yes? Nice to meet you.',
           'Sorry — can you spell it for me?',
           'I live on the second floor, at number six.',
           'See you, Jonas.'],
  words=['the name', 'the neighbour', 'the building', 'the '
         'greeting', 'to meet', 'to live', 'to spell',
         'to come from'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can run a whole first meeting: your name given '
        'first, their name said back and kept, a slipped name '
        'mended, and a goodbye that keeps the door open.',
  ask='Which line fell out first when you spoke faster — and '
      'what does the meeting lose when that line goes?',
  icons=['badge', 'person', 'house', 'speech']),

cases_intro='Three short cases from real streets and stairs. '
            'Each one can be answered in more than one way. Work '
            'in threes. Say what you would do, and give a reason '
            'every time. The words you need are under each '
            'case.',
cases=[
 dict(tier='B', title='The name you lost in week one',
  situation=['A neighbour said her name on your first day. You '
             'were tired, and it slipped away at once. Now it '
             'is week four. She greets you warmly, by name, '
             'every morning — and you answer with only '
             'hello.',
             'Every week makes the asking feel harder, and '
             'the mornings are getting shorter.'],
  who=['Amal Haddad'],
  facts=['The name was given once, in week one, and lost.',
         'She uses your name every single morning.',
         'Asking now costs one small sorry; guessing can go '
         'very wrong.',
         'A friendly door is worth more than a quiet, easy week.'],
  question='How do you get a name back in week four?',
  questions=['Why does the asking get harder every week?',
             'What does the sorry actually cost — and what '
             'does it buy?',
             'What can you add so the name never slips '
             'again?'],
  words=['the name', 'the neighbour', 'to spell', 'to meet',
         'the greeting'],
  language=[('Owning it', ['I am so sorry — you know my '
                           'name, and I lost yours.',
                           'Can you tell me again? And can '
                           'you spell it?']),
            ('Keeping it this time', ['Thank you, Hana. '
                                      'Good morning, '
                                      'Hana.',
                                      'Said back, used '
                                      'once, written down '
                                      'at home.'])],
  how='In threes. Five minutes. One person plays the '
      'neighbour, warm and a little surprised.',
  point='You can mend a lost name at any week with one '
        'honest sorry — and keep it this time by saying it '
        'back, using it once, and writing it down.',
  ask='Say the owning-it sentence out loud, and the line '
      'you will use the next morning.',
  note='Nobody in this case did anything wrong. The case is '
       'about how a small honest sorry beats a long '
       'comfortable silence.',
  icons=['badge', 'cross', 'speech', 'tick']),
 dict(tier='C', title='The neighbour who does not want to '
                      'talk',
  situation=['The man at number eight answers your warm '
             'hello with a nod. Every time. No name, no '
             'words, for three weeks. Your other neighbours '
             'say: he is like that with everyone.',
             'You want to be a good neighbour — and he may just want quiet.'],
  who=['Amal Haddad'],
  facts=['A nod is also an answer, and it is not rude.',
         'Some people want neighbours, not friends.',
         'Warm words that push stop being warm.',
         'The door can stay open without being knocked '
         'on.'],
  question='What does good neighbouring look like when the '
           'other person wants quiet?',
  questions=['What is the difference between warm and too much?',
             'What does his nod actually say?',
             'What small things keep a door open without '
             'pushing it?'],
  words=['the neighbour', 'the greeting', 'to meet', 'to '
         'live'],
  language=[('Keeping it light', ['Good morning. (and '
                                  'nothing more)',
                                  'The nod back, with a '
                                  'smile.']),
            ('Leaving the door open', ['I am at number six '
                                       'if you ever need '
                                       'anything.',
                                       'Said once — then '
                                       'never again.'])],
  how='In threes. Five minutes. One person plays the quiet '
      'man; his nod must stay a nod.',
  point='You can respect a quiet neighbour and still be '
        'one: the same small greeting every day, no questions, and one open-door line said exactly once.',
  ask='Say the one open-door line — and say when you would '
      'stop offering more.',
  note='The case has no fix, on purpose. Not every door '
       'opens, and good neighbouring includes leaving one '
       'closed kindly.',
  icons=['person', 'door', 'tick', 'speech']),
 dict(tier='C', title='Two names, one of them hard',
  situation=['At the cafe you meet two people at once. One '
             'name you know well. The other is long, from a '
             'language you have never heard, and you do not '
             'catch it — twice.',
             'The easy thing is to talk to the name you '
             'know, and smile at the other. The easy thing '
             'is the cold thing.'],
  who=['Amal Haddad', 'Sofia Marchetti'],
  facts=['A twice-missed name feels harder to ask for, not '
         'easier.',
         'Talking only to the easy name leaves a person '
         'out.',
         'The spelling question works in every language.',
         'People with hard names have heard every bad '
         'guess; an honest ask stands out.'],
  question='How do you keep both people, when one name will '
           'not stick?',
  questions=['Why does the second miss feel worse than the '
             'first?',
             'What does talking only to one name do to the '
             'other person?',
             'How can you make the hard name yours for good '
             '— today?'],
  words=['the name', 'to spell', 'to meet', 'letter by '
         'letter'],
  language=[('The honest third try', ['I want to say your '
                                      'name right — can '
                                      'you say it once '
                                      'more, slowly?',
                                      'And can you spell '
                                      'it for me, letter '
                                      'by letter?']),
            ('Keeping both', ['Saying both names in the '
                              'next sentence.',
                              'Writing the hard one down, '
                              'with its sound.'])],
  how='In threes. Five minutes. The hard name is invented '
      'by the player who holds it — and must be truly '
      'hard.',
  point='You can turn a twice-missed name into a kept one '
        'with the honest third try: say it slowly, spell '
        'it, say it back — and then use both names in one '
        'sentence.',
  ask='Say the honest third try out loud. Then say both '
      'names in one sentence.',
  note='The case is built on a real kindness: people with '
       'hard names remember the stranger who worked to say '
       'them right.',
  icons=['badge', 'pen', 'speech', 'tick']),
],

end_fig_title='THE FIRST DAY, IN ONE PICTURE',
end_fig_steps=['The hello, with your own name first: I am '
               'Amal. I am new here.',
               'Their name, said back at once: nice to meet '
               'you, Jonas.',
               'The mend, when a name slips: can you spell it '
               'for me?',
               'The place: I live on the second floor, at '
               'number six.',
               'The goodbye that keeps the door open: see you, '
               'Jonas.',
               'The rule under it all: a name said back is a '
               'name kept.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'give your name first, and keep every name you '
             'are given.',
end_fig_cap='The whole of Unit 1 on one page.',

p1_recap=['You have met the five moves of the first minute, '
          'and the rule that holds them: a name said back is '
          'a name kept.',
          'You have met the idea under it all: names are what '
          'turn a map of strangers into a city of people.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['badge', 'person', 'house', 'speech'],
p2_recap=['Eight terms you can now use: the name, the '
          'neighbour, the building, the greeting, to meet, to '
          'live, to spell, to come from.',
          'Ten sentences that run a whole first meeting, from '
          'hello to see you.'],
p2_ask='Which three of the eight terms would you need for one '
       'first meeting on your own stairs?',
p3_recap=['You have gone from knowing a term when you see it '
          'to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['Be carries the whole unit: I am, you are, she is, '
          'this is.',
          'The question turns it round: are you …? is this '
          '…?'],
p4_ask='Tell the person next to you who you are and where you '
       'live — in three sentences, each with a be in it.',
p10_recap=['You can run the first meeting whole: hello, names, '
           'spelling, place, goodbye.',
           'You can write the hello note, the name card, and '
           'the three pocket lines.',
           'Unit 2 walks into the first shop — where the '
           'greeting you learned here buys everything '
           'else.'],
p10_ask='Run the first meeting with the person next to you, '
        'with real names, ending with a goodbye that has a '
        'name in it.',
)

for _i, _pt in enumerate([
    'You now know a whole first meeting at a real door — and '
    'what gets spelled, and why.',
    'You now know how a name is kept: said back, used soon, '
    'asked again without fear.',
    'You now know what one greeting with a name in it can do '
    'to a whole city.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What does Amal spell, and what '\
                           'does Jonas offer at the end?'
U['listening'][1]['ask'] = 'What are the five moves that keep '\
                           'a name?'
U['listening'][2]['ask'] = 'What were Tunde’s first two words '\
                           'here, and who asked for them?'

for _i, _pt in enumerate([
    'You can run the first meeting in five lines, with both '
    'names kept.',
    'You can warm every cold line with a name.',
    'You can mend a slipping name kindly — asking, never '
    'guessing.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The first minute is a trade: two names, given and kept, '
    'for six words.',
    'Names are what let a city trust you with small things — '
    'give yours early.',
    'The shapes of hello are many; the heart is one: I see '
    'you, and I will keep your name.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The hello note gives your name twice — first and last.',
    'The name card is the five lines you will actually say.',
    'Three pocket lines, three kept names: a city, written '
    'down.']):
    U['writing'][_i]['point'] = _pt
