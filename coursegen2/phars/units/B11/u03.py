# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='B1.1',
title='Why Two Medicines Meet',
strap='CEFR B1.1  ·  Grammar: conditions: if + present, present; if + present, will; '
      'unless  ·  One body, two journeys, four meeting places',
threads={'domain': ['the interaction', 'the meeting places', 'the medicines list'],
         'function': ['stating rules', 'predicting', 'warning with conditions']},
can_do=['name the four places where two medicines can meet, in journey order',
        'state a rule with the zero conditional: if one binds the other, less is '
        'absorbed',
        'predict with the first conditional: if you take them together, the level '
        'will climb',
        'gather a whole medicines list, including what nobody calls a medicine',
        'write an interaction paragraph a marker can follow, and hand the decision '
        'to the clinician'],
recycles='the journey of Unit 2: the gut, the liver, the kidneys and the level — '
         'every meeting place is a station you already know',
prepares='Unit 4, where the dose is set — and why it is not a guess',

warm=['Two medicines are swallowed at the same breakfast. Where, in the body, '
      'could they get in each other’s way?',
      'Why does a pharmacist ask what else you take — including things you do not '
      'call medicines?',
      'Have you ever been told to leave hours between two medicines? What do you '
      'think the hours were for?'],
warm_fig=F.step_sequence('FOUR MEETING PLACES, IN JOURNEY ORDER',
    ['In the gut: one medicine binds the other, and less is absorbed.',
     'At the liver: one slows the workers that remove the other — the level '
     'climbs.',
     'At the same job: two medicines push the same door — the effect doubles.',
     'At the kidneys: one slows the washing-out of the other — the level stays '
     'high.'],
    note='Four places, all on Unit 2’s map. An interaction is a journey event.'),
warm_fig_cap='The four meeting places. Nothing here is new geography — only new '
             'company on the same road.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE MEETING',
    [('an interaction','superimposed'),('to bind','superimposed'),('to block','cross'),
     ('the medicines list','form'),('to separate','clock')], cols=5,
    note='Five words. You will use all five about one patient by the end of this '
         'unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A four-step figure of the places where two medicines meet: binding in '
             'the gut, slowed removal at the liver, the same job pushed twice, and '
             'slowed washing-out at the kidneys.',

preview_intro='Everything in this unit uses these eight terms and these ten sentences. '
              'Read this page first. Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 3',
