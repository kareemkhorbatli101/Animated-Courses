# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=7,
level='B1.1',
allow=['crumble', 'crumbles', 'damp', 'cloudy', 'binder', 'enemy',
       'enemies', 'danger'],
title='Why a Form Fails',
strap='CEFR B1.1  ·  Grammar: because of, due to, as a result, so … that '
      ' ·  When a shape stops doing its job, and why',
threads={'domain': ['the failure', 'the cause', 'the result'],
         'function': ['naming a cause', 'naming a result', 'tracing why']},
can_do=['name the common ways a form fails: crumbling, settling, '
        'clouding, sticking',
        'link a cause to a result with because of, due to and as a '
        'result',
        'use so … that for a failure big enough to matter',
        'read a form and say what its warnings are protecting against',
        'route a failed form to its owner, and say what you saw, not what '
        'you guess'],
recycles='Unit 1’s excipients, each with a job, and Unit 6’s forms, each '
         'with its storage. A failure is a job undone.',
prepares='Unit 8, the laboratory report, where failures are measured, '
         'not just seen.',

warm=['Unit 1 said every part of a tablet has a job. What do you think '
      'happens when one part stops doing its job?',
      'A liquid looks cloudy; a tablet crumbles in the box. What is the '
      'form telling you?',
      'You see a failed form at the counter. What should you say — and '
      'what should you never guess?'],
warm_fig=F.mini_table('FOUR WAYS A FORM FAILS',
    ['The sign', 'What has gone wrong'],
    [['the tablet crumbles', 'the binder of Unit 1 has let go'],
     ['the liquid is cloudy', 'something has changed in the mix'],
     ['the cream has separated', 'the oil and water have parted'],
     ['the tablets stick together', 'damp has reached them'],
     ['the cause', 'usually storage, time, or a broken seal']],
    highlight=[4]),
warm_fig_cap='Four signs, one lesson: a form that looks wrong is '
             'telling you something true.',
warm_fig2=F.icon_cards('FIVE WORDS OF FAILURE',
    [('the failure','cross'),('the cause','flash'),('the result','send'),
     ('to crumble','mortar'),('to separate','clock')], cols=5,
    note='Five words. You will trace a failure from cause to result by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of four ways a form fails — a crumbling tablet, a '
             'cloudy liquid, a separated cream, stuck tablets — each with '
             'what has gone wrong, and the usual cause.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 7',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the failure', pos='noun', thread='domain',
      definition='a form that has stopped doing its job',
      example='A failure is a sign, not a surprise: something caused it.',
      collocation='a clear failure  ·  a form failure', recycle=[7, 8, 10]),
 dict(term='the cause', pos='noun', thread='domain',
      definition='the thing that made the failure happen',
      example='The cause is usually storage, time or a broken seal.',
      collocation='the likely cause  ·  find the cause', recycle=[7, 8, 9]),
 dict(term='the result', pos='noun', thread='domain',
      definition='what the cause leads to',
      example='Damp is the cause; sticking is the result.',
      collocation='as a result  ·  the result is', recycle=[7, 8, 10]),
 dict(term='the seal', pos='noun', thread='domain',
      definition='the closed top that keeps air and damp out',
      example='A broken seal lets the air in, and the air does the '
              'rest.',
      collocation='a broken seal  ·  the seal holds', recycle=[7, 9, 10]),
 dict(term='the damp', pos='noun', thread='domain',
      definition='water in the air — the enemy of many tablets',
      example='Damp reaches the tablets, and as a result they stick.',
      collocation='the damp gets in  ·  kept from damp', recycle=[7, 8, 9]),
 dict(term='to crumble', pos='verb', thread='function',
      definition='to break into powder when it should hold',
      example='The tablet crumbles because the binder has let go.',
      collocation='crumble in the box  ·  crumbles at a touch', recycle=[7, 8, 10]),
 dict(term='to separate', pos='verb', thread='function',
      definition='to part into layers that should stay mixed',
      example='The cream separates due to heat, so it is no longer one thing. '
              'In Unit 3 you separated two medicines in time, on purpose; '
              'here a cream separates by itself, which nobody wants.',
      collocation='separate into layers  ·  separated cream', recycle=[7, 9, 10]),
 dict(term='to report', pos='verb', thread='function',
      definition='to say what you saw, to its owner, without guessing',
      example='You report the failure; the pharmacist judges the cause.',
      collocation='report the failure  ·  report what you see', recycle=[7, 8, 9]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the expiry', definition='the date after which a form is no '
      'longer trusted',
      example='A form past its expiry may look fine and still have '
              'failed.'),
 dict(term='the batch', definition='the group of packs made together',
      example='A whole batch can share one fault.'),
 dict(term='to settle', definition='to sink to the bottom, for a liquid',
      example='A medicine that settles is why the label says shake '
              'well.'),
 dict(term='to discolour', definition='to change colour, as a warning',
      example='A tablet that has discoloured is reporting a change you '
              'cannot measure by eye.'),
 dict(term='the blister', definition='the sealed plastic-and-foil strip',
      example='A pressed-out blister is an open seal; the clock has '
              'started.'),
 dict(term='light-sensitive', definition='harmed by light, so kept in '
      'the dark',
      example='A light-sensitive form fails faster on a sunny shelf.'),
 dict(term='the quarantine shelf', definition='where a failed or doubted '
      'form waits',
      example='A doubted form goes to the quarantine shelf, labelled, '
              'until the pharmacist decides.'),
 dict(term='the fault', definition='the thing that is wrong, named '
      'plainly',
      example='Name the fault you see; leave the cause to the one who '
              'can test it.'),
 dict(term='tamper-evident', definition='made so that opening leaves a '
      'mark',
      example='A tamper-evident seal tells you if a pack has been '
              'opened before.'),
 dict(term='the recall', definition='when a maker calls a whole batch '
      'back',
      example='A recall is a failure found across many packs at once.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a failure from the sign to '
               'its owner, cause named carefully.',
phrases=[
 ('Naming the sign',
  ['The tablet crumbles at a touch.',
   'The liquid has gone cloudy, and the label says it should be '
   'clear.',
   'The cream has separated into two layers.']),
 ('Linking cause and result',
  ['Because of the damp, the tablets have stuck together.',
   'Due to a broken seal, the air got in.',
   'The seal was broken, and as a result the form failed.']),
 ('When it is serious',
  ['The tablet crumbled so completely that no dose was left whole.',
   'The change was so clear that I stopped and labelled the pack.']),
 ('Reporting it',
  ['I report what I see; the pharmacist judges the cause.',
   'Nothing from this pack goes out until it is checked.']),
],
phrase_note='Because of and due to take a noun; so … that takes a '
            'result. As a result opens a new sentence. Say what you see; '
            'leave the cause to the test.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the four-failures table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the failure', 'a form that has stopped doing its job'),
         ('the cause', 'the thing that made it happen'),
         ('the result', 'what the cause leads to'),
         ('the seal', 'the closed top that keeps air and damp out'),
         ('to crumble', 'to break into powder when it should hold'),
         ('to report', 'to say what you saw, without guessing')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='A failure is a sign, not a surprise.',
      how='The eight terms are on the preview page.',
      pairs=[('A ____________ is a sign, not a surprise.', 'failure'),
             ('The ____________ is usually storage, time or a broken '
              'seal.', 'cause'),
             ('Damp is the cause; sticking is the ____________.', 'result'),
             ('A broken ____________ lets the air in.', 'seal'),
             ('The ____________ reaches the tablets, and they stick.', 'damp'),
             ('The tablet ____________s because the binder let go.', 'crumble'),
             ('The cream ____________s into two layers.', 'separate'),
             ('You ____________ what you see; the pharmacist judges.', 'report')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='There is more than one good reason in some lines. Say yours '
          'out loud.',
      example='to crumble / to separate / to settle / the seal  —  the '
              'seal is a thing, not a failing',
      bank=['a way a form fails', 'a thing on the pack', 'a cause', 'a '
            'date or a place'],
      bank_head='The four groups these words fall into',
      pics=['cross', 'pillbottle', 'flash', 'calendar'],
      pairs=[('to crumble / to separate / to settle / the seal', 'the seal'),
             ('the seal / the blister / the batch / to report', 'to report'),
             ('the damp / the light / the heat / to crumble', 'to crumble'),
             ('the expiry / the batch / the recall / the cloudy', 'the cloudy'),
             ('report / check / label / the fault', 'the fault')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='a broken seal',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('a broken ____________', 'seal'),
             ('the damp gets ____________', 'in'),
             ('as a ____________', 'result'),
             ('crumble in the ____________', 'box'),
             ('separate into ____________', 'layers'),
             ('____________ what you see', 'report')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Name a sign.  (The tablet crumbles at a touch.)',
      how='Use the sentences from the preview page. Then say two of '
          'them again in your own words.',
      pairs=[('Name a sign.',
              'The tablet crumbles at a touch.'),
             ('Link a cause and result with because of.',
              'Because of the damp, the tablets have stuck together.'),
             ('Link them with due to.',
              'Due to a broken seal, the air got in.'),
             ('Link them with as a result.',
              'The seal was broken, and as a result the form failed.'),
             ('Say it with so … that.',
              'The change was so clear that I stopped and labelled the '
              'pack.'),
             ('Report it.',
              'I report what I see; the pharmacist judges the cause.')]),
],

