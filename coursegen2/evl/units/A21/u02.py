# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=2,
level='A2.1',
allow=['queue', 'coin', 'coins', 'basket', 'baskets', 'bare', 'loaf', 'loaves'],
title='In the Shop',
strap='CEFR A2.1  ·  Grammar: can I have …?, could you …?, '
      'please  ·  The first shop, the first money, and the small '
      'words that make both easy',
threads={'domain': ['the till', 'the price', 'the change'],
         'function': ['asking for a thing', 'asking for help',
                      'paying, and checking the change']},
can_do=['ask for a thing in a shop: can I have …, please?',
        'ask for help softly: could you …?',
        'ask the price, and understand the answer',
        'pay, take the change, and check it without fear',
        'describe a thing when I do not know its name'],
recycles='Unit 1’s greetings and names. The hello you learned '
         'opens the shop; the name you kept makes it yours.',
prepares='Unit 6, where the shop does not have the thing, and '
         'Unit 8, where the asking words order a meal.',

warm=['Think of your first time buying something in another '
      'language. What was easy, and what was frightening?',
      'Please and thank you are small words. What do they buy — and what does it cost when they are missing?',
      'You do not know the word for the thing you need. What '
      'can you do with the words you do have?'],
warm_fig=F.mini_table('THE SHOP VISIT, STEP BY STEP',
    ['Step', 'What you say'],
    [['the hello', 'good morning — the Unit 1 greeting'],
     ['the ask', 'can I have two of these, please?'],
     ['the price', 'how much is that?'],
     ['the paying', 'here you are. — and the change comes '
      'back'],
     ['the thanks', 'thank you. see you, Mei.']],
    highlight=[1]),
warm_fig_cap='Five steps. The ask is the heart of it: can I '
             'have, and a please at the end.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE SHOP',
    [('the till', 'desk'), ('the price', 'coin'),
     ('the change', 'coin'), ('the bag', 'basket'),
     ('to pay', 'send')], cols=5,
    note='Five words. You will buy a whole basket with them by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of a shop visit: the '
             'hello, the ask, the price, the paying, and the '
             'thanks.',

preview_intro='Everything in this unit uses these eight terms '
              'and these ten sentences. Read this page first. '
              'Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 2',
set_fig_cap='The eight terms you will be able to use by the end '
            'of this unit.',
set=[
 dict(term='the till', pos='noun', thread='domain',
      definition='the place in the shop where you pay',
      example='Bring your basket to the till, please.',
      collocation='at the till  ·  the till queue', recycle=[6, 8]),
 dict(term='the price', pos='noun', thread='domain',
      definition='how much a thing costs',
      example='The price is on the small label.',
      collocation='a good price  ·  ask the price', recycle=[6, 10]),
 dict(term='the change', pos='noun', thread='domain',
      definition='the money you get back when you pay too much',
      example='Here is your change — two coins.',
      collocation='your change  ·  check the change', recycle=[8, 10]),
 dict(term='the bag', pos='noun', thread='domain',
      definition='what carries the shopping home',
      example='Do you need a bag, or do you have one?',
      collocation='a bag, please  ·  in the bag', recycle=[6, 9]),
 dict(term='to pay', pos='verb', thread='function',
      definition='to give money for a thing',
      example='Can I pay with my card?',
      collocation='pay at the till  ·  pay by card', recycle=[8, 10]),
 dict(term='to cost', pos='verb', thread='function',
      definition='to have a price — said of the thing',
      example='The bread costs two fifty today.',
      collocation='it costs …  ·  how much does it '
                  'cost?', recycle=[6, 10]),
 dict(term='to ask for', pos='verb', thread='function',
      definition='to say what you want, politely',
      example='Ask for the fresh one — Mei keeps it behind.',
      collocation='ask for help  ·  ask for a bag', recycle=[6, 8]),
 dict(term='to look for', pos='verb', thread='function',
      definition='to try to find a thing',
      example='I am looking for rice — the small, round '
              'kind.',
      collocation='look for the label  ·  what are you '
                  'looking for?', recycle=[6, 9]),
],
set_note='Eight terms. Say each one out loud twice before you '
         'go on.',
