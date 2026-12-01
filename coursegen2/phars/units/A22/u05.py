# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=5,
level='A2.2',
allow=['counting', 'measuring', 'crushing', 'wipe', 'wiped', 'shell', 'shells', 'warmth'],
title='The Equipment on the Bench',
strap='CEFR A2.2  ·  Grammar: is for + -ing, is used to + verb — the '
      'spatula is for lifting  ·  Each tool on the bench has one job, '
      'and a name for it',
threads={'domain': ['the spatula', 'the balance', 'the counting '
                    'triangle'],
         'function': ['naming a tool by its job', 'saying what a '
                      'tool is for', 'choosing the right tool']},
can_do=['name the common tools on a dispensing bench',
        'say what each tool is for, using is for + -ing',
        'use is used to to say what a tool does',
        'match a tool to its job, and a job to its tool',
        'explain why the right tool is a safety choice, not a '
        'habit'],
recycles='Unit 4’s label and its direction. The label said how much; '
         'the tools on this bench are how the how-much is measured '
         'out.',
prepares='Unit 8, where the counting and measuring these tools do is '
         'checked — the number behind a quantity made safe.',

warm=['Think of a kitchen you know. Which tool is for one job only, '
      'and what goes wrong if you use the wrong one?',
      'A dispensing bench has special tools instead of ordinary '
      'ones. What might a special tool do that a hand cannot?',
      'In your language, do everyday tools and professional tools '
      'share names, or have different ones? What does that tell '
      'you?'],
warm_fig=F.mini_table('FIVE TOOLS, FIVE JOBS',
    ['The tool', 'What it is for'],
    [['the counting triangle', 'counting tablets quickly and '
      'cleanly'],
     ['the spatula', 'lifting and moving solids without hands'],
     ['the balance', 'weighing a powder to an exact amount'],
     ['the measuring cylinder', 'measuring a liquid to the '
      'line'],
     ['the mortar and pestle', 'crushing and mixing by hand']],
    highlight=[0]),
warm_fig_cap='Five tools, five jobs. Each one does a thing a bare '
             'hand does worse — or not at all.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE BENCH',
    [('the spatula','spoon5'),('the balance','balance'),
     ('the cylinder','counttriangle'),('is for','tick'),
     ('is used to','person')], cols=5,
    note='Five words. You will say what every tool on the bench is '
         'for by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of five dispensing tools and the one job each '
             'one is for, with the counting triangle highlighted.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 5',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the spatula', pos='noun', thread='domain',
      definition='a flat tool for lifting and moving solids without '
                 'touching them',
      example='The spatula is for lifting tablets off the triangle.',
      collocation='a steel spatula  ·  lift it with the spatula', recycle=[6, 8]),
 dict(term='the balance', pos='noun', thread='domain',
      definition='an instrument that weighs a powder to an exact '
                 'amount',
      example='The balance is used to weigh a dose to the '
              'milligram.',
      collocation='on the balance  ·  a clean balance', recycle=[7, 8]),
 dict(term='the measuring cylinder', pos='noun', thread='domain',
      definition='a tall marked vessel for measuring a liquid to a '
                 'line',
      example='The cylinder is for measuring a liquid exactly.',
      collocation='read the cylinder at eye level  ·  the ten '
                  'millilitre line', recycle=[6, 8]),
 dict(term='the counting triangle', pos='noun', thread='domain',
      definition='a flat tray with a corner, for counting tablets '
                 'fast and clean',
      example='The triangle is used to count tablets without '
              'touching them.',
      collocation='count on the triangle  ·  wipe the triangle '
                  'between medicines', recycle=[6, 7]),
 dict(term='to be for', pos='verb', thread='function',
      definition='to have as its one job (with a verb in -ing)',
      example='A spatula is for lifting, not for mixing.',
      collocation='is for counting  ·  is for measuring', recycle=[6, 9]),
 dict(term='to be used to', pos='verb', thread='function',
      definition='to be the tool a job is done with (with a plain '
                 'verb)',
      example='The balance is used to weigh; the cylinder is used '
              'to measure.',
      collocation='is used to weigh  ·  is used to crush', recycle=[6, 10]),
 dict(term='to choose', pos='verb', thread='function',
      definition='to pick the one right tool for the job',
      example='Choose the tool by the job, not by what is '
              'nearest.',
      collocation='choose the right tool  ·  choose by the job', recycle=[7, 10]),
 dict(term='to clean', pos='verb', thread='function',
      definition='to wipe a tool so nothing passes from one medicine '
                 'to the next',
      example='Clean the triangle between medicines, every time.',
      collocation='clean between uses  ·  a cleaned spatula', recycle=[8, 9]),
],
set_note='Eight terms. Say each one out loud twice before you go '
         'on.',
receptive=[
 dict(term='the mortar and pestle', definition='a bowl and a club '
      'for crushing and mixing',
      example='The mortar and pestle is used to crush a tablet to a '
              'powder.'),
 dict(term='the weighing boat', definition='a small dish that holds '
      'a powder on the balance',
      example='A powder is weighed in a weighing boat, never '
              'loose.'),
 dict(term='the meniscus', definition='the curved top of a liquid '
      'in a cylinder',
      example='Read the cylinder at the bottom of the meniscus.'),
 dict(term='the solid', definition='a tablet, a capsule or a powder',
      example='A spatula moves a solid; a cylinder measures a '
              'liquid.'),
 dict(term='the liquid', definition='a mixture, a solution or '
      'drops',
      example='A liquid is measured, not counted.'),
 dict(term='stainless steel', definition='a metal that does not '
      'rust and is easy to clean',
      example='Bench tools are stainless steel for a reason: they '
              'clean well.'),
 dict(term='to calibrate', definition='to set an instrument so its '
      'readings are true',
      example='A balance is calibrated before it is trusted.'),
 dict(term='contamination', definition='something from one medicine '
      'left on a tool and passed to the next',
      example='Cleaning between medicines stops contamination.'),
 dict(term='the right tool', definition='the one made for exactly '
      'this job',
      example='The right tool is a safety choice, not a habit.'),
 dict(term='by hand', definition='with fingers, which a bench tries '
      'to avoid for medicines',
      example='Counting by hand is slower and less clean than the '
              'triangle.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They name any tool on the bench and '
               'say what it is for.',
phrases=[
 ('Saying what a tool is for',
  ['The spatula is for lifting solids.',
   'The cylinder is for measuring liquids to a line.']),
 ('Saying what a tool is used to do',
  ['The balance is used to weigh a powder exactly.',
   'The triangle is used to count tablets without touching '
   'them.']),
 ('Choosing the right tool',
  ['For a liquid, use the cylinder, not the balance.',
   'For a powder, use the balance, not the cylinder.']),
 ('Keeping tools safe',
  ['Clean the triangle between medicines, every time.',
   'A tool used wrongly is not quicker — it is unsafe.']),
],
phrase_note='Is for takes a verb in -ing: is for lifting, is for '
            'counting. Is used to takes a plain verb: is used to '
            'lift, is used to count. Both say the one job a tool '
            'has.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the five-tools table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the spatula', 'a flat tool for lifting solids'),
         ('the balance', 'an instrument that weighs a powder '
          'exactly'),
         ('the measuring cylinder', 'a marked vessel for '
          'measuring a liquid'),
         ('the counting triangle', 'a tray for counting tablets '
          'fast and clean'),
         ('to be for', 'to have as its one job, with a verb in '
          '-ing'),
         ('to be used to', 'to be the tool a job is done with')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The spatula is for lifting tablets off the triangle.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ is for lifting solids without '
              'hands.', 'spoon5'),
             ('The ____________ is used to weigh a dose to the '
              'milligram.', 'balance'),
             ('The ____________ ____________ is for measuring a '
              'liquid to a line.', 'measuring cylinder'),
             ('The ____________ ____________ is used to count '
              'tablets.', 'counting triangle'),
             ('A spatula is ____________ lifting, not for mixing.', 'for'),
             ('The balance is ____________ ____________ weigh a '
              'powder.', 'used to'),
             ('____________ the tool by the job, not by what is '
              'nearest.', 'Choose'),
             ('____________ the triangle between medicines, every '
              'time.', 'Clean')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one '
             'that does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the spatula / the balance / the cylinder / to '
              'choose  —  to choose is a verb, the others are '
              'tools',
      bank=['a tool on the bench', 'a verb', 'for a solid', 'for '
            'a liquid'],
      bank_head='The four groups these words fall into',
      pics=['spoon5', 'tick', 'tabletpill', 'liquidbottle'],
      pairs=[('the spatula / the balance / the cylinder / to '
              'choose', 'to choose'),
             ('to be for / to be used to / to choose / the '
              'triangle', 'the triangle'),
             ('the spatula / the balance / the triangle / the '
              'cylinder', 'the cylinder'),
             ('weighing / counting / lifting / stainless', 'stainless'),
             ('the solid / the powder / the tablet / the '
              'liquid', 'the liquid')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='weigh on the balance',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('weigh on the ____________', 'balance'),
             ('count on the counting ____________', 'triangle'),
             ('lift with the ____________', 'spoon5'),
             ('read the cylinder at ____________ level', 'eye'),
             ('clean between ____________', 'medicines'),
             ('choose by the ____________', 'job')]),
 dict(kind='short', rubric='Say these out loud to your partner. '
                           'Then write them.',
      example='Say what a spatula is for.  (It is for lifting '
              'solids.)',
      how='Use the sentences from the preview page. Then, in your '
          'own words, say what two more tools on the bench are '
          'for.',
      pairs=[('Say what a spatula is for.',
              'It is for lifting solids without hands.'),
             ('Say what a cylinder is for.',
              'It is for measuring liquids to a line.'),
             ('Say what a balance is used to do.',
              'It is used to weigh a powder exactly.'),
             ('Say what a triangle is used to do.',
              'It is used to count tablets without touching '
              'them.'),
             ('Choose for a liquid.',
              'For a liquid, use the cylinder, not the '
              'balance.'),
             ('Say the cleaning rule.',
              'Clean the triangle between medicines, every '
              'time.')]),
],

