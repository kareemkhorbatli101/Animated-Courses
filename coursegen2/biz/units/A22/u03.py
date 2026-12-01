# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='A2.2',
allow=['screen', 'screens', 'button', 'buttons', 'noon', 'twin', 'lighten', 'lightened'],
title='The Email, Line by Line',
strap='CEFR A2.2  ·  Grammar: each and every, with has — each '
      'line has a job  ·  One working email, taken apart line by '
      'line until every part earns its place',
threads={'domain': ['the subject line', 'the body', 'the '
                    'sign-off'],
         'function': ['naming each line’s job', 'writing '
                      'the ask clearly', 'choosing reply, '
                      'reply-all or forward']},
can_do=['name the parts of an email and say what each part is '
        'for',
        'write a subject line that carries the whole message',
        'put one clear ask in the body, with a by-when',
        'choose the right greeting and sign-off for the '
        'reader',
        'choose between reply, reply-all and forward — and say '
        'why'],
recycles='the names and titles from Unit 2 — they head every '
         'email — and Unit 1’s floor, where the readers '
         'sit.',
prepares='Unit 4, where emails carry the calendar, and Unit 10, '
         'where one task runs from inbox to done.',

warm=['Open your own inbox in your head. Which emails did you '
      'open first today — and what made you open them?',
      'An email is read in a different room, at a different '
      'hour, in a different mood. What does that change about '
      'the writing?',
      'Reply, reply-all, forward: three buttons, three very '
      'different journeys. When has a message of yours gone '
      'further than you planned?'],
warm_fig=F.mini_table('ONE EMAIL, SIX LINES',
    ['Line', 'Its job'],
    [['the subject line', 'carries the whole message in eight '
      'words'],
     ['the greeting', 'sets the distance: Dear, Hi, or the '
      'bare name'],
     ['the first line', 'says why you are writing, at once'],
     ['the ask', 'one thing, one owner, one by-when'],
     ['the sign-off', 'closes at the same distance it '
      'opened'],
     ['the name', 'yours — with your team, while you are '
      'new']],
    highlight=[3]),
warm_fig_cap='Six lines with six jobs. The ask is the heart: '
             'one thing, one owner, one by-when.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE INBOX',
    [('the subject line', 'envelope'), ('the body', 'form'),
     ('the sign-off', 'pen'), ('to reply', 'send'),
     ('to attach', 'parcel')], cols=5,
    note='Five words. By the end of this unit you will build a '
         'whole working email from them.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the six lines of an email — subject, '
             'greeting, first line, ask, sign-off, name — each '
             'with its job.',

preview_intro='Everything in this unit uses these eight terms '
              'and these ten sentences. Read this page first. '
              'Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 3',
set_fig_cap='The eight terms you will be able to use by the '
            'end of this unit.',
