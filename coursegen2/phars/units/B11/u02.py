# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=2,
level='B1.1',
title='How a Medicine Moves Through the Body',
strap='CEFR B1.1  ·  Grammar: the journey in time clauses: once, as, until, by the time  '
      '·  From the first swallow to the last trace',
threads={'domain': ['the journey', 'the organs', 'the level'],
         'function': ['sequencing', 'explaining timing', 'describing change']},
can_do=['tell the journey of one tablet from mouth to bloodstream in order',
        'use once, as, until and by the time to tie two events together',
        'explain why a medicine is taken twice a day, in plain words',
        'read a level-against-time description and say what rises, falls and stays',
        'write a process paragraph that keeps its events in order'],
recycles='the tablet’s parts from Unit 1: the coating that dissolves first, the '
         'breaker that pulls the core apart',
prepares='Unit 3, where two medicines meet in the same body and the journey becomes '
         'a conversation between them',

warm=['After you swallow a tablet, how long do you think it takes to start working?',
      'Where does a swallowed medicine actually go — can you say the stations in order?',
      'Why do you think some medicines are taken twice a day and some only once?'],
warm_fig=F.step_sequence('THE JOURNEY, IN FIVE STATIONS',
    ['The mouth: swallowed, with water, in seconds.',
     'The stomach: the coating dissolves; the core breaks down.',
     'The gut: the medicine crosses the wall into the blood.',
     'The bloodstream: carried everywhere, including past the liver.',
     'The exit: the liver and the kidneys remove it, dose by dose.'],
    note='Five stations. The tablet you studied in Unit 1 stops being a thing and '
         'becomes a level.'),
warm_fig_cap='The journey every swallowed medicine makes. The stations are the unit.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE JOURNEY',
    [('to absorb','send'),('the bloodstream','drop'),('the liver','balance'),
     ('the level','counttriangle'),('to wear off','clock')], cols=5,
    note='Five words. By the end of this unit you can tell the journey with them.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A five-step sequence of a swallowed tablet: the mouth, the stomach where '
             'the coating dissolves, the gut where the medicine is absorbed, the '
             'bloodstream that carries it, and the liver and kidneys that remove it.',

preview_intro='Everything in this unit uses these eight terms and these ten sentences. '
              'Read this page first. Say each term out loud. Then come back to this page '
              'whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 2',
