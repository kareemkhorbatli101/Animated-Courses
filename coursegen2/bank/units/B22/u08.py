# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=8,
level='B2.2',
allow=['tranche', 'disbursement', 'drawdown', 'covenant', 'escrow',
       'waiver', 'syndicate'],
title='The Long File: Reconstruction Finance',
strap='CEFR B2.2  ·  Grammar: hypotheticals and the future in the past  ·  '
      'What was to have happened, what happened instead, and what the '
      'file will say to whoever opens it in 2031',
threads={'domain': ['the tranche', 'the covenant', 'the completion test'],
         'function': ['saying what was to have happened and what did',
                      'explaining a waiver without excusing it',
                      'writing for a reader who has never met the '
                      'borrower']},
can_do=['describe a seven-year file in four sentences',
        'say what was to have happened, and what happened instead',
        'explain a waiver without excusing it',
        'write a file note for a reader who has never met the borrower',
        'name the one assumption the whole file rests on'],
recycles='Unit 7, where the bank spoke about its own error in public. The '
         'same honesty is now needed in a file nobody will read for seven '
         'years.',
prepares='Unit 9, where what the file knows has to be taught to a branch '
         'in twenty minutes.',

warm=['A file is seven years old and the officer who opened it has left. '
      'What do you most want them to have written down?',
      'A borrower asks for a grace period. What are they actually asking '
      'the bank to accept?',
      'A covenant has been breached twice and waived once. Which of the '
      'two matters more, and why?'],
warm_fig=F.step_sequence('SEVEN YEARS, IN SEVEN LINES',
    ['the case: what the money is for, and what it will earn',
     'the facility: how much, in how many tranches, against what tests',
     'the first drawdown, and what had to be true before it',
     'year three: a covenant breached, and a waiver with a reason',
     'year four: a cost overrun, and the case rewritten or not',
     'the completion test: passed, failed, or passed on a technicality',
     'the file note: what the next officer must know and cannot ask'],
    stop_points=[4, 7],
    note='Two stop points. The waiver in year three is where a file either '
         'keeps its memory or loses it, and the file note is the only part '
         'written for somebody who is not in the room.'),
warm_fig_cap='A seven-year file in seven lines. Six of them are decisions '
             'and the seventh is the only one written for a stranger.',
warm_fig_alt='A long file is not a long story. It is four sentences and a '
             'list of the things that were supposed to happen.',
warm_fig2=F.icon_cards('FIVE WORDS OF A LONG FILE',
    [('the tranche', 'notepair'), ('the drawdown', 'openform'),
     ('the covenant', 'balance'), ('the grace period', 'clock'),
     ('the completion test', 'tick')], cols=5,
    note='Five words. By the end of this unit you can summarise a '
         'seven-year file in four sentences and write the note that '
         'outlives you in it.'),
warm_fig2_cap='The words of a file that will be read by somebody who has '
              'never met the borrower.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Four are parts of a facility, two are tests of '
              'time, one is a promise and one is what you do when a date '
              'moves.',
set=[
 dict(term='the reconstruction', pos='noun', thread='domain',
      definition='the rebuilding of something that was damaged or stopped, '
                 'financed over years rather than months',
      example='Reconstruction lending is ordinary project lending with one '
              'difference: almost nothing about the borrower is as it was '
              'when the original numbers were produced.',
      collocation='reconstruction finance  ·  the reconstruction '
                  'programme',
      recycle=[8, 10]),
 dict(term='the tranche', pos='noun', thread='domain',
      definition='one named portion of a facility, released only when its '
                 'own conditions are met',
      example='A facility in four tranches is four decisions, and the bank '
              'keeps the right to take the fourth one differently from the '
              'first.',
      collocation='the second tranche  ·  to release a tranche',
      recycle=[8]),
 dict(term='the disbursement', pos='noun', thread='domain',
      definition='the act of the bank paying money out under the facility',
      example='A disbursement is made against documents and not against '
              'goodwill, which is why the paperwork for it is tedious and '
              'why it is never waived.',
      collocation='the disbursement schedule  ·  to make a disbursement',
      recycle=[9]),
 dict(term='the drawdown', pos='noun', thread='domain',
      definition='the borrower taking money that has been made available '
                 'to them',
      example='The difference between the drawdown schedule and what was '
              'actually drawn is the shortest honest summary of how a '
              'project went.',
      collocation='the drawdown schedule  ·  to draw down',
      recycle=[8, 10]),
 dict(term='the covenant', pos='noun', thread='function',
      definition='a promise in the agreement about what the borrower will '
                 'do, or keep true, for as long as the money is out',
      example='A covenant is not a hope. It is a sentence that can be '
              'tested on a date, and the test is what makes it a '
              'covenant.',
      collocation='to breach a covenant  ·  a financial covenant',
      recycle=[9, 10]),
 dict(term='the grace period', pos='noun', thread='function',
      definition='an agreed time in which the borrower pays interest but '
                 'not capital, or pays nothing at all',
      example='A grace period is a loan of time, and a borrower asking for '
              'one is asking the bank to agree that the project earns '
              'later than the case said.',
      collocation='a grace period of  ·  to extend the grace period',
      recycle=[9]),
 dict(term='the completion test', pos='noun', thread='domain',
      definition='the measured check that the thing financed does what the '
                 'case said it would do',
      example='A completion test is the moment the file stops being about '
              'promises and becomes about output per hour.',
      collocation='to pass the completion test  ·  the completion '
                  'certificate',
      recycle=[10]),
 dict(term='to roll forward', pos='verb', thread='function',
      definition='to move a date, a test or a balance to a later period, '
                 'with a reason recorded',
      example='Anything can be rolled forward once. The second time it is '
              'rolled forward, the file is no longer describing the '
              'project the bank agreed to finance.',
      collocation='to roll forward a test  ·  rolled forward to',
      recycle=[10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A SEVEN-YEAR FILE',
    [('the reconstruction', 'rebuilding, financed over years'),
     ('the tranche', 'one portion, with its own conditions'),
     ('the disbursement', 'the bank paying money out'),
     ('the drawdown', 'the borrower taking it'),
     ('the covenant', 'a promise that can be tested on a date'),
     ('the grace period', 'capital not paid, by agreement'),
     ('the completion test', 'the measured check that it works'),
     ('to roll forward', 'to move a date, with a reason recorded')]),
set_fig_title='THE EIGHT WORDS OF A SEVEN-YEAR FILE',
set_fig_cap='Eight words. Four are money moving, two are time, one is a '
            'promise and one is what a bank does when a date will not '
            'hold.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the '
        'article.',
    pairs=[['the tranche', 'one portion, with its own conditions'],
           ['the disbursement', 'the bank paying money out'],
           ['the drawdown', 'the borrower taking it'],
           ['the covenant', 'a promise that can be tested on a date'],
           ['the grace period', 'capital not paid, by agreement'],
           ['to roll forward',
            'to move a date, with a reason recorded']]),
p1_ask='Which two of the eight describe the same money from two different '
       'sides of the desk?',
p1_icons=['notepair', 'openform', 'balance', 'clock'],
p1_recap=['A facility comes in tranches; the bank disburses and the '
          'borrower draws down, and the schedule of each is the record of '
          'the project.',
          'A covenant is a promise that can be tested on a date. A grace '
          'period and a rolled-forward test are both the bank agreeing '
          'that time has moved.'],

receptive=[
 dict(term='the feasibility study',
      definition='the paper written before the money, which says the '
                 'project can be built and will earn',
      example='The feasibility study is the document a seven-year file '
              'most needs and least often contains.'),
 dict(term='the cost overrun',
      definition='the amount by which the project costs more than the case '
                 'allowed for',
      example='A cost overrun of ten per cent is a funding question; one '
              'of fifty per cent is a different project.'),
 dict(term='the escrow account',
      definition='an account held by a third party, from which money is '
                 'released only on agreed conditions',
      example='An escrow account exists so that nobody has to trust '
              'anybody at the moment the money moves.'),
 dict(term='the retention',
      definition='the part of a payment held back until the work has been '
                 'shown to be sound',
      example='Retention is the only part of a construction contract that '
              'anybody reads twice, and it is read at the end.'),
 dict(term='the performance bond',
      definition='a guarantee that pays the owner if the contractor fails '
                 'to perform',
      example='A performance bond is cheaper than a lawsuit and slower '
              'than everybody expects.'),
 dict(term='the step-in right',
      definition='the right of the lender to take over the project, or '
                 'appoint somebody to, if the borrower fails',
      example='A step-in right is kept in the hope of never using it, and '
              'is worth nothing unless somebody could actually step in.'),
 dict(term='the refinancing',
      definition='replacing existing debt with new debt, usually longer or '
                 'cheaper',
      example='A refinancing closes one file and opens another, and the '
              'second one needs the first one to have been written '
              'honestly.'),
 dict(term='the syndicate',
      definition='the group of banks that lend together under one '
                 'agreement',
      example='In a syndicate every bank reads the same file, and the one '
              'that wrote it is remembered for how it reads in year five.'),
 dict(term='the lead arranger',
      definition='the bank that puts the syndicate together and holds the '
                 'pen on the documents',
      example='The lead arranger earns a fee for the arranging and a '
              'reputation for the documents.'),
 dict(term='the information memorandum',
      definition='the document describing the borrower and the project to '
                 'other lenders',
      example='An information memorandum is read by people who will never '
              'visit the site, which is the whole difficulty of writing '
              'one.'),
],
p2_ask='Which three of these ten exist so that nobody has to trust '
       'anybody?',
p2_recap=['Eight terms you can use about a facility, from the tranche to '
          'the completion test.',
          'Ten more you can recognise, from the feasibility study to the '
          'information memorandum.'],

g_point='hypotheticals and the future in the past: what was to have '
        'happened, and what would have happened if it had',
g_source='Barada Bank, credit file standards, section 6',
g_rule=['Use was to have been and were to have been for what the file '
        'planned: the second tranche was to have been drawn in March '
        '2029. It says plainly that the plan existed and that the plan '
        'did not happen.',
        'Follow it immediately with what did happen, in the simple past: '
        'it was drawn in September, against a revised schedule. A plan '
        'without its outcome beside it is the commonest fault in a long '
        'file.',
        'Use would have for the consequence that did not arrive: had the '
        'kiln arrived on time, the completion test would have been taken '
        'in year four. Keep the condition in the past perfect: had it '
        'arrived, not if it would arrive.',
        'Use the third conditional only for consequences you can measure. '
        'Would have earned is a figure; would have been easier is an '
        'opinion, and a file note is not the place for it.',
        'Separate the counter-factual from the recommendation. Write what '
        'would have happened, then write what you now propose, and never '
        'let the first stand in for the second.'],
g_fig=('WHAT WAS TO HAVE HAPPENED, AND WHAT DID', 'IN THE FILE',
       ['The second tranche was to have been drawn in March 2029.',
        'It was drawn in September, against a revised schedule.',
        'Had the kiln arrived on time, the test would have been taken in '
        'year four.',
        'The test was taken in year five and passed on output but not on '
        'cost.'],
       'NOT IN THE FILE',
       ['The project was delayed for a variety of reasons.',
        'Things did not go entirely as planned.',
        'It would have been better if the equipment had been ordered '
        'earlier.',
        'The test was broadly satisfactory in the circumstances.'],
       'four sentences a stranger can use',
       'four sentences that tell a stranger nothing'),
g_fig_cap='The left column names a plan, an outcome and a measurable '
          'consequence. The right column names a mood.',
g_mnemonic_title='WAS TO HAVE BEEN · WAS · WOULD HAVE · WILL NOW BE',
g_mnemonic=[('Was to have been', 'the plan, named',
             'The second tranche was to have been drawn in March 2029.',
             'calendar'),
            ('Was', 'what happened, in the simple past',
             'It was drawn in September, against a revised schedule.',
             'openform'),
            ('Would have', 'the measured consequence that did not arrive',
             'Had the kiln arrived on time, the test would have been taken '
             'in year four.', 'balance'),
            ('Will now be', 'the recommendation, kept separate',
             'The test will now be taken in March 2032, on the revised '
             'output figure.', 'notepair')],
g_mnemonic_cap='Four frames. The third is where a file explains itself; '
               'the fourth is where it stops explaining and starts '
               'proposing.',
g_mnemonic_note='Was to have been, was, would have, will now be. The plan, '
                'the outcome, the measured consequence, and the '
                'recommendation, in that order and never mixed.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say why the file '
                         'needs that form rather than the plain past.',
      example='The tranche was ____________ have been drawn in March.  →  '
              'to',
      how='Ask whether the sentence is naming a plan, an outcome or a '
          'consequence.',
      pairs=[['The second tranche was ____________ have been drawn in '
              'March 2029.', 'to'],
             ['It ____________ drawn in September, against a revised '
              'schedule.', 'was'],
             ['____________ the kiln arrived on time, the test would have '
              'been taken in year four.', 'Had'],
             ['The completion test ____________ now be taken in March '
              '2032.', 'will'],
             ['The covenant was to have been tested ____________ each '
              'quarter end.', 'at'],
             ['Output ____________ have reached forty tonnes a day by year '
              'four.', 'would']]),
 dict(kind='short', rubric='Rewrite each sentence so that the plan, the '
                           'outcome or the consequence is named, and say '
                           'which of the three you have supplied.',
      example='The project was delayed.  →  The second tranche was to have '
              'been drawn in March 2029 and was drawn in September.',
      how='Name the plan with was to have been, the outcome in the simple '
          'past, and the consequence with would have and a figure.',
      pairs=[['The project was delayed for a variety of reasons.',
              'The second tranche was to have been drawn in March 2029 '
              'and was drawn in September'],
             ['Things did not go entirely as planned with the equipment.',
              'The kiln was to have arrived in January and arrived in '
              'July'],
             ['The test would have been fine if things had been '
              'different.',
              'Had the kiln arrived in January, the completion test would '
              'have been taken in year four'],
             ['The covenant position is somewhat behind.',
              'The cover ratio was to have been one and a half times and '
              'was one and two tenths at the quarter end']]),
 dict(kind='choice', rubric='Choose the sentence a reader in 2031 can '
                            'actually use, and say what the other one '
                            'leaves them to guess.',
      example='a) It would have been better to order earlier.   b) Had the '
              'kiln been ordered in October, it would have arrived in '
              'January.  →  b',
      pairs=[['a) It would have been better to order the kiln earlier.   '
              'b) Had the kiln been ordered in October, it would have '
              'arrived in January.', 'b'],
             ['a) The test was broadly satisfactory in the circumstances.  '
              ' b) The test passed on output and failed on cost per '
              'tonne.', 'b'],
             ['a) The second tranche was to have been drawn in March and '
              'was drawn in September.   b) The second tranche was drawn '
              'late.', 'a'],
             ['a) The borrower has had difficulties.   b) The cover ratio '
              'has been below the covenant at three of the last five '
              'quarter ends.', 'b']]),
 dict(kind='gap', rubric='Write the missing word, and say why a file note '
                         'keeps the recommendation in its own sentence.',
      example='The test ____________ now be taken in March 2032.  →  will',
      pairs=[['The test ____________ now be taken in March 2032.', 'will'],
             ['We ____________ that the fourth tranche be held until the '
              'test is taken.', 'recommend'],
             ['The case ____________ on one assumption: that the cement '
              'price holds above the figure at page 4.', 'rests'],
             ['Nothing in this note ____________ the breach at the March '
              'quarter end.', 'cures'],
             ['The waiver was granted ____________ one condition, which is '
              'at page 9.', 'on'],
             ['This note is written for whoever ____________ this file '
              'next.', 'holds']]),
],
p3_ask='Which of the four frames does your own institution leave out of '
       'its file notes, and why?',