receptive=[
 dict(term='how much', definition='the question for a price',
      example='How much is the bread today?'),
 dict(term='here you are', definition='the words for handing '
      'a thing over',
      example='Here you are — and here is your change.'),
 dict(term='anything else?', definition='the till question: is '
      'that all?',
      example='Anything else? — No, that is all, thank you.'),
 dict(term='that is all', definition='the answer that closes '
      'the basket',
      example='That is all, thank you.'),
 dict(term='by card', definition='paying with the small '
      'plastic card',
      example='Can I pay by card? — Of course.'),
 dict(term='in cash', definition='paying with notes and '
      'coins',
      example='In cash today, please.'),
 dict(term='the label', definition='the small paper with the '
      'price on it',
      example='The price is on the label, under the shelf.'),
 dict(term='the shelf', definition='where the things stand in '
      'the shop',
      example='The rice is on the bottom shelf.'),
 dict(term='the kind', definition='the sort of thing: this '
      'kind, that kind',
      example='Which kind do you want — the soft or the '
              'dark?'),
 dict(term='behind the counter', definition='where the '
      'shopkeeper stands, and the good bread hides',
      example='The fresh loaves are behind the counter.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a whole shop visit, '
               'from the door to the change.',
phrases=[
 ('Asking for a thing',
  ['Can I have two of these, please?',
   'Can I have a bag as well?']),
 ('Asking for help',
  ['Could you help me? I am looking for rice.',
   'Could you say that again, more slowly?']),
 ('The price and the paying',
  ['How much is that? — Two fifty, please.',
   'Can I pay by card?']),
 ('The hand-over and the thanks',
  ['Here you are. — And here is your change.',
   'That is all, thank you. See you, Mei.']),
],
phrase_note='Can I have asks for things; could you asks for '
            'help. The please is not extra — it is the part '
            'that makes the sentence yours to say all day.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the shop-visit table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the till', 'the place where you pay'),
         ('the price', 'how much a thing costs'),
         ('the change', 'the money that comes back'),
         ('to cost', 'to have a price — said of the thing'),
         ('to ask for', 'to say what you want, politely'),
         ('to look for', 'to try to find a thing')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is '
                         'used once.',
      example='Bring your basket to the till, please.',
      how='The eight terms are on the preview page.',
      pairs=[('Bring your basket to the ____________, '
              'please.', 'till'),
             ('The ____________ is on the small '
              'label.', 'price'),
             ('Here is your ____________ — two '
              'coins.', 'change'),
             ('Do you need a ____________, or do you have '
              'one?', 'bag'),
             ('Can I ____________ with my card?', 'pay'),
             ('The bread ____________s two fifty '
              'today.', 'cost'),
             ('____________ ____________ the fresh one — Mei '
              'keeps it behind.', 'Ask for'),
             ('I am ____________ ____________ rice — the '
              'small, round kind.', 'looking for')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the '
             'one that does not, and say why.',
      how='Say your reason out loud. More than one reason can '
          'be right.',
      example='the till / the price / the change / to pay  —  '
              'to pay is a verb, the others are nouns',
      bank=['a thing in the shop', 'something you do', 'money '
            'words', 'asking words'],
      bank_head='The four groups these words fall into',
      pics=['desk', 'send', 'coin', 'speech'],
      pairs=[('the till / the price / the change / to '
              'pay', 'to pay'),
             ('to cost / to ask for / to look for / the '
              'bag', 'the bag'),
             ('the price / the change / in cash / the '
              'shelf', 'the shelf'),
             ('can I have / could you / please / the '
              'till', 'the till'),
             ('pay / cost / ask / bag', 'bag')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='at the till',
      how='These are the words that live together. Learn them '
          'in pairs.',
      pairs=[('at the ____________', 'till'),
             ('ask the ____________', 'price'),
             ('check the ____________', 'change'),
             ('pay by ____________', 'card'),
             ('____________ for help', 'ask'),
             ('on the bottom ____________', 'shelf')]),
 dict(kind='short', rubric='Say these out loud to your '
                           'partner. Then write them.',
      example='Ask for two.  (Can I have two of these, '
              'please?)',
      how='Use the sentences from the preview page. Then ask '
          'for three things people buy in your own town, with '
          'a please in every ask.',
      pairs=[('Ask for two.',
              'Can I have two of these, please?'),
             ('Ask for help.',
              'Could you help me? I am looking for '
              'rice.'),
             ('Ask the price.',
              'How much is that?'),
             ('Ask about the card.',
              'Can I pay by card?'),
             ('Hand the money over.',
              'Here you are.'),
             ('Close the visit.',
              'That is all, thank you. See you, '
              'Mei.')]),
],

g_point='can I have …?, could you …?, and the please',
g_source='the shop sentences on the preview page',
g_rule=['Things take can I have: can I have two, please?',
        'Help takes could you: could you help me?',
        'Could is can in soft shoes — same ask, gentler '
        'sound.',
        'The please sits at the end, after a small pause.',
        'The answer hands it back: here you are.'],
g_mnemonic_title='FOUR SHAPES OF THE ASK',
g_mnemonic=[('can I have …?', 'the thing you want',
             'Can I have two of these, please?', 'basket'),
            ('could you …?', 'the help you need',
             'Could you help me find the rice?', 'person'),
            ('how much …?', 'the price, asked',
             'How much is the bread today?', 'coin'),
            ('here you are', 'the hand-over, both ways',
             'Here you are — and your change.', 'send')],
g_mnemonic_cap='The thing, the help, the price, and the '
               'hand-over: four shapes buy anything in any '
               'shop.',
g_mnemonic_note='If you only learn one thing, learn the pair: '
                'can I have for things, could you for help — '
                'and a please on both.',
g_fig=('TWO WAYS TO ASK', 'THE BARE ASK',
       ['Bread.',
        'Two.',
        'How much.',
        '(coins on the counter)'],
       'THE DRESSED ASK',
       ['Can I have a loaf, please?',
        'Two of these as well, please.',
        'How much is that?',
        'Here you are — thank you, Mei.'],
       'the words arrive with no clothes on', 'the same words, '
       'dressed, and the shop warms up'),
g_fig_cap='The same shopping, two ways. The dressed ask costs '
          'three small words and buys the whole mood.',
g_tasks=[
 dict(kind='gap', rubric='Write can I have, could you, or how '
                         'much.',
      example='____________ a loaf, please?  →  Can I have',
      pairs=[('____________ a loaf, please?', 'Can I have'),
             ('____________ help me? I am looking for '
              'rice.', 'Could you'),
             ('____________ is the bread today?', 'How much'),
             ('____________ two of these as well?', 'Can I '
              'have'),
             ('____________ say that again, more '
              'slowly?', 'Could you'),
             ('____________ does the big one cost?', 'How '
              'much')]),
 dict(kind='short', rubric='Rewrite each bare ask as a dressed '
                           'one.',
      example='Bread.  →  Can I have a loaf, please?',
      pairs=[('Bread.',
              'Can I have a loaf, please?'),
             ('Two.',
              'Can I have two of these, please?'),
             ('How much.',
              'How much is that, please?'),
             ('Bag.',
              'Can I have a bag as well, please?'),
             ('Say again.',
              'Could you say that again, more slowly?'),
             ('Where rice.',
              'Could you help me? I am looking for '
              'rice.')]),
 dict(kind='short', rubric='Answer from the shop-visit table '
                           'at the start of this unit.',
      example='What comes first?  (the hello — the Unit 1 '
              'greeting)',
      pairs=[('What comes first?', 'the hello — the Unit 1 '
              'greeting'),
             ('What is the heart of the visit?', 'the ask: '
              'can I have, with a please'),
             ('How do you ask the price?', 'how much is '
              'that?'),
             ('What comes back after the paying?', 'the '
              'change'),
             ('What closes the visit?', 'the thanks, and a '
              'name: see you, Mei'),
             ('Where does the please sit?', 'at the end, '
              'after a small pause')]),
 dict(kind='gap', rubric='Find what is wrong in each line and '
                         'write the right word.',
      example='Can I have help me?  →  Could you',
      pairs=[('Can I have help me?', 'Could you'),
             ('Could you a loaf, please?', 'Can I have'),
             ('How many is the bread?', 'much'),
             ('I am looking the rice.', 'looking for'),
             ('The bread cost two fifty today.', 'costs'),
             ('Here you is.', 'are')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you '
             'listen, then the task after. The transcripts are '
             'at the back of this book, but do not read them '
             'first.',
listening=[
 dict(title='A basket at the till', genre='street exchange',
      what='Amal buying her first real shopping at Mei’s '
           'shop, from the hello to the change',
      speakers=['Mei Chen', 'Amal Haddad'],
      conv_lines=[('L', 'Good morning, Amal. Settling '
                        'in?'),
                  ('R', 'Slowly. Can I have two of these, '
                        'please?'),
                  ('L', 'Two. Anything else?'),
                  ('R', 'A bag as well, please. How much '
                        'is that?'),
                  ('L', 'Three twenty. — And here is your '
                        'change.'),
                  ('R', 'Thank you, Mei. See you.')],
      conv_note='Six turns: the greeting, the ask, the '
                'price, the change, the thanks.',
      conv_cap='A whole first shopping, with all five steps '
               'in it.',
      fig=F.step_sequence('THE VISIT, MOVE BY MOVE',
            ['The hello, with the name from Unit 1.',
             'The ask: can I have …, please?',
             'The price: how much is that?',
             'The paying, and the change, checked.',
             'The thanks, and the goodbye with a name.'],
            note='Five moves. Listen for what Amal checks '
                 'before she leaves.'),
      fig_cap='The shape of the visit, before you hear it.',
      script=[('Mei', 'Good morning, Amal. Settling in?'),
              ('Amal', 'Slowly. The boxes are nearly '
               'gone.'),
              ('Mei', 'Good. What can I get you?'),
              ('Amal', 'Can I have two of these, '
               'please?'),
              ('Mei', 'Two. They are good today — made this morning.'),
              ('Amal', 'And I am looking for rice. The '
               'small, round kind.'),
              ('Mei', 'Bottom shelf, behind you. The blue '
               'bag.'),
              ('Mei', 'Do you cook rice the quick way '
               'or the slow way?'),
              ('Amal', 'The slow way. My mother would '
               'allow nothing else.'),
              ('Mei', 'Then take the blue bag. The quick '
               'kind is a sad thing.'),
              ('Amal', 'One more good reason to love this little shop.'),
              ('Amal', 'Found it. That is all, I think.'),
              ('Mei', 'Anything else? Tea? We have the '
               'good one in.'),
              ('Amal', 'Not today. How much is that?'),
              ('Mei', 'Three twenty, all together.'),
              ('Amal', 'Can I pay by card?'),
              ('Mei', 'Of course. — There. And a bag?'),
              ('Amal', 'A bag as well, please.'),
              ('Amal', 'Sorry — I will bring my own next '
               'time.'),
              ('Mei', 'Everyone says that. Some even do '
               'it.'),
              ('Amal', 'Then I will be one of the some.'),
              ('Mei', 'Here you are. Bread on top, rice '
               'under.'),
              ('Amal', 'Thank you, Mei. See you '
               'tomorrow.'),
              ('Mei', 'See you, Amal. Tell Jonas his '
               'order is in.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what Amal cannot '
                 'find alone.',
          how='Use the move-by-move figure. Decide, then '
              'listen.',
          example='Amal is looking for   a) bread   b) rice   '
                  'c) tea.   Answer: b',
          bank=['the hello', 'the ask', 'the price', 'the '
                'goodbye'],
          bank_head='The moves of the visit',
          pics=['speech', 'basket', 'coin', 'door'],
          pairs=[('The bread was made   a) yesterday   b) this morning   c) last week', 'b'),
                 ('The rice is on   a) the top shelf   b) '
                  'the bottom shelf   c) the counter', 'b'),
                 ('Amal pays   a) in cash   b) by card   c) '
                  'tomorrow', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Good morning, Amal. Settling in?',
               pairs=[('Can I have two of these, '
                       '____________?', 'please'),
                      ('The small, round '
                       '____________.', 'kind'),
                      ('Bottom shelf, behind you. The blue '
                       '____________.', 'bag'),
                      ('Three ____________, all '
                       'together.', 'twenty'),
                      ('Bread on top, rice '
                       '____________.', 'under'),
                      ('Tell Jonas his ____________ is '
                       'in.', 'order')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does Amal ask for first?  (two '
                       'of the loaves)',
               pairs=[('What does Amal ask for first?',
                       'two of the loaves, with a please'),
                      ('How does she ask about the rice?',
                       'I am looking for rice — the small, '
                       'round kind'),
                      ('What does Mei offer that Amal does '
                       'not take?',
                       'the good tea'),
                      ('How does Amal pay?',
                       'by card'),
                      ('What makes the goodbye warm?',
                       'the names — thank you, Mei; see '
                       'you, Amal')])),
 dict(title='Why the please does the work', genre='friendly '
            'coaching',
      what='Mei telling Amal what the till teaches about '
           'asking — from both sides of the counter',
      speakers=['Mei Chen', 'Amal Haddad'],
      conv_lines=[('L', 'The please is not extra. It is '
                        'the ask’s clothes.'),
                  ('R', 'And a bare ask feels cold.'),
                  ('L', 'Cold, or like an order. Nobody '
                        'likes orders.'),
                  ('R', 'So: can I have, could you, '
                        'please.'),
                  ('L', 'And the thank you after. Small '
                        'words, long life.'),
                  ('R', 'Cheap to say, dear to miss.')],
      conv_cap='The small words, seen from behind the till.',
      fig=F.mini_table('WHAT THE SMALL WORDS DO',
            ['Word', 'What it does'],
            [['please', 'turns an order into an ask'],
             ['could you', 'makes the help easy to give'],
             ['thank you', 'pays the helper in full'],
             ['sorry', 'opens a hard sentence softly'],
             ['the name', 'turns a till into a '
              'person']],
            highlight=[0]),
      fig_cap='Five small words. The please is the one the '
              'till hears first — or misses first.',
      script=[('Amal', 'Mei, can I ask you a shop question?'),
              ('Amal', 'From your side of the till, I mean.'),
              ('Mei', 'My favourite kind. Ask.'),
              ('Amal', 'Does the please really matter? It '
               'is such a small word.'),
              ('Mei', 'Stand here one morning and you '
               'will not ask that.'),
              ('Mei', 'The please is not extra. It is the '
               'ask’s clothes.'),
              ('Amal', 'And a bare ask feels—'),
              ('Mei', 'Like an order. Bread. Two. As if I '
               'were a machine.'),
              ('Amal', 'But some people are just in a '
               'hurry.'),
              ('Mei', 'The please takes half a second. '
               'Hurry is not the reason.'),
              ('Mei', 'And here is the thing: the word is '
               'for the asker too.'),
              ('Amal', 'For the asker? How?'),
              ('Mei', 'A person who says please all day '
               'has an easy day.'),
              ('Mei', 'Doors open. People look up.'),
              ('Mei', 'The shop warms around them, all '
               'day long.'),
              ('Amal', 'And the thank you?'),
              ('Mei', 'The thank you pays the helper. Not the till — the helper.'),
              ('Mei', 'We remember who pays.'),
              ('Amal', 'So the small words are not small '
               'at all.'),
              ('Mei', 'Cheap to say, dear to miss. That '
               'is their whole secret.'),
              ('Amal', 'Can I have the good tea after '
               'all, please?'),
              ('Mei', 'See? The shop just warmed up. '
               'Here you are.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose who the please '
                 'is for.',
          how='Use the small-words table. Decide, then '
              'listen.',
          example='The please is for   a) the till   b) the '
                  'asker too   c) nobody.   Answer: b',
          bank=['please', 'could you', 'thank you', 'the '
                'name'],
          bank_head='The small words of the till',
          pics=['speech', 'person', 'star', 'badge'],
          pairs=[('A bare ask feels like   a) a joke   b) an '
                  'order   c) a song', 'b'),
                 ('The please takes   a) half a second   b) '
                  'a minute   c) too long', 'a'),
                 ('The thank you pays   a) the till   b) '
                  'the helper   c) the shop', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='My favourite kind. Ask.',
               pairs=[('The please is not extra. It is the '
                       'ask’s ____________.', 'clothes'),
                      ('Bread. Two. As if I were a '
                       '____________.', 'machine'),
                      ('The please takes half a '
                       '____________.', 'second'),
                      ('A person who says please all day '
                       'has an easy ____________.', 'day'),
                      ('We ____________ who pays.', 'remember'),
                      ('Cheap to say, ____________ to '
                       'miss.', 'dear')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the please, in Mei’s words?  '
                       '(the ask’s clothes)',
               pairs=[('What is the please, in Mei’s '
                       'words?',
                       'the ask’s clothes'),
                      ('What does a bare ask sound like?',
                       'an order — as if the person were a '
                       'machine'),
                      ('Why is hurry not an excuse?',
                       'the please takes half a second'),
                      ('How is the please for the asker '
                       'too?',
                       'their day goes easy — doors open, '
                       'the shop warms'),
                      ('What is the small words’ whole '
                       'secret?',
                       'cheap to say, dear to miss')])),
 dict(title='The thing with no name', genre='told experience',
      what='Sofia telling Amal how she learned to shop before '
           'she had the words, in her own first year',
      speakers=['Sofia Marchetti', 'Amal Haddad'],
      conv_lines=[('L', 'My first year here, I knew maybe '
                        'two hundred words.'),
                  ('R', 'And the shops have ten thousand '
                        'things.'),
                  ('L', 'So I described. The thing for '
                        'rain. The fruit like a small '
                        'orange.'),
                  ('R', 'And people understood?'),
                  ('L', 'People love a good puzzle. They '
                        'finished my sentences.'),
                  ('R', 'So the missing word is not a '
                        'wall.')],
      conv_cap='Shopping without the word: describe, and let '
               'them finish.',
      fig=F.contrast('THE MISSING WORD, TWO WAYS',
            'THE WALL', ['You do not know the word.',
                         'You say nothing.',
                         'You leave without the '
                         'thing.',
                         'The word stays unknown.'],
            'THE BRIDGE', ['You do not know the word.',
                           'You describe: the thing '
                           'for …, the kind like …',
                           'They name it: ah — an '
                           'umbrella!',
                           'You say it back, and now '
                           'it is yours.'],
            'the missing word ends the visit', 'the missing '
            'word starts a small game'),
      fig_cap='The same missing word, two ways. The bridge '
              'buys the thing and the word.',
      script=[('Amal', 'Sofia, were you born here? Your '
               'English is so quick.'),
              ('Sofia', 'Quick now. My first year, I knew '
               'maybe two hundred words.'),
              ('Amal', 'How did you shop with two '
               'hundred words?'),
              ('Sofia', 'Badly, at first. I stood at the shelves and just looked.'),
              ('Sofia', 'Then an old shopkeeper taught me '
               'the secret. Describe it.'),
              ('Amal', 'Describe it?'),
              ('Sofia', 'I needed an umbrella. No word for it.'),
              ('Sofia', 'So I said: the thing for rain, over the head.'),
              ('Amal', 'And he understood?'),
              ('Sofia', 'He laughed, and went to the back.'),
              ('Sofia', 'Then he said it slowly: umbrella. Three times.'),
              ('Sofia', 'I said it back three times. It '
               'has been mine ever since.'),
              ('Amal', 'So the describing buys two '
               'things.'),
              ('Sofia', 'The thing and the word. Always '
               'both.'),
              ('Sofia', 'The fruit like a small '
               'orange.'),
              ('Sofia', 'The soft cheese for bread. The small pot for tea.'),
              ('Amal', 'A tea pot!'),
              ('Sofia', 'See? You finished it. People love finishing.'),
              ('Sofia', 'It makes them the clever one, and you the brave one.'),
              ('Amal', 'Brave?'),
              ('Sofia', 'A person shopping in their third language is brave every day.'),
              ('Sofia', 'The shops know it, mostly.'),
              ('Amal', 'The thing for rain, over the '
               'head.'),
              ('Sofia', 'And now you will never be without an umbrella, or a sentence.'),
              ('Sofia', 'Both keep you dry.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the '
                 'describing buys.',
          how='Look at the two-ways figure. Decide, then '
              'listen.',
          example='Describing buys   a) the thing   b) the '
                  'word   c) both.   Answer: c',
          bank=['the first year', 'the secret', 'the '
                'umbrella', 'the finishing'],
          bank_head='The four parts of the story',
          pics=['calendar', 'book', 'umbrella', 'person'],
          pairs=[('In her first year Sofia knew   a) two '
                  'thousand   b) two hundred   c) twenty '
                  'words', 'b'),
                 ('The secret came from   a) a teacher   b) '
                  'an old shopkeeper   c) a book', 'b'),
                 ('The shopkeeper said the word   a) once   '
                  'b) three times   c) in writing', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Quick now. My first year, I knew '
                       'maybe two hundred words.',
               pairs=[('I stood in front of shelves like a '
                       '____________.', 'statue'),
                      ('So I said: the thing for '
                       '____________, over the head.', 'rain'),
                      ('I said it back three times. It has '
                       'been ____________ ever '
                       'since.', 'mine'),
                      ('The thing and the word. Always '
                       '____________.', 'both'),
                      ('It makes them the clever one, and '
                       'you the ____________ one.', 'brave'),
                      ('Both keep you ____________.', 'dry')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What was Sofia’s trick?  (describe '
                       'the thing)',
               pairs=[('What was the secret, and who taught '
                       'it?',
                       'describe it — an old shopkeeper'),
                      ('How did she ask for the umbrella?',
                       'the thing for rain, over the '
                       'head'),
                      ('What does the describing buy?',
                       'the thing and the word — always '
                       'both'),
                      ('Why do people love finishing?',
                       'it makes them the clever one, and '
                       'you the brave one'),
                      ('Who is brave every day?',
                       'a person shopping in their third '
                       'language')])),
],

speaking=[
 dict(title='The visit, run whole', genre='scripted model',
      rubric='Run a whole shop visit: hello, ask, price, '
             'paying, thanks.',
      how='Work in pairs. Read the model twice. Then close '
          'the book and run it with things people buy in '
          'your own town.',
      model=[('You', 'Good morning. Can I have two of '
              'these, please?'),
             ('Shopkeeper', 'Two. Anything else?'),
             ('You', 'A bag as well, please. How much is '
              'that?'),
             ('Shopkeeper', 'Three twenty. — Here you '
              'are.'),
             ('You', 'And here is your change — no, '
              'mine. Sorry!'),
             ('You', 'Thank you. See you.')],
      conv=['Amal Haddad', 'Mei Chen'],
      conv_lines=[('L', 'Can I have two of these, '
                        'please?'),
                  ('R', 'Two. Anything else?'),
                  ('L', 'That is all. How much is '
                        'that?'),
                  ('R', 'Three twenty. Here you '
                        'are.')],
      frame=[['Change this', 'To this'],
             ['two of these', 'your own shopping'],
             ['three twenty', 'your own price'],
             ['the bag', 'your own extra ask'],
             ['see you', 'a goodbye with a name']],
      fig=F.phrase_box('THE VISIT, IN FIVE LINES', [
          ('Hello', ['Good morning, Mei.']),
          ('The ask', ['Can I have two of these, '
                       'please?']),
          ('The price', ['How much is that?']),
          ('The paying', ['Here you are. — And your '
                          'change.']),
          ('The thanks', ['Thank you. See you.'])]),
      fig_cap='A whole visit in five spoken lines, with a '
              'please where it belongs.',
      checklist=['the hello came first, with a name if you '
                 'know it',
                 'every ask wore its please',
                 'the price was asked, not guessed',
                 'the thanks closed the visit']),
 dict(title='The bare ask, dressed', genre='register shift',
      rubric='A partner says the bare asks; you dress each '
             'one.',
      how='Your partner reads the bare column from the '
          'grammar figure. You say the dressed partner. Then '
          'swap.',
      model=[('Partner', 'Bread.'),
             ('You', 'Can I have a loaf, please?'),
             ('Partner', 'Two.'),
             ('You', 'Two of these as well, please.'),
             ('Partner', 'How much.'),
             ('You', 'How much is that, please?')],
      frame=[['Change this', 'To this'],
             ['one bare word', 'can I have …, please'],
             ['an order', 'an ask'],
             ['silence at the end', 'a thank you'],
             ['no name', 'the name, when you know it']],
      fig=F.contrast('THE SAME WORDS, TWO VOICES',
            'BARE', ['Bread.',
                     'Two.',
                     'How much.'],
            'DRESSED', ['Can I have a loaf, please?',
                        'Two of these as well, please.',
                        'How much is that?'],
            'orders, given to a machine', 'asks, given to a '
            'person'),
      fig_cap='Every bare ask has a dressed partner, and the clothes are three small words.',
      checklist=['every bare ask got dressed',
                 'can I have carried the things',
                 'could you carried the help',
                 'the voice stayed warm at speed']),
 dict(title='Shopping from the cards', genre='role-play with '
            'a task',
      rubric='Buy what the card says — including one thing '
             'you have no word for.',
      how='Student A shops from a card; one item on it is '
          'drawn, not written. Student B keeps the shop. The missing word must be described, not shown with the hands. Then '
          'swap.',
      model=[('You', 'Good morning. Can I have some '
              'apples, please?'),
             ('Shopkeeper', 'Of course. Anything else?'),
             ('You', 'Yes — I am looking for … the thing '
              'for rain, over the head.'),
             ('Shopkeeper', 'An umbrella!'),
             ('You', 'An umbrella. Can I have the small '
              'one, please?'),
             ('Shopkeeper', 'Here you are. Good word, '
              'well bought.')],
      conv=['Amal Haddad', 'Mei Chen'],
      conv_lines=[('L', 'I am looking for the soft '
                        'cheese for bread.'),
                  ('R', 'The spreading one? Second '
                        'shelf.'),
                  ('L', 'The spreading one — thank '
                        'you.'),
                  ('R', 'Two new words in one basket. '
                        'Good shopping.')],
      cards=[dict(who='Shopping card 1', brief='Buy: bread, two apples, and the drawn thing — a tea pot. Describe it without the word: the small pot for tea. Say the word back when '
                  'it comes, twice.'),
             dict(who='Shopping card 2', brief='Buy: tea, rice, and the drawn thing — a small lamp. '
                  'Describe it: the small light for the '
                  'hand, for the dark. Ask the price of '
                  'everything before you pay.')],
      fig=F.step_sequence('WHEN THE WORD IS MISSING',
            ['Do not stop. Open with: I am looking for …',
             'Describe the job: the thing for …',
             'Describe the look: the kind like …',
             'Let them finish — they love finishing.',
             'Say the new word back, twice. Now it is '
             'yours.'],
            stop_points=[0],
            note='The marked step is the brave one: the '
                 'sentence starts before the word is '
                 'found.'),
      fig_cap='Five moves when the word is missing. The '
              'describing buys the thing and the word.',
      checklist=['every ask wore its please',
                 'the missing word was described, not shown with the hands',
                 'the new word was said back twice',
                 'the price was asked before the '
                 'paying']),
],

reading=[
 dict(title='The grammar of politeness', genre='textbook '
            'extract',
      fig=F.mini_table('WHAT EACH SMALL WORD DOES',
            ['Word', 'What it does'],
            [['please', 'turns an order into an ask'],
             ['could you', 'softens can — the same ask in '
              'soft shoes'],
             ['thank you', 'pays the person, not the '
              'till'],
             ['sorry', 'opens a hard sentence softly'],
             ['here you are', 'hands a thing over with '
              'both hands']],
            highlight=[1]),
      fig_cap='Five small words with five jobs. None of them '
              'is decoration.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which word is “can in soft shoes”?',
                      'Who does the thank you pay?']),
      text=[
       'Every language has small words that cost nothing '
       'and buy everything. In English, the first three '
       'are please, thank you and sorry. Learners often treat them as pretty extras. They are not extras. They are the difference between an '
       'order and an ask.',
       'Hear the difference. Bread. Two. That is an '
       'order. It treats the shopkeeper like a machine '
       'with hands. Can I have a loaf, please? That is '
       'an ask. Same bread, same price, different '
       'morning for everyone at the till.',
       'The please has one rule: it comes, and it comes '
       'at the end. Can I have two, please? Could you '
       'help me, please? Do not worry about saying it '
       'too often. In a shop, there is no too often.',
       'Could you is the second tool. It is can in soft '
       'shoes. Can you is fine; could you is gentler, '
       'and it fits help best: could you help me? Could '
       'you say that again, more slowly? The help comes '
       'faster when the ask is soft.',
       'The thank you has a secret: it pays the person, '
       'not the till. The price pays the shop. The '
       'thank you pays the woman who climbed for the '
       'top-shelf tea. People remember who pays them. '
       'They serve those people first, forever.',
       'And when something goes wrong — a wrong coin, a dropped bottle — the sorry opens the sentence '
       'softly. Sorry — I think the change is not '
       'right. The sorry is not about doing wrong. It is a knock '
       'on the door before you walk in.',
       'So learn the asks as whole sentences, clothes '
       'and all. Can I have …, please. Could you …? '
       'Thank you. The words are small. The doors they '
       'open are not.'],
      source=('Politeness formulas — please, thank you, '
              'indirect requests with could — are core '
              'transactional English.',
              'Common usage, described for learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What are the small words, if not '
                       'decoration?  (the difference '
                       'between an order and an ask)',
               pairs=[('What are the small words, if not '
                       'decoration?',
                       'the difference between an order '
                       'and an ask'),
                      ('What does “Bread. Two.” treat the '
                       'shopkeeper as?',
                       'a machine with hands'),
                      ('Where does the please sit?',
                       'at the end — and there is no too '
                       'often'),
                      ('What is could you?',
                       'can in soft shoes — gentler, best '
                       'for help'),
                      ('Who does the thank you pay?',
                       'the person, not the till'),
                      ('What is the sorry, if not guilt?',
                       'a knock on the door before you '
                       'walk in')])},
      post=dict(kind='short', rubric='Why is it built this '
                                     'way? Answer in a few '
                                     'words.',
               example='Why learn the asks as whole '
                       'sentences?  (clothes and all — the '
                       'words work together)',
               pairs=[('Why learn the asks as whole '
                       'sentences?',
                       'clothes and all — the words work '
                       'together'),
                      ('Why does soft asking get faster '
                       'help?',
                       'the help is easy to give when the '
                       'ask is soft'),
                      ('Why do people serve some customers '
                       'first, forever?',
                       'they remember who pays them with '
                       'thanks'),
                      ('What do the small words really '
                       'open?',
                       'doors — and they are not '
                       'small')])),
 dict(title='Two customers, one till', genre='annotated '
            'scene',
      fig=F.contrast('THE SAME TILL, TWICE',
            'CUSTOMER ONE', ['Bread. Two.',
                             'Coins dropped on the '
                             'counter.',
                             'No eyes, no name, no '
                             'thanks.',
                             'Served correctly, and '
                             'last.'],
            'CUSTOMER TWO', ['Good morning. Can I have '
                             'two, please?',
                             'Here you are — thank '
                             'you.',
                             'A name, learned last '
                             'month.',
                             'Served correctly, and '
                             'first, and told about '
                             'tomorrow’s bread.'],
            'correct, cold, and last in every queue',
            'correct, warm, and first — with the news'),
      fig_cap='The same till, two customers. Both are '
              'served. Only one is welcome.',
      pre=dict(rubric='Look at the two customers. Find three '
                      'things.',
               how='Twenty seconds. You will read about '
                   'each one next.',
               items=['what each one says at the till',
                      'what each one gets, more than the bread',
                      'who hears about tomorrow’s '
                      'bread']),
      text=[
       'Here are two customers at one till, both buying '
       'bread, both paying the right money. By the law '
       'of the shop they are equal. By the life of the '
       'shop they are not, and every shopkeeper on '
       'earth knows it.',
       'Customer one is not rude, exactly. He is bare. '
       'Bread. Two. The coins land on the counter, not '
       'in the hand. His eyes are on his phone. He has '
       'shopped here for a year and owns no name and '
       'gives none. The till serves him correctly, because the till does its job. And that is '
       'all it does.',
       'Customer two costs herself three seconds more. '
       'Good morning. Can I have two, please? The '
       'coins go into the hand. Thank you — see you, '
       'Mei. She has shopped here a month and knows '
       'one name, and is known.',
       'Now watch what the three seconds buy, over a '
       'year. The fresh loaves come out at eleven; '
       'customer two hears about it. The last bag of '
       'the good rice is kept behind the counter for '
       'her on market day. When her card fails one '
       'morning, the answer is: pay tomorrow. None of '
       'this is on any price label. None of it can be '
       'bought with money at all.',
       'Customer one gets none of this, and here is '
       'the important part: nobody is punishing him. '
       'The shop is not angry. It just does not see him, because he has never once asked it to. '
       'Warmth is a door that opens from both sides, '
       'and he has kept his side shut with bread and '
       'two.',
       'The lesson is not about bread. Every till, '
       'every counter, every desk you will ever stand '
       'at runs on the same quiet trade. The small words are the money you pay in. Pay them in every day, and '
       'one day — the day your card fails — you will '
       'find out how much they were worth.'],
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='How are the two customers equal?  '
                       '(by the law of the shop — right '
                       'bread, right money)',
               pairs=[('How are the two customers equal?',
                       'by the law of the shop — right '
                       'bread, right money'),
                      ('What is customer one, if not '
                       'rude?',
                       'bare — no eyes, no name, no '
                       'thanks'),
                      ('What do the three seconds cost '
                       'customer two?',
                       'three seconds more'),
                      ('What do they buy over a year?',
                       'the news, the kept-back rice, and '
                       'pay-tomorrow'),
                      ('Why does the shop not see '
                       'customer one?',
                       'he has never once asked it to'),
                      ('What are the small words, in the '
                       'last line?',
                       'the money paid into a quiet trade')])},
      post=dict(kind='short', rubric='What is missing? Write '
                                     'what customer two does '
                                     'instead.',
               example='Bread. Two.  (good morning — can I '
                       'have two, please?)',
               pairs=[('Bread. Two.',
                       'good morning — can I have two, '
                       'please?'),
                      ('Coins dropped on the counter.',
                       'the coins go into the hand'),
                      ('No name in a year.',
                       'one name in a month — and known '
                       'back'),
                      ('Served correctly, and last.',
                       'served correctly, and first, with '
                       'the news')])),
 dict(title='Money manners around the world', genre=
      'explainer',
      fig=F.step_sequence('PAYING, PLACE BY PLACE',
            ['Some places hand money; some use a small '
             'tray.',
             'Some count the change aloud; some trust the '
             'till.',
             'Some expect a little talk; some expect '
             'speed.',
             'Everywhere, checking your change is allowed.',
             'When unsure: watch one customer, then do '
             'that.'],
            note='Five facts about paying. The fourth is '
                 'the one shy shoppers need most.'),
      fig_cap='Paying changes shape from place to place. '
              'The right to check does not.',
      pre=dict(rubric='Before you read: one minute with '
                      'your partner.',
               how='Answer in your own words. Then read, '
                   'and compare with how paying works in '
                   'your own country.',
               items=['In your country, does money go hand '
                      'to hand, or on a tray?',
                      'Is checking your change polite, '
                      'rude, or just normal?']),
      text=[
       'Money has manners, and they change from country to country. In one country, coins go hand to hand, '
       'with a word and a look. In the next, there is '
       'a small tray by the till, and the hand-to-hand '
       'feels too close. Neither way is wrong. Each one is just home to someone.',
       'The change has manners too. In some shops the change is counted back to you out loud, coin by coin — and that counting is the shop checking itself, out loud, for your peace. In others '
       'the till does the counting and the person just hands you the result. Fast is not rude there.',
       'Now the part that matters for a new shopper: '
       'checking your change is allowed everywhere. '
       'Shy people fear that counting the coins says '
       'I do not trust you. It does not. It says I am '
       'careful, and careful is respected at every '
       'till on earth. Do it in front of the till, '
       'not at the door — and if something is wrong, '
       'open softly: sorry — I think this is not '
       'right. The sorry knocks; the sentence walks '
       'in; the till checks; the coin appears. No noise anywhere.',
       'What about the little talk? In some places '
       'the till is a small conversation: the '
       'weather, the bread, the children. In others '
       'the queue is a machine, and talk holds the '
       'machine up. Watch the queue in front of you. '
       'It will teach you the speed of the place in '
       'two customers.',
       'And one rule travels everywhere, in every '
       'direction: the small words. Please, thank '
       'you, and a greeting at the start. No country '
       'has ever been offended by them. No till has '
       'ever gone colder because of them. They are the one coin that works in every country.',
       'So watch one customer, copy the shape, and '
       'keep your three small words. The shapes of paying are many. The warm heart inside them is one.'],
      source=('Payment customs — trays, counted change, '
              'till small talk — vary widely; politeness '
              'formulas transfer across them.',
              'General intercultural practice, described '
              'for learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What is the counted-back change?  '
                       '(the shop checking itself, out '
                       'loud)',
               pairs=[('What is the counted-back change?',
                       'the shop checking itself, out loud, for your peace'),
                      ('What does checking your change '
                       'say?',
                       'I am careful — not I do not '
                       'trust you'),
                      ('Where should the checking '
                       'happen?',
                       'in front of the till, not at the '
                       'door'),
                      ('How do you open when a coin is '
                       'wrong?',
                       'softly: sorry — I think this is '
                       'not right'),
                      ('What teaches you the speed of a '
                       'place?',
                       'the queue — two customers of '
                       'it'),
                      ('What works in every currency?',
                       'the small words')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the watch-one-customer rule in your '
              'own words.',
          example='Checking your change is rude in some '
                  'countries.  —  false: it is allowed '
                  'everywhere',
          bank=['the hands and trays', 'the change', 'the '
                'talk', 'the small words'],
          bank_head='The four ideas of the reading',
          pics=['send', 'coin', 'speech', 'star'],
          pairs=[('The tray and the hand are both right, '
                  'somewhere.', 'true'),
                 ('Counting change back aloud means the '
                  'shop suspects you.',
                  'false — the shop is checking itself, '
                  'for you'),
                 ('Fast service is always rude '
                  'service.',
                  'false — in some places fast is just '
                  'fast'),
                 ('Till small talk is welcome '
                  'everywhere.',
                  'false — watch the queue; it sets the '
                  'speed'),
                 ('Please and thank you work in every '
                  'country.', 'true')])),
],

writing=[
 dict(title='The shopping list that speaks', genre='list',
      rubric='Write your shopping list as five asks, ready '
             'to say.',
      how='Not bare words — whole sentences. Four things you '
          'know the word for, and one described thing.',
      fig=F.form_annotated('THE LIST, LINE BY LINE', 'FIVE '
            'ASKS',
            [('One', 'can I have a loaf, please?'),
             ('Two', 'can I have two of these, '
              'please?'),
             ('Three', 'could you help me find the '
              'rice?'),
             ('Four', 'how much is the tea today?'),
             ('Five', 'and the thing for rain, over the '
              'head — an umbrella?')],
            callouts=[(2, 'help takes could you'),
                      (4, 'the described thing, with its '
                          'guess')]),
      fig_cap='A list of asks, not words. It walks into the '
              'shop ready.',
      model=['Can I have a loaf, please?',
             'Can I have two of these, please?',
             'Could you help me find the rice?',
             'How much is the tea today?',
             'And I am looking for the thing for rain, '
             'over the head.'],
      scaffold=['Two can-I-have asks', 'One could-you ask',
                'One price ask', 'One described thing'],
      checklist=['every line was a whole sentence',
                 'every ask wore its please',
                 'the help line used could you',
                 'the described thing had a job in it: '
                 'for …']),
 dict(title='The thank-you note to the shop', genre='note',
      rubric='Write the three-line note Amal leaves at the '
             'till after her first month.',
      how='Three short lines: the thanks, the one kindness '
          'you remember, and the see-you.',
      fig=F.mini_table('THE NOTE, LINE BY LINE',
            ['Line', 'What it carries'],
            [['the thanks', 'thank you for a good first '
              'month'],
             ['the kindness', 'the one thing they did '
              'that mattered'],
             ['the see-you', 'tomorrow, named and '
              'warm']],
            highlight=[1]),
      fig_cap='Three lines. The named kindness is the one '
              'that gets kept.',
      model=['Dear Mei — thank you for a good first '
             'month.',
             'You kept the round rice behind the counter '
             'for me. I noticed.',
             'See you tomorrow — Amal, from number six.'],
      scaffold=['The thanks', 'The one named kindness',
                'The see-you, with your name'],
      checklist=['the thanks came first',
                 'one real kindness was named, not '
                 'general',
                 'the note ended with a name and a '
                 'tomorrow',
                 'three lines — no more']),
 dict(title='The describing lines', genre='pocket lines',
      rubric='Write describing lines for three things you '
             'have no word for.',
      how='Real gaps from your own week. Each line: the '
          'thing for …, the kind like …',
      fig=F.mini_table('THE POCKET LINES',
            ['The thing', 'The line'],
            [['(umbrella)', 'the thing for rain, over '
              'the head'],
             ['(a tea pot)', 'the small pot for tea, for one person'],
             ['(a lamp)', 'the small light for the '
              'hand, for the dark'],
             ['the rule under them', 'name the job '
              'first, the look second']],
            highlight=[3]),
      fig_cap='Three bridges over three missing words. The '
              'job first, the look second.',
      model=['The thing for rain, over the head.',
             'The small pot for tea, for one person.',
             'The small light for the hand, for the '
             'dark.'],
      scaffold=['A thing from your kitchen', 'A thing from '
                'your street', 'A thing from your bag'],
      checklist=['each line named the job: for …',
                 'each line added a look or a place',
                 'no line used the missing word',
                 'you could say each line at a real '
                 'till']),
],

review_intro='Five activities, one for each skill. None of '
             'them repeats a task you have already done: the '
             'terms are the same, the sentences are new. Do '
             'them in order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The visit, rebuilt',
   kind='order', rubric='Put the five steps of the shop '
                        'visit in order.',
   how='Then say why the hello comes before the ask.',
   example='Good morning, Mei.  —  1',
   bank=['the hello', 'the ask', 'the price', 'the paying',
         'the thanks'],
   bank_head='The five steps these lines belong to',
   pics=['speech', 'basket', 'coin', 'send'],
   pairs=[('Good morning, Mei.', '1'),
          ('Can I have two of these, please?', '2'),
          ('How much is that?', '3'),
          ('Here you are. — And your change.', '4'),
          ('Thank you. See you, Mei.', '5')],
   fig=F.step_sequence('THE VISIT, IN ORDER',
     ['The hello.', 'The ask.', 'The price.',
      'The paying.', 'The thanks.'],
     stop_points=[1],
     note='The marked step is the ask — the one that must '
          'wear its please.'),
   fig_cap='Five steps, once they are in the right '
           'order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and '
                         'circle a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='Sofia’s first year here was   a) easy   b) '
           'two hundred words wide   c) silent.   Answer: '
           'b',
   bank=['the statue', 'the shopkeeper', 'the three '
         'times', 'the fruit'],
   bank_head='The four small things to listen for this '
             'time',
   pics=['person', 'door', 'book', 'basket'],
   pairs=[('Before the secret, Sofia stood at the shelves like   a) a stone   b) a queue   c) a wall', 'a'),
          ('The umbrella word was said slowly   a) once   '
           'b) twice   c) three times', 'c'),
          ('“The fruit like a small orange” — who finishes the tea pot line?   a) Sofia   b) Amal   c) '
           'Mei', 'b'),
          ('Who is brave every day?   a) shopkeepers   b) '
           'a person shopping in their third language   '
           'c) the queue', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'what Sofia stood like'],
      ['the secret', 'how many times the word was '
       'said'],
      ['the moral', 'who finished the tea pot line']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The till test',
   rubric='Serve three customers in a row — and stay warm '
          'with the bare one.',
   how='Student B plays all three: a warm regular, a '
       'customer in a real hurry, and a bare one. You keep '
       'the shop. Three minutes, then swap.',
   model=[('Regular', 'Good morning! Two of the usual, '
           'please.'),
          ('You', 'Good morning! Two — here you are.'),
          ('Hurried', 'Sorry — just this, I have a bus.'),
          ('You', 'Of course. One twenty — go, go!'),
          ('Bare one', 'Bread.'),
          ('You', 'One loaf — here you are. Anything '
           'else?')],
   checklist=['each customer got the right speed',
              'the hurried one was helped fast, without '
              'hurt',
              'the bare one got warmth anyway',
              'every hand-over said here you are'],
   fig=F.conversation('THREE CUSTOMERS, ONE TILL',
     dict(name='You', role='keeping the shop', skin='2',
          hair='black', style='tied', tunic='green'),
     dict(name='The queue', role='three moods in a row',
          skin='1', hair='grey', style='short',
          tunic='sand'),
     [('R', 'Two of the usual, please.'),
      ('L', 'Here you are. See you tomorrow.'),
      ('R', 'Bread.'),
      ('L', 'One loaf — here you are. Anything '
            'else?')],
     note='The test is the bare customer: your warmth '
          'must not depend on theirs.'),
   fig_cap='The till test: three moods, one voice — '
           'yours.'),
 dict(skill='writing', title='The price question three '
                             'ways',
   rubric='Write the price question for three different '
          'moments.',
   how='One for a labelled thing, one for an unlabelled '
       'thing, one for the whole basket. Whole sentences, '
       'ready to say.',
   model=['How much is this one? The label is gone.',
          'How much are the apples today?',
          'And how much is that all together?'],
   scaffold=['The unlabelled thing', 'The things by '
             'weight or day', 'The whole basket'],
   checklist=['each question fitted its moment',
              'how much opened all three',
              'the basket question used all together',
              'each could be said in one breath'],
   fig=F.mini_table('THE PRICE, THREE WAYS',
     ['Moment', 'The question'],
     [['no label', 'how much is this one?'],
      ['by the day', 'how much are the apples '
       'today?'],
      ['the whole basket', 'how much is that all '
       'together?']],
     highlight=[2]),
   fig_cap='Three price questions. The last one closes '
           'every visit.'),
 dict(skill='reading', title='Dressed or bare?',
   kind='sort', rubric='Sort the lines: write D for a '
                       'dressed ask and B for a bare one.',
   columns=('D', 'B'),
   how='The test: does it ask, or does it order? Then '
       'dress two of the bare ones.',
   example='Can I have a loaf, please?  —  D',
   bank=['wears its please', 'an order in one word',
         'soft help ask', 'coins, no words'],
   bank_head='What makes each line dressed or bare',
   pics=['tick', 'cross', 'person', 'coin'],
   pairs=[('Can I have a loaf, please?', 'D'),
          ('Bread.', 'B'),
          ('Could you help me find the rice?', 'D'),
          ('Two.', 'B'),
          ('Here you are — thank you, Mei.', 'D'),
          ('(coins dropped on the counter)', 'B')],
   fig=F.contrast('DRESSED AND BARE',
     'DRESSED', ['can I have …, please?',
                 'could you help me?',
                 'thank you — see you'],
     'BARE', ['bread.',
              'two.',
              '(coins on the counter)'],
     'asks, given to a person', 'orders, given to a '
     'machine'),
   fig_cap='Dressed asks go to people. Bare asks go to '
           'machines. Sort them fast, every time.'),
],

fluency=dict(
  title='The visit, three times',
  rubric='Run the whole shop visit out loud, with three '
         'different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same visit every '
      'time. Nothing new goes in.',
  content=['Good morning, Mei.',
           'Can I have two of these, please?',
           'Could you help me? I am looking for rice.',
           'How much is that all together?',
           'Can I pay by card? — Here you are.',
           'Thank you, Mei. See you tomorrow.'],
  words=['the till', 'the price', 'the change', 'the bag',
         'to pay', 'to cost', 'to ask for', 'to look '
         'for'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can run a whole shop visit: the hello with a '
        'name, every ask dressed in its please, the price '
        'asked, the change checked, and a goodbye that '
        'keeps the door open.',
  ask='Which small word fell out first when you spoke '
      'faster — and what does the visit lose when it '
      'goes?',
  icons=['basket', 'coin', 'send', 'star']),

cases_intro='Three short cases from real tills. Each one can '
            'be answered in more than one way. Work in '
            'threes. Say what you would do, and give a '
            'reason every time. The words you need are under '
            'each case.',
cases=[
 dict(tier='B', title='The change that is not right',
  situation=['You pay with a ten. The change comes back, '
             'and on the pavement you count it: one coin '
             'short. The shop is busy, the shopkeeper is '
             'kind, and you are new here.',
             'Going back in costs a sentence. Not going '
             'back costs a coin — and a small feeling that stays with you all evening.'],
  who=['Amal Haddad'],
  facts=['Mistakes at a busy till are normal, in every '
         'country.',
         'Checking and asking are allowed everywhere.',
         'The soft opening exists for exactly this: sorry '
         '— I think …',
         'The coin matters less than learning you can '
         'ask.'],
  question='Do you go back in — and with what sentence?',
  questions=['What makes the asking feel bigger than it '
             'is?',
             'What is the softest true sentence you could '
             'open with?',
             'What does the shopkeeper most likely say '
             'back?'],
  words=['the change', 'the till', 'to pay', 'to ask '
         'for'],
  language=[('Opening softly', ['Sorry — I think the '
                                'change is one coin '
                                'short.',
                                'Could you check? I paid '
                                'with a ten.']),
            ('Receiving the fix', ['Thank you — these '
                                   'things happen.',
                                   'See you tomorrow, as '
                                   'always.'])],
  how='In threes. Five minutes. One person plays the busy '
      'but kind shopkeeper; the fix must land softly on '
      'both sides.',
  point='You can put a wrong change right with one soft true sentence — sorry, I think, could you check — and '
        'the asking, once done, is yours for life.',
  ask='Say the soft opening out loud, and the line that '
      'receives the fix kindly.',
  note='Nobody did anything bad. Busy tills drop coins in '
       'every country on earth. The case is about the '
       'sentence, not the coin.',
  icons=['coin', 'speech', 'tick', 'door']),
 dict(tier='C', title='The queue behind you',
  situation=['You are at the till, and the words are '
             'coming slowly today. Behind you the queue '
             'grows — three people, then four. Nobody '
             'says anything. You feel every eye.',
             'The hurry is pushing your English out of your head, word by word, and your hands are no faster than your thoughts.'],
  who=['Amal Haddad', 'Mei Chen'],
  facts=['A queue waits for everybody: the slow card, the big shop, the talking regular.',
         'Hurry makes language worse, never better.',
         'One small sentence can buy you room: sorry — '
         'one moment.',
         'The queue has been you, and will be again.'],
  question='What do you do when the queue is loud in your '
           'head?',
  questions=['What does the hurry actually do to your '
             'words?',
             'What can one small sentence buy you?',
             'What would you think, standing in that '
             'queue behind someone?'],
  words=['the till', 'to pay', 'the bag', 'to ask for'],
  language=[('Buying room', ['Sorry — one moment, '
                             'please.',
                             'I am nearly done. Thank '
                             'you for waiting.']),
            ('Letting go', ['Please — go ahead, I need a '
                            'minute.',
                            'Said once, freely, and the '
                            'minute is truly '
                            'yours.'])],
  how='In threes. Five minutes. Two play the queue — '
      'silent, not unkind. The skill is staying slow on '
      'purpose.',
  point='You can hold your place with one small sentence '
        '— sorry, one moment — or give it with another — '
        'please, go ahead — and both are good answers; only the hurry in your head is a loss.',
  ask='Say the buying-room sentence, and say when you '
      'would choose the letting-go one instead.',
  note='The queue in this case never complains. The '
       'pressure is all in your own head — which is where '
       'this case does its work.',
  icons=['person', 'clock', 'speech', 'tick']),
 dict(tier='C', title='The kindness you cannot pay for',
  situation=['Market day. Your card fails at Mei’s till — '
             'not enough, not today. Before you can '
             'speak, Mei says: take it, pay tomorrow. '
             'The queue hears. Your face is hot.',
             'The kindness is real, and so is the hot face. Both of them have to be answered, each in its own way.'],
  who=['Amal Haddad', 'Mei Chen'],
  facts=['Pay-tomorrow is a gift of trust, not of '
         'money.',
         'Refusing a kindness can hurt the giver.',
         'The borrowed coin is small; the trust is not.',
         'Tomorrow is the real answer, and it must '
         'come early.'],
  question='How do you take a kindness well — and close '
           'it?',
  questions=['Why does the hot face come, when nothing '
             'wrong happened?',
             'What does refusing the offer do to Mei?',
             'What does tomorrow morning need to look '
             'like?'],
  words=['to pay', 'the change', 'the price', 'to ask '
         'for'],
  language=[('Taking it well', ['Thank you, Mei. '
                                'Tomorrow, first '
                                'thing.',
                                'Said once, warmly — no '
                                'long sorry speech.']),
            ('Closing it', ['Good morning — I am here to '
                            'pay for yesterday.',
                            'And thank you again. It '
                            'mattered.'])],
  how='In threes. Five minutes. The queue stays in the '
      'scene; the taking-well must survive its eyes.',
  point='You can take a kindness without shame — one warm '
        'thank you, no speech — and close it the way '
        'trust is closed: early, exactly, and with the '
        'thanks said twice.',
  ask='Say the taking-it-well line, and the first line of '
      'tomorrow morning.',
  note='The case is built on a real shop habit: small '
       'trust, given often. Learning to receive it is as '
       'real a skill as giving it.',
  icons=['coin', 'star', 'door', 'tick']),
],

end_fig_title='THE SHOP, IN ONE PICTURE',
end_fig_steps=['The hello first, with the Unit 1 name: good '
               'morning, Mei.',
               'The ask, dressed: can I have two of these, '
               'please?',
               'The help, asked softly: could you help me? '
               'I am looking for …',
               'The missing word, described: the thing for '
               'rain, over the head.',
               'The price and the change: how much is that? '
               '— checked, without fear.',
               'The rule under it all: the small words are '
               'cheap to say and dear to miss.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'can I have for things, could you for help — '
             'and a please on both.',
end_fig_cap='The whole of Unit 2 on one page.',

p1_recap=['You have met the five steps of the shop visit, '
          'and the small words that dress them.',
          'You have met the idea under it all: the please '
          'turns an order into an ask.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['basket', 'coin', 'speech', 'star'],
p2_recap=['Eight terms you can now use: the till, the '
          'price, the change, the bag, to pay, to cost, to '
          'ask for, to look for.',
          'Ten sentences that buy a whole basket, from the '
          'door to the change.'],
p2_ask='Which three of the eight terms would you need for '
       'one visit to your own corner shop?',
p3_recap=['You have gone from knowing a term when you see '
          'it to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['Can I have carries the things; could you carries '
          'the help.',
          'The please sits at the end — and there is no '
          'too often.'],
p4_ask='Ask the person next to you for three things, each ask dressed from head to foot.',
p10_recap=['You can run the visit whole: hello, ask, price, '
           'paying, thanks.',
           'You can describe the thing you have no word '
           'for, and keep the word that comes back.',
           'Unit 3 steps outside — the street and the '
           'flat, where there is and there are map your '
           'new world.'],
p10_ask='Run the shop visit with the person next to you, '
        'with one missing word in it, described.',
)

for _i, _pt in enumerate([
    'You now know a whole first shopping — and what gets '
    'checked before the goodbye.',
    'You now know what the small words do, seen from '
    'behind the till.',
    'You now know the bridge over a missing word: '
    'describe the job, and let them finish.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What does Amal ask for, and how '\
                           'does she pay?'
U['listening'][1]['ask'] = 'Who is the please for, in Mei’s '\
                           'telling?'
U['listening'][2]['ask'] = 'What does the describing buy — '\
                           'and say the umbrella line.'

for _i, _pt in enumerate([
    'You can run the visit in five lines, every ask '
    'dressed.',
    'You can dress any bare ask in half a second.',
    'You can buy a thing you have no word for — and leave '
    'with the word.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The small words are the difference between an order '
    'and an ask.',
    'The three seconds at the till are money paid into a quiet trade.',
    'The shapes of paying are many; the warm heart inside them is one.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The speaking list walks into the shop ready.',
    'The thank-you note names one real kindness.',
    'The describing lines are bridges over missing '
    'words.']):
    U['writing'][_i]['point'] = _pt
