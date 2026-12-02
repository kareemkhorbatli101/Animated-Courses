# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=9,
level='B1.1',
allow=['sequence', 'checkpoint', 'workflow', 'linker', 'dependent',
       'independent', 'dependence', 'concurrency'],
title='A Process, Described',
strap='CEFR B1.1  ·  Grammar: describing a process — first, then, once X '
      'is done, Y begins, until, finally  ·  A whole workflow in the '
      'passive, step after step',
threads={'domain': ['the process', 'the step', 'the stage'],
         'function': ['sequencing with linkers', 'describing in the '
                      'passive', 'saying what starts the next step']},
can_do=['describe a pharmacy process from start to finish, in order',
        'use sequence linkers: first, then, after that, finally',
        'use time clauses: once, after, before, as soon as, until',
        'keep the passive across a whole process — what is done, not '
        'who',
        'name the checkpoint that must pass before the next step '
        'begins'],
recycles='Unit 8’s passive voice. A report described one result; a '
         'process describes the whole road the sample, or the '
         'prescription, travels.',
prepares='Unit 10, where a short examination answer often asks you to '
         'describe a process in a paragraph.',

warm=['Unit 8 read one laboratory result. This unit reads the whole '
      'road behind it. Why might a reader need the process, not just '
      'the result?',
      'A recipe is a process in order. What words tell you one step '
      'must finish before the next begins?',
      'In a described process, the people disappear and the steps '
      'remain. Why is that the right way to write a workflow down?'],
warm_fig=F.mini_table('ONE DISPENSING PROCESS, SIX STAGES',
    ['Stage', 'What is done'],
    [['received', 'the prescription is taken in and read'],
     ['checked', 'it is checked against the record'],
     ['prepared', 'the item is picked and labelled'],
     ['checked again', 'a second check is made, by another person'],
     ['released', 'it is handed over, with the words that go with it'],
     ['recorded', 'the whole process is written down']],
    highlight=[3]),
warm_fig_cap='Six stages, in order. The marked stage — the second '
            'check — is the one no safe process leaves out.',