p3_icons=['calendar', 'openform', 'balance', 'notepair'],
p3_recap=['Was to have been names the plan; the simple past names the '
          'outcome; would have names the consequence, with a figure.',
          'The recommendation goes in its own sentence, and a '
          'counter-factual never stands in for it.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='One portion of a facility, with its own conditions, is a '
              '____________ .  →  tranche',
      how='The eight terms are on the preview page.',
      pairs=[['Rebuilding what was damaged, financed over years, is a '
              '____________ .', 'reconstruction'],
             ['One portion of a facility, with its own conditions, is a '
              '____________ .', 'tranche'],
             ['The bank paying money out under the facility is a '
              '____________ .', 'disbursement'],
             ['The borrower taking money made available to them is a '
              '____________ .', 'drawdown'],
             ['A promise that can be tested on a date is a ____________ .',
              'covenant'],
             ['A time in which capital is not paid, by agreement, is a '
              '____________ .', 'grace period'],
             ['The measured check that the thing financed works is the '
              '____________ .', 'completion test'],
             ['To move a date with a reason recorded is to ____________ .',
              'roll forward']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='the tranche / the disbursement / the drawdown / the '
              'covenant  —  a covenant is a promise, not money moving',
      pairs=[['the tranche / the disbursement / the drawdown / the '
              'covenant', 'the covenant'],
             ['the escrow account / the retention / the performance bond / '
              'the refinancing', 'the refinancing'],
             ['the feasibility study / the information memorandum / the '
              'cost overrun / the file note', 'the cost overrun'],
             ['the syndicate / the lead arranger / the step-in right / the '
              'participating bank', 'the step-in right']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a tranche  →  release',
      pairs=[['to ____________ a tranche', 'release'],
             ['to ____________ down', 'draw'],
             ['to ____________ a covenant', 'breach'],
             ['to ____________ a waiver', 'grant'],
             ['to ____________ the completion test', 'pass'],
             ['to ____________ forward a test', 'roll']]),
 dict(kind='short', rubric='Answer about your own practice, in a few '
                           'words, and say in your own words what you '
                           'would change.',
      example='How long is your longest live file?  (your own answer)',
      how='Answer about your own institution as it actually is. Nobody '
          'marks this one.',
      pairs=[['How long is the longest file you have personally held?',
              'your own answer'],
             ['Has a file you inherited told you what you needed to know?',
              'your own answer'],
             ['Who decides a waiver where you work, and is the reason '
              'written down?', 'your own answer'],
             ['What single assumption does your largest file rest on?',
              'your own answer']]),
 dict(kind='match', rubric='Match each reader of the file with what they '
                           'need from it first.',
      how='Say the whole sentence, not only the word.',
      example='the officer who inherits the file  —  the one assumption '
              'the whole case rests on',
      pairs=[['the officer who inherits the file',
              'the one assumption the whole case rests on'],
             ['the credit committee in year five',
              'what was to have happened, and what did'],
             ['the inspection team',
              'every waiver, with the reason recorded at the time'],
             ['another bank in the syndicate',
              'the drawdown schedule against what was actually drawn'],
             ['the borrower',
              'what the next tranche is conditional on, in writing'],
             ['the lawyer, if it ends badly',
              'the step-in right, and whether anybody could use it']]),
],
p4_ask='Which of these six readers does your own file serve worst?',
p4_recap=['Eight terms you can use about a facility, and ten you can '
          'recognise in the documents around it.',
          'Six readers of one file, and the one thing each of them opens '
          'it to find.'],
listen_intro='Three recordings. The first is a committee reading year '
             'three of a seven-year file. The second is an officer '
             'explaining why a disbursement was not made. The third is a '
             'borrower asking for a grace period, and the bank working out '
             'what he is actually asking for.',
listening=[
 dict(title='Year three of seven', genre='credit committee',
      speakers=['Dr Samar Kheir', 'Delal Osman'],
      what='a non-executive director and the relationship officer going '
           'through the third year of a cement works file, with the '
           'drawdown schedule beside what was actually drawn',
      point='A long file is summarised in four sentences: what the money '
            'is for, what was to have happened, what happened, and what '
            'the whole case now rests on.',
      conv_lines=[['S', 'Four sentences. What is the money for?'],
                  ['D', 'A cement works outside Hama, rebuilt in four '
                        'tranches.'],
                  ['S', 'And what was to have happened by now?'],
                  ['D', 'Three tranches drawn and the kiln running at '
                        'thirty tonnes.'],
                  ['S', 'What happened?'],
                  ['D', 'Two drawn. The kiln arrived in July, fourteen '
                        'months late.']],
      conv_note='Four questions, four sentences. Nothing about the '
                'borrower being a good man, and nothing about the '
                'difficulties of the year.',
      conv_cap='The whole file in four sentences, which is the only form '
               'in which a committee can hold it.',
      fig=F.mini_table('FOUR SENTENCES FOR SEVEN YEARS',
          ['The question', 'What the answer must contain'],
          [['what is the money for?', 'the asset, the place and the '
                                      'tranches'],
           ['what was to have happened?', 'the plan, with its dates'],
           ['what happened?', 'the outcome, in the simple past'],
           ['what does the case rest on?',
            'one assumption, and where it is written']],
          highlight=[3]),
      fig_cap='Four questions. The fourth is the one nobody asks and the '
              'one the next officer needs most.',
      script=[['Samar', 'Give me the file in four sentences. I have read '
                        'the pack and I am none the wiser.'],
              ['Delal', 'A cement works outside Hama. Eighteen million, '
                        'in four tranches, over seven years.'],
              ['Samar', 'That is one. What was to have happened by the '
                        'end of year three?'],
              ['Delal', 'Three tranches drawn, the kiln installed, and '
                        'output at thirty tonnes a day.'],
              ['Samar', 'And what happened?'],
              ['Delal', 'Two tranches drawn. The kiln was to have arrived '
                        'in January last year and arrived in July this '
                        'year.'],
              ['Samar', 'Fourteen months. Whose fault?'],
              ['Delal', 'The supplier, then the port, then the supplier '
                        'again. The file has all three dates.'],
              ['Samar', 'Good. Fourth sentence.'],
              ['Delal', 'The whole case rests on the cement price holding '
                        'above eleven thousand a tonne.'],
              ['Samar', 'Where is that written?'],
              ['Delal', 'Page four of the original case, and nowhere '
                        'else. I have put it on page one of the review.'],
              ['Samar', 'Why was it not on page one before?'],
              ['Delal', 'Because the officer who wrote it knew it, and he '
                        'left in 2027.'],
              ['Samar', 'That is the answer to a question I was going to '
                        'ask later. Carry on.'],
              ['Delal', 'The second tranche was to have been drawn in '
                        'March 2029 and was drawn in September.'],
              ['Samar', 'Against what?'],
              ['Delal', 'A revised schedule, approved here, with the '
                        'reason recorded. That one is clean.'],
              ['Samar', 'And the covenant?'],
              ['Delal', 'The cover ratio was to have been one and a half '
                        'times from the end of year two.'],
              ['Samar', 'Was it?'],
              ['Delal', 'It was one and two tenths at three of the last '
                        'five quarter ends.'],
              ['Samar', 'Breached three times.'],
              ['Delal', 'Breached three times, waived once, and the other '
                        'two were not put to anybody.'],
              ['Samar', 'That is the sentence I wanted. Why not?'],
              ['Delal', 'I do not know. There is no note. I am not going '
                        'to invent a reason for a colleague.'],
              ['Samar', 'Then write that there is no note. It is a fact '
                        'about the file.'],
              ['Delal', 'It will read badly.'],
              ['Samar', 'It will read truthfully, which in year five is '
                        'the same as reading well.'],
              ['Delal', 'Then I will write it.'],
              ['Samar', 'Had the kiln arrived in January last year, where '
                        'would we be?'],
              ['Delal', 'The completion test would have been taken in '
                        'year four and we would be lending the fourth '
                        'tranche now.'],
              ['Samar', 'And output?'],
              ['Delal', 'Thirty tonnes by now. It is at nineteen and '
                        'rising about two a quarter.'],
              ['Samar', 'So the case is late, not wrong.'],
              ['Delal', 'Late on output. The cost per tonne is eight per '
                        'cent above the case and that is not time.'],
              ['Samar', 'What is it, then?'],
              ['Delal', 'Fuel. And fuel is in the assumption on page '
                        'four, which is the one I moved to page one.'],
              ['Samar', 'Then the file is doing its job. What do you want '
                        'from the committee?'],
              ['Delal', 'Nothing today. The test rolls forward to March '
                        '2032 and I will come back with the fourth '
                        'tranche then.'],
              ['Samar', 'Put the no-note sentence in before you '
                        'circulate.'],
              ['Delal', 'It is in. Page one, under the assumption.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What four things should a four-sentence summary of a '
                 'long file contain?',
                 'If a covenant breach has no note, what should the next '
                 'officer write?']),
      **{'while': dict(kind='gap',
          rubric='Listen and write the missing word.',
          example='Eighteen million, in four ____________ .  (tranches)',
          pairs=[['Eighteen million, in four ____________ , over seven '
                  'years.', 'tranches'],
                 ['The kiln was to have arrived in ____________ last '
                  'year.', 'January'],
                 ['The whole case rests on the cement ____________ '
                  'holding.', 'price'],
                 ['It was one and two tenths at three of the last five '
                  '____________ ends.', 'quarter'],
                 ['Breached three times, waived ____________ .', 'once'],
                 ['Output is at nineteen and rising about two a '
                  '____________ .', 'quarter'],
                 ['The cost per tonne is eight per cent above the '
                  '____________ .', 'case'],
                 ['The test rolls forward to March ____________ .',
                  '2032']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why move the assumption to page one?  (so the next '
                  'reader cannot miss it)',
          pairs=[['Why does she move the assumption to page one?',
                  'the officer who knew it left, and nobody else was '
                  'told'],
                 ['Why does the director want the missing note recorded?',
                  'the absence of a note is itself a fact about the '
                  'file'],
                 ['Why is the case late rather than wrong on output?',
                  'output is rising two tonnes a quarter towards the case '
                  'figure'],
                 ['What makes the cost figure a different problem from '
                  'the delay?',
                  'eight per cent above the case is fuel, not time']])}),

 dict(title='Why the money did not go out', genre='officer explanation',
      speakers=['Delal Osman', 'Araxi Boghossian'],
      what='a relationship officer explaining to the head of operations '
           'why a disbursement was not made on the day the borrower '
           'expected it, and what the borrower was told',
      point='A disbursement is made against documents. Explaining why it '
            'was not made means naming the document, not the person.',
      conv_lines=[['A', 'The borrower says the money was promised '
                        'Tuesday.'],
                  ['D', 'It was scheduled for Tuesday, against the '
                        'engineer certificate.'],
                  ['A', 'Which did not arrive.'],
                  ['D', 'Which arrived on Wednesday, unsigned.'],
                  ['A', 'And now?'],
                  ['D', 'Signed this morning. It goes out today, and he '
                        'knows why it did not go out Tuesday.']],
      conv_note='Four turns and the reason is a document and a signature, '
                'not a judgement about anybody.',
      conv_cap='A disbursement not made is explained by naming what was '
               'missing, and by when it is cured.',
      fig=F.step_sequence('A DISBURSEMENT THAT DID NOT GO OUT',
          ['say what was scheduled, and for when',
           'name the document the payment was conditional on',
           'say what arrived, and what was wrong with it',
           'say when it was cured, or when it will be',
           'say what the borrower has been told, and by whom',
           'put the new date in writing to the borrower',
           'record in the file that the condition was not waived'],
          stop_points=[2, 7],
          note='The second step keeps the conversation about a document. '
               'The seventh keeps the next officer from thinking the '
               'condition is optional.'),
      fig_cap='Seven steps. The last one takes a minute and saves a '
              'misunderstanding in year six.',
      script=[['Araxi', 'The borrower telephoned me. He says eight '
                        'hundred thousand was promised on Tuesday.'],
              ['Delal', 'It was scheduled for Tuesday, conditional on the '
                        'engineer certificate for the kiln foundation.'],
              ['Araxi', 'Promised or scheduled?'],
              ['Delal', 'Scheduled. The letter says scheduled, and it '
                        'says what it is conditional on.'],
              ['Araxi', 'Which letter?'],
              ['Delal', 'Mine, of 14 May. He has it. I read him the '
                        'sentence this morning.'],
              ['Araxi', 'And the certificate?'],
              ['Delal', 'It arrived Wednesday, unsigned. The engineer was '
                        'on site and his office sent the draft.'],
              ['Araxi', 'So you did not pay.'],
              ['Delal', 'I did not pay. An unsigned certificate is not a '
                        'certificate.'],
              ['Araxi', 'Did anybody ask you to pay anyway?'],
              ['Delal', 'Yes. I said no, in writing, and the file has '
                        'both.'],
              ['Araxi', 'Good. Where is it now?'],
              ['Delal', 'Signed at nine this morning. The money goes out '
                        'this afternoon.'],
              ['Araxi', 'What have you told him?'],
              ['Delal', 'That it goes out today, that the delay was the '
                        'signature, and that the next tranche has the '
                        'same condition.'],
              ['Araxi', 'Did you tell him the engineer was at fault?'],
              ['Delal', 'No. I told him the certificate was unsigned. He '
                        'can work out the rest and it is not my '
                        'sentence.'],
              ['Araxi', 'That is the right answer. Anything in the '
                        'file?'],
              ['Delal', 'A note saying the condition was not waived, and '
                        'that the payment was made two days late for that '
                        'reason.'],
              ['Araxi', 'Why does that matter?'],
              ['Delal', 'Because in year six somebody will read a '
                        'two-day-late payment and wonder whether we were '
                        'slow.'],
              ['Araxi', 'And the note tells them we were not.'],
              ['Delal', 'The note tells them what was missing. That is '
                        'better than telling them we were not slow.'],
              ['Araxi', 'Fair. Does he lose anything by the two days?'],
              ['Delal', 'Three days of the contractor on site, which he '
                        'is paying for. He is not pleased.'],
              ['Araxi', 'Is he entitled not to be?'],
              ['Delal', 'He is entitled to be annoyed. He is not entitled '
                        'to the money without the certificate, and he '
                        'knows both.'],
              ['Araxi', 'Did you say so?'],
              ['Delal', 'I said the first half out loud and let him say '
                        'the second half himself.'],
              ['Araxi', 'He said it?'],
              ['Delal', 'He said the engineer should have signed before he '
                        'went to site. Which is the whole of it.'],
              ['Araxi', 'Then write the note and send the letter today, '
                        'and copy me on the letter.'],
              ['Delal', 'Both are drafted. The letter has the new date and '
                        'the same condition for tranche three.'],
              ['Araxi', 'Put the condition in bold.'],
              ['Delal', 'It is already in bold. It was in bold in May as '
                        'well.'],
              ['Araxi', 'Then we have done this properly, which is rarer '
                        'than it should be.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What is the difference between a payment promised and a '
                 'payment scheduled?',
                 'Why would you write down that a condition was not '
                 'waived?']),
      **{'while': dict(kind='gap',
          rubric='Listen and write the missing word.',
          example='It was ____________ for Tuesday.  (scheduled)',
          pairs=[['It was ____________ for Tuesday, conditional on the '
                  'engineer certificate.', 'scheduled'],
                 ['Mine, of 14 ____________ . He has it.', 'May'],
                 ['It arrived Wednesday, ____________ .', 'unsigned'],
                 ['I said no, in ____________ , and the file has both.',
                  'writing'],
                 ['Signed at ____________ this morning.', 'nine'],
                 ['A note saying the condition was not ____________ .',
                  'waived'],
                 ['Three days of the contractor on ____________ .',
                  'site'],
                 ['The letter has the new date and the same '
                  '____________ .', 'condition']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why not blame the engineer?  (it is not the bank’s '
                  'sentence to say)',
          pairs=[['Why does she say unsigned rather than blame the '
                  'engineer?',
                  'the document is the bank’s business and the person is '
                  'not'],
                 ['Why does the file note matter in year six?',
                  'a reader would otherwise think the bank itself was '
                  'slow'],
                 ['What does the borrower lose, and is he entitled to be '
                  'annoyed?',
                  'three days of contractor time, and he is entitled to '
                  'be annoyed'],
                 ['Why was the request to pay anyway refused in writing?',
                  'so that the refusal and the request are both in the '
                  'file']])}),

 dict(title='What he is actually asking for', genre='borrower meeting',
      speakers=['Mr Wasim Qabbani', 'Delal Osman'],
      what='a borrower asking for a grace period on capital, and the '
           'officer establishing what the request means for the case, the '
           'covenant and the final maturity',
      point='A borrower asking for a grace period is asking the bank to '
            'agree that the project earns later than the case said. The '
            'question is whether that is true and for how long.',
      conv_lines=[['W', 'Six months without capital. Interest as '
                        'normal.'],
                  ['D', 'Six months of capital is one and a half million. '
                        'Where does it come back?'],
                  ['W', 'Out of the third year, when the second line '
                        'runs.'],
                  ['D', 'So the maturity moves, or the later payments '
                        'rise.'],
                  ['W', 'The later payments rise. I am not asking for '
                        'longer.'],
                  ['D', 'Then say that in the letter, because it is the '
                        'strongest part of what you are asking.']],
      conv_note='The request is six months. What is being asked is '
                'whether the project earns later, and whether the borrower '
                'will pay for it himself.',
      conv_cap='A grace period is a loan of time. The two questions are '
               'how long, and who pays for it.',
      fig=F.contrast('WHAT HE SAYS AND WHAT HE IS ASKING',
          'what he says', ['six months without capital',
                          'interest as normal throughout',
                          'out of the third year',
                          'I am not asking for longer'],
          'what he is asking the bank to accept',
          ['the project earns six months later than the case',
           'he can still service interest from current output',
           'the second kiln line runs on time',
           'the later instalments rise and the maturity holds'],
          'four sentences about a payment',
          'four sentences about the case'),
      fig_cap='The left column is the request. The right column is the '
              'decision, and only one of them is written on the form.',
      script=[['Wasim', 'I want six months without capital. Interest as '
                        'normal, every month, as now.'],
              ['Delal', 'Six months of capital is one and a half million. '
                        'Where does it come back from?'],
              ['Wasim', 'The third year. The second line runs from April '
                        'and the output doubles.'],
              ['Delal', 'So you are asking me to believe the second line '
                        'runs in April.'],
              ['Wasim', 'You can see the order. The money is paid and the '
                        'equipment is at the port.'],
              ['Delal', 'I have seen the order. I have not seen a '
                        'commissioning date from anybody who will sign '
                        'one.'],
              ['Wasim', 'Nobody signs a date in this country any more.'],
              ['Delal', 'Some do, and the ones who do are the reason I '
                        'can take anything to a committee.'],
              ['Wasim', 'Then take the order and the port receipt.'],
              ['Delal', 'I will take both. Now the harder question. Does '
                        'the maturity move?'],
              ['Wasim', 'No. I am not asking for longer. The later '
                        'payments rise.'],
              ['Delal', 'Say that again, because it is the strongest '
                        'sentence you have said.'],
              ['Wasim', 'The maturity does not move. The instalments after '
                        'the six months rise to carry it.'],
              ['Delal', 'By about four hundred thousand a quarter. Can '
                        'the works pay that in year four?'],
              ['Wasim', 'At the output the second line gives, yes. At '
                        'nineteen tonnes, no.'],
              ['Delal', 'Thank you. That is the honest version and it is '
                        'what I will write.'],
              ['Wasim', 'You will write that I cannot pay at nineteen '
                        'tonnes?'],
              ['Delal', 'I will write that the request depends on the '
                        'second line. That is the same thing said in a '
                        'way a committee can decide.'],
              ['Wasim', 'And the covenant?'],
              ['Delal', 'The cover ratio improves during the grace period '
                        'and is worse after it. I have to say both.'],
              ['Wasim', 'The second is a year away.'],
              ['Delal', 'It is, and a file that only mentions the first is '
                        'the kind that embarrasses somebody in 2032.'],
              ['Wasim', 'You are very careful with words.'],
              ['Delal', 'It is a seven-year file. The words are what will '
                        'still be here.'],
              ['Wasim', 'What do you recommend?'],
              ['Delal', 'Four months, not six, with the fifth and sixth '
                        'available if the second line is commissioned.'],
              ['Wasim', 'Why four?'],
              ['Delal', 'Because four I can defend on today evidence. Six '
                        'needs a commissioning date, and you have not got '
                        'one yet.'],
              ['Wasim', 'And if the line is late?'],
              ['Delal', 'Then we are having a different conversation, and '
                        'I would rather have it in November than pretend '
                        'now.'],
              ['Wasim', 'Put it in that form and I will sign it.'],
              ['Delal', 'I will send you the request as I will write it, '
                        'so there is nothing in it you have not seen.']],
      pre=dict(rubric='Before you listen, answer in pairs.',
          how='Two sentences each. Then listen and check.',
          items=['What is a borrower really asking the bank to accept when '
                 'he asks for a grace period?',
                 'Why would an officer recommend four months rather than '
                 'the six requested?']),
      **{'while': dict(kind='short',
          rubric='Listen, then answer in a few words.',
          example='How much is six months of capital?  (one and a half '
                  'million)',
          pairs=[['How much is six months of capital?',
                  'one and a half million'],
                 ['What does he say about the maturity?',
                  'it does not move, and the later payments rise'],
                 ['By how much do the later instalments rise?',
                  'about four hundred thousand a quarter'],
                 ['At what output can he not pay the higher instalments?',
                  'at nineteen tonnes a day'],
                 ['What happens to the cover ratio during the grace '
                  'period?', 'it improves, and is worse afterwards'],
                 ['What does she recommend?',
                  'four months, with two more if the second line is '
                  'commissioned']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why four months?  (four can be defended on today '
                  'evidence)',
          pairs=[['Why does she recommend four months rather than six?',
                  'four can be defended on the evidence that exists '
                  'today'],
                 ['Why does she write that the request depends on the '
                  'second line?',
                  'it is the same fact in a form a committee can decide'],
                 ['Why does she insist on recording the covenant after '
                  'the grace period?',
                  'a file that mentions only the improvement embarrasses '
                  'a later reader'],
                 ['Why does she send him the request as she will write '
                  'it?',
                  'so that nothing in it is new to him when it is '
                  'decided']])}),
],
read_intro='Three texts from one file. The first is the drawdown schedule '
           'with what was actually drawn beside it. The second is a '
           'covenant breached twice and waived once, with the reason given '
           'each time. The third is the note the officer wrote for whoever '
           'opens the file in 2031.',
reading=[
 dict(title='What was to have been drawn, and what was',
      genre='drawdown schedule',
      source='Barada Bank, facility 2026/114, schedule and record of '
             'drawings',
      source_tier='internal',
      point='The schedule and the record read side by side are the '
            'shortest honest summary of a project. Everything else in the '
            'file explains the difference between the two columns.',
      fig=F.mini_table('FOUR TRANCHES, PLANNED AND ACTUAL',
          ['Tranche and condition', 'Planned  ·  actual'],
          [['one: signing and security',
            'Oct 2026  ·  Oct 2026, in full'],
           ['two: foundation certificate',
            'Mar 2029  ·  Sep 2029, in full'],
           ['three: kiln delivered and installed',
            'Mar 2030  ·  Aug 2032, part only'],
           ['four: completion test passed',
            'Mar 2031  ·  not drawn'],
           ['the whole facility',
            'drawn by Mar 2031  ·  three quarters drawn, six years in']],
          highlight=[2],
          note='Two columns. The third row carries the whole of what '
               'happened to this project, and the fourth carries what has '
               'not happened yet.'),
      fig_cap='The schedule against the record. A reader who sees only one '
              'of the two columns has not read the file.',
      text=['Facility 2026/114. Eighteen million, four tranches, seven '
            'years, for the rebuilding of a cement works. The schedule '
            'below was agreed at signing and has been revised once, in '
            'June 2029, with the reason recorded at page 31.',
            'Tranche one, four million, was to have been drawn on signing '
            'against the security documents and the first builder '
            'contract. It was drawn in October 2026, in full and on time. '
            'Nothing in this file turns on tranche one.',
            'Tranche two, five million, was to have been drawn in March '
            '2029 against the engineer certificate for the kiln '
            'foundation. It was drawn in September 2029, in full. The '
            'delay of six months was the certificate, which arrived '
            'unsigned in May and signed in September. The revision at page '
            '31 moved the schedule to match, so this drawing is late '
            'against the original schedule and on time against the revised '
            'one. Both dates are recorded here deliberately.',
            'Tranche three, six million, was to have been drawn in March '
            '2030 against delivery and installation of the kiln. Four '
            'million was drawn in August 2032. The kiln was ordered in '
            'November 2028, was to have been delivered in January 2029, '
            'and arrived in July 2031 after the supplier moved the date '
            'three times and the consignment was held at the port for '
            'eleven weeks. Two million of tranche three remains available '
            'and undrawn, because installation of the second line is not '
            'complete and the condition has not been met.',
            'Tranche four, three million, was to have been drawn in March '
            '2031 against a passed completion test. It has not been drawn. '
            'The completion test has been rolled forward twice, to March '
            '2032 and then to March 2033, and the reason for each roll is '
            'recorded at pages 44 and 61. The borrower has not asked for '
            'tranche four and the bank has not offered it.',
            'The position at the end of year six is therefore that three '
            'quarters of the facility is drawn, the asset exists and runs, '
            'the output is below the case, and the final tranche is held '
            'against a test that has not been taken. Had the kiln arrived '
            'in January 2029 as ordered, the test would have been taken in '
            'year four and this facility would have been fully drawn and '
            'performing. It did not, and the file from page 31 onwards is '
            'the account of what the bank did about that.',
            'Two notes on how to read the schedule. The planned column is '
            'the schedule as revised in June 2029, and the original dates '
            'are kept in brackets at page 31 rather than deleted, because '
            'a schedule that has been quietly rewritten tells a later '
            'reader nothing about how the project went. The actual column '
            'records the value date of each drawing and not the date the '
            'request arrived, which on tranche two differ by eleven '
            'working days. Where a tranche was drawn in part, the amount '
            'drawn is given first and the amount still available second, '
            'because a reader who sees only the drawn figure will '
            'understate what the bank is still committed to lend.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['What two columns does a reader need in order to '
                 'understand a long facility?',
                 'Why would a file record both the original date and the '
                 'revised one?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word.',
          example='Eighteen million, four ____________ .  (tranches)',
          pairs=[['Eighteen million, four ____________ , seven years.',
                  'tranches'],
                 ['Tranche one was drawn in October 2026, in '
                  '____________ and on time.', 'full'],
                 ['The certificate arrived ____________ in May and signed '
                  'in September.', 'unsigned'],
                 ['The consignment was held at the ____________ for '
                  'eleven weeks.', 'port'],
                 ['Two million of tranche three remains available and '
                  '____________ .', 'undrawn'],
                 ['The completion test has been rolled forward '
                  '____________ .', 'twice'],
                 ['Three ____________ of the facility is drawn.',
                  'quarters'],
                 ['The output is below the ____________ .', 'case']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Which tranche carries the whole story?  (tranche '
                  'three)',
          pairs=[['Which tranche carries most of what went wrong?',
                  'tranche three, which was drawn two years late and in '
                  'part only'],
                 ['Why does the file give both the original and the '
                  'revised date for tranche two?',
                  'the drawing is late against one and on time against '
                  'the other'],
                 ['Why is two million of tranche three still undrawn?',
                  'the second line is not installed, so the condition is '
                  'not met'],
                 ['What would have happened had the kiln arrived in '
                  'January 2029?',
                  'the test would have been taken in year four and the '
                  'facility fully drawn']])}),

 dict(title='Breached twice, waived once', genre='covenant record',
      source='Barada Bank, facility 2026/114, covenant record and waiver '
             'papers',
      source_tier='internal',
      point='A waiver is not forgiveness. It is a decision, taken on a '
            'date, for a reason, by somebody named, and the breach it '
            'waives stays on the record afterwards.',
      fig=F.step_sequence('WHAT A WAIVER PAPER MUST SAY',
          ['which covenant, in the words of the agreement',
           'what the number was, and what it should have been',
           'why it happened, in one sentence, with a cause',
           'whether it is expected to recur, and when it clears',
           'what the bank gets in return, if anything',
           'who decided, on what date, and under what authority',
           'that the breach is waived and not cured'],
          stop_points=[4, 7],
          note='The fourth step is what distinguishes a waiver from a '
               'habit. The seventh is the sentence a later reader needs '
               'and the one most often left out.'),
      fig_cap='Seven things a waiver paper says. The last one is a single '
              'sentence and it is the one that protects the next officer.',
      text=['Covenant 4.2 of the agreement requires the borrower to '
            'maintain a cover ratio of not less than one and a half times, '
            'tested at each quarter end from the end of year two, on '
            'accounts certified by the auditor.',
            'The ratio has been below one and a half times at three '
            'quarter ends: December 2030 at one and two tenths, March 2031 '
            'at one and three tenths, and September 2032 at one and one '
            'tenth. The first of these was waived. The other two were not '
            'put to anybody, and there is no note in the file explaining '
            'why not. That absence is recorded here because it is a fact '
            'about the file, and whoever reads this should know that it is '
            'an absence and not an oversight by the present officer.',
            'The waiver of December 2030 was granted on 14 February 2031 '
            'by the credit committee, under the authority at paragraph 9 '
            'of the credit policy. The paper says that the shortfall arose '
            'because the kiln had not been delivered, that output was '
            'therefore below the case and the ratio followed it, that the '
            'position was expected to recover within two quarters of '
            'delivery, and that the bank took in return a commitment that '
            'no dividend would be paid until the ratio returned above one '
            'and a half times. The paper says in terms that the breach is '
            'waived for that quarter only and is not cured.',
            'The commitment on dividends has been observed. No dividend '
            'has been paid since 2029 and the accounts bear that out.',
            'The recovery did not arrive within two quarters, because the '
            'kiln did not arrive until July 2031. On the facts now known, '
            'the expectation in the waiver paper was reasonable when it '
            'was written and wrong within six months. Had the kiln arrived '
            'when the waiver assumed it would, the ratio would have '
            'recovered by the end of 2031 and the two later breaches would '
            'not have occurred.',
            'The present officer has put the two unwaived breaches to the '
            'credit committee in the paper of this month, six and twenty '
            'months after the event, and has said in that paper that they '
            'should have been put at the time. The committee may waive '
            'them, decline to waive them, or require something in return. '
            'What it may not do, and what this record is written to '
            'prevent, is read a covenant tested twenty-four times and '
            'breached three times as a covenant that has been met.',
            'For completeness, the two covenants other than 4.2 have been '
            'met at every test. Covenant 4.1, which requires audited '
            'accounts within four months of the year end, has been met in '
            'each of six years, twice on the last available day. Covenant '
            '4.3, which forbids further borrowing secured on the works '
            'without the consent of the bank, has been met and was tested '
            'in 2031 when the borrower asked for consent, was refused, '
            'and funded the second line from retained cash instead. That '
            'refusal is at page 52 and is the reason the overrun sits '
            'where it does.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['What is the difference between a breach that is waived '
                 'and a breach that is cured?',
                 'What should a file say when a breach was never put to '
                 'anybody?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in a few words, using the words of the '
                 'text.',
          example='What ratio does covenant 4.2 require?  (not less than '
                  'one and a half times)',
          pairs=[['What ratio does covenant 4.2 require?',
                  'not less than one and a half times'],
                 ['At how many quarter ends has the ratio been below it?',
                  'three'],
                 ['Which of the three breaches was waived?',
                  'the first, December 2030'],
                 ['Who granted the waiver, and when?',
                  'the credit committee, on 14 February 2031'],
                 ['What did the bank take in return?',
                  'a commitment that no dividend would be paid'],
                 ['Has that commitment been observed?',
                  'yes, no dividend has been paid since 2029'],
                 ['Why did the expected recovery not arrive?',
                  'the kiln did not arrive until July 2031'],
                 ['What has the present officer done about the two '
                  'unwaived breaches?',
                  'put them to the credit committee this month']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why record an absence?  (because it is a fact about the '
                  'file)',
          pairs=[['Why does the record state that there is no note for two '
                  'of the breaches?',
                  'the absence is itself a fact about the file'],
                 ['Was the expectation in the waiver paper reasonable when '
                  'it was written?',
                  'yes, and it was wrong within six months'],
                 ['Why does the record insist the breach was waived and '
                  'not cured?',
                  'so that a later reader cannot read the covenant as '
                  'having been met'],
                 ['What three things may the committee now do?',
                  'waive them, decline to waive them, or require '
                  'something in return']])}),

 dict(title='For whoever holds this file in 2031', genre='file note',
      source='Barada Bank, facility 2026/114, officer note at page 1',
      source_tier='internal',
      point='A file note is written for a reader who has never met the '
            'borrower, cannot ask you anything, and needs the one '
            'assumption the whole case rests on before anything else.',
      fig=F.contrast('WHAT A FILE NOTE IS FOR',
          'written for a stranger', ['the one assumption, first',
                                    'what was to have happened, and what '
                                    'did',
                                    'every waiver, with its reason',
                                    'what I would do differently'],
          'written for yourself',
          ['the relationship is a good one',
           'the borrower has had difficulties',
           'the position is being monitored',
           'see correspondence at various pages'],
          'four things a reader can act on',
          'four things only the writer understands'),
      fig_cap='The left column is written for somebody who cannot ask a '
              'question. The right column assumes they can.',
      text=['This note is at page 1 because whoever reads this file next '
            'will not have met the borrower and will not be able to ask me '
            'anything. It is written for them and not for the committee.',
            'The one assumption the whole case rests on is the cement '
            'price. The original case at page 4 assumed a price above '
            'eleven thousand a tonne for the life of the facility. Every '
            'figure in the case follows from that one number, and no other '
            'assumption in the file matters as much. The officer who wrote '
            'the case knew it, and never wrote it anywhere except page 4. '
            'He left the bank in 2027. I have put it here because that is '
            'where it will be read.',
            'What was to have happened. Four tranches over seven years, '
            'the kiln installed by early 2030, the completion test taken '
            'in March 2031 at thirty tonnes a day, and the facility fully '
            'drawn and performing from year five.',
            'What happened. The kiln was ordered in November 2028, was to '
            'have been delivered in January 2029, and arrived in July '
            '2031. Tranche three is part drawn and tranche four is not '
            'drawn. Output is at twenty-two tonnes a day and rising about '
            'two a quarter. The completion test has been rolled forward '
            'twice and is now set for March 2033. The cover ratio has been '
            'breached three times and waived once.',
            'The two things I would do differently. First, I would have '
            'put the cement price assumption on page 1 in 2026 rather than '
            'leaving it at page 4, because for four years nobody reading '
            'this file knew what it rested on. Second, I would have put '
            'the March 2031 breach to the committee in the month it '
            'happened rather than twenty months later, because a breach '
            'put late looks like a breach concealed, and it was not '
            'concealed; it was missed.',
            'What I cannot tell you. Whether the second line will be '
            'commissioned in the spring. The equipment is at the works and '
            'the order is paid, and nobody who will sign a date has given '
            'me one. If it runs, the output reaches the case figure in '
            'about five quarters and the test can be taken. If it does '
            'not, the test cannot be taken on the first line alone and '
            'this facility ends as a part-drawn loan against a working '
            'asset that is smaller than the one we financed. Both of those '
            'are tolerable outcomes and only one of them is the one we '
            'agreed to. I have not written down which I think is more '
            'likely, because a guess written in 2032 is read in 2035 as a '
            'finding.',
            'Two practical things. The borrower answers the telephone '
            'himself and prefers a call to a letter, but he does not '
            'treat a call as a decision, so nothing agreed by telephone '
            'is safe until it is confirmed in writing the same day. And '
            'the monthly output return is prepared by his daughter, who '
            'is reliable and is not an accountant, so a figure that looks '
            'wrong is usually a figure that has been rounded rather than '
            'a figure that has been changed. Ask her before you escalate '
            'it.'],
      pre=dict(rubric='Before you read, answer in pairs.',
          how='Two sentences each. Then read and check.',
          items=['What should the first paragraph of a file note contain?',
                 'Why would an officer refuse to write down which outcome '
                 'they think more likely?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word.',
          example='This note is at ____________ 1.  (page)',
          pairs=[['This note is at ____________ 1.', 'page'],
                 ['The one assumption the whole case rests on is the '
                  'cement ____________ .', 'price'],
                 ['The officer who wrote the case ____________ the bank '
                  'in 2027.', 'left'],
                 ['The kiln arrived in July ____________ .', '2031'],
                 ['Output is at ____________ tonnes a day.',
                  'twenty-two'],
                 ['The completion test is now set for March '
                  '____________ .', '2033'],
                 ['A breach put late looks like a breach ____________ .',
                  'concealed'],
                 ['A guess written in 2032 is read in 2035 as a '
                  '____________ .', 'finding']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why is the note at page 1?  (the next reader cannot ask '
                  'anything)',
          pairs=[['Why is this note written for the next officer rather '
                  'than the committee?',
                  'the next officer cannot ask the writer anything'],
                 ['Why does the assumption belong on page 1?',
                  'for four years nobody reading the file knew what it '
                  'rested on'],
                 ['Why does a breach put late look worse than it was?',
                  'it looks concealed, and it was missed rather than '
                  'concealed'],
                 ['Why will the officer not write down which outcome is '
                  'more likely?',
                  'a guess written now is read later as a finding']])}),
],
speaking=[
 dict(title='Seven years in four sentences',
      genre='committee summary',
      point='Four sentences: what the money is for, what was to have '
            'happened, what happened, and the one assumption the whole '
            'case rests on. Anybody who needs five has not read the file.',
      rubric='In pairs. One summarises a long file in four sentences; the '
             'other holds a watch and stops them at ninety seconds, then '
             'asks for the fourth sentence if it was not given. Swap.',
      how='Four sentences, in that order, with a date in the second and '
          'third. The fourth names one assumption and says where it is '
          'written.',
      prompts=['what the money is for: the asset, the place, the tranches',
               'what was to have happened, with its dates',
               'what happened, in the simple past',
               'the one assumption the whole case rests on',
               'where that assumption is written down',
               'what you would need in order to change the fourth '
               'sentence'],
      model=[['Delal', 'A cement works outside Hama. Eighteen million, '
                       'four tranches, seven years.'],
             ['Samar', 'Second.'],
             ['Delal', 'By the end of year three: three tranches drawn, '
                       'the kiln installed, output at thirty tonnes.'],
             ['Samar', 'Third.'],
             ['Delal', 'Two tranches drawn. The kiln was to have arrived '
                       'in January 2029 and arrived in July 2031.'],
             ['Samar', 'Fourth.'],
             ['Delal', 'The whole case rests on the cement price above '
                       'eleven thousand a tonne, at page 4.'],
             ['Samar', 'That is the one nobody gives me.']],
      fig=F.icon_cards('FOUR SENTENCES, IN THIS ORDER',
          [('what the money is for', 'notepair'),
           ('what was to have happened', 'calendar'),
           ('what happened', 'openform'),
           ('what the case rests on', 'balance')], cols=4,
          note='The fourth is the one a committee cannot get from the '
               'pack, and the only one that needs the officer in the '
               'room.'),
      fig_cap='Four cards. Three are in the papers; the fourth is why '
              'somebody has to attend.',
      ask='Say the fourth sentence for the largest file in your own '
          'practice.',
      checklist=['Four sentences, no more.',
                 'The second and third each carried a date.',
                 'The third was in the simple past and named the '
                 'outcome.',
                 'The fourth named one assumption and where it is '
                 'written.',
                 'I did not describe the relationship or the borrower as '
                 'a man.']),

 dict(title='The money that is not going out today',
      genre='borrower telephone call',
      point='A disbursement not made is explained by naming the document, '
            'the cure and the new date, and never by naming the person who '
            'failed to sign.',
      rubric='In pairs. One is the officer telephoning the borrower; the '
             'other is the borrower, who is paying a contractor to stand '
             'on site. Four minutes, then swap.',
      how='Name what was scheduled, name the document, say what was wrong '
          'with it, give the new date, and say what the next tranche is '
          'conditional on. Never name the individual.',
      prompts=['a certificate that arrived unsigned',
               'a certificate that has not arrived at all',
               'an invoice for work the engineer has not inspected',
               'a drawing request for more than the tranche allows',
               'a borrower who asks you to pay now and document later',
               'a borrower who asks who is responsible'],
      model=[['Delal', 'The eight hundred thousand is not going out '
                       'today, and I want to tell you why before you hear '
                       'it from the site.'],
             ['Wasim', 'It was promised Tuesday.'],
             ['Delal', 'It was scheduled for Tuesday, conditional on the '
                       'foundation certificate. The letter of 14 May says '
                       'so.'],
             ['Wasim', 'And?'],
             ['Delal', 'The certificate arrived unsigned. An unsigned '
                       'certificate is not a certificate.'],
             ['Wasim', 'So pay and we will send the signature.'],
             ['Delal', 'No. It goes out the day the signed certificate '
                       'reaches me, and the same condition applies to '
                       'tranche three.']],
      fig=F.step_sequence('THE TELEPHONE CALL, IN ORDER',
          ['say the money is not going out today, first',
           'say what was scheduled, and what it was conditional on',
           'name the document, not the person',
           'say exactly what was wrong with it',
           'give the day it goes out once cured',
           'say what the next tranche is conditional on',
           'put all of it in writing the same day'],
          stop_points=[3, 7],
          note='The third step is the whole discipline of the call. The '
               'seventh is what makes the call worth having made.'),
      fig_cap='Seven steps. The third is the one that keeps a conversation '
              'about a facility from becoming a conversation about a '
              'man.',
      ask='In your own practice, who telephones the borrower when a '
          'payment is held?',
      checklist=['I said the money was not going out before anything '
                 'else.',
                 'I distinguished scheduled from promised, and cited the '
                 'letter.',
                 'I named the document and not the individual.',
                 'I gave the day it goes out once the document is cured.',
                 'I named the condition on the next tranche.',
                 'I confirmed the whole call in writing the same day.']),

 dict(title='Four months, not six', genre='waiver negotiation',
      point='A request you can defend on the evidence that exists today is '
            'worth more to a borrower than a larger one that depends on a '
            'date nobody will sign.',
      rubric='In pairs. One is the borrower asking for six months of '
             'grace; the other is the officer who will recommend four with '
             'two conditional. Five minutes each way.',
      how='Establish what the request means for the case, the covenant and '
          'the maturity. Then recommend less than was asked for, and say '
          'what would make the rest available.',
      prompts=['how much capital the grace period defers',
               'where the deferred capital comes back from',
               'whether the maturity moves or the later payments rise',
               'what the covenant does during the grace period and after '
               'it',
               'what evidence would make the fifth and sixth month '
               'available',
               'what you will write if the borrower disagrees'],
      model=[['Wasim', 'Six months. Interest as normal.'],
             ['Delal', 'Six months defers one and a half million. Does the '
                       'maturity move?'],
             ['Wasim', 'No. The later payments rise.'],
             ['Delal', 'Then that is the strongest part of your request '
                       'and it goes in the first line.'],
             ['Wasim', 'And the six months?'],
             ['Delal', 'I will recommend four, with the fifth and sixth '
                       'available on a commissioning date.'],
             ['Wasim', 'Why four?'],
             ['Delal', 'Because four I can defend on evidence that exists '
                       'today.']],
      fig=F.mini_table('WHAT THE REQUEST ACTUALLY ASKS',
          ['The question', 'What the answer decides'],
          [['how much is deferred?', 'the size of the thing being '
                                     'decided'],
           ['where does it come back from?', 'whether the case still '
                                             'works'],
           ['does the maturity move?', 'whether this is grace or a new '
                                       'facility'],
           ['what happens to the covenant after?',
            'whether the file is honest about next year'],
           ['what evidence exists today?',
            'how much of the request can be defended']],
          highlight=[2]),
      fig_cap='Five questions behind one request. The third separates a '
              'grace period from a refinancing.',
      ask='In your own practice, what evidence would you require before '
          'recommending a grace period?',
      checklist=['I established how much capital was being deferred.',
                 'I asked where it comes back from.',
                 'I established that the maturity holds.',
                 'I named what the covenant does after the grace period, '
                 'not only during it.',
                 'I recommended less than was asked and said what would '
                 'release the rest.']),
],
writing=[
 dict(title='The four-sentence summary, written down',
      genre='committee cover sheet',
      point='The same four sentences a committee hears, on one sheet, so '
            'that the twelve people who were not in the room have the '
            'file in the form the officer holds it.',
      rubric='Write the cover sheet for the file in the first reading: '
             'four sentences, then the position at the end of year six in '
             'three lines, and then the one thing you are asking for.',
      how='Four sentences in the order of the figure. Three lines of '
          'position. One ask, or the words no decision is sought today. '
          'Nothing about the relationship.',
      prompts=['what the money is for',
               'what was to have happened, with dates',
               'what happened, in the simple past',
               'the assumption the case rests on, and where it is written',
               'the position: drawn, undrawn, output, covenant',
               'the ask, or no decision sought'],
      scaffold=['____________ . Eighteen million, ____________ tranches, '
                '____________ years.',
                'By ____________ , ____________ was to have '
                '____________ .',
                'In fact ____________ , and the kiln arrived '
                '____________ .',
                'The whole case rests on ____________ , which is written '
                'at ____________ .',
                'Position at ____________ : ____________ drawn, '
                '____________ undrawn, output ____________ , covenant '
                '____________ .',
                '____________ is sought today.'],
      model=['A cement works outside Hama, rebuilt under facility '
             '2026/114. Eighteen million, four tranches, seven years.',
             'By the end of year five the facility was to have been fully '
             'drawn, the kiln installed by early 2030, and the completion '
             'test taken in March 2031 at thirty tonnes a day.',
             'In fact three quarters is drawn, the kiln was ordered in '
             'November 2028 and arrived in July 2031, and the completion '
             'test has been rolled forward twice to March 2033.',
             'The whole case rests on the cement price holding above '
             'eleven thousand a tonne, which is written at page 4 of the '
             'original case and, since this month, at page 1.',
             'Position at the end of year six: fourteen million drawn, two '
             'million of tranche three available and undrawn, three '
             'million of tranche four not drawn, output at twenty-two '
             'tonnes a day and rising about two a quarter, cover ratio '
             'breached at three of twenty-four quarter ends and waived '
             'once.',
             'Two decisions are sought today: the waiver of the breaches '
             'at March 2031 and September 2032, which should have been '
             'put at the time and were not, and a grace period of four '
             'months on capital with two further months available on a '
             'commissioning date for the second line.'],
      fig=F.mini_table('SIX LINES, AND WHAT EACH ONE IS FOR',
          ['The line', 'What a reader does with it'],
          [['what the money is for', 'places the file in a minute'],
           ['what was to have happened', 'gives them the plan to judge '
                                         'against'],
           ['what happened', 'gives them the outcome, undisguised'],
           ['the assumption', 'tells them what to watch for four years'],
           ['the position', 'lets them see the exposure without the '
                            'pack'],
           ['the ask', 'tells them why the item is on the agenda']],
          highlight=[3]),
      fig_cap='Six lines, six jobs. The fourth is the one that is useful '
              'after everybody in the room has left the bank.',
      checklist=['Four sentences, in the order of the figure.',
                 'Dates in the second and third sentences.',
                 'The assumption named, with where it is written.',
                 'The position gives drawn, undrawn, output and '
                 'covenant.',
                 'The ask is explicit, or no decision is sought is '
                 'stated.',
                 'Nothing about the relationship or the borrower as a '
                 'man.']),

 dict(title='The waiver paper', genre='waiver paper',
      point='Seven things, one of which is the sentence saying the breach '
            'is waived and not cured. A paper missing that sentence is '
            'read in year ten as a covenant that was met.',
      rubric='Write the waiver paper for the breach at March 2031, twenty '
             'months after the event, including the sentence that says it '
             'should have been put at the time.',
      how='Follow the seven steps of the figure in the second reading. One '
          'short paragraph for each. The last one is a single sentence and '
          'is not optional.',
      prompts=['which covenant, in the words of the agreement',
               'the number, and what it should have been',
               'the cause, in one sentence',
               'whether it recurs, and when it clears',
               'what the bank takes in return',
               'who decides, on what date, under what authority',
               'that the breach is waived and not cured, and that it '
               'should have been put sooner'],
      scaffold=['Covenant ____________ requires ____________ , tested '
                '____________ .',
                'At ____________ the ratio was ____________ against a '
                'required ____________ .',
                'The cause was ____________ .',
                'The position ____________ expected to clear by '
                '____________ .',
                'In return the bank ____________ .',
                'This waiver is granted by ____________ on ____________ '
                'under ____________ .',
                'The breach is waived for ____________ only and is not '
                '____________ .'],
      model=['Covenant 4.2 requires the borrower to maintain a cover '
             'ratio of not less than one and a half times, tested at each '
             'quarter end from the end of year two on audited accounts.',
             'At the quarter end of March 2031 the ratio was one and '
             'three tenths against a required one and a half times.',
             'The cause was output below the case, which followed from '
             'the kiln having arrived in July 2031 rather than January '
             '2029 as ordered; the ratio tracks output and nothing else '
             'in the accounts moved.',
             'The position is expected to clear two quarters after the '
             'second line is commissioned. It has not cleared, and the '
             'bank notes that the identical expectation in the waiver of '
             'February 2031 proved wrong, so the committee should treat '
             'this expectation as unproven rather than as a forecast.',
             'In return the bank requires the dividend undertaking given '
             'in February 2031 to be extended to the end of the facility, '
             'and the monthly output return to be delivered by the tenth '
             'of the following month rather than the twentieth.',
             'This waiver is sought from the credit committee under '
             'paragraph 9 of the credit policy, for decision at the '
             'meeting of this month.',
             'The breach is waived for the quarter ended March 2031 only '
             'and is not cured. The bank records that it should have been '
             'put to the committee in April 2031 and was not, that the '
             'omission was the failure of the file and not of the '
             'borrower, and that the covenant has now been tested '
             'twenty-four times and breached three times.'],
      fig=F.contrast('TWO WAIVER PAPERS',
          'the paper that protects a reader',
          ['the ratio was one and three tenths',
           'the cause was output below the case',
           'treat the expectation as unproven',
           'waived for that quarter only, not cured'],
          'the paper that does not',
          ['the ratio was slightly under',
           'the borrower has had difficulties',
           'the position is expected to improve',
           'the committee is content to waive'],
          'four sentences a stranger can audit',
          'four sentences that will be read as compliance'),
      fig_cap='Two papers about the same breach. Only one of them tells a '
              'reader in 2035 what actually happened.',
      checklist=['The covenant is quoted in the words of the agreement.',
                 'The number and the requirement are both given.',
                 'The cause is one sentence with something behind it.',
                 'The earlier expectation that proved wrong is named.',
                 'What the bank takes in return is specific and '
                 'datable.',
                 'The last sentence says waived for that quarter only, '
                 'and not cured.']),

 dict(title='The note for 2031', genre='officer file note',
      point='Five blocks for a reader who cannot ask you anything: the '
            'assumption, the plan, the outcome, what you would do '
            'differently, and what you refuse to guess.',
      rubric='Write the page-one file note for a long file of your own, or '
             'for facility 2026/114, following the five blocks of the '
             'third reading.',
      how='The assumption first, in its own block, with where it is '
          'written. Then plan, outcome, what you would do differently, and '
          'what you cannot tell the reader. Refuse one guess explicitly.',
      prompts=['who this note is for, and why it is at page 1',
               'the one assumption, and where it is written',
               'what was to have happened',
               'what happened',
               'two things you would do differently',
               'what you cannot tell the reader, and why you will not '
               'guess'],
      scaffold=['This note is at page 1 because ____________ .',
                'The one assumption the whole case rests on is '
                '____________ , written at ____________ .',
                'What was to have happened. ____________ .',
                'What happened. ____________ .',
                'What I would do differently. First, ____________ . '
                'Second, ____________ .',
                'What I cannot tell you. ____________ , and I have not '
                'written down ____________ because ____________ .'],
      model=['This note is at page 1 because whoever reads this file next '
             'will not have met the borrower and will not be able to ask '
             'me anything.',
             'The one assumption the whole case rests on is the cement '
             'price above eleven thousand a tonne, written at page 4 of '
             'the original case and nowhere else until this month. The '
             'officer who wrote the case knew it and left in 2027, and for '
             'four years nobody reading this file knew what it rested on.',
             'What was to have happened. Four tranches over seven years, '
             'the kiln installed by early 2030, the completion test taken '
             'in March 2031 at thirty tonnes a day, the facility fully '
             'drawn and performing from year five.',
             'What happened. The kiln was ordered in November 2028, was to '
             'have arrived in January 2029, and arrived in July 2031. '
             'Three quarters of the facility is drawn. Output is at '
             'twenty-two tonnes a day and rising about two a quarter. The '
             'completion test has been rolled forward twice, to March '
             '2033. The cover ratio has been breached three times and '
             'waived once.',
             'What I would do differently. First, I would have put the '
             'cement price assumption on page 1 in 2026. Second, I would '
             'have put the March 2031 breach to the committee in the month '
             'it happened rather than twenty months later, because a '
             'breach put late looks concealed, and it was missed rather '
             'than concealed.',
             'What I cannot tell you. Whether the second line will be '
             'commissioned in the spring: the equipment is at the works '
             'and the order is paid, and nobody who will sign a date has '
             'given me one. If it runs, output reaches the case figure in '
             'about five quarters. If it does not, the test cannot be '
             'taken on the first line alone. I have not written down which '
             'I think more likely, because a guess written in 2032 is read '
             'in 2035 as a finding.'],
      fig=F.step_sequence('THE FIVE BLOCKS OF A FILE NOTE',
          ['who this is for, and why it is at page 1',
           'the one assumption, and where it is written',
           'what was to have happened',
           'what happened, in the simple past',
           'what you would do differently, in two sentences',
           'what you cannot tell the reader',
           'the guess you are refusing to write down'],
          stop_points=[2, 7],
          note='The second block is the one that is useful for a decade. '
               'The seventh is the discipline that keeps the note worth '
               'reading at all.'),
      fig_cap='Seven blocks, of which the last is a refusal. A note that '
              'guesses is read later as a note that knew.',
      checklist=['The note says who it is for and why it is at page 1.',
                 'The assumption is in its own block, with where it is '
                 'written.',
                 'Plan and outcome are separate blocks, the outcome in '
                 'the simple past.',
                 'Two things I would do differently, each with a reason.',
                 'One guess is refused, with the reason for refusing '
                 'it.']),
],
cases_intro='Three situations from the same seven-year file. Work in '
            'threes: two argue it out and one holds the file note from the '
            'third reading and reads the assumption aloud, word for word, '
            'whenever somebody proposes a decision that depends on it. '
            'Twelve minutes each for the first two, eighteen for the '
            'third.',
cases=[
 dict(title='A completion test the borrower will fail on a technicality',
      tier='B',
      who=['Delal Osman', 'Araxi Boghossian'],
      point='A test the borrower fails on a term that no longer measures '
            'anything is a drafting fault, not a default, and the bank '
            'that treats it as a default has made its own document into '
            'the problem.',
      situation=['The completion test at schedule 3 requires thirty tonnes '
                 'a day of finished cement, sustained over thirty '
                 'consecutive days, from a single kiln line. The works now '
                 'produces thirty-four tonnes a day, sustained for four '
                 'months, from two lines running together. On the words of '
                 'schedule 3 the test fails, because no single line '
                 'reaches thirty.',
                 'Nobody in 2026 imagined two lines; the second was built '
                 'with the cost overrun money in 2031 and is the reason '
                 'the output exists at all. Tranche four, three million, '
                 'is conditional on a passed test. The borrower has not '
                 'asked for it and does not need it. A failed test, '
                 'however, is an event of default under clause 11, and the '
                 'bank must either call it, waive it or amend the '
                 'schedule.'],
      facts=['Schedule 3 requires thirty tonnes a day from a single kiln '
             'line.',
             'The works produces thirty-four tonnes a day from two lines.',
             'No single line reaches thirty.',
             'The second line was built in 2031 and nobody imagined it in '
             '2026.',
             'A failed test is an event of default under clause 11.',
             'Tranche four is not needed and has not been asked for.'],
      question='Does the bank call the default, waive it, or amend the '
               'schedule?',
      questions=['Write the one sentence that says what the test was '
                 'measuring in 2026, and say in your own words whether '
                 'the works now does it.',
                 'Say why calling a default here would cost the bank more '
                 'than it protects.',
                 'Say what the amended schedule 3 should require, and how '
                 'you would prevent the same fault in the next '
                 'agreement.'],
      how='In threes. Twelve minutes. One is the relationship officer, one '
          'the head of operations, and one reads schedule 3 aloud, word '
          'for word, each time somebody says the works is obviously '
          'performing.',
      ask='Say aloud what schedule 3 was for, in one sentence, without '
          'using the words single line.',
      words=['the completion test', 'the tranche', 'the covenant',
             'to roll forward'],
      icons=['tick', 'notepair', 'balance', 'calendar'],
      language=[['Naming what the term was for',
                 ['Schedule 3 was written to measure whether the works '
                  'produces at the rate in the case.',
                  'It said single line because in 2026 there was only '
                  'going to be one.']],
                ['Saying what the document now does',
                 ['On the words of the schedule the test fails and the '
                  'works performs.',
                  'That is a fault in our drafting and not a failure by '
                  'the borrower.']],
                ['Proposing the amendment',
                 ['The schedule should require thirty tonnes a day from '
                  'the works, however produced.',
                  'I would rather amend it now than waive it every year '
                  'until 2036.']]]),

 dict(title='A cost overrun that makes the case wrong rather than late',
      tier='B',
      who=['Dr Samar Kheir', 'Delal Osman'],
      point='A delay is answered by moving dates. An overrun that changes '
            'what the asset costs for every tonne it ever makes is '
            'answered by rewriting the case or admitting that nobody will.',
      situation=['The second kiln line cost four million against an '
                 'estimate of two and a half, and the overrun was funded '
                 'by the borrower from retained cash rather than by the '
                 'bank. The line works. Output has gone from nineteen '
                 'tonnes a day to thirty-four, which is above the original '
                 'case.',
                 'Cost per tonne, however, is fourteen per cent above the '
                 'case and will stay there, because the extra one and a '
                 'half million is in the asset for its whole life and the '
                 'fuel consumption of the second line is higher than the '
                 'first. On the original case this works is a good credit. '
                 'On the numbers as they now are it is an adequate one '
                 'that depends more heavily than before on the cement '
                 'price, which is the assumption at page 1.'],
      facts=['The second line cost four million against an estimate of '
             'two and a half.',
             'The borrower funded the overrun from retained cash.',
             'Output has risen from nineteen to thirty-four tonnes a day.',
             'Cost per tonne is fourteen per cent above the case and will '
             'stay there.',
             'The works is now more exposed to the cement price than the '
             'case assumed.',
             'Nobody has rewritten the case since 2026.'],
      question='What does the bank write down, and who has to read it?',
      questions=['Write the two sentences that distinguish what is late in '
                 'this file from what is now simply different.',
                 'Say why a higher cost per tonne matters more than a '
                 'delay of two years.',
                 'Say in your own words what should happen to the original '
                 'case at page 4, and who should decide it.'],
      how='In threes. Twelve minutes. One is the non-executive director, '
          'one the relationship officer, and one holds page 1 and reads '
          'the cement price assumption aloud whenever somebody says the '
          'output figure.',
      ask='Say which single number in this case you would now monitor '
          'monthly, and why.',
      words=['the reconstruction', 'the drawdown', 'the covenant',
             'the completion test'],
      icons=['balance', 'openform', 'notepair', 'escalladder'],
      language=[['Separating late from different',
                 ['What is late is the output, and it has arrived.',
                  'What is different is the cost per tonne, and it will '
                  'not arrive.']],
                ['Naming the new exposure',
                 ['At fourteen per cent above the case, the margin '
                  'between the price and the cost is thinner for the '
                  'whole life of the asset.',
                  'A credit that was comfortable at eleven thousand a '
                  'tonne is adequate at eleven thousand now.']],
                ['Saying what should be written',
                 ['The case at page 4 is no longer the case we are '
                  'lending against, and the file should say so.',
                  'I would rather write a revised case than keep '
                  'explaining the old one.']]]),

 dict(title='A file whose assumptions nobody wrote down',
      tier='B',
      who=['Delal Osman', 'Ghassan Mourad'],
      point='A file that holds its reasoning in one person is not a file; '
            'it is that person. The fault is institutional, and so is the '
            'remedy.',
      situation=['Internal audit has looked at six long files and found '
                 'the same thing in four of them. The assumption the whole '
                 'case rests on is somewhere in the original papers and '
                 'nowhere on page 1, and in three of the four the officer '
                 'who wrote the case has left the bank. In one file nobody '
                 'can now say what the case assumed at all.',
                 'The audit draft proposes a finding against the '
                 'relationship officers who hold the files today. The '
                 'relationship officer who found the fault in her own file '
                 'and fixed it last month is named in the draft alongside '
                 'the others. She does not object to being named. She '
                 'objects to a finding that makes four officers '
                 'responsible for a standard that the bank has never '
                 'written down.'],
      facts=['Four of six long files have the key assumption off page 1.',
             'In three of the four the original officer has left.',
             'In one file nobody can say what the case assumed.',
             'One officer found and fixed the fault in her own file last '
             'month.',
             'The audit draft names the officers who hold the files '
             'today.',
             'The bank has no written standard requiring the assumption on '
             'page 1.'],
      question='What does the finding say, and against whom?',
      questions=['Write the finding in one sentence so that it names the '
                 'fault without naming the wrong person.',
                 'Say why a finding against four officers would make the '
                 'next file worse rather than better.',
                 'Say in your own practice what the written standard '
                 'should require, and what would show that it is being '
                 'met.'],
      how='In threes. Eighteen minutes. One is the relationship officer, '
          'one the head of internal audit, and one is the officer who '
          'inherits the file in which nobody can say what the case '
          'assumed, and who may interrupt at any point to ask what they '
          'are supposed to do on Monday.',
      ask='Say the written standard you would propose, in one sentence, '
          'and say what a reader would look at to see it kept.',
      words=['the reconstruction', 'the covenant', 'the completion test',
             'to roll forward'],
      icons=['openform', 'orgchart', 'balance', 'tick'],
      language=[['Putting the fault where it belongs',
                 ['The fault is that the bank has never required the '
                  'assumption to be on page 1.',
                  'Four officers kept a standard that did not exist, and '
                  'that is a finding against the standard.']],
                ['Accepting the part that is yours',
                 ['My file was one of the four and I found it late.',
                  'I am not asking to be left out of the finding. I am '
                  'asking that the finding be the right one.']],
                ['Proposing what would show it fixed',
                 ['Page 1 of every long file carries the assumption and '
                  'the date it was last tested.',
                  'A reader should be able to open any file in the bank '
                  'and know in a minute what it rests on.']]]),
],
review_intro='Everything this unit asked of you, on one file: the four '
             'sentences, the two columns, the waiver that is not '
             'forgiveness, and the note for somebody who cannot ask you '
             'anything.',
review=[
 dict(title='The eight terms, in sentences you have not seen',
      skill='vocabulary', kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each '
          'term is used once.',
      example='The measured check that the thing works is the '
              '____________ .  →  completion test',
      bank=['the reconstruction', 'the tranche', 'the disbursement',
            'the drawdown', 'the covenant', 'the grace period',
            'the completion test', 'to roll forward'],
      bank_head='The eight terms',
      pics=['notepair', 'openform', 'balance', 'clock'],
      pairs=[['Rebuilding over years what a war or a stoppage took is a '
              '____________ .', 'reconstruction'],
             ['Each portion of a facility with conditions of its own is a '
              '____________ .', 'tranche'],
             ['Money leaving the bank under the agreement is a '
              '____________ .', 'disbursement'],
             ['The same money arriving at the borrower is a '
              '____________ .', 'drawdown'],
             ['A sentence in the agreement that can be tested on a date '
              'is a ____________ .', 'covenant'],
             ['Months in which capital is not paid, by agreement, are a '
              '____________ .', 'grace period'],
             ['The measured check that the thing financed works is the '
              '____________ .', 'completion test'],
             ['To move a date into a later period, with the reason '
              'written, is to ____________ .', 'roll forward']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the reconstruction', 'orgchart'), ('the tranche', 'notepair'),
           ('the disbursement', 'openform'), ('the drawdown', 'hand'),
           ('the covenant', 'balance'), ('the grace period', 'clock'),
           ('the completion test', 'tick'), ('to roll forward', 'calendar')],
          cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four summaries, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the '
             'sentence a committee can use, and say why the other one '
             'leaves them to guess.',
      how='Your teacher reads each pair twice, at normal speed. Do not '
          'look at the page while you listen.',
      example='a) The project was delayed.   b) The kiln was to have '
              'arrived in January 2029 and arrived in July 2031.  →  b',
      bank=['a committee can use it', 'the committee has to guess'],
      bank_head='Which one',
      pics=['speech', 'calendar', 'balance', 'openform'],
      pairs=[['a) The project has been delayed for a variety of reasons.  '
              ' b) The kiln was to have arrived in January 2029 and '
              'arrived in July 2031.', 'b'],
             ['a) The ratio was one and three tenths against a required '
              'one and a half.   b) The covenant position is somewhat '
              'behind.', 'a'],
             ['a) The relationship with this borrower is a good one.   b) '
              'No dividend has been paid since 2029 and the accounts bear '
              'that out.', 'b'],
             ['a) It would have been better to order the kiln earlier.   '
              'b) Had the kiln been ordered in October, it would have '
              'arrived in January.', 'b']],
      fig=F.contrast('WHAT A COMMITTEE CAN USE',
          'usable', ['was to have arrived in January and arrived in July',
                    'one and three tenths against a required one and a '
                    'half',
                    'no dividend has been paid since 2029',
                    'had it been ordered in October it would have arrived '
                    'in January'],
          'not usable',
          ['delayed for a variety of reasons',
           'the covenant position is somewhat behind',
           'the relationship is a good one',
           'it would have been better to order earlier'],
          'four sentences with a date or a number',
          'four sentences with a mood'),
      fig_cap='Eight sentences about one file. The left column survives '
              'the officer who wrote it.'),

 dict(title='Planned, actual, and what the gap is called',
      skill='reading', kind='match',
      rubric='Match each line of the record with what the file calls it, '
             'and say why the gap between the two columns needs a name at '
             'all.',
      how='Read the eight lines in silence first, then match them. Two of '
          'the eight describe something that has not happened yet.',
      bank=['drawn in full, on time',
            'drawn in full, late against the original schedule',
            'part drawn, the condition not yet met',
            'available and undrawn',
            'not drawn, and not asked for',
            'rolled forward, with the reason recorded',
            'breached and waived for that quarter only',
            'breached and never put to anybody'],
      bank_head='What the file calls it',
      pics=['tick', 'calendar', 'openform', 'cross'],
      pairs=[['tranche one, October 2026', 'drawn in full, on time'],
             ['tranche two, September 2029 against a March 2029 schedule',
              'drawn in full, late against the original schedule'],
             ['tranche three, four million of six',
              'part drawn, the condition not yet met'],
             ['the remaining two million of tranche three',
              'available and undrawn'],
             ['tranche four, three million', 'not drawn, and not asked '
                                             'for'],
             ['the completion test, March 2031 to March 2033',
              'rolled forward, with the reason recorded'],
             ['the cover ratio at December 2030',
              'breached and waived for that quarter only'],
             ['the cover ratio at March 2031 and September 2032',
              'breached and never put to anybody']],
      fig=F.mini_table('SIX WORDS FOR SIX KINDS OF GAP',
          ['What the record shows', 'What it is called'],
          [['planned and drawn together', 'on time'],
           ['drawn after the planned date', 'late, against which '
                                            'schedule'],
           ['part of a tranche drawn', 'the condition not yet met'],
           ['money there and not taken', 'available and undrawn'],
           ['a date moved with a reason', 'rolled forward'],
           ['a test failed and forgiven once', 'waived, not cured']],
          highlight=[5]),
      fig_cap='Six kinds of gap between the two columns. The last one is '
              'the only one that is a decision rather than an event.'),

 dict(title='Plan, outcome, consequence', skill='grammar', kind='short',
      rubric='Rewrite each sentence so that the plan, the outcome and the '
             'consequence are each in the form that names them, and say '
             'which of the three the original was missing.',
      how='One sentence each, in writing. Was to have been for the plan, '
          'the simple past for the outcome, would have and a figure for '
          'the consequence.',
      example='The equipment was late.  →  The kiln was to have arrived '
              'in January 2029 and arrived in July 2031.',
      bank=['was to have', 'arrived', 'had', 'would have'],
      bank_head='Useful words',
      pics=['calendar', 'openform', 'balance', 'notepair'],
      pairs=[['The equipment was late and this affected output.',
              'The kiln was to have arrived in January 2029 and arrived '
              'in July 2031'],
             ['If the kiln had been on time the test would probably have '
              'been all right.',
              'Had the kiln arrived in January 2029, the completion test '
              'would have been taken in year four'],
             ['The second tranche went out later than expected.',
              'The second tranche was to have been drawn in March 2029 '
              'and was drawn in September 2029'],
             ['The cover ratio has not been what it should be.',
              'The ratio was to have been one and a half times and was '
              'one and three tenths at March 2031']],
      fig=F.contrast('THREE FORMS, THREE JOBS',
          'each form doing its own job',
          ['was to have been drawn in March 2029',
           'was drawn in September 2029',
           'had the kiln arrived, the test would have been taken',
           'the test will now be taken in March 2033'],
          'one form doing none of them',
          ['the drawing was delayed',
           'it happened later',
           'things would have been different',
           'the position is being monitored'],
          'plan, outcome, consequence, recommendation',
          'four sentences that say the same nothing'),
      fig_cap='Four forms on the left, each with a job. On the right, one '
              'register used for everything.'),

 dict(title='A seven-year file, out loud, in ninety seconds',
      skill='speaking',
      rubric='Summarise a long file aloud in four sentences, then take '
             'three questions, one of which asks what the case rests on '
             'and one of which you cannot answer.',
      how='Ninety seconds for the summary and two minutes for the '
          'questions, timed. Your partner marks only whether the four '
          'sentences came in order and whether the assumption was named, '
          'and says why any sentence needed a date it did not have.',
      model=[['Delal', 'A cement works outside Hama, under facility '
                       '2026/114. Eighteen million, four tranches, seven '
                       'years.'],
             ['Delal', 'By the end of year five it was to have been fully '
                       'drawn, with the test taken in March 2031 at '
                       'thirty tonnes a day.'],
             ['Delal', 'Three quarters is drawn, the kiln arrived two and '
                       'a half years late, and the test is now set for '
                       'March 2033.'],
             ['Delal', 'The whole case rests on the cement price above '
                       'eleven thousand a tonne, at page 1 since this '
                       'month and at page 4 before that.'],
             ['Ghassan', 'Will the second line be commissioned in the '
                         'spring?'],
             ['Delal', 'I do not know. The equipment is there and the '
                       'order is paid, and nobody who will sign a date '
                       'has given me one.']],
      fig=F.step_sequence('NINETY SECONDS, FOUR SENTENCES',
          ['the asset, the place, the money, the tranches',
           'what was to have happened, with a date',
           'what happened, in the simple past, with a date',
           'the assumption, and where it is written',
           'take the question about the assumption first',
           'answer what you do not know by saying so',
           'never describe the relationship or the borrower as a man'],
          stop_points=[4, 7],
          note='The fourth step is the one that is missing in nine '
               'summaries out of ten. The seventh is the habit the whole '
               'book is against.'),
      fig_cap='Seven rules for ninety seconds. The fourth is the reason '
              'somebody has to be in the room.',
      checklist=['Four sentences, in order, no more.',
                 'A date in the second and third sentences.',
                 'The assumption named, with where it is written.',
                 'The question I could not answer was answered by saying '
                 'so.',
                 'I said nothing about the relationship.']),

 dict(title='Two pages for a reader in 2033', skill='writing',
      rubric='Write the page-one note and the waiver sentence for a long '
             'file of your own, for a reader who will open it after you '
             'have left.',
      how='Twenty minutes. Five short blocks and one sentence. Then '
          'exchange, and mark each other by reading only the first block '
          'and the last sentence and saying what the file rests on and '
          'what has been forgiven.',
      model=['This note is at page 1 because the next officer will not '
             'have met the borrower and cannot ask me anything. The one '
             'assumption the whole case rests on is the cement price '
             'above eleven thousand a tonne, written at page 4 of the '
             'original case and nowhere else until this month.',
             'What was to have happened: four tranches over seven years, '
             'the kiln installed by early 2030, the test taken in March '
             '2031 at thirty tonnes a day.',
             'What happened: the kiln arrived in July 2031, three '
             'quarters of the facility is drawn, output is at twenty-two '
             'tonnes and rising about two a quarter, and the test is set '
             'for March 2033.',
             'What I would do differently: put the assumption on page 1 in '
             '2026, and put the March 2031 breach to the committee in the '
             'month it happened rather than twenty months later.',
             'What I cannot tell you: whether the second line runs in the '
             'spring. I have not written down which outcome I think more '
             'likely, because a guess written now is read in 2035 as a '
             'finding.',
             'The breach of covenant 4.2 at the quarter ended March 2031 '
             'is waived for that quarter only and is not cured; it should '
             'have been put to the committee in April 2031 and was not, '
             'and the covenant has now been tested twenty-four times and '
             'breached three times.'],
      fig=F.mini_table('MARKED BY TWO THINGS ONLY',
          ['Read only', 'And ask'],
          [['the first block', 'do I know what this file rests on?'],
           ['the last sentence', 'do I know what has been forgiven, and '
                                 'what has not?'],
           ['the outcome block', 'is it in the simple past, with dates?'],
           ['the refusal', 'has the writer declined to guess?']],
          highlight=[0]),
      fig_cap='Four questions. A note that fails the first two fails the '
              'only reader it was written for.',
      checklist=['The first block says who the note is for and what the '
                 'file rests on.',
                 'Plan and outcome are separate, the outcome in the '
                 'simple past.',
                 'Two things I would do differently, each with a reason.',
                 'One guess refused, with the reason.',
                 'The waiver sentence says for that quarter only and not '
                 'cured.',
                 'The waiver sentence says what should have happened and '
                 'did not.']),
],
phrase_note='Four groups. The first two are the file; the last two are '
            'what you say to a borrower and what you write for a reader '
            'you will never meet.',
phrases=[['The four sentences',
          ['A cement works outside Hama, in four tranches over seven '
           'years.',
           'The second tranche was to have been drawn in March 2029.',
           'It was drawn in September, against a revised schedule.',
           'The whole case rests on the cement price, at page 1.']],
         ['The record, in its own words',
          ['Drawn in full, late against the original schedule.',
           'Part drawn, because the condition has not been met.',
           'Rolled forward to March 2033, with the reason at page 61.']],
         ['To a borrower',
          ['It was scheduled for Tuesday, conditional on the engineer '
           'certificate.',
           'An unsigned certificate is not a certificate.',
           'I will recommend four months, with two more on a '
           'commissioning date.']],
         ['For a reader you will never meet',
          ['The breach is waived for that quarter only and is not cured.',
           'There is no note for the other two, and that is a fact about '
           'the file.',
           'I have not written down which I think more likely.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The last group is the one that is '
               'still working in 2035.',

fluency=dict(title='A seven-year file in sixty seconds',
    rubric='Say the whole discipline aloud: what the four sentences are, '
           'what the two columns show, what a waiver paper must say, what '
           'a file note is for, and the difference between a project that '
           'is late and one whose case is wrong.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. Name the assumption every '
        'time, and say why it comes before the numbers.',
    point='You can state the whole discipline at the speed of a corridor '
          'conversation with somebody who is holding the file and has to '
          'decide something before lunch.',
    content=['Four sentences: what the money is for, what was to have '
             'happened, what happened, and what the case rests on.',
             'The schedule and the record read side by side are the '
             'shortest honest summary of a project.',
             'A waiver is a decision taken on a date by somebody named, '
             'and the breach it waives is not cured.',
             'A breach never put to anybody leaves an absence, and the '
             'absence goes in the file as a fact.',
             'A file note is written for a reader who cannot ask you '
             'anything, so the assumption comes first.',
             'A delay is answered by moving dates; a cost that changes '
             'every tonne for ever is answered by rewriting the case.'],
    words=['the reconstruction', 'the tranche', 'the disbursement',
           'the drawdown', 'the covenant', 'the grace period',
           'the completion test', 'to roll forward'],
    icons=['notepair', 'calendar', 'balance', 'openform'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds, and why?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),
end_fig_title='ONE FACILITY, SEVEN YEARS, ON ONE PAGE',
end_fig_steps=['the case: the asset, the money, and the one assumption',
               'the facility: four tranches, each against its own '
               'condition',
               'the drawings: planned in one column, actual in the other',
               'the breach: tested on a date, and either put or not put',
               'the waiver: a decision, with a reason and a name on it',
               'the test: taken, failed, or rolled forward with a reason',
               'the note at page 1, written for somebody who has not '
               'arrived'],
end_fig_cap='Seven stages across seven years. The last one takes an '
            'afternoon and is the only part written for a stranger.',
end_fig_note='The officer who is remembered well in a long file is not the '
             'one whose project went to plan. It is the one whose file '
             'still answers questions after they have gone.',
p10_ask='Which of the seven stages is weakest in the longest file you '
        'hold, and why?',
p10_recap=['A long file is four sentences: what the money is for, what '
           'was to have happened, what happened, and what the case rests '
           'on.',
           'The schedule beside the record is the summary; a waiver is a '
           'dated decision that does not cure the breach; an absent note '
           'is itself a fact.',
           'The page-one note is written for a reader who cannot ask you '
           'anything, which is why the assumption comes first and the '
           'guess is refused.'],
)
