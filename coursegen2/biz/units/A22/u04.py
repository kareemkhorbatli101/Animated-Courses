# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='A2.2',
allow=['slot', 'slots', 'o’clock', 'overrun', 'apology', 'twin',
'twins', 'trim'],
title='The Calendar and the Deadline',
strap='CEFR A2.2  ·  Grammar: at, on, from … until, and by '
      '— the four small words that run the working week  ·  One '
      'shared calendar, read until it carries the whole team',
threads={'domain': ['the calendar', 'the deadline', 'the '
                    'meeting'],
         'function': ['placing things in time', 'telling by '
                      'from until', 'moving a meeting '
                      'cleanly']},
can_do=['read a week from a shared calendar and say it out '
        'loud',
        'place anything in time: at three, on Tuesday, from '
        'nine until ten',
        'use by for deadlines and until for lasting — and '
        'never swap them',
        'move a meeting cleanly: propose, agree, update the '
        'calendar',
        'warn early when a deadline is in danger'],
recycles='the booking rule from Unit 1 — the calendar is the '
         'law — and the emails of Unit 3, which carry every '
         'time in this unit.',
prepares='Unit 7, where the rules of the office meet the '
         'clock, and Unit 10, where one task runs to its '
         'deadline.',

warm=['Think of a deadline that went well and one that went '
      'badly. What was different — the work, or the '
      'calendar?',
      'By Friday and until Friday look like twins. What is '
      'the difference — and what can the mix-up cost?',
      'A meeting is booked for one hour and runs over, every '
      'week. Whose hour does it take?'],
warm_fig=F.mini_table('THE WEEK, IN FOUR SMALL WORDS',
    ['Word', 'What it places'],
    [['at', 'the clock time: at three, at half past nine'],
     ['on', 'the day: on Tuesday, on the first'],
     ['from … until', 'the stretch: from nine until '
      'ten'],
     ['by', 'the deadline: finished by Friday noon'],
     ['the swap to fear', 'by means no later than; until '
      'means all the way to']],
    highlight=[3]),
warm_fig_cap='Four small words run the week. By is the one '
             'that carries the deadlines — learn it '
             'hardest.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE WEEK',
    [('the calendar', 'calendar'), ('the deadline', 'clock'),
     ('the meeting', 'person'), ('to move', 'send'),
     ('to remind', 'star')], cols=5,
    note='Five words. By the end of this unit you will run a '
         'whole week with them.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the four time words — at, on, from-'
             'until, by — and what each one places.',

preview_intro='Everything in this unit uses these eight terms '
              'and these ten sentences. Read this page first. '
              'Say each term out loud. Then come back to this '
              'page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 4',
set_fig_cap='The eight terms you will be able to use by the '
            'end of this unit.',
set=[
 dict(term='the calendar', pos='noun', thread='domain',
      definition='the shared plan of the team’s time',
      example='The calendar is the law of the floor — Unit '
              'One said so first.',
      collocation='the shared calendar  ·  in the '
                  'calendar', recycle=[7, 10]),
 dict(term='the deadline', pos='noun', thread='domain',
      definition='the time by which a thing must be '
                 'finished',
      example='The deadline is Friday noon — the order '
              'leaves at one.',
      collocation='meet the deadline  ·  a tight '
                  'deadline', recycle=[7, 10]),
 dict(term='the meeting', pos='noun', thread='domain',
      definition='people and a slot, booked for talking',
      example='The meeting runs from nine until ten, and '
              'not a minute more.',
      collocation='book a meeting  ·  the meeting runs '
                  'over', recycle=[7, 9]),
 dict(term='the slot', pos='noun', thread='domain',
      definition='one booked piece of time in the '
                 'calendar',
      example='There is a free slot on Tuesday at three.',
      collocation='a free slot  ·  the next slot', recycle=[9, 10]),
 dict(term='to move', pos='verb', thread='function',
      definition='to put a meeting at a new time',
      example='Can we move Tuesday’s meeting to '
              'three?',
      collocation='move the meeting  ·  moved to '
                  'Thursday', recycle=[7, 9]),
 dict(term='to run over', pos='verb', thread='function',
      definition='to take more time than the slot',
      example='The Monday meeting runs over every single '
              'week.',
      collocation='run over by ten minutes  ·  it always '
                  'runs over', recycle=[9, 10]),
 dict(term='to remind', pos='verb', thread='function',
      definition='to tell somebody again, before it is too '
                 'late',
      example='Remind me on Thursday, or Friday will '
              'remind us both.',
      collocation='remind the team  ·  a friendly '
                  'reminder', recycle=[8, 10]),
 dict(term='to fit in', pos='verb', thread='function',
      definition='to find room for a thing in a full day',
      example='Can you fit in a short call before '
              'lunch?',
      collocation='fit in a call  ·  fit it in on '
                  'Friday', recycle=[9, 10]),
],
set_note='Eight terms. Say each one out loud twice before '
         'you go on.',
