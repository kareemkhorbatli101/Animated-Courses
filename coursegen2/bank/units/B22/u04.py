# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='B2.2',
allow=['intraday', 'overnight', 'maturity', 'mismatch', 'tenor',
       'haircut', 'rollover'],
title='Position, Limit, Day',
strap='CEFR B2.2  ·  Grammar: size, direction and time  ·  A treasury '
      'position is reported in one sentence, against a limit, with a '
      'deadline, and never with an excuse attached',
threads={'domain': ['the position', 'the intraday limit', 'the cut-off'],
         'function': ['stating size, direction and time in one sentence',
                      'reporting a breach without defending it',
                      'handing over a day so the next person can act']},
can_do=['describe a position in one sentence with size, direction and day',
        'report a limit breach in four sentences without defending it',
        'say what will happen at the cut-off and what will not',
        'hand over a dealing day in four sentences',
        'ask for a limit increase in writing, with the reason'],
recycles='Unit 3, where a committee set the limits. Those limits now arrive '
         'on a dealing desk as numbers somebody has to work inside by '
         'half past two.',
prepares='Unit 5, where an inspection asks to see every time one of these '
         'limits was exceeded, and what was done about it.',

warm=['A colleague says the position is a bit long. What are the three '
      'things you still do not know?',
      'A limit was exceeded at eleven and back inside by half past eleven. '
      'Does anybody need to be told?',
      'A payment deadline falls at noon in one country and at three in '
      'another. Which one is your cut-off?'],
warm_fig=F.step_sequence('ONE DEALING DAY',
    ['the overnight position is read off the previous day’s blotter',
     'the day’s limits are confirmed: intraday, overnight, by currency',
     'business comes in from the branches and moves the position',
     'the position is checked against the intraday limit through the day',
     'anything that must be square is squared before the cut-off',
     'what remains overnight is stated, with its size and its direction',
     'the day is handed over in four sentences, in writing'],
    stop_points=[4, 6],
    note='Two stop points: the cut-off, which no amount of goodwill moves, '
         'and the handover, which is the only thing the next person has.'),
warm_fig_cap='Seven steps. The fifth is the one with a clock attached, and '
             'the clock belongs to somebody else.',
warm_fig_alt='A dealing day is not a long day with a position in it. It is '
             'a day with a deadline in the middle of it.',
warm_fig2=F.icon_cards('FIVE WORDS OF A DEALING DAY',
    [('the position', 'balance'), ('the intraday limit', 'signcard'),
     ('the cut-off', 'clock'), ('the mismatch', 'notepair'),
     ('to square', 'tick')], cols=5,
    note='Five words. By the end of this unit you can state a position, '
         'report a breach and hand over a day.'),
warm_fig2_cap='The words of a day that ends at a time somebody else chose.',

preview_intro='Eight terms carry this unit. Read each one aloud and then '
              'the example. Six of them are things; two of them are things '
              'you do, and both of them have a clock attached.',
set=[
 dict(term='the position', pos='noun', thread='domain',
      definition='how much of something the bank is holding, and in which '
                 'direction, at a point in time',
      example='A position has three parts and a sentence about it is '
              'useless without all three: how much, which way, by when.',
      collocation='a long position  ·  a short position  ·  to run a '
                  'position',
      recycle=[4, 6]),
 dict(term='the intraday limit', pos='noun', thread='domain',
      definition='the largest position allowed at any moment during the '
                 'working day',
      example='An intraday limit is tested every minute of the day, and not '
              'only at the close.',
      collocation='to be within the intraday limit  ·  to exceed it',
      recycle=[5]),
 dict(term='the overnight', pos='noun', thread='domain',
      definition='the position the bank carries from one working day into '
                 'the next',
      example='The overnight is the number the board actually cares about, '
              'because nobody is watching it.',
      collocation='the overnight position  ·  to leave it overnight',
      recycle=[6, 10]),
 dict(term='the maturity ladder', pos='noun', thread='domain',
      definition='a table showing what the bank owes and is owed in each '
                 'period ahead',
      example='A maturity ladder shows the shape of the next six months in '
              'one page of columns.',
      collocation='to build a ladder  ·  the first bucket',
      recycle=[7, 10]),
 dict(term='the mismatch', pos='noun', thread='domain',
      definition='a difference between when money comes in and when it has '
                 'to go out',
      example='Every bank runs a mismatch; the question is whether it is '
              'the one the committee approved.',
      collocation='a funding mismatch  ·  to carry a mismatch',
      recycle=[7, 9]),
 dict(term='to square a position', pos='verb', thread='function',
      definition='to deal in the opposite direction until the position is '
                 'nil',
      example='Squaring is not winning or losing; it is ending the day with '
              'nothing left to explain.',
      collocation='to square by the cut-off  ·  to be square',
      recycle=[6]),
 dict(term='the cut-off', pos='noun', thread='function',
      definition='the time after which a payment or a deal cannot be done '
                 'that day',
      example='A cut-off is a fact about somebody else’s systems, so it '
              'does not move because today is difficult.',
      collocation='the payment cut-off  ·  to miss the cut-off',
      recycle=[6, 9]),
 dict(term='the day count', pos='noun', thread='function',
      definition='the rule for how many days a period is treated as having '
                 'when interest is worked out',
      example='The day count is the reason two people with the same figures '
              'reach two different answers.',
      collocation='the day count convention  ·  on an actual basis',
      recycle=[7]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A DEALING DAY',
    [('the position', 'how much, which way, by when'),
     ('the intraday limit', 'the most you may hold at any moment'),
     ('the overnight', 'what you carry into tomorrow'),
     ('the maturity ladder', 'the next six months, in columns'),
     ('the mismatch', 'money in and money out, on different days'),
     ('to square a position', 'to end with nothing left to explain'),
     ('the cut-off', 'somebody else’s clock, not yours'),
     ('the day count', 'why the same figures give two answers')]),
set_fig_title='THE EIGHT WORDS OF A DEALING DAY',
set_fig_cap='One position, two limits, one clock. Everything else in this '
            'unit is a sentence about those four things.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud, with the article.',
    pairs=[['the position', 'how much, which way, by when'],
           ['the intraday limit', 'the most you may hold at any moment'],
           ['the overnight', 'what you carry into tomorrow'],
           ['the mismatch', 'money in and money out, on different days'],
           ['to square a position', 'to end with nothing left to explain'],
           ['the cut-off', 'somebody else’s clock, not yours']]),
p1_ask='Which two of the eight have a time of day inside them?',
p1_icons=['balance', 'signcard', 'clock', 'notepair'],
p1_recap=['A position has three parts: how much, which way, by when. A '
          'sentence with two of them is not a report.',
          'Two limits run all day: the intraday one, tested every minute, '
          'and the overnight one, which nobody is watching.'],

receptive=[
 dict(term='the dealing room', definition='the room where the bank’s own '
                                          'positions are taken',
      example='A dealing room in a bank this size may be four people and a '
              'telephone, and the discipline is the same.'),
 dict(term='the confirmation ticket',
      definition='the written record of a deal, sent and matched by people '
                 'who did not do it',
      example='A deal nobody has confirmed is a conversation, and operations '
              'will tell you so by four o’clock.'),
 dict(term='the funding gap',
      definition='the amount the bank must raise in a period to meet what '
                 'falls due in it',
      example='A funding gap is a number with a date on it, which is why '
              'the ladder has columns.'),
 dict(term='the rollover',
      definition='the renewal of a deposit or a loan for a further period '
                 'on its maturity',
      example='A rollover assumed and not agreed is the commonest reason a '
              'ladder is wrong.'),
 dict(term='the tenor',
      definition='the length of time a deal runs for, from its start to '
                 'its maturity',
      example='Say the tenor in days or months, never in words like short '
              'or medium.'),
 dict(term='the haircut',
      definition='the amount by which the value of collateral is reduced '
                 'before it is counted',
      example='A haircut is not a price view; it is what the lender will '
              'admit the collateral is worth in a bad week.'),
 dict(term='the collateral',
      definition='assets held against an exposure, to be realised if the '
                 'exposure is not repaid',
      example='Collateral counts when it has been taken properly, and not '
              'when it has been described in a paper.'),
 dict(term='the margin call',
      definition='a demand for more collateral when what is held is no '
                 'longer enough',
      example='A margin call is answered by the cut-off or it is not '
              'answered.'),
 dict(term='the stop',
      definition='the level at which a position must be closed whatever '
                 'anybody thinks',
      example='A stop is a rule written in the quiet, so that it can be '
              'obeyed in the noise.'),
 dict(term='the breach of limit',
      definition='a position that has gone beyond what the committee '
                 'allowed, for any length of time',
      example='A breach is reported because it happened, not because it is '
              'still open when somebody notices.'),
],
p2_ask='Which three of these ten have a deadline inside them?',
p2_recap=['Eight terms you can now use, from the position to the day count.',
          'Ten more you can recognise, from the dealing room to the breach '
          'of limit.'],

g_point='size, direction and time: how much, which way, by when',
g_source='Barada Bank, treasury policy, section 4 (reporting)',
g_rule=['A position is reported in one sentence with three parts: how much, '
        'which way, by when. Long two million dollars, overnight.',
        'Direction is long or short. Up, down, heavy and a bit are not '
        'directions and cannot be minuted.',
        'Give the size with its currency and its unit once, and do not '
        'repeat it: long two million dollars, against a limit of five.',
        'A number means nothing without the limit beside it. Say the '
        'position and the limit in the same breath: long two million '
        'against a five million intraday limit.',
        'Movement takes from … to … by …: the position moved from short one '
        'to long two by eleven o’clock. Not it went up a lot.',
        'Time is a point, not a feeling: by the cut-off at half past two, '
        'overnight, to Thursday. Soon and later are not times.'],
g_fig=('A POSITION, REPORTED AND NOT REPORTED', 'REPORTED',
       ['Long two million dollars, overnight.',
        'Long two against a five million intraday limit.',
        'The position moved from short one to long two by eleven.',
        'Square by the cut-off at half past two.'],
       'NOT REPORTED',
       ['We are quite long at the moment.',
        'The position is big but it is under control.',
        'It went up a lot this morning.',
        'We will tidy it up later today.'],
       'four sentences anybody can act on',
       'four sentences that need a telephone call'),
g_fig_cap='The left column can be written into a blotter. The right column '
          'has to be translated first, by the one person who knows.',
g_mnemonic_title='HOW MUCH · WHICH WAY · BY WHEN · AGAINST WHICH LIMIT',
g_mnemonic=[('How much', 'the size, with its currency, once',
             'Two million dollars.', 'balance'),
            ('Which way', 'long or short, and never up or down',
             'Long two million dollars.', 'signcard'),
            ('By when', 'a point in time, not a feeling',
             'Long two million dollars, overnight.', 'clock'),
            ('Against which limit', 'the number that makes the first three '
                                    'mean something',
             'Long two against a five million intraday limit.', 'notepair')],
g_mnemonic_cap='Four parts. A sentence with the first three is a report; a '
               'sentence with all four is a report somebody can act on.',
