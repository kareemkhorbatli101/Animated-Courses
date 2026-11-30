# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=1,
level='B1.1',
title='What a Tablet Is Made Of',
strap='CEFR B1.1  ·  Grammar: composition and purpose: is made of, is coated with, '
      'is added so that  ·  The tablet, taken apart in words',
threads={'domain': ['the formulation', 'the ingredients', 'their jobs'],
         'function': ['defining', 'explaining purpose', 'describing composition']},
can_do=['name the parts of a tablet by their jobs, not by trade words',
        'say what each ingredient is for, with so that and to',
        'read an ingredient list and sort the active substance from the rest',
        'explain to a person with no science why most of a tablet is not medicine',
        'write a composition paragraph that a marker can follow line by line'],
recycles='the dose forms and the passive of use from Book 1: is swallowed, is applied, '
         'is kept in',
prepares='Unit 2, where the swallowed tablet starts moving and the body takes over',

warm=['Hold an imagined tablet in your hand. How much of it, do you think, is medicine?',
      'Why is the powder not simply pressed on its own, with nothing added?',
      'In your own language, what do you call the things in a medicine that are not '
      'the medicine?'],
warm_fig=F.mini_table('ONE TABLET, BY WEIGHT',
    ['Part', 'Share', 'Job'],
    [['the active substance', 'often a small part', 'the medicine itself'],
     ['the filler', 'often the largest part', 'makes the tablet big enough to handle'],
     ['the binder', 'a little', 'holds the pressed powder together'],
     ['the breaker', 'a little', 'pulls the tablet apart in water'],
     ['the coating', 'the thin skin', 'protects, and helps swallowing']], highlight=[0]),
warm_fig_cap='One tablet, divided by weight. The medicine is often the smallest line in '
             'the table.',
warm_fig2=F.icon_cards('FIVE PARTS, FIVE JOBS',
    [('the active substance','pill'),('the filler','mortar'),('the binder','superimposed'),
     ('the breaker','send'),('the coating','tabletpill')], cols=5,
    note='Five parts. By the end of this unit you can give each one its job in one sentence.'),
warm_fig2_cap='The same five parts, as pictures to point at.',
warm_fig_alt='A table dividing one tablet by weight into the active substance, the filler, '
             'the binder, the breaker and the coating, with the job of each part named. '
             'The active substance is marked as often the smallest share.',

preview_intro='Everything in this unit uses these eight terms and these ten sentences. '
              'Read this page first. Say each term out loud. Then come back to this page '
              'whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 1',
