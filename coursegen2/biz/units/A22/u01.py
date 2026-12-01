# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=1,
level='A2.2',
allow=['fog', 'kettle', 'drift', 'drifted'],
title='The Office, Part by Part',
strap='CEFR A2.2  ·  Grammar: there is and there are, with the '
      'prepositions of place  ·  One floor of one company, walked '
      'until every part of it has a name and a job',
threads={'domain': ['the reception', 'the department', 'the '
                    'meeting room'],
         'function': ['naming the parts', 'saying where things '
                      'are', 'reading the floor like a map']},
can_do=['name the parts of an office floor and say what each '
        'part is there to do',
        'say where a thing or a person is: next to, behind, '
        'between, opposite',
        'use there is and there are to describe a place I have '
        'never described before',
        'book a shared room and say that it is booked',
        'walk a visitor from the front door to the right desk'],
recycles='nothing — this is the first unit of Book 1. Everything '
         'here is new, and all of it returns.',
prepares='Unit 2, where the people in these rooms get their '
         'titles, and Unit 5, where the desk itself is opened '
         'and its tools are named.',

warm=['Think of a workplace you know — any workplace, any '
      'country. Which part of it did visitors see first, and '
      'what did that first part say about the place?',
      'An office floor is a map of the work: things that happen '
      'together sit together. What sits next to what, and why?',
      'Some rooms belong to everyone and no one — the meeting '
      'room, the kitchen. What goes wrong with rooms like '
      'that, and what keeps them working?'],
warm_fig=F.mini_table('ONE FLOOR, FIVE PARTS',
    ['Part', 'What it is there to do'],
    [['the reception', 'meets every visitor, and guards the '
      'front door'],
     ['the open floor', 'holds the desks, where the daily work '
      'sits'],
     ['the meeting rooms', 'hold the talking, so the floor can '
      'hold the thinking'],
     ['the quiet corner', 'holds the work that needs a closed '
      'door'],
     ['the kitchen', 'holds the coffee, and half the real '
      'conversations']],
    highlight=[0]),
warm_fig_cap='Five parts with five jobs. The reception comes '
             'first for a reason: every visit starts there.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE FIRST WEEK',
    [('the reception', 'door'), ('the department', 'person'),
     ('the meeting room', 'speech'), ('the desk', 'desk'),
     ('to book', 'calendar')], cols=5,
    note='Five words. By the end of this unit you will walk a '
         'visitor across the whole floor with them.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five parts of an office floor — '
             'reception, open floor, meeting rooms, quiet '
             'corner, kitchen — each with its job.',

preview_intro='Everything in this unit uses these eight terms '
              'and these ten sentences. Read this page first. '
              'Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 1',
set_fig_cap='The eight terms you will be able to use by the end '
            'of this unit.',
set=[
 dict(term='the reception', pos='noun', thread='domain',
      definition='the desk at the front door, where every '
                 'visitor is met and signed in',
      example='Every visit to Northgate starts at the '
              'reception.',
      collocation='at reception  ·  the reception desk', recycle=[2, 10]),
 dict(term='the department', pos='noun', thread='domain',
      definition='one team with one kind of work: sales, '
                 'accounts, dispatch',
      example='The sales department sits by the windows.',
      collocation='the sales department  ·  in our '
                  'department', recycle=[2, 9]),
 dict(term='the meeting room', pos='noun', thread='domain',
      definition='a shared room for talking, which must be '
                 'booked before it is used',
      example='There are two meeting rooms, and the small one '
              'is always full.',
      collocation='book the meeting room  ·  in the meeting '
                  'room', recycle=[4, 10]),
 dict(term='the layout', pos='noun', thread='domain',
      definition='the plan of the floor: what is where, and '
                 'what sits next to what',
      example='The layout follows the work: dispatch sits by '
              'the lift.',
      collocation='the layout of the floor  ·  learn the '
                  'layout', recycle=[5, 9]),
 dict(term='to share', pos='verb', thread='function',
      definition='to use one thing together with other '
                 'people',
      example='The two departments share one printer, and '
              'mostly in peace.',
      collocation='share a printer  ·  a shared room', recycle=[5, 7]),
 dict(term='to book', pos='verb', thread='function',
      definition='to put your name and a time on a shared '
                 'room or thing',
      example='Book the room first; the calendar is the law '
              'of the floor.',
      collocation='book the room  ·  booked until three', recycle=[4, 10]),
 dict(term='to lead to', pos='verb', thread='function',
      definition='to go to a place — said of a door, a '
                 'corridor or stairs',
      example='The corridor behind reception leads to the '
              'meeting rooms.',
      collocation='the door leads to  ·  the stairs lead '
                  'to', recycle=[9, 10]),
 dict(term='to sit', pos='verb', thread='function',
      definition='to be in a place — said of people, teams '
                 'and things on the floor',
      example='Accounts sits between sales and the quiet '
              'corner.',
      collocation='sit by the window  ·  the team sits '
                  'here', recycle=[2, 9]),
],
set_note='Eight terms. Say each one out loud twice before you '
         'go on.',
