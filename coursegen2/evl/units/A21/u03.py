# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='A2.1',
allow=['corner', 'shrug', 'shrugs', 'sofa', 'rhyme', 'cousin', 'fig', 'kettle'],
title='The Street and the Flat',
strap='CEFR A2.1  ·  Grammar: there is, there are, and there is '
      'no  ·  Your street and your four walls, learned until you '
      'can describe both to anybody',
threads={'domain': ['the street', 'the flat', 'the corner'],
         'function': ['saying what is there', 'saying what is '
                      'missing', 'saying where things stand']},
can_do=['say what is on my street: there is a shop, there are '
        'two cafes',
        'say what is missing: there is no lift, there is no hot '
        'water',
        'say where things are: next to, behind, on the corner',
        'describe my flat, room by room, to a person who has '
        'never seen it',
        'report a problem in the flat with there is: there is '
        'water under the sink'],
recycles='Unit 1’s building and neighbours, and Unit 2’s shop — '
         'now placed on their street.',
prepares='Unit 5, where the street becomes directions, and Book '
         '2, where the flat’s problems get their verbs.',

warm=['Close your eyes and walk your own street, door by door. '
      'What is on it — and what do you only now notice?',
      'What is missing on your street — the thing you wish was '
      'there?',
      'A friend will stay in your flat while you are away. What '
      'must you tell them about it?'],
warm_fig=F.mini_table('A STREET, SAID IN FIVE LINES',
    ['Line', 'What it does'],
    [['there is a shop', 'one thing, named'],
     ['there are two cafes', 'more than one, counted'],
     ['there is no bank', 'the missing thing, said plainly'],
     ['the shop is on the corner', 'the place, given'],
     ['next to it, there is a bakery', 'the map, growing']],
    highlight=[2]),
warm_fig_cap='Five lines, one street. The missing thing is a '
             'real piece of the map too.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE STREET',
    [('the street', 'door'), ('the flat', 'house'),
     ('the corner', 'door'), ('the cafe', 'cup'),
     ('the market', 'basket')], cols=5,
    note='Five words. You will draw a whole street with them by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of five street lines: one thing, many '
             'things, the missing thing, the place, and the '
             'growing map.',

preview_intro='Everything in this unit uses these eight terms '
              'and these ten sentences. Read this page first. '
              'Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 3',
set_fig_cap='The eight terms you will be able to use by the end '
            'of this unit.',
set=[
 dict(term='the street', pos='noun', thread='domain',
      definition='the road with its houses, shops and people',
      example='Our street has a name and three good smells.',
      collocation='on my street  ·  across the street', recycle=[5, 9]),
 dict(term='the flat', pos='noun', thread='domain',
      definition='the rooms you live in, inside a building',
      example='The flat is small, but the light is good.',
      collocation='a two-room flat  ·  in my flat', recycle=[9, 10]),
 dict(term='the corner', pos='noun', thread='domain',
      definition='the place where two streets meet',
      example='The shop is on the corner, by the lights.',
      collocation='on the corner  ·  round the corner', recycle=[5, 8]),
 dict(term='the window', pos='noun', thread='domain',
      definition='the glass eye of a room, onto the street',
      example='From the kitchen window you can see the '
              'market.',
      collocation='by the window  ·  the kitchen window', recycle=[5, 9]),
 dict(term='to stand', pos='verb', thread='function',
      definition='to be in a place — said of buildings and big '
                 'things',
      example='A little tree stands in front of the '
              'building.',
      collocation='stands on the corner  ·  stands '
                  'empty', recycle=[5, 10]),
 dict(term='to see', pos='verb', thread='function',
      definition='to have before your eyes',
      example='You can see the bus stop from my window.',
      collocation='you can see …  ·  see it from here', recycle=[5, 8]),
 dict(term='to miss', pos='verb', thread='function',
      definition='to be without a thing you want — the street '
                 'misses it',
      example='The street misses a bank; the nearest is two '
              'stops away.',
      collocation='what the street misses  ·  we miss a '
                  'bank', recycle=[6, 9]),
 dict(term='to show', pos='verb', thread='function',
      definition='to let a person see',
      example='Come — I will show you the flat, room by '
              'room.',
      collocation='show you the flat  ·  show them '
                  'round', recycle=[8, 9]),
],
set_note='Eight terms. Say each one out loud twice before you '
         'go on.',
