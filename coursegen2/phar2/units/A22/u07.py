# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=7,
level='A2.2',
allow=['mentor', 'shy', 'noon', 'cousin', 'senior', 'seniors',
       'hid', 'hidden'],
title='Somebody’s First Day',
strap='CEFR A2.2  ·  Grammar: always, usually, often, sometimes, never  ·  '
      'Showing a new person how the day really works',
threads={'domain': ['the first day', 'the daily round', 'the questions'],
         'function': ['saying how often', 'showing how', 'welcoming well']},
can_do=['welcome a new colleague and show them the shop in order',
        'say how often things happen: always, usually, often, sometimes, '
        'never',
        'explain one job so a new person can do it',
        'tell the new person who to ask, and when to ask at once',
        'write the little card that gets somebody through day one'],
recycles='Every rule you have learned — the count, the fridge, the '
         'register — comes back today, said simply, to somebody new.',
prepares='Unit 8, where an angry patient tests how well the team speaks '
         'with one voice.',

warm=['Think of your own first day somewhere. What did you need to know '
      'in the first hour?',
      'What is worse on a first day: too much information, or too '
      'little?',
      'A new person is afraid to ask questions. What can the team do '
      'about that, from the first morning?'],
warm_fig=F.mini_table('THE FIRST MORNING, AT A GLANCE',
    ['Time', 'What happens'],
    [['eight', 'the doors, the lights, the keys — and the fridge check'],
     ['half past eight', 'the walk around the shop, room by room'],
     ['nine', 'the doors open; the new person watches the counter'],
     ['eleven', 'first small job, with somebody near'],
     ['one', 'lunch — and the first hundred questions']],
    highlight=[1]),
warm_fig_cap='A first morning that works. The walk is the part people '
             'forget to plan.',
