# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=10,
level='B1.2',
allow=['arrears', 'checklist', 'handover', 'obligation', 'outstanding',
       'verdict'],
title='A File That Is Ready',
strap='CEFR B1.2  ·  Grammar: saying a file short, and the nine spines of this '
      'book  ·  What the file shows, what is outstanding, and who has it '
      'now',
threads={'domain': ['the summary', 'the handover', 'the final check'],
         'function': ['saying a file in three sentences',
                      'naming what is outstanding',
                      'handing work to somebody else']},
can_do=['say a whole file in three sentences a stranger can act on',
        'say what is outstanding on a file and who is waiting for it',
        'hand a file over so that it does not come back to you',
        'read a checklist aloud and stop at the item that is not done',
        'use the nine patterns of this book in one piece of work'],
recycles='The whole book. Units 1 to 9, from the question inside a question at the '
         'desk to the second note the day after a deadline.',
prepares='Book 4, where the bank deals with other banks as counterparties '
         'and answers to a board and to people outside it.',

warm=['A colleague hands you a file and says it is ready. What do you check '
      'first?',
      'What is the difference between a file that is finished and a file '
      'that is ready?',
      'You have four minutes to hand over eleven files. What goes in and '
      'what stays out?'],
warm_fig=F.step_sequence('WHAT READY MEANS, IN ORDER',
    ['every question that was asked has a line against it',
     'every figure has a direction on it',
     'every date is a date and not a word like shortly',
     'what is outstanding is named, with who is waiting',
     'the next step has a person and a day against it',
     'somebody who was not there can read it and act'],
    stop_points=[4, 6],
    note='The two stop points are the two tests. One is about what is '
         'missing; the other is about a reader you will never meet.'),
warm_fig_cap='Six tests. A file that passes the first three and fails the '
             'fourth is the commonest file in any branch.',
warm_fig_alt='Ready does not mean nothing is left. It means everything '
             'that is left is written down with a name against it.',
warm_fig2=F.icon_cards('FIVE WORDS OF A FINISHED FILE',
    [('the summary', 'statement'), ('the handover', 'notepair'),
     ('the final check', 'form'), ('the outstanding item',
                                   'counttriangle'),
     ('to sign off', 'signature')], cols=5,
    note='Five words. By the end of this unit you can hand over a file in '
         'four minutes and not get it back.'),
warm_fig2_cap='The words of a finished file.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Two of them are about what is left to do, and they '
              'are not the same thing.',
set=[
 dict(term='the summary', pos='noun', thread='domain',
      definition='the whole file said in three sentences a stranger can act '
                 'on',
      example='A summary is not a short version of everything; it is the '
              'three things a reader has to know.',
      collocation='to write a summary  ·  in summary', recycle=[]),
 dict(term='the handover', pos='noun', thread='domain',
      definition='passing work to another person, with everything they need '
                 'to carry on',
      example='A handover that leaves out one date is a handover that '
              'happens twice.',
      collocation='to hand over  ·  at handover', recycle=[]),
 dict(term='the final check', pos='noun', thread='domain',
      definition='the last reading of a file against the checklist before '
                 'it leaves the branch',
      example='The final check is the checklist read aloud, because '
              'reading it silently is how an item gets missed.',
      collocation='to do a final check  ·  at the final check',
      recycle=[1]),
 dict(term='the outstanding item', pos='noun', thread='domain',
      definition='something that is still to be done, named, with somebody '
                 'waiting for it',
      example='An outstanding item with no name against it will be '
              'outstanding again next month.',
      collocation='an outstanding item  ·  to remain outstanding',
      recycle=[]),
 dict(term='the next step', pos='noun', thread='function',
      definition='the one thing that happens next, with a person and a day '
                 'against it',
      example='The next step is never a department; it is a person and a '
              'date.',
      collocation='the next step  ·  the next step is for', recycle=[]),
 dict(term='the covering note', pos='noun', thread='domain',
      definition='the short note on top of a file that says what it is and '
                 'what is wanted',
      example='A covering note is read by somebody holding eleven other '
              'files, so it is four lines long.',
      collocation='to attach a covering note  ·  under cover of',
      recycle=[]),
 dict(term='the standard', pos='noun', thread='domain',
      definition='what a piece of work has to reach before anybody signs it '
                 'off',
      example='The standard is written down, so nobody has to argue about '
              'whether a file is good enough.',
      collocation='to meet the standard  ·  below the standard',
      recycle=[]),
 dict(term='to sign off', pos='verb', thread='function',
      definition='to say in writing that a piece of work has reached the '
                 'standard',
      example='You sign off what you have read, and you do not sign off '
              'what somebody has told you about.',
      collocation='to sign off a file  ·  signed off by', recycle=[]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A FINISHED FILE',
    [('the summary', 'three sentences a stranger can act on'),
     ('the handover', 'everything the next person needs'),
     ('the final check', 'the checklist, read aloud'),
     ('the outstanding item', 'still to be done, with a name'),
     ('the next step', 'a person and a day'),
     ('the covering note', 'four lines on top'),
     ('the standard', 'what it has to reach'),
     ('to sign off', 'to say in writing that it has')]),
set_fig_title='THE EIGHT WORDS OF A FINISHED FILE',
set_fig_cap='Four words about what is in the file, two about what is left, '
            'and two about the person who says it is ready.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the summary', 'three sentences a stranger can act on'],
           ['the handover', 'everything the next person needs'],
           ['the final check', 'the checklist, read aloud'],
           ['the outstanding item', 'still to be done, with a name'],
           ['the next step', 'a person and a day'],
           ['to sign off', 'to say in writing that it is ready']]),
p1_ask='Which two of the eight are about things that are still not done?',
p1_icons=['statement', 'notepair', 'form', 'signature'],
p1_recap=['Four words about what is in the file: summary, handover, '
          'final check, covering note.',
          'Two about what is left, and two about the person who says it is '
          'ready.'],

receptive=[
 dict(term='the cover sheet', definition='the printed first page that lists '
                                         'what the file contains',
      example='A cover sheet with three boxes empty is a cover sheet that '
              'tells a reader where to start.'),
 dict(term='the sampling check', definition='a check on some files rather '
                                            'than all of them',
      example='A sampling check finds habits, not mistakes, which is why '
              'it is worth more than it looks.'),
 dict(term='the quality review', definition='a reading of finished work '
                                            'against the written standard',
      example='A quality review that never finds anything is a review '
              'nobody is doing properly.'),
 dict(term='the exception list', definition='the written list of files that '
                                            'did not meet the standard and '
                                            'why',
      example='An exception list is short in a good month and honest in a '
              'bad one.'),
 dict(term='the turnaround time', definition='how long a piece of work '
                                             'takes from arriving to '
                                             'leaving',
      example='Turnaround time falls when files stop coming back, not when '
              'people work faster.'),
 dict(term='the rework', definition='work done a second time because it was '
                                    'not right the first time',
      example='Rework is the most expensive thing in any branch and the '
              'least often counted.'),
 dict(term='the service standard', definition='the time and the quality the '
                                              'bank has promised publicly',
      example='A service standard is a promise to strangers, and strangers '
              'remember it.'),
 dict(term='the sign-off sheet', definition='the page that records who '
                                            'approved what, and when',
      example='A sign-off sheet with one name on it and three signatures '
              'needed is an examiner first question.'),
 dict(term='the onward file', definition='the copy that goes on to the next '
                                         'office, with its own covering '
                                         'note',
      example='An onward file is read by somebody who has never heard of '
              'your branch.'),
 dict(term='the closing entry', definition='the last line written on a file '
                                           'before it is put away',
      example='A closing entry says who closed it, when, and what was '
              'still outstanding.'),
],
p2_ask='Which three of these ten are about checking other people work, and '
       'which two are about time?',
p2_recap=['Eight terms you can now use, from the summary to to sign off.',
          'Ten more you can recognise, from the cover sheet to the closing '
          'entry.'],

g_point='saying a file short, and the nine patterns of this book',
g_source='Barada Bank, file standards, section 1',
g_rule=['Say the whole thing in one sentence with in short: in short, the '
        'file is ready except for one address.',
        'Put two facts in one sentence with shows that … and that: the file '
        'shows that turnover rose and that payment slowed.',
        'Name what is left with what is outstanding is: what is outstanding '
        'is the street number, which the customer gives us on Thursday.',
        'Give a verdict on readiness with it is ready for: it is ready for '
        'the committee on Monday.',
        'Use the nine patterns of this book inside those four frames: '
        'questions inside questions, present perfect, the passive, reported speech, '
        'formal register, sequence words, comparatives, the past '
        'continuous, and obligation.'],
g_fig=('TWO WAYS TO HAND OVER THE SAME FILE', 'AS A STORY',
       ['I have been working on this one for a while.',
        'There were some problems with the address.',
        'The customer is quite difficult about it.',
        'It should be all right by next week, I think.'],
       'AS A SUMMARY',
       ['In short, the file is ready except for one address line.',
        'The file shows that every question has been answered and that one '
        'is outstanding.',
        'What is outstanding is the street number; the customer gives it '
        'to us on Thursday.',
        'It is ready for the committee on Monday if that line is in by '
        'Thursday.'],
       'four sentences about me',
       'four sentences about the file'),
