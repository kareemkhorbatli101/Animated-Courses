# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=8,
level='B1.2',
allow=['correction', 'incident', 'log', 'reversal'],
title='A Near Miss, Written Down',
strap='CEFR B1.2  ·  Grammar: the past continuous with the past simple  '
      '·  What you were doing when you noticed, and what you did next',
threads={'domain': ['the near miss', 'the entry', 'the reversal'],
         'function': ['saying what you were doing', 'saying what happened',
                      'writing down what you did next']},
can_do=['say what you were doing when you noticed something wrong',
        'use the past continuous and the past simple together, correctly',
        'tell the difference between a near miss and an error that went '
        'out',
        'write a short incident report that a stranger can follow',
        'say what you did next, in order, without defending yourself'],
recycles='Unit 7, where you put a direction on every figure. A report is '
         'the same discipline applied to half an hour of a Tuesday.',
prepares='Unit 9, where you say who has to be told, by when, and what you '
         'are obliged to do.',

warm=['You nearly made a mistake and caught it yourself. Is that worth '
      'writing down, and who for?',
      'Two reports describe the same half hour. One says I was checking '
      'when I noticed. One says I noticed. What is the difference?',
      'A bank wants to hear about near misses. Why would a bank want to '
      'hear about something that did not happen?'],
warm_fig=F.contrast('THE SAME HALF HOUR, TWO REPORTS',
    'what one officer wrote', ['I noticed an error.',
                               'I corrected it.',
                               'No harm was done.',
                               'The customer was not affected.'],
    'what the other wrote', ['I was checking the morning entries when I '
                             'noticed the error.',
                             'The entry had been posted to 4471-02 instead '
                             'of 4471-20.',
                             'I reversed it at 09:40 and posted it again '
                             'correctly.',
                             'I told the operations officer at 09:45 and '
                             'logged it.'],
    'Nobody reading this knows what happened.',
    'Somebody reading this in a year can follow every step.'),
warm_fig_cap='Four lines each. The second set takes forty seconds longer to '
             'write and answers every question anybody will ask.',
warm_fig_alt='A report is not an apology. It is a record somebody else can '
             'follow.',
warm_fig2=F.icon_cards('FIVE WORDS OF A REPORT',
    [('the near miss', 'flash'), ('the error', 'cross'),
     ('the entry', 'ledgerentry'), ('the reversal', 'transferchain'),
     ('the log', 'book')], cols=5,
    note='Five words. By the end of this unit you can write half an hour of '
         'a Tuesday so that a stranger can follow it.'),
warm_fig2_cap='The words of a report.',

preview_intro='Eight terms carry this unit. Read each one aloud and then the '
              'example. Three of them are things you do after you notice, '
              'and the order matters.',
set=[
 dict(term='the near miss', pos='noun', thread='domain',
      definition='something that would have gone wrong and was caught '
                 'before it did',
      example='A near miss is the cheapest thing a bank ever learns from, '
              'because nobody has lost anything yet.',
      collocation='a near miss  ·  to report a near miss', recycle=[9, 10]),
 dict(term='the error', pos='noun', thread='domain',
      definition='something done wrongly, whether or not anybody noticed',
      example='An error that went out is a different thing from an error '
              'that was caught at the desk.',
      collocation='to make an error  ·  an error in the entry',
      recycle=[9]),
 dict(term='the entry', pos='noun', thread='domain',
      definition='one line written into the bank’s records: an amount, '
                 'an account and a date',
      example='The entry was right in every way except the account number, '
              'and that was enough.',
      collocation='to post an entry  ·  the entry was posted',
      recycle=[9, 10]),
 dict(term='the reversal', pos='noun', thread='domain',
      definition='an entry that takes back an earlier entry, leaving both '
                 'of them visible',
      example='A reversal does not rub anything out; it puts a second line '
              'next to the first.',
      collocation='to post a reversal  ·  reversed and reposted',
      recycle=[9]),
 dict(term='the correction', pos='noun', thread='domain',
      definition='the right entry, posted after the wrong one has been '
                 'reversed',
      example='The correction and the reversal are two entries, and a '
              'report names both of them with their times.',
      collocation='to post a correction  ·  the correcting entry',
      recycle=[10]),
 dict(term='the log', pos='noun', thread='domain',
      definition='the book or screen where every error and near miss is '
                 'written down, in order of time',
      example='The log is read by people looking for a pattern, not for '
              'somebody to blame.',
      collocation='to log an error  ·  in the log', recycle=[9, 10]),
 dict(term='to notice', pos='verb', thread='function',
      definition='to see something that is wrong, at a particular moment',
      example='Say when you noticed and what you were doing, because that '
              'is how the next person finds it sooner.',
      collocation='to notice that  ·  I noticed at 09:40', recycle=[9]),
 dict(term='the incident report', pos='noun', thread='domain',
      definition='a short written account of what happened, what was done '
                 'and when',
      example='An incident report is written the same day, because nobody '
              'remembers the times by Thursday.',
      collocation='to write up an incident  ·  on the report',
      recycle=[9, 10]),
],
set_fig=F.set_plate('THE EIGHT WORDS OF A REPORT',
    [('the near miss', 'caught before it went out'),
     ('the error', 'done wrongly, caught or not'),
     ('the entry', 'one line in the records'),
     ('the reversal', 'the line that takes it back'),
     ('the correction', 'the right line, posted after'),
     ('the log', 'where it is written down, in time order'),
     ('to notice', 'the moment you saw it'),
     ('the incident report', 'the account a stranger can follow')]),
set_fig_title='THE EIGHT WORDS OF A REPORT',
set_fig_cap='Two words for what went wrong, three for what you do about it, '
            'and three for where it is written down.',
set_note='Learn these eight. The ten after them are for recognition.',
preview_task=dict(kind='match',
    rubric='Match each term with what it means.',
    how='Use the plate above. Do this in pairs, out loud.',
    pairs=[['the near miss', 'caught before anything went out'],
           ['the entry', 'one line in the bank’s records'],
           ['the reversal', 'the line that takes an earlier one back'],
           ['the correction', 'the right line, posted afterwards'],
           ['the log', 'where errors are written in time order'],
           ['the incident report', 'a short account a stranger can '
                                   'follow']]),
p1_ask='Which two of the eight are two separate entries, and why is that '
       'worth knowing?',
p1_icons=['flash', 'cross', 'ledgerentry', 'book'],
p1_recap=['Two words for what went wrong: the near miss and the error.',
          'Three for what you do: reverse, correct, log. Then the report, '
          'written the same day.'],

receptive=[
 dict(term='the audit trail', definition='the record that shows who did '
                                         'what, and when',
      example='A reversal keeps the audit trail; rubbing something out '
              'destroys it.'),
 dict(term='the four-eyes rule',
      definition='the rule that a second person checks before something '
                 'goes out',
      example='The four-eyes rule exists because one pair of eyes reads '
              'what it expects to read.'),
 dict(term='the root cause', definition='the thing that allowed the error, '
                                        'under the error itself',
      example='The root cause was never the typing; it was two account '
              'numbers that differ by one digit.'),
 dict(term='the control', definition='a step put in on purpose to stop a '
                                     'known error',
      example='A control that everybody works round is not a control.'),
 dict(term='the daily balancing', definition='the end-of-day check that '
                                            'the entries add up',
      example='Most errors that are caught the same day are caught at the '
              'daily balancing.'),
 dict(term='the suspense account',
      definition='an account money sits in while somebody works out where '
                 'it belongs',
      example='Money in a suspense account for three months is somebody’s '
              'unfinished work.'),
 dict(term='to escalate', definition='to pass something up to somebody with '
                                     'more authority',
      example='You escalate because of what it is, not because of how '
              'angry anybody is.'),
 dict(term='the second pair of eyes',
      definition='the colleague whose job is to check before something '
                 'goes out',
      example='The second pair of eyes is a job, not a favour, and it is '
              'done before the counter closes.'),
 dict(term='the write-off', definition='money the bank accepts it will not '
                                       'get back',
      example='A write-off is a decision taken upstairs and written down, '
              'not a silence.'),
 dict(term='the pattern', definition='the same kind of error happening more '
                                     'than once',
      example='One error is a Tuesday; the same error three times is a '
              'pattern, and a pattern has a cause.'),
],
p2_ask='Which three of these ten are about why an error was possible, and '
       'which two are about what happens next?',
p2_recap=['Eight terms you can now use, from the near miss to the incident '
          'report.',
          'Ten more you can recognise, from the audit trail to the '
          'pattern.'],

g_point='the past continuous with the past simple',
g_source='Barada Bank, operational risk manual, section 2',
g_rule=['Put what you were doing in the past continuous and the thing that '
        'cut into it in the past simple: I was checking the entries when I '
        'noticed the error.',
        'Use while in front of the longer action: while I was checking the '
        'entries, the telephone rang.',
        'Use the passive for the background when the person does not '
        'matter: the transfer was being prepared when the customer rang '
        'back.',
        'Use as soon as or then for what you did next, in the past simple: '
        'as soon as I noticed, I stopped and told Araxi.',
        'Keep the past simple for the whole finished thing: I reversed the '
        'entry at 09:40 and posted it again at 09:42.'],
g_fig=('TWO WAYS TO WRITE HALF AN HOUR', 'WITH NO BACKGROUND',
       ['I noticed an error.',
        'I corrected it.',
        'The telephone rang.',
        'I told the operations officer.'],
       'WITH THE BACKGROUND IN',
       ['I was checking the morning entries when I noticed the error.',
        'While I was reversing it, the telephone rang.',
        'The second transfer was being prepared when the customer rang '
        'back.',
        'As soon as I had the right number, I posted the correction.'],
       'four things in no particular half hour',
       'one half hour anybody can follow'),
