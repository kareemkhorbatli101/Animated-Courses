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