g_fig_cap='The right column is the same handover with the speaker taken '
          'out and the days put in.',
g_mnemonic_title='IN SHORT, SHOWS THAT, OUTSTANDING, READY FOR',
g_mnemonic=[('In short, …', 'the whole thing in one sentence',
             'In short, the file is ready except for one address line.',
             'statement'),
            ('… shows that … and that …', 'two facts in one sentence',
             'The file shows that turnover rose and that payment slowed.',
             'chart'),
            ('What is outstanding is …', 'what is left, with a name',
             'What is outstanding is the street number, which the '
             'customer gives us on Thursday.', 'counttriangle'),
            ('It is ready for …', 'the verdict on readiness',
             'It is ready for the committee on Monday.', 'signature')],
g_mnemonic_cap='Four frames in the order a handover is said. The third is '
               'the one people leave out when they are tired.',
g_mnemonic_note='In short, shows that, what is outstanding, ready for. '
                'Four sentences and a whole file has moved.',
g_tasks=[
 dict(kind='gap', rubric='Write the missing word, and say which of the four '
                         'frames you have used.',
      example='In ____________ , the file is ready except for one line.  '
              '→  short',
      how='Ask whether the sentence gives the whole, two facts, what is '
          'left, or the verdict.',
      pairs=[['In ____________ , the file is ready except for one line.',
              'short'],
             ['The file ____________ that turnover rose and that payment '
              'slowed.', 'shows'],
             ['The one ____________ item is the street number.',
              'outstanding'],
             ['It is ____________ for the committee on Monday.', 'ready'],
             ['The next ____________ is for the customer to telephone on '
              'Thursday.', 'step'],
             ['Everything else has been ____________ off.', 'signed']]),
 dict(kind='short', rubric='Rewrite each story sentence as a summary '
                           'sentence, and say what you took out.',
      example='I have been working on this for a while.  →  In short, the '
              'file is ready except for one address line.',
      how='Take yourself out and put a day in. One sentence each.',
      pairs=[['I have been working on this one for a while.',
              'In short, the file is ready except for one address line'],
             ['There were some problems with the address.',
              'What is outstanding is the street number'],
             ['The customer is quite difficult about it.',
              'The customer gives us the street number on Thursday'],
             ['It should be all right by next week, I think.',
              'It is ready for the committee on Monday']]),
 dict(kind='order', rubric='Put the four sentences of a handover in the '
                           'order they are said, and say which frame each '
                           'one is.',
      example='it is ready for the committee  →  fourth',
      how='Look for in short, shows that, what is outstanding, ready for.',
      pairs=[['In short, the file is ready except for one address line.',
              '1'],
             ['The file shows that every question has been answered and '
              'that one is outstanding.', '2'],
             ['What is outstanding is the street number, which the '
              'customer gives us on Thursday.', '3'],
             ['It is ready for the committee on Monday.', '4']]),
 dict(kind='sort', rubric='Sort each sentence into the pattern from this '
                          'book that it uses, and say which unit taught '
                          'it.',
      example='Could you tell me what the money is for?  →  a question '
              'inside a question',
      how='Nine patterns, and six sentences. Say the unit number aloud.',
      pairs=[['Could you tell me what the money is for?',
              'a question inside a question'],
             ['The payment was routed through Frankfurt.',
              'the passive with through'],
             ['He said that he would send it on Tuesday.',
              'reported speech'],
             ['Only when the papers are in order is the credit paid.',
              'sequence words with the passive'],
             ['Arrears are higher than they have ever been.',
              'a comparative'],
             ['I was checking the entries when I noticed it.',
              'the past continuous with the past simple']]),
],
p3_ask='Which of the four frames is the one you would leave out if you were '
       'in a hurry, and what would it cost?',
p3_icons=['statement', 'chart', 'counttriangle', 'signature'],
p3_recap=['Four frames: in short, shows that, what is outstanding, ready '
          'for.',
          'Nine patterns from nine units, and all of them live inside those '
          'four sentences.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      how='The eight terms are on the preview page.',
      example='Three sentences a stranger can act on.  →  summary',
      pairs=[['Three sentences a stranger can act on make the '
              '____________ .', 'summary'],
             ['Passing work on with everything the next person needs is a '
              '____________ .', 'handover'],
             ['The last reading of a file before it leaves is the final '
              '____________ .', 'check'],
             ['Something still to be done, with a name against it, is an '
              'outstanding ____________ .', 'item'],
             ['A person and a day is what makes a ____________ .',
              'next step'],
             ['The four lines on top of the file are the ____________ .',
              'covering note'],
             ['What the work has to reach before anybody signs it is the '
              '____________ .', 'standard'],
             ['To say in writing that it has reached the standard is to '
              '____________ .', 'sign off']]),
 dict(kind='odd', rubric='Circle the one that does not belong, and say what '
                         'the other three have in common.',
      how='Say the whole group aloud first.',
      example='Thursday · the fifth · by Monday · soon  →  soon',
      pairs=[['Thursday · the fifth · by Monday · soon', 'soon'],
             ['the summary · the covering note · the final check · the '
              'standard', 'the standard'],
             ['the outstanding item · the next step · the handover · the '
              'rework', 'the handover'],
             ['to sign off · to read · to check · to assume', 'to assume']]),
 dict(kind='match', rubric='Match the term with the question it answers.',
      how='Say the whole sentence, not only the word.',
      example='the next step  —  who does what, and by when?',
      pairs=[['the summary', 'what does a stranger need to know?'],
             ['the final check', 'has anything been missed?'],
             ['the outstanding item', 'what is still not done?'],
             ['the next step', 'who does what, and by when?'],
             ['the standard', 'how good does it have to be?'],
             ['to sign off', 'who says it is ready?']]),
 dict(kind='short', rubric='Answer about the work in your own branch, in a '
                           'few words, and say why that is so.',
      how='Answer about the files you hand over in your own practice.',
      example='What comes back to you most often?  (your own answer)',
      pairs=[['What kind of file comes back to you most often?',
              'your own answer'],
             ['Is there a written checklist where you work?',
              'your own answer'],
             ['Who signs off a file in your branch?', 'your own answer'],
             ['How long does a handover take at the end of your day?',
              'your own answer']]),
 dict(kind='tf', rubric='True or false, and say which word in the sentence '
                        'settles it.',
      how='One sentence each. Correct the false ones out loud.',
      example='A ready file has nothing left to do on it.  →  false',
      pairs=[['A ready file has nothing left to do on it.', 'false'],
             ['An outstanding item needs a name against it.', 'true'],
             ['A next step may be a department rather than a person.',
              'false'],
             ['You may sign off work you have not read.', 'false'],
             ['A checklist is best read aloud.', 'true'],
             ['A covering note should be as full as possible.', 'false']]),
],
p4_ask='Which of the eight terms do people in your branch use loosely?',
p4_recap=['Five drills on the eight terms, including the difference between '
          'an outstanding item and a next step.',
          'Ready means everything left is written down with a name and a '
          'day against it.'],

listen_intro='Three recordings. A handover at the end of a day, a customer '
             'who wants one sentence, and a manager reading out a list of '
             'items that have nobody against them.',