g_fig_cap='The right column says what was going on as well as what '
          'happened, and that is what makes a report usable.',
g_mnemonic_title='WAS DOING, WHEN, WHILE, AS SOON AS',
g_mnemonic=[('I was …-ing when …', 'the background, cut into',
             'I was checking the entries when I noticed the error.',
             'ledgerentry'),
            ('While … was …-ing, …', 'two things at once',
             'While I was reversing it, the telephone rang.', 'clock'),
            ('… was being …-ed when …', 'a background with no person in it',
             'The transfer was being prepared when he rang back.',
             'transferchain'),
            ('As soon as …, I …', 'what you did next',
             'As soon as I noticed, I stopped and told Araxi.', 'tick')],
g_mnemonic_cap='Four frames in the order a report is written. The fourth is '
               'the one that tells a reader you acted.',
g_mnemonic_note='Was doing, when, while, as soon as. A report with no '
                'continuous verb in it is a list of events with the '
                'Tuesday taken out.',
g_tasks=[
 dict(kind='gap', rubric='Write the verb in the right past form, and say '
                         'why that form.',
      example='I ____________ (check) the entries when I noticed it.  →  '
              'was checking',
      how='Ask which action was going on and which one cut into it.',
      pairs=[['I ____________ (check) the entries when I noticed the '
              'error.', 'was checking'],
             ['While I was reversing it, the telephone ____________ '
              '(ring).', 'rang'],
             ['The transfer ____________ (prepare) when he rang back.',
              'was being prepared'],
             ['As soon as I noticed, I ____________ (stop).', 'stopped'],
             ['I ____________ (reverse) the entry at 09:40.', 'reversed'],
             ['He ____________ (count) the cash when the drawer jammed.',
              'was counting']]),
 dict(kind='short', rubric='Join each pair into one sentence with when or '
                           'while, and say which action was the '
                           'background.',
      example='I was checking entries. I noticed an error.  →  I was '
              'checking the entries when I noticed an error.',
      how='The longer action takes the continuous. One sentence, not two.',
      pairs=[['I was checking entries. I noticed an error.',
              'I was checking the entries when I noticed an error'],
             ['He was counting the cash. The telephone rang.',
              'While he was counting the cash, the telephone rang'],
             ['The letter was being typed. The customer changed the '
              'amount.',
              'The letter was being typed when the customer changed the '
              'amount'],
             ['She was reading the credit. She saw the two spellings.',
              'While she was reading the credit, she saw the two '
              'spellings']]),
 dict(kind='order', rubric='Put the four lines of the report in the order '
                           'they happened, and say which word told you.',
      example='as soon as I had the number  →  third',
      how='Look for was …-ing, when, then and as soon as.',
      pairs=[['I was checking the morning entries.', '1'],
             ['I noticed that the entry was on 4471-02.', '2'],
             ['As soon as I had the right number, I reversed it.', '3'],
             ['I told the operations officer and logged it.', '4']]),
 dict(kind='tf', rubric='True or false, and say which verb form settles '
                        'it.',
      example='I was noticing the error at 09:40.  →  false',
      how='One sentence each. Correct the false ones out loud.',
      pairs=[['I was noticing the error at 09:40.', 'false'],
             ['I was checking the entries when I noticed the error.',
              'true'],
             ['While I reversed it, the telephone was ringing.', 'false'],
             ['The transfer was being prepared when he rang back.', 'true'],
             ['As soon as I was noticing it, I stopped.', 'false'],
             ['I reversed the entry at 09:40 and reposted it at 09:42.',
              'true']]),
],
p3_ask='Which of the four frames would you use for something that was '
       'already going on before you came back from lunch?',
p3_icons=['ledgerentry', 'clock', 'transferchain', 'tick'],
p3_recap=['Four frames: was doing, when, while, and as soon as.',
          'Notice and reverse are moments and take the past simple; '
          'checking and preparing are backgrounds and take the '
          'continuous.'],

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      how='The eight terms are on the preview page.',
      example='Caught before anything went out.  →  near miss',
      pairs=[['Something caught before it went anywhere is a ____________ .',
              'near miss'],
             ['Something done wrongly, caught or not, is an ____________ .',
              'error'],
             ['One line in the records, with an amount and an account, is '
              'an ____________ .', 'entry'],
             ['The line that takes an earlier line back is a ____________ .',
              'reversal'],
             ['The right line, posted after the wrong one, is the '
              '____________ .', 'correction'],
             ['The book where errors are written in time order is the '
              '____________ .', 'log'],
             ['To see at a particular moment that something is wrong is to '
              '____________ .', 'notice'],
             ['The short account a stranger can follow is the ____________ '
              '.', 'incident report']]),
 dict(kind='odd', rubric='Circle the one that does not belong, and say what '
                         'the other three have in common.',
      how='Say the whole group aloud first.',
      example='reverse · correct · log · blame  →  blame',
      pairs=[['to reverse · to correct · to log · to blame', 'to blame'],
             ['the near miss · the error · the correction · the entry',
              'the entry'],
             ['the log · the report · the audit trail · the telephone call',
              'the telephone call'],
             ['09:40 · 09:42 · 09:45 · soon', 'soon']]),
 dict(kind='match', rubric='Match the term with the question it answers.',
      how='Say the whole sentence, not only the word.',
      example='the reversal  —  how was the wrong line taken back?',
      pairs=[['the near miss', 'what nearly happened?'],
             ['the entry', 'which line was wrong?'],
             ['the reversal', 'how was it taken back?'],
             ['the correction', 'what went in instead?'],
             ['the log', 'where was it written down?'],
             ['the incident report', 'what will a stranger read?']]),
 dict(kind='short', rubric='Answer about your own branch, in a few words, '
                           'and say why that is so.',
      how='Answer about the desk you actually work at.',
      example='Who do you tell first?  (your own answer)',
      pairs=[['Who do you tell first when you notice an error?',
              'your own answer'],
             ['Where is the log kept where you work?', 'your own answer'],
             ['Are near misses written down in your branch?',
              'your own answer'],
             ['How long after an incident is the report written?',
              'your own answer']]),
 dict(kind='sort', rubric='Sort each one into a near miss or an error that '
                          'went out, and say what the difference does.',
      how='Two groups. Say the sentence aloud before you sort.',
      example='I caught the wrong account before posting.  →  a near miss',
      pairs=[['I caught the wrong account before posting.', 'a near miss'],
             ['The entry was posted to the wrong account.',
              'an error that went out'],
             ['The second pair of eyes stopped the transfer.',
              'a near miss'],
             ['The customer telephoned about money he had not sent.',
              'an error that went out'],
             ['I saw the two spellings before the credit was advised.',
              'a near miss'],
             ['The letter went out with last year date on it.',
              'an error that went out']]),
],
p4_ask='Which of the eight terms is the one most often left out of a '
       'report, and why would that be?',
p4_recap=['Five drills on the eight terms, including the difference between '
          'a near miss and an error that went out.',
          'Reverse, correct, log, report, and then the time of each one.'],
listen_intro='Three recordings. The first is a teller describing half an '
             'hour to the operations officer. The second is a near miss '
             'that nobody wanted to write down. The third is what a log '
             'looks like after three months of the same error.',
