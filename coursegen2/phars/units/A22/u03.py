# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='A2.2',
allow=['particular', 'particulars', 'contract', 'voices', 'imaginary', 'scrap', 'inspector', 'inspectors'],
title='The Prescription, Line by Line',
strap='CEFR A2.2  ·  Grammar: each and every, with has — each line '
      'has a job  ·  The paper is taken apart, and every particular '
      'earns its place',
threads={'domain': ['the prescriber', 'the heading', 'the '
                    'particular'],
         'function': ['stating exactly', 'identifying without '
                      'doubt', 'knowing what each line requires']},
can_do=['name the parts of a prescription, from heading to '
        'signature',
        'say what each line has and what every item requires',
        'use each and every with has: each line has a job',
        'explain why a particular is required, not polite',
        'treat a practice paper with the same care as a real one'],
recycles='Unit 2’s dose forms. The names you learned — tablet, '
         'mixture, inhaler — now appear written on item lines, and '
         'must be read exactly.',
prepares='Unit 4, where one of these lines — the direction — '
         'becomes the label, and every word of it must work alone.',

warm=['You have seen prescriptions as a patient. What do you '
      'remember being written on one?',
      'A prescription is read by people who never met the '
      'prescriber. What must the paper do that a conversation '
      'does not?',
      'In your country, what does a prescription look like — '
      'printed, handwritten, or on a computer? What is always on it?'],
warm_fig=F.mini_table('THE PARTS OF THE PAPER',
    ['Part', 'What it has'],
    [['the heading', 'who the paper is for, and from where'],
     ['each item line', 'the medicine, the form, the strength, '
      'the quantity'],
     ['the direction', 'how to take it — the words that become '
      'the label'],
     ['the signature and date', 'who answers for it, and '
      'since when'],
     ['the back', 'sometimes a note; always worth one turn']],
    highlight=[1]),
warm_fig_cap='Five parts, read in order. The item line carries '
             'four particulars — and Unit 2’s form names sit '
             'right inside it.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE PAPER',
    [('the prescriber','pen'),('the heading','form'),
     ('the particular','tick'),('to state','speech'),
     ('to identify','person')], cols=5,
    note='Five words. You will take a whole prescription apart '
         'with them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five parts of a prescription: the '
             'heading, the item lines, the direction, the '
             'signature and date, and the back.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 3',
set_fig_cap='The eight terms you will be able to use by the end '
            'of this unit.',