set_fig_cap='The eight terms you will be able to use by the end of this unit.',
set=[
 dict(term='to absorb', pos='verb', thread='domain',
      definition='to take a substance in through a surface, into the blood',
      example='Most medicines are absorbed in the gut, not in the stomach.',
      collocation='absorbed in the gut  ·  slowly absorbed', recycle=[2, 3, 10]),
 dict(term='the gut', pos='noun', thread='domain',
      definition='the long tube after the stomach where absorption happens',
      example='The gut has the surface the medicine needs to cross.',
      collocation='in the gut  ·  the gut wall', recycle=[2, 3, 7]),
 dict(term='the bloodstream', pos='noun', thread='domain',
      definition='the moving blood that carries the medicine everywhere',
      example='Once it reaches the bloodstream, the medicine travels fast.',
      collocation='into the bloodstream  ·  carried in the bloodstream', recycle=[2, 4, 9]),
 dict(term='the liver', pos='noun', thread='domain',
      definition='the organ that changes and removes many medicines',
      example='The liver takes its share before the rest of the body sees the dose.',
      collocation='through the liver  ·  broken down by the liver', recycle=[2, 5, 8]),
 dict(term='the kidneys', pos='noun', thread='domain',
      definition='the two organs that filter the blood and make urine',
      example='The kidneys wash many medicines out of the blood.',
      collocation='through the kidneys  ·  leave by the kidneys', recycle=[2, 5, 8]),
 dict(term='the level', pos='noun', thread='domain',
      definition='how much medicine is in the blood at one moment',
      example='The level rises after each dose and falls between doses.',
      collocation='the level rises  ·  a steady level', recycle=[2, 4, 10]),
 dict(term='to remove', pos='verb', thread='function',
      definition='to take the medicine out of the body again',
      example='The body removes the medicine, dose by dose, mostly through the '
              'liver and the kidneys.',
      collocation='removed by the liver  ·  slowly removed', recycle=[2, 6, 9]),
 dict(term='to wear off', pos='verb', thread='function',
      definition='to stop working as the level falls',
      example='The effect wears off as the level falls.',
      collocation='wear off by evening  ·  starting to wear off', recycle=[2, 6, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the stomach', definition='the bag where the tablet lands first and breaks down',
      example='Little is absorbed in the stomach itself.'),
 dict(term='the gut wall', definition='the surface the medicine must cross to reach the blood',
      example='Crossing the gut wall takes time, and food changes that time.'),
 dict(term='the first pass', definition='the liver’s first look at the medicine, before '
      'the body sees it',
      example='The first pass can take a large share of some medicines.'),
 dict(term='the peak', definition='the highest point the level reaches after a dose',
      example='The peak comes about an hour after this dose.'),
 dict(term='the dip', definition='the lowest point of the level, just before the next dose',
      example='The dip is where the effect can wear off.'),
 dict(term='the dose interval', definition='the time between one dose and the next',
      example='Twice a day means a dose interval of about twelve hours.'),
 dict(term='to build up', definition='to rise over days as doses repeat',
      example='Some medicines build up until the level is steady.'),
 dict(term='a steady level', definition='the flat path the level walks when doses and '
      'removal balance',
      example='After a few days, the level is steady: in equals out.'),
 dict(term='the half-life', definition='how long the body needs to remove half of what '
      'is there',
      example='A short half-life means the level falls fast.'),
 dict(term='on an empty stomach', definition='before food, when the stomach is clear',
      example='Some medicines are taken on an empty stomach so they move on sooner.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a tablet from the first swallow to the last trace.',
phrases=[
 ('Starting the journey',
  ['Once the tablet is swallowed, the coating dissolves.',
   'As the core breaks down, the medicine is set free in the stomach.',
   'Little is absorbed until the medicine reaches the gut.']),
 ('Crossing and travelling',
  ['The medicine crosses the gut wall into the bloodstream.',
   'Once it is in the blood, it travels everywhere the blood goes.',
   'The liver takes its share before the rest of the body sees the dose.']),
 ('Rising and falling',
  ['The level rises after each dose and falls between doses.',
   'The effect wears off as the level falls.',
   'By the time the next dose is due, the level is near its dip.']),
 ('Holding the main idea',
  ['A dose is not an event; it is a level, kept inside two lines.']),
],
phrase_note='Say the two events together. Once, as, until and by the time are the '
            'words that tie them.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the journey figure above. Do this before you read anything else in this unit.',
  pairs=[('to absorb', 'to take a substance in through a surface, into the blood'),
         ('the gut', 'the long tube after the stomach where absorption happens'),
         ('the bloodstream', 'the moving blood that carries the medicine everywhere'),
         ('the liver', 'the organ that changes and removes many medicines'),
         ('the level', 'how much medicine is in the blood at one moment'),
         ('to wear off', 'to stop working as the level falls')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='Most medicines are absorbed in the gut.',
      how='The eight terms are on the preview page.',
      pairs=[('Most medicines are ____________ in the gut, not in the stomach.', 'absorbed'),
             ('The ____________ has the surface the medicine needs to cross.', 'gut'),
             ('Once it reaches the ____________, the medicine travels fast.', 'bloodstream'),
             ('The ____________ takes its share before the body sees the dose.', 'liver'),
             ('The ____________ wash many medicines out of the blood.', 'kidneys'),
             ('The ____________ rises after each dose and falls between doses.', 'level'),
             ('The body ____________ the medicine, dose by dose.', 'removes'),
             ('The effect wears ____________ as the level falls.', 'off')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does not, and say why.',
      how='There is more than one good reason in some lines. Say yours out loud.',
      example='the gut / the liver / the kidneys / the level  —  the level is not a part '
              'of the body',
      bank=['a part of the body', 'a movement', 'a number that changes', 'a time'],
      bank_head='The four groups these words fall into',
      pics=['person', 'send', 'counttriangle', 'clock'],
      pairs=[('the gut / the liver / the kidneys / the level', 'the level'),
             ('to absorb / to remove / to cross / the peak', 'the peak'),
             ('the peak / the dip / a steady level / the stomach', 'the stomach'),
             ('once / until / by the time / the bloodstream', 'the bloodstream'),
             ('to wear off / to build up / to rise / the gut wall', 'the gut wall')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='absorbed in the gut',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('absorbed in the ____________', 'gut'),
             ('into the ____________', 'bloodstream'),
             ('broken down by the ____________', 'liver'),
             ('a steady ____________', 'level'),
             ('wear ____________ by evening', 'off'),
             ('build ____________ over days', 'up')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write them.',
      example='Say where absorption happens.  (Most medicines are absorbed in the gut.)',
      how='Use the sentences from the preview page.',
      pairs=[('Say where absorption happens.',
              'Most medicines are absorbed in the gut, not in the stomach.'),
             ('Say what happens once the tablet is swallowed.',
              'Once the tablet is swallowed, the coating dissolves.'),
             ('Say what the liver does first.',
              'The liver takes its share before the rest of the body sees the dose.'),
             ('Say what the level does.',
              'The level rises after each dose and falls between doses.'),
             ('Say when the effect wears off.',
              'The effect wears off as the level falls.'),
             ('Say the main idea of this unit in one sentence.',
              'A dose is not an event; it is a level, kept inside two lines.')]),
],

g_point='the journey in time clauses: once, as, until, by the time',
g_source='the journey sentences on the preview page',
g_rule=['Once marks a door that stays open: once the tablet is swallowed, '
        'everything after it can begin.',
        'As ties two changes that move together: the effect wears off as the level '
        'falls.',
        'Until holds one thing back to a point: little is absorbed until the '
        'medicine reaches the gut.',
        'By the time looks at one event from another that beat it: by the time the '
        'next dose is due, the level is near its dip.',
        'Each small word carries a whole clock. Choose the clock first, then the '
        'word.'],
g_mnemonic_title='FOUR CLOCKS, FOUR WORDS',
g_mnemonic=[('once', 'a door that stays open', 'Once it is swallowed, the journey '
             'starts.', 'door'),
            ('as', 'two changes moving together', 'The effect wears off as the level '
             'falls.', 'send'),
            ('until', 'held back to a point', 'Little is absorbed until the gut.',
             'clock'),
            ('by the time', 'one event beats another', 'By the time the dose is due, '
             'the level has dipped.', 'calendar')],
g_mnemonic_cap='A door, a pair, a hold, a race: four clocks for one journey.',
g_mnemonic_note='If you only learn one of the four, learn once. It opens every '
                'process you will ever describe.',
g_fig=('TWO TELLINGS OF ONE JOURNEY', 'EVENTS IN A PILE',
       ['It dissolves. It is absorbed.', 'It reaches the blood.',
        'The liver does something.', 'It wears off at some point.'],
       'A JOURNEY IN ORDER',
       ['Once it is swallowed, the coating dissolves.',
        'Little is absorbed until the medicine reaches the gut.',
        'Once it crosses the gut wall, the blood carries it everywhere.',
        'The effect wears off as the level falls — and by the time the next dose '
        'is due, the level is near its dip.'],
       'true facts, no clock, no order',
       'the same facts, tied to one clock'),
g_fig_cap='The left column knows the facts. The right column can answer when.',
g_tasks=[
 dict(kind='gap', rubric='Write once, as, until or by the time.',
      example='Once the tablet is swallowed, the coating dissolves.',
      pairs=[('____________ the tablet is swallowed, the coating dissolves.', 'Once'),
             ('The effect wears off ____________ the level falls.', 'as'),
             ('Little is absorbed ____________ the medicine reaches the gut.', 'until'),
             ('____________ the next dose is due, the level is near its dip.', 'By the time'),
             ('____________ it is in the blood, it travels everywhere.', 'Once'),
             ('The level keeps rising ____________ removal catches up.', 'until')]),
 dict(kind='short', rubric='Tie the two events with the word you are given.',
      example='the tablet is swallowed / the journey starts (once)  →  Once the tablet '
              'is swallowed, the journey starts.',
      pairs=[('the tablet is swallowed / the journey starts (once)',
              'Once the tablet is swallowed, the journey starts.'),
             ('the level falls / the effect wears off (as)',
              'The effect wears off as the level falls.'),
             ('the medicine reaches the gut / little is absorbed (until)',
              'Little is absorbed until the medicine reaches the gut.'),
             ('the next dose is due / the level has dipped (by the time)',
              'By the time the next dose is due, the level has dipped.'),
             ('it crosses the gut wall / the blood carries it (once)',
              'Once it crosses the gut wall, the blood carries it everywhere.'),
             ('doses repeat / the level builds up (as)',
              'The level builds up as doses repeat.')]),
 dict(kind='short', rubric='Answer from the journey figure at the start of this unit.',
      example='What happens at the first station?  (it is swallowed, with water)',
      pairs=[('What happens at the first station?', 'it is swallowed, with water'),
             ('Where does the coating dissolve?', 'in the stomach'),
             ('Where does the medicine cross into the blood?', 'in the gut'),
             ('What does the bloodstream do?', 'carries it everywhere'),
             ('Who removes the medicine in the end?', 'the liver and the kidneys'),
             ('What does the tablet become after Unit 1?', 'a level')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right word.',
      example='Once the tablet is swallowed, the coating dissolves. — correct',
      pairs=[('Once the tablet swallowed, the coating dissolves.', 'is'),
             ('The effect wears off while the level falls.', 'as'),
             ('Little is absorbed since the medicine reaches the gut.', 'until'),
             ('By the time the next dose will be due, the level has dipped.', 'is'),
             ('The level rise after each dose.', 'rises'),
             ('The kidneys washes many medicines out of the blood.', 'wash')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do the task before you '
             'listen, then the task while you listen, then the task after. The transcripts '
             'are at the back of this book, but do not read them first.',
listening=[
 dict(title='The journey, lectured in one breath', genre='lecture extract',
      what='the lecturer walking one tablet through the body',
      speakers=['Dr Sofia Ricci'],
      conv_lines=[('L', 'Last week you built the tablet. This week you lose it.'),
                  ('L', 'Once it is swallowed, the body starts taking it apart.'),
                  ('L', 'The stomach breaks it down; the gut absorbs it.'),
                  ('L', 'The blood carries it everywhere — past the liver first.'),
                  ('L', 'The liver and the kidneys remove it, dose by dose.'),
                  ('L', 'From now on, think in levels, not in tablets.')],
      conv_note='One voice, six moves: the whole journey, then the change of mind.',
      conv_cap='The lecturer, and the one idea she wants to leave behind.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['The handover from Unit 1: you built it; now you lose it.',
             'The journey, station by station, with its time words.',
             'The first surprise: the stomach is not where absorption happens.',
             'The second surprise: the liver takes its share first.',
             'The change of mind: think in levels, not in tablets.'],
            note='Five moves. Listen for the two surprises; the test loves them both.'),
      fig_cap='The shape of the lecture, before you hear it.',
      script=[('Dr Ricci', 'Last week you built a tablet. This week you swallow it '
               'and lose it, piece by piece, to the body.'),
              ('Dr Ricci', 'Follow it with me. Once it is swallowed, it lands in '
               'the stomach, and the coating you studied dissolves there.'),
              ('Dr Ricci', 'The breaker pulls the core apart, exactly as it was '
               'designed to. So far, Unit 1.'),
              ('Dr Ricci', 'Now the first surprise. Very little medicine is '
               'absorbed in the stomach itself. It is a breaking room, not a '
               'doorway.'),
              ('Dr Ricci', 'The doorway is the gut. The medicine moves on, and '
               'the gut wall is where it crosses into the blood.'),
              ('Dr Ricci', 'Crossing takes time, and food changes that time. That '
               'is why some labels say on an empty stomach: the medicine moves '
               'on faster and meets its doorway sooner.'),
              ('Dr Ricci', 'Once it is in the bloodstream, the journey speeds up. '
               'Blood goes everywhere, so the medicine goes everywhere.'),
              ('Dr Ricci', 'Now the second surprise. On its way from the gut, the '
               'blood passes through the liver first — before the rest of the '
               'body sees anything.'),
              ('Dr Ricci', 'The liver takes its share. We call that the first '
               'pass, and for some medicines the share is large.'),
              ('Dr Ricci', 'That is one reason a swallowed dose and an injected '
               'dose of the same medicine can be very different sizes.'),
              ('Dr Ricci', 'And then, from the first minute, the body is also '
               'removing it. The liver changes it; the kidneys wash it out into '
               'the urine.'),
              ('Dr Ricci', 'So the level in the blood rises after the dose, '
               'reaches its peak, and starts to fall.'),
              ('Dr Ricci', 'The effect wears off as the level falls. By the time '
               'the next dose is due, the level is near its dip.'),
              ('Dr Ricci', 'Which brings me to the sentence I want you to keep. '
               'A dose is not an event. It is a level, kept inside two lines.'),
              ('Dr Ricci', 'Too high, and the medicine harms. Too low, and it '
               'does nothing. The whole craft of dosing lives between those '
               'lines.'),
              ('Dr Ricci', 'Next week, two medicines meet in the same body, and '
               'the journey becomes a conversation between them. This week, in the tutorial, '
               'you will draw one level and learn to read it.'),
              ('Dr Ricci', 'From now on, when a patient asks you how long until '
               'it works, you will hear the real question: where is the level '
               'now, and which way is it moving?')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what you expect the lecture to correct.',
          how='You have not heard it yet. Guess from the figure, then listen and find out.',
          example='A lecture that promises surprises will   a) list facts   b) correct a '
                  'belief   c) tell a joke.   Answer: b',
          bank=['the stomach', 'the gut', 'the liver', 'the level'],
          bank_head='The four stations the lecture reorders',
          pics=['speech', 'send', 'balance', 'counttriangle'],
          pairs=[('Most absorption happens in   a) the stomach   b) the gut   c) the mouth', 'b'),
                 ('Before the body sees the dose, the blood passes   a) the kidneys   b) the liver   c) the heart', 'b'),
                 ('The lecturer wants you to think in   a) tablets   b) levels   c) colours', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='It is a breaking room, not a doorway.',
               pairs=[('It is a breaking room, not a ____________.', 'doorway'),
                      ('Crossing takes time, and ____________ changes that time.', 'food'),
                      ('The liver takes its share. We call that the first ____________.', 'pass'),
                      ('The kidneys wash it out into the ____________.', 'urine'),
                      ('The effect wears off as the level ____________.', 'falls'),
                      ('A dose is not an event. It is a ____________.', 'level')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Where is the doorway?  (the gut)',
               pairs=[('Where is the doorway?', 'the gut'),
                      ('Why do some labels say on an empty stomach?', 'the medicine moves on faster'),
                      ('What is the first pass?', 'the liver taking its share first'),
                      ('What are the two lines?', 'too high harms, too low does nothing'),
                      ('What is the real question behind “how long until it works”?',
                       'where is the level, and which way is it moving')])),
 dict(title='Drawing the level in the tutorial', genre='tutorial exchange',
      what='a student and the teaching pharmacist over a level-against-time curve',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'So this line is the level, rising after the dose.'),
                  ('R', 'Rising, yes. What is happening at the top?'),
                  ('L', 'The peak. Absorption and removal are equal for a moment.'),
                  ('R', 'And after the peak?'),
                  ('L', 'Removal wins. The level falls until the next dose.'),
                  ('R', 'Now add the second dose, and watch what the dip does.')],
      conv_cap='The student, the pharmacist, and one curve between them.',
      fig=F.mini_table('ONE DOSE, READ AS A STORY',
            ['Part of the curve', 'What is happening', 'The time word'],
            [['the rise', 'absorption is winning', 'once the dose is taken'],
             ['the peak', 'absorption and removal are equal', 'about an hour in'],
             ['the fall', 'removal is winning', 'as the hours pass'],
             ['the dip', 'the level at its lowest', 'by the time the next dose is due']],
            highlight=[3]),
      fig_cap='The curve as a story with four parts. The dip is where patients live.',
      script=[('Petra', 'Draw me one dose, Marcus. Time along the bottom, level '
               'up the side.'),
              ('Marcus', 'So this line is the level, rising after the dose.'),
              ('Petra', 'Rising because of what?'),
              ('Marcus', 'Absorption. The medicine is crossing from the gut '
               'faster than the body removes it.'),
              ('Petra', 'Good. What is happening at the top of the curve?'),
              ('Marcus', 'The peak. For a moment, absorption in and removal out '
               'are equal.'),
              ('Petra', 'And after the peak?'),
              ('Marcus', 'Removal wins. The gut has given what it had, and the '
               'liver and kidneys keep working.'),
              ('Petra', 'So the level falls. Until when?'),
              ('Marcus', 'Until the next dose. The dip is just before it.'),
              ('Petra', 'Now add the second dose on the same drawing.'),
              ('Marcus', 'A second rise, starting from the dip — so the second '
               'peak is a little higher than the first.'),
              ('Petra', 'Why higher?'),
              ('Marcus', 'Because the body had not finished removing the first '
               'dose. The new dose stands on what is left.'),
              ('Petra', 'Keep going. Dose three, dose four.'),
              ('Marcus', 'Each peak a little higher, each dip a little higher — '
               'but the steps get smaller.'),
              ('Petra', 'Until?'),
              ('Marcus', 'Until in equals out. A steady level. The curve walks a '
               'flat path between peak and dip.'),
              ('Petra', 'How long does that take?'),
              ('Marcus', 'It depends on the half-life. A few half-lives, and the '
               'level is steady.'),
              ('Petra', 'Now the question a patient will actually ask you. Why '
               'must I take it twice a day?'),
              ('Marcus', 'Because the body removes it fast. If the dip gets too '
               'low, the effect wears off before the next dose.'),
              ('Petra', 'Say it without the curve. Plain words.'),
              ('Marcus', 'The medicine leaves your body steadily. Two doses a '
               'day keep enough of it inside to work all day.'),
              ('Petra', 'Good. Keep the drawing; label the peak, the dip and the '
               'steady level. That one picture is half of this book.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a level curve can show.',
          how='Look at the curve table. Decide, then listen.',
          example='The peak is where   a) absorption wins   b) in and out are equal   '
                  'c) the medicine is gone.   Answer: b',
          bank=['the rise', 'the peak', 'the dip', 'the steady level'],
          bank_head='The four parts of the curve',
          pics=['counttriangle', 'clock', 'send', 'tick'],
          pairs=[('After the peak,   a) absorption wins   b) removal wins   c) nothing changes', 'b'),
                 ('The second peak is higher because   a) the dose is bigger   b) the new dose stands on what is left   c) the gut works faster', 'b'),
                 ('A steady level means   a) in equals out   b) the medicine stopped working   c) no more doses', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Removal wins.',
               pairs=[('For a moment, absorption in and removal out are ____________.', 'equal'),
                      ('The new dose stands on what is ____________.', 'left'),
                      ('Each peak a little higher, but the steps get ____________.', 'smaller'),
                      ('A few ____________, and the level is steady.', 'half-lives'),
                      ('If the ____________ gets too low, the effect wears off.', 'dip'),
                      ('Label the peak, the dip and the steady ____________.', 'level')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why does the second peak sit higher?  (the new dose stands on what is left)',
               pairs=[('Why does the second peak sit higher?', 'the new dose stands on what is left'),
                      ('When is the level steady?', 'when in equals out'),
                      ('What sets how fast the level falls?', 'the half-life'),
                      ('Where do patients live, on the curve?', 'at the dip'),
                      ('What is the plain answer to “why twice a day”?',
                       'two doses keep enough inside to work all day')])),
 dict(title='Why with food? Why without?', genre='study conversation',
      what='two students sorting the label lines that confuse patients',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Test me on the label lines. With food, without food, why?'),
                  ('R', 'On an empty stomach — what is the journey reason?'),
                  ('L', 'The stomach empties faster, so the medicine reaches its '
                        'doorway sooner.'),
                  ('R', 'And with food?'),
                  ('L', 'Food slows the journey, or protects the stomach on the way.'),
                  ('R', 'Now say both so a patient could repeat them.')],
      conv_cap='Two students, one label, the night before the tutorial.',
      fig=F.contrast('TWO LABEL LINES, ONE JOURNEY',
            'ON AN EMPTY STOMACH', ['The stomach empties faster.',
                                    'The medicine reaches the gut sooner.',
                                    'Faster to the doorway, faster to work.'],
            'WITH FOOD', ['Food slows the journey down.',
                          'Some medicines are gentler with company.',
                          'Slower can mean steadier, or kinder.'],
            'speed is the point', 'comfort or steadiness is the point'),
      fig_cap='The same journey, steered two ways by one line on a label.',
      script=[('Lina', 'Test me on the label lines. With food, without food — '
               'and the why behind each.'),
              ('Marcus', 'Start with on an empty stomach. What is the journey '
               'reason?'),
              ('Lina', 'An empty stomach empties faster. The medicine moves on '
               'and reaches its doorway — the gut — sooner.'),
              ('Marcus', 'So the line is really about speed.'),
              ('Lina', 'Speed to absorption. The level rises sooner, the effect '
               'starts sooner.'),
              ('Marcus', 'Now with food. Same journey, different advice. Why?'),
              ('Lina', 'Two different reasons, and the label does not say which. '
               'Food slows the stomach, so the medicine arrives at the gut more '
               'slowly and more evenly.'),
              ('Marcus', 'That is the steadier reason. And the other?'),
              ('Lina', 'Kindness. Some medicines are hard on an empty stomach, '
               'so food travels with them as company.'),
              ('Marcus', 'Good. Now the trap question. A patient says: I forgot, '
               'and I took it after lunch instead of before breakfast. Is the '
               'medicine lost?'),
              ('Lina', 'No. The journey still happens. It may be slower or a '
               'little smaller today, and the answer for the patient is: carry '
               'on normally, and take the next one as the label says.'),
              ('Marcus', 'Who gives that answer at a real counter?'),
              ('Lina', 'The pharmacist. We are students; we can explain the '
               'journey, and the pharmacist decides about the medicine.'),
              ('Marcus', 'Correct. Now say both label lines so a patient could '
               'repeat them back.'),
              ('Lina', 'Empty stomach: this one works best before food, because '
               'food makes it slower to arrive.'),
              ('Marcus', 'And with food?'),
              ('Lina', 'This one likes company: food makes it gentler, or '
               'steadier, on its way in.'),
              ('Marcus', 'A patient could repeat both. Last question: why do you '
               'care about the stomach at all, if the gut is the doorway?'),
              ('Lina', 'Because the stomach is the gate before the doorway. '
               'Everything waits there first, and food is the queue.'),
              ('Marcus', 'The gate, the doorway, the bloodstream. You are ready '
               'for the tutorial.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a with-food line can mean.',
          how='Two real reasons exist. Decide, then listen for both.',
          example='With food can mean   a) steadier   b) kinder   c) either.   Answer: c',
          bank=['speed', 'steadiness', 'kindness', 'the gate'],
          bank_head='The four ideas these students sort',
          pics=['clock', 'send', 'person', 'speech'],
          pairs=[('On an empty stomach is really about   a) taste   b) speed   c) cost', 'b'),
                 ('With food can mean   a) only steadier   b) only kinder   c) steadier or kinder', 'c'),
                 ('A dose taken at the wrong time is   a) lost   b) still a journey, a little changed   c) dangerous always', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='An empty stomach empties faster.',
               pairs=[('The medicine moves on and reaches its ____________ sooner.', 'doorway'),
                      ('The level rises sooner, the effect starts ____________.', 'sooner'),
                      ('Food travels with them as ____________.', 'company'),
                      ('Carry on normally, and take the next one as the ____________ says.', 'label'),
                      ('The pharmacist decides about the ____________.', 'medicine'),
                      ('The stomach is the gate before the ____________.', 'doorway')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the empty-stomach line about?  (speed to absorption)',
               pairs=[('What is the empty-stomach line about?', 'speed to absorption'),
                      ('What are the two with-food reasons?', 'steadiness and kindness'),
                      ('Is a wrongly timed dose lost?', 'no — slower or smaller, carry on'),
                      ('Who decides about the medicine at a counter?', 'the pharmacist'),
                      ('What is the stomach, in Lina’s picture?', 'the gate before the doorway')])),
],

speaking=[
 dict(title='The journey, told whole', genre='scripted model',
      rubric='Tell the journey of one tablet in six sentences, each tied to a time word.',
      how='Work in pairs. Read the model twice. Then close the book and tell it '
          'again. Every sentence must carry once, as, until or by the time at least '
          'four times across the six.',
      model=[('You', 'Once the tablet is swallowed, it lands in the stomach.'),
             ('You', 'The coating dissolves there, and the breaker pulls the core apart.'),
             ('You', 'Little is absorbed until the medicine reaches the gut.'),
             ('You', 'Once it crosses the gut wall, the bloodstream carries it everywhere.'),
             ('You', 'The liver takes its share first, and removal starts at once.'),
             ('You', 'The effect wears off as the level falls — and by the time the '
              'next dose is due, the level is near its dip.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Once the tablet is swallowed, it lands in the stomach.'),
                  ('R', 'Where does absorption actually happen?'),
                  ('L', 'Little is absorbed until the medicine reaches the gut.'),
                  ('R', 'Then tie the rest of the journey to the clock.')],
      frame=[['Change this', 'To this'],
             ['the tablet', 'a capsule'],
             ['lands in the stomach', 'opens in the stomach'],
             ['near its dip', 'at its lowest point'],
             ['the next dose is due', 'the evening dose comes']],
      fig=F.phrase_box('THE SIX SENTENCES', [
          ('Open the door', ['Once the tablet is swallowed, …']),
          ('Hold absorption back', ['Little is absorbed until …']),
          ('Cross and travel', ['Once it crosses the gut wall, …']),
          ('Fall with the level', ['The effect wears off as …',
                                   'By the time the next dose is due, …'])]),
      fig_cap='Six sentences, four time words. The clock is the skeleton of the story.',
      checklist=['the journey kept its order: stomach, gut, blood, liver, exit',
                 'you used once, as, until and by the time',
                 'the liver took its share before the body saw the dose',
                 'the story ended at the dip, not in the stomach']),
 dict(title='Why twice a day, across the counter', genre='register shift',
      rubric='Answer “why must I take it twice a day?” for a patient, with no curve '
             'and no technical terms.',
      how='Your partner asks the question and then asks “so what happens if I just '
          'take both in the morning?” Answer both in plain words, then check what '
          'survived by having them repeat it back. Then run it once more in your '
          'own words.',
      model=[('Patient', 'Why must I take it twice a day?'),
             ('You', 'Your body removes the medicine steadily, all day long.'),
             ('You', 'Two doses keep enough of it inside to work from morning to '
              'night.'),
             ('Patient', 'So what if I take both in the morning?'),
             ('You', 'Then there is too much inside in the morning and too little '
              'by night.'),
             ('You', 'Too much can harm you, and too little does nothing. Spacing '
              'them keeps you in the middle, where it works.')],
      frame=[['Change this', 'To this'],
             ['twice a day', 'three times a day'],
             ['from morning to night', 'around the clock'],
             ['too much inside', 'more than your body wants at once'],
             ['keeps you in the middle', 'your own closing picture']],
      fig=F.contrast('THE SAME ANSWER, TWO REGISTERS',
            'TO AN EXAMINER', ['Removal is continuous; dosing maintains the level.',
                               'The interval keeps the dip above the working line.',
                               'A doubled dose raises the peak toward harm.'],
            'TO A PATIENT', ['Your body removes it steadily, all day.',
                             'Two doses keep enough inside to work all day.',
                             'Both at once is too much now, too little later.'],
            'exact, for someone who must mark it', 'plain, for someone who must live it'),
      fig_cap='Same level, two listeners. The knowledge is one thing; the words change.',
      checklist=['no technical term crossed the counter',
                 'the answer stayed true to the curve',
                 'the doubled-dose question got the two-sided answer: harm now, '
                 'nothing later',
                 'your partner could repeat the idea back correctly']),
 dict(title='Defending the label line', genre='role-play with a task',
      rubric='Answer three hard questions about food and timing without guessing '
             'outside the journey.',
      how='Student A answers, Student B asks from the card. The rule of the game: '
          'what the journey explains, explain; what belongs to the specific '
          'medicine, hand to the pharmacist. Then swap.',
      model=[('Partner', 'Why does the label say before food? It is annoying.'),
             ('You', 'Food slows the stomach, so the medicine reaches the gut '
              'later and works later.'),
             ('Partner', 'I took it after lunch today. Is it lost?'),
             ('You', 'No. The journey still happens, a little slower. Carry on '
              'normally with the next one.'),
             ('Partner', 'Can I switch it to evenings forever?'),
             ('You', 'That question belongs to this medicine, not to the journey '
              '— the pharmacist can answer it for this one.')],
      conv=['Marcus Oyelaran', 'Dr Sofia Ricci'],
      conv_lines=[('L', 'Why does the label say before food?'),
                  ('R', 'Food slows the stomach, so the medicine arrives later.'),
                  ('L', 'And if a dose is taken late?'),
                  ('R', 'The journey still happens — slower, and the next dose '
                        'goes back to the label.')],
      conv_cap='The defence, with the lecturer asking the patient’s questions.',
      cards=[dict(who='Question card 1', brief='Ask why before food matters; whether a '
                  'late dose is lost; whether the time of day can be changed for good.'),
             dict(who='Question card 2', brief='Ask why the effect wears off by evening; '
                  'whether doubling the morning dose fixes it; what “steady level” '
                  'means in plain words.')],
      fig=F.step_sequence('THE ANSWER’S THREE MOVES',
            ['Explain with the journey: the gate, the doorway, the level.',
             'Reassure with the journey: one changed dose is a slower trip, not a '
             'disaster.',
             'Hand over what is not yours: this medicine’s own rules belong to '
             'the pharmacist.'],
            stop_points=[3],
            note='The marked move is the professional one: knowing where your '
                 'answer ends.'),
      fig_cap='Three moves. The third is what makes the first two safe.',
      checklist=['every explanation used the journey, not a guess',
                 'the late-dose answer reassured and returned to the label',
                 'the after-the-journey question was handed to the pharmacist',
                 'nobody was made to feel small for asking']),
],

reading=[
 dict(title='From mouth to bloodstream', genre='textbook extract',
      fig=F.step_sequence('THE JOURNEY, WITH ITS CLOCKS',
            ['Swallowed: seconds. The tablet lands in the stomach.',
             'Broken down: minutes. The coating dissolves; the breaker works.',
             'The gate opens: the stomach empties into the gut — food sets the pace.',
             'Absorbed: the medicine crosses the gut wall into the blood.',
             'First pass: the liver takes its share before the body sees the dose.',
             'Removed: liver and kidneys, dose by dose, from the first minute.'],
            note='Six stages, each with its own clock. The slowest clock rules the '
                 'journey.'),
      fig_cap='The swallowed dose, from the first second to the long goodbye.',
      pre=dict(rubric='Look at the stages. Find two things before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which stage does food control?',
                      'Who sees the medicine before the rest of the body does?']),
      text=[
       'A tablet is designed, as Unit 1 showed, down to the order in which its '
       'parts give way. But design ends at the mouth. From the first swallow, the '
       'tablet belongs to the body, and the body has its own timetable. This '
       'reading follows one ordinary swallowed dose from the mouth to the '
       'bloodstream, and the point of the journey is the clocks: every stage has '
       'one, and the slowest clock rules.',
       'The first stage is the quickest. Swallowed with water, the tablet reaches '
       'the stomach in seconds. There the work of Unit 1 plays out on schedule: '
       'the coating dissolves first, the breaker swells, and the core falls back '
       'into granules. Within minutes, the tablet as an object has stopped '
       'existing. What remains is medicine in solution, waiting.',
       'Waiting, because of the first surprise of this reading: the stomach, for '
       'most medicines, is a breaking room and not a doorway. Its walls absorb '
       'very little. Absorption — the crossing into blood that the whole journey '
       'exists for — happens almost entirely in the gut, the long tube after it. '
       'Between the breaking room and the doorway stands a gate, and the gate is '
       'the stomach’s own emptying.',
       'That gate is the stage that food controls. On an empty stomach the gate '
       'opens quickly, the medicine moves on, and the level in the blood begins '
       'to rise soon after the dose. After a large meal the same medicine can '
       'wait an hour or more. This is the honest meaning of the label line take '
       'on an empty stomach: it is not ceremony, it is a request to keep the '
       'gate clear so the dose arrives on time.',
       'Once through the gate, the medicine meets the gut wall, and the gut wall '
       'is built for exactly this kind of crossing. A very large folded surface, '
       'rich in blood, takes the dissolved medicine through in a steady '
       'flow. Here the word absorbed earns its meaning: the medicine '
       'is no longer in the tube that runs through the body; it is in the body, '
       'in the blood itself.',
       'Two practical notes ride on this stage, and both fit in one breath at '
       'a counter. Swallow a tablet with a full glass of water, standing or '
       'sitting up, and it reaches the stomach cleanly; swallow it dry, lying '
       'down, and it can wait minutes in the wrong place. And when a label '
       'names a clock time as well as a meal, the meal usually wins the '
       'argument, because the gate, not the clock on the wall, is what the '
       'label is really pointing at.',
       'Now the second surprise. The blood that leaves the gut does not travel '
       'first to the arm, or the head, or wherever the trouble is. It is '
       'collected into one vessel and delivered, all of it, to the liver. The '
       'liver inspects what arrives, changes many of them, and keeps a share. '
       'Only what survives this first pass flows on to the rest of the body. '
       'For some medicines the liver’s share is small; for others it is most of '
       'the dose, and the swallowed form must be many times larger than an '
       'injected one to deliver the same working amount.',
       'From the first minute, while absorption is still filling the blood, '
       'removal has already begun. The liver goes on changing the medicine into '
       'forms the body can let go; the kidneys filter the blood and pass the '
       'medicine, changed or unchanged, into the urine. Rise and fall are not '
       'two parts of the story; they are two hands working at once, and the '
       'level in the blood at any moment is simply the difference between them.',
       'That is why the reading ends by changing your unit of thought. You '
       'swallowed a tablet, but the body received a level: rising while '
       'absorption wins, peaking when the two hands balance, falling as removal '
       'takes over, and dipping lowest just before the next dose. Hold that '
       'curve in your mind. Next week two medicines will share one body, and '
       'everything that happens between them happens on that curve.'],
      source=('Introductory texts follow the oral dose from ingestion to '
              'circulation.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What rules the journey?  (the slowest clock)',
               pairs=[('What rules the journey?', 'the slowest clock'),
                      ('What is the stomach, for most medicines?', 'a breaking room, not a doorway'),
                      ('What is the gate?', 'the stomach’s own emptying'),
                      ('What does the label line really ask for?', 'keeping the gate clear'),
                      ('Where does all the gut’s blood go first?', 'to the liver'),
                      ('What is the level at any moment?', 'the difference between the two hands')])},
      post=dict(kind='short', rubric='Why is it built this way? Answer in a few words.',
               example='Why can a swallowed dose be larger than an injected one?  '
                       '(the liver keeps a share first)',
               pairs=[('Why can a swallowed dose be larger than an injected one?',
                       'the liver keeps a share of the swallowed dose first'),
                      ('Why does food delay the effect?',
                       'it holds the gate, so the dose reaches the gut later'),
                      ('Why are rise and fall not two parts?',
                       'absorption and removal work at the same time'),
                      ('Why change your unit of thought to the level?',
                       'the body receives a level, not a tablet')])),
 dict(title='One day of one medicine, read from the curve', genre='annotated record',
      fig=F.mini_table('THE DAY, AS THE LEVEL SEES IT',
            ['Time', 'Event', 'The level'],
            [['8.00', 'morning dose, before breakfast', 'starts to rise'],
             ['9.00', 'about the peak', 'highest of the morning'],
             ['14.00', 'midday, no dose', 'falling steadily'],
             ['19.30', 'evening dose, after supper', 'rising from the dip'],
             ['23.00', 'about the evening peak', 'a little below the morning’s'],
             ['7.30 next day', 'just before the next dose', 'the lowest point of all']],
            highlight=[5]),
      fig_cap='Twice a day, drawn as numbers. The lowest point comes just before '
              'the morning dose.',
      pre=dict(rubric='Look at the table. Find three things.',
               how='Twenty seconds. You will read about them next.',
               items=['when the level is highest', 'when it is lowest',
                      'which dose rises from a dip']),
      text=[
       'The table above is one ordinary day of one twice-daily medicine, written '
       'as the level would tell it. Reading it well is a skill this course will '
       'ask of you again and again, because patients live on this curve and '
       'their questions come straight off it.',
       'Begin at eight in the morning. The dose is taken before breakfast, on an '
       'empty stomach, and the gate is clear: the level starts to rise within '
       'the half hour. By about nine it is near its morning peak. Whatever this '
       'medicine does — help pain, steady a rhythm, calm a cough — it does most '
       'strongly in the hours around that peak.',
       'Through the middle of the day nothing is taken, and the two hands of '
       'the last reading do their quiet work: absorption has finished, removal '
       'continues, and the level falls steadily. By early evening the patient '
       'may notice the change. The question I feel it wearing off by teatime is '
       'not imagination; it is the curve, reported from the inside.',
       'The evening dose is taken at half past seven, after supper. Food holds '
       'the gate, so this rise is slower and the evening peak is gentler and a '
       'little lower than the morning’s. That is not a fault. For some '
       'medicines a softer evening peak is exactly what the prescriber wants, '
       'and the after-supper instruction is doing quiet work.',
       'Now the line that matters most. The lowest level of the whole day is '
       'not in the middle of the night; it is at half past seven the next morning, just before '
       'the next dose. The dip always lives there, at the end of the longest '
       'gap. If a medicine is going to fail, it fails at the dip; if a symptom '
       'is going to return, it returns there, in the early morning, before the '
       'first dose has had its half hour.',
       'This is why the spacing of doses matters as much as their size, and '
       'why the advice take them about twelve hours apart is not fussiness. '
       'Squeeze the two doses into the daylight hours — nine in the morning and '
       'six in the evening, say — and the overnight gap stretches to fifteen '
       'hours. The morning dip drops lower, and the early hours are where the '
       'medicine is weakest exactly when nobody is awake to notice.',
       'The curve also answers the question every patient asks sooner or '
       'later: I missed my evening dose — what now? Read it off the drawing. '
       'With no 19.30 dose, the level simply keeps falling through the '
       'evening, and the morning dip arrives lower than usual. For many '
       'medicines that means one flat night and nothing worse; for some it '
       'matters more. What the curve rules out is the frightened fix: a double '
       'dose in the morning piles a full rise on top of a low start and '
       'sends the peak higher than any planned day would allow. The general '
       'written answer — take the missed dose when you remember, unless the '
       'next one is close; never double up — is printed on most leaflets '
       'because it follows from the shape of the curve itself. Which '
       'medicines are the exceptions is, as always, the pharmacist’s call.',
       'There is also a quiet reason behind take it at the same times each '
       'day. A level that rises and falls on a fixed rhythm is easy to '
       'judge: the prescriber knows where the peak and the dip sit, and a '
       'complaint can be read against them. Doses taken at random times '
       'mix the curve up, and nobody can say any longer which hour is the '
       'dip. Routine, here, is information, not habit. It also adds a few quiet words of safety to every ordinary day.',
       'Read the day once more, backwards, and the curve becomes advice. A '
       'symptom at seven in the morning points at the dip, not at a failing '
       'medicine. A complaint that the evening dose feels weaker points at '
       'supper and the gate, not at the tablet. A patient who doubles the '
       'morning dose because the evening felt weak has raised the morning '
       'peak toward harm and left the overnight dip exactly where it was. '
       'Every one of those readings belongs, in the end, to the pharmacist '
       'and the prescriber — but you are learning the language they read in.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='When is the morning peak?  (about nine)',
               pairs=[('When is the morning peak?', 'about nine'),
                      ('Why is the evening rise slower?', 'food holds the gate'),
                      ('Where does the dip always live?', 'at the end of the longest gap'),
                      ('When does a failing medicine fail?', 'at the dip'),
                      ('What happens if both doses crowd into daylight?', 'the overnight gap stretches and the dip drops'),
                      ('What does a 7 a.m. symptom point at?', 'the dip, not a failing medicine')])},
      post=dict(kind='short', rubric='What is wrong? Write the better reading.',
               example='“The evening dose is weaker — the tablets are bad.”  (Supper '
                       'holds the gate; the rise is slower, not the tablet worse.)',
               pairs=[('“The evening dose is weaker — the tablets are bad.”',
                       'supper holds the gate; the rise is slower, not the tablet worse'),
                      ('“I feel it wearing off at teatime — imagination?”',
                       'no — the level is falling; that is the curve from the inside'),
                      ('“I doubled the morning dose to fix the evening.”',
                       'that raises the morning peak toward harm and leaves the dip alone'),
                      ('“Nine and six suit me better than eight and eight.”',
                       'the overnight gap stretches; the morning dip drops lower')])),
 dict(title='Why the student explains the journey and the pharmacist rules on the '
            'medicine', genre='professional guidance',
      fig=F.mini_table('TWO QUESTIONS THAT SOUND THE SAME',
            ['The question', 'Who answers it', 'Why'],
            [['why does food change this?', 'the journey — any student', 'it is the '
              'same for most swallowed medicines'],
             ['may I crush this tablet?', 'the pharmacist', 'it depends on this '
              'formulation'],
             ['why twice a day?', 'the journey — any student', 'removal is steady; '
              'spacing keeps the level up'],
             ['may I move my dose to evenings?', 'the pharmacist', 'it depends on '
              'this medicine and this patient']],
            highlight=[1, 3]),
      fig_cap='The line between journey questions and medicine questions. Learn to '
              'hear which one is being asked.',
      pre=dict(rubric='Answer from your own experience, in your own words.',
               how='One minute with your partner. Then compare your line with the '
                   'one this reading draws, and with how it is drawn in your own '
                   'country.',
               items=['Which medicine questions have you been asked by family, and '
                      'which could you honestly answer?',
                      'Where exactly does your knowledge end, in one sentence?']),
      text=[
       'A pharmacy student three weeks into this book already knows something '
       'true, useful and rare: how a swallowed medicine actually travels. '
       'Family and friends will discover this quickly, and the questions will '
       'start. This reading is about which of those questions are yours to '
       'answer, and why the line sits where it does.',
       'The journey of this unit — the stomach as breaking room, the gate, the '
       'gut as doorway, the liver’s first pass, the rise and fall of the level '
       '— is common to most swallowed medicines. It is anatomy and time, not '
       'the belonging of any one product. When a sister asks why her label says '
       'before food, the journey answers: food holds the gate, the medicine '
       'arrives late, the effect starts late. You can give that answer whole, '
       'and giving it is good practice for the counter you will one day run.',
       'But hear what happens when the question shifts by one word. May I take '
       'it after food anyway? Now she is not asking about the journey; she is '
       'asking about her medicine, her dose, her body. For some medicines the '
       'late start matters little. For a few it matters greatly. Which is '
       'which is written in the product’s own information and read with a '
       'professional eye — and that eye, for now, is the pharmacist’s, not '
       'yours.',
       'The same line runs through every favourite question. Why twice a day '
       'is the curve, and yours. Can I skip the evening dose on Fridays is '
       'this medicine, and not. What does wearing off feel like is the level '
       'falling, and yours. Should I increase the dose because it wears off is '
       'the prescriber’s, full stop. Notice the pattern: the journey explains; '
       'the professional decides. A student who explains is helping. A student '
       'who decides is practising without a licence, however kind the voice.',
       'Watch the line work in one kitchen conversation. A neighbour says: my '
       'new tablets say one in the morning — but I feel nothing until '
       'lunchtime. Is that normal? The journey answers the first half '
       'freely: a swallowed dose needs time to cross into the blood, and '
       'the level climbs for an hour or more before the effect shows. A '
       'student can say that whole, and should. But is MY delay normal for '
       'THIS tablet — that half belongs to the product and the prescriber, '
       'and the honest answer is: for many medicines yes, and the '
       'pharmacist can tell you for yours. Notice that the student has not '
       'been useless. She has learned why the delay exists, stopped '
       'fearing it, and knows which door to knock on next.',
       'On placement the same discipline earns trust faster than any '
       'display of knowledge. A supervisor who hears a student say the '
       'journey part cleanly and then stop, exactly at the line, knows the '
       'student can be trusted near patients, and says so in the report that '
       'follows the placement home. A student who crosses the line, '
       'even correctly, teaches the supervisor to watch them instead.',
       'There is a sentence for the handover, and it is worth learning as a '
       'set phrase: that question belongs to this medicine, not to the journey — '
       'the pharmacist can answer it for this one. Said warmly, it does three '
       'things at once. It answers honestly. It teaches the asker that '
       'medicines differ. And it shows the asker where good answers live, '
       'which may be the most useful thing a student ever teaches a family.',
       'None of this is just politeness. The division is how the '
       'profession keeps patients safe while it trains its next generation: '
       'students gather and explain, clinicians weigh and decide. Where '
       'exactly a country draws the student’s line — what you may say on a '
       'placement, under whose eye — is set by local law and by each school’s '
       'own rules. The habit underneath is portable everywhere: explain the '
       'journey freely, and hand the medicine to the one who holds it.'],
      source=('Students explain general principles; decisions on specific '
              'medicines rest with the responsible clinician.',
              'General professional principle, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What is common to most swallowed medicines?  (the journey)',
               pairs=[('What is common to most swallowed medicines?', 'the journey'),
                      ('What changes when the question shifts by one word?', 'it becomes a medicine question'),
                      ('Who reads the product’s own information with a professional eye?', 'the pharmacist'),
                      ('What is the pattern?', 'the journey explains; the professional decides'),
                      ('What does the handover sentence teach?', 'that medicines differ, and where answers live'),
                      ('Who sets the student’s exact line?', 'local law and each school’s rules')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in ten words or '
                 'fewer.',
          how='Then sort yesterday’s questions from your own family into the two '
              'columns.',
          example='The journey is common to most swallowed medicines.  —  true',
          bank=['the journey explains', 'the professional decides', 'one word can '
                'shift the question', 'the handover sentence', 'local rules draw '
                'the line'],
          bank_head='What the reading said, in five lines',
          pics=['speech', 'person', 'balance', 'tick'],
          pairs=[('A student may decide whether a late dose matters for a '
                  'specific medicine.', 'false — that is the pharmacist’s call'),
                 ('“Why twice a day?” is a journey question.', 'true'),
                 ('“Can I skip Fridays?” is a journey question.',
                  'false — it belongs to this medicine'),
                 ('The handover sentence answers, teaches and directs.', 'true'),
                 ('The student’s line is identical in every country.',
                  'false — local law and schools draw it')])),
],

writing=[
 dict(title='The process paragraph', genre='examination paragraph',
      rubric='Write one paragraph: the journey of a swallowed dose, in order, with '
             'its time words.',
      how='Use the model’s shape: the door, the hold, the crossing, the first pass, '
          'the level. At least four time clauses.',
      fig=F.form_annotated('THE PARAGRAPH, AS A MARKER READS IT', 'FIVE MOVES',
            [('The door', 'once it is swallowed — the journey opens'),
             ('The hold', 'little is absorbed until the gut'),
             ('The crossing', 'the gut wall, into the bloodstream'),
             ('The first pass', 'the liver takes its share first'),
             ('The level', 'rises, peaks, falls — by the time the next dose is due, '
              'the dip')],
            callouts=[(1, 'the marks live in the time clauses'),
                      (4, 'end on the level, not in the stomach')]),
      fig_cap='Five moves. A marker ticks the clocks as they land.',
      model=['Once the tablet is swallowed, it lands in the stomach, where the '
             'coating dissolves and the core breaks down. Little is absorbed '
             'until the medicine reaches the gut, because the stomach is a '
             'breaking room rather than a doorway. Once the medicine crosses '
             'the gut wall into the bloodstream, it is carried everywhere — but '
             'the liver sees it first and takes its share. From the first '
             'minute the body is also removing it, so the level rises, peaks, '
             'and falls as removal wins. By the time the next dose is due, the '
             'level is near its dip, which is why the spacing of doses matters '
             'as much as their size.'],
      scaffold=['The door, with once', 'The hold, with until', 'The crossing',
                'The first pass', 'The level, with as and by the time'],
      checklist=['the journey kept its order from mouth to level',
                 'you used once, as, until and by the time',
                 'the liver’s first pass appeared before the effect',
                 'the paragraph ended on the level and the spacing']),
 dict(title='The curve, described in words', genre='data description',
      rubric='Describe the day in the curve table from reading 2, in five sentences.',
      how='Numbers and time words only — no feelings. A reader who never saw the '
          'table should be able to redraw it.',
      fig=F.mini_table('WHAT A CURVE SENTENCE CARRIES',
            ['Part', 'A weak sentence', 'A strong sentence'],
            [['the rise', 'it goes up in the morning', 'after the 8.00 dose, the '
              'level rises to a peak by about 9.00'],
             ['the fall', 'it gets less later', 'through the afternoon the level '
              'falls steadily, with no dose until 19.30'],
             ['the dip', 'it is low at night', 'the lowest level of the day comes '
              'at 7.30, just before the morning dose']],
            highlight=[2]),
      fig_cap='Strong curve sentences carry a time, a direction and a reason.',
      model=['After the 8.00 dose, taken before breakfast, the level rises '
             'within the half hour and reaches its morning peak by about 9.00. Through the '
             'middle of the day it falls steadily, since removal continues and '
             'no dose is taken. The 19.30 dose, taken after supper, rises more '
             'slowly, and the evening peak sits a little below the morning’s. '
             'Overnight the level falls through the longest gap of the day. '
             'The lowest point comes at about 7.30 the next morning, just '
             'before the first dose.'],
      scaffold=['The morning rise, with its times', 'The daytime fall, with its reason',
                'The evening rise, and why it is slower', 'The overnight fall',
                'The dip, placed exactly'],
      checklist=['every sentence carries at least one clock time',
                 'rises and falls each got a reason',
                 'the evening peak was compared with the morning’s',
                 'the dip was placed just before the morning dose']),
 dict(title='The answer to the patient, in writing', genre='plain-language explanation',
      rubric='Write five plain sentences answering: why must I take this twice a day, '
             'and why not both doses at breakfast?',
      how='No technical terms at all. Every sentence must stay true to the curve. '
          'Imagine the reader is a busy adult who will read it once.',
      fig=F.contrast('ONE QUESTION, TWO WRITTEN ANSWERS',
            'THE TEXTBOOK', ['Removal is continuous; the interval maintains the level.',
                             'A doubled morning dose raises the peak and leaves the '
                             'overnight dip unchanged.',
                             'Spacing doses controls both peak and dip.'],
            'THE PATIENT PAGE', ['Your body clears the medicine steadily, all day '
                                 'and all night.',
                                 'Two spaced doses keep enough inside to work round '
                                 'the clock.',
                                 'Both at breakfast is too much at once, and nothing '
                                 'left by night.'],
            'true, and closed to outsiders', 'the same truth, open to everyone'),
      fig_cap='Both columns are correct. Only one helps the person who asked.',
      model=['Your body removes this medicine steadily, through the day and the '
             'night.',
             'One dose does not last twenty-four hours.',
             'Two doses, spaced out, keep enough inside you to work all day and '
             'all night.',
             'If you take both at breakfast, there is too much in the morning — '
             'and too little by bedtime.',
             'Space them about twelve hours apart, and the medicine can do its '
             'job quietly all the time.'],
      scaffold=['The body removes it steadily', 'One dose does not last',
                'Two spaced doses hold it', 'Both at once: too much, then too little',
                'The closing advice'],
      checklist=['no technical term appears anywhere',
                 'each sentence is true to the curve',
                 'the both-at-breakfast question got its two-sided answer',
                 'a busy adult could read it once and do the right thing']),
],

review_intro='Five activities, one for each skill. None of them repeats a task you have '
             'already done: the terms are the same, the sentences are new. Do them in '
             'order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The journey, in order',
   kind='order', rubric='Put the six events of one swallowed dose in the order they '
                        'happen.',
   how='Then say which event the patient can feel, and which they never notice.',
   example='The tablet lands in the stomach.  —  1',
   bank=['the landing', 'the breakdown', 'the gate', 'the crossing', 'the first pass',
         'the removal'],
   bank_head='The six events these lines describe',
   pics=['drop', 'send', 'balance', 'clock'],
   pairs=[('The tablet lands in the stomach and the coating dissolves.', '1'),
          ('The breaker pulls the core apart into granules.', '2'),
          ('The stomach empties the medicine into the gut.', '3'),
          ('The medicine crosses the gut wall into the blood.', '4'),
          ('The liver takes its share before the body sees the dose.', '5'),
          ('The kidneys pass the medicine out into the urine.', '6')],
   fig=F.step_sequence('ONE DOSE, SIX EVENTS',
     ['Lands and breaks down.', 'Granules in solution.', 'Through the gate.',
      'Across the doorway.', 'The liver’s first pass.', 'Out, by the kidneys.'],
     stop_points=[3],
     note='The marked step is the one food controls. Everything after it follows '
          'the body’s own clock.'),
   fig_cap='The six events, once they are in the right order.'),
 dict(skill='listening', title='Four things from 5.1 that you did not write down',
   kind='choice', rubric='Listen to 5.1 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These are not the '
       'questions you answered in part 5.',
   example='The lecture opens with   a) last week   b) a joke   c) a warning.   Answer: a',
   bank=['the injected dose', 'the two lines', 'the tutorial', 'the real question'],
   bank_head='The four small things to listen for this time',
   pics=['speech', 'counttriangle', 'clock', 'tick'],
   pairs=[('A swallowed dose can be larger than an injected one because of   '
           'a) the stomach   b) the first pass   c) the kidneys', 'b'),
          ('Too high, and the medicine   a) does nothing   b) harms   c) waits', 'b'),
          ('This week’s tutorial task is to   a) press tablets   b) draw one level   c) read labels', 'b'),
          ('The real question behind “how long until it works” is about   '
           'a) the price   b) the level and its direction   c) the colour', 'b')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the journey’s stations', 'why injected doses differ'],
      ['the first surprise', 'what the two lines mean'],
      ['the level idea', 'what the tutorial will ask']]),
   fig_cap='The same recording, listened to for different things.'),
 dict(skill='speaking', title='The worried caller',
   rubric='Reassure somebody who took a dose at the wrong time — without deciding '
          'anything that is not yours.',
   how='Student B telephones: they took their before-food tablet after a big lunch '
       'and are frightened. Explain with the journey, reassure, and hand the '
       'one real question to the pharmacist. Three minutes, then swap. Say the '
       'handover sentence in your own words.',
   model=[('Partner', 'I took it after lunch — the box says before food. Have I '
           'poisoned myself?'),
          ('You', 'No. Food slows the journey; it does not turn the medicine '
           'into something else.'),
          ('You', 'It will reach your blood later than usual, and a little more '
           'gently.'),
          ('You', 'Take the next dose exactly as the label says, at the normal '
           'time.'),
          ('Partner', 'Should I take an extra one to catch up?'),
          ('You', 'That question belongs to this medicine — let me pass you to '
           'the pharmacist for it. Never add a dose on your own.')],
   checklist=['the first sentence removed the fear, truthfully',
              'the explanation used the gate and the journey, not guesses',
              'the next-dose advice returned to the label',
              'the extra-dose question was handed over, with the never said '
              'plainly'],
   fig=F.conversation('THE CALL THAT ENDS CALMLY',
     dict(name='You', role='pharmacy student, on placement', skin='2', hair='black',
          style='short', tunic='teal'),
     dict(name='The caller', role='took the dose after lunch', skin='4', hair='brown',
          style='tied', tunic='plum'),
     [('R', 'I took it after lunch — the box says before food. Have I poisoned '
       'myself?'),
      ('L', 'No. Food slows the journey; it does not change the medicine.'),
      ('L', 'It will reach your blood later than usual, a little more gently.'),
      ('L', 'Take the next dose exactly as the label says.'),
      ('R', 'Should I take an extra one to catch up?'),
      ('L', 'That belongs to this medicine — the pharmacist will answer it. '
       'Never add a dose on your own.')],
     note='Reassure with the journey; hand the decision to the one who holds it.'),
   fig_cap='The reassurance that knows exactly where it ends.'),
 dict(skill='writing', title='The same paragraph, for a different door',
   rubric='Write the process paragraph for a medicine placed under the tongue.',
   how='Not the paragraph from part 8. Under the tongue, the medicine crosses '
       'directly into the blood through the mouth’s thin lining — and so it '
       'skips two stations. Name what is skipped and what that changes.',
   model=['Once the tablet is placed under the tongue, it dissolves in the '
          'mouth, and the medicine crosses the thin lining directly into the '
          'bloodstream. It never enters the stomach, so no gate holds it, and '
          'food makes no difference to its timing. More striking still, the '
          'blood from the mouth does not pass through the liver first: there '
          'is no first pass, and none of the dose is taken before it works. '
          'For both reasons the effect begins within minutes, and a small '
          'dose does work that a swallowed dose many times larger would do. '
          'The level still rises and falls as always — only the doors in are '
          'different.'],
   scaffold=['The new door, with once', 'What is skipped: the gate',
             'What is skipped: the first pass', 'What that changes: speed and size',
             'What stays the same: the level'],
   checklist=['both skipped stations were named',
              'the speed and the smaller dose were both explained',
              'the unchanged ending — the level — closed the paragraph',
              'a marker could tick the five moves in order'],
   fig=F.mini_table('TWO DOORS, SIDE BY SIDE',
     ['Property', 'Swallowed', 'Under the tongue'],
     [['the gate', 'the stomach’s emptying, set by food', 'none — no stomach'],
      ['the first pass', 'the liver takes its share', 'none — straight to the blood'],
      ['speed', 'half an hour and more', 'minutes'],
      ['dose size', 'larger, to survive the journey', 'small — nothing is lost '
       'on the way']],
     highlight=[1]),
   fig_cap='What the second door buys, and why the dose can be so much smaller.'),
 dict(skill='reading', title='Journey question or medicine question?',
   kind='sort', rubric='Write J for a question the journey answers, and M for one '
                       'that belongs to the specific medicine.',
   columns=('J', 'M'),
   how='The journey is common to most swallowed medicines; the medicine’s own '
       'rules are not. Then write one question of each kind that you have '
       'actually been asked, in your own words.',
   example='Why does food make it slower?  —  J',
   bank=['anatomy and time', 'this product’s rules', 'the level’s shape',
         'this patient’s case'],
   bank_head='What each question is really made of',
   pics=['send', 'balance', 'speech', 'form'],
   pairs=[('Why does food make it slower?', 'J'),
          ('May I crush this tablet into soft food?', 'M'),
          ('Why do I feel it wearing off before the next dose?', 'J'),
          ('Can I move my dose to the evening for good?', 'M'),
          ('Why is the swallowed dose bigger than the injection?', 'J'),
          ('Should the dose go up, since it wears off early?', 'M')],
   fig=F.contrast('TWO QUESTIONS THAT SOUND THE SAME',
     'THE JOURNEY ANSWERS', ['Why does food slow it down?',
                             'Why twice a day?',
                             'Why is the injection smaller?'],
     'THE PROFESSIONAL ANSWERS', ['May I crush this one?',
                                  'May I move my dose for good?',
                                  'Should my dose go up?'],
     'anatomy and time — yours to explain', 'this medicine, this patient — '
     'theirs to decide'),
   fig_cap='One word can move a question across the line. Learn to hear it move.'),
],

fluency=dict(
  title='The journey, three times',
  rubric='Tell the whole journey out loud, to three different partners.',
  how='Four minutes with the first partner, three with the second, two with the '
      'third. Say the same journey every time. Nothing new goes in.',
  content=['Open the door: once it is swallowed, the stomach breaks it down.',
           'Hold it back: little is absorbed until the gut.',
           'Cross: through the gut wall, into the bloodstream.',
           'The first pass: the liver takes its share before the body sees it.',
           'The level: rises, peaks, falls as removal wins; the dip comes just '
           'before the next dose.',
           'End on the rule: a dose is not an event — it is a level, kept '
           'inside two lines.'],
  words=['to absorb', 'the gut', 'the bloodstream', 'the liver', 'the kidneys',
         'the level', 'to remove', 'to wear off'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can tell the journey from memory with its clocks in place, which is '
        'the explanation every counter, every ward and every examiner will ask '
        'you for.',
  ask='Which station lost its time word first when you spoke faster, and what '
      'does that tell you to drill?',
  icons=['send', 'balance', 'counttriangle', 'clock']),

cases_intro='Three short cases from the first term. Each one can be answered in '
            'more than one way. Work in threes. Say what you would do, and give a '
            'reason every time. The words you need are under each case.',
cases=[
 dict(tier='B', title='The uncle who doubles the morning dose',
  situation=['At a family lunch, Lina’s uncle says his twice-daily tablet “wears '
             'off by evening”, so for the last week he has been taking both '
             'doses at breakfast. He feels fine and is rather pleased with his '
             'solution.',
             'Lina knows the curve: the doubled morning dose raises the peak, '
             'and the overnight dip stays exactly where it was. She also knows '
             'she is a student, and that the dose belongs to the prescriber.'],
  who=['Lina Petrova'],
  facts=['The uncle has changed his own dosing and is pleased with it.',
         'Doubling the morning dose raises the peak toward harm.',
         'The overnight dip — his real complaint — is not helped at all.',
         'The dose and its timing belong to the prescriber, not to Lina.'],
  question='What can Lina say that is true, useful and hers to say — and what '
           'must she hand over?',
  questions=['What has the uncle actually diagnosed correctly, and what has he '
             'got wrong?',
             'What is the one sentence that explains why his fix does not fix it?',
             'Who should he see, and what exactly should he tell them?'],
  words=['the level', 'the peak', 'the dip', 'to wear off', 'to remove'],
  language=[('Explaining the miss', ['Both at breakfast is more in the morning — '
                                     'and nothing new by night.',
                                     'The wearing off you feel is the level '
                                     'falling, and your fix does not reach it.']),
            ('Handing it over', ['Wearing off early is worth telling your '
                                 'prescriber — they can change the plan safely.',
                                 'Please do not keep doubling it meanwhile.'])],
  how='In threes. Five minutes. One person writes the chosen sentences down, '
      'word for word.',
  point='You can respect a patient’s real observation while undoing his unsafe '
        'fix, and route him to the right door.',
  ask='Say your group’s two sentences to the uncle, at lunch-table speed.',
  note='The uncle noticed something real. The decision on the dose is the '
       'clinician’s; the explanation of the curve is yours.',
  icons=['person', 'counttriangle', 'speech', 'tick'],
  guidance=('Common practice', 'Patients report wearing-off to the prescriber; '
            'doses are not self-adjusted',
            'General professional guidance, 2025–2026.')),
 dict(tier='C', title='The study group’s beautiful wrong diagram',
  situation=['A classmate has drawn a journey diagram for the study group: '
             'mouth, stomach, blood, body — with absorption happening in the '
             'stomach and no liver anywhere. It is beautifully drawn and he has '
             'printed six copies.',
             'The test is on Friday. The group likes the diagram because it is '
             'simple, and the classmate is proud of the work.'],
  who=['Marcus Oyelaran'],
  facts=['The diagram skips the gut and the liver entirely.',
         'Absorption is drawn in the stomach, which the lecture called a '
         'breaking room.',
         'Six copies are already printed and the group likes them.',
         'The test on Friday will ask about the first pass.'],
  question='How does Marcus correct the diagram without burying the classmate '
           'who made it?',
  questions=['What is right in the diagram, and does Marcus say so first?',
             'What are the two missing stations, and what does each one cost '
             'on Friday?',
             'What happens to the six printed copies?'],
  words=['the gut', 'the liver', 'to absorb', 'the bloodstream', 'the first pass'],
  language=[('Crediting first', ['The order is right, and the drawing is clear.',
                                 'Two stations are missing, and one of them is '
                                 'on the test.']),
            ('Fixing forward', ['Add the gut as the doorway and the liver before '
                                'the body.',
                                'Redraw once together — the drawing hand is '
                                'yours, the stations are the lecture’s.'])],
  how='In threes. Five minutes. One person is the classmate and says how the '
      'correction felt.',
  point='You can fix a shared study tool before it teaches six people the same '
        'mistake, and keep its maker on your side.',
  ask='Say the crediting sentence and the correcting sentence, back to back.',
  note='The diagram is simple — that is its strength and its fault. Keep the virtue.',
  icons=['form', 'speech', 'person', 'tick']),
 dict(tier='C', title='The post that says food “blocks” medicines',
  situation=['Lina’s sister shares a post: “Never take medicine with food — '
             'food BLOCKS absorption and your tablets do nothing.” It has '
             'thousands of shares. Her sister now takes everything on an '
             'empty stomach, including the one tablet her own label says to '
             'take with food.',
             'The post is built on a half-truth from this very unit: food does '
             'slow the gate for many medicines.'],
  who=['Lina Petrova'],
  facts=['The true half: food slows stomach emptying and can delay absorption.',
         'The false step: slower is not blocked, and some labels want food '
         'there.',
         'Her sister has stopped following her own label because of the post.',
         'She will read one short answer, not a lecture.'],
  question='What does Lina write back, in three sentences her sister will read '
           'and act on?',
  questions=['Which half of the post must be conceded, and in which sentence?',
             'Where exactly does the post go wrong?',
             'What is the one action sentence at the end?'],
  words=['to absorb', 'the gut', 'the level', 'on an empty stomach', 'the label'],
  language=[('Agreeing with the true half', ['It is true that food slows many '
                                             'medicines down.']),
            ('Breaking the false step', ['Slower is not blocked — the medicine '
                                         'still arrives.',
                                         'Some medicines are made to travel '
                                         'with food; your label asks for it.']),
            ('The action line', ['Follow your own label, not the post.'])],
  how='In threes. Five minutes. Write the three sentences, then read them at '
      'message speed.',
  point='You can return a label its authority with three sentences, agreeing '
        'first and correcting second.',
  ask='Read your three sentences aloud exactly as the reply would be sent.',
  note='The post wins if the answer is a lecture. Three sentences, then stop.',
  icons=['phone', 'speech', 'send', 'tick']),
],

end_fig_title='THE JOURNEY, IN ONE PICTURE',
end_fig_steps=['Once it is swallowed, the stomach breaks it down — a breaking '
               'room, not a doorway.',
               'The gate: the stomach empties, and food sets the pace.',
               'Little is absorbed until the gut; there the medicine crosses '
               'into the blood.',
               'The liver takes its share first — the first pass.',
               'The level rises, peaks and falls as removal wins; the dip comes '
               'just before the next dose.',
               'Keep the rule: a dose is not an event — it is a level, kept '
               'inside two lines.'],
end_fig_note='Six steps. If you only remember one, remember the level.',
end_fig_cap='The whole of Unit 2 on one page.',

# ---- what closes each part, and the space it has to fill -----------------
p1_recap=['You have guessed how long a tablet takes to work, and met the real '
          'clocks behind the guess.',
          'You have seen the five stations, and the one idea that replaces the '
          'tablet: the level.'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['send', 'balance', 'counttriangle', 'clock'],
p2_recap=['Eight terms you can now use: to absorb, the gut, the bloodstream, the '
          'liver, the kidneys, the level, to remove, to wear off.',
          'Ten sentences that carry a tablet from the first swallow to the last '
          'trace.',
          'One rule to keep: a dose is not an event; it is a level.'],
p2_ask='Which three of the eight terms would you need to explain “why twice a '
       'day”?',
p3_recap=['You have gone from knowing a term when you see it to using it yourself.',
          'Every term in this part comes back in the listening, so say them out '
          'loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['send', 'drop', 'balance', 'speech'],
p4_recap=['Once opens the door, as ties two changes, until holds one back, and by '
          'the time lets one event beat another.',
          'A process without its clocks is a pile of facts. The time words are '
          'what make it a journey.'],
p4_ask='Say the journey’s first and last sentences, and hear the clock in each.',
p10_recap=['You can tell the journey with its clocks, read a day off the curve, '
           'answer “why twice a day” in plain words, and hear the line between '
           'journey questions and medicine questions.',
           'You can write the three descriptions: the process, the curve, and '
           'the patient page.',
           'Unit 3 puts two medicines in one body. The journey becomes a '
           'conversation, and the level grammar runs under all of it.'],
p10_ask='Tell the six-sentence journey to the person next to you, from memory.',
)

for _i, _pt in enumerate([
    'You now know the lecture’s two surprises — the stomach is not the doorway, '
    'and the liver sees the dose first — and the change of mind that follows: '
    'think in levels.',
    'You now know how to read a curve as a story: the rise, the peak, the fall, '
    'the dip — and why the second peak stands on what is left of the first.',
    'You now know what the food lines on a label are really doing, and what to '
    'say when a dose is taken at the wrong time.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What were the two surprises, in the order they came?'
U['listening'][1]['ask'] = 'Why is the second peak higher, and when does the level '\
                           'become steady?'
U['listening'][2]['ask'] = 'What are the two with-food reasons, and who rules on a '\
                           'specific medicine?'

for _i, _pt in enumerate([
    'You can tell the journey from memory with its clocks in place, station by '
    'station.',
    'You can carry the curve across the counter in plain words, and answer the '
    'doubled-dose question with both of its sides.',
    'You can explain freely and still know exactly where your answer ends.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A journey text is built on clocks: every stage has one, and the slowest '
    'clock rules.',
    'A curve is a day written as numbers. Read it forwards it is physiology; '
    'read it backwards it is advice.',
    'The journey explains; the professional decides. One word can move a '
    'question across that line.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A process paragraph earns its marks clock by clock: once, until, as, by '
    'the time.',
    'A curve description carries a time, a direction and a reason in every '
    'sentence.',
    'Plain language that stays true to the curve is the hardest register in '
    'this book, and the one patients remember.']):
    U['writing'][_i]['point'] = _pt