g_mnemonic_note='How much, which way, by when, against which limit. Say '
                'them in that order every time, and the order will survive '
                'a bad afternoon when nothing else does.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing part of the sentence, and say '
                         'which of the four it is.',
      example='____________ two million dollars, overnight.  →  Long',
      how='Ask yourself which of the four parts is absent: size, direction, '
          'time, or the limit.',
      pairs=[['____________ two million dollars, overnight.', 'Long'],
             ['Long two million dollars, ____________ .', 'overnight'],
             ['Long two against a five million ____________ limit.',
              'intraday'],
             ['The position moved ____________ short one to long two by '
              'eleven.', 'from'],
             ['Square by the ____________ at half past two.', 'cut-off'],
             ['Short four million euros, ____________ Thursday.', 'to']]),
 dict(kind='short', rubric='Rewrite each line as a reportable sentence, and '
                           'say what you had to add.',
      example='We are quite long.  →  Long two million dollars, overnight, '
              'against a five million limit.',
      how='Add whichever of the four parts is missing. Invent a figure if '
          'you must, but keep the shape.',
      pairs=[['We are quite long at the moment.',
              'Long two million dollars, overnight, against a five million '
              'limit'],
             ['It went up a lot this morning.',
              'The position moved from short one to long two by eleven '
              'o’clock'],
             ['We will tidy it up later today.',
              'The position will be square by the cut-off at half past '
              'two'],
             ['The euro book is heavy.',
              'Short four million euros, to Thursday, within a six million '
              'limit']]),
 dict(kind='choice', rubric='Choose the sentence that could go into a '
                            'blotter unchanged, and say what is missing '
                            'from the other.',
      example='a) Long two million dollars, overnight.   b) We are long '
              'dollars.  →  a',
      pairs=[['a) Long two million dollars, overnight.   b) We are long '
              'dollars.', 'a'],
             ['a) The position is within limit.   b) Long two against a '
              'five million intraday limit.', 'b'],
             ['a) It moved around a good deal before lunch.   b) The '
              'position moved from short one to long two by eleven.', 'b'],
             ['a) Square by the cut-off at half past two.   b) We should be '
              'flat by this afternoon.', 'a']]),
 dict(kind='gap', rubric='Write the missing preposition, and say what it '
                         'fixes in time.',
      example='Square ____________ the cut-off.  →  by',
      pairs=[['Square ____________ the cut-off.', 'by'],
             ['The position moved from short one ____________ long two.',
              'to'],
             ['Short four million euros ____________ Thursday.', 'to'],
             ['Long two million ____________ a five million limit.',
              'against'],
             ['The limit was exceeded ____________ eleven and twenty past.',
              'between'],
             ['We carried nothing ____________ the following day.',
              'into']]),
],
p3_ask='Which of the four parts does your own desk leave out most often?',
p3_icons=['balance', 'signcard', 'clock', 'notepair'],
p3_recap=['Four parts, in one order: how much, which way, by when, against '
          'which limit.',
          'Movement takes from, to and by. Feelings about the position take '
          'no part in the sentence at all.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The time after which nothing can be done today is the '
              '____________ .  →  cut-off',
      how='The eight terms are on the preview page.',
      pairs=[['How much the bank holds and in which direction is the '
              '____________ .', 'position'],
             ['The most you may hold at any moment of the day is the '
              '____________ .', 'intraday limit'],
             ['What you carry into tomorrow is the ____________ .',
              'overnight'],
             ['A table of what falls due in each period ahead is the '
              '____________ .', 'maturity ladder'],
             ['Money arriving on one day and leaving on another is a '
              '____________ .', 'mismatch'],
             ['To deal the other way until nothing is left is to '
              '____________ .', 'square a position'],
             ['The time after which nothing can be done today is the '
              '____________ .', 'cut-off'],
             ['The rule that decides how many days a period has is the '
              '____________ .', 'day count']]),
 dict(kind='odd', rubric='One item does not belong. Which, and why?',
      example='long / short / square / heavy  —  heavy is not a direction',
      pairs=[['long / short / square / heavy', 'heavy'],
             ['the intraday limit / the overnight limit / the stop / the '
              'blotter', 'the blotter'],
             ['the cut-off / the maturity / the rollover / the dealing '
              'room', 'the dealing room'],
             ['the haircut / the collateral / the margin call / the day '
              'count', 'the day count']]),
 dict(kind='gap', rubric='Write the missing word in the collocation.',
      example='to ____________ a position  →  square',
      pairs=[['to ____________ a position', 'square'],
             ['to ____________ the cut-off', 'miss'],
             ['to be ____________ limit', 'within'],
             ['to ____________ a limit', 'exceed'],
             ['to ____________ a deposit', 'roll'],
             ['to carry a ____________ ', 'mismatch']]),
 dict(kind='short', rubric='Answer about your own bank, in a few words, and '
                           'say in your own words what you would change.',
      example='Who tells you the day’s limits?  (your own answer)',
      how='Answer about the desk or the branch you actually work in. Nobody '
          'marks this one.',
      pairs=[['What is the latest cut-off you have to work to?',
              'your own answer'],
             ['Who tells you the day’s limits, and in what form?',
              'your own answer'],
             ['When did you last see a limit exceeded, and what happened?',
              'your own answer'],
             ['Who would know first if a payment missed a cut-off?',
              'your own answer']]),
 dict(kind='match', rubric='Match each number with the question it answers.',
      how='Say the whole sentence, not only the word.',
      example='two million dollars  —  how much',
      pairs=[['two million dollars', 'how much'],
             ['long', 'which way'],
             ['overnight', 'by when'],
             ['five million', 'against which limit'],
             ['half past two', 'after which nothing can be done today'],
             ['ninety days', 'for how long the deal runs']]),
],
p4_ask='Which of the four questions is hardest to answer in your own bank '
       'before lunch?',
p4_recap=['Eight terms you can use in a sentence somebody acts on, and ten '
          'you can recognise when they arrive by telephone.',
          'Every number in treasury answers one of four questions, and a '
          'number that answers none of them is not yet information.'],
listen_intro='Three recordings. The first is a position that has to be '
             'square before somebody else’s clock stops. The second is a '
             'breach reported in four sentences. The third is a dealing day '
             'handed over to the people who have to live with it overnight.',