set=[
 dict(term='the prescriber', pos='noun', thread='domain',
      definition='the person with the right to write a '
                 'prescription, who signs it',
      example='Every paper has one prescriber, and the signature '
              'names them.',
      collocation='the prescriber’s signature  ·  contact the '
                  'prescriber', recycle=[4, 9]),
 dict(term='the heading', pos='noun', thread='domain',
      definition='the top part: who the paper is for, and where '
                 'it comes from',
      example='The heading identifies the patient and the '
              'surgery.',
      collocation='the printed heading  ·  read the heading '
                  'first', recycle=[4, 6]),
 dict(term='the particular', pos='noun', thread='domain',
      definition='one required piece of information on the paper',
      example='Each line has its particulars, and every one is '
              'required.',
      collocation='a missing particular  ·  the required '
                  'particulars', recycle=[5, 8]),
 dict(term='the direction', pos='noun', thread='domain',
      definition='the line that says how the medicine is to be '
                 'taken',
      example='The direction becomes the label, word for word or '
              'better.',
      collocation='a clear direction  ·  the direction line', recycle=[5, 10]),
 dict(term='to state', pos='verb', thread='function',
      definition='to say exactly, in writing, leaving no room for '
                 'guessing',
      example='The paper must state the strength; nobody may '
              'guess it.',
      collocation='state the dose form  ·  clearly stated', recycle=[6, 8]),
 dict(term='to identify', pos='verb', thread='function',
      definition='to say who or which, so that no two can be '
                 'confused',
      example='Two particulars together identify one patient.',
      collocation='identify the patient  ·  identified without '
                  'doubt', recycle=[6, 7]),
 dict(term='to require', pos='verb', thread='function',
      definition='to need by rule, not by politeness',
      example='Every item line requires a strength and a '
              'quantity.',
      collocation='required by law  ·  the paper requires it', recycle=[7, 9]),
 dict(term='to complete', pos='verb', thread='function',
      definition='to have every required particular present',
      example='A paper is completed by its prescriber, never by '
              'its readers.',
      collocation='a completed paper  ·  complete the record', recycle=[7, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go '
         'on.',
receptive=[
 dict(term='the item line', definition='the row that carries one '
      'medicine and its particulars',
      example='Each item line has four particulars to check.'),
 dict(term='the signature', definition='the prescriber’s name, '
      'written by their own hand',
      example='The signature turns a note into a prescription.'),
 dict(term='the date of issue', definition='the day the paper '
      'was signed',
      example='The date of issue says how old the paper is.'),
 dict(term='the age', definition='the patient’s age, required '
      'for a child',
      example='For a child, the age is a required particular.'),
 dict(term='legible', definition='clear enough to read without '
      'guessing',
      example='A particular that is not legible is not stated.'),
 dict(term='the abbreviation', definition='a shortened written '
      'form of a word',
      example='Some abbreviations are safe; many are not.'),
 dict(term='the issuer', definition='the surgery or clinic the '
      'paper comes from',
      example='The heading names the issuer and its telephone '
              'number.'),
 dict(term='the query', definition='the written question sent '
      'about a paper',
      example='A missing particular becomes a query, never a '
              'guess.'),
 dict(term='valid', definition='still good to use, by its date',
      example='An old paper may no longer be valid.'),
 dict(term='the practice paper', definition='a teaching '
      'prescription, used in class',
      example='A practice paper is handled like a real one — '
              'that is the point of it.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They take a prescription apart and '
               'say what every line requires.',
phrases=[
 ('Naming the parts',
  ['The heading identifies the patient and the issuer.',
   'The signature and the date close the paper.']),
 ('Saying what each has',
  ['Each line has a job, and each job has a name.',
   'Every item line has four particulars: medicine, form, '
   'strength, quantity.']),
 ('Saying what is required',
  ['The paper must state the strength — guessing is not '
   'reading.',
   'Every particular is required; none of them is '
   'decoration.']),
 ('Handling what is wrong',
  ['This particular is missing, so I write a query.',
   'A reader never completes a paper; the prescriber does.']),
],
phrase_note='Each looks at the lines one by one; every takes them all at once. Both take has, not have — each '
            'line has, every paper has.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the parts-of-the-paper table above. Do this before '
      'you read anything else in this unit.',
  pairs=[('the prescriber', 'the person who writes and signs the '
          'paper'),
         ('the heading', 'the top part: for whom, and from '
          'where'),
         ('the particular', 'one required piece of information'),
         ('the direction', 'the line that says how to take it'),
         ('to state', 'to say exactly, in writing'),
         ('to require', 'to need by rule, not politeness')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is '
                         'used once.',
      example='The heading identifies the patient and the '
              'surgery.',
      how='The eight terms are on the preview page.',
      pairs=[('Every paper has one ____________, and the '
              'signature names them.', 'prescriber'),
             ('The ____________ identifies the patient and the '
              'surgery.', 'heading'),
             ('A missing ____________ becomes a query.', 'particular'),
             ('The ____________ becomes the label, word for '
              'word or better.', 'direction'),
             ('The paper must ____________ the strength.', 'state'),
             ('Two particulars together ____________ one '
              'patient.', 'identify'),
             ('Every item line ____________s a strength and a '
              'quantity.', 'require'),
             ('A paper is ____________d by its prescriber, '
              'never by its readers.', 'complete')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one '
             'that does not, and say why.',
      how='Say your reason out loud. More than one reason can '
          'be right.',
      example='the heading / the direction / the signature / to '
              'state  —  to state is a verb, the others are '
              'parts of the paper',
      bank=['a part of the paper', 'a verb', 'a person', 'a '
            'quality of writing'],
      bank_head='The four groups these words fall into',
      pics=['form', 'tick', 'person', 'pen'],
      pairs=[('the heading / the direction / the signature / to '
              'state', 'to state'),
             ('to state / to identify / to require / the '
              'prescriber', 'the prescriber'),
             ('legible / valid / complete / the item '
              'line', 'the item line'),
             ('the patient / the prescriber / the issuer / the '
              'particular', 'the particular'),
             ('the strength / the quantity / the form / the '
              'query', 'the query')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the required particulars',
      how='These are the words that live together. Learn them '
          'in pairs.',
      pairs=[('the required ____________s', 'particular'),
             ('the prescriber’s ____________', 'signature'),
             ('a clear ____________', 'direction'),
             ('____________ the patient', 'identify'),
             ('clearly ____________d', 'state'),
             ('the date of ____________', 'issue')]),
 dict(kind='short', rubric='Say these out loud to your partner. '
                           'Then write them.',
      example='Name the four particulars of an item line.  (the '
              'medicine, the form, the strength, the quantity)',
      how='Use the sentences from the preview page. Then, in '
          'your own words, tell your partner what the heading '
          'of a prescription in your country has.',
      pairs=[('Name the four particulars of an item line.',
              'the medicine, the form, the strength, the '
              'quantity'),
             ('Say what the heading does.',
              'The heading identifies the patient and the '
              'issuer.'),
             ('Say what closes the paper.',
              'The signature and the date close the paper.'),
             ('Say the rule about guessing.',
              'The paper must state the strength — guessing is '
              'not reading.'),
             ('Say who completes a paper.',
              'A reader never completes a paper; the prescriber '
              'does.'),
             ('Say what a missing particular becomes.',
              'A missing particular becomes a query, never a '
              'guess.')]),
],

g_point='each and every, with has: each line has a job',
g_source='the saying-what-each-has sentences on the preview page',
g_rule=['Each looks at the members one by one: each line has a '
        'job.',
        'Every looks at all the members at once: every paper has a prescriber.',
        'Both are singular, so both take has, never have.',
        'Each can stand alone — each has its place; every '
        'cannot.',
        'For the group as a group, use all with have: all papers '
        'have headings.'],
g_mnemonic_title='FOUR SHAPES OF EACH AND EVERY',
g_mnemonic=[('each … has', 'one by one, in turn',
             'Each line has a job.', 'tick'),
            ('every … has', 'all of them, at once',
             'Every item line has four particulars.', 'counttriangle'),
            ('each of … has', 'one by one, out of a named group',
             'Each of the five parts has a name.', 'form'),
            ('all … have', 'the group, as a group',
             'All papers have headings.', 'superimposed')],
g_mnemonic_cap='One by one, all at once, out of a group, as a '
               'group: four shapes that count without numbers.',
g_mnemonic_note='If you only learn one thing, learn that each and '
                'every are singular: each line HAS, every paper '
                'HAS.',
g_fig=('TWO WAYS TO DESCRIBE THE PAPER', 'THE WAVE AT THE PAPER',
       ['There is stuff at the top.',
        'The lines have things on them.',
        'Somewhere it says how to take it.',
        'Somebody signed it, probably.'],
       'THE LINE-BY-LINE ACCOUNT',
       ['The heading identifies the patient and the issuer.',
        'Each item line has four particulars.',
        'The direction states how to take it.',
        'The signature and the date close the paper.'],
       'words that wave at the paper', 'words that take it '
       'apart'),
g_fig_cap='The same paper, described two ways. Only one '
          'description can find what is missing.',
g_tasks=[
 dict(kind='gap', rubric='Write each, every, or all.',
      example='____________ line has a job.  →  Each',
      pairs=[('____________ line has a job.', 'Each'),
             ('____________ item line has four particulars.', 'Every'),
             ('____________ papers have headings.', 'All'),
             ('____________ of the five parts has a name.', 'Each'),
             ('____________ paper has one prescriber.', 'Every'),
             ('____________ directions have to be clear.', 'All')]),
 dict(kind='gap', rubric='Write has or have.',
      example='Each line ____________ a job.  →  has',
      pairs=[('Each line ____________ a job.', 'has'),
             ('Every paper ____________ a prescriber.', 'has'),
             ('All item lines ____________ particulars.', 'have'),
             ('Each of the parts ____________ a name.', 'has'),
             ('Every direction ____________ to work alone.', 'has'),
             ('The two dates ____________ to agree.', 'have')]),
 dict(kind='short', rubric='Rewrite the wave as a line-by-line account.',
      example='There is stuff at the top.  →  The heading '
              'identifies the patient and the issuer.',
      pairs=[('There is stuff at the top.',
              'The heading identifies the patient and the '
              'issuer.'),
             ('The lines have things on them.',
              'Each item line has four particulars.'),
             ('Somewhere it says how to take it.',
              'The direction states how to take it.'),
             ('Somebody signed it, probably.',
              'The signature and the date close the paper.'),
             ('It is all there, more or less.',
              'Every required particular is present.'),
             ('Some number is missing somewhere.',
              'The strength is missing on the second item '
              'line.')]),
 dict(kind='gap', rubric='Find what is wrong in each line and '
                         'write the right word.',
      example='Each lines has a job.  →  line',
      pairs=[('Each lines has a job.', 'line'),
             ('Every paper have a prescriber.', 'has'),
             ('All paper have headings.', 'papers'),
             ('Each of the part has a name.', 'parts'),
             ('Every item line has four particular.', 'particulars'),
             ('The direction state how to take it.', 'states')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you listen, '
             'then the task after. The transcripts are at the back '
             'of this book, but do not read them first.',
listening=[
 dict(title='Three voices on one page', genre='lecture extract',
      what='Dr Ricci’s lecture: the prescription as a contract '
           'between three people who may never meet',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'A prescription is a contract with '
                        'three voices.'),
                  ('L', 'The prescriber speaks: give this, '
                        'this strongly, this much.'),
                  ('L', 'The patient is identified: this '
                        'person, no other.'),
                  ('L', 'And the dispenser answers: read, '
                        'checked, supplied.'),
                  ('L', 'Every particular serves one of the '
                        'three voices.')],
      conv_note='A lecture, so one voice. The five lines above '
                'are its skeleton.',
      conv_cap='Three voices on one page — and every particular '
               'belongs to one of them.',
      fig=F.mini_table('WHICH VOICE OWNS WHICH PARTICULAR',
            ['Voice', 'Its particulars'],
            [['the prescriber speaking', 'medicine, form, '
              'strength, quantity, direction'],
             ['the patient identified', 'name, address, date of '
              'birth, age for a child'],
             ['the dispenser answering', 'the checks, the '
              'endorsements, the record'],
             ['the issuer behind it all', 'the heading and its '
              'telephone number'],
             ['time itself', 'the date of issue — how old is '
              'this promise?']],
            highlight=[0]),
      fig_cap='Five owners, every particular accounted for. '
              'Listen for which voice Dr Ricci calls the '
              'quietest.',
      script=[('Dr Ricci', 'Here is a prescription on the screen. Today I want you to hear it instead — because a prescription is a conversation written down, a small contract between three voices that may never meet.'),
              ('Dr Ricci', 'The first voice is the prescriber. '
               'Give this medicine, in this form, at this '
               'strength, in this quantity, taken this way. '
               'Five decisions, five particulars. When a particular is missing, the voice breaks off '
               'in the middle of its sentence — and nobody '
               'else may finish that sentence for it.'),
              ('Dr Ricci', 'The second voice does not speak; '
               'it is spoken about. The heading identifies '
               'the patient: this person, at this address, '
               'born on this day — and for a child, the age '
               'as well. Why so many particulars for one '
               'quiet voice? Because names repeat, and the '
               'medicine must find exactly one body in a '
               'town full of similar names.'),
              ('Dr Ricci', 'The third voice is the dispenser — one of you, soon. This voice answers the paper: read, checked, queried '
               'where it had to be, supplied, recorded. Your '
               'voice is the quietest on the page, and it is '
               'the one that makes the other two true.'),
              ('Dr Ricci', 'And around all three, the issuer '
               'and the date: where this promise comes from, '
               'and how old it is. A contract nobody can '
               'date is a contract nobody can trust.'),
              ('Dr Ricci', 'So when this course asks you to learn the particulars, remember that none of them is decoration. Each particular serves a voice. '
               'Remove one, and somewhere on that page, a '
               'voice goes silent in the middle of its '
               'sentence.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what Dr Ricci calls '
                 'a prescription.',
          how='Use the voices table. Decide, then listen.',
          example='A prescription is   a) a list   b) a contract '
                  'with three voices   c) a letter.   Answer: b',
          bank=['the prescriber', 'the patient', 'the '
                'dispenser', 'the issuer'],
          bank_head='The owners of the particulars',
          pics=['pen', 'person', 'tick', 'form'],
          pairs=[('The first voice is   a) the patient   b) the '
                  'prescriber   c) the issuer', 'b'),
                 ('The patient’s voice   a) speaks loudest   b) '
                  'is spoken about   c) signs the paper', 'b'),
                 ('The dispenser’s voice is   a) the quietest   '
                  'b) the oldest   c) missing', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='A small contract between three voices.',
               pairs=[('A prescription is a conversation written '
                       '____________.', 'down'),
                      ('Five decisions, five '
                       '____________.', 'particulars'),
                      ('Nobody else may finish that '
                       '____________ for it.', 'sentence'),
                      ('The medicine must find exactly one '
                       '____________.', 'body'),
                      ('A contract nobody can date is a '
                       'contract nobody can ____________.', 'trust'),
                      ('Each particular serves a '
                       '____________.', 'voice')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What are the three voices?  (prescriber, '
                       'patient, dispenser)',
               pairs=[('What are the three voices?',
                       'the prescriber, the patient, the '
                       'dispenser'),
                      ('What happens when a particular is '
                       'missing?',
                       'a voice breaks off mid-sentence, and '
                       'nobody may finish it'),
                      ('Why so many particulars for the quiet '
                       'patient?',
                       'names repeat — the medicine must find '
                       'exactly one body'),
                      ('Whose is the quietest voice?',
                       'the dispenser’s — and it makes the '
                       'other two true'),
                      ('What is a contract without a date?',
                       'one that nobody can trust')])),
 dict(title='A paper taken apart on the bench', genre='bench '
            'tutorial',
      what='Petra and Lina reading a teaching prescription line '
           'by line, naming what each line has',
      speakers=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'Start at the heading. What does it '
                        'have?'),
                  ('R', 'The patient, the address, the date '
                        'of birth — and the issuer.'),
                  ('L', 'The first item line?'),
                  ('R', 'Medicine, form, strength, quantity. '
                        'All four present.'),
                  ('L', 'Say the form out loud.'),
                  ('R', 'Tablets. Unit 2 was for '
                        'something.')],
      conv_cap='A teaching paper, read with the question: what '
               'does each line have?',
      fig=F.step_sequence('THE BENCH READING, STEP BY STEP',
            ['The heading: who, where, born when, from '
             'which issuer.',
             'Item line one: medicine, form, strength, '
             'quantity.',
             'Item line two: the same four — checked, not '
             'assumed.',
             'The direction: words a patient could follow.',
             'The close: signature and date of issue.'],
            note='Five steps. Listen for the particular Lina '
                 'nearly misses.'),
      fig_cap='The bench reading, before you hear it.',
      script=[('Petra', 'Teaching paper number four. Take it '
               'apart for me, line by line.'),
              ('Lina', 'The heading first. It has the '
               'patient: name, address, date of birth.'),
              ('Petra', 'Is that all the heading has?'),
              ('Lina', 'No — the issuer. Riverside Surgery, '
               'and a telephone number.'),
              ('Petra', 'Good. Why does the issuer matter to '
               'us?'),
              ('Lina', 'If there is a query, that number is '
               'where it goes.'),
              ('Petra', 'First item line.'),
              ('Lina', 'The medicine. The form — tablets. '
               'The strength, in milligrams. The quantity, '
               'twenty-eight.'),
              ('Petra', 'Four particulars. And the second '
               'item?'),
              ('Lina', 'Medicine, form — a mixture. '
               'Strength… yes, stated. Quantity, one '
               'bottle, one hundred millilitres.'),
              ('Petra', 'You slowed down at the strength. '
               'Why?'),
              ('Lina', 'Because I nearly read past it. '
               'Mixtures state strength per five '
               'millilitres, and the line is easy to read past.'),
              ('Petra', 'Good catch. The direction?'),
              ('Lina', 'One tablet twice daily after food. '
               'And for the mixture: ten millilitres at '
               'night.'),
              ('Petra', 'Could a patient follow those words '
               'alone?'),
              ('Lina', 'Yes. Each direction has an amount, a '
               'time, and a how.'),
              ('Petra', 'And the close?'),
              ('Lina', 'Signature — Dr Lindgren — and the '
               'date of issue, last Monday.'),
              ('Petra', 'So give me the verdict, in one '
               'sentence.'),
              ('Lina', 'Every required particular is '
               'present; the paper is complete.'),
              ('Petra', 'That sentence, said honestly, is '
               'the whole skill. Tomorrow I will give you a '
               'paper where it is not true.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the bench '
                 'reading asks of each line.',
          how='Use the five-steps figure. Decide, then listen.',
          example='The question for each line is   a) who wrote '
                  'it   b) what does it have   c) how old is '
                  'it.   Answer: b',
          bank=['the heading', 'the item lines', 'the '
                'direction', 'the close'],
          bank_head='The four stations of the bench reading',
          pics=['form', 'pill', 'speech', 'pen'],
          pairs=[('The heading has the patient and   a) the '
                  'price   b) the issuer   c) the form', 'b'),
                 ('Each item line has   a) three particulars   '
                  'b) four particulars   c) five', 'b'),
                 ('The verdict sentence says every particular '
                  'is   a) present   b) printed   c) '
                  'guessed', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Teaching paper number four.',
               pairs=[('If there is a query, that number is '
                       'where it ____________.', 'goes'),
                      ('The form — ____________.', 'tablets'),
                      ('Because I nearly read ____________ '
                       'it.', 'past'),
                      ('Each direction has an amount, a time, '
                       'and a ____________.', 'how'),
                      ('And the date of issue, last '
                       '____________.', 'Monday'),
                      ('Every required particular is '
                       '____________.', 'present')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does the heading have, in full?  '
                       '(patient: name, address, date of birth '
                       '— and the issuer with its number)',
               pairs=[('What does the heading have, in full?',
                       'the patient’s three details, and the '
                       'issuer with its telephone number'),
                      ('Which particular did Lina nearly '
                       'miss?',
                       'the mixture’s strength, stated per '
                       'five millilitres'),
                      ('What must a direction have?',
                       'an amount, a time, and a how'),
                      ('What is the verdict sentence?',
                       'every required particular is present; '
                       'the paper is complete'),
                      ('What happens tomorrow?',
                       'a paper where the verdict sentence is '
                       'not true')])),
 dict(title='Only a practice paper', genre='student discussion',
      what='Lina and Marcus arguing about a classmate who '
           'filled in a gap on a teaching prescription',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'He wrote the strength in himself. On '
                        'the practice paper.'),
                  ('R', 'It is only a practice paper.'),
                  ('L', 'The paper is practice. The habit is '
                        'real.'),
                  ('R', 'So what should he have done?'),
                  ('L', 'What we will do for forty years: '
                        'write a query.'),
                  ('R', 'Even when the patient is '
                        'imaginary.')],
      conv_cap='A filled-in gap on a paper that does not '
               'matter — and a habit that does.',
      fig=F.contrast('TWO WAYS TO TREAT A PRACTICE PAPER',
            '“IT IS ONLY PRACTICE”', ['The gap is filled in by '
                                      'the student.',
                                      'The exercise finishes '
                                      'faster.',
                                      'The habit learned: '
                                      'readers may complete '
                                      'papers.',
                                      'The habit waits for a '
                                      'real Tuesday.'],
            '“THE HABIT IS REAL”', ['The gap gets a query, '
                                    'like a real one.',
                                    'The exercise takes five '
                                    'minutes longer.',
                                    'The habit learned: '
                                    'readers query; '
                                    'prescribers complete.',
                                    'The habit is ready for '
                                    'the real Tuesday.'],
            'practising the shortcut', 'practising the '
            'profession'),
      fig_cap='Two students, two habits, one future counter. '
              'Practice papers exist to train the second '
              'column.',
      script=[('Marcus', 'You saw what Tomas did with '
               'teaching paper six?'),
              ('Lina', 'The missing strength. He wrote it in '
               'himself and finished first.'),
              ('Marcus', 'And Petra gave him zero. Harsh, '
               'for a practice paper.'),
              ('Lina', 'Was it? What exactly was he '
               'practising?'),
              ('Marcus', 'Finishing, I suppose. The exercise '
               'says complete the dispensing.'),
              ('Lina', 'And the paper had a gap. The real '
               'exercise was the gap.'),
              ('Marcus', 'You think she built it in on '
               'purpose.'),
              ('Lina', 'She told us she would. Tomorrow I '
               'will give you a paper where the verdict '
               'sentence is not true — remember?'),
              ('Marcus', 'So the right answer was a query.'),
              ('Lina', 'Two lines: the strength is not '
               'stated on item one; query sent to the '
               'issuer. Then stop.'),
              ('Marcus', 'Stop? The exercise is not '
               'finished.'),
              ('Lina', 'It is finished. On a real Tuesday, '
               'stopped-and-queried is finished. Supplying '
               'is not the only ending.'),
              ('Marcus', 'It is only a practice paper, '
               'though. No patient exists.'),
              ('Lina', 'The patient is imaginary. The habit '
               'is not. Whatever my hand practises now, it '
               'will do later without asking me.'),
              ('Marcus', 'So Petra is not marking the paper. '
               'She is marking the habit.'),
              ('Lina', 'And the habit Tomas showed her was: '
               'when a voice breaks off, I finish its '
               'sentence. That habit fails a course — '
               'because one day it fails a person.'),
              ('Marcus', 'Zero seems fair, suddenly.'),
              ('Lina', 'He can resit it. The Tuesday '
               'cannot.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what Petra was '
                 'really marking.',
          how='Look at the two-ways figure. Decide, then '
              'listen.',
          example='Petra marked   a) the handwriting   b) the '
                  'habit   c) the speed.   Answer: b',
          bank=['the gap', 'the query', 'the zero', 'the '
                'habit'],
          bank_head='The four pieces of the story',
          pics=['cross', 'pen', 'balance', 'tick'],
          pairs=[('Tomas filled in   a) the quantity   b) the '
                  'strength   c) the date', 'b'),
                 ('The real exercise was   a) speed   b) the '
                  'gap   c) the handwriting', 'b'),
                 ('Lina says stopped-and-queried is   a) '
                  'failure   b) finished   c) lazy', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='He wrote it in himself and finished '
                       'first.',
               pairs=[('The real exercise was the '
                       '____________.', 'gap'),
                      ('Supplying is not the only '
                       '____________.', 'ending'),
                      ('The patient is imaginary. The habit '
                       'is ____________.', 'not'),
                      ('Whatever my hand practises now, it '
                       'will do later without '
                       '____________ me.', 'asking'),
                      ('She is marking the '
                       '____________.', 'habit'),
                      ('He can resit it. The Tuesday '
                       '____________.', 'cannot')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What did Tomas do?  (filled in the '
                       'missing strength himself)',
               pairs=[('What did Tomas do?',
                       'wrote the missing strength in himself '
                       'and finished first'),
                      ('What was the exercise really '
                       'testing?',
                       'the gap — whether students query or '
                       'complete'),
                      ('What is the right two-line answer?',
                       'the strength is not stated; query '
                       'sent to the issuer'),
                      ('Why does a practice paper deserve '
                       'real habits?',
                       'the hand practises now what it will '
                       'do later without asking'),
                      ('What fails one day if the habit '
                       'fails?',
                       'a person, on a real Tuesday')])),
],

speaking=[
 dict(title='The paper, taken apart out loud', genre='scripted '
            'model',
      rubric='Take a teaching prescription apart: heading, item '
             'lines, direction, close — saying what each has.',
      how='Work in pairs. Read the model twice. Then close the '
          'book and take your partner’s paper card apart in the '
          'same order.',
      model=[('You', 'The heading has the patient and the '
              'issuer.'),
             ('You', 'Item line one has all four particulars: '
              'medicine, form, strength, quantity.'),
             ('You', 'Item line two has four as well — the '
              'mixture states strength per five millilitres.'),
             ('You', 'The direction has an amount, a time and a '
              'how.'),
             ('You', 'The close has the signature and the date '
              'of issue.'),
             ('You', 'Verdict: every required particular is '
              'present.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Item line one has all four '
                        'particulars.'),
                  ('R', 'Name them as you point.'),
                  ('L', 'Medicine, form, strength, '
                        'quantity.'),
                  ('R', 'And the verdict?')],
      frame=[['Change this', 'To this'],
             ['all four particulars', 'what your card really '
              'shows'],
             ['the mixture', 'the form on your card'],
             ['every particular present', 'your card’s true '
              'verdict'],
             ['the close', 'what your card’s close has']],
      fig=F.phrase_box('THE TAKE-APART, IN FIVE LINES', [
          ('Heading', ['It has the patient and the issuer.']),
          ('Items', ['Each line has four particulars.']),
          ('Direction', ['It has an amount, a time and a '
                         'how.']),
          ('Close', ['It has the signature and the date.']),
          ('Verdict', ['Every required particular is present — '
                       'or the gap, named.'])]),
      fig_cap='A whole take-apart in five spoken lines, ending '
              'in a verdict.',
      checklist=['every line was asked: what does it have?',
                 'each and every took has, never have',
                 'the four particulars were named, not waved '
                 'at',
                 'the verdict was true for the card in hand']),
 dict(title='The wave, repaired', genre='register shift',
      rubric='A partner waves at the paper; you give the line-by-line account.',
      how='Your partner reads the waving column from the grammar figure. You answer each wave with a sentence that states and identifies. Then swap.',
      model=[('Partner', 'There is stuff at the top.'),
             ('You', 'The heading identifies the patient and '
              'the issuer.'),
             ('Partner', 'The lines have things on them.'),
             ('You', 'Each item line has four particulars.'),
             ('Partner', 'Somebody signed it, probably.'),
             ('You', 'The signature and the date close the '
              'paper — Dr Lindgren, last Monday.')],
      frame=[['Change this', 'To this'],
             ['stuff at the top', 'the heading, named in '
              'full'],
             ['things on the lines', 'the four particulars'],
             ['probably signed', 'the signature and its '
              'date'],
             ['more or less there', 'the verdict sentence']],
      fig=F.contrast('WAVING AND STATING',
            'WAVING', ['stuff at the top',
                       'things on the lines',
                       'signed, probably'],
            'STATING', ['the heading identifies the patient',
                        'each line has four particulars',
                        'signed and dated, by name'],
            'cannot find a gap', 'finds every gap'),
      fig_cap='A wave cannot find a gap. A statement can — '
              'that is the whole difference.',
      checklist=['every wave got a stating sentence',
                 'identify and state were both used',
                 'nothing stayed “probably”',
                 'the account ended with a verdict']),
 dict(title='The query, spoken first', genre='role-play with a '
            'task',
      rubric='Find the missing particular on a card and say the '
             'two-line query out loud before writing it.',
      how='Student A holds the card and plays the tutor; '
          'Student B reads line by line, finds the gap, and '
          'speaks the query. Then swap.',
      model=[('You', 'The heading is complete. Item line one '
              'is complete.'),
             ('You', 'Item line two: medicine, form, quantity '
              '— and the strength is not stated.'),
             ('Tutor', 'So what happens now?'),
             ('You', 'A query, not a guess.'),
             ('You', 'Query: the strength is not stated on '
              'item two; sent to the issuer.'),
             ('Tutor', 'And then you stop. Stopped-and-queried '
              'is finished.')],
      conv=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'What does item two have?'),
                  ('R', 'Medicine, form, quantity — and no '
                        'stated strength.'),
                  ('L', 'So?'),
                  ('R', 'A query to the issuer. Then I '
                        'stop.')],
      cards=[dict(who='Paper card 1', brief='Heading complete; '
                  'item one complete; item two is a mixture '
                  'with medicine, form and quantity but no '
                  'stated strength. The query names the line '
                  'and goes to the issuer.'),
             dict(who='Paper card 2', brief='Both item lines '
                  'complete; the close has a signature but no '
                  'date of issue. The query names the missing '
                  'date — and nobody supplies an “obvious” '
                  'one.')],
      fig=F.step_sequence('FROM GAP TO QUERY',
            ['Read line by line until a line does not have '
             'what it requires.',
             'Name the gap exactly: which particular, which '
             'line.',
             'Say the query out loud: two lines, no guesses.',
             'Send it to the issuer named in the heading.',
             'Stop. Stopped-and-queried is a finished state.'],
            stop_points=[4],
            note='The marked step is the hardest: stopping is '
                 'finishing, when the paper has a gap.'),
      fig_cap='Five steps from a gap to a sent query — and the '
              'discipline of stopping.',
      checklist=['the gap was named with its line and its '
                 'particular',
                 'the query had two lines and zero guesses',
                 'the issuer was named as the destination',
                 'the exercise ended at stopped-and-queried']),
],

reading=[
 dict(title='Why every particular is required',
      genre='textbook extract',
      fig=F.mini_table('EACH PARTICULAR, AND WHAT IT PREVENTS',
            ['Particular', 'The failure it prevents'],
            [['the patient’s three details', 'the right medicine '
              'in the wrong hands'],
             ['the form', 'the right medicine taken the wrong '
              'way'],
             ['the strength', 'the right medicine at the wrong '
              'power'],
             ['the quantity', 'too little to work, or too much '
              'to be safe'],
             ['the signature and date', 'a paper nobody answers '
              'for, or one too old to trust']],
            highlight=[2]),
      fig_cap='Five particulars, five failures that never '
              'happen — while the particulars are all there.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which particular protects against the '
                      'wrong power?',
                      'What does the signature make somebody '
                      'do?']),
      text=[
       'A student meeting their first prescription form sees a small office object: boxes, lines, a place to '
       'sign. It seems like too much. Why must the address be there, '
       'when the name is? Why state the form, when the '
       'strength is written? Why does a missing date stop a '
       'supply, when the medicine itself is sitting on the '
       'shelf, in date and ready? This reading answers with '
       'one idea: a prescription is a machine built out of '
       'particulars, and every particular is a wall against '
       'one particular failure.',
       'Begin with the patient’s details. One name finds many '
       'people; a name and an address finds fewer; a name, '
       'address and date of birth finds one. The first wall, '
       'then, stands against the oldest failure in pharmacy: '
       'the right medicine in the wrong hands. For a child, '
       'the age joins the list, because so much of a child’s '
       'dose is decided by how many years and kilograms are '
       'standing behind the name.',
       'Then the item line and its four particulars. The medicine names what. The form — Unit 2’s whole vocabulary — names how it enters the body. The strength names how much power rides in each tablet or five millilitres, and the quantity names how long the treatment lasts. Remove any one of the four and the '
       'others cannot carry its weight. A medicine without a form could be a tablet or drops. A form without a strength could be either of two bottles, and a strength without a quantity is a treatment with no end.',
       'The direction is the strangest particular, because it '
       'is written for somebody who will never see the '
       'prescription: the patient reads it later, on the '
       'label, standing in a kitchen. That is why the '
       'direction must already work alone — an amount, a '
       'time, a how — and why Unit 4 gives it a whole unit of its own.',
       'Last, the close. The signature makes one person '
       'answerable for everything above it; an unsigned paper '
       'is an opinion, not an instruction. The date of issue '
       'tells every later reader how old the promise is, '
       'because bodies change, treatments change, and an old '
       'paper may describe a patient who no longer exists. A '
       'contract nobody can date is a contract nobody can '
       'trust.',
       'Seen this way, the too-much feeling disappears. Nothing on '
       'the form is decoration, and nothing is there just to make office work easy. Each particular has one job, '
       'and every job is to stop a specific accident before '
       'it starts. The day you meet a paper with a particular missing — and you will, this term — you now know what to think. Somewhere on this page, a wall has a hole in it. The query you write is the repair, and the '
       'prescriber is the only builder allowed to fill it.'],
      source=('Prescription requirements exist as safety '
              'particulars; each required element guards '
              'against a specific class of error.',
              'Standard pharmacy-law teaching, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the form seem like at first?  '
                       '(a fussy bureaucratic object)',
               pairs=[('What does the form seem like at '
                       'first?',
                       'a small fussy object of boxes and '
                       'lines'),
                      ('What is a prescription, in one idea?',
                       'a machine built out of particulars, '
                       'each a wall against one failure'),
                      ('Why does the age join a child’s '
                       'details?',
                       'a child’s dose depends on the years '
                       'and kilograms behind the name'),
                      ('Why can no particular carry another’s '
                       'weight?',
                       'a form without a strength could be '
                       'either of two bottles'),
                      ('Who is the direction really written '
                       'for?',
                       'the patient, reading the label later, '
                       'in a kitchen'),
                      ('What is an unsigned paper?',
                       'an opinion, not an instruction')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why three details for one patient?  (one '
                       'name finds many; three details find '
                       'one)',
               pairs=[('Why three details for one patient?',
                       'one name finds many people; three '
                       'details find one'),
                      ('Why must the direction work alone?',
                       'its reader never sees the '
                       'prescription — only the label'),
                      ('Why does an old date weaken a paper?',
                       'bodies and treatments change; the '
                       'patient it describes may be gone'),
                      ('What is a query, in the reading’s last '
                       'image?',
                       'the repair of a wall — filled only by '
                       'the builder')])),
 dict(title='One paper, read by four readers', genre='annotated '
            'scene',
      fig=F.contrast('THE SAME PAPER, FOUR PAIRS OF EYES',
            'WHAT THE PATIENT SEES', ['my name, spelled '
                                      'right',
                                      'the medicine the doctor '
                                      'promised',
                                      'words I will meet again '
                                      'on the label'],
            'WHAT THE PROFESSION SEES', ['an identified '
                                         'patient — three '
                                         'details matched',
                                         'four particulars per '
                                         'item, each checked',
                                         'a signature that makes '
                                         'one person '
                                         'answerable'],
            'a promise about me', 'a machine to be checked, '
            'part by part'),
      fig_cap='The same page is a promise to one reader and a '
              'machine to another. Students must learn to see '
              'both.',
      pre=dict(rubric='Look at the two columns. Find three '
                      'things.',
               how='Twenty seconds. You will read about each '
                   'one next.',
               items=['what the patient reads the paper as',
                      'what the profession reads it as',
                      'which reader checks particulars one by '
                      'one']),
      text=[
       'Put one prescription on a table and invite four '
       'people to read it: the patient, the prescriber, the '
       'dispenser, and — years later — an inspector. The '
       'words on the page do not change. The reading does, '
       'completely, and a pharmacy student must learn all '
       'four readings, because the paper must survive every '
       'one of them.',
       'The patient reads a promise. My name, the medicine '
       'we discussed, something that will make this week '
       'better. Patients rarely read the strength and almost '
       'never the quantity; they trust the system to have '
       'done that. This trust is not lazy. It is the '
       'whole point of having a profession: people hand over '
       'the checking so they can get on with being ill and '
       'getting well.',
       'The prescriber reads a decision made under time. '
       'Every particular they wrote was a choice: this '
       'medicine and not its neighbour, this form for this '
       'patient, this strength to start with, this quantity '
       'until review. When a dispenser later queries a missing strength, the query is not an accusation. It is a request for the one copy of the decision that exists, which is in the prescriber’s head and should have been on the paper.',
       'The dispenser — you, soon — reads a checklist. Does '
       'the heading identify one patient, and only one? '
       'Does each item line have its four particulars? Does '
       'every direction have an amount, a time and a how? '
       'Does the close carry a signature and a date that '
       'together make the paper answerable and fresh? This '
       'reading is slower than the patient’s and colder than '
       'the prescriber’s, and it is the reading that makes the other two safe. Notice that it is also the only reading that happens every single time. Patients trust, prescribers remember, inspectors sample — but the checklist runs on every paper, every day, which is why this book gives it a whole unit.',
       'And the inspector, years later, reads a record. '
       'Long after the medicine is taken and the patient is well, the paper remains. It is evidence of who decided what, who supplied what, and whether the machine of particulars was running that day. Papers are kept '
       'for years for exactly this reader. A paper that was '
       'complete serves them in thirty seconds; a paper '
       'with an unfilled gap and no query tells them a '
       'story nobody wants to be in.',
       'Four readers, one page. The patient needs the paper '
       'to be kind; the prescriber needs it to be exact; '
       'the dispenser needs it to be complete; the '
       'inspector needs it to be honest. The remarkable '
       'thing — and the reason this unit exists — is that '
       'the same short list of particulars, all present and '
       'all stated, satisfies all four at once.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the patient read?  (a '
                       'promise)',
               pairs=[('What does the patient read?',
                       'a promise — my name, the medicine we '
                       'discussed'),
                      ('Why is the patient’s trust not '
                       'laziness?',
                       'handing over the checking is the point '
                       'of having a profession'),
                      ('What is a query to the prescriber?',
                       'a request for the decision that should '
                       'have been on the paper'),
                      ('What does the dispenser read?',
                       'a checklist — particulars, directions, '
                       'signature, date'),
                      ('What does the inspector read, years '
                       'later?',
                       'a record of who decided and supplied '
                       'what'),
                      ('What satisfies all four readers at '
                       'once?',
                       'every particular present and stated')])},
      post=dict(kind='short', rubric='What is missing? Write what '
                                     'the complete paper gives '
                                     'that reader instead.',
               example='The patient, if the form is unclear…  '
                       '(a label whose words they will meet '
                       'again, exactly)',
               pairs=[('The patient, with an unclear direction…',
                       'a direction with an amount, a time and '
                       'a how'),
                      ('The prescriber, when memory fades…',
                       'the decision stated on the paper, not '
                       'in a head'),
                      ('The dispenser, on a busy day…',
                       'a checklist that can be run in the '
                       'same order every time'),
                      ('The inspector, years later…',
                       'a thirty-second answer instead of a '
                       'story')])),
 dict(title='The habit is real', genre='explainer',
      fig=F.step_sequence('HOW A HABIT IS BUILT, EITHER WAY',
            ['A practice paper arrives with a built-in gap.',
             'The hand wants to finish; the gap is in the '
             'way.',
             'Choice one: fill it in — the exercise ends '
             'fast.',
             'Choice two: query it — the exercise ends '
             'правильно… correctly.',
             'Years later, a tired Tuesday asks the hand '
             'what it practised.'],
            note='The fourth step hides a joke in a foreign '
                 'word, to see if you are reading each line. '
                 'Students who query the strange word have the '
                 'right instinct: ask, never skim.'),
      fig_cap='Every exercise trains a hand. The only question '
              'is which habit it trains.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with how practice is treated in '
                   'your own country’s training.',
               items=['What is something you practised wrongly '
                      'once, and had to unlearn?',
                      'Why do shortcuts feel harmless in '
                      'practice settings?'],),
      text=[
       'There is a sentence students say in every teaching '
       'dispensary in the world, and it always sounds '
       'reasonable: it is only a practice paper. No patient '
       'exists. The medicine is only sugar. The prescriber is '
       'a rubber stamp with a made-up name. Why write a '
       'formal query to a surgery that is really just '
       'Petra’s desk?',
       'The answer is one of the oldest facts about skill: '
       'hands do not know the difference between practice and the real day. Whatever a hand does under '
       'practice conditions — especially under practice '
       'pressure, with a clock and classmates finishing '
       'first — is what it will do later without asking. '
       'Sports teachers say it plainly: practice does not '
       'make perfect; practice makes permanent. A student '
       'who fills gaps on practice papers is not failing to '
       'practise. They are practising something — filling gaps — and getting better at it, week by week. The good news is that the rule works in both directions. A student who queries every practice gap is practising too. The pen that reaches for the query slip in class is the same pen three years later, on a crowded afternoon, with a real person waiting.',
       'This is why teaching papers have gaps built in on '
       'purpose. The gap is not an error in the exercise; '
       'it is the exercise. The tutor is not testing '
       'whether you can find a strength in a reference '
       'book — later units test that. The tutor is testing what your hands do at the exact moment a voice breaks off mid-sentence. Do they reach for a pen to finish it, or for a query slip to report it?',
       'Notice what the correct ending looks like, because '
       'it feels wrong at first: you stop. The dispensing '
       'is not completed. The bag is not filled. Your '
       'bench stays open while classmates tidy theirs. '
       'Stopped-and-queried is a finished state — on real Tuesdays, often the best one in the building. But it does not feel like finishing to a student trained by exams to reach the last line. Learning to feel finished while stopped is '
       'itself part of the training.',
       'And the zero that follows a filled-in gap? It is not angry. It is accuracy. The exercise asked one '
       'question — what do your hands do at a gap? — and '
       'the answer came back: they complete other people’s '
       'sentences. That answer, carried into practice, has '
       'a cost measured in people, which is why it costs '
       'everything in class, where it is still cheap.',
       'So treat every practice paper as the real thing in practice clothes. Read each line as if a person '
       'stood behind it. Query the gaps as if a surgery '
       'would answer. The patient is imaginary; the '
       'prescriber is a stamp; the dispensary is a '
       'classroom. The hands are real, and they are '
       'listening.'],
      source=('Skills practised under training conditions '
              'transfer to professional behaviour; errors '
              'rehearsed in simulation persist in practice.',
              'Standard skills-training teaching, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What do hands not know?  (the difference between practice and the real day)',
               pairs=[('What do hands not know?',
                       'the difference between practice and the real day'),
                      ('What does practice make?',
                       'permanent, not perfect'),
                      ('What is the built-in gap, really?',
                       'the exercise itself, not an error in '
                       'it'),
                      ('Why does the correct ending feel '
                       'wrong?',
                       'stopping does not feel like finishing '
                       'to exam-trained students'),
                      ('What is the zero, if not anger?',
                       'accuracy — the exercise measured what '
                       'the hands do at a gap'),
                      ('What is a practice paper, in the last '
                       'image?',
                       'the real thing in practice clothes')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the practice-makes-permanent idea in '
              'your own words.',
          example='The gap in a teaching paper is an error.  —  '
                  'false: the gap is the exercise',
          bank=['the hands', 'the gap', 'the stop', 'the '
                'zero'],
          bank_head='The four ideas of the reading',
          pics=['person', 'cross', 'tick', 'balance'],
          pairs=[('Hands behave differently in practice and '
                  'performance.',
                  'false — hands do not know the difference'),
                 ('Practice makes permanent.', 'true'),
                 ('Stopped-and-queried is an unfinished '
                  'state.',
                  'false — it is a finished state, often the '
                  'best one'),
                 ('The zero measures what the hands did at '
                  'the gap.', 'true'),
                 ('The patient in a practice paper is real.',
                  'false — the patient is imaginary; the '
                  'habit is real')])),
],

writing=[
 dict(title='The particulars checklist', genre='reference card',
      rubric='Write the checklist you will run on every paper: '
             'five parts, and what each must have.',
      how='Five lines, each starting with the part and ending '
          'with its particulars.',
      fig=F.form_annotated('THE CHECKLIST, LINE BY LINE', 'FIVE '
            'PARTS',
            [('Heading', 'patient’s three details + the '
              'issuer'),
             ('Item lines', 'medicine, form, strength, '
              'quantity — each line'),
             ('Direction', 'an amount, a time, a how'),
             ('Close', 'signature + date of issue'),
             ('Verdict', 'complete — or the gap, named for a '
              'query')],
            callouts=[(1, 'four particulars, every item line, '
                       'no exceptions'),
                      (4, 'stopped-and-queried is a finished '
                       'state')]),
      fig_cap='Five lines that run any paper, teaching or '
              'real.',
      model=['Heading: the patient’s three details, and the '
             'issuer with its number.',
             'Each item line: medicine, form, strength, '
             'quantity.',
             'Each direction: an amount, a time, and a how.',
             'Close: the signature and the date of issue.',
             'Verdict: every particular present — or the gap '
             'named, for a query.'],
      scaffold=['The heading', 'The item lines', 'The '
                'directions', 'The close', 'The verdict line'],
      checklist=['every part named what it must have',
                 'the item line carried all four particulars',
                 'each and every took has correctly',
                 'the verdict allowed both endings']),
 dict(title='The two-line query', genre='note',
      rubric='Write the two-line query for a teaching paper '
             'with one missing particular.',
      how='Line one names the gap and its line. Line two names '
          'where the query goes. Nothing is filled in.',
      fig=F.contrast('TWO ANSWERS TO ONE GAP',
            'THE COMPLETION', ['The strength is missing — I '
                               'wrote 250.',
                               'It is the usual strength.',
                               'Exercise finished first.'],
            'THE QUERY', ['The strength is not stated on item '
                          'one.',
                          'Query sent to the issuer named in '
                          'the heading.',
                          'Stopped — and finished.'],
            'a reader became an author', 'a reader stayed a '
            'reader'),
      fig_cap='One gap, two habits. Only one of them can be '
              'taken to work.',
      model=['The strength is not stated on item one (a '
             'mixture).',
             'Query sent to the issuer named in the heading — '
             'Riverside Surgery.'],
      scaffold=['The gap, named with its line', 'The '
                'destination, named from the heading'],
      checklist=['the gap named both the particular and the '
                 'line',
                 'the destination came from the heading',
                 'nothing was filled in or guessed',
                 'the note ended at stopped-and-queried']),
 dict(title='The three-voices paragraph', genre='short '
            'paragraph',
      rubric='Write a five-sentence paragraph explaining the '
             'prescription as a contract of three voices.',
      how='In your own words. One sentence per voice, one for '
          'the close, one for what a missing particular does.',
      fig=F.mini_table('THE PARAGRAPH, PLANNED',
            ['Sentence', 'Carries'],
            [['one', 'the prescriber speaks: five decisions'],
             ['two', 'the patient is identified: three '
              'details'],
             ['three', 'the dispenser answers: read, checked, '
              'supplied'],
             ['four', 'the close: answerable, and dated'],
             ['five', 'a missing particular: a voice cut off '
              'mid-sentence']],
            highlight=[4]),
      fig_cap='Five sentences, planned before they are '
              'written. The last one is the unit’s image.',
      model=['A prescription is a contract between three '
             'voices that may never meet.',
             'The prescriber speaks five decisions: medicine, '
             'form, strength, quantity, direction.',
             'The patient does not speak but is identified, '
             'three details deep.',
             'The dispenser answers the paper: read, checked, '
             'queried where needed, supplied.',
             'A missing particular is a voice cut off '
             'mid-sentence — and nobody else may finish it.'],
      scaffold=['The contract sentence', 'The prescriber’s '
                'voice', 'The patient’s silence', 'The '
                'dispenser’s answer', 'The missing-particular '
                'image'],
      checklist=['each voice got exactly one sentence',
                 'the five decisions were listed',
                 'the final image was the cut-off voice',
                 'every sentence was yours, not copied']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='Which wall is it?',
   kind='sort', rubric='Sort the failures: write P for one the '
                       'patient’s details prevent and I for one '
                       'the item line’s particulars prevent.',
   columns=('P', 'I'),
   how='The test: which part of the paper stands in the way? '
       'Then say which particular, exactly, for two of them.',
   example='the right medicine in the wrong hands  —  P',
   bank=['the heading’s job', 'the item line’s job', 'three '
         'details', 'four particulars'],
   bank_head='The walls behind the letters',
   pics=['person', 'pill', 'form', 'counttriangle'],
   pairs=[('the right medicine in the wrong hands', 'P'),
          ('the right medicine at the wrong power', 'I'),
          ('two same-name neighbours confused', 'P'),
          ('a tablet supplied where drops were meant', 'I'),
          ('a treatment with no end', 'I'),
          ('a child dosed like an adult', 'P')],
   fig=F.mini_table('SORTING BY WALL',
     ['Not this', 'But this'],
     [['who made the error?', 'which particular was the '
       'wall?'],
      ['how bad was it?', 'which line should have stopped '
       'it?'],
      ['whose fault?', 'whose job, on the paper?']]),
   fig_cap='Failures sort by the wall that stops them, not by '
           'their size.'),
 dict(skill='listening', title='Four small things from 5.1',
   kind='choice', rubric='Listen to 5.1 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The lecture happens   a) at a bench   b) at a screen '
           '  c) in a pharmacy.   Answer: b',
   bank=['the screen', 'the five decisions', 'the quiet '
         'voice', 'the date'],
   bank_head='The four small things to listen for this time',
   pics=['form', 'counttriangle', 'person', 'calendar'],
   pairs=[('Dr Ricci wants students to   a) see shapes   b) '
           'hear the paper   c) memorise laws', 'b'),
          ('The prescriber’s voice makes   a) three decisions   '
           'b) five decisions   c) one decision', 'b'),
          ('The patient’s particulars exist because   a) names '
           'repeat   b) offices like forms   c) ink is cheap', 'a'),
          ('The dispenser’s voice   a) speaks first   b) makes '
           'the other two true   c) signs the paper', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the big idea', 'the number of decisions'],
      ['the moral', 'why the patient has three details'],
      ['the ending', 'what the quiet voice does']]),
   fig_cap='The same lecture, listened to for its details.'),
 dict(skill='speaking', title='Defending the form, box by box',
   rubric='A friend outside pharmacy says the form is too much paperwork. Defend one particular, '
          'kindly, with its failure story.',
   how='Student B plays the friend, who really doubts it. Pick '
       'one particular and show the accident it prevents. '
       'Three minutes, then swap and pick a different one.',
   model=[('Friend', 'All those boxes! The doctor knows what '
           'they meant.'),
          ('You', 'The doctor knows. The paper has to know '
           'too.'),
          ('You', 'Take the strength. One medicine, two '
           'bottles, one empty line.'),
          ('Friend', 'So you phone and ask. Big deal.'),
          ('You', 'Exactly — we phone. The box being required '
           'is why we notice at all.'),
          ('Friend', 'Hm. And the address? Surely the name is '
           'enough.')],
   checklist=['one particular was chosen and named',
              'its specific failure story was told',
              'the friend’s point was met, not mocked',
              'each or every appeared with has, correctly'],
   fig=F.conversation('THE FORM, DEFENDED',
     dict(name='You', role='speaking for the particulars', skin='1',
          hair='brown', style='tied', tunic='teal'),
     dict(name='The friend', role='doubting, and listening', skin='5',
          hair='black', style='short', tunic='plum'),
     [('R', 'All those boxes! Bureaucracy.'),
      ('L', 'Each box has a job.'),
      ('L', 'The strength box keeps two bottles apart.'),
      ('R', 'Go on — do the address.')],
     note='Every particular can be defended with one failure '
          'story. That is the test of knowing it.'),
   fig_cap='If you can defend a particular to a sceptic, you '
           'understand it.'),
 dict(skill='writing', title='The verdict line, twice',
   rubric='Write two verdict lines: one for a complete paper, '
          'one for a paper with a named gap.',
   how='Each verdict is one sentence. The second must name the '
       'particular, the line, and the next step.',
   model=['Verdict: every required particular is present; the '
          'paper is complete.',
          'Verdict: the strength is not stated on item two; '
          'query sent to the issuer; stopped.'],
   scaffold=['The complete verdict', 'The gap verdict: '
             'particular, line, next step'],
   checklist=['both verdicts were single sentences',
              'the gap verdict named particular and line',
              'the next step was the query, not a guess',
              'stopped read as finished, not as failed'],
   fig=F.mini_table('THE TWO VERDICTS',
     ['Ending', 'Its sentence'],
     [['complete', 'every required particular is present'],
      ['gapped', 'the gap named; the query sent; stopped'],
      ['never', '“probably fine” — the third ending does not '
        'exist']],
     highlight=[2]),
   fig_cap='Two endings exist. The third one — probably fine — '
           'is the one this unit deletes.'),
 dict(skill='reading', title='Voice or wall?',
   kind='sort', rubric='Sort the sentences: write V for one '
                       'about the three voices and W for one '
                       'about the walls.',
   columns=('V', 'W'),
   how='The test: is the sentence about who speaks on the '
       'paper, or about what a particular prevents? Then say '
       'one sentence of each kind yourself.',
   example='The prescriber speaks five decisions.  —  V',
   bank=['who speaks', 'what it prevents', 'the contract',
         'the machine'],
   bank_head='The two pictures of the unit',
   pics=['speech', 'form', 'pen', 'tick'],
   pairs=[('The prescriber speaks five decisions.', 'V'),
          ('The strength keeps two bottles apart.', 'W'),
          ('The patient is identified, three details deep.', 'V'),
          ('The quantity gives the treatment an end.', 'W'),
          ('The dispenser answers: read, checked, '
           'supplied.', 'V'),
          ('The date keeps old promises from being '
           'trusted.', 'W')],
   fig=F.contrast('TWO PICTURES OF ONE PAPER',
     'THE CONTRACT', ['three voices',
                      'a promise with authors',
                      'a cut-off sentence when a particular '
                      'is missing'],
     'THE MACHINE', ['walls against failures',
                     'each particular with one job',
                     'a hole in a wall when a particular is '
                     'missing'],
     'who is speaking', 'what is prevented'),
   fig_cap='Two true pictures of the same page. The unit '
           'taught you both; keep whichever makes you '
           'careful.'),
],

fluency=dict(
  title='The paper, taken apart whole',
  rubric='Take a teaching prescription apart out loud, with '
         'three different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same take-apart every '
      'time. Nothing new goes in.',
  content=['The heading identifies the patient and the issuer.',
           'Each item line has four particulars: medicine, '
           'form, strength, quantity.',
           'Every direction has an amount, a time and a how.',
           'The signature and the date close the paper.',
           'Verdict: every required particular is present —',
           'or: the gap is named, the query is sent, and I '
           'stop.'],
  words=['the prescriber', 'the heading', 'the particular',
         'the direction', 'to state', 'to identify', 'to '
         'require', 'to complete'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can take any prescription apart, part by part, '
        'say what each line has, and end with a true verdict — '
        'complete, or queried and stopped.',
  ask='Which particular fell out of your account first when '
      'you spoke faster — and what failure does that particular '
      'prevent?',
  icons=['form', 'pill', 'pen', 'tick']),

cases_intro='Three short cases from the school and the teaching '
            'dispensary. Each one can be answered in more than '
            'one way. Work in threes. Say what you would do, and '
            'give a reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='The paper that is nearly complete',
  situation=['A teaching prescription has everything except '
             'the patient’s date of birth — and the class '
             'knows the “patient” is imaginary anyway. Half '
             'the group wants to proceed: the item lines are '
             'perfect, and the exercise is about dispensing, '
             'not headings.',
             'Lina argues the heading is not decoration: an '
             'unidentified patient stops a real paper, so it '
             'stops this one.'],
  who=['Lina Petrova', 'Marcus Oyelaran'],
  facts=['Every particular is present except the date of '
         'birth.',
         'The exercise instructions say: dispense this '
         'prescription.',
         'On a real paper, two patients could share the name '
         'and address.',
         'A query costs five minutes; the class ends in '
         'twenty.'],
  question='Does the group proceed, or query a heading for an '
           'imaginary patient?',
  questions=['What does “dispense this prescription” assume '
             'that the paper does not deliver?',
             'Why does the identification wall matter even '
             'with one name on one card?',
             'How does the group query without losing the '
             'dispensing practice?'],
  words=['to identify', 'the heading', 'the particular', 'the '
         'query', 'to complete'],
  language=[('Holding the wall', ['An unidentified patient '
                                  'stops a paper — any '
                                  'paper.',
                                  'The heading is a wall, not decoration.']),
            ('Keeping the practice', ['Query first, then '
                                      'dispense the rest as '
                                      'planned.',
                                      'Five minutes buys the '
                                      'right habit and the '
                                      'practice.'])],
  how='In threes. Five minutes. One person argues the clock; '
      'the wall argument must win without losing the '
      'exercise.',
  point='You can hold the identification rule on a teaching '
        'paper and still keep the practice: query the gap, '
        'note it, and continue the exercise marked as '
        'queried.',
  ask='Say the sentence that stops the group, and the sentence '
      'that keeps the exercise alive.',
  note='Both halves of the class want to learn. The case '
       'teaches that querying and practising do not fight each other.',
  icons=['person', 'form', 'pen', 'tick'],
  guidance=('Common practice', 'Patient identification '
            'particulars are checked before dispensing '
            'proceeds',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The query with no address',
  situation=['Teaching paper seven has a gap, and the group '
             'writes a correct two-line query — then discovers '
             'that the heading names no issuer and carries no '
             'telephone number. The query is perfect, and it '
             'has nowhere to go.',
             'The group must say what a paper without an '
             'issuer really is, and what the dispensary can '
             'and cannot do with it.'],
  who=['Lina Petrova', 'Marcus Oyelaran'],
  facts=['The query is well written: the gap named, nothing '
         'filled in.',
         'The heading has a patient but no issuer and no '
         'number.',
         'A query needs a destination as much as it needs a '
         'question.',
         'The person who brought the paper may know which '
         'surgery it came from.'],
  question='What is a paper with no issuer, and where does the '
           'query go?',
  questions=['Why is the missing issuer itself a missing '
             'particular?',
             'What may the person who brought the paper '
             'contribute?',
             'Who decides what happens when no destination '
             'can be found?'],
  words=['the issuer', 'the heading', 'the query', 'to '
         'identify', 'the particular'],
  language=[('Naming the double gap', ['The query is ready — '
                                       'and it has no '
                                       'address.',
                                       'The heading must '
                                       'identify the issuer, '
                                       'and it does not.']),
            ('Finding the road', ['The person may know the '
                                  'surgery; their memory '
                                  'shapes the search.',
                                  'If no issuer can be found, '
                                  'the pharmacist decides — '
                                  'not us.'])],
  how='In threes. Five minutes. One person plays the clock; '
      'the group must name the double gap and route it '
      'upward.',
  point='You can see that a query needs a destination, and that the issuer line is a required particular like any other. A paper nobody can answer for goes to the pharmacist, not into the workflow.',
  ask='Say the sentence that names the double gap, and the '
      'sentence that routes it to the pharmacist.',
  note='The group did everything right and still cannot '
       'finish. That is the lesson: some papers end at the '
       'pharmacist’s desk, and that ending is correct.',
  icons=['form', 'cross', 'person', 'send'],
  ),
 dict(tier='C', title='The spare form used as scrap paper',
  situation=['Tidying the teaching dispensary, Marcus finds a spare blank prescription form on the bench. A classmate is reaching for it to write a shopping list on, because “it is only the practice stock”.',
             'Marcus must say why a blank form, even a '
             'teaching one, is not scrap paper — without making a scene over a shopping list.'],
  who=['Marcus Oyelaran', 'Lina Petrova'],
  facts=['Blank forms are controlled things: counted out, '
         'counted back.',
         'The teaching stock copies real practice so the '
         'habits transfer.',
         'A lost blank form is a serious problem in a real '
         'pharmacy, so it is treated as one in class.',
         'The classmate means nothing by it; paper is paper, '
         'to them.'],
  question='What does Marcus say, and where does the blank '
           'form go?',
  questions=['Why are blank forms counted, even in teaching '
             'stock?',
             'How is this said without making the shopping list a big thing?',
             'What does the habit of respecting blanks '
             'protect, later and elsewhere?'],
  words=['the practice paper', 'to require', 'the record',
         'to complete', 'the issuer'],
  language=[('Saying it lightly', ['Not that one — blanks go '
                                   'back in the folder, even '
                                   'ours.',
                                   'Here is real scrap; same '
                                   'size, no history.']),
            ('Giving the reason', ['Blank forms are counted '
                                   'out and counted back.',
                                   'The habit is the point: '
                                   'what our hands do here, '
                                   'they do later.'])],
  how='In threes. Five minutes. The classmate is friendly and not yet sure; the reason must win, lightly.',
  point='You can hold a small rule lightly: blank forms are counted and returned, and teaching stock copies real practice on purpose. The correction travels best with a smile and a piece of real scrap paper.',
  ask='Say the light sentence that saves the form, and the '
      'one-line reason behind it.',
  note='Nobody in this case did anything bad. The case is '
       'about how habits of respect for documents are built '
       '— in exactly the moments when they seem not to '
       'matter.',
  icons=['form', 'tick', 'person', 'book'],
  ),
],

end_fig_title='THE PRESCRIPTION, IN ONE PICTURE',
end_fig_steps=['Five parts, read in order: heading, item lines, '
               'direction, close, back.',
               'Each line has a job, and every item line has '
               'four particulars.',
               'Each particular is a wall against one specific '
               'failure.',
               'The paper is a contract of three voices — and a '
               'missing particular cuts one off mid-sentence.',
               'A reader never completes a paper: the gap gets '
               'a query, and stopped-and-queried is finished.',
               'The habit is real, even when the paper is '
               'practice.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'each line has a job — and a reader never finishes '
             'another voice’s sentence.',
end_fig_cap='The whole of Unit 3 on one page.',

p1_recap=['You have met the five parts of the paper and the '
          'four particulars of every item line.',
          'You have met the two pictures of the page: a '
          'contract of voices, and a machine of walls.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['form', 'pen', 'person', 'tick'],
p2_recap=['Eight terms you can now use: the prescriber, the '
          'heading, the particular, the direction, to state, '
          'to identify, to require, to complete.',
          'Ten sentences that take any prescription apart and '
          'end with a true verdict.'],
p2_ask='Which three of the eight terms would you need to '
       'describe one item line?',
p3_recap=['You have gone from knowing a term when you see it '
          'to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['Each looks one by one; every looks at all at once; '
          'both are singular and take has.',
          'For the group as a group, all with have: all papers '
          'have headings.'],
p4_ask='Describe the nearest printed form with each and every: '
       'each box has…, every page has…',
p10_recap=['You can take a prescription apart, part by part, '
           'and say what each line has.',
           'You can write the checklist, the two-line query '
           'and the three-voices paragraph.',
           'Unit 4 takes the direction line and turns it into '
           'the label — where its words must work alone.'],
p10_ask='Take your partner’s paper card apart from memory, '
        'ending with the verdict sentence.',
)

for _i, _pt in enumerate([
    'You now know the three voices of the paper — and that a '
    'missing particular cuts one off mid-sentence.',
    'You now know the bench reading: what each line has, '
    'asked in order, ending in a verdict.',
    'You now know why a practice paper gets real habits: '
    'hands do not know the difference.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which voice owns which particulars, '\
                           'and whose voice is the quietest?'
U['listening'][1]['ask'] = 'What does each part of the paper '\
                           'have, and what is the verdict '\
                           'sentence?'
U['listening'][2]['ask'] = 'What was Petra really marking, and '\
                           'why is stopped-and-queried finished?'

for _i, _pt in enumerate([
    'You can take a paper apart in five spoken lines, ending '
    'with a verdict that is true.',
    'You can turn every wave into a sentence that '
    'states and identifies.',
    'You can find a gap, speak the two-line query, and stop — '
    'and feel finished.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Every particular is a wall against one specific failure; '
    'none of them is decoration.',
    'Four readers read one page — and the same complete '
    'particulars satisfy all of them at once.',
    'Practice makes permanent: the hands practise now what they will do later without asking.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The checklist runs five parts in order and ends with one '
    'of two verdicts.',
    'The two-line query names the gap and its destination, '
    'and fills in nothing.',
    'The three-voices paragraph holds the whole unit in five '
    'planned sentences.']):
    U['writing'][_i]['point'] = _pt
