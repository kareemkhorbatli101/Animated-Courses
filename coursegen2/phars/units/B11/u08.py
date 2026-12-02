# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=8,
level='B1.1',
allow=['passive', 'sample', 'samples', 'lab', 'staff', 'participle',
       'noon', 'panic'],
title='The Laboratory Report',
strap='CEFR B1.1  ·  Grammar: the passive — was measured, is tested, '
      'were found  ·  Reading a result that a test, not an eye, '
      'decided',
threads={'domain': ['the sample', 'the test', 'the result'],
         'function': ['reading the passive', 'reading a number against a '
                      'range', 'saying who decides']},
can_do=['read the parts of a laboratory report in order',
        'understand the passive: what was done, not who did it',
        'read a result against its range, and say pass or fail '
        'plainly',
        'tell a measured result from a seen sign — Unit 7, finished',
        'say who reads the report for a patient, and route it there'],
recycles='Unit 7’s eye that reports and test that decides. The report '
         'is the test, speaking at last.',
prepares='Unit 9, where a whole process is described step by step, in '
         'the same passive voice.',

warm=['Unit 7 said the eye reports and the test decides. What do you '
      'think a test’s answer looks like, written down?',
      'A report says “the sample was tested”, not “Dr Ricci tested the '
      'sample”. Why leave the person out?',
      'A number on a report means little alone. What does it need '
      'beside it to mean anything?'],
warm_fig=F.mini_table('ONE LABORATORY REPORT, SIX PARTS',
    ['Part', 'What it holds'],
    [['the sample', 'what was taken, and when'],
     ['the test', 'what was measured'],
     ['the result', 'the number that came back'],
     ['the range', 'the numbers a normal result sits between'],
     ['the flag', 'high, low, or normal — the quick mark'],
     ['the sign-off', 'who checked and released it']],
    highlight=[3]),
warm_fig_cap='Six parts. The result means nothing until it is read '
             'against the range.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE REPORT',
    [('the sample','drop'),('the test','counttriangle'),
     ('the result','form'),('the range','balance'),
     ('to measure','counttriangle')], cols=5,
    note='Five words. You will read a whole report with them by the end '
         'of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the six parts of a laboratory report: the '
             'sample, the test, the result, the range, the flag, and '
             'the sign-off.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 8',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the sample', pos='noun', thread='domain',
      definition='the small amount taken to be tested',
      example='The sample was taken on Monday and tested on Tuesday.',
      collocation='take a sample  ·  the blood sample', recycle=[8, 9, 10]),
 dict(term='the test', pos='noun', thread='domain',
      definition='the measuring the laboratory does',
      example='The test measures one thing, precisely.',
      collocation='run a test  ·  the test result', recycle=[8, 9, 10]),
 dict(term='the result', pos='noun', thread='domain',
      definition='the number the test gives back',
      example='A result is read against its range, never alone. In Unit 7 a '
              'result was what a cause led to; here it is the number a test '
              'gives back.',
      collocation='the result came back  ·  read the result', recycle=[8, 9, 10]),
 dict(term='the range', pos='noun', thread='domain',
      definition='the numbers a normal result sits between',
      example='Inside the range is normal; outside it is flagged. In Unit 4 '
              'the range was what an entry allows; here it is where a normal '
              'result sits.',
      collocation='the normal range  ·  within range', recycle=[8, 9, 10]),
 dict(term='the flag', pos='noun', thread='domain',
      definition='the quick mark: high, low, or normal',
      example='The flag is a help, not the whole answer; read the '
              'number too.',
      collocation='a high flag  ·  flagged high', recycle=[8, 9, 10]),
 dict(term='to measure', pos='verb', thread='function',
      definition='to find a number by testing, not by looking',
      example='What is measured can be trusted; what is guessed cannot.',
      collocation='measure the level  ·  carefully measured', recycle=[8, 9, 10]),
 dict(term='to release', pos='verb', thread='function',
      definition='to check a report and let it go out, signed',
      example='A result is released only after it is checked.',
      collocation='release the result  ·  checked and released', recycle=[8, 9, 10]),
 dict(term='to interpret', pos='verb', thread='function',
      definition='to say what a result means for a patient',
      example='The report is read by the student; it is interpreted by '
              'the prescriber.',
      collocation='interpret the result  ·  for the prescriber to '
                  'interpret', recycle=[8, 9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the units', definition='what a number is counted in — never '
      'leave them off',
      example='A number without its units is only half a result.'),
 dict(term='the reference range', definition='the full name for the '
      'range',
      example='The reference range may differ by age and by sex.'),
 dict(term='high / low', definition='the two ways out of the range',
      example='High and low both mean “outside” — in different '
              'directions.'),
 dict(term='the specimen', definition='another word for the sample',
      example='Specimen and sample mean the same; the report may use '
              'either.'),
 dict(term='the collection time', definition='when the sample was '
      'taken — it can change the reading',
      example='Some results depend on the collection time, so it is '
              'always written.'),
 dict(term='haemolysed', definition='a spoiled blood sample that cannot '
      'be trusted',
      example='A haemolysed sample is rejected, not reported.'),
 dict(term='the repeat', definition='a second test, when the first is '
      'doubted',
      example='A surprising result often earns a repeat before '
              'anything else.'),
 dict(term='the trend', definition='the story three results tell that '
      'one cannot',
      example='A single result is a point; the trend is the line.'),
 dict(term='critical', definition='a result so far out it is phoned, '
      'not posted',
      example='A critical result is phoned to the clinician the same '
              'hour.'),
 dict(term='the requesting clinician', definition='the person who asked '
      'for the test and reads it for the patient',
      example='The report goes back to the requesting clinician, who '
              'owns what it means.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They read a report from the sample to '
               'the owner, number against range.',
phrases=[
 ('Reading the passive',
  ['The sample was taken on Monday.',
   'The level was measured and the result was released on Tuesday.']),
 ('Reading against the range',
  ['The result is nine; the range is four to eleven. That is within '
   'range.',
   'The result is fifteen, flagged high; the range ends at eleven.']),
 ('Sign versus number',
  ['Unit 7 saw the sign; this report measured the thing.',
   'What the eye suspected, the test has counted.']),
 ('Saying who decides',
  ['The report is read by anyone; it is interpreted by the '
   'prescriber.',
   'What this result means for you is your clinician’s to say.']),
],
phrase_note='The passive drops the doer: was measured, is tested. A '
            'result is read against its range. Reading is public; '
            'interpreting has an owner.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the six-parts table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the sample', 'the small amount taken to be tested'),
         ('the test', 'the measuring the laboratory does'),
         ('the result', 'the number the test gives back'),
         ('the range', 'the numbers a normal result sits between'),
         ('the flag', 'the quick mark: high, low, or normal'),
         ('to interpret', 'to say what a result means for a '
          'patient')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The sample was taken on Monday.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ was taken on Monday and tested on '
              'Tuesday.', 'sample'),
             ('The ____________ measures one thing, precisely.', 'test'),
             ('A ____________ is read against its range, never '
              'alone.', 'result'),
             ('Inside the ____________ is normal.', 'range'),
             ('The ____________ is a help, not the whole answer.', 'flag'),
             ('What is ____________d can be trusted.', 'measure'),
             ('A result is ____________d only after it is checked.', 'release'),
             ('The report is read by the student; it is '
              '____________d by the prescriber.', 'interpret')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='There is more than one good reason in some lines. Say yours '
          'out loud.',
      example='the sample / the specimen / the result / to measure  —  '
              'to measure is something done, not a thing',
      bank=['a thing on the report', 'something done to it', 'a number '
            'or its range', 'a person'],
      bank_head='The four groups these words fall into',
      pics=['drop', 'counttriangle', 'balance', 'person'],
      pairs=[('the sample / the specimen / the result / to measure', 'to measure'),
             ('the result / the range / the flag / the clinician', 'the clinician'),
             ('to measure / to release / to interpret / the units', 'the units'),
             ('high / low / normal / the repeat', 'the repeat'),
             ('the sample / the specimen / the collection time / to '
              'release', 'to release')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the normal range',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('take a ____________', 'sample'),
             ('the normal ____________', 'range'),
             ('flagged ____________', 'high'),
             ('within ____________', 'range'),
             ('checked and ____________d', 'release'),
             ('the test ____________', 'result')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Read a passive line.  (The sample was taken on '
              'Monday.)',
      how='Use the sentences from the preview page. Then say two of '
          'them again in your own words.',
      pairs=[('Read a passive line.',
              'The sample was taken on Monday.'),
             ('Read a result against its range.',
              'The result is nine; the range is four to eleven — within '
              'range.'),
             ('Read a flagged result.',
              'The result is fifteen, flagged high; the range ends at '
              'eleven.'),
             ('Link it to Unit 7.',
              'What the eye suspected, the test has counted.'),
             ('Say who interprets.',
              'The report is read by anyone; it is interpreted by the '
              'prescriber.'),
             ('Route it.',
              'What this result means for you is your clinician’s to '
              'say.')]),
],