listening=[
 dict(title='Eleven files in four minutes',
      genre='end-of-day handover',
      speakers=['Araxi Boghossian', 'Bassel Ayoub'],
      what='Araxi is away for three days from tomorrow. She has eleven '
           'files to hand to Bassel and four minutes to do it.',
      point='A handover is four sentences a file, not a story about the '
            'week.',
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
               how='Two sentences each, in pairs. Then listen and check.',
               items=['What do you ask for when somebody hands you work?',
                      'What makes a handover take longer than it should?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say whether that '
                 'line gives a person or a day.',
          example='What is outstanding is the street ____________ .  →  '
                  'number',
          pairs=[['In ____________ , it is ready for the committee on '
                  'Monday.', 'short'],
                 ['It shows that turnover rose and that payment '
                  '____________ in October.', 'slowed'],
                 ['What is outstanding is the street ____________ .',
                  'number'],
                 ['Then the next ____________ is yours.', 'step'],
                 ['He signs it on the ____________ , every month.',
                  'fifteenth'],
                 ['It is on the ____________ note, four lines, on top.',
                  'covering']]),
         'post': dict(kind='short',
          rubric='Answer in a few words, and say why Bassel asked for '
                 'that.',
          example='What did Bassel ask about Thursday?  (what he does if '
                  'nothing comes)',
          pairs=[['What did Bassel ask about Thursday?',
                  'what he does if no number comes'],
                 ['Why was when he comes in not good enough?',
                  'it is not a day'],
                 ['Whose is the second note on the Haddad file?',
                  'Araxi, today at five'],
                 ['Why does Araxi hand over in fours?',
                  'by the ninth file nobody is listening']])},
      script=[
       ['Araxi', 'Eleven files. I will do them in fours. Stop me if a date '
                 'is missing.'],
       ['Bassel', 'Go on. I am writing.'],
       ['Araxi', 'Zein and Company. In short, it is ready for the committee '
                 'on Monday.'],
       ['Araxi', 'The file shows that turnover rose and that payment slowed '
                 'in October.'],
       ['Araxi', 'What is outstanding is the street number. Mrs Zein gives '
                 'it to us on Thursday.'],
       ['Bassel', 'And if Thursday comes and there is no number?'],
       ['Araxi', 'Then the next step is yours. Telephone her on Friday '
                 'morning and write it down.'],
       ['Bassel', 'Good. That is a person and a day. Next one.'],
       ['Araxi', 'Haddad. In short, it is not ready, and it will not be '
                 'ready this week.'],
       ['Bassel', 'What is outstanding?'],
       ['Araxi', 'Two things. The signed form, and the second note on last '
                 'Tuesday escalation.'],
       ['Bassel', 'Who has the form?'],
       ['Araxi', 'He has it. He signs it when he comes in.'],
       ['Bassel', 'That is not a day. When does he come in?'],
       ['Araxi', 'You are right. He comes in on the fifteenth, every month, '
                 'to pay.'],
       ['Bassel', 'The fifteenth. Now I can leave it and not worry about '
                  'it.'],
       ['Araxi', 'And the second note is mine. I write it before I go, '
                 'today, at five.'],
       ['Bassel', 'Write it on the covering note, not only in your head.'],
       ['Araxi', 'It is on the covering note. Four lines, on top of the '
                 'file.'],
       ['Bassel', 'Then I have two names and two dates. Carry on with the '
                  'next four.'],
       ['Araxi', 'This is why I do fours. By the ninth file nobody is '
                 'listening any more.'],
       ['Bassel', 'By the ninth file I am writing, which is not the same '
                  'thing.'],
       ['Araxi', 'Then I read the checklist aloud at the end, and you stop '
                 'me where it is empty.'],
       ['Bassel', 'That is how we found the missing form in September. Read '
                  'it slowly.']],
      conv_lines=[['L', 'What is outstanding is the street number. She '
                        'gives it to us on Thursday.'],
                  ['R', 'And if Thursday comes and there is no number?'],
                  ['L', 'Then telephone her on Friday morning and write the '
                        'call down.']],
      conv_cap='The question that turns an outstanding item into a next '
               'step.',
      conv_note='Notice that Bassel does not ask what happened. He asks '
                'what he does if nothing happens.',
      fig=F.mini_table('WHAT BASSEL WROTE DOWN',
          ['file', 'outstanding', 'who', 'when'],
          [['Zein and Company', 'street number', 'Mrs Zein', 'Thursday'],
           ['Zein and Company', 'telephone call', 'Bassel', 'Friday a.m.'],
           ['Haddad', 'signed form', 'the customer', 'the fifteenth'],
           ['Haddad', 'second note', 'Araxi', 'today, five o clock']],
          highlight=[3]),
      fig_cap='Four lines, two files. Every line has a name and a day. The '
              'highlighted line is the one Bassel had to ask for twice.'),
 dict(title='The customer who wants one sentence',
      genre='customer telephone call',
      speakers=['Delal Osman', 'Mrs Zein'],
      what='Mrs Zein has four minutes between two meetings. She wants to '
           'know where her file is.',
      point='A summary for a customer ends with what the customer has to '
            'do.',
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
               how='Two sentences each, in pairs.',
               items=['What does a customer ask when they telephone about a '
                      'file?',
                      'What do they not want to hear?']),
      **{'while': dict(kind='order',
          rubric='Listen and put the four sentences in the order Delal says '
                 'them, then say which frame each one is.',
          example='Nothing else is waiting on you.  →  fourth',
          pairs=[['In short, it is ready for the committee on Monday, '
                  'except for one line.', '1'],
                 ['The file shows that turnover rose and that payment '
                  'slowed.', '2'],
                 ['What is outstanding is the street number of the new '
                  'shop.', '3'],
                 ['Nothing else is waiting on you.', '4']]),
         'post': dict(kind='short',
          rubric='Answer in a few words, and say why Mrs Zein asked for '
                 'it.',
          example='What did Mrs Zein stop Delal to ask for?  (what is '
                  'wanted from her)',
          pairs=[['What did Mrs Zein stop Delal to ask for?',
                  'what is wanted from her'],
                 ['What two things does Mrs Zein owe the bank?',
                  'the street number and two lines on slow payment'],
                 ['Where do the two things go in the letter?',
                  'at the bottom, numbered'],
                 ['What does Delal do if Thursday brings nothing?',
                  'telephones her on Friday morning']])},
      script=[
       ['Mrs Zein', 'I have four minutes. Where is my file?'],
       ['Delal', 'In short, it is ready for the committee on Monday, except '
                 'for one line.'],
       ['Mrs Zein', 'Which line?'],
       ['Delal', 'The street number of the new shop. We have the street, '
                 'not the number.'],
       ['Mrs Zein', 'Is that all? I thought there was trouble with the '
                    'figures.'],
       ['Delal', 'There is none. The file shows that turnover rose and that '
                 'payment slowed.'],
       ['Mrs Zein', 'Payment slowed because of one customer of mine. He is '
                    'paying now.'],
       ['Delal', 'Then say that to the committee in writing. Two lines are '
                 'enough.'],
       ['Mrs Zein', 'You want me to write to the committee?'],
       ['Delal', 'Write to me, and I put it on the file with your name on '
                 'it.'],
       ['Mrs Zein', 'Good. And the number. Thursday, when I am at the '
                    'shop.'],
       ['Delal', 'Thursday. If it does not come, I telephone you on Friday '
                 'morning.'],
       ['Mrs Zein', 'Do not tell me the history of the file. Tell me what '
                    'you want from me.'],
       ['Delal', 'Two things. The street number on Thursday, and two lines '
                 'on the slow payment.'],
       ['Mrs Zein', 'That I can remember. Send it to me in writing as '
                    'well.'],
       ['Delal', 'It goes out today. Four lines, with the two things at the '
                 'bottom.'],
       ['Mrs Zein', 'Why at the bottom?'],
       ['Delal', 'Because that is where people look when they are in a '
                 'hurry, as you are.'],
       ['Mrs Zein', 'You have been reading my letters. Monday, then.'],
       ['Delal', 'One more thing. Put the shop number in a message, not in '
                 'a telephone call.'],
       ['Mrs Zein', 'Why? You will write it down either way.'],
       ['Delal', 'Because then the number comes from you, in your own '
                 'words, and nobody can mishear it.'],
       ['Delal', 'Monday for the committee. Thursday for the number. '
                 'Nothing else is waiting on you.'],
       ['Mrs Zein', 'That sentence is the one I wanted at the beginning.'],
       ['Delal', 'It is at the beginning of the letter. On the telephone I '
                 'say it twice.']],
      conv_lines=[['L', 'Do not tell me the history. Tell me what you want '
                        'from me.'],
                  ['R', 'Two things. The street number on Thursday, and two '
                        'lines on the slow payment.']],
      conv_cap='The customer asks for the third sentence, not the first.',
      conv_note='Two things, numbered. A customer in a hurry can hold two '
                'and will not hold four.',
      fig=F.contrast('TWO ANSWERS TO WHERE IS MY FILE',
          'THE HISTORY',
          ['It came in at the end of September.',
           'There were one or two questions about the figures.',
           'We have been waiting for one thing and another.',
           'It should go to the committee this month.'],
          'THE SUMMARY',
          ['In short, it is ready for Monday, except for one line.',
           'The file shows that turnover rose and that payment slowed.',
           'What is outstanding is the street number, which you give us on '
           'Thursday.',
           'Nothing else is waiting on you.'],
          'four sentences about us', 'four sentences she can act on'),
      fig_cap='The right column is twelve words longer and saves a second '
              'telephone call.'),
 dict(title='The item nobody put a name against',
      genre='review meeting',
      speakers=['Mazen Dib', 'Araxi Boghossian'],
      what='Mazen has the branch list of outstanding items. Nine of the '
           'nineteen have no name against them.',
      point='An outstanding item with no name and no day is not an item.',
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
               how='Two sentences each, in pairs.',
               items=['Who keeps the list of outstanding work where you '
                      'are?',
                      'What happens to an item that nobody owns?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing figure, then say what that '
                 'figure tells you.',
          example='____________ items on the list.  →  nineteen',
          pairs=[['____________ items on the list.', 'nineteen'],
                 ['____________ have a name against them.', 'ten'],
                 ['Of the nine with no name, ____________ have a date.',
                  'three'],
                 ['____________ of them were on last month list as well.',
                  'six'],
                 ['One of them has been there since ____________ .',
                  'August']]),
         'post': dict(kind='short',
          rubric='Answer in a few words, and say why that works.',
          example='What does Mazen write against the six?  (his own name, '
                  'with Friday)',
          pairs=[['What does Mazen write against the six?',
                  'his own name, with Friday'],
                 ['What does he expect to happen next week?',
                  'five of them carry somebody else name'],
                 ['What does he do with the item from August?',
                  'he closes it'],
                 ['Why does the new list get read aloud?',
                  'people hear their own names']])},
      script=[
       ['Mazen', 'Nineteen items on the list. Ten have a name against them. '
                 'Nine do not.'],
       ['Araxi', 'And of the nine, how many have a date?'],
       ['Mazen', 'Three. Which means six items are on a list and nothing '
                 'more.'],
       ['Araxi', 'Six of them were on last month list as well. I checked '
                 'this morning.'],
       ['Mazen', 'All six?'],
       ['Araxi', 'All six, in the same words. One has been there since '
                 'August.'],
       ['Mazen', 'Then the list is not a list. It is where work goes to be '
                 'forgotten.'],
       ['Araxi', 'The ones with names move. I have watched it for three '
                 'months.'],
       ['Mazen', 'Read me the first of the six.'],
       ['Araxi', 'Check the address on the Haddad file.'],
       ['Mazen', 'Whose address, and by when? That is the whole trouble in '
                 'six words.'],
       ['Araxi', 'Nobody knows. It was written by somebody who has left.'],
       ['Mazen', 'Then I put my own name against it, with Friday, and read '
                 'it out next week.'],
       ['Araxi', 'Your name against all six?'],
       ['Mazen', 'All six today. Next week five of them have somebody else '
                 'name on them.'],
       ['Araxi', 'Because people take an item with a name on it, and not '
                 'one with none.'],
       ['Mazen', 'Yes. An item with my name on it is a question to me, and '
                 'I answer questions.'],
       ['Araxi', 'What about the one from August?'],
       ['Mazen', 'That one I close. Either it matters today or it never '
                 'mattered.'],
       ['Araxi', 'And if it matters, somebody writes it again, with a name '
                 'this time.'],
       ['Mazen', 'Then the list is twelve items long and all twelve move. '
                 'Shorter is better.'],
       ['Araxi', 'I will send the new list out at four, with the names on '
                 'it.'],
       ['Mazen', 'Read it aloud at the morning meeting. People hear their '
                 'own names.']],
      conv_lines=[['L', 'Read me the first of the six.'],
                  ['R', 'Check the address on the Haddad file.'],
                  ['L', 'Whose address, and by when? That is the whole '
                        'trouble in six words.']],
      conv_cap='Six words that look like work and are not.',
      conv_note='Mazen tests an item with two questions: whose, and by '
                'when. An item that cannot answer both is not an item.',
      fig=F.mini_table('NINETEEN ITEMS, READ TWO WAYS',
          ['', 'items', 'moved last month'],
          [['with a name and a date', '10', '9'],
           ['with a date, no name', '3', '1'],
           ['with neither', '6', '0']],
          highlight=[3]),
      fig_cap='The highlighted row was the same in August. Six items, none '
              'of them moved.'),
],

