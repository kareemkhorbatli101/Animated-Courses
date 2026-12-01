# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=5,
level='A2.1',
allow=['teaspoon', 'teaspoonful', 'proof', 'prove', 'frequency', 'ambiguous'],
title='Handing It Over, and Hearing It Back',
strap='CEFR A2.1  ·  Grammar: the plain order with once and twice — take one twice a day  ·  The medicine is handed over, and the '
      'person says the plan back to you',
threads={'domain': ['the bag', 'the plan', 'the teachback'],
         'function': ['giving the instruction plainly', 'asking for '
                      'the plan back', 'catching the gap before they '
                      'leave']},
can_do=['hand a medicine over with its plan said plainly',
        'use the plain order with once, twice and three times a day',
        'ask the person to say the plan back, warmly',
        'catch a wrong read-back before the person leaves',
        'bring the pharmacist in when the read-back is not right'],
recycles='Unit 4’s three questions and Unit 4’s label. The questions '
         'were asked going in; now the plan goes out, and comes '
         'back.',
prepares='Unit 6, where there is no medicine to hand over today, and '
         'the kind no must still be clear.',

warm=['You hand somebody a bag and say how to take the medicine. '
      'How do you know they understood?',
      'A person nods and says “yes, yes”. Does a nod mean they '
      'know the plan? What would prove it?',
      'Why is the moment of handing over the last chance to catch '
      'a mistake — and the easiest?'],
warm_fig=F.mini_table('THE HAND-OVER, STEP BY STEP',
    ['Step', 'What you do'],
    [['the bag', 'check the name on it is theirs'],
     ['the plan', 'say it plainly: take one twice a day'],
     ['the how', 'add it: with food, with water'],
     ['the teachback', 'ask them to say the plan back'],
     ['the catch', 'fix any gap now — or bring the pharmacist']],
    highlight=[3]),