set_fig_cap='The eight terms you will be able to use by the end of this unit.',
set=[
 dict(term='the active substance', pos='noun', thread='domain',
      definition='the part of the medicine that does the medical work',
      example='The active substance is often the smallest part by weight.',
      collocation='the amount of active substance  ·  one active substance', recycle=[1, 2, 10]),
 dict(term='an excipient', pos='noun', thread='domain',
      definition='any ingredient that is not the active substance',
      example='Every excipient is in the tablet for a named job.',
      collocation='an excipient with a job  ·  the list of excipients', recycle=[1, 5, 9]),
 dict(term='the formulation', pos='noun', thread='domain',
      definition='the whole recipe: what is in the medicine, and in what amounts',
      example='Two tablets with the same active substance can have different formulations.',
      collocation='the formulation of a tablet  ·  change the formulation', recycle=[1, 6, 7]),
 dict(term='the filler', pos='noun', thread='domain',
      definition='the excipient that gives a tablet its size',
      example='Without the filler, some tablets would be too small to pick up.',
      collocation='the filler makes up  ·  a common filler', recycle=[1, 3, 8]),
 dict(term='the binder', pos='noun', thread='domain',
      definition='the excipient that holds the pressed powder together',
      example='The binder is added so that the tablet does not crumble.',
      collocation='the binder holds  ·  too little binder', recycle=[1, 3, 7]),
 dict(term='the coating', pos='noun', thread='domain',
      definition='the thin outer layer around the pressed core',
      example='The coating is added to protect the core and to help swallowing.',
      collocation='a film coating  ·  under the coating', recycle=[1, 4, 8]),
 dict(term='to dissolve', pos='verb', thread='function',
      definition='to mix into a liquid until the solid is gone',
      example='The coating dissolves before the core breaks down.',
      collocation='dissolve in water  ·  slow to dissolve', recycle=[1, 2, 6]),
 dict(term='to break down', pos='verb', thread='function',
      definition='to fall apart into small pieces',
      example='The tablet breaks down in the stomach within minutes.',
      collocation='break down in water  ·  break down too early', recycle=[1, 2, 9]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the core', definition='the pressed body of the tablet, under any coating',
      example='The core is pressed first; the coating comes after.'),
 dict(term='the breaker', definition='this book’s plain name for the excipient that pulls '
      'a tablet apart in water',
      example='The breaker swells when it meets water.'),
 dict(term='the glidant', definition='the excipient that helps the powder flow in the machine',
      example='Without a glidant, the powder sticks on its way to the press.'),
 dict(term='the lubricant', definition='the excipient that stops the tablet sticking to the press',
      example='The lubricant is added last, in a very small amount.'),
 dict(term='the press', definition='the machine that squeezes powder into tablets',
      example='The press makes thousands of tablets an hour.'),
 dict(term='a batch', definition='one production run, made together and numbered together',
      example='Every tablet carries its batch number on the pack.'),
 dict(term='the shelf life', definition='how long the medicine stays good enough to use',
      example='The coating helps the shelf life by keeping moisture out.'),
 dict(term='moisture', definition='small amounts of water, in the air or in the powder',
      example='Moisture is the quiet problem for most tablets.'),
 dict(term='a granule', definition='a small grain made from powder before pressing',
      example='Granules flow better than fine powder.'),
 dict(term='the strength', definition='how much active substance one tablet carries',
      example='The strength is printed on the pack in milligrams.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They take a tablet apart and put it back together.',
phrases=[
 ('Saying what something is made of',
  ['The tablet is made of one active substance and several excipients.',
   'The core is pressed from granules.',
   'The coating is a thin film around the core.']),
 ('Saying what something is for',
  ['The binder is added so that the tablet does not crumble.',
   'The coating is there to protect the core from moisture.',
   'A filler is used to give the tablet a size a hand can manage.']),
 ('Saying how it behaves',
  ['The coating dissolves first.',
   'Then the core breaks down into granules.',
   'The active substance is carried in the smallest share of the weight.']),
 ('Holding the main idea',
  ['Most of a tablet is not medicine, and every part of it has a job.']),
],
phrase_note='Say the whole sentence. The job belongs in the same breath as the part.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the weight table above. Do this before you read anything else in this unit.',
  pairs=[('the active substance', 'the part that does the medical work'),
         ('an excipient', 'any ingredient that is not the active substance'),
         ('the formulation', 'the whole recipe, with its amounts'),
         ('the binder', 'the excipient that holds the pressed powder together'),
         ('the coating', 'the thin outer layer around the core'),
         ('to break down', 'to fall apart into small pieces')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The active substance is often the smallest part by weight.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ substance is often the smallest part by weight.', 'active'),
             ('Every ____________ is in the tablet for a named job.', 'excipient'),
             ('Two tablets with the same substance can have different ____________.', 'formulations'),
             ('Without the ____________, some tablets would be too small to pick up.', 'filler'),
             ('The ____________ is added so that the tablet does not crumble.', 'binder'),
             ('The ____________ is added to protect the core and to help swallowing.', 'coating'),
             ('The coating ____________ before the core breaks down.', 'dissolves'),
             ('The tablet breaks ____________ in the stomach within minutes.', 'down')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does not, and say why.',
      how='There is more than one good reason in some lines. Say yours out loud.',
      example='the filler / the binder / the coating / the press  —  the press is a machine, '
              'not an ingredient',
      bank=['an ingredient', 'a machine or a thing', 'an action', 'an amount'],
      bank_head='The four groups these words fall into',
      pics=['pill', 'mortar', 'send', 'tick'],
      pairs=[('the filler / the binder / the coating / the press', 'the press'),
             ('to dissolve / to break down / to crumble / the strength', 'the strength'),
             ('the core / a granule / a batch / the active substance', 'a batch'),
             ('an excipient / the filler / the binder / the shelf life', 'the shelf life'),
             ('moisture / the formulation / water / damp air', 'the formulation')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the list of excipients',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('the list of ____________', 'excipients'),
             ('the amount of ____________ substance', 'active'),
             ('a film ____________', 'coating'),
             ('____________ in water', 'dissolve'),
             ('break ____________ too early', 'down'),
             ('change the ____________', 'formulation')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write them.',
      example='Say what a tablet is made of.  (One active substance and several excipients.)',
      how='Use the sentences from the preview page.',
      pairs=[('Say what a tablet is made of.',
              'The tablet is made of one active substance and several excipients.'),
             ('Say what the binder is for.',
              'The binder is added so that the tablet does not crumble.'),
             ('Say what the coating is for.',
              'The coating is there to protect the core from moisture.'),
             ('Say what happens first in water.', 'The coating dissolves first.'),
             ('Say what happens next.', 'Then the core breaks down into granules.'),
             ('Say the main idea of this unit in one sentence.',
              'Most of a tablet is not medicine, and every part of it has a job.')]),
],

g_point='composition and purpose: is made of, is coated with, is added so that, is there to',
g_source='the composition sentences on the preview page',
g_rule=['Is made of names the parts. The tablet is made of one active substance and '
        'several excipients.',
        'Is coated with, is pressed from, is carried in: the passive keeps the tablet '
        'as the subject, because the tablet is what the sentence is about.',
        'So that + a clause gives the purpose with its own verb: the binder is added '
        'so that the tablet does not crumble.',
        'To + verb gives the purpose in short form: the coating is added to protect '
        'the core.',
        'Is there to is the spoken form: the filler is there to give the tablet a '
        'size. Use it when you explain, not when you write.'],
g_mnemonic_title='FOUR FRAMES THAT BUILD A TABLET',
g_mnemonic=[('is made of', 'names the parts', 'It is made of one substance and several '
             'excipients.', 'mortar'),
            ('is pressed / coated', 'keeps the tablet the subject',
             'The core is pressed from granules.', 'superimposed'),
            ('so that + clause', 'the purpose, with its own verb',
             'It is added so that the tablet holds.', 'send'),
            ('to + verb', 'the purpose, in short form',
             'It is coated to keep moisture out.', 'tick')],
g_mnemonic_cap='Name the parts, keep the subject, then give every part its purpose.',
g_mnemonic_note='If you only learn one of the four, learn so that. It carries every '
                'why in this book.',
g_fig=('TWO DESCRIPTIONS OF ONE TABLET', 'A LIST',
       ['It has a substance.', 'It has a filler.', 'There is a binder.',
        'Also a coating.'],
       'A COMPOSITION',
       ['It is made of one active substance and four excipients.',
        'The filler gives it a size a hand can manage.',
        'The binder is added so that the core does not crumble.',
        'The coating is there to keep moisture out and to help swallowing.'],
       'four parts, no jobs, no shape',
       'the same four parts, each with its purpose'),
g_fig_cap='The left column knows the ingredients. The right column understands the tablet.',
g_tasks=[
 dict(kind='gap', rubric='Write is made of, is pressed, so that or to.',
      example='The tablet is made of one active substance and several excipients.',
      pairs=[('The tablet ____________ one active substance and several excipients.', 'is made of'),
             ('The core ____________ from granules.', 'is pressed'),
             ('The binder is added ____________ the tablet does not crumble.', 'so that'),
             ('The coating is added ____________ protect the core.', 'to'),
             ('A filler is used ____________ give the tablet a workable size.', 'to'),
             ('The lubricant is added ____________ the tablet leaves the press cleanly.', 'so that')]),
 dict(kind='short', rubric='Join the part and the purpose in one sentence, with so that or to.',
      example='the binder / the tablet holds together  →  The binder is added so that '
              'the tablet holds together.',
      pairs=[('the binder / the tablet holds together',
              'The binder is added so that the tablet holds together.'),
             ('the coating / keep moisture out',
              'The coating is added to keep moisture out.'),
             ('the filler / the tablet is big enough to handle',
              'The filler is added so that the tablet is big enough to handle.'),
             ('the breaker / the tablet falls apart in water',
              'The breaker is added so that the tablet falls apart in water.'),
             ('the glidant / the powder flows',
              'The glidant is added so that the powder flows.'),
             ('the coating / help swallowing',
              'The coating is added to help swallowing.')]),
 dict(kind='short', rubric='Turn the spoken form into the written form.',
      example='The filler is there to give it a size.  →  The filler is added to give '
              'the tablet a workable size.',
      pairs=[('The filler is there to give it a size.',
              'The filler is added to give the tablet a workable size.'),
             ('The coating is there to keep water out.',
              'The coating is added to protect the core from moisture.'),
             ('The binder is there so it holds.',
              'The binder is added so that the tablet holds together.'),
             ('The breaker is there so it falls apart inside.',
              'The breaker is added so that the tablet breaks down in the stomach.'),
             ('The lubricant is there so nothing sticks.',
              'The lubricant is added so that the tablet does not stick to the press.'),
             ('It is mostly filler, really.',
              'The filler makes up the largest share of the weight.')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right word.',
      example='The tablet is made of one active substance. — correct',
      pairs=[('The tablet is made from granules so that protect the substance.', 'to'),
             ('The binder is added so that the tablet do not crumble.', 'does'),
             ('The core is press from granules.', 'pressed'),
             ('The coating is there for protect the core.', 'to'),
             ('The tablet is consisted of one substance and four excipients.', 'consists'),
             ('The breaker is added so that the tablet break down in water.', 'breaks')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do the task before you '
             'listen, then the task while you listen, then the task after. The transcripts '
             'are at the back of this book, but do not read them first.',
listening=[
 dict(title='Nine minutes into the first lecture', genre='lecture extract',
      what='a lecturer, taking one tablet apart for a first-year class',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('R', 'How much of a tablet is actually medicine?'),
                  ('L', 'Often less than a tenth, by weight.'),
                  ('L', 'Everything else is an excipient, and every excipient has a job.'),
                  ('L', 'The filler gives size. The binder holds. The breaker pulls apart.'),
                  ('L', 'The coating protects, and helps the tablet travel down.'),
                  ('L', 'Nothing in a good formulation is decoration.')],
      conv_note='A student’s question, then five moves of answer — the shape of a lecture paragraph.',
      conv_cap='The lecturer, and the six moves of her first explanation.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['A question the room can picture: how much is medicine?',
             'The surprising number: often less than a tenth.',
             'The rule: every excipient has a job.',
             'The four jobs, one sentence each.',
             'The closing line: nothing is decoration.'],
            note='Five moves. Listen for the question before the number.'),
      fig_cap='The shape of the explanation, before you hear it.',
      script=[('Dr Ricci', 'Hold a tablet in your mind. Any tablet. Now, a question: '
               'how much of it is medicine?'),
              ('Dr Ricci', 'Most of you are guessing too high. Often it is less than a '
               'tenth, by weight. Sometimes far less.'),
              ('Dr Ricci', 'A strong tablet may carry a few milligrams of active '
               'substance in a core of several hundred.'),
              ('Dr Ricci', 'So what is the rest? The rest is excipients, and here is '
               'the sentence I want you to keep: every excipient is there for a job.'),
              ('Dr Ricci', 'The filler first. A few milligrams of powder cannot be '
               'picked up, pressed or split. The filler gives the tablet a size that '
               'hands and machines can manage.'),
              ('Dr Ricci', 'The binder next. Pressed powder wants to be powder again. '
               'The binder is added so that the core holds together in the pack, in '
               'the pocket, in the week it waits in a bathroom cupboard.'),
              ('Dr Ricci', 'Then the breaker, and notice the fight inside it. The binder '
               'holds the tablet together; the breaker is added so that it falls '
               'apart. Both are right. The tablet must hold until it is swallowed, '
               'and break down once it is.'),
              ('Dr Ricci', 'A good formulation is a timed argument between those two.'),
              ('Dr Ricci', 'Last, the coating. A thin film, costing almost nothing. It '
               'keeps moisture out, it hides a bitter taste, and it helps the tablet '
               'travel down. It dissolves first, before anything else happens.'),
              ('Dr Ricci', 'So: filler for size, binder to hold, breaker to release, '
               'coating to protect. Nothing in a good formulation is decoration.'),
              ('Dr Ricci', 'Next week we follow the tablet into the body. This week, '
               'in the laboratory, you will press a batch with too little binder, and '
               'you will watch it crumble. I want you to see the job missing.'),
              ('Dr Ricci', 'One more sentence before you go. When a patient asks you, '
               'years from now, why the tablet is so big when the dose is so small, '
               'you will have the answer ready: most of a tablet is not medicine, and '
               'every part of it has a job.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what you expect a lecturer to do first.',
          how='You have not heard it yet. Guess from the figure, then listen and find out.',
          example='A lecture starts with   a) a list   b) a question   c) a warning.   Answer: b',
          bank=['the question', 'the number', 'the rule', 'the four jobs'],
          bank_head='The four moves to listen for',
          pics=['speech', 'pill', 'mortar', 'tick'],
          pairs=[('The lecture opens with   a) a definition   b) a question   c) a story', 'b'),
                 ('The share of medicine in the tablet is   a) most of it   b) about half   c) often less than a tenth', 'c'),
                 ('The binder and the breaker are   a) the same job   b) opposite jobs, both right   c) both decoration', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Every excipient is there for a job.',
               pairs=[('Often it is less than a ____________, by weight.', 'tenth'),
                      ('Every excipient is there for a ____________.', 'job'),
                      ('The filler gives the tablet a ____________ that hands can manage.', 'size'),
                      ('The binder is added so that the core ____________ together.', 'holds'),
                      ('A good formulation is a timed ____________ between those two.', 'argument'),
                      ('The coating ____________ first, before anything else happens.', 'dissolves')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does the filler give?  (a workable size)',
               pairs=[('What does the filler give?', 'a workable size'),
                      ('Why is the binder added?', 'so that the core holds together'),
                      ('What is the fight inside the formulation?', 'the binder holds, the breaker pulls apart'),
                      ('What are the coating’s three jobs?', 'keep moisture out, hide taste, help swallowing'),
                      ('What will the class press in the laboratory?', 'a batch with too little binder')])),
 dict(title='The batch that crumbled', genre='laboratory exchange',
      what='a student and the teaching pharmacist, over a failed batch',
      speakers=['Lina Petrova', 'Petra Horakova'],
      conv_lines=[('L', 'My whole batch is crumbling. The edges fall off in my hand.'),
                  ('R', 'Good. That is the batch you were meant to make.'),
                  ('L', 'Meant to? The formulation sheet was wrong?'),
                  ('R', 'The sheet was short of binder, on purpose.'),
                  ('L', 'So the tablet had nothing to hold it together.'),
                  ('R', 'Now say that sentence with the grammar of this week.')],
      conv_cap='The student and the teaching pharmacist, at the bench.',
      fig=F.contrast('TWO BATCHES, SIDE BY SIDE',
            'BATCH A', ['Holds its edges.', 'Survives the drop test.',
                        'Breaks down in water in minutes.'],
            'BATCH B', ['Crumbles at the edges.', 'Fails the drop test.',
                        'Was pressed from the same powder, minus one excipient.'],
            'the formulation as written', 'the formulation with the binder cut'),
      fig_cap='Two batches from one afternoon. One ingredient explains the difference.',
      script=[('Lina', 'Petra, can you look at this? My whole batch is crumbling.'),
              ('Petra', 'Show me.'),
              ('Lina', 'The edges fall off in my hand. The faces turn to powder. Batch '
               'A, from this morning, is fine, and I pressed both the same way.'),
              ('Petra', 'Good. That is the batch you were meant to make.'),
              ('Lina', 'Meant to? Was the formulation sheet wrong?'),
              ('Petra', 'Not wrong. Short. Look at the two sheets side by side and '
               'tell me what Batch B is missing.'),
              ('Lina', 'The filler is the same. The lubricant is the same. The '
               'binder — the binder is a fifth of what Batch A had.'),
              ('Petra', 'So what did the tablet not have?'),
              ('Lina', 'It had nothing to hold it together. The powder was pressed, '
               'but pressing is not holding.'),
              ('Petra', 'Now say that as a composition sentence. The grammar of this '
               'week.'),
              ('Lina', 'The binder is added so that the core holds together. Batch B '
               'was pressed with too little binder, so the core crumbles.'),
              ('Petra', 'Good. And if I asked you to fix Batch B without touching '
               'the binder?'),
              ('Lina', 'Press harder?'),
              ('Petra', 'Everyone says that. Press harder, and the tablet may hold — '
               'and then fail the other test. Which one?'),
              ('Lina', 'The water test. A tablet pressed too hard can be slow to '
               'break down.'),
              ('Petra', 'So the fix on the press steals from the job in the stomach. '
               'That is the lesson of the afternoon: the formulation is a balance, '
               'not a list.'),
              ('Lina', 'The binder holds it, the breaker pulls it apart, and the '
               'press sits between them.'),
              ('Petra', 'Write that in your laboratory notebook, exactly that way. '
               'And keep three tablets from Batch B in a bag.'),
              ('Lina', 'Why keep the failures?'),
              ('Petra', 'Because next week you will test both batches in water, and '
               'the failure will teach you more than the success. Label the bag: '
               'Batch B, low binder, kept for the water test.'),
              ('Lina', 'Batch B, low binder. Labelled.'),
              ('Petra', 'One more sentence for the notebook: what is the filler for?'),
              ('Lina', 'The filler is added so that the tablet has a size a hand can '
               'manage. Mine managed that much, at least.'),
              ('Petra', 'It did. Tomorrow we give it something to hold it together.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what you expect from a failed batch.',
          how='Look at the two-batch figure. Decide, then listen.',
          example='A crumbling tablet is short of   a) filler   b) binder   c) coating.   Answer: b',
          bank=['the edges', 'the two sheets', 'the press', 'the water test'],
          bank_head='The four things this recording turns on',
          pics=['pill', 'mortar', 'send', 'tick'],
          pairs=[('The batch was short of binder   a) by mistake   b) on purpose   c) nobody knows', 'b'),
                 ('Pressing harder   a) fixes everything   b) can slow the breakdown in water   c) is impossible', 'b'),
                 ('The failed tablets are   a) thrown away   b) kept for the water test   c) swallowed', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='My whole batch is crumbling.',
               pairs=[('My whole batch is ____________.', 'crumbling'),
                      ('The binder is a ____________ of what Batch A had.', 'fifth'),
                      ('Pressing is not ____________.', 'holding'),
                      ('A tablet pressed too hard can be slow to break ____________.', 'down'),
                      ('The formulation is a ____________, not a list.', 'balance'),
                      ('Label the bag: Batch B, low ____________.', 'binder')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What was cut from Batch B?  (most of the binder)',
               pairs=[('What was cut from Batch B?', 'most of the binder'),
                      ('Why was the sheet short on purpose?', 'so the class sees the job missing'),
                      ('What is wrong with pressing harder?', 'the tablet can be slow to break down'),
                      ('What goes on the bag label?', 'Batch B, low binder, kept for the water test'),
                      ('What is the lesson of the afternoon?', 'the formulation is a balance, not a list')])),
 dict(title='Two students, one ingredient list', genre='study conversation',
      what='two students revising with a real pack in their hands',
      speakers=['Marcus Oyelaran', 'Lina Petrova'],
      conv_lines=[('L', 'Test me. Read the list and I name each job.'),
                  ('R', 'First line of the small print, after the active substance.'),
                  ('L', 'That will be the filler. The largest share comes first.'),
                  ('R', 'Then something to hold it, something to break it.'),
                  ('L', 'Binder, breaker, and the film coat at the end.'),
                  ('R', 'And if a word means nothing to you?'),
                  ],
      conv_cap='Two students, one pack, the night before the test.',
      fig=F.form_annotated('THE SMALL PRINT, SORTED BY JOB', 'ON THE PACK',
            [('Active substance', 'named first, with its amount in milligrams'),
             ('The largest excipient', 'usually the filler'),
             ('The holders and breakers', 'binder and breaker, in the middle of the list'),
             ('The last names', 'lubricant and the film coat'),
             ('Unknown words', 'sorted by position and job, not guessed at')],
            callouts=[(0, 'the only line with an amount'),
                      (4, 'the rule for every strange word')]),
      fig_cap='How a student reads small print: by job and position, not by memory.',
      script=[('Marcus', 'Test me. Read the list on the pack and I name each job.'),
              ('Lina', 'All right. The top line says the active substance, and the '
               'strength: two hundred milligrams in each tablet.'),
              ('Marcus', 'The only line with an amount. Everything after it is '
               'excipients.'),
              ('Lina', 'First of the small print: a sugar-like powder I cannot '
               'pronounce.'),
              ('Marcus', 'Position tells me the job. First after the substance '
               'usually means the largest share, and the largest share is the '
               'filler.'),
              ('Lina', 'Second: a starchy name.'),
              ('Marcus', 'Could be the binder, could be the breaker. The starch '
               'family does both jobs, which is annoying of it.'),
              ('Lina', 'So what do you write in the test?'),
              ('Marcus', 'I write the job with its evidence: it is added either so '
               'that the core holds, or so that it breaks down — and I say which '
               'test would tell me. The water test shows the breaker working.'),
              ('Lina', 'Third name: something ending in stearate.'),
              ('Marcus', 'Near the end of a list, in a tiny amount: the lubricant. '
               'It is added so that the tablet leaves the press cleanly.'),
              ('Lina', 'And the last line: the film coat, with its colour.'),
              ('Marcus', 'The coating. Added to keep moisture out, to cover the '
               'taste, and to help it travel down.'),
              ('Lina', 'Now the hard question. Why does the patient leaflet list '
               'all of this at all?'),
              ('Marcus', 'Because a patient can be unable to take one of them. Some '
               'people cannot take certain sugars. The list is not decoration '
               'either; it is there so that the one person who needs it can find it.'),
              ('Lina', 'Good. Last question, from last week’s lecture. The dose is '
               'small. Why is the tablet big?'),
              ('Marcus', 'Because most of a tablet is not medicine, and every part '
               'of it has a job. Filler for size, binder to hold, breaker to '
               'release, coating to protect.'),
              ('Lina', 'Word for word. You are ready.'),
              ('Marcus', 'One more time through the list, then I test you on the '
               'jobs backwards.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose how a student should read a strange word.',
          how='Three strategies are real. One is a trap. Decide, then listen.',
          example='An unknown word on a list is   a) skipped   b) guessed   c) sorted by '
                  'position and job.   Answer: c',
          bank=['the amount', 'the position', 'the job', 'the evidence'],
          bank_head='The four tools these students use',
          pics=['pill', 'form', 'speech', 'tick'],
          pairs=[('The active substance line is the only one with   a) a colour   b) an amount   c) a job', 'b'),
                 ('First of the small print usually means   a) the filler   b) the coating   c) the breaker', 'a'),
                 ('A starchy name can be   a) only a binder   b) binder or breaker   c) only a coating', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Position tells me the job.',
               pairs=[('The top line says the active substance, and the ____________.', 'strength'),
                      ('____________ tells me the job.', 'Position'),
                      ('The starch family does ____________ jobs.', 'both'),
                      ('The water test shows the ____________ working.', 'breaker'),
                      ('Near the end of a list, in a tiny amount: the ____________.', 'lubricant'),
                      ('The list is there so that the one person who needs it can ____________ it.', 'find')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the only line with an amount?  (the active substance)',
               pairs=[('What is the only line with an amount?', 'the active substance'),
                      ('What does first position in the small print suggest?', 'the filler'),
                      ('What does Marcus write when a word could be two jobs?', 'the job with its evidence'),
                      ('Why does the leaflet list every excipient?', 'so the person who needs it can find it'),
                      ('What are the four jobs, in Marcus’s order?', 'size, hold, release, protect')])),
],

speaking=[
 dict(title='The tablet, part by part', genre='scripted model',
      rubric='Take one tablet apart in six sentences, each part with its job.',
      how='Work in pairs. Read the model twice. Then close the book and say it again, '
          'keeping every part with its purpose in the same breath.',
      model=[('You', 'This tablet is made of one active substance and four excipients.'),
             ('You', 'The active substance is the smallest share by weight.'),
             ('You', 'The filler gives the tablet a size a hand can manage.'),
             ('You', 'The binder is added so that the core holds together.'),
             ('You', 'The breaker is added so that the core falls apart in water.'),
             ('You', 'The coating keeps moisture out, and it dissolves first.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'This tablet is made of one active substance and four excipients.'),
                  ('R', 'Which part is the medicine?'),
                  ('L', 'The smallest share by weight.'),
                  ('R', 'Then give each of the others its job.')],
      frame=[['Change this', 'To this'],
             ['four excipients', 'five excipients, adding the lubricant'],
             ['a size a hand can manage', 'a size a machine can press'],
             ['falls apart in water', 'breaks down in the stomach'],
             ['keeps moisture out', 'hides the taste']],
      fig=F.phrase_box('THE SIX SENTENCES', [
          ('Open with the whole', ['It is made of one active substance and … excipients.']),
          ('Place the medicine', ['The active substance is the smallest share.']),
          ('Give the jobs', ['The filler gives …', 'The binder is added so that …',
                             'The breaker is added so that …']),
          ('Close with the skin', ['The coating … and it dissolves first.'])]),
      fig_cap='Six sentences. A whole tablet, in under a minute.',
      checklist=['you opened with is made of and the count of parts',
                 'every excipient got its job in the same sentence',
                 'you used so that at least twice',
                 'the coating came last, with dissolves first']),
 dict(title='Explaining it to a patient', genre='register shift',
      rubric='Say the same composition to a worried person with no science, without one technical term.',
      how='Your partner is a patient who asks: why is this tablet so big when my dose '
          'is so small? Explain in plain words. Then your partner repeats back what '
          'they understood, and you check what survived. Then run it once more, in your own words, about a medicine people often ask about in your own country.',
      model=[('Patient', 'Why is the tablet so big? The doctor said my dose is tiny.'),
             ('You', 'Most of the tablet is not the medicine.'),
             ('You', 'The medicine is a very small amount of powder.'),
             ('You', 'The rest gives it a size you can pick up, holds it together, '
              'and helps it break up inside you.'),
             ('You', 'The thin coat on the outside protects it, and makes it easier '
              'to swallow.'),
             ('Patient', 'So the big tablet is mostly packaging that works?')],
      frame=[['Change this', 'To this'],
             ['so big', 'a different colour from last month'],
             ['helps it break up inside you', 'lets it out slowly'],
             ['easier to swallow', 'kinder on the taste'],
             ['packaging that works', 'your own closing picture']],
      fig=F.contrast('THE SAME FACT, TWO REGISTERS',
            'TO A MARKER', ['The binder is added so that the core holds together.',
                            'The coating protects the core from moisture.',
                            'The active substance is the smallest share by weight.'],
            'TO A PATIENT', ['Part of it just holds the tablet together.',
                             'The thin coat keeps it dry and easy to swallow.',
                             'The medicine itself is a tiny part of what you hold.'],
            'exact, for someone who must mark it', 'plain, for someone who must trust it'),
      fig_cap='Same tablet, two listeners. The knowledge is one thing; the words change.',
      checklist=['no technical term crossed the counter',
                 'every plain sentence stayed true to the science',
                 'you answered the question that was asked, size, not a different one',
                 'your partner could repeat the idea back correctly']),
 dict(title='Defending a formulation', genre='role-play with a task',
      rubric='Answer three doubting questions about why the excipients are there at all.',
      how='Student A defends the tablet. Student B asks the three questions on the '
          'card, hard versions welcome. Then swap. The third time, invent a fourth '
          'question in your own words and spring it.',
      model=[('Partner', 'Why not press the pure substance and keep it small?'),
             ('You', 'A few milligrams cannot be picked up or pressed. The filler is '
              'added so that the tablet has a workable size.'),
             ('Partner', 'Why add a binder and a breaker? They fight each other.'),
             ('You', 'They do, and both are right. The tablet must hold until it is '
              'swallowed and break down once it is. The formulation times that '
              'argument.'),
             ('Partner', 'And the coating is just for looks, surely.'),
             ('You', 'It keeps moisture out, covers the taste and helps swallowing. '
              'It earns its place.')],
      conv=['Marcus Oyelaran', 'Dr Sofia Ricci'],
      conv_lines=[('L', 'Why not press the pure substance and keep it small?'),
                  ('R', 'A few milligrams cannot be picked up or pressed.'),
                  ('L', 'Why add a binder and a breaker together?'),
                  ('R', 'The tablet must hold until it is swallowed, and break down once it is.')],
      conv_cap='The defence, with the lecturer asking the questions.',
      cards=[dict(who='Question card 1', brief='Ask why the tablet is not pure medicine; '
                  'why it is so large; whether the extra material can be left out.'),
             dict(who='Question card 2', brief='Ask why two excipients fight each other; '
                  'what happens with too little binder; what happens pressed too hard.')],
      fig=F.step_sequence('THE DEFENCE, IN ORDER',
            ['Hear the question out, whole.',
             'Give the job: it is added so that …',
             'Give the evidence: the batch that crumbled, the water test.',
             'Close with the rule: nothing in a good formulation is decoration.'],
            stop_points=[3],
            note='The marked step is the one that wins: a job without evidence is '
                 'only a claim.'),
      fig_cap='Four moves against somebody who doubts it. The evidence is the move that lands.',
      checklist=['every answer named a job with so that or to',
                 'at least one answer carried evidence: a batch, a test',
                 'you agreed with what is true in the question before answering it',
                 'you closed with the rule, not with a weak ending']),
],

reading=[
 dict(title='The tablet, part by part', genre='textbook extract',
      fig=F.step_sequence('FROM POWDER TO TABLET',
            ['The active substance is weighed: often milligrams in a core of hundreds.',
             'The filler is blended in, and the powder becomes handleable.',
             'The binder joins, wet or dry, and granules are formed.',
             'The breaker and the lubricant go in late, each in a small share.',
             'The press squeezes granules into cores; the film coat goes on last.'],
            note='Five stages. The order is part of the chemistry: late additions are '
                 'late for a reason.'),
      fig_cap='The tablet’s own biography, from weighed powder to coated core.',
      pre=dict(rubric='Look at the stages. Find two things before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which ingredients join late, and in small shares?',
                      'What happens after the press?']),
      text=[
       'Take a tablet from its pack and look at it with a first-year’s eyes. It is '
       'smooth, it has a colour, it may carry a line down the middle. It looks like '
       'a single solid thing, the way a stone looks solid. It is nothing of the '
       'kind. A tablet is a small, carefully timed machine, and this unit takes '
       'it apart.',
       'Begin with the only part the patient came for: the active substance. This '
       'is the chemical that does the medical work, and it is usually the smallest '
       'part of what you are holding. A strong tablet may carry a few milligrams of '
       'active substance in a core that weighs several hundred. Ask a room of new '
       'students how much of a tablet is medicine and almost everyone guesses too '
       'high. The true answer, often less than a tenth by weight, is the first '
       'surprise of pharmaceutics.',
       'Everything else in the tablet is an excipient. The word simply means an '
       'ingredient that is not the active substance, and the family is large. But '
       'one rule holds across all of it, and it is the rule this unit asks you to '
       'keep: every excipient is there for a named job. Nothing in a good '
       'formulation is decoration.',
       'The filler has the plainest job and the largest share. A few milligrams of '
       'pure substance cannot be picked up by a hand, pressed by a machine, or '
       'split by a patient. The filler is added so that the tablet has a size that '
       'the world can work with. On many ingredient lists the filler stands first '
       'among the excipients, because the list runs roughly by amount, and the '
       'filler usually makes up the largest share.',
       'The binder holds the story together, in the most literal way available. '
       'Pressed powder wants to be powder again: it crumbles at the edges, it '
       'powders at the faces, it does not survive a pocket or a pill box. The '
       'binder is added so that the pressed core holds together from the press to '
       'the patient. A batch made with too little binder fails in the hand, and '
       'every pharmacy student should press one such batch on purpose, to see the '
       'job missing.',
       'Now the fight inside the tablet that makes formulation interesting. The breaker — '
       'this book’s plain name for the excipient a label calls a disintegrant — is '
       'added so that the tablet falls apart. It swells when it meets water, and it '
       'pulls the core into granules in the stomach. So one excipient holds the '
       'tablet together while another stands ready to tear it apart, and both are '
       'right. The tablet must hold until it is swallowed, and it must break down '
       'once it is. A good formulation is a timed argument between the binder and '
       'the breaker, and the timing is the whole art.',
       'Two small names finish the core. The glidant helps the powder flow through '
       'the machine, and the lubricant stops the finished tablet sticking to the '
       'press. Both appear near the end of the ingredient list, because both are '
       'present in very small shares. Their jobs are small and entirely '
       'necessary: a batch that sticks to the press is a morning lost.',
       'Around the finished core goes the coating: a film so thin that it is '
       'measured in micrometres, with three jobs of its own. It protects the core '
       'from moisture, which is the quiet problem for most tablets. It covers a '
       'bitter taste for the seconds the tablet is in the mouth. And it helps the '
       'tablet travel down, which patients notice more than anything else about it. '
       'The coating dissolves first, before the breaker can begin; even the order '
       'of events is designed.',
       'Hold the tablet again, knowing all this. The medicine is a small passenger '
       'in a vehicle built around it: a filler for size, a binder to hold, a '
       'breaker to release, a coating to protect. When a patient one day asks you '
       'why the tablet is so big when the dose is so small, the answer of this '
       'whole unit fits in one sentence: most of a tablet is not medicine, and '
       'every part of it has a job.'],
      source=('Introductory pharmaceutics texts open with the tablet and its excipients.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a number or a few words.',
               example='How much of a tablet is medicine, often?  (less than a tenth)',
               pairs=[('How much of a tablet is medicine, often?', 'less than a tenth by weight'),
                      ('What does the word excipient mean?', 'an ingredient that is not the active substance'),
                      ('Why does the filler often stand first in the small print?', 'the list runs roughly by amount'),
                      ('What does the breaker do when it meets water?', 'swells and pulls the core apart'),
                      ('Which two names appear near the end of the list?', 'the glidant and the lubricant'),
                      ('What dissolves first?', 'the coating')])},
      post=dict(kind='short', rubric='Why is it designed this way? Answer in a few words.',
               example='Why is a filler needed at all?  (milligrams cannot be handled or pressed)',
               pairs=[('Why is a filler needed at all?',
                       'a few milligrams cannot be handled, pressed or split'),
                      ('Why are the binder and the breaker both right?',
                       'the tablet must hold until swallowed, then break down'),
                      ('Why should a student press a bad batch on purpose?',
                       'to see the job missing'),
                      ('Why does the coating dissolve first?',
                       'so the breaker can then do its work')])),
 dict(title='The small print of one pack', genre='annotated record',
      fig=F.form_annotated('ONE INGREDIENT LIST, SORTED BY JOB', 'ON THE PACK',
            [('Line 1', 'the active substance, 200 mg — the only line with an amount'),
             ('Line 2', 'a sugar-like powder — first of the small print: the filler'),
             ('Line 3', 'a starchy name — binder or breaker; the water test decides'),
             ('Line 4', 'a name ending in stearate, tiny share — the lubricant'),
             ('Line 5', 'the film coat, with its colour — the coating'),
             ('The rule', 'sort a strange word by position and job; never guess')],
            callouts=[(0, 'the strength lives here, in milligrams'),
                      (5, 'the rule that replaces memorising')]),
      fig_cap='One real list, read the way this unit reads everything: by job.',
      pre=dict(rubric='Look at the list. Find three things.',
               how='Twenty seconds. You will read about them next.',
               items=['the only line with an amount', 'the first of the small print',
                      'what to do with a strange word']),
      text=[
       'Every pack carries two lists, and new students mix them up. The first list '
       'is short and loud: the name of the medicine and its strength, printed large '
       'on the front. The second list is long and quiet: the ingredients, in small '
       'print on the side or deep in the leaflet. This reading is about the quiet '
       'list, because the quiet list is where the formulation shows itself.',
       'Start at the top. The active substance is named first, and it is the only '
       'ingredient that comes with an amount: two hundred milligrams in each '
       'tablet, the pack says, and it means the active substance alone. The tablet '
       'itself weighs far more. Nobody prints the weight of the filler, because no '
       'patient doses themselves on filler; the amount that matters medically is '
       'the strength, and the strength belongs to the active substance only.',
       'Then the small print begins, and here is the habit that separates a reader '
       'from a memoriser: the list runs roughly by amount, from the largest share '
       'to the smallest. That single fact turns position into information. The '
       'first excipient named is usually the filler, because the filler usually '
       'makes up the largest share. The names near the end are present in tiny '
       'amounts: the lubricant almost always lives there, and the film coat is '
       'commonly listed last of all, with its colour.',
       'The middle of the list is harder, and honest about it. A starchy name in '
       'the middle could be the binder and could be the breaker, because the '
       'starch family does both jobs. A student who writes "binder" from memory is '
       'guessing. A student who writes "added either so that the core holds or so '
       'that it breaks down in water — the water test would show which" is '
       'reading like a professional: naming the job, admitting the doubt, and '
       'naming the test that would settle it.',
       'Why does the leaflet carry the quiet list at all? Not for decoration, and '
       'not for students. Some patients cannot take certain sugars; some react to '
       'a particular colour; some must avoid an ingredient for reasons of belief '
       'or of allergy. For each of those readers, one line of small print is the '
       'most important sentence on the pack. The list is there so that the one '
       'person who needs it can find it.',
       'Two warnings close this reading. First, the same active substance can '
       'arrive in different formulations: two packs, same medicine, different '
       'fillers and coats. A patient who says the new tablets feel different may '
       'be perfectly right, even when the strength is the same, and the '
       'difference belongs in the quiet list. Second, never read a trade name as '
       'information about contents. Names are marketing; the list is the law. A '
       'professional reads the list.',
       'One worked example, from start to finish. The pack in front of Marcus '
       'and Lina says two hundred milligrams on the front. The quiet list has '
       'five lines. The first is a sugar-like powder: first position, largest '
       'share, almost certainly the filler. The second is a starchy name: '
       'middle position, two possible jobs, doubt written down with the water '
       'test beside it. The third ends in stearate: tiny share, near the end, '
       'the lubricant. The fourth and fifth are the film coat and its colour. '
       'Five lines, five decisions, and only one of them needed to stay open. '
       'That is what reading by job looks like when it is done at speed. The habit takes a week to learn and then lasts a working lifetime, because every pack in every pharmacy is organised this way.',
       'Practise on one real pack this week. Cover the front, read only the small '
       'print, and sort every name you meet: by position, by share, by job. Where '
       'you cannot decide, write the doubt down with the test that would settle '
       'it. That sentence — the job, the doubt, the test — is worth more marks, '
       'and more trust, than a confident guess has ever been worth.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Which line carries an amount?  (the active substance)',
               pairs=[('Which line carries an amount?', 'the active substance'),
                      ('What order does the small print roughly follow?', 'largest share to smallest'),
                      ('Where does the lubricant almost always live?', 'near the end of the list'),
                      ('What can a starchy name in the middle be?', 'binder or breaker'),
                      ('Who is the quiet list really for?', 'the one person who needs it'),
                      ('What settles the binder-or-breaker doubt?', 'the water test')])},
      post=dict(kind='short', rubric='What is wrong? Write the professional version.',
               example='“It says starch, so it is the binder.”  (It is added either to hold or '
                       'to break the core; the water test would show which.)',
               pairs=[('“It says starch, so it is the binder.”',
                       'added either to hold or to break down; the water test decides'),
                      ('“The tablet weighs 200 milligrams; the pack says so.”',
                       'the 200 mg is the active substance alone, not the tablet'),
                      ('“The new tablets are the same; the strength is the same.”',
                       'same substance, possibly different formulation; check the list'),
                      ('“The brand name tells me what is in it.”',
                       'names are marketing; the ingredient list is the information')])),
 dict(title='Why the quiet ingredients are regulated too', genre='professional guidance',
      fig=F.mini_table('WHAT CAN GO WRONG, AND WHICH JOB FAILED',
            ['What is seen', 'Which job failed', 'Where it was decided'],
            [['the tablet crumbles in the pack', 'the binder', 'the formulation'],
             ['the tablet passes through whole', 'the breaker', 'the formulation'],
             ['the batch sticks to the press', 'the lubricant', 'the formulation'],
             ['the tablet softens in a humid month', 'the coating', 'the formulation'],
             ['two batches behave differently', 'consistency', 'the making, batch by batch']],
            highlight=[4]),
      fig_cap='Five failures a patient or a pharmacist might meet. None of them is the '
              'active substance’s fault.',
      pre=dict(rubric='Answer from your own experience as a patient.',
               how='One minute with your partner, in your own words. Then compare what you say with the rules of your own country.',
               items=['Have you ever noticed two versions of one medicine behaving or '
                      'looking differently?',
                      'Who do you think checks the ingredients that are not the medicine?']),
      text=[
       'A new student, hearing that most of a tablet is not medicine, often draws a '
       'comfortable conclusion: the medicine is the serious part, and the rest is '
       'packaging. This reading exists to remove that easy thought. The quiet '
       'ingredients are regulated, tested and specified with the same seriousness '
       'as the active substance, and the reasons are practical ones.',
       'Consider what the excipients control. Whether the tablet survives the '
       'journey from press to patient: the binder. Whether it releases the '
       'medicine at all: the breaker. Whether this month’s batch behaves like '
       'last month’s: every ingredient at once, held to the same recipe. A tablet '
       'that passes through a patient whole has delivered a dose of exactly '
       'nothing, and the failure was not in the medicine. It was in the '
       'formulation, among the parts a careless reader calls packaging.',
       'For this reason, the recipe of a licensed medicine is fixed. The '
       'formulation that was tested is the formulation that is sold: the same '
       'ingredients, in the same amounts, made the same way, batch after batch. A '
       'maker who wants to change a filler or a coat does not simply do it; the '
       'change is applied for, assessed and recorded, because a change in the '
       'quiet list can change how fast the active substance is released, and '
       'release is the whole point of the machine.',
       'Each ingredient also arrives with its own standard. The filler in a '
       'medicine is not the same grade as a similar powder in a food factory: it '
       'is bought against a specification, tested when it arrives, and traced to its '
       'batch. When a fault is found years later, the records can say which '
       'delivery of which powder went into which tablets. Students meet this idea '
       'later as good manufacturing practice; what matters this week is simpler. '
       'The quiet ingredients have paperwork because they have power.',
       'What follows for the two people this book trains? For the future '
       'pharmacist at a counter: take the patient seriously who says the new pack '
       'behaves differently. Same strength does not mean same formulation. The '
       'difference may be real, it may matter, and the quiet list is where to '
       'look first. Dismissing it as imagination is bad science as well as bad '
       'manners.',
       'For the student at the bench: respect the afternoon exercises. Pressing a '
       'batch with too little binder, watching a tablet refuse to break down in '
       'the water bath, writing down which batch stuck to the press — these are not '
       'children’s versions of pharmacy. They are the real failures the '
       'regulations exist to prevent, met safely and early, at the cost of one '
       'lost batch instead of one lost recall.',
       'One more reason to respect the quiet list: it is where problems '
       'are traced when they appear. When a batch behaves strangely — tablets '
       'that soften, a colour that changes, a smell that was never there before '
       '— the question is almost never about the active substance, which was '
       'measured to the milligram. The question is which ingredient changed, '
       'and the records answer it: which delivery of which powder, tested on '
       'which day, went into which batch. A student who learns to think this '
       'way early — the behaviour first, then the job that failed, then the '
       'record that names the cause — is already thinking like the '
       'professional the course is building. Write the chain in your notebook as '
       'three words in a row: behaviour, job, record. Those three '
       'words are the whole method of this reading. They will carry you through '
       'every quality question this book asks later, and through a fair number of '
       'the questions a working pharmacy will ask you after it.',
       'How excipients are listed, which may be used, and what a maker must do '
       'to change one are set by each country’s medicines rules, and the details '
       'differ. The habits this reading asks for are portable everywhere: read '
       'the quiet list, respect the quiet ingredients, and when something '
       'behaves differently, believe the behaviour and look for the job that '
       'failed.'],
      source=('Excipients of licensed medicines are specified and controlled.',
              'General regulatory principle, stated without national detail, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What has a tablet delivered if it passes through whole?  (nothing)',
               pairs=[('What has a tablet delivered if it passes through whole?', 'a dose of exactly nothing'),
                      ('What is fixed once a medicine is licensed?', 'the formulation, its recipe'),
                      ('What must a maker do to change a filler?', 'apply, be assessed, record the change'),
                      ('Why do quiet ingredients have paperwork?', 'because they have power'),
                      ('What should a pharmacist do when a patient says the new pack differs?', 'take it seriously; check the quiet list'),
                      ('Who sets the detailed rules?', 'each country’s medicines rules')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in ten words or fewer.',
          how='Then say which of the five you found most surprising, and why.',
          example='The excipients are tested like the active substance.  —  true',
          bank=['the formulation is fixed', 'excipients have standards', 'release is the point',
                'same strength, maybe different recipe', 'rules differ by country'],
          bank_head='What the reading said, in five lines',
          pics=['pill', 'form', 'tick', 'speech'],
          pairs=[('The excipients are packaging and are not regulated.',
                  'false — they are specified and controlled'),
                 ('A licensed medicine’s recipe is fixed.', 'true'),
                 ('A maker may quietly swap one filler for another.',
                  'false — the change is applied for and recorded'),
                 ('Same strength always means the same formulation.',
                  'false — the quiet list can differ'),
                 ('The listing rules are the same in every country.',
                  'false — each country sets its own')])),
],

writing=[
 dict(title='The composition paragraph', genre='examination paragraph',
      rubric='Write one paragraph: what this tablet is made of, each part with its job.',
      how='Use the model’s shape: the whole, the medicine, the jobs, the skin. Write '
          'about the tablet from the warm-up table.',
      fig=F.form_annotated('THE PARAGRAPH, AS A MARKER READS IT', 'FOUR MOVES',
            [('The whole', 'is made of: one substance, the count of excipients'),
             ('The medicine', 'the smallest share, with its milligrams if known'),
             ('The jobs', 'each excipient with so that or to, one sentence each'),
             ('The skin', 'the coating last, with dissolves first')],
            callouts=[(2, 'the marks live here: part + purpose, same sentence'),
                      (3, 'the order of events is part of the answer')]),
      fig_cap='Four moves. A marker ticks each job as it lands.',
      model=['The tablet is made of one active substance and four excipients. The '
             'active substance is the smallest share by weight. The filler is added '
             'so that the tablet has a size a hand can manage, and the binder so '
             'that the pressed core holds together. The breaker is added so that '
             'the core falls apart in water. Around the core, a film coating keeps '
             'moisture out and helps swallowing; it dissolves first, before the '
             'breaker begins.'],
      scaffold=['The whole, with is made of', 'The medicine, placed by share',
                'Each excipient, with its purpose', 'The coating, and the order of events'],
      checklist=['you opened with is made of and a count',
                 'every part carried its purpose in the same sentence',
                 'you used so that at least twice and to at least once',
                 'the last sentence put the events in order']),
 dict(title='The laboratory label and its note', genre='laboratory record',
      rubric='Write the label for the failed batch, and the two-sentence note under it.',
      how='Use the facts of listening 2: Batch B, binder cut to a fifth, kept for the '
          'water test. The note says what was changed and what was seen.',
      fig=F.form_annotated('A LABEL A STRANGER CAN USE', 'BATCH B',
            [('Batch', 'B, pressed Tuesday 10 March'),
             ('Formulation', 'as sheet, binder at one fifth'),
             ('Seen', 'crumbles at edges; fails the drop test'),
             ('Kept for', 'the water test, next week'),
             ('By', 'L. Petrova')],
            callouts=[(1, 'what was changed, exactly'),
                      (2, 'what was seen, not what was felt')]),
      fig_cap='Five lines. A colleague who was not there can carry on the work.',
      model=['Batch B, pressed Tuesday 10 March. Formulation as sheet, binder at one '
             'fifth. Seen: crumbles at the edges; fails the drop test. Kept for the '
             'water test next week. L. Petrova.',
             'Note: the binder was reduced on purpose, so the core has too little '
             'holding it together. We expect Batch B to break down faster than '
             'Batch A in water; the test will show whether the loss of holding '
             'also changed the timing.'],
      scaffold=['The label: batch, change, what was seen, kept for, who',
                'The note: what was changed and why', 'The note: what the test should show'],
      checklist=['the label says exactly what was changed',
                 '"seen" carries observations, not feelings',
                 'the note predicts something the test can check',
                 'a stranger could continue the work from your lines']),
 dict(title='The answer to the patient, in writing', genre='plain-language explanation',
      rubric='Write five plain sentences answering: why is the tablet big when the dose '
             'is small?',
      how='No technical terms at all. Every sentence must stay true to the science. '
          'Imagine the reader is a worried adult who never studied chemistry.',
      fig=F.contrast('ONE QUESTION, TWO WRITTEN ANSWERS',
            'THE TEXTBOOK', ['The active substance is the smallest share by weight.',
                             'Excipients provide bulk, cohesion and protection.',
                             'The coating dissolves before disintegration begins.'],
            'THE PATIENT PAGE', ['The medicine itself is a tiny amount of powder.',
                                 'The rest gives it a size you can handle and holds it together.',
                                 'A thin coat keeps it dry and makes it easy to swallow.'],
            'true, and closed to outsiders', 'the same truth, open to everyone'),
      fig_cap='Both columns are correct. Only one of them helps the person who asked.',
      model=['The medicine in your tablet is a very small amount of powder.',
             'On its own it would be too small to pick up or to split.',
             'So the tablet is mostly a safe material that gives it an easy size.',
             'Other parts hold it together in the pack, and help it break up inside '
             'you so the medicine can work.',
             'The thin coat on the outside keeps it dry and makes it easier to '
             'swallow.'],
      scaffold=['The medicine is small', 'Too small alone', 'Size', 'Holding and breaking up',
                'The coat'],
      checklist=['no technical term appears anywhere',
                 'each sentence is true to the unit’s science',
                 'the answer addresses size, which is what was asked',
                 'a worried adult could read it once and relax']),
],

review_intro='Five activities, one for each skill. None of them repeats a task you have '
             'already done: the terms are the same, the sentences are new. Do them in '
             'order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The life of one tablet, in order',
   kind='order', rubric='Put the six events of one tablet’s life in the order they happen.',
   how='Then say which event the patient never sees, and which one they feel.',
   example='The powder is blended with the filler.  —  1',
   bank=['the blending', 'the pressing', 'the coating', 'the swallowing', 'the coat going',
         'the breakdown'],
   bank_head='The six events these lines describe',
   pics=['mortar', 'superimposed', 'tabletpill', 'send'],
   pairs=[('The powder is blended with the filler and the binder.', '1'),
          ('The press forms the granules into a core.', '2'),
          ('The film coat is sprayed on and dried.', '3'),
          ('The patient swallows the tablet.', '4'),
          ('The coating dissolves.', '5'),
          ('The breaker pulls the core apart into granules.', '6')],
   fig=F.step_sequence('ONE TABLET, SIX EVENTS',
     ['Blended: substance, filler, binder.', 'Pressed: granules become a core.',
      'Coated: the thin film goes on.', 'Swallowed: the patient’s only part.',
      'The coat dissolves.', 'The breaker pulls the core apart.'],
     stop_points=[4],
     note='The marked step is the only one the patient performs. Everything else '
          'was decided in the formulation.'),
   fig_cap='The six events, once they are in the right order.'),
 dict(skill='listening', title='Four things from 5.1 that you did not write down',
   kind='choice', rubric='Listen to 5.1 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These are not the '
       'questions you answered in part 5.',
   example='The lecture is in week   a) one   b) five   c) ten.   Answer: a',
   bank=['the guess', 'the cupboard', 'the coat’s cost', 'the big question'],
   bank_head='The four small things to listen for this time',
   pics=['speech', 'clock', 'pill', 'tick'],
   pairs=[('New students guess the share of medicine   a) too low   b) too high   c) exactly right', 'b'),
          ('The tablet must survive a week in   a) a pocket   b) a bathroom cupboard   c) a car', 'b'),
          ('The coating costs   a) most of the price   b) almost nothing   c) half the price', 'b'),
          ('The patient’s question, years from now, is about   a) the colour   b) the size   c) the taste', 'b')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the four jobs', 'what students guess wrongly'],
      ['the water test', 'where the tablet waits a week'],
      ['the lecture’s rule', 'what the coating costs']]),
   fig_cap='The same recording, listened to for different things.'),
 dict(skill='speaking', title='The doubt with a true point',
   rubric='Answer somebody who is partly right, agreeing with the true part first.',
   how='Student B says: “Half of this tablet is cheap powder, and the maker charges '
       'for it.” The filler is indeed cheap — agree with that, then defend its '
       'job and the testing behind it. Three minutes, then swap. Use your own words '
       'for the agreement.',
   model=[('Partner', 'Half of this tablet is cheap powder, and the maker charges for it.'),
          ('You', 'You are right that the filler is cheap material.'),
          ('You', 'But it is there so that a few milligrams can be handled, pressed '
           'and split at all.'),
          ('You', 'And it is bought against a specification and tested, batch by '
           'batch, like everything else in the core.'),
          ('You', 'Cheap material, expensive care. The care is what the licence '
           'demands.'),
          ('Partner', 'So I am paying for the testing, not the powder.')],
   checklist=['you agreed with the true part before defending',
              'the job arrived with so that or to',
              'you named the testing, not just the purpose',
              'the other person could repeat your point back fairly'],
   fig=F.conversation('THE CONCESSION THAT WINS',
     dict(name='You', role='pharmacy student', skin='2', hair='black', style='short',
          tunic='teal'),
     dict(name='Your partner', role='the one who doubts', skin='4', hair='brown', style='tied',
          tunic='plum'),
     [('R', 'Half of this tablet is cheap powder, and the maker charges for it.'),
      ('L', 'You are right that the filler is cheap material.'),
      ('L', 'But it is there so that milligrams can be handled and split at all.'),
      ('L', 'And it is tested, batch by batch, like everything else.'),
      ('L', 'Cheap material, expensive care.'),
      ('R', 'So I am paying for the testing, not the powder.')],
     note='Agree with the true part first. A defence that denies everything persuades '
          'nobody.'),
   fig_cap='The argument, won by giving ground first.'),
 dict(skill='writing', title='The same paragraph, for a different tablet',
   rubric='Write the composition paragraph for a tablet with no coating.',
   how='Not the tablet from part 8. This one is uncoated: plain faces, a score line, '
       'a slightly bitter taste. Say what is missing, and what that costs and spares.',
   model=['This tablet is made of one active substance and four excipients, and it '
          'carries no coating. The filler gives it a workable size, the binder is '
          'added so that the core holds together, and the breaker is added so '
          'that it falls apart in water. Without a coat, the core meets moisture '
          'and the tongue directly: the taste is noticeable and the pack must '
          'protect it from damp. In return, the score line splits cleanly, and '
          'nothing stands between water and the breaker.'],
   scaffold=['The whole, with no coating named', 'The three jobs, as before',
             'What the missing coat costs', 'What the missing coat spares'],
   checklist=['the paragraph names the absence, not only the parts',
              'each remaining excipient kept its purpose clause',
              'both the cost and the gain of no coating appear',
              'a marker could tick the four moves in order'],
   fig=F.mini_table('COATED AND UNCOATED, SIDE BY SIDE',
     ['Property', 'With a coat', 'Without a coat'],
     [['moisture', 'held off by the film', 'met by the pack alone'],
      ['taste', 'covered for the mouth', 'noticeable'],
      ['splitting', 'the film resists the line', 'the score splits cleanly'],
      ['first event in water', 'the coat dissolves', 'the breaker starts at once']],
     highlight=[3]),
   fig_cap='What the coating buys, and what its absence gives back.'),
 dict(skill='reading', title='Job or claim?',
   kind='sort', rubric='Write J for a sentence that names a job, and C for an empty claim.',
   columns=('J', 'C'),
   how='A job sentence says what the part is for, with so that or to. A claim just '
       'sounds good. Then rewrite one C line from your own notes as a J line.',
   example='The binder is added so that the core holds together.  —  J',
   bank=['a part with its purpose', 'praise without a purpose', 'an amount', 'a test'],
   bank_head='What a sentence about a tablet can carry',
   pics=['pill', 'tick', 'speech', 'form'],
   pairs=[('The binder is added so that the core holds together.', 'J'),
          ('The formulation is excellent and very modern.', 'C'),
          ('The coating is there to keep moisture out.', 'J'),
          ('This tablet is of the highest quality.', 'C'),
          ('The lubricant is added so that the tablet leaves the press cleanly.', 'J'),
          ('Patients love this product.', 'C')],
   fig=F.contrast('TWO SENTENCES ABOUT ONE PART',
     'A CLAIM', ['The formulation is excellent.', 'Quality you can trust.',
                 'Patients love it.'],
     'A JOB', ['Added so that the core holds together.',
               'There to keep moisture out.',
               'Added so that it leaves the press cleanly.'],
     'Nothing here can be tested.', 'Every line here names its test.'),
   fig_cap='The difference is not tone. A job can fail, and so it can be checked.'),
],

fluency=dict(
  title='The tablet, three times',
  rubric='Take the whole tablet apart out loud, to three different partners.',
  how='Four minutes with the first partner, three with the second, two with the third. '
      'Say the same tablet every time. Nothing new goes in.',
  content=['Open with what it is made of: one substance, the count of excipients.',
           'Place the medicine: the smallest share by weight.',
           'Give the filler its job, then the binder, then the breaker, each with '
           'so that or to.',
           'Name the argument: holding against breaking, and the timing between them.',
           'Close with the coating: protect, cover, help down — and dissolves first.',
           'End on the rule: nothing in a good formulation is decoration.'],
  words=['the active substance', 'an excipient', 'the formulation', 'the filler',
         'the binder', 'the coating', 'to dissolve', 'to break down'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can take a tablet apart from memory, each part with its purpose, which '
        'is the explanation every counter and every examiner will ask you for.',
  ask='Which part lost its job first when you spoke faster, and what does that tell '
      'you to drill?',
  icons=['pill', 'mortar', 'tabletpill', 'tick']),

cases_intro='Three short cases from the first weeks of the course. Each one can be '
            'answered in more than one way. Work in threes. Say what you would do, '
            'and give a reason every time. The words you need are under each case.',
cases=[
 dict(tier='B', title='The grandmother who crushes her tablets',
  situation=['At a family dinner, Lina’s grandmother says she crushes one of her '
             'tablets into soft food every morning, because it is too big to swallow. '
             'It is a coated tablet.',
             'Lina is a first-year student, three weeks into pharmaceutics. She knows '
             'what a coating is for. She does not know this medicine, and she is not '
             'anyone’s pharmacist.'],
  who=['Lina Petrova'],
  facts=['The tablet is coated, and the coating has jobs: moisture, taste, travel.',
         'Crushing removes the coating and everything it was doing.',
         'Lina does not know this particular medicine or why it was coated.',
         'She is a student at a dinner table, not a pharmacist at a counter.'],
  question='What can Lina say that is true, useful and inside what she really knows?',
  questions=['What does Lina actually know here, and what does she only suspect?',
             'What is the one safe, useful sentence she can say tonight?',
             'Who should answer the real question, and how does Lina hand it over?'],
  words=['the coating', 'to dissolve', 'to break down', 'the formulation',
         'the active substance'],
  language=[('Saying what you know', ['The coat on a tablet is usually there for a '
                                      'reason.',
                                      'Crushing it removes whatever the coat was doing.']),
            ('Handing it over', ['The pharmacist can say whether this one may be '
                                 'crushed.',
                                 'Would you ask at the counter, or shall I come with '
                                 'you?'])],
  how='In threes. Five minutes. One person writes the chosen sentence down, word for '
      'word.',
  point='You can be useful before you are qualified, by saying exactly as much as '
        'you know and no more.',
  ask='Say your group’s sentence to the grandmother, at dinner-table speed.',
  note='The clinician decides about the medicine. The student’s job is the sentence '
       'and the handover.',
  icons=['person', 'speech', 'pill', 'tick'],
  guidance=('Common practice', 'Whether a tablet may be crushed depends on its '
            'formulation; the pharmacist checks the specific medicine',
            'General professional guidance, 2025–2026.')),
 dict(tier='C', title='The classmate with a shortcut',
  situation=['Before the first test, a classmate offers Marcus his shortcut: '
             '“Write binder for anything starchy, filler for anything sugar-like. It '
             'was right on last year’s paper.”',
             'Marcus knows from the bench that the starch family does two jobs, and '
             'that last year’s paper is not this year’s. The classmate means well '
             'and shares everything he has.'],
  who=['Marcus Oyelaran'],
  facts=['The shortcut is fast, and it was right at least once.',
         'The starch family holds and breaks; the shortcut hides the doubt.',
         'The examiner rewards the job with its evidence, not a guessed label.',
         'The classmate is kind and will share the shortcut with others.'],
  question='What does Marcus do with the shortcut, and what does he say to the classmate?',
  questions=['What is true in the shortcut, and where exactly does it break?',
             'What would the stronger test answer look like, in one sentence?',
             'How does Marcus disagree without making a kind friend feel small?'],
  words=['the binder', 'the filler', 'to break down', 'an excipient', 'the formulation'],
  language=[('Disagreeing with care', ['It works until the paper asks why.',
                                       'The starch family does both jobs, so the '
                                       'shortcut hides the doubt.']),
            ('Offering the better tool', ['Name the job, admit the doubt, name the '
                                          'test.',
                                          'That sentence earns marks even when the '
                                          'label is uncertain.'])],
  how='In threes. Five minutes. Try both sentences out loud: the shortcut, then the '
      'better tool.',
  point='You can replace a shortcut with a method, out loud, without making its '
        'owner small.',
  ask='Say the one sentence Marcus should offer back, exactly as he would say it.',
  note='The shortcut is not bad; it is incomplete. Say what it gets right before you '
       'say where it fails.',
  icons=['person', 'speech', 'form', 'tick']),
 dict(tier='C', title='The post that went round about fillers',
  situation=['Lina finds a popular post online: “Your tablets are 90 per cent cheap '
             'filler material. Makers fill them up to save money. Demand pure medicine.” '
             'It has thousands of approving comments.',
             'Her sister shares it and asks her, as the family’s pharmacy student: '
             '“Is this true?” The post is partly built on a real fact she learned '
             'in week one.'],
  who=['Lina Petrova'],
  facts=['The real fact: the active substance is often a small share by weight.',
         'The false step: the filler is there to save the maker money, and pure medicine would be '
         'better.',
         'A few milligrams of pure powder cannot be handled, pressed or dosed safely.',
         'Her sister asked in good faith and will read one answer, not a lecture.'],
  question='What does Lina write back, in three sentences a sister will actually read?',
  questions=['Which part of the post must be agreed with, and in which sentence?',
             'Where exactly does the post go wrong?',
             'What do the three sentences say, in order?'],
  words=['the filler', 'the active substance', 'an excipient', 'the formulation',
         'to break down'],
  language=[('Conceding the true part', ['It is true that most of a tablet is not '
                                         'medicine.']),
            ('Breaking the false step', ['The medicine is milligrams; pure, it could '
                                         'not be picked up or dosed.',
                                         'The filler is tested like everything else '
                                         'in the tablet.'])],
  how='In threes. Five minutes. Write the three sentences, then read them at '
      'message speed.',
  point='You can answer a popular half-truth with three true sentences, agreeing first '
        'and correcting second.',
  ask='Read your three sentences aloud exactly as the reply would be sent.',
  note='The post wins if the answer is a lecture. Three sentences, then stop.',
  icons=['phone', 'speech', 'pill', 'tick']),
],

end_fig_title='THE TABLET, IN ONE PICTURE',
end_fig_steps=['Open with the whole: is made of, one substance, the excipients counted.',
               'Place the medicine: the smallest share by weight.',
               'Give every part its job in the same sentence: so that, or to.',
               'Hold the argument: the binder holds, the breaker releases, timed.',
               'Close with the coating: protect, cover, help down — dissolves first.',
               'Keep the rule: nothing in a good formulation is decoration.'],
end_fig_note='Six steps. If you only remember one, remember the rule.',
end_fig_cap='The whole of Unit 1 on one page.',

# ---- what closes each part, and the space it has to fill -----------------
p1_recap=['You have guessed how much of a tablet is medicine, and met the true number.',
          'You have seen the five parts by weight, and the one line in the table '
          'that surprises everybody.'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['pill', 'mortar', 'tabletpill', 'tick'],
p2_recap=['Eight terms you can now use: the active substance, an excipient, the '
          'formulation, the filler, the binder, the coating, to dissolve, to break '
          'down.',
          'Ten sentences that take a tablet apart and put it back together.',
          'One rule to keep: every excipient is there for a named job.'],
p2_ask='Which three of the eight terms would you need to explain a crumbling tablet?',
p3_recap=['You have gone from knowing a term when you see it to using it yourself.',
          'Every term in this part comes back in the listening, so say them out '
          'loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['pill', 'mortar', 'send', 'speech'],
p4_recap=['Is made of names the parts; the passive keeps the tablet the subject; so '
          'that and to give every part its purpose.',
          'A part without its purpose is a list entry. A part with its purpose is '
          'knowledge.'],
p4_ask='Say the binder’s sentence and the breaker’s sentence, and hear them argue.',
p10_recap=['You can take a tablet apart in six sentences, defend its formulation '
           'against somebody who doubts it, and write its composition for a marker.',
           'You can read an ingredient list by position and job, and write the '
           'doubt down with the test that settles it.',
           'Unit 2 swallows the tablet. The body takes over, and the grammar of '
           'movement takes over with it.'],
p10_ask='Say the six-sentence tablet to the person next to you, from memory.',
)

for _i, _pt in enumerate([
    'You now know the shape of a lecture explanation: a question, a surprising '
    'number, a rule, and the jobs delivered one sentence each.',
    'You now know what a missing excipient looks like in the hand, and why the '
    'fix on the press steals from the job in the stomach.',
    'You now know how to read small print by position and job, and what to do '
    'with a word you have never seen.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What was the question, and what was the surprising number?'
U['listening'][1]['ask'] = 'What was cut, and what did the batch do because of it?'
U['listening'][2]['ask'] = 'What does position in the list tell you, and where does it fail?'

for _i, _pt in enumerate([
    'You can take a tablet apart from memory, every part with its purpose in the '
    'same breath.',
    'You can move the same facts across the counter into plain words, without '
    'losing the science on the way.',
    'You can defend a formulation against somebody who doubts it, agreeing with what is true and '
    'answering with jobs and evidence.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A textbook paragraph builds the same way every time: the whole, the parts, '
    'the jobs, the rule. Learn the shape and the content follows.',
    'Small print is information when you read it by position and share. The '
    'strange word is sorted, never guessed.',
    'The quiet ingredients are regulated because they have power: release, '
    'strength and sameness all live in the formulation.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A composition paragraph earns its marks one job at a time, each part with '
    'its purpose in the same sentence.',
    'A laboratory label lets a stranger continue your work; the note under it '
    'predicts what the next test should show.',
    'Plain language is a skill, not a loss: five true sentences can carry the '
    'whole unit across a kitchen table.']):
    U['writing'][_i]['point'] = _pt