warm_fig2=F.icon_cards('FIVE WORDS OF DAY ONE',
    [('the round','clock'),('to show','person'),('to ask','speech'),
     ('the question','speech'),('welcome','tick')], cols=5,
    note='Five words. You will run a whole first morning with them by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of a first morning: the opening jobs, the walk '
             'around the shop, the open doors, the first small job, and '
             'lunch.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 7',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the round', pos='noun', thread='domain',
      definition='the walk through the day’s jobs, in order',
      example='The morning round is always the same: fridge, post, '
              'deliveries, counter.',
      collocation='the morning round  ·  do the round', recycle=[7, 9, 10]),
 dict(term='the mentor', pos='noun', thread='domain',
      definition='the named person a new colleague can always ask',
      example='Every new person gets a mentor for the first month.',
      collocation='your mentor  ·  ask your mentor', recycle=[7, 8, 10]),
 dict(term='the walk', pos='noun', thread='domain',
      definition='the tour of the shop on the first morning',
      example='The walk shows every room once, in the order of the day.',
      collocation='the first walk  ·  walk the shop', recycle=[7, 9, 10]),
 dict(term='the question', pos='noun', thread='domain',
      definition='the thing a new person is often afraid to say',
      example='A question on day one is never a silly question.',
      collocation='ask a question  ·  a good question', recycle=[7, 8, 9]),
 dict(term='to show', pos='verb', thread='function',
      definition='to do it slowly while the other person watches',
      example='First I show you, then we do it together, then you do it '
              'and I watch.',
      collocation='show me once  ·  show, then share', recycle=[7, 8, 10]),
 dict(term='to watch', pos='verb', thread='function',
      definition='to look and learn before touching',
      example='On day one you mostly watch — and watching is working.',
      collocation='watch the counter  ·  watch first', recycle=[7, 9, 10]),
 dict(term='to ask', pos='verb', thread='function',
      definition='to say the question out loud, early',
      example='We always ask before we guess. Always.',
      collocation='ask early  ·  ask at once', recycle=[7, 8, 9]),
 dict(term='to welcome', pos='verb', thread='function',
      definition='to make the first day feel safe',
      example='A team that welcomes well gets its questions early.',
      collocation='welcome the new person  ·  a warm welcome', recycle=[7, 8, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the new starter', definition='the person on their first day',
      example='The new starter’s name goes on the board before they '
              'arrive.'),
 dict(term='the name badge', definition='the small sign that does the '
      'introductions for you',
      example='The name badge is ready on day one, spelled right.'),
 dict(term='the induction', definition='the planned first days, not '
      'left to chance',
      example='A good induction is a plan, not a pile of papers.'),
 dict(term='the buddy', definition='another word some teams use for the '
      'mentor',
      example='Buddy or mentor — the point is one named person.'),
 dict(term='the staff room', definition='the room where the team '
      'breathes',
      example='Show the staff room early; it says you belong here.'),
 dict(term='the till', definition='the machine at the counter that '
      'takes the money',
      example='Nobody touches the till alone on day one.'),
 dict(term='the password', definition='the word that opens the '
      'computer — never shared',
      example='The new starter gets their own password, never somebody '
              'else’s.'),
 dict(term='ask at once', definition='the rule for anything about '
      'medicines or money',
      example='Medicines and money: ask at once, never at the end of '
              'the day.'),
 dict(term='the silly question', definition='the question that does not '
      'exist',
      example='The silly question is a story new people tell '
              'themselves.'),
 dict(term='day one', definition='the day the team is really being '
      'tested, not the new person',
      example='Day one tests the team, not the new starter.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a stranger from the door to '
               'the team.',
phrases=[
 ('Welcoming',
  ['Welcome — we knew you were coming, and your badge is ready.',
   'This is your mentor. You can always ask her, about anything.',
   'Today you mostly watch — and watching is working.']),
 ('Saying how often',
  ['The morning round is always the same: fridge, post, deliveries, '
   'counter.',
   'We usually have the delivery by ten.',
   'Sometimes it is quiet; it is never boring.']),
 ('Showing a job',
  ['First I show you, then we do it together, then you do it and I '
   'watch.',
   'Stop me when something is not clear — that helps me too.']),
 ('About questions',
  ['A question on day one is never a silly question.',
   'Medicines and money: ask at once, never at the end of the day.']),
],
phrase_note='Always, usually, often, sometimes, never — the five words '
            'sit before the main verb, and after am, is and are.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the first-morning table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the round', 'the walk through the day’s jobs, in order'),
         ('the mentor', 'the named person you can always ask'),
         ('the walk', 'the tour of the shop on the first morning'),
         ('to show', 'to do it slowly while the other watches'),
         ('to watch', 'to look and learn before touching'),
         ('to welcome', 'to make the first day feel safe')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The morning round is always the same.',
      how='The eight terms are on the preview page.',
      pairs=[('The morning ____________ is always the same.', 'round'),
             ('Every new person gets a ____________ for the first '
              'month.', 'mentor'),
             ('The ____________ shows every room once, in the order of '
              'the day.', 'walk'),
             ('A ____________ on day one is never silly.', 'question'),
             ('First I ____________ you, then we do it together.', 'show'),
             ('On day one you mostly ____________.', 'watch'),
             ('We always ____________ before we guess.', 'ask'),
             ('A team that ____________s well gets its questions '
              'early.', 'welcome')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='to show / to watch / to ask / the round  —  the round '
              'is a thing, not something you do',
      bank=['something you do', 'a person', 'a thing or a time', 'a '
            'place'],
      bank_head='The four groups these words fall into',
      pics=['person', 'clock', 'speech', 'door'],
      pairs=[('to show / to watch / to ask / the round', 'the round'),
             ('the mentor / the buddy / the new starter / the till', 'the till'),
             ('the staff room / the counter / the fridge / to '
              'welcome', 'to welcome'),
             ('always / usually / never / the badge', 'the badge'),
             ('day one / the first week / the morning / the '
              'password', 'the password')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the morning round',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('the morning ____________', 'round'),
             ('ask your ____________', 'mentor'),
             ('a warm ____________', 'welcome'),
             ('____________ me once', 'show'),
             ('ask at ____________', 'once'),
             ('a good ____________', 'question')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Welcome somebody.  (Welcome — we knew you were coming, '
              'and your badge is ready.)',
      how='Use the sentences from the preview page. Then say two of '
          'them about the first day in your own pharmacy.',
      pairs=[('Welcome somebody.',
              'Welcome — we knew you were coming, and your badge is '
              'ready.'),
             ('Give them their mentor.',
              'This is your mentor. You can always ask her, about '
              'anything.'),
             ('Tell them what day one is for.',
              'Today you mostly watch — and watching is working.'),
             ('Say how a job is taught.',
              'First I show you, then we do it together, then you do '
              'it and I watch.'),
             ('Say the question rule.',
              'A question on day one is never a silly question.'),
             ('Say the ask-at-once rule.',
              'Medicines and money: ask at once, never at the end of '
              'the day.')]),
],

g_point='always, usually, often, sometimes, never — and where they '
        'sit',
g_source='the how-often sentences on the preview page',
g_rule=['The five words make a ladder: always, usually, often, '
        'sometimes, never.',
        'They sit before the main verb: we always ask; she usually '
        'opens.',
        'They sit after am, is and are: the round is always the '
        'same.',
        'Never is already a no — the verb stays plain: we never '
        'guess, not we don’t never guess.',
        'Questions lift the helper, and the word stays put: do you '
        'usually open at nine?'],
g_mnemonic_title='THE LADDER OF HOW OFTEN',
g_mnemonic=[('always', 'every single time',
             'The round is always the same.', 'tick'),
            ('usually / often', 'most days',
             'We usually have the delivery by ten.', 'clock'),
            ('sometimes', 'some days',
             'Sometimes it is quiet.', 'calendar'),
            ('never', 'not once — and the verb stays plain',
             'We never guess.', 'cross')],
g_mnemonic_cap='Every time, most days, some days, not once: the '
               'ladder carries a whole week in four steps.',
g_mnemonic_note='If you only learn one rule, learn where the word '
                'sits: before the main verb, after am, is and are.',
g_fig=('TWO WAYS TO EXPLAIN A DAY', 'ALL FOG',
       ['Things happen in the morning.', 'The delivery comes when it '
        'comes.', 'People ask if they want.', 'It depends.'],
       'WITH THE LADDER',
       ['The round is always the same: fridge, post, deliveries, '
        'counter.', 'We usually have the delivery by ten.',
        'New people always ask — and we never laugh.',
        'Sometimes it is quiet; it is never boring.'],
       'a day nobody can learn',
       'a day a stranger can learn by lunch'),
g_fig_cap='The left column is true and useless. The ladder makes the '
          'day learnable.',
g_tasks=[
 dict(kind='gap', rubric='Put the word in the right place. Write the '
                         'whole sentence.',
      example='We ask before we guess. (always)  →  We always ask '
              'before we guess.',
      pairs=[('We ask before we guess. (always)',
              'We always ask before we guess.'),
             ('She opens the shop at eight. (usually)',
              'She usually opens the shop at eight.'),
             ('The round is the same. (always)',
              'The round is always the same.'),
             ('We guess. (never)', 'We never guess.'),
             ('It is quiet on Mondays. (sometimes)',
              'It is sometimes quiet on Mondays.'),
             ('The delivery comes by ten. (often)',
              'The delivery often comes by ten.')]),
 dict(kind='choice', rubric='Where does the word sit? Choose a or b.',
      how='Say both out loud; the right one sounds like the preview '
          'page.',
      example='a) We always ask.   b) We ask always.   Answer: a',
      bank=['before the main verb', 'after am, is, are'],
      bank_head='The two homes of the how-often words',
      pics=['speech', 'tick'],
      pairs=[('a) The round always is the same.   b) The round is '
              'always the same.', 'b'),
             ('a) We never guess.   b) We guess never.', 'a'),
             ('a) She usually opens at eight.   b) She opens usually '
              'at eight.', 'a'),
             ('a) It sometimes is quiet.   b) It is sometimes '
              'quiet.', 'b')]),
 dict(kind='short', rubric='Answer about your own week, with a ladder '
                           'word in each answer.',
      example='How often do you ask when you are not sure?  (I always '
              'ask — well, usually.)',
      pairs=[('How often do you check your phone at work?',
              'I sometimes check it — only at breaks.'),
             ('How often do you arrive early?',
              'I usually arrive ten minutes early.'),
             ('How often do you guess instead of asking?',
              'I never guess about medicines or money.'),
             ('How often is your Monday quiet?',
              'It is never quiet on Monday.'),
             ('How often do you eat lunch with the team?',
              'I often eat with the team.'),
             ('How often do you forget a name on day one?',
              'I always forget names on day one — everybody does.')]),
 dict(kind='gap', rubric='One word is in the wrong place or wrong. '
                         'Write the right sentence.',
      example='We ask always before we guess.  →  We always ask '
              'before we guess.',
      pairs=[('We ask always before we guess.',
              'We always ask before we guess.'),
             ('The round always is the same.',
              'The round is always the same.'),
             ('We don’t never guess.', 'We never guess.'),
             ('She opens usually at eight.',
              'She usually opens at eight.'),
             ('It is quiet sometimes never.',
              'It is sometimes quiet.'),
             ('Do usually you open at nine?',
              'Do you usually open at nine?')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the '
             'task after. The transcripts are at the back of this '
             'book, but do not read them first.',
listening=[
 dict(title='The first hour', genre='welcome dialogue',
      what='Grace welcoming Lina’s cousin Tarek on his first morning',
      speakers=['Grace Mensah', 'Tarek Aziz'],
      conv_lines=[('L', 'Welcome, Tarek. We knew you were coming.'),
                  ('R', 'Thank you. What do I do first?'),
                  ('L', 'First, nothing. You walk with me and '
                        'watch.'),
                  ('R', 'And if I have questions?'),
                  ('L', 'Then it is working. Ask everything.'),
                  ('R', 'Everything? Really?')],
      conv_note='Six turns: the first five minutes of a good first '
                'day.',
      conv_cap='The welcome that makes the questions come early.',
      fig=F.step_sequence('THE FIRST HOUR, MOVE BY MOVE',
            ['The welcome: the badge, the board, the mentor.',
             'The walk: every room once, in day order.',
             'The rules of day one: watch, and ask.',
             'The two ask-at-once things: medicines and money.',
             'The first small job, with somebody near.'],
            note='Five moves. Listen for the two ask-at-once '
                 'things.'),
      fig_cap='The shape of the first hour, before you hear it.',
      script=[('Grace', 'Tarek? Welcome. Your badge is here — we '
               'knew you were coming.'),
              ('Tarek', 'Thank you. I was a little nervous.'),
              ('Grace', 'Everybody is. Day one tests us, not you.'),
              ('Tarek', 'What do I do first?'),
              ('Grace', 'First, nothing. You walk with me and '
               'watch.'),
              ('Tarek', 'Just watch?'),
              ('Grace', 'Watching is working. Today you learn where '
               'things live.'),
              ('Tarek', 'And who do I ask when I am stuck?'),
              ('Grace', 'Me. I am your mentor for the month.'),
              ('Grace', 'You can always ask me.'),
              ('Tarek', 'About anything?'),
              ('Grace', 'About anything. A question on day one is '
               'never silly.'),
              ('Tarek', 'Is there anything I should not touch?'),
              ('Grace', 'Good question. The till, alone — not yet.'),
              ('Grace', 'And the locked cabinet, never.'),
              ('Tarek', 'The one with its own book?'),
              ('Grace', 'That one. Named people only. You will learn '
               'its rules later.'),
              ('Tarek', 'And if a patient asks me something?'),
              ('Grace', 'You say: I will find out — and you come to me.'),
              ('Grace', 'That answer is always right.'),
              ('Tarek', 'What are the things I must ask about at '
               'once?'),
              ('Grace', 'Two things: medicines and money. Never '
               'wait with those. Never.'),
              ('Tarek', 'And everything else?'),
              ('Grace', 'Everything else can wait for lunch. Write '
               'it on your card.'),
              ('Tarek', 'I have a card?'),
              ('Grace', 'In your pocket by ten. Now — the walk.'),
              ('Grace', 'We always start at the fridge.'),
              ('Tarek', 'Why the fridge?'),
              ('Grace', 'Because the day always starts there. You '
               'will see.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what day one is for.',
          how='Think of your own first days. Decide, then listen.',
          example='On day one the new person mostly   a) serves   '
                  'b) watches   c) cleans.   Answer: b',
          bank=['the welcome', 'the watching', 'the mentor', 'the '
                'two things'],
          bank_head='The four parts of the first hour',
          pics=['tick', 'person', 'speech', 'flash'],
          pairs=[('Day one tests   a) the new person   b) the team   '
                  'c) the till', 'b'),
                 ('A question on day one is   a) sometimes silly   '
                  'b) never silly   c) for lunch', 'b'),
                 ('The two ask-at-once things are   a) keys and '
                  'doors   b) medicines and money   c) names and '
                  'badges', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Your badge is here — we knew you were coming.',
               pairs=[('Day one tests us, not ____________.', 'you'),
                      ('Watching is ____________.', 'working'),
                      ('I am your ____________ for the month.', 'mentor'),
                      ('I will find ____________ — and you come to '
                       'me.', 'out'),
                      ('Two things: medicines and ____________.', 'money'),
                      ('We always start at the ____________.', 'fridge')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Who does day one test?  (the team, not the '
                       'new person)',
               pairs=[('Who does day one test?', 'the team, not the new person'),
                      ('What is Tarek’s first job?', 'to walk and watch'),
                      ('What answer is always right with a patient?', 'I will find out — and come to the mentor'),
                      ('What are the two ask-at-once things?', 'medicines and money'),
                      ('Where does the walk always start?', 'at the fridge')])),
 dict(title='Showing one job properly', genre='teaching dialogue',
      what='Rosa teaching Tarek the delivery check, the '
           'show-share-watch way',
      speakers=['Rosa Almeida', 'Tarek Aziz'],
      conv_lines=[('L', 'This is the delivery check. First I show '
                        'you.'),
                  ('R', 'Should I write anything?'),
                  ('L', 'Not yet. Watch my hands, not the paper.'),
                  ('R', 'Box, list, tick. Box, list, tick.'),
                  ('L', 'Exactly. Now we do it together.'),
                  ('R', 'And then I do it and you watch?')],
      conv_cap='Show, share, watch: one job, taught so it stays '
               'taught.',
      fig=F.step_sequence('SHOW, SHARE, WATCH',
            ['I show you: slowly, with words.',
             'We share it: your hands, my eyes.',
             'You do it: my mouth stays shut.',
             'You teach it back: one sentence per step.',
             'It is yours now — and you sign it.'],
            stop_points=[2],
            note='The marked step is the hard one for the teacher: '
                 'hands off, mouth shut.'),
      fig_cap='Five steps that turn showing into knowing.',
      script=[('Rosa', 'This is the delivery check. It happens '
               'every day, usually by ten.'),
              ('Tarek', 'The van came. I saw the boxes.'),
              ('Rosa', 'Right. First I show you. Watch my hands, '
               'not the paper.'),
              ('Tarek', 'Okay. Box up, list down, tick.'),
              ('Rosa', 'Box, list, tick. Every box, every line.'),
              ('Rosa', 'No line without a box, no box without a line.'),
              ('Tarek', 'That is Unit— that is like the stock '
               'count.'),
              ('Rosa', 'Same family. Honest numbers.'),
              ('Rosa', 'Now we do it together: you lift, I read.'),
              ('Tarek', 'This one says twelve. The list says '
               'twelve.'),
              ('Rosa', 'Tick. Keep going. You are doing the job '
               'now, not practising it.'),
              ('Tarek', 'Last box. It says six. The list says '
               'eight.'),
              ('Rosa', 'And what do we never do?'),
              ('Tarek', 'Guess?'),
              ('Rosa', 'We never guess. What do we do instead?'),
              ('Tarek', 'Count again... and then ask at once, '
               'because it is medicines.'),
              ('Rosa', 'Perfect. Count it again now.'),
              ('Tarek', 'Six. It really is six.'),
              ('Rosa', 'Then the list is wrong or the box is short.'),
              ('Rosa', 'That goes to Samir, now, with both numbers.'),
              ('Tarek', 'Should I take it to him?'),
              ('Rosa', 'Yes — you found it, you report it.'),
              ('Rosa', 'Say the numbers, not a story.'),
              ('Tarek', 'Box says six, list says eight, counted '
               'twice.'),
              ('Rosa', 'That is the whole report.'),
              ('Rosa', 'Tomorrow you do the check and I watch.'),
              ('Tarek', 'And after that?'),
              ('Rosa', 'After that it is yours.'),
              ('Rosa', 'That is how every job in this shop moves: show, share, watch.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the teaching order.',
          how='Use the show-share-watch figure. Decide, then '
              'listen.',
          example='First   a) you do it alone   b) I show you   '
                  'c) you read about it.   Answer: b',
          bank=['show', 'share', 'watch', 'yours'],
          bank_head='The four stages of one job',
          pics=['person', 'tick', 'clock', 'pen'],
          pairs=[('In the share stage   a) both watch   b) your '
                  'hands, my eyes   c) nobody talks', 'b'),
                 ('A short box means   a) guess   b) count again, '
                  'then ask at once   c) wait for lunch', 'b'),
                 ('The report is   a) a story   b) the numbers   '
                  'c) an apology', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Watch my hands, not the paper.',
               pairs=[('It happens every day, usually by '
                       '____________.', 'ten'),
                      ('No line without a box, no box without a '
                       '____________.', 'line'),
                      ('You are doing the job now, not '
                       '____________ it.', 'practising'),
                      ('We never ____________.', 'guess'),
                      ('Say the numbers, not a ____________.', 'story'),
                      ('Tomorrow you do the check and I '
                       '____________.', 'watch')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does Tarek watch first?  (Rosa’s '
                       'hands, not the paper)',
               pairs=[('What does Tarek watch first?', 'Rosa’s hands, not the paper'),
                      ('What is the rule of the check?', 'no line without a box, no box without a line'),
                      ('What happened with the last box?', 'box six, list eight — counted twice'),
                      ('Who reports it, and how?', 'Tarek — the numbers, not a story'),
                      ('What happens tomorrow?', 'he does the check and Rosa watches')])),
 dict(title='The end of day one', genre='review conversation',
      what='Samir and Tarek closing the first day with the card and '
           'the questions',
      speakers=['Samir Haddad', 'Tarek Aziz'],
      conv_lines=[('L', 'So. Day one. How is the card?'),
                  ('R', 'Full. Eleven questions.'),
                  ('L', 'Eleven is a good day. Read me three.'),
                  ('R', 'Why does the fridge go first?'),
                  ('L', 'Because the night tells its story once. '
                        'Unit— you will learn it.'),
                  ('R', 'That is what Grace said.')],
      conv_cap='The card, read out loud: how a team collects its '
               'questions.',
      fig=F.mini_table('THE DAY-ONE CARD',
            ['Side', 'What goes on it'],
            [['the front', 'the names: mentor, pharmacist, the '
              'team'],
             ['the front', 'the two ask-at-once things'],
             ['the back', 'every question that can wait for '
              'lunch'],
             ['the back', 'ticks for the answered ones'],
             ['the bottom', 'one line: a question is never '
              'silly']],
            highlight=[2]),
      fig_cap='One small card. It holds the names, the rules and '
              'the questions.',
      script=[('Samir', 'Sit down, Tarek. Day one is nearly done. '
               'How is the card?'),
              ('Tarek', 'Full. Eleven questions on the back.'),
              ('Samir', 'Eleven is a good day.'),
              ('Samir', 'A new person who writes questions is learning.'),
              ('Tarek', 'Some of them are very small.'),
              ('Samir', 'Read me the smallest.'),
              ('Tarek', 'Where do the clean cups live?'),
              ('Samir', 'Second shelf, staff room. See? Thirty '
               'seconds, and tomorrow is easier.'),
              ('Tarek', 'The big one, then. Why does everybody '
               'here count everything twice?'),
              ('Samir', 'Because numbers here are promises. You '
               'met that today with the delivery.'),
              ('Tarek', 'Rosa made me report the short box '
               'myself.'),
              ('Samir', 'How did it feel?'),
              ('Tarek', 'Frightening. Then fine. You just said: '
               'good catch.'),
              ('Samir', 'It was a good catch.'),
              ('Samir', 'The wholesaler had it wrong, and we knew by noon.'),
              ('Tarek', 'At my old job I would have hidden a '
               'short box.'),
              ('Samir', 'Why?'),
              ('Tarek', 'Somebody always got shouted at. So '
               'everybody hid things.'),
              ('Samir', 'And then the shop knows nothing.'),
              ('Samir', 'Here, the person who finds a problem gets thanked.'),
              ('Tarek', 'Always?'),
              ('Samir', 'Always. That rule keeps the shop safe '
               'more than any lock.'),
              ('Tarek', 'What should I do differently '
               'tomorrow?'),
              ('Samir', 'Nothing. Watch a little less, do a little more.'),
              ('Samir', 'Ask just as much.'),
              ('Tarek', 'Grace says the questions get bigger all '
               'week.'),
              ('Samir', 'They do. And the day they stop, I start worrying.'),
              ('Samir', 'Goodnight, Tarek. Good first day.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a full question '
                 'card means.',
          how='Think about what questions show. Decide, then '
              'listen.',
          example='Eleven questions on day one is   a) a bad sign   '
                  'b) a good day   c) too many.   Answer: b',
          bank=['the card', 'the catch', 'the old job', 'the '
                'rule'],
          bank_head='The four turns of the talk',
          pics=['pen', 'tick', 'cross', 'speech'],
          pairs=[('Numbers here are   a) promises   b) problems   '
                  'c) secrets', 'a'),
                 ('At the old job, people hid things because   '
                  'a) of the pay   b) somebody always got shouted '
                  'at   c) of the rota', 'b'),
                 ('The person who finds a problem here gets   '
                  'a) shouted at   b) thanked   c) moved', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Eleven is a good day.',
               pairs=[('A new person who writes questions is '
                       '____________.', 'learning'),
                      ('Numbers here are ____________.', 'promises'),
                      ('It was a good ____________.', 'catch'),
                      ('So everybody ____________ things.', 'hid'),
                      ('The person who finds a problem gets '
                       '____________.', 'thanked'),
                      ('And the day they stop, I start '
                       '____________.', 'worrying')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does a full card mean?  (the new '
                       'person is learning)',
               pairs=[('What does a full card mean?', 'the new person is learning'),
                      ('Why does everybody count twice?', 'numbers here are promises'),
                      ('Why did people hide things at the old '
                       'job?', 'somebody always got shouted at'),
                      ('What happens here to the finder of a '
                       'problem?', 'they get thanked'),
                      ('When does Samir start worrying?', 'the day the questions stop')])),
],

speaking=[
 dict(title='The welcome, run whole', genre='scripted model',
      rubric='Run the first five minutes: the welcome, the mentor, '
             'the day-one rules, the two ask-at-once things.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and run it with your partner as the new starter.',
      model=[('You', 'Welcome — we knew you were coming, and your '
              'badge is ready.'),
             ('You', 'I am your mentor. You can always ask me, about '
              'anything.'),
             ('You', 'Today you mostly watch — and watching is '
              'working.'),
             ('You', 'Two things you ask about at once: medicines '
              'and money.'),
             ('You', 'Everything else goes on your card, for '
              'lunch.'),
             ('You', 'Now the walk. We always start at the '
              'fridge.')],
      conv=['Grace Mensah', 'Tarek Aziz'],
      conv_lines=[('L', 'Welcome — your badge is ready.'),
                  ('R', 'What do I do first?'),
                  ('L', 'You walk with me and watch. Watching is '
                        'working.'),
                  ('R', 'And my questions?'),],
      frame=[['Change this', 'To this'],
             ['the fridge', 'where your own round really starts'],
             ['your card, for lunch', 'how your own team collects '
              'questions'],
             ['I am your mentor', 'the name of a real colleague'],
             ['medicines and money', 'your own ask-at-once list']],
      fig=F.phrase_box('THE FIRST FIVE MINUTES', [
          ('The welcome', ['We knew you were coming; your badge is '
                           'ready.']),
          ('The mentor', ['You can always ask me, about '
                          'anything.']),
          ('The rules', ['Watching is working.',
                         'Medicines and money: ask at once.']),
          ('The start', ['Now the walk. We always start at the '
                         'fridge.'])]),
      fig_cap='Five minutes that decide the whole first month.',
      checklist=['the badge and the board said: we expected you',
                 'the mentor was named, as a person',
                 'the two ask-at-once things were both said',
                 'the walk started somewhere, on purpose']),
 dict(title='Explaining the day with the ladder', genre='register '
            'shift',
      rubric='Describe the shop’s whole day to the new starter using '
             'at least four ladder words — so they can see tomorrow coming.',
      how='Your partner plays the new starter and asks two '
          'how-often questions. Answer with the ladder. Then swap and describe a real day in your own pharmacy.',
      model=[('Starter', 'What does a normal day here look like?'),
             ('You', 'The round is always the same: fridge, post, '
              'deliveries, counter.'),
             ('You', 'We usually have the delivery by ten, and the '
              'queue often grows at noon.'),
             ('Starter', 'And the afternoons?'),
             ('You', 'Sometimes quiet, never boring. The register '
              'check is always before closing.'),
             ('You', 'And we never guess — about anything. That is '
              'the whole house in one rule.')],
      frame=[['Change this', 'To this'],
             ['by ten', 'your own delivery time'],
             ['at noon', 'your own busy hour'],
             ['fridge, post, deliveries, counter', 'your own round, '
              'in order'],
             ['never boring', 'your own honest word']],
      fig=F.contrast('TWO ANSWERS TO “WHAT IS A NORMAL DAY?”',
            'THE FOG', ['Things happen.', 'It depends.',
                        'You will see.'],
            'THE LADDER', ['Always: the round and the closing '
                           'check.',
                           'Usually: the delivery by ten.',
                           'Sometimes: quiet afternoons. Never: '
                           'guessing.'],
            'true, and unlearnable', 'a day a stranger can see coming'),
      fig_cap='The ladder turns a strange day into a learnable '
              'one.',
      checklist=['four ladder words appeared, each placed right',
                 'the always-things and never-things were both '
                 'named',
                 'the starter could say tomorrow back to you',
                 'the never-guess rule closed it']),
 dict(title='Teaching one small job', genre='role-play with a task',
      rubric='Teach your partner one small job, the show-share-watch '
             'way, in under four minutes.',
      how='Pick a real small job you know: labelling a shelf, '
          'opening the post, checking a date. Student B follows the stage you set. Then swap.',
      model=[('You', 'This is the date check. First I show you — '
              'watch my hands.'),
             ('You', 'Front box forward, date out loud, back box '
              'behind.'),
             ('Partner', 'Front forward, date out loud, back '
              'behind.'),
             ('You', 'Now we share it: your hands, my eyes. '
              'Slowly.'),
             ('Partner', 'This one says next March. It goes '
              'forward.'),
             ('You', 'Good. Now it is yours — and I keep my mouth '
              'shut.')],
      conv=['Rosa Almeida', 'Tarek Aziz'],
      conv_lines=[('L', 'First I show you — watch my hands.'),
                  ('R', 'Front forward, date out loud, back '
                        'behind.'),
                  ('L', 'Now your hands, my eyes.'),
                  ('R', 'And then my job, your silence.')],
      cards=[dict(who='Job card 1', brief='Teach the shelf-date '
                  'check: front box forward, date read out loud, '
                  'short dates reported.'),
             dict(who='Job card 2', brief='Teach the post opening: '
                  'letters to the tray, bills to the folder, '
                  'anything with money shown to the pharmacist '
                  'at once.')],
      fig=F.step_sequence('THE TEACHING, IN FOUR MOVES',
            ['Show: slow hands, plain words.',
             'Share: their hands, your eyes.',
             'Watch: their job, your silence.',
             'Hear it back: one sentence per step.'],
            stop_points=[2],
            note='The marked move is where new teachers fail: they '
                 'grab the box back. Do not grab the box back.'),
      fig_cap='Four moves. The silence in move three is the '
              'teaching.',
      checklist=['the show stage had words with the hands',
                 'the share stage swapped hands and eyes',
                 'the watch stage stayed silent — no taking the box back',
                 'the job came back as sentences at the end']),
],

reading=[
 dict(title='Day one tests the team', genre='textbook extract',
      fig=F.mini_table('TWO FIRST DAYS',
            ['The cold start', 'The planned start'],
            [['nobody knew the name', 'the badge was ready'],
             ['“just watch someone”', 'a named mentor'],
             ['questions saved up, then lost', 'a card, and lunch '
              'for the small ones'],
             ['the rules learned by mistake', 'the two ask-at-once '
              'things, said in hour one'],
             ['a week of fear', 'a month of questions']],
            highlight=[3]),
      fig_cap='The same person, two very different first weeks. The '
              'difference is planning.',
      pre=dict(rubric='Look at the two first days. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What was ready in the planned start?',
                      'What happens to saved-up questions?']),
      text=[
       'A first day feels like a test of the new person. It is '
       'not. The new person can only arrive, watch and ask. '
       'Everything else — the badge, the board, the mentor, the '
       'walk — is the team’s work. Day one tests the team.',
       'The badge sounds small. It is not small. A ready badge, '
       'spelled right, says: we knew you were coming, and we are happy. A missing badge says the opposite, and the new '
       'person hears it clearly, on the day they hear '
       'everything.',
       'The mentor is the biggest single choice. One named '
       'person, who can always be asked, turns a shop full of '
       'strangers into one door. Without a mentor, every question '
       'needs a decision first: who do I ask? Most questions die '
       'at that decision.',
       'The walk matters more than the papers. A new person who '
       'has seen every room once, in the order of the day, can '
       'place everything they learn afterwards. The papers can '
       'wait; the map cannot.',
       'And the rules of day one are short on purpose. Watch — '
       'because watching is working. Ask — because a question on '
       'day one is never silly. And the two ask-at-once things, '
       'medicines and money, because those two can never wait '
       'for lunch. Five sentences, and the first day is safe.',
       'The test has one more part, and it comes at the end. A '
       'new person with a full question card had a good day. A '
       'new person with an empty card is not at home yet — they are silent. And a silent new person is the first sign that '
       'the team, not the newcomer, is failing the test.'],
      source=('Structured induction with named mentors improves '
              'early safety and retention.',
              'Common workplace practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Who does day one test?  (the team)',
               pairs=[('Who does day one test?', 'the team'),
                      ('What does a ready badge say?', 'we knew you were coming, and we are happy'),
                      ('What does the mentor turn the shop into?', 'one door'),
                      ('Where do most questions die?', 'at the who-do-I-ask decision'),
                      ('Why is the walk before the papers?', 'the map cannot wait; the papers can'),
                      ('What does an empty question card mean?', 'the new person is silent, not settled')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why are the day-one rules short?  (five '
                       'sentences make the day safe)',
               pairs=[('Why are the day-one rules short?',
                       'so they fit in the first hour and stick'),
                      ('Why one named mentor and not “ask '
                       'anybody”?', 'anybody is nobody — most '
                       'questions die choosing'),
                      ('Why does the walk beat the papers?',
                       'everything learned afterwards needs the '
                       'map'),
                      ('Why watch an empty card?', 'silence is the '
                       'first sign of fear')])),
 dict(title='One first day, told by the person who had it',
      genre='personal account',
      fig=F.form_annotated('TAREK’S CARD, THAT EVENING', 'FRONT AND '
            'BACK',
            [('The names', 'Grace — mentor. Samir — pharmacist. '
              'Rosa — deliveries.'),
             ('The two things', 'medicines and money: ask AT '
              'ONCE'),
             ('Questions, small', 'cups? keys? lunch hour?'),
             ('Questions, big', 'why twice? why the fridge first? '
              'why thank the finder?'),
             ('The bottom line', 'a question is never silly — '
              'G.')],
            callouts=[(1, 'written in Grace’s hand, hour one'),
                      (3, 'the big ones grew all day')]),
      fig_cap='One pocket card, one first day. The big questions '
              'grew out of the small ones.',
      pre=dict(rubric='Look at the card. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['who wrote the two-things line',
                      'one small question', 'one big question']),
      text=[
       'I started at the pharmacy on a Monday. I had worked in a big shop before, so I thought I knew first days. You stand near somebody busy. You stay out of the way. You learn by being shouted at slowly.',
       'This one began differently. My badge was on the counter '
       'with my name spelled right, and Grace said: we knew you '
       'were coming. I did not know how much that sentence did. I had a place before I did anything.',
       'The first hour was a walk. Every room, once, in the '
       'order of the day — fridge, post, deliveries, counter. Grace did not explain everything: where things live, she said, and the whys would come all week. On the walk she gave me a card and the two rules: '
       'everything can go on the card for lunch, except '
       'medicines and money. Those I ask about at once.',
       'Before noon the rule was real. Rosa taught me the '
       'delivery check — she showed me, then we shared it, then '
       'I did it — and the last box was short. Box six, list '
       'eight. My old job woke up in me: put it at the back, '
       'say nothing, stay out of trouble. Instead I counted it '
       'again and took both numbers to Samir, because medicines '
       'never wait.',
       'He said: good catch. Two words. At my old job the '
       'finder of a problem was the problem. Here the finder '
       'gets thanked — Samir says that rule keeps the shop '
       'safer than any lock, and after one day I believed '
       'him.',
       'By the evening my card had eleven questions, and Samir '
       'read them like good news. The small ones cost thirty '
       'seconds each. The big ones — why everything is counted '
       'twice, why the fridge opens the day — he saved for the week. I went home tired and not '
       'afraid. That is what a first day is for.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What did Tarek expect from first days?  '
                       '(learning by being shouted at slowly)',
               pairs=[('What did Tarek expect from first days?', 'learning by being shouted at slowly'),
                      ('What did the ready badge give him?', 'a place, before he did anything'),
                      ('What did Grace explain on the walk?', 'where things live — the whys came later'),
                      ('What woke up in him at the short box?', 'the old job: hide it, stay out of trouble'),
                      ('What did Samir say?', 'good catch — two words'),
                      ('How did he go home?', 'tired and not afraid')])},
      post=dict(kind='short', rubric='What is wrong? Write what '
                                     'this team would do.',
               example='“Stay out of the way and learn by '
                       'watching trouble.”  (a named mentor, a '
                       'walk, and a card)',
               pairs=[('“Put the short box at the back and say '
                       'nothing.”',
                       'count again, then both numbers to the '
                       'pharmacist at once'),
                      ('“Save all questions until you are sure '
                       'they are clever.”',
                       'small ones on the card for lunch; a '
                       'question is never silly'),
                      ('“The finder of a problem is the '
                       'problem.”',
                       'the finder gets thanked — it keeps the '
                       'shop safe'),
                      ('“Explain everything in hour one.”',
                       'the walk shows where things live; the '
                       'whys come all week')])),
 dict(title='Why the finder gets thanked', genre='explainer',
      fig=F.step_sequence('HOW FEAR HIDES PROBLEMS',
            ['A small problem appears — a short box, a strange '
             'number.',
             'The finder remembers the last shouting.',
             'The problem goes to the back of the shelf.',
             'The shop now knows less than its own shelves.',
             'The problem returns, older and bigger, with no '
             'warm trail.'],
            note='Five steps downhill. The thank-you rule cuts the '
                 'chain at step two.'),
      fig_cap='Fear does not stop problems. It only hides them.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with jobs you have had in your own '
                   'country.',
               items=['Why might a person hide a problem they did '
                      'not cause?',
                      'What has to be true before people report '
                      'at once?'],),
      text=[
       'Every unit of this book has a rule about speaking up: '
       'count out loud, write the numbers, tell the pharmacist '
       'the same hour. This reading is about the one condition '
       'under all of them. People report problems fast only '
       'where finding a problem is safe.',
       'Think about what a new person learns from one shouting. '
       'Not carefulness — the shouting usually lands on whoever '
       'is nearest, not whoever caused it. What they learn is '
       'simpler: problems make noise, so keep problems quiet. '
       'From that day, the shop’s information gets worse while '
       'its shelves look fine.',
       'Tarek’s old shop worked like that. Everybody hid small '
       'things, so the shop met every problem late, when it was '
       'big. Nobody there was bad. The rule — the finder gets the shouting — was bad, and everybody followed it, because '
       'everybody does.',
       'The thank-you rule turns the same people the other way. '
       'Thank the person who finds a short box, a warm fridge or a strange register line — out loud, the same day. Then finding becomes safe, and fast reporting becomes normal. The words cost nothing: good '
       'catch. The information they buy is the whole game.',
       'Notice that thanking the finder is not soft. The '
       'checking stays hard: counted twice, written in pen, '
       'told the same hour. What changes is where the fear '
       'sits. In a shouting shop, people fear finding problems. '
       'In a thanking shop, people fear missing them.',
       'So when you welcome somebody on their first day, you '
       'are not only being kind. You are teaching them, in the '
       'first hour, which kind of shop this is. A warm welcome, '
       'a named mentor, and one good catch thanked out loud — '
       'and the new person joins the system that keeps the '
       'shelves honest. That is why day one belongs in this '
       'book, between the register and the angry patient.'],
      source=('Open reporting cultures depend on non-punitive '
              'responses to error and discovery.',
              'Common safety practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='When do people report fast?  (where '
                       'finding a problem is safe)',
               pairs=[('When do people report fast?', 'where finding a problem is safe'),
                      ('What does one shouting teach?', 'keep problems quiet'),
                      ('Who was bad in Tarek’s old shop?', 'nobody — the rule was bad'),
                      ('What do the two words buy?', 'the information — the whole game'),
                      ('What stays hard in a thanking shop?', 'the checking: twice, ink, same hour'),
                      ('What does a warm welcome teach?', 'which kind of shop this is')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say which rule you would want on your own '
              'first day, and why.',
          example='Shouting makes people careful.  —  false: it '
                  'makes them quiet',
          bank=['the condition', 'the lesson of shouting', 'the '
                'two words', 'where the fear sits'],
          bank_head='The four ideas of the reading',
          pics=['speech', 'cross', 'tick', 'balance'],
          pairs=[('People report fast where finding is safe.', 'true'),
                 ('The shouting usually lands on whoever caused '
                  'the problem.',
                  'false — on whoever is nearest'),
                 ('Thanking the finder makes the checking soft.',
                  'false — the checking stays hard'),
                 ('In a thanking shop, people fear missing '
                  'problems.', 'true'),
                 ('Day one has nothing to do with safety.',
                  'false — it teaches which kind of shop this '
                  'is')])),
],

writing=[
 dict(title='The day-one card', genre='pocket card',
      rubric='Write the card your shop would give a new starter: '
             'the names, the two things, the bottom line.',
      how='It must fit in a pocket and work when the new person is '
          'too shy to ask. Big words, few of them.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'POCKET-SIZED',
            [('The names', 'mentor first, with a face they have '
              'met'),
             ('The two things', 'medicines and money: ask at '
              'once'),
             ('The card rule', 'everything else goes here, for '
              'lunch'),
             ('The always answer', 'I will find out — and come '
              'back'),
             ('The bottom line', 'a question is never silly')],
            callouts=[(1, 'the line that must never be missing'),
                      (3, 'the sentence that works with any '
                       'patient')]),
      fig_cap='Five lines in a pocket. It works precisely when '
              'asking feels hard.',
      model=['Your mentor: Grace. Ask her anything, always.',
             'Pharmacist: Samir. Deliveries: Rosa.',
             'Medicines and money: ask AT ONCE.',
             'With a patient, this answer is always right: I will '
             'find out.',
             'Everything else: write it below, for lunch. A '
             'question is never silly.'],
      scaffold=['The mentor, by name', 'The other names',
                'The two at-once things', 'The always answer',
                'The card rule and the bottom line'],
      checklist=['the mentor came first, by name',
                 'the two at-once things are in big letters',
                 'the always answer is on the card',
                 'it fits in a pocket']),
 dict(title='The how-to note for one job', genre='instruction note',
      rubric='Write the delivery check as five numbered lines a new '
             'person could follow alone — on day three, not day '
             'one.',
      how='Present simple all the way: this is how it always goes. '
          'End with the short-box line.',
      fig=F.contrast('TWO HOW-TO NOTES',
            'THE NOVEL', ['When the van arrives, which is usually '
                          'but not always in the morning, you '
                          'should generally try to…',
                          'It is important to be careful.',
                          'Problems should be handled '
                          'appropriately.'],
            'THE FIVE LINES', ['1. Boxes on the bench, list in '
                               'hand.',
                               '2. Box up, line found, tick.',
                               '3. No line without a box, no box '
                               'without a line.',
                               '4. A wrong number: count again.',
                               '5. Still wrong? Both numbers to '
                               'the pharmacist, at once.'],
            'true and unusable', 'followable with cold hands'),
      fig_cap='A how-to note is numbered, short, and honest about '
              'step five.',
      model=['1. Boxes on the bench, list in hand.',
             '2. Box up, line found, tick — every box, every '
             'line.',
             '3. No line without a box, no box without a line.',
             '4. A number that does not match: count it again.',
             '5. Still wrong? Take both numbers to the '
             'pharmacist, at once. Numbers, not a story.'],
      scaffold=['The set-up', 'The loop', 'The rule',
                'The first move', 'The report line'],
      checklist=['five lines, numbered, present simple',
                 'the loop is one line long',
                 'step four is count again, not worry',
                 'step five says at once, and numbers not '
                 'story']),
 dict(title='The welcome message, the night before',
      genre='short message',
      rubric='Write the message the mentor sends the new starter '
             'the evening before day one.',
      how='Four sentences. It should remove the three biggest '
          'night-before fears: where, when, and will anybody know '
          'me.',
      fig=F.mini_table('THE NIGHT-BEFORE FEARS',
            ['The fear', 'The sentence that removes it'],
            [['where do I go?', 'the door, named plainly'],
             ['when do I come?', 'the time, with who opens'],
             ['will anybody know me?', 'we know you are coming; '
              'your badge is ready'],
             ['what if I know nothing?', 'you watch, you ask — '
              'that is the whole job']],
            highlight=[2]),
      fig_cap='Four fears, four sentences. The third one matters '
              'most.',
      model=['Hello Tarek — Grace here, your mentor from '
             'tomorrow.',
             'Come to the side door at eight; I open up and I '
             'will be looking out for you.',
             'Your badge is ready and the team knows you are '
             'coming.',
             'Day one is watching and asking — that is the whole '
             'job. Sleep well.'],
      scaffold=['Who I am', 'Where and when', 'You are expected',
                'What day one is'],
      checklist=['the mentor introduced themselves first',
                 'door and time are exact',
                 'you-are-expected is said plainly',
                 'the last line makes the job its true size']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The first morning, rebuilt',
   kind='order', rubric='Put the first morning in order, 1 to 6.',
   how='Then say which step teams jump over when they are busy, and what it costs.',
   example='The badge and the board are ready.  —  1',
   bank=['the badge', 'the mentor', 'the walk', 'the rules', 'the '
         'card', 'the job'],
   bank_head='The six steps these lines belong to',
   pics=['tick', 'person', 'door', 'pen'],
   pairs=[('The badge and the board are ready.', '1'),
          ('The mentor is named, face to face.', '2'),
          ('The walk: every room once, in day order.', '3'),
          ('The rules: watch, ask, and the two at-once things.', '4'),
          ('The card goes into the pocket.', '5'),
          ('The first small job, with somebody near.', '6')],
   fig=F.step_sequence('THE MORNING, IN ORDER',
     ['Badge.', 'Mentor.', 'Walk.', 'Rules.', 'Card.', 'First '
      'job.'],
     stop_points=[2],
     note='The marked step is the one busy teams drop — and the '
          'map is what everything else hangs on.'),
   fig_cap='Six steps, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 7.3',
   kind='choice', rubric='Listen to 7.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='The card had   a) three   b) eleven   c) twenty '
           'questions.   Answer: b',
   bank=['the cups', 'the catch', 'the noon', 'the worry'],
   bank_head='The four small things to listen for this time',
   pics=['form', 'tick', 'clock', 'speech'],
   pairs=[('The smallest question was about   a) keys   b) clean '
           'cups   c) the lunch hour', 'b'),
          ('The wholesaler’s mistake was known by   a) closing   '
           'b) noon   c) Friday', 'b'),
          ('Tomorrow Tarek should   a) watch more   b) do a '
           'little more, ask just as much   c) stop asking', 'b'),
          ('Samir worries when   a) questions stop   b) questions '
           'grow   c) the card is full', 'a')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the thank-you rule', 'when the mistake was known'],
      ['the card idea', 'the smallest question on it'],
      ['the goodnight', 'the advice for tomorrow']]),
   fig_cap='The same talk, listened to for different things.'),
 dict(skill='speaking', title='The starter who will not ask',
   rubric='Day three: the new starter has an empty card and says '
          'everything is fine. Open the door without pushing.',
   how='Student B plays the starter, shy but honest if asked '
       'well. Three minutes, then swap.',
   model=[('You', 'Day three! How is the card?'),
          ('Starter', 'Empty. Everything is fine.'),
          ('You', 'Mine was never empty — my first card had '
           'twenty questions. Most were about cups.'),
          ('Starter', 'Well… where DO the clean cups live?'),
          ('You', 'Second shelf, staff room. See? Thirty '
           'seconds.'),
          ('You', 'Ask me one each hour and I am happy. The day '
           'the questions stop, we worry.')],
   checklist=['the empty card was noticed, not attacked',
              'you went first with your own old questions',
              'the first small question got a fast, warm answer',
              'the ask-rhythm was set: one an hour is good'],
   fig=F.conversation('OPENING THE DOOR',
     dict(name='You', role='the mentor', skin='2', hair='black',
          style='short', tunic='teal'),
     dict(name='The starter', role='shy, card empty', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('L', 'Day three! How is the card?'),
      ('R', 'Empty. Everything is fine.'),
      ('L', 'My first card had twenty questions. Most were about '
       'cups.'),
      ('R', 'Where DO the clean cups live?'),
      ('L', 'Second shelf, staff room. Thirty seconds. Ask me one '
       'an hour.')],
     note='Going first with your own questions is the door '
          'opener.'),
   fig_cap='The empty card, opened kindly.'),
 dict(skill='writing', title='The same welcome, for the rota board',
   rubric='Write the four board lines the team sees the week '
          'before a new starter arrives.',
   how='Not the card, not the message — this one is for the TEAM: '
       'what the team does, with names and days.',
   model=['Tarek Aziz starts Monday — badge and board ready by '
          'Friday (Grace).',
          'Mentor: Grace, all month. Send questions to her, not '
          'around her.',
          'Monday morning: Grace walks him; Rosa teaches the '
          'delivery check.',
          'Everybody: first-week rule — he asks, we thank. No '
          'exceptions.'],
   scaffold=['Who starts when, and what is ready by Friday',
             'The mentor line', 'Who teaches what on Monday',
             'The everybody line'],
   checklist=['every line has a name on it',
              'the badge has a deadline and an owner',
              'the mentor line stops question-scattering',
              'the everybody line sets the thank-you rule'],
   fig=F.mini_table('THREE WELCOMES, ONE START',
     ['For the starter', 'For the team'],
     [['the night-before message', 'the board lines, a week '
       'early'],
      ['the pocket card', 'who teaches what, by name'],
      ['the walk', 'the thank-you rule, stated'],
      ['one named mentor', 'questions to her, not around her']],
     highlight=[3]),
   fig_cap='The starter’s welcome works only if the team’s '
           'welcome was written first.'),
 dict(skill='reading', title='Always, sometimes or never?',
   kind='sort', rubric='Write A for always, S for sometimes and N '
                       'for never, as this unit teaches it.',
   columns=('A', 'N'),
   how='A and S in the left column, N in the right. Mark each '
       'line with its letter. Then say the two N-lines from '
       'memory.',
   example='The morning round starts at the fridge.  —  A',
   bank=['the round', 'the questions', 'the guessing', 'the '
         'thanks'],
   bank_head='What each line is about',
   pics=['clock', 'speech', 'cross', 'tick'],
   pairs=[('The morning round starts at the fridge.', 'A'),
          ('A question on day one is silly.', 'N'),
          ('The afternoons are quiet.', 'S'),
          ('We guess about medicines or money.', 'N'),
          ('The finder of a problem gets thanked.', 'A'),
          ('The delivery is late.', 'S')],
   fig=F.contrast('THE TWO ENDS OF THE LADDER',
     'ALWAYS', ['The round.', 'The thanks.', 'The badge, '
                'ready.'],
     'NEVER', ['Guessing.', 'The silly question.', 'Shouting at '
               'the finder.'],
     'the promises of the shop', 'the walls of the shop'),
   fig_cap='A team is its always-list and its never-list. The '
           'middle is just weather.'),
],

fluency=dict(
  title='The first morning, three times',
  rubric='Run the welcome speech out loud, to three different '
         'partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. Same welcome every time. Nothing new '
      'goes in.',
  content=['Welcome — we knew you were coming, and your badge is '
           'ready.',
           'I am your mentor. You can always ask me, about '
           'anything.',
           'Today you mostly watch — and watching is working.',
           'Medicines and money: ask at once. Everything else: '
           'the card, for lunch.',
           'With a patient, the always-right answer: I will find '
           'out.',
           'Now the walk — we always start at the fridge.'],
  words=['the round', 'the mentor', 'the walk', 'the question',
         'to show', 'to watch', 'to ask', 'to welcome'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can give a stranger a safe first day in six '
        'sentences — and the same six sentences tell them what '
        'kind of team they joined.',
  ask='Which sentence fell out first when you spoke faster — and '
      'which fear does that sentence remove?',
  icons=['tick', 'person', 'speech', 'clock']),

cases_intro='Three short cases from real first weeks. Each one can '
            'be answered in more than one way. Work in threes. Say '
            'what you would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The starter who was given to “everybody”',
  situation=['A new assistant started last week at a pharmacy near here. There was no mentor — “just ask anybody, '
             'we are all friendly,” the owner said, and meant '
             'it.',
             'A week later the starter has asked almost nothing, '
             'copied two small mistakes from watching different '
             'people do the same job differently, and eats lunch '
             'alone.'],
  who=['Grace Mensah'],
  facts=['Everybody is friendly; nobody is named.',
         'The starter watched three people do one job three '
         'ways.',
         'Questions need a decision first: who do I ask?',
         'The owner thinks the welcome went well.'],
  question='Grace is asked for advice. What one change does she '
           'name first, and why?',
  questions=['Why does “ask anybody” produce silence?',
             'What did the three-ways job teach the starter?',
             'What can still be fixed in week two?'],
  words=['the mentor', 'to ask', 'to show', 'the question', 'to '
         'welcome'],
  language=[('Naming the fix', ['One named mentor, today. '
                                'Anybody is nobody.',
                                'Questions go to her, not around '
                                'her — and she goes first with '
                                'her own old questions.']),
            ('Fixing the job', ['Pick one way of the job, and one '
                                'person to teach it: show, '
                                'share, watch.'])],
  how='In threes. Five minutes. One person writes the '
      'one-change sentence, word for word.',
  point='You can turn a friendly-but-shapeless welcome into a '
        'safe one with a single change: one named person.',
  ask='Say the one-change sentence to the owner kindly — they '
      'meant well.',
  note='The owner is not wrong about friendliness. Friendliness '
       'without a name is weather; a mentor is a door.',
  icons=['person', 'speech', 'tick', 'door'],
  guidance=('Common practice', 'Induction works best with one '
            'named mentor responsible for the starter’s '
            'questions',
            'Common workplace practice, 2025–2026.')),
 dict(tier='C', title='The question that was laughed at',
  situation=['Thursday, busy counter. The new starter asks, in '
             'front of everyone, whether the white boxes and the '
             'white bags are the same thing. A tired colleague '
             'laughs — one short laugh, not meant badly — and '
             'answers kindly enough.',
             'The starter goes quiet. The card stays empty on '
             'Friday. The colleague has not noticed anything.'],
  who=['Rosa Almeida', 'Tarek Aziz'],
  facts=['The laugh was small and not meant badly.',
         'The starter’s questions stopped the same hour.',
         'The colleague is kind, tired, and unaware.',
         'Friday’s empty card is the signal.'],
  question='Who says what to each person, before Monday — and in what '
           'order?',
  questions=['Why did one small laugh outweigh a kind answer?',
             'What is said to the starter, and what to the '
             'colleague?',
             'How does the team restart the questions?'],
  words=['the question', 'the card', 'to ask', 'to welcome',
         'never'],
  language=[('To the colleague, kindly', ['You answered well — '
                                          'and the laugh is all '
                                          'he kept.',
                                          'New ears hear laughs '
                                          'louder than '
                                          'answers.']),
            ('To the starter', ['Your question was good — I '
                                'asked the same one once.',
                                'Ask me the next one where you '
                                'like: quietly, on the card, or '
                                'out loud.'])],
  how='In threes. Five minutes. Decide the order: starter first, '
      'or colleague first — and say why.',
  point='You can repair a laughed-at question in two '
        'conversations — if somebody notices the empty card in '
        'time.',
  ask='Say the sentence to the colleague without hard words, at staff-room speed.',
  note='Nobody in this case is unkind. That is the point: '
       'silence grows from small things, so the repair must be '
       'small and fast too.',
  icons=['speech', 'person', 'pen', 'tick']),
 dict(tier='C', title='The first-day card, tested by a patient',
  situation=['Day two, eleven in the morning. The mentor is with a delivery and the pharmacist is on the phone. A patient asks the new starter directly: can I take '
             'this medicine with my other tablets?',
             'The starter has the card in their pocket: medicines '
             '— ask at once; the always answer — I will find '
             'out.'],
  who=['Tarek Aziz'],
  facts=['The question is about medicines — an at-once thing.',
         'Both seniors are briefly busy, not away.',
         'The card’s always answer is in his pocket.',
         'Guessing is the one never.'],
  question='What exactly does Tarek say and do, in the next two '
           'minutes?',
  questions=['What is the first sentence to the patient?',
             'Which busy senior does he stop, and how?',
             'Why is “I will find out” a strong answer, not a '
             'weak one?'],
  words=['to ask', 'at once', 'the question', 'to find out',
         'never'],
  language=[('To the patient', ['That is an important question — '
                                'I will find out for you right '
                                'now.',
                                'Please wait one minute; I am '
                                'getting the pharmacist.']),
            ('To the pharmacist', ['Sorry to stop you — a '
                                   'medicines question at the '
                                   'counter, patient waiting.'])],
  how='In threes. Five minutes. Run it live: patient, starter, '
      'busy pharmacist.',
  point='You can be the newest person and still answer perfectly — because I will find out, said clearly, IS the perfect answer.',
  ask='Say the two sentences — to the patient, then to the '
      'pharmacist — at counter speed.',
  note='Stopping them is right: medicines questions come before phone calls. The card says so, and the card is right.',
  icons=['person', 'speech', 'phone', 'tick']),
],

end_fig_title='DAY ONE, IN ONE PICTURE',
end_fig_steps=['The badge and the board: we knew you were coming.',
               'One named mentor: a shop full of strangers becomes '
               'one door.',
               'The walk: every room once, in the order of the '
               'day.',
               'The rules: watch, ask — and medicines and money at '
               'once.',
               'The card: small questions for lunch, and none of '
               'them silly.',
               'The thank-you rule: the finder of a problem is '
               'never the problem.'],
end_fig_note='Six lines. If you only remember one, remember: day '
             'one tests the team.',
end_fig_cap='The whole of Unit 7 on one page.',

p1_recap=['You have remembered your own first days, and what the '
          'first hour needed.',
          'You have met the idea the unit stands on: day one '
          'tests the team.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['tick', 'person', 'clock', 'speech'],
p2_recap=['Eight terms you can now use: the round, the mentor, '
          'the walk, the question, to show, to watch, to ask, to '
          'welcome.',
          'Ten sentences that carry a stranger from the door to '
          'the team.',
          'One rule to keep: medicines and money — ask at once.'],
p2_ask='Which three of the eight terms would you need in the '
       'first five minutes?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p3_icons=['person', 'speech', 'clock', 'tick'],
p4_recap=['The ladder: always, usually, often, sometimes, never — '
          'before the main verb, after am, is and are.',
          'Never is already a no; the verb stays plain.'],
p4_ask='Describe your own mornings in three ladder sentences.',
p10_recap=['You can welcome a starter, show a job the '
           'show-share-watch way, and open an empty card kindly.',
           'You can write the card, the how-to note and the '
           'night-before message.',
           'Unit 8 brings the angry patient — and a welcomed '
           'team is the team that holds together.'],
p10_ask='Run the first five minutes for the person next to you, '
        'from memory, ending at the fridge.',
)

for _i, _pt in enumerate([
    'You now know the first hour: badge, mentor, walk, the two '
    'at-once things, and watching as work.',
    'You now know show, share, watch — and the report that is '
    'numbers, not a story.',
    'You now know what a full card means, and why the thank-you '
    'rule keeps the shop safe.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What are the two ask-at-once things, '\
                           'and where does the walk always start?'
U['listening'][1]['ask'] = 'Say the three stages of teaching one '\
                           'job, in order.'
U['listening'][2]['ask'] = 'What did the old shop teach people, '\
                           'and what does this one teach?'

for _i, _pt in enumerate([
    'You can run the first five minutes so the questions come '
    'early.',
    'You can turn a strange day into a learnable one with five '
    'ladder words.',
    'You can teach a small job and keep your mouth shut at the '
    'right moment.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Day one tests the team: the badge, the mentor and the walk '
    'are all the team’s work.',
    'One real first day shows the system working: the card, the '
    'catch, and the thanks.',
    'People report fast only where finding a problem is safe — '
    'and day one teaches which shop this is.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A pocket card works exactly when asking feels hard.',
    'A how-to note is five numbered lines, honest about step '
    'five.',
    'A night-before message removes three fears in four '
    'sentences.']):
    U['writing'][_i]['point'] = _pt