receptive=[
 dict(term='the open floor', definition='the big room of desks '
      'with no walls between them',
      example='The open floor holds twenty desks and one long '
              'argument about the heating.'),
 dict(term='the quiet corner', definition='the closed room for '
      'work that needs silence',
      example='The quiet corner is for reading contracts, not '
              'for phone calls.'),
 dict(term='the kitchen', definition='the small room with the '
      'kettle, the fridge and the news',
      example='Half the floor’s real questions are answered in '
              'the kitchen.'),
 dict(term='the corridor', definition='the narrow way between '
      'rooms',
      example='The corridor leads from reception to the '
              'meeting rooms.'),
 dict(term='next to', definition='directly beside',
      example='The printer is next to the accounts '
              'department.'),
 dict(term='opposite', definition='facing, across from',
      example='The lift is opposite the reception desk.'),
 dict(term='between', definition='with one thing on each '
      'side',
      example='Accounts sits between sales and the quiet '
              'corner.'),
 dict(term='behind', definition='at the back of',
      example='The meeting rooms are behind the reception '
              'wall.'),
 dict(term='to sign in', definition='to write your name and '
      'time at reception',
      example='Every visitor signs in, with no exceptions for '
              'friendly ones.'),
 dict(term='the floor plan', definition='the drawing of the '
      'layout, usually by the lift',
      example='When in doubt, read the floor plan before you '
              'ask.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They describe a whole floor and '
               'walk a visitor across it.',
phrases=[
 ('Naming the parts',
  ['There is one reception, and there are two meeting '
   'rooms.',
   'There is a kitchen at the end of the corridor.']),
 ('Saying where',
  ['The sales department sits by the windows.',
   'The printer is between accounts and the quiet corner.']),
 ('The shared rooms',
  ['The small meeting room is booked until three.',
   'The two departments share one printer.']),
 ('Walking a visitor',
  ['The corridor behind reception leads to the meeting '
   'rooms.',
   'Your meeting is in the second room on the left.']),
],
phrase_note='There is carries one thing; there are carries '
            'more than one. The prepositions do the real work: '
            'next to, opposite, between, behind — learn them '
            'as a set, because the floor is read with them.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the one-floor table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the reception', 'the desk where every visitor is '
          'met'),
         ('the department', 'one team with one kind of '
          'work'),
         ('the meeting room', 'a shared room that must be '
          'booked'),
         ('the layout', 'the plan of what is where'),
         ('to book', 'to put your name and a time on a '
          'room'),
         ('to lead to', 'to go to a place — said of doors '
          'and corridors')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is '
                         'used once.',
      example='Every visit to Northgate starts at the '
              'reception.',
      how='The eight terms are on the preview page.',
      pairs=[('Every visit starts at the '
              '____________.', 'reception'),
             ('The sales ____________ sits by the '
              'windows.', 'department'),
             ('There are two ____________ ____________s, and '
              'the small one is always full.', 'meeting room'),
             ('The ____________ follows the work: dispatch '
              'sits by the lift.', 'layout'),
             ('The two departments ____________ one '
              'printer.', 'share'),
             ('____________ the room first; the calendar is '
              'the law.', 'Book'),
             ('The corridor ____________s ____________ the '
              'meeting rooms.', 'lead … to'),
             ('Accounts ____________s between sales and the '
              'quiet corner.', 'sit')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the '
             'one that does not, and say why.',
      how='Say your reason out loud. More than one reason can '
          'be right.',
      example='the reception / the kitchen / the meeting room '
              '/ to book  —  to book is a verb, the others '
              'are rooms',
      bank=['a room or place', 'something you do', 'a place '
            'word', 'a person'],
      bank_head='The four groups these words fall into',
      pics=['door', 'calendar', 'book', 'person'],
      pairs=[('the reception / the kitchen / the meeting '
              'room / to book', 'to book'),
             ('to share / to sit / to book / the '
              'corridor', 'the corridor'),
             ('next to / between / opposite / the '
              'layout', 'the layout'),
             ('the department / the receptionist / the '
              'visitor / the corridor', 'the corridor'),
             ('share / book / sit / floor', 'floor')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the reception desk',
      how='These are the words that live together. Learn them '
          'in pairs.',
      pairs=[('the reception ____________', 'desk'),
             ('the sales ____________', 'department'),
             ('____________ the meeting room', 'book'),
             ('the ____________ of the floor', 'layout'),
             ('a ____________ printer', 'shared'),
             ('the stairs ____________ to the '
              'kitchen', 'lead')]),
 dict(kind='short', rubric='Say these out loud to your '
                           'partner. Then write them.',
      example='Name the parts.  (There is one reception, and '
              'there are two meeting rooms.)',
      how='Use the sentences from the preview page. Then say '
          'the same sentences about a workplace or a school '
          'in your own country.',
      pairs=[('Name the parts.',
              'There is one reception, and there are two '
              'meeting rooms.'),
             ('Say where sales sits.',
              'The sales department sits by the windows.'),
             ('Say where the printer is.',
              'The printer is between accounts and the '
              'quiet corner.'),
             ('Say that the room is taken.',
              'The small meeting room is booked until '
              'three.'),
             ('Walk the visitor.',
              'The corridor behind reception leads to the '
              'meeting rooms.'),
             ('Finish the walk.',
              'Your meeting is in the second room on the '
              'left.')]),
],

g_point='there is and there are, with the prepositions of '
        'place',
g_source='the floor sentences on the preview page',
g_rule=['One thing takes there is: there is one reception.',
        'More than one takes there are: there are two meeting '
        'rooms.',
        'The question turns it round: is there a kitchen? are '
        'there two rooms?',
        'No takes there is no / there are no: there is no '
        'lift to the top floor.',
        'The prepositions place everything: next to, '
        'opposite, between, behind.'],
g_mnemonic_title='FOUR SHAPES OF THE FLOOR',
g_mnemonic=[('there is …', 'one thing, placed',
             'There is a kitchen at the end.', 'house'),
            ('there are …', 'more than one, placed',
             'There are two meeting rooms.', 'speech'),
            ('is there …?', 'the question, turned round',
             'Is there a quiet corner here?', 'book'),
            ('there is no …', 'the missing thing, named',
             'There is no lift to the top floor.', 'cross')],
g_mnemonic_cap='One thing, many things, the question, and the '
               'missing thing: four shapes describe any floor '
               'on earth.',
g_mnemonic_note='If you only learn one thing, learn the pair: '
                'there is one, there are two — the verb counts '
                'what follows it.',
g_fig=('TWO WAYS TO DESCRIBE A FLOOR', 'THE FOG',
       ['It is big.',
        'There is stuff everywhere.',
        'The rooms are somewhere there.',
        'You will find it, probably.'],
       'THE MAP',
       ['There is one reception, by the door.',
        'There are two meeting rooms behind it.',
        'The printer is between accounts and the corner.',
        'The corridor leads to the kitchen.'],
       'nothing is counted and nothing is placed', 'everything '
       'is counted, and everything is placed'),
g_fig_cap='The same floor, said two ways. The map counts '
          'things and places them; the fog does neither.',
g_tasks=[
 dict(kind='gap', rubric='Write there is, there are, or is '
                         'there.',
      example='____________ one reception.  →  There is',
      pairs=[('____________ one reception, by the '
              'door.', 'There is'),
             ('____________ two meeting rooms behind '
              'it.', 'There are'),
             ('____________ a kitchen on this floor?', 'Is '
              'there'),
             ('____________ no lift to the top '
              'floor.', 'There is'),
             ('____________ twenty desks on the open '
              'floor.', 'There are'),
             ('____________ a quiet corner for '
              'contracts.', 'There is')]),
 dict(kind='short', rubric='Rewrite each fog line as a map '
                           'line.',
      example='It is big.  →  There are twenty desks on the '
              'open floor.',
      pairs=[('It is big.',
              'There are twenty desks on the open '
              'floor.'),
             ('There is stuff everywhere.',
              'There is one printer, between accounts and '
              'the corner.'),
             ('The rooms are somewhere there.',
              'There are two meeting rooms behind the '
              'reception wall.'),
             ('You will find it, probably.',
              'The corridor leads to the kitchen — second '
              'door on the left.'),
             ('The coffee thing is around.',
              'The kitchen is at the end of the corridor, '
              'opposite the stairs.'),
             ('People sit wherever.',
              'Sales sits by the windows, and accounts '
              'sits next to the printer.')]),
 dict(kind='short', rubric='Answer from the one-floor table '
                           'at the start of this unit.',
      example='What does the reception do?  (meets every '
              'visitor, and guards the front door)',
      pairs=[('What does the reception do?',
              'meets every visitor, and guards the front '
              'door'),
             ('Why do the meeting rooms exist?',
              'they hold the talking, so the floor can '
              'hold the thinking'),
             ('What is the quiet corner for?',
              'work that needs a closed door'),
             ('What does the open floor hold?',
              'the desks, where the daily work sits'),
             ('Where are half the real conversations?',
              'in the kitchen'),
             ('Which part does every visit start at?',
              'the reception')]),
 dict(kind='gap', rubric='Find what is wrong in each line and '
                         'write the right word.',
      example='There are one reception.  →  is',
      pairs=[('There are one reception.', 'is'),
             ('There is two meeting rooms.', 'are'),
             ('The printer is among accounts and the '
              'corner.', 'between'),
             ('The lift is opposite of the '
              'reception.', 'opposite'),
             ('The corridor leads at the kitchen.', 'to'),
             ('Sales sit by the windows.', 'sits')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you '
             'listen, then the task after. The transcripts are '
             'at the back of this book, but do not read them '
             'first.',
listening=[
 dict(title='The floor, walked once', genre='orientation '
            'briefing',
      what='Ingrid walking Priya across the whole floor on '
           'her first morning, part by part',
      speakers=['Ingrid Olsen', 'Priya Nair'],
      conv_lines=[('L', 'This floor is a map of the work. '
                        'Walk it once, slowly.'),
                  ('R', 'Reception first, I see.'),
                  ('L', 'Reception first, always. Every '
                        'visit starts here.'),
                  ('R', 'And the rooms behind it?'),
                  ('L', 'Two meeting rooms. Booked, or '
                        'they do not exist for you.'),
                  ('R', 'The calendar is the law. '
                        'Understood.')],
      conv_note='Six turns: the idea of the floor, then its '
                'first two parts.',
      conv_cap='The first walk across the floor, with the '
               'first rule attached to it.',
      fig=F.step_sequence('THE WALK, PART BY PART',
            ['Reception: every visit starts here, and every '
             'visitor signs in.',
             'The meeting rooms, behind reception: booked '
             'first, used second.',
             'The open floor: sales by the windows, '
             'accounts by the printer.',
             'The quiet corner: contracts and closed '
             'doors.',
             'The kitchen, at the end: coffee, and the '
             'floor’s real news.'],
            note='Five stops. Listen for the one rule that '
                 'comes with the meeting rooms.'),
      fig_cap='The shape of the first walk, before you hear '
              'it.',
      script=[('Ingrid', 'Welcome to Northgate, Priya. '
               'Leave your coat; take a pen.'),
              ('Priya', 'A pen on the first morning. That '
               'is promising.'),
              ('Ingrid', 'This floor is a map of the work. '
               'Walk it once, slowly, and you will not get '
               'lost again.'),
              ('Priya', 'Then let us walk it slowly.'),
              ('Ingrid', 'We start where every visit '
               'starts: reception. There is one desk, one '
               'book, and one rule — everybody signs in.'),
              ('Priya', 'Even people we know?'),
              ('Ingrid', 'Especially people we know. The '
               'book does not care about friendship.'),
              ('Ingrid', 'Behind reception there are two '
               'meeting rooms. The big one holds ten; the '
               'small one holds four and the good '
               'chairs.'),
              ('Priya', 'And how do I get one?'),
              ('Ingrid', 'You book it. The calendar is the '
               'law of this floor. An unbooked room does '
               'not exist for you, even when it is '
               'empty.'),
              ('Priya', 'Booked first, used second. '
               'Noted.'),
              ('Ingrid', 'This is the open floor. Sales '
               'sits by the windows, because they like to '
               'be seen. Accounts sits next to the '
               'printer, because they feed it.'),
              ('Priya', 'And the printer belongs to '
               'accounts?'),
              ('Ingrid', 'The printer belongs to everyone, '
               'which is why it causes half our wars. The '
               'two departments share it, mostly in '
               'peace.'),
              ('Ingrid', 'That closed door is the quiet '
               'corner. Contracts are read in there. If '
               'the door is shut, the answer is: come '
               'back later.'),
              ('Priya', 'And the end of the corridor?'),
              ('Ingrid', 'The kitchen. Coffee, the fridge, '
               'and the floor’s real news. You will learn '
               'more there than in the meeting rooms.'),
              ('Priya', 'Reception, the rooms, the floor, '
               'the corner, the kitchen. I have it.'),
              ('Ingrid', 'Then you have the layout. '
               'Tomorrow we add the people.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the rule that '
                 'comes with the meeting rooms.',
          how='Use the walk figure. Decide, then listen.',
          example='The rule is about   a) chairs   b) booking  '
                  ' c) coffee.   Answer: b',
          bank=['reception', 'the rooms', 'the open floor',
                'the kitchen'],
          bank_head='The stops of the walk',
          pics=['door', 'speech', 'desk', 'cup'],
          pairs=[('Everybody signs in —   a) except friends   '
                  'b) with no exceptions   c) only '
                  'strangers', 'b'),
                 ('The small meeting room holds   a) four   '
                  'b) ten   c) two', 'a'),
                 ('Accounts sits next to   a) the windows   '
                  'b) the printer   c) the kitchen', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Welcome to Northgate, Priya.',
               pairs=[('This floor is a ____________ of the '
                       'work.', 'map'),
                      ('There is one desk, one book, and one '
                       '____________.', 'rule'),
                      ('The calendar is the ____________ of '
                       'this floor.', 'law'),
                      ('Sales sits by the ____________, '
                       'because they like to be '
                       'seen.', 'windows'),
                      ('The two departments ____________ it, '
                       'mostly in peace.', 'share'),
                      ('You will learn more ____________ '
                       'than in the meeting rooms.', 'there')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the floor, in one sentence?  '
                       '(a map of the work)',
               pairs=[('What is the floor, in one '
                       'sentence?',
                       'a map of the work'),
                      ('What is the one rule at '
                       'reception?',
                       'everybody signs in, with no '
                       'exceptions'),
                      ('When does an unbooked room exist '
                       'for you?',
                       'never — even when it is empty'),
                      ('Why does accounts sit next to the '
                       'printer?',
                       'because they feed it'),
                      ('Where is the floor’s real news?',
                       'in the kitchen')])),
 dict(title='Why the layout is the way it is', genre='desk-'
            'side coaching',
      what='Omar explaining to Priya why each part of the '
           'floor sits where it sits',
      speakers=['Omar Haddad', 'Priya Nair'],
      conv_lines=[('L', 'Nothing on this floor is where it '
                        'is by accident.'),
                  ('R', 'Dispatch by the lift, for '
                        'example?'),
                  ('L', 'Boxes are heavy. The layout '
                        'carries them, so backs do not.'),
                  ('R', 'And sales by the windows?'),
                  ('L', 'Sales lives on light and noise. '
                        'Accounts needs neither.'),
                  ('R', 'So the floor is the work, drawn '
                        'as rooms.')],
      conv_cap='Every position has a reason, and the reason '
               'is always the work.',
      fig=F.mini_table('WHY EACH PART SITS WHERE IT SITS',
            ['Part', 'The reason'],
            [['dispatch, by the lift', 'boxes are heavy; '
              'the layout carries them'],
             ['sales, by the windows', 'sales lives on '
              'light and noise'],
             ['accounts, by the printer', 'accounts feeds '
              'the printer all day'],
             ['the quiet corner, far from the door',
              'contracts need silence, not traffic'],
             ['the kitchen, at the end', 'everyone walks '
              'the floor to reach it — and meets']],
            highlight=[4]),
      fig_cap='Five positions, five reasons. The last one is '
              'the clever one: the kitchen is far on '
              'purpose.',
      script=[('Priya', 'Omar, can I ask a first-week '
               'question? Why is dispatch all the way by '
               'the lift?'),
              ('Omar', 'Because nothing on this floor is '
               'where it is by accident.'),
              ('Omar', 'Dispatch moves boxes all day, and '
               'boxes are heavy. Put dispatch by the lift, '
               'and the layout carries the boxes, so backs '
               'do not.'),
              ('Priya', 'The layout does the lifting.'),
              ('Omar', 'Exactly. Now look at sales, by the '
               'windows. Sales lives on light and noise '
               'and being seen.'),
              ('Priya', 'And accounts sits in the quietest '
               'part of the open floor.'),
              ('Omar', 'Accounts needs neither light nor '
               'noise. Accounts needs the printer, and '
               'there it is, one step away.'),
              ('Priya', 'And the quiet corner is far from '
               'the front door.'),
              ('Omar', 'As far as the floor allows. A '
               'contract wants silence. The traffic of '
               'the floor — visitors, parcels, questions — '
               'all of it stays near reception.'),
              ('Priya', 'So the noisy work sits near the '
               'door, and the quiet work sits far from '
               'it.'),
              ('Omar', 'That is the whole grammar of the '
               'floor. Noise near the door, silence far '
               'from it, and heavy things near the '
               'lift.'),
              ('Priya', 'Then why is the kitchen at the '
               'very end? Coffee is not heavy.'),
              ('Omar', 'The kitchen is far on purpose. To '
               'reach it, you walk the whole floor.'),
              ('Priya', 'Past every department.'),
              ('Omar', 'Past every department. And on that '
               'walk, sales meets accounts, and dispatch '
               'meets everyone, twice a day, by '
               'accident.'),
              ('Priya', 'So the kitchen is a meeting room '
               'that nobody books.'),
              ('Omar', 'The best one we have. Now you '
               'know the floor better than half the '
               'people on it.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose why the kitchen '
                 'is far away.',
          how='Use the reasons table. Decide, then listen.',
          example='The kitchen is far so that   a) coffee '
                  'stays hot   b) people walk and meet   c) '
                  'the fridge fits.   Answer: b',
          bank=['dispatch', 'sales', 'accounts', 'the '
                'kitchen'],
          bank_head='The parts whose reasons you will hear',
          pics=['van', 'person', 'form', 'cup'],
          pairs=[('Dispatch is by the lift because   a) boxes '
                  'are heavy   b) it was free   c) the view '
                  'is bad', 'a'),
                 ('Sales lives on   a) silence   b) light '
                  'and noise   c) the printer', 'b'),
                 ('The quiet corner is far from   a) the '
                  'windows   b) the front door   c) the '
                  'kitchen', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Because nothing on this floor is '
                       'where it is by accident.',
               pairs=[('…and the layout carries the boxes, '
                       'so ____________ do not.', 'backs'),
                      ('Sales lives on light and noise and '
                       'being ____________.', 'seen'),
                      ('Accounts needs the ____________, and '
                       'there it is, one step away.', 'printer'),
                      ('A contract wants '
                       '____________.', 'silence'),
                      ('To reach it, you walk the whole '
                       '____________.', 'floor'),
                      ('So the kitchen is a meeting room '
                       'that nobody ____________s.', 'book')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the grammar of the floor?  '
                       '(noise near the door, silence far '
                       'from it, heavy things near the '
                       'lift)',
               pairs=[('What is the grammar of the floor?',
                       'noise near the door, silence far '
                       'from it, heavy things near the '
                       'lift'),
                      ('What does the layout carry, and for '
                       'whom?',
                       'the boxes — so backs do not'),
                      ('Why does accounts sit where it '
                       'sits?',
                       'it needs the printer, one step '
                       'away'),
                      ('Why is the kitchen far on purpose?',
                       'so people walk the whole floor and '
                       'meet'),
                      ('What is the kitchen, really?',
                       'the best meeting room — the one '
                       'nobody books')])),
 dict(title='The day the small room was double-booked',
      genre='told experience',
      what='Carlos telling Priya about the morning two '
           'meetings arrived at one room, and what fixed it',
      speakers=['Carlos Rivera', 'Priya Nair'],
      conv_lines=[('L', 'Two meetings, one room, nine '
                        'o’clock sharp.'),
                  ('R', 'Who won?'),
                  ('L', 'Nobody wins a doorway argument. '
                        'The calendar won.'),
                  ('R', 'Because the booking was written '
                        'down.'),
                  ('L', 'Written, timed, named. The quiet '
                        'ones had it in writing.'),
                  ('R', 'So the rule is not polite. It is '
                        'protection.')],
      conv_cap='A doorway argument, ended by a written '
               'booking.',
      fig=F.contrast('ONE ROOM, TWO MORNINGS',
            'WITHOUT THE RULE', ['Two teams arrive at '
                                 'nine.',
                                 'Both are sure the room '
                                 'is theirs.',
                                 'The louder team wins '
                                 'the doorway.',
                                 'The quiet team loses, '
                                 'and remembers.'],
            'WITH THE RULE', ['Two teams arrive at '
                              'nine.',
                              'One name is on the '
                              'calendar.',
                              'The written booking '
                              'decides, in ten '
                              'seconds.',
                              'Nobody is louder; nobody '
                              'remembers a war.'],
            'the loudest voice decides the room', 'the '
            'calendar decides, and stays friends'),
      fig_cap='The same doorway, two mornings. The booking '
              'rule exists for exactly this minute.',
      script=[('Priya', 'Carlos, Ingrid says you were '
               'there the day the small room was double-'
               'booked.'),
              ('Carlos', 'I was in the doorway. Nine '
               'o’clock, two meetings, one room.'),
              ('Priya', 'How does that even happen?'),
              ('Carlos', 'One team had booked it, in the '
               'calendar, the week before. The other had '
               'agreed it — in the kitchen, by the '
               'kettle.'),
              ('Priya', 'A kitchen booking.'),
              ('Carlos', 'A kitchen booking. Real to the people who made it, unseen by everybody else.'),
              ('Priya', 'So what happened in the '
               'doorway?'),
              ('Carlos', 'Voices, first. Both teams were '
               'sure, and sure people get loud.'),
              ('Carlos', 'Then Ingrid arrived, opened the '
               'calendar, and read one line out loud. '
               'Room two, nine to ten, and a name.'),
              ('Priya', 'And that ended it?'),
              ('Carlos', 'In ten seconds. You cannot '
               'argue with a written line. The kitchen '
               'team went to the big room, a little '
               'red.'),
              ('Priya', 'Were people angry afterwards?'),
              ('Carlos', 'That is the strange part. '
               'Nobody was. The calendar took the blame, '
               'and the calendar does not mind.'),
              ('Priya', 'What do you mean, took the '
               'blame?'),
              ('Carlos', 'When a rule decides, no person '
               'has to lose to another person. The rule '
               'loses for them. That is what rules are '
               'for.'),
              ('Priya', 'So book the room, even for ten '
               'minutes, even when the floor is empty.'),
              ('Carlos', 'Especially then. The booking is '
               'not for today. It is for the morning two '
               'meetings arrive at one door.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what ended the '
                 'argument.',
          how='Look at the two-mornings figure. Decide, then '
              'listen.',
          example='The argument was ended by   a) a manager   '
                  'b) a written line   c) a louder voice.   '
                  'Answer: b',
          bank=['the two bookings', 'the doorway', 'the '
                'calendar', 'the day after'],
          bank_head='The four parts of the story',
          pics=['calendar', 'door', 'book', 'person'],
          pairs=[('The second booking was made   a) in the '
                  'calendar   b) in the kitchen   c) by '
                  'email', 'b'),
                 ('Ingrid ended it by   a) deciding herself  '
                  ' b) reading one line aloud   c) moving '
                  'both meetings', 'b'),
                 ('Afterwards, people were   a) angry for '
                  'weeks   b) not angry   c) louder', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='I was in the doorway. Nine o’clock, '
                       'two meetings, one room.',
               pairs=[('The other had agreed it — in the '
                       'kitchen, by the '
                       '____________.', 'kettle'),
                      ('Real to the people who made it, '
                       '____________ by everybody else.', 'unseen'),
                      ('Both teams were sure, and sure '
                       'people get ____________.', 'loud'),
                      ('You cannot argue with a written '
                       '____________.', 'line'),
                      ('The calendar took the ____________, '
                       'and the calendar does not '
                       'mind.', 'blame'),
                      ('It is for the morning two meetings '
                       'arrive at one ____________.', 'door')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What was the second booking?  (a '
                       'kitchen booking — real to its '
                       'makers, invisible to everyone '
                       'else)',
               pairs=[('What was the second booking?',
                       'a kitchen booking — unseen by everybody else'),
                      ('What did Ingrid actually do?',
                       'opened the calendar and read one '
                       'line out loud'),
                      ('Why was nobody angry afterwards?',
                       'the calendar took the blame, and '
                       'it does not mind'),
                      ('What are rules for, in Carlos’s '
                       'words?',
                       'when a rule decides, no person has '
                       'to lose to another person'),
                      ('When is the booking really for?',
                       'the morning two meetings arrive at '
                       'one door')])),
],

speaking=[
 dict(title='The floor, described whole', genre='scripted '
            'model',
      rubric='Describe the whole floor in six lines: count '
             'the parts and place them.',
      how='Work in pairs. Read the model twice. Then close '
          'the book and describe the floor of a workplace or '
          'school you know.',
      model=[('You', 'There is one reception, by the front '
              'door.'),
             ('You', 'Behind it there are two meeting '
              'rooms.'),
             ('You', 'Sales sits by the windows; accounts '
              'sits next to the printer.'),
             ('Partner', 'And is there somewhere quiet?'),
             ('You', 'There is a quiet corner, far from the '
              'door.'),
             ('You', 'And the kitchen is at the end — past '
              'everything, on purpose.')],
      conv=['Priya Nair', 'Carlos Rivera'],
      conv_lines=[('L', 'There is one reception, by the '
                        'front door.'),
                  ('R', 'And behind it?'),
                  ('L', 'Two meeting rooms. The small one '
                        'has the good chairs.'),
                  ('R', 'You learned the floor fast.')],
      frame=[['Change this', 'To this'],
             ['the reception', 'your place’s first part'],
             ['two meeting rooms', 'your place’s shared '
              'rooms'],
             ['sales and accounts', 'your place’s teams'],
             ['the kitchen', 'your place’s meeting-place']],
      fig=F.phrase_box('THE FLOOR, IN FIVE LINES', [
          ('Count', ['There is one reception; there are two '
                     'meeting rooms.']),
          ('Place', ['Sales sits by the windows.']),
          ('Between', ['The printer is between accounts and '
                       'the corner.']),
          ('Lead', ['The corridor leads to the kitchen.']),
          ('The rule', ['The rooms are booked, or they do '
                        'not exist.'])]),
      fig_cap='A whole floor in five spoken lines: counted, '
              'placed, and ruled.',
      checklist=['there is and there are matched what they '
                 'counted',
                 'every part got a preposition: next to, '
                 'behind, between',
                 'at least one line used leads to',
                 'the booking rule appeared once']),
 dict(title='The fog, mapped', genre='register shift',
      rubric='A partner speaks in fog; you answer in map.',
      how='Your partner reads the fog column from the '
          'grammar figure. You answer each line with counted, '
          'placed sentences. Then swap.',
      model=[('Partner', 'It is big.'),
             ('You', 'There are twenty desks on the open '
              'floor.'),
             ('Partner', 'The rooms are somewhere there.'),
             ('You', 'There are two meeting rooms, behind '
              'the reception wall.'),
             ('Partner', 'You will find it, probably.'),
             ('You', 'The corridor leads to the kitchen — '
              'second door on the left.')],
      frame=[['Change this', 'To this'],
             ['big', 'a number and a place'],
             ['stuff', 'the thing, counted'],
             ['somewhere', 'a preposition'],
             ['probably', 'a corridor and a door']],
      fig=F.contrast('THE SAME FLOOR, TWO VOICES',
            'FOG', ['It is big.',
                    'There is stuff everywhere.',
                    'You will find it.'],
            'MAP', ['There are twenty desks.',
                    'The printer is between accounts and '
                    'the corner.',
                    'The corridor leads to the kitchen.'],
            'nothing can be found from this', 'anything can '
            'be found from this'),
      fig_cap='Fog cannot be walked. A map can. The '
              'difference is numbers and prepositions.',
      checklist=['every fog line got a map answer',
                 'every answer counted or placed something',
                 'no answer used “somewhere” or “stuff”',
                 'the voice stayed helpful at speed']),
 dict(title='Walking the visitor', genre='role-play with a '
            'task',
      rubric='Walk a visitor from reception to the right '
             'room — and handle the wrong turn kindly.',
      how='Student A is the visitor, with a meeting in room '
          'two at ten. Student B walks them. The visitor takes one wrong turn; the walker puts it right quietly. Then swap.',
      model=[('Visitor', 'Good morning — I have a meeting '
              'with Ms Tanaka at ten.'),
             ('You', 'Good morning. One moment — you are '
              'signed in? Good.'),
             ('You', 'Your meeting is in room two. The '
              'corridor behind me leads there.'),
             ('Visitor', '(turns toward the open floor)'),
             ('You', 'This way — behind the reception wall. '
              'Second door on the left.'),
             ('Visitor', 'Found it. Thank you.')],
      conv=['Priya Nair', 'Mr Mensah'],
      conv_lines=[('L', 'Your meeting is in room two, '
                        'behind this wall.'),
                  ('R', 'Behind the wall — so not across '
                        'the floor?'),
                  ('L', 'Not across the floor. Second '
                        'door on the left.'),
                  ('R', 'A well-run front door. I notice '
                        'these things.')],
      cards=[dict(who='Visitor card 1', brief='You are a '
                  'client, early for a meeting in the small '
                  'room. You would rather wait at a desk on '
                  'the open floor, near your meeting '
                  'partner. The walker offers the right '
                  'waiting place instead, kindly: the '
                  'chairs by reception.'),
             dict(who='Visitor card 2', brief='You are a '
                  'delivery driver with a heavy parcel for '
                  'dispatch. You ask for the shortest way. '
                  'The walker places dispatch for you — by '
                  'the lift — and signs you in first, '
                  'because everybody signs in.')],
      fig=F.step_sequence('THE VISITOR WALK',
            ['Greet, and check the sign-in.',
             'Name the room and place it: behind, next to, '
             'opposite.',
             'Point the way: the corridor leads there.',
             'Catch the wrong turn quietly: this way.',
             'Hand over at the door, by name.'],
            stop_points=[0],
            note='The marked step is the rule: nobody walks '
                 'the floor unsigned, however friendly.'),
      fig_cap='Five moves of the visitor walk. The sign-in '
              'is the one that never bends.',
      checklist=['the sign-in came before the walking',
                 'the room was placed with a preposition, '
                 'not pointed at',
                 'the wrong turn was put right quietly',
                 'the walk ended at the door, by name']),
],

reading=[
 dict(title='The floor is a map of the work', genre='textbook '
            'extract',
      fig=F.mini_table('WHAT THE LAYOUT DOES ALL DAY',
            ['Choice', 'What it quietly does'],
            [['dispatch by the lift', 'carries every heavy '
              'box a shorter way'],
             ['accounts by the printer', 'saves a hundred '
              'small walks a day'],
             ['noise near the door', 'keeps traffic away '
              'from thinking'],
             ['the kitchen far away', 'makes the floor meet '
              'itself twice a day'],
             ['the rooms behind reception', 'puts visitors '
              'one turn from their meeting']],
            highlight=[3]),
      fig_cap='Five quiet choices. A good layout works all '
              'day and is thanked never.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which choice saves a hundred small '
                      'walks a day?',
                      'What does the faraway kitchen make '
                      'the floor do?']),
      text=[
       'Walk into any workplace in any country and you are reading a document, whether you know it or '
       'not. The floor is a map of the work. Where things '
       'sit is a record of what the place does all day, '
       'and of what it has learned about itself. A new person who learns the layout in the first week '
       'has read the company’s first and most honest '
       'page.',
       'Start with what sits near the front door. '
       'Reception is always first, and not only for '
       'politeness. The front of the floor takes the traffic: visitors, deliveries, questions, the '
       'postman, the lost. Every knock from outside — the lost, the early, the loud — is met, sorted and held there, which '
       'is why the work that needs silence sits as far '
       'from the door as the floor allows. Noise near the '
       'door, thinking far from it — that is the first '
       'law of layout, and you will find it in offices, '
       'libraries and workshops alike.',
       'The second law is about weight and distance. '
       'Things that are moved all day sit next to the '
       'thing that moves them. Dispatch sits by the lift '
       'because boxes are heavy, and a layout that makes '
       'people carry weight across a floor is a layout '
       'that pays for itself in bad backs. Accounts sits '
       'by the printer for the same reason, though what '
       'they carry is paper. A hundred small walks a day, '
       'saved by one good decision, is more time than any '
       'meeting ever gave back.',
       'The third law is the strange one: some distance '
       'is put there on purpose. The kitchen sits at the '
       'far end of many floors not because nobody wanted '
       'it closer, but because the walk is the point. To '
       'reach the coffee, every person crosses the whole '
       'floor, past every department, twice a day. Sales '
       'meets accounts by accident; dispatch hears what '
       'the front desk is worried about. The kitchen is '
       'the one meeting room that nobody books, and some '
       'of the floor’s best decisions are born next to '
       'its kettle.',
       'And the shared rooms — the meeting rooms, booked '
       'by calendar — sit behind reception, one turn from '
       'the front door. A visitor reaches their meeting '
       'without crossing the open floor, which protects the visitor from the noise, and the floor from being stopped. The booking rule protects '
       'something too, as Unit 1’s third recording shows: '
       'when a written line decides who has the room, no '
       'person has to lose to another person.',
       'So read your own floor the way you would read a '
       'page. Ask of every part: what sits here, and why '
       'here? Where a layout is good, you will find a '
       'reason within one question. Where you cannot find '
       'the reason, you have usually found tomorrow’s '
       'improvement — or the one wall nobody may move.'],
      source=('Workplace layout commonly follows traffic, '
              'adjacency and shared-resource principles of '
              'the kind described here.',
              'Common workplace practice, described for '
              'learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What is the floor?  (a map of the '
                       'work)',
               pairs=[('What is the floor?',
                       'a map of the work — the company’s '
                       'most honest page'),
                      ('What is the first law of layout?',
                       'noise near the door, thinking far '
                       'from it'),
                      ('Why does dispatch sit by the '
                       'lift?',
                       'boxes are heavy; the layout should '
                       'carry them'),
                      ('What is the strange third law?',
                       'some distance is put there on '
                       'purpose'),
                      ('What is the kitchen, really?',
                       'the one meeting room nobody '
                       'books'),
                      ('What does the booking rule '
                       'protect?',
                       'people — no person has to lose to '
                       'another person')])},
      post=dict(kind='short', rubric='Why is it built this '
                                     'way? Answer in a few '
                                     'words.',
               example='Why is reception always first?  (the '
                       'front absorbs the traffic)',
               pairs=[('Why is reception always first?',
                       'the front of the floor takes the traffic'),
                      ('Why do the quiet rooms sit far '
                       'from the door?',
                       'the thinking must sit away from '
                       'the noise'),
                      ('Why is the faraway kitchen a good '
                       'choice?',
                       'the walk makes the floor meet '
                       'itself twice a day'),
                      ('What have you found when a part '
                       'has no reason?',
                       'tomorrow’s improvement — or the '
                       'wall nobody may move')])),
 dict(title='One visitor, across the floor', genre='annotated '
            'scene',
      fig=F.contrast('THE SAME VISIT, TWICE',
            'FLOOR ONE', ['The visitor wanders in, '
                          'unsigned.',
                          'Nobody owns the first '
                          'minute.',
                          'He crosses the open floor, '
                          'asking desk by desk.',
                          'He arrives late, hurried, '
                          'and unannounced.'],
            'FLOOR TWO', ['Reception meets him at the '
                          'door.',
                          'Signed in, named, '
                          'expected.',
                          'One corridor, one turn, '
                          'room two.',
                          'He arrives early, calm, and '
                          'thought well of the '
                          'place.'],
            'the visit happens to the visitor', 'the floor '
            'carries the visitor'),
      fig_cap='The same visitor, two floors. On one of them, '
              'the layout did the hosting.',
      pre=dict(rubric='Look at the two floors. Find three '
                      'things.',
               how='Twenty seconds. You will read about each '
                   'one next.',
               items=['what happens to the unsigned '
                      'visitor',
                      'how many turns the good floor '
                      'needs',
                      'what each visitor thinks at the '
                      'end']),
      text=[
       'Here is one visitor — a buyer, early, slightly '
       'nervous — arriving for the same ten o’clock '
       'meeting on two different floors. The meeting is the same. The floors are not, and by one minute '
       'past ten the two versions of this man think two '
       'different things about the company.',
       'On the first floor, the front door opens onto '
       'everything at once. There is no reception desk — '
       'or there is one, and nobody is at it. The '
       'visitor stands in the doorway, unsigned and '
       'unmet, holding his coat. Nobody owns his first '
       'minute, so his first minute belongs to doubt. He '
       'picks a direction and crosses the open floor, '
       'asking desk by desk for a name he half '
       'remembers. Everyone he interrupts is kind; '
       'every kindness still stops somebody’s work. '
       'He reaches the right room late and in a hurry, brought there by a person who was doing something else.',
       'On the second floor, the desk by the door has a person at it, and that person looks up first. Good morning — Mr Mensah? They are '
       'expecting you. One line in the book: name, '
       'time, who he is here for. The corridor behind '
       'reception leads to the meeting rooms; his is '
       'the second door on the left. One turn, no '
       'crossing, no asking. He is early, so there are '
       'two chairs by the window and an offer of '
       'coffee. At ten he walks into room two calm, '
       'and the meeting begins on time with a man who '
       'has already decided the company is well run.',
       'Count what the second floor spent to make that '
       'difference. One staffed desk. One book. One '
       'corridor placed so that visitors never cross '
       'the working floor. A booking that put the '
       'right meeting behind the right door. Add the chairs by the window, which say that early guests were expected too, and the offer of coffee, which costs a minute and is remembered for a year. None of it is expensive, and none of it happened today: it was all decided months ago, when '
       'somebody drew the layout.',
       'That is the quiet truth about floors. A good layout is a welcome, decided in advance. The '
       'visitor thinks the people were wonderful — '
       'and they were, but mostly they were standing '
       'in a plan that made wonderful easy. The first '
       'floor’s people were just as kind. They were '
       'standing in a plan that made kindness expensive, one stopped minute at a time.',
       'So when the visit matters, do not only brief '
       'the people. Walk the way the visitor will walk, from the street door to the chair. Every '
       'step that needs a question is a step the '
       'layout has not finished. Fix the steps, and '
       'the welcome takes care of itself.'],
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='Who owns the visitor’s first minute '
                       'on floor one?  (nobody — so it '
                       'belongs to doubt)',
               pairs=[('Who owns the first minute on floor '
                       'one?',
                       'nobody — so it belongs to doubt'),
                      ('What is every kindness on the open '
                       'floor?',
                       'an interruption all the same'),
                      ('What three things meet him on '
                       'floor two?',
                       'a staffed desk, one line in the '
                       'book, one corridor'),
                      ('When was the difference decided?',
                       'months ago, when somebody drew '
                       'the layout'),
                      ('What is a good layout, in one '
                       'phrase?',
                       'hospitality, decided in advance'),
                      ('What should you walk before a big '
                       'visit?',
                       'the route the visitor will walk, '
                       'street door to chair')])},
      post=dict(kind='short', rubric='What is missing? Write '
                                     'what floor two does '
                                     'instead.',
               example='The visitor wanders in, unsigned.  '
                       '(reception meets him, and one line '
                       'goes in the book)',
               pairs=[('The visitor wanders in, unsigned.',
                       'reception meets him, and one line '
                       'goes in the book'),
                      ('He crosses the floor, asking desk '
                       'by desk.',
                       'one corridor, one turn, room '
                       'two'),
                      ('He arrives late and flustered.',
                       'he arrives early and calm, with '
                       'coffee offered'),
                      ('Kindness is expensive, one stopped minute at a time.',
                       'the plan makes wonderful '
                       'easy')])),
 dict(title='Shared things, and why they need rules',
      genre='explainer',
      fig=F.step_sequence('HOW A SHARED THING STAYS SHARED',
            ['Name it as shared, out loud, from day one.',
             'Give it one simple rule: book it, refill it, '
             'return it.',
             'Write the rule where the thing lives.',
             'Let the rule take the blame when it must.',
             'Thank the people who keep it — sometimes, '
             'out loud.'],
            note='Five habits. The fourth is the deep one: '
                 'rules exist so people do not have to '
                 'lose to people.'),
      fig_cap='A shared thing with no rule becomes somebody’s '
              'thing. The rule is what keeps it everyone’s.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with a shared thing in your own '
                   'home, school or workplace.',
               items=['Think of a shared thing that worked. '
                      'What kept it working?',
                      'Think of one that was always in '
                      'trouble. What was missing?']),
      text=[
       'Every floor has things that belong to everyone: '
       'the meeting rooms, the printer, the kitchen, the one good pen. Shared things are where a workplace is most itself — and where it breaks '
       'first. Nobody fights over their own desk. The fights happen over the things with no name on them. The shared things are also where a new person is watched, kindly, in the first week: how you treat the kitchen is read as how you will treat the team.',
       'The pattern is old and universal. A shared thing '
       'with no rule slowly becomes somebody’s thing. '
       'The team nearest the printer starts to feel it '
       'is theirs; the room nobody books becomes the '
       'room one loud team always has; the milk that '
       'everyone buys becomes the milk that one person '
       'buys, with feelings attached. None of this '
       'needs bad people. It only needs no rule, and a '
       'few weeks.',
       'The fix is far smaller than the problem: one simple rule per shared thing, written where '
       'the thing lives. The meeting room’s rule is the '
       'calendar: booked, or it does not exist for you, '
       'even when it is empty. The printer’s rule is '
       'the refill: the one who empties the paper '
       'fills the paper. The kitchen’s rule is the '
       'sink: your cup, your wash. Each rule fits in '
       'one sentence, and each one answers the only '
       'question that ever starts a war: whose turn is '
       'it to give way?',
       'Notice what a written rule does in the hot '
       'moment. The day two meetings arrived at one '
       'door, the calendar’s written line ended the '
       'argument in ten seconds — and, more '
       'importantly, nobody had to win. When a rule '
       'decides, no person loses to another person; '
       'both lose, politely, to the rule, and the rule does not mind. That is the real job of the '
       'booking, the refill line and the sink sign: '
       'they are machines for keeping colleagues out '
       'of each other’s way.',
       'There is one more habit, and floors that have '
       'it feel different within a week. Shared things are kept alive by unseen work — the refill, the cleaned counter, the returned chair. Where '
       'that work is never seen, it stops. Where '
       'somebody says, now and then and out loud, '
       'thank you for keeping the kitchen good — it continues, and the floor quietly teaches itself to be kind. The thanks needs no meeting and no prize. One sentence by the kettle, with people in it, is enough — the floor hears it, and the next refill happens a little faster.',
       'So when you arrive somewhere new, learn the '
       'shared things first, and learn their rules with more care than you learn the team chart. '
       'The team chart tells you who answers to who. '
       'The printer tells you who the place really '
       'is.'],
      source=('Shared-resource rules — booking systems, '
              'refill norms, kitchen conventions — are '
              'standard workplace practice worldwide.',
              'Common workplace practice, described for '
              'learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='Where do the fights happen?  (over '
                       'the things with no name on them)',
               pairs=[('Where does a workplace break '
                       'first?',
                       'over the shared things — the ones '
                       'with no name on them'),
                      ('What does a shared thing with no '
                       'rule become?',
                       'somebody’s thing, in a few '
                       'weeks'),
                      ('What is the meeting room’s rule?',
                       'booked, or it does not exist — '
                       'even when empty'),
                      ('What happens when a rule decides?',
                       'no person loses to another '
                       'person'),
                      ('What keeps shared things alive?',
                       'invisible work — and thanks said '
                       'out loud, sometimes'),
                      ('What does the printer tell you?',
                       'who the place really is')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the rules-take-the-blame idea in '
              'your own words.',
          example='Shared things break because people are '
                  'bad.  —  false: they break for want of a '
                  'rule',
          bank=['the pattern', 'the one-line rule', 'the hot '
                'moment', 'the thanks'],
          bank_head='The four ideas of the reading',
          pics=['cross', 'book', 'clock', 'star'],
          pairs=[('Nobody fights over their own desk.', 'true'),
                 ('A good sharing rule needs a long '
                  'document.',
                  'false — one sentence, written where the '
                  'thing lives'),
                 ('An empty booked room may be used '
                  'quietly.',
                  'false — unbooked use is how the rule '
                  'dies'),
                 ('When the calendar decides, somebody '
                  'must still lose face.',
                  'false — both lose politely to the '
                  'rule'),
                 ('Invisible work continues even when '
                  'nobody ever sees it.',
                  'false — unseen work stops; thanks '
                  'keeps it alive')])),
],

writing=[
 dict(title='The floor, written down', genre='description',
      rubric='Write the six lines that describe your floor '
             'to a person who has never seen it.',
      how='Count the parts with there is / there are, place '
          'them with prepositions, and end with the one '
          'rule a newcomer must know.',
      fig=F.form_annotated('THE DESCRIPTION, LINE BY LINE',
            'SIX LINES',
            [('Count', 'there is one reception; there are '
              'two meeting rooms'),
             ('Place', 'sales by the windows; accounts by '
              'the printer'),
             ('Between', 'the printer is between accounts '
              'and the corner'),
             ('Lead', 'the corridor leads to the '
              'kitchen'),
             ('The quiet', 'the quiet corner is far from '
              'the door'),
             ('The rule', 'the rooms are booked, or they '
              'do not exist')],
            callouts=[(0, 'the verb counts what follows '
                          'it'),
                      (5, 'end on the rule a newcomer '
                          'needs')]),
      fig_cap='Six lines that replace a floor plan. The '
              'rule is the line people actually need.',
      model=['There is one reception, by the front door.',
             'Behind it there are two meeting rooms.',
             'Sales sits by the windows, and accounts sits '
             'next to the printer.',
             'The quiet corner is far from the door, for '
             'the contracts.',
             'The corridor leads to the kitchen, past '
             'everything.',
             'And the rooms are booked, or they do not '
             'exist for you.'],
      scaffold=['The counted parts', 'Where the teams sit',
                'The shared things, placed', 'The way '
                'through', 'The rule at the end'],
      checklist=['there is and there are matched their '
                 'numbers',
                 'every part had a preposition',
                 'one line used leads to',
                 'the last line was the rule']),
 dict(title='The welcome card', genre='note',
      rubric='Write the card that waits on a new starter’s '
             'desk: where everything is.',
      how='Five short lines: the desk, the printer, the '
          'rooms and their rule, the kitchen, and one warm '
          'line to end.',
      fig=F.contrast('TWO WELCOME CARDS',
            'THE BARE CARD', ['Welcome.',
                              'Ask if you need '
                              'anything.'],
            'THE WORKING CARD', ['Welcome — this desk is '
                                 'yours.',
                                 'The printer is behind '
                                 'you, next to '
                                 'accounts.',
                                 'Meeting rooms are '
                                 'behind reception — '
                                 'book first.',
                                 'The kitchen is at the '
                                 'end; your cup, your '
                                 'wash.',
                                 'Coffee at ten. Come '
                                 'and find us.'],
            'kind, and useless by lunchtime', 'kind, and '
            'used all week'),
      fig_cap='Both cards are kind. Only one of them still '
              'helps at four o’clock.',
      model=['Welcome — this desk is yours.',
             'The printer is behind you, next to '
             'accounts.',
             'The meeting rooms are behind reception — '
             'book first, always.',
             'The kitchen is at the end of the corridor; '
             'your cup, your wash.',
             'Coffee at ten, by the kettle. Come and find '
             'us.'],
      scaffold=['The desk', 'The nearest shared thing',
                'The rooms and their rule', 'The kitchen '
                'and its rule', 'The warm line'],
      checklist=['every line placed something real',
                 'both rules travelled on the card',
                 'the warm line invited, not ordered',
                 'a stranger could survive a day on this '
                 'card']),
 dict(title='The booking line', genre='pocket lines',
      rubric='Write the three sentences of a clean room '
             'booking, and the one that mends a clash.',
      how='Your own words: the booking, the confirmation to '
          'the team, and the kind line for the day two '
          'meetings meet at one door.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['the booking', 'room two is booked for us, '
              'nine to ten, under my name'],
             ['the confirmation', 'we are in room two at '
              'nine — it is in the calendar'],
             ['the clash', 'let us check the calendar — '
              'whoever is written there has it'],
             ['the rule under them', 'the calendar '
              'decides, so people do not have to']],
            highlight=[3]),
      fig_cap='Three spoken lines and one rule. The clash '
              'line reaches for the calendar, never for '
              'the voice.',
      model=['Room two is booked for us, nine to ten, '
             'under my name.',
             'We are in room two at nine — it is in the '
             'calendar.',
             'Let us check the calendar — whoever is '
             'written there has it, and the big room is '
             'free.'],
      scaffold=['The booking, with name and time', 'The '
                'confirmation to your team', 'The clash '
                'line, calendar first'],
      checklist=['the booking carried a name and a time',
                 'the confirmation pointed at the '
                 'calendar',
                 'the clash line offered the loser a '
                 'room',
                 'nobody’s voice got louder in any '
                 'line']),
],

review_intro='Five activities, one for each skill. None of '
             'them repeats a task you have already done: the '
             'terms are the same, the sentences are new. Do '
             'them in order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The walk, rebuilt',
   kind='order', rubric='Put the five stops of the first '
                        'walk in order.',
   how='Then say why reception must come first.',
   example='The reception, where every visit starts.  —  1',
   bank=['the front', 'behind the wall', 'the open floor',
         'the far end'],
   bank_head='Where each stop sits',
   pics=['door', 'speech', 'desk', 'cup'],
   pairs=[('The reception, where every visit starts.', '1'),
          ('The meeting rooms, booked or nothing.', '2'),
          ('The open floor: sales, accounts, the '
           'printer.', '3'),
          ('The quiet corner, with the closed door.', '4'),
          ('The kitchen, past everything, on '
           'purpose.', '5')],
   fig=F.step_sequence('THE WALK, IN ORDER',
     ['Reception.', 'The rooms.', 'The open floor.',
      'The quiet corner.', 'The kitchen.'],
     stop_points=[0],
     note='The marked stop is the front door’s desk — the '
          'part that owns every first minute.'),
   fig_cap='Five stops, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle '
                         'a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The story happens at   a) eight   b) nine   c) '
           'ten.   Answer: b',
   bank=['the two bookings', 'the doorway', 'the one line',
         'the day after'],
   bank_head='The four small things to listen for this '
             'time',
   pics=['calendar', 'door', 'book', 'person'],
   pairs=[('The written booking was made   a) that morning   '
           'b) the week before   c) at the kettle', 'b'),
          ('Who opened the calendar?   a) Carlos   b) Priya  '
           ' c) Ingrid', 'c'),
          ('The kitchen team went to   a) the big room   b) '
           'the kitchen   c) home', 'a'),
          ('Book the room even when the floor is   a) full   '
           'b) empty   c) loud', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the moral', 'when each booking was made'],
      ['the rule', 'who opened the calendar'],
      ['the lesson', 'where the losers went']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The floor of your own place',
   rubric='Describe a floor you know well — workplace, '
          'school or home — in six map lines.',
   how='Two minutes to prepare, then ninety seconds to '
       'speak. Your partner draws it from your words alone, '
       'then shows you the drawing.',
   model=[('You', 'There is one front desk, by the door.'),
          ('You', 'There are three classrooms along the '
           'corridor.'),
          ('You', 'The office sits between the first two.'),
          ('Partner', '(drawing) And the stairs?'),
          ('You', 'The stairs are opposite the office, and '
           'they lead to the library.'),
          ('Partner', 'Done. Check my map against your '
           'floor.')],
   checklist=['every line counted or placed something',
              'the partner’s drawing matched the words',
              'at least four prepositions appeared',
              'no line said “somewhere” or “stuff”'],
   fig=F.conversation('THE DRAWN FLOOR',
     dict(name='You', role='describing from memory', skin='4',
          hair='black', style='tied', tunic='teal'),
     dict(name='Your partner', role='drawing what they '
          'hear', skin='3', hair='dark', style='short',
          tunic='sand'),
     [('L', 'There is one front desk, by the door.'),
      ('R', 'Drawn. What is behind it?'),
      ('L', 'The stairs are opposite the office.'),
      ('R', 'If my map is wrong, your words were '
            'fog.')],
     note='The drawing is the test: a map that cannot be '
          'drawn was fog all along.'),
   fig_cap='The hardest check of map language: somebody else '
           'draws what you said.'),
 dict(skill='writing', title='The one-line floor plan',
   rubric='Write the one line that gets a visitor from '
          'reception to any room you choose.',
   how='One sentence a stranger could follow alone: the '
       'corridor, the turn, the door.',
   model=['The corridor behind reception leads to the '
          'meeting rooms — yours is the second door on '
          'the left.'],
   scaffold=['The way: the corridor, behind or past what',
             'The turn or the count', 'The door, named'],
   checklist=['a stranger could walk it without asking',
              'it used leads to',
              'it counted the door, not pointed at it',
              'it fitted in one breath'],
   fig=F.mini_table('THE ONE-LINE PLAN',
     ['Part', 'Why it is there'],
     [['the corridor', 'the way, named'],
      ['behind reception', 'the anchor everyone can '
       'find'],
      ['second on the left', 'the count that replaces '
       'pointing']],
     highlight=[2]),
   fig_cap='One sentence, three jobs. The count is what '
           'makes it walkable.'),
 dict(skill='reading', title='Map or fog?',
   kind='sort', rubric='Sort the sentences: write M for a '
                       'map line and F for fog.',
   columns=('M', 'F'),
   how='The test: could a stranger act on it alone? Then '
       'turn two F lines into M ones.',
   example='The printer is between accounts and the '
           'corner.  —  M',
   bank=['counted and placed', 'no number, no place', 'has '
         'a preposition', 'has only a feeling'],
   bank_head='What makes each line map or fog',
   pics=['book', 'cross', 'tick', 'speech'],
   pairs=[('The printer is between accounts and the '
           'corner.', 'M'),
          ('It is big in here.', 'F'),
          ('There are two meeting rooms behind '
           'reception.', 'M'),
          ('The rooms are somewhere around.', 'F'),
          ('The corridor leads to the kitchen.', 'M'),
          ('You will find it, probably.', 'F')],
   fig=F.contrast('MAP AND FOG',
     'MAP', ['there are two rooms behind reception',
             'the printer is between accounts and the '
             'corner',
             'second door on the left'],
     'FOG', ['it is big',
             'stuff is everywhere',
             'you will find it'],
     'a stranger could act on it', 'nobody could act on '
     'it'),
   fig_cap='Map lines can be walked by a stranger. Fog '
           'cannot. Sort them fast, every time.'),
],

fluency=dict(
  title='The floor, three times',
  rubric='Describe the whole floor out loud, with three '
         'different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same floor every '
      'time. Nothing new goes in.',
  content=['There is one reception, by the front door.',
           'Behind it there are two meeting rooms — booked, '
           'or they do not exist.',
           'Sales sits by the windows; accounts sits next '
           'to the printer.',
           'The printer is shared, and the one who empties '
           'it fills it.',
           'The quiet corner is far from the door, for the '
           'contracts.',
           'The corridor leads to the kitchen, past '
           'everything, on purpose.'],
  words=['the reception', 'the department', 'the meeting '
         'room', 'the layout', 'to share', 'to book',
         'to lead to', 'to sit'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can describe a whole floor so that a stranger '
        'could walk it: counted with there is and there '
        'are, placed with prepositions, and ruled by the '
        'calendar.',
  ask='Which line fell out first when you spoke faster — '
      'and what does a visitor lose when that line goes?',
  icons=['door', 'desk', 'calendar', 'cup']),

cases_intro='Three short cases from real floors. Each one can '
            'be answered in more than one way. Work in '
            'threes. Say what you would do, and give a '
            'reason every time. The words you need are under '
            'each case.',
cases=[
 dict(tier='B', title='The empty room you did not book',
  situation=['Your team needs ten minutes, right now, to '
             'fix a small problem before a client calls. '
             'The small meeting room is empty — and booked '
             'to another team, whose meeting has clearly '
             'not started.',
             'The calendar says theirs. The clock says '
             'hurry. The room says nothing.'],
  who=['Priya Nair'],
  facts=['The booking rule: an unbooked room does not '
         'exist for you — and this room is booked.',
         'The other team may arrive at any minute, '
         'mid-sentence.',
         'The big room is free, thirty seconds further '
         'away.',
         'Rules bend easiest when you are in a hurry — '
         'which is exactly when they matter.'],
  question='Do you take the empty room?',
  questions=['What happens if the owners arrive at minute '
             'seven?',
             'What does taking it teach the floor about '
             'the calendar?',
             'When would it be right to take it — and who '
             'could say so?'],
  words=['the meeting room', 'to book', 'to share', 'the '
         'layout'],
  language=[('Keeping the rule', ['The big room is free — '
                                  'thirty seconds, and it '
                                  'is ours.',
                                  'Book it as we walk; '
                                  'then it exists for '
                                  'us.']),
            ('The honest exception', ['If we must have '
                                      'this one, we ask '
                                      'the owners first — '
                                      'one message, one '
                                      'yes.'])],
  how='In threes. Five minutes. One person is the clock: '
      'the client calls in ten minutes.',
  point='You can stay quick without breaking the '
        'calendar: take the free room and book it as you '
        'walk — and if only the booked room will do, turn '
        'the taking into an asking, one message first.',
  ask='Say what you do in the first thirty seconds, and '
      'the one message you would send.',
  note='Nothing has gone wrong yet. The case is about the '
       'minute before — where rules are really kept or '
       'really lost.',
  icons=['calendar', 'clock', 'door', 'tick']),
 dict(tier='C', title='The printer that moved sideways',
  situation=['The shared printer sits next to accounts. '
             'Over the months, it has quietly become '
             'theirs: their paper in the tray, their jobs first, a long look when another department walks over mid-print.',
             'Nobody decided this, and nobody noticed it happening. It happened slowly, the way dust happens on a shelf.'],
  who=['Priya Nair', 'Omar Haddad'],
  facts=['The printer is shared by two departments, by '
         'design.',
         'Nearness feels like ownership, given time and '
         'no rule.',
         'Nobody has done anything wrong enough to name.',
         'A shared thing with no spoken rule becomes '
         'somebody’s thing.'],
  question='How does a shared thing get shared again, '
           'without a war?',
  questions=['Why does nearness turn into ownership?',
             'What one-sentence rule would reset this?',
             'Who should say it, and where should it be '
             'written?'],
  words=['to share', 'the department', 'the layout', 'to '
         'sit'],
  language=[('Naming it kindly', ['The printer seems to '
                                  'have joined accounts — '
                                  'shall we share it out '
                                  'again?',
                                  'No one did anything; '
                                  'it just drifted.']),
            ('The reset rule', ['One tray, everyone’s '
                                'paper; the one who '
                                'empties it fills it.',
                                'Written on the wall '
                                'above it, with a '
                                'smile.'])],
  how='In threes. Five minutes. Nobody may blame anybody: '
      'the drift gives you nobody to blame, and the fix must not invent somebody.',
  point='You can reshare a drifted thing by naming the drift without naming anybody, and giving the '
        'thing one written rule that lives where it '
        'lives.',
  ask='Say the kind naming sentence, and the one-line '
      'rule you would write above the tray.',
  note='The case gives you nobody to blame, on purpose. Drift is what happens when nobody is wrong and nothing is written.',
  icons=['form', 'person', 'pen', 'tick']),
 dict(tier='C', title='The visitor who is a friend',
  situation=['A visitor arrives that everyone knows — a '
             'former colleague, warm, loud, loved. He '
             'waves at reception and walks straight past '
             'the book, onto the open floor, as he always '
             'does.',
             'The sign-in rule says: everybody, no '
             'exceptions. The floor says: but it is '
             'him.'],
  who=['Priya Nair', 'Ingrid Olsen'],
  facts=['The rule exists for fire, for safety and for the front desk’s authority — not against friends.',
         'Every exception teaches the floor who the rule '
         'does not apply to.',
         'He means no harm, and stopping him feels '
         'unkind.',
         'A rule kept warmly is still kept.'],
  question='Do you call him back to the book?',
  questions=['What is the sign-in actually for, on a bad '
             'day?',
             'What does one warm exception cost the next person at the desk?',
             'How do you call a friend back without '
             'making it cold?'],
  words=['the reception', 'to sign in', 'the layout', 'to '
         'lead to'],
  language=[('The warm call-back', ['Mr Alvarez! Come '
                                    'back and sign for '
                                    'us — the book '
                                    'misses you.',
                                    'Thirty seconds, and '
                                    'the rule stays '
                                    'whole.']),
            ('The reason, if asked', ['If the alarm goes, '
                                      'this book is the '
                                      'list of who is '
                                      'inside.',
                                      'Friends most of '
                                      'all — we want you '
                                      'on it.'])],
  how='In threes. Five minutes. The friend is genuinely '
      'warm; the call-back must be warmer than the '
      'wave.',
  point='You can keep the no-exceptions rule and the '
        'friendship in the same breath: call him back '
        'warmly, give the real reason — the book is who '
        'is inside when the alarm goes — and make '
        'signing feel like belonging.',
  ask='Say the warm call-back out loud, and the one '
      'sentence of the real reason.',
  note='The rule is not against him; it is for him. The '
       'case turns on saying that so it can be heard.',
  icons=['door', 'pen', 'person', 'star']),
],

end_fig_title='THE FLOOR, IN ONE PICTURE',
end_fig_steps=['The reception first: every visit starts '
               'there, and everybody signs in.',
               'The parts, counted: there is one reception; '
               'there are two meeting rooms.',
               'The parts, placed: next to, opposite, '
               'between, behind.',
               'The shared things, ruled: booked, refilled, '
               'washed — one sentence each.',
               'The ways through: the corridor leads to the '
               'rooms, and to the kitchen, on purpose.',
               'The rule under it all: the floor is a map of '
               'the work — read it, and you can walk it.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'count with there is and there are, and place '
             'with the prepositions.',
end_fig_cap='The whole of Unit 1 on one page.',

p1_recap=['You have met the five parts of the floor, and the '
          'job each one is there to do.',
          'You have met the idea under it all: the floor is '
          'a map of the work.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['door', 'desk', 'speech', 'cup'],
p2_recap=['Eight terms you can now use: the reception, the '
          'department, the meeting room, the layout, to '
          'share, to book, to lead to, to sit.',
          'Ten sentences that describe a whole floor and '
          'walk a visitor across it.'],
p2_ask='Which three of the eight terms would you need to '
       'describe the building you are in right now?',
p3_recap=['You have gone from knowing a term when you see it '
          'to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['There is counts one; there are counts more; the '
          'prepositions place everything.',
          'The question turns it round: is there a kitchen? '
          'are there two rooms?'],
p4_ask='Describe the room you are in now, in three '
       'sentences: one there is, one there are, one '
       'preposition.',
p10_recap=['You can describe the floor whole: counted, '
           'placed, ruled, and walkable by a stranger.',
           'You can write the floor description, the '
           'welcome card, and the booking lines.',
           'Unit 2 adds the people: the jobs, the teams, '
           'and what everyone is called.'],
p10_ask='Describe your own floor to the person next to you, '
        'ending with the one rule a newcomer must know.',
)

for _i, _pt in enumerate([
    'You now know the whole floor, part by part — and the '
    'rule that comes with the rooms.',
    'You now know why the layout is the way it is: the '
    'reason is always the work.',
    'You now know what a written booking does in the hot '
    'moment: it loses, so people do not have to.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What are the five stops of the '\
                           'walk, and which one has the law?'
U['listening'][1]['ask'] = 'What is the grammar of the floor, '\
                           'in one sentence?'
U['listening'][2]['ask'] = 'What ended the doorway argument, '\
                           'and in how many seconds?'

for _i, _pt in enumerate([
    'You can describe a floor in five lines a stranger '
    'could walk.',
    'You can turn fog into map: numbers and prepositions, '
    'every time.',
    'You can walk a visitor well — signed in, placed, and '
    'handed over by name.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The floor is a map of the work: every position has a '
    'reason within one question.',
    'A good layout is a welcome decided in advance.',
    'A shared thing stays shared by one written rule — and '
    'thanks, said out loud sometimes.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The six-line description replaces a floor plan.',
    'The welcome card is kind at nine and still useful at '
    'four.',
    'The booking lines reach for the calendar, never for '
    'the voice.']):
    U['writing'][_i]['point'] = _pt
