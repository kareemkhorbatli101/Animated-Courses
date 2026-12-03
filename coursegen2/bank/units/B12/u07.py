# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=7,
level='B1.2',
allow=['arrears', 'assess', 'instalment', 'repayment', 'turnover'],
title='What the Loan File Says',
strap='CEFR B1.2  ·  Grammar: comparatives and the language of a trend  '
      '·  Four years of numbers, and the three sentences you say about them',
threads={'domain': ['the loan file', 'the instalment', 'the arrears'],
         'function': ['comparing two figures', 'describing a movement',
                      'saying what a trend does not show']},
can_do=['read the main figures in a loan file and say what each one is',
        'compare two years with a comparative, and name the bigger change',
        'describe a figure moving with from, to, by and than',
        'say in three sentences what a file shows and what it does not',
        'tell a customer what a late instalment has done to the file'],
recycles='Unit 6, where you walked a process in order. A loan file is the '
         'same discipline applied to a figure moving over time.',
prepares='Unit 8, where you write down a near miss and say what was '
         'happening while it happened.',

warm=['A customer earns more than last year and is further behind with his '
      'repayments. Is that possible, and how?',
      'You have four years of turnover on one page. What do you look at '
      'first?',
      'Somebody says business is better. What figure would you ask for, '
      'and why that one?'],
warm_fig=F.mini_table('FOUR YEARS ON ONE PAGE',
    ['What is counted', '2022', '2023', '2024', '2025'],
    [['turnover, millions', '3.1', '3.8', '4.9', '6.2'],
     ['instalment paid on time, months', '12', '12', '10', '7'],
     ['arrears at the year end, millions', '0.0', '0.0', '0.3', '1.1'],
     ['people employed', '9', '11', '14', '12']],
    highlight=[2]),
warm_fig_cap='Four lines, four years. Two of them are going up and two of '
             'them are going the wrong way.',
warm_fig_alt='Turnover rising and arrears rising at the same time is the '
             'commonest shape in a bad file.',
warm_fig2=F.icon_cards('FIVE WORDS OF A LOAN FILE',
    [('the loan file', 'kycfolder'), ('the instalment', 'calendar'),
     ('the arrears', 'cross'), ('the turnover', 'chart'),
     ('to assess', 'balance')], cols=5,
    note='Five words. By the end of this unit you can read four years of '
         'numbers aloud and say what they do and do not show.'),
warm_fig2_cap='The words of a loan file.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Three of them are about money owed and the order '
              'they come in matters.',
set=[
 dict(term='the loan file', pos='noun', thread='domain',
      definition='everything the bank holds about one loan: the papers, the '
                 'figures and what has been paid',
      example='A loan file is read by somebody who has never met the '
              'customer, so it has to say everything on its own.',
      collocation='to open a file  ·  on the file', recycle=[9, 10]),
 dict(term='the repayment', pos='noun', thread='domain',
      definition='money paid back on a loan, taken as a whole',
      example='Repayment has been on time for three years, and that is the '
              'first thing a reader looks for.',
      collocation='repayment history  ·  to fall behind with repayment',
      recycle=[9]),
 dict(term='the instalment', pos='noun', thread='domain',
      definition='one of the regular payments a loan is paid back in',
      example='The instalment is due on the fifth of the month, and it was '
              'paid on the twenty-second.',
      collocation='a monthly instalment  ·  to miss an instalment',
      recycle=[8, 10]),
 dict(term='the arrears', pos='noun', thread='domain',
      definition='instalments that were due and have not been paid',
      example='Arrears are not a late payment; they are a payment that has '
              'not happened yet.',
      collocation='to be in arrears  ·  arrears of two months',
      recycle=[9, 10]),
 dict(term='the security', pos='noun', thread='domain',
      definition='something the bank can sell if the loan is not paid back',
      example='The security is a shop, and a shop is worth what somebody '
              'will pay for it, not what it cost.',
      collocation='to take security  ·  security over a property',
      recycle=[9]),
 dict(term='the turnover', pos='noun', thread='domain',
      definition='all the money a business takes in over a year, before '
                 'any costs',
      example='Turnover rose from 3.1 million to 6.2 million in four years, '
              'and it tells you nothing about what was left over.',
      collocation='annual turnover  ·  turnover of', recycle=[8]),
 dict(term='the credit limit', pos='noun', thread='domain',
      definition='the most the bank has agreed the customer may owe',
      example='The credit limit is a line somebody drew on purpose, so it '
              'is not moved by telephone.',
      collocation='to set a limit  ·  over the limit', recycle=[9, 10]),
 dict(term='to assess', pos='verb', thread='function',
      definition='to read the figures and say in writing what they show',
      example='You assess a file; the committee decides it. Those are two '
              'different jobs.',
      collocation='to assess a file  ·  an assessment of', recycle=[9, 10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A LOAN FILE',
    [('the loan file', 'everything the bank holds'),
     ('the repayment', 'what has been paid back, as a whole'),
     ('the instalment', 'one payment, on one day'),
     ('the arrears', 'payments that have not happened'),
     ('the security', 'what the bank could sell'),
     ('the turnover', 'what the business takes in'),
     ('the credit limit', 'a line somebody drew'),
     ('to assess', 'to read and write, not to decide')]),
set_fig_title='THE EIGHT WORDS OF A LOAN FILE',
set_fig_cap='Four words about money owed, two about the business, one about '
            'the bank, and one about your job.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the loan file', 'everything the bank holds about one loan'],
           ['the instalment', 'one regular payment on a loan'],
           ['the arrears', 'payments that were due and were not made'],
           ['the security', 'what the bank could sell if nobody pays'],
           ['the turnover', 'what a business takes in over a year'],
           ['to assess', 'to read the figures and write what they show']]),
p1_ask='Which of the eight is the one your own name goes next to?',
p1_icons=['kycfolder', 'calendar', 'cross', 'chart'],
p1_recap=['Four words about money owed: repayment, instalment, arrears, and '
          'the credit limit above them.',
          'Two about the business, one about the bank, and to assess, which '
          'is what you do and not what you decide.'],

receptive=[
 dict(term='the balance sheet', definition='a page showing what a business '
                                           'owns and what it owes',
      example='A balance sheet is a photograph of one day, not a film of '
              'the year.'),
 dict(term='the profit and loss account',
      definition='a page showing what a business earned and spent over a '
                 'year',
      example='Turnover is at the top of the profit and loss account and '
              'what is left is at the bottom.'),
 dict(term='the guarantor', definition='somebody who promises to pay if '
                                       'the customer does not',
      example='A guarantor who has not been told what he signed is not '
              'much of a guarantor.'),
 dict(term='the overdraft', definition='an agreed amount an account may go '
                                       'below zero by',
      example='An overdraft that is never repaid is a loan wearing another '
              'name.'),
 dict(term='working capital', definition='the money a business needs to '
                                         'keep trading day to day',
      example='A business can be busy and still run out of working '
              'capital.'),
 dict(term='the margin', definition='what is left out of each sale after '
                                    'the costs of it',
      example='Turnover doubled and the margin halved, which is why '
              'nothing was left over.'),
 dict(term='to reschedule', definition='to agree new dates and amounts for '
                                       'repaying a loan',
      example='A loan is rescheduled by a committee, in writing, and never '
              'at a counter.'),
 dict(term='the credit history', definition='the record of how somebody has '
                                            'repaid in the past',
      example='A credit history is the only part of a file that cannot be '
              'improved by an explanation.'),
 dict(term='the ratio', definition='one figure divided by another, to '
                                   'compare them',
      example='A ratio is useful because it does not change when the '
              'currency does.'),
 dict(term='the trend', definition='the direction a figure has been moving '
                                   'in over time',
      example='One year is a figure; three years in the same direction is a '
              'trend.'),
],
p2_ask='Which three of these ten are pages in a file, and which two are '
       'people or promises?',
p2_recap=['Eight terms you can now use, from the loan file to to assess.',
          'Ten more you can recognise, from the balance sheet to the '
          'trend.'],

g_point='comparatives and the language of a trend',
g_source='Barada Bank, credit assessment manual, section 3',
g_rule=['Compare two figures with a comparative and than: arrears are '
        'higher than they were last year.',
        'Compare one against all the rest with the highest, the lowest or '
        'the most: '        'this is the highest the arrears have been.',
        'Say where a figure started and finished with from and to: turnover '
        'rose from 3.1 million to 6.2 million.',
        'Say the size of a change with by: arrears rose by 0.8 million in '
        'one year.',
        'Say how a figure moved by putting slowly or sharply after the '
        'verb: it rose slowly, then sharply. Steady and flat go in front '
        'of the noun: a flat margin, a steady year.'],
g_fig=('TWO WAYS TO SAY THE SAME NUMBER', 'WITHOUT THE MOVEMENT',
       ['Turnover was 3.1 million in 2022.',
        'Turnover was 6.2 million in 2025.',
        'Arrears were nothing in 2023.',
        'Arrears were 1.1 million in 2025.'],
       'WITH THE MOVEMENT',
       ['Turnover rose from 3.1 million to 6.2 million.',
        'It doubled in four years.',
        'Arrears appeared in 2024 and rose by 0.8 million.',
        'That is the highest they have ever been.'],
       'four figures, four years',
       'two movements, and a reader who can see them'),