g_point='is for + -ing, and is used to + verb',
g_source='the saying-what-a-tool-is-for sentences on the preview '
         'page',
g_rule=['Is for takes the -ing form: the spatula is for lifting.',
        'Is used to takes the plain verb: the spatula is used to '
        'lift.',
        'Both name the one job a tool has — they are two ways to '
        'say it.',
        'The question is what is it for? or what is it used to '
        'do?',
        'Do not confuse is used to (a job) with used to (a past '
        'habit).'],
g_mnemonic_title='FOUR SHAPES OF NAMING A JOB',
g_mnemonic=[('is for + -ing', 'the job, as a thing',
             'The balance is for weighing.', 'balance'),
            ('is used to + verb', 'the job, as an action',
             'The balance is used to weigh.', 'person'),
            ('what is it for?', 'asking the job',
             'What is the triangle for?', 'book'),
            ('the right tool', 'choosing by the job',
             'For a liquid, the cylinder.', 'tick')],
g_mnemonic_cap='The job as a thing, the job as an action, the '
               'question, and the choice: four shapes talk about '
               'every tool.',
g_mnemonic_note='If you only learn one thing, learn the pair: is '
                'for lifting, is used to lift — same job, two '
                'grammars.',
g_fig=('TWO WAYS TO TALK ABOUT A TOOL', 'POINTING AT IT',
       ['That flat thing.',
        'The weighing one.',
        'The tall glass thing.',
        'You know — for the pills.'],
       'NAMING ITS JOB',
       ['The spatula is for lifting solids.',
        'The balance is used to weigh a powder.',
        'The cylinder is for measuring a liquid.',
        'The triangle is used to count tablets.'],
       'needs a finger and the room', 'works on a label, over the '
       'phone, in a list'),
g_fig_cap='The same tools, described two ways. Only one way names '
          'the job — and the job is what makes it the right '
          'tool.',
