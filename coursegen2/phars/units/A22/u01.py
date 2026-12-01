# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=1,
level='A2.2',
allow=['layout', 'stockroom', 'walkway'],
title='The Pharmacy, Part by Part',
strap='CEFR A2.2  ·  Grammar: there is, there are, and the prepositions '
      'of place  ·  Learning the room before you learn the work, because '
      'the room is a map of the work',
threads={'domain': ['the dispensary', 'the bench', 'the shelf'],
         'function': ['saying what is there', 'saying where it is',
                      'saying what each place is for']},
can_do=['name the parts of a pharmacy and say what each part is for',
        'say what is in a room with there is and there are',
        'say where things are with behind, next to, under and above',
        'describe the dispensary so that a stranger could find things '
        'in it',
        'see the layout of the room as part of the safety of the work'],
recycles='the first words of the course: the places and things you will '
         'point at in every later unit begin here.',
prepares='Unit 2, where the things on these shelves get their proper '
         'names: the dose forms, and how we name them.',

warm=['Before your first day in a pharmacy, you will learn the room '
      'itself. Why might the room come before the work?',
      'Think of a kitchen you know well. You can find things in it with '
      'your eyes closed. What does that change about the cooking?',
      'In a pharmacy, some things sit in reach and some things sit '
      'behind a locked door. What decides which is which?'],
warm_fig=F.mini_table('ONE PHARMACY, SIX PARTS',
    ['Part', 'What it is for'],
    [['the shop', 'where people wait and small things are sold'],
     ['the counter', 'where prescriptions come in and medicines go '
      'out'],
     ['the dispensary', 'the room behind, where medicines are made '
      'ready'],
     ['the bench', 'the long table where the work is done'],
     ['the shelves', 'where the medicines wait, in a fixed order'],
     ['the stockroom', 'where the boxes from the wholesaler arrive']],
    highlight=[2]),