listening=[
 dict(title='Square by half past two', genre='colleague exchange',
      speakers=['Fadi Khadra', 'Araxi Boghossian'],
      what='the head of treasury and the head of operations working out '
           'what must be square before the payment cut-off and what may be '
           'left overnight',
      point='A cut-off is a fact about somebody else’s systems, so the only '
            'useful question is what must be done before it and what may '
            'wait.',
      conv_lines=[['L', 'Where are we on dollars?'],
                  ['R', 'Long two million, against a five million intraday '
                        'limit.'],
                  ['L', 'And the cut-off?'],
                  ['R', 'Half past two for the correspondent, not three.'],
                  ['L', 'Then two things must be square and one may '
                        'wait.'],
                  ['R', 'Say which, and I will write it on the board.']],
      conv_note='Six lines and the whole afternoon is decided: size, '
                'direction, limit, clock, and what each person does next.',
      conv_cap='The question is never how the position feels. It is which '
               'parts of it have a clock attached.',
      fig=F.mini_table('ONE AFTERNOON, THREE CLOCKS',
          ['What it is', 'When it stops'],
          [['the correspondent’s payment cut-off', 'half past two'],
           ['our own book, for the overnight', 'close of business'],
           ['the confirmation to the counterparty', 'before we leave'],
           ['the limit report to the committee', 'nine tomorrow']],
          highlight=[0]),
      fig_cap='Four deadlines, and only one of them belongs to this bank.',
      script=[['Fadi', 'Where are we on dollars, as of now?'],
              ['Araxi', 'Long two million, against a five million intraday '
                        'limit.'],
              ['Fadi', 'Good. Say it the same way for euros.'],
              ['Araxi', 'Short four million euros, to Thursday.'],
              ['Fadi', 'To Thursday. So nothing falls due today.'],
              ['Araxi', 'Nothing in euros. Dollars are the problem.'],
              ['Fadi', 'Which part of the dollars?'],
              ['Araxi', 'Two payments out, both to the correspondent.'],
              ['Fadi', 'And the correspondent’s cut-off is three.'],
              ['Araxi', 'It was three. It has been half past two since '
                        'January.'],
              ['Fadi', 'Since January. Who told us?'],
              ['Araxi', 'They did, in a circular, and nobody moved the '
                        'board.'],
              ['Fadi', 'Then move the board this afternoon. What time is it '
                        'now?'],
              ['Araxi', 'Twenty past one. We have seventy minutes.'],
              ['Fadi', 'Seventy minutes. Which of the two payments is '
                        'larger?'],
              ['Araxi', 'The second, by about half.'],
              ['Fadi', 'Send the larger one first, and tell me when it is '
                        'acknowledged.'],
              ['Araxi', 'And if the second one misses?'],
              ['Fadi', 'Then it goes tomorrow, and the customer is told '
                        'today, not tomorrow.'],
              ['Araxi', 'Who tells the customer, treasury or the branch?'],
              ['Fadi', 'The branch. They have the relationship and we have '
                        'the reason.'],
              ['Araxi', 'Then I need the reason in a sentence they can '
                        'repeat.'],
              ['Fadi', 'The correspondent’s cut-off moved and we did not '
                        'move with it.'],
              ['Araxi', 'You want me to write that down.'],
              ['Fadi', 'I want it written down. We will not fix it by '
                        'remembering it.'],
              ['Araxi', 'Now the overnight. What are we leaving?'],
              ['Fadi', 'How much are we long after both payments go?'],
              ['Araxi', 'Long about half a million, if both go.'],
              ['Fadi', 'Then we leave it. The overnight limit is two.'],
              ['Araxi', 'And if only the first payment goes?'],
              ['Fadi', 'Then we are long more than two, and we square the '
                        'difference.'],
              ['Araxi', 'Square by when? The market is thin after two.'],
              ['Fadi', 'By close. Thin is not the same as shut.'],
              ['Araxi', 'I will give you the number at ten to three.'],
              ['Fadi', 'Say it in the four parts, so I do not have to ask.'],
              ['Araxi', 'How much, which way, by when, against which '
                        'limit.'],
              ['Fadi', 'And if the number is above the limit?'],
              ['Araxi', 'Then I say so first, before anything else.'],
              ['Fadi', 'Before anything else. Not after the explanation.'],
              ['Araxi', 'One last thing. The confirmations from this '
                        'morning.'],
              ['Fadi', 'Are any of them unmatched?'],
              ['Araxi', 'Two, both with the same counterparty.'],
              ['Fadi', 'Then that is not two problems. That is one.'],
              ['Araxi', 'Their operations desk, most likely.'],
              ['Araxi', 'If they are still unmatched in the morning?'],
              ['Fadi', 'Then it is an exception and it goes to '
                        'operations as one.'],
              ['Araxi', 'Not to you.'],
              ['Fadi', 'Not to me. I would only telephone the same desk '
                        'a second time.'],
              ['Araxi', 'One thing I want to say about the board.'],
              ['Fadi', 'Go on.'],
              ['Araxi', 'If I move the cut-off on it, somebody will '
                        'tell me the circular said three.'],
              ['Fadi', 'Then put the date of the circular beside the '
                        'new time.'],
              ['Araxi', 'And the old time, struck through, so nobody '
                        'thinks it was always this.'],
              ['Fadi', 'Yes. A board that hides its own corrections '
                        'teaches people not to trust it.'],
              ['Araxi', 'Telephone them now, you said.'],
              ['Fadi', 'Telephone them now, and matched or not, write it in '
                        'the handover.']],
      pre=dict(rubric='Before you listen, answer from the warm-up.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['Whose clock is a cut-off?',
                 'What are the four parts of a position report?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say which of the '
                 'four parts it is.',
          example='Long two million, against a five million ____________ '
                  'limit.  →  intraday',
          pairs=[['Long two million, against a five million ____________ '
                  'limit.', 'intraday'],
                 ['Short four million euros, to ____________ .',
                  'Thursday'],
                 ['It has been half past two since ____________ .',
                  'January'],
                 ['Twenty past one. We have ____________ minutes.',
                  'seventy'],
                 ['Thin is not the same as ____________ .', 'shut'],
                 ['Then I say so first, before anything ____________ .',
                  'else']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why is the larger payment sent first?  (it is the one '
                  'that must not miss)',
          pairs=[['Why does the larger payment go first?',
                  'if one misses, it should be the smaller one'],
                 ['Who tells the customer, and why them?',
                  'the branch, because they hold the relationship'],
                 ['Why do the two unmatched confirmations count as one '
                  'problem?',
                  'they are both with the same counterparty'],
                 ['What must be said before any explanation?',
                  'that the number is above the limit']])}),

 dict(title='Four sentences, then the explanation', genre='escalation call',
      speakers=['Fadi Khadra', 'Ghassan Mourad'],
      what='the head of treasury reporting a limit breach to internal '
           'audit in four sentences, and then being asked the questions he '
           'had hoped to answer first',
      point='A breach is reported because it happened, and the four '
            'sentences are the same whether it lasted twenty minutes or '
            'two days.',
      conv_lines=[['L', 'The intraday dollar limit was exceeded at eleven '
                        'o’clock.'],
                  ['R', 'By how much, and for how long?'],
                  ['L', 'By one million, for twenty minutes.'],
                  ['R', 'Closed how?'],
                  ['L', 'Squared in the market at twenty past.'],
                  ['R', 'Good. Now tell me why, and I will listen to all '
                        'of it.']],
      conv_note='What happened, by how much, for how long, how closed. The '
                'reason comes fifth, and it is heard better for coming '
                'fifth.',
      conv_cap='Four sentences before any explanation. The explanation is '
               'not weaker for waiting; it is believed.',
      fig=F.step_sequence('REPORTING A BREACH',
          ['say what was exceeded, and at what time',
           'say by how much, in money',
           'say for how long, from when to when',
           'say how it was closed, and when',
           'then, and only then, say why it happened',
           'say what has been changed so that it does not happen again',
           'put all six in writing the same day'],
          stop_points=[4],
          note='The stop point is the fourth sentence. Everything before it '
               'is fact and everything after it is argument.'),
      fig_cap='Six steps, and the order is the whole discipline. Reversed, '
              'the same six sound like an excuse with a number in it.',
      script=[['Fadi', 'I am reporting a breach of the intraday dollar '
                       'limit.'],
              ['Ghassan', 'Go on. Four sentences.'],
              ['Fadi', 'The intraday limit of five million was exceeded at '
                       'eleven o’clock.'],
              ['Ghassan', 'By how much?'],
              ['Fadi', 'By one million. The position reached six.'],
              ['Ghassan', 'For how long?'],
              ['Fadi', 'Twenty minutes, from eleven to twenty past.'],
              ['Ghassan', 'And closed how?'],
              ['Fadi', 'Squared in the market at twenty past eleven.'],
              ['Ghassan', 'Thank you. That is the whole of the fact.'],
              ['Fadi', 'It is. May I give you the reason?'],
              ['Ghassan', 'Now I will listen to all of it, however long.'],
              ['Fadi', 'A branch sold us dollars without telling the desk '
                       'first.'],
              ['Ghassan', 'Which branch?'],
              ['Fadi', 'Homs. They have done it twice this quarter.'],
              ['Ghassan', 'Was the deal within their own authority?'],
              ['Fadi', 'It was. Their authority and our limit do not talk '
                       'to each other.'],
              ['Ghassan', 'That is the most interesting sentence you have '
                          'said.'],
              ['Fadi', 'I know. It is also not something I can fix '
                       'alone.'],
              ['Ghassan', 'Whose limit framework is it?'],
              ['Fadi', 'The committee’s. The branch authorities are the '
                       'board’s.'],
              ['Ghassan', 'So the fix is a paper to both.'],
              ['Fadi', 'A paper to the committee first, with the '
                       'arithmetic.'],
              ['Ghassan', 'Which arithmetic?'],
              ['Fadi', 'Four branches, each with an authority, and one '
                       'intraday limit at the centre.'],
              ['Ghassan', 'Add them up for me.'],
              ['Fadi', 'Together they can put eight million through a five '
                       'million limit.'],
              ['Ghassan', 'In one morning, if they all happen to be busy.'],
              ['Fadi', 'In one morning. Nobody has done anything wrong.'],
              ['Ghassan', 'Nobody has. That is why it will happen again.'],
              ['Fadi', 'Then I will write it as a design point, not a '
                       'blame point.'],
              ['Ghassan', 'Good. What have you changed in the meantime?'],
              ['Fadi', 'Any branch deal above half a million is telephoned '
                       'to the desk first.'],
              ['Ghassan', 'From today?'],
              ['Fadi', 'From this morning. It is in the standing '
                       'instructions.'],
              ['Ghassan', 'And the twenty minutes. What did they cost?'],
              ['Fadi', 'Very little, as it happened. That is not the '
                       'point.'],
              ['Ghassan', 'It is not. I would have reported it if it had '
                          'cost nothing at all.'],
              ['Fadi', 'So would I. A breach is a breach at any price.'],
              ['Ghassan', 'One more question, and it is the one the '
                          'committee will ask.'],
              ['Fadi', 'Why did we not know until eleven.'],
              ['Ghassan', 'Why did you not know until eleven?'],
              ['Fadi', 'The position report runs every hour, not '
                       'continuously.'],
              ['Ghassan', 'Then say that in the paper, in those words.'],
              ['Fadi', 'And ask for the money to run it every fifteen '
                       'minutes.'],
              ['Fadi', 'You will say so in the meeting, not only to '
                       'me.'],
              ['Ghassan', 'In the meeting. Audit asking for better '
                          'reporting is worth more than treasury '
                          'asking.'],
              ['Fadi', 'It is. And if they refuse the money?'],
              ['Ghassan', 'Then the minute records that the committee '
                          'declined it, with the reason.'],
              ['Fadi', 'Which is itself a kind of answer.'],
              ['Ghassan', 'It is the only honest one. The risk is then '
                          'theirs, and written down.'],
              ['Fadi', 'I will send you the paper on Monday for '
                       'comment.'],
              ['Ghassan', 'Send it, and I will not rewrite a word of '
                          'the facts.'],
              ['Ghassan', 'Ask for it, with the arithmetic beside it. I '
                          'will support that.']],
      pre=dict(rubric='Before you listen, answer from the first recording.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What has to be said before any explanation?',
                 'Would you report a breach that cost nothing?']),
      **{'while': dict(kind='gap',
          rubric='Listen, then write the missing word, and say which of the '
                 'six steps it belongs to.',
          example='Squared in the market at twenty past ____________ .  →  '
                  'eleven',
          pairs=[['Squared in the market at twenty past ____________ .',
                  'eleven'],
                 ['By one million. The position reached ____________ .',
                  'six'],
                 ['Twenty minutes, from eleven to ____________ past.',
                  'twenty'],
                 ['Their authority and our limit do not ____________ to '
                  'each other.', 'talk'],
                 ['Together they can put ____________ million through a '
                  'five million limit.', 'eight'],
                 ['The position report runs every ____________ , not '
                  'continuously.', 'hour']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Did the branch do anything wrong?  (no, it was within '
                  'its authority)',
          pairs=[['Did the branch break a rule?',
                  'no, the deal was inside its own authority'],
                 ['Why will the breach happen again?',
                  'the branch authorities add up to more than the central '
                  'limit'],
                 ['What was changed the same morning?',
                  'branch deals above half a million are telephoned to the '
                  'desk first'],
                 ['Why does the cost of the breach not matter here?',
                  'a breach is reported because it happened, at any '
                  'price']])}),

 dict(title='The day, handed over', genre='end-of-day handover',
      speakers=['Araxi Boghossian', 'Fadi Khadra'],
      what='the end of a dealing day written down in four sentences, with '
           'the two things that are still open and the one thing that will '
           'go wrong at nine in the morning',
      point='A handover is not a summary of the day; it is the list of what '
            'the next person will be asked about before they have taken '
            'their coat off.',
      conv_lines=[['L', 'Overnight: long half a million dollars, within a '
                        'two million limit.'],
                  ['R', 'Open items?'],
                  ['L', 'Two. One confirmation unmatched and one payment '
                        'gone tomorrow.'],
                  ['R', 'Who is expecting a telephone call at nine?'],
                  ['L', 'The Homs branch, about the payment.'],
                  ['R', 'Then that is the first line of the handover, not '
                        'the last.']],
      conv_note='Position, open items, who will call, and what is already '
                'promised. Four sentences, and none of them about how the '
                'day felt.',
      conv_cap='The handover is read at nine tomorrow by somebody standing '
               'up, with a telephone already ringing.',
      fig=F.form_annotated('THE HANDOVER NOTE', 'End of day · 11 March',
          [('Overnight position', 'long 0.5m USD, within a 2m limit'),
           ('Open item 1', 'one confirmation unmatched, Nahr counterparty'),
           ('Open item 2', 'second payment to correspondent goes tomorrow'),
           ('Promised', 'Homs branch told today; customer told by branch'),
           ('Expect at nine', 'Homs will telephone about the payment')],
          callouts=[(0, 'size, direction and limit, in that order'),
                    (1, 'what it is, and with whom'),
                    (3, 'who has already been told what, and when'),
                    (4, 'who will call, and about what')],
          note='Five lines. Anything that is not one of these five belongs '
               'in the blotter, not the handover.'),
      fig_cap='Five lines on one card. The fifth is the one that makes the '
              'next person look prepared instead of surprised.',
      script=[['Araxi', 'Handover. Overnight first.'],
              ['Fadi', 'Say it in the four parts.'],
              ['Araxi', 'Long half a million dollars, overnight, within a '
                        'two million limit.'],
              ['Fadi', 'Good. Euros?'],
              ['Araxi', 'Short four million euros, to Thursday, within '
                        'six.'],
              ['Fadi', 'So nothing to do tonight.'],
              ['Araxi', 'Nothing in the market. Two things are open.'],
              ['Fadi', 'Name the first.'],
              ['Araxi', 'One confirmation still unmatched, with the Nahr '
                        'counterparty.'],
              ['Fadi', 'Theirs or ours?'],
              ['Araxi', 'Theirs, we believe. Their desk had gone home.'],
              ['Fadi', 'Write believe, then, and not confirmed.'],
              ['Araxi', 'Written. The second is the payment that missed the '
                        'cut-off.'],
              ['Fadi', 'Which goes tomorrow, and the branch has told the '
                       'customer.'],
              ['Araxi', 'The branch has told the customer. I have the time '
                        'they called.'],
              ['Fadi', 'Put the time in. It will be asked for.'],
              ['Araxi', 'Twenty to four.'],
              ['Fadi', 'Now the part people leave out. Who is going to '
                       'telephone at nine?'],
              ['Araxi', 'Homs, about the payment. Almost certainly before '
                        'nine.'],
              ['Fadi', 'Then it is the first line, not the fifth.'],
              ['Araxi', 'Even though it is not the largest thing on the '
                        'page?'],
              ['Fadi', 'It is the first thing that will happen. That is the '
                       'ranking.'],
              ['Araxi', 'Anything else at nine?'],
              ['Fadi', 'The limit report to the committee, which is mine, '
                       'not yours.'],
              ['Araxi', 'It still goes on the handover.'],
              ['Fadi', 'It goes on, with my name beside it. A note with no '
                       'names is a wish.'],
              ['Araxi', 'Then four lines and one name.'],
              ['Fadi', 'Read it back to me as you have written it.'],
              ['Araxi', 'Expect a call from Homs about yesterday’s '
                        'payment.'],
              ['Fadi', 'Go on.'],
              ['Araxi', 'Overnight long half a million dollars within a two '
                        'million limit.'],
              ['Fadi', 'And the euros, which nobody will ask about.'],
              ['Araxi', 'Short four million to Thursday, within six.'],
              ['Fadi', 'Open items?'],
              ['Araxi', 'One confirmation unmatched with Nahr, believed '
                        'theirs.'],
              ['Fadi', 'And?'],
              ['Araxi', 'One payment to the correspondent, going today, '
                        'customer told at twenty to four.'],
              ['Fadi', 'That is a handover. How long did it take to '
                       'write?'],
              ['Araxi', 'Four minutes, because the day was written as it '
                        'happened.'],
              ['Fadi', 'That is the whole trick. Nobody can reconstruct a '
                       'day at six o’clock.'],
              ['Araxi', 'I used to try.'],
              ['Fadi', 'Everybody tries once. Then they leave something '
                       'out and get telephoned about it.'],
              ['Araxi', 'One last question. Where does the note go?'],
              ['Fadi', 'On the desk and in the folder, and not only in the '
                       'folder.'],
              ['Araxi', 'Because the folder is not read at nine.'],
              ['Araxi', 'Then I will put it in both and initial it.'],
              ['Fadi', 'Initial it. A note nobody signed is a note '
                       'nobody wrote.'],
              ['Araxi', 'One last thing, and then I am going home.'],
              ['Fadi', 'Say it.'],
              ['Araxi', 'The euro position. Nobody will ask, you '
                        'said.'],
              ['Fadi', 'Nobody will ask tomorrow. Somebody will ask on '
                       'Thursday.'],
              ['Araxi', 'Which is why it goes on tonight and not on '
                        'Wednesday.'],
              ['Fadi', 'Which is why it goes on every night it is '
                       'open.'],
              ['Fadi', 'The folder is read in April, by somebody checking '
                       'whether we wrote it.']],
      pre=dict(rubric='Before you listen, answer from the second '
                      'recording.',
          how='Two sentences each, in pairs. Then listen and check.',
          items=['What four things would you want to find in a handover?',
                 'Why would the first line not be the largest number?']),
      **{'while': dict(kind='short',
          rubric='Listen, then answer in a few words, using the words of '
                 'the recording.',
          example='What is the overnight dollar position?  (long half a '
                  'million, within a two million limit)',
          pairs=[['What is the overnight dollar position?',
                  'long half a million dollars, within a two million '
                  'limit'],
                 ['What is the euro position, and until when?',
                  'short four million euros, to Thursday'],
                 ['Which word goes in about the unmatched confirmation?',
                  'believed, not confirmed'],
                 ['At what time was the customer told?',
                  'twenty to four'],
                 ['Which line comes first, and why?',
                  'the call from Homs, because it will happen first'],
                 ['Where does the note go?',
                  'on the desk and in the folder, not only the folder']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line of the '
                 'recording settles it.',
          example='Why is the limit report still on the note?  (with his '
                  'name beside it)',
          pairs=[['Why does the limit report go on the note at all?',
                  'so the next person knows it is owed, with a name beside '
                  'it'],
                 ['Why did the handover take only four minutes?',
                  'the day was written down as it happened'],
                 ['Why is the folder not enough?',
                  'the folder is read in April, not at nine tomorrow'],
                 ['What is the ranking on a handover?',
                  'what will happen first, not what is largest']])}),
],
read_intro='Three texts. The first is a maturity ladder with one line in '
           'the wrong column. The second is the one page that says who may '
           'raise which limit. The third explains why this book describes '
           'positions and never prices them.',
reading=[
 dict(title='A ladder with one line in the wrong place',
      genre='internal schedule',
      source='Barada Bank, treasury, maturity ladder at 11 March',
      source_tier='internal',
      point='A maturity ladder is only as good as its assumptions about '
            'rollovers, and the commonest error is a deposit put in the '
            'column where the bank hopes it will be.',
      fig=F.mini_table('THE LADDER, AS IT WAS SUBMITTED',
          ['Bucket', 'In', 'Out'],
          [['up to 7 days', '3.0', '4.2'],
           ['8 days to 1 month', '5.4', '2.1'],
           ['1 to 3 months', '6.0', '7.8'],
           ['3 to 6 months', '2.2', '1.4'],
           ['over 6 months', '1.1', '0.6']],
          highlight=[0]),
      fig_cap='Five buckets in millions. The first row is the only one that '
              'matters today, and it is the row with the error in it.',
      text=['A maturity ladder answers one question in five lines: in each '
            'period ahead, how much money comes in and how much has to go '
            'out. Everything else in treasury reporting is commentary on '
            'that table. The columns are simple, the arithmetic is simple, '
            'and the errors are almost never arithmetic.',
            'The ladder above was submitted on 11 March and approved by '
            'nobody, because the head of treasury read the first row and '
            'sent it back. In the first bucket, up to seven days, three '
            'million comes in and four point two million goes out. That is '
            'a gap of one point two million inside a week, which the bank '
            'can fund, but which the committee was not told to expect.',
            'The error is a single deposit of two million, placed in the '
            'one to three month bucket because the depositor has rolled it '
            'over on every maturity for three years. On 11 March it had '
            'four days left to run. A rollover that has happened eleven '
            'times is still an expectation and not a contract, and the '
            'ladder is a record of contracts. Moved to the first bucket, '
            'where it belongs, the gap in the first week becomes three '
            'point two million, which is a different conversation.',
            'This is the most ordinary mistake in liquidity reporting and '
            'it is never made dishonestly. The officer who built the ladder '
            'knew the depositor, knew the history, and would have been '
            'right eleven times out of eleven. The point of the first '
            'bucket is the twelfth time, which arrives without notice and '
            'usually in the same week as something else.',
            'There is a second habit in the table that is worth naming. '
            'The ladder shows what comes in and what goes out, and not '
            'what the bank hopes to replace. A funding gap in the first '
            'bucket is not an emergency; it is a number that has to be '
            'covered by something, and the something has to be named. '
            'Either there is a committed facility, or there is a pool of '
            'assets that can be sold, or there is a plan to raise deposits '
            'that somebody has actually costed. A gap with nothing named '
            'against it is a hope with a column heading.',
            'The discipline, then, is three rules and the first one does '
            'most of the work. Put every contract in the bucket its '
            'contract says, not the bucket its history suggests. Where an '
            'assumption is being made about a rollover, state it under the '
            'table in one line, with the amount and the depositor’s type. '
            'And beside every gap in the first two buckets, name what '
            'covers it and who has agreed to provide it.',
            'A ladder built on those three rules is often less comfortable '
            'than the one it replaces. That is the only evidence that it is '
            'working. A liquidity table that never shows a gap is not a '
            'bank with no mismatch; it is a bank whose reporting has been '
            'quietly tuned to the shape of its own optimism, and the '
            'tuning will not survive the first bad week.'],
      pre=dict(rubric='Before you read, answer from the warm-up.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What is the difference between a contract and an '
                 'expectation?',
                 'Where would you put a deposit that has rolled over '
                 'eleven times?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='A ladder is a record of ____________ .  →  contracts',
          pairs=[['The ladder is a record of ____________ .', 'contracts'],
                 ['On 11 March it had ____________ days left to run.',
                  'four'],
                 ['A gap with nothing named against it is a ____________ '
                  'with a column heading.', 'hope'],
                 ['The point of the first bucket is the ____________ '
                  'time.', 'twelfth'],
                 ['A ladder built on those three rules is often less '
                  '____________ .', 'comfortable'],
                 ['Put every contract in the bucket its contract '
                  '____________ .', 'says']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='What was wrong with the ladder?  (a deposit in the '
                  'wrong bucket)',
          pairs=[['What single line was in the wrong column?',
                  'a two million deposit with four days left to run'],
                 ['What does the gap in the first week become once it is '
                  'moved?', 'three point two million'],
                 ['What must be written under the table?',
                  'any assumption about a rollover, with its amount'],
                 ['Why is a table that never shows a gap suspect?',
                  'the reporting has been tuned to the bank’s own '
                  'optimism']])}),

 dict(title='Who may raise which limit', genre='policy page',
      source='Barada Bank, treasury limit framework, page 1 of 1',
      source_tier='internal',
      point='A limit framework is one page because it has to be read in a '
            'hurry, and its real content is the right-hand column: who may '
            'change the number.',
      fig=F.mini_table('ONE PAGE, FOUR COLUMNS',
          ['Limit', 'Set by', 'May be raised by'],
          [['intraday, by currency', 'the committee',
            'nobody, during the day'],
           ['overnight, by currency', 'the committee',
            'the committee, in writing'],
           ['branch dealing authority', 'the board',
            'the board'],
           ['stop on any single position', 'the committee',
            'nobody']],
          highlight=[0]),
      fig_cap='Four limits. Two of them cannot be raised by anybody at the '
              'moment they are hit, which is exactly the moment somebody '
              'will want to.',
      text=['A limit framework is one page. If it runs to four, nobody '
            'reads it on the morning they need it, and the morning they '
            'need it is the only morning it exists for. The page has four '
            'columns: the limit, its number, who set it, and who may raise '
            'it. The fourth column is the whole document.',
            'The intraday limit is the largest position the bank may hold '
            'at any moment during the working day. It is set by the credit '
            'and market risk committee and it may not be raised during the '
            'day by anybody, including the committee. This looks '
            'inflexible and is deliberate. A limit that can be raised at '
            'the moment it is reached is not a limit; it is a suggestion '
            'with a procedure attached. Where the limit is genuinely too '
            'low for the business the bank is now doing, the remedy is a '
            'paper to the committee and a new number from the following '
            'morning.',
            'The overnight limit is the position the bank may carry into '
            'the next working day. It is smaller than the intraday limit '
            'in every currency, for the obvious reason: overnight, nobody '
            'is watching and nothing can be squared. It may be raised by '
            'the committee, in writing, before the close of business. A '
            'telephone call is not writing, and a telephone call followed '
            'by an electronic message the next morning is not writing '
            'either.',
            'Branch dealing authorities belong to the board and not to the '
            'committee, and this is the one place where the page admits a '
            'design problem rather than solving it. Four branches each '
            'holding an authority may, between them and entirely within '
            'their own rules, put more through the centre in one morning '
            'than the central intraday limit allows. The page states the '
            'arithmetic and refers the reader to the standing instruction '
            'that requires branch deals above half a million to be '
            'telephoned to the desk before they are done.',
            'The stop is the level at which a position must be closed '
            'whatever anybody thinks about the market. It is not a limit on '
            'size; it is a limit on hope. Nobody may raise it, nobody may '
            'waive it for one afternoon, and the person who closes the '
            'position is not required to agree with the decision. Stops '
            'exist because they are written in the quiet and have to be '
            'obeyed in the noise, and the quiet is the only time anybody '
            'can think clearly about them.',
            'Two procedural lines close the page. Any breach of any limit '
            'on this page is reported the same day, in writing, whether or '
            'not it is still open when it is noticed, and whether or not it '
            'cost the bank anything. And any limit on this page that has '
            'not been reviewed for twelve months is treated as expired and '
            'referred back to the body that set it, which is the one '
            'sentence that keeps the page from becoming a historical '
            'document that everybody quotes and nobody owns.'],
      pre=dict(rubric='Before you read, answer from the first text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Who should be able to raise a limit at the moment it is '
                 'hit?',
                 'Why would an overnight limit be smaller than an intraday '
                 'one?']),
      **{'while': dict(kind='short',
          rubric='Read, then answer in a few words, using the words of the '
                 'text.',
          example='Who may raise the intraday limit during the day?  '
                  '(nobody)',
          pairs=[['Who may raise the intraday limit during the day?',
                  'nobody, including the committee'],
                 ['How may the overnight limit be raised?',
                  'by the committee, in writing, before the close of '
                  'business'],
                 ['Who owns the branch dealing authorities?',
                  'the board'],
                 ['What is a stop a limit on?', 'hope, not size'],
                 ['When is a breach reported?',
                  'the same day, in writing, whether or not it is still '
                  'open'],
                 ['What happens to a limit not reviewed for twelve '
                  'months?',
                  'it is treated as expired and referred back']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why can a limit not be raised when it is reached?  (it '
                  'would not be a limit)',
          pairs=[['Why may a limit not be raised at the moment it is '
                  'reached?',
                  'a limit that can be raised then is only a suggestion'],
                 ['Why is a telephone call not enough for the overnight '
                  'limit?',
                  'the framework requires writing before the close of '
                  'business'],
                 ['What design problem does the page admit?',
                  'four branch authorities can exceed the central '
                  'intraday limit'],
                 ['Why is the twelve-month line there?',
                  'so the page does not become a document nobody owns']])}),

 dict(title='Why this book describes a position and never prices one',
      genre='argued explanation',
      source='English for Syrian Banking Professionals, author’s note to '
             'Unit 4',
      source_tier='series',
      point='Language work and market judgement are two different trainings, '
            'and mixing them teaches a learner to sound expert about '
            'something this book cannot responsibly teach.',
      fig=F.contrast('WHAT THIS UNIT TEACHES, AND WHAT IT DOES NOT',
          'taught here', ['how much, which way, by when',
                          'the position against its limit',
                          'reporting a breach in four sentences',
                          'handing over a day in writing'],
          'not taught here', ['whether to be long or short',
                              'where a rate is going',
                              'how to price a deal',
                              'when to take a risk'],
          'four things any desk can check you on',
          'four things no language book should pretend to teach'),
      fig_cap='The left column is language and record. The right column is '
              'judgement, capital and somebody else’s licence.',
      text=['Every unit in this book was written against one test: could a '
            'learner be harmed by learning it? For most of the book the '
            'answer is plainly no. A learner who can write a clear '
            'termination letter, declare an interest, or minute a dissent '
            'is better at their work and safer in it. Unit 4 is the one '
            'place where the test had to be applied with some care.',
            'Treasury language is attractive to teach. It is dense, it is '
            'specific, and it sounds like the inside of the profession. It '
            'is also the language of decisions that move real money, taken '
            'under limits set by a committee that answers to a board that '
            'answers to a supervisor. A textbook that drifts from how a '
            'position is reported into how a position should be taken has '
            'crossed from language training into market judgement, and it '
            'has done so without any of the things that would make that '
            'responsible: a licence, a capital position, a risk framework '
            'and a named person who carries the loss.',
            'So the unit was built around a line. On one side of it sits '
            'everything to do with describing, reporting, escalating and '
            'handing over, which is language, and which can be taught, '
            'practised and corrected in a classroom. On the other side '
            'sits everything to do with whether the position should be '
            'held at all, which is not language, and which belongs to the '
            'bank’s own training, its own limits and its own people.',
            'That line explains some choices a reader may notice. Every '
            'figure in this unit is round and every currency pair is '
            'ordinary, because the figures are there to be put into '
            'sentences and not to be reasoned about. No recording has '
            'anybody expressing a view about a rate. The cases turn on '
            'whether something was reported, by whom, in what words and by '
            'when, and never on whether the dealer was right. The one '
            'moment somebody is praised, in the second recording, it is '
            'for the sentence their authority and our limit do not talk to '
            'each other, which is a sentence about a framework and not '
            'about a market.',
            'There is a pedagogical gain in this restraint, and it is '
            'larger than the loss. A learner who can say long two million '
            'dollars, overnight, against a five million intraday limit has '
            'acquired something immediately useful and permanently true, '
            'and can say it on any desk, in any currency, in any year. A '
            'learner who has absorbed a book’s opinions about rates has '
            'acquired something that was out of date before the book was '
            'printed, and has learned to say it with the confidence that '
            'textbooks lend.',
            'The same line runs through the whole series, and it is worth '
            'stating plainly once. This book teaches the language in which '
            'bankers tell each other what is true, ask each other for '
            'things, and record what they decided. It does not teach '
            'banking. Where a unit touches something that is properly a '
            'matter of professional judgement, it says so, keeps to the '
            'language, and leaves the judgement with the institution and '
            'the people it has trained and authorised to exercise it.'],
      pre=dict(rubric='Before you read, answer from the second text.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What could a learner be harmed by learning?',
                 'Which parts of treasury work are language, and which are '
                 'not?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='It does not teach ____________ .  →  banking',
          pairs=[['This book does not teach ____________ .', 'banking'],
                 ['Every unit was written against one ____________ .',
                  'test'],
                 ['Treasury language is ____________ to teach.',
                  'attractive'],
                 ['The figures are there to be put into ____________ .',
                  'sentences'],
                 ['Their authority and our limit do not ____________ to '
                  'each other.', 'talk'],
                 ['A learner who has absorbed a book’s opinions about '
                  'rates has learned to say them with ____________ .',
                  'confidence']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that paragraph '
                 'settles it.',
          example='Why are the figures round?  (to be put into sentences)',
          pairs=[['Why is every figure in the unit round?',
                  'the figures exist to be put into sentences, not '
                  'reasoned about'],
                 ['What do the cases turn on?',
                  'whether something was reported, by whom, in what words '
                  'and by when'],
                 ['Which sentence is praised in the second recording, and '
                  'why?',
                  'their authority and our limit do not talk to each '
                  'other, because it is about a framework'],
                 ['What is left with the institution?',
                  'the judgement, and the people it has trained and '
                  'authorised']])}),
],
speaking=[
 dict(title='Four parts, out loud, until it is automatic',
      genre='desk exchange',
      point='A position report in four parts, said in the same order every '
            'time, so that the order survives an afternoon when nothing '
            'else does.',
      rubric='In pairs. One of you reads a situation card; the other turns '
             'it into one sentence with all four parts. Twelve cards, six '
             'each, then swap.',
      how='Say it once, at speed. If a part is missing, your partner says '
          'only the name of the missing part and you say the whole '
          'sentence again.',
      prompts=['dollars, two million, long, carried to tomorrow, limit '
               'five',
               'euros, four million, short, until Thursday, limit six',
               'dollars, six million, long, now, limit five',
               'dollars, nil, now, after squaring at twenty past',
               'euros, one million, long, by the close, limit six',
               'dollars, half a million, long, overnight, limit two'],
      model=[['Fadi', 'Dollars. Two long. Tomorrow. Limit five.'],
             ['Araxi', 'Long two million dollars, overnight, against a '
                       'five million intraday limit.'],
             ['Fadi', 'Euros. Four short. Thursday. Six.'],
             ['Araxi', 'Short four million euros, to Thursday, within a six '
                       'million limit.'],
             ['Fadi', 'Dollars. Six long. Now. Five.'],
             ['Araxi', 'Long six million dollars, now, against a five '
                       'million intraday limit, which is a breach.'],
             ['Fadi', 'You added something.'],
             ['Araxi', 'The fourth part makes you add it. That is what it '
                       'is for.']],
      fig=F.icon_cards('FOUR PARTS, ONE ORDER',
          [('how much', 'balance'), ('which way', 'signcard'),
           ('by when', 'clock'), ('against which limit', 'notepair')],
          cols=4,
          note='Point at the four cards as you say them. In three days you '
               'will not need the cards.'),
      fig_cap='Four cards, one order. The fourth card is the one that makes '
              'the sentence a report.',
      ask='Which part did your partner have to name most often?',
      checklist=['I gave the size with its currency, once.',
                 'I said long or short, and never up or down.',
                 'I fixed the time as a point, not a feeling.',
                 'I put the limit beside the position in the same '
                 'sentence.',
                 'I said the word breach when the position was above the '
                 'limit.']),

 dict(title='Reporting a breach to somebody senior',
      genre='escalation role-play',
      point='Four sentences of fact before any explanation, said to '
            'somebody who outranks you and is not pleased.',
      rubric='In pairs. One reports a breach from a card; the other is the '
             'head of internal audit, who asks only the four questions and '
             'does not help. Then the reporter gives the reason and the fix.',
      how='Three minutes each. The audit partner may say only: by how '
          'much, for how long, closed how, and why did you not know '
          'earlier. Nothing else.',
      prompts=['the intraday dollar limit, exceeded at eleven, by one '
               'million, for twenty minutes',
               'the overnight euro limit, exceeded at the close, by half a '
               'million, carried to the morning',
               'a stop not acted on until the following morning',
               'a payment that missed a cut-off, with the customer told the '
               'next day'],
      model=[['Fadi', 'I am reporting a breach of the overnight euro '
                      'limit.'],
             ['Ghassan', 'By how much?'],
             ['Fadi', 'By half a million. The limit is six and we carried '
                      'six and a half.'],
             ['Ghassan', 'For how long?'],
             ['Fadi', 'Overnight, and squared at nine this morning.'],
             ['Ghassan', 'Why did you not know earlier?'],
             ['Fadi', 'A late branch deal arrived after the close report '
                      'had run.'],
             ['Ghassan', 'Now give me the reason and the fix, and take as '
                         'long as you need.']],
      fig=F.step_sequence('THREE MINUTES, IN ORDER',
          ['name the limit and the time',
           'give the amount, in money',
           'give the duration, from when to when',
           'say how and when it was closed',
           'answer why it was not known earlier, without defending it',
           'give the reason, at whatever length it takes',
           'say what has already been changed, and from when'],
          stop_points=[4],
          note='Up to the fourth step, nothing you say is arguable. After '
               'it, everything is, which is why it comes after.'),
      fig_cap='Seven steps and one stop point. Everybody who reverses the '
              'order is heard as defending something.',
      ask='Say in your own words what changes when the reason comes fifth '
          'instead of first.',
      checklist=['I named the limit and the time first.',
                 'I gave the amount in money, not as a proportion.',
                 'I gave the duration with both ends of it.',
                 'I said how and when it was closed.',
                 'I answered why I did not know earlier without '
                 'defending myself.']),

 dict(title='Handing over a day in four sentences',
      genre='handover drill',
      point='A handover ranked by what will happen first, not by what is '
            'largest, and read back out loud before it is left on the desk.',
      rubric='In threes. One hands over, one receives and may ask three '
             'questions only, one holds the card from the third recording '
             'and marks which of the five lines were missing.',
      how='Four minutes to write, one minute to say. Then the receiver '
          'reads it back and says what they would be asked about at nine '
          'tomorrow.',
      prompts=['the overnight position, in four parts, in every currency '
               'you ran',
               'the open items, with whose they are believed to be',
               'what has already been promised to whom, and at what time',
               'who will telephone in the morning, and about what'],
      model=[['Araxi', 'Expect a call from Homs before nine, about '
                       'yesterday’s payment.'],
             ['Fadi', 'Why is that the first line?'],
             ['Araxi', 'Because it is the first thing that will happen.'],
             ['Fadi', 'Go on.'],
             ['Araxi', 'Overnight long half a million dollars, within a two '
                       'million limit. Short four million euros to '
                       'Thursday, within six.'],
             ['Fadi', 'Open items?'],
             ['Araxi', 'One confirmation unmatched with Nahr, believed '
                       'theirs. One payment going today, customer told at '
                       'twenty to four.'],
             ['Fadi', 'That is four sentences and I know what my morning '
                      'is.']],
      fig=F.mini_table('RANKED TWO WAYS',
          ['By size, as people write it', 'By time, as it should be'],
          [['the four million euro position', 'the call from Homs at nine'],
           ['the two payments', 'the unmatched confirmation'],
           ['the unmatched confirmation', 'the overnight position'],
           ['the call from Homs at nine', 'the euro position nobody will '
                                          'ask about']],
          highlight=[0]),
      fig_cap='The same four items in two orders. One of them tells the '
              'next person what their first ten minutes look like.',
      ask='In your own practice, what is the first thing you are asked '
          'about in the morning?',
      checklist=['The first line is what will happen first.',
                 'The position is given in four parts, in each currency.',
                 'Each open item says whose it is believed to be.',
                 'Anything already promised has a time against it.',
                 'I read the note back out loud before leaving it.']),
],
writing=[
 dict(title='The breach report, the same day',
      genre='internal memorandum',
      point='Six short paragraphs: what, how much, how long, how closed, '
            'why, and what has changed. In that order, and dated today.',
      rubric='Write the breach report for the first recording in Unit 4: '
             'the intraday dollar limit, exceeded at eleven by one '
             'million, closed at twenty past.',
      how='One page. Numbered paragraphs. No sentence before paragraph 5 '
          'contains a reason, and paragraph 6 has a date in it.',
      prompts=['what was exceeded, and at what time',
               'by how much, in money',
               'for how long, with both ends of the period',
               'how and when it was closed',
               'why it happened, at whatever length is needed',
               'what has been changed, and from when'],
      scaffold=['1  The ____________ limit of ____________ was exceeded at '
                '____________ .',
                '2  The excess was ____________ . The position reached '
                '____________ .',
                '3  The breach ran from ____________ to ____________ .',
                '4  It was closed by ____________ at ____________ .',
                '5  The cause was ____________ .',
                '6  With effect from ____________ , ____________ .'],
      model=['1  The intraday dollar limit of five million was exceeded at '
             '11.00 on 11 March.',
             '2  The excess was one million dollars. The position reached '
             'six million.',
             '3  The breach ran from 11.00 to 11.20.',
             '4  It was closed by selling one million dollars in the '
             'market at 11.20.',
             '5  The cause was a branch deal of one million dollars, done '
             'within the branch’s own authority and not notified to the '
             'desk before execution. The branch authorities and the '
             'central intraday limit are set by different bodies and are '
             'not reconciled: the four branch authorities together permit '
             'eight million against a central limit of five.',
             '6  With effect from the morning of 11 March, branch deals '
             'above half a million are telephoned to the desk before '
             'execution. A paper on the arithmetic at paragraph 5 goes to '
             'the committee on 25 March.'],
      fig=F.contrast('THE SAME REPORT, TWO ORDERS',
          'fact first', ['the limit and the time',
                         'the amount, in money',
                         'the period, both ends',
                         'then the reason, at length'],
          'reason first', ['a branch deal arrived late',
                           'nobody could have known',
                           'the cost was negligible',
                           'the limit was briefly exceeded'],
          'read as a report',
          'read as a defence with a number in it'),
      fig_cap='Identical facts, two orders. Only one of them is read by a '
              'supervisor as a bank that reports its own breaches.',
      checklist=['Paragraphs 1 to 4 contain no reason of any kind.',
                 'The amount is in money, not as a proportion of the '
                 'limit.',
                 'Both ends of the period are given.',
                 'Paragraph 5 names the design problem, not a person.',
                 'Paragraph 6 has a date, and a date for the paper that '
                 'follows.']),

 dict(title='Asking for a limit to be raised',
      genre='committee paper',
      point='A limit increase is asked for with the business that justifies '
            'it, the breaches it would have prevented, and the control that '
            'comes with it.',
      rubric='Write the half-page request to the committee for the intraday '
             'dollar limit to be raised from five million to eight.',
      how='Four paragraphs and a recommendation in the words of Unit 3. '
          'Every number has a period attached. Do not mention the '
          'breach in paragraph 1.',
      prompts=['what the business now is, with a period attached',
               'what the current limit does to it, with evidence',
               'what the new number is, and how it was arrived at',
               'what control comes with the increase',
               'the recommendation, in the words the resolution will use'],
      scaffold=['1  Dollar business through the desk averaged ____________ '
                'a day over ____________ .',
                '2  The intraday limit of ____________ was reached on '
                '____________ days in that period, and exceeded on '
                '____________ .',
                '3  A limit of ____________ covers ____________ of those '
                'days with ____________ to spare.',
                '4  With the increase, ____________ .',
                '5  It is recommended that ____________ .'],
      model=['1  Dollar business through the desk averaged four point one '
             'million a day over the six months to 28 February, against '
             'two point six million in the same period a year earlier.',
             '2  The intraday limit of five million was reached on '
             'nineteen days in that period and exceeded on two. On both '
             'occasions the excess arose from branch business that was '
             'within the branch’s own authority.',
             '3  A limit of eight million covers every day in the period '
             'with one and a half million to spare, and equals the sum of '
             'the four branch authorities, which is the figure the desk '
             'must in practice be able to absorb.',
             '4  With the increase, the desk will report the position '
             'every fifteen minutes rather than hourly, at a cost set out '
             'at annex 1, and any branch deal above half a million will '
             'continue to be telephoned to the desk before execution.',
             '5  It is recommended that the intraday dollar limit be '
             'raised from five million to eight million with effect from 1 '
             'April, subject to the reporting change at paragraph 4.'],
      fig=F.mini_table('WHAT THE COMMITTEE WILL ASK',
          ['The question', 'Which paragraph answers it'],
          [['has the business really grown?', 'paragraph 1, with a '
                                              'comparison'],
           ['is the limit actually binding?', 'paragraph 2, with the '
                                              'count of days'],
           ['why that number and not any other?',
            'paragraph 3, with the arithmetic'],
           ['what do we get in return?', 'paragraph 4, with the control'],
           ['what exactly are we voting on?', 'paragraph 5, word for '
                                              'word']],
          highlight=[2]),
      fig_cap='Five questions, five paragraphs. A request that answers four '
              'of them comes back for the fifth.',
      checklist=['Every figure has a period attached to it.',
                 'The count of days the limit was reached is given.',
                 'The new number is derived, not asserted.',
                 'Something is offered in return for the increase.',
                 'The recommendation uses it is recommended that, with no '
                 '-s.']),

 dict(title='The handover note', genre='handover note',
      point='Five lines, ranked by what happens first, with a name against '
            'anything owed and the word believed wherever something is not '
            'confirmed.',
      rubric='Write the handover note for the end of a day of your own: a '
             'position in two currencies, two open items, one thing '
             'already promised, and one call you expect in the morning.',
      how='Five lines, in the order of the card in the third recording. '
          'Nothing about how the day felt. Then exchange and mark each '
          'other against the checklist.',
      prompts=['what will happen first tomorrow, and who will do it',
               'the overnight position, in four parts, in each currency',
               'each open item, with whose it is believed to be',
               'what has been promised, to whom, at what time',
               'anything owed by you, with your name against it'],
      scaffold=['Expect ____________ at ____________ , about ____________ '
                '.',
                'Overnight: ____________ .',
                'Open: ____________ , believed ____________ .',
                'Promised: ____________ told at ____________ .',
                'Owed by me: ____________ , by ____________ .'],
      model=['Expect a call from the Homs branch before nine, about '
             'yesterday’s payment.',
             'Overnight: long half a million dollars, within a two million '
             'limit; short four million euros to Thursday, within six.',
             'Open: one confirmation unmatched with the Nahr '
             'counterparty, believed theirs, their desk had closed.',
             'Promised: the branch told the customer at 15.40 that the '
             'payment goes today.',
             'Owed by me: the monthly limit report to the committee, by '
             'nine tomorrow. F.K.'],
      fig=F.form_annotated('FIVE LINES, AND WHAT EACH ONE PREVENTS',
          'Handover · end of day',
          [('Expect …', 'a call from Homs before nine'),
           ('Overnight …', 'long 0.5m USD within 2m; short 4m EUR to Thu'),
           ('Open …', 'one confirmation, believed theirs'),
           ('Promised …', 'customer told at 15.40'),
           ('Owed by me …', 'limit report, by nine, F.K.')],
          callouts=[(0, 'prevents being surprised in the first ten '
                        'minutes'),
                    (1, 'prevents having to reconstruct the position'),
                    (2, 'prevents a second person telephoning the same '
                        'desk'),
                    (3, 'prevents the same news being given twice, '
                        'differently'),
                    (4, 'prevents a report nobody knows is late')],
          note='Five lines, five things that otherwise happen between nine '
               'and ten in the morning.'),
      fig_cap='Each line exists because somebody once left it out and spent '
              'the morning on the telephone.',
      checklist=['The first line is what will happen first.',
                 'The position is in four parts, in every currency I ran.',
                 'Every unconfirmed thing carries the word believed.',
                 'Anything promised has a time against it.',
                 'Anything owed by me carries my initials.']),
],
cases_intro='Three situations from one treasury’s quarter. Work in threes: '
            'two argue it out and one holds the limit framework from the '
            'second reading and reads out, each time it is reached, who may '
            'raise the number. Twelve minutes each for the first two, '
            'eighteen for the third.',
cases=[
 dict(title='Closed before anybody noticed', tier='B',
      who=['Fadi Khadra', 'Araxi Boghossian'],
      point='A breach is reported because it happened, and the argument for '
            'not reporting a closed one is always the same argument, which '
            'is why the framework answers it in advance.',
      situation=['Running the hourly position report on Thursday morning '
                 'you find that the intraday dollar limit was exceeded on '
                 'Tuesday, by three hundred thousand, for about fifty '
                 'minutes. It was squared the same afternoon in the '
                 'ordinary course of business. Nobody noticed at the time '
                 'and nothing was lost.',
                 'The head of treasury is away until Monday. Your '
                 'colleague argues that a breach closed two days ago, '
                 'costing nothing, found by the bank’s own report, is best '
                 'written into the monthly limit paper with the others, '
                 'where the committee will see it in context. The '
                 'inspection that begins next month will read both the '
                 'monthly paper and the breach log.'],
      facts=['The limit was exceeded on Tuesday, by three hundred '
             'thousand.',
             'It lasted about fifty minutes and was squared the same day.',
             'The head of treasury is back on Monday.',
             'An inspection begins next month.'],
      question='What do you write today, and who do you send it to?',
      questions=['Write the first two sentences of what you send today.',
                 'Say in your own words what the framework is protecting by '
                 'requiring a closed breach to be reported.',
                 'Set out what the monthly paper should say about this '
                 'breach, given that it has already been reported '
                 'separately.'],
      how='In threes. Twelve minutes. One argues for the monthly paper, one '
          'for today, and one holds the limit framework and reads out the '
          'two procedural lines whenever either side reaches them.',
      ask='Say the first sentence of today’s note out loud.',
      words=['the intraday limit', 'the position', 'the breach of limit',
             'to square a position'],
      language=[['Reporting it without dramatising it',
                 ['The intraday dollar limit was exceeded on Tuesday, by '
                  'three hundred thousand, for fifty minutes.',
                  'It was squared the same afternoon and the position was '
                  'within limit at the close.']],
                ['Saying why it is going in today',
                 ['The framework requires same-day reporting whether or '
                  'not the breach is still open.',
                  'It was found today, so today is the day it is '
                  'reported.']],
                ['Keeping the monthly paper honest too',
                 ['This breach appears in the monthly paper as well, with '
                  'the date it was reported.',
                  'The paper adds the thing the note cannot: that it is '
                  'the third of its kind this quarter.']]]),

 dict(title='The mismatch the branch made', tier='B',
      who=['Fadi Khadra', 'Mazen Dib'],
      point='A branch that funds a long loan with short deposits has not '
            'broken a rule; it has moved a risk to the centre, and the only '
            'useful conversation is about who carries it and what it costs.',
      situation=['A branch has booked a five-year loan to a good customer '
                 'and funded it, in substance, with three-month deposits '
                 'from two local families. Every piece of it was within the '
                 'branch’s authority and the loan was properly approved. '
                 'The regional manager is pleased, and the customer is one '
                 'the bank wants.',
                 'The mismatch now sits on the central maturity ladder, in '
                 'the one to three month bucket, where it makes the first '
                 'two buckets look worse than the committee was told to '
                 'expect. The branch assumes the deposits will roll; they '
                 'have rolled four times. The regional manager points out, '
                 'reasonably, that this is what a bank does, and that the '
                 'centre exists to manage exactly this.'],
      facts=['The loan runs five years and was properly approved.',
             'The funding is three-month money from two depositors.',
             'The deposits have rolled four times.',
             'The mismatch appears on the central ladder, not the '
             'branch’s.'],
      question='What do you say to the regional manager, and what goes to '
               'the committee?',
      questions=['Write the one sentence that states the mismatch in the '
                 'four parts.',
                 'Say in your own words what the branch has actually done, '
                 'without using the word mistake.',
                 'Set out what you want changed for the next loan of this '
                 'kind, and what you are not asking for.'],
      how='In threes. Twelve minutes. One is treasury, one the regional '
          'manager, one holds the ladder from the first reading and moves '
          'the deposits between buckets as the argument requires.',
      ask='Name the thing you are not asking the branch to do.',
      words=['the mismatch', 'the maturity ladder', 'the overnight',
             'the position'],
      language=[['Stating it as a number, not a complaint',
                 ['Five-year money out against three-month money in, two '
                  'million, in the one to three month bucket.',
                  'The first two buckets are two million worse than the '
                  'committee was told to expect.']],
                ['Separating the risk from the fault',
                 ['Nothing the branch did was outside its authority.',
                  'The risk did not disappear; it moved to a ladder the '
                  'branch does not see.']],
                ['Asking for the small thing, not the large one',
                 ['I am not asking you to decline loans of this kind.',
                  'I am asking to be told the funding shape before the '
                  'loan is booked, not after.']]]),

 dict(title='One holiday, two countries', tier='C',
      who=['Araxi Boghossian', 'Delal Osman'],
      point='When a cut-off falls on a holiday at one end and not the '
            'other, nobody has done anything wrong and the money still '
            'does not move, so the only question is who is told what, and '
            'when.',
      situation=['A customer must pay a supplier abroad on Wednesday. '
                 'Monday is a holiday here and a working day there; '
                 'Thursday is a holiday there and a working day here. The '
                 'correspondent’s cut-off is half past two local time, '
                 'which is after your close on Monday and before your open '
                 'on Thursday.',
                 'The payment was instructed on Friday afternoon. The '
                 'branch told the customer it would go on Monday. Nobody '
                 'checked the two holiday calendars against each other, '
                 'and the first person to notice is you, at nine on '
                 'Monday morning, when the branch is closed. The supplier '
                 'has a contract that allows it to cancel the order if '
                 'payment is not received by Wednesday.'],
      facts=['The payment must reach the supplier by Wednesday.',
             'Monday is a holiday here, Thursday there.',
             'The cut-off is half past two local time.',
             'The branch is closed today and told the customer Monday.'],
      question='What do you do today, and what is written down by the end '
               'of it?',
      questions=['Set out the order in which you do things today, with the '
                 'reason for the order.',
                 'Say in your own words whose mistake this is, and whether '
                 'that matters today.',
                 'Write the two sentences that go to the branch for '
                 'Tuesday morning, and the one line that goes into the '
                 'handover tonight.'],
      how='In threes. Eighteen minutes. One is operations, one the '
          'relationship officer reached at home, one holds both holiday '
          'calendars and the cut-off and rules on whether each proposal is '
          'possible at all. The calendar holder decides at the end and says '
          'why.',
      ask='Name the one thing that must not wait until the branch opens.',
      words=['the cut-off', 'the day count', 'the position',
             'to square a position'],
      language=[['Establishing what is still possible',
                 ['Today is a holiday here and a working day there.',
                  'The cut-off is half past two their time, which is '
                  'before anybody here can authorise it.']],
                ['Reaching the customer without the branch',
                 ['The relationship officer has the customer’s number and '
                  'I do not.',
                  'The customer is told today that it goes Tuesday, not '
                  'told on Tuesday that it did not go Monday.']],
                ['Writing the calendar problem down once, properly',
                 ['Two holiday calendars and one cut-off were not checked '
                  'against each other.',
                  'A standing instruction now requires both calendars to '
                  'be checked when a payment crosses a holiday either '
                  'side.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'breach reported in three minutes and the handover written in '
             'four are what this unit is for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the nearest other term '
             'would have been wrong.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='The clock that belongs to somebody else is the ____________ '
              '.  →  cut-off',
      bank=['the position', 'the intraday limit', 'the overnight',
            'the maturity ladder', 'the mismatch', 'to square a position',
            'the cut-off', 'the day count'],
      bank_head='The eight terms',
      pics=['balance', 'signcard', 'clock', 'notepair'],
      pairs=[['What you say in four parts, or not at all, is the '
              '____________ .', 'position'],
             ['The number that is tested every minute between nine and the '
              'close is the ____________ .', 'intraday limit'],
             ['The number the board cares about, because nobody is '
              'watching it, is the ____________ .', 'overnight'],
             ['The page that shows the next six months in columns is the '
              '____________ .', 'maturity ladder'],
             ['What every bank runs, and only some banks have approved, is '
              'a ____________ .', 'mismatch'],
             ['To deal the other way until there is nothing left to '
              'explain is to ____________ .', 'square a position'],
             ['A fact about somebody else’s systems, which does not move '
              'because today is difficult, is the ____________ .',
              'cut-off'],
             ['The reason two people with the same figures reach two '
              'answers is the ____________ .', 'day count']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the position', 'balance'), ('the intraday limit', 'signcard'),
           ('the overnight', 'clock'), ('the maturity ladder', 'openform'),
           ('the mismatch', 'notepair'), ('to square a position', 'tick'),
           ('the cut-off', 'door'), ('the day count', 'desk')], cols=4,
          note='Cover the words and say them from the pictures, with the '
               'article.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase.'),

 dict(title='Four reports, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one '
             'that could be written into a blotter unchanged, and say which '
             'part the other one is missing.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) Dollars are fine today.   b) Long two million dollars, '
              'overnight, limit five.  →  b',
      bank=['can be written down as it stands', 'is missing a part'],
      bank_head='Which one',
      pics=['balance', 'clock', 'signcard', 'notepair'],
      pairs=[['a) Dollars are fine today.   b) Long two million dollars, '
              'overnight, against a five million limit.', 'b'],
             ['a) Short four million euros, to Thursday, within six.   b) '
              'The euro book is a little heavy.', 'a'],
             ['a) It will be sorted out before the end of the day.   b) '
              'Square by the cut-off at half past two.', 'b'],
             ['a) We went over the limit for a bit this morning.   b) The '
              'limit was exceeded by one million, from eleven to twenty '
              'past.', 'b']],
      fig=F.contrast('WRITABLE, AND NOT WRITABLE',
          'writable', ['long two million dollars, overnight, limit five',
                       'short four million euros, to Thursday, within six',
                       'square by the cut-off at half past two',
                       'exceeded by one million, eleven to twenty past'],
          'not writable', ['dollars are fine today',
                           'the euro book is a little heavy',
                           'it will be sorted out before the end of the '
                           'day',
                           'we went over for a bit this morning'],
          'four sentences that go straight into the record',
          'four sentences that need the one person who knows'),
      fig_cap='Eight ways of saying four things. Four of them survive the '
              'person who said them going home.'),

 dict(title='Which bucket, and why?', skill='reading', kind='match',
      rubric='Match each item with the bucket its contract puts it in, and '
             'say what assumption would have put it somewhere else.',
      how='Work from the first reading. Say the whole sentence.',
      bank=['up to 7 days', '1 to 3 months', '3 to 6 months',
            'over 6 months'],
      bank_head='The bucket',
      pics=['openform', 'clock', 'notepair', 'desk'],
      example='a two million deposit with four days left  —  up to 7 days',
      pairs=[['a two million deposit with four days left to run',
              'up to 7 days'],
             ['a three-month deposit taken yesterday', '1 to 3 months'],
             ['a loan repayable in a single sum in five months',
              '3 to 6 months'],
             ['a five-year loan with no repayment before year two',
              'over 6 months'],
             ['a deposit that has rolled eleven times, four days to run',
              'up to 7 days'],
             ['a committed facility the bank may draw within ten weeks',
              '1 to 3 months']],
      fig=F.mini_table('CONTRACT, OR HISTORY?',
          ['What the contract says', 'What the history suggests'],
          [['four days to run', 'it will roll, as it has eleven times'],
           ['repayable in five months', 'they always ask to extend'],
           ['three-month deposit', 'this family never moves its money'],
           ['drawable within ten weeks', 'we have never drawn it']],
          highlight=[0]),
      fig_cap='The left column goes in the ladder. The right column goes '
              'under it, in one line, as an assumption.'),

 dict(title='Four sentences, four parts', skill='grammar', kind='short',
      rubric='Turn each set of notes into one sentence with all four parts, '
             'and say which part you had to supply yourself.',
      how='One sentence each. Keep the order: how much, which way, by when, '
          'against which limit.',
      example='USD / 2m / long / tomorrow / limit 5  →  Long two million '
              'dollars, overnight, against a five million limit.',
      bank=['how much', 'which way', 'by when', 'against which limit'],
      bank_head='The four parts',
      pics=['balance', 'signcard', 'clock', 'notepair'],
      pairs=[['EUR / 1m / long / by the close / limit 6',
              'Long one million euros, by the close, within a six million '
              'limit'],
             ['USD / 6m / long / now / limit 5',
              'Long six million dollars, now, against a five million '
              'intraday limit, which is a breach'],
             ['USD / nil / after squaring at 11.20',
              'Square in dollars, as of twenty past eleven, within the '
              'limit'],
             ['EUR / 4m / short / to Thursday / limit 6',
              'Short four million euros, to Thursday, within a six million '
              'limit']],
      fig=F.grammar_mnemonic('WITH THE FOURTH PART, AND WITHOUT',
          [('Long six million dollars, now.', 'three parts',
            'true, and nobody knows whether to act', 'cross'),
           ('Long six million dollars, now, against a five million limit.',
            'four parts', 'the word breach is now unavoidable', 'tick'),
           ('We are a bit over this morning.', 'no parts at all',
            'a feeling with a time of day attached', 'cross'),
           ('Exceeded by one million, from eleven to twenty past.',
            'amount and period', 'a fact a supervisor can check', 'tick')],
          note='Two pairs. In each pair the difference is one clause, and '
               'the clause is the limit.'),
      fig_cap='Four sentences. The two that work can be read by somebody '
              'who was not in the building.'),

 dict(title='Three minutes, reporting a breach', skill='speaking',
      rubric='In pairs, report the breach from the second case to a partner '
             'playing internal audit. Four sentences of fact, then the '
             'reason, then what has changed.',
      how='Three minutes, timed. Your partner may ask only the four '
          'questions. If you give a reason before the fourth sentence, they '
          'stop you and you start again. Swap.',
      model=[['Araxi', 'I am reporting a breach of the intraday dollar '
                       'limit.'],
             ['Fadi', 'By how much?'],
             ['Araxi', 'By three hundred thousand. The position reached '
                       'five point three.'],
             ['Fadi', 'For how long?'],
             ['Araxi', 'Fifty minutes, on Tuesday, from ten past two to '
                       'three.'],
             ['Fadi', 'Closed how?'],
             ['Araxi', 'Squared in the ordinary course the same afternoon.'],
             ['Fadi', 'And why am I hearing about Tuesday on Thursday?']],
      fig=F.step_sequence('THE FOUR SENTENCES, THEN THE REST',
          ['what was exceeded, and when',
           'by how much, in money',
           'for how long, both ends',
           'how and when it was closed',
           'why it happened',
           'why it was not known sooner',
           'what has changed, and from when'],
          stop_points=[4],
          note='Your partner is not being difficult. Everything after the '
               'stop point is heard differently for coming after it.'),
      fig_cap='Seven steps, one stop point. Most people reverse two of '
              'them under pressure.',
      checklist=['My first four sentences contained no reason.',
                 'The amount was in money.',
                 'Both ends of the period were given.',
                 'I said how and when it was closed.',
                 'I answered the late discovery without defending '
                 'myself.']),

 dict(title='The handover, in four minutes', skill='writing',
      rubric='Write tonight’s handover note for a day of your own: five '
             'lines, ranked by what happens first, with a name against '
             'anything owed.',
      how='Four minutes. Five lines, no more. Then exchange, and mark each '
          'other against the checklist by reading the note as though it '
          'were nine in the morning.',
      model=['Expect the Nahr counterparty’s operations desk at nine, '
             'about two confirmations from Tuesday.',
             'Overnight: square in dollars; long one million euros, '
             'within a six million limit.',
             'Open: a margin call answered at 14.10, acknowledgement not '
             'yet received, believed theirs.',
             'Promised: Aleppo branch told at 16.20 that the rollover is '
             'agreed for three months.',
             'Owed by me: the ladder for the committee pack, by Thursday '
             'noon. A.B.'],
      fig=F.mini_table('READ IT AT NINE TOMORROW',
          ['The line', 'What the reader does with it'],
          [['expect a call', 'answers the telephone already knowing'],
           ['overnight, in four parts',
            'knows whether anything must be done now'],
           ['open, believed theirs',
            'telephones one desk, not three'],
           ['promised, with a time',
            'does not give the same news differently'],
           ['owed by me, with initials', 'knows who is late, and who is '
                                         'not']],
          highlight=[0]),
      fig_cap='Five lines, five things the reader does before half past '
              'nine.',
      checklist=['Five lines, and the first is what happens first.',
                 'The position is in four parts, in every currency.',
                 'The word believed appears wherever nothing is '
                 'confirmed.',
                 'Everything promised carries a time.',
                 'Everything owed carries initials.']),
],
phrase_note='Four groups. The first two are the unit; the last two are '
            'what you say when a limit is reached and when somebody asks '
            'you to move a clock that is not yours.',
phrases=[['The four parts',
          ['Long two million dollars, overnight, against a five million '
           'intraday limit.',
           'Short four million euros, to Thursday, within a six million '
           'limit.',
           'The position moved from short one to long two by eleven '
           'o’clock.',
           'Square by the cut-off at half past two.']],
         ['Reporting a breach',
          ['The intraday dollar limit was exceeded at eleven o’clock.',
           'By one million, for twenty minutes, from eleven to twenty '
           'past.',
           'It was squared in the market at twenty past, and I will give '
           'you the reason now.']],
         ['When the limit is reached',
          ['We are at the limit, so the answer today is no.',
           'Nobody can raise an intraday limit during the day, including '
           'the committee.',
           'If the business needs a larger number, it needs a paper and a '
           'new number from Monday.']],
         ['When the clock is not ours',
          ['The cut-off is half past two, and it is their system, not '
           'ours.',
           'What can still be done today is the first payment, not both.',
           'The customer is told today that it goes tomorrow, not told '
           'tomorrow that it did not go.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The last group is the one you will '
               'need at twenty past two, with somebody senior waiting.',

fluency=dict(title='A dealing day in sixty seconds',
    rubric='Say the whole discipline aloud: the four parts of a position, '
           'what a limit is, the order a breach is reported in, and what a '
           'handover is for.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four parts every time.',
    point='You can state the whole discipline at the speed of a briefing '
          'given standing up, with a telephone ringing behind you.',
    content=['A position has four parts: how much, which way, by when, and '
             'against which limit.',
             'Long and short are directions. Up, down and heavy are '
             'feelings and cannot be written down.',
             'An intraday limit is tested every minute and may not be '
             'raised at the moment it is reached, by anybody.',
             'A breach is reported the same day, in four sentences of fact, '
             'before any reason is given.',
             'A cut-off belongs to somebody else, so the only question is '
             'what must be done before it and what may wait.',
             'A handover is ranked by what happens first, and anything '
             'unconfirmed carries the word believed.'],
    words=['the position', 'the intraday limit', 'the overnight',
           'the cut-off', 'the mismatch', 'to square a position'],
    icons=['balance', 'signcard', 'clock', 'notepair'],
    ask='Which of the six lines fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='POSITION, LIMIT, DAY, ON ONE PAGE',
end_fig_steps=['Four parts, one order: how much, which way, by when, '
               'against which limit. A sentence with three of them is not '
               'a report.',
               'Long and short, never up and down. From, to and by for '
               'movement. A point in time, never soon.',
               'An intraday limit is tested every minute. Nobody raises it '
               'during the day, and the remedy is a paper and a new number '
               'on Monday.',
               'A breach is reported the same day, whether or not it is '
               'still open and whether or not it cost anything.',
               'Four sentences of fact first: what, how much, how long, how '
               'closed. The reason comes fifth and is believed for '
               'waiting.',
               'A ladder records contracts, not hopes. Every assumption '
               'about a rollover goes under the table in one line.',
               'A handover is ranked by what happens first, carries a name '
               'against anything owed, and says believed wherever nothing '
               'is confirmed.'],
end_fig_cap='The whole of Unit 4 on one page.',
end_fig_note='Seven lines. The fifth is the one that decides how the next '
             'three years of your reports are read.',
p10_ask='Which of the seven lines would change tomorrow morning on your own '
        'desk?',
p10_recap=['You can state a position in four parts, and say the word breach '
           'when the fourth part makes it necessary.',
           'You can report a breach in four sentences of fact and then '
           'explain it, and ask in writing for a limit to be raised.',
           'You can hand over a day so that the next person knows what '
           'their first ten minutes look like.'],
)