g_fig_cap='The left column is true and useless. The right column is the '
          'same four figures with the direction put back in.',
g_mnemonic_title='FROM, TO, BY, THAN, THE MOST',
g_mnemonic=[('rose from … to …', 'where it started and finished',
             'Turnover rose from 3.1 million to 6.2 million.', 'chart'),
            ('rose by …', 'the size of the change',
             'Arrears rose by 0.8 million in one year.', 'coin'),
            ('higher than …', 'one figure against another',
             'Arrears are higher than they were last year.', 'balance'),
            ('the highest …', 'one figure against all the others',
             'That is the highest the arrears have been.', 'star')],
g_mnemonic_cap='Four frames. The first two say what happened and the last '
               'two say how much it matters.',
g_mnemonic_note='From and to, by, than, the most. A sentence with none of '
                'these four in it is a figure read aloud, not an '
                'assessment.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say which of the four '
                         'frames you have just used.',
      example='Turnover rose ____________ 3.1 million to 6.2 million.  →  '
              'from',
      how='Ask whether the sentence says where, how much, against what, or '
          'against everything.',
      pairs=[['Turnover rose ____________ 3.1 million to 6.2 million.',
              'from'],
             ['Arrears rose ____________ 0.8 million in one year.', 'by'],
             ['Arrears are higher ____________ they were last year.',
              'than'],
             ['That is the ____________ the arrears have ever been.',
              'highest'],
             ['The margin was ____________ for three years and then fell.',
              'flat'],
             ['It rose slowly at first and then ____________ .',
              'sharply']]),
 dict(kind='short', rubric='Rewrite each pair of figures as one sentence '
                           'with a movement in it, and say why that frame.',
      example='3.1 in 2022, 6.2 in 2025.  →  Turnover rose from 3.1 '
              'million to 6.2 million.',
      how='Use from and to for the two ends and by for the size. One '
          'sentence, not two.',
      pairs=[['Turnover 3.1 in 2022, 6.2 in 2025.',
              'Turnover rose from 3.1 million to 6.2 million'],
             ['Arrears 0.3 in 2024, 1.1 in 2025.',
              'Arrears rose by 0.8 million in one year'],
             ['Instalments on time: 12 in 2023, 7 in 2025.',
              'Instalments paid on time fell from twelve to seven'],
             ['People employed: 14 in 2024, 12 in 2025.',
              'The business employed two people fewer than the year '
              'before']]),
 dict(kind='choice', rubric='Choose the sentence a reader can act on, and '
                            'say what is wrong with the other one.',
      example='a) Business is better.   b) Turnover rose by 1.3 million.  '
              '→  b',
      how='Ask what the reader now knows that they did not know before.',
      pairs=[['a) Business is better.   b) Turnover rose by 1.3 million.',
              'b'],
             ['a) Arrears are a problem.   b) Arrears are the highest they '
              'have been.', 'b'],
             ['a) He pays late sometimes.   b) Five instalments were late '
              'in 2025.', 'b'],
             ['a) The margin fell.   b) The margin fell from 14 per cent '
              'to 7.', 'b']]),
 dict(kind='sort', rubric='Sort each sentence into what it says, and say '
                          'which frame carried it.',
      example='Arrears rose by 0.8 million.  →  the size of a change',
      how='Four groups. Say the frame aloud before you sort.',
      pairs=[['Turnover rose from 3.1 to 6.2 million.',
              'where it started and finished'],
             ['Arrears rose by 0.8 million.', 'the size of a change'],
             ['Arrears are higher than last year.',
              'one figure against another'],
             ['That is the highest they have been.',
              'one figure against all the others'],
             ['The margin was flat for three years.',
              'one figure against another'],
             ['Instalments on time fell from twelve to seven.',
              'where it started and finished']]),
],
p3_ask='Which of the four frames would you use for a figure that has not '
       'moved at all?',
p3_icons=['chart', 'coin', 'balance', 'star'],
p3_recap=['Four frames: from and to, by, than, and the most.',
          'A figure with no direction in it is a number read aloud, and a '
          'reader cannot act on it.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      how='The eight terms are on the preview page.',
      example='One payment, on one day.  →  instalment',
      pairs=[['Everything the bank holds about one loan is the '
              '____________ .', 'loan file'],
             ['One of the regular payments is an ____________ .',
              'instalment'],
             ['Payments that were due and were not made are ____________ .',
              'arrears'],
             ['What the bank could sell if nobody pays is the '
              '____________ .', 'security'],
             ['What the business takes in over a year is its ____________ .',
              'turnover'],
             ['The most the customer may owe is the ____________ .',
              'credit limit'],
             ['To read the figures and write what they show is to '
              '____________ .', 'assess'],
             ['What has been paid back, taken as a whole, is ____________ .',
              'repayment']]),
 dict(kind='odd', rubric='Circle the one that does not belong, and say what '
                         'the other three have in common.',
      how='Say the whole group aloud first.',
      example='instalment · arrears · repayment · turnover  →  turnover',
      pairs=[['instalment · arrears · repayment · turnover', 'turnover'],
             ['the security · the shop · the building · the arrears',
              'the arrears'],
             ['to assess · to read · to write · to decide', 'to decide'],
             ['the credit limit · the overdraft · the loan · the margin',
              'the margin']]),
 dict(kind='match', rubric='Match the term with the question it answers.',
      how='Say the whole sentence, not only the word.',
      example='the arrears  —  what has not been paid?',
      pairs=[['the loan file', 'where is everything written down?'],
             ['the instalment', 'what is due this month?'],
             ['the arrears', 'what has not been paid at all?'],
             ['the security', 'what could the bank sell?'],
             ['the turnover', 'how big is the business?'],
             ['the credit limit', 'how much may he owe?']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, '
                           'and say why that figure.',
      how='Answer about the lending you actually see.',
      example='Which figure do you look at first?  (your own answer)',
      pairs=[['Which figure in a file do you look at first?',
              'your own answer'],
             ['Who assesses and who decides where you work?',
              'your own answer'],
             ['How many months of arrears before somebody telephones?',
              'your own answer'],
             ['What security do your customers usually give?',
              'your own answer']]),
 dict(kind='tf', rubric='True or false, and say which word in the sentence '
                        'settles it.',
      how='One sentence each. Correct the false ones out loud.',
      example='Arrears are the same as a late payment.  →  false',
      pairs=[['Arrears are the same as a late payment.', 'false'],
             ['Turnover tells you what was left over at the end.', 'false'],
             ['An officer assesses a file and a committee decides it.',
              'true'],
             ['The credit limit is the most the customer may owe.', 'true'],
             ['Security is worth what it cost.', 'false'],
             ['Three years in the same direction is a trend.', 'true']]),
],
p4_ask='Which two of the eight terms are most often used as if they meant '
       'the same thing?',
p4_recap=['Five drills on the eight terms, including the three about money '
          'that has not been paid.',
          'You assess and somebody else decides, and the file has to say '
          'enough for that somebody to do it.'],
listen_intro='Three recordings. The first is two years read side by side. '
             'The second is a customer whose instalment did not arrive. The '
             'third is three sentences said to a manager who has four '
             'minutes.',