read_intro='Three readings. What ready means, the four sentences that move '
           'a file, and a branch that counted what came back to it.',
reading=[
 dict(title='What ready means',
      genre='standards note',
      fig=F.contrast('TWO FILES WITH THE SAME WORK IN THEM',
          'NOT READY',
          ['three questions with no line against them',
           'turnover 6.2 million, with no direction on it',
           'the address to follow in due course',
           'the next step: with the credit office'],
          'READY',
          ['every question answered or named as outstanding',
           'turnover rose from 4.9 to 6.2 million',
           'the street number, from the customer, Thursday',
           'the next step: Osman telephones Friday morning'],
          'a reader has to telephone you', 'a reader can act'),
      fig_cap='The same file, twice. The right-hand column has one thing '
              'outstanding and is the ready one.',
      source='Barada Bank, file standards, section 1',
      source_tier='internal',
      point='Ready does not mean nothing is left. It means everything left '
            'is written down with a name and a day.',
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
               how='Two sentences each, in pairs. Then read and check.',
               items=['What do you mean when you say a file is ready?',
                      'Can a file be ready and still have work left on '
                      'it?']),
      **{'while': dict(kind='order',
          rubric='Read and put the six tests of a ready file in the order '
                 'the text gives them, and say which one is about a reader.',
          example='every date is a date and not a word  →  third',
          pairs=[['every question that was asked has a line against it',
                  '1'],
                 ['every figure has a direction on it', '2'],
                 ['every date is a date and not a word like shortly', '3'],
                 ['what is outstanding is named, with the person waiting',
                  '4'],
                 ['the next step has a person and a day against it', '5'],
                 ['the file reads as work, not as a story about the writer',
                  '6']]),
         'post': dict(kind='short',
          rubric='Answer in a few words, and say why the standard is '
                 'written that way.',
          example='What is the whole standard?  (a stranger can read it and '
                  'act)',
          pairs=[['What is the whole standard, in one line?',
                  'a stranger can read it and act on it'],
                 ['Why do the six tests say nothing about length?',
                  'a ready file is often shorter'],
                 ['Which test is failed most often?',
                  'the fourth: the name against the outstanding item'],
                 ['What happens to an item written without a name?',
                  'it sits on a list and nobody believes it is theirs']])},
      text=[
       'People in banks use the word ready loosely. One person means that '
       'they have stopped working on a file. Another means that nothing is '
       'left to do on it. A third means only that it has gone to somebody '
       'else. These are three different things, and a branch where they are '
       'confused is a branch where files come back.',
       'In this bank, ready has one meaning. A file is ready when a person '
       'who was not there can read it and act on it. That is the whole '
       'standard. Everything else in this section is a way of checking it.',
       'There are six tests. First, every question that was asked has a '
       'line against it. Second, every figure has a direction on it: rose, '
       'fell, or stayed the same. Third, every date is a date and not a '
       'word like shortly. Fourth, what is outstanding is named, with the '
       'person who is waiting for it. Fifth, the next step has a person and '
       'a day against it. Sixth, the file reads as work, not as a story '
       'about the person who did it.',
       'Notice what the six tests do not say. They do not say that nothing '
       'is left. Almost no file in a bank has nothing left on it. A credit '
       'waits for one address line. A loan file waits for one signature. An '
       'escalation waits for an answer from somebody who is away. A file '
       'with one thing outstanding can be entirely ready, if that thing is '
       'written down with a name and a day beside it.',
       'The tests also say nothing about length. A ready file is often '
       'shorter than a file that is not ready. The covering note is four '
       'lines. The summary is three sentences. What makes a file usable is '
       'not how much has been written. It is whether a stranger can see, in '
       'twenty seconds, what the file is and what is wanted.',
       'The fourth test is the one that is failed most often. People write '
       'the outstanding item and leave out the name. Then the item sits on '
       'a list for a month. Somebody reads it out at a meeting, and nobody '
       'in the room believes that it is theirs. Write the name. The name is '
       'what makes the item move.']),
 dict(title='Four sentences that move a file',
      genre='training note',
      fig=F.mini_table('FOUR FRAMES AND WHAT EACH ONE SETTLES',
          ['frame', 'what it settles', 'left out, the reader asks'],
          [['In short, …', 'the verdict, with the exception',
            'so is it ready or not?'],
           ['… shows that … and that …', 'the two facts, with a direction',
            'what do the figures do?'],
           ['What is outstanding is …', 'the thing, the person, the day',
            'who is doing that, and when?'],
           ['It is ready for …', 'the reader and the date',
            'ready for whom, by when?']],
          highlight=[3]),
      fig_cap='Four frames, and the question a reader asks when one of them '
              'is missing. The highlighted row is the one most often '
              'dropped.',
      source='Barada Bank, file standards, section 2',
      source_tier='internal',
      point='Four frames carry a summary: in short, shows that, what is '
            'outstanding, it is ready for.',
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
               how='Two sentences each, in pairs.',
               items=['How do you begin when somebody asks you about a '
                      'file?',
                      'What do people put first that should come last?']),
      **{'while': dict(kind='match',
          rubric='Read and match each frame with what it does, and say what '
                 'a summary loses without it.',
          example='In short, …  —  the whole thing, verdict first',
          pairs=[['In short, …', 'the whole thing, verdict first'],
                 ['… shows that … and that … .', 'two facts in one '
                                                 'sentence'],
                 ['What is outstanding is … .', 'the thing, the person, the '
                                                'day'],
                 ['It is ready for … .', 'a reader and a date'],
                 ['rose, fell, stayed the same', 'a direction on a figure'],
                 ['the person who is waiting', 'the half people leave '
                                               'out']]),
         'post': dict(kind='short',
          rubric='Answer in a few words, and say why that frame matters '
                 'most.',
          example='Which frame do people drop when tired?  (the third)',
          pairs=[['Which frame do people drop when they are tired?',
                  'the third, what is outstanding'],
                 ['What does the third frame stop?',
                  'the file coming back'],
                 ['Why is ready on its own not enough?',
                  'ready needs a reader and a date'],
                 ['Where does the pattern of unit nine live in a summary?',
                  'in whose decision the next one is']])},
      text=[
       'A summary is not a short version of a file. It is three or four '
       'sentences chosen so that somebody else can act. Four frames do '
       'almost all of the work, and they are said in a fixed order.',
       'The first is in short. In short, the file is ready for the '
       'committee on Monday, except for one address line. This sentence '
       'gives the whole thing, with the verdict first and the exception '
       'after it. People who begin with the exception leave the listener '
       'waiting for the verdict, and a listener who is waiting does not '
       'hear the middle.',
       'The second frame puts two facts in one sentence: the file shows '
       'that turnover rose and that payment slowed. Two facts, in the same '
       'shape, with no opinion between them. This is where the comparatives '
       'and the trend words of unit seven belong. Say rose, fell, or stayed '
       'the same, and give the figure if you have it.',
       'The third frame names what is left: what is outstanding is the '
       'street number, which the customer gives us on Thursday. There are '
       'two halves here, and both are needed. The first half is the thing. '
       'The second half is the person and the day. An outstanding item '
       'without a person is the commonest fault in branch work, and it is '
       'the reason lists grow.',
       'The fourth frame gives the verdict on readiness: it is ready for '
       'the committee on Monday. Ready for somebody, by some day. Not '
       'ready, which means nothing by itself, but ready for a reader and a '
       'date.',
       'Inside those four sentences live the nine patterns of this book. '
       'The question inside a question of unit one asks the customer for the '
       'missing line. The present perfect of unit two says what has been '
       'done and what has not. The passive of unit three says what was '
       'routed and what was returned. Reported speech of unit four says '
       'what the customer said he would send. The formal register of unit '
       'five is how the covering note reads. The sequence words of unit six '
       'put the stages in order. The comparatives of unit seven give a '
       'figure its direction. The past continuous of unit eight says what '
       'you were doing when you noticed. The obligation language of unit '
       'nine says whose decision the next one is.',
       'The third frame is the one people drop when they are tired. It is '
       'also the only one that stops the file from coming back.']),
 dict(title='The branch that counted what came back',
      genre='branch report',
      fig=F.mini_table('WHAT CAME BACK, BEFORE AND AFTER',
          ['', 'first three months', 'second three months'],
          [['files sent on', '212', '219'],
           ['files that came back', '48', '19'],
           ['for a missing name or date', '31', '4'],
           ['about the credit itself', '8', '11'],
           ['handover, minutes a day', '11', '4']],
          highlight=[3]),
      fig_cap='Five lines. Only the highlighted one changed because of the '
              'checklist; the last one changed because of the first.',
      source='Barada Bank, branch operations review',
      source_tier='internal',
      point='Rework falls when files stop coming back, and files stop '
            'coming back when the checklist is read aloud.',
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
               how='Two sentences each, in pairs.',
               items=['How many files come back to you in a month?',
                      'Does anybody count them where you work?']),
      **{'while': dict(kind='gap',
          rubric='Read and write the missing figure, then say what that '
                 'figure is evidence of.',
          example='____________ files were sent on in three months.  →  '
                  'two hundred and twelve',
          pairs=[['In the first three months ____________ files were sent '
                  'on.', 'two hundred and twelve'],
                 ['____________ of them came back.', 'forty-eight'],
                 ['____________ came back for a missing name or date.',
                  'thirty-one'],
                 ['In the second three months only ____________ came '
                  'back.', 'nineteen'],
                 ['Handovers fell from eleven minutes to ____________ .',
                  'four']]),
         'post': dict(kind='tf',
          rubric='True or false, and say which figure in the text settles '
                 'it.',
          example='Most of the files came back over the credit itself.  →  '
                  'false',
          pairs=[['Most of the forty-eight came back over the credit '
                  'itself.', 'false'],
                 ['Reading the checklist aloud takes longer for one file.',
                  'true'],
                 ['The branch sent on fewer files after the change.',
                  'false'],
                 ['Rework fell to fewer than one file in ten.', 'true'],
                 ['The number on the wall is the number sent on.',
                  'false']])},
      text=[
       'For most of a year this branch did not know how much of its work '
       'was being done twice. Files went on to the credit office and to '
       'head office, and some came back with a question. Nobody counted '
       'them. People remembered the bad weeks and forgot the rest.',
       'In February the branch began to count. Over three months it sent on '
       'two hundred and twelve files. Forty-eight of them came back. That '
       'is almost one file in four, and every one of those forty-eight was '
       'read twice, written twice and handed over twice.',
       'The reasons were plainer than anybody expected. Thirty-one of the '
       'forty-eight came back for a missing name or a missing date. Not a '
       'wrong figure, not a question of judgement: a line that nobody had '
       'filled in. Nine came back because a covering note said that '
       'something would follow in due course. Eight came back for reasons '
       'that were genuinely about the credit itself.',
       'The branch changed two things. The checklist, which had been on the '
       'wall for two years, was read aloud at handover, item by item, with '
       'the file open. And every outstanding item had to carry a name and a '
       'day before the file could leave the branch.',
       'Over the next three months the branch sent on two hundred and '
       'nineteen files. Nineteen came back. Of those nineteen, four were '
       'for a missing name or date and eleven were about the credit itself. '
       'Rework had fallen from almost one file in four to fewer than one in '
       'ten.',
       'The figure that surprised the manager was a different one. '
       'Handovers had been taking about eleven minutes a day. After the '
       'change they took four. Reading a checklist aloud sounds slower than '
       'reading it silently, and for one file it is. But a handover where '
       'nothing has to be explained twice is short, and a handover of '
       'eleven ready files is shorter than a handover of six that are not.',
       'The branch kept one number on the wall. Not the number of files '
       'sent on, which nobody can control, but the number that came back. '
       'It is the only figure in branch work that goes down when the work '
       'gets better.']),
],