receptive=[
 dict(term='the kitchen', definition='the room where the '
      'cooking lives',
      example='The kitchen is small and always warm.'),
 dict(term='the bathroom', definition='the room with the '
      'shower and the hot water, mostly',
      example='The bathroom window does not close well.'),
 dict(term='the bedroom', definition='the room with the bed',
      example='The bedroom looks onto the quiet side.'),
 dict(term='the hall', definition='the small room inside the '
      'front door',
      example='The keys live in the hall, in the bowl.'),
 dict(term='the bus stop', definition='where the bus stops on '
      'the street',
      example='There is a bus stop in front of the '
              'building.'),
 dict(term='the lights', definition='the traffic lights on the '
      'corner',
      example='Turn at the lights, and you are on my '
              'street.'),
 dict(term='across the street', definition='on the other side '
      'of it',
      example='Across the street there is a little park.'),
 dict(term='round the corner', definition='just past the '
      'corner, close',
      example='The bakery is round the corner — one '
              'minute.'),
 dict(term='on the ground floor', definition='on the street '
      'level of the building',
      example='The post boxes are on the ground floor.'),
 dict(term='the view', definition='what the window gives your '
      'eyes',
      example='The view is roofs, sky, and one tree.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They draw a street and a flat '
               'for a person who has never seen them.',
phrases=[
 ('Saying what is there',
  ['There is a shop on the corner.',
   'There are two cafes and a little market.']),
 ('Saying what is missing',
  ['There is no bank on our street.',
   'There is no lift — we take the stairs.']),
 ('Placing things',
  ['The bus stop is in front of the building.',
   'Across the street there is a small park.']),
 ('Showing the flat',
  ['Come in — I will show you the flat.',
   'From the kitchen window you can see the market.']),
],
phrase_note='There is carries one; there are carries more; '
            'there is no carries the missing. Say the missing '
            'things too — a true map shows the holes.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the street-in-five-lines table above. Do this before '
      'you read anything else in this unit.',
  pairs=[('the street', 'the road with its houses and '
          'people'),
         ('the flat', 'the rooms you live in'),
         ('the corner', 'where two streets meet'),
         ('to stand', 'to be in a place — said of '
          'buildings'),
         ('to miss', 'to be without a thing you want'),
         ('to show', 'to let a person see')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is '
                         'used once.',
      example='Our street has a name and three good smells.',
      how='The eight terms are on the preview page.',
      pairs=[('Our ____________ has a name and three good '
              'smells.', 'street'),
             ('The ____________ is small, but the light is '
              'good.', 'flat'),
             ('The shop is on the ____________, by the '
              'lights.', 'corner'),
             ('From the kitchen ____________ you can see the '
              'market.', 'window'),
             ('A little tree ____________s in front of the '
              'building.', 'stand'),
             ('You can ____________ the bus stop from my '
              'window.', 'see'),
             ('The street ____________es a bank.', 'miss'),
             ('Come — I will ____________ you the flat, room '
              'by room.', 'show')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the '
             'one that does not, and say why.',
      how='Say your reason out loud. More than one reason can '
          'be right.',
      example='the kitchen / the bathroom / the bedroom / the '
              'street  —  the street is outside, the others '
              'are rooms',
      bank=['a room', 'a street thing', 'something you do',

            'a place word'],
      bank_head='The four groups these words fall into',
      pics=['house', 'door', 'book', 'speech'],
      pairs=[('the kitchen / the bathroom / the bedroom / '
              'the street', 'the street'),
             ('to stand / to see / to show / the '
              'window', 'the window'),
             ('the corner / the lights / the bus stop / the '
              'hall', 'the hall'),
             ('across the street / round the corner / on the '
              'ground floor / to miss', 'to miss'),
             ('street / corner / window / show', 'show')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='on my street',
      how='These are the words that live together. Learn them '
          'in pairs.',
      pairs=[('on my ____________', 'street'),
             ('on the ____________', 'corner'),
             ('by the ____________', 'window'),
             ('round the ____________', 'corner'),
             ('____________ you the flat', 'show'),
             ('you can ____________ the market', 'see')]),
 dict(kind='short', rubric='Say these out loud to your '
                           'partner. Then write them.',
      example='Say what is there.  (There is a shop on the '
              'corner.)',
      how='Use the sentences from the preview page. Then say '
          'the same five about your own street, missing '
          'things included.',
      pairs=[('Say what is there.',
              'There is a shop on the corner.'),
             ('Count the cafes.',
              'There are two cafes and a little market.'),
             ('Say what is missing.',
              'There is no bank on our street.'),
             ('Place the bus stop.',
              'The bus stop is in front of the '
              'building.'),
             ('Open the flat.',
              'Come in — I will show you the flat.'),
             ('Give the view.',
              'From the kitchen window you can see the '
              'market.')]),
],

g_point='there is, there are, and there is no',
g_source='the street sentences on the preview page',
g_rule=['One thing takes there is: there is a shop.',
        'More than one takes there are: there are two cafes.',
        'The missing thing takes there is no: there is no '
        'lift.',
        'The question turns it round: is there a market near '
        'here?',
        'The short answers: yes, there is; no, there is '
        'not.'],
g_mnemonic_title='FOUR SHAPES OF THE MAP',
g_mnemonic=[('there is …', 'one thing on the map',
             'There is a shop on the corner.', 'house'),
            ('there are …', 'more than one, counted',
             'There are two cafes.', 'cup'),
            ('there is no …', 'the hole in the map',
             'There is no lift in our building.', 'cross'),
            ('is there …?', 'the question for a new place',
             'Is there a market near here?', 'book')],
g_mnemonic_cap='One, many, none, and the question: four shapes '
               'draw any street on earth.',
g_mnemonic_note='If you only learn one thing, learn there is '
                'no — because a true map shows the holes, and '
                'so does a true answer.',
g_fig=('TWO WAYS TO DESCRIBE A STREET', 'THE SHRUG',
       ['It is a normal street.',
        'There is stuff — shops and things.',
        'A bank? Maybe. Somewhere.',
        'You will see it yourself.'],
       'THE MAP',
       ['There is a shop on the corner, by the lights.',
        'There are two cafes — the good one is the small '
        'one.',
        'There is no bank; the nearest is two stops away.',
        'Across the street there is a little park.'],
       'nothing can be found, nothing can be trusted', 'a '
       'stranger could walk it from your words'),
g_fig_cap='The same street, said two ways. The map can be '
          'walked; the shrug cannot.',
g_tasks=[
 dict(kind='gap', rubric='Write there is, there are, or there '
                         'is no.',
      example='____________ a shop on the corner.  →  There '
              'is',
      pairs=[('____________ a shop on the corner.', 'There '
              'is'),
             ('____________ two cafes on our street.', 'There '
              'are'),
             ('____________ bank — the nearest is two stops '
              'away.', 'There is no'),
             ('____________ a little park across the '
              'street.', 'There is'),
             ('____________ lift, so we take the '
              'stairs.', 'There is no'),
             ('____________ three windows in the big '
              'room.', 'There are')]),
 dict(kind='short', rubric='Rewrite each shrug line as a map '
                           'line.',
      example='It is a normal street.  →  There is a shop, a '
              'bakery and a bus stop on it.',
      pairs=[('It is a normal street.',
              'There is a shop, a bakery and a bus stop on '
              'it.'),
             ('There is stuff — shops and things.',
              'There is a shop on the corner, and there are '
              'two cafes.'),
             ('A bank? Maybe. Somewhere.',
              'There is no bank on this street — the '
              'nearest is two stops away.'),
             ('You will see it yourself.',
              'From the corner you can see the market and '
              'the lights.'),
             ('The flat is fine.',
              'There are two rooms, and the kitchen window '
              'looks onto the market.'),
             ('It is all close.',
              'The bakery is round the corner, one minute '
              'away.')]),
 dict(kind='short', rubric='Answer from the street-in-five-'
                           'lines table at the start of this '
                           'unit.',
      example='What does “there is a shop” do?  (names one '
              'thing)',
      pairs=[('What does “there is a shop” do?', 'names one '
              'thing'),
             ('What does “there are two cafes” do?', 'counts '
              'more than one'),
             ('What does “there is no bank” do?', 'says the '
              'missing thing plainly'),
             ('What does “on the corner” add?', 'the place'),
             ('How does the map grow?', 'next to it, there '
              'is … — thing by thing'),
             ('Why say the missing things?', 'a true map '
              'shows the holes')]),
 dict(kind='gap', rubric='Find what is wrong in each line and '
                         'write the right word.',
      example='There are a shop on the corner.  →  is',
      pairs=[('There are a shop on the corner.', 'is'),
             ('There is two cafes on our street.', 'are'),
             ('There is not no lift.', 'no'),
             ('Is there a market near here? — Yes, there '
              'are.', 'is'),
             ('The tree stand in front of the '
              'building.', 'stands'),
             ('You can to see the bus stop from '
              'here.', 'see')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you '
             'listen, then the task after. The transcripts are '
             'at the back of this book, but do not read them '
             'first.',
listening=[
 dict(title='The street, walked once', genre='street '
            'exchange',
      what='Jonas walking Amal down their street, door by '
           'door, corner to corner',
      speakers=['Jonas Weber', 'Amal Haddad'],
      conv_lines=[('L', 'This street is small, but it has '
                        'everything. Nearly.'),
                  ('R', 'Nearly?'),
                  ('L', 'There is no bank. Everything '
                        'else, we have.'),
                  ('R', 'And the best thing on it?'),
                  ('L', 'The bakery, round the corner. '
                        'Follow your nose.'),
                  ('R', 'A street you can smell your way '
                        'home on.')],
      conv_note='Six turns: the street, its hole, and its '
                'best thing.',
      conv_cap='A whole street in one short walk, missing '
               'bank included.',
      fig=F.step_sequence('THE STREET WALK, STOP BY STOP',
            ['The corner: the shop, by the lights.',
             'Mei’s side: the shop, then the little '
             'market.',
             'Across the street: the park and the two '
             'cafes.',
             'The hole in the map: there is no bank.',
             'Round the corner: the bakery — follow your '
             'nose.'],
            note='Five stops. Listen for the one thing the '
                 'street does not have.'),
      fig_cap='The shape of the walk, before you hear it.',
      script=[('Jonas', 'Come with me — ten minutes for the whole street.'),
              ('Amal', 'Ten minutes for a whole street?'),
              ('Jonas', 'It is a small street. Small, and very full.'),
              ('Jonas', 'Here is the corner. There is the shop.'),
              ('Jonas', 'You know Mei already.'),
              ('Amal', 'Best shop in the city.'),
              ('Jonas', 'Next to it there is a little '
               'market. Tuesdays and Saturdays.'),
              ('Amal', 'I can see the boxes from my '
               'window.'),
              ('Jonas', 'Across the street there is a '
               'park. Small, one tree, two seats.'),
              ('Amal', 'And the two cafes?'),
              ('Jonas', 'There — and there. The small one '
               'is the good one.'),
              ('Amal', 'Why is the small one always the '
               'good one?'),
              ('Jonas', 'One of the city’s rules. Now — '
               'what is missing? Look hard.'),
              ('Amal', 'Hmm. There is no bank.'),
              ('Jonas', 'There is no bank.'),
              ('Jonas', 'The nearest is two stops away, by the big market.'),
              ('Amal', 'Very good to know before I need it one day.'),
              ('Jonas', 'That is why I say it. A true map '
               'shows the holes.'),
              ('Amal', 'And the best thing on the '
               'street?'),
              ('Jonas', 'Round the corner. Close your '
               'eyes. Breathe.'),
              ('Amal', 'Bread. Fresh bread!'),
              ('Jonas', 'The bakery. From six in the morning.'),
              ('Jonas', 'The bread will wake you, every day.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the street '
                 'does not have.',
          how='Use the stop-by-stop figure. Decide, then '
              'listen.',
          example='The street has no   a) shop   b) bank   c) '
                  'park.   Answer: b',
          bank=['the corner', 'across the street', 'the '
                'hole', 'round the corner'],
          bank_head='The stops of the walk',
          pics=['door', 'cup', 'cross', 'star'],
          pairs=[('The market is on   a) Sundays   b) '
                  'Tuesdays and Saturdays   c) every '
                  'day', 'b'),
                 ('The park has   a) one tree   b) a lake   c) three gates', 'a'),
                 ('The nearest bank is   a) next door   b) '
                  'two stops away   c) in another '
                  'city', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='It is a small street. Small and '
                       'full.',
               pairs=[('Next to it there is a little '
                       '____________.', 'market'),
                      ('Across the street there is a '
                       '____________.', 'park'),
                      ('The small one is the ____________ '
                       'one.', 'good'),
                      ('There is no ____________.', 'bank'),
                      ('A true map shows the '
                       '____________.', 'holes'),
                      ('The bread will ____________ you, every day.', 'wake')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the street like?  (small and '
                       'full)',
               pairs=[('What is the street like?',
                       'small and full'),
                      ('When is the little market open?',
                       'Tuesdays and Saturdays'),
                      ('What is the hole in the map?',
                       'there is no bank — the nearest is '
                       'two stops away'),
                      ('Why does Jonas say the missing '
                       'thing?',
                       'a true map shows the holes'),
                      ('What is the best thing, and how do '
                       'you find it?',
                       'the bakery — follow your '
                       'nose')])),
 dict(title='Why you say the holes', genre='friendly '
            'coaching',
      what='Mrs Devi telling Amal how to describe the flat to '
           'guests — the good, and the missing',
      speakers=['Mrs Devi', 'Amal Haddad'],
      conv_lines=[('L', 'When you show a flat, show it '
                        'true.'),
                  ('R', 'The good and the missing.'),
                  ('L', 'There is good light; there is no '
                        'lift. Both sentences.'),
                  ('R', 'And the guest trusts both.'),
                  ('L', 'A map with no holes is a '
                        'drawing, not a map.'),
                  ('R', 'And nobody walks on a '
                        'drawing.')],
      conv_cap='Show it true: the good and the missing, in '
               'the same breath.',
      fig=F.mini_table('SHOWING A PLACE TRUE',
            ['Say', 'Why'],
            [['there is good light all morning', 'the good, '
              'named exactly'],
             ['there is no lift', 'the missing, said before '
              'they find it'],
             ['the hot water is slow on Sundays', 'the '
              'small truth that builds big trust'],
             ['the bedroom is the quiet side', 'the good '
              'again — true maps have both'],
             ['ask me anything', 'the open door at the '
              'end']],
            highlight=[1]),
      fig_cap='Five lines of a true showing. The missing '
              'thing comes from you, not from their '
              'surprise.',
      script=[('Amal', 'Mrs Devi, my cousin visits next month.'),
              ('Amal', 'How do I tell her about the flat?'),
              ('Mrs Devi', 'Show it true. That is the '
               'whole rule.'),
              ('Amal', 'True meaning — everything?'),
              ('Mrs Devi', 'The good and the missing. '
               'Both, in the same breath.'),
              ('Mrs Devi', 'There is good light all '
               'morning. There is no lift. One breath.'),
              ('Amal', 'The lift sentence is hard to '
               'say.'),
              ('Mrs Devi', 'Harder for her to learn it on the stairs.'),
              ('Mrs Devi', 'With two heavy bags, on day one.'),
              ('Amal', 'True.'),
              ('Mrs Devi', 'I have let these flats for thirty years.'),
              ('Mrs Devi', 'The missing things always come out.'),
              ('Mrs Devi', 'The only question is who says '
               'them — you, or the surprise.'),
              ('Amal', 'And when I say them first?'),
              ('Mrs Devi', 'Then she trusts the good '
               'things too. That is the trade.'),
              ('Amal', 'A map with no holes…'),
              ('Mrs Devi', 'Is a drawing. Pretty, and no '
               'use to walk on.'),
              ('Amal', 'So: good light, no lift, slow hot '
               'water on Sundays.'),
              ('Mrs Devi', 'And the quiet bedroom, and the market under the window.'),
              ('Mrs Devi', 'Say it all.'),
              ('Mrs Devi', 'She is coming to your home, not to a picture of it.'),
              ('Amal', 'Show it true.'),
              ('Mrs Devi', 'And end with: ask me anything.'),
              ('Mrs Devi', 'The door stays open, and so does the trust.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose who should say '
                 'the missing things.',
          how='Use the showing-true table. Decide, then '
              'listen.',
          example='The missing things should come from   a) '
                  'the surprise   b) you   c) nobody.   '
                  'Answer: b',
          bank=['the good', 'the missing', 'the small '
                'truth', 'the open door'],
          bank_head='The lines of a true showing',
          pics=['star', 'cross', 'drop', 'door'],
          pairs=[('Mrs Devi has let flats for   a) three '
                  'years   b) thirty years   c) a '
                  'year', 'b'),
                 ('The missing things   a) stay hidden   b) '
                  'always come out   c) do not matter', 'b'),
                 ('A map with no holes is   a) perfect   b) '
                  'a drawing   c) rare', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Show it true. That is the whole '
                       'rule.',
               pairs=[('The good and the missing. Both, in '
                       'the same ____________.', 'breath'),
                      ('Harder for her to learn it with two '
                       'heavy ____________, on the '
                       'stairs.', 'bags'),
                      ('The missing things always come '
                       '____________.', 'out'),
                      ('The only question is who says them '
                       '— you, or the ____________.', 'surprise'),
                      ('Then she trusts the ____________ '
                       'things too.', 'good'),
                      ('She is coming to your '
                       '____________, not to a picture of '
                       'it.', 'home')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What is the whole rule?  (show it '
                       'true)',
               pairs=[('What is the whole rule?',
                       'show it true — the good and the '
                       'missing'),
                      ('Why say the lift sentence '
                       'yourself?',
                       'better from you than from the '
                       'surprise on the stairs'),
                      ('What is the trade?',
                       'say the missing first, and the '
                       'good is trusted too'),
                      ('What is a map with no holes?',
                       'a drawing — pretty, and no use to '
                       'walk on'),
                      ('What line ends the showing?',
                       'ask me anything')])),
 dict(title='The street I grew up on', genre='told '
            'experience',
      what='Sofia remembering her first street, back home in another country, and what made it a world',
      speakers=['Sofia Marchetti', 'Amal Haddad'],
      conv_lines=[('L', 'My street had seven houses and '
                        'one hundred stories.'),
                  ('R', 'Tell me one.'),
                  ('L', 'There was a fig tree on the '
                        'corner. The whole street ate '
                        'from it.'),
                  ('R', 'And what was missing?'),
                  ('L', 'Money, mostly. We never noticed. '
                        'The street was full.'),
                  ('R', 'Full streets are not about '
                        'money.')],
      conv_cap='A small street, remembered whole — the tree, '
               'the stories, the missing money.',
      fig=F.contrast('TWO WAYS TO REMEMBER A STREET',
            'THE LIST', ['Seven houses.',
                         'One shop.',
                         'A tree.',
                         'Nothing special.'],
            'THE WORLD', ['Seven houses, and every door '
                          'open in summer.',
                          'One shop that wrote your '
                          'name in a book when money '
                          'was short.',
                          'A fig tree the whole street '
                          'ate from.',
                          'Nothing missing that '
                          'mattered.'],
            'the same street, counted', 'the same street, '
            'lived'),
      fig_cap='The same seven houses, told twice. Places '
              'become worlds when the people stay in the '
              'telling.',
      script=[('Amal', 'Sofia, what was your street like '
               '— at home, growing up?'),
              ('Sofia', 'Small. Seven houses, one little shop, and one old tree.'),
              ('Amal', 'That sounds like a list.'),
              ('Sofia', 'Then let me say it again, '
               'properly.'),
              ('Sofia', 'There were seven houses, and in '
               'summer every door stood open.'),
              ('Amal', 'Every door?'),
              ('Sofia', 'You could walk in anywhere at six, and leave full.'),
              ('Sofia', 'There was one shop.'),
              ('Sofia', 'When money was short, your name went in his book.'),
              ('Amal', 'A book of names.'),
              ('Sofia', 'And nobody’s name stayed in it past the first of the month.'),
              ('Sofia', 'That was the street’s pride.'),
              ('Sofia', 'And there was a fig tree on the corner.'),
              ('Sofia', 'The whole street ate from it.'),
              ('Sofia', 'Nobody planted it; nobody owned it.'),
              ('Amal', 'And what was missing?'),
              ('Sofia', 'Money. A bus. Hot water in '
               'winter, some years.'),
              ('Amal', 'That is a lot of holes.'),
              ('Sofia', 'We never noticed. The street was full.'),
              ('Sofia', 'Full streets are not about money.'),
              ('Amal', 'What are they about?'),
              ('Sofia', 'Open doors. A book of names. A '
               'tree nobody owns.'),
              ('Amal', 'And now, here?'),
              ('Sofia', 'Here I look for the same things.'),
              ('Sofia', 'A street is a street. People are what make it a world.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what made the '
                 'street full.',
          how='Look at the two-ways figure. Decide, then '
              'listen.',
          example='The street was full of   a) money   b) '
                  'people and stories   c) shops.   Answer: '
                  'b',
          bank=['the doors', 'the shop', 'the tree', 'the '
                'holes'],
          bank_head='The four parts of the street',
          pics=['door', 'basket', 'star', 'cross'],
          pairs=[('The street had   a) seven houses   b) '
                  'seventy houses   c) seven shops', 'a'),
                 ('The old man wrote names   a) on the door '
                  '  b) in a book   c) nowhere', 'b'),
                 ('The fig tree belonged to   a) the shop   '
                  'b) nobody   c) the city', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Small. Seven houses, one shop, one '
                       'tree.',
               pairs=[('…and in summer every door stood '
                       '____________.', 'open'),
                      ('You could walk in anywhere at six, and leave ____________.', 'full'),
                      ('…when money was '
                       '____________.', 'short'),
                      ('That was the street’s '
                       '____________.', 'pride'),
                      ('Nobody planted it; nobody '
                       '____________ it.', 'owned'),
                      ('People make it a '
                       '____________.', 'world')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What were the street’s three things?  '
                       '(seven houses, one shop, one tree)',
               pairs=[('What happened to doors in summer?',
                       'every door stood open — walk in at six, leave full'),
                      ('What was the book of names?',
                       'the shop’s book, for when money '
                       'was short'),
                      ('What was the street’s pride?',
                       'no name stayed in the book past '
                       'the first of the month'),
                      ('What was missing, and did it '
                       'matter?',
                       'money, a bus, hot water — and they '
                       'never noticed'),
                      ('What makes a street a world?',
                       'people — open doors, a book of '
                       'names, a tree nobody owns')])),
],

speaking=[
 dict(title='The street, drawn from your words', genre=
      'scripted model',
      rubric='Describe a street so well that your partner can '
             'draw it.',
      how='Work in pairs. Read the model twice. Then describe '
          'your own street — your partner draws, then shows '
          'you the drawing.',
      model=[('You', 'There is a shop on the corner, by the '
              'lights.'),
             ('You', 'Next to it there is a little '
              'market.'),
             ('You', 'Across the street there are two '
              'cafes.'),
             ('Partner', '(drawing) And a bank?'),
             ('You', 'There is no bank — leave a hole '
              'there.'),
             ('Partner', 'Done. Check my street against '
              'yours.')],
      conv=['Amal Haddad', 'Jonas Weber'],
      conv_lines=[('L', 'There is a shop on the corner, '
                        'by the lights.'),
                  ('R', 'Drawn. What is next to it?'),
                  ('L', 'A little market. Tuesdays and '
                        'Saturdays.'),
                  ('R', 'If my drawing is wrong, your '
                        'words were smoke.')],
      frame=[['Change this', 'To this'],
             ['the shop and cafes', 'your own street’s '
              'things'],
             ['the bank', 'your street’s real hole'],
             ['the corner', 'your street’s real corners'],
             ['two cafes', 'your real numbers']],
      fig=F.phrase_box('THE STREET, IN FIVE LINES', [
          ('One thing', ['There is a shop on the '
                         'corner.']),
          ('Counted', ['There are two cafes.']),
          ('The hole', ['There is no bank.']),
          ('Placed', ['Across the street there is a '
                      'park.']),
          ('The view', ['From my window you can see the '
                        'market.'])]),
      fig_cap='A whole street in five spoken lines, hole '
              'included.',
      checklist=['every line counted or placed something',
                 'the hole was drawn too: there is no …',
                 'the drawing matched the words',
                 'no line said “stuff” or “somewhere”']),
 dict(title='The shrug, mapped', genre='register shift',
      rubric='A partner shrugs; you map.',
      how='Your partner reads the shrug column from the '
          'grammar figure. You answer each line with a map '
          'line. Then swap.',
      model=[('Partner', 'It is a normal street.'),
             ('You', 'There is a shop, a bakery and a bus '
              'stop on it.'),
             ('Partner', 'A bank? Maybe. Somewhere.'),
             ('You', 'There is no bank — the nearest is two '
              'stops away.'),
             ('Partner', 'You will see it yourself.'),
             ('You', 'From the corner you can see the '
              'market and the lights.')],
      frame=[['Change this', 'To this'],
             ['normal', 'the things, named'],
             ['stuff', 'the things, counted'],
             ['maybe', 'there is, or there is no'],
             ['somewhere', 'a place: corner, across, '
              'round']],
      fig=F.contrast('THE SAME STREET, TWO VOICES',
            'SHRUG', ['it is normal',
                      'stuff and things',
                      'maybe, somewhere'],
            'MAP', ['there is a shop on the corner',
                    'there are two cafes',
                    'there is no bank'],
            'nothing can be walked from this', 'a stranger '
            'walks it from your words'),
      fig_cap='Shrugs cannot be walked. Maps can. The '
              'difference is there is, there are, there is '
              'no.',
      checklist=['every shrug got a map answer',
                 'there is no appeared at least once',
                 'every answer placed or counted',
                 'the voice stayed warm at speed']),
 dict(title='Showing the flat', genre='role-play with a '
            'task',
      rubric='Show a guest the flat — true: the good and the '
             'missing in the same breath.',
      how='Student A is the guest, with two real questions. '
          'Student B shows the flat from a card. One missing '
          'thing must come from the shower, not the '
          'surprise. Then swap.',
      model=[('You', 'Come in — I will show you the '
              'flat.'),
             ('You', 'This is the kitchen. From the window '
              'you can see the market.'),
             ('Guest', 'And the quiet side?'),
             ('You', 'The bedroom — there. And one thing: '
              'there is no lift.'),
             ('Guest', 'Good to know with these bags.'),
             ('You', 'That is why I say it. Ask me '
              'anything.')],
      conv=['Amal Haddad', 'Mrs Devi'],
      conv_lines=[('L', 'There is good light all '
                        'morning.'),
                  ('R', 'And the missing thing?'),
                  ('L', 'There is no lift. I say it '
                        'first.'),
                  ('R', 'Then I trust the light '
                        'too.')],
      cards=[dict(who='Flat card 1', brief='Two rooms. '
                  'Good: morning light, the market under '
                  'the window, a quiet bedroom. Missing: '
                  'no lift, and the hot water is slow on '
                  'Sundays. Show it true, missing things '
                  'first from you.'),
             dict(who='Flat card 2', brief='One big room. '
                  'Good: the whole street from the window, '
                  'a new kitchen. Missing: there is no '
                  'washing machine — the wash shop is '
                  'round the corner. Offer the round-the-'
                  'corner fix with the hole.')],
      fig=F.step_sequence('SHOWING A PLACE TRUE',
            ['Open the door: come in — I will show you.',
             'The good, named exactly: the light, the '
             'view, the quiet.',
             'The missing, from you: there is no …',
             'The fix, if one exists: … but round the '
             'corner there is …',
             'The open door: ask me anything.'],
            stop_points=[2],
            note='The marked step is the true one: the hole '
                 'comes from you, not from their '
                 'surprise.'),
      fig_cap='Five moves of a true showing. The hole said '
              'first makes the good believable.',
      checklist=['the good was named exactly, not just '
                 '“nice”',
                 'the missing came from you, early',
                 'a fix came with the hole where one existed',
                 'the showing ended with the open '
                 'door']),
],

reading=[
 dict(title='Why the missing thing belongs on the map',
      genre='textbook extract',
      fig=F.mini_table('WHAT EACH MAP LINE DOES',
            ['Line', 'What it does'],
            [['there is a shop', 'puts one thing in the '
              'world'],
             ['there are two cafes', 'counts what is worth '
              'counting'],
             ['there is no bank', 'saves a stranger a '
              'wasted walk'],
             ['across the street, round the corner',

              'joins the things into a street'],
             ['you can see … from …', 'gives the map '
              'eyes']],
            highlight=[2]),
      fig_cap='Five lines, one job: a stranger can walk your '
              'street from your words.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which line saves a stranger a wasted '
                      'walk?',
                      'Which lines join things into a '
                      'street?']),
      text=[
       'Ask a person about their street and you usually '
       'get a shrug. It is normal. There are shops and '
       'things. The shrug is friendly, and it is empty: '
       'nobody can do anything with it. The street is worth better, and so is the person asking.',
       'The map voice is built from three small shapes. '
       'There is puts one thing into the world: there '
       'is a shop on the corner. There are counts: '
       'there are two cafes. And there is no — the '
       'shape people forget — marks the holes: there is '
       'no bank on our street.',
       'Why say the holes? Because the holes are '
       'exactly what a stranger needs most. Nobody is '
       'surprised to find a shop. People are surprised '
       '— late, carrying bags, in the rain — to find '
       'no bank, no lift, no Sunday bus. Every hole '
       'you name saves somebody a wasted walk. The '
       'missing thing is not bad news about your '
       'street. It is the most useful line on the '
       'map.',
       'Then the places join the things together. On '
       'the corner. Next to it. Across the street. '
       'Round the corner. Four small place-phrases, '
       'and your list becomes a street a stranger '
       'could walk. Add one more gift — you can see '
       'the market from the kitchen window — and the '
       'map has eyes.',
       'There is a test for all of this, and it is a '
       'kind one: the drawing test. Describe your '
       'street to a friend and let them draw it. '
       'Where the drawing goes wrong, your words were smoke. Where it goes right — the shop on its '
       'corner, the hole where the bank is not — your '
       'words were a map.',
       'So describe places the way you would want '
       'them described to you: things named, things '
       'counted, holes marked, places joined. It is six sentences. It is also, for the '
       'person listening, the difference between '
       'visiting a street and being lost on one.'],
      source=('Existential there-constructions and place '
              'phrases are the standard toolkit for '
              'describing locations in English.',
              'Common usage, described for learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What do you usually get?  (a shrug — '
                       'friendly, and empty)',
               pairs=[('What is the shrug?',
                       'friendly, and empty — nobody can '
                       'do anything with it'),
                      ('What are the three small shapes?',
                       'there is, there are, there is '
                       'no'),
                      ('Why say the holes?',
                       'every hole named saves somebody a '
                       'wasted walk'),
                      ('What joins the things into a '
                       'street?',
                       'the place-phrases: corner, next '
                       'to, across, round'),
                      ('What is the drawing test?',
                       'a friend draws your street from '
                       'your words'),
                      ('Where the drawing goes wrong?',
                       'your words were smoke')])},
      post=dict(kind='short', rubric='Why is it built this '
                                     'way? Answer in a few '
                                     'words.',
               example='Why is the missing thing the most '
                       'useful line?  (people are surprised '
                       'by holes, not by shops)',
               pairs=[('Why is the missing thing the most '
                       'useful line?',
                       'people are surprised by holes, not '
                       'by shops'),
                      ('What turns a list into a street?',
                       'the place-phrases joining the '
                       'things'),
                      ('What gives the map eyes?',
                       'you can see … from …'),
                      ('What is the kind test of a '
                       'description?',
                       'the drawing test')])),
 dict(title='Two flats, shown to one guest', genre=
      'annotated scene',
      fig=F.contrast('THE SAME GUEST, TWO SHOWINGS',
            'FLAT ONE', ['“It is all great. You will '
                         'love it.”',
                         'The lift is not mentioned.',
                         'Day one: five flights, two '
                         'bags, surprise.',
                         'Now every “great” is '
                         'checked twice.'],
            'FLAT TWO', ['“Good light; no lift. I say '
                         'it first.”',
                         'The slow Sunday water comes '
                         'with a laugh.',
                         'Day one: no surprises at '
                         'all.',
                         'Every good thing believed, '
                         'because the holes came '
                         'first.'],
            'the surprise tells the missing things', 'the '
            'host tells the missing things'),
      fig_cap='The same guest, two showings. Who says the '
              'holes decides who is trusted.',
      pre=dict(rubric='Look at the two showings. Find three '
                      'things.',
               how='Twenty seconds. You will read about '
                   'each one next.',
               items=['what flat one never mentions',
                      'what comes with a laugh at flat '
                      'two',
                      'what happens to “great” after a '
                      'surprise']),
      text=[
       'Here is one guest — a cousin, two heavy bags, '
       'a long journey — arriving at two flats. Both flats are good. The '
       'difference is one sentence, said or unsaid, '
       'and it decides the whole visit.',
       'At flat one, the host shows only the good. It '
       'is all great — the light, the street, you '
       'will love it. Nothing said is false. One '
       'thing is missing: the lift. There is none. '
       'The cousin learns this on day one, on the '
       'stairs, five flights up, a bag in each hand. '
       'Something small breaks anyway: from now on, every great gets '
       'checked twice. Is the quiet side really quiet? '
       'The surprise follows every sentence after it.',
       'At flat two, the host follows Mrs Devi’s '
       'rule: show it true. There is good light all '
       'morning — and there is no lift; I say it '
       'before the stairs do. The slow Sunday hot '
       'water comes with a laugh and a plan: Sunday '
       'is for the long breakfast anyway. The '
       'cousin climbs the same five flights.  And nothing breaks, '
       'because nothing surprised her — the host '
       'got to every hole first.',
       'Watch what the truth buys at flat two. '
       'Not just an easy day — trust. When this host '
       'says the bedroom is the quiet side, it is just true, because the same voice said no '
       'lift an hour ago. The guest’s trust is not cut into checked and unchecked sentences. '
       'It is one piece, and it covers the whole '
       'flat.',
       'The rule travels far past flats. Any '
       'place, any plan, any week you describe to '
       'another person has its holes — the missing '
       'bus, the closed Monday, the slow Sunday '
       'water. Say them first, with their fixes '
       'where fixes exist, and every good thing '
       'you say afterwards stands on solid ground.',
       'One sentence. There is no lift. It costs a '
       'breath at the door, and it buys the whole '
       'visit.'],
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What is missing at flat one’s '
                       'showing?  (the lift sentence)',
               pairs=[('What breaks at flat one, and '
                       'when?',
                       'trust — on the stairs, day one, '
                       'five flights up'),
                      ('What follows every sentence after '
                       'a surprise?',
                       'checking — every great gets '
                       'checked twice'),
                      ('What is Mrs Devi’s rule, used at '
                       'flat two?',
                       'show it true — the hole before '
                       'the stairs say it'),
                      ('What does the honesty buy?',
                       'belief — one piece of trust '
                       'covering the whole flat'),
                      ('Where does the rule travel?',
                       'any place, plan or week you '
                       'describe'),
                      ('What does the lift sentence '
                       'cost and buy?',
                       'a breath at the door; the whole '
                       'visit')])},
      post=dict(kind='short', rubric='What is missing? Write '
                                     'what flat two does '
                                     'instead.',
               example='“It is all great.”  (there is good '
                       'light — and there is no lift)',
               pairs=[('“It is all great.”',
                       'there is good light — and there '
                       'is no lift'),
                      ('The lift is not mentioned.',
                       'the host says the hole before the '
                       'stairs do'),
                      ('The surprise on day one.',
                       'no surprises — every hole came '
                       'from the host'),
                      ('Every “great” checked twice.',
                       'every good thing believed, '
                       'first time')])),
 dict(title='Streets around the world', genre='explainer',
      fig=F.step_sequence('WHAT STREETS SHARE, EVERYWHERE',
            ['Every street has a corner that matters more '
             'than the others.',
             'Every street has one shop that is more than '
             'a shop.',
             'Every street has holes — and locals carry '
             'the map of them.',
             'Every street has a sound, a smell and an '
             'hour when it is most itself.',
             'A newcomer learns a street by walking it '
             'at three different hours.'],
            note='Five things true on every street on '
                 'earth. The last one is the homework.'),
      fig_cap='Streets differ everywhere and rhyme '
              'everywhere. The rhymes are the newcomer’s '
              'handles.',
      pre=dict(rubric='Before you read: one minute with '
                      'your partner.',
               how='Answer in your own words. Then read, '
                   'and compare with streets in your own '
                   'country.',
               items=['What did the best street you know '
                      'have that others did not?',
                      'What hour is a street most '
                      'itself?'],),
      text=[
       'Streets wear different clothes in different '
       'countries. In one city they are wide and '
       'straight, and the shops stand back behind '
       'glass. In another they are narrow and loud, '
       'and the shop spills onto the pavement in '
       'boxes of fruit. In a third the street is '
       'quiet all day and lives only in the evening, '
       'when the chairs come out and the doors '
       'open.',
       'But under the clothes, streets rhyme. Every '
       'street has a corner that matters more than '
       'the others — where the lights are, where '
       'people wait, where news changes hands. Every '
       'street has one shop that is more than a '
       'shop: the place that keeps a second key, '
       'takes in a parcel, writes a name in a book '
       'when money is short. Learn which shop that '
       'is, and you have learned the street’s '
       'heart.',
       'Every street has its holes, and the locals '
       'carry the map of them without thinking: no '
       'bank here, no bus on Sundays, no chemist '
       'past six. A newcomer finds the holes the '
       'hard way — unless somebody says them out '
       'loud, which is why the there-is-no sentence '
       'is a gift in any language.',
       'And every street has a body: a sound, a '
       'smell, an hour. The bread smell at six. The school noise at three. A street at eight in the '
       'morning and the same street at nine at '
       'night are two different places wearing one '
       'name.',
       'So here is the newcomer’s homework, good '
       'in every country: walk your street at '
       'three different hours. Morning, afternoon, '
       'evening. Count what there is. Note what '
       'there is not. Find the corner that '
       'matters and the shop that is more than a '
       'shop. By the third walk, you will greet '
       'somebody by name — and the street will '
       'have started, quietly, to be yours.',
       'A street is never only its things. But '
       'its things, named and counted and walked, '
       'are the door you enter it by.'],
      source=('Neighbourhood orientation advice of this '
              'kind is standard in settling-in and '
              'integration guidance worldwide.',
              'General practice, described for '
              'learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What do streets do under the '
                       'clothes?  (rhyme)',
               pairs=[('What do streets wear?',
                       'different clothes in different '
                       'countries'),
                      ('What does every street have, '
                       'everywhere?',
                       'a corner that matters, a shop '
                       'that is more than a shop, holes, '
                       'and a body'),
                      ('What do locals carry without '
                       'thinking?',
                       'the map of the holes'),
                      ('Why is there-is-no a gift?',
                       'it saves the newcomer the '
                       'hard-way finding'),
                      ('What is the newcomer’s '
                       'homework?',
                       'walk the street at three '
                       'different hours'),
                      ('What happens by the third '
                       'walk?',
                       'you greet somebody by name, and '
                       'the street starts to be '
                       'yours')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the three-hours homework in your '
              'own words.',
          example='Streets are the same everywhere.  —  '
                  'false: they rhyme, under different '
                  'clothes',
          bank=['the corner', 'the shop', 'the holes',

                'the hours'],
          bank_head='The four rhymes of the reading',
          pics=['door', 'basket', 'cross', 'clock'],
          pairs=[('Every street has one corner that '
                  'matters most.', 'true'),
                 ('The special shop is special because '
                  'it is big.',
                  'false — because it keeps keys, '
                  'parcels and names'),
                 ('Locals have to think hard to '
                  'remember the holes.',
                  'false — they carry the map without '
                  'thinking'),
                 ('A street is the same place at eight '
                  'and at nine at night.',
                  'false — two places wearing one '
                  'name'),
                 ('By the third walk you may greet '
                  'somebody by name.', 'true')])),
],

writing=[
 dict(title='The street, written down', genre='description',
      rubric='Write the six lines that draw your street for '
             'a person who has never seen it.',
      how='Things named and counted, one hole marked, places '
          'joined, and one line of view.',
      fig=F.form_annotated('THE STREET, LINE BY LINE', 'SIX '
            'LINES',
            [('One thing', 'there is a shop on the '
              'corner'),
             ('Counted', 'there are two cafes — the small '
              'one is the good one'),
             ('The hole', 'there is no bank; the nearest '
              'is two stops away'),
             ('Joined', 'next to the shop there is a '
              'little market'),
             ('Across', 'across the street there is a '
              'park with one tree'),
             ('The view', 'from my window you can see '
              'the whole corner')],
            callouts=[(2, 'the hole, with its fix'),
                      (5, 'the map gets eyes')]),
      fig_cap='Six lines that a stranger could walk. The '
              'hole line is the gift.',
      model=['There is a shop on the corner, by the '
             'lights.',
             'There are two cafes — the small one is the '
             'good one.',
             'There is no bank; the nearest is two stops '
             'away.',
             'Next to the shop there is a little market.',
             'Across the street there is a park with one '
             'tree.',
             'From my window you can see the whole '
             'corner.'],
      scaffold=['One thing, placed', 'Things, counted',

                'The hole, with its fix', 'Two joining '
                'lines', 'The view line'],
      checklist=['every line counted or placed',
                 'one hole was marked, with its fix',
                 'two place-phrases joined the things',
                 'the last line gave the map eyes']),
 dict(title='The guest note', genre='note',
      rubric='Write the note that waits for a guest in your '
             'flat.',
      how='Five short lines: welcome, where things are, the '
          'missing thing, the small truth, and the open '
          'door.',
      fig=F.contrast('TWO GUEST NOTES',
            'THE THIN NOTE', ['Welcome!',
                              'Make yourself at '
                              'home.'],
            'THE TRUE NOTE', ['Welcome — the keys live '
                              'in the hall bowl.',
                              'Tea and coffee: the '
                              'shelf over the '
                              'kettle.',
                              'There is no lift — '
                              'sorry about the '
                              'stairs!',
                              'Anything at all: knock '
                              'at number five.'],
            'kind, and no help at seven a.m.', 'kind, and '
            'useful all week'),
      fig_cap='Both notes are kind. Only one answers the '
              'seven a.m. questions.',
      model=['Welcome! The keys live in the hall, in the '
             'bowl.',
             'Tea and coffee are on the shelf over the '
             'kettle.',
             'There is no lift — sorry about the '
             'stairs.',
             'The hot water is slow on Sundays. It wakes '
             'up by nine.',
             'Anything at all: knock at number five.'],
      scaffold=['The welcome and the keys', 'Where the '
                'first things are', 'The missing thing',

                'The small truth', 'The open door'],
      checklist=['a guest could survive a morning on it',
                 'the missing thing was in it, kindly',
                 'one small truth built the big trust',
                 'the open door ended it']),
 dict(title='The window lines', genre='pocket lines',
      rubric='Write three view lines: what you can see from '
             'three windows you know.',
      how='Real windows in your own week — home, work, a bus. Each line: from …, you can see …',
      fig=F.mini_table('THE POCKET LINES',
            ['Window', 'The line'],
            [['the kitchen', 'from the kitchen window you '
              'can see the market'],
             ['the bus', 'from the top of the nine bus '
              'you can see the river'],
             ['the stairs', 'from the third floor you '
              'can see the whole street'],
             ['the rule under them', 'a view named is a '
              'place kept']],
            highlight=[3]),
      fig_cap='Three windows, three lines. This is how a '
              'city gets written down — view by view.',
      model=['From the kitchen window you can see the '
             'market boxes.',
             'From the top of the nine bus you can see '
             'the river bridge.',
             'From the stairs on the third floor you can '
             'see the whole street.'],
      scaffold=['A window at home', 'A window that moves',

                'A window that surprised you'],
      checklist=['each line used from … you can see …',
                 'each view held one exact thing',
                 'the three windows were three different '
                 'places',
                 'you could point at each one '
                 'tomorrow']),
],

review_intro='Five activities, one for each skill. None of '
             'them repeats a task you have already done: the '
             'terms are the same, the sentences are new. Do '
             'them in order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The map, rebuilt',
   kind='order', rubric='Put the five map moves in the order '
                        'the reading taught them.',
   how='Then say why the hole comes before the joining.',
   example='There is a shop on the corner.  —  1',
   bank=['one thing', 'counted', 'the hole', 'joined', 'the '
         'eyes'],
   bank_head='The five moves these lines belong to',
   pics=['house', 'cup', 'cross', 'star'],
   pairs=[('There is a shop on the corner.', '1'),
          ('There are two cafes.', '2'),
          ('There is no bank.', '3'),
          ('Next to it there is a little market.', '4'),
          ('From my window you can see it all.', '5')],
   fig=F.step_sequence('THE MAP, IN ORDER',
     ['One thing.', 'Counted.', 'The hole.', 'Joined.',
      'The eyes.'],
     stop_points=[2],
     note='The marked move is the hole — the line '
          'strangers need most.'),
   fig_cap='Five moves, once they are in the right '
           'order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle '
                         'a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='Sofia’s street had   a) seven houses   b) '
           'seventeen   c) seventy.   Answer: a',
   bank=['the doors', 'the book', 'the tree', 'the now'],
   bank_head='The four small things to listen for this '
             'time',
   pics=['door', 'book', 'star', 'clock'],
   pairs=[('In summer you could leave any house   a) full   b) tired   c) late', 'a'),
          ('Names left the book by   a) the first of the '
           'month   b) new year   c) never', 'a'),
          ('The fig tree was planted by   a) the shop   b) '
           'nobody   c) the city', 'b'),
          ('Here and now, Sofia looks for   a) money   b) '
           'the same things   c) bigger streets', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the feeling', 'what the summer doors meant'],
      ['the poverty', 'when names left the book'],
      ['the moral', 'who planted the tree']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The three-hours report',
   rubric='Report one street at three hours: morning, '
          'afternoon, evening.',
   how='Use a street in your own town. One minute per hour: what '
       'there is, what there is not, what you can see and '
       'smell. Your partner notes one difference per hour.',
   model=[('You', 'At seven, there is bread in the air '
           'and nobody on the benches.'),
          ('You', 'At three, there are children '
           'everywhere, and the cafes are full.'),
          ('You', 'At nine at night, the chairs are out. '
           'There is no hurry anywhere.'),
          ('Partner', 'Three streets, one name.'),
          ('You', 'Exactly — and the morning one is '
           'mine.')],
   checklist=['each hour got there is and there is no',
              'each hour had one smell, sound or sight',
              'the partner caught three differences',
              'one hour was named as yours'],
   fig=F.conversation('ONE STREET, THREE HOURS',
     dict(name='You', role='reporting the hours', skin='4',
          hair='black', style='tied', tunic='teal'),
     dict(name='Your partner', role='noting the '
          'differences', skin='1', hair='grey',
          style='short', tunic='sand'),
     [('L', 'At seven, there is bread in the air.'),
      ('R', 'And at three?'),
      ('L', 'Children everywhere. The cafes are '
            'full.'),
      ('R', 'Two streets already, one name.')],
     note='A street at different hours is different '
          'places wearing one name — report all '
          'three.'),
   fig_cap='The three-hours report: the reading’s homework, '
           'spoken.'),
 dict(skill='writing', title='The one-line fix',
   rubric='Write the one line that marks a hole and hands '
          'over its fix.',
   how='A real hole in your own street or building. One sentence: there is no … — but/and …',
   model=['There is no lift — but the stairs are good '
          'ones, and I carry bags for neighbours.'],
   scaffold=['The hole: there is no …', 'The fix or the '
             'kindness after the dash'],
   checklist=['the hole was said plainly',
              'the fix rode in the same sentence',
              'it stayed one sentence',
              'you could say it at your own front '
              'door'],
   fig=F.mini_table('THE ONE-LINE FIX',
     ['Part', 'Why it is there'],
     [['there is no …', 'the truth, first'],
      ['the dash', 'the turn from hole to help'],
      ['the fix', 'what makes the hole small']],
     highlight=[0]),
   fig_cap='One line, two halves: the truth, then the '
           'help.'),
 dict(skill='reading', title='Map or shrug?',
   kind='sort', rubric='Sort the lines: write M for a map '
                       'line and S for a shrug.',
   columns=('M', 'S'),
   how='The test: could a stranger use it? Then turn two '
       'shrugs into maps.',
   example='There is no bank on this street.  —  M',
   bank=['counted and placed', 'no number, no place',

         'marks a hole', 'waves a hand'],
   bank_head='What makes each line map or shrug',
   pics=['book', 'cross', 'tick', 'speech'],
   pairs=[('There is no bank on this street.', 'M'),
          ('It is a normal street.', 'S'),
          ('There are two cafes; the small one is '
           'good.', 'M'),
          ('There is stuff around.', 'S'),
          ('The bakery is round the corner.', 'M'),
          ('You will find things, probably.', 'S')],
   fig=F.contrast('MAP AND SHRUG',
     'MAP', ['there is a shop on the corner',
             'there is no bank',
             'round the corner, one minute'],
     'SHRUG', ['it is normal',
               'stuff around',
               'probably, somewhere'],
     'a stranger could walk it', 'nobody could walk '
     'it'),
   fig_cap='Maps can be walked; shrugs cannot. Sort them '
           'fast, every time.'),
],

fluency=dict(
  title='The street and the flat, three times',
  rubric='Describe your street and your flat out loud, with '
         'three different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same description '
      'every time. Nothing new goes in.',
  content=['There is a shop on the corner, by the lights.',
           'There are two cafes — the small one is the good '
           'one.',
           'There is no bank; the nearest is two stops '
           'away.',
           'Across the street there is a park with one '
           'tree.',
           'The flat is small, but the light is good.',
           'From the kitchen window you can see the '
           'market.'],
  words=['the street', 'the flat', 'the corner', 'the '
         'window', 'to stand', 'to see', 'to miss', 'to '
         'show'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can draw a street and a flat in words: things '
        'named and counted, holes marked with there is no, '
        'places joined, and a view that gives the map '
        'eyes.',
  ask='Which line fell out first when you spoke faster — '
      'and what does a stranger lose when that line goes?',
  icons=['door', 'house', 'cross', 'cup']),

cases_intro='Three short cases from real streets and flats. '
            'Each one can be answered in more than one way. '
            'Work in threes. Say what you would do, and give '
            'a reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='The flat you must describe honestly',
  situation=['Your cousin is choosing between your sofa and '
             'an expensive room near the station. She asks: '
             'what is your place really like? You want her '
             'to come — and your flat has real holes: no '
             'lift, thin walls, slow Sunday water.',
             'Selling it too hard wins the visit and loses '
             'the week.'],
  who=['Amal Haddad'],
  facts=['She will live with every hole for seven days.',
         'The holes said first make the good believable.',
         'Every hole has a fix or a kind word, if you look for it.',
         'A guest who chose with open eyes complains about '
         'nothing.'],
  question='How do you describe a flat you love, holes and '
           'all?',
  questions=['What happens on day two if you sell too '
             'hard?',
             'Which hole needs saying most, and why that '
             'one?',
             'How does a fix ride along with each hole?'],
  words=['the flat', 'to show', 'to miss', 'the window'],
  language=[('The true showing', ['There is good light, '
                                  'and the market is '
                                  'under the window.',
                                  'There is no lift — '
                                  'five flights, I carry '
                                  'bags.']),
            ('The free choice', ['Now you know it all — '
                                 'sofa or station?',
                                 'Either way, breakfast '
                                 'is at mine.'])],
  how='In threes. Five minutes. One person plays the '
      'cousin, who asks one hard follow-up question.',
  point='You can describe a place you love truthfully — '
        'each hole with its fix, the good named exactly — '
        'and let the guest choose with open eyes, which is '
        'what makes the week good.',
  ask='Say the two-breath version: one good line, one hole '
      'line, and the free choice.',
  note='Nothing is wrong with the flat. The case is about '
       'wanting something for somebody and still telling '
       'them the truth.',
  icons=['house', 'cross', 'tick', 'star']),
 dict(tier='C', title='The street with a problem in it',
  situation=['A colleague is looking at a flat on a street '
             'you know well — and the street has a real '
             'problem: loud until two at night, every '
             'weekend. She loves the flat and asks you, '
             'eyes shining: you know that street, right?',
             'Her happiness is real. So is the noise.'],
  who=['Amal Haddad'],
  facts=['She asked you because you know. Knowing and not '
         'saying is a kind of lie.',
         'One missing fact can cost her a year of bad '
         'sleep.',
         'The truth can be given without giving '
         'orders.',
         'How she weighs the noise is hers to decide — '
         'nights matter differently to different '
         'people.'],
  question='How do you tell a happy person the hole in '
           'their plan?',
  questions=['Why is silence here not kindness?',
             'How do you say the noise without saying '
             '“don’t take it”?',
             'What questions help her weigh it for '
             'herself?'],
  words=['the street', 'to miss', 'to see', 'the '
         'corner'],
  language=[('The true line', ['I do know it — lovely '
                               'street, and loud until '
                               'two on weekends.',
                               'The flats at the far end '
                               'are quieter.']),
            ('Handing back the choice', ['How are you '
                                         'with noise at '
                                         'night?',
                                         'Go and stand there late on a Saturday night — then decide.'])],
  how='In threes. Five minutes. The colleague is happy, and a little ready to argue; the truth must land softly.',
  point='You can put a hole on somebody’s map without '
        'drawing their route: say the noise plainly, say '
        'the quieter end, ask how nights matter to her — '
        'and let the late-Saturday test decide.',
  ask='Say the true line and the handing-back question, in '
      'that order.',
  note='The case is not about the street. It is about what you must give a person who asks “you know it, '
       'right?” — which is the map, not the decision.',
  icons=['door', 'cross', 'balance', 'speech']),
 dict(tier='C', title='The window that looks into another',
  situation=['Your kitchen window looks straight into the sitting room of the people next door, a few steps away. '
             'You see them; they see you. Nobody has said '
             'anything, ever. Lately it feels like a small '
             'silent question every evening.',
             'Curtains would solve it and might hurt it. Words might fix it and might make it '
             'strange.'],
  who=['Amal Haddad', 'Jonas Weber'],
  facts=['They chose no curtains either, all these '
         'years.',
         'A small wave is also a sentence.',
         'Some silences are comfortable and some are '
         'waiting.',
         'The windows are not going anywhere.'],
  question='What do you do about a window that is also a '
           'question?',
  questions=['What might their no-curtains already be '
             'saying?',
             'What is the smallest move that answers the '
             'question?',
             'When would words beat the wave — and what '
             'words?'],
  words=['the window', 'to see', 'the flat', 'to show'],
  language=[('The smallest move', ['One evening: a small '
                                   'wave, and back to '
                                   'the cooking.',
                                   'The answer comes '
                                   'tomorrow, at the '
                                   'same window.']),
            ('If words, these', ['We share a view, I '
                                 'think. I am Amal.',
                                 'Said once, from the '
                                 'street, with '
                                 'bread.'])],
  how='In threes. Five minutes. Play it twice: once the '
      'wave works, once it must become words.',
  point='You can answer a silent window with the smallest '
        'true sentence — a wave — and let it grow at '
        'window speed; words come later, short and once, '
        'with bread.',
  ask='Describe the wave exactly: when, how big, and what '
      'you do straight after.',
  note='The case has no problem in it yet — only a '
       'question hanging in the air. Some of '
       'neighbouring is answering those before they '
       'become problems.',
  icons=['house', 'person', 'star', 'tick']),
],

end_fig_title='THE STREET AND THE FLAT, IN ONE PICTURE',
end_fig_steps=['One thing, placed: there is a shop on the '
               'corner.',
               'Things, counted: there are two cafes — the '
               'small one is the good one.',
               'The hole, marked: there is no bank; the '
               'nearest is two stops away.',
               'The map, joined: next to, across the '
               'street, round the corner.',
               'The eyes: from my window you can see the '
               'market.',
               'The rule under it all: show it true — a '
               'map with no holes is a drawing.'],
end_fig_note='Six lines. If you only remember one, remember '
             'there is no — the line a stranger needs '
             'most.',
end_fig_cap='The whole of Unit 3 on one page.',

p1_recap=['You have met the five map lines, and the one '
          'people forget: there is no.',
          'You have met the idea under it all: a true map '
          'shows the holes.'],
p1_ask='Which of the three warm-up questions was hardest '
       'to answer in English?',
p1_icons=['door', 'house', 'cross', 'cup'],
p2_recap=['Eight terms you can now use: the street, the '
          'flat, the corner, the window, to stand, to '
          'see, to miss, to show.',
          'Ten sentences that draw a street and a flat '
          'for a stranger.'],
p2_ask='Which three of the eight terms would you need to '
       'describe the room you are in now?',
p3_recap=['You have gone from knowing a term when you see '
          'it to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at '
       'the page.',
p4_recap=['There is for one; there are for many; there is '
          'no for the holes.',
          'The question turns it round: is there a market '
          'near here?'],
p4_ask='Describe this room in three sentences: one there '
       'is, one there are, one there is no.',
p10_recap=['You can draw a street and a flat that a '
           'stranger could walk.',
           'You can write the street lines, the guest '
           'note, and the window lines.',
           'Unit 4 turns to the people on the street — '
           'and the small talk that opens them.'],
p10_ask='Describe your street to the person next to you, '
        'with one hole and one view in it.',
)

for _i, _pt in enumerate([
    'You now know a whole street from one walk — and why '
    'the missing bank was part of the tour.',
    'You now know the showing rule: the good and the '
    'missing, in the same breath.',
    'You now know what makes a street a world: open '
    'doors, a book of names, a tree nobody owns.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What are the five stops, and '\
                           'which one is a hole?'
U['listening'][1]['ask'] = 'Who should say the missing '\
                           'things, and why?'
U['listening'][2]['ask'] = 'What was missing on Sofia’s '\
                           'street — and why did nobody '\
                           'notice?'

for _i, _pt in enumerate([
    'You can describe a street so well that a stranger '
    'could draw it.',
    'You can turn any shrug into a map.',
    'You can show a flat true: the good named, the holes '
    'first, the door open.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The missing thing is the most useful line on the '
    'map.',
    'Who says the holes decides who is trusted.',
    'Streets rhyme everywhere: the corner, the shop, the '
    'holes, the hours.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The street lines can be walked by a stranger.',
    'The guest note answers the seven a.m. questions.',
    'The window lines write a city down, view by '
    'view.']):
    U['writing'][_i]['point'] = _pt
