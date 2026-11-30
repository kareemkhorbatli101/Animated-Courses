# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='B1.1',
allow=['honesty','warmth','refusal'],
title='The Dose, and Why It Is Not a Guess',
strap='CEFR B1.1  ·  Grammar: the fair comparison: as much as, twice as, the '
      'more … the more  ·  Reading the dose row like a professional',
threads={'domain': ['the dose row', 'the window', 'the reasons'],
         'function': ['comparing fairly', 'reading tables', 'refusing to guess']},
can_do=['read the dose row of a reference entry and say what each part means',
        'compare two rows fairly: as much as, more than, twice as often',
        'use the more … the more to tie a reason to a difference',
        'explain, in plain words, why different patients have different rows',
        'say who owns a dose — and hand every dose question to that owner'],
recycles='Unit 2’s level and its two lines, and Unit 3’s rule that the student '
         'explains while the clinician decides',
prepares='Unit 5, where a whole reference entry is read line by line',

warm=['Open any reference book and the dose row is the longest row in the '
      'entry. Why do you think it needs so many words?',
      'Why does one medicine have several different rows for different '
      'groups of patients?',
      'A friend asks you what their dose should be. What is the only right '
      'answer, and why?'],
warm_fig=F.mini_table('ONE DOSE ROW, MANY PARTS',
    ['Part of the row', 'What it tells you'],
    [['the usual amount', 'where most patients start'],
     ['the range', 'the smallest and largest amounts the entry allows'],
     ['the groups', 'different rows for different kinds of patient'],
     ['the timing', 'how often, and with what'],
     ['the warnings', 'when the prescriber must think again']],
    highlight=[2]),
warm_fig_cap='The dose row, taken apart. Every part answers a different question.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE DOSE ROW',
    [('the dose','pill'),('the range','balance'),('the window','counttriangle'),
     ('the group','person'),('to compare','superimposed')], cols=5,
    note='Five words. You will read one real row with them by the end of this '
         'unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table taking one dose row apart into its parts: the usual '
             'amount, the range, the patient groups, the timing and the '
             'warnings, each with what it tells the reader.',

preview_intro='Everything in this unit uses these eight terms and these ten '
              'sentences. Read this page first. Say each term out loud. Then '
              'come back to this page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 4',