g_point='because of, due to, as a result, so … that',
g_source='the cause-and-result sentences on the preview page',
g_rule=['Because of and due to take a noun or a noun phrase: because of '
        'the damp, due to a broken seal.',
        'Because (without of) takes a whole sentence: because the damp '
        'got in.',
        'As a result opens a new sentence and points back: the seal '
        'broke. As a result, the air got in.',
        'So … that joins a cause to how big the result is: so damp that '
        'the tablets stuck.',
        'Say what you see for certain; use likely or probably for the '
        'cause you cannot test.'],
g_mnemonic_title='FOUR WAYS TO SAY WHY',
g_mnemonic=[('because of + noun', 'the short cause',
             'Because of the damp…', 'flash'),
            ('due to + noun', 'the same, more formal',
             'Due to a broken seal…', 'form'),
            ('as a result', 'the new sentence',
             'As a result, it failed.', 'send'),
            ('so … that', 'cause tied to size',
             'So damp that they stuck.', 'counttriangle')],
g_mnemonic_cap='Short cause, formal cause, new sentence, sized result: '
               'four ways to trace a why.',
g_mnemonic_note='If you only learn one, learn because of + a noun. It '
                'is the shortest honest way to name a cause.',
g_fig=('TWO WAYS TO EXPLAIN A FAILURE', 'GUESSED',
       ['Somebody must have dropped it.', 'The factory made it wrong, '
        'probably.', 'It was always a bad batch.', 'These things just '
        'happen.'],
       'TRACED',
       ['The tablets stuck together because of the damp.',
        'Due to a broken seal, the air reached them.',
        'The cream was left warm; as a result it separated.',
        'The box was so wet that the label had lifted.'],
       'four guesses, no evidence',
       'four causes, each tied to what was seen'),
g_fig_cap='The left column guesses at blame. The right column traces '
          'what can be seen.',