listening=[
 dict(title='What I was doing when I noticed', genre='colleague exchange',
      speakers=['Araxi Boghossian', 'Bassel Ayoub'],
      what='Araxi taking Bassel through half an hour at the counter, asking '
           'each time '
           'what was going on as well as what happened',
      point='A report that says what was going on is a report the next '
            'person can use.',
      conv_lines=[['L', 'Start at the beginning. What were you doing?'],
                  ['R', 'I was checking the morning entries.'],
                  ['L', 'And then?'],
                  ['R', 'I noticed one on 4471-02 instead of 4471-20.'],
                  ['L', 'What did you do as soon as you saw it?'],
                  ['R', 'I stopped, and then I came to you.']],
      conv_note='Background first, then the moment, then what she did next. '
                'Three questions, every time.',
      conv_cap='Half an hour told in order, with the background put back '
               'in. It takes four sentences.',
      fig=F.step_sequence('THREE QUESTIONS, EVERY TIME',
          ['what were you doing? — the background, in the continuous',
           'what did you notice? — the moment, in the past simple',
           'what did you do next? — as soon as, then, and the times'],
          stop_points=[3],
          note='The stop point is the third question. A report that stops '
               'at the second one tells nobody what to do.'),
      fig_cap='Three questions and one stop. Ask them in this order and the '
              'report writes itself.',
      script=[['Araxi', 'Sit down. Start at the beginning for me.'],
              ['Bassel', 'I made a mistake this morning. I am sorry.'],
              ['Araxi', 'Not yet. First, what were you doing?'],
              ['Bassel', 'I was checking the morning entries, as always.'],
              ['Araxi', 'At what time were you doing that?'],
              ['Bassel', 'From about twenty past nine.'],
              ['Araxi', 'Good. Now what did you notice?'],
              ['Bassel', 'An entry for forty thousand on 4471-02.'],
              ['Araxi', 'And what should it have been?'],
              ['Bassel', 'Four four seven one, two zero. Not zero two.'],
              ['Araxi', 'Two digits the other way round.'],
              ['Bassel', 'I had typed them the other way round, yes.'],
              ['Araxi', 'When did you notice? The time, if you have it.'],
              ['Bassel', 'Nine forty. I looked at the clock because I was '
                       'cold.'],
              ['Araxi', 'Nine forty. Write that down. What next?'],
              ['Bassel', 'As soon as I saw it, I stopped posting.'],
              ['Araxi', 'Stopped posting. Then?'],
              ['Bassel', 'I reversed the entry. That was nine forty-two.'],
              ['Araxi', 'And the correct entry?'],
              ['Bassel', 'Nine forty-three, on 4471-20.'],
              ['Araxi', 'Was anything else going on while you did that?'],
              ['Bassel', 'The telephone was ringing. I did not answer it.'],
              ['Araxi', 'Put that in. It explains the three minutes.'],
              ['Bassel', 'Does it matter? Nobody lost anything.'],
              ['Araxi', 'It matters because somebody will read this in '
                        'June.'],
              ['Bassel', 'And in June they will want to know about the '
                       'telephone?'],
              ['Araxi', 'In June they will want to know what the morning '
                        'was like.'],
              ['Bassel', 'Then I will write that it was ringing.'],
              ['Araxi', 'Now the last question. Who did you tell?'],
              ['Bassel', 'You. At about quarter to ten.'],
              ['Araxi', 'Nine forty-five. And what did I say?'],
              ['Bassel', 'To write it up before the counter opened.'],
              ['Araxi', 'Which you are doing. Read me your first '
                        'sentence.'],
              ['Bassel', 'I was checking the morning entries when I noticed '
                       'an error.'],
              ['Araxi', 'That is the sentence. Now the other three.'],
              ['Bassel', 'And the apology at the end?'],
              ['Araxi', 'No apology. The times are worth more than the '
                        'apology.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['What three questions would you ask a teller about half an '
                 'hour?',
                 'Why would anybody want the times written down?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say which of the '
                 'three questions it answers.',
          example='I was ____________ the morning entries.  →  checking',
          pairs=[['I was ____________ the morning entries.', 'checking'],
                 ['Two digits the other way ____________ .', 'round'],
                 ['As soon as I saw it, I ____________ posting.',
                  'stopped'],
                 ['I ____________ the entry. That was nine forty-two.',
                  'reversed'],
                 ['The telephone was ____________ . I did not answer it.',
                  'ringing'],
                 ['The ____________ are worth more than the apology.',
                  'times']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why Araxi asked for it.',
          example='What was she doing when she noticed?  (checking the '
                  'entries)',
          pairs=[['What was she doing when she noticed?',
                  'checking the morning entries'],
                 ['What were the three times in the report?',
                  'nine forty, forty-two, forty-three'],
                 ['Why does the ringing telephone go in?',
                  'it explains the three minutes'],
                 ['Why no apology at the end?',
                  'the times are worth more']])}),

 dict(title='The one nobody wanted to write down',
      genre='problem exchange',
      speakers=['Bassel Ayoub', 'Delal Osman'],
      what='Bassel and Delal arguing about whether a near miss that cost '
           'nothing is worth a report',
      point='A near miss is the cheapest lesson a bank can buy, and it is '
            'only a lesson if somebody writes it down.',
      conv_lines=[['L', 'Nothing went out. Why write anything?'],
                  ['R', 'Because the next one may go out.'],
                  ['L', 'It was caught. That is the system working.'],
                  ['R', 'It was caught by one tired man at five to three.'],
                  ['L', 'You want to write that down?'],
                  ['R', 'I want to write down that it was nearly missed.']],
      conv_note='Six turns and no blame in any of them. The argument is '
                'about the record, not about the man.',
      conv_cap='Two colleagues arguing about a report nobody has to write. '
               'One of them is right and it is not the quieter one.',
      fig=F.contrast('WHAT A NEAR MISS COSTS, WRITTEN OR NOT',
          'not written down', ['nobody outside the room knows',
                               'the same two numbers stay side by side',
                               'the next officer learns it the hard way',
                               'the pattern is invisible for a year'],
          'written down', ['four lines, and a time',
                           'somebody can ask why the numbers are alike',
                           'the next officer reads it in an hour',
                           'three in a quarter is a pattern'],
          'The cheap lesson is thrown away.',
          'The cheap lesson is kept, and it stays cheap.'),
      fig_cap='The same near miss, twice. The right column costs four lines '
              'and buys a year.',
      script=[['Bassel', 'You want a report on something that did not '
                         'happen.'],
              ['Delal', 'On something that nearly happened. Yes.'],
              ['Bassel', 'Nothing left the building. Nobody lost a '
                         'pound.'],
              ['Delal', 'Tell me how it was caught.'],
              ['Bassel', 'Ziad checked it. The second pair of eyes.'],
              ['Delal', 'At what time did Ziad check it?'],
              ['Bassel', 'Five to three. Just before he went home.'],
              ['Delal', 'And how many had he checked by then?'],
              ['Bassel', 'Forty, perhaps. It was a heavy day.'],
              ['Delal', 'Forty, at five to three, on a heavy day.'],
              ['Bassel', 'He still caught it. The control worked.'],
              ['Delal', 'It worked this time. Say that out loud.'],
              ['Bassel', 'It worked this time.'],
              ['Delal', 'Now tell me what the error actually was.'],
              ['Bassel', 'The beneficiary was Haddad and Sons, not Haddad '
                         'Brothers.'],
              ['Delal', 'Two customers, both Haddad, both in Homs.'],
              ['Bassel', 'They have been side by side for eleven years.'],
              ['Delal', 'And how many times has somebody nearly done '
                        'this?'],
              ['Bassel', 'I do not know. Nobody writes them down.'],
              ['Delal', 'That is the whole of my argument.'],
              ['Bassel', 'You think it has happened before.'],
              ['Delal', 'I think I cannot know, and that is worse.'],
              ['Bassel', 'If I write it up, Ziad looks careless.'],
              ['Delal', 'Ziad caught it. He is the only one who did '
                        'well.'],
              ['Bassel', 'Then who looks bad in your report?'],
              ['Delal', 'Nobody. Two names look too alike on one screen.'],
              ['Bassel', 'So the report is about the screen.'],
              ['Delal', 'The report is about the two names and the time of '
                        'day.'],
              ['Bassel', 'Five to three, after forty checks.'],
              ['Delal', 'Write that. Then somebody upstairs can count.'],
              ['Bassel', 'And if it turns out to be the fourth this '
                         'quarter?'],
              ['Delal', 'Then somebody changes the screen, not the man.'],
              ['Bassel', 'Four lines, you said.'],
              ['Delal', 'Four lines, with the time in. I will read them.'],
              ['Bassel', 'I will write them now, before I forget the '
                         'time.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['Is a near miss that cost nothing worth four lines?',
                 'Who looks bad in a report about two similar names?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say what it adds to '
                 'the argument.',
          example='It worked ____________ time.  →  this',
          pairs=[['It worked ____________ time.', 'this'],
                 ['Five to three. Just before he went ____________ .',
                  'home'],
                 ['Forty, perhaps. It was a ____________ day.', 'heavy'],
                 ['Nobody. Two names look too ____________ on one screen.',
                  'alike'],
                 ['Then somebody changes the ____________ , not the man.',
                  'screen'],
                 ['Four lines, with the ____________ in.', 'time']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why it matters to the next '
                 'officer.',
          example='Who caught the error?  (Ziad, at five to three)',
          pairs=[['Who caught the error, and when?',
                  'Ziad, at five to three, after forty checks'],
                 ['Why is this time of day worth writing down?',
                  'it shows how close the control was to failing'],
                 ['Who looks bad in the report Delal wants?',
                  'nobody; two names look alike'],
                 ['What would four of these in a quarter show?',
                  'a pattern, and the screen would change']])}),

 dict(title='Three months of the same four lines',
      genre='manager briefing',
      speakers=['Nour Tannous', 'Delal Osman'],
      what='Nour showing Delal what a log looks like when the same near '
           'miss has been written down eleven times',
      point='One report is a Tuesday; eleven reports of the same thing are '
            'a cause somebody can fix.',
      conv_lines=[['L', 'Eleven reports, same two names.'],
                  ['R', 'All eleven caught before anything went out?'],
                  ['L', 'Ten caught. One went out and came back.'],
                  ['R', 'So the control works ten times in eleven.'],
                  ['L', 'Which is another way of saying it fails once.'],
                  ['R', 'And that is why the screen is being changed.']],
      conv_note='Eleven lines of a log read as one sentence, and the '
                'sentence is about a screen and not about eleven people.',
      conv_cap='A log read for a pattern. Nobody in this conversation names '
               'a single officer.',
      fig=F.mini_table('ELEVEN ENTRIES, ONE CAUSE',
          ['What the log shows', 'Count'],
          [['near misses on the two Haddad accounts', '10'],
           ['errors that went out and were recovered', '1'],
           ['caught by the second pair of eyes', '7'],
           ['caught by the officer who made it', '3'],
           ['noticed after three in the afternoon', '8']],
          highlight=[4]),
      fig_cap='Five lines from one log. The last line is the one that told '
              'somebody when to look.',
      script=[['Nour', 'Delal, come and look at this log with me.'],
              ['Delal', 'Three months. How many entries?'],
              ['Nour', 'Eleven, and all of them the same two names.'],
              ['Delal', 'Haddad and Sons, and Haddad Brothers.'],
              ['Nour', 'Both Homs, both since 2014, side by side.'],
              ['Delal', 'How many of the eleven went out?'],
              ['Nour', 'One. It was recovered the same afternoon.'],
              ['Delal', 'And the other ten were caught at the desk.'],
              ['Nour', 'Seven by the second pair of eyes, three by the '
                       'officer.'],
              ['Delal', 'The officer caught his own three. That is good.'],
              ['Nour', 'It is. Now read me the last line of the table.'],
              ['Delal', 'Eight of the eleven were noticed after three '
                        'o clock.'],
              ['Nour', 'What does that tell somebody upstairs?'],
              ['Delal', 'That it happens when people are tired.'],
              ['Nour', 'Or that it is caught when people are tired.'],
              ['Delal', 'Those are different things, are they not?'],
              ['Nour', 'Very. One is about making it, one about finding '
                       'it.'],
              ['Delal', 'The log does not tell us which.'],
              ['Nour', 'It does not. So we add one line to the form.'],
              ['Delal', 'What line?'],
              ['Nour', 'What were you doing when you noticed?'],
              ['Delal', 'That is the sentence we teach the tellers.'],
              ['Nour', 'And now it is on the form, with a box for it.'],
              ['Delal', 'So next quarter we can tell the two apart.'],
              ['Nour', 'Next quarter we will know which hour to look at.'],
              ['Delal', 'And the screen? The two names side by side?'],
              ['Nour', 'Being changed. The older account gets a code in '
                       'front.'],
              ['Delal', 'Eleven reports to change one screen.'],
              ['Nour', 'Eleven reports, and not one of them blamed a '
                       'person.'],
              ['Delal', 'If they had blamed people, what would have '
                        'happened?'],
              ['Nour', 'The twelfth one would never have been written.'],
              ['Delal', 'And the screen would still be the same.'],
              ['Nour', 'The screen would still be the same. That is the '
                       'lesson.'],
              ['Delal', 'May I take a copy of the table for my desk?'],
              ['Nour', 'Take it, and read the last line to your tellers.']],
      pre=dict(rubric='Before you listen, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs.',
          items=['What could eleven reports of one thing show?',
                 'Would you write a report if somebody might be blamed?']),
      **{'while': dict(kind='gap',
          rubric='Listen. Write the missing word, then say what the log '
                 'could do with it.',
          example='Eleven, and all of them the same two ____________ .  →  '
                  'names',
          pairs=[['Eleven, and all of them the same two ____________ .',
                  'names'],
                 ['One. It was ____________ the same afternoon.',
                  'recovered'],
                 ['Eight of the eleven were noticed after three '
                  '____________ .', 'o clock'],
                 ['One is about making it, one about ____________ it.',
                  'finding'],
                 ['What were you ____________ when you noticed?', 'doing'],
                 ['The twelfth one would never have been ____________ .',
                  'written']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why Nour wanted it on the '
                 'form.',
          example='How many of the eleven went out?  (one, and it was '
                  'recovered)',
          pairs=[['How many of the eleven went out?',
                  'one, recovered the same afternoon'],
                 ['What did the three o clock line not settle?',
                  'whether it is made then or found then'],
                 ['What line was added to the form?',
                  'what were you doing when you noticed'],
                 ['Why would blame have stopped the twelfth report?',
                  'nobody writes down what gets them blamed']])}),
],
read_intro='Three texts. The first is why a bank asks about things that did '
           'not happen. The second is the four lines of a report and the '
           'order they go in. The third is a branch that changed one screen '
           'after eleven reports.',
reading=[
 dict(title='Why a bank asks about what did not happen',
      genre='procedure note',
      source='Barada Bank, operational risk manual, part 1',
      source_tier='internal',
      point='A near miss is a free lesson, and a bank that only writes down '
            'its losses pays for every lesson twice.',
      fig=F.mini_table('THE SAME ERROR, THREE TIMES OVER',
          ['What happened', 'What it cost', 'What was learned'],
          [['caught by the officer himself', 'two minutes', 'nothing, if '
            'nobody wrote it down'],
           ['caught by the second pair of eyes', 'five minutes',
            'nothing, if nobody wrote it down'],
           ['went out and was recovered', 'two afternoons and a letter',
            'everything, and far too late']],
          highlight=[2]),
      fig_cap='Three versions of one error. The cheapest two teach nothing '
              'unless somebody spends four lines on them.',
      text=['Every bank writes down the money it loses, because somebody '
            'has to explain it. Fewer banks write down the money they '
            'nearly lost, and that is the expensive habit, because the '
            'nearly is where all the cheap learning is.',
            'Think about one error three ways. An officer types two digits '
            'the wrong way round and catches it himself a minute later. '
            'The same error gets past him and is caught by the second pair '
            'of eyes. The same error gets past both and goes out, and two '
            'afternoons are spent getting the money back and a letter is '
            'written to somebody who did nothing wrong.',
            'The error was the same each time. What was different was how '
            'far it got. Here is the part that matters. In the first two '
            'cases the bank learns nothing at all unless somebody writes '
            'four lines down. Nobody outside the room knows it happened.',
            'That is why the form asks about near misses, and why it asks '
            'what you were doing when you noticed. Eleven reports saying '
            'the two Haddad accounts look alike on the screen is not eleven '
            'careless people. It is one screen, and a screen can be '
            'changed. Nobody can change a screen they have never been told '
            'about.',
            'One more thing is worth saying about the form itself. It '
            'does not ask whose fault anything was, and that is on '
            'purpose. It asks what you were doing and what you did, '
            'because those two answers are the only ones that help the '
            'next officer.',
            'This only works if a report is about the work and not about '
            'the worker. The moment a report is read as an accusation, the '
            'reports stop, and a log with nothing in it looks exactly like '
            'a branch with no errors. Any head of compliance will tell you '
            'which of those two is more frightening.',
            'So write the near miss. Write what you were doing, what you '
            'noticed, the time, and what you did next. Do not write that '
            'you are sorry. Do not write that no harm was done either. '
            'Whether harm was done is not yours to decide, and the times '
            'are worth more than the apology.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Why would a bank want to hear about something that did '
                 'not happen?',
                 'What does an empty log look like from upstairs?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say why the text '
                 'needs it.',
          example='The nearly is where all the cheap ____________ is.  →  '
                  'learning',
          pairs=[['The nearly is where all the cheap ____________ is.',
                  'learning'],
                 ['What was different was how far it ____________ .',
                  'got'],
                 ['It is one ____________ , and a screen can be changed.',
                  'screen'],
                 ['The moment a report is read as an ____________ , the '
                  'reports stop.', 'accusation'],
                 ['A log with nothing in it looks like a branch with no '
                  '____________ .', 'errors'],
                 ['The times are worth more than the ____________ .',
                  'apology']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that reader needs it.',
          example='What is the expensive habit?  (writing down only '
                  'losses)',
          pairs=[['What is the expensive habit a bank can have?',
                  'writing down only what it lost'],
                 ['Why does the first version of the error teach nothing?',
                  'nobody outside the room knows'],
                 ['What do eleven reports about two names show?',
                  'one screen, not eleven careless people'],
                 ['What should a report not contain?',
                  'an apology, or no harm was done']])}),

 dict(title='The four lines of a report, in order',
      genre='argued explanation',
      source='Barada Bank, operational risk manual, part 2',
      source_tier='internal',
      point='Background, moment, action, and who you told: four lines, in '
            'that order, each with a time in it.',
      fig=F.step_sequence('FOUR LINES, IN THIS ORDER',
          ['what you were doing, in the continuous, with a time',
           'what you noticed, in the past simple, with the detail',
           'what you did next, in order, with the time of each step',
           'who you told, and when'],
          stop_points=[3],
          note='The stop point is the third line. Most first drafts jump '
               'from the moment straight to who was told.'),
      fig_cap='Four lines and one stop. The third line is the one a reader '
              'in June actually needs.',
      text=['A report has four lines. They are always the same four and '
            'they always go in the same order. Once you know that, a '
            'report takes four minutes. It does not take half an '
            'afternoon of worrying about the wording.',
            'The first line is what you were doing. It goes in the past '
            'continuous because it was going on: I was checking the morning '
            'entries from about twenty past nine. This line is the one new '
            'officers leave out, and it is the one that lets somebody find '
            'the error sooner next time. Checking at twenty past nine is a '
            'different fact from checking at five to three.',
            'The second line is what you noticed. Past simple, because it '
            'happened at a moment: I noticed an entry for forty thousand on '
            'account 4471-02. Put the detail in. An error in an entry is '
            'not a fact. An entry on 4471-02 instead of 4471-20 is a '
            'fact. A reader can see at once that two digits were the wrong '
            'way round.',
            'The third line is what you did next, in order, with a time '
            'against each step. As soon as I saw it I stopped posting. I '
            'reversed the entry at 09:40 and posted it again correctly at '
            '09:42. This line shows a reader whether anybody was in '
            'control of the morning. It is also the line that makes first '
            'drafts jump. People go straight from the moment to who they '
            'told.',
            'The fourth line is who you told and when: I told the '
            'operations officer at 09:45. If the rule says somebody else '
            'has to be told as well, say that you did it and name the '
            'time. If you have not done it yet, write that too.',
            'Two things stay out. The first is an apology, because it '
            'carries no fact and the reader is not the person you owe it '
            'to. The second is any sentence about whether it mattered. No '
            'harm was done is a judgement, and it belongs to whoever reads '
            'the log and counts.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['Which line of a report do you think gets left out?',
                 'Why would a time of day be worth writing down?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing word, and say which of the '
                 'four lines it belongs to.',
          example='I ____________ checking the morning entries.  →  was',
          pairs=[['I ____________ checking the morning entries.', 'was'],
                 ['Checking at twenty past nine is a different '
                  '____________ .', 'fact'],
                 ['An error in an entry is not a ____________ .', 'fact'],
                 ['As soon as I saw it I ____________ posting.',
                  'stopped'],
                 ['I told the operations officer at 09:45, which is the '
                  'fourth ____________ .', 'line'],
                 ['No harm was done is a ____________ .', 'judgement']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say why that line is in that '
                 'place.',
          example='Which line is left out most?  (what you were doing)',
          pairs=[['What are the four lines, in order?',
                  'doing, noticed, did next, told'],
                 ['Why does the first line take the continuous?',
                  'it was going on at the time'],
                 ['Why put the account numbers in?',
                  'the reader sees two digits reversed'],
                 ['What two things stay out of a report?',
                  'an apology, and whether it mattered']])}),

 dict(title='Eleven reports and one screen', genre='case report',
      source='Barada Bank, operational risk review, third quarter',
      source_tier='internal',
      point='Eleven near misses written down without blaming anybody '
            'bought one change to a screen, and the twelfth never '
            'happened.',
      fig=F.mini_table('ONE QUARTER, BEFORE AND AFTER THE SCREEN CHANGED',
          ['What was counted', 'Before', 'After'],
          [['near misses on the two similar accounts', '10', '0'],
           ['errors that went out', '1', '0'],
           ['noticed after three in the afternoon', '8', '0'],
           ['near miss reports of all kinds in the branch', '11', '26']],
          highlight=[3]),
      fig_cap='Three numbers went to nothing and one more than doubled. The '
              'last line is the one the compliance office was watching.',
      text=['A branch had two business customers called Haddad. One was '
            'Haddad and Sons and the other was Haddad Brothers. Both were '
            'in Homs and both were opened in 2014. On the old screen their '
            'names sat one under the other, with nothing between them. '
            'Over three months the log collected eleven entries about '
            'those two accounts.',
            'Ten of the eleven were near misses, caught before anything '
            'left the building. Seven were caught by the second pair of '
            'eyes and three by the officer who had made the error. One got '
            'out and was recovered the same afternoon, with a letter to a '
            'customer who had done nothing at all.',
            'The interesting line was not the ten or the one. It was that '
            'eight of the eleven were noticed after three in the afternoon. '
            'That line on its own does not say whether the errors were made '
            'then or found then, and the compliance office could not tell '
            'which from the form. So one box was added to the form: what '
            'were you doing when you noticed? From the next quarter the log '
            'could tell the two apart.',
            'Then the branch changed the screen. The older account was '
            'given a short code in front of its name, so the two lines no '
            'longer looked the same at a glance. That took one afternoon of '
            'somebody time and it had been possible for eleven years.',
            'In the quarter after the change there were no near misses at '
            'all on those two accounts and nothing went out. Near miss '
            'reports in the branch as a whole went up from eleven to '
            'twenty-six. That worried nobody who understood the log. A '
            'branch where reporting goes up after a change is a branch '
            'that has stopped being afraid of the form.',
            'Not one of the eleven reports named an officer as careless. '
            'That was not politeness. If any of them had, the twelfth '
            'report would never have been written. The screen would never '
            'have been changed. The branch would still be catching the '
            'same error at five to three on a heavy day.'],
      pre=dict(rubric='Before you read, answer from the warm-up, and say '
                      'why.',
          how='Two sentences each, in pairs. Then read and check.',
          items=['What would make you stop writing reports?',
                 'Is a rise in reports a bad sign or a good one?']),
      **{'while': dict(kind='gap',
          rubric='Read, then write the missing number or word, and say what '
                 'it shows.',
          example='____________ of the eleven were near misses.  →  Ten',
          pairs=[['____________ of the eleven were near misses.', 'Ten'],
                 ['Eight of the eleven were noticed after ____________ in '
                  'the afternoon.', 'three'],
                 ['One box was added to the ____________ .', 'form'],
                 ['The older account was given a short ____________ in '
                  'front of its name.', 'code'],
                 ['Reports in the branch went up from eleven to '
                  '____________ .', 'twenty-six'],
                 ['Not one of the eleven reports named an officer as '
                  '____________ .', 'careless']]),
       'post': dict(kind='short',
          rubric='Answer in a few words, and say what it would cost in your '
                 'own branch.',
          example='What change did eleven reports buy?  (a code in front '
                  'of one name)',
          pairs=[['What did the eleven reports buy in the end?',
                  'a short code in front of one account name'],
                 ['Why was one box added to the form?',
                  'to tell made-then from found-then apart'],
                 ['Why did a rise to twenty-six reports worry nobody?',
                  'the branch had stopped fearing the form'],
                 ['What would naming one careless officer have cost?',
                  'the twelfth report, and the screen']])}),
],
speaking=[
 dict(title='The three questions, out loud', genre='desk role-play',
      point='Background, moment, next. Ask them in that order and a report '
            'comes out of the conversation already written.',
      rubric='In threes. One describes half an hour in which something went '
             'wrong. One asks only the three questions. One writes the four '
             'lines down and reads them back.',
      how='The questioner may ask nothing else, not even why. Change roles '
          'after every account, so that each of you does all three jobs.',
      ask='Which of the three questions is hardest to answer about your own '
          'morning?',
      icons=['ledgerentry', 'clock', 'tick', 'pen'],
      conv=['Araxi Boghossian', 'Bassel Ayoub'],
      conv_lines=[['L', 'What were you doing?'],
                  ['R', 'I was checking the morning entries.'],
                  ['L', 'What did you notice?'],
                  ['R', 'Forty thousand on 4471-02 instead of 4471-20.'],
                  ['L', 'What did you do next?'],
                  ['R', 'Stopped, reversed it at 09:40, reposted at '
                        '09:42.']],
      conv_note='Three questions and no fourth one. The why comes later, '
                'from somebody reading the log.',
      model=[['Araxi', 'What were you doing, and from what time?'],
             ['Bassel', 'I was checking the morning entries from about '
                        'twenty past nine.'],
             ['Araxi', 'What did you notice?'],
             ['Bassel', 'An entry for forty thousand on 4471-02 instead '
                        'of 4471-20.'],
             ['Araxi', 'What did you do next?'],
             ['Bassel', 'As soon as I saw it I stopped posting, reversed '
                        'it at 09:40 and reposted it at 09:42.'],
             ['Araxi', 'And who did you tell?'],
             ['Bassel', 'You, at 09:45, before the counter opened.']],
      frame=[['Change this', 'to this'],
             ['the background', 'any continuous verb, with a time'],
             ['the moment', 'the past simple, with the detail in'],
             ['what you did next', 'the steps in order, each with a time'],
             ['who you told', 'a name and a time, not the branch']],
      fig=F.icon_cards('THREE QUESTIONS, ONE ORDER',
          [('what were you doing?', 'ledgerentry'),
           ('what did you notice?', 'flash'),
           ('what did you do next?', 'tick')],
          cols=3,
          note='Ask them in this order. Asking why at this stage gets you '
               'an explanation instead of a record.'),
      fig_cap='Three cards, one order. The questioner asks nothing that is '
              'not on a card.',
      checklist=['I asked the three questions in order.',
                 'I asked nothing else, and did not ask why.',
                 'I got a time for the background and for every step.',
                 'I wrote the four lines and read them back.',
                 'I corrected a line my partner said I had wrong.']),

 dict(title='Telling a colleague it nearly went out',
      genre='colleague exchange',
      point='A near miss is reported to a colleague as a fact about the '
            'work, with no apology and nothing about who is careless.',
      rubric='In pairs. One reports a near miss to a colleague who does not '
             'see the point of a report. One answers with the four lines '
             'and one argument.',
      how='Say the four lines first. Then give one reason the report is '
          'worth writing, and make it about the work, not the person.',
      ask='What do you say in your own words to a colleague who says '
          'nothing happened?',
      icons=['flash', 'speech', 'book', 'star'],
      conv=['Delal Osman', 'Bassel Ayoub'],
      conv_lines=[['L', 'It was caught. Why write anything?'],
                  ['R', 'It was caught at five to three, after forty '
                        'checks.'],
                  ['L', 'And the control still worked.'],
                  ['R', 'It worked this time. Say that part out loud.'],
                  ['L', 'Who looks bad in your report?'],
                  ['R', 'Nobody. Two names look alike on one screen.']],
      conv_note='The report is about a screen and a time of day. No '
                'officer is named as careless anywhere in it.',
      model=[['Bassel', 'Nothing left the building. Nobody lost a '
                        'pound.'],
             ['Delal', 'The transfer was being prepared when Ziad '
                       'checked it.'],
             ['Delal', 'He noticed the beneficiary was the other Haddad.'],
             ['Delal', 'He stopped it at five to three, after forty '
                       'checks.'],
             ['Delal', 'He told you, and you are telling me.'],
             ['Bassel', 'Four lines, and no apology in them.'],
             ['Delal', 'And one argument: the two names sit side by side.'],
             ['Bassel', 'Which nobody upstairs can change without '
                        'knowing.']],
      frame=[['Change this', 'to this'],
             ['the four lines', 'background, moment, action, who was told'],
             ['the one argument', 'a fact about the work: a screen, a '
              'time, a form'],
             ['what you leave out', 'the apology, and no harm was done'],
             ['who is named', 'the person who caught it, and nobody '
              'else']],
      fig=F.contrast('TWO WAYS TO TELL A COLLEAGUE',
          'as a fact about the work', ['the transfer was being prepared '
                                       'when he checked it',
                                       'the beneficiary was the other '
                                       'Haddad',
                                       'he stopped it at five to three',
                                       'the two names sit side by side'],
          'as a story about a person', ['somebody nearly made a bad '
                                        'mistake',
                                        'he was not really concentrating',
                                        'luckily it was caught in time',
                                        'he should be more careful'],
          'This can be counted, and it can change a screen.',
          'This cannot be counted, and it stops the next report.'),
      fig_cap='The same near miss told two ways. Only the left-hand version '
              'is any use next quarter.',
      checklist=['I gave the four lines before any argument.',
                 'I put a time on the moment it was caught.',
                 'I named the person who caught it and nobody else.',
                 'My argument was about the work: a screen, a time, a '
                 'form.',
                 'I left out the apology and left out no harm was done.']),

 dict(title='Reading a log for a pattern', genre='manager briefing',
      point='A log is read for what repeats, and what repeats is described '
            'without a single person in the sentence.',
      rubric='In pairs. One has five lines of a log. One reads it aloud and '
             'says in two sentences what repeats and what it does not '
             'settle.',
      how='Two sentences only: what repeats, and what the log cannot tell '
          'you yet. Then say the one change you would ask for.',
      ask='What repeats in your own branch log, if you have read it?',
      icons=['book', 'balance', 'clock', 'screen'],
      conv=['Nour Tannous', 'Delal Osman'],
      conv_lines=[['L', 'Read the last line of the table to me.'],
                  ['R', 'Eight of the eleven were noticed after three.'],
                  ['L', 'And what does that settle?'],
                  ['R', 'Nothing yet. Made then, or found then.'],
                  ['L', 'So what do you ask for?'],
                  ['R', 'One box: what were you doing when you noticed?']],
      conv_note='Two sentences and one request. Nobody in the conversation '
                'is named except the person asking for the box.',
      model=[['Nour', 'Give me the log in two sentences.'],
             ['Delal', 'Eleven entries in three months, all on the same '
                       'two accounts, ten of them caught at the desk.'],
             ['Delal', 'The log does not settle whether the errors are '
                       'made after three or only found after three.'],
             ['Nour', 'And your request?'],
             ['Delal', 'One box on the form: what were you doing when you '
                       'noticed?'],
             ['Nour', 'What will that buy us next quarter?'],
             ['Delal', 'The hour to look at, and then the screen can be '
                       'changed.']],
      frame=[['Change this', 'to this'],
             ['what repeats', 'a count, and what it is on'],
             ['what it does not settle', 'one question the log cannot '
              'answer'],
             ['the request', 'one change, to a form or a screen'],
             ['who is named', 'nobody at all']],
      fig=F.step_sequence('READING A LOG IN TWO SENTENCES',
          ['count what repeats, and say what it is on',
           'say what the log cannot settle yet',
           'ask for one change, to a form or a screen',
           'stop, and name nobody'],
          stop_points=[4],
          note='The stop point is naming nobody. A log read with a name in '
               'it is the last log that branch will fill in.'),
      fig_cap='Four moves, two sentences. The fourth move is the one that '
              'keeps the log alive.',
      checklist=['I counted what repeats and said what it was on.',
                 'I said what the log cannot settle yet.',
                 'I asked for one change, to a form or a screen.',
                 'I named nobody in either sentence.',
                 'I said what the change would buy next quarter.']),
],
writing=[
 dict(title='An incident report, four lines', genre='incident report',
      point='Background, moment, action, and who you told. Four lines, four '
            'times, and nothing else.',
      rubric='Write the four-line report for the entry posted to 4471-02 '
             'instead of 4471-20.',
      how='One line each, in order, every line with a time in it. No '
          'apology and no sentence about whether it mattered.',
      prompts=['what you were doing, and from what time',
               'what you noticed, with the account numbers in',
               'what you did next, each step with its time',
               'who you told, and when',
               'nothing else at all'],
      scaffold=['I was ____________ from about ____________ .',
                'At ____________ I noticed ____________ .',
                'I stopped posting at ____________ ; I reversed it at '
                '____________ and reposted it at ____________ .',
                'I told ____________ at ____________ .',
                'Logged by ____________ , ____________ .'],
      model=['I was checking the morning entries from about 09:20.',
             'At 09:40 I noticed an entry for 40,000 posted to account '
             '4471-02 instead of 4471-20.',
             'I stopped posting at 09:40; I reversed the entry at 09:40 '
             'and reposted it correctly at 09:42.',
             'I told the operations officer at 09:45.',
             'Logged by B. Ayoub, 09:50.'],
      fig=F.form_annotated('A FOUR-LINE REPORT, MARKED UP',
          'the same report, with its jobs named',
          [['background', 'I was checking the morning entries from about '
                          '09:20.'],
           ['moment', 'At 09:40 I noticed 40,000 posted to 4471-02 '
                      'instead of 4471-20.'],
           ['action', 'Reversed at 09:40, reposted correctly at 09:42.'],
           ['told', 'I told the operations officer at 09:45.']],
          callouts=[(0, 'Twenty past nine is a different fact from five to '
                        'three.'),
                    (2, 'Two entries, two times. Nothing was rubbed out.')],
          note='Four lines, five times. A stranger can follow the whole '
               'morning from this.'),
      fig_cap='Four lines with their jobs named. The first is the one that '
              'is always missing from a first draft.',
      checklist=['the background in a continuous verb, with a time',
                 'the moment in the past simple, with the numbers in',
                 'every step of what I did next, each with its time',
                 'who I told, by name and time',
                 'no apology, and nothing about whether it mattered']),

 dict(title='A near miss nobody asked for', genre='near miss note',
      point='A near miss note describes the work, names the person who '
            'caught it, and ends with the one thing that made it possible.',
      rubric='Write the near miss note for the transfer that was nearly '
             'sent to the wrong Haddad.',
      how='Four lines as usual, then one more: the one thing that made the '
          'error possible. Name only the person who caught it.',
      prompts=['what was being done, and by what time of day',
               'what was noticed, with both names written out',
               'what was done next, with times',
               'who was told',
               'the one thing that made it possible'],
      scaffold=['A transfer was being prepared for ____________ when '
                '____________ .',
                'The beneficiary on the instruction was ____________ ; the '
                'customer is ____________ .',
                'It was stopped at ____________ , after about '
                '____________ checks.',
                'Reported to ____________ at ____________ .',
                'The two account names ____________ .'],
      model=['A transfer was being prepared for 18,000 when the second '
             'pair of eyes checked it at 14:55.',
             'The beneficiary on the instruction was Haddad Brothers; the '
             'customer is Haddad and Sons.',
             'It was stopped at 14:55, after about forty checks that '
             'afternoon.',
             'Reported to the operations officer at 15:05.',
             'The two account names sit one under the other on the same '
             'screen, with nothing between them.'],
      fig=F.phrase_box('A NEAR MISS NOTE, IN FIVE PARTS',
          [('what was being done',
            ['A transfer was being prepared for 18,000 when it was '
             'checked.']),
           ('what was noticed, both names written out',
            ['The instruction said Haddad Brothers; the customer is '
             'Haddad and Sons.']),
           ('what was done, with the time',
            ['It was stopped at 14:55, after about forty checks.']),
           ('the one thing that made it possible',
            ['The two names sit one under the other on the same screen.'])],
          note='Four parts and the fifth line. The fifth line is the only '
               'one anybody upstairs can act on.'),
      fig_cap='Five parts of a note nobody asked for. The last is the one '
              'that changes a screen.',
      checklist=['the background in the passive continuous, with a time',
                 'both names written out in full, not shortened',
                 'the time it was stopped, and how busy the afternoon was',
                 'only the person who caught it named',
                 'one line saying what made the error possible']),

 dict(title='A letter to a customer who did nothing wrong',
      genre='customer letter',
      point='When an error reached a customer, the letter gives the dates, '
            'says what was done, and asks nothing of him.',
      rubric='Write the letter to the customer whose account received '
             'money that was not his, and from which it was taken back the '
             'same afternoon.',
      how='One opening line, then the dates and the two entries. Say what '
          'you did and what he need not do. No apology in place of a fact, '
          'but say plainly that it was the bank error.',
      prompts=['the account and the two dates',
               'what went in, and what took it back',
               'why it happened, in one plain line',
               'what he does not have to do',
               'who he can telephone, by name'],
      scaffold=['Further to your account ____________ and the entries of '
                '____________ .',
                'An amount of ____________ was credited to your account in '
                'error at ____________ .',
                'It was reversed at ____________ the same day. Both entries '
                'remain visible on your statement.',
                'The error was ours: ____________ .',
                'You need take no action. If you have any question, '
                'telephone ____________ on ____________ .'],
      model=['Further to your account 5512-44 and the entries of 14 '
             'October.',
             'An amount of 18,000 was credited to your account in error at '
             '15:10.',
             'It was reversed at 16:40 the same day. Both entries remain '
             'visible on your statement.',
             'The error was ours: the money was intended for another '
             'customer with a similar name.',
             'You need take no action. If you have any question, telephone '
             'D. Osman on 2231 118.'],
      fig=F.mini_table('WHAT EACH LINE OF THE LETTER IS FOR',
          ['The line', 'The question it answers'],
          [['the account and the two dates',
            'which entries am I looking at?'],
           ['credited in error at 15:10, reversed at 16:40',
            'why are there two lines on my statement?'],
           ['the error was ours', 'did I do something wrong?'],
           ['you need take no action', 'what do I have to do now?']],
          highlight=[2]),
      fig_cap='Four lines, four questions. The third one is the question he '
              'is really telephoning about.',
      checklist=['the account number and both dates',
                 'both entries, with their times',
                 'one plain line saying the error was the bank',
                 'one line saying he need do nothing',
                 'a name and a telephone number, not the branch']),
],
cases_intro='Three situations from one quarter in one branch. Work in '
            'threes: two argue it out and one holds the four-line form and '
            'reads back what would actually be written on it. Ten minutes '
            'each for the first two, fifteen for the third.',
cases=[
 dict(title='The entry that was already out', tier='B',
      who=['Bassel Ayoub'],
      point='When an error has reached a customer, the order of work is '
            'recover, record, tell, and the writing happens the same day.',
      situation=['You were checking the afternoon entries at about half '
                 'past three when you noticed that 18,000 had been posted '
                 'to account 5512-44. It should have gone to 5512-04. The '
                 'entry was made at ten past three. That means it has been '
                 'on the wrong account for twenty minutes. The customer '
                 'has a telephone that tells him about credits.',
                 'It is Thursday afternoon. The operations officer has '
                 'gone to another branch and comes back at five. The '
                 'customer who received the money has banked with you for '
                 'nine years. The customer who should have received it is '
                 'expecting to pay a supplier this evening and has already '
                 'telephoned once.'],
      facts=['18,000 posted to 5512-44 instead of 5512-04 at 15:10.',
             'Noticed at about 15:30 while checking the entries.',
             'The operations officer is away until five.',
             'The intended customer has already telephoned once.'],
      question='What do you do, in what order, and what is written down '
               'before you go home?',
      questions=['Write the first two lines of the report exactly as you '
                 'would put them on the form.',
                 'Who do you telephone first, and what do you say to each '
                 'of the two customers?',
                 'The operations officer is back at five. Say in your own '
                 'words what you do before then and what waits for her.'],
      how='In threes. Ten minutes. One is the officer, one holds the form '
          'and reads back every line, one plays whichever customer '
          'telephones.',
      ask='Say your first line of the report out loud, with the time in it.',
      words=['the entry', 'the reversal', 'the correction',
             'the incident report'],
      language=[['The first two lines',
                 ['I was checking the afternoon entries at about 15:30.',
                  'I noticed 18,000 posted to 5512-44 instead of '
                  '5512-04.']],
                ['To the customer who should have had it',
                 ['The money was posted to the wrong account at ten past '
                  'three.',
                  'It will be on your account this afternoon and I will '
                  'ring you when it is.']],
                ['To the customer who received it',
                 ['An amount was credited to your account in error and has '
                  'been taken back.',
                  'You need take no action, and both lines will show on '
                  'your statement.']]]),

 dict(title='The near miss that makes a colleague look slow', tier='B',
      who=['Delal Osman', 'Bassel Ayoub'],
      point='A report that cannot be written without appearing to blame '
            'somebody is written about the work instead, and the work is '
            'usually where the cause is.',
      situation=['A payment for 40,000 was being prepared yesterday '
                 'afternoon when the second pair of eyes stopped it. The '
                 'name on the instruction did not match the account number '
                 'on it. The officer who had prepared it is sixty-one. He '
                 'has been at the branch longer than anybody. He is '
                 'already being talked about in the branch as slow with '
                 'the new screens.',
                 'The colleague who caught it does not want to write a '
                 'report, because he says it will be read as a complaint '
                 'about a man everybody likes. Your manager wants a report '
                 'because the same mismatch has now happened three times '
                 'this quarter, on three different desks.'],
      facts=['A 40,000 payment was stopped by the second pair of eyes.',
             'The name did not match the account number on the '
             'instruction.',
             'The same mismatch has happened three times this quarter.',
             'The colleague does not want to write it up.'],
      question='What goes on the form, in what words, so that it is true '
               'and about the work?',
      questions=['Write the four lines with no person in them except the '
                 'one who caught it.',
                 'What is the fifth line, about what made it possible?',
                 'Your colleague says it will be read as a complaint. '
                 'Answer him in your own words.'],
      how='In threes. Ten minutes. One is the colleague, one the officer, '
          'one reads every sentence back and says whether it is about a '
          'person or about the work.',
      ask='Say the fifth line out loud, the one about what made it '
          'possible.',
      words=['the near miss', 'the error', 'the log', 'to notice'],
      language=[['Four lines with no blame in them',
                 ['A payment for 40,000 was being prepared when it was '
                  'checked at 15:20.',
                  'The name on the instruction did not match the account '
                  'number on it.']],
                ['The fifth line',
                 ['The screen shows the name and the number in different '
                  'places.',
                  'This is the third mismatch of this kind on three '
                  'different desks this quarter.']],
                ['Answering the colleague',
                 ['Nobody is named in this except you, for catching it.',
                  'Three desks in a quarter is not three careless people; '
                  'it is one screen.']]]),

 dict(title='The report somebody would rather was not written',
      tier='C',
      who=['Delal Osman', 'Mazen Dib'],
      point='When an officer is asked to leave something out of a record, '
            'the answer is to write what happened, say that the record is '
            'complete, and let the next reader decide what it is worth.',
      situation=['An error went out on Monday and came back on Wednesday: '
                 '60,000 reached the wrong company and was returned after '
                 'two telephone calls and a letter. You were not involved. '
                 'You are writing the quarterly log summary because the '
                 'officer who usually writes it has left.',
                 'The branch manager has asked you to put this one in as '
                 'recovered without a loss. He would rather it did not go '
                 'in as an error that went out. He asked pleasantly and '
                 'made no threat of any kind. The quarter is otherwise '
                 'clean and the branch is being visited next month. He '
                 'says, truthfully, that no money was lost. He says, also '
                 'truthfully, that no customer complained.'],
      facts=['60,000 went to the wrong company on Monday.',
             'It was returned on Wednesday after two calls and a letter.',
             'No money was lost and nobody complained.',
             'The manager would rather it was logged as recovered without '
             'a loss.'],
      question='What do you write, what do you say to him, and what do you '
               'do if he asks again?',
      questions=['Write the line for the log exactly as you would put it.',
                 'What is true in what he says, and what does it not '
                 'change?',
                 'He asks you again on Friday. Say in your own words what '
                 'you do, and what you would want written down afterwards.'],
      how='In threes. Fifteen minutes. One is the manager, one the officer, '
          'one keeps the clock and reads back any sentence that leaves a '
          'fact out.',
      ask='Say the line you would put in the log, word for word.',
      words=['the error', 'the log', 'the incident report',
             'the near miss'],
      language=[['The line for the log',
                 ['Monday: 60,000 credited to the wrong company; returned '
                  'Wednesday.',
                  'Recovered in full. Two telephone calls and one letter.']],
                ['Agreeing with what is true',
                 ['No money was lost, and that goes in the same line.',
                  'Nobody complained, and that can go in as well.']],
                ['Keeping the record complete',
                 ['It went out, so the log has to say that it went out.',
                  'Whoever reads it can see that it was recovered on the '
                  'same line.']]]),
],
review_intro='Six items. Four are drills and two are the work itself. The '
             'four-line report is what this unit is for, so give it the '
             'time.',
review=[
 dict(title='The eight terms, in new sentences', skill='vocabulary',
      kind='gap',
      rubric='Write the missing term, and say why the other term was only a '
             'near miss.',
      how='None of these sentences appeared earlier in the unit. Each term '
          'is used once.',
      example='The line that takes an earlier line back.  →  reversal',
      bank=['the near miss', 'the error', 'the entry', 'the reversal',
            'the correction', 'the log', 'to notice',
            'the incident report'],
      bank_head='The eight terms',
      pics=['flash', 'cross', 'ledgerentry', 'book'],
      pairs=[['Stopped by the second pair of eyes before it went anywhere: '
              'a ____________ .', 'near miss'],
             ['A thing done wrongly, whether anybody saw it or not: an '
              '____________ .', 'error'],
             ['Forty thousand, account 4471-20, fourth of November: one '
              '____________ .', 'entry'],
             ['The second line, which takes the first one back, is the '
              '____________ .', 'reversal'],
             ['The third line, which puts it where it belongs, is the '
              '____________ .', 'correction'],
             ['Where every error is written in the order it happened: the '
              '____________ .', 'log'],
             ['To see, at a particular minute, that something is wrong is '
              'to ____________ .', 'notice'],
             ['Written the same day, so that a stranger can follow it: the '
              '____________ .', 'incident report']],
      fig=F.icon_cards('THE EIGHT TERMS, ONE LAST TIME',
          [('the near miss', 'flash'), ('the error', 'cross'),
           ('the entry', 'ledgerentry'),
           ('the reversal', 'transferchain'),
           ('the correction', 'tick'), ('the log', 'book'),
           ('to notice', 'flash'), ('the incident report', 'openform')],
          cols=4,
          note='Cover the words and say them from the pictures.'),
      fig_cap='Eight terms, eight pictures. Say the whole phrase, with its '
              'article.'),

 dict(title='Four sentences, read aloud', skill='listening', kind='choice',
      rubric='Listen to your teacher read each pair, then choose the one '
             'that belongs in a report, and say what is wrong with the '
             'other.',
      how='Your teacher reads each pair twice, at normal speed. Do not look '
          'at the page while you listen.',
      example='a) I was noticing the error.   b) I noticed the error at '
              '09:40.  →  b',
      bank=['a continuous verb for a moment', 'no time in it',
            'an apology instead of a fact', 'a judgement, not a record'],
      bank_head='What is wrong with the other',
      pics=['clock', 'calendar', 'speech', 'balance'],
      pairs=[['a) I was noticing the error.   b) I noticed the error at '
              '09:40.', 'b'],
             ['a) I reversed it straight away.   b) I reversed it at '
              '09:40.', 'b'],
             ['a) I am very sorry about this.   b) I told the operations '
              'officer at 09:45.', 'b'],
             ['a) No harm was done.   b) Both entries remain on the '
              'statement.', 'b']],
      fig=F.phrase_box('FOUR PAIRS, FOUR FAULTS',
          [('a continuous verb for a moment',
            ['I was noticing the error.']),
           ('no time in it', ['I reversed it straight away.']),
           ('an apology instead of a fact',
            ['I am very sorry about this.']),
           ('a judgement, not a record', ['No harm was done.'])],
          note='Name the fault before you choose the better sentence.'),
      fig_cap='Four faults. Every one of them appears in real reports, and '
              'the last one appears in most of them.'),

 dict(title='Four report lines, cold', skill='reading', kind='short',
      rubric='Read each line from a real report, then say which of the four '
             'lines it is meant to be and what is missing from it.',
      how='One sentence each. Name the line, then say what you would add.',
      bank=['background: no time', 'moment: no detail',
            'action: no times', 'told: no name'],
      bank_head='Which line, and what is missing',
      example='I was checking entries.  →  background: no time',
      pics=['ledgerentry', 'flash', 'tick', 'phone'],
      pairs=[['I was checking entries.', 'background: no time'],
             ['I noticed an error in an entry.', 'moment: no detail'],
             ['I reversed it and reposted it.', 'action: no times'],
             ['I reported it to the department.', 'told: no name']],
      fig=F.form_annotated('FOUR WEAK LINES, AND THE SAME FOUR MENDED',
          'as found, then as written',
          [['as found', 'I was checking entries.'],
           ['as written', 'I was checking the morning entries from about '
                          '09:20.'],
           ['as found', 'I noticed an error in an entry.'],
           ['as written', 'I noticed 40,000 posted to 4471-02 instead of '
                          '4471-20.']],
          callouts=[(1, 'A time turns a sentence into a fact.'),
                    (3, 'Two digits reversed. Now a reader can see it.')],
          note='Each mended line is seven words longer and worth a '
               'quarter of an hour to the next reader.'),
      fig_cap='Four lines, two of them mended. The mending is mostly times '
              'and numbers.'),

 dict(title='Past continuous and past simple, under pressure',
      skill='grammar', kind='short',
      rubric='Rewrite each pair as one sentence, and say why the longer '
             'action takes the continuous.',
      how='Say the correction aloud, then name the frame. One sentence, not '
          'two.',
      example='He counted the cash. The drawer jammed.  →  He was '
              'counting the cash when the drawer jammed.',
      bank=['was doing, when', 'while, was doing', 'was being done, when',
            'as soon as'],
      bank_head='Four frames',
      pics=['ledgerentry', 'clock', 'transferchain', 'tick'],
      pairs=[['I balanced the till. I found a note too many.',
              'I was balancing the till when I found a note too many'],
             ['He signed the forms. The manager came in.',
              'While he was signing the forms, the manager came in'],
             ['The statement was printed. The address changed.',
              'The statement was being printed when the address changed'],
             ['I heard the name. I put the telephone down.',
              'As soon as I heard the name, I put the telephone down']],
      fig=F.mini_table('WHICH ACTION TAKES WHICH FORM',
          ['The action', 'The form it takes'],
          [['the one that was going on', 'the past continuous'],
           ['the one that cut into it', 'the past simple'],
           ['a background with no person in it', 'was being done'],
           ['what you did next', 'the past simple, with as soon as']],
          highlight=[2]),
      fig_cap='Four actions, four forms. The third is the one that keeps a '
              'colleague out of a sentence he does not belong in.'),

 dict(title='The three questions, against a clock', skill='speaking',
      rubric='In pairs: take a partner through half an hour using only the '
             'three questions, and write the four lines as they answer.',
      how='Four minutes. Ask nothing that is not one of the three '
          'questions, and read the four lines back at the end.',
      model=['What were you doing, and from what time?',
             'What did you notice? Give me the numbers.',
             'What did you do next, and at what time?',
             'Who did you tell, and when?',
             'Now listen while I read the four lines back to you.'],
      checklist=['three questions only, in order',
                 'a time for the background and for every step',
                 'the numbers written down, not summarised',
                 'the four lines read back at the end',
                 'no why, and no apology written anywhere'],
      fig=F.step_sequence('FOUR MINUTES, THREE QUESTIONS',
          ['what were you doing, and from what time',
           'what did you notice, with the numbers',
           'what did you do next, with each time',
           'who did you tell, and when',
           'read the four lines back and let them correct you'],
          stop_points=[5],
          note='The stop point is the read-back. It is also where the '
               'times get corrected, every single time.'),
      fig_cap='Five moves, four minutes. The read-back is the only part '
              'that proves the report is right.'),

 dict(title='The fifth line', skill='writing',
      rubric='Write the fifth line for a near miss you know: the one thing '
             'that made the error possible.',
      how='One sentence about the work, not the worker. A screen, a form, '
          'two similar names, a time of day, a step everybody works round.',
      model=['The two account names sit one under the other on the same '
             'screen, with nothing between them.',
             'The form has no box for what the officer was doing, so the '
             'log cannot tell made-then from found-then.',
             'The second check is the last thing done before the counter '
             'closes, after about forty others.'],
      checklist=['one sentence, about the work',
                 'no person named in it at all',
                 'something somebody upstairs could actually change',
                 'tied to a fact already in the report above it',
                 'no suggestion that anybody was careless'],
      fig=F.mini_table('WHAT A FIFTH LINE CAN BE ABOUT',
          ['The thing', 'What it looks like in a note'],
          [['a screen', 'two names one under the other'],
           ['a form', 'no box for what you were doing'],
           ['a time of day', 'the last check before closing, after forty'],
           ['a step people work round', 'the second check done by the same '
            'person']],
          highlight=[3]),
      fig_cap='Four kinds of fifth line. The last one is the hardest to '
              'write and the most useful to read.'),
],

phrase_note='Four groups. The first two are the unit; the last two are what '
            'you say to a colleague who does not want a report written and '
            'to a customer who did nothing wrong.',
phrases=[['The four lines',
          ['I was checking the morning entries from about 09:20.',
           'At 09:40 I noticed 40,000 posted to 4471-02.',
           'I reversed it at 09:40 and reposted it at 09:42.',
           'I told the operations officer at 09:45.']],
         ['Saying what was going on',
          ['The transfer was being prepared when he checked it.',
           'While I was reversing it, the telephone rang.',
           'As soon as I saw it, I stopped posting.']],
         ['To a colleague who would rather not write it up',
          ['Nobody is named in this except you, for catching it.',
           'It worked this time, and that is worth saying out loud.',
           'Three desks in a quarter is one screen, not three people.']],
         ['To a customer who did nothing wrong',
          ['An amount was credited to your account in error at ten past '
           'three.',
           'It was reversed the same afternoon and both lines will show.',
           'You need take no action; telephone me if you have any '
           'question.']]],
phrase_fig_title='THIRTEEN SENTENCES',
phrase_fig_cap='Thirteen sentences. The third group is the one that keeps a '
               'log alive, and a dead log is worse than a bad quarter.',

fluency=dict(title='Half an hour in sixty seconds',
    rubric='Say a whole incident aloud, four lines with every time in them, '
           'in sixty seconds.',
    how='Three partners. Ninety seconds with the first, seventy-five with '
        'the second, sixty with the third. Every time in, every time.',
    point='You can report half an hour at the speed of a real Thursday '
          'afternoon.',
    content=['I was checking the afternoon entries from about half past '
             'three.',
             'At 15:30 I noticed 18,000 posted to 5512-44 instead of '
             '5512-04.',
             'As soon as I saw it I stopped and telephoned the customer who '
             'was waiting.',
             'I reversed it at 15:40 and reposted it correctly at 15:42.',
             'I told the operations officer at 17:05, when she came back.',
             'Logged at 17:15, with both customers telephoned.'],
    words=['the entry', 'the reversal', 'the correction', 'to notice',
           'the log', 'the incident report'],
    icons=['ledgerentry', 'clock', 'tick', 'book'],
    ask='Which time fell out first when you had only sixty seconds?',
    fig_title='NINETY SECONDS, THEN SEVENTY-FIVE, THEN SIXTY'),

end_fig_title='A NEAR MISS, WRITTEN DOWN, ON ONE PAGE',
end_fig_steps=['A near miss is the cheapest lesson a bank can buy, and it '
               'is only a lesson if somebody writes it down.',
               'Four lines: what you were doing, what you noticed, what '
               'you did next, who you told.',
               'The background takes the continuous, the moment takes the '
               'past simple, and every line carries a time.',
               'Put the numbers in. An error in an entry is not a fact; '
               '4471-02 instead of 4471-20 is a fact.',
               'A reversal and a correction are two entries, both visible. '
               'Nothing is ever rubbed out.',
               'Leave out the apology and leave out no harm was done. '
               'Whether harm was done is not yours to decide.',
               'Write about the work, not the worker. Eleven reports about '
               'two names changed a screen that had been wrong for eleven '
               'years.'],
end_fig_cap='The whole of Unit 8 on one page.',
end_fig_note='Seven lines. The sixth is the hardest to obey and the last is '
             'the reason the other six are worth anything.',
p10_ask='Which of the seven lines would change the next report you write?',
p10_recap=['You can say what you were doing when you noticed, using the '
           'past continuous with the past simple.',
           'You can write a four-line incident report with a time on every '
           'line, and a fifth line about what made it possible.',
           'You can tell a colleague why a near miss is worth writing up '
           'without putting anybody in the sentence.'],
)