g_point='the passive: was measured, is tested, were found',
g_source='the passive sentences on the preview page',
g_rule=['The passive puts the thing first and drops the doer: the '
        'sample was tested.',
        'It is made with be and the past participle: is tested, was measured, were found.',
        'The doer can come back with by, but a report rarely needs it: '
        'the result was released (by the laboratory).',
        'Reports use the passive because the thing matters and the '
        'person does not: nobody needs to know which hand held the '
        'tube.',
        'Read a passive line by asking what was done — not who did it.'],
g_mnemonic_title='THE PASSIVE, IN THREE TENSES',
g_mnemonic=[('is tested', 'now, every time',
             'Each sample is tested twice.', 'counttriangle'),
            ('was measured', 'this one, in the past',
             'The level was measured on Tuesday.', 'form'),
            ('were found', 'more than one, past',
             'Two faults were found.', 'cross'),
            ('by the lab', 'the doer, if needed',
             'Released by the laboratory.', 'send')],
g_mnemonic_cap='Now, past, plural, and the rare doer: the passive '
               'carries a whole report.',
g_mnemonic_note='If you only learn one thing, learn the shape: be + '
                'the past participle. Everything else follows it.',
g_fig=('TWO WAYS TO WRITE A REPORT LINE', 'THE PERSON WAY',
       ['Dr Ricci tested the sample.', 'A technician measured the '
        'level.', 'Somebody found two faults.', 'The lab released it '
        'at noon.'],
       'THE REPORT WAY',
       ['The sample was tested.', 'The level was measured.',
        'Two faults were found.', 'It was released at noon.'],
       'the doer in front, where nobody needs them',
       'the thing in front, where it belongs'),
g_fig_cap='The left column names hands. The right column names what '
          'happened to the sample.',