g_tasks=[
 dict(kind='gap', rubric='Write because of, due to, as a result or so '
                         '… that.',
      example='Because of the damp, the tablets stuck.',
      pairs=[('____________ the damp, the tablets stuck together.', 'Because of'),
             ('____________ a broken seal, the air got in.', 'Due to'),
             ('The cream was left warm. ____________, it separated.', 'As a result'),
             ('The box was ____________ wet ____________ the label had '
              'lifted.', 'so, that'),
             ('____________ the light, the tablets had discoloured.', 'Because of'),
             ('The seal was gone, and ____________ the clock had '
              'started.', 'as a result')]),
 dict(kind='short', rubric='Turn the guess into a traced cause.',
      example='Somebody must have dropped it.  →  The blister was '
              'cracked, so the tablet had crumbled.',
      pairs=[('Somebody must have dropped it.',
              'The blister was cracked, and as a result the tablet '
              'crumbled.'),
             ('The factory made it wrong, probably.',
              'The seal was broken before it reached us.'),
             ('It was always a bad batch.',
              'The whole batch shares the fault, so it may be a batch '
              'problem.'),
             ('These things just happen.',
              'The form failed because of its storage.'),
             ('The liquid is cloudy for no reason.',
              'The liquid has gone cloudy, due to a change in the '
              'mix.'),
             ('It is too old, that is all.',
              'It is past its expiry, so it is no longer trusted.')]),
 dict(kind='short', rubric='Answer from the four-failures table at the '
                           'start of this unit.',
      example='Why does a tablet crumble?  (the binder has let go)',
      pairs=[('Why does a tablet crumble?', 'the binder of Unit 1 has let go'),
             ('What does a cloudy liquid mean?', 'something has changed in the mix'),
             ('Why does a cream separate?', 'the oil and water have parted'),
             ('Why do tablets stick together?', 'damp has reached them'),
             ('What is usually the cause?', 'storage, time, or a broken seal'),
             ('Which part of a tablet fails when it crumbles?', 'the binder')]),
 dict(kind='gap', rubric='One thing is wrong in each line. Write the '
                         'correction.',
      example='Because of the damp, the tablets stuck. — correct',
      pairs=[('Because of the damp got in, the tablets stuck.',
              'because the damp got in'),
             ('Due to it was warm, the cream separated.',
              'due to the heat'),
             ('The seal broke. As result, the air got in.',
              'As a result'),
             ('It was so damp the tablets stuck.', 'so damp that'),
             ('The tablets stuck because of damp got in.',
              'because the damp got in'),
             ('Due of a broken seal, the air got in.', 'Due to')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do '
             'the task before you listen, then the task while you '
             'listen, then the task after. The transcripts are at the '
             'back of this book, but do not read them first.',
listening=[
 dict(title='How forms fail', genre='lecture extract',
      what='the lecturer tracing failures back to Unit 1 and Unit 6',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('R', 'How does a tablet that worked stop '
                        'working?'),
                  ('L', 'A part stops doing its job — and every part '
                        'has one.'),
                  ('L', 'The binder lets go, and the tablet '
                        'crumbles.'),
                  ('L', 'The seal breaks, and the damp walks in.'),
                  ('L', 'None of it is a surprise. Each failure has a '
                        'cause.'),
                  ('R', 'And the cause is usually storage.')],
      conv_note='A student’s question, then five moves of answer.',
      conv_cap='Every failure traced to a job undone.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['The claim: a form fails when a part stops its job.',
             'The binder lets go: the tablet crumbles.',
             'The seal breaks: damp, air and light get in.',
             'The mix changes: the liquid clouds, the cream '
             'separates.',
             'The clock: time alone fails a form, slowly.',
             'The rule: name the sign, leave the cause to the '
             'test.'],
            note='Six moves. Listen for what time alone can do.'),
      fig_cap='The shape of the lecture, before you hear it.',
      script=[('Dr Ricci', 'Unit 1 built a tablet: every part with a job. Today we watch those jobs fail — and failure, you will see, is never a surprise.'),
              ('Dr Ricci', 'Start with the tablet. The binder holds '
               'the powder together. When the binder lets go — age, '
               'damp, a crack in the coating — the tablet crumbles. '
               'The sign is powder in the box; the cause is a job '
               'undone.'),
              ('Dr Ricci', 'Now the seal. A seal keeps out three '
               'enemies: air, damp and light. Break it, and all three begin their slow work: the damp sticks tablets, the air changes some medicines, the light changes the colour of others.'),
              ('Dr Ricci', 'Liquids fail differently. A mix is a '
               'held peace between things that would rather part. Warmth '
               'or time breaks the held peace: the cream separates into '
               'layers, the thick liquid settles so hard it will not '
               'shake back, the clear liquid clouds.'),
              ('Dr Ricci', 'The quietest enemy is time itself. Even sealed, even cool, a form slowly changes. That is what the expiry date is: the maker '
               'saying this far, and no further, do I trust it.'),
              ('Dr Ricci', 'Here is the sentence that matters most. '
               'You can see the sign — the powder, the cloud, the '
               'layers. You usually cannot see the cause. So you '
               'name what you see, and you let the test name the '
               'why.'),
              ('Dr Ricci', 'Why so careful? Because a guessed cause '
               'travels. Say a bad batch and a whole delivery is doubted on your word. Say the tablet crumbled and the seal was cracked, and you have reported only what your eyes saw.'),
              ('Dr Ricci', 'Some failures you can see; some you '
               'cannot. A tablet can be past its expiry, perfect to '
               'the eye, and changed inside. The date beats the look.'),
              ('Dr Ricci', 'So the professional habit is small and '
               'hard. See the sign. Name it plainly. Move the pack '
               'to the quarantine shelf, labelled. Report it to the '
               'pharmacist, who can test, judge and, if needed, '
               'start a recall.'),
              ('Dr Ricci', 'And the boundary returns. You may describe any failure and trace any cause you can see. What you may not do is decide a pack is safe again. That judgement, like '
               'the dose and the form, has an owner.'),
              ('Dr Ricci', 'In the tutorial you will look at real '
               'failed forms and trace each one: the sign, the '
               'likely cause, the careful word. Likely — because '
               'your eyes report, and the test decides.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a failure is.',
          how='The warm-up already asked this. Decide, then '
              'listen.',
          example='A failure is   a) a surprise   b) a job undone   '
                  'c) bad luck.   Answer: b',
          bank=['the binder', 'the seal', 'the mix', 'time'],
          bank_head='The four enemies of a form',
          pics=['mortar', 'pillbottle', 'clock', 'flash'],
          pairs=[('A broken seal lets in   a) only damp   b) air, '
                  'damp and light   c) nothing', 'b'),
                 ('A cream separates because of   a) heat or time   '
                  'b) the seal   c) the light', 'a'),
                 ('The expiry date beats   a) the test   b) the look '
                  '  c) the label', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Every part with a job.',
               pairs=[('The sign is powder in the box; the cause is a '
                       'job ____________.', 'undone'),
                      ('A seal keeps out three enemies: air, damp and '
                       '____________.', 'light'),
                      ('A mix is a ____________ between things that '
                       'would rather part.', 'held peace'),
                      ('That is what the ____________ date is.', 'expiry'),
                      ('You name what you see, and you let the '
                       '____________ name the why.', 'test'),
                      ('A guessed cause ____________.', 'travels')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What makes a tablet crumble?  (the binder '
                       'lets go)',
               pairs=[('What makes a tablet crumble?', 'the binder lets go'),
                      ('What three enemies does a seal keep out?', 'air, damp and light'),
                      ('What breaks a liquid’s held peace?', 'heat or time'),
                      ('What is the expiry date, in the maker’s '
                       'words?', 'this far, and no further, do I trust it'),
                      ('What do you name, and what does the test '
                       'name?', 'you name the sign; the test names the cause')])),
 dict(title='Three failed forms, traced', genre='tutorial exchange',
      what='Petra walking Marcus through three failures on the bench',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'Three packs, three failures. Trace the '
                        'first.'),
                  ('R', 'The tablets have stuck together.'),
                  ('L', 'Cause?'),
                  ('R', 'Likely the damp — the seal is split.'),
                  ('L', 'Good. Likely. Not certainly.'),
                  ('R', 'Because my eyes report; the test '
                        'decides.')],
      conv_cap='Three failures, each named by the eye, judged by the '
               'test.',
      fig=F.mini_table('THREE FAILURES ON THE BENCH',
            ['The sign', 'The likely cause', 'The careful word'],
            [['tablets stuck together', 'damp, split seal', 'likely'],
             ['liquid gone cloudy', 'a change in the mix', 'probably'],
             ['cream in two layers', 'left somewhere warm', 'may '
              'have']],
            highlight=[2]),
      fig_cap='Every cause wears a careful word. The word is the '
              'honesty.',
      script=[('Petra', 'Three packs on the bench. You trace each '
               'one. Sign first, cause second, and a careful word '
               'on the cause.'),
              ('Marcus', 'First pack. The tablets have stuck '
               'together in the blister.'),
              ('Petra', 'The sign is sticking. Now the cause.'),
              ('Marcus', 'Likely the damp. Look — the seal is split '
               'along the edge.'),
              ('Petra', 'Why likely, not certainly?'),
              ('Marcus', 'Because I can see the split seal and the '
               'stuck tablets. I cannot see the damp arriving. The '
               'test could.'),
              ('Petra', 'Good. Second pack.'),
              ('Marcus', 'The liquid has gone cloudy. The label says '
               'it should be clear.'),
              ('Petra', 'Cause?'),
              ('Marcus', 'Probably a change in the mix. But cloudy has more than one cause. I will not name just one.'),
              ('Petra', 'That restraint is the lesson. Third pack.'),
              ('Marcus', 'The cream has separated into two layers. '
               'It may have been left somewhere warm.'),
              ('Petra', 'May have been. You are getting careful.'),
              ('Marcus', 'Three signs, three likely causes, three '
               'careful words.'),
              ('Petra', 'Now the move. All three are failures. What '
               'happens to them?'),
              ('Marcus', 'Quarantine shelf, each one labelled with '
               'the sign I saw. Then the pharmacist.'),
              ('Petra', 'And what do you write on the label?'),
              ('Marcus', 'The sign, not the cause. Tablets stuck, '
               'seal split. Not damp — damp is my guess.'),
              ('Petra', 'A customer says: so the factory sent us bad '
               'medicine?'),
              ('Marcus', 'I would say: something has gone wrong with '
               'this pack, and we are checking why. I would not '
               'blame the factory on a split seal.'),
              ('Petra', 'Because the split could have happened '
               'where?'),
              ('Marcus', 'Anywhere on the journey. The van, the '
               'shelf, the drawer. The eye cannot say where.'),
              ('Petra', 'Write that in your notebook. The sign is '
               'yours; the cause is the test’s; the blame is '
               'nobody’s until we know.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a careful word '
                 'does.',
          how='Use the three-failures table. Decide, then listen.',
          example='A careful word   a) hides the cause   b) marks it '
                  'as a guess   c) blames the maker.   Answer: b',
          bank=['the sign', 'the cause', 'the careful word', 'the '
                'label'],
          bank_head='The four parts of tracing a failure',
          pics=['cross', 'flash', 'speech', 'pen'],
          pairs=[('Marcus says likely because   a) he is unsure of '
                  'the sign   b) he cannot see the cause arrive   '
                  'c) he is shy', 'b'),
                 ('On the label he writes   a) the cause   b) the '
                  'sign   c) the blame', 'b'),
                 ('The split seal could have happened   a) only at '
                  'the factory   b) anywhere on the journey   c) only '
                  'here', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Sign first, cause second.',
               pairs=[('I cannot see the damp ____________.', 'arriving'),
                      ('Cloudy has more than one ____________.', 'cause'),
                      ('That ____________ is the lesson.', 'restraint'),
                      ('The sign, not the ____________.', 'cause'),
                      ('I would not ____________ the factory on a '
                       'split seal.', 'blame'),
                      ('The blame is ____________ until we know.', 'nobody’s')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why does Marcus say likely?  (he cannot see '
                       'the cause arrive)',
               pairs=[('Why does Marcus say likely?', 'he can see the sign, not the cause arriving'),
                      ('Why not name one cause for the cloudy '
                       'liquid?', 'cloudy has more than one cause'),
                      ('What goes on the label?', 'the sign, not the cause'),
                      ('Where could the seal have split?', 'anywhere on the journey'),
                      ('Whose is the blame until they know?', 'nobody’s')])),
 dict(title='The pack a patient brought back', genre='counter '
            'conversation',
      what='Lina handling a returned pack with a worried patient',
      speakers=['Lina Petrova', 'Tarek Aziz'],
      conv_lines=[('R', 'My tablets have gone to powder. Is the '
                        'medicine poison now?'),
                  ('L', 'Not poison — but not to be taken. Let me '
                        'look.'),
                  ('R', 'What happened to them?'),
                  ('L', 'They have crumbled. The why, we check.'),
                  ('R', 'Did I do something wrong?'),
                  ('L', 'Let us find out together, without '
                        'blame.')],
      conv_cap='A frightened patient, a failed pack, and a calm '
               'trace.',
      fig=F.form_annotated('THE RETURNED PACK, HANDLED', 'WHAT LINA '
            'DOES, IN ORDER',
            [('Calm the fear', 'not poison — but not to be taken'),
             ('Name the sign', 'the tablets have crumbled'),
             ('Hold the cause', 'the why is for checking, not '
              'guessing'),
             ('Ask, not blame', 'where has the pack been kept?'),
             ('The next step', 'a fresh supply, and the pack to the '
              'pharmacist')],
            callouts=[(0, 'the fear comes first, always'),
                      (3, 'a question, never an accusation')]),
      fig_cap='Five moves. The fear is answered before the '
              'medicine.',
      script=[('Tarek', 'Look at these. My tablets have gone to '
               'powder in the packet. Is the medicine poison '
               'now?'),
              ('Lina', 'Let me see. No — not poison. But you are '
               'right not to take them.'),
              ('Tarek', 'They were fine last week.'),
              ('Lina', 'I believe you. What has happened is that '
               'they have crumbled — the sign is the powder.'),
              ('Tarek', 'Why? What did I do?'),
              ('Lina', 'That is the part we do not guess. Let me '
               'ask you some questions, not to blame you — to '
               'trace it.'),
              ('Tarek', 'All right.'),
              ('Lina', 'Where have they been kept?'),
              ('Tarek', 'The bathroom shelf. Near the shower.'),
              ('Lina', 'Thank you — that is useful, and common. '
               'Bathrooms are damp, and damp is hard on tablets. '
               'That may be part of it.'),
              ('Tarek', 'So it is my fault.'),
              ('Lina', 'No. Nobody tells people where to keep '
               'tablets, so the bathroom is where half the world '
               'keeps them. Now you know; that is all.'),
              ('Tarek', 'What happens now?'),
              ('Lina', 'Two things. You get a fresh supply today, '
               'kept somewhere dry this time — a bedroom drawer is '
               'perfect.'),
              ('Tarek', 'And the old ones?'),
              ('Lina', 'They go to our pharmacist with a label: '
               'crumbled, kept in a bathroom. She decides whether '
               'it is just this pack or something to report '
               'further.'),
              ('Tarek', 'You did not make me feel stupid.'),
              ('Lina', 'You brought a failed medicine back instead '
               'of taking it. That was exactly right. That is the '
               'opposite of stupid.'),
              ('Tarek', 'I nearly just swallowed the powder.'),
              ('Lina', 'And now you never will. The bathroom lesson is worth the whole pack. Tell your family too — they keep theirs there as well, I would guess. One shelf moved, and a whole house is safer.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what Lina does first.',
          how='Look at the five-move figure. Decide, then '
              'listen.',
          example='First Lina   a) blames the patient   b) calms '
                  'the fear   c) tests the pack.   Answer: b',
          bank=['the fear', 'the sign', 'the question', 'the next '
                'step'],
          bank_head='The four moves at the counter',
          pics=['tick', 'cross', 'speech', 'send'],
          pairs=[('Lina says the medicine is   a) poison   b) not '
                  'poison, but not to be taken   c) fine', 'b'),
                 ('She asks where the tablets were kept   a) to '
                  'blame   b) to trace   c) to delay', 'b'),
                 ('The old pack goes to   a) the bin   b) the '
                  'pharmacist, labelled   c) back on the shelf', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Not poison — but not to be taken.',
               pairs=[('The sign is the ____________.', 'powder'),
                      ('That is the part we do not ____________.', 'guess'),
                      ('Bathrooms are damp, and damp is hard on '
                       '____________.', 'tablets'),
                      ('The bathroom is where half the world keeps '
                       '____________.', 'them'),
                      ('A bedroom ____________ is perfect.', 'drawer'),
                      ('That was exactly ____________.', 'right')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What did Lina answer first?  (the fear — not '
                       'poison)',
               pairs=[('What did Lina answer first?', 'the fear — not poison, but not to be taken'),
                      ('Why did she ask where they were kept?', 'to trace, not to blame'),
                      ('Why is the bathroom a common place?', 'nobody tells people where to keep tablets'),
                      ('What does the patient get today?', 'a fresh supply, kept somewhere dry'),
                      ('What did the patient do right?', 'brought the failed pack back instead of taking it')])),
],

speaking=[
 dict(title='Tracing a failure, whole', genre='scripted model',
      rubric='Trace one failure in six sentences: the sign, the '
             'likely cause, the careful word, the move, the owner.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and trace a failure of your own choosing.',
      model=[('You', 'The sign is clear: the tablets have stuck '
              'together.'),
             ('You', 'Likely the damp — the seal is split along the '
              'edge.'),
             ('You', 'Likely, not certainly, because I cannot see '
              'the damp arrive.'),
             ('You', 'So the pack goes to the quarantine shelf, '
              'labelled with the sign.'),
             ('You', 'I write what I saw: stuck tablets, split '
              'seal. Not “damp”.'),
             ('You', 'And the pharmacist judges the cause — that is '
              'her job, not mine.')],
      conv=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'The tablets have stuck together.'),
                  ('R', 'Cause?'),
                  ('L', 'Likely the damp — the seal is split.'),
                  ('R', 'Likely. Good. Now the move.')],
      frame=[['Change this', 'To this'],
             ['stuck together', 'your own failure'],
             ['the damp', 'your own likely cause'],
             ['split seal', 'the thing you can actually see'],
             ['the pharmacist', 'your own responsible person']],
      fig=F.phrase_box('THE SIX SENTENCES', [
          ('The sign', ['The tablets have stuck together.']),
          ('The cause', ['Likely the damp — the seal is split.',
                         'Likely, because I cannot see it '
                         'arrive.']),
          ('The move', ['Quarantine shelf, labelled with the '
                        'sign.',
                        'I write what I saw, not what I guess.']),
          ('The owner', ['The pharmacist judges the cause.'])]),
      fig_cap='Six sentences. A failure traced, with the cause left '
              'carefully open.',
      checklist=['the sign was named for certain',
                 'the cause wore a careful word',
                 'the label carried the sign, not the guess',
                 'the cause was handed to its owner']),
 dict(title='The frightened return, across the counter',
      genre='register shift',
      rubric='A patient brings back a crumbled pack, afraid the '
             'medicine is now dangerous. Calm the fear and trace it '
             'without blame.',
      how='Your partner plays the patient and says once: “so it is '
          'my fault.” Answer both, with no technical words. Then run '
          'it again in your own words.',
      model=[('Patient', 'My tablets have gone to powder. Is it '
              'dangerous now?'),
             ('You', 'Not dangerous to touch — but not to take. You '
              'were right to bring it.'),
             ('You', 'What has happened is that they have crumbled. '
              'The why, we work out together.'),
             ('Patient', 'So it is my fault.'),
             ('You', 'No. Where were they kept — a bathroom, '
              'maybe?'),
             ('You', 'Bathrooms are damp, and nobody ever tells '
              'people that. Now you know; that is all.')],
      frame=[['Change this', 'To this'],
             ['gone to powder', 'the patient’s own words'],
             ['a bathroom', 'the likely place in your own town'],
             ['damp', 'your own plain cause'],
             ['now you know', 'your own kind closing']],
      fig=F.contrast('TWO ANSWERS TO “IS IT DANGEROUS?”',
            'THE COLD ONE', ['The product has degraded.',
                             'Storage was incorrect.',
                             'Do not take it.'],
            'THE WARM ONE', ['Not to take — and you were right to '
                             'bring it.',
                             'Let us find out why, together.',
                             'Bathrooms are damp; nobody tells '
                             'people. Now you know.'],
            'correct, and frightening', 'correct, and kind'),
      fig_cap='Both answers keep the person safe. Only one keeps '
              'them coming back.',
      checklist=['the fear was answered before the medicine',
                 'the blame was refused, plainly',
                 'the cause was traced as a shared question',
                 'the patient left informed, not made small']),
 dict(title='Reporting a failure up the line', genre='role-play with '
            'a task',
      rubric='You found three failed packs. Report them to the '
             'pharmacist: signs, likely causes, careful words — and '
             'the one that worries you.',
      how='Student A reports; Student B is the pharmacist and asks '
          'three questions from the card. Then swap cards.',
      model=[('You', 'Three failures on the quarantine shelf. Two '
              'look like single packs; one worries me.'),
             ('Pharmacist', 'The one that worries you — why?'),
             ('You', 'Three packs from the same batch, all cloudy. '
              'That is a pattern, not a bathroom.'),
             ('Pharmacist', 'Good eye. Signs on the labels?'),
             ('You', 'Signs only — cloudy, batch number noted. No '
              'cause written.'),
             ('Pharmacist', 'Then I can check the batch. That is '
              'exactly the report I need.')],
      conv=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'One failure worries me: three packs, one '
                        'batch, all cloudy.'),
                  ('R', 'A pattern, then.'),
                  ('L', 'Signs noted, batch numbers on the labels.'),
                  ('R', 'Then I can check it. Good report.')],
      cards=[dict(who='Pharmacist card 1', brief='Ask: which worries '
                  'you and why? one pack or many? what did you write '
                  'on the labels?'),
             dict(who='Pharmacist card 2', brief='Ask: any shared '
                  'batch number? any shared storage? did a patient '
                  'already take one?')],
      fig=F.step_sequence('THE REPORT, IN FOUR MOVES',
            ['The signs, each on its label.',
             'The single packs, named as single.',
             'The pattern, named as a pattern — same batch.',
             'The causes left open, for the test.'],
            stop_points=[3],
            note='The marked move is the one that starts a recall: a '
                 'pattern, seen and said.'),
      fig_cap='Four moves. The third is the one that protects more '
              'than one patient.',
      checklist=['every label carried a sign, not a cause',
                 'single packs and patterns were told apart',
                 'the shared batch number was the key fact',
                 'no cause was decided — only reported']),
],

reading=[
 dict(title='A failure is a job undone', genre='textbook extract',
      fig=F.mini_table('THE JOB, AND THE FAILURE',
            ['The part (Unit 1)', 'Its job', 'The failure when it '
             'stops'],
            [['the binder', 'holds the powder', 'the tablet '
              'crumbles'],
             ['the coating', 'protects and seals', 'damp and light '
              'get in'],
             ['the mix (a liquid)', 'keeps things together', 'it '
              'clouds or separates'],
             ['the seal', 'keeps air out', 'the clock starts '
              'early'],
             ['time itself', 'nothing — it only passes', 'the quiet '
              'failure the date names']],
            highlight=[4]),
      fig_cap='Every failure is a part that has stopped doing its '
              'Unit 1 job.',
      pre=dict(rubric='Look at the table. Find two things before you '
                      'read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What is the binder’s job, and its failure?',
                      'Which failure has no part to blame — only '
                      'time?']),
      text=[
       'Unit 1 taught you that every part of a form has a job: the '
       'binder holds, the coating protects, the filler gives size. '
       'This unit is the same lesson read backwards. A failure is '
       'simply one of those jobs, undone — and once you see it that '
       'way, no failure is a surprise.',
       'Take the commonest: a tablet that crumbles. In Unit 1 the '
       'binder was the part that held the powder together. When a '
       'tablet crumbles, the binder has let go — because of age, '
       'because of damp reaching it through a cracked coating, '
       'because of a crack from being dropped. The sign is powder; '
       'the cause is the binder letting go; and behind the cause '
       'is usually storage or time.',
       'The coating’s failure is quieter and more serious. A '
       'coating protects the medicine and, on many tablets, seals '
       'it from air and light. A scratched or cracked coating does '
       'not always look dramatic, but it opens a door, and what '
       'comes through the door — damp, air, light — does its work '
       'unseen. This is why a tablet can look almost perfect and '
       'still have failed.',
       'Liquids fail by coming apart. A mix holds together things '
       'that would rather separate, and heat or time can break '
       'that hold. A cream splits into layers; a cloudy liquid '
       'that should be clear has had something change in it; a '
       'thick liquid settles so hard that no shaking brings it back. '
       'Each is the same story: the thing that kept the mix one '
       'thing has stopped.',
       'It helps to picture the coating as the tablet’s coat and roof at once. A whole coating keeps the weather out: the damp that would soften the powder, the air that would change the medicine, the light that would change its colour. A scratch is a hole in the roof. Nothing may happen for weeks, and then one wet day the inside is harmed, with no mark on the outside to warn you. That is the quiet trouble with coatings, and the reason a tablet that looks whole can still have failed.',
       'And then there is the failure with no part to blame. Time '
       'alone changes a form, slowly, even when the seal holds and '
       'the shelf is cool and dark. Nothing was done wrong; the '
       'medicine simply aged. That is exactly what the expiry date '
       'is for — the maker drawing a line and saying, up to here I '
       'have tested it, and no further will I promise.',
       'Notice too that most real failures have two causes sitting on each other: a weakness and a trigger. The seal was already thin, and then the bathroom was damp. The coating was scratched, and then the month was hot. This is why one pack can fail while its neighbour on the same shelf does not: they met different triggers, or started with different weaknesses. It is also why the eye alone so rarely gets the whole story — it sees the end of a chain whose first links are long gone.',
       'One more thing links all of these failures: a form fails most where it is weakest, and every form has a different weak point. A tablet’s weak point is its coating and its binder; a liquid’s is the held peace of its mix; a cream’s is the line between its oil and its water. Learn the weak point of a form and you can almost predict how it will fail — which is the quiet skill behind a good eye at the counter. It is no secret skill; it is simply Unit 1, remembered well.',
       'So read any failure as Unit 1 in reverse. Name the sign '
       'you can see. Name the part whose job has ended, if you can. '
       'And stop there — because the jump from the broken part to '
       'the certain cause usually needs a test, not an eye. The '
       'reading of the failure is yours; the proving of the cause '
       'is not.'],
      source=('Dosage-form degradation traces to specific '
              'component or storage failures.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is a failure, in one phrase?  (a job '
                       'undone)',
               pairs=[('What is a failure, in one phrase?', 'a job undone'),
                      ('What has let go when a tablet crumbles?', 'the binder letting go'),
                      ('Why is a cracked coating serious?', 'it opens a door to damp, air and light, unseen'),
                      ('How do liquids fail?', 'by coming apart — the mix stops holding'),
                      ('What fails a form with no part to blame?', 'time itself'),
                      ('Where should the reading stop?', 'at the sign and the part — the cause needs a test')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why can a tablet look perfect and still '
                       'fail?  (a cracked coating works unseen)',
               pairs=[('Why can a tablet look perfect and still '
                       'fail?',
                       'the coating’s failure works unseen'),
                      ('Why is a failure never a surprise?',
                       'it is a known part with a known job, undone'),
                      ('Why does the expiry date exist?',
                       'time alone ages a form, even stored well'),
                      ('Why stop at the part, not the cause?',
                       'the jump to the certain cause needs a '
                       'test')])),
 dict(title='One failure, followed to its owner', genre='worked '
            'example',
      fig=F.step_sequence('THE FAILURE, STEP BY STEP',
            ['A patient returns a pack: the tablets have crumbled.',
             'The sign is named: powder, not whole tablets.',
             'The visible facts: a cracked blister, a bathroom '
             'shelf.',
             'The careful cause: likely damp — not certainly.',
             'The pack is quarantined, labelled with the sign '
             'alone.',
             'The pharmacist judges, and decides pack or batch.'],
            stop_points=[4],
            note='The marked step is where the student stops: a '
                 'likely cause, never a certain one.'),
      fig_cap='One returned pack, six steps, and a cause left open '
              'for the test.',
      pre=dict(rubric='Look at the steps. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['what is written on the label',
                      'where the student stops',
                      'who decides pack or batch']),
      text=[
       'Here is one failure followed all the way, at its true speed. A patient comes to the counter with a pack '
       'of tablets that have turned, in part, to powder. Watch '
       'where the trace goes, and where it stops.',
       'The first move is not the medicine; it is the fear. A '
       'patient holding a failed pack is often frightened — poison, '
       'harm, their own fault. So the first sentence answers the '
       'fear: not to be taken, but not dangerous to have touched, '
       'and well done for bringing it back. Everything else works '
       'better once the fear is down.',
       'Then the sign, named plainly: the tablets have crumbled. '
       'Powder where there should be whole tablets. This is a fact, '
       'visible to both of you, and naming it together makes the '
       'patient a partner in the trace rather than its subject.',
       'Pause on why the fear comes first, because it is easy to skip. A frightened person does not hear facts; they hear the voice. If the first thing a student does is reach for the pack with a worried face, the patient reads danger, whatever words follow. If the first thing is a calm sentence — not to take, but you were right to bring it — the patient’s shoulders drop, and only then can the real work of tracing begin. The order is not politeness; it is what makes the rest possible.',
       'Then the visible facts around the sign. The blister, looked '
       'at, shows a crack. The question — where have they been '
       'kept? — brings the answer bathroom shelf. Both of these are '
       'things that can be seen or simply reported: a crack, a '
       'place. Neither is a cause yet. They are the materials a '
       'cause will later be built from.',
       'And watch how naming the sign together changes the room. “Your tablets have crumbled” is not a verdict handed down; it is a fact two people can both see, laid on the counter between them. From that moment the patient is helping to trace a problem rather than waiting to be told what they did wrong. The small grammar of it matters: what has happened, not what you did. The first invites a partner; the second hunts for someone to blame.',
       'Now the careful step. Damp in a bathroom is a good, common '
       'explanation for crumbled tablets — but it is likely, not '
       'certain. The crack might have let it in; the tablets might '
       'have been failing already; the batch might carry a fault. '
       'The honest word is likely, and the honest act is to write, '
       'on the label, only what was seen: crumbled; cracked '
       'blister; kept in a bathroom. Not the word damp, which is '
       'the guess.',
       'Watch, finally, what the student does NOT do, because the restraint is the whole lesson. They do not weigh the tablets to see how much medicine is left — that is the bench’s tool, not theirs. They do not phone the maker to complain — that is the pharmacist’s call, after a judgement. They do not reassure the patient that it is “probably nothing” — because they do not know that, and a false calm is its own small harm. Each of these is a door the student leaves shut, not from fear but from training: the counter’s job is to see clearly and hand on faithfully, and a careful, honest hand-off is worth far more than a brave guess.',
       'And then the hand-off, which is the whole point. The pack '
       'goes to the pharmacist, who can do what the counter cannot: '
       'weigh whether this is one pack that met a damp bathroom, or '
       'one of several that share a batch and a fault worth '
       'reporting. The student’s six careful steps are exactly what '
       'make that judgement possible — and the patient, meanwhile, '
       'goes home with a fresh supply and one piece of knowledge no '
       'leaflet gave them: not the bathroom.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the first sentence answer?  (the '
                       'fear)',
               pairs=[('What does the first sentence answer?', 'the fear'),
                      ('What makes the patient a partner?', 'naming the visible sign together'),
                      ('What are the crack and the bathroom?', 'visible facts — materials for a cause, not a cause'),
                      ('What is the honest word for the cause?', 'likely'),
                      ('What is written on the label?', 'only what was seen — not the word damp'),
                      ('What can the pharmacist weigh that the counter cannot?', 'one pack, or a batch')])},
      post=dict(kind='short', rubric='What is wrong? Write the '
                                     'careful version.',
               example='“The damp did it.”  (likely the damp — write '
                       'the crack and the bathroom, not the guess)',
               pairs=[('“The damp did it.”',
                       'likely the damp — the label says crumbled, '
                       'cracked blister, bathroom'),
                      ('“It is a factory fault.”',
                       'maybe — only a shared batch would point '
                       'there'),
                      ('“Tell the patient off for the bathroom.”',
                       'trace it kindly — nobody told them'),
                      ('“Decide it is just this pack and bin it.”',
                       'the pharmacist decides pack or batch')])),
 dict(title='Why the eye reports and the test decides',
      genre='professional guidance',
      fig=F.mini_table('WHAT THE EYE DOES, AND DOES NOT',
            ['The eye can', 'The eye cannot'],
            [['see the sign: powder, cloud, layers', 'see the cause '
              'arrive'],
             ['see a crack, a split seal', 'know when the crack '
              'happened'],
             ['read the batch number and date', 'know if the whole '
              'batch is affected'],
             ['notice a pattern across packs', 'prove the pattern is '
              'one fault'],
             ['report all of this, carefully', 'decide the pack is '
              'safe again']],
            highlight=[4]),
      fig_cap='The eye is a fine witness and a poor judge. The unit '
              'keeps them apart.',
      pre=dict(rubric='Answer from your own sense of it, before the '
                      'reading argues.',
               how='One minute with your partner, in your own words. '
                   'Then read, and compare with how recalls are '
                   'handled in your own country.',
               items=['Why might a guessed cause be more dangerous '
                      'than no cause?',
                      'What can one careful pair of eyes do that a '
                      'test cannot?'],),
      text=[
       'Every unit of this book draws a line between what you may '
       'see and what you may decide. In this one the line runs '
       'between the eye and the test, and it is worth going slowly, because failures tempt the eye to jump.',
       'Start with what the eye is very good at: noticing. A '
       'practised eye catches the powder in the blister, the cloud '
       'in the clear liquid, the two layers in the cream, the '
       'split along the seal. More than that, it catches patterns a single test never would: three cloudy bottles from one batch is a sentence the eye can write and the laboratory cannot guess. The eye is the '
       'front line, and a careful eye is worth a great deal.',
       'But noticing is not proving. The eye sees the split seal; '
       'it cannot see the damp cross it, or say whether that '
       'happened in the factory, the van, the shop or the '
       'bathroom. It sees the powder; it cannot weigh what is '
       'left of the medicine. The step from I see a crack to the '
       'damp harmed this is a step across the line, and it '
       'usually needs a test — a measurement, a batch record, a '
       'maker’s data — that no eye carries.',
       'It is worth naming why the eye is such a good front line, because it is earned. A single test looks at a single sample and answers a single question very precisely. The eye, by contrast, ranges wide: it has seen a thousand normal packs, so a wrong one jumps out; it has stood on the shop floor for weeks, so it remembers the cloudy bottle from two weeks ago. That memory for the ordinary, and the odd, is something no single test owns — and it is exactly what catches a batch fault before it grows.',
       'This is why a guessed cause is more dangerous than an '
       'honest gap. Say the batch is bad and you may trigger a '
       'doubt that pulls good medicine off shelves across a city, '
       'on nothing but your eye. Say the patient stored it wrong '
       'and you may miss a real batch fault that will reach the '
       'next patient too. The guess does not just risk being '
       'wrong; it sends a wrong confidence travelling, and wrong '
       'confidence is expensive to call back.',
       'The opposite mistake is worth a word too, because it is just as real. A student so afraid of guessing that they report nothing — only “a pack looked a bit off” — is as unhelpful as the one who guesses wildly. Careful is not empty. The careful report is full of seen facts: the exact sign, the batch number, the crack, the storage, the pattern if there is one. It withholds only the one thing the eye cannot supply — the tested cause. Rich in facts, narrow in verdict: that is the whole craft.',
       'So the discipline is the same shape as the dose and the '
       'form: report richly, decide narrowly. Describe every sign, '
       'note every visible fact, name the likely cause with its '
       'careful word, mark every pattern — and then stop, at the '
       'edge where proving begins. The pharmacist, with the tests '
       'and the records and, where needed, the maker, does the '
       'deciding. A recall, when it comes, rests on exactly the '
       'careful eyes that refused to guess.',
       'None of this makes the eye less important; it makes it more. A system that trusts its front-line eyes, and trains them to report well and stop cleanly, catches more real faults than one that waits for the bench to find everything alone. The eye and the test are not rivals. They are the two halves of one careful habit, and the line between them is not a wall but a hand-off — witness to judge, every time.',
       'Where your own country draws the line — who may quarantine, '
       'who reports to who, who orders a recall — is written in '
       'its law and your pharmacy’s rules, and your placement will '
       'teach you the map. The portable habit is this: be the best '
       'witness in the building, and leave the verdict to the '
       'bench.'],
      source=('Quality defects are reported on observation; '
              'causation and recall decisions rest with '
              'pharmacists and regulators.',
              'General professional principle, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the eye superb at?  (noticing)',
               pairs=[('What is the eye superb at?', 'noticing — signs and patterns'),
                      ('What can the eye catch that a single test '
                       'cannot?', 'a pattern across packs — one batch'),
                      ('What is the step across the line?', 'from I see a crack to the damp did this'),
                      ('Why is a guessed cause dangerous?', 'it sends a wrong confidence travelling'),
                      ('What is the discipline’s shape?', 'report richly, decide narrowly'),
                      ('What does a recall rest on?', 'careful eyes that refused to guess')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the witness-not-judge rule in your own '
              'words.',
          example='The eye can prove the cause.  —  false: it '
                  'witnesses the sign, not the cause',
          bank=['the noticing', 'the pattern', 'the jump', 'wrong '
                'confidence'],
          bank_head='The four ideas of the reading',
          pics=['person', 'superimposed', 'cross', 'flash'],
          pairs=[('A careful eye can catch a pattern across '
                  'packs.', 'true'),
                 ('The eye can say when a seal split.',
                  'false — it sees the split, not the when'),
                 ('A guessed cause is safer than an honest gap.',
                  'false — it sends wrong confidence travelling'),
                 ('The discipline is report richly, decide '
                  'narrowly.', 'true'),
                 ('The student orders the recall.',
                  'false — the pharmacist and regulator do')])),
],

writing=[
 dict(title='The quarantine label', genre='label',
      rubric='Write the label for a failed pack going to the '
             'quarantine shelf: sign, visible facts, date, your '
             'name — no cause.',
      how='It must tell the pharmacist exactly what you saw, and '
          'nothing you guessed. Short, in pen.',
      fig=F.form_annotated('THE LABEL, LINE BY LINE', 'FOR THE '
            'QUARANTINE SHELF',
            [('The sign', 'crumbled / cloudy / separated / stuck'),
             ('The visible facts', 'cracked blister, split seal, '
              'where kept'),
             ('The batch and date', 'batch number, expiry — copied, '
              'not judged'),
             ('No cause', 'write damp nowhere; it is the guess'),
             ('Your name and the date', 'so the trace has a '
              'start')],
            callouts=[(0, 'the plainest word for what you see'),
                      (3, 'the line that keeps you a witness')]),
      fig_cap='Five lines in pen. The missing line — the cause — is '
              'the point.',
      model=['Sign: tablets crumbled — powder in the blister.',
             'Seen: one blister cracked; patient kept pack in a '
             'bathroom.',
             'Batch: [number copied]. Expiry: [date copied].',
             'Cause: not stated — for pharmacist to judge.',
             'Found by: L. Petrova, Tuesday.'],
      scaffold=['The sign', 'What you saw around it',
                'Batch and expiry, copied', 'Cause: not stated',
                'Your name and the date'],
      checklist=['the sign is one plain word',
                 'only visible facts are listed',
                 'the batch and expiry are copied exactly',
                 'the cause line says not stated']),
 dict(title='The returned-pack note for the pharmacist',
      genre='incident note',
      rubric='Write the five-line note that goes with the pack: what '
             'the patient brought, what you saw, what you did, what '
             'they got, what you need checked.',
      how='Facts and times. The careful word on the cause. End with '
          'the one question only the pharmacist can answer.',
      fig=F.contrast('TWO NOTES',
            'THE GUESS', ['Damp ruined these tablets.',
                          'The patient stored them badly.',
                          'Just a bad pack, I think.'],
            'THE WITNESS', ['Tablets crumbled; blister cracked; kept '
                            'in a bathroom.',
                            'Likely damp — but I did not write that '
                            'on the label.',
                            'Please check: one pack, or shared '
                            'batch?'],
            'blame, decided by an eye', 'facts, judged by the '
            'bench'),
      fig_cap='The witness note names the sign and asks the '
              'question. The guess answers it too soon.',
      model=['A patient returned a pack of tablets, part crumbled to '
             'powder.',
             'Seen: one cracked blister; patient reports keeping it '
             'in a bathroom.',
             'Done: pack quarantined, labelled with the sign; '
             'patient given a fresh supply and dry-storage advice.',
             'Cause: likely damp — not written on the label, not '
             'certain.',
             'Please check: is this one pack, or does the batch '
             'number match others?'],
      scaffold=['What came back', 'What you saw', 'What you did',
                'The careful cause', 'The question for the bench'],
      checklist=['the sign and visible facts came first',
                 'the careful word marked the cause',
                 'what the patient got was recorded',
                 'the note ends with the batch question']),
 dict(title='The plain page: storing medicines at home',
      genre='plain-language explanation',
      rubric='Write five plain sentences for the waiting room: '
             'where medicines like to live, and where they do '
             'not.',
      how='No technical terms. No fear. A busy adult reads it once '
          'and moves the pills out of the bathroom.',
      fig=F.contrast('ONE MESSAGE, TWO VOICES',
            'THE LECTURE', ['Store in a cool, dry place away from '
                            'humidity and light.',
                            'Avoid elevated-humidity '
                            'environments.',
                            'Observe storage conditions on the '
                            'label.'],
            'THE WAITING-ROOM CARD', ['Keep medicines somewhere dry '
                                      '— not the bathroom.',
                                      'Damp is their enemy; the '
                                      'bathroom is the dampest '
                                      'room.',
                                      'A bedroom drawer is almost '
                                      'always right.'],
            'true, and ignored', 'the same truth, and acted on'),
      fig_cap='Both are correct. Only one moves the pills tonight.',
      model=['Medicines like to live somewhere cool, dry and out '
             'of the light.',
             'Damp is their quiet enemy — and the bathroom is the '
             'dampest room in the house.',
             'A bedroom drawer or a kitchen cupboard away from the '
             'cooker is almost always right.',
             'Always keep them in their own pack, with the label — '
             'the pack is part of how they stay good.',
             'And if a medicine ever looks or smells different, do '
             'not take it — bring it to us, and we will sort it '
             'out.'],
      scaffold=['Where they like to live', 'Damp and the bathroom',
                'A good place instead', 'Keep the pack',
                'If it looks wrong, bring it in'],
      checklist=['no technical term appears anywhere',
                 'the bathroom is named as the problem',
                 'a real, easy place is suggested',
                 'the last line opens the door for a return']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The trace, rebuilt',
   kind='order', rubric='Put the six steps of tracing a returned '
                        'failure in order.',
   how='Then say which step people skip, and what the skipping '
       'costs.',
   example='Answer the fear first.  —  1',
   bank=['the fear', 'the sign', 'the facts', 'the careful cause',
         'the label', 'the owner'],
   bank_head='The six steps these lines belong to',
   pics=['tick', 'cross', 'pen', 'person'],
   pairs=[('Answer the fear: not to take, not to be afraid.', '1'),
          ('Name the sign: powder, cloud, layers.', '2'),
          ('Note the visible facts: crack, storage.', '3'),
          ('Name the likely cause — with its careful word.', '4'),
          ('Label with the sign, never the guess.', '5'),
          ('Hand it to the pharmacist to judge.', '6')],
   fig=F.step_sequence('THE TRACE, IN ORDER',
     ['Fear.', 'Sign.', 'Facts.', 'Likely cause.', 'Label.',
      'Owner.'],
     stop_points=[4],
     note='The marked step is where honesty lives: likely, never '
          'certainly.'),
   fig_cap='Six steps, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 7.1',
   kind='choice', rubric='Listen to 7.1 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='A seal keeps out   a) one enemy   b) three enemies   '
           'c) none.   Answer: b',
   bank=['the binder', 'the three enemies', 'time', 'the recall'],
   bank_head='The four small things to listen for this time',
   pics=['mortar', 'flash', 'clock', 'send'],
   pairs=[('A guessed cause   a) stays put   b) travels   c) '
           'helps', 'b'),
          ('A tablet past its expiry can be   a) always obviously '
           'bad   b) perfect to the eye and changed inside   c) '
           'fine forever', 'b'),
          ('The quietest enemy is   a) damp   b) light   c) '
           'time', 'c'),
          ('What may the student never do?   a) describe a failure '
           '  b) decide a pack is safe again   c) label it', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the four failures', 'what time alone can do'],
      ['the signs', 'why a guessed cause travels'],
      ['the boundary', 'what the expiry date really is']]),
   fig_cap='The same lecture, listened to for different '
           'things.'),
 dict(skill='speaking', title='The customer who blames the '
                              'factory',
   rubric='A customer with one failed pack is sure the maker sent '
          'poison and wants to warn everyone online. Trace it '
          'honestly without feeding the fear.',
   how='Student B pushes twice: “the factory did this!” and “I am '
       'warning people tonight.” Three minutes, then swap.',
   model=[('Partner', 'The factory sent us poison — I am posting '
           'about it tonight.'),
          ('You', 'Something has gone wrong with this pack, and we '
           'are checking why.'),
          ('You', 'But I cannot blame the factory from a split '
           'seal — that could have happened anywhere on the '
           'way.'),
          ('Partner', 'So you are defending them.'),
          ('You', 'No — I am being fair to the facts. If the batch '
           'is at fault, the check finds it, and then everyone is '
           'warned properly.'),
          ('You', 'A guess online warns nobody and frightens '
           'everybody. The check is the real warning.')],
   checklist=['the failure was taken seriously, not dismissed',
              'the factory was not blamed on a split seal',
              'the pattern-versus-pack idea was offered',
              'the check was named as the real warning'],
   fig=F.conversation('THE BLAME, SLOWED DOWN',
     dict(name='You', role='pharmacy student', skin='2',
          hair='black', style='short', tunic='teal'),
     dict(name='The customer', role='angry, ready to post',
          skin='4', hair='brown', style='tied', tunic='plum'),
     [('R', 'The factory sent poison — I am posting tonight.'),
      ('L', 'Something went wrong here, and we are checking '
       'why.'),
      ('L', 'I cannot blame the factory from a split seal.'),
      ('R', 'So you defend them.'),
      ('L', 'I am fair to the facts. The check is the real '
       'warning — a guess online warns nobody.')],
     note='The failure is real; the blame is not yet earned.'),
   fig_cap='The blame slowed to the speed of the evidence.'),
 dict(skill='writing', title='The same failure, for the batch '
                             'record',
   rubric='Write the two lines a failure adds to the shop’s batch '
          'record, so a pattern could be seen later.',
   how='Not the patient note — this is for the record a future '
       'pharmacist searches. Batch number, sign, date. Nothing '
       'else.',
   model=['[Batch number] — one pack returned, tablets crumbled; '
          'cracked blister; patient storage (bathroom). Tue.',
          '[Batch number] — flagged for watch: second return from '
          'this batch would be a pattern. L.P.'],
   scaffold=['The batch line: number, sign, visible facts, date',
             'The watch line: what a second return would mean'],
   checklist=['the batch number leads the line',
              'the sign and visible facts are named',
              'no cause is recorded as fact',
              'the watch line makes a future pattern findable'],
   fig=F.mini_table('TWO RECORDS, TWO READERS',
     ['The patient note', 'The batch record'],
     [['the fear, answered', 'no fear — just the number'],
      ['what they got', 'what a pattern would look like'],
      ['likely cause', 'no cause, only the sign'],
      ['one patient', 'every future patient on this batch']],
     highlight=[3]),
   fig_cap='The batch record is written for a reader who does not '
           'exist yet.'),
 dict(skill='reading', title='Sign, or cause?',
   kind='sort', rubric='Write SI for something the eye can see '
                       '(a sign or a fact) and CA for a cause only a '
                       'test can prove.',
   columns=('SI', 'CA'),
   how='The test: could you point at it in the pack? Then rewrite '
       'one CA line as a careful, likely sentence.',
   example='The tablets have crumbled.  —  SI',
   bank=['a sign', 'a visible fact', 'a proven cause', 'a guess'],
   bank_head='What the eye can and cannot give',
   pics=['cross', 'pillbottle', 'flash', 'speech'],
   pairs=[('The tablets have crumbled.', 'SI'),
          ('The damp got in and harmed them.', 'CA'),
          ('The blister is cracked.', 'SI'),
          ('The whole batch is faulty.', 'CA'),
          ('The liquid is cloudy.', 'SI'),
          ('The factory made it wrong.', 'CA')],
   fig=F.contrast('WHAT THE EYE GIVES',
     'SIGNS AND FACTS', ['Crumbled tablets.', 'A cracked '
                         'blister.', 'A cloudy liquid.'],
     'CAUSES (FOR THE TEST)', ['The damp did it.', 'A bad batch.',
                               'A factory fault.'],
     'point at them in the pack', 'prove them on the bench'),
   fig_cap='The left column you can see. The right column you can '
           'only check.'),
],

fluency=dict(
  title='The failure, three times',
  rubric='Trace one failed form out loud, to three different '
         'partners.',
  how='Four minutes with the first partner, three with the '
      'second, two with the third. Trace the same failure every '
      'time. Nothing new goes in.',
  content=['Open with the sign: the tablets have crumbled to '
           'powder.',
           'The visible facts: a cracked blister, and a bathroom '
           'shelf.',
           'The careful cause: likely the damp — not certainly.',
           'Because of the damp, probably, the binder let go.',
           'So the pack goes to quarantine, labelled with the '
           'sign.',
           'And the pharmacist judges the cause — and whether it '
           'is one pack or a batch.'],
  words=['the failure', 'the cause', 'the result', 'the seal',
         'the damp', 'to crumble', 'to separate', 'to report'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can trace any failure from sign to owner, naming the '
        'cause carefully — which is exactly what lets a pharmacist '
        'tell one bad pack from a bad batch.',
  ask='Which careful word fell off first when you spoke faster, '
      'and what did its sentence then claim?',
  icons=['cross', 'flash', 'send', 'tick']),

cases_intro='Three short cases from the first term. Each one can '
            'be answered in more than one way. Work in threes. '
            'Say what you would do, and give a reason every time. '
            'The words you need are under each case.',
cases=[
 dict(tier='B', title='The pack that looks fine but is out of '
                      'date',
  situation=['A patient brings back a pack that looks perfect — '
             'whole tablets, clear coating, no sign of anything '
             'wrong. But it is four months past its expiry, and '
             'they want to keep using it: “it looks fine, why '
             'waste it?”',
             'Lina knows the hardest failures are the ones the '
             'eye cannot see.'],
  who=['Lina Petrova'],
  facts=['The tablets look perfect.',
         'They are four months past expiry.',
         'Time can change a form with no visible sign.',
         'The patient’s good sense — don’t waste — is '
         'reasonable.'],
  question='How does Lina explain a failure that cannot be seen?',
  questions=['Why is “it looks fine” not enough here?',
             'What is the expiry date, in words the patient will '
             'accept?',
             'How does she respect the don’t-waste good sense while '
             'refusing the tablets?'],
  words=['the expiry', 'the failure', 'to look', 'the date', 'to '
         'report'],
  language=[('Naming the invisible', ['The look is not the '
                                      'whole story — some '
                                      'failures cannot be '
                                      'seen.',
                                      'The expiry date is the '
                                      'maker saying: after this, '
                                      'I no longer promise.']),
            ('Honouring the good sense', ['You are right to hate '
                                        'waste — so let us stop '
                                        'it happening: a repeat '
                                        'you actually use before '
                                        'it expires.'])],
  how='In threes. Five minutes. One person writes the '
      'expiry-date sentence, word for word.',
  point='You can refuse a perfect-looking pack by explaining the '
        'one failure the eye cannot catch.',
  ask='Say the expiry-date sentence out loud — the maker’s '
      'promise, ended.',
  note='The patient is not silly; “it looks fine” is a good '
       'rule for most things. The lesson is that medicines are '
       'not most things.',
  icons=['calendar', 'tabletpill', 'speech', 'tick'],
  guidance=('Common practice', 'Expired medicines are not '
            'supplied, regardless of appearance',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The classmate who writes the cause on '
                      'the label',
  situation=['A classmate on placement labels every quarantined '
             'pack with the cause: “damp”, “heat”, “old stock”. '
             'He is quietly proud of it — “I am saving the pharmacist time by doing all the thinking for her.”',
             'Marcus sees that the labels look helpful and are '
             'quietly dangerous.'],
  who=['Marcus Oyelaran'],
  facts=['The cause labels look efficient and confident.',
         'The causes are guesses, not tested.',
         'A written cause becomes a fact nobody checked.',
         'He means to help, not to mislead.'],
  question='How does Marcus show him that a written guess is '
           'worse than a blank?',
  questions=['What does a label saying “damp” claim that the '
             'student cannot know?',
             'How could a confident wrong label mislead the '
             'pharmacist?',
             'What should the label say instead, and why is it '
             'more helpful?'],
  words=['the cause', 'the sign', 'to report', 'likely', 'the '
         'label'],
  language=[('Crediting the aim', ['Wanting to save her time is '
                                   'the right good sense.']),
            ('Showing the danger', ['But “damp” on the label is '
                                    'a guess dressed as a fact — '
                                    'and she may trust it.',
                                    'Write the sign instead: '
                                    'stuck tablets, split seal. '
                                    'That she can build on; your '
                                    'guess she has to '
                                    'unpick.'])],
  how='In threes. Five minutes. Rewrite one of his cause labels '
      'as a sign label, together.',
  point='You can help a pharmacist more with a plain sign than '
        'with a confident guess — the sign is something to build '
        'on; the guess is something to undo.',
  ask='Say one label both ways — “damp” then the sign version — '
      'and say which helps more.',
  note='His heart is right and his labels are wrong. The fix '
       'keeps the helpfulness and removes the guess.',
  icons=['pen', 'cross', 'person', 'tick']),
 dict(tier='C', title='The three cloudy bottles nobody '
                      'connected',
  situation=['Over two weeks, three patients return cloudy '
             'bottles of the same liquid. Each was handled '
             'separately, by different people, each treated as a '
             'one-off and quietly replaced. Nobody wrote the '
             'batch number down.',
             'Rosa, tidying the quarantine shelf, finds all '
             'three — and a cold feeling.'],
  who=['Rosa Almeida'],
  facts=['Three cloudy bottles, same liquid, two weeks.',
         'Each was treated as a single pack.',
         'No batch numbers were recorded.',
         'A pattern unseen by one person is visible across '
         'three.'],
  question='What does Rosa do now, and what does the shop change '
           'so it never happens again?',
  questions=['Why did three separate good decisions add up to '
             'one bad outcome?',
             'What can Rosa still recover from the three '
             'bottles?',
             'What one habit would have caught this on bottle '
             'two?'],
  words=['the batch', 'the pattern', 'to report', 'the record',
         'the failure'],
  language=[('Recovering the pattern', ['Three bottles, one '
                                        'liquid, two weeks — '
                                        'that is a pattern, not '
                                        'three accidents.',
                                        'If the batch numbers '
                                        'match, this goes to the '
                                        'pharmacist as one '
                                        'report, today.']),
            ('Fixing the habit', ['From now, every failure gets '
                                  'its batch number on the '
                                  'label — so the shelf can see '
                                  'what no single person '
                                  'can.'])],
  how='In threes. Five minutes. Agree the one-sentence new rule '
      'for the quarantine shelf.',
  point='You can turn three missed one-offs into one real '
        'report — and a single habit, the batch number, would '
        'have caught it sooner.',
  ask='Say the new quarantine-shelf rule out loud, in one '
      'sentence.',
  note='Nobody here was careless; each decision was fine alone. '
       'The failure was the shop’s memory, and the batch number '
       'is the fix.',
  icons=['liquidbottle', 'superimposed', 'pen', 'send']),
],

end_fig_title='A FAILURE, IN ONE PICTURE',
end_fig_steps=['A form fails when a part stops doing its Unit 1 '
               'job.',
               'The sign is what the eye sees: powder, cloud, '
               'layers, sticking.',
               'The cause is usually storage, time, or a broken '
               'seal — linked with because of and due to.',
               'The careful word stays on the cause: likely, '
               'probably, may have.',
               'The label and the record carry the sign, never '
               'the guess.',
               'The eye reports; the test decides — and the '
               'pharmacist owns the verdict.'],
end_fig_note='Six lines. If you only remember one, remember: the '
             'eye reports, the test decides.',
end_fig_cap='The whole of Unit 7 on one page.',

p1_recap=['You have met the four common failures and read them '
          'as jobs undone.',
          'You have met the rule the unit stands on: say what you '
          'see, not what you guess.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['cross', 'flash', 'send', 'pillbottle'],
p2_recap=['Eight terms you can now use: the failure, the cause, '
          'the result, the seal, the damp, to crumble, to '
          'separate, to report.',
          'Ten sentences that carry a failure from its sign to '
          'its owner.',
          'One rule to keep: the eye reports, the test decides.'],
p2_ask='Which three of the eight terms would you need to trace a '
       'crumbled tablet?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p3_icons=['cross', 'flash', 'pen', 'speech'],
p4_recap=['Because of and due to take a noun; so … that takes a '
          'sized result; as a result opens a new sentence.',
          'Say what you see for certain; say likely for the cause '
          'you cannot test.'],
p4_ask='Trace one everyday failure — a broken thing at home — '
       'with because of and so … that.',
p10_recap=['You can trace a failure from sign to owner, calm a '
           'frightened return, and refuse a perfect-looking '
           'expired pack.',
           'You can write the quarantine label, the returned-pack '
           'note, and the batch record.',
           'Unit 8 measures what this unit only sees — the '
           'laboratory report, where the test finally decides.'],
p10_ask='Trace a failure for the person next to you, from '
        'memory, ending with the owner.',
)

for _i, _pt in enumerate([
    'You now know the four enemies — binder, seal, mix, time — '
    'and that every failure is a job undone.',
    'You now know the careful word: likely, because the eye sees '
    'the sign but never the cause arriving.',
    'You now know the counter order: answer the fear, name the '
    'sign, trace without blame.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What can time alone do, and why does '\
                           'the date beat the look?'
U['listening'][1]['ask'] = 'Why does Marcus say likely, and what '\
                           'goes on the label?'
U['listening'][2]['ask'] = 'What did Lina answer first, and what '\
                           'did the patient do right?'

for _i, _pt in enumerate([
    'You can trace a failure in six sentences, the cause left '
    'carefully open.',
    'You can calm a frightened return and refuse blame while '
    'tracing the why.',
    'You can report failures so a pharmacist can tell one bad '
    'pack from a bad batch.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A failure is Unit 1 read backwards: a known part, with a '
    'known job, undone.',
    'One returned pack, traced to its owner, stops exactly where '
    'the eye stops and the test begins.',
    'The eye is the best witness in the building and a poor '
    'judge — report richly, decide narrowly.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A quarantine label carries the sign and the visible facts — '
    'and never the cause.',
    'A returned-pack note ends with the one question only the '
    'bench can answer.',
    'A waiting-room card moves the pills out of the bathroom '
    'tonight.']):
    U['writing'][_i]['point'] = _pt