set=[
 dict(term='the subject line', pos='noun', thread='domain',
      definition='the one line the reader sees before '
                 'opening',
      example='The subject line is the whole email for a busy '
              'reader.',
      collocation='a clear subject line  ·  an empty subject '
                  'line', recycle=[4, 10]),
 dict(term='the greeting', pos='noun', thread='domain',
      definition='the opening words: Dear Ms Tanaka, Hi '
                 'Omar',
      example='The greeting sets the distance for the whole '
              'email.',
      collocation='a formal greeting  ·  open with a '
                  'greeting', recycle=[4, 7]),
 dict(term='the body', pos='noun', thread='domain',
      definition='the middle of the email, where the message '
                 'lives',
      example='Keep the body to one screen, and one ask.',
      collocation='the body of the email  ·  a short '
                  'body', recycle=[4, 10]),
 dict(term='the sign-off', pos='noun', thread='domain',
      definition='the closing words before your name: best '
                 'regards, thanks',
      example='The sign-off closes at the distance the '
              'greeting opened.',
      collocation='a warm sign-off  ·  sign off with '
                  'thanks', recycle=[7, 10]),
 dict(term='to attach', pos='verb', thread='function',
      definition='to send a file with the email',
      example='Attach the order first; the email that says '
              '“attached” with nothing attached is a '
              'classic.',
      collocation='attach the file  ·  find it '
                  'attached', recycle=[4, 8]),
 dict(term='to reply', pos='verb', thread='function',
      definition='to answer the sender, and only the '
                 'sender',
      example='Reply to Omar alone; the floor does not need '
              'this.',
      collocation='reply to the sender  ·  reply by '
                  'Friday', recycle=[4, 10]),
 dict(term='to forward', pos='verb', thread='function',
      definition='to send a received email on to somebody '
                 'else',
      example='Forward the question to the right title, with '
              'one line of your own.',
      collocation='forward it to  ·  forward with a '
                  'note', recycle=[9, 10]),
 dict(term='to scan', pos='verb', thread='function',
      definition='to read fast, eyes jumping, looking for '
                 'the point',
      example='Busy readers scan; write so that scanning '
              'works.',
      collocation='scan the inbox  ·  scan for the '
                  'ask', recycle=[9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you '
         'go on.',
receptive=[
 dict(term='the inbox', definition='where the emails arrive '
      'and wait',
      example='The inbox is a queue that never quite '
              'empties.'),
 dict(term='reply-all', definition='the button that answers '
      'everybody on the email',
      example='Reply-all sends your answer to every name on '
              'the list.'),
 dict(term='cc', definition='the copy line: people who should '
      'see, not act',
      example='Put Omar in cc so he can see it went.'),
 dict(term='the attachment', definition='the file that '
      'travels with the email',
      example='The attachment is the order; the email is its '
              'envelope.'),
 dict(term='the thread', definition='the chain of replies '
      'under the newest message',
      example='Read the thread down before you forward it '
              'on.'),
 dict(term='the by-when', definition='the date or time an ask '
      'needs',
      example='An ask without a by-when waits forever, '
              'politely.'),
 dict(term='the one-screen rule', definition='a working email '
      'fits on one screen',
      example='Past one screen, write a document and attach '
              'it.'),
 dict(term='Dear / Hi / the bare name', definition='the three '
      'steps of the greeting ladder',
      example='Dear Ms Tanaka; Hi Omar; Carlos — three '
              'distances.'),
 dict(term='best regards', definition='the safe, middle '
      'sign-off',
      example='Best regards closes almost anything '
              'politely.'),
 dict(term='the out-of-office', definition='the automatic '
      'answer when somebody is away',
      example='Her out-of-office says: back Monday, ask '
              'Ingrid.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They build a working email and '
               'choose the right button for it.',
phrases=[
 ('Naming the jobs',
  ['Each line has a job, and the subject line has the '
   'biggest one.',
   'Every email has one reader to serve.']),
 ('Writing the ask',
  ['Could you check the Brightwell price by Thursday?',
   'One thing, one owner, one by-when.']),
 ('Opening and closing',
  ['Dear Ms Tanaka — and close with best regards.',
   'Hi Omar — and thanks is enough at this distance.']),
 ('Choosing the button',
  ['Reply to the sender; reply-all only when every name '
   'must act.',
   'Forward it to the right title, with one line of '
   'yours on top.']),
],
phrase_note='Each and every take a singular verb: each line '
            'has, every email has. The ask is the line to '
            'master — one thing, one owner, one by-when.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the one-email-six-lines table above. Do this '
      'before you read anything else in this unit.',
  pairs=[('the subject line', 'the one line seen before '
          'opening'),
         ('the body', 'where the message lives'),
         ('the sign-off', 'the closing words before your '
          'name'),
         ('to reply', 'to answer the sender alone'),
         ('to forward', 'to send a received email on'),
         ('to scan', 'to read fast, looking for the '
          'point')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term '
                         'is used once.',
      example='The subject line is the whole email for a '
              'busy reader.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ ____________ is the whole '
              'email for a busy reader.', 'subject line'),
             ('The ____________ sets the distance for the '
              'whole email.', 'greeting'),
             ('Keep the ____________ to one screen, and one '
              'ask.', 'body'),
             ('The ____________ closes at the distance the '
              'greeting opened.', 'sign-off'),
             ('____________ the order first.', 'Attach'),
             ('____________ to Omar alone; the floor does '
              'not need this.', 'Reply'),
             ('____________ the question to the right '
              'title.', 'Forward'),
             ('Busy readers ____________; write so that it '
              'works.', 'scan')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the '
             'one that does not, and say why.',
      how='Say your reason out loud. More than one reason '
          'can be right.',
      example='the subject line / the body / the sign-off / '
              'to reply  —  to reply is a verb, the others '
              'are parts',
      bank=['a part of the email', 'something you do', 'a '
            'button', 'a reader word'],
      bank_head='The four groups these words fall into',
      pics=['envelope', 'send', 'book', 'person'],
      pairs=[('the subject line / the body / the sign-off / '
              'to reply', 'to reply'),
             ('to attach / to forward / to scan / the '
              'greeting', 'the greeting'),
             ('reply / reply-all / forward / the '
              'thread', 'the thread'),
             ('Dear / Hi / best regards / the '
              'attachment', 'the attachment'),
             ('attach / reply / forward / inbox', 'inbox')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='a clear subject line',
      how='These are the words that live together. Learn '
          'them in pairs.',
      pairs=[('a clear ____________ line', 'subject'),
             ('the ____________ of the email', 'body'),
             ('____________ off with thanks', 'sign'),
             ('____________ the file', 'attach'),
             ('____________ to the sender', 'reply'),
             ('____________ it with a note', 'forward')]),
 dict(kind='short', rubric='Say these out loud to your '
                           'partner. Then write them.',
      example='Name the biggest job.  (Each line has a job, '
              'and the subject line has the biggest one.)',
      how='Use the sentences from the preview page. Then '
          'build the same ask about something from your own '
          'week — one thing, one owner, one by-when.',
      pairs=[('Name the biggest job.',
              'Each line has a job, and the subject line '
              'has the biggest one.'),
             ('Say who the email serves.',
              'Every email has one reader to serve.'),
             ('Write the ask.',
              'Could you check the Brightwell price by '
              'Thursday?'),
             ('Say the ask rule.',
              'One thing, one owner, one by-when.'),
             ('Choose the button for the sender only.',
              'Reply to the sender; reply-all only when '
              'every name must act.'),
             ('Pass a question on.',
              'Forward it to the right title, with one '
              'line of yours on top.')]),
],

g_point='each and every, with has',
g_source='the email sentences on the preview page',
g_rule=['Each looks at the parts one by one: each line has a '
        'job.',
        'Every covers the whole set: every email has one reader.',
        'Both take a singular verb: has, not have.',
        'Each of them also takes has: each of the lines has '
        'a job.',
        'All takes have — the one that changes: all the '
        'lines have jobs.'],
g_mnemonic_title='FOUR SHAPES OF EACH AND EVERY',
g_mnemonic=[('each … has', 'the parts, one by one',
             'Each line has a job.', 'form'),
            ('every … has', 'the whole set, swept',
             'Every email has one reader.', 'envelope'),
            ('each of … has', 'the parts, picked from the '
             'set',
             'Each of the lines has a job.', 'book'),
            ('all … have', 'the set together — the verb '
             'changes',
             'All the lines have jobs.', 'person')],
g_mnemonic_cap='One by one, the whole set, picked from the '
               'set, and all together: four shapes, and only '
               'the last one takes have.',
g_mnemonic_note='If you only learn one thing, learn the '
                'singular: each has, every has. The s on has '
                'is the grammar of this unit.',
g_fig=('TWO EMAILS, SAME QUESTION', 'THE HEAVY ONE',
       ['Subject: (none)',
        'Dear all, I hope this finds you well…',
        'Three screens about the background.',
        'Somewhere inside: a question, with no name and no '
        'date.'],
       'THE WORKING ONE',
       ['Subject: Brightwell price — check by Thursday?',
        'Hi Priya,',
        'Could you check the Brightwell price against the '
        'May list?',
        'By Thursday noon if you can — the order goes out '
        'Friday. Thanks, Omar.'],
       'nobody is named, nothing lands, nothing moves',

       'one reader, one ask, one by-when — it moves'),
g_fig_cap='The same question, written twice. The working one '
          'can be answered from the subject line alone.',
g_tasks=[
 dict(kind='gap', rubric='Write each, every, or all.',
      example='____________ line has a job.  →  Each',
      pairs=[('____________ line has a job.', 'Each'),
             ('____________ email has one reader to '
              'serve.', 'Every'),
             ('____________ the lines have jobs.', 'All'),
             ('____________ of the attachments has a '
              'name.', 'Each'),
             ('____________ reply goes to the whole '
              'list.', 'Every'),
             ('____________ the readers scan '
              'first.', 'All')]),
 dict(kind='short', rubric='Rewrite each heavy line as a '
                           'working one.',
      example='Subject: (none)  →  Subject: Brightwell '
              'price — check by Thursday?',
      pairs=[('Subject: (none)',
              'Subject: Brightwell price — check by '
              'Thursday?'),
             ('Dear all, I hope this finds you well…',
              'Hi Priya,'),
             ('Three screens about the background.',
              'One screen: the question, then the two '
              'facts it needs.'),
             ('A question with no name and no date.',
              'Could you check it by Thursday noon, '
              'Priya?'),
             ('Somebody should probably look at this.',
              'Priya — could you look at this today?'),
             ('Thanks in advance for your kind '
              'attention.',
              'Thanks, Omar.')]),
 dict(kind='short', rubric='Answer from the one-email-six-'
                           'lines table at the start of this '
                           'unit.',
      example='Which line is the whole email for a busy '
              'reader?  (the subject line)',
      pairs=[('Which line is the whole email for a busy '
              'reader?', 'the subject line'),
             ('What does the greeting set?', 'the distance: '
              'Dear, Hi, or the bare name'),
             ('What must the first line do?', 'say why you '
              'are writing, at once'),
             ('What are the ask’s three parts?', 'one '
              'thing, one owner, one by-when'),
             ('What does the sign-off match?', 'the '
              'distance the greeting opened'),
             ('What rides with your name while you are '
              'new?', 'your team')]),
 dict(kind='gap', rubric='Find what is wrong in each line '
                         'and write the right word.',
      example='Each line have a job.  →  has',
      pairs=[('Each line have a job.', 'has'),
             ('Every emails has one reader.', 'email'),
             ('All the lines has jobs.', 'have'),
             ('Each of the attachment has a name.', 'attachments'),
             ('Reply-all to the sender alone.', 'Reply'),
             ('Forward it with one line of you on '
              'top.', 'yours')]),
],

listen_intro='Three recordings. Each one is short. Do the '
             'task before you listen, then the task while '
             'you listen, then the task after. The '
             'transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='One email, taken apart', genre='orientation '
            'briefing',
      what='Ingrid taking one real email apart with Priya, '
           'line by line, job by job',
      speakers=['Ingrid Olsen', 'Priya Nair'],
      conv_lines=[('L', 'Here is a good email. Let us '
                        'take it apart.'),
                  ('R', 'Like the floor and the people '
                        'before it.'),
                  ('L', 'Same method. Each line has a '
                        'job, or it goes.'),
                  ('R', 'Starting with the subject '
                        'line.'),
                  ('L', 'The biggest job of all. Eight '
                        'words that carry '
                        'everything.'),
                  ('R', 'Then the reader never opens '
                        'blind.')],
      conv_note='Six turns: the method, and the line with '
                'the biggest job.',
      conv_cap='An email taken apart the way the floor was: '
               'part by part, job by job.',
      fig=F.step_sequence('THE EMAIL, LINE BY LINE',
            ['The subject line: the whole message in eight '
             'words.',
             'The greeting: the distance chosen — Dear, '
             'Hi, or the name.',
             'The first line: why you are writing, at '
             'once.',
             'The ask: one thing, one owner, one '
             'by-when.',
             'The sign-off and name: closed at the same '
             'distance, signed with your team.'],
            note='Five lines. Listen for which line busy '
                 'readers never get past.'),
      fig_cap='The shape of the taking-apart, before you '
              'hear it.',
      script=[('Ingrid', 'You know the floor and you know '
               'the people. Today: the email.'),
              ('Priya', 'The thing I write forty times a '
               'day.'),
              ('Ingrid', 'Which is why we take one apart '
               'properly, once. Here — a real one, from '
               'Omar.'),
              ('Priya', 'Subject: Brightwell price — '
               'check by Thursday?'),
              ('Ingrid', 'Stop there. That is the biggest '
               'job already done.'),
              ('Priya', 'The subject line?'),
              ('Ingrid', 'For a busy reader, the subject '
               'line is the whole email. Many answers '
               'happen without the email ever being '
               'opened.'),
              ('Priya', 'So it must carry the thing and '
               'the when.'),
              ('Ingrid', 'Eight words or fewer, and it '
               'can. Next line.'),
              ('Priya', 'Hi Priya. Friendly.'),
              ('Ingrid', 'The greeting sets the distance. '
               'Hi for the desk next to yours, Dear for '
               'the floor above. Match it when you '
               'answer.'),
              ('Priya', 'Then the first line: could you '
               'check the Brightwell price against the '
               'May list?'),
              ('Ingrid', 'Why he is writing, in the first '
               'breath. No weather, no hoping I am '
               'well.'),
              ('Priya', 'And then the by-when. Thursday '
               'noon — the order goes out Friday.'),
              ('Ingrid', 'The ask, complete: one thing, '
               'one owner — you — and one by-when, with '
               'its reason.'),
              ('Priya', 'And the end: thanks, Omar.'),
              ('Ingrid', 'Closed at the distance it '
               'opened. Hi at the top, thanks at the '
               'bottom. They are a pair.'),
              ('Priya', 'Each line has a job.'),
              ('Ingrid', 'And any line without one goes. '
               'That is the whole lesson.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose which line has '
                 'the biggest job.',
          how='Use the line-by-line figure. Decide, then '
              'listen.',
          example='The biggest job belongs to   a) the '
                  'greeting   b) the subject line   c) the '
                  'sign-off.   Answer: b',
          bank=['the subject', 'the greeting', 'the ask',

                'the sign-off'],
          bank_head='The lines of the email',
          pics=['envelope', 'speech', 'form', 'pen'],
          pairs=[('Many answers happen   a) too late   b) '
                  'without the email being opened   c) by '
                  'phone', 'b'),
                 ('The greeting and the sign-off are   a) '
                  'a pair   b) optional   c) the same '
                  'line', 'a'),
                 ('A line without a job   a) stays   b) '
                  'goes   c) moves up', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='Today: the email.',
               pairs=[('The thing I write ____________ '
                       'times a day.', 'forty'),
                      ('For a busy reader, the subject '
                       'line is the whole '
                       '____________.', 'email'),
                      ('Eight words or fewer, and it '
                       '____________.', 'can'),
                      ('The greeting sets the '
                       '____________.', 'distance'),
                      ('No weather, no hoping I am '
                       '____________.', 'well'),
                      ('Hi at the top, thanks at the '
                       'bottom. They are a '
                       '____________.', 'pair')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What is the subject line, for a busy '
                       'reader?  (the whole email)',
               pairs=[('What is the method, carried over '
                       'from Units 1 and 2?',
                       'take it apart — each part has a '
                       'job, or it goes'),
                      ('What is the subject line for a '
                       'busy reader?',
                       'the whole email — many answers '
                       'happen unopened'),
                      ('What does the greeting set?',
                       'the distance — Hi next door, Dear '
                       'for the floor above'),
                      ('What makes Omar’s ask '
                       'complete?',
                       'one thing, one owner, one by-when '
                       'with its reason'),
                      ('What happens to a line without a '
                       'job?',
                       'it goes')])),
 dict(title='Eight words that do everything', genre='desk-'
            'side coaching',
      what='Omar teaching Priya the subject line — the eight '
           'words that decide an email’s whole life',
      speakers=['Omar Haddad', 'Priya Nair'],
      conv_lines=[('L', 'An email’s life is decided '
                        'before it is opened.'),
                  ('R', 'By the subject line.'),
                  ('L', 'Eight words. The thing, the '
                        'ask, the when.'),
                  ('R', 'And the empty subject line?'),
                  ('L', 'An envelope with no address. It '
                        'waits at the bottom '
                        'forever.'),
                  ('R', 'Politely ignored.')],
      conv_cap='The subject line: eight words that decide '
               'everything.',
      fig=F.mini_table('SUBJECT LINES, GOOD AND BAD',
            ['Subject', 'Its fate'],
            [['(none)', 'opened last, if ever'],
             ['Quick question', 'opened late — which '
              'question? whose?'],
             ['Brightwell', 'opened by the curious — the '
              'ask still hidden'],
             ['Brightwell price — check by Thursday?',

              'answered from the inbox, often unopened'],
             ['URGENT!!!', 'opened once, trusted '
              'never']],
            highlight=[3]),
      fig_cap='Five subjects, five fates. The working one '
              'carries the thing, the ask and the when.',
      script=[('Priya', 'Omar, be honest. How many of my '
               'first-week emails did you open at '
               'once?'),
              ('Omar', 'The ones whose subject lines told '
               'me why. So — two?'),
              ('Priya', 'Out of many. What happened to '
               'the rest?'),
              ('Omar', 'They waited. Not from unkindness — from numbers. Forty emails, one '
               'lunchtime.'),
              ('Omar', 'An email’s life is decided '
               'before it is opened, by eight words or '
               'fewer.'),
              ('Priya', 'The subject line.'),
              ('Omar', 'The thing, the ask, the when. '
               'Brightwell price — check by Thursday. '
               'That one I answer from the inbox, '
               'without opening it at all.'),
              ('Priya', 'And “quick question”?'),
              ('Omar', 'Whose question? About what? Quick for who? It tells me nothing, so it '
               'waits.'),
              ('Priya', 'And the empty subject line?'),
              ('Omar', 'An envelope with no address. It '
               'sinks to the bottom and waits there, '
               'politely, forever.'),
              ('Priya', 'What about urgent, in big '
               'letters?'),
              ('Omar', 'Works exactly once. The second '
               'urgent that is not urgent, and your '
               'name means noise. Spend that word like '
               'money.'),
              ('Priya', 'So the subject line is a '
               'promise.'),
              ('Omar', 'A promise the email must keep. '
               'Say Brightwell in the subject, talk '
               'about Brightwell in the body — nothing '
               'else.'),
              ('Priya', 'One email, one subject, one '
               'ask.'),
              ('Omar', 'And when the subject changes, '
               'change the subject line. A thread '
               'called Brightwell that is now about '
               'the summer party helps nobody '
               'search.'),
              ('Priya', 'Eight words, chosen like a '
               'title.'),
              ('Omar', 'They are a title. Write them '
               'last, after the body — when you '
               'finally know what the email is '
               'about.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose when an '
                 'email’s life is decided.',
          how='Use the subjects table. Decide, then '
              'listen.',
          example='The life is decided   a) at the sign-off '
                  '  b) before opening   c) never.   '
                  'Answer: b',
          bank=['the numbers', 'the promise', 'urgent',

                'the title'],
          bank_head='The four ideas of the coaching',
          pics=['clock', 'tick', 'cross', 'pen'],
          pairs=[('The rest of the emails waited because '
                  'of   a) unkindness   b) the numbers   '
                  'c) rules', 'b'),
                 ('“Urgent” works   a) always   b) exactly '
                  'once   c) never', 'b'),
                 ('Write the subject line   a) first   b) '
                  'last   c) never', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='So — two?',
               pairs=[('Forty emails, one '
                       '____________.', 'lunchtime'),
                      ('…decided before it is opened, by '
                       'eight words or '
                       '____________.', 'fewer'),
                      ('An envelope with no '
                       '____________.', 'address'),
                      ('Spend that word like '
                       '____________.', 'money'),
                      ('A promise the email must '
                       '____________.', 'keep'),
                      ('They are a ____________.', 'title')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What decides an email’s life?  '
                       '(the subject line, before '
                       'opening)',
               pairs=[('Why did Priya’s emails wait?',
                       'arithmetic — forty emails, one '
                       'lunchtime'),
                      ('What are the subject’s three '
                       'parts?',
                       'the thing, the ask, the when'),
                      ('What is the empty subject line?',
                       'an envelope with no address — it '
                       'waits forever'),
                      ('Why spend “urgent” like money?',
                       'it works exactly once'),
                      ('When do you write the subject '
                       'line?',
                       'last — when you know what the '
                       'email is about')])),
 dict(title='The three-screen email', genre='told '
            'experience',
      what='Carlos telling Priya about the longest email he '
           'ever wrote, and the sentence that cured him',
      speakers=['Carlos Rivera', 'Priya Nair'],
      conv_lines=[('L', 'My first English email was '
                        'three screens long.'),
                  ('R', 'Three screens!'),
                  ('L', 'I was afraid of being unclear, '
                        'so I said everything '
                        'twice.'),
                  ('R', 'And the answer?'),
                  ('L', 'One line, a week later: what '
                        'do you need from me?'),
                  ('R', 'The whole email, asked back at '
                        'you.')],
      conv_cap='Three screens out, one line back: what do '
               'you need from me?',
      fig=F.contrast('THE SAME FEAR, TWO CURES',
            'SAY EVERYTHING', ['Afraid of being '
                               'unclear.',
                               'So: three screens, '
                               'everything twice.',
                               'The reader drowns, and '
                               'waits a week.',
                               'The ask is never '
                               'found.'],
            'SAY THE ASK', ['Afraid of being '
                            'unclear.',
                            'So: the ask first, in one '
                            'line.',
                            'Then only the facts that '
                            'ask needs.',
                            'Answered the same '
                            'morning.'],
            'long is not clear', 'short, built round the '
            'ask, is clear'),
      fig_cap='The same fear, cured two ways. Only one of '
              'them gets answered the same morning.',
      script=[('Priya', 'Carlos, Ingrid says you have an '
               'email story too.'),
              ('Carlos', 'The three-screen email. My '
               'famous one.'),
              ('Priya', 'Three screens. What was it '
               'about?'),
              ('Carlos', 'A delivery problem. Simple, '
               'underneath. But my English was new and '
               'I was afraid.'),
              ('Priya', 'Afraid of what?'),
              ('Carlos', 'Of being unclear. So I '
               'explained everything. Twice. With the '
               'history of the warehouse thrown in.'),
              ('Priya', 'And you sent it to—'),
              ('Carlos', 'The department head. Three '
               'screens. On a Monday.'),
              ('Priya', 'What came back?'),
              ('Carlos', 'For a week, nothing. Then one '
               'line: what do you need from me?'),
              ('Priya', 'Oh.'),
              ('Carlos', 'The kindest hard sentence I '
               'ever got. My whole email, asked back '
               'at me.'),
              ('Priya', 'Because the ask was buried.'),
              ('Carlos', 'Screen two, paragraph four. I '
               'needed one signature. One!'),
              ('Priya', 'So what is the cure?'),
              ('Carlos', 'Write the ask first. One '
               'line. Then keep only the facts that '
               'ask needs. Everything else — delete, '
               'or attach.'),
              ('Priya', 'And the fear of being '
               'unclear?'),
              ('Carlos', 'Backwards, it turned out. '
               'Long is where unclear hides. Short is '
               'where it cannot.'),
              ('Priya', 'What do you need from me.'),
              ('Carlos', 'I ask it of my own emails '
               'now, before I send. If the email '
               'cannot answer it in one line, it is '
               'not ready.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose where the ask '
                 'was hiding.',
          how='Look at the two-cures figure. Decide, then '
              'listen.',
          example='The ask was   a) in the subject   b) '
                  'buried deep   c) missing.   Answer: b',
          bank=['the fear', 'the email', 'the answer',

                'the cure'],
          bank_head='The four parts of the story',
          pics=['cross', 'envelope', 'speech', 'tick'],
          pairs=[('The email was about   a) a delivery '
                  'problem   b) a party   c) a price', 'a'),
                 ('The answer took   a) an hour   b) a '
                  'week   c) a month', 'b'),
                 ('Carlos needed   a) a meeting   b) one '
                  'signature   c) money', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='The three-screen email. My famous '
                       'one.',
               pairs=[('But my English was new and I was '
                       '____________.', 'afraid'),
                      ('So I explained everything. '
                       '____________.', 'Twice'),
                      ('Then one line: what do you '
                       '____________ from me?', 'need'),
                      ('The kindest ____________ sentence '
                       'I ever got.', 'hard'),
                      ('Screen two, paragraph four. I '
                       'needed one ____________.', 'signature'),
                      ('Long is where unclear '
                       '____________.', 'hides')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What came back after a week?  (one '
                       'line: what do you need from me?)',
               pairs=[('Why was the email three screens '
                       'long?',
                       'fear of being unclear — so he said '
                       'everything twice'),
                      ('What came back, and when?',
                       'one line, a week later: what do '
                       'you need from me?'),
                      ('Where was the ask hiding?',
                       'screen two, paragraph four — one '
                       'signature'),
                      ('What is the cure?',
                       'the ask first, then only the facts '
                       'it needs'),
                      ('What question tests every email '
                       'now?',
                       'what do you need from me — '
                       'answerable in one line')])),
],

speaking=[
 dict(title='The email, spoken first', genre='scripted '
            'model',
      rubric='Say an email out loud before writing it: '
             'subject, greeting, ask, by-when, sign-off.',
      how='Work in pairs. Read the model twice. Then build one aloud for a real ask in your own week.',
      model=[('You', 'Subject: Brightwell price — check by '
              'Thursday?'),
             ('You', 'Hi Priya.'),
             ('You', 'Could you check the Brightwell price '
              'against the May list?'),
             ('You', 'By Thursday noon if you can — the '
              'order goes out Friday.'),
             ('You', 'Thanks, Omar.'),
             ('Partner', 'Answerable from the subject '
              'line. Send it.')],
      conv=['Priya Nair', 'Omar Haddad'],
      conv_lines=[('L', 'Subject: delivery note missing — '
                        'resend today?'),
                  ('R', 'The thing, the ask, the when. '
                        'Good.'),
                  ('L', 'Then two lines of body and '
                        'thanks.'),
                  ('R', 'One screen. One ask. '
                        'Send.')],
      frame=[['Change this', 'To this'],
             ['Brightwell price', 'your real thing'],
             ['check', 'your real ask verb'],
             ['Thursday noon', 'your real by-when'],
             ['Hi / thanks', 'the distance your reader '
              'needs']],
      fig=F.phrase_box('THE EMAIL, IN FIVE SPOKEN LINES', [
          ('Subject', ['Brightwell price — check by '
                       'Thursday?']),
          ('Greeting', ['Hi Priya,']),
          ('The ask', ['Could you check it against the May '
                       'list?']),
          ('The by-when', ['By Thursday noon — the order '
                           'goes out Friday.']),
          ('Close', ['Thanks, Omar.'])]),
      fig_cap='An email said aloud in five lines. If it '
              'works spoken, it works sent.',
      checklist=['the subject carried thing, ask and when',
                 'the ask came in the first breath of the '
                 'body',
                 'the by-when had its reason',
                 'greeting and sign-off matched']),
 dict(title='The heavy email, lightened', genre='register '
            'shift',
      rubric='A partner reads the heavy lines; you lighten '
             'each one.',
      how='Your partner reads the heavy column from the '
          'grammar figure. You answer with the working '
          'twin. Then swap.',
      model=[('Partner', 'Subject: (none)'),
             ('You', 'Subject: Brightwell price — check by '
              'Thursday?'),
             ('Partner', 'Dear all, I hope this finds you '
              'well…'),
             ('You', 'Hi Priya.'),
             ('Partner', 'Somewhere inside, a question '
              'with no name and no date.'),
             ('You', 'Could you check it by Thursday, '
              'Priya? The order goes Friday.')],
      frame=[['Change this', 'To this'],
             ['no subject', 'thing, ask, when in eight '
              'words'],
             ['dear all', 'one named reader'],
             ['three screens', 'one screen, one ask'],
             ['no date', 'a by-when with its reason']],
      fig=F.contrast('THE SAME EMAIL, TWO WEIGHTS',
            'HEAVY', ['no subject',
                      'dear all, I hope…',
                      'the ask on screen two'],
            'WORKING', ['the subject carries it all',
                        'one named reader',
                        'the ask in the first line'],
            'waits a week, then gets a question back',

            'answered the same morning'),
      fig_cap='Every heavy line has a working twin, and the '
              'twin is always shorter.',
      checklist=['every heavy line got a working twin',
                 'each twin was shorter than its '
                 'original',
                 'the ask always landed in the first '
                 'line',
                 'one reader was named every time']),
 dict(title='The three buttons', genre='role-play with a '
            'task',
      rubric='Choose reply, reply-all or forward for three '
             'arriving emails — and say why out loud.',
      how='Student A reads an arriving email from a card; '
          'student B chooses the button, names the readers, '
          'and speaks the answer’s first line. Then '
          'swap.',
      model=[('Partner', 'Omar asks you alone: is the '
              'Brightwell file ready?'),
             ('You', 'Reply — to Omar only. The floor '
              'does not need this.'),
             ('You', 'Hi Omar — yes, attached.'),
             ('Partner', 'Ingrid asks the whole team: who '
              'can take Friday’s visitor?'),
             ('You', 'Reply to Ingrid alone. '
              'Reply-all would give the whole floor my '
              'Friday.'),
             ('You', 'Hi Ingrid — I can take Friday.')],
      conv=['Priya Nair', 'Carlos Rivera'],
      conv_lines=[('L', 'A supplier question I cannot '
                        'answer.'),
                  ('R', 'Forward it to the buyer — with '
                        'one line of yours on top.'),
                  ('L', 'Priya — this one is yours, I '
                        'think. From Velda, about '
                        'May.'),
                  ('R', 'The one line is the kindness. '
                        'Never a bare forward.')],
      cards=[dict(who='Email card 1', brief='From Ms '
                  'Tanaka to the whole department: the '
                  'meeting moves to Tuesday. You have a '
                  'clash only Ingrid can fix. Choose: who '
                  'hears about your clash — everybody, or '
                  'the calendar’s owner alone?'),
             dict(who='Email card 2', brief='From a '
                  'supplier to you: a price question that '
                  'belongs to purchasing. Choose the '
                  'button, the reader, and the one line '
                  'you write on top — and read the thread '
                  'below before you send it on.')],
      fig=F.step_sequence('CHOOSING THE BUTTON',
            ['Who asked — and who actually needs the '
             'answer?',
             'Reply: the sender alone. The everyday choice.',
             'Reply-all: only when every name must act on '
             'your answer.',
             'Forward: to the right title, with one line '
             'of yours on top.',
             'Before any forward: read the thread below, '
             'to the bottom.'],
            stop_points=[4],
            note='The marked step is the careful one: a '
                 'forward sends the whole thread, not just '
                 'your line.'),
      fig_cap='Five moves of the button choice. The thread '
              'check is the one that prevents the bad '
              'day.',
      checklist=['the first choice was reply, to the sender alone',
                 'reply-all was defended out loud or not '
                 'used',
                 'every forward carried one line on top',
                 'the thread was read before it '
                 'travelled']),
],

reading=[
 dict(title='A working email, taken apart', genre=
      'textbook extract',
      fig=F.mini_table('EACH LINE, AND WHAT IT EARNS',
            ['Line', 'What it earns'],
            [['a subject with thing, ask and when', 'an '
              'answer, often unopened'],
             ['a named reader', 'an owner — the question '
              'cannot fall between desks'],
             ['the ask in the first line', 'a reader who '
              'knows why they are reading'],
             ['a by-when with its reason', 'a place in '
              'the reader’s day'],
             ['a matched greeting and sign-off', 'the '
              'right distance, kept']],
            highlight=[2]),
      fig_cap='Five earning lines. An email is not written; '
              'it is built.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['What does the by-when earn?',
                      'Which line stops a question falling '
                      'between desks?']),
      text=[
       'An email looks like writing, and that look '
       'misleads. A letter is read in order, start to '
       'finish, by a reader who has sat down for it. '
       'An email is scanned, standing up, between two '
       'other emails, by a reader whose day is already '
       'full. Writing for that reader is less like writing a letter and more like building a small machine. Each line has a job, and any line without one slows the machine down.',
       'The subject line does the heaviest work. For '
       'the busy reader it is the whole email: the '
       'thing, the ask and the when, in eight words or '
       'fewer. Brightwell price — check by Thursday? A '
       'subject built like that is often answered '
       'straight from the inbox, the email itself never '
       'opened. An empty subject, by the same numbers, sinks politely to the bottom and waits there forever.',
       'The greeting sets the distance — Dear Ms '
       'Tanaka, Hi Omar, or the bare Carlos of a fast '
       'thread — and the sign-off closes at the same '
       'distance. They are a pair, and a mismatch reads strangely: a Dear opening with a bare name below it is a suit jacket over sports shoes. One more line earns its keep while you are new. The name at the bottom travels with your team — Priya Nair, purchasing — because forty people cannot yet place a bare Priya. By month three, the team falls away by itself, and the bare name means you have arrived.',
       'The body serves the ask. The first line says '
       'why you are writing — no weather, no hoping '
       'you are well, which the reader scans past '
       'anyway. Then the ask itself, complete: one '
       'thing, one owner, one by-when, and the '
       'by-when with its reason. By Thursday noon — '
       'the order goes out Friday. A reason turns a '
       'deadline from a demand into a fact of the '
       'shared world.',
       'Everything else answers one question: what '
       'does this ask need? The two facts it needs, '
       'keep. The history, the background, the second '
       'question — delete, attach, or send '
       'separately. One email, one ask is not a style '
       'choice. It is how asks survive: two asks in '
       'one email means the easy one is answered and '
       'the hard one quietly dies.',
       'And the whole building has a size limit: one '
       'screen. Past one screen, the reader starts '
       'to scan, and scanning finds only what is '
       'built to be found. If the message truly '
       'needs three screens, it is not an email; it '
       'is a document with an email as its '
       'envelope. Write the document, attach it, and '
       'let the email do what emails do best: carry '
       'one clear ask to one named reader, and come '
       'back answered.'],
      source=('One-ask emails, informative subject lines '
              'and front-loaded requests are standard '
              'business-writing guidance.',
              'Common workplace practice, described for '
              'learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='How is an email read?  (scanned, '
                       'standing up, between two '
                       'others)',
               pairs=[('How is an email read?',
                       'scanned, between two other '
                       'emails, by a full day'),
                      ('What is an email, if not '
                       'writing?',
                       'a small machine — each line has a '
                       'job'),
                      ('What can a built subject line '
                       'earn?',
                       'an answer straight from the '
                       'inbox, unopened'),
                      ('What are the greeting and '
                       'sign-off?',
                       'a pair, closed at the same '
                       'distance'),
                      ('Why one email, one ask?',
                       'two asks means the hard one '
                       'quietly dies'),
                      ('What is a three-screen '
                       'message?',
                       'a document with an email as its '
                       'envelope')])},
      post=dict(kind='short', rubric='Why is it built this '
                                     'way? Answer in a few '
                                     'words.',
               example='Why does the reason ride with the '
                       'by-when?  (it turns a demand into '
                       'a shared fact)',
               pairs=[('Why does the reason ride with the '
                       'by-when?',
                       'it turns a demand into a fact of '
                       'the shared world'),
                      ('Why does the first line skip the '
                       'weather?',
                       'the reader scans past it '
                       'anyway'),
                      ('Why does the easy ask kill the '
                       'hard one?',
                       'the easy one gets answered; the '
                       'email feels done'),
                      ('When does a message stop being an '
                       'email?',
                       'past one screen — then it is a '
                       'document to attach')])),
 dict(title='The thread that travelled too far', genre=
      'annotated scene',
      fig=F.contrast('ONE FORWARD, TWO WAYS',
            'THE FAST FORWARD', ['A supplier asks about '
                                 'a price.',
                                 'Forwarded to the '
                                 'buyer in two '
                                 'seconds.',
                                 'Below it: the whole '
                                 'thread — including '
                                 'the old discount '
                                 'talk.',
                                 'Now the supplier’s '
                                 'question has an '
                                 'answer, and the '
                                 'buyer has a '
                                 'problem.'],
            'THE CAREFUL FORWARD', ['The same question '
                                    'arrives.',
                                    'The thread is read '
                                    'to the bottom '
                                    'first.',
                                    'The old talk is '
                                    'cut; one line '
                                    'goes on top.',
                                    'The question '
                                    'travels; nothing '
                                    'else does.'],
            'the button is fast and blind', 'the reader '
            'is slow and sighted'),
      fig_cap='The same forward, two ways. The thread below '
              'travels with every forward — read it '
              'first.',
      pre=dict(rubric='Look at the two forwards. Find three '
                      'things.',
               how='Twenty seconds. You will read about '
                   'each one next.',
               items=['what rides below every forward',
                      'what the careful forwarder cuts',
                      'who gets a problem from the fast '
                      'one']),
      text=[
       'Here is the smallest button with the longest '
       'reach: forward. One click, and an email you '
       'received becomes an email somebody else '
       'receives — with everything underneath it. The '
       'thread travels whole. That is the whole story '
       'of this scene, told twice.',
       'The fast version happens on a busy morning. A '
       'supplier writes to Priya with a price '
       'question that belongs to a colleague. Priya '
       'does the right thing at the wrong speed: '
       'forward, name, send, two seconds, next '
       'email. What she did not do was look down. '
       'Below the supplier’s question sat the whole thread: weeks of back-and-forth. In it, two lines where the supplier’s own manager talked numbers never meant for Northgate’s eyes. And further down, one line of Priya’s own, complaining about a late delivery in words she would have chosen differently for an audience.',
       'Nothing terrible happens. This is not a '
       'disaster story. The colleague reads the thread, looks up for a second, says nothing. '
       'The complaint sits in somebody else’s inbox now, forever, slightly out of place. The cost is small, constant and unseen — a little less free and easy writing in the next email, a little more care about '
       'what gets written at all.',
       'The careful version costs forty seconds. '
       'The same question arrives; the same '
       'forward is the right move. But first: read '
       'down. The eye walks the thread to the bottom, asking one question of every part. Does the next reader need this — and would every writer here be happy for them to see it? The old numbers go. '
       'The complaint goes. What remains is the '
       'question itself, and on top of it, one '
       'line in Priya’s own voice: this one '
       'is yours, I think — from Velda, about the '
       'May prices.',
       'That one line is not decoration. A bare forward hands the reader a question: why am I reading this? The line on top answers '
       'it before it is asked — what this is, why '
       'it has come to you. It is the difference '
       'between handing somebody a file and '
       'throwing it onto their desk.',
       'So let the rule be the sighted one: the button is fast, but the thread is history, and history travels. Read to the '
       'bottom, cut what should stay, write your '
       'line on top. Forty seconds, every time — bought back the first time a thread does not travel too far. And let the rule write backwards too: write every email as if it might one day be forwarded, because it might. Not fearfully — just cleanly. The writer who complains only out loud, over coffee, and whose emails hold only work has nothing to worry about later. Email is paper that copies itself; the coffee break forgets by morning.'],
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What travels with every forward?  '
                       '(the whole thread below)',
               pairs=[('What travels with every '
                       'forward?',
                       'the whole thread underneath'),
                      ('What sat in the thread, unseen?',
                       'the supplier’s own numbers, '
                       'and Priya’s grumble'),
                      ('What kind of story is this, and '
                       'what is the cost?',
                       'not a disaster — a small, '
                       'constant, invisible cost'),
                      ('What question does the careful '
                       'eye ask?',
                       'does the next reader need this — '
                       'and would every writer be '
                       'happy?'),
                      ('What does the one line on top '
                       'answer?',
                       'why am I reading this — before '
                       'it is asked'),
                      ('What does the careful way '
                       'cost?',
                       'forty seconds, every time')])},
      post=dict(kind='short', rubric='What is missing? '
                                     'Write what the '
                                     'careful forward does '
                                     'instead.',
               example='Forward, name, send, two seconds.  '
                       '(read the thread to the bottom '
                       'first)',
               pairs=[('Forward, name, send, two '
                       'seconds.',
                       'read the thread to the bottom '
                       'first'),
                      ('The old numbers travel.',
                       'the old talk is cut before '
                       'sending'),
                      ('A bare forward, a puzzle.',
                       'one line on top: what this is, '
                       'why it is yours'),
                      ('The complaint lives in another inbox.',
                       'nothing travels that its writer would be sorry for')])),
 dict(title='Why shorter is kinder', genre='explainer',
      fig=F.step_sequence('THE ONE-SCREEN RULE, AND ITS '
                          'REASONS',
            ['Your reader’s day is full before your '
             'email arrives.',
             'Every extra line spends their time — the '
             'one thing you cannot give back.',
             'The ask first; then only what the ask '
             'needs.',
             'Past one screen: write a document, attach '
             'it, keep the email as the envelope.',
             'Short is not cold. Short, with a warm '
             'line, is the kindest shape there is.'],
            note='Five reasons. The last one answers the '
                 'fear that makes emails long.'),
      fig_cap='The one-screen rule is not a style rule. It '
              'is arithmetic plus kindness.',
      pre=dict(rubric='Before you read: one minute with '
                      'your partner.',
               how='Answer in your own words. Then read, '
                   'and compare with how people write in '
                   'your own country’s workplaces.',
               items=['Is a long message respectful or '
                      'heavy, where you come from?',
                      'What makes you stop reading an '
                      'email halfway?']),
      text=[
       'In many schools of the world, longer means '
       'more respectful. The long letter shows '
       'effort; the full page shows respect for the reader; short is for shopping lists. Learners '
       'carry that schooling into their first '
       'working inbox — and meet a world that runs '
       'on the opposite rule, and for a reason worth understanding rather than just following.',
       'The reason is simple numbers. A working reader '
       'meets forty, sixty, eighty emails a day, '
       'between the meetings and the real work. '
       'At that volume, reading is a budget. Every '
       'line you write spends your reader’s '
       'time — the one resource nobody can give '
       'back. A three-screen email does not say “I '
       'respect you enough to write at length.” '
       'At volume, it says “my time matters more '
       'than yours.” Nobody means that. The inbox '
       'hears it anyway.',
       'So the working world turns the politeness round. Short shows respect for the reader. The ask in the first line is not cold; it is a gift — the reader knows in five seconds '
       'whether this is for them, for now, for '
       'later. The by-when with its reason lets '
       'them place you in their day without '
       'guessing. The one-screen limit is the '
       'writer doing the work of choosing, so '
       'the reader does not have to do the work '
       'of searching.',
       'But short has one risk, and learners feel it at once: short can sound cold, '
       'especially translated from languages '
       'whose politeness lives in length. The '
       'answer is not to grow the email back. It '
       'is one warm line, placed well. Hope the '
       'move went smoothly. Good luck with '
       'Friday. Thanks for the fast turnaround '
       'last week. One line, real and specific, warms a whole short email — and costs the budget almost nothing. The same reading budget explains two more small habits of working mail. Short lines in a list are not lazy writing; they are scanning made easy — three short lines beat one long sentence at finding time. And the answer written at the top, above the old thread, saves every later reader the search.',
       'There is one more kindness hiding in '
       'short emails: they are easier to answer. '
       'A long email asks the reader to match '
       'its length, and so it waits for the '
       '“proper moment” that never comes. A '
       'short email with one clear ask can be '
       'answered between two meetings, from a '
       'phone, in a doorway. Write short, and '
       'you will be answered fast — not because '
       'people like you more, but because you '
       'became easy.',
       'So keep the respect you were taught; '
       'change its shape. The effort that once '
       'went into length now goes into '
       'choosing: one reader, one ask, one '
       'screen, one warm line. That is the full '
       'page, translated.'],
      source=('Email volume statistics and plain-language '
              'business writing guidance support the '
              'practices described.',
              'Common workplace practice, described for '
              'learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What does longer mean, in many '
                       'schools?  (more respectful)',
               pairs=[('What schooling do learners '
                       'carry in?',
                       'longer means more respectful'),
                      ('What is reading, at inbox '
                       'volume?',
                       'a budget — every line spends the '
                       'reader’s time'),
                      ('What does a three-screen email '
                       'say, at volume?',
                       'my time matters more than yours '
                       '— though nobody means it'),
                      ('What cures the coldness of '
                       'short?',
                       'one warm line, real and '
                       'specific'),
                      ('Why are short emails answered '
                       'fast?',
                       'they can be answered between two '
                       'meetings — you became easy'),
                      ('What is the full page, '
                       'translated?',
                       'one reader, one ask, one screen, '
                       'one warm line')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the budget idea in your own '
              'words.',
          example='Short emails are rude everywhere.  —  '
                  'false: at volume, short honours the '
                  'reader',
          bank=['the schooling', 'the numbers', 'the '
                'warm line', 'the easy answer'],
          bank_head='The four ideas of the reading',
          pics=['book', 'coin', 'star', 'tick'],
          pairs=[('In many schools, the full page shows respect for the reader.', 'true'),
                 ('The cure for cold short emails is '
                  'longer emails.',
                  'false — one warm, specific line'),
                 ('Long emails wait for a proper moment '
                  'that never comes.', 'true'),
                 ('People answer short emails fast out '
                  'of friendship.',
                  'false — because the answer became '
                  'easy'),
                 ('The old respect is thrown away.',
                  'false — it changes shape: effort '
                  'goes into choosing')])),
],

writing=[
 dict(title='The working email', genre='email',
      rubric='Write the five-line email for a real ask from '
             'your week.',
      how='Subject with thing, ask and when; one named '
          'reader; the ask first; the by-when with its '
          'reason; matched close.',
      fig=F.form_annotated('THE EMAIL, LINE BY LINE', 'FIVE '
            'LINES',
            [('Subject', 'Brightwell price — check by '
              'Thursday?'),
             ('Greeting', 'Hi Priya,'),
             ('The ask', 'could you check it against the '
              'May list?'),
             ('The by-when', 'by Thursday noon — the '
              'order goes out Friday'),
             ('Close', 'thanks, Omar')],
            callouts=[(0, 'the whole email, in eight '
                          'words'),
                      (3, 'the reason rides with the '
                          'date')]),
      fig_cap='Five lines, one machine. Answerable from the '
              'subject alone.',
      model=['Subject: Brightwell price — check by '
             'Thursday?',
             'Hi Priya,',
             'Could you check the Brightwell price against '
             'the May list?',
             'By Thursday noon if you can — the order goes '
             'out Friday.',
             'Thanks, Omar.'],
      scaffold=['The subject: thing, ask, when', 'The '
                'greeting, at the right distance', 'The '
                'ask, first', 'The by-when, with its '
                'reason', 'The matched close'],
      checklist=['the subject could be answered alone',
                 'the ask came in the first line',
                 'the by-when carried its reason',
                 'greeting and sign-off matched']),
 dict(title='The forward line', genre='note',
      rubric='Write the one line that goes on top of three '
             'different forwards.',
      how='One for a question that belongs to a colleague, '
          'one for information only, one for an email that '
          'needs a decision above you.',
      fig=F.mini_table('THE LINE ON TOP',
            ['The forward', 'The line'],
            [['a question for a colleague', 'this one is '
              'yours, I think — from Velda, about '
              'May'],
             ['information only', 'no action — just so '
              'you have seen it'],
             ['a decision above you', 'this needs your '
              'call: two options below'],
             ['the rule under them', 'never a bare '
              'forward — the line says why']],
            highlight=[3]),
      fig_cap='Three forwards, three lines. The line answers '
              '“why am I reading this?” before it is '
              'asked.',
      model=['This one is yours, I think — from Velda, '
             'about the May prices.',
             'No action needed — just so you have seen '
             'it.',
             'This needs your call: two options in the '
             'thread below, both workable.'],
      scaffold=['The yours-I-think line', 'The no-action '
                'line', 'The your-call line'],
      checklist=['each line said what and why in one '
                 'breath',
                 'no forward went bare',
                 'the no-action line freed the reader',
                 'the decision line named what was '
                 'needed']),
 dict(title='The follow-up', genre='pocket lines',
      rubric='Write the three-line follow-up for an '
             'unanswered ask — kind, light, and easy to '
             'answer.',
      how='The original ask went a week ago. Three lines: '
          'the gentle lift, the ask again in one line, and '
          'the easy out.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['the gentle lift', 'just lifting this back '
              'up — no rush on my side'],
             ['the ask again', 'could you check the May '
              'price when you get a minute?'],
             ['the easy out', 'and if this is the wrong '
              'desk, point me right and I will take it '
              'there'],
             ['the rule under them', 'a follow-up blames '
              'the inbox, never the reader']],
            highlight=[3]),
      fig_cap='Three lines that bring an ask back without '
              'weight. The inbox takes the blame; nobody '
              'else does.',
      model=['Just lifting this back up — I know the week '
             'has been full.',
             'Could you check the May price when you get a '
             'minute?',
             'And if this is the wrong desk, point me '
             'right and I will take it there.'],
      scaffold=['The lift, with no blame', 'The ask, '
                'shorter than before', 'The easy out'],
      checklist=['the lift blamed the inbox, not the '
                 'reader',
                 'the ask was one line, shorter than the '
                 'original',
                 'the easy out was real',
                 'the whole thing fit in three '
                 'lines']),
],

review_intro='Five activities, one for each skill. None of '
             'them repeats a task you have already done: the '
             'terms are the same, the sentences are new. Do '
             'them in order. They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The email, rebuilt',
   kind='order', rubric='Put the five lines of the working '
                        'email in order.',
   how='Then say why the ask comes before the facts.',
   example='Subject: Brightwell price — check by Thursday?  '
           '—  1',
   bank=['the subject', 'the greeting', 'the ask', 'the '
         'by-when', 'the close'],
   bank_head='The five lines these belong to',
   pics=['envelope', 'speech', 'form', 'pen'],
   pairs=[('Subject: Brightwell price — check by '
           'Thursday?', '1'),
          ('Hi Priya,', '2'),
          ('Could you check it against the May '
           'list?', '3'),
          ('By Thursday noon — the order goes out '
           'Friday.', '4'),
          ('Thanks, Omar.', '5')],
   fig=F.step_sequence('THE EMAIL, IN ORDER',
     ['The subject.', 'The greeting.', 'The ask.',
      'The by-when.', 'The close.'],
     stop_points=[2],
     note='The marked line is the ask — first in the body, '
          'always.'),
   fig_cap='Five lines, once they are in the right '
           'order.'),
 dict(skill='listening', title='Four small things from '
                               '5.3',
   kind='choice', rubric='Listen to 5.3 once more and '
                         'circle a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='Carlos sent the email on   a) a Friday   b) a '
           'Monday   c) a holiday.   Answer: b',
   bank=['the reader', 'the wait', 'the buried ask', 'the '
         'test'],
   bank_head='The four small things to listen for this '
             'time',
   pics=['person', 'clock', 'form', 'tick'],
   pairs=[('The email went to   a) a colleague   b) the '
           'department head   c) a supplier', 'b'),
          ('The ask sat on   a) screen one   b) screen '
           'two, paragraph four   c) the subject', 'b'),
          ('Carlos needed   a) one signature   b) a '
           'report   c) nothing', 'a'),
          ('His test question now:   a) is it polite?   '
           'b) what do you need from me?   c) is it '
           'long enough?', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the embarrassment', 'where the ask was '
       'buried'],
      ['the lesson', 'who the email went to'],
      ['the cure', 'the exact test question']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The inbox hour',
   rubric='Sort five arriving subject lines out loud: '
          'answer now, open later, or ask for a better '
          'subject.',
   how='Student B reads five subjects from the unit’s '
       'tables and figures. You sort each aloud, with the '
       'why. Then swap.',
   model=[('Partner', 'Brightwell price — check by '
           'Thursday?'),
          ('You', 'Answer now, from the inbox — the '
           'subject carries it all.'),
          ('Partner', 'Quick question.'),
          ('You', 'Open later — whose question, about '
           'what? The subject tells me nothing.'),
          ('Partner', '(no subject)'),
          ('You', 'Bottom of the pile — an envelope with '
           'no address.')],
   checklist=['each subject got a fate and a why',
              'the working subject was answered '
              'unopened',
              'the empty one sank, politely',
              'one answer asked for a better subject, '
              'kindly'],
   fig=F.conversation('THE INBOX HOUR',
     dict(name='You', role='sorting the pile', skin='4',
          hair='black', style='tied', tunic='teal'),
     dict(name='The inbox', role='five subjects, one '
          'lunchtime', skin='1', hair='fair',
          style='tied', tunic='green'),
     [('R', 'Brightwell price — check by Thursday?'),
      ('L', 'Answer now — the subject carries it '
            'all.'),
      ('R', 'Quick question.'),
      ('L', 'Later. Whose question, about what?')],
     note='Forty emails, one lunchtime: the subject line '
          'decides every fate.'),
   fig_cap='The inbox hour: five subjects sorted the way '
           'busy readers sort them.'),
 dict(skill='writing', title='The subject line, three '
                             'ways',
   rubric='Write the subject line for three emails you '
          'might really send.',
   how='One ask, one piece of news, one question upward — all from your own work or study. '
       'Eight words or fewer each, with the when where one '
       'exists.',
   model=['May price check — by Thursday?',
          'Delivery note found — no action needed.',
          'Tuesday meeting — may I bring the Velda '
          'question?'],
   scaffold=['An ask with a when', 'News with its '
             'action-or-not', 'A question upward'],
   checklist=['each subject held eight words or fewer',
              'the ask subject carried its when',
              'the news subject said no action needed',
              'each could be answered or filed '
              'unopened'],
   fig=F.mini_table('THE SUBJECT, THREE WAYS',
     ['Kind', 'The shape'],
     [['the ask', 'thing — ask by when?'],
      ['the news', 'thing — action or none'],
      ['the question up', 'meeting — may I …?']],
     highlight=[0]),
   fig_cap='Three kinds of subject, one discipline: the '
           'reader decides from eight words.'),
 dict(skill='reading', title='Working or heavy?',
   kind='sort', rubric='Sort the lines: write W for working '
                       'and H for heavy.',
   columns=('W', 'H'),
   how='The test: does the line do a job for the reader? '
       'Then lighten two of the heavy ones.',
   example='Subject: Brightwell price — check by '
           'Thursday?  —  W',
   bank=['does a job', 'spends time', 'names and dates',

         'hides the ask'],
   bank_head='What makes each line working or heavy',
   pics=['tick', 'cross', 'envelope', 'clock'],
   pairs=[('Subject: Brightwell price — check by '
           'Thursday?', 'W'),
          ('I hope this email finds you well in these '
           'busy times.', 'H'),
          ('Could you check the May price by Thursday '
           'noon?', 'W'),
          ('Further to my earlier message regarding the above-mentioned matter…', 'H'),
          ('No action needed — just so you have seen '
           'it.', 'W'),
          ('Kindly do the needful as soon as you are able.', 'H')],
   fig=F.contrast('WORKING AND HEAVY',
     'WORKING', ['the subject that answers itself',
                 'the ask with its when',
                 'no action needed'],
     'HEAVY', ['hopes and weathers',
               'aforementioned matters',
               'the needful, undefined'],
     'every line does a job', 'every line spends the '
     'reader’s budget'),
   fig_cap='Working lines do jobs. Heavy lines spend time. '
           'Sort them fast, every time.'),
],

fluency=dict(
  title='The email aloud, three times',
  rubric='Say the whole working email out loud, with three '
         'different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same email every '
      'time. Nothing new goes in.',
  content=['Subject: Brightwell price — check by '
           'Thursday?',
           'Hi Priya,',
           'Could you check the Brightwell price against '
           'the May list?',
           'By Thursday noon if you can — the order goes '
           'out Friday.',
           'Thanks, Omar.',
           'And before sending: what do you need from me? '
           '— answered in one line.'],
  words=['the subject line', 'the greeting', 'the body',

         'the sign-off', 'to attach', 'to reply', 'to '
         'forward', 'to scan'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can build a working email aloud: a subject '
        'that answers itself, the ask first, the by-when '
        'with its reason, and a close that matches its '
        'greeting.',
  ask='Which line fell out first when you spoke faster — '
      'and what does the reader lose when that line '
      'goes?',
  icons=['envelope', 'form', 'pen', 'send']),

cases_intro='Three short cases from real inboxes. Each one '
            'can be answered in more than one way. Work in '
            'threes. Say what you would do, and give a '
            'reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='The ask that died in a long email',
  situation=['You wrote a careful, polite, two-screen '
             'email to Felix a week ago. It had two asks '
             'in it. He answered the easy one — the '
             'meeting time — and the hard one, the May '
             'numbers, has gone quiet without a word.',
             'Felix is not ignoring you. Your hard ask is '
             'simply buried in an answered email.'],
  who=['Priya Nair'],
  facts=['An answered email feels done to its reader.',
         'Two asks in one email: the easy one survives.',
         'The follow-up should be shorter than the '
         'original, not longer.',
         'The inbox takes the blame; the reader never '
         'does.'],
  question='How do you bring a buried ask back to life?',
  questions=['Why does an answered email feel done?',
             'What does the new, one-ask email look '
             'like?',
             'What voice keeps the follow-up light?'],
  words=['the body', 'the subject line', 'to reply', 'to '
         'scan'],
  language=[('The clean restart', ['New email, new '
                                   'subject: May numbers '
                                   '— by Friday?',
                                   'One ask this time, '
                                   'alone in the '
                                   'light.']),
            ('The light touch', ['Pulling this one out '
                                 'of my last email — it '
                                 'got buried under the '
                                 'meeting question.',
                                 'My burying, not your '
                                 'missing.'])],
  how='In threes. Five minutes. Felix is friendly and busy; the rescue must cost him nothing.',
  point='You can bring a buried ask back with a clean '
        'one-ask email — new subject, shorter than the '
        'original, the burying owned as yours — and '
        'learn the rule forward: one email, one ask.',
  ask='Say the new subject line, and the one sentence '
      'that owns the burying.',
  note='Nobody failed here except the email’s '
       'shape. The case is the one-ask rule, learned '
       'the usual way: afterwards.',
  icons=['envelope', 'cross', 'tick', 'clock']),
 dict(tier='C', title='The reply-all moment',
  situation=['Ms Tanaka emails the whole department: the '
             'quarterly meeting moves to Tuesday. You '
             'have a real clash — a supplier visit only '
             'you can take. Your thumb waits between reply and reply-all.',
             'Forty colleagues are on this email. One of '
             'them needs your clash. Which one?'],
  who=['Priya Nair'],
  facts=['Reply-all sends your Tuesday to forty '
         'inboxes.',
         'The clash belongs to the calendar’s '
         'owner, not the department.',
         'Every needless reply-all teaches the floor to half-read its inbox.',
         'The test: who must act on my answer?'],
  question='Reply, or reply-all — and to which reader?',
  questions=['Who actually needs to act on your clash?',
             'What does each needless reply-all cost '
             'the floor?',
             'When would reply-all be right for this '
             'email?'],
  words=['to reply', 'the subject line', 'the greeting',

         'the sign-off'],
  language=[('The quiet reply', ['Reply — to Ms Tanaka '
                                 'alone, or to Ingrid, '
                                 'who holds the '
                                 'calendar.',
                                 'Hi Ms Tanaka — '
                                 'Tuesday clashes with '
                                 'the Velda visit; may '
                                 'I send Carlos?']),
            ('The test, said aloud', ['Who must act on '
                                      'my answer? One '
                                      'person. Then one '
                                      'person hears '
                                      'it.'])],
  how='In threes. Five minutes. One person plays the '
      'department: every needless reply-all makes them say “again?” out loud.',
  point='You can hold the reply-all line with one test — '
        'who must act on my answer? — and send the '
        'clash quietly to the one calendar that can fix '
        'it.',
  ask='Say the test aloud, then the first line of the '
      'quiet reply.',
  note='Reply-all is not a bad button; it is for answers all forty must act on. The case is about the other '
       'thirty-nine mornings.',
  icons=['send', 'person', 'balance', 'tick']),
 dict(tier='C', title='The email you wrote angry',
  situation=['A supplier’s mistake has cost you an '
             'afternoon. The email you have just written '
             'is accurate, justified — and hot. Every '
             'sentence is true and every sentence has '
             'teeth. Your finger is on send.',
             'You are completely right, and you know it. That is exactly what makes this email dangerous.'],
  who=['Priya Nair', 'Omar Haddad'],
  facts=['Email keeps hot words fresh forever and forwards them easily.',
         'You will work with this supplier next month '
         'too.',
         'The facts are strong enough to stand without '
         'the teeth.',
         'An email can wait an hour; an afternoon is '
         'already lost.'],
  question='What happens between this draft and send?',
  questions=['What does the hot version cost next '
             'month?',
             'What survives when the teeth are taken '
             'out?',
             'Who could read it first, and what would '
             'you ask them?'],
  words=['the body', 'the sign-off', 'to forward', 'to '
         'scan'],
  language=[('The hour rule', ['Save to drafts. The '
                               'facts will still be '
                               'true at three '
                               'o’clock.',
                               'Rewritten cold: the '
                               'mistake, the cost, the '
                               'fix you need, the '
                               'date.']),
            ('The second reader', ['Omar — read this '
                                   'before I send it? '
                                   'Tell me what you '
                                   'hear.',
                                   'If he hears the heat before the facts, the facts are not done.'])],
  how='In threes. Five minutes. Read a hot line and its '
      'cold twin aloud; the room judges which one gets '
      'the problem fixed.',
  point='You can let the facts do the fighting: an hour '
        'in drafts, the teeth taken out, a second reader who hears facts before heat — and an '
        'email that fixes the problem without starting '
        'a war that outlives it.',
  ask='Say one hot line from such an email, then its '
      'cold twin. Which one gets the money back?',
  note='The heat is fair; that is the point. The case is about what email does to fair heat: keeps it fresh, forwards it far, and signs your name under it.',
  icons=['cross', 'clock', 'person', 'tick']),
],

end_fig_title='THE EMAIL, IN ONE PICTURE',
end_fig_steps=['The subject line: the thing, the ask, the '
               'when — the whole email in eight words.',
               'The greeting and sign-off: a pair, at one '
               'distance.',
               'The ask, first: one thing, one owner, one '
               'by-when with its reason.',
               'The body: only what the ask needs; one '
               'screen; one warm line.',
               'The buttons: reply as the everyday choice; reply-all '
               'when all must act; forward with a line on '
               'top, thread read.',
               'The rule under it all: each line has a '
               'job, or it goes.'],
end_fig_note='Six lines. If you only remember one, remember '
             'the test before sending: what do you need '
             'from me? — answerable in one line.',
end_fig_cap='The whole of Unit 3 on one page.',

p1_recap=['You have met the six lines of a working email, '
          'and the job each one earns.',
          'You have met the idea under it all: an email is '
          'a small machine, built for a scanning '
          'reader.'],
p1_ask='Which of the three warm-up questions was hardest '
       'to answer in English?',
p1_icons=['envelope', 'form', 'pen', 'send'],
p2_recap=['Eight terms you can now use: the subject line, '
          'the greeting, the body, the sign-off, to '
          'attach, to reply, to forward, to scan.',
          'Ten sentences that build a working email and '
          'choose its button.'],
p2_ask='Which three of the eight terms would you need for '
       'one real email from your week?',
p3_recap=['You have gone from knowing a term when you see '
          'it to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at '
       'the page.',
p4_recap=['Each and every take has: each line has a job; '
          'every email has one reader.',
          'All is the changer: all the lines have '
          'jobs.'],
p4_ask='Make three true sentences about this classroom '
       'with each, every and all.',
p10_recap=['You can build a working email: subject, '
           'distance, ask, by-when, close.',
           'You can write the forward line, the follow-up, '
           'and the subject three ways.',
           'Unit 4 opens the calendar — where every email '
           'with a when ends up living.'],
p10_ask='Say a complete working email aloud for one real '
        'ask you have this week.',
)

for _i, _pt in enumerate([
    'You now know every line’s job — and which line '
    'is the whole email for a busy reader.',
    'You now know what eight words can do: answer, sink, '
    'or spend the word urgent like money.',
    'You now know the cure for the three-screen email: '
    'the ask first, and the one-line test.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What happens to a line without '\
                           'a job?'
U['listening'][1]['ask'] = 'What are the subject’s '\
                           'three parts — and when do you '\
                           'write it?'
U['listening'][2]['ask'] = 'Say the kindest hard sentence '\
                           'Carlos ever received.'

for _i, _pt in enumerate([
    'You can say an email aloud before sending it — and '
    'hear whether it works.',
    'You can lighten any heavy line into its shorter, '
    'working twin.',
    'You can choose the right button and defend the '
    'choice out loud.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'An email is a small machine: each line has a job, '
    'or it goes.',
    'The thread travels with every forward — read to the '
    'bottom first.',
    'Short serves the reader: one ask, one screen, one warm line.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The working email can be answered from its subject '
    'alone.',
    'The forward line answers “why am I reading this?” '
    'before it is asked.',
    'The follow-up blames the inbox, never the '
    'reader.']):
    U['writing'][_i]['point'] = _pt