warm_fig2=F.icon_cards('FIVE WORDS OF A PROCESS',
    [('the process','counttriangle'),('the step','send'),
     ('the stage','clock'),('the checkpoint','tick'),
     ('to release','door')], cols=5,
    note='Five words. You will describe a whole workflow with them by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the six stages of a dispensing process: '
             'received, checked, prepared, checked again, released, '
             'and recorded.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 9',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the process', pos='noun', thread='domain',
      definition='the whole set of steps, from start to finish',
      example='The dispensing process is the same every time, in the '
              'same order.',
      collocation='the whole process  ·  a safe process', recycle=[9, 10]),
 dict(term='the step', pos='noun', thread='domain',
      definition='one action in the process',
      example='Each step depends on the step before it.',
      collocation='the next step  ·  step by step', recycle=[9, 10]),
 dict(term='the stage', pos='noun', thread='domain',
      definition='a named part of the process, which may hold several '
                 'steps',
      example='The checking stage has two steps, not one.',
      collocation='the next stage  ·  an early stage', recycle=[9, 10]),
 dict(term='the checkpoint', pos='noun', thread='domain',
      definition='a point the work must pass before it goes on',
      example='Nothing leaves the checkpoint until it is signed.',
      collocation='a checkpoint  ·  pass the checkpoint', recycle=[9, 10]),
 dict(term='to receive', pos='verb', thread='function',
      definition='to take something in, at the start of a process',
      example='The prescription is received and read first.',
      collocation='received and recorded  ·  on start', recycle=[9, 10]),
 dict(term='to check', pos='verb', thread='function',
      definition='to look carefully, so an error is caught before the '
                 'next step',
      example='It is checked against the record before it is prepared.',
      collocation='checked against  ·  a second check', recycle=[9, 10]),
 dict(term='to release', pos='verb', thread='function',
      definition='to let something leave a stage, once it has passed',
      example='It is released only after the second check. In Unit 8 you '
              'released a report, signed; here you release a batch from a '
              'stage.',
      collocation='released to  ·  release the item', recycle=[9, 10]),
 dict(term='to record', pos='verb', thread='function',
      definition='to write down what was done, so the process can be '
                 'traced',
      example='Every stage is recorded, with a time and a name.',
      collocation='recorded in  ·  record the step', recycle=[9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the workflow', definition='the ordered set of steps a task '
      'moves through',
      example='The workflow is the process drawn as a line of '
              'arrows.'),
 dict(term='the sequence', definition='the fixed order the steps come '
      'in',
      example='Change the sequence and you change the safety of the '
              'process.'),
 dict(term='the input', definition='what goes into a step',
      example='The input to the labelling step is a checked item.'),
 dict(term='the output', definition='what comes out of a step, ready '
      'for the next',
      example='The output of one step is the input of the next.'),
 dict(term='to trigger', definition='to make the next step start',
      example='A passed check triggers the next stage.'),
 dict(term='to hand over', definition='to pass work, or an item, to '
      'the next person or step',
      example='Nothing is handed over until it is signed off.'),
 dict(term='the bottleneck', definition='the slow step that holds the '
      'whole process up',
      example='The second check is the bottleneck on a busy '
              'afternoon.'),
 dict(term='the audit trail', definition='the written record that '
      'lets you follow the process backwards',
      example='The audit trail answers one question: who did what, '
              'and when?'),
 dict(term='to standardise', definition='to make a process the same '
      'every time',
      example='A standardised process is a safe process: no step is '
              'ever skipped.'),
 dict(term='concurrent', definition='happening at the same time, not '
      'one after the other',
      example='Two steps that do not depend on each other can be '
              'concurrent.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They describe a process in order, in the '
               'passive, from the first step to the last.',
phrases=[
 ('Starting the process',
  ['First, the prescription is received and read.',
   'To begin with, the item is checked against the record.']),
 ('Moving to the next step',
  ['Then it is picked from the shelf and labelled.',
   'After that, a second check is made by another person.']),
 ('Saying what must finish first',
  ['Once the second check is passed, the item is released.',
   'It is not handed over until the check is signed.']),
 ('Ending the process',
  ['Finally, the whole process is recorded, with a time and a name.',
   'The process ends where the audit trail begins.']),
],
phrase_note='Sequence linkers carry the order: first, then, after that, '
            'finally. Time clauses carry what must finish first: once, '
            'after, before, until. The passive keeps the people out.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the stages table above. Do this before you read anything '
      'else in this unit.',
  pairs=[('the process', 'the whole set of steps, from start to '
          'finish'),
         ('the step', 'one action in the process'),
         ('the stage', 'a named part, which may hold several steps'),
         ('the checkpoint', 'a point the work must pass before it goes '
          'on'),
         ('to release', 'to let something leave a stage, once it has '
          'passed'),
         ('to record', 'to write down what was done, so it can be '
          'traced')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The dispensing process is the same every time.',
      how='The eight terms are on the preview page.',
      pairs=[('The dispensing ____________ is the same every time.', 'process'),
             ('Each ____________ depends on the one before it.', 'step'),
             ('The checking ____________ has two steps, not one.', 'stage'),
             ('Nothing leaves the ____________ until it is signed.', 'checkpoint'),
             ('The prescription is ____________d and read first.', 'receive'),
             ('It is ____________ed against the record first.', 'check'),
             ('It is ____________d only after the second check.', 'release'),
             ('Every stage is ____________ed, with a time and a '
              'name.', 'record')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the step / the stage / the process / to release  —  to '
              'release is an action, the others are parts',
      bank=['a part of a process', 'an action you do', 'a kind of '
            'record', 'a point you must pass'],
      bank_head='The four groups these words fall into',
      pics=['counttriangle', 'send', 'book', 'tick'],
      pairs=[('the step / the stage / the process / to release', 'to release'),
             ('to receive / to check / to record / the checkpoint', 'the checkpoint'),
             ('the workflow / the sequence / the process / to '
              'trigger', 'to trigger'),
             ('the audit trail / the record / the checkpoint / the '
              'output', 'the output'),
             ('once / after / before / then', 'then')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the whole process',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('the whole ____________', 'process'),
             ('step by ____________', 'step'),
             ('pass the ____________', 'checkpoint'),
             ('checked ____________ the record', 'against'),
             ('released ____________ the second check', 'after'),
             ('recorded ____________ a time and a name', 'with')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Start the process.  (First, the prescription is '
              'received and read.)',
      how='Use the sentences from the preview page. Then describe one '
          'process from your own life in the same way.',
      pairs=[('Start the process.',
              'First, the prescription is received and read.'),
             ('Move to the next step.',
              'Then it is picked from the shelf and labelled.'),
             ('Say what must finish first.',
              'Once the second check is passed, the item is '
              'released.'),
             ('Say what it waits for.',
              'It is not handed over until the check is signed.'),
             ('End the process.',
              'Finally, the whole process is recorded.'),
             ('Say where the process ends.',
              'The process ends where the audit trail begins.')]),
],

g_point='describing a process: sequence linkers and time clauses, in the '
        'passive',
g_source='the ordered sentences on the preview page',
g_rule=['Sequence linkers give the order of the steps: first, then, '
        'next, after that, finally.',
        'They sit at the front of the sentence, then a pause: First, the item is received. Then it is checked.',
        'Time clauses say what must finish before the next step: once, '
        'after, before, as soon as, until.',
        'Once the check is passed, the item is released. The clause with '
        'once comes first, then a pause, then the main step.',
        'The passive runs through the whole process: is received, is '
        'checked, is released — the steps matter, not the people.'],
g_mnemonic_title='THREE TOOLS FOR A PROCESS',
g_mnemonic=[('first, then, finally', 'the order of the steps',
             'First, it is received. Then it is checked.', 'counttriangle'),
            ('once / after / until', 'what must finish first',
             'Once the check is passed, it is released.', 'clock'),
            ('is / are + past participle', 'the passive, kept through',
             'It is checked, then it is released.', 'form'),
            ('the checkpoint', 'the step that gates the next',
             'Nothing leaves until it is signed.', 'tick')],
g_mnemonic_cap='Order, the thing that must finish first, the passive, '
               'and the gate: four tools describe any process.',
g_mnemonic_note='If you only learn one thing, learn the time clause: '
                'once X is done, Y begins. It is what makes a list into '
                'a process.',
g_fig=('TWO WAYS TO DESCRIBE A PROCESS', 'A BARE LIST',
       ['Receive it.', 'Check it.', 'Pick it.', 'Hand it over.'],
       'A DESCRIBED PROCESS',
       ['First, the prescription is received and read.',
        'Then it is checked against the record.',
        'Once the second check is passed, it is released.',
        'Finally, the whole process is recorded.'],
       'steps with no order and no gates',
       'an ordered process a stranger could follow'),
g_fig_cap='The left column is four actions in a heap. The right column '
          'is a process: ordered, gated, and written so someone could '
          'repeat it.',
g_tasks=[
 dict(kind='gap', rubric='Write the sequence linker or time word that '
                         'fits.',
      example='____________, the prescription is received. (the first '
              'step)  →  First',
      pairs=[('____________, the prescription is received and read.', 'First'),
             ('____________ it is checked against the record.', 'Then'),
             ('____________ the check is passed, the item is released.', 'Once'),
             ('It is not handed over ____________ the check is '
              'signed.', 'until'),
             ('____________ that, a second check is made.', 'After'),
             ('____________, the whole process is recorded.', 'Finally')]),
 dict(kind='short', rubric='Join the two steps with the time word shown.',
      example='The check is passed. The item is released. (once)  →  '
              'Once the check is passed, the item is released.',
      pairs=[('The check is passed. The item is released. (once)',
              'Once the check is passed, the item is released.'),
             ('The label is printed. It is stuck on. (after)',
              'After the label is printed, it is stuck on.'),
             ('The second check is made. Nothing moves. (until)',
              'Nothing moves until the second check is made.'),
             ('The record is read. The item is prepared. (before)',
              'Before the item is prepared, the record is read.'),
             ('The item is signed off. It is handed over. (as soon '
              'as)',
              'As soon as the item is signed off, it is handed over.'),
             ('The process ends. The audit trail is complete. (when)',
              'When the process ends, the audit trail is complete.')]),
 dict(kind='short', rubric='Put these four steps in order, using '
                           'first, then, after that, finally.',
      example='check / receive / release / record  →  First it is '
              'received, then it is checked, after that it is '
              'released, finally it is recorded.',
      pairs=[('receive — check — release — record',
              'First it is received, then it is checked, after that '
              'it is released, finally it is recorded.'),
             ('read — pick — label — check again',
              'First it is read, then it is picked, after that it is '
              'labelled, finally it is checked again.'),
             ('record the order — order the stock — receive it — put away '
              'it',
              'First the order is recorded, then the stock is ordered, '
              'after that it is received, finally it is put away.'),
             ('take the call — write it down — read it back — act on '
              'it',
              'First the call is taken, then it is written down, '
              'after that it is read back, finally it is acted on.'),
             ('measure — record — check — release',
              'First it is measured, then it is recorded, after that '
              'it is checked, finally it is released.'),
             ('receive the sample — test it — read the result — '
              'release it',
              'First the sample is received, then it is tested, after '
              'that the result is read, finally it is released.')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='First, the item is receive and read.  →  received',
      pairs=[('First, the item is receive and read.', 'received'),
             ('Then it is check against the record.', 'checked'),
             ('Once the check is pass, the item is released.', 'passed'),
             ('It is not handed over since the check is signed.', 'until'),
             ('Final, the whole process is recorded.', 'Finally'),
             ('After the label is print, it is stuck on.', 'printed')]),
],

listen_intro='Three recordings. The first is a short lecture; the other '
             'two are workplace talk. Do the task before you listen, '
             'then the task while you listen, then the task after. The '
             'transcripts are at the back of this book, but do not read '
             'them first.',
listening=[
 dict(title='How a process is described', genre='lecture extract',
      what='Dr Ricci explaining why a workflow is written in the '
           'passive, with order and gates',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'A process is not a list. A list has no '
                        'order that matters; a process does.'),
                  ('R', 'So the order is the point.'),
                  ('L', 'The order, and the gates — what must '
                        'finish before the next step starts.'),
                  ('R', 'And the passive?'),
                  ('L', 'The passive keeps the steps in view and '
                        'the people out. It is received, not Lina '
                        'receives it.'),
                  ('R', 'Because the step is the same whoever does '
                        'it.')],
      conv_note='Six turns: order, gates, and why the passive '
                'describes a process.',
      conv_cap='A process, defined against a list, in one short '
               'exchange.',
      fig=F.step_sequence('A PROCESS, FOUR FEATURES',
            ['Order: the steps come in a fixed sequence.',
             'Gates: a checkpoint must pass before the next step.',
             'The passive: what is done, not who.',
             'The trail: every step is recorded, so it can be '
             'traced.'],
            note='Four features. Listen for the one that turns a '
                 'list into a process.'),
      fig_cap='The shape of a described process, before you hear '
              'it.',
      script=[('Lina', 'You said a process is not just a list. '
               'What is the difference?'),
              ('Dr Ricci', 'A list is a set of things to do, in '
               'any order. A process is a set of steps in one '
               'fixed order, where each step depends on the one '
               'before it.'),
              ('Lina', 'So the order is what makes it a process.'),
              ('Dr Ricci', 'The order, and something stronger: the '
               'gates. Between some steps there is a checkpoint — a '
               'point the work must pass before the next step is '
               'allowed to start.'),
              ('Lina', 'Give me a checkpoint.'),
              ('Dr Ricci', 'The second check in dispensing. The '
               'item is not released until a second person has '
               'checked it. That “until” is a gate. No gate, no '
               'safe process.'),
              ('Lina', 'And you write all of this in the passive. '
               'Why?'),
              ('Dr Ricci', 'Think about what a process description '
               'is for. It must be true whoever is on shift. If I '
               'write “Lina receives the prescription”, the '
               'sentence is wrong the moment you are off duty.'),
              ('Lina', 'Whereas “the prescription is received” is '
               'always true.'),
              ('Dr Ricci', 'Always true, for someone. The passive '
               'lifts the person out and leaves the step standing. '
               'The step is the same whoever does it, so the person '
               'is not part of the step.'),
              ('Lina', 'So the passive is not just a style. It is '
               'saying something.'),
              ('Dr Ricci', 'It is saying: this is the step, not the '
               'stepper. That is exactly what you want a workflow '
               'to say.'),
              ('Lina', 'And the linkers — first, then, once?'),
              ('Dr Ricci', 'They carry the order and the gates in '
               'ordinary words. First and then give the sequence. '
               'Once and until give the gates. Learn those six '
               'words and you can describe any process cleanly.'),
              ('Lina', 'Four features, then: order, gates, the '
               'passive, and the record.'),
              ('Dr Ricci', 'The record last, and never least. A '
               'process you cannot trace afterwards is not a '
               'finished process. Every step is recorded, so the '
               'whole road can be walked backwards.'),
              ('Lina', 'Walked backwards — the audit trail.'),
              ('Dr Ricci', 'The audit trail. Describe the process '
               'forwards; read the trail backwards. Same road, both '
               'directions.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what makes a list into '
                 'a process.',
          how='Use the four-features figure. Decide, then listen.',
          example='A process is a list with   a) colour   b) a '
                  'fixed order and gates   c) more steps.   Answer: '
                  'b',
          bank=['order', 'gates', 'the passive', 'the trail'],
          bank_head='The four features of a process',
          pics=['counttriangle', 'tick', 'form', 'book'],
          pairs=[('A process differs from a list by its   a) length   '
                  'b) fixed order and gates   c) colour', 'b'),
                 ('A gate is written with words like   a) first   b) '
                  'until and once   c) finally', 'b'),
                 ('The passive is used so the description is true   '
                  'a) only for Lina   b) whoever is on shift   c) '
                  'on Mondays', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='A process is a set of steps in one fixed '
                       'order.',
               pairs=[('Each step depends on the one '
                       '____________ it.', 'before'),
                      ('A point the work must ____________ before '
                       'the next step.', 'pass'),
                      ('The item is not released ____________ a '
                       'second person has checked it.', 'until'),
                      ('The passive lifts the ____________ out and '
                       'leaves the step standing.', 'person'),
                      ('This is the step, not the '
                       '____________.', 'stepper'),
                      ('Every step is recorded, so the whole road '
                       'can be walked ____________.', 'backwards')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='What is the difference between a list and a '
                       'process?  (a process has a fixed order where '
                       'each step depends on the one before)',
               pairs=[('What makes a list into a process?',
                       'a fixed order, and gates between steps'),
                      ('What is a gate, in a process?',
                       'a checkpoint the work must pass before the '
                       'next step'),
                      ('Why is a workflow written in the passive?',
                       'so it is true whoever is on shift — the step, '
                       'not the stepper'),
                      ('What is the audit trail?',
                       'the record read backwards — the same road, '
                       'the other way'),
                      ('What are the four features of a process?',
                       'order, gates, the passive, and the record')])),
 dict(title='Walking a new starter through the workflow',
      genre='tutorial dialogue',
      what='Marcus taking Petra through the dispensing process, '
           'step by step',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'I will walk you through the whole process '
                        'once, in order.'),
                  ('R', 'From where?'),
                  ('L', 'From the moment the prescription is '
                        'received.'),
                  ('R', 'And to where?'),
                  ('L', 'To the moment it is recorded. Start to '
                        'finish, no step skipped.'),
                  ('R', 'Then walk me through it.')],
      conv_cap='A whole workflow, promised start to finish, before '
               'it is walked.',
      fig=F.mini_table('THE DISPENSING PROCESS, STAGE BY STAGE',
            ['Stage', 'What is done, and its gate'],
            [['received', 'the prescription is read and recorded'],
             ['checked', 'it is checked against the record'],
             ['prepared', 'the item is picked and labelled'],
             ['checked again', 'gate: a second person must sign'],
             ['released', 'it is handed over, with its words'],
             ['recorded', 'the whole process is written down']],
            highlight=[3]),
      fig_cap='Six stages and the one gate. Listen for the word '
              'that marks the gate.',
      script=[('Marcus', 'The whole process, in order. Ready? '
               'First, the prescription is received. It is read, '
               'and it is recorded — taken into the system.'),
              ('Petra', 'Received and recorded. Then?'),
              ('Marcus', 'Then it is checked against the patient’s '
               'record. Before anything is picked, the record is '
               'read. That order matters.'),
              ('Petra', 'Why that order?'),
              ('Marcus', 'Because the record may change the item — '
               'or stop it. You never pick before you read. Reading '
               'first is a rule, not a habit.'),
              ('Petra', 'Understood. After the check?'),
              ('Marcus', 'After the check, the item is prepared. It '
               'is picked from the shelf, and it is labelled. Two '
               'steps inside one stage.'),
              ('Petra', 'And then straight to the patient?'),
              ('Marcus', 'No — and this is the step people want to '
               'skip when it is busy. Once the item is labelled, it '
               'is checked again, by a second person.'),
              ('Petra', 'A different person from the first.'),
              ('Marcus', 'Always a different person. That is the '
               'gate. The item is not released until the second '
               'person has signed. Until, not before — the signing '
               'opens the gate.'),
              ('Petra', 'So nothing moves on an unsigned check.'),
              ('Marcus', 'Nothing moves. If the second check is not '
               'done, the process stops dead, however long the '
               'queue is. The gate does not bend for a busy '
               'afternoon.'),
              ('Petra', 'And once it is signed?'),
              ('Marcus', 'Once it is signed, it is released. It is '
               'handed over, with the words that go with it — how '
               'and when, and the one thing to watch for.'),
              ('Petra', 'And the last stage?'),
              ('Marcus', 'The last stage is the quiet one. The '
               'whole process is recorded — every step, with a time '
               'and a name. So that weeks later, someone can walk it '
               'backwards and see exactly what was done.'),
              ('Petra', 'Six stages, one gate.'),
              ('Marcus', 'Six stages, one gate, and no step ever '
               'skipped. Learn the order first. The speed comes '
               'later, and it comes from the order, never instead '
               'of it.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose where the gate is.',
          how='Use the stages table. Decide, then listen.',
          example='The gate in the process is at   a) receiving   '
                  'b) the second check   c) recording.   Answer: b',
          bank=['received', 'checked', 'the second check',
                'released'],
          bank_head='The stages of the process',
          pics=['send', 'tick', 'balance', 'door'],
          pairs=[('The record is read   a) after picking   b) before '
                  'picking   c) never', 'b'),
                 ('The second check is done by   a) the same person   '
                  'b) a different person   c) the patient', 'b'),
                 ('The item is released   a) before the signing   b) '
                  'once it is signed   c) without a check', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='First, the prescription is received.',
               pairs=[('Before anything is picked, the '
                       '____________ is read.', 'record'),
                      ('After the check, the item is '
                       '____________.', 'prepared'),
                      ('Once the item is labelled, it is checked '
                       '____________.', 'again'),
                      ('The item is not released ____________ the '
                       'second person has signed.', 'until'),
                      ('If the second check is not done, the process '
                       'stops ____________.', 'dead'),
                      ('The whole process is ____________, with a '
                       'time and a name.', 'recorded')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='Why is the record read before picking?  (it '
                       'may change or stop the item)',
               pairs=[('Why is the record read before picking?',
                       'it may change or stop the item'),
                      ('Who does the second check?',
                       'a different person from the first'),
                      ('What word marks the gate?',
                       'until — the item is not released until it is '
                       'signed'),
                      ('What happens if the second check is not '
                       'done?', 'the process stops, however long the '
                       'queue'),
                      ('Why is the process recorded?',
                       'so someone can walk it backwards and see what '
                       'was done')])),
 dict(title='The step everyone wants to skip', genre='study '
            'discussion',
      what='Lina and Marcus arguing about whether the second check '
           'can ever be dropped when the shop is very busy',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'On the worst afternoon, could the second '
                        'check ever wait?'),
                  ('R', 'That is exactly the question the gate '
                        'exists to answer.'),
                  ('L', 'And the answer is no.'),
                  ('R', 'The answer is no, and the reason is '
                        'worth hearing.'),
                  ('L', 'Because the busy day is the dangerous '
                        'day.'),
                  ('R', 'That is half of it. Here is the other '
                        'half.')],
      conv_cap='The one gate in the process, argued at its '
               'hardest moment.',
      fig=F.contrast('TWO PROCESSES ON A BUSY DAY',
            'THE GATE HELD', ['The queue is long.',
                              'The second check is still made.',
                              'A slow afternoon.',
                              'No wrong item leaves.'],
            'THE GATE DROPPED', ['The queue is long.',
                                 'The second check is skipped.',
                                 'A fast afternoon.',
                                 'The one wrong item leaves.'],
            'slow and safe', 'fast and sorry'),
      fig_cap='The same busy day, two processes. The gate costs '
              'minutes; dropping it costs a patient.',
      script=[('Lina', 'Be honest with me. On the worst afternoon '
               'of the year, queue out the door, could the second '
               'check ever wait?'),
              ('Marcus', 'That is the exact question the gate was '
               'built to answer. And the honest answer is no — but '
               'let me earn the no.'),
              ('Lina', 'Earn it. Because “just be careful” is not '
               'an answer on a day like that.'),
              ('Marcus', 'Agreed. So. The second check is not there '
               'for the easy days. On an easy day, the first check '
               'catches almost everything.'),
              ('Lina', 'It is there for the hard days.'),
              ('Marcus', 'It is there for exactly the day you are '
               'describing. The busy afternoon is when the first '
               'check is rushed, when names look alike, when a tired '
               'person reads what they expect to see.'),
              ('Lina', 'So the day that tempts you to skip the '
               'check—'),
              ('Marcus', 'Is the day the check is doing the most '
               'work. The temptation to skip it rises at exactly '
               'the moment its value rises. That is the trap.'),
              ('Lina', 'That is a clean argument. But there is a '
               'cost. The gate makes the slow day slower.'),
              ('Marcus', 'It does. The second check is the '
               'bottleneck, and I will not pretend it is free. On a '
               'bad day it adds real minutes.'),
              ('Lina', 'So how do you defend the minutes?'),
              ('Marcus', 'I do not defend the minutes. I weigh '
               'them. The gate costs minutes, every day, to '
               'everyone. Dropping it costs one patient, rarely, '
               'but wholly.'),
              ('Lina', 'Minutes spread thin against harm '
               'concentrated.'),
              ('Marcus', 'And a process is judged by its worst '
               'output, not its average one. A fast process that '
               'sometimes sends the wrong item is a worse process '
               'than a slow one that never does.'),
              ('Lina', 'So the gate stays, even when it hurts.'),
              ('Marcus', 'Especially when it hurts. A gate you drop under pressure was never a gate. It was only advice.'),
              ('Lina', 'And the fix for the bottleneck?'),
              ('Marcus', 'Is never to remove the gate. It is to '
               'add to it — a second checker on at the busy hour, '
               'not a skipped check. You change the process, never '
               'the rule the process exists to keep.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose when the second check '
                 'matters most.',
          how='Use the two-processes figure. Decide, then listen.',
          example='The second check matters most on   a) quiet days '
                  '  b) busy days   c) all days equally.   Answer: '
                  'b',
          bank=['the easy day', 'the busy day', 'the bottleneck',
                'the gate'],
          bank_head='The four ideas of the argument',
          pics=['calendar', 'flash', 'balance', 'tick'],
          pairs=[('The second check is there mainly for   a) easy '
                  'days   b) busy days   c) no days', 'b'),
                 ('On a busy day the gate is   a) free   b) the '
                  'bottleneck   c) removed', 'b'),
                 ('The fix for the bottleneck is to   a) remove the '
                  'gate   b) add to it   c) ignore it', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Could the second check ever wait?',
               pairs=[('The second check is not there for the '
                       '____________ days.', 'easy'),
                      ('A tired person reads what they '
                       '____________ to see.', 'expect'),
                      ('The temptation to skip it rises as its '
                       '____________ rises.', 'value'),
                      ('The second check is the '
                       '____________.', 'bottleneck'),
                      ('A process is judged by its worst '
                       '____________, not its average.', 'output'),
                      ('The fix is to ____________ the gate, not '
                       'remove it.', 'add to')])},
      post=dict(kind='short', rubric='Answer in a sentence.',
               example='Why is the second check for busy days?  (the '
                       'first check is rushed when it is busy)',
               pairs=[('Why is the second check made for busy days '
                       'most?',
                       'the first check is rushed and tired when it '
                       'is busy'),
                      ('What is the trap of the gate?',
                       'the wish to skip it rises just as its value '
                       'rises'),
                      ('How does Marcus weigh the cost?',
                       'minutes spread thin against harm, rare but '
                       'whole'),
                      ('How is a process judged?',
                       'by its worst output, not its average'),
                      ('What is the real fix for the bottleneck?',
                       'add to the gate — a second checker — not '
                       'remove it')])),
],

speaking=[
 dict(title='The whole process, walked', genre='scripted model',
      rubric='Describe a pharmacy process from start to finish, in '
             'order, in the passive, with at least one gate.',
      how='Work in pairs. Read the model twice. Then close the book and, in your own words, describe a process of your own, start to finish.',
      model=[('You', 'First, the prescription is received and '
              'read.'),
             ('You', 'Then it is checked against the record, before '
              'anything is picked.'),
             ('You', 'After that, the item is picked and '
              'labelled.'),
             ('You', 'Once it is labelled, it is checked again by a '
              'second person.'),
             ('You', 'It is not released until that check is '
              'signed.'),
             ('You', 'Finally, the whole process is recorded, with a '
              'time and a name.')],
      conv=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'First it is received, then it is checked '
                        'against the record.'),
                  ('R', 'And the gate?'),
                  ('L', 'It is not released until the second check '
                        'is signed.'),
                  ('R', 'Finally, it is recorded.')],
      frame=[['Change this', 'To this'],
             ['the prescription', 'what your process starts with'],
             ['checked against the record', 'the check in your '
              'process'],
             ['a second person', 'who holds the gate in yours'],
             ['recorded', 'how your process ends']],
      fig=F.phrase_box('THE PROCESS, IN SIX SPOKEN STEPS', [
          ('Start', ['First, it is received and read.']),
          ('Check', ['Then it is checked against the record.']),
          ('Prepare', ['After that, it is picked and labelled.']),
          ('The gate', ['It is not released until the second check '
                        'is signed.']),
          ('End', ['Finally, the whole process is recorded.'])]),
      fig_cap='A whole process in six spoken steps, with its gate.',
      checklist=['the steps were in a fixed order',
                 'sequence linkers carried the order',
                 'the passive ran through every step',
                 'at least one gate used once or until']),
 dict(title='The list that was not a process', genre='register '
            'shift',
      rubric='A colleague gives you a plain list of actions. Turn it '
             'into a described process: ordered, gated, in the '
             'passive.',
      how='Your partner reads the plain list once. You say it back as '
          'a process. Then swap lists.',
      model=[('Colleague', 'Receive it. Check it. Pick it. Hand it '
              'over.'),
             ('You', 'First, it is received and read.'),
             ('You', 'Then it is checked against the record, before '
              'it is picked.'),
             ('You', 'Once it is checked a second time, it is '
              'released.'),
             ('You', 'And finally, it is handed over and '
              'recorded.')],
      frame=[['Change this', 'To this'],
             ['a plain verb', 'the passive: is received'],
             ['no order', 'first, then, after that, finally'],
             ['no gate', 'a once or until clause'],
             ['no record', 'and finally, it is recorded']],
      fig=F.contrast('A LIST AGAINST A PROCESS',
            'THE BARE LIST', ['Receive it.', 'Check it.',
                              'Pick it.', 'Hand it over.'],
            'THE DESCRIBED PROCESS', ['First, it is received.',
                                      'Then it is checked, before '
                                      'picking.',
                                      'Once checked again, it is '
                                      'released.',
                                      'Finally, it is recorded.'],
            'someone can reorder it', 'the order is fixed and '
            'written'),
      fig_cap='The same four actions. Only the described process '
              'tells a stranger what must come first.',
      checklist=['every plain verb became the passive',
                 'the order was made explicit with linkers',
                 'at least one gate was added',
                 'the process ended with a record']),
 dict(title='Describing a process, from a card', genre='role-play '
            'with a task',
      rubric='Take a process on a card and describe it aloud, in '
             'order, in the passive, with its gate.',
      how='Student A describes the process from the card; Student B '
          'listens and names the gate. Then swap cards.',
      model=[('You', 'First, the sample is received and labelled '
              'with a number.'),
             ('Listener', 'Received and numbered — the start.'),
             ('You', 'Then it is recorded, and once it is recorded, it '
              'is sent for testing.'),
             ('Listener', 'The gate: it is not sent until it is '
              'recorded.'),
             ('You', 'After it is tested, the result is read, '
              'checked, and finally released.'),
             ('Listener', 'And the whole thing is recorded.')],
      conv=['Lina Petrova', 'Petra Horakova'],
      conv_lines=[('L', 'First the sample is received and '
                        'numbered.'),
                  ('R', 'And the gate?'),
                  ('L', 'It is not sent for testing until it is '
                        'recorded.'),
                  ('R', 'Then tested, read, and recorded.')],
      cards=[dict(who='Process card 1', brief='The ordering of '
                  'stock: the shelf is counted, a low item is '
                  'marked, an order is raised, it is received and '
                  'checked against the order, then it is put away — '
                  'gate: nothing is put away until it is checked '
                  'against the order.'),
             dict(who='Process card 2', brief='A phone order for a '
                  'medicine: the call is taken, the name is written '
                  'down, it is read back to the caller, and only '
                  'once it is confirmed is it entered — gate: it is '
                  'not entered until it is read back and '
                  'confirmed.')],
      fig=F.step_sequence('A DESCRIBED PROCESS, IN FIVE MOVES',
            ['Start: what is received.',
             'Order: first, then, after that.',
             'The gate: once or until.',
             'End: finally, it is released.',
             'Record: the whole process is written down.'],
            stop_points=[2],
            note='The marked move is the gate. Your listener’s one '
                 'job is to catch it.'),
      fig_cap='Five moves. The gate is the move that makes it a '
              'safe process, not just an ordered one.',
      checklist=['the process was in a fixed order',
                 'the passive ran through it',
                 'the gate used once or until',
                 'it ended with a record']),
],

reading=[
 dict(title='Why a process is written in the passive, and in order',
      genre='textbook extract',
      fig=F.mini_table('A LIST AGAINST A PROCESS',
            ['A plain list', 'A described process'],
            [['actions in any order', 'steps in one fixed order'],
             ['no gates', 'checkpoints between steps'],
             ['names the doer', 'names the step, not the doer'],
             ['true for one person', 'true for whoever is on '
              'shift'],
             ['cannot be traced', 'recorded, so it can be walked '
              'backwards']],
            highlight=[1]),
      fig_cap='A list and a process are not the same document. The '
              'process carries order, gates, the passive, and a '
              'trail.',
      pre=dict(rubric='Look at the two columns. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What does a process have that a list does '
                      'not?',
                      'Why is a process true for more people than a '
                      'list?']),
      text=[
       'A new pharmacist learns the dispensing workflow as a set of '
       'actions: receive, check, pick, label, check again, release, '
       'record. Written as a plain list, those seven words look '
       'simple, almost obvious. This reading argues that the list '
       'is the least important part of what they are learning, and '
       'that the real lesson is hidden in how a process is '
       'described rather than in the steps themselves.',
       'Begin with order. A list is a set of things to do, and a '
       'list does not care which you do first; a shopping list is '
       'read in any order you like. A process is the opposite. In '
       'a process, each step depends on the step before it, and '
       'doing them out of order is not a small mess but an '
       'error. The record is read before the item is picked, not '
       'after, because the record may change the item or stop it at all. Reverse those two steps and you have picked '
       'something you should never have picked. So the first thing '
       'a described process carries, that a list does not, is an '
       'order that must be followed.',
       'The second thing is the gate. Between some steps sits a '
       'checkpoint: a point the work must pass before the next '
       'step is allowed to begin. The clearest one in dispensing '
       'is the second check. The prepared item is not released '
       'until a second person has checked it and signed. That '
       'small word “until” is doing heavy work. It does not say '
       '“the item is checked and released”, as if the two were a '
       'pair of equal steps. It says the release is locked, and '
       'the signing is the only key. A process without gates is '
       'just a sequence of hopes; a gate is where a process '
       'refuses to move on trust alone.',
       'The third thing is the one that confuses learners most: the '
       'passive voice. A workflow is written “the prescription is '
       'received”, never “the pharmacist receives the '
       'prescription”. At first this feels like a strange way to '
       'avoid naming people. But think about what a process '
       'description is for. It has to be true on every shift, for '
       'every person who will ever stand at that bench. The '
       'moment you write a name into a step, the description '
       'becomes false for everyone else and for every other day. '
       '“The prescription is received” is true whoever is on duty, '
       'this year and next. The passive is not hiding the person to be polite; it is saying, truly, that the person '
       'is not part of the step. The step is the same whoever '
       'performs it, and the description should say exactly that.',
       'The fourth thing is the record, and it is the one new '
       'starters value least and should value most. Every step is '
       'written down, with a time and a name, not so that someone '
       'is watched, but so that the whole process can be walked '
       'backwards weeks later. This is the audit trail: the same '
       'road as the process, read in the other direction. Describe '
       'it forwards to do it; read it backwards to understand what '
       'happened. A process you cannot trace afterwards is, in a '
       'real sense, a process that was never finished.',
       'Put the four together — order, gates, the passive, the '
       'record — and the plain seven-word list becomes something '
       'much larger. It becomes a safe, repeatable, teachable way '
       'of working that does not depend on any one person’s memory '
       'or mood. On a good day, a sharp memory can hold a list. On '
       'a bad day, memory is the first thing to go, and a described '
       'process is what remains standing when it does. '
       'That is why the describing matters more than the steps. '
       'The steps are easy to learn in an afternoon. The shape of '
       'a process — ordered, gated, nameless, traceable — is the '
       'thing a pharmacist carries from this bench to every other '
       'one they will ever stand at.'],
      source=('Standardised, documented workflows with built-in '
              'verification steps are the basis of safe dispensing.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='What are the seven actions of the workflow?  '
                       '(receive, check, pick, label, check again, '
                       'release, record)',
               pairs=[('Why does the order of steps matter?',
                       'each step depends on the one before; out of '
                       'order is an error'),
                      ('Why is the record read before the item is '
                       'picked?',
                       'it may change or stop the item'),
                      ('What work does the word “until” do at the '
                       'gate?',
                       'it locks the release; the signing is the '
                       'only key'),
                      ('Why is a workflow written in the passive?',
                       'so it is true for whoever is on shift — the '
                       'step, not the person'),
                      ('What is the audit trail?',
                       'the process read backwards — the same road, '
                       'the other way'),
                      ('Why does the describing matter more than the '
                       'steps?',
                       'the steps are easy; the shape is what you '
                       'carry everywhere')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a sentence.',
               example='Why name the step, not the doer?  (the step '
                       'is the same whoever does it)',
               pairs=[('Why is doing steps out of order an error, '
                       'not mess?',
                       'a later step can undo the safety of an '
                       'earlier one'),
                      ('Why is a gate more than an ordinary step?',
                       'it locks the process until a condition is '
                       'met'),
                      ('Why does a name make a workflow false?',
                       'it stops being true for everyone else and '
                       'every other day'),
                      ('Why value the record most, not least?',
                       'without it the process cannot be traced or '
                       'trusted')])),
 dict(title='One process, drawn two ways', genre='annotated '
            'workflow',
      fig=F.contrast('THE SAME WORKFLOW, TWO DESCRIPTIONS',
            'THE VAGUE DESCRIPTION', ['Someone takes the script.',
                                      'They sort it out.',
                                      'They check it if there is '
                                      'time.',
                                      'It goes out.'],
            'THE WORKING DESCRIPTION', ['First, the script is '
                                        'received and recorded.',
                                        'Then it is checked against '
                                        'the record.',
                                        'It is not released until a '
                                        'second check is signed.',
                                        'Finally, it is recorded.'],
            'a person, a maybe, no gate', 'the passive, a fixed '
            'order, a real gate'),
      fig_cap='The same work, described twice. Only one description '
              'could be handed to a stranger on their first day.',
      pre=dict(rubric='Look at the two descriptions. Find three '
                      'things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['which description names a person',
                      'which description has a real gate',
                      'which description could be followed by '
                      'someone']),
      text=[
       'Here is one dispensing workflow, written out twice. The '
       'work is the same both times; the difference is entirely '
       'in the describing, and that difference is the whole '
       'lesson.',
       'The unclear description reads the way people actually talk '
       'about their work: “Someone takes the script, they sort it '
       'out, they check it if there is time, and it goes out.” '
       'Every clause has a problem. “Someone takes it” names a '
       'person, so the sentence is only true when that someone is '
       'there. “They sort it out” hides a whole stage — picking, '
       'labelling, who knows what — behind three empty words. '
       '“They check it if there is time” turns the most important '
       'gate in the process into an optional extra. And “it goes '
       'out” has no gate at all. It carries no record, and no '
       'sense of what had to be true before it left.',
       'A new starter handed that description would learn almost '
       'nothing safe. They could not tell which steps were fixed '
       'and which were loose, where the gate was, or what to do '
       'when the afternoon got busy and there was, suddenly, no '
       'time to check “if there is time”. The unclear description is '
       'not a smaller version of the process; it is a different '
       'and more dangerous thing wearing the process’s clothes.',
       'Picture that new starter on their third day, with the '
       'unclear description in their head and a long queue in '
       'front of them. The phrase “if there is time” was the only '
       'guidance they were given about the second check, and now '
       'there is no time. So the check quietly drops. Nobody '
       'decided to drop it; the description simply never said it '
       'was fixed. This is the deepest problem with an unclear '
       'description: it does not fail loudly, with an error a '
       'manager can see across the room. It fails silently, by '
       'leaving the reader to guess which steps are solid and '
       'which can bend, and the guess always goes the same way '
       'under pressure. The steps that bend are the ones that '
       'cost time, and the costliest step of all is the one that '
       'protects the patient. So the silence is not empty. It '
       'does not leave the reader free to choose well; it leads '
       'them, step by quiet step, toward the one choice that '
       'should never be made. An unclear description does not just '
       'teach less than a clear one. It teaches the learner to let '
       'go of exactly the step that should never be let go.',
       'Now the working description. “First, the script is '
       'received and recorded.” The passive names the step, not the '
       'person, so it is true on every shift. “Then it is checked '
       'against the record” fixes the order and names the second '
       'stage instead of hiding it. “It is not released until a '
       'second check is signed” turns the unclear “if there is time” '
       'into a hard gate with the word “until” holding it shut. '
       'And “finally, it is recorded” closes the process with the '
       'trail that the unclear version forgot entirely.',
       'Notice what the working description gives a stranger that '
       'the unclear one cannot. It gives order, so they know what '
       'comes first. It gives a gate, so they know the one step '
       'that may never be skipped, least of all when busy. It '
       'gives the passive, so the description does not quietly '
       'become false the moment a different person is on duty. And '
       'it gives a record, so the work can be checked afterwards. '
       'Four gifts, and all four are missing in the unclear '
       'version.',
       'The rule behind the two descriptions is worth stating '
       'plainly, because it is the skill of the whole unit: '
       'describe the step, not the person; fix the order; name the '
       'gate; and close with the record. A description that does '
       'those four things can be handed to someone on their first '
       'morning and trusted. A description that does not is a '
       'story about the work, not a process someone can safely '
       'follow.'],
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='Why is “someone takes the script” a '
                       'problem?  (it is only true when that someone '
                       'is there)',
               pairs=[('Why is “someone takes the script” a '
                       'problem?',
                       'it names a person, so it is only true when '
                       'they are there'),
                      ('What does “they sort it out” hide?',
                       'a whole stage — picking and labelling — '
                       'behind empty words'),
                      ('What is wrong with “check it if there is '
                       'time”?',
                       'it turns the key gate into an optional '
                       'extra'),
                      ('How does the working version fix the gate?',
                       'with “until” — it is not released until the '
                       'check is signed'),
                      ('What four things does the working '
                       'description give a stranger?',
                       'order, a gate, the passive, and a record'),
                      ('What is the rule of the whole unit?',
                       'describe the step not the person; fix the '
                       'order; name the gate; close with the '
                       'record')])},
      post=dict(kind='short', rubric='What is wrong? Write the '
                                     'working version.',
               example='“They check it if there is time.”  (It is '
                       'not released until the second check is '
                       'signed.)',
               pairs=[('“Someone takes the script.”',
                       'First, the script is received and recorded.'),
                      ('“They sort it out.”',
                       'Then it is checked, picked, and labelled, in '
                       'that order.'),
                      ('“They check it if there is time.”',
                       'It is not released until the second check is '
                       'signed.'),
                      ('“It goes out.”',
                       'Finally, it is released and recorded.')])),
 dict(title='When steps can share a moment, and when they cannot',
      genre='explainer',
      fig=F.step_sequence('DEPENDENT STEPS AGAINST CONCURRENT '
                          'ONES',
            ['A depends on B: B must finish before A starts.',
             'The record is read before the item is picked — '
             'dependent.',
             'C and D depend on neither: they can run together.',
             'Two prescriptions for two patients — concurrent.',
             'The gate stays even when steps run side by side.'],
            note='Five lines. The question is always the same: does '
                 'this step need that one to finish first?'),
      fig_cap='Some steps must wait for each other; some need not. '
              'The gate does not care which — it holds either way.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and compare '
                   'with a process you know from your own life or '
                   'country.',
               items=['When must one step wait for another to '
                      'finish?',
                      'When can two steps safely happen at the same '
                      'time?'],),
      text=[
       'So far this unit has drawn a process as a single line: '
       'first this, then that, one step after another, each '
       'waiting for the one before. That picture is right for the '
       'heart of the dispensing process. But it is not the whole '
       'truth about how real work flows. A pharmacist who never '
       'sees the fuller picture will be confused the first time '
       'two things happen at once.',
       'Start with the strict case: dependent steps. Two steps are '
       'dependent when one cannot correctly start until the other '
       'has finished. The record must be read before the item is '
       'picked, because reading the record can change what you '
       'pick, or stop you picking at all. These two steps can '
       'never share a moment. Put them side by side and the whole '
       'point of reading first is lost. The time clause is the '
       'language for this: before the item is picked, the record '
       'is read; the item is not released until the check is '
       'signed. The words before and until are not decoration; '
       'they mark a real dependence that the process may not '
       'break.',
       'Now the looser case: concurrent steps. Two steps are '
       'concurrent when neither depends on the other, so they can '
       'happen at the same time without any loss of safety. While '
       'one prescription is waiting for its second check, the next '
       'patient’s prescription can be received and recorded. The two '
       'do not touch; nothing in the first depends on the second. '
       'A busy pharmacy is not one long single line but many short '
       'lines running beside each other, and a pharmacist who can '
       'see which steps are independent can keep several moving at '
       'once without ever crossing them.',
       'The risk, and the reason this distinction has to be '
       'taught rather than guessed, is that concurrency is '
       'tempting in exactly the wrong place. Under pressure, the '
       'mind looks for steps to overlap, and the second check sits '
       'there looking skippable — why not pick the next item while '
       'this one is “being checked”? The answer is that the check '
       'and the release are dependent, not concurrent. The release '
       'may not begin until the check has finished, and no amount '
       'of busyness turns a dependent pair into an independent '
       'one. The gate marks the dependence, and the gate does not '
       'move.',
       'This is why the small time clause matters more than it '
       'looks. “Once the check is signed, the item is released” is '
       'not just a tidy way to order two sentences. It is a claim '
       'about the world: these two steps are bound together and '
       'may not be pulled apart. Learn to hear the difference '
       'between a before or until that marks a real dependence and '
       'an order that is only a habit. That habit could, in truth, '
       'be relaxed. Hear the difference, and you have learned '
       'something close to the core of safe process design.',
       'There is also a quiet warning in all of this. A pharmacist '
       'who learns to spot concurrent steps becomes faster, and '
       'speed is good — but the same eye that spots a safe overlap '
       'can talk itself into an unsafe one. The habit of looking '
       'for steps to run together is useful everywhere except at '
       'the gate, and the gate is exactly where a tired mind most '
       'wants to use it. So the skill has two halves, not one. The '
       'first half is seeing which steps are truly separate. The '
       'second half, harder and more important, is refusing to '
       'apply that seeing to a pair the process has marked as '
       'dependent.',
       'Where your own workplace draws these lines — which steps '
       'it treats as strictly dependent, which it allows to run '
       'together, how it covers the bottleneck at the busy hour — '
       'is written in its own procedures, and your placement will '
       'teach you the local map. The portable skill is the '
       'question itself, which you can ask of any process anywhere: '
       'does this step truly need that one to finish first? If it '
       'does, name the gate and never move it. If it does not, let '
       'them run side by side and move faster, with no worry.'],
      source=('Understanding step dependencies and parallelisable '
              'tasks is central to safe, efficient workflow design.',
              'Common operations practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a short '
                                            'sentence.',
               example='When are two steps dependent?  (when one '
                       'cannot start until the other finishes)',
               pairs=[('When are two steps dependent?',
                       'when one cannot correctly start until the '
                       'other has finished'),
                      ('Why can the record and the picking never '
                       'share a moment?',
                       'reading the record can change or stop the '
                       'picking'),
                      ('When are two steps concurrent?',
                       'when neither depends on the other'),
                      ('Give an example of concurrent steps.',
                       'logging the next prescription while one '
                       'waits for its check'),
                      ('Why is concurrency tempting in the wrong '
                       'place?',
                       'under pressure the check and release look '
                       'skippable, but they are dependent'),
                      ('What is the portable question to ask of any '
                       'process?',
                       'does this step truly need that one to finish '
                       'first?')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in a short sentence.',
          how='Then say the dependent-or-concurrent rule in your '
              'own words.',
          example='All steps in a process must happen one at a '
                  'time.  —  false: independent steps can run '
                  'together',
          bank=['dependent steps', 'concurrent steps', 'the gate',
                'the portable question'],
          bank_head='The four ideas of the reading',
          pics=['send', 'counttriangle', 'tick', 'speech'],
          pairs=[('Dependent steps can never safely share a '
                  'moment.', 'true'),
                 ('The record and the picking are concurrent.',
                  'false — they are dependent; the record is read '
                  'first'),
                 ('Concurrency is safe everywhere, so overlap '
                  'freely.',
                  'false — the check and release are dependent and '
                  'may not overlap'),
                 ('A busy pharmacy is one single line of steps.',
                  'false — it is many short lines running beside '
                  'each other'),
                 ('The gate marks a real dependence between '
                  'steps.', 'true')])),
],

writing=[
 dict(title='The process, written out', genre='procedure',
      rubric='Write the dispensing process as a numbered procedure: '
             'ordered, in the passive, with its gate named.',
      how='Sequence linkers for the order, the passive for every '
          'step, and once or until for the gate.',
      fig=F.form_annotated('THE PROCEDURE, STEP BY STEP', 'FIVE '
            'STEPS',
            [('Receive', 'the passive: is received and recorded'),
             ('Check', 'checked against the record, before '
              'picking'),
             ('Prepare', 'picked and labelled'),
             ('The gate', 'not released until the second check is '
              'signed'),
             ('Record', 'the whole process is recorded')],
            callouts=[(3, 'the gate — use until, not and'),
                      (4, 'no record, no finished process')]),
      fig_cap='Five steps. The gate uses until; the last step is '
              'the trail.',
      model=['1. First, the prescription is received and recorded.',
             '2. Then it is checked against the patient’s record, '
             'before anything is picked.',
             '3. After that, the item is picked and labelled.',
             '4. It is not released until a second person has '
             'checked and signed it.',
             '5. Finally, the whole process is recorded, with a '
             'time and a name.'],
      scaffold=['Receive, in the passive', 'Check, with the order '
                'fixed', 'Prepare', 'The gate, with until', 'Record'],
      checklist=['every step used the passive',
                 'the order was fixed with linkers',
                 'the gate used until or once',
                 'the procedure ended with a record']),
 dict(title='Turning a unclear note into a process', genre='rewrite',
      rubric='A colleague left a unclear note of how something is '
             'done. Rewrite it as a described process.',
      how='In your own words, name each step in the passive, fix the '
          'order, add the gate, and close with the record.',
      fig=F.contrast('A VAGUE NOTE, REWRITTEN',
            'THE VAGUE NOTE', ['Someone takes the delivery.',
                               'They put it away.',
                               'Check it sometime.'],
            'THE PROCESS', ['First, the delivery is received and '
                            'checked against the order.',
                            'It is not put away until it matches.',
                            'Finally, the check is recorded.'],
            'a person and a maybe', 'the passive, a gate, a '
            'record'),
      fig_cap='The rewrite gives the delivery process what the note '
              'left out: order, a gate, and a trail.',
      model=['First, the delivery is received and opened.',
             'Then it is checked against the order, item by '
             'item.',
             'It is not put away until every item matches the '
             'order.',
             'If anything is missing, it is recorded and '
             'reported.',
             'Finally, the whole check is recorded, with a date.'],
      scaffold=['Receive, in the passive', 'Check against the '
                'order', 'The gate: not put away until it matches',
                'The exception', 'Record'],
      checklist=['each unclear verb became the passive',
                 'the order was made explicit',
                 'a gate was added with until',
                 'the process closed with a record']),
 dict(title='The one-paragraph process answer', genre='examination '
            'answer',
      rubric='Describe the dispensing process in a single short '
             'paragraph, as an exam answer might ask.',
      how='One paragraph, linkers carrying the order, the passive '
          'throughout, the gate named once. This is Unit 10’s '
          'skill, started here.',
      fig=F.mini_table('THE PARAGRAPH, PLANNED',
            ['Sentence', 'What it carries'],
            [['opener', 'the process named, and its start'],
             ['middle', 'the steps in order, in the passive'],
             ['the gate', 'the one step that may not be skipped'],
             ['close', 'the record, and why it matters']],
            highlight=[2]),
      fig_cap='Four sentences. The gate sentence is the one an '
              'examiner looks for.',
      model=['The dispensing process runs in a fixed order, from '
             'start to record. First, the prescription is '
             'received, recorded, and checked against the patient’s '
             'record. Then the item is picked and labelled, and it '
             'is not released until a second person has checked and '
             'signed it. Finally, the whole process is recorded, so '
             'that it can be traced afterwards.'],
      scaffold=['Open: name the process and its start', 'Middle: '
                'the steps in order', 'The gate, with until',
                'Close: the record'],
      checklist=['the paragraph kept a fixed order',
                 'the passive ran throughout',
                 'the gate was named with until',
                 'it closed on the record']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The process, rebuilt',
   kind='order', rubric='Put the six stages of the dispensing '
                        'process in order.',
   how='Then say which stage is the gate, and why it may not '
       'move.',
   example='The prescription is received.  —  1',
   bank=['received', 'checked', 'prepared', 'checked again',
         'released', 'recorded'],
   bank_head='The six stages these lines belong to',
   pics=['send', 'tick', 'form', 'door'],
   pairs=[('The prescription is received and recorded.', '1'),
          ('It is checked against the record.', '2'),
          ('The item is picked and labelled.', '3'),
          ('A second person checks and signs it.', '4'),
          ('It is released and handed over.', '5'),
          ('The whole process is recorded.', '6')],
   fig=F.step_sequence('THE PROCESS, IN ORDER',
     ['Received.', 'Checked.', 'Prepared.', 'Checked again.',
      'Released.', 'Recorded.'],
     stop_points=[3],
     note='The marked stage is the gate: nothing is released '
          'until it is signed.'),
   fig_cap='Six stages, once they are in the right order.'),
 dict(skill='listening', title='Four things from 9.3',
   kind='choice', rubric='Listen to 9.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='The second check is for   a) easy days   b) busy days '
           '  c) no days.   Answer: b',
   bank=['the busy day', 'the value', 'the bottleneck', 'the '
         'fix'],
   bank_head='The four things to listen for this time',
   pics=['flash', 'counttriangle', 'balance', 'tick'],
   pairs=[('A tired person reads what they   a) expect   b) doubt '
           '  c) forget   to see', 'a'),
          ('The temptation to skip rises as the check’s   a) cost '
           '  b) value   c) speed   rises', 'b'),
          ('A process is judged by its   a) average   b) worst   '
           'c) fastest   output', 'b'),
          ('The fix for the bottleneck is to   a) remove   b) '
           'add to   c) hide   the gate', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the whole argument', 'what a tired person reads'],
      ['the conclusion', 'when the check’s value is highest'],
      ['the mood', 'how a process is judged']]),
   fig_cap='The same argument, listened to for different '
           'things.'),
 dict(skill='speaking', title='The colleague who wants to overlap '
                              'the check',
   rubric='A colleague wants to pick the next item while this one '
          'is “being checked”, to save time. Explain why the '
          'check and the release cannot overlap.',
   how='Student B says: “It is being checked anyway — let me get '
       'ahead on the next one.” Three minutes, then swap.',
   model=[('Partner', 'It is being checked anyway. Let me get '
           'ahead and pick the next one.'),
          ('You', 'Pick the next patient’s item — that is fine, '
           'it is independent.'),
          ('You', 'But this item is not released until its check '
           'is signed.'),
          ('Partner', 'What is the difference? I am just saving '
           'time.'),
          ('You', 'The check and the release are dependent. One '
           'may not start until the other finishes.'),
          ('You', 'Overlap two patients, yes. Overlap a check and '
           'its own release, never.')],
   checklist=['the two patients were named as concurrent',
              'the check and release were named as dependent',
              'the gate word until or once was used',
              'the difference was made concrete, not just '
              'asserted'],
   fig=F.conversation('CONCURRENT OR DEPENDENT',
     dict(name='You', role='holding the gate', skin='3',
          hair='black', style='short', tunic='teal'),
     dict(name='The colleague', role='wanting to overlap', skin='2',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'It is being checked anyway. Let me pick the next '
       'one.'),
      ('L', 'The next patient’s item, yes — that is '
       'independent.'),
      ('L', 'But this one is not released until its check is '
       'signed.'),
      ('R', 'What is the difference?'),
      ('L', 'The check and the release are dependent. They may '
       'not overlap.')],
     note='Two patients can run side by side; a check and its '
          'own release cannot.'),
   fig_cap='The gate, explained as a dependence that may not be '
           'broken.'),
 dict(skill='writing', title='The process, as a line for a new '
                             'starter',
   rubric='Write the two sentences you would pin above the bench '
          'to tell a new starter the one rule of the process.',
   how='Not the whole procedure. The gate, in two lines a tired '
       'person can read in three seconds.',
   model=['Nothing is released until the second check is signed '
          '— by a different person, every time, however busy.',
          'When the queue is longest, the check matters most. '
          'The gate does not bend for a busy afternoon.'],
   scaffold=['The gate, as an until rule',
             'Why it holds hardest when busy'],
   checklist=['the gate used until',
              'the second person was named',
              'the busy-day case was covered',
              'it read in three seconds'],
   fig=F.mini_table('TWO LINES ABOVE THE BENCH',
     ['The rule', 'The reason'],
     [['nothing released until signed', 'a different person, '
       'every time'],
      ['the gate does not bend', 'busy is when it matters '
       'most'],
      ['a human rule', 'that the process exists to keep']],
     highlight=[1]),
   fig_cap='Two lines. The rule, and the reason it holds hardest '
           'exactly when you want to drop it.'),
 dict(skill='reading', title='Dependent, or concurrent?',
   kind='sort', rubric='Write D for steps that are dependent and C '
                       'for steps that can run at the same time.',
   columns=('D', 'C'),
   how='The test: can the second step start correctly before the '
       'first finishes? Then say the gate word for one D pair.',
   example='Read the record, then pick the item.  —  D',
   bank=['one needs the other first', 'neither needs the other',
         'a gate between them', 'side by side is safe'],
   bank_head='What a pair of steps can be',
   pics=['send', 'counttriangle', 'tick', 'balance'],
   pairs=[('Read the record, then pick the item.', 'D'),
          ('Log patient A’s script; record patient B’s script.', 'C'),
          ('Sign the second check, then release the item.', 'D'),
          ('Receive one delivery; answer the phone.', 'C'),
          ('Print the label, then stick it on.', 'D'),
          ('Shelve the morning stock; greet a customer.', 'C')],
   fig=F.contrast('THE TWO KINDS OF STEP PAIR',
     'DEPENDENT (A GATE)', ['Read, then pick.',
                            'Sign, then release.',
                            'Print, then stick.'],
     'CONCURRENT (SIDE BY SIDE)', ['Log A; record B.',
                                   'Receive; answer the phone.',
                                   'Shelve; greet.'],
     'one must finish first', 'neither waits for the other'),
   fig_cap='A dependent pair has a gate between it. A concurrent '
           'pair can run at once, and should, to save time '
           'safely.'),
],

fluency=dict(
  title='The process, three times',
  rubric='Describe the dispensing process out loud, to three '
         'different partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. Describe the same process every time. '
      'Nothing new goes in.',
  content=['First, the prescription is received and recorded.',
           'Then it is checked against the record, before '
           'picking.',
           'After that, the item is picked and labelled.',
           'Once it is labelled, it is checked again by a second '
           'person.',
           'It is not released until that check is signed.',
           'Finally, the whole process is recorded.'],
  words=['the process', 'the step', 'the stage', 'the checkpoint',
         'to receive', 'to check', 'to release', 'to record'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can describe a whole workflow cleanly — ordered with '
        'linkers, gated with once and until, kept in the passive, '
        'and closed with the record — so that a stranger could '
        'follow it.',
  ask='Which step fell out first when you spoke faster — and which '
      'one, if lost, breaks the safety of the whole process?',
  icons=['counttriangle', 'send', 'clock', 'door']),

cases_intro='Three short cases from real pharmacies. Each one can be '
            'answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words you '
            'need are under each case.',
cases=[
 dict(tier='B', title='The step that keeps getting skipped',
  situation=['On busy afternoons, one assistant has started '
             'releasing items before the second check is signed, '
             'to clear the queue. Nothing has gone wrong yet. She '
             'says the first check is careful enough, and the '
             'second is slowing everyone down.',
             'Lina has to explain why the gate cannot move, '
             'without simply giving an order.'],
  who=['Lina Petrova'],
  facts=['The second check is the gate of the process.',
         'It is being skipped at the busiest times.',
         'The busy time is when the first check is least '
         'reliable.',
         'Nothing has gone wrong — yet.'],
  question='What does Lina say, and what does she change about the '
           'process?',
  questions=['Why is the busy day the wrong day to skip the '
             'check?',
             'Why is “nothing has gone wrong yet” not a reason to '
             'keep skipping?',
             'What change fixes the real problem — the '
             'bottleneck?'],
  words=['the checkpoint', 'the step', 'the process', 'to release',
         'to check'],
  language=[('Holding the gate', ['The gate holds hardest exactly '
                                  'when you want to drop it.',
                                  'The busy day is when the first '
                                  'check is most likely to '
                                  'miss.']),
            ('Fixing the real problem', ['“Nothing yet” is luck, '
                                         'not a safe process.',
                                         'The fix is a second '
                                         'checker at the busy '
                                         'hour, not a skipped '
                                         'check.'])],
  how='In threes. Five minutes. One person states the gate rule '
      'and the process change in two sentences.',
  point='You can defend a checkpoint without giving an order — by showing it '
        'matters most at the very moment it feels skippable — and '
        'you fix the bottleneck by adding to the gate, never '
        'removing it.',
  ask='Say why the gate holds hardest on the busiest day, and name '
      'the change you would make.',
  note='The assistant is not careless; she is solving the queue '
       'with the only tool she can see. Give her a better tool: '
       'change the process, not the rule.',
  icons=['tick', 'balance', 'counttriangle', 'door'],
  guidance=('Common practice', 'Verification steps are retained '
            'under load; capacity is added rather than checks '
            'removed',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The process nobody wrote down',
  situation=['A long-serving colleague runs a particular process '
             '— handling a special order — entirely from memory. '
             'It works, but only he knows it. He is proud of this, '
             'and sees writing it down as a waste of time, or even '
             'a threat.',
             'Marcus wants the process written and standardised, '
             'without making the colleague feel replaced.'],
  who=['Marcus Oyelaran'],
  facts=['The process exists only in one person’s head.',
         'It works while he is there.',
         'No one else can run it, and it cannot be traced.',
         'He reads writing it down as being made '
         'replaceable.'],
  question='How does Marcus get the process written without losing '
           'the colleague?',
  questions=['Why is a process that lives in one head a risk?',
             'What does writing it down protect — including for '
             'him?',
             'How is his knowledge respected, not erased, by '
             'standardising it?'],
  words=['the process', 'the sequence', 'to record', 'the audit '
         'trail', 'to standardise'],
  language=[('Naming the risk', ['A process only you know stops '
                                 'the day you are away.',
                                 'Written down, it survives a '
                                 'holiday, an illness, a bus.']),
            ('Honouring the knowledge', ['Your way becomes the '
                                         'standard, in your '
                                         'words.',
                                         'Writing it down makes '
                                         'you the owner, not the '
                                         'bottleneck.'])],
  how='In threes. Five minutes. Draft the opening line of the '
      'written process together, in the passive.',
  point='You can standardise a one-person process by framing the '
        'writing as respecting the expert’s method, not replacing '
        'the expert — and by showing the risk a head-only process '
        'carries for everyone, including them.',
  ask='Say the sentence that turns “only I know this” into “let us '
      'make your way the standard”.',
  note='The colleague’s fear is real: in many places, writing '
       'things down has been used to replace people. Name that '
       'honestly, then show how ownership protects rather than '
       'erases.',
  icons=['book', 'send', 'person', 'counttriangle']),
 dict(tier='C', title='The two steps that could run together',
  situation=['A process has always been run as a single line: '
             'every step waits for the one before, even steps that '
             'do not depend on each other. On a busy day this is '
             'slow. A new starter asks why two independent steps '
             'cannot run at the same time.',
             'Petra has to decide which steps are truly dependent '
             'and which can safely be made concurrent.'],
  who=['Petra Horakova'],
  facts=['The process is run as one strict line.',
         'Some steps genuinely depend on each other.',
         'Some steps do not depend on each other at all.',
         'Treating independent steps as dependent wastes '
         'time.'],
  question='How does Petra decide which steps can run together, '
           'and which cannot?',
  questions=['What is the test for a real dependence?',
             'Which steps in dispensing may never be made '
             'concurrent?',
             'How does she speed the process without touching the '
             'gate?'],
  words=['the step', 'the sequence', 'the checkpoint',
         'concurrent', 'to trigger'],
  language=[('The test', ['Ask: can this step start correctly '
                          'before that one finishes?',
                          'If yes, they are independent and can '
                          'run together.']),
            ('Protecting the gate', ['The check and the release '
                                     'stay dependent, always.',
                                     'Speed comes from the loose '
                                     'steps, never the gated '
                                     'one.'])],
  how='In threes. Five minutes. Sort three step-pairs into '
      'dependent and concurrent, and say why.',
  point='You can make a process faster by letting truly '
        'independent steps run side by side — while keeping every '
        'real dependence, above all the gate, exactly where it '
        'is.',
  ask='Say the one test that decides whether two steps may run at '
      'the same time.',
  note='The new starter is right to ask: not every strict line is '
       'necessary. The skill is telling a real dependence from a '
       'mere habit — and never relaxing the gate in the process.',
  icons=['send', 'counttriangle', 'tick', 'clock']),
],

end_fig_title='A PROCESS, IN ONE PICTURE',
end_fig_steps=['Order: first, then, after that, finally — the steps '
               'in a fixed sequence.',
               'Gates: once and until — what must finish before the '
               'next step starts.',
               'The passive: is received, is checked, is released — '
               'the step, not the person.',
               'The checkpoint: the one step that gates the next, '
               'and may never be skipped.',
               'The record: every step written down, with a time '
               'and a name.',
               'The trail: the same road, read backwards, to see '
               'what was done.'],
end_fig_note='Six lines. If you remember one, remember the gate: '
             'once X is done, Y begins — and not before.',
end_fig_cap='The whole of Unit 9 on one page.',

p1_recap=['You have met the four features that make a list into a '
          'process: order, gates, the passive, and the record.',
          'You have met the idea under them: a process is described '
          'so that someone can follow it, on any day.'],
p1_ask='Which of the three warm-up questions was hardest to answer '
       'in English?',
p1_icons=['counttriangle', 'tick', 'form', 'book'],
p2_recap=['Eight terms you can now use: the process, the step, the '
          'stage, the checkpoint, to receive, to check, to release, '
          'to record.',
          'Ten sentences that describe a process from first step to '
          'last.'],
p2_ask='Which three of the eight terms would you need to describe '
       'one stage of a process?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['send', 'clock', 'tick', 'door'],
p4_recap=['Sequence linkers carry the order: first, then, after '
          'that, finally.',
          'Time clauses carry the gates: once, after, before, '
          'until — and the passive runs through all of it.'],
p4_ask='Describe one process from your own week using first, then, '
       'and once.',
p10_recap=['You can describe a whole process — ordered, gated, in '
           'the passive, recorded — so a stranger could follow it.',
           'You can tell a dependent pair of steps from a '
           'concurrent one, and protect the gate.',
           'Unit 10 asks you to put a process like this into a '
           'single examination paragraph.'],
p10_ask='Describe the dispensing process to the person next to '
        'you, in order, ending with the record.',
)

for _i, _pt in enumerate([
    'You now know what turns a list into a process: a fixed order, '
    'gates, the passive, and a trail that can be walked backwards.',
    'You now know the dispensing process stage by stage, and the '
    'one gate — the second check — that may never be skipped.',
    'You now know why the gate holds hardest on the busiest day, '
    'and why a process is judged by its worst output.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What are the four features of a '\
                           'process, and which turns a list into '\
                           'one?'
U['listening'][1]['ask'] = 'Where is the gate, and what word '\
                           'marks it?'
U['listening'][2]['ask'] = 'Why is the busy day the day the '\
                           'second check matters most?'

for _i, _pt in enumerate([
    'You can describe a whole process in order, in the passive, '
    'with its gate named.',
    'You can turn a plain list into a described process a stranger '
    'could follow.',
    'You can describe a process from a card, and hear the gate in '
    'someone else’s.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A process is a list with order, gates, the passive, and a '
    'record — and the describing matters more than the steps.',
    'One workflow described two ways: a unclear story, or an '
    'ordered, gated, traceable process a stranger could follow.',
    'Some steps are dependent and may never share a moment; some '
    'are concurrent and should run side by side — and the gate '
    'holds either way.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A written procedure fixes the order, keeps the passive, and '
    'names the gate with until.',
    'A unclear note becomes a process when you add order, a gate, '
    'and a record.',
    'A one-paragraph process answer carries the order, the '
    'passive, and the gate in four sentences.']):
    U['writing'][_i]['point'] = _pt