g_tasks=[
 dict(kind='gap', rubric='Write the passive: be + the past '
                         'participle.',
      example='The sample ____________ (take) on Monday.  →  was '
              'taken',
      pairs=[('The sample ____________ (take) on Monday.', 'was taken'),
             ('Each sample ____________ (test) twice.', 'is tested'),
             ('The level ____________ (measure) on Tuesday.', 'was measured'),
             ('Two faults ____________ (find) in the batch.', 'were found'),
             ('The result ____________ (release) at noon.', 'was released'),
             ('Critical results ____________ (phone), not posted.', 'are phoned')]),
 dict(kind='short', rubric='Turn the person sentence into a report '
                           'line.',
      example='Dr Ricci tested the sample.  →  The sample was '
              'tested.',
      pairs=[('Dr Ricci tested the sample.',
              'The sample was tested.'),
             ('A technician measured the level.',
              'The level was measured.'),
             ('Somebody found two faults.',
              'Two faults were found.'),
             ('The lab released it at noon.',
              'It was released at noon.'),
             ('They repeat the test when it surprises them.',
              'The test is repeated when it surprises.'),
             ('Nobody has checked this result yet.',
              'This result has not been checked yet.')]),
 dict(kind='short', rubric='Answer from the six-parts table at the '
                           'start of this unit.',
      example='What does the result need beside it?  (the range)',
      pairs=[('What does the result need beside it?', 'the range'),
             ('What does the flag say?', 'high, low, or normal'),
             ('What does the sign-off hold?', 'who checked and released it'),
             ('What is taken, and when?', 'the sample'),
             ('What does the test do?', 'measures one thing'),
             ('Which part makes the number mean something?', 'the range')]),
 dict(kind='gap', rubric='One thing is wrong in each line. Write the '
                         'correction.',
      example='The sample was taken on Monday. — correct',
      pairs=[('The sample was took on Monday.', 'taken'),
             ('Each sample is test twice.', 'tested'),
             ('Two faults was found.', 'were'),
             ('The result were released at noon.', 'was'),
             ('The level measured on Tuesday.', 'was measured'),
             ('Critical results is phoned.', 'are')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do '
             'the task before you listen, then the task while you '
             'listen, then the task after. The transcripts are at the '
             'back of this book, but do not read them first.',
listening=[
 dict(title='How a report is built', genre='lecture extract',
      what='the lecturer walking the class from sample to sign-off',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('R', 'Why does a report never say who did the '
                        'test?'),
                  ('L', 'Because the thing matters, not the hand.'),
                  ('L', 'The sample was taken; the level was '
                        'measured.'),
                  ('L', 'The number is read against its range.'),
                  ('L', 'And the meaning is left to the clinician.'),
                  ('R', 'So the report stops at the number.')],
      conv_note='A student’s question, then five moves of answer.',
      conv_cap='The report, built from sample to sign-off.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['The sample: taken, timed, labelled.',
             'The test: one thing, measured precisely.',
             'The result: a number — with its units.',
             'The range: what turns the number into a yes or no.',
             'The flag: the quick mark that never replaces the '
             'number.',
             'The sign-off: checked, released — and left to be '
             'interpreted.'],
            note='Six moves. Listen for why the person is left out.'),
      fig_cap='The shape of the lecture, before you hear it.',
      script=[('Dr Ricci', 'Unit 7 ended on a promise: the eye reports, the test decides. Today the test speaks, in a particular voice — the passive.'),
              ('Dr Ricci', 'Start at the sample. It was taken, it '
               'was labelled, it was timed. Not “a nurse took it” — the report does not care which hand. It cares that it was taken, and when.'),
              ('Dr Ricci', 'Then the test. One thing is measured, '
               'precisely. A good test answers one question: how much of this is here? The answer is a number.'),
              ('Dr Ricci', 'And a number alone is almost nothing. '
               'Fifteen. Is that good or bad? You cannot say, until '
               'you know two more things: the units, and the '
               'range.'),
              ('Dr Ricci', 'The range is the quiet key of the '
               'report. It is the band a normal result sits in. '
               'Fifteen means nothing; fifteen against a range of '
               'four to eleven means high. The range turns a number '
               'into a word.'),
              ('Dr Ricci', 'Then the flag — high, low, normal. A '
               'kindness, not a verdict. It points your eye at the '
               'line that needs reading. But never read the flag '
               'instead of the number; flags can be set wrongly, '
               'and numbers cannot lie about themselves.'),
              ('Dr Ricci', 'Last, the sign-off. A result is checked before it is released, and a surprising one is often repeated first. Only then does it go out, named.'),
              ('Dr Ricci', 'Now, why the passive all the way '
               'through? Was taken, was measured, was released. '
               'Because the report is about the sample, not the '
               'staff. The hand that held the tube is not part of '
               'the answer.'),
              ('Dr Ricci', 'There is a deeper reason. The passive makes the report the same every time, whoever writes it. A report that said “I '
               'think the level looked high” would be an eye again. '
               'The passive keeps it a measurement.'),
              ('Dr Ricci', 'And where does the report stop? At the '
               'number and its range. What the number means for one '
               'patient — whether to worry, whether to act — is '
               'interpreted by the clinician who asked for it. The '
               'report is read by anyone; it is interpreted by '
               'one.'),
              ('Dr Ricci', 'That is the whole boundary of this unit. The row is public, the dose is the prescriber’s; the sign is yours, the cause is the test’s; the number is the lab’s, the meaning is the clinician’s.'),
              ('Dr Ricci', 'In the tutorial you will read real '
               'reports, line by line, in the passive — and stop, '
               'every time, at the edge where meaning begins.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a report is about.',
          how='Think of the warm-up. Decide, then listen.',
          example='A report is about   a) the staff   b) the sample '
                  '  c) the weather.   Answer: b',
          bank=['the sample', 'the range', 'the flag', 'the owner'],
          bank_head='The four ideas the lecture carries',
          pics=['drop', 'balance', 'cross', 'person'],
          pairs=[('A number alone is   a) enough   b) almost nothing '
                  '  c) the answer', 'b'),
                 ('The range turns a number into   a) a word   b) a '
                  'flag   c) a sample', 'a'),
                 ('The meaning is interpreted by   a) anyone   b) the '
                  'clinician   c) the lab', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='The eye reports, the test decides.',
               pairs=[('The report does not care which '
                       '____________.', 'nurse'),
                      ('The range is the quiet ____________ of the '
                       'report.', 'key'),
                      ('The range turns a number into a '
                       '____________.', 'word'),
                      ('Never read the flag instead of the '
                       '____________.', 'number'),
                      ('The hand that held the tube is not part of '
                       'the ____________.', 'answer'),
                      ('The number is the lab’s, the meaning is the '
                       '____________’s.', 'clinician')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why the passive all the way through?  (the '
                       'report is about the sample, not the staff)',
               pairs=[('Why the passive all the way through?',
                       'the report is about the sample, not the '
                       'staff'),
                      ('What do you need besides the number?',
                       'the units and the range'),
                      ('What is the range called?',
                       'the quiet key — it turns a number into a '
                       'word'),
                      ('Why not read the flag instead of the '
                       'number?',
                       'flags can be set wrongly; numbers cannot'),
                      ('Where does the report stop?',
                       'at the number and its range — meaning is the '
                       'clinician’s')])),
 dict(title='Reading a report, line by line', genre='tutorial '
            'exchange',
      what='Petra walking Marcus through a real report in the passive',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'Read me the first line. Passive.'),
                  ('R', 'The sample was taken on Monday at eight.'),
                  ('L', 'Good. Now the result and its range.'),
                  ('R', 'Fifteen. Range four to eleven. Flagged '
                        'high.'),
                  ('L', 'And what do you NOT say next?'),
                  ('R', 'What it means. That is not mine to say.')],
      conv_cap='A report read in the passive, stopped at the edge of '
               'meaning.',
      fig=F.mini_table('ONE REPORT, READ RIGHT',
            ['The line', 'How you read it'],
            [['the sample line', 'passive: was taken, when'],
             ['the result', 'the number, with its units'],
             ['the range', 'the band — within, or out'],
             ['the flag', 'the quick mark; trust the number more'],
             ['the meaning', 'not read here — the clinician’s']],
            highlight=[4]),
      fig_cap='Four lines read, one line left. The left line is the '
              'skill.',
      script=[('Petra', 'A real report. You read each line in the passive,'),
              ('Petra', 'and you stop where you should. Begin.'),
              ('Marcus', 'The sample was taken on Monday at eight in '
               'the morning.'),
              ('Petra', 'Why does the time matter?'),
              ('Marcus', 'Some results depend on when the sample was taken.'),
              ('Marcus', 'The report always writes it.'),
              ('Petra', 'Good. Next line.'),
              ('Marcus', 'The level was measured. The result is '
               'fifteen.'),
              ('Petra', 'Fifteen what?'),
              ('Marcus', 'With its units I must read the units.'),
              ('Marcus', 'Fifteen without them is only half a result.'),
              ('Petra', 'And is fifteen high?'),
              ('Marcus', 'I cannot say until I read the range.'),
              ('Marcus', 'The range is four to eleven. So fifteen is high.'),
              ('Petra', 'The report flagged it. Did you need the '
               'flag?'),
              ('Marcus', 'No. I read it from the number and the range myself.'),
              ('Marcus', 'The flag only agreed with me.'),
              ('Petra', 'Why not just trust the flag and skip the '
               'number?'),
              ('Marcus', 'Because a flag can be set wrongly, Unit 7 again.'),
              ('Marcus', 'The number is the measurement; the flag is a label on it.'),
              ('Petra', 'Now the hard line.'),
              ('Petra', 'The patient is standing here and asks: am I ill?'),
              ('Marcus', 'I can read them the report.'),
              ('Marcus', 'I cannot tell them what it means.'),
              ('Marcus', 'One high number is a point, not a story.'),
              ('Petra', 'A point?'),
              ('Marcus', 'One result is a point. Three over time are a line'),
              ('Marcus', 'a trend. And even the trend is the clinician’s to read,'),
              ('Marcus', 'not mine.'),
              ('Petra', 'So what do you actually say to the '
               'patient?'),
              ('Marcus', 'That the result is ready.'),
              ('Marcus', 'Their clinician will go through it with them.'),
              ('Marcus', 'And a critical one has already been phoned to them.'),
              ('Petra', 'Critical meaning?'),
              ('Marcus', 'So far out that it is phoned the same hour,'),
              ('Marcus', 'not left to the post. Those do not wait.'),
              ('Petra', 'Write the boundary sentence in your '
               'notebook.'),
              ('Marcus', 'The number is the lab’s; the meaning is the clinician’s. I read;'),
              ('Marcus', 'they interpret.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a number needs.',
          how='Use the one-report table. Decide, then listen.',
          example='Fifteen needs   a) a flag   b) its units and a '
                  'range   c) nothing.   Answer: b',
          bank=['the units', 'the range', 'the flag', 'the meaning'],
          bank_head='The four things around a result',
          pics=['form', 'balance', 'cross', 'person'],
          pairs=[('The collection time is written because   a) it '
                  'looks neat   b) some results depend on it   c) '
                  'the law says', 'b'),
                 ('Marcus trusts the number   a) less than the flag '
                  '  b) more than the flag   c) the same', 'b'),
                 ('One result is   a) a trend   b) a point   c) a '
                  'story', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='I must read the units.',
               pairs=[('Some results depend on when the sample was '
                       '____________.', 'taken'),
                      ('Fifteen without them is only half a '
                       '____________.', 'result'),
                      ('The flag only ____________ with me.', 'agreed'),
                      ('One result is a ____________.', 'point'),
                      ('Three over time are a ____________.', 'line'),
                      ('I read; they ____________.', 'interpret')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why read the units?  (a number without them '
                       'is half a result)',
               pairs=[('Why read the units?',
                       'a number without them is half a result'),
                      ('How did Marcus know fifteen was high?',
                       'he read it against the range himself'),
                      ('Why trust the number over the flag?',
                       'a flag can be set wrongly'),
                      ('What is one result, and what are three?',
                       'a point; a trend — a line'),
                      ('What does Marcus say to the patient?',
                       'the result is ready; the clinician will go '
                       'through it')])),
 dict(title='The result a patient reads online', genre='study '
            'conversation',
      what='Lina and Marcus rehearsing the online-result question',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('R', 'My screen shows one number in red. Am I '
                        'in harm?'),
                  ('L', 'Red is the screen’s flag, not a verdict.'),
                  ('L', 'One red number is a point, not a story.'),
                  ('R', 'But red means bad, surely?'),
                  ('L', 'Red means outside the range. The range '
                        'bends with age and more.'),
                  ('R', 'Good. Now the harder ones.')],
      conv_cap='The online result, read calmly before the panic '
               'sets in.',
      fig=F.form_annotated('THE ONLINE RESULT, SORTED', 'WHAT A '
            'STUDENT CAN SAY',
            [('What is a red number?', 'yours to explain — outside '
              'the range, not a verdict'),
             ('Why is one number not the story?', 'yours to explain '
              '— a point, not a trend'),
             ('Does red always mean bad?', 'yours to explain — it '
              'means outside, in some direction'),
             ('What should I DO about it?', 'never yours — the '
              'clinician interprets and decides'),
             ('Should I stop my medicine?', 'never yours — and the '
              'answer is ask them, today')],
            callouts=[(3, 'the line that always moves on'),
                      (4, 'a result is never a reason to stop a '
                       'medicine alone')]),
      fig_cap='Five questions, two owners. The sorting is the '
              'skill.',
      script=[('Lina', 'Play my brother. He has the results screen,'),
              ('Lina', 'and one number is red.'),
              ('Marcus', 'There is a red number on my screen. Am I '
               'in harm?'),
              ('Lina', 'No. Red is the screen’s flag'),
              ('Lina', 'it means the number is outside the normal range.'),
              ('Lina', 'It is not a verdict.'),
              ('Marcus', 'Outside is bad, though.'),
              ('Lina', 'Outside means outside, in some direction. And the range itself bends.'),
              ('Lina', 'It bends with age, with sex,'),
              ('Lina', 'and with the time the sample was taken.'),
              ('Marcus', 'So the red might not even be red for '
               'me?'),
              ('Lina', 'It might be a normal result read against the wrong range.'),
              ('Lina', 'That is exactly why you do not read your own.'),
              ('Marcus', 'But it is ONE number. One is something.'),
              ('Lina', 'One number is a point. Your clinician has your other points,'),
              ('Lina', 'and the line they make.'),
              ('Lina', 'You are seeing one point of a drawing.'),
              ('Marcus', 'Fine. Should I stop the tablet until I '
               'know?'),
              ('Lina', 'No. That is the most important no.'),
              ('Lina', 'One result alone is never a reason to stop a medicine.'),
              ('Marcus', 'Why are you so firm about that one?'),
              ('Lina', 'Because stopping on a red number has harmed people.'),
              ('Lina', 'The number frightened them; the stopping hurt them.'),
              ('Marcus', 'So what CAN you tell me?'),
              ('Lina', 'How to read it, all of it. Red means outside.'),
              ('Lina', 'One is a point. The range bends. What it means,'),
              ('Lina', 'and what to do, is your clinician’s'),
              ('Lina', 'a call you can make today.'),
              ('Marcus', 'You sort these fast.'),
              ('Lina', 'Unit 4 taught the sorting. Unit 5, Unit 7, now this.'),
              ('Lina', 'Different reports, same line: I read, they interpret.'),
              ('Marcus', 'Swap. Now you panic, and I sort.'),
              ('Lina', 'Good. When a patient teaches you back, you know it has stuck.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a red number '
                 'means.',
          how='Unit 7 drew this kind of line. Decide, then '
              'listen.',
          example='Red means   a) in harm   b) outside the range   '
                  'c) nothing.   Answer: b',
          bank=['the flag', 'the point', 'the range', 'the stop'],
          bank_head='The four ideas the talk turns on',
          pics=['cross', 'form', 'balance', 'person'],
          pairs=[('One number is   a) the story   b) a point   c) a '
                  'trend', 'b'),
                 ('The range   a) is fixed   b) bends with age and '
                  'more   c) is the flag', 'b'),
                 ('A single result is   a) a reason to stop a '
                  'medicine   b) never a reason to stop alone   c) '
                  'the clinician', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Red is the screen’s flag.',
               pairs=[('It means the number is outside the normal '
                       '____________.', 'range'),
                      ('That is exactly why you do not read your '
                       '____________.', 'own'),
                      ('One number is a ____________.', 'point'),
                      ('A single result is never a reason to stop a '
                       '____________ on your own.', 'medicine'),
                      ('The number frightened them; the '
                       '____________ harmed them.', 'stopping'),
                      ('I read, they ____________.', 'interpret')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does red mean?  (outside the range, '
                       'not a verdict)',
               pairs=[('What does red mean?',
                       'outside the range — not a verdict'),
                      ('Why not read your own result?',
                       'it may be read against the wrong range'),
                      ('What is the most important no?',
                       'never stop a medicine on one result alone'),
                      ('Why so firm about stopping?',
                       'the stopping harms people the number never '
                       'would'),
                      ('What can the student tell him?',
                       'how to read it — never what to do about '
                       'it')])),
],

speaking=[
 dict(title='The report, read whole', genre='scripted model',
      rubric='Read a report in six passive lines: sample, test, '
             'result, range, flag, sign-off — then stop at the '
             'meaning.',
      how='Work in pairs. Read the model twice. Then close the '
          'book and read a report of your own numbers.',
      model=[('You', 'The sample was taken on Monday at eight.'),
             ('You', 'The level was measured the same day.'),
             ('You', 'The result is fifteen — with its units.'),
             ('You', 'The range is four to eleven, so the result is '
              'high.'),
             ('You', 'It was flagged high, and I read that from the '
              'number myself.'),
             ('You', 'It was checked and released — and what it '
              'means is the clinician’s to say.')],
      conv=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'The sample was taken on Monday.'),
                  ('R', 'And the result?'),
                  ('L', 'Fifteen, against a range of four to eleven '
                        '— high.'),
                  ('R', 'And the meaning?'),],
      frame=[['Change this', 'To this'],
             ['fifteen', 'your own number, with units'],
             ['four to eleven', 'your own range'],
             ['Monday at eight', 'your own sample time'],
             ['the clinician’s to say', 'your own closing line']],
      fig=F.phrase_box('THE SIX LINES', [
          ('The sample', ['The sample was taken on Monday at '
                          'eight.']),
          ('The number', ['The level was measured.',
                          'The result is fifteen, with its '
                          'units.']),
          ('The reading', ['The range is four to eleven — so, '
                           'high.',
                           'Flagged high; I read it from the number '
                           'myself.']),
          ('The owner', ['Checked and released; the meaning is the '
                         'clinician’s.'])]),
      fig_cap='Six passive lines. The reading is yours; the '
              'meaning is not.',
      checklist=['every line was passive',
                 'the number carried its units',
                 'the range made the number a word',
                 'the reading stopped at the meaning']),
 dict(title='The number explained, across the counter',
      genre='register shift',
      rubric='A patient wants you to tell them what their one high '
             'result means. Explain what you can — and route the '
             'meaning.',
      how='Your partner plays the patient and pushes once: “just '
          'tell me if it is serious.” Answer both, with no '
          'technical words. Then run it again in your own words.',
      model=[('Patient', 'This number is high. Is it serious?'),
             ('You', 'High means it is above the normal band — I '
              'can show you the band.'),
             ('You', 'But one number is a single point. It does not '
              'tell the whole story by itself.'),
             ('Patient', 'Just tell me if it is serious.'),
             ('You', 'That is the one thing I cannot read for you '
              '— it takes your whole picture.'),
             ('You', 'Your clinician has that picture, and they '
              'will go through it with you.')],
      frame=[['Change this', 'To this'],
             ['high', 'the patient’s own word'],
             ['the normal band', 'your own plain word for the '
              'range'],
             ['a single point', 'your own picture of one result'],
             ['your clinician', 'the exact next step you would '
              'give']],
      fig=F.contrast('THE SAME ANSWER, TWO REGISTERS',
            'TO A MARKER', ['The value exceeds the reference '
                            'range.',
                            'Isolated results lack trend context.',
                            'Interpretation requires clinical '
                            'correlation.'],
            'TO A PATIENT', ['High means above the normal band.',
                             'One number is a single point, not the '
                             'whole story.',
                             'What it means takes your whole '
                             'picture — your clinician’s.'],
            'exact, for someone who marks it', 'plain, for someone '
            'who must trust it'),
      fig_cap='Same boundary, two voices. The point survives the '
              'plain words.',
      checklist=['no technical term crossed the counter',
                 'high was explained as above-the-band',
                 'the one-point idea was given plainly',
                 'the meaning went to the clinician, warmly']),
 dict(title='Reading the report, routing the meaning',
      genre='role-play with a task',
      rubric='Read three lines of a report aloud, then answer three '
             'questions: two you can, one you route.',
      how='Student A reads and answers; Student B asks from the '
          'card. The rule: how-to-read questions are answered; '
          'what-does-it-mean questions are routed. Swap cards.',
      model=[('Partner', 'What does “was measured” mean here?'),
             ('You', 'That the lab found the number by testing, not '
              'by looking — the passive drops the doer.'),
             ('Partner', 'Why is there a second number beside the '
              'result?'),
             ('You', 'That is the range — the band a normal result '
              'sits in. It turns the result into high, low or '
              'normal.'),
             ('Partner', 'So does my result mean I am ill?'),
             ('You', 'That is the clinician’s to read — and the '
              'report is already on its way to them.')],
      conv=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'What does “was measured” mean?'),
                  ('R', 'Found by testing, not by looking.'),
                  ('L', 'And does it mean I am ill?'),
                  ('R', 'That is the clinician’s to read.')],
      cards=[dict(who='Question card 1', brief='Ask: what does “was '
                  'released” mean? why the units? then push — does '
                  'this high number mean something is wrong with '
                  'me?'),
             dict(who='Question card 2', brief='Ask: what is a '
                  'flag? why is the collection time written? then '
                  'ask the student to say whether you should '
                  'worry.')],
      fig=F.step_sequence('THE THREE ANSWERS, IN ORDER',
            ['Read the passive line: what was done.',
             'Explain the range or the units, plainly.',
             'Route the meaning: the clinician reads it, and it is '
             'already on the way.'],
            stop_points=[2],
            note='The marked move is the sending-on, not a '
                 'turning-away. The warmth is the task.'),
      fig_cap='Two explanations, one routing. The routing is the '
              'professional move.',
      checklist=['the passive line was read as what-was-done',
                 'the range or units got a plain explanation',
                 'the meaning was routed to the clinician',
                 'the worry question got: already on its way to '
                 'them']),
],

reading=[
 dict(title='The voice of a report', genre='textbook extract',
      fig=F.mini_table('THE EYE AND THE REPORT',
            ['Unit 7: the eye', 'Unit 8: the report'],
            [['sees a sign', 'measures a thing'],
             ['“likely the damp”', '“the level is fifteen”'],
             ['careful word on the cause', 'exact number with '
              'units'],
             ['reports what it saw', 'states what was found'],
             ['hands on to the test', 'hands on to the '
              'clinician']],
            highlight=[4]),
      fig_cap='The report is Unit 7 finished: the eye’s careful guess, '
              'now a measured number.',
      pre=dict(rubric='Look at the two columns. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What does the report state that the eye only '
                      'suspected?',
                      'Who does each one hand on to?']),
      text=[
       'Unit 7 left you at a door. The eye had seen a sign — the '
       'powder, the cloud — and said, carefully, likely the damp. '
       'It could not prove the cause; it handed the pack to the '
       'test. This unit opens that door. The laboratory report is '
       'the test, speaking at last, and it speaks in a voice worth '
       'learning: the passive.',
       'Look at how a report writes a simple event. Not “a nurse '
       'took the blood at eight and Dr Ricci tested it.” Instead: '
       'the sample was taken at eight; the level was measured. The '
       'people disappear. This is not rudeness to the nurse. It is '
       'the report saying, plainly, that the answer does not '
       'depend on whose hands did the work. What was done, and when — that is the whole of it, and for a careful measurement it is quite enough.',
       'The passive does something else, too. It makes every '
       'report sound the same, whoever writes it. “I thought the '
       'level looked high” is an eye again — a person, a feeling, '
       'a maybe. “The level was measured; the result is fifteen” '
       'is a measurement: flat, calm, and the same in every hand. '
       'The voice is the discipline, and the discipline is what lets a stranger trust the page.',
       'It helps to notice what the passive quietly protects. In an active sentence — “Dr Ricci measured the level” — a reader’s attention slides to Dr Ricci, and with it a hundred silent questions: is she in charge, is she reliable, was she rushed? None of that belongs in a measurement. The passive closes every one of those doors at once. “The level was measured” asks you to judge the number, not the person, which is exactly what a number asks for. A report is not a story about people; it is a fact about a sample, and nothing more than that.',
       'And then the number, which is where new readers rush and '
       'go wrong. Fifteen is not a result. Fifteen with its units '
       'is half a result. Fifteen with its units, read against a '
       'range of four to eleven, is a whole result: high. The '
       'range is the quiet key of the page. It is the thing that '
       'turns a plain number into a word, and a report without it is a sentence with the verb missing — true on the page, yet useless in the hand without it.',
       'This is also why a report reads the same in any language and any laboratory in the world. Strip out the doer, keep the thing and the measurement, and what remains is almost pure structure: sample, test, result, range, flag, release. A pharmacist who has learned to read one report has, in a real sense, learned to read all of them, because the shape does not change when the building or the country does. The passive is not a style choice. It is what makes a report a shared, portable object rather than one person’s note to themselves.',
       'The flag — high, low, normal — looks like the answer and '
       'is only a signpost. It points your eye at the line worth '
       'reading. But a flag is set by a rule, and rules can be '
       'wrong for this patient, on this day; the number cannot be '
       'wrong about itself. So a careful reader reads the number '
       'against the range and lets the flag agree, not the other '
       'way round.',
       'And where does the report stop? Exactly where the dose row '
       'stopped, and the forms section, and the failed pack. At '
       'the edge of meaning. The report states the number; what '
       'the number means for one patient is interpreted by the '
       'clinician who asked for it and holds the rest of the '
       'picture. The report is read by anyone who can read a '
       'range. It is interpreted by one. Learn its calm voice, '
       'read it to the last line — and leave the meaning to the '
       'hand that owns it.'],
      source=('Laboratory reports use passive, standardised '
              'language; interpretation rests with the requesting '
              'clinician.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the report, in one phrase?  (the '
                       'test, speaking at last)',
               pairs=[('What is the report?',
                       'the test, speaking at last'),
                      ('Why do the people disappear?',
                       'the answer does not depend on whose hands '
                       'did it'),
                      ('What does the passive make every report?',
                       'the same, whoever writes it'),
                      ('What turns a plain number into a word?',
                       'the range'),
                      ('Why trust the number over the flag?',
                       'a flag is set by a rule that can be wrong'),
                      ('Where does the report stop?',
                       'at the edge of meaning')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why the passive voice?  (the answer does '
                       'not depend on the hands)',
               pairs=[('Why the passive voice?',
                       'the answer does not depend on whose hands'),
                      ('Why is the range the quiet key?',
                       'it turns a number into a word'),
                      ('Why is the flag only a signpost?',
                       'it is set by a rule that can be wrong'),
                      ('Why does the report stop at the number?',
                       'meaning takes the whole picture — the '
                       'clinician’s')])),
 dict(title='One report, read line by line', genre='annotated '
            'record',
      fig=F.form_annotated('THE REPORT, AS READ', 'LINE BY LINE',
            [('Sample', 'blood; taken Monday 08:00; labelled'),
             ('Test', 'one level measured'),
             ('Result', 'fifteen (with units)'),
             ('Range', 'four to eleven'),
             ('Flag', 'high — agrees with the number'),
             ('Released', 'checked, released Tuesday; meaning: '
              'clinician’s')],
            callouts=[(3, 'the line that makes the result a word'),
                      (5, 'where the reader stops')]),
      fig_cap='Six lines. The reader does all of them except the '
              'last half of the sixth.',
      pre=dict(rubric='Look at the read report. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['the time the sample was taken',
                      'the line that makes fifteen mean high',
                      'where the reader stops']),
      text=[
       'Here is one report, read the way Unit 5 taught you to read '
       'an entry: line by line, in order, taking nothing on from '
       'the line before. The numbers are generic; the reading '
       'transfers to any report your placement hands you.',
       'The sample line comes first, and it is pure passive: blood '
       'was taken on Monday at eight, and labelled. The time is '
       'not decoration. Some levels rise and fall through the day, '
       'so a result read without its collection time can be read '
       'against the wrong expectation. The report writes the time '
       'because the time is part of the measurement.',
       'The test line is short: one level was measured. A good '
       'report resists doing two jobs in one line, exactly as a '
       'reference entry keeps one job to a room. One test, one number, one line; the next test waits for the next line.',
       'Then the result — fifteen — and here the careful reader '
       'does two things at once that the rushing reader does '
       'neither of. First, the units: fifteen of what? A number '
       'without units is not wrong, it is meaningless, and a '
       'reader who skips them has read a shape, not a result. '
       'Second, the range beside it: four to eleven. Only now, '
       'with units and range in hand, does fifteen become a word. '
       'It becomes high.',
       'Pause on why the careful reader works in that exact order: number, units, range, word, and only then the flag. Each step depends on the one before it and on nothing after it. The number is read on its own. The units tell you what the number counts. The range tells you where the number sits. Only with all three in hand does the word — high — appear, built by the reader rather than handed down. Reverse the order, start from the flag, and you are no longer reading the report; you are trusting a label and hoping it read the report for you. The whole skill of the unit lives in that small choice not to start at the end.',
       'The flag on the line says high too, and a beginner feels '
       'relieved — the report did the work. But notice the order '
       'the careful reader worked in: number, then range, then '
       'the word high, and only then a glance at the flag to see '
       'it agree. If the flag had said normal, the careful reader '
       'would have trusted the number and the range, and asked '
       'why the flag disagreed. The flag serves the number; the '
       'number never serves the flag.',
       'And the stop at the end is worth as much as the reading before it. A reader who runs on past that last mark — who says, after “meaning”, a word of their own — has crossed from reading into interpreting, and done it with only half the picture. The discipline is not to read less; it is to read all of the report and none of the patient. The report ends where the patient’s wider story begins, and that story is open only to the clinician who requested the test and holds the rest of the record. To read the report is to do a real job completely; to read the patient from it is to do a different and much larger job rather badly. The good reader knows which job is theirs, and does that one, carefully and calmly, with both hands.',
       'And the last line: checked, released Tuesday. The result '
       'was not posted the moment the machine produced it. It was '
       'checked — a surprising result is often repeated before '
       'release — and then let go, with a name behind it. After '
       'the mark comes the only word the reader does not read '
       'aloud for the patient: meaning. That half-line belongs to '
       'the clinician. The reader has taken the report as far as '
       'reading goes, and stopped, cleanly, at the edge where '
       'interpreting begins.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Why is the collection time written?  (some '
                       'levels change through the day)',
               pairs=[('Why is the collection time written?',
                       'some levels change through the day'),
                      ('Why one test to a line?',
                       'one test, one number, one line'),
                      ('What two things does the careful reader do '
                       'at the result?',
                       'read the units and the range'),
                      ('When does fifteen become high?',
                       'with units and range in hand'),
                      ('What order does the careful reader work '
                       'in?',
                       'number, range, word, then the flag agrees'),
                      ('What half-line is not read aloud?',
                       'meaning — the clinician’s')])},
      post=dict(kind='short', rubric='What is wrong? Write the '
                                     'careful reading.',
               example='“Fifteen, so it is high.”  (fifteen with '
                       'its units, against four to eleven — high)',
               pairs=[('“Fifteen, so it is high.”',
                       'fifteen with units, against the range — '
                       'then high'),
                      ('“The flag says high, that is enough.”',
                       'read the number and range first; let the '
                       'flag agree'),
                      ('“The collection time does not matter.”',
                       'some levels change through the day'),
                      ('“I will tell them what it means.”',
                       'the meaning is the clinician’s to read')])),
 dict(title='Why the number is the lab’s and the meaning is '
            'the clinician’s', genre='professional guidance',
      fig=F.mini_table('THREE BOUNDARIES, ONE SHAPE',
            ['The unit', 'The public part', 'The owned part'],
            [['Unit 4: the dose', 'the row', 'the patient’s '
              'dose'],
             ['Unit 5: the entry', 'the sections', 'the choice'],
             ['Unit 7: the failure', 'the sign', 'the proven '
              'cause'],
             ['Unit 8: the report', 'the number and range', 'the '
              'meaning']],
            highlight=[3]),
      fig_cap='The same line, drawn four times. Reading is public; '
              'deciding is owned.',
      pre=dict(rubric='Answer from your own sense of it, before the '
                      'reading argues.',
               how='One minute with your partner, in your own '
                   'words. Then read, and compare with how results '
                   'reach patients in your own country.',
               items=['Why might reading a number and deciding what '
                      'it means be two different jobs?',
                      'What harm could come from a patient reading '
                      'their own result?'],),
      text=[
       'By now this boundary should feel familiar, because it is '
       'the same one, drawn a fourth time. The dose row was '
       'public; the patient’s dose was the prescriber’s. The '
       'entry was public; the form choice was the prescriber’s. '
       'The sign was yours; the cause was the test’s. And now: '
       'the number is the lab’s; the meaning is the clinician’s. '
       'Four units, one line. It is worth asking, once, why this '
       'line keeps appearing.',
       'The answer is always the same shape. One side of the line '
       'can be done with the thing in front of you — the row, the '
       'section, the sign, the number. The other side needs the '
       'whole picture, which only one person holds. A result is a '
       'single measurement of a single thing at a single moment. '
       'What it means needs everything the result is not: the '
       'other results, the trend across them, the medicines, the '
       'history, the reason the test was asked for in the first '
       'place. The lab measured one point. The clinician is reading '
       'a drawing.',
       'This is why a patient reading their own result online is '
       'in a particular kind of trouble — not from the number, but '
       'from having only the number. They see one point, bright red, '
       'and no drawing. They do not know that the range bends with '
       'age, that the time of the sample shifts the expectation, '
       'that one high reading next to a normal trend is a '
       'different thing from one high reading climbing. The number '
       'is true and the reading is false, because the reader is '
       'missing every other line.',
       'And there is a specific harm the whole profession guards '
       'against: the frightened stop. A patient sees a red number, '
       'decides their medicine is doing it, and stops the medicine '
       'on their own. Sometimes the number was never dangerous and '
       'the stopping was. A single result is never, by itself, a '
       'reason to change a treatment — and saying so clearly, '
       'early, kindly, is one of the most useful sentences a '
       'pharmacy student will ever learn.',
       'It is worth sitting with why the same line keeps appearing, because the repetition is not an accident of this book — it is a fact about the work. Everywhere in a pharmacy, information is cheap to read and expensive to judge. Reading needs only the thing on the page and a trained pair of eyes; judging needs context that lives somewhere else, in a record, a history, a whole person. The profession draws the line again and again in exactly the same place because the thing on either side of it does not change: the page in front of you, and the person it is quietly, wholly about, elsewhere. Learn to feel where one ends and the other begins, and you will never again mistake a number you can read for a meaning only its owner can weigh, with the whole record open before them and the reason for the test in mind.',
       'What this leaves the student is, as always, larger than it '
       'first seems. You may read any report, explain the passive, '
       'explain the range, explain why a flag is only a signpost '
       'and one result only a point. You may tell a frightened '
       'person the single most calming true thing — that one '
       'number is not a story — and point them, the same day, to '
       'the person who holds the rest. That pointing is not a '
       'failure to help. It is the help.',
       'Where your own country draws the exact line — who may '
       'release results, who may discuss them, how a critical value is phoned and to which person — is written in its rules, '
       'and your placement will teach you the local map. The '
       'portable habit is the one all four units share: read '
       'everything you can, explain all of it completely, and '
       'leave the meaning to the hand that holds the whole picture.'],
      source=('Result interpretation requires full clinical '
              'context and rests with the requesting clinician.',
              'General professional principle, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='How many times is this line drawn?  (four)',
               pairs=[('How many times is this boundary drawn?',
                       'four — dose, entry, failure, report'),
                      ('What can be done with the thing in front '
                       'of you?',
                       'the public side — row, section, sign, '
                       'number'),
                      ('What is the lab reading, and the '
                       'clinician?',
                       'the lab a point; the clinician a drawing'),
                      ('Why is reading your own result dangerous?',
                       'you have the number but not the drawing'),
                      ('What is the frightened stop?',
                       'stopping a medicine on one result alone'),
                      ('What is the pointing, really?',
                       'not a failure to help — it is the help')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the number-and-meaning boundary in your '
              'own words.',
          example='The number and its meaning are one job.  —  '
                  'false: the number is read, the meaning '
                  'interpreted',
          bank=['the fourth drawing', 'the point and the drawing',
                'only the number', 'the frightened stop'],
          bank_head='The four ideas of the reading',
          pics=['balance', 'form', 'cross', 'person'],
          pairs=[('This boundary appears in four units.', 'true'),
                 ('The clinician reads a single point.',
                  'false — they read the whole drawing'),
                 ('Reading your own result is safe.',
                  'false — you have the number but not the '
                  'picture'),
                 ('One result can justify stopping a medicine '
                  'alone.',
                  'false — never, by itself'),
                 ('Pointing to the clinician is a failure to '
                  'help.', 'false — it is the help')])),
],

writing=[
 dict(title='The report, turned into plain lines', genre='reading '
            'note',
      rubric='Rewrite a six-part report as six plain sentences a '
             'first-week student could follow — keeping the '
             'passive and the range.',
      how='Each line is one part, in order. The meaning line says '
          'only who it belongs to.',
      fig=F.form_annotated('THE REPORT, IN PLAIN LINES', 'SIX '
            'SENTENCES',
            [('The sample', 'was taken — say when'),
             ('The test', 'one thing was measured'),
             ('The result', 'the number, with its units'),
             ('The range', 'the band — and so, the word'),
             ('The flag', 'agrees with the number, or is '
              'questioned'),
             ('The meaning', 'left to the clinician')],
            callouts=[(2, 'never drop the units'),
                      (5, 'the line that is not yours to fill')]),
      fig_cap='Six plain lines. The passive stays; the meaning '
              'line stays empty of your opinion.',
      model=['The sample was taken on Monday at eight, and '
             'labelled.',
             'One level was measured that day.',
             'The result is fifteen — read the units with it.',
             'The range is four to eleven, so the result is '
             'high.',
             'It was flagged high, which agrees with the number.',
             'It was checked and released; the meaning is the '
             'clinician’s.'],
      scaffold=['The sample, with its time', 'The test',
                'The result, with units', 'The range, and the '
                'word', 'The flag', 'The meaning’s owner'],
      checklist=['every line kept the passive',
                 'the units stayed with the number',
                 'the range produced the word high',
                 'the meaning line named only the owner']),
 dict(title='The note a student may hand a patient',
      genre='short note',
      rubric='Write the four-line note a student can give a '
             'patient whose result is ready: what it is, what the '
             'student can say, what they cannot, the next step.',
      how='No meaning, no calm you cannot give. A warm '
          'open door at the end.',
      fig=F.contrast('TWO NOTES',
            'OVER THE LINE', ['Your result is a bit high but '
                              'probably fine.',
                              'I would not worry about it.',
                              'It is likely nothing.'],
            'ON THE LINE', ['Your result is ready and has been '
                            'released.',
                            'I can explain how to read it; I '
                            'cannot say what it means for you.',
                            'Your clinician will go through it '
                            'with you — ask them this week.'],
            'calm the student cannot give', 'the honest '
            'line, with a door'),
      fig_cap='The note that calms without pretending to '
              'interpret.',
      model=['Your result has been checked and released — it is '
             'ready.',
             'I can explain how a report is read: the number, the '
             'range, the flag.',
             'What the result means for you, I cannot say — that '
             'takes your whole picture.',
             'Your clinician has that picture; please go through '
             'it with them this week.'],
      scaffold=['It is ready', 'What I can explain', 'What I '
                'cannot say', 'The next step, with a time'],
      checklist=['no easy words about the meaning',
                 'the student’s real offer is named',
                 'the boundary is plain and kind',
                 'the next step has a when']),
 dict(title='The plain page: reading your own results online',
      genre='plain-language explanation',
      rubric='Write five plain sentences for the waiting room, for '
             'patients who see their results on an screen.',
      how='No technical terms. No fear. A worried person reads it '
          'once and does not stop their medicine.',
      fig=F.contrast('ONE MESSAGE, TWO VOICES',
            'THE LECTURE', ['Isolated values require trend and '
                            'clinical context.',
                            'Reference ranges are '
                            'demographically variable.',
                            'Do not discontinue therapy on '
                            'single results.'],
            'THE WAITING-ROOM CARD', ['A red number means outside '
                                      'the usual band — not '
                                      '“harm”.',
                                      'One result is a single '
                                      'point, not the whole '
                                      'picture.',
                                      'Never stop a medicine '
                                      'because of one number.'],
            'true, and unreadable here', 'the same truth, at card '
            'length'),
      fig_cap='Both are honest. Only one keeps a frightened '
              'person on their medicine.',
      model=['Seeing your own results is good — and one number '
             'can look more frightening than it is.',
             'A red mark means the number is outside the usual '
             'band, not that something is wrong.',
             'One result is a single point; your clinician reads it '
             'next to all your others.',
             'Please never stop a medicine because of one number '
             'on a screen.',
             'If a result worries you, call your clinician — that '
             'is exactly what they are there for.'],
      scaffold=['Seeing results is good', 'Red means outside, not '
                'harm', 'One point, not the picture', 'The one '
                'never', 'The calm next step'],
      checklist=['no technical term appears anywhere',
                 'red is explained as outside, not harm',
                 'the one-never about stopping is plain',
                 'the last line opens the clinician’s door']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The report, rebuilt',
   kind='order', rubric='Put the six parts of a report in the '
                        'order they are read.',
   how='Then say which part new readers skip, and what it '
       'costs.',
   example='The sample was taken.  —  1',
   bank=['the sample', 'the test', 'the result', 'the range',
         'the flag', 'the sign-off'],
   bank_head='The six parts these lines belong to',
   pics=['drop', 'counttriangle', 'form', 'balance'],
   pairs=[('The sample was taken and timed.', '1'),
          ('One thing was measured.', '2'),
          ('The number came back — with its units.', '3'),
          ('The range made it a word.', '4'),
          ('The flag agreed with the number.', '5'),
          ('It was checked, released — and left to be '
           'interpreted.', '6')],
   fig=F.step_sequence('THE REPORT, IN ORDER',
     ['Sample.', 'Test.', 'Result + units.', 'Range.', 'Flag.',
      'Released.'],
     stop_points=[3],
     note='The marked part is the one new readers skip — and '
          'without it the number is only a shape.'),
   fig_cap='Six parts, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 8.1',
   kind='choice', rubric='Listen to 8.1 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='A report is written in the   a) active   b) passive '
           '  c) future.   Answer: b',
   bank=['the nurse', 'the quiet key', 'the flag', 'the '
         'owner'],
   bank_head='The four small things to listen for this time',
   pics=['person', 'balance', 'cross', 'tick'],
   pairs=[('The report does not care which   a) sample   b) '
           'nurse   c) range', 'b'),
          ('The quiet key of the report is   a) the flag   b) '
           'the range   c) the sign-off', 'b'),
          ('A surprising result is often   a) posted   b) '
           'repeated   c) thrown away', 'b'),
          ('The meaning is interpreted by   a) anyone   b) the '
           'clinician   c) the lab', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the six parts', 'why the person is left out'],
      ['the flag', 'what the range really does'],
      ['the boundary', 'why the passive keeps it a '
       'measurement']]),
   fig_cap='The same lecture, listened to for different '
           'things.'),
 dict(skill='speaking', title='The patient who read it first',
   rubric='A patient arrives having already read their result on '
          'the screen and decided it is a disaster. Calm it with '
          'the point and the range, and route the meaning.',
   how='Student B is frightened and pushes twice: “but it is '
       'RED” and “should I stop the tablet?” Three minutes, then '
       'swap.',
   model=[('Partner', 'It is red on the screen. This is a '
           'disaster.'),
          ('You', 'Red means outside the usual band. It is not '
           'the screen saying harm.'),
          ('You', 'And it is one number — a single point. Your '
           'clinician reads it next to all your others.'),
          ('Partner', 'Should I stop the tablet until I know?'),
          ('You', 'No — that is the one thing I will ask you not '
           'to do on a single number.'),
          ('You', 'Call your clinician this week; they have your '
           'whole picture, and that is exactly their job.')],
   checklist=['red was explained as outside, not harm',
              'the one-point idea calmed the panic',
              'the stop-the-tablet push got a clear no',
              'the meaning was routed with a time'],
   fig=F.conversation('THE RED NUMBER, CALMED',
     dict(name='You', role='pharmacy student', skin='2',
          hair='black', style='short', tunic='teal'),
     dict(name='The patient', role='frightened by an screen', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'It is red on the screen. This is a disaster.'),
      ('L', 'Red means outside the usual band — not harm.'),
      ('L', 'And one number is a single point.'),
      ('R', 'Should I stop the tablet?'),
      ('L', 'No — never on one number. Call your clinician this '
       'week.')],
     note='The calm comes from the point and the range; the no is '
          'firm and kind.'),
   fig_cap='The screen’s red number, read back to its real '
           'size.'),
 dict(skill='writing', title='The same result, for the clinician',
   rubric='Write the two lines the pharmacy adds when it sends a '
          'flagged result on to the clinician — passive, exact, '
          'no interpretation.',
   how='Not the patient note. This is for the person who will '
       'interpret it: the facts, the flag, and that it is on '
       'its way.',
   model=['Result released [date]: level measured 15 (units) — '
          'flagged high; reference range 4–11.',
          'Forwarded to requesting clinician for interpretation; '
          'patient advised their clinician will review.'],
   scaffold=['The result line: passive, number, units, range, '
             'flag', 'The routing line: sent on, patient told'],
   checklist=['the line stayed passive and exact',
              'units and range both present',
              'no interpretation was added',
              'the routing and the patient-told were both '
              'noted'],
   fig=F.mini_table('TWO READERS, TWO NOTES',
     ['The patient note', 'The clinician note'],
     [['no number needed', 'the number, exact'],
      ['how to read it', 'the flag and range'],
      ['no meaning', 'no meaning — that is their job'],
      ['a door to the clinician', 'the result on its way to '
       'them']],
     highlight=[2]),
   fig_cap='Neither note interprets. One explains the reading; '
           'one carries the facts.'),
 dict(skill='reading', title='Reading, or interpreting?',
   kind='sort', rubric='Write R for something a student may read '
                       'or explain, and I for something only the '
                       'clinician interprets.',
   columns=('R', 'I'),
   how='The test: does it take the whole picture? Then rewrite '
       'one I line as the honest routing sentence.',
   example='“The result is fifteen.”  —  R',
   bank=['reads the number', 'explains the range', 'says what it '
         'means', 'decides the action'],
   bank_head='What each side of the line does',
   pics=['form', 'balance', 'person', 'cross'],
   pairs=[('“The result is fifteen, against a range of four to '
           'eleven.”', 'R'),
          ('“This means your kidneys are failing.”', 'I'),
          ('“High means outside the normal band.”', 'R'),
          ('“You should stop your medicine.”', 'I'),
          ('“The sample was taken on Monday.”', 'R'),
          ('“Nothing to worry about here.”', 'I')],
   fig=F.contrast('THE TWO SIDES OF THE LINE',
     'READING (ANYONE)', ['The number and its units.', 'The '
                          'range, and the word.', 'The passive '
                          'line.'],
     'INTERPRETING (THE CLINICIAN)', ['What it means for you.',
                                      'Whether to act.', 'Whether '
                                      'to worry.'],
     'done with the report in hand', 'done with the whole '
     'picture'),
   fig_cap='The line is the same one, a fourth time. Reading is '
           'public; interpreting is owned.'),
],

fluency=dict(
  title='The report, three times',
  rubric='Read a whole report out loud, to three different '
         'partners.',
  how='Four minutes with the first partner, three with the '
      'second, two with the third. Read the same report every '
      'time. Nothing new goes in.',
  content=['Open in the passive: the sample was taken on Monday '
           'at eight.',
           'The level was measured that day.',
           'The result is fifteen — with its units.',
           'The range is four to eleven, so the result is high.',
           'The flag says high, and it agrees with the number.',
           'Checked and released — and the meaning is the '
           'clinician’s.'],
  words=['the sample', 'the test', 'the result', 'the range',
         'the flag', 'to measure', 'to release', 'to interpret'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can read a whole report in the passive, number '
        'against range, and stop cleanly at the meaning — which '
        'is exactly what lets a clinician trust the reading you '
        'hand them.',
  ask='Which line lost its units or its range first when you '
      'spoke faster — and what did the number then mean?',
  icons=['drop', 'form', 'balance', 'person']),

cases_intro='Three short cases from the first term. Each one can '
            'be answered in more than one way. Work in threes. '
            'Say what you would do, and give a reason every time. '
            'The words you need are under each case.',
cases=[
 dict(tier='B', title='The result with no units',
  situation=['A report lands with a number and a flag, but the '
             'units line is blank — a printing fault. The number '
             'is seven; the flag says normal. A colleague says: '
             '“Normal is normal. Just put it away.”',
             'Marcus knows a number without its units is not a '
             'result at all.'],
  who=['Marcus Oyelaran'],
  facts=['The units are missing; the flag says normal.',
         'A number without units cannot be read.',
         'The flag was set by a rule that also needs the '
         'units.',
         'Filing it hides a broken report in a trusted place.'],
  question='What does Marcus do with the unit-less report, and '
           'why not just trust the normal flag?',
  questions=['Why is seven, with no units, not a result?',
             'Why does the normal flag not rescue it?',
             'What is the safe next step for the report?'],
  words=['the units', 'the result', 'the flag', 'to release',
         'the repeat'],
  language=[('Naming the gap', ['Seven of what? Without the '
                                'units, this is a number, not a '
                                'result.',
                                'The flag read the same blank '
                                'line I did — I do not trust it '
                                'more than myself.']),
            ('The safe step', ['This goes back to the lab for a '
                               'clean copy, not into the record.',
                               'A broken report put in the record as normal '
                               'is worse than no report.'])],
  how='In threes. Five minutes. One person writes the sentence '
      'Marcus sends back to the lab.',
  point='You can refuse a trusted-looking report when its units '
        'are missing — because the flag is only as good as the '
        'line it read.',
  ask='Say the “seven of what?” sentence out loud, plainly.',
  note='The colleague trusts the word normal. Marcus trusts the '
       'reading behind it — and the reading has a hole.',
  icons=['form', 'cross', 'send', 'tick'],
  guidance=('Common practice', 'Results are not accepted or '
            'put in the record without complete units and reference ranges',
            'Common laboratory practice, 2025–2026.')),
 dict(tier='C', title='The clinician who wants the number read '
                      'out',
  situation=['A clinician phones the pharmacy, busy and in a '
             'hurry, and asks the student to read out a patient’s '
             'result over the phone: “Just the number, quickly.”',
             'Lina can read the report. But a critical result has '
             'its own rule, and reading numbers down a phone has '
             'traps — the wrong patient, a misheard figure, a '
             'missing range.'],
  who=['Lina Petrova'],
  facts=['The clinician is allowed to receive the result.',
         'The number alone can mislead without its range and '
         'units.',
         'Phoned numbers are misheard; identity must be '
         'checked.',
         'A critical value has its own phoning rule.'],
  question='How does Lina read it out safely, and what does she '
           'refuse to shorten?',
  questions=['What must she confirm before reading anything?',
             'What does she read besides the plain number?',
             'Why read back and spell out, even when hurried?'],
  words=['the result', 'the range', 'the units', 'to release',
         'critical'],
  language=[('Before the number', ['First the patient — name and '
                                    'date of birth, to be '
                                    'sure.',
                                    'I will read the number, its '
                                    'units, and the range — the '
                                    'number alone can '
                                    'mislead.']),
            ('Safely', ['Please read it back to me, so nothing '
                        'is misheard.',
                        'The full report is on its way to you '
                        'too, so you have it in writing.'])],
  how='In threes. Five minutes. Run the phone call once '
      'hurried-and-unsafe, once calm-and-safe, and name every '
      'difference.',
  point='You can help a hurried clinician without dropping the '
        'safety: identity first, units and range with the '
        'number, read back always.',
  ask='Say the before-the-number line — the identity check — at '
      'phone speed.',
  note='The hurry is the harm. Every shortcut the clinician '
       'asks for is a place a wrong number could hide.',
  icons=['phone', 'form', 'balance', 'tick']),
 dict(tier='C', title='The three results that make a line',
  situation=['A patient’s folder holds three results for the '
             'same level, a month apart. Each was flagged normal '
             'on its own day. Put side by side, they climb '
             'steadily toward the top of the range.',
             'A classmate says: “All three are normal. Nothing to '
             'see.” Lina sees a point, a point, and a point — becoming '
             'a line.'],
  who=['Lina Petrova'],
  facts=['Each result is within range and flagged normal.',
         'Together they show a steady climb.',
         'A trend is the clinician’s to read, not the '
         'student’s.',
         'Flags are set per result, and cannot see a trend.'],
  question='What does Lina do with a trend she can see but not '
           'interpret?',
  questions=['Why do three normal flags miss the climb?',
             'What exactly can Lina point out, and what must she '
             'not conclude?',
             'How does she pass a trend to the clinician without '
             'reading it?'],
  words=['the trend', 'the result', 'the range', 'to interpret',
         'the flag'],
  language=[('Seeing the line', ['Each one is normal on its own '
                                 'day — the flags are set per '
                                 'result.',
                                 'But three in a row, climbing, '
                                 'is a line the flags cannot '
                                 'see.']),
            ('Passing it on', ['I will not say what the climb '
                               'means — that is the clinician’s '
                               'to read.',
                               'But I will make sure they see '
                               'the three together, not one at '
                               'a time.'])],
  how='In threes. Five minutes. Draw the three points on paper '
      'and decide the one-sentence note that travels with '
      'them.',
  point='You can surface a trend without interpreting it — the '
        'seeing is yours, the meaning is the clinician’s.',
  ask='Say the note that sends three points to the clinician as a '
      'line, without a verdict.',
  note='Normal flags are honest about each day and blind to the '
       'month. The student’s eye, Unit 7 again, is what catches '
       'the line.',
  icons=['superimposed', 'balance', 'send', 'person']),
],

end_fig_title='THE REPORT, IN ONE PICTURE',
end_fig_steps=['The report is the test, speaking — in the passive '
               'voice.',
               'Was taken, was measured, was released: the thing '
               'first, the doer dropped.',
               'The result means nothing until it is read against '
               'its range — with its units.',
               'The flag is a signpost; the number is the '
               'measurement. Trust the number.',
               'What the eye suspected in Unit 7, the test has '
               'now counted.',
               'The number is the lab’s; the meaning is the '
               'clinician’s. Read, then route.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'the number is the lab’s, the meaning is the '
             'clinician’s.',
end_fig_cap='The whole of Unit 8 on one page.',

p1_recap=['You have met the six parts of a report and the voice '
          'it speaks in: the passive.',
          'You have met the idea the unit stands on: the number '
          'is read, the meaning is interpreted.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['drop', 'counttriangle', 'form', 'balance'],
p2_recap=['Eight terms you can now use: the sample, the test, '
          'the result, the range, the flag, to measure, to '
          'release, to interpret.',
          'Ten sentences that read a report from the sample to '
          'the owner.',
          'One rule to keep: a number without its range is only '
          'a shape.'],
p2_ask='Which three of the eight terms would you need to read '
       'one result line?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p3_icons=['drop', 'balance', 'form', 'person'],
p4_recap=['The passive is be + the past participle: is tested, '
          'was measured, were found.',
          'Reports use it because the thing matters and the '
          'doer does not — read it by asking what was done.'],
p4_ask='Describe something that happened in your week in three '
       'passive sentences.',
p10_recap=['You can read a report in the passive, number '
           'against range, and route the meaning to its '
           'owner.',
           'You can write the plain-lines version, the patient '
           'note, and the clinician note.',
           'Unit 9 describes a whole process in the same '
           'passive voice — the report’s grammar, put to '
           'work.'],
p10_ask='Read a report for the person next to you, from '
        'memory, ending with the owner of the meaning.',
)

for _i, _pt in enumerate([
    'You now know why a report speaks in the passive: it is '
    'about the sample, not the staff.',
    'You now know the reading order: number, units, range, '
    'word — and only then the flag.',
    'You now know the calming truth and the firm no: one '
    'number is a point, and never a reason to stop a medicine '
    'alone.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Why the passive, and where does the '\
                           'report stop?'
U['listening'][1]['ask'] = 'What order did Marcus read in, and '\
                           'why trust the number over the flag?'
U['listening'][2]['ask'] = 'What is the most important no, and '\
                           'why so firm about it?'

for _i, _pt in enumerate([
    'You can read a report in six passive lines and stop '
    'cleanly at the meaning.',
    'You can carry the point and the range across the counter in '
    'plain words.',
    'You can read the report, route the meaning, and send the '
    'worry to its owner with a time.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The report is Unit 7 finished: the eye’s careful guess, now a '
    'measured number in a calm voice.',
    'One report read line by line: units and range make the '
    'number a word; the flag only agrees.',
    'The number is the lab’s and the meaning is the '
    'clinician’s — the same boundary, drawn a fourth time.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A plain-lines report keeps the passive and leaves the '
    'meaning line empty of your opinion.',
    'A patient note calms without interpreting, and opens the '
    'clinician’s door with a time.',
    'A waiting-room card keeps a frightened person on their '
    'medicine: one number is a point.']):
    U['writing'][_i]['point'] = _pt