set_fig_cap='The eight terms you will be able to use by the end of this unit.',
set=[
 dict(term='an interaction', pos='noun', thread='domain',
      definition='what happens when one medicine changes what another does',
      example='An interaction is a journey event: two medicines meeting at one '
              'station.',
      collocation='a drug interaction  ·  check for interactions', recycle=[3, 4, 10]),
 dict(term='to interact', pos='verb', thread='domain',
      definition='to change what another medicine does',
      example='These two interact: one slows the removal of the other.',
      collocation='interact with  ·  known to interact', recycle=[3, 5, 9]),
 dict(term='to bind', pos='verb', thread='domain',
      definition='to stick to another substance so it cannot cross into the blood',
      example='If one medicine binds the other in the gut, less is absorbed.',
      collocation='bind in the gut  ·  binds to it', recycle=[3, 4, 7]),
 dict(term='to block', pos='verb', thread='domain',
      definition='to stand in the way of a doorway or a worker',
      example='Some medicines block the liver’s workers, and the level of the '
              'other climbs.',
      collocation='block the workers  ·  blocked at the liver', recycle=[3, 5, 8]),
 dict(term='to double up', pos='verb', thread='domain',
      definition='to push the same job twice, from two medicines at once',
      example='If two medicines do the same job, the effect can double up.',
      collocation='double up on  ·  the same job, doubled', recycle=[3, 6, 9]),
 dict(term='the medicines list', pos='noun', thread='function',
      definition='everything a person takes — prescribed, bought, or brewed',
      example='The checker is only as good as the medicines list it is given.',
      collocation='a whole medicines list  ·  gather the list', recycle=[3, 6, 10]),
 dict(term='to separate', pos='verb', thread='function',
      definition='to leave hours between two medicines so they do not meet',
      example='Unless you separate them by two hours, they meet in the gut.',
      collocation='separate the doses  ·  separated by two hours', recycle=[3, 7, 10]),
 dict(term='to flag', pos='verb', thread='function',
      definition='to mark a pair of medicines as one to look at',
      example='The checker flags the pair; the pharmacist judges it.',
      collocation='flag an interaction  ·  flagged by the system', recycle=[3, 8, 9]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the workers', definition='this book’s plain name for the liver’s '
      'enzymes, which change and remove medicines',
      example='Block the workers, and the level of their medicine climbs.'),
 dict(term='an enzyme', definition='the label word for a worker — you will meet it '
      'in pharmacology',
      example='The lecture says workers; the textbook says enzymes.'),
 dict(term='an over-the-counter medicine', definition='a medicine bought without a '
      'prescription',
      example='An over-the-counter painkiller is still a medicine on the list.'),
 dict(term='a herbal remedy', definition='a plant preparation taken for health',
      example='A herbal remedy can block workers as strongly as a tablet.'),
 dict(term='the checker', definition='the computer system that flags known pairs',
      example='The checker flags; it does not decide.'),
 dict(term='the pair', definition='the two medicines that are flagged together',
      example='Every flagged pair gets a human look.'),
 dict(term='the warning', definition='the checker’s note about a flagged pair',
      example='A warning is a question, not a verdict.'),
 dict(term='the timing', definition='when each medicine is taken in the day',
      example='Sometimes the whole answer is timing: morning for one, night for '
              'the other.'),
 dict(term='the juice', definition='this unit’s stand-in for foods that block '
      'workers — some real juices do',
      example='One glass of the wrong juice can hold a level up all day.'),
 dict(term='to withhold', definition='to hold a medicine back until a question is '
      'answered',
      example='Only the clinician decides to withhold a dose.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry two medicines from one breakfast to one '
               'safe plan.',
phrases=[
 ('Stating the rules of the body',
  ['If one medicine binds the other in the gut, less is absorbed.',
   'If a medicine blocks the liver’s workers, the level of the other climbs.',
   'If two medicines do the same job, the effect can double up.']),
 ('Predicting for one patient',
  ['If you take them at the same breakfast, they will meet in the gut.',
   'If we separate them by two hours, they will not meet at all.',
   'Unless the list is whole, the checker will miss the pair.']),
 ('Gathering the list',
  ['What else do you take — anything bought, or brewed, or borrowed?',
   'An over-the-counter painkiller is still a medicine on this list.']),
 ('Handing it over',
  ['The checker flags the pair; the pharmacist judges it — and the prescriber '
   'decides.']),
],
phrase_note='Zero conditional for the body’s rules; first conditional for this '
            'patient’s tomorrow. Keep each to its job.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the meeting-places figure above. Do this before you read anything else '
      'in this unit.',
  pairs=[('an interaction', 'one medicine changing what another does'),
         ('to bind', 'to stick to another substance in the gut'),
         ('to block', 'to stand in the way of a doorway or a worker'),
         ('to double up', 'to push the same job twice'),
         ('the medicines list', 'everything a person takes'),
         ('to separate', 'to leave hours between two medicines')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The checker flags the pair; the pharmacist judges it.',
      how='The eight terms are on the preview page.',
      pairs=[('An ____________ is a journey event: two medicines meeting at one '
              'station.', 'interaction'),
             ('These two ____________: one slows the removal of the other.', 'interact'),
             ('If one medicine ____________ the other in the gut, less is absorbed.', 'binds'),
             ('Some medicines ____________ the liver’s workers.', 'block'),
             ('If two medicines do the same job, the effect can ____________ up.', 'double'),
             ('The checker is only as good as the medicines ____________ it is given.', 'list'),
             ('Unless you ____________ them by two hours, they meet in the gut.', 'separate'),
             ('The checker ____________ the pair; the pharmacist judges it.', 'flags')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does not, and '
             'say why.',
      how='There is more than one good reason in some lines. Say yours out loud.',
      example='to bind / to block / to double up / the checker  —  the checker is a '
              'thing, not a meeting',
      bank=['a way of meeting', 'a tool or a paper', 'a person’s job', 'a time '
            'answer'],
      bank_head='The four groups these words fall into',
      pics=['superimposed', 'form', 'person', 'clock'],
      pairs=[('to bind / to block / to double up / the checker', 'the checker'),
             ('the checker / the warning / the medicines list / to separate', 'to separate'),
             ('to flag / to judge / to decide / the juice', 'the juice'),
             ('the workers / the gut / the kidneys / the warning', 'the warning'),
             ('to separate / the timing / two hours apart / to bind', 'to bind')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='check for interactions',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('check for ____________', 'interactions'),
             ('known to ____________', 'interact'),
             ('____________ in the gut', 'bind'),
             ('block the ____________', 'workers'),
             ('a whole medicines ____________', 'list'),
             ('____________ by two hours', 'separated')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write them.',
      example='State the gut rule.  (If one medicine binds the other in the gut, '
              'less is absorbed.)',
      how='Use the sentences from the preview page.',
      pairs=[('State the gut rule.',
              'If one medicine binds the other in the gut, less is absorbed.'),
             ('State the liver rule.',
              'If a medicine blocks the liver’s workers, the level of the other '
              'climbs.'),
             ('Predict for one patient.',
              'If you take them at the same breakfast, they will meet in the gut.'),
             ('Give the timing answer.',
              'If we separate them by two hours, they will not meet at all.'),
             ('Warn about the list.',
              'Unless the list is whole, the checker will miss the pair.'),
             ('Hand it over.',
              'The checker flags the pair; the pharmacist judges it — and the '
              'prescriber decides.')]),
],

g_point='conditions: if + present, present; if + present, will; unless',
g_source='the condition sentences on the preview page',
g_rule=['The zero conditional states the body’s rules — true every time: if one '
        'binds the other, less is absorbed. Present tense on both sides.',
        'The first conditional predicts one patient’s tomorrow: if you take them '
        'together, they will meet. Present in the if-half, will in the other.',
        'Unless means if not, and it carries warnings: unless the list is whole, '
        'the checker will miss the pair.',
        'The if-half never takes will. If you will take is the error this unit '
        'hunts.',
        'Rule or prediction? Ask whose sentence it is. The body’s: zero. This '
        'patient’s: first.'],
g_mnemonic_title='THREE FRAMES FOR TWO MEDICINES',
g_mnemonic=[('if + present, present', 'the body’s rule, true every time',
             'If one binds the other, less is absorbed.', 'book'),
            ('if + present, will', 'this patient’s tomorrow',
             'If you take them together, they will meet.', 'calendar'),
            ('unless', 'the warning: if not',
             'Unless we separate them, they will meet.', 'cross')],
g_mnemonic_cap='The rule, the prediction, the warning: three frames, one grammar.',
g_mnemonic_note='If you only learn one of the three, learn the zero conditional. '
                'Every mechanism in this book speaks it.',
g_fig=('TWO EXPLANATIONS OF ONE PAIR', 'FACTS IN A PILE',
       ['These two interact.', 'It is dangerous maybe.',
        'The level does something.', 'Be careful with them.'],
       'CONDITIONS, STATED',
       ['If this one blocks the liver’s workers, the level of that one climbs.',
        'If you take them at the same breakfast, they will meet in the gut.',
        'Unless we separate them by two hours, the binding will happen.',
        'The pharmacist judges the pair — and here is exactly what she weighs.'],
       'worry, without a mechanism',
       'the rule, the prediction, the warning — then the handover'),
g_fig_cap='The left column frightens. The right column explains — and hands over.',
g_tasks=[
 dict(kind='gap', rubric='Write the verb in the right form for a zero or first '
                         'conditional.',
      example='If one medicine binds the other, less is absorbed. (bind)',
      pairs=[('If one medicine ____________ the other, less is absorbed. (bind)', 'binds'),
             ('If a medicine blocks the workers, the level ____________. (climb)', 'climbs'),
             ('If you take them together, they ____________ in the gut. (meet)', 'will meet'),
             ('If we separate them by two hours, they ____________ at all. (not meet)', 'will not meet'),
             ('Unless the list ____________ whole, the checker will miss the pair. (be)', 'is'),
             ('If two medicines ____________ the same job, the effect can double up. (do)', 'do')]),
 dict(kind='short', rubric='Turn the worry into a stated condition.',
      example='Be careful with these two.  →  If you take them together, they will '
              'meet in the gut.',
      pairs=[('Be careful with these two.',
              'If you take them together, they will meet in the gut.'),
             ('That juice is a problem.',
              'If the juice blocks the workers, the level will climb.'),
             ('Do not take them at once.',
              'Unless we separate them by two hours, they will bind.'),
             ('The painkiller matters too.',
              'Unless the list is whole, the checker will miss the pair.'),
             ('Doubling is the worry.',
              'If two medicines do the same job, the effect can double up.'),
             ('The liver is the place to watch.',
              'If one blocks the workers, the other’s level climbs.')]),
 dict(kind='short', rubric='Answer from the meeting-places figure at the start of '
                           'this unit.',
      example='Where does binding happen?  (in the gut)',
      pairs=[('Where does binding happen?', 'in the gut'),
             ('What climbs when the workers are blocked?', 'the other medicine’s level'),
             ('What happens when two medicines push the same job?', 'the effect doubles up'),
             ('What do the kidneys stop doing in the fourth meeting?', 'washing the other out'),
             ('Which map are all four places on?', 'Unit 2’s journey'),
             ('What is an interaction, in journey words?', 'two medicines meeting at one station')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right word.',
      example='If one binds the other, less is absorbed. — correct',
      pairs=[('If you will take them together, they will meet.', 'take'),
             ('If one binds the other, less will absorbed.', 'is'),
             ('Unless you will separate them, they bind.', 'separate'),
             ('If a medicine block the workers, the level climbs.', 'blocks'),
             ('If we separate them, they will not to meet.', 'meet'),
             ('Unless the list is whole, the checker miss the pair.', 'misses')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do the task before '
             'you listen, then the task while you listen, then the task after. The '
             'transcripts are at the back of this book, but do not read them first.',
listening=[
 dict(title='The four meeting places', genre='lecture extract',
      what='the lecturer mapping interactions onto last week’s journey',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'Last week, one medicine on the road. This week, two.'),
                  ('L', 'They can meet in the gut: one binds the other.'),
                  ('L', 'They can meet at the liver: one blocks the workers.'),
                  ('L', 'They can meet at the job itself, and double up.'),
                  ('L', 'And they can meet at the kidneys, where washing-out slows.'),
                  ('R', 'Four places — all of them on the map we already have?')],
      conv_note='Five moves, and a student’s closing echo: the journey, revisited with company.',
      conv_cap='The lecturer, and the map she refuses to redraw.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['The handover: one medicine last week, two this week.',
             'The gut meeting: binding, and the level that never rises.',
             'The liver meeting: blocked workers, and the level that climbs.',
             'The job meeting: two pushes on one door.',
             'The kidney meeting: the washing-out that slows.',
             'The rule to keep: an interaction is a journey event.'],
            note='Six moves. Listen for which meeting makes a level FALL — only '
                 'one of them does.'),
      fig_cap='The shape of the lecture, before you hear it.',
      script=[('Dr Ricci', 'Last week you followed one medicine down the road. '
               'This week there are two, and the question is where they meet.'),
              ('Dr Ricci', 'There are four meeting places, and every one of them '
               'is a station you already know. I am not drawing a new map.'),
              ('Dr Ricci', 'First, the gut. Some medicines stick to each other — '
               'the word is bind. If one binds the other, the bound one cannot '
               'cross the wall, and less is absorbed.'),
              ('Dr Ricci', 'Notice what that does to the level: it never rises. '
               'The medicine is not poisoned; it simply never arrives.'),
              ('Dr Ricci', 'And notice the cure, because it is beautifully '
               'cheap: time. Unless the two are in the gut together, they '
               'cannot bind. Separate the doses by two hours, and the meeting '
               'never happens.'),
              ('Dr Ricci', 'Second, the liver. The workers there — your '
               'textbook calls them enzymes — change and remove medicines. '
               'Some medicines block those workers.'),
              ('Dr Ricci', 'If medicine A blocks the workers that remove '
               'medicine B, what happens to B’s level? It climbs. The dose '
               'has not changed; the removal has.'),
              ('Dr Ricci', 'And some things that block workers are not '
               'medicines at all. One glass of the wrong juice can hold a '
               'level up all day. Remember that when you gather a medicines '
               'list.'),
              ('Dr Ricci', 'Third, the job itself. Two medicines can push the '
               'same door — both slow the same signal, both thin the same '
               'blood. Each dose is correct; together, the effect doubles up.'),
              ('Dr Ricci', 'Fourth, the kidneys. One medicine can slow the '
               'washing-out of another, and the second stays in the blood '
               'longer than its dose ever planned.'),
              ('Dr Ricci', 'Four places: the gut, the liver, the job, the '
               'kidneys. One falls, three climb. Say that back to yourself '
               'until it is furniture.'),
              ('Dr Ricci', 'And one careful sentence before the tutorial. '
               'The checker on the dispensary screen knows thousands of pairs '
               '— far more than any of us.'),
              ('Dr Ricci', 'But the checker flags; it does not decide. A '
               'warning is a question. The pharmacist judges the pair, and '
               'the prescriber decides what changes.'),
              ('Dr Ricci', 'Your job, this year, is the mechanism: to say '
               'where the meeting is, and which way the level moves. That '
               'sentence — said clearly — is worth more than a memorised '
               'list of a hundred pairs.'),
              ('Dr Ricci', 'Next week, the dose, and why it is not a guess. '
               'This week, in the tutorial, you will walk one flagged pair '
               'from warning to plan.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what you expect the lecture to reuse.',
          how='You have not heard it yet. Guess from the figure, then listen and '
              'find out.',
          example='A lecture on interactions will reuse   a) a new map   b) last '
                  'week’s journey   c) nothing.   Answer: b',
          bank=['the gut', 'the liver', 'the job', 'the kidneys'],
          bank_head='The four meeting places to listen for',
          pics=['send', 'balance', 'superimposed', 'drop'],
          pairs=[('Binding in the gut makes the level   a) climb   b) never rise   '
                  'c) swing', 'b'),
                 ('Blocked workers make the other level   a) climb   b) fall   '
                  'c) stop', 'a'),
                 ('The checker   a) decides   b) flags   c) prescribes', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='If one binds the other, less is absorbed.',
               pairs=[('If one binds the other, the bound one cannot cross the '
                       '____________.', 'wall'),
                      ('And notice the cure, because it is beautifully cheap: '
                       '____________.', 'time'),
                      ('The dose has not changed; the ____________ has.', 'removal'),
                      ('One glass of the wrong juice can hold a level up all '
                       '____________.', 'day'),
                      ('Each dose is correct; together, the effect ____________ up.', 'doubles'),
                      ('A warning is a ____________.', 'question')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Which meeting makes a level fall?  (binding in the gut)',
               pairs=[('Which meeting makes a level fall?', 'binding in the gut'),
                      ('What is the cheap cure for binding?', 'time — separate the doses'),
                      ('What blocks workers without being a medicine?', 'the wrong juice'),
                      ('What is the student’s job this year?', 'the mechanism: where, and which way the level moves'),
                      ('Who decides what changes?', 'the prescriber')])),
 dict(title='One flagged pair, walked to a plan', genre='tutorial exchange',
      what='a student and the teaching pharmacist at the dispensary screen',
      speakers=['Lina Petrova', 'Petra Horakova'],
      conv_lines=[('L', 'The checker has flagged this pair. Red box, long warning.'),
                  ('R', 'Good. A warning is a question. Ask it properly.'),
                  ('L', 'Where do they meet, and which way does the level move?'),
                  ('R', 'So find the station. Read the warning like a map.'),
                  ('L', 'The liver. One blocks the workers; the other’s level '
                        'climbs.'),
                  ('R', 'Now say what we do with that — and who says it.')],
      conv_cap='The screen flags; the people think.',
      fig=F.mini_table('FROM WARNING TO PLAN',
            ['Step', 'The question', 'Who owns it'],
            [['read', 'where do they meet?', 'anybody trained'],
             ['direction', 'which way does the level move?', 'anybody trained'],
             ['weight', 'does it matter for THIS patient?', 'the pharmacist'],
             ['plan', 'separate, watch, change, or withhold?', 'the prescriber, '
              'advised by the pharmacist']],
            highlight=[2, 3]),
      fig_cap='Four steps from red box to plan. The last two are never the '
              'student’s.',
      script=[('Lina', 'The checker has flagged this pair. Red box, long '
               'warning, big red letters.'),
              ('Petra', 'Ignore the big red letters. A warning is a question. Ask '
               'it properly.'),
              ('Lina', 'Where do they meet, and which way does the level move?'),
              ('Petra', 'Good. Read the warning like a map, not like a alarm.'),
              ('Lina', 'It says the first medicine slows the breakdown of the '
               'second.'),
              ('Petra', 'Station?'),
              ('Lina', 'The liver. One blocks the workers, so the other’s '
               'level climbs.'),
              ('Petra', 'How fast and how far — does the warning say?'),
              ('Lina', 'It says the level can rise over several days.'),
              ('Petra', 'So this is not a this-morning emergency; it is a '
               'this-week question. That changes the plan’s shape.'),
              ('Lina', 'Could we separate the doses, like the gut pairs?'),
              ('Petra', 'Think. Does time apart help a liver meeting?'),
              ('Lina', 'No — the block lasts as long as the blocker is in the '
               'body. Separation only cures the gut.'),
              ('Petra', 'Exactly. So what are the real options on the table?'),
              ('Lina', 'Watch the level, change one medicine, or lower the '
               'dose of the second.'),
              ('Petra', 'And whose table is it?'),
              ('Lina', 'The prescriber’s. We advise; they decide.'),
              ('Petra', 'So what do I send them, and what do I not send?'),
              ('Lina', 'Send the mechanism and the direction: blocks the '
               'workers, level climbs over days. Do not send the red box or '
               'the big letters.'),
              ('Petra', 'Why not just forward the warning?'),
              ('Lina', 'Because the warning is written for everyone and the '
               'prescriber needs this patient. A sentence beats a alarm.'),
              ('Petra', 'Last question. The checker missed a pair last year — '
               'how?'),
              ('Lina', 'The list it was given was not whole. A herbal remedy '
               'nobody mentioned.'),
              ('Petra', 'So the finest checker in the world is only as good '
               'as—'),
              ('Lina', 'As the medicines list. Which is gathered by a human, '
               'asking properly.'),
              ('Petra', 'Tomorrow you gather one. Tonight, write this pair up: '
               'station, direction, options, owner.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a red warning box is.',
          how='The lecture already told you. Decide, then listen.',
          example='A warning is   a) a verdict   b) a question   c) an order.   '
                  'Answer: b',
          bank=['the station', 'the direction', 'the weight', 'the owner'],
          bank_head='The four steps from warning to plan',
          pics=['screen', 'balance', 'person', 'tick'],
          pairs=[('The first thing to find in a warning is   a) the station   '
                  'b) the price   c) the colour', 'a'),
                 ('Separation cures   a) every meeting   b) only the gut '
                  'meeting   c) the liver meeting', 'b'),
                 ('The plan belongs to   a) the student   b) the checker   '
                  'c) the prescriber, advised by the pharmacist', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Read the warning like a map, not like a alarm.',
               pairs=[('Read the warning like a map, not like a ____________.', 'alarm'),
                      ('The level can rise over several ____________.', 'days'),
                      ('The block lasts as long as the ____________ is in the body.', 'blocker'),
                      ('We advise; they ____________.', 'decide'),
                      ('A sentence beats a ____________.', 'alarm'),
                      ('The finest checker is only as good as the medicines '
                       '____________.', 'list')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What station was this pair’s meeting?  (the liver)',
               pairs=[('What station was this pair’s meeting?', 'the liver'),
                      ('Why does separation not help here?', 'the block lasts while the blocker is in the body'),
                      ('What are the real options?', 'watch, change one, or lower the dose'),
                      ('What goes to the prescriber?', 'the mechanism and the direction, in a sentence'),
                      ('How did the checker miss a pair last year?', 'the list was not whole')])),
 dict(title='Gathering the whole list', genre='study conversation',
      what='two students rehearsing the questions that find hidden medicines',
      speakers=['Marcus Oyelaran', 'Lina Petrova'],
      conv_lines=[('L', 'Play the patient. I have to find everything you take.'),
                  ('R', 'I take two tablets a day. That is all.'),
                  ('L', 'And anything you buy yourself — for pain, for sleep, '
                        'for colds?'),
                  ('R', 'Well, a painkiller most mornings. That is not medicine, '
                        'is it?'),
                  ('L', 'It is on my list. And anything brewed — teas, herbs, '
                        'drops?'),
                  ('R', 'My daughter’s herbal tea, every night. For calm.')],
      conv_cap='The list, growing one gentle question at a time.',
      fig=F.form_annotated('THE LIST, GATHERED PROPERLY', 'EVERYTHING YOU TAKE',
            [('Prescribed', 'the tablets the doctor knows about'),
             ('Bought', 'painkillers, sleep aids, cold cures — over the counter'),
             ('Brewed', 'teas, herbs, drops — anything taken for health'),
             ('Borrowed', 'anything from a relative’s shelf, however rarely'),
             ('Sometimes', 'the ones taken “only when needed” — they count '
              'double')],
            callouts=[(2, 'where last year’s missed pair was hiding'),
                      (4, '“only sometimes” is still on the list')]),
      fig_cap='Five shelves of one honest list. The checker sees none of them '
              'unless a human asks.',
      script=[('Lina', 'Play the patient. My job is to find everything you '
               'take — everything.'),
              ('Marcus', 'Easy. I take two tablets a day, from the doctor. '
               'That is all.'),
              ('Lina', 'Thank you. And anything you buy yourself — for pain, '
               'for sleep, for colds?'),
              ('Marcus', 'Well. A painkiller most mornings, for my back. But '
               'that is not medicine, is it? You can buy it anywhere.'),
              ('Lina', 'If it goes in your mouth and changes your body, it is '
               'on my list. What else?'),
              ('Marcus', 'Nothing. Except — does the fizzy stomach powder '
               'count? After big meals.'),
              ('Lina', 'It counts twice. Some stomach powders bind other '
               'medicines in the gut.'),
              ('Marcus', 'Bind — like the lecture. So my morning tablet and '
               'the powder…'),
              ('Lina', 'Might be meeting. That is the pharmacist’s question '
               'now, and it is a good one. Anything brewed — teas, herbs, '
               'drops?'),
              ('Marcus', 'My daughter makes me a herbal tea every night. For '
               'calm. Surely that is just a tea.'),
              ('Lina', 'Some herbs block the liver’s workers as strongly as '
               'tablets do. On the list it goes — name, and how often.'),
              ('Marcus', 'You are writing down my tea. My daughter will be '
               'proud.'),
              ('Lina', 'And anything borrowed? From anybody’s shelf, even '
               'once?'),
              ('Marcus', 'My wife’s sleeping tablet. Twice, maybe three '
               'times, on bad nights.'),
              ('Lina', 'On the list, marked sometimes. The sometimes ones '
               'count double, because nobody plans around them.'),
              ('Marcus', 'So my “two tablets a day” is actually six things.'),
              ('Lina', 'Six things, and a possible gut meeting, and a herbal '
               'question for the pharmacist. And notice what I did not do.'),
              ('Marcus', 'You did not tell me to stop anything.'),
              ('Lina', 'Not once. I gather; I do not judge. The pharmacist '
               'judges the pairs, and the prescriber decides what changes.'),
              ('Marcus', 'Say your questions again — I want them in my '
               'notebook.'),
              ('Lina', 'Bought, brewed, borrowed, and the sometimes ones. '
               'Four questions, and the list is whole.'),
              ('Marcus', 'Bought, brewed, borrowed, sometimes. Tomorrow I '
               'gather yours.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what hides a medicine from the list.',
          how='Think like a patient, not a student. Decide, then listen.',
          example='A thing stays off the list because the patient   a) lies   '
                  'b) does not call it a medicine   c) forgets everything.   '
                  'Answer: b',
          bank=['bought', 'brewed', 'borrowed', 'sometimes'],
          bank_head='The four questions that find the hidden things',
          pics=['form', 'drop', 'person', 'clock'],
          pairs=[('The painkiller stayed hidden because   a) it was secret   '
                  'b) “you can buy it anywhere”   c) it was old', 'b'),
                 ('The stomach powder matters because it can   a) bind   '
                  'b) block   c) double', 'a'),
                 ('The gatherer   a) stops the tea   b) writes the tea down   '
                  'c) laughs at the tea', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='If it goes in your mouth and changes your body, it is on '
                       'my list.',
               pairs=[('A painkiller most mornings, for my ____________.', 'back'),
                      ('Some stomach powders ____________ other medicines in the '
                       'gut.', 'bind'),
                      ('Some herbs block the liver’s ____________ as strongly as '
                       'tablets do.', 'workers'),
                      ('On the list, marked ____________.', 'sometimes'),
                      ('I gather; I do not ____________.', 'judge'),
                      ('Bought, brewed, borrowed, and the ____________ ones.', 'sometimes')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='How many things was “two tablets a day”?  (six)',
               pairs=[('How many things was “two tablets a day”?', 'six'),
                      ('Why did the painkiller stay hidden?', 'he did not call it a medicine'),
                      ('What can the stomach powder do?', 'bind other medicines in the gut'),
                      ('What are the four questions?', 'bought, brewed, borrowed, sometimes'),
                      ('What did Lina never do?', 'tell him to stop anything')])),
],

speaking=[
 dict(title='The four meetings, told whole', genre='scripted model',
      rubric='Tell the four meeting places in journey order, each with its zero '
             'conditional.',
      how='Work in pairs. Read the model twice. Then close the book and tell it '
          'again. Every meeting gets its if-sentence and its level direction.',
      model=[('You', 'Two medicines can meet at four stations of the same '
              'journey.'),
             ('You', 'In the gut: if one binds the other, less is absorbed, and '
              'that level never rises.'),
             ('You', 'At the liver: if one blocks the workers, the other’s level '
              'climbs.'),
             ('You', 'At the job: if both push the same door, the effect doubles '
              'up.'),
             ('You', 'At the kidneys: if one slows the washing-out, the other '
              'stays high.'),
             ('You', 'One falls, three climb — and every answer starts with '
              'where.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Two medicines can meet at four stations of the same '
                        'journey.'),
                  ('R', 'Start in the gut.'),
                  ('L', 'If one binds the other, less is absorbed.'),
                  ('R', 'And which way does that level move?')],
      frame=[['Change this', 'To this'],
             ['at the same breakfast', 'at the same supper'],
             ['the workers', 'the liver’s workers'],
             ['doubles up', 'adds up dangerously'],
             ['every answer starts with where', 'your own closing line']],
      fig=F.phrase_box('THE FOUR MEETINGS', [
          ('The gut', ['If one binds the other, less is absorbed.']),
          ('The liver', ['If one blocks the workers, the level climbs.']),
          ('The job', ['If both push the same door, the effect doubles up.']),
          ('The kidneys', ['If one slows the washing-out, the other stays '
                           'high.'])]),
      fig_cap='Four frames, four stations. One falls, three climb.',
      checklist=['the meetings came in journey order',
                 'every meeting carried its zero conditional',
                 'every level got its direction',
                 'you closed with one falls, three climb — or better']),
 dict(title='The timing answer, across the counter', genre='register shift',
      rubric='Explain to a patient why two of their medicines must be two hours '
             'apart — no technical terms.',
      how='Your partner asks: why can I not just take everything at breakfast? '
          'Answer in plain words. Then they ask: and what if I forget and take '
          'them together once? Answer that too. Then run it once more in your '
          'own words.',
      model=[('Patient', 'Why can I not just take everything at breakfast?'),
             ('You', 'Two of yours stick to each other in the stomach.'),
             ('You', 'Stuck together, the important one cannot get into your '
              'blood — so it does less.'),
             ('You', 'Two hours apart, they never meet, and both work in full.'),
             ('Patient', 'And if I forget, and take them together once?'),
             ('You', 'One morning is not a disaster — that day it simply works '
              'less well.'),
             ('You', 'Go back to two hours apart from the next dose, and tell '
              'us if it keeps happening.')],
      frame=[['Change this', 'To this'],
             ['at breakfast', 'at night'],
             ['stick to each other', 'get in each other’s way'],
             ['two hours', 'the hours your label says'],
             ['tell us', 'tell the pharmacist']],
      fig=F.contrast('THE SAME RULE, TWO REGISTERS',
            'TO A MARKER', ['If one binds the other in the gut, less is '
                            'absorbed.',
                            'Separation by two hours prevents the meeting.',
                            'A single missed separation lowers one day’s '
                            'absorption.'],
            'TO A PATIENT', ['These two stick together in your stomach.',
                             'Two hours apart, they never meet.',
                             'One forgotten morning just works less well — '
                             'then back to the gap.'],
            'exact, for someone who must mark it', 'plain, for someone who must '
            'live it'),
      fig_cap='Same mechanism, two listeners. The science survives the plain '
              'words.',
      checklist=['no technical term crossed the counter',
                 'the sticking picture stayed true to binding',
                 'the forgotten-dose answer reassured without excusing',
                 'the patient could repeat the two-hour rule back']),
 dict(title='Walking a warning to a plan', genre='role-play with a task',
      rubric='Take a flagged pair from red box to a one-sentence note for the '
             'prescriber.',
      how='Student A walks the pair; Student B plays the teaching pharmacist and '
          'asks the four questions: where, which way, does it matter here, whose '
          'plan? Then swap with the second card.',
      model=[('Partner', 'The checker has flagged the pair. Begin.'),
             ('You', 'Where do they meet? The warning says the first slows the '
              'breakdown of the second — the liver.'),
             ('You', 'Which way does the level move? The second climbs, over '
              'days.'),
             ('You', 'Separation will not help; the block outlasts any gap.'),
             ('You', 'For the prescriber: A blocks the workers that remove B; '
              'B’s level will climb over days; options are watch, change, or '
              'lower B.'),
             ('Partner', 'And whose decision is that sentence asking for?')],
      conv=['Lina Petrova', 'Petra Horakova'],
      conv_lines=[('L', 'Where do they meet, and which way does the level move?'),
                  ('R', 'The liver; the second climbs over days.'),
                  ('L', 'So what do we send the prescriber?'),
                  ('R', 'The mechanism in one sentence — not the red box.')],
      conv_cap='The walk: station, direction, options, owner.',
      cards=[dict(who='Pair card 1', brief='The warning says: medicine A slows the '
                  'breakdown of medicine B; levels of B may rise over several '
                  'days. A liver meeting.'),
             dict(who='Pair card 2', brief='The warning says: taken together, '
                  'medicine C binds medicine D in the gut; absorption of D is '
                  'reduced. A gut meeting — timing can cure it.')],
      fig=F.step_sequence('WARNING TO PLAN, IN ORDER',
            ['Find the station: where do they meet?',
             'Find the direction: which way does the level move, and how fast?',
             'Ask the cure question: does time apart help this station?',
             'Write the one sentence for the prescriber — mechanism, direction, '
             'options.',
             'Name the owner: the pharmacist advises; the prescriber decides.'],
            stop_points=[5],
            note='The marked step is the line this book never crosses.'),
      fig_cap='Five steps. The student can walk four; the fifth belongs to '
              'others.',
      checklist=['the station came before anything else',
                 'the direction had a speed: over days, within hours',
                 'the timing cure was tested against the station',
                 'the prescriber’s sentence carried mechanism, direction, '
                 'options',
                 'the owner was named, out loud']),
],

reading=[
 dict(title='Where two medicines meet', genre='textbook extract',
      fig=F.mini_table('THE FOUR MEETINGS, SIDE BY SIDE',
            ['Meeting', 'What happens', 'The level', 'Does time apart help?'],
            [['the gut', 'one binds the other', 'never rises', 'yes — hours '
              'apart, no meeting'],
             ['the liver', 'one blocks the workers', 'climbs over days', 'no — '
              'the block outlasts any gap'],
             ['the job', 'two push the same door', 'each normal; effect doubles',
              'no — the doses still overlap'],
             ['the kidneys', 'washing-out slows', 'stays high', 'no — same '
              'reason as the liver']],
            highlight=[0]),
      fig_cap='Four meetings, one table. Only the first is cured by a clock.',
      pre=dict(rubric='Look at the table. Find two things before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which meeting makes a level fall?',
                      'Which is the only meeting that time apart can cure?']),
      text=[
       'Open any reference and the interactions section can look like a list '
       'of a thousand warnings, each pair its own small law. This reading '
       'exists to tell you the better news: underneath the thousand warnings '
       'there are only a handful of mechanisms, and you already know the map '
       'they happen on. An interaction is a journey event. Two medicines '
       'travel the same road, and there are four places where one can get in '
       'the other’s way.',
       'The first meeting is in the gut, before either medicine has properly '
       'arrived. Some substances stick to each other — the word is bind — '
       'and a bound medicine is too large and too held to cross the gut '
       'wall. If one medicine binds another, less of the second is absorbed. '
       'Notice the direction: this is the one meeting that makes a level '
       'fall. The patient is not poisoned; they are quietly under-treated, '
       'which can be every bit as serious.',
       'The gut meeting has one lovely thing about it: it can only happen while '
       'both medicines are in the gut at the same time. Time, therefore, is '
       'a cure. If the doses are separated by two hours or more, the two '
       'never share the gut, the binding never happens, and both medicines '
       'work in full. Whole interaction problems are solved every day with '
       'nothing more than a kitchen clock.',
       'The second meeting is at the liver, and it is the busiest of the '
       'four. The liver’s workers — the enzymes of your pharmacology course '
       '— change and remove medicines, each worker handling its own set. '
       'Some medicines block a worker. If medicine A blocks the worker that '
       'removes medicine B, then B is removed more slowly, and B’s level '
       'climbs although nobody changed its dose. The climb is often slow, '
       'over days, which makes it easy to miss and important to predict.',
       'Mark this well: time apart does not cure a liver meeting. The block '
       'lasts as long as the blocker is in the body — hours or days — so no '
       'breakfast-versus-supper arrangement helps. The options are '
       'different: watch the level, lower the dose of B, or change one '
       'medicine for another that uses a different worker. Those options '
       'belong to the prescriber, advised by the pharmacist; your part is '
       'to say the mechanism clearly.',
       'The third meeting happens at the job itself. Two medicines can push '
       'the same door — both thin the blood, both lower the pressure, both '
       'slow the same signal. Each dose may be perfectly correct on its '
       'own; together the effect doubles up. Here the levels are innocent — '
       'neither has climbed — and the problem lives entirely in the sum. '
       'This is the meeting that checkers flag most often and that '
       'arithmetic explains best.',
       'The fourth meeting is at the kidneys, the quiet brother of the liver '
       'meeting. One medicine slows the washing-out of another, and the '
       'second stays in the blood longer than its welcome. The direction is the '
       'same — a level that climbs or stays — and so is the cure list: '
       'watch, lower, or change. Time apart, once again, changes nothing.',
       'One more pair of words before the count, because the tutorial will '
       'use them. When a meeting makes a level climb, the risk is the one '
       'Unit 2 named: above the upper line, the medicine harms. When a '
       'meeting makes a level fall, the risk is the quieter one: below the '
       'working line, the medicine does nothing, and the illness it was '
       'holding back walks on. Both directions are failures of the same '
       'two-line picture, and both are predictable — which is the whole '
       'point of learning the map.',
       'Count the directions and keep the count: one falls, three climb. '
       'Then keep the deeper habit. When a warning appears, do not reach '
       'for memory or for fear; reach for the map. Ask where the meeting '
       'is, and which way the level moves, and whether a clock can cure it. '
       'Three questions, asked in order, turn a thousand warnings back '
       'into one journey — the journey you already know.'],
      source=('Interaction mechanisms are commonly grouped by site: absorption, '
              'metabolism, effect, excretion.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='How many mechanisms underlie the thousand warnings?  '
                       '(a handful)',
               pairs=[('How many mechanisms underlie the thousand warnings?', 'a handful'),
                      ('Which meeting makes a level fall?', 'binding in the gut'),
                      ('What is the gut meeting’s lovely property?', 'time apart cures it'),
                      ('Why is the liver climb easy to miss?', 'it is slow, over days'),
                      ('Where does the danger live in a job meeting?', 'in the sum, not the levels'),
                      ('What are the three questions?', 'where, which way, can a clock cure it')])},
      post=dict(kind='short', rubric='Why is it so? Answer in a few words.',
               example='Why is under-treatment serious?  (the patient quietly gets '
                       'less medicine)',
               pairs=[('Why is under-treatment serious?',
                       'the patient is quietly under-treated'),
                      ('Why does time apart not cure a liver meeting?',
                       'the block lasts while the blocker is in the body'),
                      ('Why are the levels innocent in a job meeting?',
                       'neither climbs; the danger is the sum'),
                      ('Why learn the map rather than the list?',
                       'three questions explain a thousand warnings')])),
 dict(title='One medicines list, read closely', genre='annotated record',
      fig=F.form_annotated('THE LIST, AS GATHERED', 'MR K., 68',
            [('Prescribed', 'two tablets each morning; one at night'),
             ('Bought', 'a painkiller “most mornings, for my back”'),
             ('Also bought', 'a fizzy stomach powder after big meals'),
             ('Brewed', 'a herbal tea every night, “for calm”'),
             ('Borrowed', 'a relative’s sleeping tablet, “two or three bad '
              'nights”'),
             ('Marked', 'the sometimes ones flagged — they count double')],
            callouts=[(2, 'a possible gut meeting, hiding in plain sight'),
                      (3, 'the line the checker cannot see unless a human asks')]),
      fig_cap='Six lines. The prescriptions were two of them; the story is the '
              'other four.',
      pre=dict(rubric='Look at the list. Find three things.',
               how='Twenty seconds. You will read about them next.',
               items=['what was bought rather than prescribed',
                      'what was brewed', 'which lines are marked sometimes']),
      text=[
       'The list above took four questions and six minutes to gather, and it '
       'is worth reading slowly, because lists like it are where interaction '
       'work actually begins. The checker on the screen knows thousands of '
       'pairs; it knows nothing at all about Mr K. until a human hands it '
       'his list — and the list it gets is only as whole as the questions '
       'that built it.',
       'Start with what the patient himself would have reported: two tablets '
       'in the morning, one at night. True, complete as far as it goes, and '
       'dangerously short. Nothing on it is wrong; everything missing from '
       'it simply cannot be seen. A checker given these three lines would '
       'simply pass a list that hides three possible meetings.',
       'The painkiller appeared with the question about things bought. '
       'Patients sort the world into medicines, which doctors give, and '
       'ordinary things, which anybody can buy; the sorting is natural and '
       'wrong. Anything swallowed that changes the body belongs on the '
       'list, and the gatherer’s phrasing carried no blame: for pain, for '
       'sleep, for colds — anything you buy yourself?',
       'The stomach powder is this list’s quiet star. Fizzy stomach powders '
       'can bind other medicines in the gut, and Mr K. takes his after big '
       'meals — possibly within an hour of his evening tablet. There may be '
       'a gut meeting here, the kind a clock can cure. Nobody at the '
       'counter decides that today; the pharmacist will judge the pair. But '
       'no one can judge a pair that was never written down.',
       'The herbal tea earned its line too. Some herbs block the liver’s '
       'workers as strongly as any tablet, and a nightly habit is not a '
       'small thing. Note how the line is written: the name as the '
       'family says it, and the frequency. No opinion, no look. The '
       'gatherer gathers; judging is someone else’s trade.',
       'The borrowed sleeping tablet is the line many lists never get. It '
       'came out on the fourth question, and it is marked sometimes — '
       'which, in list terms, counts double. Occasional things are planned '
       'around by nobody: they join the body’s traffic on exactly the '
       'nights when everything else is also at its worst. The mark tells '
       'the pharmacist: this one arrives unpredicted.',
       'Two habits make gathering work in real rooms. The first is the '
       'shape of the questions: never do you take anything else, which '
       'invites a polite no, but the four doors, opened one at a time — '
       'anything bought, for pain, for sleep, for colds? anything brewed — '
       'teas, herbs, drops? anything borrowed, from anybody’s shelf? and '
       'the ones taken only sometimes? Each door names things a person can '
       'see on their own kitchen shelf, and each finds what the general '
       'question missed.',
       'The second habit is the voice. The list grows in a room where '
       'nothing is judged: the painkiller is not a secret to be sorry for, '
       'the tea is not a mistake, and the borrowed tablet gets no '
       'telling-off. A gatherer who '
       'raises one look loses the fourth question’s answer — the borrowed '
       'ones live behind exactly that look. Mr K. told the truth because '
       'the questions were kind, and the kindness was not a method only; it is '
       'simply what works.',
       'One more mark of a good list: dates. A list gathered today says today on '
       'it, because kitchens change — a new tea, a finished course, a visitor '
       'with a borrowed box. A list without a date pretends to be '
       'forever, and no list is.',
       'Read the finished list once more and notice what it is. It is not questioning for no reason — it is a picture of one body’s real traffic, '
       'drawn in six lines by four kind questions. The checker will do its '
       'electric best with it; the pharmacist will weigh the two or three '
       'real questions it raises; the prescriber will decide if anything '
       'changes. Every one of those steps stands on the gathering — the '
       'one step that has no machine, and never will.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='How many questions built the list?  (four)',
               pairs=[('How many questions built the list?', 'four'),
                      ('What would the patient alone have reported?', 'three prescribed tablets'),
                      ('How do patients sort the world?', 'medicines versus ordinary things'),
                      ('What can the stomach powder do?', 'bind other medicines in the gut'),
                      ('How is the tea line written?', 'name as the family says it, and frequency'),
                      ('Why do sometimes-things count double?', 'nobody plans around them')])},
      post=dict(kind='short', rubric='What is wrong? Write the gatherer’s version.',
               example='“He hides his painkiller.”  (He does not call it a '
                       'medicine; ask about things bought.)',
               pairs=[('“He hides his painkiller.”',
                       'he does not call it a medicine; the bought question finds it'),
                      ('“I told him to stop the tea.”',
                       'the gatherer gathers; the pharmacist judges, the '
                       'prescriber decides'),
                      ('“The borrowed tablet is rare, so I left it off.”',
                       'sometimes counts double; on the list, marked'),
                      ('“The checker passed him, so he is safe.”',
                       'the checker only saw the list it was given')])),
 dict(title='Who flags, who judges, who decides', genre='professional guidance',
      fig=F.mini_table('ONE WARNING, THREE HANDS',
            ['Hand', 'What it does', 'What it must not do'],
            [['the checker', 'flags known pairs, tirelessly', 'decide anything'],
             ['the student', 'gathers the list; says the mechanism', 'judge the '
              'pair or change a dose'],
             ['the pharmacist', 'judges the pair for this patient', 'prescribe'],
             ['the prescriber', 'decides what changes', 'nothing — the decision '
              'ends here']],
            highlight=[1]),
      fig_cap='Four hands on one warning. The student’s row is the one this '
              'reading defends.',
      pre=dict(rubric='Answer from your own sense of it, before the reading '
                      'argues.',
               how='One minute with your partner, in your own words. Then compare '
                   'with how the roles are drawn in your own country.',
               items=['Why might a system with thousands of warnings still need '
                      'four human roles?',
                      'Which of the four hands would you most fear being, and '
                      'why?']),
      text=[
       'A first-year student, three weeks into interactions, stands in an '
       'odd position: knowing enough to see trouble coming, and not yet licensed to '
       'touch it. This reading is about that position — why it exists, what '
       'it permits, and why the limits are a form of respect rather than a '
       'lack of trust.',
       'Begin with the checker, because everyone begins with the checker. '
       'It knows more pairs than any human ever will, never gets tired, and '
       'never forgets. It also knows nothing about the patient: not the '
       'age, not the kidneys, not the three other conditions, not whether '
       'the flagged pair has been running quietly and safely for five '
       'years. That is why a warning is a question and not a verdict. '
       'Machines raise questions all day long; answering them is human work, '
       'and licensed human work at that.',
       'The student’s share of that work is real and bounded. Real: the '
       'student gathers the list — the four questions of this unit — and '
       'states the mechanism: where the pair meets, which way the level '
       'moves, whether a clock can cure it. Done well, that work is the '
       'foundation of everything after it. A pharmacist handed a whole '
       'list and a clear mechanism makes a better judgement in less time; '
       'a prescriber handed a clean sentence decides sooner and more '
       'safely.',
       'Bounded: the student does not judge the pair, does not change a '
       'dose, does not tell a patient to stop or start anything — not even '
       'when the mechanism seems obvious, and especially not across a '
       'family dinner table. The reasons are not politeness. Judging a '
       'pair means weighing this patient’s whole picture, which takes '
       'training the student has not finished. And a wrong confident '
       'sentence from a half-trained voice does not stay in the room: it '
       'travels, it is repeated, and it arrives at the pharmacy counter '
       'wearing the authority of “someone studying pharmacy told me”.',
       'Watch the boundary hold in one small scene. On placement, a '
       'patient asks a student directly: the computer warned about my two '
       'medicines — is it serious? The student has read the warning and '
       'can see the mechanism whole. The strong answer gives everything '
       'but the verdict: the system flags pairs that can get in each '
       'other’s way, so that a pharmacist looks properly; I can say how '
       'these two can meet, and the pharmacist will say what, if '
       'anything, should change for you. The patient has lost nothing. '
       'The question has reached the right hand, carried, not dropped.',
       'The scene works in the other direction too. When a pharmacist asks the '
       'student what the warning means, the student who answers with the '
       'station and the direction — not with the screen’s own words read '
       'aloud — has shown the one skill this year is for. Screens can be '
       'read aloud by anybody; mechanisms can only be said by somebody who '
       'understands them.',
       'Notice also what the boundary does for the student’s own '
       'learning. A student who must say the mechanism out loud, clearly '
       'enough for a pharmacist to act on, learns it twice as well as one '
       'who only ticks warnings. The limit is not time taken from '
       'training; it is the training.',
       'There is a sentence for the boundary, and it is worth drilling '
       'like vocabulary: that question belongs to the pharmacist — I can '
       'tell you how it works, and they can tell you what to do. Said '
       'warmly, it does three jobs at once: it answers what can be '
       'answered, it protects the asker from half-trained confidence, and '
       'it shows where whole answers live.',
       'None of this stands still. The student who gathers lists well '
       'becomes the pharmacist who judges pairs; the boundary is a path, '
       'not a wall. Where exactly each country draws the lines — what a '
       'student may do on placement, under whose supervision — is set by '
       'local law and by each school’s rules. The habit underneath is '
       'portable everywhere: gather whole, explain clearly, and hand the '
       'decision to the hand that is licensed to hold it.'],
      source=('Interaction alerts are reviewed by the responsible clinician; '
              'students contribute history-taking and mechanism.',
              'General professional principle, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What does the checker not know?  (the patient)',
               pairs=[('What does the checker not know?', 'the patient'),
                      ('What is a warning, therefore?', 'a question, not a verdict'),
                      ('What is the student’s real share?', 'the list and the mechanism'),
                      ('Why not judge across a dinner table?', 'a wrong confident sentence travels'),
                      ('What three jobs does the boundary sentence do?', 'answers, protects, directs'),
                      ('What is the boundary, in the end?', 'a path, not a wall')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in ten '
                 'words or fewer.',
          how='Then say the boundary sentence aloud, in your own words, twice.',
          example='A warning is a question.  —  true',
          bank=['the checker flags', 'the student gathers and explains',
                'the pharmacist judges', 'the prescriber decides', 'the boundary '
                'is a path'],
          bank_head='What the reading said, in five lines',
          pics=['screen', 'form', 'balance', 'tick'],
          pairs=[('The checker’s warning is a verdict to obey.',
                  'false — it is a question for humans'),
                 ('The student states the mechanism but does not judge the '
                  'pair.', 'true'),
                 ('An obvious mechanism lets the student advise stopping a '
                  'medicine.', 'false — the decision is never the student’s'),
                 ('The boundary exists because students are not trusted.',
                  'false — it is respect for what judging takes'),
                 ('Every country draws the student’s lines identically.',
                  'false — local law and schools decide')])),
],

writing=[
 dict(title='The mechanism paragraph', genre='examination paragraph',
      rubric='Write one paragraph explaining the liver meeting, with all three '
             'condition frames.',
      how='Use the model’s shape: the station, the zero conditional rule, the '
          'first conditional prediction, the unless warning, the handover.',
      fig=F.form_annotated('THE PARAGRAPH, AS A MARKER READS IT', 'FIVE MOVES',
            [('The station', 'name where the meeting happens'),
             ('The rule', 'zero conditional: if one blocks the workers, the '
              'level climbs'),
             ('The prediction', 'first conditional: if this patient takes both, '
              'the level will climb over days'),
             ('The warning', 'unless: what happens if nothing is done'),
             ('The handover', 'the options — and whose they are')],
            callouts=[(1, 'present tense both sides — the body’s law'),
                      (4, 'the paragraph ends at the boundary, deliberately')]),
      fig_cap='Five moves. The grammar carries the thinking.',
      model=['This pair meets at the liver. If one medicine blocks the workers '
             'that remove another, the second is removed more slowly, and its '
             'level climbs although the dose is unchanged. If this patient '
             'takes both medicines, the second level will climb for '
             'days — slowly enough to miss, and steadily enough to matter. '
             'Unless something is done, the level will pass its safe line in '
             'about a week. Time apart will not help, because the block lasts '
             'as long as the blocker is in the body. The options are to watch '
             'the level, to lower the second dose, or to change one medicine; '
             'those options belong to the prescriber, advised by the '
             'pharmacist.'],
      scaffold=['The station', 'The rule, zero conditional', 'The prediction, '
                'first conditional', 'The unless warning', 'The options, and '
                'their owner'],
      checklist=['the station opened the paragraph',
                 'the zero conditional kept present tense on both sides',
                 'the first conditional predicted with will and a speed',
                 'unless carried the warning',
                 'the paragraph ended at the boundary, with the owner named']),
 dict(title='The gathered list, written up', genre='record',
      rubric='Write Mr K.’s medicines list as six clean lines, from listening 3.',
      how='Group by the four questions. The sometimes-items get their mark. No '
          'opinions anywhere.',
      fig=F.form_annotated('THE LIST, AS THE RECORD WANTS IT', 'MEDICINES LIST  ·  '
            'MR K.',
            [('Prescribed', 'two tablets each morning; one tablet at night'),
             ('Bought', 'painkiller, most mornings; fizzy stomach powder, after '
              'big meals'),
             ('Brewed', 'herbal tea, nightly'),
             ('Borrowed', 'a relative’s sleeping tablet — sometimes (2–3 '
              'nights a month)'),
             ('Marked', 'sometimes-items flagged for the pharmacist'),
             ('Gathered by', 'name and date')],
            callouts=[(1, 'the powder’s timing matters — after big meals'),
                      (3, 'sometimes, with its honest frequency')]),
      fig_cap='Six lines, no opinions. The pharmacist reads it in thirty '
              'seconds.',
      model=['Prescribed: two tablets each morning; one tablet at night.',
             'Bought: painkiller, most mornings (back pain); fizzy stomach '
             'powder, after big meals.',
             'Brewed: herbal tea, nightly, for calm.',
             'Borrowed: relative’s sleeping tablet — sometimes, two to three '
             'bad nights a month.',
             'Sometimes-items marked for the pharmacist’s attention.',
             'Gathered by L. Petrova, Tuesday.'],
      scaffold=['Prescribed:', 'Bought:', 'Brewed:', 'Borrowed:', 'Marks:',
                'Gathered by:'],
      checklist=['all four questions produced their lines',
                 'frequencies are honest: most mornings, nightly, sometimes',
                 'no opinion or alarm appears anywhere',
                 'the gatherer signed and dated it']),
 dict(title='The plain page: tell us everything you take', genre='plain-language '
            'explanation',
      rubric='Write five plain sentences for a waiting-room card: why the whole '
             'list matters.',
      how='No technical terms. No fear. A busy adult reads it once while '
          'waiting.',
      fig=F.contrast('ONE MESSAGE, TWO VOICES',
            'THE LECTURE', ['Undisclosed agents defeat interaction screening.',
                            'Non-prescription products share hepatic pathways.',
                            'Intermittent use defeats anticipatory review.'],
            'THE WAITING-ROOM CARD', ['Some things you buy or brew can change '
                                      'how your medicines work.',
                                      'We can only check what we know about.',
                                      'So tell us everything — bought, brewed, '
                                      'borrowed, or only sometimes.'],
            'true, and unreadable here', 'the same truth, at card length'),
      fig_cap='Both columns are honest. Only one works on a waiting-room wall.',
      model=['Your medicines can get in each other’s way — and so can things '
             'nobody calls medicines.',
             'A painkiller you buy, a tea you make, a tablet you borrow: each '
             'one can change how your others work.',
             'We can only check what we know about.',
             'So when we ask what you take, tell us everything — bought, '
             'brewed, borrowed, or only sometimes.',
             'Nobody here will judge you. We just want your medicines to '
             'work.'],
      scaffold=['They can get in each other’s way', 'The not-called-medicines '
                'line', 'We can only check what we know', 'The four words',
                'The no-judging promise'],
      checklist=['no technical term appears anywhere',
                 'the four words — bought, brewed, borrowed, sometimes — are '
                 'there',
                 'the card promises no judging',
                 'a busy adult could read it once and tell you everything']),
],

review_intro='Five activities, one for each skill. None of them repeats a task you '
             'have already done: the terms are the same, the sentences are new. Do '
             'them in order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='One warning, in order',
   kind='order', rubric='Put the six steps from red box to decision in the order '
                        'they happen.',
   how='Then say which step has no machine — and never will.',
   example='The list is gathered: bought, brewed, borrowed, sometimes.  —  1',
   bank=['the gathering', 'the checker', 'the station', 'the direction',
         'the judgement', 'the decision'],
   bank_head='The six steps these lines belong to',
   pics=['form', 'screen', 'balance', 'tick'],
   pairs=[('The list is gathered: bought, brewed, borrowed, sometimes.', '1'),
          ('The checker compares the list and flags a pair.', '2'),
          ('The station is found: where do these two meet?', '3'),
          ('The direction is stated: which way, and how fast?', '4'),
          ('The pharmacist judges the pair for this patient.', '5'),
          ('The prescriber decides: watch, change, lower, or withhold.', '6')],
   fig=F.step_sequence('FROM LIST TO DECISION',
     ['Gathered, by four questions.', 'Flagged, by the tireless checker.',
      'Placed: the station named.', 'Directed: the level’s path stated.',
      'Judged, for this one patient.', 'Decided, by the licensed hand.'],
     stop_points=[1],
     note='The marked step is the human one. Everything downstream stands on '
          'it.'),
   fig_cap='The six steps, once they are in the right order.'),
 dict(skill='listening', title='Four things from 5.1 that you did not write down',
   kind='choice', rubric='Listen to 5.1 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These are not '
       'the questions you answered in part 5.',
   example='The lecturer draws   a) a new map   b) no new map   c) two maps.   '
           'Answer: b',
   bank=['the humility', 'the count', 'the furniture', 'next week'],
   bank_head='The four small things to listen for this time',
   pics=['speech', 'counttriangle', 'book', 'calendar'],
   pairs=[('The sentence to repeat until it is furniture is   a) one falls, '
           'three climb   b) read the label   c) ask the checker', 'a'),
          ('The checker knows   a) the patient   b) thousands of pairs   '
           'c) the future', 'b'),
          ('The student’s year belongs to   a) memorising pairs   b) the '
           'mechanism   c) the prices', 'b'),
          ('Next week’s subject is   a) the dose   b) the fridge   c) the '
           'law', 'a')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the four stations', 'the count: one falls, three climb'],
      ['the juice story', 'what the checker does not know'],
      ['the binding cure', 'what the student’s year is for']]),
   fig_cap='The same recording, listened to for different things.'),
 dict(skill='speaking', title='The neighbour who wants a verdict',
   rubric='Give everything you can — and refuse the verdict without refusing '
          'the person.',
   how='Student B is a neighbour: “You study pharmacy — my two medicines are '
       'on this warning website. Should I stop one?” Explain the mechanism '
       'if the page names the station; gather what you can; hand the verdict '
       'over warmly. Three minutes, then swap.',
   model=[('Partner', 'The website says my two medicines interact. Should I '
           'stop one?'),
          ('You', 'Do not stop anything tonight — stopping suddenly can be '
           'worse than the meeting.'),
          ('You', 'I can tell you how it works: if the page is right, one '
           'slows the removal of the other, and its level can climb slowly.'),
          ('You', 'What I cannot tell you is what to do — that needs your '
           'whole picture, and that is the pharmacist’s job.'),
          ('You', 'Take both boxes to the pharmacy tomorrow and ask them to '
           'check the pair.'),
          ('Partner', 'So it might be nothing?'),
          ('You', 'It might be nothing, and it deserves the check. Both are '
           'true.')],
   checklist=['the do-not-stop-suddenly line came first',
              'the mechanism was offered, conditionally and calmly',
              'the verdict was refused without the person being refused',
              'the next step was concrete: both boxes, tomorrow, the '
              'pharmacist'],
   fig=F.conversation('THE VERDICT, DECLINED WARMLY',
     dict(name='You', role='pharmacy student', skin='2', hair='black',
          style='short', tunic='teal'),
     dict(name='The neighbour', role='frightened by a website', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'The website says my two medicines interact. Should I stop one?'),
      ('L', 'Do not stop anything tonight — sudden stopping can be worse.'),
      ('L', 'I can tell you how it works, if the page is right.'),
      ('L', 'What I cannot tell you is what to do — that needs your whole '
       'picture.'),
      ('L', 'Take both boxes to the pharmacy tomorrow and ask them to check '
       'the pair.'),
      ('R', 'So it might be nothing?'),
      ('L', 'It might be nothing, and it deserves the check. Both are true.')],
     note='Everything given, nothing overstepped — and the neighbour has a '
          'plan.'),
   fig_cap='The refusal that still helps: mechanism yes, verdict no, next step '
           'always.'),
 dict(skill='writing', title='The same paragraph, for the gut',
   rubric='Write the mechanism paragraph for a gut meeting — where the clock '
          'DOES cure it.',
   how='Not the paragraph from part 8. Binding, this time: the rule, the '
       'prediction, the unless — and the cheap cure stated with its hours.',
   model=['This pair meets in the gut. If one medicine binds the other, the '
          'bound one cannot cross the gut wall, and less of it is absorbed; '
          'its level never properly rises. If this patient takes both at the '
          'same breakfast, they will meet in the gut every morning, and the '
          'second medicine will quietly do less than its dose promises. '
          'Unless the doses are separated, the under-treatment will continue '
          'unnoticed. Here, unlike at the liver, time is a cure: if the two '
          'are taken two hours apart, they never share the gut, and both '
          'work in full. The timing plan still goes to the pharmacist, who '
          'judges it against everything else this patient takes.'],
   scaffold=['The station', 'The binding rule, zero conditional',
             'The breakfast prediction, first conditional', 'The unless '
             'warning', 'The cure with its hours — and the handover'],
   checklist=['the station opened the paragraph',
              'the falling direction was stated: the level never rises',
              'the prediction used will',
              'the two-hour cure appeared with its contrast to the liver',
              'the handover closed it'],
   fig=F.mini_table('LIVER AND GUT, SIDE BY SIDE',
     ['Move', 'The liver paragraph', 'The gut paragraph'],
     [['direction', 'the level climbs over days', 'the level never rises'],
      ['the clock', 'no help — the block outlasts gaps', 'the whole cure — '
       'two hours apart'],
      ['the danger', 'too much, slowly', 'too little, quietly']],
     highlight=[1]),
   fig_cap='Same grammar, opposite physics. The clock line is where the two '
           'paragraphs part.'),
 dict(skill='reading', title='Rule, prediction, or warning?',
   kind='sort', rubric='Write R for a body rule (zero), P for a patient '
                       'prediction (first), W for an unless warning.',
   columns=('R', 'P', 'W'),
   how='The body’s laws take the zero; this patient’s tomorrow takes the '
       'first; the if-not takes unless. Then write one of each about a pair '
       'you invent.',
   example='If one binds the other, less is absorbed.  —  R',
   bank=['true every time', 'this patient’s tomorrow', 'the if-not', 'the '
         'grammar check'],
   bank_head='What each sentence is doing',
   pics=['book', 'calendar', 'cross', 'tick'],
   pairs=[('If one binds the other, less is absorbed.', 'R'),
          ('If you take them at the same breakfast, they will meet.', 'P'),
          ('Unless the list is whole, the checker will miss the pair.', 'W'),
          ('If a medicine blocks the workers, the level climbs.', 'R'),
          ('Unless we separate them, the binding will happen every morning.', 'W'),
          ('If we move one dose to night, they will never share the gut.', 'P')],
   fig=F.contrast('THREE FRAMES, HEARD APART',
     'THE BODY’S LAW', ['If one binds the other, less is absorbed.',
                        'If the workers are blocked, the level climbs.',
                        'Present, both sides — true every time.'],
     'THIS PATIENT', ['If you take them together, they will meet.',
                      'Unless we separate them, it will happen daily.',
                      'Will — because tomorrow is being predicted.'],
     'the rule, owned by every body', 'the prediction and the warning, owned '
     'by this one'),
   fig_cap='Hear the frame and you hear the thinking. That is why the grammar '
           'is the lesson.'),
],

fluency=dict(
  title='The four meetings, three times',
  rubric='Tell the whole interaction map out loud, to three different partners.',
  how='Four minutes with the first partner, three with the second, two with the '
      'third. Say the same map every time. Nothing new goes in.',
  content=['Open with the claim: an interaction is a journey event — four '
           'stations.',
           'The gut: if one binds the other, less is absorbed — the one '
           'level that falls.',
           'The liver: if one blocks the workers, the level climbs over days.',
           'The job: if both push the same door, the effect doubles up.',
           'The kidneys: if the washing-out slows, the level stays high.',
           'Close with the count and the boundary: one falls, three climb — '
           'the checker flags, the pharmacist judges, the prescriber '
           'decides.'],
  words=['an interaction', 'to interact', 'to bind', 'to block', 'to double up',
         'the medicines list', 'to separate', 'to flag'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can carry the whole interaction map in six sentences, each with '
        'its condition — which is the explanation every tutorial and every '
        'counter will ask you for.',
  ask='Which station lost its if-sentence first when you spoke faster, and '
      'what does that tell you to drill?',
  icons=['superimposed', 'balance', 'counttriangle', 'tick']),

cases_intro='Three short cases from the first term. Each one can be answered in '
            'more than one way. Work in threes. Say what you would do, and give '
            'a reason every time. The words you need are under each case.',
cases=[
 dict(tier='B', title='The grandmother’s nightly tea',
  situation=['Lina’s grandmother takes a prescribed blood-thinning tablet. At '
             'dinner, Lina learns she also drinks a strong herbal tea every '
             'night — one of the herbs Lina’s lecture named as a possible '
             'worker-blocker.',
             'The grandmother has drunk it for years, feels fine, and is '
             'proud of the habit. Lina is three weeks into interactions and '
             'not anybody’s pharmacist.'],
  who=['Lina Petrova'],
  facts=['The tablet is prescribed and important.',
         'The tea is nightly, strong, and names a possible worker-blocker.',
         'Years of habit and no visible harm so far.',
         'Lina can state mechanisms; she cannot judge pairs.'],
  question='What can Lina say and do tonight that is true, kind and inside her '
           'training?',
  questions=['What does Lina actually know, and what does she only suspect?',
             'Why is “stop the tea” the wrong sentence — even if it turned '
             'out right?',
             'What is the clear next step, and who takes it?'],
  words=['to block', 'the workers', 'the medicines list', 'to flag', 'the '
         'pharmacist'],
  language=[('Saying what she knows', ['Some herbs can slow the way the body '
                                       'clears a medicine.',
                                       'I do not know if yours is one — but '
                                       'it is worth a proper check.']),
            ('The next step', ['Shall we put the tea on your medicines list '
                               'and ask the pharmacist together?',
                               'Bring the tea’s name — exactly as the box '
                               'writes it.'])],
  how='In threes. Five minutes. One person writes the two sentences down, word '
      'for word.',
  point='You can raise a real question without issuing a verdict, and turn a '
        'dinner worry into a pharmacy question.',
  ask='Say your group’s two sentences to the grandmother, at dinner speed.',
  note='The tea may be harmless. That is exactly why the check, not the '
       'verdict, is the right move.',
  icons=['person', 'drop', 'form', 'speech'],
  guidance=('Common practice', 'Herbal products join the medicines list and '
            'are checked like medicines',
            'General professional guidance, 2025–2026.')),
 dict(tier='C', title='The classmate with the memorised hundred',
  situation=['A classmate has memorised a hundred interacting pairs from a '
             'revision page and tests everyone at lunch. He is fast, often '
             'right, and openly laughing at “mechanism talk”: the test, he '
             'says, rewards pairs, not stories.',
             'Marcus has seen the past papers: every interaction question '
             'asks why, and the checker in every pharmacy already knows more '
             'pairs than any human.'],
  who=['Marcus Oyelaran'],
  facts=['The classmate’s hundred pairs are mostly correct.',
         'Past papers ask for mechanisms: where, and which way.',
         'Checkers already out-memorise every human.',
         'The classmate is loud, quick, and not wrong about effort.'],
  question='What does Marcus say that credits the work and still argues for '
           'the map?',
  questions=['What is genuinely strong in the hundred-pairs method?',
             'Where exactly does it fail — in the test, and at the counter?',
             'What one question turns any memorised pair back into a '
             'mechanism?'],
  words=['an interaction', 'to block', 'to bind', 'the checker', 'to flag'],
  language=[('Honouring first', ['A hundred pairs is real work, and it will '
                                 'win you marks.']),
            ('Arguing the map', ['But the paper asks why — and the checker '
                                 'already knows more pairs than both of us.',
                                 'Ask each pair one question: where do they '
                                 'meet, and which way does the level move?'])],
  how='In threes. Five minutes. Try the one question on three invented pairs, '
      'out loud.',
  point='You can turn a rival method into a stepping stone: every memorised '
        'pair is one question away from a mechanism.',
  ask='Say the crediting sentence and the one question, back to back.',
  note='He is not wrong to memorise; he is early-stopping. Say it that '
       'kindly.',
  icons=['person', 'book', 'speech', 'tick']),
 dict(tier='C', title='The post that says take everything at once',
  situation=['Lina’s sister shares a post: “Doctors split your doses to keep '
             'you coming back. Save time — take all your daily medicines '
             'together at breakfast.” Thousands of likes.',
             'The sister takes one medicine her label says to keep away from '
             'stomach medicines, and she also takes a fizzy stomach powder '
             'most mornings.'],
  who=['Lina Petrova'],
  facts=['The post’s claim is false and easy to like: one breakfast, everything.',
         'The sister’s own label asks for separation.',
         'She takes the powder most mornings — a real binding risk.',
         'She will read one short answer, not a lecture.'],
  question='What does Lina write back, in three sentences the sister will read '
           'and act on?',
  questions=['Which small true thing can be agreed with first?',
             'Where exactly does the post go wrong for HER?',
             'What is the one action line at the end?'],
  words=['to bind', 'to separate', 'the gut', 'the medicines list', 'the '
         'label'],
  language=[('Agreeing first', ['It is true that fewer dose times are easier '
                                'to remember.']),
            ('Making it hers', ['But your own two stick together in the '
                                'stomach if they share a breakfast — that is '
                                'why your label asks for the gap.']),
            ('The action line', ['Keep your label’s hours; ask the pharmacist '
                                 'before changing any timing.'])],
  how='In threes. Five minutes. Write the three sentences, then read them at '
      'message speed.',
  point='You can beat a convenient lie with the reader’s own label — three '
        'sentences, then stop.',
  ask='Read your three sentences aloud exactly as the reply would be sent.',
  note='The post wins if the answer is a lecture. Make it about her two '
       'medicines, not about posts.',
  icons=['phone', 'clock', 'speech', 'tick']),
],

end_fig_title='THE MEETINGS, IN ONE PICTURE',
end_fig_steps=['An interaction is a journey event: four stations, no new map.',
               'The gut: if one binds the other, less is absorbed — the one '
               'level that falls. Time cures it.',
               'The liver: if one blocks the workers, the level climbs over '
               'days. Time does not.',
               'The job: two pushes, one door — the effect doubles up.',
               'The kidneys: slowed washing-out — the level stays high.',
               'The hands: the checker flags, the student gathers and '
               'explains, the pharmacist judges, the prescriber decides.'],
end_fig_note='Six lines. If you only remember one, remember: one falls, three '
             'climb.',
end_fig_cap='The whole of Unit 3 on one page.',

# ---- what closes each part, and the space it has to fill -----------------
p1_recap=['You have guessed where two medicines could get in each other’s way, and found all '
          'four places already on Unit 2’s map.',
          'You have met the gatherer’s problem: the things people take but do '
          'not call medicines.'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['superimposed', 'balance', 'form', 'clock'],
p2_recap=['Eight terms you can now use: an interaction, to interact, to bind, '
          'to block, to double up, the medicines list, to separate, to flag.',
          'Ten sentences that carry two medicines from one breakfast to one '
          'safe plan.',
          'One rule to keep: the checker flags; people judge and decide.'],
p2_ask='Which three of the eight terms would you need to explain the two-hour '
       'gap?',
p3_recap=['You have gone from knowing a term when you see it to using it '
          'yourself.',
          'Every term in this part comes back in the listening, so say them '
          'out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['superimposed', 'cross', 'form', 'speech'],
p4_recap=['The body’s law takes the zero conditional; this patient’s tomorrow '
          'takes the first; the warning takes unless.',
          'The if-half never takes will — and the thinking lives in choosing '
          'the frame.'],
p4_ask='Say one rule, one prediction and one warning about a pair you invent.',
p10_recap=['You can map any warning onto four stations, state its direction, '
           'test the clock cure, and hand the decision to its owner.',
           'You can gather a list with four kind questions, and write the '
           'three documents: the mechanism paragraph, the list, the card.',
           'Unit 4 asks why the dose is what it is. The conditionals keep '
           'working underneath.'],
p10_ask='Tell the four meetings to the person next to you, from memory, with '
        'their directions.',
)

for _i, _pt in enumerate([
    'You now know the four meeting places and their count — one falls, three '
    'climb — and that the student’s year belongs to the mechanism, not the '
    'memorised pair.',
    'You now know how to walk a warning: station, direction, the clock test, '
    'the one-sentence note — and whose the decision is.',
    'You now know the four questions that make a list whole: bought, brewed, '
    'borrowed, sometimes — and that the gatherer never judges.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which meeting makes a level fall, and what cures it?'
U['listening'][1]['ask'] = 'Why did separation not help, and what went to the '\
                           'prescriber?'
U['listening'][2]['ask'] = 'What did the four questions find that “two tablets '\
                           'a day” did not show?'

for _i, _pt in enumerate([
    'You can tell the four meetings in journey order, each with its '
    'conditional and its direction.',
    'You can carry the two-hour rule across the counter in plain words, and '
    'answer the forgotten-morning question kindly.',
    'You can walk a red box to a one-sentence note — and stop, deliberately, '
    'at the boundary.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A thousand warnings rest on a handful of mechanisms, and the mechanisms '
    'live on a map you already know.',
    'A medicines list is a picture of one body’s traffic, drawn by four '
    'kind questions — and no machine gathers it.',
    'The checker flags, the student gathers and explains, the pharmacist '
    'judges, the prescriber decides: four hands, one warning.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A mechanism paragraph thinks in frames: the rule, the prediction, the '
    'warning, the handover.',
    'A gathered list earns trust by being honest: real frequencies, no '
    'opinions, the sometimes-items marked.',
    'A waiting-room card does in five plain sentences what no checker can '
    'do: it makes the list whole.']):
    U['writing'][_i]['point'] = _pt