warm_fig_cap='Six parts, from the public shop to the private stockroom. '
             'The dispensary is the heart of all of them.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE ROOM',
    [('the dispensary','door'),('the bench','shelfunit'),
     ('the shelf','shelfunit'),('to hold','tick'),
     ('to face','person')], cols=5,
    note='Five words. You will walk a stranger through a whole pharmacy '
         'with them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the six parts of a pharmacy: the shop, the '
             'counter, the dispensary, the bench, the shelves, and the '
             'stockroom.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 1',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the dispensary', pos='noun', thread='domain',
      definition='the room behind the counter where medicines are made '
                 'ready',
      example='The dispensary is quiet on purpose, because careful work '
              'needs a calm room.',
      collocation='in the dispensary  ·  the dispensary door', recycle=[2, 5]),
 dict(term='the bench', pos='noun', thread='domain',
      definition='the long work table where medicines are prepared and '
                 'checked',
      example='The bench is kept clear, because a crowded bench hides '
              'mistakes.',
      collocation='on the bench  ·  a clear bench', recycle=[5, 8]),
 dict(term='the shelf', pos='noun', thread='domain',
      definition='one level of the storage where medicines wait in a '
                 'fixed order',
      example='Every medicine has one home on one shelf, and it always '
              'goes back there.',
      collocation='on the shelf  ·  back on the shelf', recycle=[2, 7]),
 dict(term='the layout', pos='noun', thread='domain',
      definition='the plan of the room: what is where, and why',
      example='The layout is not an accident; it follows the path of '
              'the work.',
      collocation='the layout of the room  ·  learn the layout', recycle=[5, 10]),
 dict(term='to hold', pos='verb', thread='function',
      definition='to have something on or in it',
      example='The top shelf holds the liquids, and the drawer below '
              'holds the boxes.',
      collocation='the shelf holds  ·  the drawer holds', recycle=[2, 7]),
 dict(term='to lead to', pos='verb', thread='function',
      definition='to take you from one place to the next',
      example='The corridor leads to the stockroom, and the stockroom '
              'leads to the back door.',
      collocation='leads to the stockroom  ·  the door leads to', recycle=[5, 10]),
 dict(term='to face', pos='verb', thread='function',
      definition='to look towards something',
      example='The counter faces the shop, so the team can see '
              'everyone who comes in.',
      collocation='faces the shop  ·  facing the door', recycle=[9, 10]),
 dict(term='to belong', pos='verb', thread='function',
      definition='to have one proper place',
      example='In a pharmacy everything belongs somewhere, and nothing '
              'floats.',
      collocation='belongs on the shelf  ·  belongs here', recycle=[7, 8]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the stockroom', definition='the back room where deliveries '
      'arrive and spare stock waits',
      example='The stockroom is the pharmacy’s cupboard: full, but in '
              'order.'),
 dict(term='the sink', definition='the place for water and washing in '
      'the dispensary',
      example='The sink has its own corner, away from the medicines.'),
 dict(term='the drawer', definition='a sliding box under the bench or '
      'the shelves',
      example='The drawers hold the small things: labels, caps, '
              'spoons.'),
 dict(term='the walkway', definition='the clear path through the room '
      'that nothing may block',
      example='A box on the walkway is a fall waiting for a busy '
              'day.'),
 dict(term='the hatch', definition='the small opening between the '
      'dispensary and the counter',
      example='Finished bags pass through the hatch to the counter.'),
 dict(term='in reach', definition='close enough to take without '
      'moving your feet',
      example='The everyday things live in reach; the rare things live '
              'higher.'),
 dict(term='locked', definition='closed with a key, for the medicines '
      'that the law watches',
      example='One cupboard is always locked, and one person holds the '
              'key.'),
 dict(term='tidy', definition='with everything in its place',
      example='A tidy bench is not about beauty; it is about seeing '
              'what is missing.'),
 dict(term='the corridor', definition='the narrow way between the '
      'rooms',
      example='The corridor is short, but everything travels along '
              'it.'),
 dict(term='the floor plan', definition='the drawing of the room seen '
      'from above',
      example='The floor plan on the wall shows a new starter where '
              'everything lives.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They describe a whole pharmacy, from the '
               'front door to the locked cupboard.',
phrases=[
 ('Saying what is there',
  ['There is one counter, and there are two benches behind it.',
   'There is a small room for private questions, next to the '
   'shelves.']),
 ('Saying where it is',
  ['The dispensary is behind the counter, through the hatch.',
   'The liquids are on the top shelf, above the boxes.']),
 ('Saying what it is for',
  ['The bench is for preparing; the counter is for people.',
   'The locked cupboard holds the medicines that the law watches.']),
 ('Walking someone through',
  ['The corridor leads to the stockroom, past the sink.',
   'Everything belongs somewhere, so look before you put a thing '
   'down.']),
],
phrase_note='There is for one thing, there are for more than one. The '
            'prepositions — behind, next to, under, above, through — '
            'hang the things on the map.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the six-parts table above. Do this before you read anything '
      'else in this unit.',
  pairs=[('the dispensary', 'the room behind the counter where '
          'medicines are made ready'),
         ('the bench', 'the long work table'),
         ('the shelf', 'one level of the storage, with a fixed '
          'order'),
         ('the layout', 'the plan of the room: what is where, and '
          'why'),
         ('to hold', 'to have something on or in it'),
         ('to belong', 'to have one proper place')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The dispensary is quiet on purpose.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ is quiet on purpose.', 'dispensary'),
             ('The ____________ is kept clear, because a crowded one '
              'hides mistakes.', 'bench'),
             ('Every medicine has one home on one ____________.', 'shelf'),
             ('The ____________ is not an accident; it follows the '
              'work.', 'layout'),
             ('The top shelf ____________s the liquids.', 'hold'),
             ('The corridor ____________s ____________ the '
              'stockroom.', 'lead … to'),
             ('The counter ____________s the shop.', 'face'),
             ('Everything ____________s somewhere, and nothing '
              'floats.', 'belong')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the bench / the shelf / the drawer / to face  —  to '
              'face is a verb, the others are furniture',
      bank=['a part of the room', 'a thing that stores', 'a verb of '
            'place', 'a person word'],
      bank_head='The four groups these words fall into',
      pics=['door', 'shelfunit', 'send', 'person'],
      pairs=[('the bench / the shelf / the drawer / to face', 'to face'),
             ('the dispensary / the stockroom / the corridor / the '
              'layout', 'the layout'),
             ('to hold / to lead to / to face / the hatch', 'the hatch'),
             ('in reach / locked / tidy / the sink', 'the sink'),
             ('the walkway / the corridor / the floor plan / the '
              'drawer', 'the drawer')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='in the dispensary',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('in the ____________', 'dispensary'),
             ('a clear ____________', 'bench'),
             ('back on the ____________', 'shelf'),
             ('learn the ____________', 'layout'),
             ('____________ to the stockroom', 'leads'),
             ('____________ the shop', 'faces')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Say what is there.  (There is one counter, and there '
              'are two benches behind it.)',
      how='Use the sentences from the preview page. Then, in your own '
          'words, describe the room you are sitting in now.',
      pairs=[('Say what is there.',
              'There is one counter, and there are two benches '
              'behind it.'),
             ('Say where the dispensary is.',
              'The dispensary is behind the counter, through the '
              'hatch.'),
             ('Say where the liquids are.',
              'The liquids are on the top shelf, above the boxes.'),
             ('Say what the bench is for.',
              'The bench is for preparing; the counter is for '
              'people.'),
             ('Walk someone to the stockroom.',
              'The corridor leads to the stockroom, past the sink.'),
             ('Say the rule of places.',
              'Everything belongs somewhere, so look before you put '
              'a thing down.')]),
],

g_point='there is and there are, with the prepositions of place',
g_source='the describing sentences on the preview page',
g_rule=['There is says that one thing exists: there is one counter.',
        'There are says that more than one exists: there are two '
        'benches.',
        'The prepositions hang each thing on the map: behind, next to, '
        'under, above, between, through.',
        'Behind the counter, the dispensary; on the bench, the work; '
        'above the boxes, the liquids.',
        'Questions turn it around: is there a sink? are there two '
        'doors? — and the short answers are there is, there are.'],
g_mnemonic_title='FOUR TOOLS FOR A ROOM',
g_mnemonic=[('there is', 'one thing exists',
             'There is one counter.', 'tick'),
            ('there are', 'more than one exists',
             'There are two benches.', 'counttriangle'),
            ('behind / next to / above', 'where it sits',
             'The dispensary is behind the counter.', 'shelfunit'),
            ('through / past / to', 'how you move',
             'The corridor leads to the stockroom.', 'door')],
g_mnemonic_cap='What exists, how many, where it sits, and how you move: '
               'four tools draw any room in words.',
g_mnemonic_note='If you only learn one thing, learn the pair: there is '
                'one, there are two — the verb changes with the '
                'number.',
g_fig=('TWO WAYS TO DESCRIBE A ROOM', 'A HEAP OF NAMES',
       ['A counter. Shelves. A bench.',
        'Some drawers somewhere.',
        'A locked thing, I think.',
        'And a back room.'],
       'A ROOM ON A MAP',
       ['There is one counter, facing the shop.',
        'Behind it, through the hatch, is the dispensary.',
        'There are two benches, kept clear.',
        'The corridor leads past the sink to the stockroom.'],
       'names with no places',
       'a room a stranger could walk through'),
g_fig_cap='The left column knows the words. The right column hangs them '
          'on a map, and a stranger could find the stockroom with it.',
g_tasks=[
 dict(kind='gap', rubric='Write there is or there are.',
      example='____________ one counter.  →  There is',
      pairs=[('____________ one counter, facing the shop.', 'There is'),
             ('____________ two benches behind it.', 'There are'),
             ('____________ a small room for private questions.', 'There is'),
             ('____________ three shelves of liquids.', 'There are'),
             ('____________ a locked cupboard in the corner.', 'There is'),
             ('____________ drawers under every bench.', 'There are')]),
 dict(kind='short', rubric='Join the thing to its place with the '
                           'preposition given.',
      example='the dispensary / the counter (behind)  →  The '
              'dispensary is behind the counter.',
      pairs=[('the dispensary / the counter (behind)',
              'The dispensary is behind the counter.'),
             ('the liquids / the boxes (above)',
              'The liquids are above the boxes.'),
             ('the drawers / the bench (under)',
              'The drawers are under the bench.'),
             ('the sink / the back door (next to)',
              'The sink is next to the back door.'),
             ('the consultation room / the shelves (between the '
              'counter and)',
              'The consultation room is between the counter and the '
              'shelves.'),
             ('the stockroom / the corridor (at the end of)',
              'The stockroom is at the end of the corridor.')]),
 dict(kind='short', rubric='Answer from the six-parts table at the '
                           'start of this unit.',
      example='What is the shop for?  (where people wait and small '
              'things are sold)',
      pairs=[('What is the shop for?', 'where people wait and small '
              'things are sold'),
             ('What is the counter for?', 'prescriptions in, '
              'medicines out'),
             ('What is the dispensary?', 'the room behind, where '
              'medicines are made ready'),
             ('What is the bench for?', 'the work: preparing and '
              'checking'),
             ('What do the shelves do?', 'hold the medicines, in a '
              'fixed order'),
             ('What arrives in the stockroom?', 'the boxes from the '
              'wholesaler')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='There are one counter.  →  is',
      pairs=[('There are one counter.', 'is'),
             ('There is two benches behind it.', 'are'),
             ('The liquids are in the top shelf.', 'on'),
             ('The dispensary is anterior the counter.', 'behind'),
             ('The corridor leads at the stockroom.', 'to'),
             ('Is there drawers under the bench?', 'Are')]),
],

listen_intro='Three recordings. The first is a short lecture; the other '
             'two are the dispensary itself. Do the task before you '
             'listen, then the task while you listen, then the task '
             'after. The transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='The room is a map of the work', genre='lecture extract',
      what='Dr Ricci explaining why a dispensary is laid out the way '
           'it is',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'A dispensary is not furniture in a room. '
                        'It is the work, drawn as a room.'),
                  ('R', 'So the layout means something.'),
                  ('L', 'Every place means something. The bench is '
                        'clear so mistakes have nowhere to hide.'),
                  ('R', 'And the locked cupboard?'),
                  ('L', 'Is locked because the law watches what is '
                        'inside it.'),
                  ('R', 'The room is a set of decisions, then.')],
      conv_note='Six turns: the room read as a map of decisions, not '
                'a set of furniture.',
      conv_cap='Why the dispensary looks the way it looks, in one '
               'exchange.',
      fig=F.step_sequence('READING A DISPENSARY',
            ['The path: the work flows from the hatch to the bench '
             'and back.',
             'The reach: everyday things sit close; rare things sit '
             'high.',
             'The order: every medicine has one home, always the '
             'same.',
             'The lock: what the law watches sits behind a key.'],
            note='Four readings of one room. Listen for the reason '
                 'behind each.'),
      fig_cap='A dispensary, read as decisions rather than '
              'furniture.',
      script=[('Lina', 'Dr Ricci, my placement starts with a week of learning the room. It sounded like a wasted week.'),
              ('Dr Ricci', 'It is the most useful week of the term. A dispensary is not furniture in a room. It is the work itself, drawn as a room.'),
              ('Lina', 'What does that mean, exactly?'),
              ('Dr Ricci', 'Take the bench. It is long, clear, and it faces the shelves. Long, so two people can work without touching. Clear, so a wrong box has nowhere to hide.'),
              ('Lina', 'And facing the shelves saves steps.'),
              ('Dr Ricci', 'Thousands of steps a week. Now the '
               'shelves. Every medicine has one home, and it is '
               'always the same home. Why?'),
              ('Lina', 'So you can find it quickly?'),
              ('Dr Ricci', 'So you notice when something is wrong. A tidy shelf shows a gap at once. An untidy shelf hides it for a week.'),
              ('Lina', 'I never thought of tidy as information.'),
              ('Dr Ricci', 'Then there is reach. The things you use every hour sit by the bench. The things you use once a month sit high.'),
              ('Lina', 'And the locked cupboard?'),
              ('Dr Ricci', 'Holds the medicines the law watches most closely. One cupboard, one lock, one key-holder at a time. The room enforces the rule for us.'),
              ('Lina', 'The room enforces the rule. That is the '
               'idea, is it not? The layout is a set of decisions.'),
              ('Dr Ricci', 'Every wall and shelf is a decision made for safety. Learn the room, and you have learned half the rules — without opening a book.'),
              ('Lina', 'So the wasted week is really the rule '
               'book.'),
              ('Dr Ricci', 'The rule book you can walk through. '
               'That is why the room comes first.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a dispensary '
                 'really is.',
          how='Use the reading-a-dispensary figure. Decide, then '
              'listen.',
          example='A dispensary is   a) furniture   b) the work '
                  'drawn as a room   c) a shop.   Answer: b',
          bank=['the path', 'the reach', 'the order', 'the lock'],
          bank_head='The four readings of the room',
          pics=['send', 'tick', 'shelfunit', 'door'],
          pairs=[('The bench is kept clear so that   a) it looks '
                  'nice   b) a wrong box has nowhere to hide   c) '
                  'it is easy to clean', 'b'),
                 ('A tidy shelf shows   a) good manners   b) a gap '
                  'the moment a box is missing   c) the brand '
                  'names', 'b'),
                 ('The everyday things sit   a) high up   b) in '
                  'reach of the bench   c) in the stockroom', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='It is the work itself, drawn as a room.',
               pairs=[('Long, so that two people can work without '
                       '____________.', 'touching'),
                      ('A wrong box has nowhere to '
                       '____________.', 'hide'),
                      ('Every medicine has one ____________.', 'home'),
                      ('An untidy shelf hides it for a '
                       '____________.', 'week'),
                      ('The room ____________ the rule.', 'enforces'),
                      ('The rule book you can walk '
                       '____________.', 'through')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='Why is the bench long and clear?  (two can '
                       'work apart, and nothing can hide)',
               pairs=[('Why is the bench long and clear?',
                       'two people can work apart, and a wrong box '
                       'has nowhere to hide'),
                      ('Why does every medicine have one home?',
                       'a tidy shelf shows a gap at once'),
                      ('What decides what sits in reach?',
                       'how often it is used'),
                      ('Why is one cupboard locked?',
                       'the law watches what is inside it'),
                      ('What is the layout, in the end?',
                       'a set of decisions that make the work '
                       'safe')])),
 dict(title='The bench, walked end to end', genre='tutorial '
            'dialogue',
      what='Petra walking the first-year students along the '
           'teaching bench, place by place',
      speakers=['Petra Horakova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Stand here. This is the receiving end of '
                        'the bench.'),
                  ('R', 'So the work moves along the bench?'),
                  ('L', 'Left to right, always. Baskets in on the '
                        'left, bags out on the right.'),
                  ('R', 'And in the middle?'),
                  ('L', 'The middle is for one job at a time.'),
                  ('R', 'One basket, one space, one job.')],
      conv_cap='The bench as a one-way street: in on the left, out '
               'on the right.',
      fig=F.mini_table('THE BENCH, END TO END',
            ['Place', 'What happens there'],
            [['the left end', 'baskets arrive and wait their turn'],
             ['the middle', 'one job at a time, with space around '
              'it'],
             ['the right end', 'finished bags wait for the check'],
             ['under the bench', 'drawers: labels, caps, spoons'],
             ['above the bench', 'the everyday shelf, in reach']],
            highlight=[1]),
      fig_cap='Five places on one bench. The middle belongs to one '
              'job at a time.',
      script=[('Petra', 'Gather round. Today you learn the bench, '
               'end to end. Stand here, at the left.'),
              ('Marcus', 'Why the left?'),
              ('Petra', 'Because the bench is a one-way street. '
               'Baskets come in on the left, finished bags go out '
               'on the right, and the work flows one way between '
               'them.'),
              ('Marcus', 'What goes in the middle?'),
              ('Petra', 'One job. Only ever one. There is space '
               'around the middle on purpose, so that nothing from '
               'one basket can slip into another.'),
              ('Marcus', 'And if two jobs are urgent?'),
              ('Petra', 'Then they take turns, quickly. Two jobs '
               'in one space is how the wrong tablet ends up in '
               'the right bag. The space is the safety.'),
              ('Marcus', 'What is under the bench?'),
              ('Petra', 'Drawers. Labels in the first, caps and '
               'spoons in the second, bags in the third. The same '
               'order in every drawer unit, so your hands learn '
               'it.'),
              ('Marcus', 'And above?'),
              ('Petra', 'The everyday shelf. The things you touch '
               'every hour sit there, in reach. You should be able '
               'to work a whole morning without walking.'),
              ('Marcus', 'Where do the finished bags go?'),
              ('Petra', 'To the right end, behind the little little gate. '
               'That little gate matters: a bag behind the little gate is '
               'waiting for its final check. Nothing leaves the '
               'bench except past that little gate.'),
              ('Marcus', 'So the bench has a grammar. In on the '
               'left, one job in the middle, out past the little gate.'),
              ('Petra', 'Exactly. Learn it with your feet this '
               'week, and by next week your feet will do it while '
               'your head thinks about the medicine.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose how the bench works.',
          how='Use the end-to-end table. Decide, then listen.',
          example='The bench is   a) a one-way street   b) a '
                  'storage place   c) a desk.   Answer: a',
          bank=['the left end', 'the middle', 'the right end',
                'the drawers'],
          bank_head='The places of the bench',
          pics=['send', 'tick', 'door', 'shelfunit'],
          pairs=[('Baskets come in on the   a) right   b) left   c) '
                  'middle', 'b'),
                 ('The middle holds   a) one job at a time   b) all '
                  'the urgent jobs   c) the labels', 'a'),
                 ('A bag behind the little gate is   a) finished for good   '
                  'b) waiting for its final check   c) lost', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='The bench is a one-way street.',
               pairs=[('Baskets come in on the ____________.', 'left'),
                      ('There is ____________ around the middle on '
                       'purpose.', 'space'),
                      ('Two jobs in one space is how the wrong '
                       'tablet ends up in the right '
                       '____________.', 'bag'),
                      ('The same order in every drawer unit, so '
                       'your ____________ learn it.', 'hands'),
                      ('You should work a whole morning without '
                       '____________.', 'walking'),
                      ('Nothing leaves the bench except past that '
                       '____________.', 'little gate')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='Why is the bench one-way?  (the work flows '
                       'left to right, in to out)',
               pairs=[('Why is the bench one-way?',
                       'baskets in on the left, bags out on the '
                       'right — the work flows one way'),
                      ('Why does the middle hold one job only?',
                       'so nothing from one basket wanders into '
                       'another'),
                      ('Why is every drawer unit in the same '
                       'order?', 'so your hands learn it without '
                       'looking'),
                      ('What does the little gate at the right end mean?',
                       'a bag behind it is waiting for its final '
                       'check'),
                      ('What should your feet learn this week?',
                       'the grammar of the bench, so your head is '
                       'free for the medicine')])),
 dict(title='The box on the walkway', genre='study discussion',
      what='Lina and Marcus arguing about whether a box left on the '
           'floor for ten minutes really matters',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'It is one box, for ten minutes. Does it '
                        'really matter?'),
                  ('R', 'On the walkway? It matters.'),
                  ('L', 'Nobody is going to fall over a box they '
                        'can see.'),
                  ('R', 'On a quiet morning, no. The walkway is '
                        'not for quiet mornings.'),
                  ('L', 'Go on.'),
                  ('R', 'The room is built for the worst hour, '
                        'not the easiest.')],
      conv_cap='One box, ten minutes, and the rule it quietly '
               'breaks.',
      fig=F.contrast('THE ROOM ON TWO MORNINGS',
            'THE QUIET MORNING', ['The box is easy to see.',
                                  'Everyone steps around it.',
                                  'Nothing happens.',
                                  'The rule looks silly.'],
            'THE WORST HOUR', ['The phone rings, the queue '
                               'grows.',
                               'Eyes are on baskets, not '
                               'floors.',
                               'Someone carries liquids through.',
                               'The box is exactly where feet '
                               'go.'],
            'rules look silly when it is calm', 'rules earn their '
            'keep when it is not'),
      fig_cap='The same box on two mornings. The rule is written '
              'for the second one.',
      script=[('Lina', 'Be honest, Marcus. One box, on the floor, '
               'for ten minutes, in full view. Does it really '
               'matter?'),
              ('Marcus', 'Where is it standing?'),
              ('Lina', 'On the walkway, by the bench. Tomas just '
               'delivered it.'),
              ('Marcus', 'Then it matters, and I will try to earn '
               'the answer rather than just say the rule.'),
              ('Lina', 'Please. Because the rule sounds too careful '
               'today.'),
              ('Marcus', 'Today, yes. It is quiet, the box is '
               'bright, everyone can see it. On a morning like '
               'this, nothing will happen, and the rule looks '
               'silly.'),
              ('Lina', 'That is my point.'),
              ('Marcus', 'But the walkway is not built for '
               'mornings like this. It is built for the worst '
               'hour: the phone ringing, the queue growing, three '
               'baskets open, everyone’s eyes on their work.'),
              ('Lina', 'And nobody’s eyes on the floor.'),
              ('Marcus', 'Nobody’s. Now send someone through that '
               'hour carrying a tray of liquids, and put your '
               'bright, visible box exactly where their feet '
               'go.'),
              ('Lina', 'All right. In that hour, the box cannot be seen.'),
              ('Marcus', 'Nothing on the floor can be seen in that hour. That is why the rule has no exceptions: nothing on the walkway, not for ten minutes, not '
               'in full view. The rule does not trust our eyes, '
               'because in the worst hour our eyes are busy.'),
              ('Lina', 'So the room is kept safe for the hour '
               'when nobody can keep it safe.'),
              ('Marcus', 'That is the whole idea of the layout. '
               'Tidy is not for the easy mornings. Tidy is the '
               'worst hour, paid for early.'),
              ('Lina', 'Paid for early. Fine. I will move '
               'the box.'),
              ('Marcus', 'And I will stop sounding like a '
               'poster.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose when the walkway rule '
                 'earns its keep.',
          how='Use the two-mornings figure. Decide, then listen.',
          example='The rule is written for   a) quiet mornings   b) '
                  'the worst hour   c) inspections.   Answer: b',
          bank=['the quiet morning', 'the worst hour', 'the eyes',
                'the rule'],
          bank_head='The four ideas of the argument',
          pics=['calendar', 'flash', 'person', 'tick'],
          pairs=[('On a quiet morning the rule looks   a) wise   b) '
                  'silly   c) new', 'b'),
                 ('In the worst hour, eyes are on   a) the floor   '
                  'b) the work   c) the door', 'b'),
                 ('The rule is absolute because it does not trust   '
                  'a) the boxes   b) our eyes   c) the drivers', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='One box, on the floor, for ten minutes.',
               pairs=[('On a morning like this, the rule looks '
                       '____________.', 'silly'),
                      ('It is built for the worst '
                       '____________.', 'hour'),
                      ('Nothing on the floor can be ____________ in that hour.', 'seen'),
                      ('The rule does not trust our '
                       '____________.', 'eyes'),
                      ('Tidy is the worst hour, paid for ____________.', 'early'),
                      ('Fine. I will move the ____________.', 'box')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='Why does the rule look silly today?  (it is '
                       'quiet and the box is easy to see)',
               pairs=[('Why does the rule look silly on a quiet '
                       'morning?',
                       'the box is visible and nothing happens'),
                      ('What is the walkway really built for?',
                       'the worst hour, when eyes are on the work'),
                      ('Why is the rule absolute?',
                       'it does not trust eyes that are busy'),
                      ('What does “tidy” really buy?',
                       'safety in the hour when nobody can watch '
                       'the floor'),
                      ('How does the argument end?',
                       'Lina moves the box — the rule earned its '
                       'keep')])),
],

speaking=[
 dict(title='The room, described whole', genre='scripted model',
      rubric='Describe a pharmacy from the front door to the '
             'stockroom: what there is, where it sits, what it is '
             'for.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and, in your own words, describe a room you know well.',
      model=[('You', 'There is one counter, and it faces the '
              'shop.'),
             ('You', 'Behind the counter, through the hatch, is '
              'the dispensary.'),
             ('You', 'There are two benches, and both are kept '
              'clear.'),
             ('You', 'The everyday shelf is above the bench, in '
              'reach.'),
             ('You', 'The corridor leads past the sink to the '
              'stockroom.'),
             ('You', 'And one cupboard is locked, in the far '
              'corner.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'There is one counter, facing the shop.'),
                  ('R', 'And behind it?'),
                  ('L', 'The dispensary, with two clear benches.'),
                  ('R', 'The corridor leads to the stockroom.')],
      frame=[['Change this', 'To this'],
             ['one counter', 'what your room has one of'],
             ['two benches', 'what it has two of'],
             ['above the bench', 'a place in your room'],
             ['the stockroom', 'where your corridor leads']],
      fig=F.phrase_box('THE ROOM, IN FIVE MOVES', [
          ('What exists', ['There is one counter; there are two '
                           'benches.']),
          ('Where it sits', ['The dispensary is behind the '
                             'counter.']),
          ('What is in reach', ['The everyday shelf is above the '
                                'bench.']),
          ('How you move', ['The corridor leads past the sink.']),
          ('What is locked', ['One cupboard is locked, in the '
                              'corner.'])]),
      fig_cap='A whole pharmacy in five spoken moves.',
      checklist=['there is and there are matched the numbers',
                 'every thing got a place word',
                 'the path was walkable in the mind',
                 'the locked cupboard was named last']),
 dict(title='The pile, hung on the map', genre='register shift',
      rubric='A partner reads the pile-of-names column. Give the '
             'room back with places: there is, behind, above, leads '
             'to.',
      how='Your partner reads one plain line at a time from the '
          'grammar figure. You hang it on the map. Then swap.',
      model=[('Partner', 'A counter. Shelves. A bench.'),
             ('You', 'There is one counter, facing the shop, with '
              'the shelves behind it.'),
             ('Partner', 'Some drawers somewhere.'),
             ('You', 'The drawers are under the bench: labels, '
              'caps, bags.'),
             ('Partner', 'And a back room.'),
             ('You', 'The corridor leads to the stockroom, past '
              'the sink.')],
      frame=[['Change this', 'To this'],
             ['a plain noun', 'there is / there are + the noun'],
             ['somewhere', 'a real place word'],
             ['I think', 'a position you are sure of'],
             ['a back room', 'its name and its path']],
      fig=F.contrast('NAMES, THEN A MAP',
            'THE HEAP', ['A counter. Shelves. A bench.',
                         'Some drawers somewhere.',
                         'A locked thing, I think.'],
            'THE MAP', ['There is one counter, facing the shop.',
                        'The drawers are under the bench.',
                        'The locked cupboard is in the far '
                        'corner.'],
            'words without places', 'the same words, hung where '
            'they live'),
      fig_cap='Every plain noun gets a verb and a place, and the '
              'pile becomes a room.',
      checklist=['every noun got there is or there are',
                 'somewhere became a real position',
                 'I think became a sure place',
                 'the room could be walked from the words']),
 dict(title='The floor plan, explained', genre='role-play with a '
            'task',
      rubric='Take a floor-plan card and walk a new student through '
             'the room, place by place.',
      how='Student A holds the card and explains; Student B draws '
          'the room from the words alone, then compares. Then '
          'swap.',
      model=[('You', 'Start at the door. The counter is straight '
              'ahead, facing you.'),
             ('New student', 'One counter. Then?'),
             ('You', 'Behind it, through a hatch, is the '
              'dispensary.'),
             ('New student', 'Where is the bench?'),
             ('You', 'In the middle, with drawers under it and the '
              'everyday shelf above.'),
             ('You', 'The corridor on the left leads to the '
              'stockroom.')],
      conv=['Marcus Oyelaran', 'Lina Petrova'],
      conv_lines=[('L', 'Start at the door. The counter faces '
                        'you.'),
                  ('R', 'And the dispensary is behind it?'),
                  ('L', 'Through the hatch. Bench in the middle.'),
                  ('R', 'Drawn. Now the stockroom.')],
      cards=[dict(who='Floor-plan card 1', brief='Door at the '
                  'south; counter facing the door; dispensary '
                  'behind the counter; bench in the middle with '
                  'drawers under it; sink in the north-east '
                  'corner; corridor west to the stockroom.'),
             dict(who='Floor-plan card 2', brief='Door at the '
                  'west; shop shelves along the south wall; '
                  'counter facing the shop; hatch to the '
                  'dispensary; locked cupboard in the far corner; '
                  'consultation room between the counter and the '
                  'window.')],
      fig=F.step_sequence('WALKING A STRANGER THROUGH',
            ['Start at the door, and say what faces them.',
             'Move behind the counter, through the hatch.',
             'Stand at the bench: under it, above it.',
             'Follow the corridor, past the sink.',
             'End at the locked cupboard, and say why it is '
             'locked.'],
            stop_points=[4],
            note='The marked stop is the lock. Every tour of a '
                 'pharmacy ends with what the law watches.'),
      fig_cap='Five stops from the door to the lock. If the '
              'listener can draw it, you said it right.',
      checklist=['the tour started at the door',
                 'every place got a preposition',
                 'the listener could draw the room',
                 'the locked cupboard ended the tour']),
],

reading=[
 dict(title='Why the room comes before the work',
      genre='textbook extract',
      fig=F.mini_table('WHAT THE LAYOUT DECIDES',
            ['Feature of the room', 'What it quietly does'],
            [['the clear bench', 'gives mistakes nowhere to hide'],
             ['one home per medicine', 'shows a gap the moment it '
              'appears'],
             ['everyday things in reach', 'saves a thousand steps '
              'and keeps eyes on the work'],
             ['the empty walkway', 'keeps the worst hour safe in '
              'advance'],
             ['the locked cupboard', 'enforces the law without '
              'somebody remembering it']],
            highlight=[4]),
      fig_cap='Five features, five quiet jobs. The room works '
              'alongside the people, all day, for free.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which feature works hardest when the room is '
                      'busiest?',
                      'Which feature does a job the law cares '
                      'about?']),
      text=[
       'Every pharmacy placement begins the same way, and every '
       'new student complains about it the same way. Before you '
       'touch a single medicine, somebody walks you around the '
       'room. Here is the counter, here is the bench, here is the '
       'sink, here is the locked cupboard. It can feel like a '
       'wasted morning, a tour you could have skipped. This '
       'reading argues the opposite: the room is the first '
       'textbook of the course, and learning it is learning the '
       'work.',
       'Start with a simple observation. Almost nothing in a '
       'dispensary is where it is by accident. The bench is long and clear for two reasons. Two people must work without touching. And a lost box on a crowded surface is exactly how the wrong medicine gets into the right bag. The everyday shelf hangs above the bench, in reach. A pharmacist who walks across the room forty times a day is a pharmacist whose eyes leave the work forty times a day. '
       'The sink lives in its own corner because water and '
       'medicines are kept apart. Each of these is a decision, '
       'made once, by somebody thinking about safety — and then '
       'built into the furniture, where it keeps working forever.',
       'That is the deep idea of this unit: a well-laid-out room '
       'is a colleague. It does real jobs, silently, all day. A tidy shelf, where every medicine has exactly one home, is an information system. The moment a box is missing, the shelf shows a gap. And a gap is a question somebody will ask. An empty walkway is a safety net, paid early for the worst hour of the week, when every eye is '
       'on a basket and nobody can watch the floor. A locked '
       'cupboard is the law, made of wood and metal, enforcing '
       'itself without somebody needing to remember it.',
       'Once you read the room this way, the first-day tour '
       'changes meaning. You are not being shown where things are. '
       'You are being shown a set of decisions, and behind every decision there is a story. Usually it is a story about something that once went wrong somewhere. The room was changed so it could not go wrong the same way again. '
       'The clear bench, the single home per medicine, the little gate at the end of the bench: each one is the mark of an old mistake, built into the furniture.',
       'And this is why the room comes before the work. If you '
       'learn the layout as a list of places, you will forget it '
       'by Friday. If you learn it as a set of reasons, you have already learned half the rules of dispensing. And you learned them standing up, in ten minutes, without opening a book. A later unit will tell you to keep one job on the bench at a time, and to put every box back in its one home. Neither will be a new rule. It will be something the '
       'room has been telling you since the first morning.',
       'So walk the tour slowly, and ask one question at every '
       'stop: why is this here, and not somewhere else? The '
       'person showing you around will usually know, and where '
       'they do not, the two of you can work it out together. A '
       'student who can read a room this way will be able to read '
       'any room — and will one day arrange one, and arrange it '
       'well.'],
      source=('Workspace layout and standardised storage are core '
              'controls against dispensing error.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='What does every placement begin with?  (a '
                       'tour of the room)',
               pairs=[('Why is the bench long and clear?',
                       'two people work without touching, and '
                       'nothing can hide'),
                      ('Why does the everyday shelf hang in reach?',
                       'so eyes stay on the work instead of '
                       'crossing the room'),
                      ('How is a tidy shelf an information system?',
                       'a missing box shows as a gap at once'),
                      ('What is the empty walkway called?',
                       'an safety net for the worst hour'),
                      ('What is behind every layout decision?',
                       'usually a story of something that once went '
                       'wrong'),
                      ('How should you learn the layout?',
                       'as a set of reasons, not a list of '
                       'places')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a sentence.',
               example='Why is the room called a colleague?  (it '
                       'does real safety jobs silently, all day)',
               pairs=[('Why is the room called a colleague?',
                       'it does real safety jobs silently, all '
                       'day'),
                      ('Why is the locked cupboard called the law '
                       'in wood?', 'it enforces the rule without '
                       'memory'),
                      ('Why do the scars live in the furniture?',
                       'rooms get changed so old mistakes cannot '
                       'repeat'),
                      ('Why ask why at every stop of the tour?',
                       'the reasons are the rules, learned '
                       'standing up')])),
 dict(title='One dispensary, walked in words', genre='annotated '
            'walkthrough',
      fig=F.contrast('TWO DESCRIPTIONS OF ONE ROOM',
            'THE LIST', ['Counter, hatch, bench.',
                         'Shelves, drawers, sink.',
                         'Stockroom at the back.',
                         'Cupboard (locked).'],
            'THE WALKTHROUGH', ['The counter faces the shop; the '
                                'hatch is behind it.',
                                'The bench runs left to right, '
                                'drawers under, shelf above.',
                                'The corridor leads past the sink '
                                'to the stockroom.',
                                'The locked cupboard stands in '
                                'the far corner.'],
            'true, and unusable', 'the same facts, walkable'),
      fig_cap='A list and a walkthrough hold the same facts. Only '
              'one of them gets a stranger to the stockroom.',
      pre=dict(rubric='Look at the two descriptions. Find three '
                      'things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['which description has verbs in it',
                      'which description could you draw from',
                      'which description would help on day one']),
      text=[
       'Here is one dispensary, described twice. Both '
       'descriptions are accurate, both were written by people '
       'who know the room well, and only one of them is any use '
       'to a stranger. The difference between them is the whole '
       'grammar of this unit.',
       'The list names everything and places nothing. Counter, '
       'hatch, bench; shelves, drawers, sink. Reading it is like being handed the pieces of a game in a bag. Every piece is real, and you still cannot see the picture. The relationships are missing — the behinds and aboves and leads-tos that turn a pile of nouns into a space. A '
       'new student armed with the list still has to ask where '
       'everything is, which is to say the list has done almost '
       'nothing.',
       'The walkthrough uses the same nouns and adds three small '
       'kinds of word. It adds there is and there are, which '
       'bring each thing into the room one at a time, with its '
       'number. It adds the prepositions — behind, above, under, '
       'past, through — which hang each thing in its position, so '
       'that every sentence places something relative to '
       'something already placed. And it adds a handful of verbs '
       'of the room: the counter faces the shop, the corridor '
       'leads to the stockroom, the top shelf holds the liquids. '
       'Face, lead, hold: three verbs, and suddenly the room has '
       'directions and purposes, not just contents.',
       'Notice also the order of the walkthrough, because it is '
       'not A-to-Z and not random. It moves the way a person moves. In at the door, up to the counter, behind it through the hatch. Then along the bench and down the corridor, ending at the cupboard in the corner. A good description '
       'of a room is a walk through the room, slowed down and '
       'spoken. That is why the listener can draw it: their '
       'pencil is simply walking where your words walked.',
       'There is a test for all of this, and it is worth '
       'remembering because it works for every description you '
       'will ever write, of rooms and of much else. Give your '
       'description to somebody who has never seen the thing, and '
       'ask them to draw it. If the drawing is roughly right, the '
       'description worked. If the drawing is a guess, you wrote '
       'a list. The room does not care how many of its parts you '
       'can name; it cares whether your words can stand in for '
       'it when it is not there.',
       'On your placement, you will be asked, sooner or later, to '
       'tell somebody where something is — a new colleague, a delivery driver, a visitor. In that moment, the '
       'difference between the list and the walkthrough stops '
       'being grammar and becomes minutes: the minutes the other '
       'person spends finding the thing, or not finding it. Learn '
       'to speak the walkthrough now, while the cost of a mistake is only a classroom exercise.'],
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='What is wrong with the list?  (it names '
                       'everything and places nothing)',
               pairs=[('What is wrong with the list?',
                       'it names everything and places nothing'),
                      ('What three kinds of word does the '
                       'walkthrough add?',
                       'there is/are, prepositions, and verbs of '
                       'the room'),
                      ('What do face, lead and hold give the '
                       'room?', 'directions and purposes, not just '
                       'contents'),
                      ('What order does a good walkthrough '
                       'follow?', 'the way a person moves through '
                       'the room'),
                      ('What is the drawing test?',
                       'a stranger draws from your words; right '
                       'drawing, right description'),
                      ('When does the difference become minutes?',
                       'when somebody real must find something '
                       'from your words')])},
      post=dict(kind='short', rubric='Turn the list line into a '
                                     'walkthrough line.',
               example='“Counter, hatch.”  (The counter faces the '
                       'shop, and the hatch is behind it.)',
               pairs=[('“Counter, hatch, bench.”',
                       'The counter faces the shop; the hatch is '
                       'behind it; the bench runs after it.'),
                      ('“Shelves, drawers.”',
                       'The shelf is above the bench, and the '
                       'drawers are under it.'),
                      ('“Stockroom at the back.”',
                       'The corridor leads past the sink to the '
                       'stockroom.'),
                      ('“Cupboard (locked).”',
                       'The locked cupboard stands in the far '
                       'corner, away from the door.')])),
 dict(title='In reach, up high, or behind a lock', genre='explainer',
      fig=F.step_sequence('THE THREE HOMES OF A THING',
            ['In reach: used every hour, lives at the bench.',
             'Up high or further away: used rarely, steps are '
             'cheap.',
             'Behind the lock: watched by law, one key, one '
             'holder.',
             'The test: how often, how heavy, how watched?',
             'The prize: a room where the right thing is always '
             'the easy thing.'],
            note='Three homes, one test. Listen for how often, how '
                 'heavy, how watched.'),
      fig_cap='Everything in the room lives in one of three homes, '
              'and a three-part test decides which.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with a workplace or kitchen you know '
                   'in your own country.',
               items=['What earns a thing a place within arm’s '
                      'reach?',
                      'What sends a thing behind a locked door?'],),
      text=[
       'Stand at the bench of any well-run dispensary and '
       'stretch out your arm. Everything you can touch without '
       'moving your feet is there because somebody decided it '
       'earned that place. Reach is the most expensive space in the room. There is very little of it, and every centimetre is argued over. What wins a spot in reach says everything about how the work really goes.',
       'The first home is in reach, and the rule for it is '
       'frequency. The labels, the bags, the caps, the everyday medicines that go out twenty times a day: these live at the bench. They sit on the shelf above it or in the drawers below it. Every trip across the room costs more than steps. It costs attention. A pharmacist who leaves the '
       'bench leaves the job, for ten seconds, forty times a day '
       '— and breaks in attention, not lazy people, are where errors are born. Keeping the everyday in reach is not for speed; it is error control.',
       'The second home is everywhere else: the higher shelves, '
       'the far cupboards, the stockroom down the corridor. This '
       'is the home of the rarely used — the monthly things, the '
       'spare stock, the big bottles that feed the small ones. '
       'Here the rule reverses. Steps are cheap when you take '
       'them once a week, so distance stops mattering and order '
       'starts mattering more. The stockroom can be far away; it '
       'cannot be disorganised, because a thing you bring rarely '
       'is a thing whose home you half-remember.',
       'The third home is behind the lock, and the rule for it '
       'is neither frequency nor distance but law. A small '
       'number of medicines are watched closely by the state, '
       'because they can harm and because some people want them '
       'for the wrong reasons. These live in one cupboard, '
       'locked, with one key, held by one named person at a '
       'time. Notice that the lock is not about trust in '
       'colleagues. It is about being able to say, on any day, '
       'exactly who could have opened that door — a sentence the '
       'law sometimes asks a pharmacy to say.',
       'Three homes, then, and a three-question test that sorts '
       'every object in the building: how often is it used? how '
       'far can it live? who watches it? Ask the three questions '
       'about anything — a box of labels, a bottle of liquid, a '
       'controlled medicine — and the room itself tells you '
       'where it belongs. This is why a well-arranged pharmacy '
       'feels calm. Nobody is deciding where things go, because '
       'everything already knows.',
       'Where your own country draws the legal lines differs — which medicines live behind the lock, who may hold the key, what the record must show. Your course will teach you the local list. The portable idea is the '
       'test itself. How often buys reach; how rare buys distance; the law buys a lock. Learn to sort with those three '
       'questions, and you can walk into any pharmacy on earth '
       'and know, within a morning, where everything is and '
       'why.'],
      source=('Point-of-use storage for high-frequency items and '
              'secured storage for controlled medicines are '
              'standard dispensary design.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='What is the most expensive property in the '
                       'room?  (reach)',
               pairs=[('Why is reach the most expensive property?',
                       'there is little of it and every centimetre '
                       'is argued over'),
                      ('What rule governs the first home?',
                       'frequency — the everyday lives at the '
                       'bench'),
                      ('Why do trips across the room matter?',
                       'they cost attention, and broken attention breeds errors'),
                      ('What rule governs the stockroom?',
                       'distance is cheap, so order matters most'),
                      ('What is the lock really about?',
                       'being able to say exactly who could have '
                       'opened it'),
                      ('What are the three questions?',
                       'how often, how far, who watches')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in a short sentence.',
          how='Then say the three-homes test in your own words.',
          example='Reach is given to whatever is prettiest.  —  '
                  'false: reach is earned by frequency',
          bank=['in reach', 'up high', 'behind the lock', 'the '
                'test'],
          bank_head='The three homes and the test',
          pics=['tick', 'shelfunit', 'door', 'counttriangle'],
          pairs=[('The everyday things earn the place in reach.',
                  'true'),
                 ('Leaving the bench costs only steps.',
                  'false — it costs attention, where errors are '
                  'born'),
                 ('The stockroom may be disorganised because it is '
                  'far.', 'false — rarely fetched things need the '
                  'strictest order'),
                 ('The lock exists because colleagues are not '
                  'trusted.',
                  'false — it exists so the pharmacy can say who '
                  'could have opened it'),
                 ('The three questions are: how often, how far, '
                  'who watches.', 'true')])),
],

writing=[
 dict(title='The room, in one paragraph', genre='description',
      rubric='Describe the dispensary in one paragraph, so that a '
             'stranger could walk it from your words.',
      how='In your own words: there is and there are for what '
          'exists, prepositions for where, and one verb of the '
          'room per sentence.',
      fig=F.form_annotated('THE PARAGRAPH, MOVE BY MOVE', 'FIVE '
            'MOVES',
            [('Open at the door', 'what faces the visitor first'),
             ('What exists', 'there is / there are, with numbers'),
             ('Where things sit', 'behind, above, under, next to'),
             ('How you move', 'leads to, past, through'),
             ('End at the lock', 'and say why it is locked')],
            callouts=[(2, 'every thing needs a place word'),
                      (4, 'the tour always ends at the law')]),
      fig_cap='Five moves, one paragraph. If a stranger can draw '
              'it, you wrote it right.',
      model=['The counter faces the shop, and the hatch is behind '
             'it. Through the hatch there is the dispensary, with '
             'two long benches kept clear. The everyday shelf is '
             'above the bench, in reach, and the drawers under it '
             'hold the labels, caps and bags. The corridor leads '
             'past the sink to the stockroom, where the deliveries '
             'arrive. In the far corner there is one locked '
             'cupboard, for the medicines that the law watches.'],
      scaffold=['Open at the door', 'There is / there are', 'The '
                'places, with prepositions', 'The path', 'The '
                'lock, with its reason'],
      checklist=['there is and there are matched the numbers',
                 'every thing had a place word',
                 'the paragraph moved like a walk',
                 'it ended at the locked cupboard']),
 dict(title='The floor plan label set', genre='labels',
      rubric='Write the eight labels for the floor plan on the '
             'dispensary wall, each with one line that says what '
             'the place is for.',
      how='A label is a name and a job: short enough to read '
          'across the room.',
      fig=F.contrast('TWO LABEL SETS',
            'NAMES ONLY', ['BENCH', 'SHELF', 'SINK',
                           'STOCKROOM'],
            'NAMES WITH JOBS', ['BENCH — one job at a time',
                                'EVERYDAY SHELF — in reach, used '
                                'hourly',
                                'SINK — water, away from '
                                'medicines',
                                'STOCKROOM — deliveries in, order '
                                'kept'],
            'says what it is', 'says what it is for'),
      fig_cap='A name tells you what a place is. A job line tells a '
              'new starter how to treat it.',
      model=['COUNTER — prescriptions in, medicines out',
             'DISPENSARY — quiet on purpose; careful work lives '
             'here',
             'BENCH — one job at a time, space around it',
             'EVERYDAY SHELF — in reach, because hours are short',
             'DRAWERS — labels, caps, bags: same order everywhere',
             'WALKWAY — kept empty, for the worst hour',
             'STOCKROOM — far but ordered',
             'LOCKED CUPBOARD — the law, in wood and metal'],
      scaffold=['Name in capitals', 'A short line', 'The job, in one '
                'short line'],
      checklist=['each label was a name and a job',
                 'each job line fit on one line',
                 'the walkway label said why it is empty',
                 'the lock label named the law']),
 dict(title='The where-things-are note for a new starter',
      genre='note',
      rubric='Write the short note that lives by the door: where '
             'the five most-asked-for things are.',
      how='Five lines, each one thing and one place, written for '
          'somebody on their first morning.',
      fig=F.mini_table('THE NOTE BY THE DOOR',
            ['Thing', 'Where it lives'],
            [['the labels', 'first drawer, under the bench'],
             ['the bags', 'third drawer, same unit'],
             ['the spare till roll', 'shelf under the counter'],
             ['the first-aid box', 'on the wall, by the sink'],
             ['the keys', 'with the pharmacist — always']],
            highlight=[4]),
      fig_cap='Five things everybody asks for in week one. The '
              'last line is the one that never changes.',
      model=['Labels: first drawer under the bench.',
             'Bags: third drawer, same unit.',
             'Spare till roll: shelf under the counter.',
             'First-aid box: on the wall, by the sink.',
             'Keys: with the pharmacist — always with the '
             'pharmacist.'],
      scaffold=['Thing, then its place — five times', 'End with the '
                'keys'],
      checklist=['five things, five places',
                 'each place used a preposition',
                 'readable at a glance by the door',
                 'the keys line closed it']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The room, rebuilt',
   kind='order', rubric='Put the five stops of the walkthrough in '
                        'the order a visitor meets them.',
   how='Then say why the tour ends where it ends.',
   example='The counter, facing the shop.  —  1',
   bank=['the counter', 'the hatch', 'the bench', 'the corridor',
         'the locked cupboard'],
   bank_head='The five stops these lines belong to',
   pics=['shelfunit', 'door', 'send', 'tick'],
   pairs=[('The counter, facing the shop.', '1'),
          ('The hatch, behind the counter.', '2'),
          ('The bench, with drawers under it.', '3'),
          ('The corridor, leading past the sink.', '4'),
          ('The locked cupboard, in the far corner.', '5')],
   fig=F.step_sequence('THE WALK, IN ORDER',
     ['Counter.', 'Hatch.', 'Bench.', 'Corridor.', 'Lock.'],
     stop_points=[4],
     note='The marked stop is the lock — every tour of a pharmacy '
          'ends at what the law watches.'),
   fig_cap='Five stops, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='The box was delivered by   a) Petra   b) Tomas   c) '
           'Lina.   Answer: b',
   bank=['the box', 'the tray', 'the poster', 'the ending'],
   bank_head='The four small things to listen for this time',
   pics=['form', 'balance', 'speech', 'tick'],
   pairs=[('The box stood   a) on the bench   b) on the walkway   '
           'c) in the stockroom', 'b'),
          ('The dangerous load in the example was a tray of   a) '
           'boxes   b) liquids   c) labels', 'b'),
          ('Marcus says he will stop sounding like a   a) teacher   '
           'b) poster   c) lawyer', 'b'),
          ('The argument ends with Lina   a) leaving the box   b) '
           'moving the box   c) calling Petra', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the whole argument', 'where exactly the box stood'],
      ['the rule', 'what was being carried in the example'],
      ['the lesson', 'the joke at the end']]),
   fig_cap='The same argument, listened to for different things.'),
 dict(skill='speaking', title='The student who wants to rearrange',
   rubric='A new student thinks the drawers would be “better” in a '
          'different order and starts swapping them. Explain why '
          'the layout is not theirs to improve alone.',
   how='Student B says: “Caps first makes more sense than labels '
       'first — I am swapping them.” Three minutes, then swap '
       'roles.',
   model=[('Partner', 'Caps first makes more sense. I am swapping '
           'the drawers.'),
          ('You', 'Maybe it does — but every drawer unit in the '
           'room is in the same order.'),
          ('You', 'Hands learn that order. Forty hands, not just '
           'yours.'),
          ('Partner', 'So nothing can ever improve?'),
          ('You', 'It can — at the team meeting, for every unit at '
           'once.'),
          ('You', 'A better idea for one drawer is a worse room, '
           'if it breaks the pattern.')],
   checklist=['the same-order rule was explained, not just '
              'stated',
              'other people’s hands were mentioned',
              'a real path for improvement was offered',
              'the student was not treated as foolish'],
   fig=F.conversation('IMPROVING WITHOUT BREAKING',
     dict(name='You', role='protecting the pattern', skin='3',
          hair='black', style='short', tunic='teal'),
     dict(name='The new student', role='full of ideas', skin='2',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'Caps first makes more sense. I am swapping them.'),
      ('L', 'Every unit in the room is in the same order — hands '
       'learn it.'),
      ('L', 'Swap one drawer and forty hands reach wrong '
       'tomorrow.'),
      ('R', 'So how does anything improve?'),
      ('L', 'At the meeting, for every unit at once. Bring it '
       'there.')],
     note='The pattern belongs to everybody’s hands, so changes '
          'go through everybody.'),
   fig_cap='A good idea, routed the right way instead of acted on '
           'alone.'),
 dict(skill='writing', title='The one-line answer to “where is '
                             'it?”',
   rubric='Write one-line answers to three where-questions, each '
          'with a preposition and a landmark.',
   how='Not the whole tour — one line each, as you would say it '
       'across the room.',
   model=['The spare labels? First drawer under the bench, left '
          'end.',
          'The big bottles? Stockroom, second shelf, past the '
          'sink.',
          'The key? With Petra — the pharmacist holds it, '
          'always.'],
   scaffold=['The thing, as a question', 'The place: preposition '
             'and landmark'],
   checklist=['each answer fit in one line',
              'each used a preposition and a landmark',
              'a stranger could follow each one',
              'the key answer named a person, not a place'],
   fig=F.mini_table('ACROSS-THE-ROOM ANSWERS',
     ['Weak', 'Working'],
     [['over there', 'first drawer under the bench'],
      ['in the back', 'stockroom, second shelf, past the sink'],
      ['around somewhere', 'with Petra — always with the '
       'pharmacist']],
     highlight=[1]),
   fig_cap='“Over there” answers nothing. A preposition and a '
           'landmark answer it for good.'),
 dict(skill='reading', title='Reason, or just a place?',
   kind='sort', rubric='Write R for a line that gives the reason '
                       'behind the layout and P for one that only '
                       'names a place.',
   columns=('R', 'P'),
   how='The test: does the line say why? Then add the missing why '
       'to one P line.',
   example='The bench is kept clear, so mistakes cannot hide.  —  '
           'R',
   bank=['says why', 'only says where', 'safety reason', 'law '
         'reason'],
   bank_head='What a layout line can carry',
   pics=['tick', 'shelfunit', 'flash', 'door'],
   pairs=[('The bench is kept clear, so mistakes cannot hide.', 'R'),
          ('The sink is in the corner.', 'P'),
          ('The walkway stays empty, for the worst hour.', 'R'),
          ('The drawers are under the bench.', 'P'),
          ('One cupboard is locked, because the law watches it.', 'R'),
          ('The stockroom is at the end of the corridor.', 'P')],
   fig=F.contrast('THE TWO KINDS OF LAYOUT LINE',
     'WITH A WHY', ['clear, so nothing hides',
                    'empty, for the worst hour',
                    'locked, because the law watches'],
     'PLACE ONLY', ['in the corner', 'under the bench',
                    'at the end of the corridor'],
     'teaches the rule with the place', 'leaves the rule to be '
     'guessed'),
   fig_cap='A place line locates a thing. A reason line teaches '
           'the rule that put it there.'),
],

fluency=dict(
  title='The room, three times',
  rubric='Describe the pharmacy out loud, to three different '
         'partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. The same room every time. Nothing new '
      'goes in.',
  content=['There is one counter, and it faces the shop.',
           'Behind it, through the hatch, is the dispensary.',
           'There are two benches, kept clear on purpose.',
           'The everyday shelf is above the bench, in reach.',
           'The corridor leads past the sink to the stockroom.',
           'And one cupboard is locked, in the far corner.'],
  words=['the dispensary', 'the bench', 'the shelf', 'the layout',
         'to hold', 'to lead to', 'to face', 'to belong'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can walk a stranger through a whole pharmacy in words '
        '— there is and there are for what exists, prepositions '
        'for where it sits, and the verbs of the room for what it '
        'does.',
  ask='Which stop fell out first when you spoke faster — and '
      'which one, if lost, leaves the stranger unable to draw the '
      'room?',
  icons=['door', 'shelfunit', 'send', 'tick']),

cases_intro='Three short cases from real dispensaries. Each one can be '
            'answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words you '
            'need are under each case.',
cases=[
 dict(tier='B', title='The borrowed thing that never went home',
  situation=['Somebody borrowed the small measuring cylinder from '
             'the bench and left it by the sink. For two days, '
             'everyone who needs it loses a minute finding it, '
             'and nobody has put it back.',
             'Lina knows where it is. The question is what to do '
             'after it putting it back once.'],
  who=['Lina Petrova'],
  facts=['The cylinder has one home on the bench.',
         'It has been by the sink for two days.',
         'Everyone loses a minute; nobody fixes it.',
         'A thing out of place stays out of place until somebody '
         'acts.'],
  question='What does Lina do after it carrying it back once?',
  questions=['Why does everyone lose the minute rather than fix '
             'the problem?',
             'What does “everything belongs somewhere” ask of the '
             'person who finds a lost?',
             'How is this raised with the team without hunting '
             'for who did it?'],
  words=['to belong', 'the bench', 'the layout', 'tidy',
         'the shelf'],
  language=[('Acting, not just noticing', ['A lost thing goes '
                                           'home the moment it is '
                                           'seen.',
                                           'Putting it back costs '
                                           'ten seconds; leaving '
                                           'it costs a minute '
                                           'each, forever.']),
            ('Raising it kindly', ['Not who moved it — why it '
                                   'stayed moved for two days.',
                                   'The rule is for everyone who '
                                   'passes it, not the one who '
                                   'moved it.'])],
  how='In threes. Five minutes. Decide what is said at the team meeting, in two sentences, no names.',
  point='You can treat every lost object as yours to return — '
        'the rule “everything belongs somewhere” holds the finder, '
        'not just the mover.',
  ask='Say the two no-name sentences for the meeting.',
  note='The interesting failure is not the borrowing; it is two '
       'days of everyone noticing and nobody acting.',
  icons=['tick', 'shelfunit', 'person', 'speech'],
  guidance=('Common practice', 'Point-of-use storage with fixed '
            'locations; items returned immediately after use',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The reach that does not fit everyone',
  situation=['The everyday shelf was set at the height of the '
             'tallest pharmacist. Grace, who is shorter, stretches '
             'or brings the step-stool thirty times a day, and '
             'has started leaving frequent items out on the bench '
             'instead.',
             'The clear-bench rule and the in-reach rule are now '
             'quietly fighting each other.'],
  who=['Grace Mensah', 'Petra Horakova'],
  facts=['The shelf height fits one person, not all.',
         'Grace has started keeping things out on the bench.',
         'The clear bench and in-reach rules now conflict.',
         'The layout, not a person, is the problem.'],
  question='What should change: Grace’s habit, or the shelf?',
  questions=['Why is Grace’s workaround reasonable and still '
             'wrong?',
             'What does “in reach” mean in a team of different '
             'heights?',
             'How is this fixed for everyone, not patched for '
             'one?'],
  words=['in reach', 'the layout', 'the bench', 'to belong',
         'to hold'],
  language=[('Naming the real problem', ['The bench is not the '
                                         'problem; the shelf '
                                         'height is.',
                                         'A rule that fights '
                                         'another rule is a '
                                         'layout fault, not a '
                                         'person fault.']),
            ('Fixing for everyone', ['Move the everyday row to '
                                     'the height the whole team '
                                     'reaches.',
                                     'In reach means in '
                                     'everyone’s reach, or it '
                                     'means nothing.'])],
  how='In threes. Five minutes. Propose the one change that ends '
      'the conflict between the two rules.',
  point='You can read a repeated workaround as a message from the '
        'layout — when two good rules fight, the room is wrong, '
        'not the person.',
  ask='Say what moves, to what height, and why that ends the '
      'bench mess by itself.',
  note='Nobody here is careless. The shelf was set for one body '
       'and the team has many; the fix is in centimetres, not in '
       'discipline.',
  icons=['shelfunit', 'person', 'balance', 'tick']),
 dict(tier='C', title='The map that lies',
  situation=['The floor plan by the door still shows the old '
             'layout: the sink where the fridge now stands, the '
             'old stockroom door, labels for shelves that moved '
             'last spring. New students learn the room from it '
             'and then unlearn it, badly.',
             'Marcus is asked why the plan is still up if it is '
             'wrong.'],
  who=['Marcus Oyelaran'],
  facts=['The posted plan shows last year’s room.',
         'New students learn from it first.',
         'The older team stopped seeing the plan long ago.',
         'A wrong map teaches wrong habits fast.'],
  question='What does Marcus do about the lying map?',
  questions=['Why is a wrong map worse than no map?',
             'Who stopped seeing the plan, and why?',
             'What keeps the new plan true next spring?'],
  words=['the floor plan', 'the layout', 'to lead to', 'the '
         'stockroom', 'to face'],
  language=[('Why it matters', ['A wrong map teaches the room '
                                'wrong on day one.',
                                'The people who could fix it '
                                'stopped seeing it years ago.']),
            ('Keeping it true', ['Redraw it now; date it in the '
                                 'corner.',
                                 'Whoever moves a thing updates '
                                 'the map — same day, same '
                                 'pen.'])],
  how='In threes. Five minutes. Write the one-line rule that '
      'keeps the map true after every future change.',
  point='You can treat the posted plan like the door sign: a '
        'promise that must stay true — and the rule that keeps it '
        'true names the mover, not a committee.',
  ask='Say the one-line rule, and where it is written.',
  note='The map did not lie on purpose; the room changed and the '
       'paper did not. Every document that describes a room needs '
       'an owner.',
  icons=['form', 'door', 'pen', 'tick']),
],

end_fig_title='THE ROOM, IN ONE PICTURE',
end_fig_steps=['There is and there are: what exists, with its '
               'number.',
               'The prepositions: behind, above, under, past — where '
               'each thing sits.',
               'The verbs of the room: faces, holds, leads to — what '
               'each place does.',
               'The three homes: in reach, up high, behind the lock '
               '— and the test that sorts them.',
               'The walkway and the clear bench: the worst hour, '
               'paid for early.',
               'The tour ends at the lock: the law, standing in the '
               'corner, made of wood.'],
end_fig_note='Six lines. If you remember one, remember: the room is '
             'a map of the work, and learning it is learning the '
             'rules.',
end_fig_cap='The whole of Unit 1 on one page.',

p1_recap=['You have met the six parts of a pharmacy, and the idea '
          'under them: the room is a map of the work.',
          'You have met the three homes of things — in reach, up '
          'high, behind the lock.'],
p1_ask='Which of the three warm-up questions was hardest to answer '
       'in English?',
p1_icons=['door', 'shelfunit', 'send', 'tick'],
p2_recap=['Eight terms you can now use: the dispensary, the bench, '
          'the shelf, the layout, to hold, to lead to, to face, to '
          'belong.',
          'Ten sentences that describe a whole pharmacy, from the '
          'door to the lock.'],
p2_ask='Which three of the eight terms would you need to walk a '
       'stranger to the stockroom?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['door', 'shelfunit', 'person', 'tick'],
p4_recap=['There is for one, there are for more than one — the verb '
          'changes with the number.',
          'The prepositions hang the things on the map, and the '
          'verbs of the room give them jobs.'],
p4_ask='Describe the room you are in now: three there-sentences, '
       'each with a place word.',
p10_recap=['You can describe a pharmacy so a stranger could draw '
           'it, and read a layout as a set of reasons.',
           'You can write the paragraph, the labels, and the note '
           'by the door.',
           'Unit 2 fills these shelves with their proper names: '
           'the dose forms, and how we name them.'],
p10_ask='Walk the person next to you through the pharmacy, from '
        'the door to the lock, from memory.',
)

for _i, _pt in enumerate([
    'You now know that a dispensary is the work drawn as a room, '
    'and every shelf is a decision.',
    'You now know the bench as a one-way street: in on the left, '
    'one job in the middle, out past the little gate.',
    'You now know why the walkway rule has no exceptions: the room is '
    'kept safe for the hour when nobody can watch it.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What does the tidy shelf tell you, '\
                           'the moment a box goes missing?'
U['listening'][1]['ask'] = 'What are the three parts of the '\
                           'bench, and what does the little gate mean?'
U['listening'][2]['ask'] = 'Why does the rule refuse to trust '\
                           'our eyes?'

for _i, _pt in enumerate([
    'You can describe a whole room so a stranger could draw it.',
    'You can turn a pile of names into a map with there is, a '
    'preposition, and a verb of the room.',
    'You can walk a new student through the room and end the '
    'tour at the lock.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The room is the first textbook: every feature is a decision, '
    'and the reasons are the rules.',
    'A list names things; a walkthrough places them — and only '
    'the walkthrough gets a stranger to the stockroom.',
    'Three homes sort everything: how often buys reach, how rare buys distance, and the law buys a lock.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A paragraph that moves like a walk can stand in for the room '
    'itself.',
    'A label is a name and a job, and the job line teaches the '
    'rule.',
    'A where-answer is a preposition and a landmark — and the '
    'keys live with a person, not a place.']):
    U['writing'][_i]['point'] = _pt