speaking=[
 dict(title='Handing over three files in four minutes',
      genre='end-of-day handover',
      point='Four sentences a file, in the same order every time.',
      rubric='Work in pairs. One of you is away for three days and has '
             'files to hand over; the other is taking them. Hand over three '
             'files in four minutes, in your own words.',
      how='Use in short, shows that, what is outstanding is, it is ready '
          'for. The listener writes a name and a day for each file and asks '
          'for whichever is missing.',
      model=[['A', 'In short, the Zein file is ready for the committee on '
                   'Monday.'],
             ['A', 'It shows that turnover rose and that payment slowed in '
                   'October.'],
             ['B', 'What is outstanding?'],
             ['A', 'The street number, which Mrs Zein gives us on '
                   'Thursday.'],
             ['B', 'And if Thursday brings nothing?'],
             ['A', 'Then the next step is yours: telephone her on Friday '
                   'morning.']],
      frame=[['Change this', 'to this'],
             ['I have been working on this one for a while',
              'In short, it is ready for Monday'],
             ['there were problems with the address',
              'what is outstanding is the street number'],
             ['he will sign it when he comes in',
              'he signs it on the fifteenth'],
             ['it should be all right by next week',
              'it is ready for the committee on Monday']],
      checklist=['four sentences a file, in the fixed order',
                 'every outstanding item has a person',
                 'every date is a date, not a word',
                 'the listener never has to ask what happens if nothing '
                 'comes',
                 'no sentence about how long you spent on it'],
      conv=['Araxi Boghossian', 'Bassel Ayoub'],
      conv_lines=[['L', 'What is outstanding is the signed form.'],
                  ['R', 'Who has it, and when does he come in?'],
                  ['L', 'He signs it on the fifteenth, when he pays the '
                        'instalment.']],
      conv_note='The listener job is to ask for the half that is missing: '
                'the person, or the day.',
      ask='Which of your own files would come back to you, and which line '
          'is the reason?',
      icons=['notepair', 'counttriangle', 'calendar', 'person'],
      fig=F.phrase_box('FOUR SENTENCES, IN ORDER',
          [('the whole thing', ['In short, it is ready for Monday.',
                                'In short, it is not ready this week.']),
           ('two facts', ['It shows that turnover rose and that payment '
                          'slowed.',
                          'It shows that every question has a line against '
                          'it.']),
           ('what is left', ['What is outstanding is the street number.',
                             'What is outstanding is the second note.']),
           ('the verdict', ['It is ready for the committee on Monday.',
                            'It is ready for your signature today.'])],
          note='Say them in this order even when the listener interrupts. '
               'Go back to the frame you were on.'),
      fig_cap='Eight sentences. Two for each frame, so you can hear the '
              'shape without the content.'),
 dict(title='Where is my file?',
      genre='customer telephone call',
      point='A customer summary ends with what the customer has to do.',
      rubric='In pairs. One of you is a customer with four minutes between '
             'two meetings; the other answers the telephone. Give the '
             'summary in three sentences, finish with what the customer has '
             'to do, and say why you put it last.',
      how='The customer may interrupt once to say: tell me what you want '
          'from me. The answer must already be coming.',
      model=[['A', 'In short, it is ready for the committee on Monday, '
                   'except for one address line.'],
             ['A', 'The file shows that turnover rose and that payment '
                   'slowed.'],
             ['B', 'Tell me what you want from me.'],
             ['A', 'Two things. The street number on Thursday, and two '
                   'lines on the slow payment.'],
             ['A', 'Nothing else is waiting on you.']],
      frame=[['Change this', 'to this'],
             ['we are waiting for one thing and another',
              'what is outstanding is the street number'],
             ['I will look into it for you',
              'I telephone you on Friday morning'],
             ['there was a question about the figures',
              'the file shows that turnover rose and that payment slowed'],
             ['it will go to the committee this month',
              'it goes to the committee on Monday']],
      checklist=['three sentences before the customer asks again',
                 'the verdict first, the exception after it',
                 'the last sentence is what the customer has to do',
                 'nothing else is waiting on you, said out loud',
                 'no history of the file'],
      conv=['Delal Osman', 'Mazen Dib'],
      conv_lines=[['L', 'Do not tell me the history. Tell me what you want '
                        'from me.'],
                  ['R', 'Two things. The street number on Thursday, and two '
                        'lines on the payment.']],
      conv_note='Two things, numbered. A customer in a hurry can hold two '
                'and will not hold four.',
      ask='Which customer in your own branch asks for the third sentence '
          'first?',
      icons=['phone', 'statement', 'counttriangle', 'tick'],
      fig=F.step_sequence('A FOUR-MINUTE TELEPHONE CALL',
          ['the verdict, with the exception after it',
           'the two facts, in the same shape',
           'what is outstanding, with the day',
           'what the customer has to do, numbered',
           'nothing else is waiting on you'],
          stop_points=[4],
          note='The stop point is the only sentence the customer will '
               'repeat to somebody else.'),
      fig_cap='Five moves. The fourth is the one the customer writes '
              'down.'),
 dict(title='Nine items and no names',
      genre='review meeting briefing',
      point='Reading a list aloud is how an item without a name is found.',
      rubric='In threes. One of you has the branch list of outstanding '
             'items; read six of them aloud. The others stop you at any '
             'item with no person or no day, and say why it will not move.',
      how='The reader may not defend an item. They either name somebody or '
          'write their own name against it.',
      model=[['A', 'Item four: check the address on the Haddad file.'],
             ['B', 'Whose address, and by when?'],
             ['A', 'Nobody is named. I put my own name against it, with '
                   'Friday.'],
             ['B', 'Item five?'],
             ['A', 'Chase the second note on the Zein escalation. That one '
                   'is Araxi, by five today.']],
      frame=[['Change this', 'to this'],
             ['check the address on the Haddad file',
              'Bassel checks the Haddad address by Friday'],
             ['chase the second note',
              'Araxi writes the second note today at five'],
             ['look at the arrears list',
              'Delal reads the arrears list on Monday morning'],
             ['sort out the signature',
              'the customer signs on the fifteenth, when he pays']],
      checklist=['every item read aloud, word for word',
                 'the two questions asked each time: whose, and by when',
                 'no item defended, only named or taken',
                 'an item from two months ago is closed or rewritten',
                 'the new list goes out the same day'],
      conv=['Mazen Dib', 'Nour Tannous'],
      conv_lines=[['L', 'Check the address on the Haddad file.'],
                  ['R', 'Whose address, and by when?'],
                  ['L', 'Nobody. Then it is mine, by Friday.']],
      conv_note='Six words that look like work. The two questions take four '
                'seconds and save a month.',
      ask='How many items on the list in your own branch have nobody '
          'against them?',
      icons=['form', 'person', 'calendar', 'cross'],
      fig=F.mini_table('TWO QUESTIONS, NINETEEN ITEMS',
          ['item', 'whose?', 'by when?', 'moves?'],
          [['check the address', 'nobody', 'nobody', 'no'],
           ['chase the second note', 'Araxi', 'today, five', 'yes'],
           ['look at the arrears', 'nobody', 'Monday', 'rarely'],
           ['Delal reads the arrears', 'Delal', 'Monday a.m.', 'yes']],
          highlight=[1]),
      fig_cap='The highlighted item has been on the list since August in '
              'the same six words.'),
],
writing=[
 dict(title='The file summary',
      genre='file summary',
      point='Three sentences at the top of a file, for a reader who has '
            'never seen it.',
      rubric='Write the three-sentence summary that goes at the top of a '
             'loan file going to the committee on Monday.',
      how='Use the three frames. Keep it under sixty words. No sentence '
          'about who did the work.',
      prompts=['a loan file with one address line missing',
               'a credit file with one difference not yet answered',
               'an escalation with no answer after the deadline'],
      scaffold=['In short, …, except for …',
                'The file shows that … and that … .',
                'What is outstanding is …, which … gives us on … .'],
      model=['In short, this file is ready for the committee on Monday, '
             'except for one address line.',
             'The file shows that turnover rose from 4.9 to 6.2 million and '
             'that payment slowed by eleven days in October.',
             'What is outstanding is the street number of the new shop, '
             'which the customer gives us on Thursday the fourteenth.'],
      checklist=['three sentences, under sixty words',
                 'the verdict in the first sentence',
                 'two facts in the second, with figures',
                 'the outstanding item with a person and a day',
                 'nothing about who did the work or how long it took'],
      icons=['statement', 'chart', 'counttriangle'],
      fig=F.form_annotated('FILE SUMMARY', 'top sheet, loan file',
          [('file', 'Zein and Company — working capital'),
           ('for', 'credit committee, Monday 17th'),
           ('in short', 'ready, except for one address line'),
           ('shows that', 'turnover 4.9 to 6.2m; payment +11 days'),
           ('outstanding', 'street number — customer — Thursday 14th'),
           ('next step', 'Osman telephones Friday a.m. if not received'),
           ('prepared by', 'D. Osman, 11th')],
          callouts=[(3, 'two facts, both with a direction'),
                    (4, 'the thing, the person, the day')],
          note='Seven lines. A committee member reads this and nothing '
               'else before the meeting.'),
      fig_cap='The two callouts are the two lines that are most often half '
              'written.'),
 dict(title='The covering note',
      genre='covering note',
      point='Four lines on top of a file, for somebody holding eleven other '
            'files.',
      rubric='Write the four-line covering note that goes on top of a file '
             'sent to the credit office.',
      how='Four lines. What it is, what is wanted, what is outstanding, by '
          'when. Formal register, as in unit five.',
      prompts=['a file going on to the credit office',
               'a file going back to the branch with a question',
               'a file going to head office after an escalation'],
      scaffold=['This file is …',
                'We are asking the credit office to … .',
                'Outstanding: …, with … , by … .',
                'We should be grateful for your decision by … .'],
      model=['This file is a request for a working capital limit of '
             '40 million from Zein and Company.',
             'We are asking the credit office to consider the limit at the '
             'meeting of Monday the seventeenth.',
             'Outstanding: the street number of the new shop, which the '
             'customer provides on Thursday the fourteenth.',
             'We should be grateful for your decision by Friday the '
             'twenty-first.'],
      checklist=['four lines and no more',
                 'the first line says what the file is',
                 'the second says what is wanted, of whom',
                 'the third is the outstanding item, with a person and a '
                 'day',
                 'the fourth gives a date for the answer'],
      icons=['envelope', 'openform', 'calendar'],
      fig=F.contrast('TWO COVERING NOTES',
          'EIGHT LINES',
          ['Please find enclosed the file of Zein and Company.',
           'This has been with us since the end of September.',
           'There were one or two questions about the figures.',
           'We hope you will be able to look at it this month.'],
          'FOUR LINES',
          ['This file is a request for a limit of 40 million.',
           'We are asking the credit office to consider it on Monday the '
           'seventeenth.',
           'Outstanding: the street number, from the customer, Thursday the '
           'fourteenth.',
           'We should be grateful for your decision by Friday the '
           'twenty-first.'],
          'nothing to act on', 'four dates and one name'),
      fig_cap='The right-hand note is one line shorter and answers every '
              'question the reader has.'),
 dict(title='The letter that ends with two things',
      genre='customer letter',
      point='A customer letter ends with what the customer has to do, '
            'numbered.',
      rubric='Write the letter to a customer whose file goes to the '
             'committee on Monday and who owes you two things.',
      how='Four short paragraphs. The two things go at the bottom, '
          'numbered. Formal register throughout.',
      prompts=['a customer who owes an address line and an explanation',
               'a customer who owes a signature and a figure',
               'a customer who owes nothing and should be told so'],
      scaffold=['Dear …,',
                'Your request … on Monday … .',
                'The file shows that … and that … .',
                'Two things are outstanding: 1. … 2. … .',
                'Nothing else is waiting on you.'],
      model=['Dear Mrs Zein,',
             'Your request for a working capital limit goes to the '
             'credit committee on Monday the seventeenth.',
             'The file shows that turnover rose from 4.9 to 6.2 million and '
             'that payment from your customers slowed by eleven days in '
             'October.',
             'Two things are outstanding. 1. The street number of the new '
             'shop, by Thursday the fourteenth. 2. Two lines from you on '
             'the slower payment, by the same day.',
             'Nothing else is waiting on you. If the street number has not '
             'reached us by Thursday, I telephone you on Friday morning.',
             'Yours sincerely, D. Osman, Relationship Officer'],
      checklist=['the date of the decision in the first paragraph',
                 'two facts with figures in the second',
                 'the outstanding items numbered at the bottom',
                 'nothing else is waiting on you, written out',
                 'what you do if nothing comes, with a day'],
      icons=['envelope', 'counttriangle', 'tick'],
      fig=F.phrase_box('ENDING A LETTER WITH TWO THINGS',
          [('naming them', ['Two things are outstanding.',
                            'One thing is outstanding.']),
           ('numbering them', ['1. The street number, by Thursday the '
                               'fourteenth.',
                               '2. Two lines on the slower payment, by the '
                               'same day.']),
           ('closing the list', ['Nothing else is waiting on you.',
                                 'Nothing further is required from you at '
                                 'this stage.']),
           ('the fallback', ['If it has not reached us by Thursday, I '
                             'telephone you on Friday morning.'])],
          note='The fallback is what stops a second letter in ten days.'),
      fig_cap='Four moves at the foot of a letter. The last one is the one '
              'customers remember.'),
],