g_tasks=[
 dict(kind='gap', rubric='Write is for or is used to.',
      example='The spatula ____________ lifting solids.  →  is '
              'for',
      pairs=[('The spatula ____________ lifting solids.', 'is for'),
             ('The balance ____________ weigh a powder.', 'is used to'),
             ('The cylinder ____________ measuring a liquid.', 'is for'),
             ('The triangle ____________ count tablets.', 'is used to'),
             ('The mortar ____________ crushing a tablet.', 'is for'),
             ('The spatula ____________ lift, not to mix.', 'is used to')]),
 dict(kind='short', rubric='Turn the pointing phrase into a '
                           'naming-the-job sentence.',
      example='That flat thing.  →  The spatula is for lifting '
              'solids.',
      pairs=[('That flat thing.',
              'The spatula is for lifting solids.'),
             ('The weighing one.',
              'The balance is used to weigh a powder.'),
             ('The tall glass thing.',
              'The cylinder is for measuring a liquid.'),
             ('The thing for the pills.',
              'The triangle is used to count tablets.'),
             ('The bowl and club.',
              'The mortar and pestle is for crushing and '
              'mixing.'),
             ('The little dish on the scale.',
              'The weighing boat is used to hold a powder on '
              'the balance.')]),
 dict(kind='short', rubric='Answer from the five-tools table at the '
                           'start of this unit.',
      example='What is the triangle for?  (counting tablets fast '
              'and clean)',
      pairs=[('What is the triangle for?', 'counting tablets fast '
              'and clean'),
             ('What is the spatula for?', 'lifting and moving '
              'solids without hands'),
             ('What is the balance used to do?', 'weigh a powder '
              'to an exact amount'),
             ('What is the cylinder used to do?', 'measure a '
              'liquid to the line'),
             ('What is the mortar and pestle for?', 'crushing '
              'and mixing by hand'),
             ('What decides which tool?', 'the job — not what is '
              'nearest')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='The spatula is for lift solids.  →  lifting',
      pairs=[('The spatula is for lift solids.', 'lifting'),
             ('The balance is used to weighing a powder.', 'weigh'),
             ('The cylinder is for measure a liquid.', 'measuring'),
             ('A liquid is counted, not measured.', 'measured'),
             ('Choose the tool by what is nearest.', 'the job'),
             ('Clean the triangle between patients.', 'medicines')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you listen, '
             'then the task after. The transcripts are at the back '
             'of this book, but do not read them first.',
listening=[
 dict(title='Every tool answers a question', genre='lecture '
            'extract',
      what='Dr Ricci’s lecture: the bench as a set of answers to '
           'things a hand cannot do well',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'A hand can do most things on a bench — '
                        'badly.'),
                  ('L', 'It can count tablets, and leave warmth '
                        'and oil on them.'),
                  ('L', 'It can measure a liquid by eye, and be '
                        'wrong.'),
                  ('L', 'Each tool exists where the hand is not '
                        'good enough.'),
                  ('L', 'A tool is a hand made exact.')],
      conv_note='A lecture, so one voice. The five lines above '
                'are its skeleton.',
      conv_cap='The bench as a set of answers — each tool where a '
               'bare hand falls short.',
      fig=F.mini_table('WHAT THE HAND DOES BADLY, AND THE '
                       'ANSWER',
            ['The hand', 'The tool that answers'],
            [['counts tablets, leaving warmth and oil', 'the '
              'counting triangle'],
             ['lifts solids, with fingers on them', 'the '
              'spoon5'],
             ['measures liquid by eye', 'the measuring '
              'cylinder'],
             ['guesses a weight', 'the balance'],
             ['crushes unevenly', 'the mortar and pestle']],
            highlight=[0]),
      fig_cap='Five things a hand does badly, and the tool for '
              'each. Listen for the one Dr Ricci calls the '
              'oldest.',
      script=[('Dr Ricci', 'Look at a dispensing bench and you might think it is untidy. A tray with a corner, a flat blade, a tall glass, a small machine, a stone bowl. Why not just use your hands? You have ten tools already.'),
              ('Dr Ricci', 'A hand is a wonderful tool for almost everything, and a poor one for what a bench needs. Your hand can count tablets — and it '
               'leaves warmth and oil on every one. For your own tablets, fine. For '
               'another person’s medicine, not fine. The '
               'counting triangle is the answer: it counts '
               'fast, and nothing from you touches the '
               'tablet.'),
              ('Dr Ricci', 'Your hand can lift a tablet, but again it touches it. The spatula lifts without touching. Your hand can pour to “about there” — and about there is not a dose. The cylinder is read to a line, at eye level. And your hand cannot weigh at all; it can only guess. The balance turns a guess into a number.'),
              ('Dr Ricci', 'The oldest answer on the bench is '
               'the stone bowl — the mortar and pestle. '
               'People have crushed medicines in one for thousands of years, because a hand crushes unevenly and a mortar crushes the same way every time. It is older than glass, older than steel.'),
              ('Dr Ricci', 'So when this unit asks you to say '
               'what each tool is for, do not learn it as a '
               'list of objects. Learn it as a list of '
               'answers. Each tool is a hand made exact — '
               'and the exactness is not decoration. It is '
               'the difference between a dose and a guess.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a tool is, in Dr '
                 'Ricci’s words.',
          how='Use the hand-and-tool table. Decide, then listen.',
          example='For Dr Ricci, a tool is   a) decoration   b) a '
                  'hand made exact   c) a rule.   Answer: b',
          bank=['the triangle', 'the spatula', 'the balance',
                'the mortar'],
          bank_head='The four answers in the lecture',
          pics=['counttriangle', 'spoon5', 'balance', 'mortar'],
          pairs=[('The hand counts tablets and leaves   a) '
                  'nothing   b) warmth and oil   c) a '
                  'number', 'b'),
                 ('The balance turns a guess into   a) a line   '
                  'b) a number   c) a powder', 'b'),
                 ('The oldest tool on the bench is   a) the '
                  'cylinder   b) the mortar and pestle   c) the '
                  'balance', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='A hand is a wonderful tool for almost '
                       'everything.',
               pairs=[('You have ten tools already, attached to '
                       'your ____________.', 'arms'),
                      ('Nothing from you touches the '
                       '____________.', 'tablet'),
                      ('About there is not a '
                       '____________.', 'dose'),
                      ('The balance turns a guess into a '
                       '____________.', 'number'),
                      ('A mortar crushes the same way every '
                       '____________.', 'time'),
                      ('Each tool is a hand made '
                       '____________.', 'exact')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why not just use your hands?  (a hand is '
                       'poor at exactly what a bench needs)',
               pairs=[('Why not just use your hands?',
                       'a hand is poor at exactly the things a '
                       'bench needs'),
                      ('What does the hand leave on counted '
                       'tablets?',
                       'warmth, oil and the odd skin cell'),
                      ('What does the balance do that a hand '
                       'cannot?',
                       'weigh — turn a guess into a number'),
                      ('Why is the mortar the oldest tool?',
                       'people have crushed medicines in one '
                       'for thousands of years'),
                      ('What is a tool, in one line?',
                       'a hand made exact')])),
 dict(title='The tray of tools, named by job', genre='bench '
            'tutorial',
      what='Petra and Lina going along the bench, saying what '
           'each tool is for and used to do',
      speakers=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'What is this flat blade for?'),
                  ('R', 'It is for lifting solids — the '
                        'spatula.'),
                  ('L', 'And used to do what, exactly?'),
                  ('R', 'Used to lift tablets without touching '
                        'them.'),
                  ('L', 'Good. The job first; the name '
                        'follows the job.')],
      conv_cap='A bench, a question, a job — repeated until the '
               'jobs come without thinking.',
      fig=F.step_sequence('HOW THE NAMING GAME RUNS',
            ['Petra points at a tool on the bench.',
             'Lina says what it is for: is for + -ing.',
             'Lina says what it is used to do: is used to + '
             'verb.',
             'Lina says when to choose it: for a liquid, for a '
             'powder.',
             'The hard ones come last: the tools that look '
             'alike.'],
            note='For, used to, choose — in that order, for '
                 'every tool on the bench.'),
      fig_cap='The naming game, before you hear it played.',
      script=[('Petra', 'Along the bench, tool by tool. I '
               'point; you name the job. Ready?'),
              ('Lina', 'Ready.'),
              ('Petra', 'This flat metal blade.'),
              ('Lina', 'The spatula. It is for lifting '
               'solids. It is used to lift tablets without '
               'touching them.'),
              ('Petra', 'This tray with a corner.'),
              ('Lina', 'The counting triangle. It is for '
               'counting tablets, fast and clean.'),
              ('Petra', 'Why clean?'),
              ('Lina', 'Because nothing from my hand touches '
               'the tablets. And we wipe it between '
               'medicines.'),
              ('Petra', 'Good. This tall marked glass.'),
              ('Lina', 'The measuring cylinder. It is for '
               'measuring a liquid to a line.'),
              ('Petra', 'Read to the line how?'),
              ('Lina', 'At eye level, at the bottom of the '
               'curve. Not from above.'),
              ('Petra', 'This small machine with the glass '
               'box.'),
              ('Lina', 'The balance. It is used to weigh a '
               'powder to an exact amount.'),
              ('Petra', 'Why the glass box?'),
              ('Lina', 'So a breath of air does not move the '
               'reading.'),
              ('Petra', 'And the old stone bowl?'),
              ('Lina', 'The mortar and pestle. It is for '
               'crushing and mixing by hand.'),
              ('Petra', 'Now choose. A liquid — which '
               'tool?'),
              ('Lina', 'The cylinder, not the balance. '
               'Liquids are measured, not weighed.'),
              ('Petra', 'A powder?'),
              ('Lina', 'The balance, not the cylinder. '
               'Powders are weighed, not measured.'),
              ('Petra', 'The job first.'),
              ('Lina', 'The job first. Everything on this '
               'bench follows the job.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the order of the '
                 'naming game.',
          how='Use the naming-game figure. Decide, then listen.',
          example='The order is   a) choose, for, used to   b) '
                  'for, used to, choose   c) name only.   '
                  'Answer: b',
          bank=['is for', 'is used to', 'choose', 'the name'],
          bank_head='The parts of a full answer',
          pics=['tick', 'person', 'balance', 'pen'],
          pairs=[('The spatula is for   a) stirring   b) lifting '
                  '  c) measuring', 'b'),
                 ('A liquid is   a) weighed   b) measured   c) '
                  'counted', 'b'),
                 ('A powder is   a) measured   b) weighed   c) '
                  'poured', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='I point; you name the job.',
               pairs=[('It is used to lift tablets without '
                       '____________ them.', 'touching'),
                      ('And we wipe it between '
                       '____________.', 'medicines'),
                      ('At eye level, at the bottom of the '
                       '____________.', 'curve'),
                      ('So a breath of air does not move the '
                       '____________.', 'reading'),
                      ('Liquids are measured, not '
                       '____________.', 'weighed'),
                      ('Everything on this bench follows the '
                       '____________.', 'job')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the order of the game?  (for, '
                       'used to, choose)',
               pairs=[('What is the order of the game?',
                       'for, used to, then choose by the job'),
                      ('Why is the triangle clean?',
                       'nothing from the hand touches the '
                       'tablets, and it is wiped between '
                       'medicines'),
                      ('How is the cylinder read?',
                       'at eye level, at the bottom of the '
                       'curve'),
                      ('Why does the balance have a glass '
                       'box?',
                       'so a breath of air does not move the '
                       'reading'),
                      ('How do you choose a tool?',
                       'by the job: liquids measured, powders '
                       'weighed')])),
 dict(title='The spoon at home', genre='student discussion',
      what='Lina and Marcus arguing about the kitchen spoon '
           'people use for medicine at home',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'My aunt measures her cough mixture '
                        'with a tea spoon.'),
                  ('R', 'Everyone does. A spoon is a spoon.'),
                  ('L', 'No two spoons hold the same amount, '
                        'though.'),
                  ('R', 'So the dose is a guess every time.'),
                  ('L', 'That is why the cylinder exists — and '
                        'the oral syringe.'),
                  ('R', 'The right tool, even at home.')],
      conv_cap='An everyday spoon, held up to the light by two '
               'students.',
      fig=F.contrast('THE KITCHEN SPOON OR THE RIGHT TOOL',
            'A SPOON IS A SPOON', ['Measure it with any '
                                   'spoon.',
                                   'Big spoon, small spoon — '
                                   'who checks?',
                                   'The dose changes with the '
                                   'drawer.',
                                   'Nobody knows how much was '
                                   'taken.'],
            'THE RIGHT TOOL', ['Measure it with a 5 ml '
                               'spoon or syringe.',
                               'The line is the line, every '
                               'time.',
                               'The dose is the dose, every '
                               'time.',
                               'Everyone knows exactly how '
                               'much.'],
            'a spoon is a guess', 'a marked tool is a dose'),
      fig_cap='The family spoon and the measuring tool. Both '
              'hold liquid — only one holds a dose.',
      script=[('Marcus', 'My grandmother has a special spoon '
               'for medicine. Silver, from a drawer.'),
              ('Lina', 'A nice spoon. How much does it '
               'hold?'),
              ('Marcus', 'A spoonful. You know — a '
               'spoonful.'),
              ('Lina', 'But how many millilitres is a '
               'spoonful?'),
              ('Marcus', 'I… do not actually know.'),
              ('Lina', 'Nobody does. A teaspoon can hold '
               'three millilitres or seven, depending on '
               'the spoon.'),
              ('Marcus', 'So two different spoons give two '
               'different doses.'),
              ('Lina', 'From the same bottle, the same '
               '“one spoonful”. That is the problem.'),
              ('Marcus', 'And for a child, the difference '
               'matters more.'),
              ('Lina', 'For a child it can matter a lot. '
               'That is why pharmacies give a 5 ml spoon '
               'or an oral syringe.'),
              ('Marcus', 'The right tool, even at the '
               'kitchen table.'),
              ('Lina', 'The right tool is not a pharmacy '
               'rule. It is what turns a guess into a '
               'dose.'),
              ('Marcus', 'So the silver spoon is lovely '
               'and useless.'),
              ('Lina', 'Lovely for tea. For medicine, the '
               'marked one. Same idea as the bench — the '
               'tool is chosen by the job.'),
              ('Marcus', 'I am going to measure her next '
               'dose both ways and show her.'),
              ('Lina', 'Good. The difference will teach her faster than we can.'),
              ('Marcus', 'A spoon against a syringe, side by side.'),
              ('Lina', 'She will see it in one pour.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the problem with the '
                 'kitchen spoon.',
          how='Look at the spoon figure. Decide, then listen.',
          example='The problem is   a) the colour   b) no two hold '
                  'the same amount   c) the price.   Answer: b',
          bank=['the spoon', 'the millilitres', 'the child',
                'the syringe'],
          bank_head='The four pieces of the problem',
          pics=['liquidbottle', 'counttriangle', 'person',
                'send'],
          pairs=[('A teaspoon can hold   a) always five ml   b) '
                  'three to seven ml   c) exactly one '
                  'dose', 'b'),
                 ('The difference matters most for   a) an '
                  'adult   b) a child   c) nobody', 'b'),
                 ('The pharmacy gives a 5 ml spoon or an   a) '
                  'oral syringe   b) ordinary spoon   c) '
                  'cup', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='A special spoon for medicine. Silver, '
                       'from a drawer.',
               pairs=[('But how many millilitres is a '
                       '____________?', 'spoonful'),
                      ('A teaspoon can hold three millilitres '
                       'or ____________.', 'seven'),
                      ('From the same bottle, the same “one '
                       '____________”.', 'spoonful'),
                      ('For a child it can matter a '
                       '____________.', 'lot'),
                      ('The right tool is what turns a guess '
                       'into a ____________.', 'dose'),
                      ('The tool is chosen by the '
                       '____________.', 'job')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does the silver spoon hold?  (nobody '
                       'knows exactly — “a spoonful”)',
               pairs=[('What does the silver spoon hold?',
                       'nobody knows exactly — just “a '
                       'spoonful”'),
                      ('Why is that a problem?',
                       'two spoons give two different doses '
                       'from the same bottle'),
                      ('Who does the difference matter most '
                       'for?',
                       'a child, where a small difference '
                       'matters a lot'),
                      ('What does the pharmacy give instead?',
                       'a 5 ml spoon or an oral syringe'),
                      ('What turns a guess into a dose?',
                       'the right tool, chosen by the job')])),
],

speaking=[
 dict(title='The bench, named by job', genre='scripted model',
      rubric='Name five tools on the bench: what each is for, '
             'and used to do.',
      how='Work in pairs. One points at a tool on the bench '
          'figure; the other says is for + -ing and is used to '
          '+ verb. Swap after five.',
      model=[('Partner', 'This flat metal blade.'),
             ('You', 'The spatula. It is for lifting '
              'solids.'),
             ('You', 'It is used to lift tablets without '
              'touching them.'),
             ('Partner', 'And this tall marked glass?'),
             ('You', 'The cylinder. It is for measuring a '
              'liquid.'),
             ('You', 'It is used to measure to the line, at '
              'eye level.')],
      conv=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'This tray with a corner.'),
                  ('R', 'The triangle. It is for counting '
                        'tablets.'),
                  ('L', 'Used to do what?'),
                  ('R', 'Used to count without touching '
                        'them.')],
      frame=[['Change this', 'To this'],
             ['the spatula', 'any tool on the bench'],
             ['is for lifting', 'its real job, in -ing'],
             ['is used to lift', 'its real job, as a verb'],
             ['five tools', 'as many as you can in two '
              'minutes']],
      fig=F.phrase_box('THE TWO-PART ANSWER', [
          ('For', ['It is for lifting solids.']),
          ('Used to', ['It is used to lift tablets.']),
          ('Choose', ['For a powder, use the balance.']),
          ('If unsure', ['What is this one used to do, '
                         'exactly?']),
          ('Never', ['“That flat thing.” “The weighing '
                     'one.”'])]),
      fig_cap='Two parts, one breath. The honest line is the '
              'fourth: asking a tool’s job is professional; '
              'guessing is not.',
      checklist=['every answer used is for and is used to',
                 'the -ing and the plain verb were both right',
                 'an unknown tool got a question, not a guess',
                 'the speed rose without the grammar breaking']),
 dict(title='Choosing the tool for the job', genre='choice '
            'game',
      rubric='Your partner names a job; you choose the tool and '
             'say why.',
      how='Partner: “measure a cough mixture.” You: “the '
          'cylinder — liquids are measured.” Three jobs each, '
          'then swap.',
      model=[('Partner', 'Weigh a powder.'),
             ('You', 'The balance — powders are weighed, not '
              'measured.'),
             ('Partner', 'Count twenty-eight tablets.'),
             ('You', 'The triangle — fast, and nothing touches '
              'them.'),
             ('Partner', 'Crush a tablet for a child.'),
             ('You', 'The mortar and pestle — and I would '
              'check that this tablet may be crushed.')],
      frame=[['Change this', 'To this'],
             ['weigh a powder', 'any job on the bench'],
             ['the balance', 'the right tool'],
             ['powders are weighed', 'the reason'],
             ['three jobs', 'harder ones each round']],
      fig=F.contrast('THE JOB AND THE TOOL',
            'THE JOB', ['measure a liquid',
                        'weigh a powder',
                        'count tablets',
                        'crush a tablet'],
            'THE TOOL', ['the measuring cylinder',
                         'the balance',
                         'the counting triangle',
                         'the mortar and pestle'],
            'name the job first', 'then the one right tool'),
      fig_cap='Name the job, then the tool. Never reach for '
              'what is nearest.',
      checklist=['every job was matched to its one tool',
                 'the reason named measured or weighed',
                 'the crush answer added a check with the '
                 'pharmacist',
                 'no tool was chosen by what was nearest']),
 dict(title='The spoon, explained to a family',
      genre='role-play with a task',
      rubric='A family member measures medicine with a kitchen '
             'spoon. Explain the right tool, kindly, and give '
             'the reason.',
      how='Student A is the family member, warm and sure; '
          'Student B explains the marked tool and the reason. '
          'Then swap.',
      model=[('Family', 'I always use this spoon — it is the '
              'right size.'),
             ('You', 'It is a lovely spoon. May I show you '
              'something?'),
             ('You', 'Two spoons can hold different amounts, '
              'so the dose changes.'),
             ('Family', 'Does that matter for a cough?'),
             ('You', 'For a child it can matter a lot. This '
              '5 ml spoon is the line, every time.'),
             ('Family', 'Five millilitres. I will use this '
              'one.')],
      conv=['Lina Petrova', 'a patient’s daughter'],
      conv_lines=[('L', 'Two spoons hold different '
                        'amounts.'),
                  ('R', 'So the dose changes?'),
                  ('L', 'Every time. This 5 ml one is the '
                        'same, always.'),
                  ('R', 'Then we use the 5 ml one.')],
      cards=[dict(who='Family card 1', brief='You measure a '
                  'child’s medicine with a soup spoon, '
                  'because it looks “about right”. The student '
                  'explains the 5 ml spoon or oral syringe and '
                  'the reason — and does not laugh at the soup spoon.'),
             dict(who='Family card 2', brief='You crush your '
                  'mother’s tablet with the back of a spoon to '
                  'mix it into food. The student explains the '
                  'mortar — and routes the may-this-be-crushed '
                  'question to the pharmacist, deciding nothing '
                  'alone.')],
      fig=F.step_sequence('EXPLAINING THE RIGHT TOOL, KINDLY',
            ['Keep the kitchen tool kind: never laugh at the spoon.',
             'Name the right tool once, clearly: a 5 ml spoon '
             'or syringe.',
             'Give the reason: two spoons, two different '
             'doses.',
             'Let them hold it and say the amount back.',
             'Anything about crushing or changing a form goes '
             'to the pharmacist.'],
            stop_points=[4],
            note='The marked step is the student’s boundary: '
                 'naming a tool is yours; deciding to crush a '
                 'medicine is the pharmacist’s.'),
      fig_cap='Five moves for one tool. The last one is the '
              'boundary this whole book keeps.',
      checklist=['the kitchen tool was respected, not laughed at',
                 'the right tool was named with its job',
                 'the reason was two spoons, two doses',
                 'the crushing question went to the '
                 'pharmacist']),
],

reading=[
 dict(title='Why the right tool is a safety choice',
      genre='textbook extract',
      fig=F.mini_table('EACH TOOL, AND THE GUESS IT REPLACES',
            ['The tool', 'The guess it removes'],
            [['the counting triangle', 'counting by warm, marked by hands '
              'fingers'],
             ['the spatula', 'lifting tablets by hand'],
             ['the measuring cylinder', 'pouring a liquid to '
              '“about there”'],
             ['the balance', 'guessing a weight'],
             ['the mortar and pestle', 'crushing unevenly on a '
              'plate']],
            highlight=[2]),
      fig_cap='Five tools, five guesses removed. Each tool is '
              'the place where a guess becomes a measurement.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which tool removes the guess of “about '
                      'there”?',
                      'What does every tool turn a guess '
                      'into?']),
      text=[
       'A new student on a dispensing bench sees a crowd of '
       'objects and a simple question comes to mind: why so '
       'many, when I have two perfectly good hands? It is a '
       'fair question, and the answer is the key to the whole '
       'unit. Every tool on the bench exists at exactly the '
       'point where a human hand stops being accurate enough '
       'for medicine. The bench is not a set of '
       'objects. It is a set of answers to the hand’s '
       'weaknesses.',
       'Consider counting. A hand can count tablets perfectly '
       'well; children do it. But a hand that counts tablets '
       'also touches them, and a hand carries warmth, a little oil, and sometimes more. For the tablets you '
       'will swallow yourself, none of that matters. For a '
       'stranger’s medicine, handled dozens of times a day, '
       'it matters a great deal. The counting triangle lets you count just as fast and touch nothing. It can be wiped clean between one medicine and the next, so nothing passes from one patient to another.',
       'Consider measuring a liquid. The eye is easily wrong. A liquid poured to “about there” in an ordinary cup can be a third too much or too little — and the person pouring will feel quite sure they got it right. The measuring cylinder removes the feeling '
       'and replaces it with a line. Read at eye level, at '
       'the bottom of the curved surface, the line is the '
       'same amount every time, for every person who reads '
       'it. The cylinder does not make you more careful; it '
       'makes carefulness unnecessary, which is better, '
       'because carefulness is the first thing a busy day '
       'takes away.',
       'Consider weight. Here the hand is not merely '
       'not exact; it is helpless. Nobody can feel the '
       'difference between ninety and a hundred milligrams in one hand. A weight is not something a hand can '
       'estimate at all, only invent. The balance turns an '
       'impossible guess into a plain number, and a number is '
       'something that can be checked, recorded, and trusted '
       'by the next person in the chain. Much of what a '
       'pharmacy does safely, it does because somewhere a '
       'guess was turned into a number that others could '
       'see.',
       'The pattern repeats across the whole bench. The '
       'spatula removes the hand from the solid. The mortar '
       'crushes the same way every time, where a spoon on a '
       'plate crushes differently in every kitchen. Even the '
       'glass box around the balance has a reason: a breath '
       'of moving air is enough to shift a reading, so the '
       'box holds the air still. Nothing on the bench is '
       'there by tradition. Each object earns its place by '
       'removing one specific way a hand can be wrong.',
       'So the deepest lesson of this unit is not a list of '
       'tools. It is a habit of mind: choose the tool by the '
       'job, never by what is nearest. The nearest thing is '
       'usually the hand, and the hand is exactly what the '
       'bench was built to improve on. When you reach past a '
       'convenient spoon for the marked cylinder, or past '
       'your fingers for the spatula, you are not being '
       'too careful. You are doing the one thing that separates a dose from a guess. On the other end of that choice is a person who will never know how close their medicine came to being roughly right.'],
      source=('Dispensing equipment exists to achieve accuracy '
              'and prevent contamination; correct tool '
              'selection is a core competency.',
              'Standard dispensing practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the new student ask?  (why so '
                       'many tools, when I have hands?)',
               pairs=[('What does the new student ask?',
                       'why so many tools, when I have two '
                       'hands?'),
                      ('What is the bench, really?',
                       'a set of answers to the hand’s '
                       'weaknesses'),
                      ('What does a counting hand leave on '
                       'tablets?',
                       'warmth, a little oil, and sometimes '
                       'more'),
                      ('What does the cylinder replace a '
                       'feeling with?',
                       'a line, read the same way every '
                       'time'),
                      ('Why is the hand helpless at weight?',
                       'nobody can feel ninety against a '
                       'hundred milligrams'),
                      ('What is the deepest lesson?',
                       'choose the tool by the job, not by '
                       'what is nearest')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why is the triangle better than '
                       'fingers?  (fast, and nothing touches '
                       'the tablet)',
               pairs=[('Why is the triangle better than '
                       'fingers?',
                       'just as fast, and nothing from the '
                       'hand touches the tablet'),
                      ('Why does the cylinder beat a feeling?',
                       'carefulness fades on a busy day; a '
                       'line does not'),
                      ('Why turn a weight into a number?',
                       'a number can be checked, recorded and '
                       'trusted'),
                      ('Why is the glass box around the '
                       'balance?',
                       'moving air shifts a reading; the box '
                       'holds it still')])),
 dict(title='The same job, two benches', genre='annotated '
            'scene',
      fig=F.contrast('ONE JOB, TWO WAYS',
            'THE NEAREST-THING BENCH', ['Count with fingers — '
                                        'they are right '
                                        'there.',
                                        'Pour to “about there” '
                                        'in a cup.',
                                        'Guess the weight; it '
                                        'looks right.',
                                        'Crush with a spoon on '
                                        'a plate.'],
            'THE RIGHT-TOOL BENCH', ['Count on the triangle; '
                                     'touch nothing.',
                                     'Measure to the line, at '
                                     'eye level.',
                                     'Weigh on the balance; '
                                     'read the number.',
                                     'Crush in the mortar, the '
                                     'same way each time.'],
            'fast, and a guess', 'as fast, and a '
            'measurement'),
      fig_cap='The same four jobs on two benches. The tools do '
              'not cost time — they cost a guess.',
      pre=dict(rubric='Look at the two benches. Find three '
                      'things.',
               how='Twenty seconds. You will read about each '
                   'one next.',
               items=['what the nearest-thing bench reaches '
                      'for',
                      'what the right-tool bench reaches for',
                      'what the difference actually costs']),
      text=[
       'Imagine two students given the same four jobs: count '
       'twenty-eight tablets, measure ten millilitres of a '
       'mixture, weigh two hundred milligrams of a powder, '
       'and crush one tablet. They have the same medicines, '
       'the same time, and the same good intentions. The only '
       'difference is what each one reaches for, and that '
       'difference decides whether four doses leave the bench '
       'or four guesses do.',
       'The first student reaches for the nearest thing, '
       'which is almost always the hand or something '
       'hand-like. Fingers count the tablets quickly, warm and marked by the skin. A cup measures the mixture to about the right level. The powder looks like two '
       'hundred milligrams, more or less. The back of a spoon '
       'crushes the tablet on a saucer. Every job is done, '
       'and done fast, and if you watched from across the '
       'room it would look like skilled work. Nothing '
       'visible has gone wrong.',
       'But look closely at what has actually been produced. '
       'The tablet count is probably right, and the tablets '
       'now carry whatever was on the fingers. The mixture is '
       'measured to a feeling, and feelings vary by a third '
       'without anybody noticing. The powder is an invented '
       'weight that no two people would invent the same way. '
       'The crushed tablet is a different fineness from the '
       'one the next student would make. Four jobs, four '
       'small doubts, each one unseen and each one '
       'travelling home with a patient.',
       'The second student reaches past the nearest thing '
       'every time. The triangle counts the tablets and '
       'touches nothing. The cylinder measures the mixture to '
       'a line that means the same to everyone. The balance '
       'weighs the powder to a number that can be read aloud '
       'and written down. The mortar crushes the tablet the '
       'same way it has crushed tablets for a thousand years. '
       'The work takes the same few minutes, but what leaves '
       'the bench is four measurements, not four guesses.',
       'The important thing is how little separates the two '
       'students. They are equally skilled, equally kind, '
       'equally quick. The entire difference is a habit: '
       'whether, when a job appears, the mind goes first to '
       'the job or first to the nearest object. The '
       'nearest-thing student is not lazy or careless. They '
       'are doing exactly what untaught habit does, which '
       'is to use the hand, because the hand is always there '
       'and has always worked for everything else in life.',
       'This is why the grammar of this unit matters more '
       'than it looks. Is for lifting, is used to weigh — '
       'these little phrases train the mind to meet a tool '
       'with its job attached, and to meet a job with its '
       'tool. Say them enough and the habit forms: the job '
       'comes first, the right tool second, and the nearest '
       'thing does not get a vote. That habit, built on a '
       'teaching bench where mistakes are free, is the one '
       'that stands between a real patient and a benchful of '
       'roughly right care.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the only difference between the '
                       'students?  (what each reaches for)',
               pairs=[('What is the only difference between '
                       'the students?',
                       'what each one reaches for'),
                      ('What does the first student reach '
                       'for?',
                       'the nearest thing — the hand or '
                       'something hand-like'),
                      ('Why does the first bench look '
                       'skilled?',
                       'every job is done, and done fast'),
                      ('What has the first bench really '
                       'produced?',
                       'four small, unseen '
                       'doubts'),
                      ('What does the second student reach '
                       'past?',
                       'the nearest thing, every time'),
                      ('What is the entire difference?',
                       'a habit: job first, or nearest object '
                       'first')])},
      post=dict(kind='short', rubric='What is missing? Write '
                                     'what the right-tool bench '
                                     'does instead.',
               example='“Fingers count the tablets.”  (the '
                       'triangle counts and touches '
                       'nothing)',
               pairs=[('“Fingers count the tablets.”',
                       'the triangle counts and touches '
                       'nothing'),
                      ('“A cup measures the mixture.”',
                       'the cylinder measures to a line, at '
                       'eye level'),
                      ('“The powder looks about right.”',
                       'the balance weighs it to a number'),
                      ('“The back of a spoon crushes it.”',
                       'the mortar crushes it the same way '
                       'each time')])),
 dict(title='The tool is chosen by the job', genre='explainer',
      fig=F.step_sequence('HOW A TOOL EARNS ITS PLACE',
            ['Name the job first: measure, weigh, count, '
             'crush.',
             'Ask what the hand does badly at that job.',
             'Reach for the tool made for exactly that.',
             'Clean it, so nothing passes to the next '
             'medicine.',
             'When unsure, ask — never reach for the '
             'nearest.'],
            note='Five steps that put the job before the '
                 'object. The last one is the honest one.'),
      fig_cap='A tool earns its place by the job it does '
              'better than a hand — never by being nearest.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with the tools people reach for at '
                   'home in your own country.',
               items=['When did reaching for the nearest thing '
                      'go wrong for you?',
                      'What would the right tool have '
                      'changed?']),
      text=[
       'There is a sentence that sums up this whole unit, worth carrying out of the classroom. The tool is chosen by the job, not by what is nearest. It '
       'sounds obvious, and it is the opposite of what '
       'untaught hands do all day. Untrained hands reach for '
       'the nearest thing, because the nearest thing is fast '
       'and usually good enough. On a dispensing bench, '
       '“usually good enough” is exactly the standard that '
       'medicine cannot accept.',
       'Start with why the nearest thing is so tempting. It '
       'is quick: no walking, no searching, no cleaning a '
       'tool you then have to put away. It is familiar: you '
       'have used your hands and ordinary spoons your whole '
       'life, and they have never obviously failed. And it is '
       'unseen when it goes wrong: a dose measured with '
       'the wrong spoon does not look wrong, taste wrong, or '
       'announce itself. All three of these — fast, familiar, '
       'unseen — pull the hand toward the nearest object '
       'and away from the right tool.',
       'Now set against that the one advantage of the right '
       'tool, which outweighs all three: it is made for the '
       'job and nothing else. A measuring cylinder has no purpose but to measure a liquid to a line. So everything about it — the shape, the markings, the eye-level reading — is built to make that one job accurate. A spatula is useless for '
       'almost everything, which is precisely why it is '
       'perfect for lifting a solid without touching it. The '
       'narrowness of a tool is not a limitation. It is the '
       'source of its accuracy.',
       'This is why the grammar is worth the drill. Is for '
       'lifting ties the tool to a single job in your mind. '
       'Is used to weigh does the same from the other '
       'direction. When you have said these phrases enough, a '
       'strange and useful thing happens: you stop seeing a '
       'bench of objects and start seeing a bench of jobs '
       'with tools attached. A job appears — measure this — '
       'and the cylinder comes to mind before your hand '
       'reaches for a cup. The grammar has trained the '
       'habit.',
       'There is also an honest limit to build in, and the '
       'unit insists on it. Choosing the right tool is the '
       'student’s job; deciding whether a medicine may be '
       'crushed, split or changed at all is not. A mortar will easily crush any tablet. But some tablets must never be crushed, because crushing destroys the shell that makes them work. And whether this tablet may be crushed is a pharmacist’s question, answered from the reference shelf. The presence of a mortar decides nothing. The right '
       'tool makes a job accurate; it does not make the job '
       'allowed.',
       'So carry the sentence with you, into the hospital, into the kitchen at home, wherever a small measuring job '
       'appears: the tool is chosen by the job. Reach past '
       'the nearest thing. Ask when you are not sure. And remember what the whole crowded bench is for. With its blades and glasses and stone bowls, it says one quiet thing to every patient who will never see it: your medicine was measured, not guessed.'],
      source=('Equipment selection and technique are taught as '
              'safety behaviours; the correct tool is chosen '
              'for the task, with handling decisions referred '
              'to the pharmacist.',
              'Standard pharmacy-education practice, '
              '2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the sentence that sums up the '
                       'unit?  (the tool is chosen by the '
                       'job)',
               pairs=[('What is the sentence that sums up the '
                       'unit?',
                       'the tool is chosen by the job, not by '
                       'what is nearest'),
                      ('Why is the nearest thing tempting?',
                       'it is fast, familiar, and unseen '
                       'when it goes wrong'),
                      ('What is the one advantage of the '
                       'right tool?',
                       'it is made for the job and nothing '
                       'else'),
                      ('Why is a tool’s narrowness good?',
                       'it is the source of its accuracy'),
                      ('What does the grammar train?',
                       'the habit — job first, tool '
                       'attached'),
                      ('What is not the student’s decision?',
                       'whether a medicine may be crushed or '
                       'changed')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the tool-is-chosen-by-the-job idea in '
              'your own words.',
          example='A tool’s narrowness is a limitation.  —  '
                  'false: it is the source of its accuracy',
          bank=['the nearest thing', 'the right tool', 'the '
                'grammar', 'the boundary'],
          bank_head='The four ideas of the reading',
          pics=['person', 'tick', 'pen', 'balance'],
          pairs=[('The nearest thing is tempting because it '
                  'is fast and familiar.', 'true'),
                 ('The right tool is good because it does '
                  'many jobs.',
                  'false — it is made for one job and nothing '
                  'else'),
                 ('A tool’s narrowness is the source of its '
                  'accuracy.', 'true'),
                 ('Choosing the tool and deciding to crush '
                  'are the same job.',
                  'false — crushing decisions belong to the '
                  'pharmacist'),
                 ('The grammar trains the habit to meet a '
                  'job with its tool.', 'true')])),
],

writing=[
 dict(title='The tool card', genre='reference card',
      rubric='Write a card for one bench tool: name, what it is '
             'for, what it is used to do, the job it suits, and '
             'its cleaning.',
      how='Five lines, one tool. Choose a tool nobody else at '
          'your table chose.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE '
            'LINES',
            [('Name', 'the measuring cylinder'),
             ('Is for', 'is for measuring a liquid to a line'),
             ('Is used to', 'is used to measure at eye level'),
             ('Job', 'liquids — measured, not weighed'),
             ('Clean', 'rinse between medicines')],
            callouts=[(1, 'is for takes the -ing form'),
                      (2, 'is used to takes the plain verb')]),
      fig_cap='Five lines that hold everything this unit knows '
              'about one tool.',
      model=['The measuring cylinder.',
             'It is for measuring a liquid to a line.',
             'It is used to measure at eye level, at the bottom '
             'of the curve.',
             'The job: liquids are measured, not weighed.',
             'Clean: wash between medicines.'],
      scaffold=['The name', 'Is for + -ing', 'Is used to + '
                'verb', 'The job it suits', 'The cleaning'],
      checklist=['is for took the -ing form',
                 'is used to took the plain verb',
                 'the job named measured or weighed',
                 'the cleaning line was present']),
 dict(title='The job-and-tool table', genre='table',
      rubric='Build a table of five jobs and the one tool each '
             'needs, with the reason.',
      how='Three columns: the job, the tool, and why that tool '
          'and not the hand.',
      fig=F.mini_table('JOB, TOOL, REASON',
            ['Job', 'Tool and reason'],
            [['count tablets', 'triangle — fast, and nothing '
              'touches them'],
             ['measure a liquid', 'cylinder — a line, not a '
              'feeling'],
             ['weigh a powder', 'balance — a number, not a '
              'guess'],
             ['lift a solid', 'spatula — no fingers on it'],
             ['crush a tablet', 'mortar — the same way every '
              'time']],
            highlight=[2]),
      fig_cap='Five jobs, five tools, five reasons. The '
              'highlighted one turns a guess into a number.',
      model=['Count tablets → the triangle: fast, and nothing '
             'from the hand touches them.',
             'Measure a liquid → the cylinder: a line, read '
             'the same way every time.',
             'Weigh a powder → the balance: a number, not a '
             'guess.',
             'Lift a solid → the spatula: no fingers on the '
             'medicine.'],
      scaffold=['The counting job', 'The measuring job', 'The '
                'weighing job', 'The lifting job'],
      checklist=['every job had exactly one tool',
                 'every row gave a reason',
                 'the reason beat the hand, not just named '
                 'the tool',
                 'measured and weighed were used correctly']),
 dict(title='The kitchen-table sentence', genre='one sentence, '
            'twice',
      rubric='Write the same advice twice: once for a bench '
             'note, once for a family at home.',
      how='Take one tool. Write the bench line with is used to. '
          'Then, in your own words, write the kind sentence '
          'that gives a family the reason without a lecture.',
      fig=F.contrast('ONE IDEA, TWO ROOMS',
            'FOR THE BENCH', ['The cylinder is used to '
                              'measure to a line.',
                              'Exact, and said plainly.',
                              'No warmth needed.'],
            'FOR THE KITCHEN TABLE', ['Two spoons can hold '
                                      'different amounts, so '
                                      'the dose changes.',
                                      'This 5 ml spoon is the '
                                      'same, every time.',
                                      'The reason arrives '
                                      'without a lecture.'],
            'the exact word for the work', 'the kind word for '
            'the kitchen'),
      fig_cap='The same idea, dressed for two rooms. A '
              'professional owns both sentences.',
      model=['Bench: the measuring cylinder is used to measure '
             'a liquid to a line.',
             'Kitchen table: two spoons can hold different '
             'amounts, so the dose changes — this 5 ml spoon '
             'is the same, every time.'],
      scaffold=['The bench line, with is used to', 'The '
                'kitchen line, kind, with the reason'],
      checklist=['the bench line used is used to',
                 'the kitchen line gave the two-spoons reason',
                 'neither sentence laughed at the family tool',
                 'both pointed to the same marked tool']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='Solid or liquid?',
   kind='sort', rubric='Sort the jobs: write S for a tool that '
                       'works on a solid and L for one that '
                       'works on a liquid.',
   columns=('S', 'L'),
   how='The test is what the tool handles, not its shape. Then '
       'name the tool for two of them.',
   example='weighing a powder  —  S',
   bank=['handles a solid', 'handles a liquid', 'weighed or '
         'counted', 'measured'],
   bank_head='What each tool handles',
   pics=['tabletpill', 'liquidbottle', 'balance', 'counttriangle'],
   pairs=[('weighing a powder', 'S'),
          ('measuring a mixture', 'L'),
          ('counting tablets', 'S'),
          ('measuring drops to a line', 'L'),
          ('lifting a tablet', 'S'),
          ('pouring a solution', 'L')],
   fig=F.mini_table('SORTING BY WHAT IT HANDLES',
     ['Not this', 'But this'],
     [['is it big or small?', 'does it handle a solid or a '
       'liquid?'],
      ['is it metal or glass?', 'is the job weighing or '
       'measuring?'],
      ['is it nearest?', 'is it the tool made for the job?']]),
   fig_cap='Tools sort by what they handle, not by what they '
           'are made of.'),
 dict(skill='listening', title='Four small things from 5.2',
   kind='choice', rubric='Listen to 5.2 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The game goes along the   a) shelf   b) bench   c) '
           'counter.   Answer: b',
   bank=['the blade', 'the glass', 'the box', 'the bowl'],
   bank_head='The four tools to listen for this time',
   pics=['spoon5', 'counttriangle', 'balance', 'mortar'],
   pairs=[('The flat metal blade is the   a) spatula   b) '
           'triangle   c) cylinder', 'a'),
          ('The cylinder is read at   a) any level   b) eye '
           'level   c) from above', 'b'),
          ('The balance has a glass box so that   a) it looks '
           'nice   b) air does not move the reading   c) it '
           'stays warm', 'b'),
          ('The old stone bowl is the   a) mortar and pestle   '
           'b) balance   c) weighing boat', 'a')],
   fig=F.mini_table('LISTENING FOR THE OBJECTS',
     ['Not this', 'But this'],
     [['the grammar', 'what each tool was called'],
      ['the lesson', 'how the cylinder is read'],
      ['the moral', 'why the balance has a box']]),
   fig_cap='The same tutorial, listened to for the objects '
           'themselves.'),
 dict(skill='speaking', title='The nearest thing',
   rubric='A partner keeps reaching for the nearest thing. '
          'Offer the right tool each time, with the reason, '
          'kindly.',
   how='Student B names the nearest thing — “I will just use my '
       'fingers.” You offer the tool and the reason. Three '
       'jobs, then swap.',
   model=[('Partner', 'I will just count these with my '
           'fingers.'),
          ('You', 'The triangle is quicker, and nothing '
           'touches the tablets.'),
          ('Partner', 'A cup will do for the liquid.'),
          ('You', 'The cylinder has a line — a cup is a '
           'guess.'),
          ('Partner', 'I can tell the weight by hand.'),
          ('You', 'Nobody can, really. The balance gives a '
           'number.')],
   checklist=['every nearest-thing got the right tool',
              'each answer gave a reason, not just a name',
              'the partner was never laughed at',
              'is for or is used to appeared at least once'],
   fig=F.conversation('THE NEAREST THING',
     dict(name='You', role='offering the tool and the reason', skin='1',
          hair='brown', style='tied', tunic='teal'),
     dict(name='The partner', role='reaching for what is near', skin='5',
          hair='black', style='short', tunic='plum'),
     [('R', 'I will just use my fingers.'),
      ('L', 'The triangle is quicker, and touches nothing.'),
      ('R', 'A teacup for the liquid?'),
      ('L', 'The cylinder has a line — a cup is a guess.')],
     note='The right tool is offered with its reason, warmly — '
          'never as a telling-off.'),
   fig_cap='The habit, practised against the pull of the '
           'nearest thing.'),
 dict(skill='writing', title='The two-grammar pair',
   rubric='Write one tool two ways: with is for, and with is '
          'used to.',
   how='Pick a tool. Write is for + -ing, then is used to + '
       'verb, for the same job.',
   model=['The balance is for weighing a powder.',
          'The balance is used to weigh a powder to an exact '
          'amount.'],
   scaffold=['The is-for sentence, with -ing', 'The is-used-to '
             'sentence, with the plain verb'],
   checklist=['is for took the -ing form',
              'is used to took the plain verb',
              'both sentences named the same job',
              'neither used “used to” for a past habit'],
   fig=F.mini_table('TWO GRAMMARS, ONE JOB',
     ['Shape', 'Example'],
     [['is for + -ing', 'is for weighing'],
      ['is used to + verb', 'is used to weigh'],
      ['not this', 'used to weigh (a past habit)']],
     highlight=[2]),
   fig_cap='Two grammars say the one job. The third line is the '
           'trap to avoid.'),
 dict(skill='reading', title='Job or object?',
   kind='sort', rubric='Sort the sentences: write J for one '
                       'that starts from the job and O for one '
                       'that starts from the nearest object.',
   columns=('J', 'O'),
   how='The test: does it reach for the job or for what is '
       'near? Then turn two O sentences into J ones.',
   example='“I need to measure, so the cylinder.”  —  J',
   bank=['starts from the job', 'starts from what is near',
         'chooses the right tool', 'reaches for the hand'],
   bank_head='Where each sentence starts',
   pics=['tick', 'person', 'balance', 'cross'],
   pairs=[('I need to measure, so the cylinder.', 'J'),
          ('My fingers are right here, so I will count.', 'O'),
          ('To weigh it exactly, the balance.', 'J'),
          ('A cup is nearest, so a cup.', 'O'),
          ('For lifting without touching, the spatula.', 'J'),
          ('The spoon is in the drawer, so the spoon.', 'O')],
   fig=F.contrast('JOB-FIRST AND OBJECT-FIRST',
     'JOB FIRST', ['to measure, the cylinder',
                   'to weigh, the balance',
                   'to lift, the spatula'],
     'OBJECT FIRST', ['fingers are here, so count',
                      'a cup is near, so pour',
                      'a spoon is handy, so crush'],
     'reaches the right tool', 'reaches the nearest thing'),
   fig_cap='Job-first thinking finds the right tool. '
           'Object-first thinking finds the nearest one.'),
],

fluency=dict(
  title='The bench, named whole',
  rubric='Name six tools out loud, with three different '
         'partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same six tools every '
      'time. Nothing new goes in.',
  content=['The spatula is for lifting solids — used to lift '
           'tablets without touching them.',
           'The counting triangle is for counting tablets, '
           'fast and clean.',
           'The measuring cylinder is for measuring a liquid '
           'to a line, at eye level.',
           'The balance is used to weigh a powder to an exact '
           'number.',
           'The mortar and pestle is for crushing and mixing '
           'by hand.',
           'Choose the tool by the job — never by what is '
           'nearest.'],
  words=['the spatula', 'the balance', 'the measuring '
         'cylinder', 'the counting triangle', 'to be for', 'to '
         'be used to', 'to choose', 'to clean'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can say what every tool on the bench is for and used to do. You can choose the right tool by the job, and explain why that is a safety choice.',
  ask='Which tool’s job came out wrong first when you spoke '
      'faster — and what guess would the wrong tool bring '
      'back?',
  icons=['spoon5', 'balance', 'counttriangle', 'tick']),

cases_intro='Three short cases from the school and the teaching '
            'dispensary. Each one can be answered in more than '
            'one way. Work in threes. Say what you would do, and '
            'give a reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='The nearest thing on a busy bench',
  situation=['The teaching dispensary is busy, and a '
             'first-year is counting tablets with their '
             'fingers because the triangle is at the far end '
             'of the bench. The count will be right; the '
             'tablets will carry whatever the fingers carry.',
             'Lina must say why “the count is right” is not the '
             'same as “the job is done safely”.'],
  who=['Lina Petrova', 'Marcus Oyelaran'],
  facts=['The finger count will give the right number.',
         'The fingers leave warmth, oil and more on the '
         'tablets.',
         'The triangle is clean and touches nothing.',
         'Busy is exactly when the nearest thing tempts most.'],
  question='Is a right count with the wrong tool a job well '
           'done?',
  questions=['What does the right count miss that the right '
             'tool catches?',
             'Why does busy make the nearest thing more '
             'tempting, not less?',
             'How is this said to a first-year without sounding '
             'superior?'],
  words=['the counting triangle', 'to choose', 'to clean', 'by '
         'hand', 'the right tool'],
  language=[('Naming what is missing', ['The number is right; '
                                        'the tablets are not '
                                        'clean.',
                                        'Right count, wrong '
                                        'tool — still not '
                                        'safe.']),
            ('Keeping it kind', ['The triangle is worth the '
                                 'two steps — here, I will '
                                 'get it.',
                                 'Busy is exactly when we '
                                 'reach for it, not past '
                                 'it.'])],
  how='In threes. Five minutes. One person argues “but the '
      'count is right”; the cleanliness point must win kindly.',
  point='You can separate a right number from a safe job. The finger count is accurate and unclean, and the triangle is the right tool exactly on the busy days when the hand tempts most.',
  ask='Say the sentence that grants the right count and still '
      'sends them for the triangle.',
  note='The first-year is being efficient, not careless. The '
       'case respects that and still names what speed '
       'missed.',
  icons=['counttriangle', 'person', 'tick', 'cross'],
  guidance=('Common practice', 'Tablets are counted using a '
            'counting triangle, not by hand, to prevent '
            'contamination',
            'Standard dispensing practice, 2025–2026.')),
 dict(tier='C', title='The tablet that must not be crushed',
  situation=['A classmate reaches for the mortar to crush a '
             'tablet so it can be mixed into a child’s food. '
             'The mortar will crush it perfectly. But this '
             'tablet has a special shell, and crushing it may '
             'destroy the very thing that makes it work.',
             'Marcus must separate two questions the mortar '
             'mixes together: can this be crushed, and how.'],
  who=['Marcus Oyelaran', 'Petra Horakova'],
  facts=['The mortar is the right tool for crushing — if '
         'crushing is allowed.',
         'Some shells must never be crushed; it is a reference '
         'question.',
         'Whether this tablet may be crushed is a pharmacist’s '
         'decision.',
         'Having the right tool does not make the action '
         'allowed.'],
  question='What does Marcus do when the right tool is ready '
           'but the action may be wrong?',
  questions=['Why does the presence of the mortar not settle '
             'the question?',
             'Which question is the student’s, and which the '
             'pharmacist’s?',
             'What does the classmate hear, so the pause makes '
             'sense?'],
  words=['the mortar and pestle', 'to choose', 'to be used to',
         'the right tool', 'to clean'],
  language=[('Separating the two questions', ['The mortar can '
                                              'crush it — that '
                                              'is not the '
                                              'question.',
                                              'The question is '
                                              'whether it may '
                                              'be crushed at '
                                              'all.']),
            ('Routing, not deciding', ['That shell may be '
                                       'doing a job — ask the '
                                       'pharmacist.',
                                       'The right tool does '
                                       'not make the action '
                                       'right.'])],
  how='In threes. Five minutes. One person is the classmate, '
      'tool in hand; the pause must land before the pestle '
      'does.',
  point='You can see that the right tool makes a job accurate but not allowed. The mortar can crush, yet whether this tablet may be crushed is the pharmacist’s question.',
  ask='Say the sentence that stops the pestle, and the one '
      'that sends the question to the pharmacist.',
  note='The classmate chose the right tool for crushing — '
       'which is not wrong, only incomplete. The case fixes the '
       'missing question, not the tool.',
  icons=['mortar', 'cross', 'person', 'tick'],
  ),
 dict(tier='C', title='The cylinder read from above',
  situation=['A first-year measures a mixture in the right '
             'tool — the cylinder — but reads it from above, '
             'standing over the bench, not at eye level. The '
             'right tool is in their hand, and the reading is '
             'still wrong.',
             'Lina must say that the right tool used the wrong '
             'way is not the right tool at all.'],
  who=['Lina Petrova'],
  facts=['The cylinder is the correct tool for the job.',
         'Read from above, the line is read too high — the '
         'dose is wrong.',
         'The cylinder is read at eye level, at the bottom of '
         'the curve.',
         'A right tool used wrongly gives a confident wrong '
         'reading.'],
  question='Why is “I used the cylinder” not enough?',
  questions=['How can the right tool still give a wrong dose?',
             'What is the one habit that makes the cylinder '
             'honest?',
             'Why is a confident wrong reading worse than an '
             'obvious guess?'],
  words=['the measuring cylinder', 'to be used to', 'to '
         'choose', 'the right tool', 'by hand'],
  language=[('Naming the technique', ['Right tool — now read it '
                                      'at eye level.',
                                      'From above, the line '
                                      'lies to you.']),
            ('Why it matters', ['The tool is only as good as '
                                'the reading.',
                                'A confident wrong dose is '
                                'the hardest to catch.'])],
  how='In threes. Five minutes. One person reads from above '
      'and is sure; the eye-level habit must be shown, not just '
      'told.',
  point='You can see that the right tool is only right when used right. The cylinder read from above gives a confident wrong dose; eye-level reading is the habit that makes it honest.',
  ask='Say the sentence that keeps the tool and fixes the '
      'reading.',
  note='Choosing the right tool was correct; using it was '
       'not. The case teaches that technique is part of the '
       'tool, not an extra.',
  icons=['counttriangle', 'person', 'tick', 'cross'],
  ),
],

end_fig_title='THE BENCH, IN ONE PICTURE',
end_fig_steps=['The bench is a set of answers to things a hand '
               'does badly.',
               'Is for takes the -ing form; is used to takes the '
               'plain verb.',
               'Each tool is for one job, and a name for that '
               'job.',
               'Choose the tool by the job, never by what is '
               'nearest.',
               'The right tool turns a guess into a '
               'measurement.',
               'And whether a medicine may be changed is the '
               'pharmacist’s question, not the tool’s.'],
end_fig_note='Six lines. If you only remember one, remember: the '
             'tool is chosen by the job — the hand is what the '
             'bench was built to improve on.',
end_fig_cap='The whole of Unit 5 on one page.',

p1_recap=['You have met the five tools of the bench and the one '
          'job each is for.',
          'You have met the idea under them: a tool is a hand '
          'made exact.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['spoon5', 'balance', 'counttriangle', 'tick'],
p2_recap=['Eight terms you can now use: the spatula, the '
          'balance, the measuring cylinder, the counting '
          'triangle, to be for, to be used to, to choose, to '
          'clean.',
          'Ten sentences that name any tool and say what it is '
          'for.'],
p2_ask='Which three of the eight terms would you need to '
       'describe one tool over the telephone?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['Is for takes the -ing form; is used to takes the '
          'plain verb.',
          'Do not confuse is used to (a job) with used to (a '
          'past habit).'],
p4_ask='Say what two tools near you are for, and used to do.',
p10_recap=['You can name every tool: what it is for, what it is '
           'used to do, and the job it suits.',
           'You can write the tool card, the job-and-tool '
           'table, and the kitchen-table sentence.',
           'Unit 6 writes the whole instruction in one '
           'sentence; Unit 8 checks the counting and measuring '
           'these tools do.'],
p10_ask='Name three tools to the person next to you — is for, '
        'is used to, the job — without looking at the bench.',
)

for _i, _pt in enumerate([
    'You now know what a bench tool is: a hand made exact, an '
    'answer to something a hand does badly.',
    'You now know the naming game — is for, is used to, choose '
    '— for every tool on the bench.',
    'You now know what the kitchen spoon hides: no two spoons '
    'hold the same dose.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which job does each tool answer, and '\
                           'which tool is the oldest?'
U['listening'][1]['ask'] = 'What is each tool for and used to '\
                           'do, and how do you choose?'
U['listening'][2]['ask'] = 'Why is a kitchen spoon a guess, and '\
                           'what is the right tool?'

for _i, _pt in enumerate([
    'You can name any tool in two grammars: is for lifting, '
    'is used to lift.',
    'You can choose the tool by the job, and say why, not by '
    'what is nearest.',
    'You can give a family the right tool kindly, and route '
    'the crushing question to the pharmacist.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Each tool is the place where a guess becomes a '
    'measurement; the right tool is a safety choice.',
    'Two benches, one job: the nearest thing gives a guess, '
    'the right tool gives a measurement.',
    'The tool is chosen by the job, not by what is nearest — '
    'and the right tool does not make the job allowed.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The tool card holds name, is-for, is-used-to, the job and '
    'the cleaning — five lines.',
    'The job-and-tool table pairs five jobs with five tools '
    'and five reasons.',
    'One idea wears two dresses: the is-used-to line for the '
    'bench, the two-spoons reason for the kitchen.']):
    U['writing'][_i]['point'] = _pt