warm_fig_cap='Five steps. The teachback — the person saying the plan '
             'back — is the one that turns a nod into proof.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE HAND-OVER',
    [('the bag','send'),('the plan','form'),
     ('the teachback','speech'),('to hand over','door'),
     ('to repeat','person')], cols=5,
    note='Five words. You will run a whole hand-over with them by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of handing a medicine over, '
             'with the teachback — the person saying the plan back — '
             'highlighted.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back to this page whenever a '
              'task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 5',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the bag', pos='noun', thread='domain',
      definition='the finished medicine, labelled, ready to give',
      example='Check the name on the bag before you hand it over.',
      collocation='the right bag  ·  the name on the bag', recycle=[6, 8]),
 dict(term='the plan', pos='noun', thread='domain',
      definition='how much, how often and how — said out loud',
      example='Say the plan plainly: take one twice a day, with '
              'food.',
      collocation='the whole plan  ·  the plan in plain words', recycle=[6, 10]),
 dict(term='the teachback', pos='noun', thread='domain',
      definition='the person saying the plan back in their own '
                 'words',
      example='The teachback turns a nod into proof.',
      collocation='ask for the teachback  ·  a clear teachback', recycle=[7, 9]),
 dict(term='the gap', pos='noun', thread='domain',
      definition='the part of the plan the person got wrong or '
                 'missed',
      example='The teachback shows the gap while you can still fix '
              'it.',
      collocation='catch the gap  ·  a small gap', recycle=[7, 9]),
 dict(term='to hand over', pos='verb', thread='function',
      definition='to give the bag, with the plan said',
      example='Never hand over in silence — the plan goes with the '
              'bag.',
      collocation='hand it over  ·  handed over with a plan', recycle=[6, 8]),
 dict(term='to repeat', pos='verb', thread='function',
      definition='to say the plan back, as the person understood '
                 'it',
      example='Ask them to repeat it, warmly, not as a test.',
      collocation='repeat the plan  ·  could you repeat it?', recycle=[7, 10]),
 dict(term='to check', pos='verb', thread='function',
      definition='to compare the read-back with the real plan',
      example='Check the read-back against the label, every time.',
      collocation='check the name  ·  checked and matched', recycle=[8, 9]),
 dict(term='to fix', pos='verb', thread='function',
      definition='to put a wrong read-back right, kindly',
      example='Fix the gap now; a gap caught here costs '
              'nothing.',
      collocation='fix it now  ·  fixed before they leave', recycle=[9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go '
         'on.',
receptive=[
 dict(term='once a day', definition='one time each day',
      example='Take one once a day, in the morning.'),
 dict(term='twice a day', definition='two times each day',
      example='Take one twice a day, morning and night.'),
 dict(term='three times a day', definition='morning, afternoon '
      'and night — three doses',
      example='Take one three times a day, after meals.'),
 dict(term='the read-back', definition='what the person says when '
      'they repeat the plan',
      example='The read-back is the teachback, heard.'),
 dict(term='the nod', definition='a yes with the head that proves '
      'nothing',
      example='A nod is not a plan; the read-back is.'),
 dict(term='warmly', definition='with a kind voice, not like a '
      'test',
      example='Asked warmly, the teachback does not insult.'),
 dict(term='before they leave', definition='while the person is '
      'still at the counter',
      example='Everything is cheap to fix before they leave.'),
 dict(term='the collection', definition='the act of picking up a '
      'ready medicine',
      example='The collection ends with a plan, not just a bag.'),
 dict(term='plain words', definition='everyday words a worried '
      'person can hold',
      example='Say the plan in plain words, slowly.'),
 dict(term='the whole plan', definition='how much, how often and '
      'how, together',
      example='The whole plan, or the person leaves with half.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They hand a medicine over, ask for '
               'the plan back, and catch a gap before the person '
               'leaves.',
phrases=[
 ('Saying the plan',
  ['Take one tablet twice a day, with food.',
   'That is morning and evening — two in the day.']),
 ('Asking for the teachback',
  ['Just so I know I have been clear — how will you take it?',
   'Tell me the plan back, in your own words.']),
 ('Catching the gap',
  ['Nearly — it is twice a day, not twice at once.',
   'Let me say that part again, more clearly.']),
 ('Bringing the pharmacist in',
  ['One moment — our pharmacist will go through this with you.',
   'This one is worth a word with her, before you go.']),
],
phrase_note='Imperatives carry the plan — take one, use it, finish '
            'them — and once, twice, three times a day carry the '
            'frequency. The teachback is never “do you '
            'understand?”; it is “how will you take it?”',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the hand-over table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the bag', 'the finished medicine, labelled and '
          'ready'),
         ('the plan', 'how much, how often and how, said out '
          'loud'),
         ('the teachback', 'the person saying the plan back'),
         ('the gap', 'the part they got wrong or missed'),
         ('to hand over', 'to give the bag, with the plan '
          'said'),
         ('to fix', 'to put a wrong read-back right, kindly')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='Check the name on the bag before you hand it over.',
      how='The eight terms are on the preview page.',
      pairs=[('Check the name on the ____________ before you hand '
              'it over.', 'bag'),
             ('Say the ____________ plainly: take one twice a '
              'day.', 'plan'),
             ('The ____________ turns a nod into proof.', 'teachback'),
             ('The teachback shows the ____________ while you can '
              'still fix it.', 'gap'),
             ('Never ____________ ____________ in silence.', 'hand over'),
             ('Ask them to ____________ it, warmly, not as a '
              'test.', 'repeat'),
             ('____________ the read-back against the label, every '
              'time.', 'Check'),
             ('____________ the gap now; a gap caught here costs '
              'nothing.', 'Fix')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one '
             'that does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the bag / the plan / the teachback / to fix  —  to '
              'fix is a verb, the others are things',
      bank=['a thing in the hand-over', 'something you do', 'a '
            'kind of answer', 'a frequency'],
      bank_head='The four groups these words fall into',
      pics=['send', 'pen', 'speech', 'clock'],
      pairs=[('the bag / the plan / the teachback / to fix', 'to fix'),
             ('to hand over / to repeat / to check / the '
              'gap', 'the gap'),
             ('once a day / twice a day / three times a day / the '
              'bag', 'the bag'),
             ('the nod / the read-back / the teachback / the '
              'pharmacist', 'the pharmacist'),
             ('warmly / plainly / before they leave / the '
              'plan', 'the plan')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the name on the bag',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('the name on the ____________', 'bag'),
             ('the whole ____________', 'plan'),
             ('ask for the ____________', 'teachback'),
             ('catch the ____________', 'gap'),
             ('could you ____________ it?', 'repeat'),
             ('____________ it now', 'fix')]),
 dict(kind='short', rubric='Say these out loud to your partner. '
                           'Then write them.',
      example='Say the plan.  (Take one tablet twice a day, with '
              'food.)',
      how='Use the sentences from the preview page. Then hand your partner a pretend bag and run the whole hand-over in '
          'your own words.',
      pairs=[('Say the plan.',
              'Take one tablet twice a day, with food.'),
             ('Add the when.',
              'That is morning and evening — two in the day.'),
             ('Ask for the teachback.',
              'Just so I know I have been clear — how will you '
              'take it?'),
             ('Catch a gap.',
              'Nearly — it is twice a day, not twice at once.'),
             ('Fix it.',
              'Let me say that part again, more clearly.'),
             ('Bring the pharmacist in.',
              'One moment — our pharmacist will go through this '
              'with you.')]),
],

g_point='imperatives with once, twice and three times a day',
g_source='the saying-the-plan sentences on the preview page',
g_rule=['The plain order gives the instruction with no subject: take one tablet.',
        'Once, twice and three times a day give the frequency: '
        'take one twice a day.',
        'The order can also warn: do not take more than four.',
        'Add the how to the order: take it with food.',
        'The plain when helps: morning and night, after meals, at '
        'bedtime.'],
g_mnemonic_title='FOUR SHAPES OF THE SPOKEN PLAN',
g_mnemonic=[('take one …', 'the instruction, plainly',
             'Take one tablet.', 'pill'),
            ('… twice a day', 'the frequency',
             'Take one twice a day.', 'clock'),
            ('… with food', 'the how',
             'Take it with food.', 'tick'),
            ('do not …', 'the warning',
             'Do not take more than four in a day.', 'cross')],
g_mnemonic_cap='The instruction, the frequency, the how, and the '
               'warning: four shapes carry any spoken plan.',
g_mnemonic_note='If you only learn one thing, learn twice a day — '
                'and that it means two in the day, not two at '
                'once.',
g_fig=('TWO WAYS TO HAND IT OVER', 'THE SILENT HAND-OVER',
       ['Here you are.',
        'It is all on the label.',
        'You know how it works.',
        'Next, please.'],
       'THE SPOKEN HAND-OVER',
       ['Take one tablet twice a day, with food.',
        'That is morning and evening.',
        'How will you take it — just so I have been clear?',
        'Perfect. See you next time.'],
       'the plan stays on the paper', 'the plan goes into the '
       'person'),
g_fig_cap='The same bag, handed over two ways. Only one puts the '
          'plan where it is needed — in the person.',
g_tasks=[
 dict(kind='gap', rubric='Write once, twice, or three times.',
      example='Take one tablet ____________ a day, morning and '
              'night.  →  twice',
      pairs=[('Take one tablet ____________ a day, morning and '
              'night.', 'twice'),
             ('Take one ____________ a day, in the morning.', 'once'),
             ('Take one ____________ a day, after meals.', 'three times'),
             ('Use the inhaler ____________ a day, morning and  '
              'evening.', 'twice'),
             ('Take it ____________ a day, at bedtime only.', 'once'),
             ('Take two ____________ a day, with each main '
              'meal.', 'three times')]),
 dict(kind='short', rubric='Turn the silent line into a spoken '
                           'plan.',
      example='Here you are.  →  Take one tablet twice a day, with '
              'food.',
      pairs=[('Here you are.',
              'Take one tablet twice a day, with food.'),
             ('It is on the label.',
              'That is morning and evening — two in the day.'),
             ('You know how it works.',
              'Use the inhaler twice a day — two breaths each time.'),
             ('Just take them.',
              'Finish the whole course, even if you feel '
              'better.'),
             ('Do not worry about it.',
              'Do not take more than four in one day.'),
             ('Off you go.',
              'How will you take it — just so I have been '
              'clear?')]),
 dict(kind='short', rubric='Answer from the hand-over table at the '
                           'start of this unit.',
      example='What do you check first?  (the name on the bag)',
      pairs=[('What do you check first?', 'the name on the bag'),
             ('What do you say plainly?', 'the plan: take one '
              'twice a day'),
             ('What do you add to the plan?', 'the how: with '
              'food, with water'),
             ('What turns a nod into proof?', 'the teachback — '
              'the person saying it back'),
             ('When is a gap cheap to fix?', 'now, before they '
              'leave'),
             ('What do you do when the read-back is wrong and '
              'you are unsure?', 'bring the pharmacist in')]),
 dict(kind='gap', rubric='Find what is wrong in each line and write '
                         'the right word.',
      example='Take one tablet two a day.  →  twice',
      pairs=[('Take one tablet two a day.', 'twice'),
             ('Takes one tablet twice a day.', 'Take'),
             ('Do not takes more than four.', 'take'),
             ('Twice a day means two at once.', 'two in the day'),
             ('A nod is a plan.', 'read-back'),
             ('Fix the gap after they leave.', 'before')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you listen, '
             'then the task after. The transcripts are at the back '
             'of this book, but do not read them first.',
listening=[
 dict(title='A hand-over, played whole', genre='counter '
            'exchange',
      what='Grace handing a medicine over to Mr Price with the '
           'plan said and the teachback caught',
      speakers=['Grace Mensah', 'Mr Price'],
      conv_lines=[('L', 'Here is yours, Mr Price. Take one '
                        'twice a day.'),
                  ('R', 'One twice a day. Both in the '
                        'morning?'),
                  ('L', 'Nearly — one morning, one evening.'),
                  ('R', 'Ah. Morning and evening.'),
                  ('L', 'That is it. With food, each time.'),
                  ('R', 'Morning and evening, with food. '
                        'Got it.')],
      conv_note='Six turns: the plan, the gap, the fix, the '
                'clean read-back.',
      conv_cap='A whole hand-over — and a gap caught and fixed '
               'before the bag leaves.',
      fig=F.step_sequence('THE HAND-OVER, MOVE BY MOVE',
            ['The bag: the name checked, theirs.',
             'The plan: take one twice a day.',
             'The teachback: how will you take it?',
             'The gap: both in the morning — caught.',
             'The fix: one morning, one evening, with food.'],
            note='Five moves. Listen for the exact moment the '
                 'gap appears.'),
      fig_cap='The shape of the hand-over, before you hear it.',
      script=[('Grace', 'Here is yours, Mr Price. Let me go '
               'through it.'),
              ('Grace', 'Take one tablet twice a day.'),
              ('Mr Price', 'One twice a day. Both in the '
               'morning, then?'),
              ('Grace', 'Nearly — and this is the important '
               'bit.'),
              ('Grace', 'Twice a day means one in the '
               'morning, one in the evening.'),
              ('Mr Price', 'Ah. Not both together.'),
              ('Grace', 'Not both together. Spread across the '
               'day.'),
              ('Mr Price', 'Morning and evening. I see.'),
              ('Grace', 'And take it with food, each time.'),
              ('Mr Price', 'With food. Does that matter?'),
              ('Grace', 'For this one, yes. It sits better after food.'),
              ('Mr Price', 'Right. With food.'),
              ('Grace', 'So, just so I know I have been '
               'clear —'),
              ('Grace', 'how will you take it?'),
              ('Mr Price', 'One in the morning, one in the '
               'evening, with food.'),
              ('Grace', 'Perfect. That is exactly it.'),
              ('Grace', 'A quick say-back, every bag. It is '
               'how I keep you safe.'),
              ('Mr Price', 'The last person just said “twice '
               'a day” and that was that.'),
              ('Grace', 'And you nearly took them both at '
               'breakfast.'),
              ('Mr Price', 'I nearly did.'),
              ('Grace', 'That is why I ask you to say it back.'),
              ('Grace', 'Not a test — a check on me.'),
              ('Mr Price', 'A check on you. I like that.'),
              ('Grace', 'Most people do, once I explain it.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what catches the '
                 'gap.',
          how='Use the move-by-move figure. Decide, then '
              'listen.',
          example='The gap is caught by   a) the label   b) the '
                  'teachback   c) luck.   Answer: b',
          bank=['the bag', 'the plan', 'the teachback', 'the '
                'fix'],
          bank_head='The moves of the hand-over',
          pics=['send', 'form', 'speech', 'tick'],
          pairs=[('Mr Price first thinks to take them   a) one a '
                  'day   b) both in the morning   c) at '
                  'night', 'b'),
                 ('Twice a day means   a) two at once   b) one '
                  'morning, one evening   c) every two '
                  'hours', 'b'),
                 ('Grace calls the teachback   a) a test   b) a '
                  'check on herself   c) a rule', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Here is yours, Mr Price. Let me go '
                       'through it.',
               pairs=[('Twice a day means one in the morning, '
                       'one in the ____________.', 'evening'),
                      ('Not both ____________.', 'together'),
                      ('It sits better after '
                       '____________.', 'food'),
                      ('How will you ____________ it?', 'take'),
                      ('And you nearly took them both at '
                       '____________.', 'breakfast'),
                      ('Not a test — a ____________ on '
                       'me.', 'check')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What did Mr Price nearly do?  (take both '
                       'tablets in the morning)',
               pairs=[('What did Mr Price nearly do?',
                       'take both tablets in the morning'),
                      ('What does “twice a day” really mean?',
                       'one in the morning, one in the '
                       'evening'),
                      ('What is the teachback, in Grace’s '
                       'words?',
                       'a check on her, not a test of him'),
                      ('What did the last person say?',
                       'just “twice a day”, and nothing '
                       'more'),
                      ('When was the gap caught?',
                       'at the counter, before the bag '
                       'left')])),
 dict(title='Why we ask them to say it back', genre='colleague '
            'coaching',
      what='Petra explaining to Grace why the teachback is a '
           'check on the counter, not a test of the person',
      speakers=['Petra Horakova', 'Grace Mensah'],
      conv_lines=[('L', 'The teachback is not “did you '
                        'understand?”'),
                  ('R', 'Because everyone says yes to that.'),
                  ('L', 'Right. Ask “how will you take it?” '
                        'instead.'),
                  ('R', 'And the plan comes back, or the gap '
                        'does.'),
                  ('L', 'Either way, you learn something '
                        'true.'),
                  ('R', 'A check on me, not a test of '
                        'them.')],
      conv_cap='The whole idea in six lines: ask for the plan, '
               'not for a yes.',
      fig=F.contrast('TWO QUESTIONS AT THE HAND-OVER',
            '“DO YOU UNDERSTAND?”', ['Everyone says yes.',
                                     'A nod proves nothing.',
                                     'The gap leaves with the '
                                     'bag.',
                                     'You find out at the next '
                                     'visit, or never.'],
            '“HOW WILL YOU TAKE IT?”', ['The plan comes back '
                                        'in words.',
                                        'A gap shows at '
                                        'once.',
                                        'You fix it while they '
                                        'are here.',
                                        'You learn whether you '
                                        'were clear.'],
            'a question that cannot fail', 'a question that '
            'tells the truth'),
      fig_cap='Two questions that sound alike. Only one of them '
              'can catch a mistake.',
      script=[('Grace', 'You always say the teachback is a '
               'check on me. Explain that.'),
              ('Petra', 'What happens if I ask “do you '
               'understand?”'),
              ('Grace', 'They say yes. Everyone says yes.'),
              ('Petra', 'A hundred times a day, always yes.'),
              ('Petra', 'Even when they do not. Especially '
               'then.'),
              ('Grace', 'Because no feels like owning up to something.'),
              ('Petra', 'So “do you understand?” cannot fail.'),
              ('Petra', 'A question that cannot fail is useless.'),
              ('Grace', 'And “how will you take it?”'),
              ('Petra', 'That one can fail.'),
              ('Petra', 'The plan comes back — or a gap does.'),
              ('Grace', 'And the gap is the useful part.'),
              ('Petra', 'The gap is the whole point.'),
              ('Petra', 'It is free news, while they are still here.'),
              ('Grace', 'Why do you call it a check on '
               'me?'),
              ('Petra', 'Because a gap usually means I was not clear.'),
              ('Petra', 'Not that they are slow.'),
              ('Grace', 'So the teachback marks my work, '
               'not theirs.'),
              ('Petra', 'Exactly. If the plan comes back '
               'wrong, I say it again, better.'),
              ('Grace', 'And never with a heavy breath.'),
              ('Petra', 'Never. The heavy breath teaches the next '
               'person to just nod.'),
              ('Grace', 'So: how will you take it, warmly, '
               'every time.'),
              ('Petra', 'Every time. It is the cheapest '
               'safety check we have.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the better '
                 'question.',
          how='Use the two-questions figure. Decide, then '
              'listen.',
          example='The useful question is   a) do you understand? '
                  '  b) how will you take it?   c) are you '
                  'sure?   Answer: b',
          bank=['the nod', 'the plan back', 'the gap', 'the '
                'check'],
          bank_head='The parts of the idea',
          pics=['person', 'form', 'cross', 'tick'],
          pairs=[('“Do you understand?” gets   a) the truth   b) '
                  'a yes   c) the plan', 'b'),
                 ('“How will you take it?” brings back   a) a '
                  'nod   b) the plan or a gap   c) '
                  'nothing', 'b'),
                 ('A gap usually means   a) they are slow   b) '
                  'I was not clear   c) the label is '
                  'wrong', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='What happens if I ask “do you '
                       'understand?”',
               pairs=[('They say yes. Everyone says '
                       '____________.', 'yes'),
                      ('A question that cannot fail is '
                       '____________.', 'useless'),
                      ('It is free ____________, while they '
                       'are still here.', 'news'),
                      ('A gap usually means I was not '
                       '____________.', 'clear'),
                      ('The heavy breath teaches the next person to '
                       'just ____________.', 'nod'),
                      ('It is the cheapest safety '
                       '____________ we have.', 'check')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why does “do you understand?” fail?  '
                       '(everyone says yes)',
               pairs=[('Why does “do you understand?” fail?',
                       'everyone says yes, even when they do '
                       'not'),
                      ('What does “how will you take it?” '
                       'bring back?',
                       'the plan — or the gap'),
                      ('Why is the gap the useful part?',
                       'it is free information, while they are '
                       'still here'),
                      ('Why a check on the counter, not a '
                       'test?',
                       'a gap usually means the counter was '
                       'not clear'),
                      ('What does a heavy breath teach the next '
                       'person?',
                       'to just nod, and hide the gap')])),
 dict(title='The read-back that saved the week', genre='told '
            'experience',
      what='Samir telling the story of a read-back that caught '
           'a serious gap before the person left',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'He read it back: “two spoonfuls, '
                        'twice a day.”'),
                  ('R', 'And the plan was?'),
                  ('L', 'Two spoonfuls once a day. Half what '
                        'he said.'),
                  ('R', 'He doubled it in his head.'),
                  ('L', 'And the read-back showed it, right '
                        'there.'),
                  ('R', 'One question, one catch.')],
      conv_cap='A doubled dose, caught in the read-back, fixed '
               'before the door.',
      fig=F.contrast('ONE READ-BACK, TWO ENDINGS',
            'NO TEACHBACK', ['The bag is handed over in '
                             'silence.',
                             'He doubles the dose at home, '
                             'sure he is right.',
                             'Nobody knows for a week.',
                             'The gap is found too late, or '
                             'not at all.'],
            'WITH TEACHBACK', ['How will you take it, he is '
                               'asked.',
                               '“Two spoonfuls twice a day” '
                               '— the gap speaks.',
                               'Once a day, Samir says, and '
                               'shows him.',
                               'The gap dies at the counter, '
                               'in ten seconds.'],
            'a doubled dose goes home', 'a doubled dose never '
            'leaves'),
      fig_cap='The same mistake, two endings. The teachback is '
              'the whole difference.',
      script=[('Rosa', 'You said a read-back saved your '
               'week once. Tell me.'),
              ('Samir', 'A liquid medicine. The plan was '
               'two spoonfuls, once a day.'),
              ('Rosa', 'Simple enough.'),
              ('Samir', 'Simple. I said it clearly. He '
               'nodded, the way they do.'),
              ('Rosa', 'But you asked for the teachback.'),
              ('Samir', 'How will you take it, I said.'),
              ('Samir', 'Just so I have been clear.'),
              ('Rosa', 'And he said?'),
              ('Samir', 'Two spoonfuls, twice a day.'),
              ('Rosa', 'Twice. Not once.'),
              ('Samir', 'He had doubled it in his head.'),
              ('Samir', 'A whole day’s dose, twice over.'),
              ('Rosa', 'Where did the “twice” come from?'),
              ('Samir', 'Who knows. His last medicine, '
               'maybe. The mind fills gaps.'),
              ('Rosa', 'And you caught it.'),
              ('Samir', 'The read-back caught it. I just '
               'asked the question.'),
              ('Rosa', 'What did you say to him?'),
              ('Samir', 'Nearly — once a day for this one.'),
              ('Samir', 'Let me show you on the label.'),
              ('Rosa', 'No scene. No telling-off.'),
              ('Samir', 'None. It was my job to be clear.'),
              ('Samir', 'And I had not been clear enough.'),
              ('Rosa', 'Ten seconds.'),
              ('Samir', 'Ten seconds against a week of double doses.'),
              ('Samir', 'The cheapest ten seconds I ever spent.'),
              ('Rosa', 'And the man?'),
              ('Samir', 'He thanked me.'),
              ('Samir', 'Said nobody had ever asked him to say it back.'),
              ('Rosa', 'Ten seconds, and a friend for life.'),
              ('Samir', 'That is the whole job, really.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the read-back '
                 'caught.',
          how='Look at the two-endings figure. Decide, then '
              'listen.',
          example='The read-back caught   a) the wrong bag   b) a '
                  'doubled dose   c) an allergy.   Answer: b',
          bank=['the plan', 'the read-back', 'the double', 'the '
                'fix'],
          bank_head='The four pieces of the story',
          pics=['form', 'speech', 'counttriangle', 'tick'],
          pairs=[('The real plan was   a) once a day   b) twice '
                  'a day   c) three times', 'a'),
                 ('The man read it back as   a) once   b) twice '
                  '  c) three times', 'b'),
                 ('Samir spent   a) ten seconds   b) ten '
                  'minutes   c) an hour', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='A liquid medicine. The plan was two '
                       'spoonfuls, once a day.',
               pairs=[('He nodded, the way they '
                       '____________.', 'do'),
                      ('Two spoonfuls, ____________ a '
                       'day.', 'twice'),
                      ('A whole day’s dose, ____________ '
                       'over.', 'twice'),
                      ('The mind fills ____________.', 'gaps'),
                      ('The read-back ____________ it.', 'caught'),
                      ('The cheapest ten ____________ I ever '
                       'spent.', 'seconds')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What was the real plan?  (two spoonfuls '
                       'once a day)',
               pairs=[('What was the real plan?',
                       'two spoonfuls, once a day'),
                      ('What did the man read back?',
                       'two spoonfuls twice a day — double'),
                      ('How did the gap get there?',
                       'the mind fills gaps; maybe an old '
                       'medicine'),
                      ('What did Samir say when he caught '
                       'it?',
                       'nearly — once a day — let me show you'),
                      ('What did the ten seconds buy?',
                       'a week of double doses, prevented')])),
],

speaking=[
 dict(title='The hand-over, run whole', genre='scripted model',
      rubric='Hand a medicine over: the plan, the how, the '
             'teachback, the fix.',
      how='Work in pairs. Read the model twice. Then close the '
          'book and hand your partner’s card over in your own '
          'words, catching the built-in gap.',
      model=[('You', 'Here is yours. Take one twice a day, '
              'with food.'),
             ('You', 'That is morning and evening.'),
             ('You', 'Just so I have been clear — how will you '
              'take it?'),
             ('Person', 'One twice a day — both at '
              'breakfast?'),
             ('You', 'Nearly — one morning, one evening.'),
             ('Person', 'Morning and evening. With food.')],
      conv=['Grace Mensah', 'Mr Price'],
      conv_lines=[('L', 'How will you take it?'),
                  ('R', 'Both in the morning?'),
                  ('L', 'One morning, one evening.'),
                  ('R', 'Ah — spread out. I see.')],
      frame=[['Change this', 'To this'],
             ['one twice a day', 'your card’s plan'],
             ['with food', 'your card’s how'],
             ['both at breakfast', 'your card’s built-in gap'],
             ['morning and evening', 'the right fix']],
      fig=F.phrase_box('THE HAND-OVER, IN FIVE LINES', [
          ('Plan', ['Take one twice a day, with food.']),
          ('When', ['That is morning and evening.']),
          ('Teachback', ['How will you take it — just so I '
                         'have been clear?']),
          ('Catch', ['Nearly — one morning, one evening.']),
          ('Close', ['Perfect. See you next time.'])]),
      fig_cap='A whole hand-over in five spoken lines, ending in '
              'a clean read-back.',
      checklist=['the plan was said before the bag was let go',
                 'the teachback asked “how”, not “do you '
                 'understand?”',
                 'the gap was caught and fixed warmly',
                 'the read-back came back clean at the end']),
 dict(title='The useless question, replaced', genre='register '
            'shift',
      rubric='A partner asks “do you understand?”; you replace '
             'it with a question that can catch a gap.',
      how='Your partner reads the cannot-fail column; you give '
          'the teachback version that asks for the plan. Then '
          'swap.',
      model=[('Partner', 'Do you understand?'),
             ('You', 'How will you take it — just so I have '
              'been clear?'),
             ('Partner', 'Is that clear?'),
             ('You', 'Tell me the plan back, in your own '
              'words.'),
             ('Partner', 'All right?'),
             ('You', 'When will you take the second one?')],
      frame=[['Change this', 'To this'],
             ['do you understand?', 'how will you take it?'],
             ['is that clear?', 'tell me the plan back'],
             ['all right?', 'when will you take the second '
              'one?'],
             ['any questions?', 'what will you do if you '
              'forget one?']],
      fig=F.contrast('TWO QUESTIONS, TWO RESULTS',
            'CANNOT FAIL', ['do you understand?',
                            'is that clear?',
                            'all right?'],
            'TELLS THE TRUTH', ['how will you take it?',
                                'tell me the plan back',
                                'when is the second one?'],
            'always gets a yes', 'gets the plan, or the gap'),
      fig_cap='A question that cannot fail cannot help. Replace '
              'it every time.',
      checklist=['every cannot-fail question got a real '
                 'replacement',
                 'each replacement asked for the plan, not a '
                 'yes',
                 'the replacements stayed warm, not like a '
                 'test',
                 'at least one asked “when”, not just '
                 '“how”']),
 dict(title='Read-backs from the cards', genre='role-play with a '
            'task',
      rubric='Hand over from a card and catch the wrong read-back '
             'the card builds in.',
      how='Student A plays the person and reads the plan back '
          'wrongly, as the card says; Student B catches it, fixes '
          'it, and checks again. Then swap.',
      model=[('You', 'Take two spoonfuls once a day. How will '
              'you take it?'),
             ('Person', 'Two spoonfuls twice a day.'),
             ('You', 'Nearly — once a day for this one.'),
             ('You', 'Let me show you on the label. When will '
              'you take it?'),
             ('Person', 'Two spoonfuls, once a day.'),
             ('You', 'Perfect. That is exactly it.')],
      conv=['Samir Haddad', 'a visitor'],
      conv_lines=[('L', 'How will you take it?'),
                  ('R', 'Two spoonfuls, twice a day.'),
                  ('L', 'Nearly — once a day. Let me '
                        'show you.'),
                  ('R', 'Once a day. I doubled it, '
                        'sorry.')],
      cards=[dict(who='Person card 1', brief='Plan: two '
                  'spoonfuls once a day. Read it back as '
                  '“twice a day” — a doubled dose. The '
                  'student must catch it, fix it warmly, and '
                  'check again.'),
             dict(who='Person card 2', brief='Plan: one '
                  'tablet twice a day, with food. Read it '
                  'back as “two tablets twice a day” — '
                  'doubled the quantity. The student catches '
                  'the number, fixes it, and re-checks.')],
      fig=F.step_sequence('WHEN THE READ-BACK IS WRONG',
            ['Hear the whole read-back before you speak.',
             'Say “nearly” — never “no”, never a heavy breath.',
             'Give the right plan, and show it on the '
             'label.',
             'Ask again: when, or how, will you take it?',
             'If it is still wrong, bring the pharmacist '
             'in.'],
            stop_points=[1],
            note='The marked step is the tone: “nearly” keeps '
                 'the person willing to try again. A heavy breath '
                 'teaches them to stop talking.'),
      fig_cap='Five moves for a wrong read-back. The tone is the '
              'move most easily lost.',
      checklist=['the whole read-back was heard first',
                 '“nearly” replaced “no”, with no heavy breath',
                 'the right plan was shown, not just said',
                 'a second check confirmed the fix']),
],

reading=[
 dict(title='Why a nod is not a plan',
      genre='textbook extract',
      fig=F.mini_table('WHAT EACH THING PROVES',
            ['The thing', 'What it proves'],
            [['a nod', 'nothing — it is free to give'],
             ['“yes, I understand”', 'nothing — it cannot '
              'fail'],
             ['“how will you take it?”', 'whether you were '
              'clear'],
             ['the plan said back', 'the plan arrived'],
             ['a gap in the read-back', 'where to say it '
              'again']],
            highlight=[3]),
      fig_cap='A nod and a yes cost nothing and prove nothing. '
              'The read-back is the only proof that travels.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which two things prove nothing?',
                      'What does a gap in the read-back '
                      'prove?']),
      text=[
       'The last step in a visit is the most dropped. The '
       'bag is ready. The queue is waiting. It is easy to '
       'say here you are and reach for the next basket. But '
       'that ending wastes the best safety check in the '
       'building. And the check costs ten seconds.',
       'Start with the nod. You say the plan. The person '
       'nods. The nod is warm, and it proves nothing. People '
       'nod to be polite. They nod because the queue is '
       'behind them. They nod because saying no feels hard. '
       'A nod is cheap, and carries no news.',
       '“Do you understand?” is the nod in words. It is '
       'worse, because it looks like a real question. But it '
       'cannot fail. The only polite answer is yes. A '
       'question that always gets a yes tells you nothing. '
       'It has never once caught a mistake.',
       'The fix is one new question: how will you take it? '
       'Now the person cannot just nod. They have to say the '
       'plan. Either the plan comes back right, and you both '
       'know it arrived. Or a gap shows: twice instead of '
       'once, or both at once. A gap is good news. You catch '
       'it while the person is here, and the fix is free.',
       'So the teachback is a check on you, not a test of '
       'them. A wrong plan is usually not a slow patient. It '
       'is an unclear hand-over. You said twice a day. They '
       'heard two at once. Twice a day really can be heard '
       'both ways. So the repair is yours. Say it again, '
       'better, and never with a heavy breath.',
       'So end every hand-over with the question that can '
       'fail. Say the plan. Add the how. Ask how will you '
       'take it. Listen to the whole answer. Fix any gap '
       'warmly. Show it on the label, and check once more. '
       'Ten seconds a bag — and the quietest mistakes die at '
       'the counter, not at home.'],
      source=('Teach-back — asking patients to restate '
              'instructions in their own words — improves '
              'understanding and catches errors at the point '
              'of supply.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the most skipped moment?  (the '
                       'handing over)',
               pairs=[('What is the most skipped moment?',
                       'the handing over, at the end'),
                      ('Why does a nod prove nothing?',
                       'it is the cheapest thing a person can '
                       'give'),
                      ('Why is “do you understand?” worse?',
                       'it looks like a question but cannot '
                       'fail'),
                      ('What does “how will you take it?” '
                       'produce?',
                       'the plan — or a gap'),
                      ('Why is the teachback a check on you?',
                       'a wrong read-back usually means an '
                       'unclear hand-over'),
                      ('What teaches the next person to just '
                       'nod?',
                       'a heavy breath when the read-back is '
                       'wrong')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why ask a question that can fail?  (only '
                       'a question that can fail can catch '
                       'anything)',
               pairs=[('Why ask a question that can fail?',
                       'only a question that can fail can '
                       'catch a mistake'),
                      ('Why is the gap good news?',
                       'it is caught while the fix still '
                       'costs nothing'),
                      ('Why is the repair the counter’s, not '
                       'the patient’s?',
                       'the unclear hand-over was the '
                       'counter’s'),
                      ('Why never heavy breath?',
                       'the heavy breath teaches people to hide the '
                       'gap')])),
 dict(title='Two hand-overs, one bag', genre='annotated scene',
      fig=F.contrast('THE SAME BAG, TWO COUNTERS',
            'COUNTER ONE', ['“Here you are — it is on the '
                            'label.”',
                            'A nod, and the bag is gone.',
                            'The plan stays on the paper, '
                            'unread tonight.',
                            'The gap, if there is one, '
                            'leaves too.'],
            'COUNTER TWO', ['“Take one twice a day — how '
                            'will you take it?”',
                            'The plan comes back; a gap '
                            'shows.',
                            'Ten seconds, and the gap is '
                            'fixed.',
                            'The plan goes home inside the '
                            'person.'],
            'the plan on paper', 'the plan in the person'),
      fig_cap='The same medicine, handed over two ways. One '
              'sends the plan home on paper; the other puts '
              'it in the person.',
      pre=dict(rubric='Look at the two counters. Find three '
                      'things.',
               how='Twenty seconds. You will read about each '
                   'one next.',
               items=['what each counter does after saying the '
                      'plan',
                      'where the plan ends up in each',
                      'what happens to a gap in each']),
      text=[
       'Here is one bag, handed over at two counters. The '
       'medicine is the same. The label is the same. Both '
       'assistants are kind. The only difference is the last '
       'ten seconds. And those ten seconds decide one thing. '
       'Does the plan go home in the person, or only on the '
       'paper?',
       'Counter one hands over well by the old way. The name is checked. The plan is said clearly. The bag is passed across with a smile. The person nods and leaves. It looks like good service. But the plan is now on a label in a pocket. Whether it is in the person’s head, nobody knows.',
       'Counter two does all of that. Then it adds one question: how will you take it? Now one of two good things happens. Usually the plan comes back right, and both people relax. Sometimes it comes back wrong — the better ending, because the mistake is caught while it is free to fix.',
       'See what counter two has done. It moved the finding of the mistake — not the kitchen days later, but the counter now. The mistake is the same size. Only its timing changed. And timing is everything. A dose mistake found at the counter is a ten-second fix. Found at home, it is a week of wrong doses.',
       'Counter two costs ten seconds, and you must be a '
       'little brave. It is not easy to ask a question that '
       'might show you were not clear. That is the quiet '
       'reason '
       'the question gets dropped. Not time — the small risk '
       'of learning you made a mistake. Counter two takes that risk every bag. That is why it catches what counter one never knows it missed.',
       'So when the queue is long and the bag is ready, do '
       'not stop at here you are. Add the question that can fail. Listen to the answer. Let the plan prove it arrived. The best safety check is the last one, and it costs about as long as a smile.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the only difference between the '
                       'counters?  (the last ten seconds)',
               pairs=[('What is the only difference between '
                       'the counters?',
                       'the last ten seconds'),
                      ('Where is the plan after counter one?',
                       'on a label in a coat pocket — maybe '
                       'not in the person'),
                      ('What does counter two add?',
                       'one question: how will you take it?'),
                      ('Why is a wrong read-back the better '
                       'outcome?',
                       'the mistake is caught while it is '
                       'free to fix'),
                      ('What has counter two really changed?',
                       'the timing of the discovery, not the '
                       'mistake'),
                      ('What is the real cost of counter '
                       'two?',
                       'ten seconds, and you must be a little '
                       'brave')])},
      post=dict(kind='short', rubric='What is missing? Write '
                                     'what counter two does '
                                     'instead.',
               example='“Here you are — it is on the label.”  '
                       '(take one twice a day — how will you '
                       'take it?)',
               pairs=[('“Here you are — it is on the label.”',
                       'take one twice a day — how will you '
                       'take it?'),
                      ('“A nod, and the bag is gone.”',
                       'the plan comes back in the person’s '
                       'words'),
                      ('“The plan stays on the paper.”',
                       'the plan goes home inside the '
                       'person'),
                      ('“The gap leaves too.”',
                       'the gap is caught and fixed at the '
                       'counter')])),
 dict(title='Catching it without frightening the person',
      genre='explainer',
      fig=F.step_sequence('HOW TO CATCH A GAP KINDLY',
            ['Say “nearly”, never “no”: it keeps them '
             'trying.',
             'Make it your fault: “let me say that more '
             'clearly.”',
             'Show it on the label, so the words have a '
             'home.',
             'Check again — gently, once.',
             'Thank them for saying it back: they helped '
             'you.'],
            note='Five habits that catch a gap and keep the '
                 'person willing. None of them is a '
                 'telling-off.'),
      fig_cap='A caught gap can scare a person off or thank '
              'them in. The words decide which.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with how corrections are given in '
                   'shops and clinics in your own country.',
               items=['When has a fix to your words made you feel stupid, even a kind one?',
                      'What would have made the same fix feel safe?']),
      text=[
       'The teachback has a risk in it, and a good counter '
       'respects it. You ask how will you take it. The answer is wrong. Now a person has been wrong out loud, in a queue. Handle that badly and you teach them — and everyone watching — never to risk an answer again. The teachback lives or dies in the next ten words.',
       'The first rule is the word nearly. Not no. Not that '
       'is wrong. Nearly says you were almost right. We are '
       'close. Let us change one thing. It keeps the person on your side. A person who hears nearly will try again. One who hears no often stops talking — and a silent person cannot be checked.',
       'The second rule is to take the fault. I was not clear enough — let me say that again. This is almost always true, and it saves the person their pride. Twice a day really can be heard two ways. The mix-up was in the hand-over, not the patient.',
       'The third rule gives the words a home: show it on '
       'the label. Point to one morning, one evening while '
       'you say it. Now the plan is not just sound. It is something the person can see and take with them. It also shows the plan is real and written down.',
       'Then check once more, softly: when will you take the second one? When the right answer comes, thank them. Thank you for saying that back is not empty politeness. The person did you a service by showing the gap. The thanks tells the whole queue that saying the plan back is welcome.',
       'None of this is soft. It is how a hard safety check keeps working, day after day. A teachback given with heavy breaths dies fast, because people learn to nod past it. A teachback given with nearly, the fault taken and the thanks offered, keeps catching mistakes for a whole career.'],
      source=('The effectiveness of teach-back depends on a '
              'non-judgemental manner; blame reduces future '
              'disclosure.',
              'Common health-communication practice, '
              '2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What moment does a wrong read-back '
                       'create?  (a delicate one — wrong out '
                       'loud, in a queue)',
               pairs=[('What moment does a wrong read-back '
                       'create?',
                       'a delicate one: a person wrong out '
                       'loud, in a queue'),
                      ('What does the word “nearly” do?',
                       'keeps the person trying, on your '
                       'side'),
                      ('Why take the fault?',
                       'it is usually true and saves the '
                       'person their dignity'),
                      ('Why show it on the label?',
                       'it moves the plan from fading sound '
                       'to something they can see'),
                      ('What does thanking them name '
                       'correctly?',
                       'they did you a service by revealing '
                       'the gap'),
                      ('Why is none of this soft?',
                       'it is how a hard safety check keeps '
                       'working for a career')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the catch-it-kindly idea in your own '
              'words.',
          example='A heavy breath makes the teachback work better.  —  '
                  'false: a heavy breath teaches people to nod past '
                  'it',
          bank=['nearly', 'take the fault', 'show the label',
                'thank them'],
          bank_head='The four habits of the reading',
          pics=['tick', 'person', 'form', 'speech'],
          pairs=[('“Nearly” keeps a person willing to try '
                  'again.', 'true'),
                 ('Taking the fault is false modesty.',
                  'false — it is usually accurate, and it '
                  'saves dignity'),
                 ('Showing it on the label steadies the '
                  'person.', 'true'),
                 ('Thanking them is just politeness.',
                  'false — it names that revealing the gap '
                  'helped'),
                 ('A teachback with heavy breaths keeps working for '
                  'years.',
                  'false — it dies as people learn to nod '
                  'past it')])),
],

writing=[
 dict(title='The hand-over card', genre='script card',
      rubric='Write the five lines of the hand-over on a card '
             'for a new starter.',
      how='One line per move: plan, when, teachback, catch, '
          'close.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE '
            'LINES',
            [('Plan', 'take one tablet twice a day, with '
              'food'),
             ('When', 'that is morning and evening'),
             ('Teachback', 'how will you take it — just so I '
              'have been clear?'),
             ('Catch', 'nearly — one morning, one evening'),
             ('Close', 'perfect; thank you for saying it '
              'back')],
            callouts=[(2, 'how, not “do you understand?”'),
                      (3, 'nearly, never no')]),
      fig_cap='Five lines on one card. The teachback line is the '
              'one new starters leave off first.',
      model=['Take one tablet twice a day, with food.',
             'That is morning and evening.',
             'How will you take it — just so I have been '
             'clear?',
             'Nearly — one morning, one evening.',
             'Perfect; thank you for saying it back.'],
      scaffold=['The plan', 'The when', 'The teachback '
                'question', 'The catch, with “nearly”', 'The '
                'close, with thanks'],
      checklist=['the teachback asked “how”, not “do you '
                 'understand?”',
                 'the catch used “nearly”, not “no”',
                 'the close thanked them for saying it back',
                 'the whole card fits on one small page']),
 dict(title='The gap note', genre='note',
      rubric='Write the three-line note for a read-back that '
             'did not come right.',
      how='What the plan was, what the person read back, and '
          'what you did — ending at the pharmacist if it is '
          'still wrong.',
      fig=F.contrast('TWO NOTES AFTER A WRONG READ-BACK',
            'THE BLAMING NOTE', ['Patient could not follow '
                                 'simple instructions.',
                                 'Said it twice; he still '
                                 'got it wrong.',
                                 'Handed over anyway.'],
            'THE WORKING NOTE', ['Plan: two spoonfuls once a '
                                 'day.',
                                 'Read back as twice a day; '
                                 'fixed and shown on the '
                                 'label.',
                                 'Re-checked: correct. '
                                 'Pharmacist told.'],
            'blames the person', 'records the catch and the '
            'fix'),
      fig_cap='The working note records a mistake caught and '
              'fixed. The blaming note records a mistake let '
              'through.',
      model=['Plan: two spoonfuls, once a day.',
             'Read back as “twice a day”; corrected and shown '
             'on the label.',
             'Re-checked: read back correctly. Pharmacist told.'],
      scaffold=['The plan, as it should be', 'The read-back '
                'and the fix', 'The re-check, or the '
                'pharmacist'],
      checklist=['the real plan was written first',
                 'the wrong read-back was written down, not left out',
                 'the fix and the re-check were noted',
                 'no line put the fault on the person']),
 dict(title='The teachback lines, in your pocket', genre='pocket '
            'lines',
      rubric='Write the teachback question three ways, plus the '
             'two lines you say when it comes back wrong.',
      how='Your own words, warm and short — three ways to ask '
          'for the plan, and “nearly” plus the label line.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['ask for the plan', 'how will you take it — just '
              'so I have been clear?'],
             ['ask another way', 'tell me the plan back, in '
              'your own words'],
             ['ask the when', 'and when will you take the '
              'second one?'],
             ['when it is wrong', 'nearly — let me show you on '
              'the label']],
            highlight=[3]),
      fig_cap='Three ways to ask, and one line for the catch. '
              'None of them is “do you understand?”',
      model=['How will you take it — just so I have been '
             'clear?',
             'Tell me the plan back, in your own words.',
             'And when will you take the second one?',
             'Nearly — let me show you on the label.'],
      scaffold=['The plan question', 'The other-words '
                'question', 'The when question', 'The '
                '“nearly” line'],
      checklist=['no line was “do you understand?”',
                 'each question asked for the plan, not a yes',
                 'the catch line used “nearly”',
                 'every line sounded like you']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The hand-over, rebuilt',
   kind='order', rubric='Put the five moves of the hand-over in '
                        'order.',
   how='Then say why the teachback comes after the plan, not '
       'before it.',
   example='Take one twice a day, with food.  —  1',
   bank=['the plan', 'the when', 'the teachback', 'the catch',
         'the close'],
   bank_head='The five moves these lines belong to',
   pics=['form', 'clock', 'speech', 'tick'],
   pairs=[('Take one twice a day, with food.', '1'),
          ('That is morning and evening.', '2'),
          ('How will you take it?', '3'),
          ('Nearly — one morning, one evening.', '4'),
          ('Perfect; thank you for saying it back.', '5')],
   fig=F.step_sequence('THE HAND-OVER, IN ORDER',
     ['Plan.', 'When.', 'Teachback.', 'Catch.', 'Close.'],
     stop_points=[2],
     note='The marked move is the teachback — the one most '
          'often left off, and the only one that proves the '
          'plan arrived.'),
   fig_cap='Five moves, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The medicine was   a) tablets   b) a liquid   c) '
           'a cream.   Answer: b',
   bank=['the form', 'the plan', 'the double', 'the time'],
   bank_head='The four small things to listen for this time',
   pics=['liquidbottle', 'form', 'counttriangle', 'clock'],
   pairs=[('The dose was measured in   a) tablets   b) '
           'spoonfuls   c) drops', 'b'),
          ('The real plan was   a) once a day   b) twice a day   '
           'c) three times', 'a'),
          ('Samir guessed the “twice” came from   a) the label '
           '  b) an old medicine   c) the doctor', 'b'),
          ('He calls the ten seconds the   a) longest   b) '
           'cheapest   c) hardest', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'what the dose was measured in'],
      ['the rule', 'where the “twice” came from'],
      ['the moral', 'what Samir called the ten seconds']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The person who will not say it '
                              'back',
   rubric='A person answers the teachback with “yes, yes, I '
          'know”. Get the plan back without pushing — and warmly.',
   how='Student B plays the person, friendly but slow to repeat. Three minutes, then swap.',
   model=[('You', 'How will you take it — just so I have been '
           'clear?'),
          ('Person', 'Yes, yes, I know. Twice a day.'),
          ('You', 'And the two times — when, roughly?'),
          ('Person', 'Morning and… night?'),
          ('You', 'That is it — morning and night, with '
           'food.'),
          ('Person', 'With food. All right, you got me '
           'talking.')],
   checklist=['the “yes, yes” was not accepted as the plan',
              'a narrower question drew the real answer out',
              'the person was never pushed or sighed at',
              'the full plan came back in the end'],
   fig=F.conversation('THE PERSON WHO WILL NOT REPEAT',
     dict(name='You', role='drawing the plan out gently', skin='5',
          hair='black', style='short', tunic='teal'),
     dict(name='The person', role='friendly, in a hurry', skin='2',
          hair='grey', style='short', tunic='plum'),
     [('L', 'How will you take it?'),
      ('R', 'Yes, yes — twice a day.'),
      ('L', 'And the two times, roughly?'),
      ('R', 'Morning and night, I suppose.')],
     note='A narrower question — when, roughly? — gets a plan '
          'out of a person who will not volunteer one.'),
   fig_cap='When “how will you take it?” gets a shrug, ask '
           'something smaller and more exact.'),
 dict(skill='writing', title='The clean-read-back line',
   rubric='Write the one line you say when the read-back comes '
          'back exactly right.',
   how='One warm sentence that confirms it and thanks them — '
       'without sounding like a test was passed.',
   model=['Perfect — that is exactly it. Thank you for saying '
          'it back; it tells me I was clear.'],
   scaffold=['The confirmation', 'The thanks that names why it '
             'helped'],
   checklist=['the line confirmed the plan was right',
              'it thanked them for saying it back',
              'it did not sound like marking a test',
              'it named that the read-back helped the '
              'counter'],
   fig=F.mini_table('THE CLEAN READ-BACK',
     ['Part', 'Its words'],
     [['confirm', 'that is exactly it'],
      ['thank', 'thank you for saying it back'],
      ['why', 'it tells me I was clear']],
     highlight=[1]),
   fig_cap='Even a perfect read-back gets a thank-you — '
           'because the next person is listening.'),
 dict(skill='reading', title='Proof or nod?',
   kind='sort', rubric='Sort the answers: write P for one that '
                       'proves the plan arrived and N for one '
                       'that is only a nod.',
   columns=('P', 'N'),
   how='The test: does it contain the plan, or just agreement? '
       'Then turn two N answers into questions that would get '
       'a P.',
   example='“One in the morning, one at night.”  —  P',
   bank=['contains the plan', 'just agrees', 'catches a gap',
         'proves nothing'],
   bank_head='What each answer really does',
   pics=['form', 'person', 'tick', 'cross'],
   pairs=[('“One in the morning, one at night.”', 'P'),
          ('“Yes, I understand.”', 'N'),
          ('“Two spoonfuls, once a day, with food.”', 'P'),
          ('“Of course, no problem.”', 'N'),
          ('“I take it twice — morning and evening.”', 'P'),
          ('“Yes, yes, I know how it works.”', 'N')],
   fig=F.contrast('PROOF AND NOD',
     'PROOF (THE PLAN)', ['one morning, one night',
                          'two spoonfuls, once a day',
                          'twice — morning and evening'],
     'NOD (JUST YES)', ['yes, I understand',
                        'of course',
                        'yes, yes, I know'],
     'the plan arrived', 'nothing arrived'),
   fig_cap='A proof contains the plan; a nod contains only '
           'agreement. Ask again until you get a proof.'),
],

fluency=dict(
  title='The hand-over, three times',
  rubric='Hand a medicine over out loud, with three different '
         'partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same hand-over every '
      'time. Nothing new goes in.',
  content=['Here is yours. Take one tablet twice a day, with '
           'food.',
           'That is morning and evening.',
           'How will you take it — just so I have been clear?',
           'Nearly — one morning, one evening, with food.',
           'Perfect; thank you for saying it back.',
           'See you next time.'],
  words=['the bag', 'the plan', 'the teachback', 'the gap', 'to '
         'hand over', 'to repeat', 'to check', 'to fix'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can hand a medicine over whole: say the plan '
        'plainly, ask how they will take it, catch any gap with '
        '“nearly”, and close with thanks.',
  ask='Which part of the plan dropped out first when you spoke '
      'faster — and what would a worried person do without '
      'it?',
  icons=['send', 'clock', 'speech', 'tick']),

cases_intro='Three short cases from real counters. Each one can be '
            'answered in more than one way. Work in threes. Say '
            'what you would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The queue and the teachback',
  situation=['Saturday, eight people waiting, and every '
             'hand-over costs ten seconds of teachback. A new assistant quietly wants to drop the teachback for the simple ones, just while it is very busy.',
             'Grace remembers that the doubled-dose man, from Samir’s story, looked like a simple one too.'],
  who=['Grace Mensah'],
  facts=['The teachback costs about ten seconds per '
         'hand-over.',
         'The idea: drop it for simple medicines when busy.',
         'Samir’s doubled-dose catch was a “simple” liquid, '
         'once a day.',
         'A dosing gap found at home costs far more than ten '
         'seconds.'],
  question='What does Grace say to the new assistant, there and '
           'then?',
  questions=['Why is “simple” exactly the wrong way to choose?',
             'What do the ten seconds actually buy the queue?',
             'How is this said kindly, mid-rush, in two '
             'sentences?'],
  words=['the teachback', 'the gap', 'to check', 'before they '
         'leave', 'warmly'],
  language=[('Holding the habit', ['Simple ones double in the '
                                   'head too — ask Samir.',
                                   'Ten seconds now saves a '
                                   'week of wrong doses.']),
            ('Saying it kindly', ['Good thought — and the '
                                  'answer is no, and here is '
                                  'why.',
                                  'The busy days are exactly '
                                  'when heads are full.'])],
  how='In threes. Five minutes. One person is the queue’s '
      'pressure; the two sentences must survive it.',
  point='You can keep the teachback under pressure by knowing '
        'what it is for: simple medicines go wrong in tired '
        'heads too, and busy is when heads are fullest.',
  ask='Say the two kind sentences that keep the teachback going on a busy Saturday.',
  note='The new assistant wants to help the queue. The case respects that and still holds the line.',
  icons=['person', 'speech', 'clock', 'tick'],
  guidance=('Common practice', 'Teach-back is applied '
            'consistently, including during busy periods and '
            'for routine supplies',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The read-back that will not come right',
  situation=['A kind older man tries three times to say the '
             'plan back, and each time it comes out differently '
             '— once a day, then twice, then “when I '
             'remember”. He is not being difficult; the plan just will not stick.',
             'Rosa must decide what to do when the teachback keeps failing, kindly.'],
  who=['Rosa Almeida', 'Petra Horakova'],
  facts=['The man is trying hard and getting it wrong each '
         'time.',
         'Saying it again is clearly not working.',
         'A written plan, a habit tied to meals, or a family member may help.',
         'The pharmacist — not the counter — decides what '
         'support is right.'],
  question='What does Rosa do when three teachbacks all fail?',
  questions=['Why is saying it a fourth time not the answer?',
             'What else, besides saying it again, might make the plan stick?',
             'When does this stop being the counter’s to solve '
             'alone?'],
  words=['the teachback', 'the plan', 'to fix', 'the '
         'pharmacist', 'plain words'],
  language=[('Changing the tool', ['Let me write the two '
                                   'times down for you.',
                                   'Morning with breakfast, '
                                   'evening with dinner — '
                                   'tie it to meals.']),
            ('Bringing help in', ['Our pharmacist has some '
                                  'good ways to make this '
                                  'easier.',
                                  'Is someone at home who '
                                  'helps with your '
                                  'medicines?'])],
  how='In threes. Five minutes. One person is the man, warm '
      'and trying; the counter must change its tool, not raise '
      'its voice.',
  point='You can tell when saying it again has failed and switch tools — a written plan, a habit, a family helper — '
        'and bring the pharmacist in, because making a plan '
        'stick is sometimes more than a teachback.',
  ask='Say the sentence that stops repeating and offers a '
      'different kind of help.',
  note='Nothing here is the man’s fault. The case teaches that '
       'a failing teachback is a signal to change tools, not '
       'to try harder at the same one.',
  icons=['person', 'pen', 'door', 'tick'],
  ),
 dict(tier='C', title='The person collecting for somebody else',
  situation=['A young woman collects a medicine for her '
             'father, who is at home. The teachback is for the '
             'person who will take it — and that person is not '
             'here.',
             'Grace must run the hand-over through the daughter: the plan said clearly, the teachback done with her, and the plan sent home in a form that lasts the journey.'],
  who=['Grace Mensah'],
  facts=['The daughter will carry the plan, not follow it.',
         'A plan passed from person to person loses detail at each step.',
         'A written plan travels better than a remembered '
         'one.',
         'A child’s or a parent’s medicine may need the '
         'pharmacist regardless.'],
  question='How does the teachback change when the taker is at '
           'home?',
  questions=['Why is a spoken plan less safe when it must be passed on?',
             'What does the daughter teach back — and what does '
             'she carry?',
             'What goes home in writing, and why?'],
  words=['the teachback', 'the plan', 'to hand over', 'plain '
         'words', 'to check'],
  language=[('Teaching back the daughter', ['How will your '
                                             'father take it '
                                             '— in your own '
                                             'words?',
                                             'Let me write '
                                             'the plan so it '
                                             'travels with '
                                             'you.']),
            ('Protecting the relay', ['The label says it too '
                                      '— show him this '
                                      'line.',
                                      'If he is unsure, the '
                                      'pharmacist is one '
                                      'phone call away.'])],
  how='In threes. Five minutes. One person is the daughter; '
      'the plan must survive being carried to a man who is not '
      'in the room.',
  point='You can run the teachback through the person collecting: have them say the plan back, send it home in '
        'writing as well as in memory, and keep the '
        'pharmacist reachable for the person who will actually '
        'take it.',
  ask='Say the teachback question for the person collecting, and the line that sends the plan home in writing.',
  note='Collecting for family is normal and kind. The case '
       'adds one rule: a passed-on plan needs writing, because memory loses a little at every step.',
  icons=['person', 'send', 'pen', 'door'],
  ),
],

end_fig_title='THE HAND-OVER, IN ONE PICTURE',
end_fig_steps=['The bag: the name checked, theirs.',
               'The plan: take one twice a day — plainly, with '
               'the how.',
               'The teachback: how will you take it, never “do '
               'you understand?”',
               'The catch: “nearly”, never “no”, never a '
               'heavy breath.',
               'The fix: shown on the label, and checked again.',
               'The rule under it all: a nod is not a plan; the '
               'read-back is.'],
end_fig_note='Six lines. If you only remember one, remember: end '
             'with the question that can fail — how will you take '
             'it?',
end_fig_cap='The whole of Unit 5 on one page.',

p1_recap=['You have met the five steps of the hand-over, and the '
          'teachback that turns a nod into proof.',
          'You have met the idea under it all: the plan must go '
          'into the person, not just onto the paper.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['send', 'form', 'speech', 'tick'],
p2_recap=['Eight terms you can now use: the bag, the plan, the '
          'teachback, the gap, to hand over, to repeat, to '
          'check, to fix.',
          'Ten sentences that hand a medicine over and catch a '
          'gap before the person leaves.'],
p2_ask='Which three of the eight terms would you need for one '
       'caught gap?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['The plain order carries the plan: take one, use it, finish them.',
          'Once, twice and three times a day carry the '
          'frequency — and twice means two in the day, not two '
          'at once.'],
p4_ask='Give the person next to you a plan with an order and a frequency, then ask how they will take it.',
p10_recap=['You can hand a medicine over whole, ask for the '
           'plan back, and catch a gap warmly.',
           'You can write the card, the gap note, and the '
           'teachback pocket lines.',
           'Unit 6 is the hard day: there is no medicine to '
           'hand over, and the kind no must still be clear.'],
p10_ask='Hand a pretend bag to the person next to you, '
        'ending with a teachback and a clean read-back.',
)

for _i, _pt in enumerate([
    'You now know the whole hand-over — and the teachback that '
    'catches a gap before the bag leaves.',
    'You now know why the teachback is a check on you, not a '
    'test of them.',
    'You now know what one read-back can catch: a doubled dose, '
    'stopped at the counter.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What gap did Mr Price nearly take '\
                           'home, and what caught it?'
U['listening'][1]['ask'] = 'Why does “how will you take it?” '\
                           'beat “do you understand?”'
U['listening'][2]['ask'] = 'What did the read-back catch, and '\
                           'how long did fixing it take?'

for _i, _pt in enumerate([
    'You can hand a medicine over in five lines, ending with '
    'the question that can fail.',
    'You can replace every cannot-fail question with one that '
    'asks for the plan.',
    'You can catch a wrong read-back with “nearly”, fix it, '
    'and check again.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A nod is not a plan: only the read-back proves the plan '
    'arrived.',
    'The same bag at two counters — one sends the plan home on '
    'paper, the other puts it in the person.',
    'A caught gap can frighten a person off or thank them in; the words decide which.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The hand-over card holds five lines, and the teachback is '
    'the one most often dropped.',
    'The gap note writes down a mistake caught and fixed, and puts the fault on nobody.',
    'The pocket lines ask for the plan three ways, and none of '
    'them is “do you understand?”']):
    U['writing'][_i]['point'] = _pt