cases_intro='Three cases. A file that is nearly ready, a morning of '
            'handovers, and a signature somebody wants you to put on work '
            'you have not read.',
cases=[
 dict(title='Nearly ready',
      tier='B',
      who=['Delal Osman', 'Mazen Dib'],
      point='Nearly ready is not a state. Either the outstanding item has a '
            'name and a day, or the file is not ready.',
      situation=['It is Thursday afternoon and the credit committee meets '
                 'on Monday. Delal has a file she calls nearly ready. Mazen '
                 'has to decide tonight whether it goes in the papers.',
                 'Everything on the checklist has a line against it except '
                 'one. The customer who owes that line is away until the '
                 'middle of next week.'],
      facts=['the file has been with the branch since the end of September',
             'every question on the checklist has a line against it except '
             'one',
             'the missing line is the street number of a new shop',
             'the customer said on Tuesday that she would send it',
             'she has not sent it, and she is away until Thursday next week',
             'the papers for the committee go out tonight at six',
             'a file that goes in without the address can be approved with '
             'a condition'],
      question='Does the file go in tonight, and what does the summary say '
               'about the missing line?',
      questions=['What is the difference between nearly ready and ready '
                 'here?',
                 'What does the summary say about the missing line if the '
                 'file goes in tonight?',
                 'Whose decision is it whether the file goes in at all?'],
      how='In pairs, ten minutes. One of you argues for tonight and one for '
          'next month. Then write the one sentence that goes in the summary '
          'about the missing line.',
      ask='Which is worse for the customer: a month lost, or a yes with a '
          'condition written on it?',
      words=['the summary', 'the outstanding item', 'the next step',
             'to sign off', 'the standard'],
      language=[['The verdict',
                 ['In short, the file is ready for Monday, except for one '
                  'address line.']],
                ['What is outstanding',
                 ['What is outstanding is the street number, which the '
                  'customer gives us on the twenty-first.']],
                ['Whose decision it is',
                 ['It is for the committee to decide whether that is '
                  'enough.',
                  'The next step is mine: I telephone her office on Friday '
                  'morning.']]]),
 dict(title='A morning of handovers',
      tier='B',
      who=['Bassel Ayoub', 'Araxi Boghossian'],
      point='A handover of ready files is short. A handover of unready files '
            'is a second day of work for the person taking them.',
      situation=['Araxi is away for three days from tomorrow. She has '
                 'nineteen files. Eleven are ready by the six tests and '
                 'eight are not.',
                 'She has forty minutes with Bassel this morning and '
                 'nothing after that. Bassel has his own nine files to '
                 'carry that week, and the committee papers for two of the '
                 'nineteen go out on Monday morning.'],
      facts=['eleven files pass the six tests of section one',
             'five of the eight others are missing a name against an '
             'outstanding item',
             'two are missing a date',
             'one has a figure with no direction on it',
             'Bassel has his own nine files that week',
             'the committee papers for two of the nineteen go out on Monday',
             'Araxi can write four covering notes before she leaves, not '
             'eight'],
      question='Which four of the eight does she fix, and how does she hand '
               'over the other four?',
      questions=['Which of the eight faults is worst for the person taking '
                 'the file, and which is quickest to repair?',
                 'What goes on the covering note of a file she cannot fix '
                 'before she goes?',
                 'What should Bassel refuse to take at all?'],
      how='In pairs, twelve minutes. Put the eight in the order you would '
          'fix them, and say what you would say about each of the four you '
          'do not fix.',
      ask='Is it better to hand over four fixed files and four with honest '
          'notes, or eight with half notes?',
      words=['the handover', 'the final check', 'the covering note',
             'the outstanding item', 'the next step'],
      language=[['Handing over what is ready',
                 ['These eleven pass the six tests. I will not read them '
                  'out.']],
                ['Handing over what is not',
                 ['On this one, what is outstanding is a name, and the name '
                  'is mine.',
                  'I cannot fix this before I go, so I have written what is '
                  'missing on the front.']],
                ['What the person taking it should ask',
                 ['If a date is missing while I am away, ask the customer, '
                  'not me.']]]),
 dict(title='A signature on work you have not read',
      tier='C',
      who=['Nour Tannous', 'Mazen Dib'],
      point='You sign off what you have read against the standard. A '
            'sign-off that depends on somebody else word is not a sign-off.',
      situation=['Head office wants the quarter sign-off sheet by five '
                 'o clock. It covers forty-one files. Mazen has read '
                 'fourteen of them in full.',
                 'The officer who prepared the other twenty-seven has left '
                 'the bank. The person who took his desk started on Monday '
                 'and has read none of them. Head office has asked for the '
                 'sheet twice this week.'],
      facts=['the sheet asks for one signature against all forty-one files',
             'Mazen has read fourteen in full and the summaries of the '
             'rest',
             'nine of the twenty-seven have an outstanding item with no '
             'name',
             'the sampling check last quarter found two files below the '
             'standard',
             'head office has asked twice for the sheet',
             'the sheet has no box for signing off only part of it',
             'the quality review for the quarter happens in three weeks'],
      question='What does Mazen sign, and what does he write where the '
               'sheet has no box for it?',
      questions=['What can he sign off honestly today, and what can he '
                 'not?',
                 'What does he write on the sheet about the twenty-seven he '
                 'has not read?',
                 'What would he want written there if he were reading this '
                 'sheet in three weeks?'],
      how='In threes, fifteen minutes. Write the sentence he adds to the '
          'sheet, and the three-line note he sends with it.',
      ask='Which is the greater risk to the bank: a sheet that arrives late, '
          'or a sheet that is signed for work nobody has read?',
      words=['to sign off', 'the standard', 'the summary',
             'the outstanding item', 'the handover'],
      language=[['What you sign',
                 ['I have read fourteen of the forty-one and I sign off '
                  'those fourteen.']],
                ['What you do not sign',
                 ['In short, twenty-seven files are not signed off, and the '
                  'reason is a handover, not a fault in the files.']],
                ['What is outstanding, and whose decision it is',
                 ['What is outstanding is a reading of twenty-seven files, '
                  'which the new officer and I do by the thirtieth.',
                  'It is for head office to decide whether the sheet waits '
                  'for that.']]]),
],