receptive=[
 dict(term='the invitation', definition='the calendar '
      'message that books the slot',
      example='The invitation holds the time, the room and '
              'the reason.'),
 dict(term='the reminder', definition='the message that '
      'rings before the slot',
      example='The reminder rings ten minutes before.'),
 dict(term='the agenda', definition='the short list of what '
      'the meeting is for',
      example='No agenda, no meeting — another law worth '
              'having.'),
 dict(term='half past', definition='thirty minutes after '
      'the hour',
      example='Half past nine, room two.'),
 dict(term='a quarter to', definition='fifteen minutes '
      'before the hour',
      example='The call ends at a quarter to five.'),
 dict(term='noon', definition='twelve o’clock in the '
      'day',
      example='Friday noon is the real deadline; five is a '
              'story.'),
 dict(term='the working day', definition='the hours the '
      'office is awake',
      example='By Tuesday means by the end of '
              'Tuesday’s working day.'),
 dict(term='back to back', definition='one meeting straight '
      'after another',
      example='Three meetings back to back, and no '
              'coffee.'),
 dict(term='the clash', definition='two bookings on one '
      'slot',
      example='Tuesday at three has a clash — pick one.'),
 dict(term='overdue', definition='past its deadline, and '
      'getting heavier',
      example='One day overdue costs more than one day.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They read a week aloud, move a '
               'meeting, and keep a deadline honest.',
phrases=[
 ('Placing things in time',
  ['The meeting is on Tuesday at three.',
   'It runs from three until four.']),
 ('The deadline words',
  ['The report is due by Friday noon.',
   'The room is ours until five, no later.']),
 ('Moving a meeting',
  ['Can we move Tuesday’s meeting to three?',
   'Moved — and the calendar is already updated.']),
 ('Keeping deadlines honest',
  ['The Friday deadline is in danger — I am telling you '
   'on Tuesday.',
   'Can you fit in ten minutes today to unblock it?']),
],
phrase_note='At takes the clock, on takes the day, '
            'from-until takes the stretch, and by takes the '
            'deadline. By means no later than; until means '
            'all the way to — the swap is the most expensive '
            'small mistake in working English.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the four-words table above. Do this before you '
      'read anything else in this unit.',
  pairs=[('the calendar', 'the shared plan of the '
          'team’s time'),
         ('the deadline', 'the time by which a thing must '
          'be finished'),
         ('the slot', 'one booked piece of time'),
         ('to move', 'to put a meeting at a new time'),
         ('to run over', 'to take more time than the '
          'slot'),
         ('to fit in', 'to find room in a full day')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term '
                         'is used once.',
      example='The calendar is the law of the floor.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ is the law of the '
              'floor.', 'calendar'),
             ('The ____________ is Friday noon.', 'deadline'),
             ('The ____________ runs from nine until '
              'ten.', 'meeting'),
             ('There is a free ____________ on Tuesday at '
              'three.', 'slot'),
             ('Can we ____________ Tuesday’s meeting '
              'to three?', 'move'),
             ('The Monday meeting ____________s '
              '____________ every week.', 'run over'),
             ('____________ me on Thursday.', 'Remind'),
             ('Can you ____________ ____________ a short '
              'call before lunch?', 'fit in')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the '
             'one that does not, and say why.',
      how='Say your reason out loud. More than one reason '
          'can be right.',
      example='the calendar / the deadline / the slot / to '
              'move  —  to move is a verb, the others are '
              'things',
      bank=['a time thing', 'something you do', 'a time '
            'word', 'a warning word'],
      bank_head='The four groups these words fall into',
      pics=['calendar', 'send', 'clock', 'cross'],
      pairs=[('the calendar / the deadline / the slot / to '
              'move', 'to move'),
             ('to move / to remind / to fit in / the '
              'meeting', 'the meeting'),
             ('at / on / by / the agenda', 'the agenda'),
             ('overdue / the clash / back to back / to fit '
              'in', 'to fit in'),
             ('move / remind / slot / fit', 'slot')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the shared calendar',
      how='These are the words that live together. Learn '
          'them in pairs.',
      pairs=[('the shared ____________', 'calendar'),
             ('meet the ____________', 'deadline'),
             ('a free ____________', 'slot'),
             ('____________ the meeting to '
              'Thursday', 'move'),
             ('run ____________ by ten minutes', 'over'),
             ('a friendly ____________', 'reminder')]),
 dict(kind='short', rubric='Say these out loud to your '
                           'partner. Then write them.',
      example='Place the meeting.  (The meeting is on '
              'Tuesday at three.)',
      how='Use the sentences from the preview page. Then place three real things in your own week — work or study — with at, on and by.',
      pairs=[('Place the meeting.',
              'The meeting is on Tuesday at three.'),
             ('Give its stretch.',
              'It runs from three until four.'),
             ('Give the deadline.',
              'The report is due by Friday noon.'),
             ('Give the room’s limit.',
              'The room is ours until five, no later.'),
             ('Move the meeting.',
              'Can we move Tuesday’s meeting to '
              'three?'),
             ('Warn early.',
              'The Friday deadline is in danger — I am '
              'telling you on Tuesday.')]),
],

g_point='at, on, from … until, and by',
g_source='the calendar sentences on the preview page',
g_rule=['The clock takes at: at three, at half past nine.',
        'The day takes on: on Tuesday, on the first.',
        'The stretch takes from … until: from nine '
        'until ten.',
        'The deadline takes by: finished by Friday noon.',
        'The trap: by means no later than; until means all '
        'the way to the end.'],
g_mnemonic_title='FOUR SHAPES OF OFFICE TIME',
g_mnemonic=[('at …', 'the clock point',
             'The call is at three.', 'clock'),
            ('on …', 'the day',
             'The meeting is on Tuesday.', 'calendar'),
            ('from … until …', 'the stretch',
             'The room is ours from nine until ten.', 'form'),
            ('by …', 'the deadline',
             'The report is due by Friday noon.', 'cross')],
g_mnemonic_cap='The point, the day, the stretch, and the '
               'deadline: four shapes place everything a '
               'week can hold.',
g_mnemonic_note='If you only learn one thing, learn by '
                'against until: I need it by Friday means '
                'Friday is the last day; you have the room '
                'until Friday means Friday is when it '
                'ends.',
g_fig=('ONE SENTENCE, TWO MEANINGS', 'THE UNTIL READING',
       ['“You have the room until three.”',
        'Meaning: it is yours all the way to three.',
        'At three, it stops being yours.',
        'Until marks where a lasting thing ends.'],
       'THE BY READING',
       ['“Send the file by three.”',
        'Meaning: any time before three is fine.',
        'Three is the last safe moment.',
        'By marks the deadline of a single act.'],
       'until: a lasting thing, and its end', 'by: one '
       'act, and its last safe moment'),
g_fig_cap='Until ends a lasting thing; by deadlines a '
          'single act. Swap them and Friday goes wrong '
          'twice.',
g_tasks=[
 dict(kind='gap', rubric='Write at, on, until, or by.',
      example='The call is ____________ three.  →  at',
      pairs=[('The call is ____________ three.', 'at'),
             ('The meeting is ____________ '
              'Tuesday.', 'on'),
             ('The room is ours from nine ____________ '
              'ten.', 'until'),
             ('The report is due ____________ Friday '
              'noon.', 'by'),
             ('Send the file ____________ the end of the '
              'day.', 'by'),
             ('The office is open ____________ '
              'six.', 'until')]),
 dict(kind='short', rubric='Say what each sentence really '
                           'means — the until or by '
                           'reading.',
      example='Send it by Friday.  →  any time before '
              'Friday is fine; Friday is the last safe '
              'day',
      pairs=[('Send it by Friday.',
              'any time before Friday is fine; Friday is '
              'the last safe day'),
             ('You have the room until Friday.',
              'the room is yours all the way to Friday, '
              'then it ends'),
             ('Be there by half past.',
              'arrive no later than half past'),
             ('The sale runs until Sunday.',
              'the sale lasts all the way to Sunday'),
             ('Finish the count by noon.',
              'noon is the last safe moment to finish'),
             ('I am in meetings until noon.',
              'the meetings last all the way to '
              'noon')]),
 dict(kind='short', rubric='Answer from the four-words '
                           'table at the start of this '
                           'unit.',
      example='What does at place?  (the clock time)',
      pairs=[('What does at place?', 'the clock time: at '
              'three'),
             ('What does on place?', 'the day: on '
              'Tuesday'),
             ('What places the stretch?', 'from … '
              'until'),
             ('What carries the deadline?', 'by'),
             ('What does by mean?', 'no later than'),
             ('What does until mean?', 'all the way to '
              'the end')]),
 dict(kind='gap', rubric='Find what is wrong in each line '
                         'and write the right word.',
      example='The meeting is at Tuesday.  →  on',
      pairs=[('The meeting is at Tuesday.', 'on'),
             ('The call is on three o’clock.', 'at'),
             ('Send it until Friday.', 'by'),
             ('The room is ours by five, then the next '
              'team has it.', 'until'),
             ('The meeting runs from nine by '
              'ten.', 'until'),
             ('The report is due in Friday '
              'noon.', 'by')]),
],

listen_intro='Three recordings. Each one is short. Do the '
             'task before you listen, then the task while '
             'you listen, then the task after. The '
             'transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='The week, read aloud', genre='orientation '
            'briefing',
      what='Ingrid reading the team’s week out of the '
           'shared calendar with Priya, day by day',
      speakers=['Ingrid Olsen', 'Priya Nair'],
      conv_lines=[('L', 'Monday morning, we read the '
                        'week aloud. All of it.'),
                  ('R', 'The whole calendar?'),
                  ('L', 'Five minutes, once. It saves '
                        'fifty small questions '
                        'later.'),
                  ('R', 'Starting with the '
                        'deadlines.'),
                  ('L', 'Deadlines first, always. The '
                        'meetings move; the deadlines '
                        'do not.'),
                  ('R', 'By before at.')],
      conv_note='Six turns: the Monday reading, and its '
                'order — deadlines first.',
      conv_cap='The week read aloud: five minutes that '
               'save fifty questions.',
      fig=F.step_sequence('READING A WEEK ALOUD',
            ['Deadlines first: what is due by when.',
             'Then the fixed points: meetings, at their '
             'times, on their days.',
             'Then the stretches: who is out from when '
             'until when.',
             'Then the free slots — named out loud, '
             'before the week eats them.',
             'Last, the clashes: two bookings, one slot '
             '— solved on Monday, not on Thursday.'],
            note='Five steps. Listen for why deadlines '
                 'come before meetings.'),
      fig_cap='The shape of the Monday reading, before you '
              'hear it.',
      script=[('Ingrid', 'Monday, nine o’clock. '
               'Coffee in hand? Then we read the '
               'week.'),
              ('Priya', 'The whole week, out loud?'),
              ('Ingrid', 'Five minutes, once. It saves '
               'fifty small questions by Friday.'),
              ('Ingrid', 'Deadlines first. The '
               'Brightwell report is due by Thursday '
               'noon. The stock count must be done by '
               'Friday at five.'),
              ('Priya', 'Why deadlines before '
               'meetings?'),
              ('Ingrid', 'Because meetings can move and '
               'deadlines mostly cannot. You plan '
               'around the rocks, not the boats.'),
              ('Priya', 'Rocks first. Noted.'),
              ('Ingrid', 'Now the fixed points. Sales '
               'call on Tuesday at ten. Department '
               'meeting on Wednesday at half past '
               'nine, room two.'),
              ('Priya', 'The big room?'),
              ('Ingrid', 'Booked from nine until '
               'eleven, so we have it with room to '
               'breathe.'),
              ('Priya', 'And Ms Tanaka?'),
              ('Ingrid', 'Away from Wednesday until '
               'Friday. Anything that needs her '
               'signature happens by Tuesday evening '
               'or waits a week.'),
              ('Priya', 'So my Brightwell paper goes to '
               'her by Tuesday.'),
              ('Ingrid', 'Now you are reading the week '
               'like a local. Free slots: Tuesday '
               'afternoon and Friday morning are '
               'still open.'),
              ('Priya', 'I need one of those for the '
               'count.'),
              ('Ingrid', 'Then book it now, out loud. '
               'Free slots do not survive to '
               'Wednesday.'),
              ('Priya', 'Friday morning, booked. And '
               'clashes?'),
              ('Ingrid', 'One: Tuesday at three, two '
               'bookings in room two. I will move one '
               'this morning, and the calendar will '
               'say so by ten.'),
              ('Priya', 'Deadlines, points, stretches, '
               'slots, clashes.'),
              ('Ingrid', 'Five minutes on Monday. The '
               'calmest thing a team can buy.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what gets read '
                 'first.',
          how='Use the reading-a-week figure. Decide, then '
              'listen.',
          example='First come   a) the meetings   b) the '
                  'deadlines   c) the free slots.   '
                  'Answer: b',
          bank=['the deadlines', 'the fixed points', 'the '
                'stretches', 'the clashes'],
          bank_head='The order of the Monday reading',
          pics=['cross', 'clock', 'form', 'balance'],
          pairs=[('The Brightwell report is due by   a) '
                  'Tuesday   b) Thursday noon   c) '
                  'Friday', 'b'),
                 ('Ms Tanaka is away from Wednesday   a) '
                  'until Friday   b) until Monday   c) '
                  'for a day', 'a'),
                 ('Free slots do not survive to   a) '
                  'Friday   b) Wednesday   c) '
                  'lunchtime', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='Monday, nine o’clock. Coffee '
                       'in hand?',
               pairs=[('Five minutes, once. It saves fifty '
                       'small questions by '
                       '____________.', 'Friday'),
                      ('You plan around the rocks, not '
                       'the ____________.', 'boats'),
                      ('Booked from nine until eleven, so '
                       'we have it with room to '
                       '____________.', 'breathe'),
                      ('…happens by Tuesday evening or '
                       'waits a ____________.', 'week'),
                      ('Then book it now, out '
                       '____________.', 'loud'),
                      ('The calmest thing a team can '
                       '____________.', 'buy')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What does the Monday reading cost '
                       'and save?  (five minutes; fifty '
                       'questions)',
               pairs=[('What is the order of the '
                       'reading?',
                       'deadlines, fixed points, '
                       'stretches, free slots, '
                       'clashes'),
                      ('Why deadlines before meetings?',
                       'meetings can move; deadlines '
                       'mostly cannot — rocks before '
                       'boats'),
                      ('What happens to things needing '
                       'Ms Tanaka?',
                       'by Tuesday evening, or they wait '
                       'a week'),
                      ('Why book free slots on Monday?',
                       'free slots do not survive to '
                       'Wednesday'),
                      ('When are clashes solved?',
                       'on Monday, not on Thursday')])),
 dict(title='By is not until', genre='desk-side coaching',
      what='Omar walking Priya through the most expensive '
           'small mistake in working English',
      speakers=['Omar Haddad', 'Priya Nair'],
      conv_lines=[('L', 'By and until look like twins. '
                        'They are strangers.'),
                  ('R', 'By means no later than.'),
                  ('L', 'And until means all the way '
                        'to. One deadlines an act; one '
                        'ends a lasting thing.'),
                  ('R', 'Send it by three; the room is '
                        'ours until three.'),
                  ('L', 'Swap them once and Friday '
                        'goes wrong twice.'),
                  ('R', 'Then I will never swap '
                        'them.')],
      conv_cap='By deadlines an act; until ends a lasting '
               'thing.',
      fig=F.mini_table('BY AND UNTIL, SIDE BY SIDE',
            ['Sentence', 'What it really says'],
            [['send the file by three', 'any time before '
              'three; three is the last safe moment'],
             ['the room is ours until three', 'ours all '
              'the way to three; at three it ends'],
             ['I will be away until Monday', 'away the '
              'whole time; back on Monday'],
             ['give me an answer by Monday', 'Monday is '
              'the last day for the answer'],
             ['the trap', 'I will do it until Friday — '
              'says nothing about finishing']],
            highlight=[4]),
      fig_cap='Five sentences, one trap. The last line is '
              'the one learners write most.',
      script=[('Priya', 'Omar, a supplier wrote: we can '
               'hold the price until Friday. Does that '
               'mean I must answer by Friday?'),
              ('Omar', 'It means the price lasts all '
               'the way to Friday. So yes — your '
               'answer must arrive by Friday, while '
               'the price still stands.'),
              ('Priya', 'Until for their lasting price. '
               'By for my single answer.'),
              ('Omar', 'That is the whole lesson. By '
               'and until look like twins and are '
               'strangers.'),
              ('Omar', 'By deadlines one act: send, '
               'finish, answer, pay. Until ends a '
               'lasting thing: a price, a booking, an '
               'away week.'),
              ('Priya', 'Where does it go wrong?'),
              ('Omar', 'Every week, somewhere. Somebody '
               'writes: I will do the report until '
               'Thursday.'),
              ('Priya', 'Which says…'),
              ('Omar', 'That they will be doing it all '
               'the way to Thursday — and nothing at '
               'all about finishing. The reader '
               'expects a report by Thursday. The '
               'writer meant exactly that. The '
               'sentence did not.'),
              ('Priya', 'And Friday goes wrong '
               'twice.'),
              ('Omar', 'Once for the report, once for '
               'the trust. Now the other direction: '
               'the room is booked by three.'),
              ('Priya', 'That sounds like… the '
               'booking happened before three?'),
              ('Omar', 'Exactly — it says the act of '
               'booking was done by three. The writer '
               'meant: the room is ours until three. '
               'Different world.'),
              ('Priya', 'So: acts take by. Lasting '
               'things take until.'),
              ('Omar', 'Write it inside your notebook for a month. After that, it writes itself.'),
              ('Priya', 'And the supplier gets my '
               'answer by Thursday — one day inside '
               'their until.'),
              ('Omar', 'One day inside. That is '
               'exactly how a professional reads a '
               'deadline.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what by '
                 'deadlines.',
          how='Use the side-by-side table. Decide, then '
              'listen.',
          example='By deadlines   a) a lasting thing   b) '
                  'one act   c) a day.   Answer: b',
          bank=['the twins', 'the acts', 'the lasting '
                'things', 'the trap'],
          bank_head='The parts of the lesson',
          pics=['balance', 'send', 'form', 'cross'],
          pairs=[('The supplier’s price lasts   a) '
                  'until Friday   b) by Friday   c) '
                  'forever', 'a'),
                 ('“I will do the report until Thursday” '
                  'says nothing about   a) Thursday   b) '
                  'finishing   c) the report', 'b'),
                 ('A professional answers   a) exactly at '
                  'the deadline   b) one day inside it   '
                  'c) after it', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='It means the price lasts all the '
                       'way to Friday.',
               pairs=[('By and until look like twins and '
                       'are ____________.', 'strangers'),
                      ('By deadlines one act: send, '
                       'finish, answer, '
                       '____________.', 'pay'),
                      ('…and nothing at all about '
                       '____________.', 'finishing'),
                      ('Once for the report, once for the '
                       '____________.', 'trust'),
                      ('Write it inside your ____________ for a month.', 'notebook'),
                      ('One day ____________.', 'inside')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What does by deadline?  (one act: '
                       'send, finish, answer, pay)',
               pairs=[('What does by deadline, and what '
                       'does until end?',
                       'by: one act; until: a lasting '
                       'thing'),
                      ('What is wrong with “I will do '
                       'the report until Thursday”?',
                       'it promises doing, not '
                       'finishing'),
                      ('What goes wrong twice?',
                       'Friday — once for the report, '
                       'once for the trust'),
                      ('How does a professional read a '
                       'deadline?',
                       'and lands one day inside it'),
                      ('What is the help for the first month?',
                       'write it in your notebook — then it writes itself')])),
 dict(title='The meeting that always ran over', genre=
      'told experience',
      what='Carlos on the Monday meeting that ate every Monday — and the two small rules that fixed it',
      speakers=['Carlos Rivera', 'Priya Nair'],
      conv_lines=[('L', 'Our Monday meeting was booked '
                        'for one hour and took two. '
                        'Every week.'),
                  ('R', 'Whose hour did it take?'),
                  ('L', 'Everybody’s next hour. '
                        'Eleven people, eleven '
                        'mornings, every Monday.'),
                  ('R', 'And what fixed it?'),
                  ('L', 'Two small rules. An agenda, '
                        'and a hard until.'),
                  ('R', 'The meeting ends at ten. Full '
                        'stop.')],
      conv_cap='The meeting that ran over, and the two '
               'rules that tamed it.',
      fig=F.contrast('ONE MEETING, TWO MONDAYS',
            'BEFORE', ['Booked nine until ten; runs '
                       'nine until eleven.',
                       'No agenda — every topic '
                       'walks in.',
                       'Eleven people lose eleven '
                       'hours.',
                       'The calendar lies, and '
                       'everyone plans around the '
                       'lie.'],
            'AFTER', ['An agenda: three items, named '
                      'the day before.',
                      'A hard until: at ten, the '
                      'meeting ends. Mid-sentence '
                      'if needed.',
                      'Unfinished items get their '
                      'own small slots.',
                      'The calendar tells the truth '
                      'again.'],
            'the meeting owns the morning', 'the slot '
            'owns the meeting'),
      fig_cap='The same meeting, before and after. The '
              'hard until gave eleven mornings back.',
      script=[('Priya', 'Carlos, Ingrid says the Monday '
               'meeting used to be famous.'),
              ('Carlos', 'Famous like bad weather. '
               'Booked for one hour, took two. Every '
               'single week.'),
              ('Priya', 'How does a meeting do that?'),
              ('Carlos', 'Kindly. Nobody wanted to cut '
               'anybody off. Every topic walked in, '
               'sat down, and stayed.'),
              ('Priya', 'And whose hour did it take?'),
              ('Carlos', 'Everybody’s next one. '
               'Eleven people, eleven lost mornings, '
               'every Monday. The calendar said ten; '
               'the truth said eleven.'),
              ('Priya', 'So everyone planned around '
               'the lie.'),
              ('Carlos', 'Nobody booked anything '
               'before noon on a Monday. The lie ate '
               'the whole morning, not just the '
               'hour.'),
              ('Priya', 'What fixed it?'),
              ('Carlos', 'Ms Tanaka, with two small '
               'rules. One: an agenda — three items, '
               'named the day before. No agenda '
               'item, no air time.'),
              ('Priya', 'And the second?'),
              ('Carlos', 'A hard until. The meeting '
               'runs from nine until ten, and at ten '
               'it ends. Mid-sentence if needed.'),
              ('Priya', 'Mid-sentence! Was that not '
               'rude?'),
              ('Carlos', 'The first week, it felt '
               'strange. She stood up at ten and '
               'said: this item moves to its own '
               'slot on Wednesday. Thank you, '
               'everyone.'),
              ('Priya', 'And the item survived?'),
              ('Carlos', 'Better than before. Twenty '
               'focused minutes on Wednesday beat '
               'forty tired ones on Monday.'),
              ('Priya', 'And the Mondays?'),
              ('Carlos', 'Came back to us. Eleven '
               'mornings, every week. People booked '
               'ten o’clock things again and '
               'the calendar told the truth.'),
              ('Priya', 'So the slot owns the meeting, '
               'not the other way round.'),
              ('Carlos', 'That is the whole sentence. '
               'Put it over the door of room '
               'two.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose whose hour the '
                 'overrun took.',
          how='Look at the two-Mondays figure. Decide, '
              'then listen.',
          example='The overrun took   a) the room’s '
                  'hour   b) everybody’s next hour   '
                  'c) no hour.   Answer: b',
          bank=['the overrun', 'the lie', 'the two rules',
                'the hard until'],
          bank_head='The four parts of the story',
          pics=['clock', 'cross', 'book', 'tick'],
          pairs=[('The meeting was booked for   a) one '
                  'hour   b) two hours   c) all '
                  'morning', 'a'),
                 ('The two rules were an agenda and   a) '
                  'a new room   b) a hard until   c) '
                  'fewer people', 'b'),
                 ('The moved item got   a) forgotten   b) '
                  'twenty focused minutes   c) an '
                  'hour', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write '
                                          'the missing '
                                          'word.',
               example='Famous like bad weather.',
               pairs=[('Every topic walked in, sat down, '
                       'and ____________.', 'stayed'),
                      ('The calendar said ten; the truth '
                       'said ____________.', 'eleven'),
                      ('The lie ate the whole '
                       '____________, not just the '
                       'hour.', 'morning'),
                      ('No agenda item, no '
                       '____________ time.', 'air'),
                      ('Twenty focused minutes on '
                       'Wednesday beat forty '
                       '____________ ones on '
                       'Monday.', 'tired'),
                      ('…and the calendar told the '
                       '____________.', 'truth')])},
      post=dict(kind='short', rubric='Answer in a few '
                                     'words.',
               example='What were the two rules?  (an '
                       'agenda, and a hard until)',
               pairs=[('How did the meeting run over — '
                       'rudely?',
                       'kindly — every topic walked in '
                       'and stayed'),
                      ('What did the lie eat?',
                       'the whole morning — nobody '
                       'booked before noon'),
                      ('What were the two rules?',
                       'an agenda named the day before, '
                       'and a hard until'),
                      ('What happened to the cut item?',
                       'its own slot — twenty focused '
                       'minutes that beat forty tired '
                       'ones'),
                      ('What is the whole sentence for '
                       'the door?',
                       'the slot owns the meeting, not '
                       'the other way round')])),
],

speaking=[
 dict(title='The week, read aloud', genre='scripted model',
      rubric='Read a week aloud from notes: deadlines '
             'first, then points, stretches, slots.',
      how='Work in pairs. Read the model twice. Then read a real week in your own life — work or study — in the same order.',
      model=[('You', 'Deadlines first: the report is due '
              'by Thursday noon.'),
             ('You', 'Fixed points: the sales call is on '
              'Tuesday at ten.'),
             ('You', 'The big room is ours from nine '
              'until eleven on Wednesday.'),
             ('You', 'Ms Tanaka is away from Wednesday '
              'until Friday.'),
             ('Partner', 'And the free slots?'),
             ('You', 'Tuesday afternoon and Friday '
              'morning — book them now, out loud.')],
      conv=['Priya Nair', 'Ingrid Olsen'],
      conv_lines=[('L', 'Deadlines first: Brightwell by '
                        'Thursday noon.'),
                  ('R', 'Rocks before boats. Go on.'),
                  ('L', 'Sales call on Tuesday at ten; '
                        'the room until eleven.'),
                  ('R', 'You read like a local '
                        'already.')],
      frame=[['Change this', 'To this'],
             ['the report', 'your own real deadline'],
             ['Tuesday at ten', 'your own fixed points'],
             ['the away stretch', 'your own from-until'],
             ['the free slots', 'your own, booked '
              'aloud']],
      fig=F.phrase_box('THE WEEK, IN FIVE LINES', [
          ('Deadlines', ['due by Thursday noon']),
          ('Points', ['on Tuesday at ten']),
          ('Stretches', ['from nine until eleven']),
          ('Away', ['away from Wednesday until '
                    'Friday']),
          ('Slots', ['Friday morning is still '
                     'free'])]),
      fig_cap='A week in five spoken lines, rocks before '
              'boats.',
      checklist=['deadlines came first, with by',
                 'every point had at and on in the right '
                 'places',
                 'every stretch used from … until',
                 'one free slot was booked out loud']),
 dict(title='By or until, defended', genre='register '
            'shift',
      rubric='A partner reads time sentences; you say the '
             'by or until reading — and fix the broken '
             'ones.',
      how='Your partner reads from the side-by-side table '
          'and the trap line. You give the real meaning, '
          'and repair any sentence that promises the wrong '
          'thing. Then swap.',
      model=[('Partner', 'Send the file by three.'),
             ('You', 'One act; three is the last safe '
              'moment.'),
             ('Partner', 'The room is ours until '
              'three.'),
             ('You', 'Lasting; at three it ends.'),
             ('Partner', 'I will do the report until '
              'Thursday.'),
             ('You', 'Broken — it promises doing, not '
              'finishing. Repair: the report will be '
              'done by Thursday.')],
      frame=[['Change this', 'To this'],
             ['a by sentence', 'its no-later-than '
              'reading'],
             ['an until sentence', 'its all-the-way-to '
              'reading'],
             ['the trap sentence', 'its repair, with '
              'by'],
             ['your own examples', 'two of each, from '
              'your week']],
      fig=F.contrast('THE SAME FRIDAY, TWO WORDS',
            'BY FRIDAY', ['one act, finished',
                          'any day before is fine',
                          'Friday is the last safe '
                          'day'],
            'UNTIL FRIDAY', ['a lasting thing',
                             'true all the way to '
                             'Friday',
                             'at Friday, it ends'],
            'the deadline of an act', 'the end of a '
            'lasting thing'),
      fig_cap='One Friday, two completely different '
              'promises. Say which one you mean.',
      checklist=['every sentence got its real reading',
                 'the trap sentence was repaired with '
                 'by',
                 'two own-week examples appeared',
                 'nobody swapped the twins, even at '
                 'speed']),
 dict(title='Moving a meeting cleanly', genre='role-play '
            'with a task',
      rubric='Move a meeting: propose the new slot, '
             'handle the clash, update the calendar out '
             'loud.',
      how='Student A must move Tuesday’s three '
          'o’clock. Student B owns a full calendar. '
          'Find the slot together; end with the calendar '
          'sentence. Then swap.',
      model=[('You', 'Can we move Tuesday’s meeting? '
              'A supplier visit landed on three.'),
             ('Partner', 'Tuesday is full until four. '
              'Wednesday?'),
             ('You', 'Wednesday at nine? The room is '
              'free until eleven.'),
             ('Partner', 'Nine works — but only until '
              'half past.'),
             ('You', 'Then nine until half past, room '
              'two.'),
             ('You', 'Moving it in the calendar now — '
              'done. The invitation is updated.')],
      conv=['Priya Nair', 'Carlos Rivera'],
      conv_lines=[('L', 'Can we move Tuesday’s '
                        'three o’clock?'),
                  ('R', 'Wednesday at nine — but only '
                        'until half past.'),
                  ('L', 'Taken. The calendar is '
                        'updated — check your '
                        'invitation.'),
                  ('R', 'Moved cleanly. No orphan '
                        'bookings left behind.')],
      cards=[dict(who='Move card 1', brief='Move the '
                  'Wednesday team meeting: Ms Tanaka is '
                  'now away until Friday and must attend. '
                  'Find a slot on Monday or Tuesday, '
                  'respect the hard until of the big '
                  'room, and update the calendar out '
                  'loud.'),
             dict(who='Move card 2', brief='Move your own '
                  'Friday-morning count: a delivery now '
                  'arrives at that time. The only free '
                  'slot clashes with lunch. Propose, '
                  'agree a shorter stretch — from twelve '
                  'until half past — and say the '
                  'calendar sentence.')],
      fig=F.step_sequence('THE CLEAN MOVE',
            ['Say why, in one line: a supplier visit '
             'landed on three.',
             'Propose, with a full time: Wednesday at '
             'nine?',
             'Respect the hard untils in the way.',
             'Agree the exact stretch: nine until half '
             'past.',
             'Update the calendar out loud, at once — '
             'the move is not real until it is '
             'written.'],
            stop_points=[4],
            note='The marked step is the professional '
                 'one: a spoken move that never reaches '
                 'the calendar breeds a clash.'),
      fig_cap='Five moves of the clean move. The calendar '
              'sentence makes it real.',
      checklist=['the why came first, in one line',
                 'every proposal carried a full time',
                 'the agreed stretch used from-until or '
                 'at',
                 'the calendar was updated out loud, at '
                 'once']),
],

reading=[
 dict(title='The calendar is a promise machine', genre=
      'textbook extract',
      fig=F.mini_table('WHAT EACH CALENDAR HABIT BUYS',
            ['Habit', 'What it buys'],
            [['deadlines read first', 'the week planned '
              'around its rocks'],
             ['full times, always', 'no “sometime '
              'Tuesday” orphans'],
             ['hard untils on meetings', 'everybody’s '
              'next hour, protected'],
             ['moves written at once', 'a calendar that '
              'never lies'],
             ['early warnings on deadlines', 'problems '
              'met on Tuesday, not Friday']],
            highlight=[3]),
      fig_cap='Five habits, one machine. A calendar that '
              'tells the truth is a team that can plan.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['What do hard untils protect?',
                      'Which habit keeps the calendar from '
                      'lying?']),
      text=[
       'A shared calendar looks like a page of boxes. '
       'It is really a pile of promises. Every entry '
       'says to the whole team: this time is spoken '
       'for, and you can plan around it. Read it that '
       'way, and the strange seriousness of calendar '
       'manners starts to make sense — because '
       'breaking a box breaks a promise somebody else '
       'built on.',
       'The first habit of promise-keeping teams is '
       'reading the week aloud, deadlines first. '
       'Deadlines are the rocks: they mostly cannot move, so everything else sails around them. '
       'Meetings are boats; they can be moved. A team '
       'that plans boats before rocks spends Friday '
       'rowing very fast.',
       'The second habit is the full time. Sometime Tuesday is not a time; it is a day with no time inside it. On Tuesday at three, from three '
       'until four — these can be planned around. '
       'Every entry needs its at, its on and its '
       'until, because an entry without them blocks '
       'nothing and promises nothing.',
       'The third habit is the hard until, and it is '
       'the kindest rule in the book, though it looks '
       'strict. A meeting booked from nine until ten '
       'that ends at ten — mid-sentence if needed — '
       'keeps a promise to every calendar it sits in. '
       'The meeting that runs over does not take its '
       'own extra hour; it takes everybody’s '
       'next one. The hard until protects eleven '
       'mornings at the price of one unfinished '
       'sentence, and the sentence can book its own '
       'small slot.',
       'The fourth habit closes the circle: moves are written at once. A meeting moved in '
       'conversation but not in the calendar is a '
       'clash being quietly built. The move is not '
       'real until the calendar says it — which is '
       'why the clean mover ends every move with the '
       'same sentence: updated, check your '
       'invitation.',
       'None of this costs money, and none of it '
       'needs a new system. The habits are small: a '
       'reading on Monday, a full time on every entry, '
       'an end that is really an end, a move that is '
       'written before the conversation is over. What '
       'they buy together is large. A team whose '
       'calendar tells the truth can say yes quickly, '
       'because it can see what a yes will cost. A '
       'team whose calendar lies must check everything '
       'twice, in person, and that checking is where '
       'whole afternoons quietly go.',
       'And the fifth habit belongs to deadlines '
       'themselves: the early warning. A deadline in '
       'danger on Tuesday is a problem; the same '
       'deadline still in danger on Friday is a '
       'crisis. The difference is not the work — it '
       'is the warning. Teams that say it early meet '
       'problems while they are still small, which '
       'is Unit 4’s last lesson and Unit '
       '10’s first.'],
      source=('Shared-calendar discipline — timeboxing, '
              'full times, immediate updates — is standard '
              'workplace practice.',
              'Common workplace practice, described for '
              'learners.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a '
                                            'few words.',
               example='What is a calendar, really?  (a '
                       'pile of promises)',
               pairs=[('What is a shared calendar, '
                       'really?',
                       'a pile of promises the team plans around'),
                      ('What are deadlines and meetings, '
                       'in the figure?',
                       'rocks and boats — plan the rocks '
                       'first'),
                      ('What is “sometime Tuesday”?',
                       'not a time — a day with no time inside it'),
                      ('Whose hour does an overrun '
                       'take?',
                       'everybody’s next one'),
                      ('When is a move real?',
                       'when the calendar says it'),
                      ('What turns a problem into a '
                       'crisis?',
                       'not the work — the missing early '
                       'warning')])},
      post=dict(kind='short', rubric='Why is it built this '
                                     'way? Answer in a few '
                                     'words.',
               example='Why is the hard until kind?  (it '
                       'protects eleven mornings)',
               pairs=[('Why read deadlines first?',
                       'rocks cannot move; boats sail around them'),
                      ('Why does every entry need its '
                       'full time?',
                       'an entry without times blocks '
                       'nothing and promises nothing'),
                      ('Why is the hard until the '
                       'kindest strict rule?',
                       'one unfinished sentence buys '
                       'eleven protected mornings'),
                      ('Why end every move with the '
                       'calendar sentence?',
                       'a spoken move breeds a clash; a '
                       'written one is real')])),
 dict(title='Two deadlines, one Tuesday warning', genre=
      'annotated scene',
      fig=F.contrast('THE SAME SLIP, TWO WARNINGS',
            'THE FRIDAY VERSION', ['The report slips '
                                   'quietly all '
                                   'week.',
                                   'Friday, four '
                                   'o’clock: I '
                                   'am sorry — it is '
                                   'not ready.',
                                   'No options left; '
                                   'the weekend '
                                   'burns.',
                                   'The trust bill '
                                   'arrives on '
                                   'Monday.'],
            'THE TUESDAY VERSION', ['The same slip, '
                                    'seen early.',
                                    'Tuesday: the '
                                    'Friday deadline '
                                    'is in danger — '
                                    'here is why.',
                                    'Three whole days '
                                    'of options: '
                                    'help, trim, or '
                                    'move.',
                                    'Friday arrives '
                                    'calm, one way '
                                    'or another.'],
            'the slip hides until it is a crisis', 'the '
            'slip is named while it is small'),
      fig_cap='The same slipping report, warned on two '
              'different days. The day of the warning is '
              'the whole story.',
      pre=dict(rubric='Look at the two warnings. Find '
                      'three things.',
               how='Twenty seconds. You will read about '
                   'each one next.',
               items=['what each version costs',
                      'what Tuesday buys that Friday '
                      'cannot',
                      'who looks better in the end — and '
                      'why it is not who you think']),
      text=[
       'Here is one report, due by Friday noon, '
       'slipping — the data is late, the week is '
       'full, and by Tuesday the writer quietly '
       'knows it will not be ready. What happens '
       'next depends on one choice that has nothing '
       'to do with the report: when to say so.',
       'The Friday version is the common one, and '
       'it is built from good intentions. The '
       'writer hopes to catch up. Wednesday is '
       'busy; Thursday goes to a rescue attempt '
       'that nearly works; and at four on Friday '
       'the sentence finally comes out: I am sorry '
       '— it is not ready. It is an honest '
       'sentence. It is also a useless one, '
       'because Friday at four has no options in '
       'it. Nobody can help, trim or move '
       'anything. The weekend burns, and the real '
       'bill — paid in trust — arrives on '
       'Monday.',
       'The Tuesday version starts with a harder '
       'sentence and a better week. The Friday '
       'deadline is in danger — the data is two '
       'days late, and here is what that means. '
       'Said on Tuesday, this is not saying sorry; it is information, arriving while it is still cheap. Tuesday has three days of options in it. A colleague can take the stock count; the report can ship without the late section; or the deadline can move — calmly, by agreement, to a day that is real.',
       'Notice what the Tuesday version does not ask for: a rescue. Nobody works the '
       'weekend. Nobody performs a Thursday '
       'rescue. The work is the same size in '
       'both stories — the difference is '
       'entirely in when the problem is allowed '
       'to be seen.',
       'And notice who looks better afterwards. '
       'Learners fear the early warning because '
       'it feels like admitting failure early. '
       'The office reads it backwards: the '
       'Tuesday warner looks like somebody who '
       'watches their deadlines and tells the '
       'truth at the useful hour. The Friday '
       'apologiser, however hard they secretly '
       'worked, looks like a surprise. Nobody '
       'builds plans on a surprise.',
       'There is a skill to receiving a Tuesday '
       'warning, too, and offices teach it without '
       'meaning to. If the answer to early truth is '
       'a cold face, people learn to bring truth late. '
       'If the answer is a calm thank-you and ten '
       'quiet minutes of help, people learn to bring it '
       'early, and the team hears about every problem '
       'while it is still small. The person who '
       'receives the warning is choosing, in that '
       'moment, which kind of office they work in '
       'next month.',
       'So the rule of this scene travels into '
       'Unit 10 and the rest of working life: a '
       'deadline in danger is news, and news is '
       'only valuable fresh. Say it on Tuesday. '
       'Friday will thank you either way.'],
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='What does Friday at four have '
                       'none of?  (options)',
               pairs=[('What is the Friday version built '
                       'from?',
                       'good intentions — and a rescue '
                       'that nearly works'),
                      ('Why is the Friday sentence '
                       'useless, though honest?',
                       'Friday at four has no options in '
                       'it'),
                      ('What does Tuesday have three '
                       'days of?',
                       'options: help, trim, or move'),
                      ('What does the Tuesday version not ask for?',
                       'no rescue — and no burned weekend'),
                      ('How does the office read the '
                       'early warner?',
                       'somebody who watches deadlines '
                       'and tells truth at the useful '
                       'hour'),
                      ('What is a deadline in danger?',
                       'news — and news is only valuable '
                       'fresh')])},
      post=dict(kind='short', rubric='What is missing? '
                                     'Write what the '
                                     'Tuesday version '
                                     'does instead.',
               example='The slip hides all week.  (it is '
                       'named on Tuesday, while small)',
               pairs=[('The slip hides all week.',
                       'it is named on Tuesday, while '
                       'small'),
                      ('Friday, four o’clock: '
                       'sorry.',
                       'Tuesday: the deadline is in '
                       'danger — here is why'),
                      ('No options left.',
                       'three days of options: help, '
                       'trim, or move'),
                      ('The trust bill arrives '
                       'Monday.',
                       'Friday arrives calm, one way or '
                       'another')])),
 dict(title='Clock cultures, and meeting between them',
      genre='explainer',
      fig=F.step_sequence('TIME, PLACE BY PLACE',
            ['In some business cultures, nine o’clock '
             'means 8:55; in others it means '
             'nine-ish.',
             'Neither is lazy and neither is stiff — '
             'each is a local promise system.',
             'Deadlines read differently too: a fixed '
             'wall, or an opening offer.',
             'In international teams, the written time '
             'wins: the calendar is the shared '
             'country.',
             'When unsure, arrive early and deliver one '
             'day inside — it is never wrong.'],
            note='Five facts. The fourth is the working '
                 'rule for every mixed team.'),
      fig_cap='Clock cultures differ honestly. The shared '
              'calendar is the country a mixed team '
              'agrees to live in.',
      pre=dict(rubric='Before you read: one minute with '
                      'your partner.',
               how='Answer in your own words. Then read, '
                   'and compare with your own '
                   'country.',
               items=['In your country, when does a nine '
                      'o’clock meeting really '
                      'begin?',
                      'Is a deadline a wall, or the start '
                      'of a conversation?']),
      text=[
       'Ask what time the nine o’clock meeting '
       'starts and you will learn where somebody '
       'grew up. In one business culture the answer '
       'is 8:55 — you arrive before nine, settle, '
       'and the first sentence lands on the hour. In '
       'another, nine means the time people begin '
       'moving toward the room, and the real start '
       'breathes somewhere in the quarter after. '
       'Both rooms are full of serious, hardworking '
       'people. They are keeping different '
       'promises.',
       'It helps to see each system honestly. The '
       'sharp clock treats time like a wall: fixed, '
       'shared, the same for everyone — and its '
       'politeness is precision, because your '
       'lateness spends other people’s minutes. '
       'The soft clock treats time like water: the meeting starts when the people and the moment are ready. Its politeness is to wait, because rushing a person to serve a clock reads as valuing minutes over humans. Neither system thinks of itself as '
       'late or rigid. Each thinks of itself as '
       'polite.',
       'Deadlines wear the same two faces. In '
       'sharp-clock cultures, by Friday is a wall: '
       'miss it and something real breaks. In '
       'soft-clock cultures, a date can be an '
       'opening offer — the start of an honest '
       'conversation about when the thing will '
       'truly be ready. Trouble arrives when one '
       'reader holds a wall and the other holds an '
       'offer, and neither knows the other’s '
       'country.',
       'International teams solve this the only '
       'way it can be solved: they make the '
       'written time the law. Whatever anybody '
       'grew up with, the calendar entry and the '
       'emailed by-date mean exactly what they '
       'say. The shared calendar becomes a small shared country with one clock in it. Every member agrees to be a citizen at work — whatever time means at their own dinner table.',
       'And for the newcomer who cannot yet read '
       'the room, two habits are never wrong '
       'anywhere: arrive five minutes early, and '
       'deliver one day inside the deadline. '
       'Nobody, in any clock culture on earth, '
       'has ever been thought worse of for '
       'either.',
       'Inside one office, the two clocks can even '
       'live side by side, each in its right place. '
       'The meeting with a client, the call with '
       'another office, the deadline on a contract — '
       'these run on the wall clock, because other '
       'people have built plans on them. The talk '
       'over coffee, the help you give a colleague, '
       'the thinking time at your own desk — these '
       'can run on water, because nobody waits on '
       'them. Knowing which kind of time you are '
       'standing in, at any moment of the day, is '
       'most of what people mean by office manners.',
       'So learn your team’s clock the way '
       'you learned the floor and the names: by '
       'watching. And until then, let the '
       'calendar be your country. Its citizens '
       'are easy to spot: they are the calm '
       'ones.'],
      source=('Monochronic and polychronic time '
              'orientations are standard ground in '
              'intercultural business communication.',
              'General workplace practice, described for '
              'learners.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with '
                                            'a few '
                                            'words.',
               example='What are the two clocks?  (the '
                       'wall, and the water)',
               pairs=[('What does the 8:55 room '
                       'believe?',
                       'time is a wall — precision is '
                       'the politeness'),
                      ('What does the soft-clock room '
                       'believe?',
                       'time is water — waiting is the politeness'),
                      ('What are the two faces of a '
                       'deadline?',
                       'a wall, or an opening offer'),
                      ('How do international teams solve '
                       'it?',
                       'the written time is the law — '
                       'the calendar is the shared '
                       'country'),
                      ('What two habits are never '
                       'wrong?',
                       'arrive five minutes early; '
                       'deliver one day inside'),
                      ('How do you spot the '
                       'calendar’s citizens?',
                       'they are the calm ones')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write '
                 'the correction in ten words or fewer.',
          how='Then say the written-time rule in your own '
              'words.',
          example='The soft clock is lazy.  —  false: it '
                  'is a different promise system',
          bank=['the two clocks', 'the two deadlines',
                'the shared country', 'the two habits'],
          bank_head='The four ideas of the reading',
          pics=['clock', 'cross', 'calendar', 'tick'],
          pairs=[('Both clock cultures think of '
                  'themselves as polite.', 'true'),
                 ('A deadline reads the same way '
                  'everywhere.',
                  'false — a wall in some places, an '
                  'offer in others'),
                 ('In mixed teams, the loudest clock '
                  'wins.',
                  'false — the written time wins'),
                 ('Arriving early can offend in some '
                  'clock cultures.',
                  'false — early and one day inside are '
                  'never wrong'),
                 ('The calendar can be a shared country '
                  'with one clock.', 'true')])),
],

writing=[
 dict(title='The week, written down', genre='summary',
      rubric='Write your own week in six lines, rocks '
             'before boats.',
      how='Real, or nearly real: two deadlines with by, two fixed points with on and at, one stretch with from-until, one free slot named.',
      fig=F.form_annotated('THE WEEK, LINE BY LINE', 'SIX '
            'LINES',
            [('Rock one', 'report due by Thursday noon'),
             ('Rock two', 'count done by Friday at '
              'five'),
             ('Point', 'sales call on Tuesday at ten'),
             ('Point', 'team meeting on Wednesday at '
              'half past nine'),
             ('Stretch', 'Ms Tanaka away from Wednesday '
              'until Friday'),
             ('The slot', 'Friday morning still free — '
              'booked for the count')],
            callouts=[(0, 'deadlines first, always'),
                      (5, 'a free slot named is a free '
                          'slot kept')]),
      fig_cap='Six lines that replace fifty questions. '
              'Rocks first, boats after.',
      model=['The report is due by Thursday noon.',
             'The stock count must be done by Friday at '
             'five.',
             'The sales call is on Tuesday at ten.',
             'The team meeting is on Wednesday at half '
             'past nine.',
             'Ms Tanaka is away from Wednesday until '
             'Friday.',
             'Friday morning is still free — I am booking '
             'it for the count.'],
      scaffold=['Two deadlines, with by', 'Two fixed '
                'points, with on and at', 'One stretch, '
                'with from-until', 'One free slot, '
                'claimed'],
      checklist=['the deadlines came first',
                 'every time was a full time',
                 'by and until were never swapped',
                 'one free slot was claimed in '
                 'writing']),
 dict(title='The move email', genre='email',
      rubric='Write the four-line email that moves a '
             'meeting cleanly.',
      how='Unit 3’s email machine, carrying Unit 4’s times: subject with the new time, the why in one line, the new slot exact, the calendar sentence.',
      fig=F.mini_table('THE MOVE, LINE BY LINE',
            ['Line', 'The cargo'],
            [['the subject', 'team meeting → Wed 9:00 '
              '— moved'],
             ['the why', 'a supplier visit landed on '
              'Tuesday three'],
             ['the new slot', 'Wednesday from nine until '
              'half past, room two'],
             ['the calendar sentence', 'the invitation '
              'is updated — check your calendar']],
            highlight=[3]),
      fig_cap='Four lines, one clean move. The calendar '
              'sentence makes it real.',
      model=['Subject: team meeting → Wednesday 9:00 '
             '— moved.',
             'A supplier visit landed on Tuesday at '
             'three, so we have moved.',
             'New slot: Wednesday from nine until half '
             'past nine, room two.',
             'The invitation is updated — please check '
             'your calendar.'],
      scaffold=['The subject with the new time', 'The '
                'why, in one line', 'The new slot, '
                'exact', 'The calendar sentence'],
      checklist=['the subject carried the new time',
                 'the why took one line, no more',
                 'the new slot was exact: day, stretch, '
                 'room',
                 'the calendar sentence closed it']),
 dict(title='The early warning', genre='pocket lines',
      rubric='Write the three-line Tuesday warning for a '
             'deadline in danger.',
      how='The fact, the reason in one line, and the '
          'options — help, trim, or move.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['the fact', 'the Friday deadline is in '
              'danger — I am telling you on Tuesday'],
             ['the reason', 'the data arrived two days '
              'late'],
             ['the options', 'with help I can make it; '
              'without, it ships Monday'],
             ['the rule under them', 'a deadline in '
              'danger is news — and news is only '
              'valuable fresh']],
            highlight=[3]),
      fig_cap='Three lines on Tuesday beat any apology on '
              'Friday.',
      model=['The Friday deadline is in danger — I am '
             'telling you now, on Tuesday.',
             'The data arrived two days late, so the '
             'last section is behind.',
             'With two hours of help I can make Friday; '
             'without, it ships Monday morning.'],
      scaffold=['The fact, with the day named', 'The '
                'reason, one line', 'The options, '
                'honest'],
      checklist=['the warning named its own day: '
                 'Tuesday',
                 'the reason took one line, no blame in '
                 'it',
                 'real options were offered',
                 'nothing waited for Friday']),
],

review_intro='Five activities, one for each skill. None of '
             'them repeats a task you have already done: '
             'the terms are the same, the sentences are '
             'new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The Monday reading, rebuilt',
   kind='order', rubric='Put the five steps of the Monday '
                        'reading in order.',
   how='Then say why the rocks come before the boats.',
   example='The deadlines: what is due by when.  —  1',
   bank=['rocks', 'fixed points', 'stretches', 'slots',
         'clashes'],
   bank_head='The five steps these lines belong to',
   pics=['cross', 'clock', 'form', 'balance'],
   pairs=[('The deadlines: what is due by when.', '1'),
          ('The meetings, at their times, on their '
           'days.', '2'),
          ('Who is away from when until when.', '3'),
          ('The free slots, named before the week eats '
           'them.', '4'),
          ('The clashes, solved on Monday.', '5')],
   fig=F.step_sequence('THE READING, IN ORDER',
     ['Deadlines.', 'Points.', 'Stretches.', 'Slots.',
      'Clashes.'],
     stop_points=[0],
     note='The marked step is the rocks — everything else '
          'steers around them.'),
   fig_cap='Five steps, once they are in the right '
           'order.'),
 dict(skill='listening', title='Four small things from '
                               '5.3',
   kind='choice', rubric='Listen to 5.3 once more and '
                         'circle a, b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The meeting was on   a) Monday   b) Friday   '
           'c) Wednesday.   Answer: a',
   bank=['the people', 'the lie', 'the stand-up', 'the '
         'moved item'],
   bank_head='The four small things to listen for',
   pics=['person', 'cross', 'clock', 'tick'],
   pairs=[('How many people sat in the meeting?   a) '
           'seven   b) eleven   c) twenty', 'b'),
          ('Nobody booked anything before   a) ten   b) '
           'noon   c) nine', 'b'),
          ('Who stood up at ten?   a) Carlos   b) Ingrid  '
           ' c) Ms Tanaka', 'c'),
          ('The moved item got minutes that were   a) '
           'tired   b) focused   c) lost', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'how many people lost mornings'],
      ['the rule', 'who stood up, and when'],
      ['the moral', 'what kind of minutes the item '
       'got']]),
   fig_cap='The same story, listened to for different '
           'things.'),
 dict(skill='speaking', title='The week of a classmate',
   rubric='Interview a partner and read their real week '
          'back to them, rocks first.',
   how='Five questions, then the reading: their deadlines '
       'with by, their fixed points with on and at, one '
       'stretch, one free slot. They correct any wrong '
       'time word.',
   model=[('You', 'What is due this week, and by '
           'when?'),
          ('Partner', 'An essay by Thursday.'),
          ('You', 'And your fixed points?'),
          ('Partner', 'Class on Tuesday at nine; work '
           'from five until nine.'),
          ('You', 'So: essay by Thursday; class on '
           'Tuesday at nine; work from five until '
           'nine — and Friday morning is your free '
           'slot.'),
          ('Partner', 'Read like a local.')],
   checklist=['the interview found rocks before boats',
              'the reading used by, on, at and '
              'from-until correctly',
              'the partner caught any swapped twin',
              'one free slot was found and named'],
   fig=F.conversation('READING A WEEK BACK',
     dict(name='You', role='interviewing, then reading',
          skin='4', hair='black', style='tied',
          tunic='teal'),
     dict(name='Your partner', role='owning the week',
          skin='3', hair='dark', style='short',
          tunic='sand'),
     [('L', 'What is due this week, and by when?'),
      ('R', 'An essay by Thursday.'),
      ('L', 'Essay by Thursday; class on Tuesday at '
            'nine.'),
      ('R', 'Correct — and Friday morning is '
            'free.')],
     note='Reading somebody’s week back to them is '
          'the test of every time word at once.'),
   fig_cap='The interview test: a week read back, rocks '
           'first, twins unswapped.'),
 dict(skill='writing', title='The three times of one '
                             'thing',
   rubric='Take one real task and write its three time '
          'sentences.',
   how='When you will work on it (from-until), when it is '
       'due (by), and when its meeting is (on, at).',
   model=['I will work on the report from two until four '
          'on Wednesday.',
          'It is due by Friday noon.',
          'We discuss it on Friday at two.'],
   scaffold=['The working stretch: from … until',
             'The deadline: by', 'The meeting: on … '
             'at'],
   checklist=['each sentence used its right word',
              'the stretch came before the deadline',
              'no twin was swapped',
              'all three could go straight into a '
              'calendar'],
   fig=F.mini_table('ONE TASK, THREE TIMES',
     ['Sentence', 'Its word'],
     [['the working stretch', 'from … until'],
      ['the deadline', 'by'],
      ['the meeting', 'on … at']],
     highlight=[1]),
   fig_cap='One task, three time sentences. The by line '
           'is the one that must never bend.'),
 dict(skill='reading', title='By or until?',
   kind='sort', rubric='Sort the sentences: write B where '
                       'by belongs and U where until '
                       'belongs.',
   columns=('B', 'U'),
   how='The test: one act, or a lasting thing? Then '
       'repair the trap sentence out loud.',
   example='Send the file ____ three.  —  B',
   bank=['one act', 'a lasting thing', 'the last safe '
         'moment', 'all the way to'],
   bank_head='What each sentence holds',
   pics=['send', 'form', 'clock', 'calendar'],
   pairs=[('Send the file ____ three.', 'B'),
          ('The room is ours ____ three.', 'U'),
          ('Give me your answer ____ Monday.', 'B'),
          ('The price holds ____ Friday.', 'U'),
          ('Finish the count ____ noon.', 'B'),
          ('I am in meetings ____ noon.', 'U')],
   fig=F.contrast('BY AND UNTIL',
     'BY', ['send it by three',
            'answer by Monday',
            'finish by noon'],
     'UNTIL', ['ours until three',
               'the price holds until Friday',
               'in meetings until noon'],
     'one act, deadlined', 'a lasting thing, ended'),
   fig_cap='Acts take by; lasting things take until. '
           'Sort them fast, every time.'),
],