listening=[
 dict(title='Two years, side by side', genre='colleague exchange',
      speakers=['Araxi Boghossian', 'Delal Osman'],
      what='Araxi making Delal read four years of figures aloud and put a '
           'direction on every line',
      point='A figure read aloud with no direction on it has not been read '
            'at all.',
      conv_lines=[['L', 'Read me the turnover line, all four years.'],
                  ['R', 'Three point one, three point eight, four point '
                        'nine, six point two.'],
                  ['L', 'Now say it again in one sentence.'],
                  ['R', 'Turnover rose from 3.1 million to 6.2 million.'],
                  ['L', 'Good. Now the arrears line, the same way.'],
                  ['R', 'Arrears rose by 0.8 million in one year.']],
      conv_note='Four figures become one sentence, twice, and the second '
                'sentence is the one that matters.',
      conv_cap='The same page read two ways. The second way takes four '
               'seconds longer and says everything.',
      fig=F.contrast('THE SAME PAGE, READ TWO WAYS',
          'read as figures', ['3.1, 3.8, 4.9, 6.2',
                              '12, 12, 10, 7',
                              '0.0, 0.0, 0.3, 1.1',
                              '9, 11, 14, 12'],
          'read as movements', ['turnover rose from 3.1 to 6.2 million',
                                'on-time instalments fell from twelve to '
                                'seven',
                                'arrears appeared, then rose by 0.8 million',
                                'the business lost two people last year'],
          'Nobody can act on the left column.',
          'Every line on the right has a direction in it.'),
      fig_cap='Four lines, read twice. The right column is the same page '
              'with the directions put back in.',
      script=[['Araxi', 'Four years on one page. Read the top line.'],
              ['Delal', 'Three point one, three point eight, four point '
                        'nine, six point two.'],
              ['Araxi', 'That is reading. Now tell me what it did.'],
              ['Delal', 'It went up.'],
              ['Araxi', 'From what, to what? Give me the two ends.'],
              ['Delal', 'Turnover rose from 3.1 million to 6.2 million.'],
              ['Araxi', 'In how long?'],
              ['Delal', 'In four years. It doubled, nearly.'],
              ['Araxi', 'Good. Now the on-time line. Twelve, twelve, ten, '
                        'seven.'],
              ['Delal', 'Instalments paid on time fell from twelve to '
                        'seven.'],
              ['Araxi', 'And which direction is the good one there?'],
              ['Delal', 'Up. Twelve out of twelve is a clean year.'],
              ['Araxi', 'So that line is going the wrong way.'],
              ['Delal', 'While the turnover line goes the right way.'],
              ['Araxi', 'Say those two in one breath, with and.'],
              ['Delal', 'Turnover rose and on-time payment fell.'],
              ['Araxi', 'That sentence is the whole file. Next line.'],
              ['Delal', 'Nothing, nothing, zero point three, one point '
                        'one.'],
              ['Araxi', 'A figure that was not there and now is.'],
              ['Delal', 'Arrears appeared in 2024 and rose to 1.1 '
                        'million.'],
              ['Araxi', 'Rose by how much, in the last year?'],
              ['Delal', 'By 0.8 million. That is more than double.'],
              ['Araxi', 'Now use than. Compare it with last year.'],
              ['Delal', 'Arrears are higher than they were last year.'],
              ['Araxi', 'And against every year on the page?'],
              ['Delal', 'That is the highest they have ever been.'],
              ['Araxi', 'Four frames and you have used all four.'],
              ['Delal', 'From and to, by, than, the highest.'],
              ['Araxi', 'The last line. Nine, eleven, fourteen, twelve.'],
              ['Delal', 'People employed rose and then fell by two.'],
              ['Araxi', 'What do you want to ask him about that?'],
              ['Delal', 'Why two people left while turnover was rising.'],
              ['Araxi', 'That is the question the file does not answer.'],
              ['Delal', 'Should I write the question down as a question?'],
              ['Araxi', 'Write it as a question. Then go and ask it.'],
              ['Delal', 'And write his answer under it, in his words.'],
              ['Araxi', 'In his words. Read me all four lines again.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['Which line on the warm-up page worries you most?',
                 'Can turnover and arrears both rise at once?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say which frame it '
                 'belongs to.',
          example='Turnover rose ____________ 3.1 million to 6.2 million.  '
                  '→  from',
          pairs=[['Turnover rose ____________ 3.1 million to 6.2 million.',
                  'from'],
                 ['Instalments paid on time ____________ from twelve to '
                  'seven.', 'fell'],
                 ['Arrears rose ____________ 0.8 million.', 'by'],
                 ['Arrears are higher ____________ they were last year.',
                  'than'],
                 ['That is the ____________ they have ever been.',
                  'highest'],
                 ['Write it as a ____________ . Then go and ask it.',
                  'question']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that frame and not '
                 'another.',
          example='What did turnover do?  (rose from 3.1 to 6.2 million)',
          pairs=[['What did turnover do, in one sentence?',
                  'rose from 3.1 to 6.2 million'],
                 ['What did on-time payment do?',
                  'fell from twelve months to seven'],
                 ['Which frame compares one year with all the others?',
                  'the highest'],
                 ['What question does the file not answer?',
                  'why two people left while turnover rose']])}),

 dict(title='The month the instalment did not come',
      genre='customer explanation',
      speakers=['Delal Osman', 'Mrs Kurdi'],
      what='Delal telling a customer what two missed instalments have done '
           'to her file, and what happens next',
      point='A customer is owed the figures and the next date, not an '
            'opinion about her character.',
      conv_lines=[['L', 'I was two weeks late once. It is not serious.'],
                  ['R', 'May I read you the two dates first?'],
                  ['L', 'Read them.'],
                  ['R', 'Due the fifth, paid the twenty-second. Twice.'],
                  ['L', 'Twice? I remember one.'],
                  ['R', 'Twice, and the second one is still open.']],
      conv_note='The dates do the work. Nothing in the conversation is '
                'about whether she is a good customer.',
      conv_cap='Two dates, said twice, and a customer who leaves knowing '
               'exactly where she stands.',
      fig=F.form_annotated('WHAT THE FILE SAYS, LINE BY LINE',
          'four months of one loan',
          [['August', 'due 5 August, paid 5 August'],
           ['September', 'due 5 September, paid 22 September'],
           ['October', 'due 5 October, paid 5 October'],
           ['November', 'due 5 November, not yet paid']],
          callouts=[(1, 'Seventeen days late, and it was paid.'),
                    (3, 'This one is arrears, not a late payment.')],
          note='Three of these four months are fine. The fourth is the one '
               'the committee will read first.'),
      fig_cap='Four months on four lines. The difference between the second '
              'and the fourth is the whole conversation.',
      script=[['Kurdi', 'You wrote to me. I was two weeks late once.'],
              ['Delal', 'May I read you four lines before we talk?'],
              ['Kurdi', 'Go on, read them.'],
              ['Delal', 'August: due the fifth, paid the fifth.'],
              ['Kurdi', 'Good. That is how I pay.'],
              ['Delal', 'September: due the fifth, paid the twenty-second.'],
              ['Kurdi', 'That was the oven. It broke that month.'],
              ['Delal', 'October: due the fifth, paid the fifth.'],
              ['Kurdi', 'You see. One bad month.'],
              ['Delal', 'November: due the fifth, and not yet paid.'],
              ['Kurdi', 'It is the twelfth. That is not very late.'],
              ['Delal', 'It is not very late. It is also not paid.'],
              ['Kurdi', 'Is there a difference, for you?'],
              ['Delal', 'There is. September was late. November is '
                        'arrears.'],
              ['Kurdi', 'And what does the word arrears do to me?'],
              ['Delal', 'It goes on the file, and the file goes up.'],
              ['Kurdi', 'Up to whom?'],
              ['Delal', 'To a committee, in January, with four years on '
                        'one page.'],
              ['Kurdi', 'Then tell them about the oven.'],
              ['Delal', 'I will write what you tell me, in your words.'],
              ['Kurdi', 'Write that the oven cost me three weeks of bread.'],
              ['Delal', 'Three weeks of bread. I have written that.'],
              ['Kurdi', 'And my turnover is better than last year.'],
              ['Delal', 'It is. Up from four point nine to six point two.'],
              ['Kurdi', 'So why is anybody worried?'],
              ['Delal', 'Because on-time payment fell while that rose.'],
              ['Kurdi', 'Both at once. I had not seen it like that.'],
              ['Delal', 'Most people have not. It is why we read it aloud.'],
              ['Kurdi', 'What do you need from me, then?'],
              ['Delal', 'November paid, and a date for it today.'],
              ['Kurdi', 'The twentieth. I can say the twentieth.'],
              ['Delal', 'The twentieth. I will write that and ring you on '
                        'the nineteenth.'],
              ['Kurdi', 'And if the oven breaks again?'],
              ['Delal', 'You telephone me before the fifth, not after it.'],
              ['Kurdi', 'Before the fifth. That is the thing to remember.'],
              ['Delal', 'That is the only thing. Everything else I can '
                        'write.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['Is a payment seventeen days late the same as arrears?',
                 'What would you need from the customer before she left?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say what it changes '
                 'on the file.',
          example='September was late. November is ____________ .  →  '
                  'arrears',
          pairs=[['September was late. November is ____________ .',
                  'arrears'],
                 ['It is not very late. It is also not ____________ .',
                  'paid'],
                 ['It goes on the file, and the file goes ____________ .',
                  'up'],
                 ['I will write what you tell me, in your ____________ .',
                  'words'],
                 ['Up from four point nine to ____________ point two.',
                  'six'],
                 ['You telephone me ____________ the fifth, not after it.',
                  'before']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why it matters to the '
                 'reader.',
          example='What is the difference between September and November?  '
                  '(one was paid)',
          pairs=[['What is the difference between September and November?',
                  'September was paid, November was not'],
                 ['What two things moved in opposite directions?',
                  'turnover rose, on-time payment fell'],
                 ['What did Delal ask for before the customer left?',
                  'a date, and she gave the twentieth'],
                 ['What is the one thing the customer must remember?',
                  'telephone before the fifth']])}),

 dict(title='Three sentences for the manager', genre='manager briefing',
      speakers=['Mazen Dib', 'Delal Osman'],
      what='Delal giving a branch manager a whole loan file in three '
           'sentences, and being stopped when a figure has no direction',
      point='Three sentences: what it shows, what it does not show, and '
            'what you are asking for.',
      conv_lines=[['L', 'Four minutes. Give me the file in three '
                        'sentences.'],
                  ['R', 'Turnover rose and on-time payment fell.'],
                  ['L', 'That is one. What does it not show?'],
                  ['R', 'Why two people left while turnover was rising.'],
                  ['L', 'And the third?'],
                  ['R', 'I am asking for the file to go up in January.']],
      conv_note='Three sentences and no history. The manager asks for the '
                'history if he wants it.',
      conv_cap='A whole file in three sentences. The second one is the one '
               'nobody wants to say.',
      fig=F.step_sequence('A FILE IN THREE SENTENCES',
          ['what it shows, with a direction in it',
           'what it does not show, said as a question',
           'what you are asking for, and by when'],
          stop_points=[2],
          note='The stop point is the second sentence. A briefing without '
               'it is a recommendation wearing a summary.'),
      fig_cap='Three sentences, one stop. Most officers say the first and '
              'the third and hope nobody asks.',
      script=[['Mazen', 'I have four minutes. Three sentences, please.'],
              ['Delal', 'Turnover rose from 3.1 to 6.2 million in four '
                        'years.'],
              ['Mazen', 'Good figure. And?'],
              ['Delal', 'On-time payment fell from twelve months to '
                        'seven.'],
              ['Mazen', 'Those are two sentences. Make them one.'],
              ['Delal', 'Turnover rose and on-time payment fell.'],
              ['Mazen', 'That is the file. What does it not show?'],
              ['Delal', 'It does not show why the margin fell.'],
              ['Mazen', 'Is the margin in the file at all?'],
              ['Delal', 'It is. Fourteen per cent, then seven.'],
              ['Mazen', 'Then say that with a direction on it.'],
              ['Delal', 'The margin halved while turnover doubled.'],
              ['Mazen', 'Now that is worth four minutes. Go on.'],
              ['Delal', 'And two people left while turnover was rising.'],
              ['Mazen', 'Did you ask him why?'],
              ['Delal', 'Not yet. I wrote the question down.'],
              ['Mazen', 'Ask him this week. What is your third sentence?'],
              ['Delal', 'I am asking for the file to go up in January.'],
              ['Mazen', 'Go up asking for what, exactly?'],
              ['Delal', 'A decision on the limit, with the arrears shown.'],
              ['Mazen', 'Shown how? I do not want a paragraph.'],
              ['Delal', 'One line a year, four years, on one page.'],
              ['Mazen', 'And your own view at the bottom?'],
              ['Delal', 'My assessment, yes. Not my decision.'],
              ['Mazen', 'Say the difference out loud, for both of us.'],
              ['Delal', 'I assess what the figures show. You decide.'],
              ['Mazen', 'The committee decides. I read it before them.'],
              ['Delal', 'Then it has to be readable by January.'],
              ['Mazen', 'Three sentences again. From the top.'],
              ['Delal', 'Turnover rose and on-time payment fell.'],
              ['Delal', 'It does not show why the margin halved.'],
              ['Delal', 'I am asking for a limit decision in January.'],
              ['Mazen', 'Twelve seconds. Keep it at twelve seconds.'],
              ['Delal', 'May I add the question about the two people?'],
              ['Mazen', 'Add it when you have his answer, not before.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['What would you say first if you had four minutes?',
                 'Should a briefing include what the file does not show?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say which of the '
                 'three sentences it belongs to.',
          example='Turnover rose and on-time payment ____________ .  →  '
                  'fell',
          pairs=[['Turnover rose and on-time payment ____________ .',
                  'fell'],
                 ['The margin ____________ while turnover doubled.',
                  'halved'],
                 ['Two people left while turnover was ____________ .',
                  'rising'],
                 ['I am asking for a decision on the credit ____________ '
                  'in January.', 'limit'],
                 ['I ____________ what the figures show. You decide.',
                  'assess'],
                 ['One line a year, four years, on one ____________ .',
                  'page']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why the manager asked for '
                 'it.',
          example='What are the three sentences?  (shows, does not show, '
                  'asking for)',
          pairs=[['What are the three sentences a file gets?',
                  'what it shows, what it does not, what you want'],
                 ['Why did the manager stop the margin sentence?',
                  'it had no direction on it'],
                 ['What is the difference between assessing and deciding?',
                  'you write, the committee decides'],
                 ['When may the question about two people be added?',
                  'when there is an answer to it']])}),
],
read_intro='Three texts. The first is what a loan file is for and who '
           'reads it. The second is four ways to say that a number moved. '
           'The third is a branch that read its own arrears and found out '
           'what it had been doing.',
reading=[
 dict(title='What a loan file is for', genre='procedure note',
      source='Barada Bank, credit assessment manual, part 1',
      source_tier='internal',
      point='A loan file is written for somebody who has never met the '
            'customer and will decide about him from the page alone.',
      fig=F.mini_table('WHO READS A LOAN FILE, AND FOR WHAT',
          ['The reader', 'What they are looking for'],
          [['the officer next year', 'what was agreed, and what changed'],
           ['the branch manager', 'three sentences and a date'],
           ['the credit committee', 'the figures, with directions on them'],
           ['the examiner, in three years', 'whether anybody wrote it down']],
          highlight=[2]),
      fig_cap='Four readers, four needs. Only the first of them has ever '
              'met the customer, and he will have forgotten.',
      text=['A loan file is not a record of a friendship. It is a page of '
            'writing that will be read by people who have never met your '
            'customer and never will. It has to carry everything they need '
            'in order to decide without you in the room.',
            'Four people read it. You read it again next year, when you '
            'have forgotten everything except his face. Your manager reads '
            'it for three sentences and a date. The committee reads it for '
            'the figures, and they want a direction on every one of them. '
            'An examiner may read it in three years, and all he wants to '
            'know is whether somebody wrote down what was happening at the '
            'time.',
            'That tells you how to write. Put the figures in with their '
            'directions: turnover rose from 3.1 million to 6.2 million; '
            'arrears rose by 0.8 million in one year. Put the comparisons '
            'in: arrears are higher than they have ever been. A figure with '
            'no direction on it makes the reader go and find last year '
            'file, and a reader who has to do that stops reading.',
            'Put in what the file does not show. This is the part that gets '
            'left out, and it is the part that protects everybody. The '
            'margin halved and the file does not say why. Two people left '
            'the business in a year when turnover was rising, and nobody '
            'has asked why. Write the question as a question, then go and '
            'ask it, and write the answer underneath in the customer own '
            'words.',
            'Keep your own job in its place. You assess; the committee '
            'decides. An assessment written as a decision takes the choice '
            'away from people who are paid to make it. An assessment '
            'written as nothing at all leaves them with no choice to '
            'make.',
            'One more thing, and it is about the customer. Everything you '
            'write may be read back to him one day. That is a good test of '
            'every sentence: would you read this line out to the man it is '
            'about? If the answer is no, the line is wrong, and usually it '
            'is wrong because it is an opinion about him instead of a '
            'figure about his business.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Who do you think actually reads a loan file?',
                 'Should a file say what it does not show?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='A loan file is not a record of a ____________ .  →  '
                  'friendship',
          pairs=[['A loan file is not a record of a ____________ .',
                  'friendship'],
                 ['Your manager reads it for three sentences and a '
                  '____________ .', 'date'],
                 ['A figure with no ____________ on it makes the reader '
                  'work.', 'direction'],
                 ['Write the question as a ____________ .', 'question'],
                 ['You assess; the committee ____________ .', 'decides'],
                 ['Would you read this line out to the ____________ it is '
                  'about?', 'man']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that reader needs it.',
          example='Who reads a file for three sentences?  (the manager)',
          pairs=[['Who reads a loan file, and for what?',
                  'four readers, each for something different'],
                 ['Why put a direction on every figure?',
                  'without it the reader stops reading'],
                 ['What part is usually left out?',
                  'what the file does not show'],
                 ['What is the test for every sentence?',
                  'would you read it out to him']])}),

 dict(title='Four ways to say that a number moved',
      genre='argued explanation',
      source='Barada Bank, credit assessment manual, part 2',
      source_tier='internal',
      point='Four frames carry almost every sentence anybody needs about a '
            'figure, and each one answers a different question.',
      fig=F.phrase_box('THE FOUR FRAMES, WITH THEIR QUESTIONS',
          [('where did it start and finish?',
            ['Turnover rose from 3.1 million to 6.2 million.',
             'On-time instalments fell from twelve to seven.']),
           ('how big was the change?',
            ['Arrears rose by 0.8 million in one year.',
             'The margin fell by seven points.']),
           ('against what?',
            ['Arrears are higher than they were last year.',
             'This year is worse than any of the three before it.']),
           ('against everything?',
            ['That is the highest the arrears have ever been.',
             'It is the worst year on the page.'])],
          note='Four questions, four frames. A sentence that answers none '
               'of them is a number read aloud.'),
      fig_cap='The four frames with the question each one answers. Choose '
              'the frame from the question, not from habit.',
      text=['There are four things anybody ever wants to know about a '
            'figure, and English has a frame for each of them. Learn the '
            'four questions and the frames come with them.',
            'The first question is where it started and where it finished. '
            'That is from and to. Turnover rose from 3.1 million to 6.2 '
            'million. On-time instalments fell from twelve to seven. The '
            'two ends are in the sentence, so the reader does not have to '
            'go anywhere else.',
            'The second question is how big the change was. That is by. '
            'Arrears rose by 0.8 million in one year. The margin fell by '
            'seven points. Notice that by needs no second figure, which is '
            'useful when the starting figure is nothing: arrears appeared '
            'and rose by 0.8 million says it cleanly.',
            'The third question is against what. That is a comparative and '
            'than. Arrears are higher than they were last year. This year '
            'is worse than any of the three before it. The reader now knows '
            'not only that something moved but whether the movement is out '
            'of the ordinary for this customer.',
            'The fourth question is against everything. That is the and the '
            'most, or the and a longer form of the word. That is the highest the '
            'arrears have ever been. It is the worst year on the page. '
            'Keep this frame for when it is true, because a reader who '
            'finds one highest that is not the highest stops believing the '
            'rest of the page.',
            'Two small things finish the job. Say how a figure moved with '
            'slowly or sharply after the verb: it rose slowly at first and then '
            'sharply. And when a figure has not moved, say so, because a '
            'line nobody mentions looks like a line nobody read: the '
            'margin was flat for three years and then fell.',
            'One last warning, and it is about per cent. A change from two '
            'to four is a rise of two points and also a doubling, and the '
            'two sentences land very differently on a reader. Say which '
            'you mean: arrears rose by two points of turnover, or arrears '
            'doubled. Both may be true, and a reader who is given only '
            'the louder one will come back and ask for the other.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['How would you say a figure went from nothing to '
                 'something?',
                 'What do you say about a figure that has not moved?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say which question '
                 'it answers.',
          example='Turnover rose ____________ 3.1 million to 6.2 million.  '
                  '→  from',
          pairs=[['Turnover rose ____________ 3.1 million to 6.2 million.',
                  'from'],
                 ['Arrears rose ____________ 0.8 million in one year.',
                  'by'],
                 ['Arrears are higher ____________ they were last year.',
                  'than'],
                 ['That is the ____________ the arrears have ever been.',
                  'highest'],
                 ['It rose slowly at first and then ____________ .',
                  'sharply'],
                 ['The margin was ____________ for three years.', 'flat']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that frame fits.',
          example='Which frame says how big a change was?  (by)',
          pairs=[['Which frame gives the two ends of a movement?',
                  'from and to'],
                 ['Which frame works when the first figure is nothing?',
                  'by'],
                 ['Why keep the highest for when it is true?',
                  'a reader who catches one stops believing the page'],
                 ['Why mention a figure that has not moved?',
                  'otherwise it looks unread']])}),

 dict(title='The branch that read its own arrears', genre='case report',
      source='Barada Bank, lending review, second half',
      source_tier='internal',
      point='A branch that put four years on one page for every file found '
            'that most of its arrears had been visible for two years.',
      fig=F.mini_table('NINETY-ONE FILES, READ TWICE',
          ['What was counted', 'Before', 'After'],
          [['files with arrears', '23', '23'],
           ['of those, a falling on-time line for two years', '17', '17'],
           ['of those, anybody had written it down', '4', '17'],
           ['files going to the committee with four years on one page',
            '0', '91']],
          highlight=[2]),
      fig_cap='The arrears did not change. What changed is how many of them '
              'had been written down before they arrived.',
      text=['A branch with ninety-one business loans looked at its own '
            'arrears at the half year and found twenty-three files behind '
            'with payments. That number was not a surprise. What it did '
            'next was to read all twenty-three again, with four years of '
            'figures on one page instead of a folder a year.',
            'Seventeen of the twenty-three had the same shape. On-time '
            'payment had been falling for two years before the arrears '
            'appeared. In twelve of the seventeen, turnover had been rising '
            'at the same time, which is why nobody had worried: the '
            'business looked busier every year.',
            'Then the uncomfortable number. Of the seventeen files where '
            'the shape had been visible for two years, four had a sentence '
            'about it written down anywhere. Four. The other thirteen had '
            'notes about the customer, his family, his plans and his new '
            'shop, and not one line that said on-time payment is falling '
            'while turnover is rising.',
            'The branch changed two things and neither of them was about '
            'lending. First, every file going to the committee now carries '
            'four years on one page, one line a year, whatever the officer '
            'thinks of the customer. Second, every assessment now has to '
            'contain a sentence that begins this file does not show, and an '
            'officer who cannot think of one is asked to look again.',
            'Six months later the branch had the same twenty-three files '
            'behind with payments, because a page does not pay a loan. '
            'Seventeen of them now had the falling line written down with a '
            'date, and the committee was being asked about eleven of them '
            'before the arrears appeared rather than after. The arrears '
            'were no smaller and nobody was surprised by them.',
            'The lesson in that review is not about numbers. It is that a '
            'figure nobody writes a sentence about is a figure nobody has '
            'read. A file that never says what it does not show looks '
            'complete and is not.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['How long before arrears appear do you think they are '
                 'visible?',
                 'Why would a busy-looking business worry nobody?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing number or word, and say what '
                 'it shows.',
          example='____________ files were behind with payments.  →  '
                  'Twenty-three',
          pairs=[['____________ files were behind with payments.',
                  'Twenty-three'],
                 ['Seventeen had a falling on-time line for ____________ '
                  'years.', 'two'],
                 ['Only ____________ had a sentence about it written down.',
                  'four'],
                 ['Every file now carries four years on one ____________ .',
                  'page'],
                 ['Every assessment must say what the file does not '
                  '____________ .', 'show'],
                 ['A page does not ____________ a loan.', 'pay']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say what it would cost in your '
                 'own branch.',
          example='What shape did seventeen files share?  (on-time falling '
                  'for two years)',
          pairs=[['What shape did seventeen of the files share?',
                  'on-time payment falling for two years'],
                 ['Why had nobody worried about twelve of them?',
                  'turnover was rising at the same time'],
                 ['What two things did the branch change?',
                  'four years on one page, and a does-not-show sentence'],
                 ['What did not change after six months?',
                  'the twenty-three files behind with payments']])}),
],
speaking=[
 dict(title='Read four years aloud, with directions',
      genre='figures briefing',
      point='A figure said without a direction has to be said again, so '
            'put the direction in the first time.',
      rubric='In threes. One reads a line of figures. One says it again as '
             'a movement. One names the frame and says whether it is the '
             'right one.',
      how='Change roles after every line. The third person may stop either '
          'of the others and ask which question the frame answers.',
      ask='Which figure in your own branch is read aloud most often '
          'without a direction on it?',
      icons=['chart', 'coin', 'balance', 'star'],
      conv=['Araxi Boghossian', 'Delal Osman'],
      conv_lines=[['L', 'Twelve, twelve, ten, seven.'],
                  ['R', 'On-time instalments fell from twelve to seven.'],
                  ['L', 'Which frame was that?'],
                  ['R', 'From and to. The two ends of the movement.'],
                  ['L', 'Now the same line against last year.'],
                  ['R', 'On-time payment is worse than it was last year.']],
      conv_note='Every line twice: once as figures, once as a movement, '
                'and then the frame named out loud.',
      model=[['Araxi', 'Zero, zero, zero point three, one point '
                       'one.'],
             ['Delal', 'Arrears appeared in 2024 and rose by 0.8 million.'],
             ['Araxi', 'Frame?'],
             ['Delal', 'By. The first figure was nothing, so from is no '
                       'use.'],
             ['Araxi', 'Good. Now against all four years.'],
             ['Delal', 'That is the highest the arrears have ever been.'],
             ['Araxi', 'And is that true, on this page?'],
             ['Delal', 'It is true. I checked all four before I said it.']],
      frame=[['Change this', 'to this'],
             ['the line of figures', 'any line from any file'],
             ['the movement', 'from and to, or by'],
             ['the comparison', 'than, or the highest, if it is true'],
             ['the check', 'read every year before you say the highest']],
      fig=F.icon_cards('FOUR FRAMES, FOUR QUESTIONS',
          [('from and to: where?', 'chart'), ('by: how much?', 'coin'),
           ('than: against what?', 'balance'),
           ('the highest: against all?', 'star')],
          cols=4,
          note='Pick the frame from the question. If you cannot say the '
               'question, you have picked it from habit.'),
      fig_cap='Four cards, four questions. The fourth one has to be checked '
              'before it is said.',
      checklist=['I read the figures once, plainly.',
                 'I said the line again with a direction in it.',
                 'I named the frame and the question it answers.',
                 'I checked every year before I said the highest.',
                 'I said so when a figure had not moved at all.']),

 dict(title='Two dates and a date',
      genre='customer explanation',
      point='A customer behind with payments is owed the dates, the '
            'difference between late and unpaid, and one date from her.',
      rubric='In pairs. One is a customer who remembers one bad month. One '
             'reads four months aloud and asks for one date before she '
             'leaves.',
      how='Read the four lines before you explain anything. Then ask for a '
          'date and write it down while she is still there.',
      ask='What do you say in your own words when a customer says it is '
          'not very late?',
      icons=['calendar', 'cross', 'phone', 'pen'],
      conv=['Delal Osman', 'Bassel Ayoub'],
      conv_lines=[['L', 'I was late once. It is not serious.'],
                  ['R', 'May I read you four lines first?'],
                  ['L', 'Read them.'],
                  ['R', 'September was late. November is not paid at all.'],
                  ['L', 'Is there a difference?'],
                  ['R', 'There is. One is a late payment, one is arrears.']],
      conv_note='Four lines, then the difference, then one date. Nothing '
                'about what kind of customer she is.',
      model=[['Bassel', 'You wrote to me. I paid late once, in September.'],
             ['Delal', 'August: due the fifth, paid the fifth.'],
             ['Delal', 'September: due the fifth, paid the twenty-second.'],
             ['Delal', 'October: due the fifth, paid the fifth.'],
             ['Delal', 'November: due the fifth, and not yet paid.'],
             ['Bassel', 'It is only the twelfth.'],
             ['Delal', 'It is not very late. It is also not paid.'],
             ['Bassel', 'Then put me down for the twentieth.']],
      frame=[['Change this', 'to this'],
             ['the four lines', 'four months from the file, due and paid'],
             ['the difference', 'late means paid; arrears means not paid'],
             ['the ask', 'one date, from her, today'],
             ['the promise', 'one call from you, the day before']],
      fig=F.contrast('TWO THINGS A CUSTOMER HEARS AS THE SAME',
          'a late payment', ['due the fifth, paid the twenty-second',
                             'seventeen days late',
                             'the money is in',
                             'it goes on the file as paid late'],
          'arrears', ['due the fifth, not paid',
                      'the month is still open',
                      'the money is not in',
                      'it goes to the committee as arrears'],
          'This is a habit the bank can live with and will mention.',
          'This is a figure the bank has to act on, and will.'),
      fig_cap='The same customer, two months, two different things. She '
              'will not hear the difference unless you say it.',
      checklist=['I read the four lines before I explained anything.',
                 'I said the difference between late and not paid.',
                 'I did not say anything about her as a person.',
                 'I asked for one date and wrote it down there and then.',
                 'I promised one telephone call, the day before that '
                 'date.']),

 dict(title='A file in three sentences', genre='committee briefing',
      point='What it shows, what it does not show, and what you are asking '
            'for. The second sentence is the one that is left out.',
      rubric='In pairs, against a clock. One gives a whole file in three '
             'sentences in twelve seconds. One stops any figure that comes '
             'without a direction.',
      how='Three sentences, in that order. Then swap and do a different '
          'file. Twelve seconds, counted aloud.',
      ask='Which of the three sentences is hardest to say about a file in '
          'your own branch?',
      icons=['clock', 'chart', 'speech', 'tick'],
      conv=['Mazen Dib', 'Delal Osman'],
      conv_lines=[['L', 'Four minutes. Three sentences.'],
                  ['R', 'Turnover rose and on-time payment fell.'],
                  ['L', 'What does it not show?'],
                  ['R', 'Why the margin halved while turnover doubled.'],
                  ['L', 'And what do you want?'],
                  ['R', 'A decision on the limit, in January.']],
      conv_note='Twelve seconds, three sentences, and a manager who stops '
                'any figure with no direction on it.',
      model=[['Mazen', 'Go. Three sentences.'],
             ['Delal', 'Turnover rose from 3.1 to 6.2 million and on-time '
                       'payment fell from twelve months to seven.'],
             ['Delal', 'The file does not show why the margin halved while '
                       'turnover doubled.'],
             ['Delal', 'I am asking for a decision on the limit in '
                       'January, with four years on one page.'],
             ['Mazen', 'Twelve seconds. What is your own view?'],
             ['Delal', 'My assessment is in the file. The decision is '
                       'yours.']],
      frame=[['Change this', 'to this'],
             ['what it shows', 'two movements in one sentence'],
             ['what it does not show', 'one question, said as a question'],
             ['what you are asking for', 'a decision, and a month'],
             ['your own view', 'an assessment, never a decision']],
      fig=F.step_sequence('TWELVE SECONDS, THREE SENTENCES',
          ['what it shows: two movements, one sentence',
           'what it does not show: one question',
           'what you are asking for: a decision and a month',
           'stop, and let the manager ask for the history'],
          stop_points=[2],
          note='The stop point is the middle sentence. A briefing that '
               'skips it is a recommendation with a summary in front.'),
      fig_cap='Four steps, twelve seconds. The middle one is the one that '
              'protects the officer and the customer together.',
      checklist=['I put two movements into one sentence.',
                 'I said what the file does not show, as a question.',
                 'I asked for a decision and named a month.',
                 'I kept my assessment and the decision apart.',
                 'I stopped at three sentences and waited.']),
],
writing=[
 dict(title='Four years on one page', genre='figures page',
      point='One line a year, the same four lines for every file, so that a '
            'reader can see a shape without being told what to think.',
      rubric='Write the four-year page for the file in the warm-up: four '
             'lines, four years, and nothing else on the page.',
      how='One line a figure, four years across. No sentences on this page '
          'at all; the sentences come underneath it.',
      prompts=['turnover, one figure a year',
               'instalments paid on time, out of twelve',
               'arrears at the year end',
               'people employed',
               'nothing else'],
      scaffold=['Turnover, millions: ____________ ____________ '
                '____________ ____________',
                'On-time instalments, out of twelve: ____________ '
                '____________ ____________ ____________',
                'Arrears at the year end, millions: ____________ '
                '____________ ____________ ____________',
                'People employed: ____________ ____________ ____________ '
                '____________',
                'Years: 2022 | 2023 | 2024 | 2025'],
      model=['Turnover, millions: 3.1  3.8  4.9  6.2',
             'On-time instalments, out of twelve: 12  12  10  7',
             'Arrears at the year end, millions: 0.0  0.0  0.3  1.1',
             'People employed: 9  11  14  12',
             'Years: 2022 | 2023 | 2024 | 2025'],
      fig=F.mini_table('WHY THE SAME FOUR LINES EVERY TIME',
          ['If the lines change file by file', 'If they are always the same'],
          [['the reader learns the page first',
            'the reader sees the shape at once'],
           ['a missing line looks like a choice',
            'a missing line looks like missing data'],
           ['two files cannot be compared',
            'any two files can be put side by side'],
           ['the officer decides what matters',
            'the committee decides what matters']],
          highlight=[3]),
      fig_cap='Four reasons for a page that never changes. The last one is '
              'the reason it is a rule and not a habit.',
      checklist=['four lines, and the same four as every other file',
                 'four years across, oldest first',
                 'the same units on every line, named',
                 'no sentences and no opinions on this page',
                 'a blank where a figure is missing, not a guess']),

 dict(title='An assessment in three paragraphs', genre='assessment note',
      point='Shows, does not show, asking for. The same three sentences as '
            'the briefing, with the figures written in.',
      rubric='Write the assessment that goes under the four-year page: one '
             'paragraph for what it shows, one for what it does not, one '
             'for what you are asking for.',
      how='Every figure gets a direction. Every question is written as a '
          'question. Your view is an assessment, never a decision.',
      prompts=['what the figures show, with from, to, by and than',
               'what the file does not show, as questions',
               'what you are asking the committee to decide',
               'by which month you need it',
               'your assessment, in one sentence, at the end'],
      scaffold=['The file shows that ____________ and that ____________ .',
                'Compared with last year, ____________ .',
                'The file does not show why ____________ .',
                'I have asked the customer ____________ and will record '
                'his answer.',
                'I am asking the committee to decide ____________ by '
                '____________ .',
                'My assessment is that ____________ .'],
      model=['The file shows that turnover rose from 3.1 million to 6.2 '
             'million in four years and that on-time instalments fell from '
             'twelve to seven.',
             'Compared with last year, arrears are higher than they have '
             'ever been, and they went up by 0.8 million.',
             'The file does not show why the margin halved while turnover '
             'doubled, or why two people left in a year when turnover '
             'rose.',
             'I have asked the customer both questions and will record his '
             'answers in his own words.',
             'I am asking the committee to decide the limit by January, '
             'with four years on one page in front of them.',
             'My assessment is that the business is growing and paying '
             'later, and that the two questions above should be answered '
             'before the limit is moved.'],
      fig=F.form_annotated('AN ASSESSMENT, MARKED UP',
          'three paragraphs, five jobs',
          [['shows', 'turnover rose from 3.1 to 6.2 million'],
           ['shows', 'on-time instalments fell from twelve to seven'],
           ['does not show', 'why the margin halved while turnover doubled'],
           ['asking for', 'a decision on the limit by January'],
           ['assessment', 'growing and paying later; two questions first']],
          callouts=[(2, 'This line is the one that is usually missing.'),
                    (4, 'An assessment, not a decision. Note the words.')],
          note='Five lines. A reader can decide from these five without '
               'opening the folder.'),
      fig_cap='Five lines, marked. The third and the fifth are the two that '
              'tell a reader who wrote this and how carefully.',
      checklist=['every figure has a direction on it',
                 'one comparison with than or the highest, and it is true',
                 'at least one question, written as a question',
                 'a decision asked for, with a month',
                 'my view written as an assessment, not a decision']),

 dict(title='A letter about a month that is still open',
      genre='customer letter',
      point='A letter about arrears gives the dates, names the difference, '
            'asks for one date and promises one call.',
      rubric='Write the letter to the customer in the second recording: '
             'four months, the difference, the date you need, and what you '
             'will do.',
      how='One opening line, then the four months as four lines. Ask for a '
          'date. Promise one telephone call and name the day.',
      prompts=['the loan number and the four months',
               'which months were paid and which is open',
               'the difference between late and not paid',
               'the date you need from her',
               'the call you will make, and when'],
      scaffold=['Further to your loan ____________ , the position at today '
                'date.',
                'August: due ____________ , paid ____________ .',
                'September: due ____________ , paid ____________ .',
                'November: due ____________ , not yet paid.',
                'We need a date for the November instalment, and we need '
                'it by ____________ .',
                'I will telephone you on ____________ , the day before.'],
      model=['Further to your loan 88-2041, the position at today date.',
             'August: due 5 August, paid 5 August.',
             'September: due 5 September, paid 22 September.',
             'November: due 5 November, not yet paid.',
             'We need a date for the November instalment, and we need it '
             'by 20 November.',
             'I will telephone you on 19 November, the day before.'],
      fig=F.phrase_box('A LETTER ABOUT ARREARS, IN FOUR PARTS',
          [('the opening and the loan number',
            ['Further to your loan 88-2041, the position at today date.']),
           ('the months, as lines and not as prose',
            ['August: due 5 August, paid 5 August.',
             'November: due 5 November, not yet paid.']),
           ('the date you need, named',
            ['We need a date for the November instalment, by 20 '
             'November.']),
           ('the call you will make',
            ['I will telephone you on 19 November, the day before.'])],
          note='Four parts. Nothing in any of them is about the kind of '
               'customer she is.'),
      fig_cap='Four parts of a letter about money that has not arrived. '
              'None of them is an opinion.',
      checklist=['the loan number and the date of the letter',
                 'the months as separate lines, due and paid',
                 'the open month named as not yet paid',
                 'one date asked for, and a day to answer by',
                 'one telephone call promised, with its day']),
],
cases_intro='Three situations from one half year of lending. Work in '
            'threes: two argue it out and one holds the four-year page and '
            'reads a figure out whenever either of them guesses at it. Ten '
            'minutes each for the first two, fifteen for the third.',
cases=[
 dict(title='The year that looks good', tier='B',
      who=['Delal Osman'],
      point='A business can grow and get weaker at the same time, and the '
            'page shows it before anybody feels it.',
      situation=['A customer with a building supplies yard has had four '
                 'good years on the face of it. Turnover rose from 2.4 '
                 'million to 5.9 million. He has opened a second yard and '
                 'taken on six more people. He is proud of it and says so '
                 'every time he comes in, which is often.',
                 'The other lines on the page are not as good. On-time '
                 'instalments fell from twelve to eight. Arrears at the '
                 'year end were nothing for three years and are now 0.4 '
                 'million. The margin fell from eleven per cent to six. '
                 'Nobody has written a sentence about any of this, because '
                 'every meeting has been about the new yard.'],
      facts=['Turnover rose from 2.4 million to 5.9 million.',
             'On-time instalments fell from twelve to eight.',
             'Arrears appeared this year at 0.4 million.',
             'The margin fell from eleven per cent to six.'],
      question='What are the three sentences you say, and what do you ask '
               'him before you write them?',
      questions=['Write the one sentence that puts two of these movements '
                 'together.',
                 'What does the file not show, and which question would you '
                 'ask first?',
                 'He says the business has never been better. Answer him in '
                 'your own words, using one figure.'],
      how='In threes. Ten minutes. One is the customer, one the officer, '
          'one holds the page and reads out any figure either of them gets '
          'wrong.',
      ask='Say your one sentence out loud, with two movements in it.',
      words=['the turnover', 'the instalment', 'the arrears', 'to assess'],
      language=[['Putting two movements in one sentence',
                 ['Turnover rose from 2.4 to 5.9 million and on-time '
                  'payment fell from twelve to eight.',
                  'The margin halved while the business nearly doubled.']],
                ['Naming what the file does not show',
                 ['The file does not show why the margin fell by five '
                  'points.',
                  'It does not show what the second yard costs each month.']],
                ['Answering the proud customer',
                 ['The business is bigger than it was. That is in the '
                  'file.',
                  'What is left out of each sale is smaller, and that is '
                  'in it too.']]]),

 dict(title='Three instalments, and a reason', tier='B',
      who=['Delal Osman', 'Araxi Boghossian'],
      point='A reason belongs on the file in the customer own words, and it '
            'does not change what the figures say.',
      situation=['A customer has missed three instalments this year, in '
                 'March, in July and in October. Each time she has '
                 'telephoned before the due date, which is more than most '
                 'customers do, and each time she has paid within three '
                 'weeks. The October one is still open and it is now '
                 'November.',
                 'Her reason each time has been the same: her largest buyer '
                 'pays her ninety days after the goods go out and has '
                 'started '
                 'paying later than that. Her turnover is up by a fifth. '
                 'Your colleague says she is a good customer and the file '
                 'should say so. You have to write something that a '
                 'committee can read in January.'],
      facts=['Three instalments missed: March, July, October.',
             'She telephoned before the due date each time.',
             'October is still open in November.',
             'Her largest buyer pays after ninety days, and later now.'],
      question='What goes on the file, in what words, and what do you ask '
               'her for?',
      questions=['Write the two sentences that describe the year with '
                 'directions on them.',
                 'How do you write her reason so that it is hers and not '
                 'yours?',
                 'Your colleague wants the file to say she is a good '
                 'customer. Answer him in your own words.'],
      how='In threes. Ten minutes. One is the officer, one the colleague, '
          'one reads back every sentence and says whose opinion it is.',
      ask='Say the sentence that records her reason as hers.',
      words=['the instalment', 'the arrears', 'the loan file', 'to assess'],
      language=[['Describing the year',
                 ['Three instalments were missed and all three were paid '
                  'within three weeks.',
                  'Turnover is a fifth higher than last year.']],
                ['Recording a reason as the customer own',
                 ['She states that her largest buyer now pays later than '
                  'ninety days.',
                  'She telephoned before the due date on each of the three '
                  'occasions.']],
                ['Keeping an opinion out',
                 ['Good customer is not a figure, and a committee cannot '
                  'read it.',
                  'What we can write is that she telephones first and pays '
                  'within three weeks.']]]),

 dict(title='The file that has to go up on Friday', tier='C',
      who=['Delal Osman', 'Mazen Dib'],
      point='When an officer sees a shape the file has never mentioned, the '
            'job is to write it down now, say it is new, and let the '
            'committee decide what it is worth.',
      situation=['A file is going to the credit committee on Friday for a '
                 'larger limit. You took it over three weeks ago. Putting '
                 'four years on one page for the first time, you can see '
                 'that on-time payment has been falling for three years '
                 'while turnover rose. That was never written down by the '
                 'two officers before you.',
                 'The customer has been told by somebody, you do not know '
                 'who, that the larger limit is already agreed. Your '
                 'manager '
                 'would rather the shape was raised after Friday, so that '
                 'the committee is not asked to read something new on the '
                 'day. Your name goes at the bottom of the assessment.'],
      facts=['The file goes to the committee on Friday for a larger limit.',
             'On-time payment has fallen for three years while turnover '
             'rose.',
             'Nobody wrote this down before you.',
             'The customer has been told the limit is already agreed.'],
      question='What do you write by Friday, what do you say to your '
               'manager, and what do you say to the customer if he '
               'telephones?',
      questions=['Write the sentence that puts the three-year shape on the '
                 'file for the first time.',
                 'How do you say that it is new without saying anybody did '
                 'it on purpose?',
                 'Your manager would rather it waited until after Friday. '
                 'Say what you think in your own words, and what you would '
                 'want written down afterwards.'],
      how='In threes. Fifteen minutes. One is the officer, one the manager, '
          'one keeps the clock and reads any sentence back that contains an '
          'opinion instead of a figure.',
      ask='Say the line you would put at the top of the assessment.',
      words=['the loan file', 'the credit limit', 'the arrears',
             'to assess'],
      language=[['Putting a new shape on the file',
                 ['On-time instalments have fallen for three years, from '
                  'twelve to eight.',
                  'This movement is recorded here for the first time.']],
                ['Saying it is new without blaming anybody',
                 ['The four years were not on one page before this '
                  'assessment.',
                  'I have put them on one page and this is what they '
                  'show.']],
                ['Keeping the decision where it belongs',
                 ['The committee should see it on Friday and decide what '
                  'it is worth.',
                  'Nothing has been promised to the customer by me.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'three sentences and the four-year page are what this unit is '
             'for, so give them the time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the other term was only a '
             'near miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='A line somebody drew on purpose.  →  credit limit',
      bank=['the loan file', 'the repayment', 'the instalment',
            'the arrears', 'the security', 'the turnover',
            'the credit limit', 'to assess'],
      bank_head='The eight terms',
      pics=['kycfolder', 'calendar', 'cross', 'chart'],
      pairs=[['Everything a stranger needs in order to decide is in the '
              '____________ .', 'loan file'],
             ['Four clean years of paying back is a good ____________ '
              'history.', 'repayment'],
             ['The fifth of the month is when the ____________ is due.',
              'instalment'],
             ['Money that was due in October and is still not in is '
              '____________ .', 'arrears'],
             ['A shop the bank could sell is the ____________ .',
              'security'],
             ['Six point two million came in last year: that is the '
              '____________ .', 'turnover'],
             ['A line somebody drew on purpose is the ____________ .',
              'credit limit'],
             ['To read the page and write what it shows is to '
              '____________ .', 'assess']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the loan file', 'kycfolder'), ('the repayment', 'coin'),
           ('the instalment', 'calendar'), ('the arrears', 'cross'),
           ('the security', 'house'), ('the turnover', 'chart'),
           ('the credit limit', 'balance'), ('to assess', 'pen')],
          cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four sentences, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one a '
             'committee could act on, and say what the other one is '
             'missing.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) Turnover is better.   b) Turnover rose by 1.3 million.  '
              '→  b',
      bank=['no direction in it', 'no second figure', 'an opinion, not a '
            'figure', 'a comparison with nothing'],
      bank_head='What the other one is missing',
      pics=['chart', 'coin', 'balance', 'star'],
      pairs=[['a) Turnover is better than before.   b) Turnover rose from '
              '3.1 to 6.2 million.', 'b'],
             ['a) Arrears went up a lot.   b) Arrears rose by 0.8 million '
              'in one year.', 'b'],
             ['a) He is a good customer.   b) He has paid twelve of twelve '
              'on time.', 'b'],
             ['a) This is the highest ever.   b) This is the highest in the '
              'four years on the page.', 'b']],
      fig=F.phrase_box('FOUR PAIRS, FOUR FAULTS',
          [('no direction', ['Turnover is better than before.']),
           ('no second figure', ['Arrears went up a lot.']),
           ('an opinion, not a figure', ['He is a good customer.']),
           ('a comparison with nothing',
            ['This is the highest ever.'])],
          note='Name the fault before you choose the better sentence.'),
      fig_cap='Four faults. The fourth sounds the strongest and is the one '
              'that loses a reader trust.'),

 dict(title='Four file lines, cold', skill='reading', kind='short',
      rubric='Read each line from a file as it stands, then say what is '
             'missing from it and why a reader needs that.',
      how='One sentence each. Name what is missing, then give the line '
          'again as you would write it.',
      example='Arrears: 1.1 million.  →  no direction: rose by 0.8 '
              'million in one year',
      bank=['no direction', 'no comparison', 'an opinion', 'no date'],
      bank_head='What is missing',
      pics=['chart', 'balance', 'speech', 'calendar'],
      pairs=[['Arrears: 1.1 million.', 'no direction'],
             ['Arrears are high.', 'no comparison'],
             ['The customer is reliable.', 'an opinion'],
             ['The instalment was paid late.', 'no date']],
      fig=F.form_annotated('FOUR LINES FROM REAL FILES, MARKED',
          'the same four, written properly',
          [['as found', 'Arrears: 1.1 million.'],
           ['as written', 'Arrears rose by 0.8 million in one year.'],
           ['as found', 'The customer is reliable.'],
           ['as written', 'Twelve of twelve instalments were paid on '
                          'time.']],
          callouts=[(1, 'A figure with a direction can be acted on.'),
                    (3, 'A record of what happened, not a view of who he '
                        'is.')],
          note='Two of these four lines were in files that went to a '
               'committee.'),
      fig_cap='Four lines, two of them rewritten. Only the rewritten ones '
              'tell a reader anything.'),

 dict(title='Comparatives, under pressure', skill='grammar', kind='short',
      rubric='Rewrite each line with a direction and a comparison, and say '
             'why you chose that frame.',
      how='Say the correction aloud, then name the frame. Keep it to one '
          'sentence.',
      example='Arrears: 0.3 then 1.1.  →  Arrears rose by 0.8 million and '
              'are the highest on the page.',
      bank=['from and to', 'by', 'than', 'the highest'],
      bank_head='Four frames',
      pics=['chart', 'coin', 'balance', 'star'],
      pairs=[['Turnover: 4.9 then 6.2.',
              'Turnover rose from 4.9 to 6.2 million'],
             ['Arrears: nothing, then 0.4.',
              'Arrears appeared and rose by 0.4 million'],
             ['On-time months: 10 last year, 7 this year.',
              'On-time payment is worse than it was last year'],
             ['Margin: 14, 12, 11, 7.',
              'The margin is the lowest it has been in four years']],
      fig=F.mini_table('THE FOUR FRAMES AND THE MISTAKE EACH ONE PREVENTS',
          ['The frame', 'The mistake it prevents'],
          [['from and to', 'a figure with no starting point'],
           ['by', 'a change nobody can size'],
           ['than', 'a figure that looks normal and is not'],
           ['the highest', 'a reader who thinks this is an ordinary year']],
          highlight=[3]),
      fig_cap='Four frames, four mistakes. The last one is only safe when '
              'you have read every year on the page.'),

 dict(title='Three sentences, against a clock', skill='speaking',
      rubric='In pairs: give a whole file in three sentences in twelve '
             'seconds, then swap and do a different file.',
      how='Four minutes. Your partner stops any figure that arrives without '
          'a direction, and counts the seconds out loud.',
      model=['The file shows that turnover rose from 2.4 to 5.9 million '
             'while on-time payment fell from twelve to eight.',
             'It does not show why the margin fell by five points in the '
             'same four years.',
             'I am asking for a decision on the limit in January, with '
             'four years on one page.'],
      checklist=['two movements in the first sentence',
                 'a question, as a question, in the second',
                 'a decision and a month in the third',
                 'every figure with a direction on it',
                 'twelve seconds, and then silence'],
      fig=F.step_sequence('TWELVE SECONDS, COUNTED ALOUD',
          ['first sentence: two movements, one breath',
           'second sentence: what it does not show',
           'third sentence: the decision and the month',
           'stop and let your partner count',
           'swap, and do a file you have not seen'],
          stop_points=[4],
          note='The stop point is the count. Officers who do not count go '
               'on for ninety seconds and lose the room.'),
      fig_cap='Five moves, four minutes. The count is what makes the three '
              'sentences fit.'),

 dict(title='A does-not-show paragraph', skill='writing',
      rubric='Write the middle paragraph of an assessment: what the file '
             'does not show, as questions, for a file you know.',
      how='Two or three questions, each written as a question, and one line '
          'saying what you have done about them.',
      model=['The file does not show why the margin fell from eleven per '
             'cent to six while turnover rose.',
             'It does not show what the second yard costs each month.',
             'I have asked the customer both questions and will record his '
             'answers in his own words.'],
      checklist=['two or three questions, written as questions',
                 'each one tied to a figure on the page',
                 'no guesses at the answers',
                 'one line saying what you have done about them',
                 'nothing in the paragraph about the customer character'],
      fig=F.mini_table('WHAT A DOES-NOT-SHOW PARAGRAPH IS FOR',
          ['The reader', 'What it gives them'],
          [['the committee', 'the limits of what they are deciding on'],
           ['the next officer', 'the questions already asked'],
           ['the customer', 'a question instead of a judgement'],
           ['you, next year', 'proof that you looked']],
          highlight=[0]),
      fig_cap='Four readers, four uses. The last one is the reason officers '
              'who write it never stop writing it.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say to a customer about money that has not arrived and to '
            'a committee about what you do not know.',
phrases=[['Describing a movement',
          ['Turnover rose from 3.1 million to 6.2 million.',
           'Arrears rose by 0.8 million in one year.',
           'On-time instalments fell from twelve to seven.']],
         ['Comparing',
          ['Arrears are higher than they were last year.',
           'That is the highest they have been in four years.',
           'The margin was flat for three years and then fell.']],
         ['Talking to a customer about an open month',
          ['August and October were paid on the fifth.',
           'November was due on the fifth and is not yet paid.',
           'I need a date for it today, and I will ring you the day '
           'before.']],
         ['Saying what you do not know',
          ['The file does not show why the margin halved.',
           'I have asked him and will record his answer in his own words.',
           'My assessment is in the file; the decision is the '
           'committee’s.']]],
phrase_fig_title='TWELVE SENTENCES',
phrase_fig_cap='Twelve sentences. The last group is the one that keeps an '
               'officer out of trouble, because it says where the writing '
               'stops and the deciding starts.',

fluency=dict(title='A file in sixty seconds',
    rubric='Say a whole loan file aloud, four lines and three sentences, in '
           'sixty seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. All four figures every time.',
    point='You can read four years and assess them at the speed of a real '
          'committee morning.',
    content=['Turnover rose from 3.1 million to 6.2 million in four years.',
             'On-time instalments fell from twelve to seven.',
             'Arrears appeared in 2024 and rose by 0.8 million.',
             'That is the highest they have been on this page.',
             'The file does not show why the margin halved.',
             'I am asking for a decision on the limit in January.'],
    words=['the loan file', 'the instalment', 'the arrears',
           'the turnover', 'the credit limit', 'to assess'],
    icons=['chart', 'coin', 'balance', 'star'],
    ask='Which of the four figures fell out first when you had only sixty '
        'seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='WHAT THE LOAN FILE SAYS, ON ONE PAGE',
end_fig_steps=['A loan file is written for four readers, and only one of '
               'them has ever met the customer.',
               'Four years on one page, one line a year, the same lines '
               'for every file.',
               'From and to for the two ends. By for the size. Than for '
               'one year against another.',
               'The highest only when you have read every year on the '
               'page, because one wrong highest costs the whole page.',
               'A figure with no direction on it is a number read aloud, '
               'and a reader cannot act on it.',
               'Say what the file does not show, as a question, and then '
               'go and ask it.',
               'You assess and the committee decides, and an assessment '
               'written as a decision takes away somebody else job.'],
end_fig_cap='The whole of Unit 7 on one page.',
end_fig_note='Seven lines. The sixth is the one that is always left out, '
             'and the last is the one that protects you when the year goes '
             'badly.',
p10_ask='Which of the seven lines would change the next file you write?',
p10_recap=['You can read four years of figures aloud with a direction on '
           'every line, using from, to, by, than and the most.',
           'You can give a whole file in three sentences: what it shows, '
           'what it does not show, and what you are asking for.',
           'You can tell a customer what an open month has done to her '
           'file, with dates instead of opinions.'],
)