review_intro='Six tasks. The eight words, the four frames, and the nine '
             'patterns of this book in one page of work.',
review=[
 dict(title='The eight words again', skill='vocabulary', kind='gap',
      rubric='Write the missing term, and say which of the six tests of a '
             'ready file it belongs to.',
      how='Each term is used once. Say the whole sentence aloud.',
      example='Four lines on top of the file.  →  covering note',
      bank_head='The eight terms',
      bank=['the summary', 'the handover', 'the final check',
            'the outstanding item', 'the next step', 'the covering note',
            'the standard', 'to sign off'],
      pics=['statement', 'form', 'counttriangle', 'signature'],
      pairs=[['Four lines on top of the file: the ____________ .',
              'covering note'],
             ['A person and a day make a ____________ .', 'next step'],
             ['What the work has to reach is the ____________ .',
              'standard'],
             ['Still to be done, with a name against it: an outstanding '
              '____________ .', 'item'],
             ['Read the checklist aloud, item by item: that is the final '
              '____________ .', 'check'],
             ['To say in writing that it is ready is to ____________ .',
              'sign off']],
      fig=F.icon_cards('THE EIGHT, ONE LAST TIME',
          [('the summary', 'statement'), ('the handover', 'notepair'),
           ('the final check', 'form'), ('the outstanding item',
                                       'counttriangle'),
           ('the next step', 'escalladder'), ('the covering note',
                                              'envelope'),
           ('the standard', 'balance'), ('to sign off', 'signature')],
          cols=4,
          note='Four about what is in the file, two about what is left, two '
               'about the person who says it is ready.'),
      fig_cap='The eight words of a finished file.'),
 dict(title='What a listener writes down', skill='listening', kind='short',
      rubric='Listen again to the first recording. Write what Bassel wrote '
             'for each line, and say which line he had to ask for twice.',
      how='Four answers. Thing, person, day, in that order.',
      example='the Zein street number  →  Mrs Zein, Thursday',
      bank_head='What a listener writes',
      bank=['the file', 'what is outstanding', 'who is waiting', 'by when'],
      pics=['notepair', 'person', 'calendar', 'clock'],
      pairs=[['the Zein street number', 'Mrs Zein, Thursday'],
             ['what Bassel does if Thursday brings nothing',
              'telephones her Friday morning'],
             ['the Haddad signed form', 'the customer, the fifteenth'],
             ['the Haddad second note', 'Araxi, today at five']],
      fig=F.step_sequence('WHAT A LISTENER WRITES',
          ['the file', 'what is outstanding', 'who is waiting', 'by when',
           'what I do if nothing comes'],
          stop_points=[5],
          note='The fifth line is the one a speaker almost never gives '
               'without being asked.'),
      fig_cap='Five lines. The fifth is the listener job to ask for.'),
 dict(title='Which frame is this?', skill='reading', kind='sort',
      rubric='Sort each sentence from the second reading into its frame, '
             'and say what the summary would lose without that frame.',
      how='Four frames. Say the sentence aloud before you sort it.',
      example='It is ready for your signature today.  →  the verdict',
      bank_head='The four frames',
      bank=['the whole thing', 'two facts', 'what is left', 'the verdict'],
      pics=['statement', 'chart', 'counttriangle', 'signature'],
      pairs=[['In short, it is not ready this week.', 'the whole thing'],
             ['The file shows that arrears rose and that turnover fell.',
              'two facts'],
             ['What is outstanding is the second note.', 'what is left'],
             ['It is ready for the committee on Monday.', 'the verdict'],
             ['What is outstanding is a signature, which he gives on the '
              'fifteenth.', 'what is left'],
             ['It shows that every question has a line against it.',
              'two facts']],
      fig=F.phrase_box('THE FOUR FRAMES',
          [('the whole thing', ['In short, …']),
           ('two facts', ['… shows that … and that … .']),
           ('what is left', ['What is outstanding is … .']),
           ('the verdict', ['It is ready for … .'])],
          note='In short, shows that, what is outstanding, ready for.'),
      fig_cap='Four frames and nothing else. The order is fixed.'),
 dict(title='Nine patterns, nine units', skill='grammar', kind='match',
      rubric='Match each sentence with the pattern it uses, and say which '
             'unit of this book taught it.',
      how='Nine sentences, nine patterns. Say the unit number aloud.',
      example='Could you tell me what the money is for?  —  the question '
              'inside a question',
      bank_head='The nine patterns',
      bank=['the question inside a question', 'the present perfect', 'the passive',
            'reported speech', 'the formal register', 'sequence words',
            'the comparative', 'the past continuous', 'obligation'],
      pics=['speech', 'clock', 'transferchain', 'balance'],
      pairs=[['Could you tell me what the money is for?',
              'the question inside a question'],
             ['The form has not been signed yet.', 'the present perfect'],
             ['The payment was routed through Frankfurt.', 'the passive'],
             ['He said that he would send it on Tuesday.',
              'reported speech'],
             ['We should be grateful for your decision by Friday.',
              'the formal register'],
             ['Only after the papers are checked is the credit paid.',
              'sequence words'],
             ['Arrears are higher than they were last year.',
              'the comparative'],
             ['I was balancing the till when I noticed it.',
              'the past continuous'],
             ['It is for the committee to decide, not for me.',
              'obligation']],
      fig=F.mini_table('NINE UNITS, NINE PATTERNS',
          ['unit', 'pattern', 'where it lives in a summary'],
          [['1', 'the question inside a question', 'asking for the missing line'],
           ['2', 'the present perfect', 'what has and has not been done'],
           ['3', 'the passive', 'what was routed, what was returned'],
           ['4', 'reported speech', 'what the customer said he would send'],
           ['5', 'the formal register', 'the covering note'],
           ['6', 'sequence words', 'the stages, in order'],
           ['7', 'the comparative', 'the direction of a figure'],
           ['8', 'the past continuous', 'what you were doing when you '
                                        'noticed'],
           ['9', 'obligation', 'whose decision the next one is']],
          highlight=[9]),
      fig_cap='The whole book on one page. The highlighted row is the one '
              'that keeps you out of trouble.'),
 dict(title='Speaking: three files in three minutes', skill='speaking',
      rubric='In pairs, hand over three files in three minutes, in your own '
             'words. The listener writes a name and a day for each and asks '
             'for whichever is missing.',
      how='Use the four frames in order. The listener may not take a file '
          'without a name and a day.',
      model=['In short, the Haddad file is not ready and will not be ready '
             'this week.',
             'It shows that the form has not been signed and that the '
             'second note is still to come.',
             'What is outstanding is the signature, which he gives on the '
             'fifteenth when he pays.',
             'The second note is mine, today at five.',
             'If he does not come on the fifteenth, the next step is yours '
             'on the sixteenth.'],
      checklist=['four sentences a file',
                 'a name and a day for every outstanding item',
                 'the fallback said out loud',
                 'no sentence about how long it took you',
                 'three files inside three minutes'],
      fig=F.contrast('TWO HANDOVERS OF THE SAME FILE',
          'AS A STORY',
          ['This one has been difficult.',
           'He keeps saying he will sign it.',
           'I have telephoned twice.',
           'You may have more luck than I did.'],
          'AS A SUMMARY',
          ['In short, it is not ready this week.',
           'It shows that the form has not been signed.',
           'What is outstanding is the signature, on the fifteenth.',
           'The second note is mine, today at five.'],
          'four sentences about me', 'four sentences about the file'),
      fig_cap='The right column hands over the work. The left column hands '
              'over a feeling.'),
 dict(title='Writing: the summary and the note', skill='writing',
      rubric='Write the three-sentence summary and the four-line covering '
             'note for one file of your own, and say why you chose that '
             'file.',
      how='Under a hundred words in all. Every outstanding item carries a '
          'person and a day.',
      model=['In short, this file is ready for the credit office, except '
             'for one signature.',
             'The file shows that turnover rose by a fifth and that arrears '
             'reached 1.1 million in October.',
             'What is outstanding is the guarantor signature, which he '
             'gives on the fifteenth.',
             'This file is a request for a limit of 40 million from '
             'Haddad and Sons.',
             'Outstanding: the guarantor signature, from the customer, the '
             'fifteenth.',
             'We should be grateful for your decision by the '
             'twenty-eighth.'],
      checklist=['three sentences, then four lines',
                 'the verdict first, in both',
                 'figures with a direction on them',
                 'a person and a day on every outstanding item',
                 'a date for the answer at the end'],
      fig=F.form_annotated('SUMMARY AND COVERING NOTE', 'one file, two '
                           'pages',
          [('summary, line 1', 'the verdict, with the exception'),
           ('summary, line 2', 'two facts, with figures'),
           ('summary, line 3', 'the outstanding item, person, day'),
           ('note, line 1', 'what the file is'),
           ('note, line 2', 'what is wanted, of whom, by when'),
           ('note, line 3', 'outstanding: thing, person, day'),
           ('note, line 4', 'the date you want the answer')],
          callouts=[(2, 'the same item appears in both'),
                    (6, 'the only line that asks for something')],
          note='Seven lines in all. Nobody reading them needs to ask you a '
               'question.'),
      fig_cap='Two pages, seven lines. The third line is the one the reader '
              'checks first.'),
],
phrase_note='The phrases of a finished file. Twelve of them carry a '
            'handover, a summary and a sign-off.',