fluency=dict(
  title='The week aloud, three times',
  rubric='Read the whole week out loud, with three '
         'different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same week every '
      'time. Nothing new goes in.',
  content=['The report is due by Thursday noon.',
           'The count must be done by Friday at five.',
           'The sales call is on Tuesday at ten.',
           'The big room is ours from nine until eleven '
           'on Wednesday.',
           'Ms Tanaka is away from Wednesday until '
           'Friday.',
           'Friday morning is still free — booked, out '
           'loud, for the count.'],
  words=['the calendar', 'the deadline', 'the meeting',
         'the slot', 'to move', 'to run over', 'to '
         'remind', 'to fit in'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can read a week aloud like a local: rocks '
        'before boats, every time a full time, by and '
        'until never swapped, and the free slot claimed '
        'before the week eats it.',
  ask='Which time word slipped first when you spoke '
      'faster — and what would the slip cost on a real '
      'Friday?',
  icons=['calendar', 'clock', 'cross', 'tick']),

cases_intro='Three short cases from real calendars. Each '
            'one can be answered in more than one way. '
            'Work in threes. Say what you would do, and '
            'give a reason every time. The words you need '
            'are under each case.',
cases=[
 dict(tier='B', title='The meeting you must leave at '
                      'ten',
  situation=['The Wednesday meeting is booked from nine '
             'until ten. At ten you have a supplier '
             'call — booked first, confirmed twice. At '
             'five to ten, the meeting is deep in a '
             'topic, and nobody is standing up.',
             'The hard until exists in this office — '
             'but today, you are the one who has to '
             'use it.'],
  who=['Priya Nair'],
  facts=['Your ten o’clock is a promise to an '
         'outside caller.',
         'Leaving a meeting is allowed; disappearing from one is not.',
         'The exit works best announced at the start, '
         'not performed at the end.',
         'One quiet sentence beats a long apology.'],
  question='How do you leave at ten — cleanly?',
  questions=['What does naming it at nine buy you at ten?',
             'What is the quiet exit sentence?',
             'What do you do about the part you will '
             'miss?'],
  words=['the meeting', 'the slot', 'to run over', 'to '
         'remind'],
  language=[('At nine', ['A word before we start: I have a hard stop at ten — a supplier call.',
                         'Then nobody is surprised at '
                         'five to.']),
            ('At ten', ['That is my ten o’clock — '
                        'I will catch the rest from '
                        'the notes.',
                        'Said once, standing up, '
                        'warmly.'])],
  how='In threes. Five minutes. The meeting is still '
      'deep in its topic at ten; the exit must not '
      'become a speech.',
  point='You can leave a running meeting cleanly. Name the hard stop at the start; stand up on time with one warm sentence; collect the rest from the notes. That is the hard until, used by one person, politely.',
  ask='Say the nine o’clock warning and the ten o’clock sentence.',
  note='Nobody in the meeting is doing anything wrong. '
       'The case is about using a good rule alone, '
       'before the office has made it a habit.',
  icons=['clock', 'door', 'speech', 'tick']),
 dict(tier='C', title='The deadline you will miss',
  situation=['It is Tuesday. The Friday report needs '
             'data that arrived two days late. You have done the numbers twice: even with good days, it will not be ready by Friday noon.',
             'Nobody else knows yet. Friday is three '
             'days away, and the knowledge is '
             'yours alone.'],
  who=['Priya Nair', 'Omar Haddad'],
  facts=['The slip is real and not your doing.',
         'Tuesday has options in it; Friday has '
         'none.',
         'The warning is information, not a '
         'sorry speech.',
         'Options make a warning useful: help, trim, '
         'or move.'],
  question='What do you do with the knowledge — today?',
  questions=['What does each silent day cost?',
             'What makes the warning sound like news, '
             'not failure?',
             'Which of help, trim or move fits this '
             'case best?'],
  words=['the deadline', 'to remind', 'to fit in', 'the '
         'calendar'],
  language=[('The Tuesday warning', ['The Friday '
                                     'deadline is in '
                                     'danger — I am '
                                     'telling you now, '
                                     'on Tuesday.',
                                     'The data came two '
                                     'days late; the '
                                     'last section is '
                                     'behind.']),
            ('The options', ['With two hours of help I '
                             'can make Friday.',
                             'Or it ships complete on '
                             'Monday morning — your '
                             'call.'])],
  how='In threes. Five minutes. Omar is busy but fair; '
      'the warning must land as news with options, not '
      'as an apology.',
  point='You can turn a slipping deadline into Tuesday '
        'news: the fact with its day, the reason in one '
        'line, and real options — help, trim, or move — '
        'while all three still exist.',
  ask='Say the whole Tuesday warning: fact, reason, '
      'options, in three breaths.',
  note='This is reading 2, lived. The work is the same '
       'size either way; the day of the telling is the '
       'whole difference.',
  icons=['cross', 'clock', 'speech', 'tick']),
 dict(tier='C', title='The two yeses',
  situation=['Monday, in two happy conversations an '
             'hour apart, you said yes twice: to '
             'Ingrid, for the Thursday stock count, and '
             'to Omar, for a Thursday supplier visit. '
             'Tonight, writing them into the calendar, '
             'you watch the two yeses land on the same '
             'slot.',
             'Both were real promises. Only one can '
             'happen.'],
  who=['Priya Nair'],
  facts=['The clash is yours — no one else made it.',
         'The calendar found it; hiding it from the '
         'calendar is how it got made.',
         'Each yes-holder should hear it from you, early.',
         'One keeps the slot; one gets a true '
         'alternative, not an excuse.'],
  question='Who do you tell, what, and in which order?',
  questions=['Why tell both, when moving one would '
             'do?',
             'Which yes keeps the slot, and by what '
             'reasoning?',
             'What does the apology sound like — once, '
             'and not again?'],
  words=['the clash', 'the slot', 'to move', 'to fit '
         'in'],
  language=[('Owning it', ['I made a clash: I said yes '
                           'twice for Thursday '
                           'morning.',
                           'My mistake, caught '
                           'tonight, told '
                           'tomorrow at nine.']),
            ('The repair', ['The supplier visit keeps '
                            'the slot — outside '
                            'promise first.',
                            'Ingrid, can the count '
                            'move to Friday morning? '
                            'The slot is free and I '
                            'am fresh.'])],
  how='In threes. Five minutes. Both yes-holders are '
      'reasonable; the repair must cost each of them '
      'as little as possible.',
  point='You can mend a double yes like a '
        'professional: own it in one line, apply a '
        'reasoned rule — outside promises first — and '
        'bring the moved person a true alternative in '
        'the same breath as the apology.',
  ask='Say the owning line, the rule you applied, and '
      'the alternative — in that order.',
  note='The calendar did not cause the clash; it '
       'caught it. The case’s quiet lesson: '
       'yeses go in the calendar the hour they are '
       'spoken.',
  icons=['balance', 'calendar', 'speech', 'tick']),
],

end_fig_title='THE WEEK, IN ONE PICTURE',
end_fig_steps=['The four words: at the clock, on the day, '
               'from-until the stretch, by the '
               'deadline.',
               'The twins, never swapped: by means no '
               'later than; until means all the way '
               'to.',
               'The Monday reading: rocks before boats — '
               'deadlines, points, stretches, slots, '
               'clashes.',
               'The hard until: the slot owns the '
               'meeting, and eleven mornings stay '
               'whole.',
               'The clean move: why, proposal, exact '
               'stretch, and the calendar sentence.',
               'The rule under it all: a deadline in '
               'danger is news — say it on Tuesday.'],
end_fig_note='Six lines. If you only remember one, '
             'remember the twins: send it by three; ours '
             'until three. Swap them and Friday goes '
             'wrong twice.',
end_fig_cap='The whole of Unit 4 on one page.',

p1_recap=['You have met the four time words and the '
          'Monday reading that uses them all.',
          'You have met the idea under it all: a shared '
          'calendar is a pile of promises.'],
p1_ask='Which of the three warm-up questions was hardest '
       'to answer in English?',
p1_icons=['calendar', 'clock', 'cross', 'tick'],
p2_recap=['Eight terms you can now use: the calendar, '
          'the deadline, the meeting, the slot, to '
          'move, to run over, to remind, to fit in.',
          'Ten sentences that read a week, move a '
          'meeting, and keep a deadline honest.'],
p2_ask='Which three of the eight terms does your own '
       'week need most?',
p3_recap=['You have gone from knowing a term when you '
          'see it to using it yourself.',
          'Every term in this part comes back in the '
          'listening, so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at '
       'the page.',
p4_recap=['At the clock, on the day, from-until the '
          'stretch, by the deadline.',
          'The twins: by deadlines an act; until ends a '
          'lasting thing.'],
p4_ask='Place three real things from your week with at, '
       'on and by — out loud.',
p10_recap=['You can read a week aloud, rocks before '
           'boats, and claim its free slots.',
           'You can write the week, the move email, and '
           'the Tuesday warning.',
           'Unit 5 opens the desk itself — the tools '
           'this calendar’s work is done with.'],
p10_ask='Read your real week to the person next to you, '
        'deadlines first, with no twin swapped.',
)

for _i, _pt in enumerate([
    'You now know the Monday reading: five minutes that '
    'save fifty questions.',
    'You now know the twins apart: by deadlines an act; '
    'until ends a lasting thing.',
    'You now know what a hard until buys: eleven '
    'mornings, at the price of one sentence.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What is the order of the '\
                           'Monday reading, and why '\
                           'rocks first?'
U['listening'][1]['ask'] = 'Say the broken sentence — '\
                           'and its repair.'
U['listening'][2]['ask'] = 'What were the two rules, and '\
                           'whose mornings came back?'

for _i, _pt in enumerate([
    'You can read a week aloud, rocks before boats.',
    'You can give any time sentence its true reading — '
    'and repair the trap.',
    'You can move a meeting cleanly, ending with the '
    'calendar sentence.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A calendar is a pile of promises; its habits keep them.',
    'A deadline in danger is news, and news is only '
    'valuable fresh.',
    'Clock cultures differ honestly; the written time '
    'is the shared country.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The written week replaces fifty questions.',
    'The move email makes the move real.',
    'The Tuesday warning beats any Friday apology.']):
    U['writing'][_i]['point'] = _pt