set_fig_cap='The eight terms you will be able to use by the end of this unit.',
set=[
 dict(term='the dose', pos='noun', thread='domain',
      definition='the amount of medicine one patient takes at one time',
      example='The dose is written by the prescriber, and only the prescriber '
              'changes it.',
      collocation='the right dose  ·  the written dose', recycle=[4, 5, 10]),
 dict(term='the range', pos='noun', thread='domain',
      definition='the smallest and largest amounts an entry allows',
      example='The range exists because patients differ.',
      collocation='within the range  ·  the usual range', recycle=[4, 5, 8]),
 dict(term='the window', pos='noun', thread='domain',
      definition='the space between too little to work and too much to be safe',
      example='Every dose row is the window, written as words.',
      collocation='inside the window  ·  a narrow window', recycle=[4, 6, 9]),
 dict(term='the group', pos='noun', thread='domain',
      definition='a kind of patient with its own row: adults, children, older '
                 'patients',
      example='Each group has its own row because each group handles the '
              'medicine differently.',
      collocation='the patient group  ·  a separate row for the group', recycle=[4, 6, 10]),
 dict(term='to compare', pos='verb', thread='function',
      definition='to put two things side by side and say what differs',
      example='Compare the rows, not the patients.',
      collocation='compare the rows  ·  compared with', recycle=[4, 7, 9]),
 dict(term='to differ', pos='verb', thread='function',
      definition='to be different, for a reason that can be named',
      example='The rows differ because the bodies differ.',
      collocation='differ from  ·  differ for a reason', recycle=[4, 7, 8]),
 dict(term='the reason', pos='noun', thread='function',
      definition='the why behind a difference between rows',
      example='Every difference in the table has a reason in the body.',
      collocation='the reason behind  ·  name the reason', recycle=[4, 8, 10]),
 dict(term='to look up', pos='verb', thread='function',
      definition='to find the answer in the reference, not in memory',
      example='A professional looks the row up, even when sure.',
      collocation='look up the entry  ·  looked up, not remembered', recycle=[4, 9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the entry', definition='one medicine’s whole page in the reference',
      example='The dose row is one row of the entry; Unit 5 reads the rest.'),
 dict(term='the usual dose', definition='where most patients in a group start',
      example='The usual dose is a starting point, not a promise.'),
 dict(term='a narrow window', definition='a window where too little and too '
      'much sit close together',
      example='A narrow window means the prescriber watches more closely.'),
 dict(term='a wide window', definition='a window with room between the two '
      'lines',
      example='A wide window forgives small differences between patients.'),
 dict(term='the route', definition='the way in: swallowed, injected, applied',
      example='Different routes have different rows — Unit 2 said why.'),
 dict(term='older patients', definition='the group whose bodies often remove '
      'medicines more slowly',
      example='Older patients often have their own row, and their own reason.'),
 dict(term='kidney function', definition='how well the kidneys are working',
      example='Some rows change with kidney function, because the exit '
              'matters.'),
 dict(term='body weight', definition='one of the numbers some rows are built '
      'on',
      example='Some rows speak in body weight; the prescriber does that '
              'arithmetic.'),
 dict(term='the prescriber', definition='the person who writes and changes '
      'doses',
      example='Dose questions end at the prescriber; everything else is '
              'explanation.'),
 dict(term='the footnote', definition='the small line under the table that '
      'changes everything',
      example='Read the footnote before you trust the row.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a dose row from the page to a plain '
               'explanation.',
phrases=[
 ('Reading the row',
  ['The usual dose is where most patients in this group start.',
   'The range exists because patients differ.',
   'The footnote changes the row — read it first.']),
 ('Comparing fairly',
  ['One group’s row is not as large as the other’s, and the reason is '
   'named.',
   'This row is read twice as often as that one, because the group is '
   'larger.',
   'The more slowly a body removes a medicine, the more carefully its row '
   'is written.']),
 ('Explaining the why',
  ['The rows differ because the bodies differ.',
   'A narrow window means closer watching, not a worse medicine.']),
 ('Holding the boundary',
  ['What your dose should be is the prescriber’s question — I can explain '
   'why rows differ, and they decide yours.']),
],
phrase_note='A fair comparison names its reason. The more … the more is the '
            'frame that carries it.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the dose-row table above. Do this before you read anything else '
      'in this unit.',
  pairs=[('the dose', 'the amount one patient takes at one time'),
         ('the range', 'the smallest and largest amounts an entry allows'),
         ('the window', 'the space between too little and too much'),
         ('the group', 'a kind of patient with its own row'),
         ('to differ', 'to be different, for a reason that can be named'),
         ('to look up', 'to find the answer in the reference, not in memory')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The range exists because patients differ.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ is written by the prescriber, and only the '
              'prescriber changes it.', 'dose'),
             ('The ____________ exists because patients differ.', 'range'),
             ('Every dose row is the ____________, written as words.', 'window'),
             ('Each ____________ has its own row.', 'group'),
             ('____________ the rows, not the patients.', 'Compare'),
             ('The rows ____________ because the bodies differ.', 'differ'),
             ('Every difference in the table has a ____________ in the body.', 'reason'),
             ('A professional looks the row ____________, even when sure.', 'up')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does not, '
             'and say why.',
      how='There is more than one good reason in some lines. Say yours out '
          'loud.',
      example='the range / the window / the group / to compare  —  to compare '
              'is something you do, not something on the page',
      bank=['a part of the row', 'something you do', 'a kind of patient', 'a '
            'reason in the body'],
      bank_head='The four groups these words fall into',
      pics=['form', 'superimposed', 'person', 'balance'],
      pairs=[('the range / the window / the usual dose / to compare', 'to compare'),
             ('older patients / children / adults / the footnote', 'the footnote'),
             ('to compare / to differ / to look up / the entry', 'the entry'),
             ('kidney function / body weight / the route / to look up', 'to look up'),
             ('the reason / the why / the because / the row', 'the row')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='within the range',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('within the ____________', 'range'),
             ('a narrow ____________', 'window'),
             ('the patient ____________', 'group'),
             ('____________ the rows', 'compare'),
             ('differ for a ____________', 'reason'),
             ('look ____________ the entry', 'up')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write '
                           'them.',
      example='Say what the range is for.  (The range exists because patients '
              'differ.)',
      how='Use the sentences from the preview page.',
      pairs=[('Say what the range is for.',
              'The range exists because patients differ.'),
             ('Say what a narrow window means.',
              'A narrow window means closer watching, not a worse medicine.'),
             ('Compare two rows fairly.',
              'One group’s row is not as large as the other’s, and the reason '
              'is named.'),
             ('Tie a reason to a difference.',
              'The more slowly a body removes a medicine, the more carefully '
              'its row is written.'),
             ('Say the looking-up rule.',
              'A professional looks the row up, even when sure.'),
             ('Hold the boundary.',
              'What your dose should be is the prescriber’s question.')]),
],

g_point='the fair comparison: as … as, not as … as, twice as, the more … the '
        'more',
g_source='the comparison sentences on the preview page',
g_rule=['As … as says two things are equal: this row is as careful as that '
        'one.',
        'Not as … as compares downward politely: one row is not as large as '
        'the other.',
        'Twice as / half as puts a number on the comparison: read twice as '
        'often; half as wide a window.',
        'The more … the more ties a cause to a change: the more slowly the '
        'body removes it, the more carefully the row is written.',
        'A fair comparison compares rows and names reasons. It never '
        'compares patients as better or worse.'],
g_mnemonic_title='FOUR FRAMES FOR A FAIR COMPARISON',
g_mnemonic=[('as … as', 'two things equal',
             'This row is as careful as that one.', 'balance'),
            ('not as … as', 'smaller, said politely',
             'Not as wide a window as the other.', 'counttriangle'),
            ('twice as / half as', 'the comparison with a number',
             'Read twice as often.', 'superimposed'),
            ('the more … the more', 'a cause tied to a change',
             'The more slowly removed, the more carefully written.', 'send')],
g_mnemonic_cap='Equal, smaller, numbered, caused: four frames, one habit of '
               'fairness.',
g_mnemonic_note='If you only learn one of the four, learn the more … the '
                'more. It carries every reason in this unit.',
g_fig=('TWO WAYS TO COMPARE TWO ROWS', 'UNFAIR',
       ['That group gets less — unlucky them.', 'This row is better.',
        'The old row is worse.', 'Children are just small adults.'],
       'FAIR',
       ['One row is not as large as the other, and the reason is named.',
        'The window here is half as wide, so the watching is twice as close.',
        'The more slowly a body removes it, the more carefully the row is '
        'written.',
        'Different rows, same care — the reasons live in the body.'],
       'four comparisons with no reasons',
       'four comparisons, each carrying its why'),
g_fig_cap='The left column judges. The right column explains.',
g_tasks=[
 dict(kind='gap', rubric='Write as … as, not as … as, twice as or the more … '
                         'the more.',
      example='This row is as careful as that one.',
      pairs=[('This row is ____________ careful ____________ that one.', 'as, as'),
             ('One window is ____________ wide ____________ the other.', 'not as, as'),
             ('That row is read ____________ often as this one.', 'twice as'),
             ('____________ slowly a body removes it, ____________ carefully '
              'the row is written.', 'The more, the more'),
             ('The range here is ____________ narrow ____________ it looks.', 'not as, as'),
             ('____________ groups an entry serves, ____________ rows it '
              'needs.', 'The more, the more')]),
 dict(kind='short', rubric='Turn the unfair line into a fair comparison.',
      example='That group gets less — unlucky them.  →  One row is not as '
              'large as the other, and the reason is named.',
      pairs=[('That group gets less — unlucky them.',
              'One row is not as large as the other, and the reason is named.'),
             ('This row is better.',
              'This row fits its group; the other fits its own.'),
             ('The old row is worse.',
              'The row for older patients is written more carefully, because '
              'removal is often slower.'),
             ('Children are just small adults.',
              'Children’s rows are their own, because their bodies handle '
              'medicines differently.'),
             ('A narrow window is a bad medicine.',
              'A narrow window means closer watching, not a worse medicine.'),
             ('More is always stronger.',
              'The more is not the better; the window has a top line.')]),
 dict(kind='short', rubric='Answer from the dose-row table at the start of '
                           'this unit.',
      example='What does the usual amount tell you?  (where most patients '
              'start)',
      pairs=[('What does the usual amount tell you?', 'where most patients start'),
             ('What does the range allow?', 'the smallest and largest amounts'),
             ('Why do groups have separate rows?', 'each group handles the medicine differently'),
             ('What does the timing part say?', 'how often, and with what'),
             ('What do the warnings do?', 'make the prescriber think again'),
             ('Which part answers “where do I start?”', 'the usual amount')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right '
                         'word.',
      example='This row is as careful as that one. — correct',
      pairs=[('This row is as careful than that one.', 'as'),
             ('The more slowly it is removed, the most carefully the row is '
              'written.', 'more'),
             ('One window is not so wide as the other.', 'as'),
             ('That row is twice often as this one.', 'as'),
             ('The rows differs because the bodies differ.', 'differ'),
             ('A professional look the row up, even when sure.', 'looks')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do the task '
             'before you listen, then the task while you listen, then the task '
             'after. The transcripts are at the back of this book, but do not '
             'read them first.',
listening=[
 dict(title='Where a dose row comes from', genre='lecture extract',
      what='the lecturer explaining why the dose row is the longest row',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('R', 'Why is the dose row the longest row in the entry?'),
                  ('L', 'Because it is the window, written as words.'),
                  ('L', 'The usual amount is where most of a group start.'),
                  ('L', 'The range is there because patients differ.'),
                  ('L', 'And the groups have their own rows, with named '
                        'reasons.'),
                  ('L', 'Nothing in the row is a guess. That is the point.')],
      conv_note='A student’s why, then five moves of answer: a row unpacked.',
      conv_cap='The lecturer, unpacking the longest row on the page.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['The question: why is the dose row so long?',
             'The answer: it is the window, written as words.',
             'The usual amount: where most of a group start.',
             'The range: room for patients to differ.',
             'The groups: separate rows, named reasons.',
             'The close: nothing in the row is a guess.'],
            note='Six moves. Listen for the sentence that names the window.'),
      fig_cap='The shape of the lecture, before you hear it.',
      script=[('Dr Ricci', 'Open any entry and find the dose row. It is the '
               'longest row on the page, every time.'),
              ('Dr Ricci', 'Remember Unit 2: a dose is a '
               'level, kept inside two lines. Too little does nothing; too '
               'much harms.'),
              ('Dr Ricci', 'The space between those lines is called the '
               'window. And here is the sentence of the day: the dose row is '
               'the window, written as words.'),
              ('Dr Ricci', 'Every part of the row keeps a level inside that '
               'window for a different kind of patient.'),
              ('Dr Ricci', 'The usual amount first. It is where most '
               'patients in a group start. Not a promise — a starting '
               'point, chosen because it lands most of that group safely '
               'inside the window.'),
              ('Dr Ricci', 'Then the range. Why not one number? Because '
               'patients differ. Bodies remove medicines at different '
               'speeds, and the range is the entry’s honesty about that.'),
              ('Dr Ricci', 'Then the groups, each with its own row. Older '
               'patients often remove medicines more slowly — so their row '
               'is written more carefully. The more slowly a body removes a '
               'medicine, the more carefully its row is written.'),
              ('Dr Ricci', 'Children are not small adults. Their bodies '
               'handle medicines in their own way, so their rows are their '
               'own, and often built on body weight — arithmetic that '
               'belongs to the prescriber, not to the kitchen table.'),
              ('Dr Ricci', 'Some rows change with kidney function, because '
               'the exit matters as much as the entrance. A slower exit '
               'means a level that stays — Unit 2 again.'),
              ('Dr Ricci', 'And under the table, the footnote. Small print, '
               'large power. Read the footnote before you trust the row.'),
              ('Dr Ricci', 'Now the professional habit. You will know many '
               'rows by heart within a year. Look them up anyway. The '
               'reference is updated; memory is not.'),
              ('Dr Ricci', 'And the boundary, which you know by now. You '
               'can explain everything I have said today — the window, the '
               'range, the reasons. What one patient’s dose should be is '
               'the prescriber’s question, always.'),
              ('Dr Ricci', 'Why so firm? Because a dose is the one number '
               'in this course where a confident wrong word does immediate '
               'harm. The row is public; the decision is licensed.'),
              ('Dr Ricci', 'So: the longest row on the page, and not one '
               'word of it a guess. The window, the usual amount, the '
               'range, the groups, the footnote — and the owner.'),
              ('Dr Ricci', 'Next week we read the whole entry, row by row. '
               'In the tutorial, you will compare two rows and '
               'name the reasons they differ.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the dose row really is.',
          how='Unit 2 already gave you the idea. Decide, then listen.',
          example='The dose row is   a) a price list   b) the window as words  '
                  ' c) a guess.   Answer: b',
          bank=['the window', 'the usual amount', 'the range', 'the groups'],
          bank_head='The four parts the lecture unpacks',
          pics=['counttriangle', 'pill', 'balance', 'person'],
          pairs=[('The usual amount is   a) a promise   b) a starting point   '
                  'c) the maximum', 'b'),
                 ('The range exists because   a) shops differ   b) patients '
                  'differ   c) prices differ', 'b'),
                 ('Looking up beats memory because   a) memory is slow   '
                  'b) the reference is updated   c) teachers say so', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='The dose row is the window, written as words.',
               pairs=[('The dose row is the window, written as ____________.', 'words'),
                      ('Not a promise — a starting ____________.', 'point'),
                      ('The range is the entry’s ____________ about that.', 'honesty'),
                      ('Children are not small ____________.', 'adults'),
                      ('Read the ____________ before you trust the row.', 'footnote'),
                      ('The row is public; the decision is ____________.', 'licensed')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the dose row?  (the window, written as words)',
               pairs=[('What is the dose row?', 'the window, written as words'),
                      ('Why is there a range and not one number?', 'because patients differ'),
                      ('Why do older patients often have their own row?', 'removal is often slower'),
                      ('Why look rows up even when sure?', 'the reference is updated; memory is not'),
                      ('Whose question is one patient’s dose?', 'the prescriber’s, always')])),
 dict(title='Two rows, compared fairly', genre='tutorial exchange',
      what='a student comparing two rows of one entry with the teaching '
           'pharmacist',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'Compare the two rows for me. Fairly.'),
                  ('R', 'The second row is not as large as the first.'),
                  ('L', 'And the reason? A fair comparison names it.'),
                  ('R', 'The second group removes the medicine more slowly.'),
                  ('L', 'Tie it with the frame.'),
                  ('R', 'The more slowly it is removed, the more carefully '
                        'the row is written.')],
      conv_cap='Two rows, one entry, and the frame that makes it fair.',
      fig=F.mini_table('THE FAIR COMPARISON, STEP BY STEP',
            ['Step', 'The question', 'The frame'],
            [['see', 'what differs between the rows?', 'not as … as'],
             ['measure', 'by how much?', 'twice as / half as'],
             ['explain', 'why — in the body?', 'the more … the more'],
             ['stop', 'whose decision is it?', 'the boundary sentence']],
            highlight=[2]),
      fig_cap='Four steps. The third is where the marks live; the fourth is '
              'where they stay honest.',
      script=[('Petra', 'One entry, two rows. Compare them for me — fairly.'),
              ('Marcus', 'The second row is not as large as the first.'),
              ('Petra', 'True and empty. A fair comparison names its reason.'),
              ('Marcus', 'The second row is for older patients. Their bodies '
               'often remove the medicine more slowly.'),
              ('Petra', 'So tie the reason to the difference. Use the frame.'),
              ('Marcus', 'The more slowly a body removes the medicine, the '
               'more carefully its row is written.'),
              ('Petra', 'Good. Now measure the difference between the '
               'windows.'),
              ('Marcus', 'The entry calls this window narrow. So — the '
               'window is not as wide, and the watching is closer.'),
              ('Petra', 'Say it with a number frame.'),
              ('Marcus', 'Half as wide a window, twice as close a watch.'),
              ('Petra', 'Now the trap. A student last year wrote: the second '
               'row is worse. What did it cost?'),
              ('Marcus', 'The whole question. Worse judges; it does not '
               'explain. The rows are different because the bodies are.'),
              ('Petra', 'And if the entry’s two rows seem to disagree with '
               'each other?'),
              ('Marcus', 'The footnote first. The small print often carries '
               'the missing reason.'),
              ('Petra', 'And if the footnote does not settle it?'),
              ('Marcus', 'Then it is not mine to settle. The reference '
               'question goes to the pharmacist; the dose question goes to '
               'the prescriber.'),
              ('Petra', 'Last task. A neighbour asks you: my row and my '
               'husband’s row are different — is the pharmacy unfair to one '
               'of us?'),
              ('Marcus', 'No. Different rows, same care. The rows differ '
               'because the bodies differ, and each one is written to keep '
               'its own level inside the window.'),
              ('Petra', 'And if she asks what her dose should be?'),
              ('Marcus', 'That is the prescriber’s question. I can explain '
               'why rows differ — they decide hers.'),
              ('Petra', 'Write that pair of sentences in the front of your '
               'notebook. You will say them for forty years.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what makes a comparison fair.',
          how='The grammar page already told you. Decide, then listen.',
          example='A fair comparison   a) judges   b) names its reason   '
                  'c) avoids numbers.   Answer: b',
          bank=['see', 'measure', 'explain', 'stop'],
          bank_head='The four steps of the fair comparison',
          pics=['balance', 'counttriangle', 'send', 'tick'],
          pairs=[('“The second row is worse” costs the question because it   '
                  'a) is rude   b) judges instead of explaining   c) is long', 'b'),
                 ('When rows seem to disagree, read   a) faster   b) the '
                  'footnote   c) another book', 'b'),
                 ('“What should my dose be?” belongs to   a) the student   '
                  'b) the neighbour   c) the prescriber', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='True and empty.',
               pairs=[('True and ____________.', 'empty'),
                      ('Half as wide a window, twice as close a ____________.', 'watch'),
                      ('Worse judges; it does not ____________.', 'explain'),
                      ('The ____________ first. The small print often carries '
                       'the missing reason.', 'footnote'),
                      ('Different rows, same ____________.', 'care'),
                      ('You will say them for ____________ years.', 'forty')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why was “not as large” empty on its own?  (no reason '
                       'named)',
               pairs=[('Why was “not as large” empty on its own?', 'no reason was named'),
                      ('What does “worse” cost?', 'the whole question — it judges'),
                      ('What settles rows that seem to disagree?', 'the footnote, then the pharmacist'),
                      ('What is the answer to the unequal-rows worry?', 'different rows, same care'),
                      ('What pair of sentences goes in the notebook?', 'I explain why rows differ; the prescriber decides yours')])),
 dict(title='The question every student gets asked', genre='study conversation',
      what='two students rehearsing the dose questions families ask',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Play my uncle. Ask me the questions families ask.'),
                  ('R', 'Why is my dose different from my wife’s?'),
                  ('L', 'Because your bodies are different, and each row is '
                        'written for its own body.'),
                  ('R', 'So could I take hers, just once?'),
                  ('L', 'No — and that no is not mine. It is the window’s, '
                        'and the prescriber guards it.'),
                  ('R', 'Good. Now the harder ones.')],
      conv_cap='The family questions, rehearsed before they arrive.',
      fig=F.form_annotated('THE FAMILY QUESTIONS, SORTED', 'WHAT A STUDENT CAN '
            'SAY',
            [('Why do rows differ?', 'yours to explain — the bodies differ'),
             ('What is a window?', 'yours to explain — too little, too much, '
              'the space between'),
             ('Why look it up?', 'yours to explain — references update, '
              'memory does not'),
             ('What should MY dose be?', 'never yours — the prescriber’s, '
              'always'),
             ('Can I change it myself?', 'never yours — and the answer is '
              'no, ask the prescriber')],
            callouts=[(3, 'the line, drawn where it always is'),
                      (4, 'the one answer that is both a no and a sending-on')]),
      fig_cap='Five questions, two owners. The sorting is the skill.',
      script=[('Lina', 'Play my uncle. Ask me everything families ask about '
               'doses.'),
              ('Marcus', 'Why is my dose different from my wife’s? Same '
               'medicine, same shelf.'),
              ('Lina', 'Because your bodies are different. Each row in the '
               'reference is written for its own group, to keep its own '
               'level in the safe window.'),
              ('Marcus', 'What is this window you students keep saying?'),
              ('Lina', 'Too little does nothing. Too much harms. The window '
               'is the space between, and every dose is chosen to land '
               'inside it.'),
              ('Marcus', 'Then why is my friend’s dose bigger than mine, '
               'when he is smaller than me?'),
              ('Lina', 'Size is only one reason among several. How fast a '
               'body removes the medicine matters more — and that, nobody '
               'can see from the outside.'),
              ('Marcus', 'So could I try his dose, just to compare?'),
              ('Lina', 'No. And notice whose no that is — not mine. The '
               'window’s. A dose that fits him can sit outside your window '
               'entirely.'),
              ('Marcus', 'You keep refusing very politely. What CAN you '
               'tell me?'),
              ('Lina', 'Everything about why. Why rows differ, why windows '
               'are narrow or wide, why the reference beats memory. The '
               'whole map — just not your place on it.'),
              ('Marcus', 'And who owns my place on the map?'),
              ('Lina', 'Your prescriber. They see your whole picture — '
               'your other medicines, your kidneys, your history. The row '
               'is public; your dose is personal.'),
              ('Marcus', 'Last one, and it is the real one. My tablets feel '
               'weaker lately. Should the dose go up?'),
              ('Lina', '“Feels weaker” is worth reporting — truly. And the '
               'question “should it go up” has exactly one address. Tell '
               'your prescriber what you told me, in those words.'),
              ('Marcus', 'You did not laugh at any of my questions.'),
              ('Lina', 'They are good questions. Every one of them has a '
               'real answer — and the last two answers live behind the '
               'prescriber’s door, where they should.'),
              ('Marcus', 'Swap. Now you be the uncle, and make me sort '
               'them.'),
              ('Lina', 'Bought, brewed, borrowed taught us the list. This '
               'teaches the line. Both are sorting — that is the whole '
               'trade.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the student can explain.',
          how='Unit 3 drew this line already. Decide, then listen.',
          example='The student explains   a) the why   b) the patient’s own '
                  'dose   c) nothing.   Answer: a',
          bank=['why rows differ', 'the window', 'looking up', 'my dose'],
          bank_head='The questions, sorted by owner',
          pics=['speech', 'counttriangle', 'book', 'person'],
          pairs=[('“Why is my dose different from my wife’s?” is   a) rude   '
                  'b) yours to explain   c) unanswerable', 'b'),
                 ('“Could I try his dose?” gets   a) maybe   b) a no that '
                  'belongs to the window   c) a shrug', 'b'),
                 ('“Should my dose go up?” goes to   a) the student   b) the '
                  'internet   c) the prescriber', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='The window is the space between.',
               pairs=[('The window is the space ____________.', 'between'),
                      ('Size is only one reason among ____________.', 'several'),
                      ('A dose that fits him can sit outside your window '
                       '____________.', 'entirely'),
                      ('The row is public; your dose is ____________.', 'personal'),
                      ('“Feels weaker” is worth ____________ — truly.', 'reporting'),
                      ('The last two answers live behind the prescriber’s '
                       '____________.', 'door')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Whose no is it, when a dose cannot be shared?  '
                       '(the window’s)',
               pairs=[('Whose no is it, when a dose cannot be shared?', 'the window’s'),
                      ('Why can a smaller friend have a bigger dose?', 'removal speed matters more than size'),
                      ('What can the student explain?', 'the whole why — never the person’s place on the map'),
                      ('What should the uncle tell the prescriber?', 'that the tablets feel weaker — in those words'),
                      ('What did Unit 3 teach, and this unit add?', 'the list; the line')])),
],

speaking=[
 dict(title='The dose row, explained whole', genre='scripted model',
      rubric='Explain the dose row in six sentences: the window, the usual '
             'amount, the range, the groups, the footnote, the owner.',
      how='Work in pairs. Read the model twice. Then close the book and say '
          'it again, in order.',
      model=[('You', 'The dose row is the window, written as words.'),
             ('You', 'The usual amount is where most patients in a group '
              'start.'),
             ('You', 'The range exists because patients differ.'),
             ('You', 'Each group has its own row, with a named reason.'),
             ('You', 'The footnote can change the row — it is read first.'),
             ('You', 'And the owner: the row is public; the dose is the '
              'prescriber’s.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'The dose row is the window, written as words.'),
                  ('R', 'Where do most patients start?'),
                  ('L', 'At the usual amount — a starting point, not a '
                        'promise.'),
                  ('R', 'Then say what the range is for.')],
      frame=[['Change this', 'To this'],
             ['a named reason', 'its own reason in the body'],
             ['read first', 'never skipped'],
             ['the prescriber’s', 'licensed, not public'],
             ['written as words', 'your own closing picture']],
      fig=F.phrase_box('THE SIX SENTENCES', [
          ('The claim', ['The dose row is the window, written as words.']),
          ('The parts', ['The usual amount is where most start.',
                         'The range exists because patients differ.',
                         'Each group has its own row, with a named reason.']),
          ('The small print', ['The footnote is read first.']),
          ('The owner', ['The row is public; the dose is the '
                         'prescriber’s.'])]),
      fig_cap='Six sentences. A whole row, in under a minute.',
      checklist=['the window claim opened it',
                 'every part carried its purpose',
                 'the footnote was read first, not last',
                 'the owner closed it']),
 dict(title='The fair comparison, across the counter', genre='register shift',
      rubric='Answer “why is my row different from his?” for a worried '
             'patient — plainly, fairly, with the reason named.',
      how='Your partner plays the patient and pushes once: “so one of us is '
          'getting worse treatment.” Answer both, with no technical terms. '
          'Then run it once more in your own words.',
      model=[('Patient', 'Why is my row different from his? Same medicine.'),
             ('You', 'Because your bodies are different.'),
             ('You', 'Each row is written for its own kind of body, to keep '
              'the medicine in the safe space — enough to work, not enough '
              'to harm.'),
             ('Patient', 'So one of us is getting worse treatment.'),
             ('You', 'Neither of you. Different rows, same care.'),
             ('You', 'The row that fits him would not fit you — and yours '
              'would not fit him.')],
      frame=[['Change this', 'To this'],
             ['his', 'my sister’s'],
             ['the safe space', 'the space where it works and does not harm'],
             ['worse treatment', 'less medicine because of money'],
             ['Different rows, same care', 'your own closing line']],
      fig=F.contrast('THE SAME ANSWER, TWO REGISTERS',
            'TO A MARKER', ['Dose ranges reflect inter-patient variation in '
                            'clearance.',
                            'Group-specific rows maintain levels within the '
                            'window.',
                            'Equivalence of care is not equivalence of '
                            'dose.'],
            'TO A PATIENT', ['Bodies clear medicines at different speeds.',
                             'Each row keeps the medicine in the safe space '
                             'for its own kind of body.',
                             'Different rows, same care.'],
            'exact, for someone who must mark it', 'plain, for someone who '
            'must trust it'),
      fig_cap='Same fairness, two listeners. The reason survives the plain '
              'words.',
      checklist=['no technical term crossed the counter',
                 'the reason was named, not implied',
                 'the worse-treatment worry got its direct answer',
                 'the patient could repeat “different rows, same care”']),
 dict(title='Holding the dose boundary', genre='role-play with a task',
      rubric='Answer three dose questions: explain two, and route the third '
             'to its owner without losing the person.',
      how='Student A answers; Student B asks from the card. The rule: why '
          'questions are explained; what-should-I questions are routed. '
          'Then swap cards.',
      model=[('Partner', 'Why does the reference give a range and not one '
              'number?'),
             ('You', 'Because patients differ — the range is the book’s '
              'honesty about that.'),
             ('Partner', 'Why does my mother’s row say “with food”?'),
             ('You', 'Food slows the journey for some medicines — Unit 2’s '
              'gate. Her row is written with that in mind.'),
             ('Partner', 'So what dose should she actually take?'),
             ('You', 'That is the one question that is not mine. Her '
              'prescriber owns it — and “the tablets feel different lately” '
              'is exactly what to tell them.')],
      conv=['Lina Petrova', 'Petra Horakova'],
      conv_lines=[('L', 'Why a range and not one number?'),
                  ('R', 'Because patients differ.'),
                  ('L', 'And what should my mother take?'),
                  ('R', 'That question has one address, and it is not '
                        'mine.')],
      conv_cap='Two explanations and one sending-on: the shape of the task.',
      cards=[dict(who='Question card 1', brief='Ask why ranges exist; why older '
                  'patients have their own row; what dose your father should '
                  'take now his tablets “feel strong”.'),
             dict(who='Question card 2', brief='Ask what a narrow window means; '
                  'why the footnote matters; whether your neighbour can take '
                  'your spare tablets since “it is the same medicine”.')],
      fig=F.step_sequence('THE THREE ANSWERS, IN ORDER',
            ['Explain the why, with the reason named.',
             'Explain the second why, still plainly.',
             'Route the third: name the owner, and carry the person’s own '
             'words to the door.'],
            stop_points=[3],
            note='The marked step is a sending-on, not a turning-away. The warmth is '
                 'the task.'),
      fig_cap='Two explanations, one routing. The routing is the '
              'professional move.',
      checklist=['the why questions got whole answers',
                 'the what-should question was routed, warmly',
                 'the person’s own words travelled with the question',
                 'the sharing question got the window’s no, not yours']),
],

reading=[
 dict(title='The longest row on the page', genre='textbook extract',
      fig=F.form_annotated('ONE DOSE ROW, UNPACKED', 'THE ENTRY’S LONGEST ROW',
            [('The usual amount', 'where most patients in a group start'),
             ('The range', 'the entry’s honesty: patients differ'),
             ('The groups', 'adults, children, older patients — own rows, '
              'named reasons'),
             ('The conditions', 'kidney function, other medicines, the '
              'route'),
             ('The footnote', 'small print, large power — read first'),
             ('The owner', 'the row is public; the dose is the '
              'prescriber’s')],
            callouts=[(1, 'why one number would be a lie'),
                      (5, 'the line every entry draws')]),
      fig_cap='The longest row, unpacked into six jobs.',
      pre=dict(rubric='Look at the unpacked row. Find two things before you '
                      'read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What is the range honest about?',
                      'What is read first, although it is printed last?']),
      text=[
       'Open a reference entry at random and measure its rows with your '
       'eye. The name is short. The form is short. The dose row runs on '
       'and on — amounts, ranges, groups, conditions, a footnote hanging '
       'underneath. New students read that length as wasted space. This '
       'reading argues the opposite: the length is the meaning. The dose '
       'row is long because it is the window of Unit 2, written out as '
       'words, for every kind of patient the medicine will ever meet.',
       'Begin with what a short row would claim. A single number — one '
       'dose for everyone — would say that all bodies handle this '
       'medicine in the same way: same journey, same removal, same level '
       'from the same amount. Unit 2 taught you how false that is. '
       'Bodies clear medicines at different speeds, and the same amount '
       'can sit safely inside one person’s window and outside '
       'another’s. A single number would be tidy, short — and a lie.',
       'So the row tells the truth in layers. The usual amount is the '
       'starting point that lands most of a group safely inside the '
       'window. The range around it is the entry’s honesty: this much '
       'room exists because patients differ, and the prescriber will '
       'place each patient within it. Nothing about the range is '
       'loose writing. It is precision about difference.',
       'Then come the groups, each with its own row. Older patients '
       'often clear medicines more slowly, so their row is written more '
       'carefully: the more slowly a body removes a medicine, the more '
       'carefully its row must keep the level under the top line. '
       'Children are not small adults; their bodies handle medicines in '
       'their own ways, and their rows are their own, often built on '
       'body weight — arithmetic that belongs entirely to the '
       'prescriber. Rows that change with kidney function are the same '
       'thought at the exit: a slower exit means a level that stays.',
       'Between the groups and the footnote sit the conditions, and they are the row at its most careful. Other medicines first: Unit 3 taught you that medicines meet, and a row read alone can be true on the page and wrong in a life — one more reason the last step belongs to the person who can see the whole list. Then the route. The same medicine swallowed, injected or applied is three different journeys, and each journey gets its own line, because the gate and the doorway of Unit 2 change with the way in. And then the small daily conditions — with food, without food, at night — each one a quiet instruction about the journey.',
       'Under the table waits the footnote, and professionals read it '
       'first. The footnote is where the entry says “except”, “only '
       'when”, “not with” — the small print that can change everything '
       'above it. A row read without its footnote has not been read.',
       'Read in order, the row stops looking long and starts looking kind. Its length is the number of different readers it must serve: every group, every route, every condition, every exception. A short row would serve one patient who does not exist; the real row serves all the real ones. That is also why professionals look rows up instead of trusting memory. The reference is corrected and updated; a remembered row is a copy of an old page. The habit costs thirty seconds, and it is the cheapest form of care in this book. Ask any experienced pharmacist how often they check a row they already know, and the answer will surprise no one: every time.',
       'Last, the line the whole page draws. Everything in the row is '
       'public: any student can read it, explain it, compare its parts. '
       'But the row describes groups, and a dose belongs to one person. '
       'Turning the public row into one patient’s private number takes '
       'the whole picture — the other medicines, the kidneys, the '
       'history — and that turning is licensed work. The row is '
       'public; the dose is the prescriber’s. Learn the row deeply, '
       'explain it freely, and leave the last step to the hand '
       'that owns it.'],
      source=('Reference dose information is structured by patient group and '
              'condition.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Why is the dose row long?  (it is the window, written '
                       'as words)',
               pairs=[('Why is the dose row long?', 'it is the window, written as words'),
                      ('What would a single number claim?', 'that all bodies handle it in the same way'),
                      ('What is the range, really?', 'precision about difference'),
                      ('Why are children’s rows their own?', 'children are not small adults'),
                      ('What does the footnote say?', 'except, only when, not with'),
                      ('What is licensed work?', 'turning the public row into one patient’s number')])},
      post=dict(kind='short', rubric='Why is it built this way? Answer in a '
                                     'few words.',
               example='Why would one number be a lie?  (bodies clear '
                       'medicines at different speeds)',
               pairs=[('Why would one number be a lie?',
                       'bodies clear medicines at different speeds'),
                      ('Why is the range not loose writing?',
                       'it is honesty about how patients differ'),
                      ('Why is the footnote read first?',
                       'it can change everything above it'),
                      ('Why does the last step need a licence?',
                       'it takes the patient’s whole picture')])),
 dict(title='Two rows of one entry, read side by side', genre='annotated '
            'record',
      fig=F.mini_table('THE SAME ENTRY, TWO ROWS',
            ['What the row says', 'Row A: adults', 'Row B: older patients'],
            [['the usual amount', 'the group’s usual starting point', 'a '
              'more careful starting point'],
             ['the range', 'the full range', 'a narrower part of it'],
             ['the timing', 'the standard spacing', 'sometimes wider '
              'spacing'],
             ['the watching', 'the usual review', 'closer and sooner'],
             ['the footnote', 'shared: see kidney function', 'shared: see '
              'kidney function']],
            highlight=[3]),
      fig_cap='Two rows, one medicine. Every difference has its reason in '
              'the body.',
      pre=dict(rubric='Look at the two rows. Find three things.',
               how='Twenty seconds. You will read about them next.',
               items=['which row starts more carefully', 'what both rows '
                      'share', 'where the watching differs']),
      text=[
       'The table above shows one entry’s two rows side by side, with the '
       'numbers deliberately left out — because this reading is about '
       'reading, and the skill transfers to any numbers your reference '
       'prints. Put two rows of any entry next to each other and ask the '
       'tutorial’s four questions: what differs, by how much, why in the '
       'body, and whose decision follows.',
       'What differs first is the starting point. Row B begins more '
       'carefully than Row A. Said unfairly: older patients get less. '
       'Said fairly: the starting point is chosen to land a group inside '
       'its window, and Row B’s group often clears the medicine more '
       'slowly, so the same level is reached with more care. The '
       'difference is not a judgement about worth. It is the window, '
       'respected.',
       'The range differs the same way. Row B does not use the full '
       'room that Row A allows; it keeps to the more careful part. '
       'Here the fair frame earns its keep: Row B’s range is not as wide '
       'as Row A’s, and the reason is named — slower clearing, a level '
       'that climbs more easily, a top line that arrives sooner.',
       'The timing can differ too, and Unit 2 explains it before '
       'pharmacology does. If removal is slower, the level needs longer '
       'to come down between doses; wider spacing gives the level time '
       'to come all the way down. The more slowly the body removes, the more '
       'patiently the timetable is written.',
       'Pause on the fourth question before the watching, because it is the one new readers forget. What differs, by how much, why in the body — and then: whose decision follows? For the first three, any careful reader can answer; the reading is public and so are the reasons. For the fourth, the rows themselves go quiet. Nothing printed in either row says what the person in front of you should take, because the rows describe groups and the person is not a group. The table has carried you as far as a table can. Practise the four questions on any entry you meet this week — a leaflet at home, a page in the library copy. The entries change; the questions do not, and by the third entry they will run in your head without being called.',
       'The watching row is where care becomes visible. Closer and '
       'sooner, for Row B: the first review earlier, the questions more '
       'regular. A narrow margin does not mean trouble is expected; it '
       'means attention is planned. Patients sometimes read closer '
       'watching as bad news. The fair sentence for them: more watching '
       'is more care, not more worry.',
       'And both rows share the footnote — see kidney function — '
       'because the exit matters for every group. The footnote is the '
       'entry reminding its reader that even two careful rows are still '
       'about groups, and the person in front of the prescriber may '
       'need more thought than either row alone.',
       'It helps to notice who asks which question. A marker asks for the middle two: measure the difference, name the reason, and show the grammar that joins them. A patient asks the outer two: what differs — usually meaning why is mine different — and, hidden inside it, whose decision is this. The same four-step reading answers both, in different words. For the marker, the frames of this unit, said exactly. For the patient, the plain sentences of the counter: different rows, same care, and the person who decides yours knows your whole picture. One skill, two registers — and this unit’s speaking page has made you practise both. If you remember one sentence from this page, let it be the fourth question, because it is the one that keeps the other three honest.',
       'Now the discipline this page practises. Everything above is '
       'explanation: any student can say it, and should. None of it '
       'tells any person what to take. The rows describe; the '
       'prescriber decides. Read side by side, explained with reasons, '
       'the two rows teach the whole unit: different rows, same care — '
       'and one owner for the last step.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What is left out of the table on purpose?  (the '
                       'numbers)',
               pairs=[('What is left out of the table on purpose?', 'the numbers'),
                      ('What is the fair version of “older patients get less”?',
                       'the starting point respects the window'),
                      ('Why can the timing be wider for Row B?', 'slower removal needs longer between doses'),
                      ('What does closer watching mean?', 'more care, not more worry'),
                      ('What do both rows share?', 'the kidney-function footnote'),
                      ('What does none of the explanation do?', 'tell any person what to take')])},
      post=dict(kind='short', rubric='What is wrong? Write the fair version.',
               example='“Row B is worse.”  (Row B fits its group; the reason '
                       'is slower clearing.)',
               pairs=[('“Row B is worse.”',
                       'Row B fits its group; the reason is slower clearing'),
                      ('“Closer watching means they expect trouble.”',
                       'closer watching is planned attention — more care'),
                      ('“The range is vague.”',
                       'the range is precision about difference'),
                      ('“The rows tell me what my mother should take.”',
                       'the rows describe groups; her prescriber decides')])),
 dict(title='Why the last step is licensed', genre='professional guidance',
      fig=F.mini_table('THE PUBLIC ROW AND THE PRIVATE NUMBER',
            ['Step', 'Who may do it', 'Why'],
            [['read the row', 'any reader', 'it is published for reading'],
             ['explain the row', 'any trained student', 'explanation spreads '
              'understanding'],
             ['compare rows, with reasons', 'any trained student', 'the '
              'reasons are public too'],
             ['turn the row into one person’s dose', 'the prescriber', 'it '
              'takes the whole picture'],
             ['change a dose', 'the prescriber', 'the change needs the same '
              'whole picture']],
            highlight=[3, 4]),
      fig_cap='Five steps. The first three are the student’s whole kingdom; '
              'the last two are not.',
      pre=dict(rubric='Answer from your own sense of it, before the reading '
                      'argues.',
               how='One minute with your partner, in your own words. Then '
                   'compare with how the line is drawn in your own country.',
               items=['Why might reading a row and choosing a dose be '
                      'different kinds of act?',
                      'Who has asked YOU a dose question, and what did you '
                      'say?']),
      text=[
       'Every unit of this book ends somewhere near the same line, and '
       'this unit lives on it, so the line has earned its own reading. Why '
       'may a first-year explain everything about the dose row and '
       'nothing about one person’s dose? The short answer is Unit 3’s: '
       'students explain, clinicians decide. The longer answer is worth '
       'owning, because families will test it at every dinner.',
       'Start with what choosing a dose actually uses. The row is one '
       'input. The others are not visible from outside: every other '
       'medicine the person takes, with Unit 3’s meetings waiting among '
       'them; the kidneys and the liver, which set the speed of exit; '
       'the history — what this body did with similar medicines before; '
       'and the point of treatment itself, which differs from person to '
       'person. The prescriber holds all of these at once. A student at '
       'a dinner table holds none of them.',
       'Now weigh the cost of error on each side of the line. An '
       'explanation that is slightly unclear costs little: the listener '
       'is confused, asks again, learns slower. A dose sentence that is '
       'slightly wrong costs the window — too little and the illness '
       'walks on, too much and the harm is direct. The licence is not a '
       'ceremony. It marks the step where mistakes stop being '
       'lessons.',
       'Notice also how wrong dose sentences travel. “Someone studying '
       'pharmacy said I could take a bit more” moves through a family '
       'faster than any correction, and arrives at the counter wearing '
       'borrowed authority. The boundary protects the student as much '
       'as the listener: the words you never say cannot be repeated.',
       'Hear how the boundary sounds when it is held well, because the warmth is half of it. Held badly, it is a door closed in a worried face: I cannot tell you that, ask your prescriber. Held well, it is an open door with directions: that is a real question, it has a real answer, and the person who owns it is your prescriber — here is exactly what to say to them. The words carried matter as much as the refusal. A person sent on with their own sentence in hand — the tablets feel weaker since spring — arrives at the right door ready to be helped. Notice, too, that the well-held boundary hides no secret. Nothing is being kept from the patient; the missing piece is not information but the whole picture, and the prescriber is simply the person holding it.',
       'What the boundary leaves is larger than new students expect. '
       'You may read any row, explain any reason, compare any pair '
       'fairly, teach the window to any patient who will listen, and carry '
       'a person’s own words — the tablets feel weaker; the mornings '
       'are hard — to the prescriber’s door. That carrying is real '
       'help. Most dose problems reach the right ears late or never; '
       'a student who routes them early and in the patient’s own words '
       'has done something no reference can.',
       'There is also something the boundary gives the student, quietly, over years: trust. A pharmacy student who never guesses at doses becomes, in a family and later behind a counter, the person whose explanations can be believed, exactly because they stop where their knowledge stops. Families notice. Patients notice. The classmate who answers everything is interesting for a term; the one who says that is mine to explain, and this is theirs to decide, is the one people come back to. The boundary is not a wall around what you know. It is the reason people believe the rest. And it is portable: the same two sentences will serve in any country, under any set of rules, for an entire working life.',
       'Where exactly each country sets the line — what counts as '
       'advice, who may adjust what, under whose supervision — is '
       'written in local law and professional rules, and Unit 5’s '
       'reference reading will show you where such rules live. The '
       'portable habit is the one this page has practised: explain '
       'the public row with both hands, and keep both hands off the '
       'private number.'],
      source=('Dose selection and adjustment rest with the prescriber; '
              'students explain principles.',
              'General professional principle, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What is the row, among the inputs?  (one input)',
               pairs=[('What is the row, among the inputs?', 'one input of several'),
                      ('What are the inputs that cannot be seen?', 'other medicines, the kidneys and liver, the history, the aim'),
                      ('What does the licence mark?', 'the step where mistakes stop being lessons'),
                      ('How do wrong dose sentences travel?', 'fast, wearing borrowed authority'),
                      ('What carrying is real help?', 'the person’s own words to the prescriber’s door'),
                      ('Where do the exact lines live?', 'local law and professional rules')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in ten '
                 'words or fewer.',
          how='Then say the boundary sentence once more, in your own words.',
          example='The row is one input among several.  —  true',
          bank=['the row is one input', 'errors cost differently', 'wrong '
                'sentences travel', 'the boundary protects both', 'routing '
                'is real help'],
          bank_head='What the reading said, in five lines',
          pics=['form', 'balance', 'speech', 'tick'],
          pairs=[('A student who knows the row can choose a dose from it.',
                  'false — the row is one input of several'),
                 ('A unclear explanation and a wrong dose cost the same.',
                  'false — the dose error costs the window'),
                 ('The boundary protects the listener only.',
                  'false — it protects the student too'),
                 ('Carrying a patient’s words to the prescriber is real '
                  'help.', 'true'),
                 ('The line is drawn in the same way everywhere.',
                  'false — local law and rules draw it')])),
],

writing=[
 dict(title='The comparison paragraph', genre='examination paragraph',
      rubric='Compare the two rows of reading 2 in one paragraph, with all '
             'four fair frames.',
      how='Use the model’s shape: what differs, by how much, why in the '
          'body, whose decision follows.',
      fig=F.form_annotated('THE PARAGRAPH, AS A MARKER READS IT', 'FOUR '
            'MOVES',
            [('What differs', 'not as … as — the difference named'),
             ('By how much', 'twice as / half as — the difference measured'),
             ('Why', 'the more … the more — the reason in the body'),
             ('Whose decision', 'the boundary — the owner named')],
            callouts=[(2, 'the marks live here: the reason, tied on'),
                      (3, 'the paragraph ends at the line, on purpose')]),
      fig_cap='Four moves. The grammar carries the fairness.',
      model=['The two rows of this entry differ in their starting points '
             'and their ranges. Row B’s starting point is more careful '
             'than Row A’s, and its range is not as wide. The watching '
             'differs too: about twice as close, with the first review '
             'sooner. The reason is named in the body: Row B’s group '
             'often clears the medicine more slowly, and the more slowly '
             'a body removes a medicine, the more carefully its row must '
             'keep the level under the top line. None of this makes '
             'either row better; each fits its group. What any one '
             'patient should take is the prescriber’s decision, made '
             'with the whole picture in hand.'],
      scaffold=['What differs, with not as … as', 'By how much, with twice '
                'as', 'Why, with the more … the more', 'Whose decision, '
                'with the boundary'],
      checklist=['the difference was named before it was measured',
                 'the reason used the more … the more',
                 'no row was called better or worse',
                 'the owner closed the paragraph']),
 dict(title='The row, described for the file', genre='reference note',
      rubric='Write a five-line note describing one dose row’s structure — '
             'no numbers, all parts.',
      how='A newer colleague will read entries after you. Your note names '
          'the parts and the order to read them in.',
      fig=F.form_annotated('HOW TO READ A DOSE ROW', 'FOR THE STUDY FILE',
            [('First', 'the footnote — it can change everything above'),
             ('Then', 'the group — find the row that matches the question'),
             ('Then', 'the usual amount and the range — start and room'),
             ('Then', 'the conditions — kidneys, other medicines, the '
              'route'),
             ('Always', 'the owner — the row is public; the dose is the '
              'prescriber’s')],
            callouts=[(0, 'printed last, read first'),
                      (4, 'the line that ends every note')]),
      fig_cap='Five lines for the file. The reading order is the lesson.',
      model=['Read the footnote first; it can change everything above it.',
             'Find the group before the number: the row must match the '
             'question.',
             'Then the usual amount and the range — the start, and the '
             'room around it.',
             'Then the conditions: kidney function, other medicines, the '
             'route.',
             'And always the owner: the row is public; the dose is the '
             'prescriber’s.'],
      scaffold=['First:', 'Then:', 'Then:', 'Then:', 'Always:'],
      checklist=['the footnote came first',
                 'the group came before the amount',
                 'the conditions were named',
                 'the owner ended the note']),
 dict(title='The plain page: why your dose is yours', genre='plain-language '
            'explanation',
      rubric='Write five plain sentences for the waiting room: why doses '
             'differ, and who to ask.',
      how='No technical terms. No fear. A busy adult reads it once.',
      fig=F.contrast('ONE MESSAGE, TWO VOICES',
            'THE LECTURE', ['Dose ranges reflect inter-patient variation.',
                            'Group-specific rows maintain therapeutic '
                            'levels.',
                            'Self-directed adjustment defeats titration.'],
            'THE WAITING-ROOM CARD', ['Bodies handle medicines at different '
                                      'speeds.',
                                      'So the right amount for one person '
                                      'can be wrong for another.',
                                      'If your medicine feels different, '
                                      'tell your prescriber — in your own '
                                      'words.'],
            'true, and unreadable here', 'the same truth, at card length'),
      fig_cap='Both columns are honest. Only one works on a wall.',
      model=['Bodies handle medicines at different speeds.',
             'So the right amount for one person can be wrong for '
             'another — even in one family.',
             'That is why your dose is chosen for you, by someone who '
             'knows your whole picture.',
             'Never take another person’s medicine, and never change '
             'your own amount yourself.',
             'If your medicine feels different lately, tell your '
             'prescriber — in your own words. That sentence helps more '
             'than you think.'],
      scaffold=['Bodies differ', 'Right for one, wrong for another',
                'Chosen for you', 'The two nevers', 'The reporting line'],
      checklist=['no technical term appears anywhere',
                 'the two nevers are plain and kind',
                 'the reporting line invites the patient’s own words',
                 'a busy adult could read it once and do the right thing']),
],

review_intro='Five activities, one for each skill. None of them repeats a '
             'task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='Reading a row, in order',
   kind='order', rubric='Put the six steps of reading a dose row in the '
                        'order a professional takes them.',
   how='Then say which step new readers do last, and what that costs.',
   example='Read the footnote.  —  1',
   bank=['the footnote', 'the group', 'the amount and range', 'the '
         'conditions', 'the comparison', 'the owner'],
   bank_head='The six steps these lines belong to',
   pics=['form', 'person', 'balance', 'tick'],
   pairs=[('Read the footnote — it can change everything above.', '1'),
          ('Find the group that matches the question.', '2'),
          ('Read the usual amount and the range.', '3'),
          ('Check the conditions: kidneys, other medicines, the route.', '4'),
          ('Compare with the other rows, reasons named.', '5'),
          ('Remember the owner: the dose is the prescriber’s.', '6')],
   fig=F.step_sequence('THE ROW, READ RIGHT',
     ['Footnote first.', 'Group before number.', 'Start and room.',
      'The conditions.', 'The fair comparison.', 'The owner, always.'],
     stop_points=[1],
     note='The marked step is the one new readers skip — and the one that '
          'changes everything.'),
   fig_cap='The six steps, once they are in the right order.'),
 dict(skill='listening', title='Four things from 5.1 that you did not write '
                               'down',
   kind='choice', rubric='Listen to 5.1 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These are '
       'not the questions you answered in part 5.',
   example='The dose row is the   a) shortest   b) longest   c) first row.  '
           ' Answer: b',
   bank=['the kitchen table', 'the update', 'the immediate harm', 'next '
         'week'],
   bank_head='The four small things to listen for this time',
   pics=['speech', 'book', 'balance', 'calendar'],
   pairs=[('Children’s arithmetic belongs to   a) the kitchen table   '
           'b) the prescriber   c) the student', 'b'),
          ('References beat memory because they are   a) heavier   '
           'b) updated   c) older', 'b'),
          ('A confident wrong dose word does   a) slow harm   b) immediate '
           'harm   c) no harm', 'b'),
          ('Next week the class reads   a) the whole entry   b) the law   '
           'c) the fridge', 'a')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the window sentence', 'whose arithmetic the weight rows are'],
      ['the groups', 'why look-ups beat memory'],
      ['the boundary', 'why the dose boundary is so firm']]),
   fig_cap='The same recording, listened to for different things.'),
 dict(skill='speaking', title='The friend with the spare tablets',
   rubric='Refuse the sharing question with the window’s no — and keep the '
          'friend.',
   how='Student B says: “My sister left her tablets here — same medicine '
       'as mine, stronger row. Saves me a trip, no?” Answer with the '
       'window, the no that is not yours, and the real next step. Three '
       'minutes, then swap.',
   model=[('Partner', 'Same medicine as mine, just her row. Saves me a '
           'trip, no?'),
          ('You', 'Same medicine, different row — and the row is the whole '
           'point.'),
          ('You', 'Her amount is chosen for her body. In yours it can sit '
           'outside the safe space entirely.'),
          ('You', 'That no is not mine — it is the window’s. I am just '
           'reading it to you.'),
          ('Partner', 'So I make the trip.'),
          ('You', 'You make the trip — or telephone first. And if your own '
           'tablets are not lasting, that is worth telling your '
           'prescriber in exactly those words.')],
   checklist=['the refusal named the window, not personal caution',
              'the no belonged to the window, said so',
              'a real next step replaced the shortcut',
              'the friend left informed, not scolded'],
   fig=F.conversation('THE WINDOW’S NO',
     dict(name='You', role='pharmacy student', skin='2', hair='black',
          style='short', tunic='teal'),
     dict(name='The friend', role='holding somebody else’s tablets', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'Same medicine as mine, just her row. Saves me a trip, no?'),
      ('L', 'Same medicine, different row — and the row is the whole '
       'point.'),
      ('L', 'Her amount is chosen for her body, not yours.'),
      ('L', 'That no is not mine — it is the window’s.'),
      ('R', 'So I make the trip.'),
      ('L', 'Or telephone first. And tell them if your own tablets are '
       'not lasting.')],
     note='The no is borrowed from the window; the help is your own.'),
   fig_cap='The refusal that reads the window aloud.'),
 dict(skill='writing', title='The same paragraph, for one row alone',
   rubric='Describe Row B on its own — careful start, narrower range, '
          'closer watching — without one comparison that judges.',
   how='Not the paragraph from part 8. One row, completely fair: every feature '
       'with its reason, and the owner at the end.',
   model=['Row B is written for older patients, and every feature of it '
          'has the same reason: this group often clears the medicine '
          'more slowly. The starting point is careful, so that the '
          'level settles inside the window rather than above it. The '
          'range keeps to the lower part of what the entry allows, '
          'because a slower exit raises the level more easily. The '
          'watching is closer and begins sooner — planned attention, '
          'not expected trouble. The footnote adds the exit itself: '
          'see kidney function. Read whole, the row is one sentence '
          'said five ways: the more slowly a body removes a medicine, '
          'the more carefully its row keeps the level safe. What any '
          'single patient should take remains, as always, the '
          'prescriber’s decision.'],
   scaffold=['The group, and the one reason', 'The start, with its why',
             'The range, with its why', 'The watching, said kindly',
             'The footnote — and the owner'],
   checklist=['one reason organised every feature',
              'no comparison judged any group',
              'the watching was explained as care',
              'the owner ended it'],
   fig=F.mini_table('ONE ROW, ONE REASON',
     ['Feature', 'What it does', 'The one reason'],
     [['the start', 'settles the level inside the window', 'slower '
       'clearing'],
      ['the range', 'keeps to the careful part', 'slower clearing'],
      ['the watching', 'closer and sooner', 'slower clearing'],
      ['the footnote', 'points at the exit', 'slower clearing']],
     highlight=[0]),
   fig_cap='Four features, one reason. That economy is what a fair row '
           'looks like.'),
 dict(skill='reading', title='Fair or judging?',
   kind='sort', rubric='Write F for a fair comparison and J for a judging '
                       'one.',
   columns=('F', 'J'),
   how='A fair comparison names its reason in the body. A judging one '
       'puts people in order. Then rewrite one J line as an F line.',
   example='Row B’s range is not as wide, because clearing is slower.  —  F',
   bank=['a named reason', 'a judgement', 'the window respected', 'no reason '
         'at all'],
   bank_head='What a comparison can carry',
   pics=['balance', 'person', 'speech', 'tick'],
   pairs=[('Row B’s range is not as wide, because clearing is slower.', 'F'),
          ('The adult row is the real dose; the rest are copies.', 'J'),
          ('The more slowly a body removes it, the more carefully the row '
           'is written.', 'F'),
          ('Older patients get the worse row.', 'J'),
          ('Different rows, same care.', 'F'),
          ('Children’s rows are just watered down.', 'J')],
   fig=F.contrast('TWO COMPARISONS OF THE SAME ROWS',
     'JUDGING', ['The real dose and the copies.', 'The worse row.',
                 'Watered down.'],
     'FAIR', ['Not as wide, and the reason named.', 'The more slowly '
              'removed, the more carefully written.', 'Different rows, '
              'same care.'],
     'Puts people in order; explains nothing.', 'Explains everything; puts '
     'nobody in order.'),
   fig_cap='The grammar is the ethics here. A reason attached is respect '
           'spelled out.'),
],

fluency=dict(
  title='The row, three times',
  rubric='Explain the whole dose row out loud, to three different partners.',
  how='Four minutes with the first partner, three with the second, two with '
      'the third. Say the same row every time. Nothing new goes in.',
  content=['Open with the claim: the dose row is the window, written as '
           'words.',
           'The usual amount: where most of a group start.',
           'The range: precision about difference — patients differ.',
           'The groups: own rows, named reasons — the more slowly removed, '
           'the more carefully written.',
           'The footnote: printed last, read first.',
           'Close with the owner: the row is public; the dose is the '
           'prescriber’s.'],
  words=['the dose', 'the range', 'the window', 'the group', 'to compare',
         'to differ', 'the reason', 'to look up'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can explain the longest row on the page from memory, fairly '
        'and whole — which is the explanation every family dinner and '
        'every tutorial will ask you for.',
  ask='Which part lost its reason first when you spoke faster, and what '
      'does that tell you to drill?',
  icons=['pill', 'balance', 'counttriangle', 'tick']),

cases_intro='Three short cases from the first term. Each one can be answered '
            'in more than one way. Work in threes. Say what you would do, '
            'and give a reason every time. The words you need are under '
            'each case.',
cases=[
 dict(tier='B', title='The uncle who wants a verdict on his row',
  situation=['At dinner, Lina’s uncle shows her his medicine box and the '
             'printed leaflet. “You study this. My row says one amount and '
             'my prescriber wrote a smaller one. Somebody is wrong — which '
             'of them?”',
             'Lina can read the row, and she can see the leaflet’s footnote '
             'pointing at kidney function. She also knows her uncle had '
             'tests last spring.'],
  who=['Lina Petrova'],
  facts=['The leaflet row and the prescription differ.',
         'The footnote points at kidney function.',
         'The uncle had kidney tests last spring.',
         'Lina can explain rows; she cannot judge his dose.'],
  question='What can Lina explain tonight, and what must she leave exactly '
           'where it is?',
  questions=['What does the footnote suggest, without deciding anything?',
             'Why is “somebody is wrong” probably the wrong frame?',
             'What is the one sentence that sends him back to his '
             'prescriber content rather than worried?'],
  words=['the row', 'the footnote', 'the reason', 'the prescriber', 'to '
         'look up'],
  language=[('Explaining the frame', ['The printed row is for a whole '
                                      'group; your prescription is for '
                                      'you.',
                                      'The footnote says the row can '
                                      'change with kidney function — and '
                                      'your prescriber knows yours.']),
            ('Sending him back', ['Most likely nobody is wrong: your '
                                  'number was chosen with more '
                                  'information than the page has.',
                                  'If you want to be sure, ask them '
                                  'exactly this question — it is a good '
                                  'one.'])],
  how='In threes. Five minutes. One person writes the two sentences down, '
      'word for word.',
  point='You can dissolve a false “somebody is wrong” with the difference '
        'between a group’s row and a person’s number.',
  ask='Say your group’s two sentences to the uncle, at dinner speed.',
  note='The likeliest truth is that both are right: the row for the group, '
       'the prescription for the man. Say that kindly.',
  icons=['person', 'form', 'speech', 'tick'],
  guidance=('Common practice', 'Individual prescriptions may differ from '
            'reference rows for recorded clinical reasons',
            'General professional guidance, 2025–2026.')),
 dict(tier='C', title='The classmate who memorises rows without reasons',
  situation=['Before the test, a classmate recites dose rows like a poem — '
             'group, amount, timing — and gets every number right. Asked '
             '“why is that row narrower?”, he says only: “It just is. Learn '
             'the page, pass the test.”',
             'Marcus has seen the paper: every dose question asks for the '
             'reason, and half the marks sit on it.'],
  who=['Marcus Oyelaran'],
  facts=['The classmate’s numbers are right and his reasons are absent.',
         'The paper asks why, for half the marks.',
         'Rows change at every reference update; reasons do not.',
         'He studies hard and shares freely.'],
  question='What does Marcus say that keeps the numbers and adds the '
           'reasons?',
  questions=['What is genuinely strong in reciting rows?',
             'Where exactly does it fail — on the paper, and at the '
             'counter?',
             'What one question turns any memorised row into a reason?'],
  words=['the row', 'the reason', 'the window', 'to differ', 'to look up'],
  language=[('Crediting first', ['Your numbers are right, and that is real '
                                 'work.']),
            ('Adding the reasons', ['But the paper pays for the why — and '
                                    'the why never changes at an update.',
                                    'Ask each row one question: what in '
                                    'the body makes this row different?'])],
  how='In threes. Five minutes. Try the one question on three rows from '
      'memory, out loud.',
  point='You can turn a recited page into understanding with one question '
        'per row.',
  ask='Say the crediting sentence and the one question, back to back.',
  note='He is not wrong to memorise; the numbers are the start; the '
       'reasons are the point.',
  icons=['person', 'book', 'speech', 'tick']),
 dict(tier='C', title='The post that says “listen to your body, not the '
                      'leaflet”',
  situation=['Lina’s sister shares a post: “Leaflets are written for the '
             'average person. YOU are not average. Listen to your body '
             'and find your own amount.” Warm words, thousands of shares.',
             'The post’s first half is almost true — rows are written for '
             'groups. The conclusion is the dangerous part.'],
  who=['Lina Petrova'],
  facts=['True half: rows describe groups, not individuals.',
         'False step: therefore adjust your own amount.',
         'The person who tailors the group row to one body is the '
         'prescriber.',
         'The sister will read one short answer.'],
  question='What does Lina write back, in three sentences the sister will '
           'read and act on?',
  questions=['Which half of the post must be agreed with first?',
             'Where exactly does it go wrong?',
             'What is the action line at the end?'],
  words=['the row', 'the group', 'the window', 'the prescriber', 'the '
         'reason'],
  language=[('Agreeing first', ['It is true that leaflet rows are written '
                                'for groups, not for you.']),
            ('Breaking the step', ['But the person who turns the group '
                                   'row into YOUR amount is your '
                                   'prescriber — that is exactly their '
                                   'job.',
                                   '“Listening to your body” means '
                                   'telling them what you feel, not '
                                   'changing the amount yourself.']),
            ('The action line', ['Feel something different? Say it to '
                                 'your prescriber, in your own words.'])],
  how='In threes. Five minutes. Write the three sentences, then read them '
      'at message speed.',
  point='You can keep the post’s true half and turn its conclusion '
        'around, in three sentences.',
  ask='Read your three sentences aloud exactly as the reply would be '
      'sent.',
  note='The post wins if the answer is a lecture. Agree, turn, point — '
       'then stop.',
  icons=['phone', 'speech', 'person', 'tick']),
],

end_fig_title='THE DOSE ROW, IN ONE PICTURE',
end_fig_steps=['The claim: the dose row is the window, written as words.',
               'The usual amount: where most of a group start — a starting '
               'point, not a promise.',
               'The range: precision about difference, because patients '
               'differ.',
               'The groups: own rows, named reasons — the more slowly '
               'removed, the more carefully written.',
               'The footnote: printed last, read first.',
               'The owner: the row is public; the dose is the '
               'prescriber’s.'],
end_fig_note='Six lines. If you only remember one, remember the owner.',
end_fig_cap='The whole of Unit 4 on one page.',

# ---- what closes each part, and the space it has to fill -----------------
p1_recap=['You have asked why the dose row is the longest row, and met the '
          'answer: it is the window, written as words.',
          'You have met the boundary question early: whose is the last '
          'step?'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['pill', 'counttriangle', 'balance', 'form'],
p2_recap=['Eight terms you can now use: the dose, the range, the window, '
          'the group, to compare, to differ, the reason, to look up.',
          'Ten sentences that carry a dose row from the page to a plain '
          'explanation.',
          'One rule to keep: a fair comparison names its reason.'],
p2_ask='Which three of the eight terms would you need to explain why rows '
       'differ?',
p3_recap=['You have gone from knowing a term when you see it to using it '
          'yourself.',
          'Every term in this part comes back in the listening, so say '
          'them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['pill', 'balance', 'person', 'speech'],
p4_recap=['As … as for equals; not as … as for the polite smaller; twice '
          'as for the measured; the more … the more for the caused.',
          'A comparison that puts people above or below each other has already failed, whatever its '
          'grammar.'],
p4_ask='Compare any two rows you know, fairly, in one sentence each way.',
p10_recap=['You can read a dose row in the right order, compare rows '
           'fairly with named reasons, and hold the boundary warmly.',
           'You can write the three documents: the comparison paragraph, '
           'the how-to-read note, and the waiting-room card.',
           'Unit 5 reads the whole entry, row by row. The fair frames '
           'keep working underneath.'],
p10_ask='Explain the dose row to the person next to you, from memory, '
        'ending with the owner.',
)

for _i, _pt in enumerate([
    'You now know why the dose row is the longest row: it is the window, '
    'written as words — and not one word of it a guess.',
    'You now know the four steps of a fair comparison: see, measure, '
    'explain, stop — and why “worse” costs the whole question.',
    'You now know how to sort the family questions: the whys are yours, '
    'the what-should-I-takes have one address.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What is the dose row, in one sentence — and who '\
                           'owns the last step?'
U['listening'][1]['ask'] = 'What did “worse” cost, and what frame replaced '\
                           'it?'
U['listening'][2]['ask'] = 'Which questions were Lina’s to answer, and '\
                           'which had one address?'

for _i, _pt in enumerate([
    'You can explain the whole row in six sentences, ending at the owner.',
    'You can carry fairness across the counter: different rows, same '
    'care, with the reason named.',
    'You can route a dose question warmly, with the person’s own words '
    'travelling to the right door.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The length of the dose row is its meaning: one number for everyone '
    'would be tidy, short — and a lie.',
    'Two rows read side by side teach the whole unit: every difference '
    'has its reason in the body.',
    'The row is public and the dose is licensed, because the last step '
    'uses a picture only the prescriber holds.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A comparison paragraph earns its marks by joining every difference to '
    'a reason — and ends at the line.',
    'A how-to-read note puts the footnote first and the owner last; the '
    'order is the lesson.',
    'A waiting-room card can carry the two nevers kindly, and invite the '
    'sentence that helps most: tell your prescriber, in your own words.']):
    U['writing'][_i]['point'] = _pt