phrases=[('saying the whole', ['In short, …',
                                'In short, it is ready except for …']),
         ('two facts at once', ['The file shows that … and that … .',
                                'Both of those are in the file.']),
         ('what is left', ['What is outstanding is … .',
                           'Nothing else is waiting on you.']),
         ('the next step', ['The next step is for … to … by … .',
                            'If nothing comes by …, I … .']),
         ('handing over', ['Stop me where the checklist is empty.',
                           'Ask the customer, not me.']),
         ('signing off', ['I do not sign off work I have not read.',
                          'It is for head office to decide whether it '
                          'waits.'])],
phrase_fig_title='TWELVE PHRASES OF A FINISHED FILE',
phrase_fig_cap='Six groups of two. The last group is the one that takes the '
               'most nerve and the fewest words.',

fluency=dict(title='Hand over your own week',
    point='Everything in this book, used on work that is actually on your '
          'desk.',
    rubric='Hand over three files from your own week to a partner in four '
           'minutes, in your own words, and then write the summary and '
           'covering note for one of them.',
    how='Four sentences a file, in the fixed order. Your partner writes a '
        'name and a day for each outstanding item and asks for whichever is '
        'missing. Then swap.',
    content=['three files from your own desk, not invented ones',
             'four sentences each: in short, shows that, what is '
             'outstanding, ready for',
             'a name and a day on every outstanding item',
             'the fallback: what happens if nothing comes',
             'then the three-sentence summary and the four-line covering '
             'note for one file'],
    words=['the summary', 'the handover', 'the final check',
           'the outstanding item', 'the next step', 'the covering note',
           'the standard', 'to sign off'],
    icons=['notepair', 'statement', 'counttriangle', 'envelope',
           'signature'],
    ask='Which of your three files would come back to you, and which line '
        'is the reason?',
    fig_title='FOUR MINUTES, THREE FILES, ONE PAGE'),

end_fig_title='A FILE THAT IS READY, ON ONE PAGE',
end_fig_steps=['in short: the verdict, with the exception after it',
               'shows that: two facts, with a direction on each figure',
               'what is outstanding: the thing, the person, the day',
               'it is ready for: a reader and a date',
               'the covering note: four lines on top',
               'the sign-off: only what you have read'],
end_fig_cap='Six moves. A stranger reads the file and acts; nothing comes '
            'back.',
end_fig_note='Ready does not mean nothing is left. It means everything '
             'that is left has a name and a day beside it.',
p10_ask='Of the nine patterns in this book, which one will you use tomorrow '
        'morning?',
p10_recap=['Four frames, eight words and six tests of a ready file.',
           'Nine units, nine patterns, and one page that a stranger can act '
           'on.'],
)
