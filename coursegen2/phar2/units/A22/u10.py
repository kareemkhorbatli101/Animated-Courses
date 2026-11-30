# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=10,
level='A2.2',
allow=['overnight', 'summary', 'total'],
title='The Week in One Page',
strap='CEFR A2.2  ·  Grammar: summing up the week — first, then, '
      'finally, and the total in one line  ·  A whole week, said short '
      'and true',
threads={'domain': ['the summary', 'the week', 'the total'],
         'function': ['putting it in order', 'adding it up', 'keeping '
                      'only the main point']},
can_do=['sum up a week in a few true sentences',
        'use first, then, after that, finally to order a summary',
        'give the total of the week in one line',
        'keep the main point and leave the small things out',
        'see a summary as a help to the next reader, not extra work'],
recycles='The whole book. Unit 8’s complaints, Unit 9’s near misses, and '
         'every record in between, pulled into one page.',
prepares='Book 3, where the week in one page becomes the handover on a '
         'hospital ward.',

warm=['A whole week happened. Now it must fit on one page. What do you '
      'keep, and what do you leave out?',
      'Think of your own week. Say it in three sentences. What did you '
      'have to drop?',
      'A good summary is short but still true. Why is that harder than '
      'being long?'],
warm_fig=F.mini_table('A WEEK, IN ONE PAGE',
    ['Line', 'What it holds'],
    [['the total', 'the numbers, added up'],
     ['the main point', 'the one thing that mattered most'],
     ['the near miss', 'what was caught, and the fix'],
     ['the complaint', 'what was put right'],
     ['next week', 'the one thing to carry forward']],
    highlight=[1]),
warm_fig_cap='Five lines. A whole week, said short enough to read in a '
             'minute and true enough to use.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE SUMMARY',
    [('the summary','pen'),('the week','calendar'),
     ('the total','counttriangle'),('to sum up','tick'),
     ('to list','form')], cols=5,
    note='Five words. You will sum up a whole week with them by the end '
         'of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five lines of a week in one page: the '
             'total, the main point, the near miss, the complaint, and '
             'next week.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 10',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the summary', pos='noun', thread='domain',
      definition='the short report of the whole week',
      example='The summary fits a week onto one page.',
      collocation='a short summary  ·  the weekly summary', recycle=[10]),
 dict(term='the week', pos='noun', thread='domain',
      definition='the seven days the summary covers',
      example='The week had one near miss and two complaints.',
      collocation='a busy week  ·  the past week', recycle=[10]),
 dict(term='the total', pos='noun', thread='domain',
      definition='the numbers of the week, added up',
      example='The total was forty orders, all filled.',
      collocation='the weekly total  ·  the total count', recycle=[10]),
 dict(term='the main point', pos='noun', thread='domain',
      definition='the one thing that mattered most',
      example='The main point was the fridge, fixed on Tuesday.',
      collocation='the main point  ·  miss the point', recycle=[10]),
 dict(term='to sum up', pos='verb', thread='function',
      definition='to say the whole week shortly',
      example='To sum up: a busy week, with one lesson learned.',
      collocation='to sum up  ·  sum it up in a line', recycle=[10]),
 dict(term='to add up', pos='verb', thread='function',
      definition='to put the numbers together',
      example='Add up the orders, and the week makes sense.',
      collocation='add up the numbers  ·  it adds up', recycle=[10]),
 dict(term='to list', pos='verb', thread='function',
      definition='to write things one under another',
      example='List the three fixes, newest first.',
      collocation='list the fixes  ·  a short list', recycle=[10]),
 dict(term='to leave out', pos='verb', thread='function',
      definition='to not include the small things',
      example='Leave out the quiet days; keep the one that mattered.',
      collocation='leave it out  ·  what to leave out', recycle=[10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the highlight', definition='the best or most important '
      'thing in the week',
      example='The highlight was the catch that saved a wrong box.'),
 dict(term='the lowlight', definition='the worst thing, kept so it is '
      'not repeated',
      example='The lowlight was the late van, now fixed.'),
 dict(term='the headline', definition='the week in a few words, at the '
      'top',
      example='The headline: forty orders, one near miss, no harm.'),
 dict(term='the figure', definition='a single number in the summary',
      example='The key figure this week was zero: no wrong box out.'),
 dict(term='the trend', definition='the way a number is moving, week '
      'to week',
      example='The trend is down: fewer complaints each week.'),
 dict(term='to carry forward', definition='to take one thing into '
      'next week',
      example='Carry forward the shelf fix; it is not finished.'),
 dict(term='to round up', definition='to make a number a little '
      'bigger, for a quick total',
      example='Round up to forty; the exact count is in the book.'),
 dict(term='at a glance', definition='seen and understood in one '
      'quick look',
      example='A good summary is read at a glance.'),
 dict(term='the takeaway', definition='the one thing to remember and '
      'use',
      example='The takeaway: move the look-alike boxes apart.'),
 dict(term='in all', definition='counting everything together',
      example='In all, forty orders and not one wrong box.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They sum up a whole week in order, with '
               'the total and the one point that matters.',
phrases=[
 ('Starting the summary',
  ['First, the total: forty orders, all filled.',
   'To sum up the week in one line: busy, but safe.']),
 ('Giving the order of events',
  ['Then the near miss: a look-alike, caught and written down.',
   'After that, the complaint: a late bag, put right by four.']),
 ('Keeping only the main point',
  ['The main point was the fridge, fixed on Tuesday.',
   'Leave out the quiet days; keep the one that mattered.']),
 ('Ending, and looking forward',
  ['Finally, one thing for next week: move the two boxes apart.',
   'In all, a good week — short to read, and true.']),
],
phrase_note='Linkers carry the order: first, then, after that, finally. '
            'The total goes in one line. Keep the main point; leave the '
            'small things out.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the week-in-one-page table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the summary', 'the short report of the whole week'),
         ('the total', 'the numbers of the week, added up'),
         ('the main point', 'the one thing that mattered most'),
         ('to sum up', 'to say the whole week shortly'),
         ('to list', 'to write things one under another'),
         ('to leave out', 'to not include the small things')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The summary fits a week onto one page.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ fits a week onto one page.', 'summary'),
             ('The ____________ had one near miss and two '
              'complaints.', 'week'),
             ('The ____________ was forty orders, all filled.', 'total'),
             ('The ____________ was the fridge, fixed on Tuesday.', 'main point'),
             ('To ____________: a busy week, with one lesson '
              'learned.', 'sum up'),
             ('____________ the orders, and the week makes sense.', 'Add up'),
             ('____________ the three fixes, newest first.', 'List'),
             ('____________ the quiet days; keep the one that '
              'mattered.', 'Leave out')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='to sum up / to add up / to list / the total  —  the '
              'total is a thing, not something you do',
      bank=['something you do', 'a part of the summary', 'a number '
            'thing', 'a thing to carry forward'],
      bank_head='The four groups these words fall into',
      pics=['tick', 'pen', 'counttriangle', 'send'],
      pairs=[('to sum up / to add up / to list / the total', 'the total'),
             ('the summary / the main point / the week / to leave '
              'out', 'to leave out'),
             ('the total / the figure / the count / to list', 'to list'),
             ('the highlight / the lowlight / the headline / to add '
              'up', 'to add up'),
             ('sum up / list / leave out / the takeaway', 'the takeaway')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='a short summary',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('a short ____________', 'summary'),
             ('the weekly ____________', 'total'),
             ('sum it up in a ____________', 'line'),
             ('leave it ____________', 'out'),
             ('the main ____________', 'point'),
             ('read at a ____________', 'glance')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Start the summary.  (First, the total: forty orders, '
              'all filled.)',
      how='Use the sentences from the preview page. Then sum up your '
          'own week in three lines.',
      pairs=[('Start the summary.',
              'First, the total: forty orders, all filled.'),
             ('Give the order of events.',
              'Then the near miss, caught and written down.'),
             ('Keep the main point.',
              'The main point was the fridge, fixed on Tuesday.'),
             ('Say what to leave out.',
              'Leave out the quiet days; keep the one that '
              'mattered.'),
             ('End and look forward.',
              'Finally, one thing for next week.'),
             ('Give the total in a line.',
              'In all, forty orders and not one wrong box.')]),
],

g_point='summing up the week: first, then, finally, and the total in '
        'one line',
g_source='the ordered summary sentences on the preview page',
g_rule=['A summary puts the week in order: first, then, after that, '
        'finally.',
        'The order words sit at the front, with a pause: First, the total. Then the near miss.',
        'The total goes in one short line: in all, forty orders, none '
        'wrong.',
        'Keep the main point; leave the small things out. A summary is '
        'short on purpose.',
        'End by looking forward: finally, one thing to carry into next '
        'week.'],
g_mnemonic_title='FOUR MOVES OF A SUMMARY',
g_mnemonic=[('first, then, finally', 'the order of the week',
             'First, the total. Then the catch.', 'counttriangle'),
            ('in all, the total', 'the numbers, in one line',
             'In all, forty orders, none wrong.', 'counttriangle'),
            ('the main point', 'keep one, drop the rest',
             'The main point was the fridge.', 'tick'),
            ('next week', 'the one thing to carry',
             'Finally, move the two boxes apart.', 'send')],
g_mnemonic_cap='Order, the total, the main point, and the one thing for '
               'next week: four moves make any summary.',
g_mnemonic_note='If you only learn one thing, learn to leave out: a '
                'summary is made as much by what you drop as by what you '
                'keep.',
g_fig=('TWO WAYS TO SUM UP A WEEK', 'NO SHAPE',
       ['A lot happened.', 'Monday was quiet, I think.',
        'Something about a fridge.', 'Anyway, a normal week.'],
       'WITH THE FOUR MOVES',
       ['First, the total: forty orders, all filled.',
        'Then the near miss, caught and written down.',
        'The main point was the fridge, fixed Tuesday.',
        'Finally, move the two boxes apart next week.'],
       'a week nobody can use',
       'a week read in a minute, and used'),
g_fig_cap='The left column is a week that leaves no trace. The right '
          'column is a week someone can read and use.',
g_tasks=[
 dict(kind='gap', rubric='Write the order word that fits: first, then, '
                         'after that, or finally.',
      example='____________, the total: forty orders. (the opening '
              'line)  →  First',
      pairs=[('____________, the total: forty orders, all filled.', 'First'),
             ('____________ the near miss, caught and written down.', 'Then'),
             ('____________ that, the complaint, put right by four.', 'After'),
             ('____________, one thing to carry into next week.', 'Finally'),
             ('____________, the main point: the fridge, fixed '
              'Tuesday.', 'Then'),
             ('____________ the quiet days, nothing to report.', 'After')]),
 dict(kind='short', rubric='Turn the long note into one summary line.',
      example='We filled forty orders and none were wrong.  →  In all, '
              'forty orders, none wrong.',
      pairs=[('We filled forty orders and none were wrong.',
              'In all, forty orders, none wrong.'),
             ('There was one near miss and we caught it in time.',
              'One near miss, caught in time.'),
             ('A bag was late but we put it right by four o’clock.',
              'One late bag, put right by four.'),
             ('The fridge went off and we fixed it on Tuesday.',
              'The fridge, fixed Tuesday.'),
             ('We must move the two look-alike boxes apart.',
              'Next week: move the two boxes apart.'),
             ('Nothing else went wrong all week.',
              'Otherwise, a quiet week.')]),
 dict(kind='short', rubric='Answer from the week-in-one-page table at '
                           'the start of this unit.',
      example='What goes in the first line?  (the total, added up)',
      pairs=[('What goes in the first line?', 'the total, added up'),
             ('What is the main point?', 'the one thing that mattered '
              'most'),
             ('What do you do with the near miss?', 'give what was '
              'caught, and the fix'),
             ('What do you do with the complaint?', 'give what was put '
              'right'),
             ('What goes in the last line?', 'the one thing to carry '
              'forward'),
             ('What makes a summary hard?', 'keeping it short but '
              'still true')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='In all, forty order, none wrong.  →  orders',
      pairs=[('In all, forty order, none wrong.', 'orders'),
             ('First, then total: forty orders.', 'the'),
             ('Finally, one thing to carry in next week.', 'into'),
             ('Leave out the quiet day; keep the one that mattered.', 'days'),
             ('The main point were the fridge.', 'was'),
             ('Finally, one think for next week.', 'thing')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the task '
             'after. The transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='The Friday summary', genre='debrief dialogue',
      what='Samir and Rosa summing up the week in one page on a '
           'Friday afternoon',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Friday. Let us sum up the week in one '
                        'page.'),
                  ('R', 'Where do we start?'),
                  ('L', 'The total first. Forty orders, all '
                        'filled.'),
                  ('R', 'Then the near miss?'),
                  ('L', 'Then the near miss. Caught, written, '
                        'fixed.'),
                  ('R', 'And the one thing for next week.')],
      conv_note='Six turns: the total, the near miss, and the one '
                'thing to carry forward.',
      conv_cap='A week, summed up on a Friday, line by line.',
      fig=F.step_sequence('THE SUMMARY, MOVE BY MOVE',
            ['The total: forty orders, all filled.',
             'The near miss: caught and written down.',
             'The complaint: a late bag, put right.',
             'The main point: the fridge, fixed Tuesday.',
             'Next week: move the two boxes apart.'],
            note='Five moves. Listen for the one line they carry '
                 'into next week.'),
      fig_cap='The shape of the Friday summary, before you hear '
              'it.',
      script=[('Samir', 'It is Friday. Time for the week in one '
               'page.'),
              ('Rosa', 'I never know where to start.'),
              ('Samir', 'Always the total. Give me the numbers.'),
              ('Rosa', 'Forty orders this week. All filled.'),
              ('Samir', 'Good. One line: in all, forty, none '
               'wrong.'),
              ('Rosa', 'That is the whole total in six words.'),
              ('Samir', 'That is the point. Short, and true.'),
              ('Rosa', 'Next, the near miss?'),
              ('Samir', 'Next the near miss. In one line.'),
              ('Rosa', 'A look-alike box. Caught, written, '
               'fixed.'),
              ('Samir', 'Perfect. Now the complaint.'),
              ('Rosa', 'A late bag. Put right by four.'),
              ('Samir', 'And the main point of the week?'),
              ('Rosa', 'The fridge. It went off; fixed '
               'Tuesday.'),
              ('Samir', 'One main point. The rest we leave '
               'out.'),
              ('Rosa', 'What about the quiet days?'),
              ('Samir', 'Leave them out. They are not the '
               'story.'),
              ('Rosa', 'So the page is nearly full.'),
              ('Samir', 'One line left. The most important '
               'one.'),
              ('Rosa', 'Next week: move the two boxes apart.'),
              ('Samir', 'That is the one we carry forward.'),
              ('Rosa', 'A whole week, on one page.'),
              ('Samir', 'The headline sits right at the top.'),
              ('Rosa', 'And the total goes just under it.'),
              ('Samir', 'Then the near miss, the point, next '
               'week.'),
              ('Rosa', 'Four lines, and the week is told.'),
              ('Samir', 'Read in a minute. Acted on in two.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose where a summary '
                 'starts.',
          how='Think of the warm-up. Decide, then listen.',
          example='A summary starts with   a) the quiet days   b) '
                  'the total   c) the weather.   Answer: b',
          bank=['the total', 'the near miss', 'the main point',
                'next week'],
          bank_head='The four parts of the summary',
          pics=['counttriangle', 'cross', 'tick', 'send'],
          pairs=[('The summary starts with   a) the total   b) the '
                  'quiet days   c) the weather', 'a'),
                 ('The quiet days are   a) the main story   b) left '
                  'out   c) the total', 'b'),
                 ('The last line is   a) the total   b) the one '
                  'thing for next week   c) the weather', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='It is Friday. Time for the week in one '
                       'page.',
               pairs=[('Always the ____________. Give me the '
                       'numbers.', 'total'),
                      ('In all, forty, none ____________.', 'wrong'),
                      ('A look-alike box. Caught, written, '
                       '____________.', 'fixed'),
                      ('One main point. The rest we leave '
                       '____________.', 'out'),
                      ('Next week: move the two boxes '
                       '____________.', 'apart'),
                      ('Read in a minute. ____________ on in '
                       'two.', 'Acted')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Where does the summary start?  (the total)',
               pairs=[('Where does the summary start?', 'the total'),
                      ('How long is the total line?', 'one line — in '
                       'all, forty, none wrong'),
                      ('What happens to the quiet days?', 'they are '
                       'left out'),
                      ('What was the main point?', 'the fridge, '
                       'fixed Tuesday'),
                      ('What is carried into next week?', 'move the '
                       'two boxes apart')])),
 dict(title='Why one page, and not ten', genre='explaining '
            'dialogue',
      what='Grace showing Tarek why the week is summed to one page, '
           'not written out in full',
      speakers=['Grace Mensah', 'Tarek Aziz'],
      conv_lines=[('L', 'The week could fill ten pages. We use '
                        'one.'),
                  ('R', 'Why only one?'),
                  ('L', 'Because ten pages are never read.'),
                  ('R', 'And one page is?'),
                  ('L', 'One page is read every Monday, by '
                        'everyone.'),
                  ('R', 'So short is what makes it useful.')],
      conv_cap='The one-page rule, explained as the thing that gets '
               'a summary read.',
      fig=F.mini_table('TEN PAGES AGAINST ONE',
            ['Ten pages', 'One page'],
            [['holds everything', 'holds the main point'],
             ['never read', 'read every Monday'],
             ['no one uses it', 'the team uses it'],
             ['a record', 'a tool'],
             ['the writer feels safe', 'the reader is served']],
            highlight=[1]),
      fig_cap='Ten pages and one page. Only the short one is '
              'actually read, and only what is read can help.',
      script=[('Grace', 'This week could fill ten pages. We '
               'use one.'),
              ('Tarek', 'Ten pages would hold more.'),
              ('Grace', 'More, yes. But ten pages are never '
               'read.'),
              ('Tarek', 'Never?'),
              ('Grace', 'Be honest. Would you read ten pages '
               'each Monday?'),
              ('Tarek', 'Probably not. One page, I would.'),
              ('Grace', 'Everyone would. That is the whole '
               'point.'),
              ('Tarek', 'So the short one gets read.'),
              ('Grace', 'And only what is read can help '
               'everyone.'),
              ('Tarek', 'But you drop so much to fit one '
               'page.'),
              ('Grace', 'We drop the small things. We keep '
               'the main point.'),
              ('Tarek', 'How do you know what is small?'),
              ('Grace', 'Ask one question. Will next week '
               'need it?'),
              ('Tarek', 'And if the answer is no?'),
              ('Grace', 'Then leave it out. It is a record, '
               'not a story.'),
              ('Tarek', 'So the hard work is choosing.'),
              ('Grace', 'Choosing is the work. Writing is '
               'easy.'),
              ('Tarek', 'Ten pages is the lazy way.'),
              ('Grace', 'Ten pages hides the point. One page '
               'shows it.'),
              ('Tarek', 'The reader is served by the short '
               'one.'),
              ('Grace', 'A record sits in a drawer, unread.'),
              ('Tarek', 'A tool is picked up and used.'),
              ('Grace', 'The one page is the tool.'),
              ('Tarek', 'So short is not lazy. It is kind.'),
              ('Grace', 'Always write for the reader, not '
               'yourself.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose why one page beats '
                 'ten.',
          how='Use the ten-against-one table. Decide, then '
              'listen.',
          example='One page beats ten because   a) it holds more   '
                  'b) it is read   c) it is pretty.   Answer: b',
          bank=['ten pages', 'one page', 'the main point', 'the '
                'reader'],
          bank_head='The four ideas of the talk',
          pics=['book', 'pen', 'tick', 'person'],
          pairs=[('Ten pages are   a) always read   b) never read   '
                  'c) read on Monday', 'b'),
                 ('You keep the   a) small things   b) main point   '
                  'c) quiet days', 'b'),
                 ('You write for   a) yourself   b) the reader   c) '
                  'no one', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='This week could fill ten pages. We use '
                       'one.',
               pairs=[('But ten pages are never '
                       '____________.', 'read'),
                      ('And only what is read can '
                       '____________ everyone.', 'help'),
                      ('We drop the small things. We keep the '
                       'main ____________.', 'point'),
                      ('Ask one question. Will next week '
                       '____________ it?', 'need'),
                      ('____________ is the work. Writing is '
                       'easy.', 'Choosing'),
                      ('Always write for the ____________, not '
                       'yourself.', 'reader')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why only one page?  (ten pages are never '
                       'read)',
               pairs=[('Why only one page?', 'ten pages are never '
                       'read'),
                      ('What can help everyone?', 'only what is '
                       'read'),
                      ('What do you keep?', 'the main point'),
                      ('What question decides what to keep?', 'will '
                       'next week need it?'),
                      ('Who do you write for?', 'the reader, not '
                       'yourself')])),
 dict(title='The summary that changed a shelf', genre='told '
            'experience',
      what='Samir telling how one line in a weekly summary moved a '
           'whole shelf for good',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'One summary line changed a shelf for '
                        'good.'),
                  ('R', 'One line?'),
                  ('L', 'Next week: move the look-alike boxes '
                        'apart.'),
                  ('R', 'And someone did?'),
                  ('L', 'Monday morning, someone read it and '
                        'moved them.'),
                  ('R', 'Because it was on the one page.')],
      conv_cap='One carried-forward line, read on Monday, and used '
               'on.',
      fig=F.contrast('TWO SUMMARIES, ONE NEAR MISS',
            'THE LONG REPORT', ['The near miss was on page '
                                'seven.',
                                'No one read to page seven.',
                                'The shelf stayed the same.',
                                'A month later, it happened '
                                'again.'],
            'THE ONE-PAGE SUMMARY', ['The near miss was the last '
                                     'line.',
                                     'Everyone read the last '
                                     'line.',
                                     'Monday, the shelf '
                                     'changed.',
                                     'It never happened again.'],
            'the point was buried', 'the point was carried'),
      fig_cap='Same near miss, two summaries. The one-page version '
              'put the fix where it would be read.',
      script=[('Rosa', 'You said one summary line changed a '
               'shelf.'),
              ('Samir', 'It did. Months ago, a near miss.'),
              ('Rosa', 'A look-alike, like mine.'),
              ('Samir', 'Exactly like yours. We wrote it '
               'up.'),
              ('Rosa', 'In the long report?'),
              ('Samir', 'In the long report. Page seven.'),
              ('Rosa', 'And nobody read page seven.'),
              ('Samir', 'Nobody. The shelf stayed the '
               'same.'),
              ('Rosa', 'So it happened again.'),
              ('Samir', 'A month later. Same two boxes.'),
              ('Rosa', 'That is when the summary changed.'),
              ('Samir', 'Yes. We put the fix on the one '
               'page.'),
              ('Rosa', 'As the last line.'),
              ('Samir', 'The carry-forward line. Move the '
               'boxes apart.'),
              ('Rosa', 'And Monday, someone read it.'),
              ('Samir', 'Read it, and moved them. That '
               'morning.'),
              ('Rosa', 'From one line on one page.'),
              ('Samir', 'Because the page is short, it gets '
               'read.'),
              ('Rosa', 'And because it is read, it works.'),
              ('Samir', 'A long report hides the fix. One '
               'page carries it.'),
              ('Rosa', 'The fix waited a month in the long '
               'report.'),
              ('Samir', 'A month, while the problem sat there.'),
              ('Rosa', 'And no one read that far.'),
              ('Samir', 'On the one page, it waited a '
               'weekend.'),
              ('Rosa', 'And the shelf has stayed safe since.'),
              ('Samir', 'One line, in the right place.'),
              ('Rosa', 'So my summary this week—'),
              ('Samir', 'Put the main thing where Monday will '
               'see it.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose why the one-page '
                 'summary worked.',
          how='Look at the two-summaries figure. Decide, then '
              'listen.',
          example='The one-page summary worked because   a) it was '
                  'long   b) it was read   c) it was quiet.   '
                  'Answer: b',
          bank=['the long report', 'the one page', 'the last line',
                'Monday'],
          bank_head='The four turns of the story',
          pics=['book', 'pen', 'tick', 'calendar'],
          pairs=[('The near miss in the long report was on   a) '
                  'page one   b) page seven   c) the cover', 'b'),
                 ('The fix on the one page was the   a) first line   '
                  'b) last line   c) title', 'b'),
                 ('The shelf changed on   a) Friday   b) Monday   c) '
                  'never', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='One summary line changed a shelf.',
               pairs=[('In the long report. Page '
                       '____________.', 'seven'),
                      ('Nobody. The shelf stayed the '
                       '____________.', 'same'),
                      ('We put the fix on the one '
                       '____________.', 'page'),
                      ('The carry-forward line. Move the boxes '
                       '____________.', 'apart'),
                      ('Because the page is short, it gets '
                       '____________.', 'read'),
                      ('One page ____________ it.', 'carries')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why was the near miss not fixed the first '
                       'time?  (it was on page seven, unread)',
               pairs=[('Why was it not fixed the first time?',
                       'it was on page seven, and no one read that '
                       'far'),
                      ('What happened a month later?', 'the same '
                       'near miss, the same two boxes'),
                      ('Where did the fix go the second time?', 'on '
                       'the one page, as the last line'),
                      ('When was the shelf changed?', 'Monday '
                       'morning, when someone read it'),
                      ('Why does one page work?', 'it is short, so '
                       'it gets read')])),
],

speaking=[
 dict(title='The week, summed up', genre='scripted model',
      rubric='Sum up a week in four moves: the total, the near miss, '
             'the main point, and the one thing for next week.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and, in your own words, sum up a week of your own.',
      model=[('You', 'First, the total: forty orders, all '
              'filled.'),
             ('You', 'Then the near miss, caught and written '
              'down.'),
             ('You', 'After that, the complaint, put right by '
              'four.'),
             ('You', 'The main point was the fridge, fixed '
              'Tuesday.'),
             ('You', 'Finally, next week: move the two boxes '
              'apart.'),
             ('You', 'In all, a good week — short, and true.')],
      conv=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'First the total: forty orders, all '
                        'filled.'),
                  ('R', 'And the near miss?'),
                  ('L', 'Caught and written down. Then the main '
                        'point.'),
                  ('R', 'Finally, the one thing for next week.')],
      frame=[['Change this', 'To this'],
             ['forty orders', 'your own total'],
             ['the near miss', 'what you caught this week'],
             ['the fridge', 'your own main point'],
             ['move the two boxes', 'your one thing for next week']],
      fig=F.phrase_box('THE SUMMARY, IN FOUR MOVES', [
          ('The total', ['First, the total: forty orders, all '
                         'filled.']),
          ('The near miss', ['Then the near miss, caught and '
                             'written down.']),
          ('The main point', ['The main point was the fridge, '
                              'fixed Tuesday.']),
          ('Next week', ['Finally, move the two boxes apart.'])]),
      fig_cap='A whole week in four spoken moves, ending on next '
              'week.',
      checklist=['the total came first, in one line',
                 'order words carried the order',
                 'only the main point was kept',
                 'it ended with one thing for next week']),
 dict(title='Too long, made short', genre='register shift',
      rubric='A colleague gives you a long, long report of the '
             'week. Cut it to four short lines.',
      how='Your partner talks for a minute about the week. You give '
          'it back in four lines. Then swap.',
      model=[('Colleague', 'So, um, a lot happened, Monday was '
              'quiet, then—'),
             ('You', 'First, the total: forty orders, all '
              'filled.'),
             ('You', 'Then the one near miss, caught in time.'),
             ('You', 'The main point: the fridge, fixed '
              'Tuesday.'),
             ('You', 'Finally, next week: move the two boxes '
              'apart.')],
      frame=[['Change this', 'To this'],
             ['a lot happened', 'the total, in one line'],
             ['Monday was quiet', 'leave the quiet days out'],
             ['um, then, so', 'first, then, finally'],
             ['no ending', 'one thing for next week']],
      fig=F.contrast('LONG AND RAMBLING, OR SHORT AND TRUE',
            'THE RAMBLE', ['A lot happened this week.',
                           'Monday was quiet, I think.',
                           'Something with a fridge.',
                           'Anyway, a normal week.'],
            'THE SUMMARY', ['In all, forty orders, none wrong.',
                            'One near miss, caught in time.',
                            'The fridge, fixed Tuesday.',
                            'Next week: move the two boxes.'],
            'nothing to use', 'a week you can use'),
      fig_cap='The long talk leaves no trace. The summary leaves four '
              'lines everyone can use.',
      checklist=['the long talk became four short lines',
                 'the quiet days were left out',
                 'order words replaced the filler words',
                 'it ended with next week’s one thing']),
 dict(title='Summing up, from cards', genre='role-play with a '
            'task',
      rubric='Take a week on a card and sum it up in four moves: the '
             'total, the main event, the point, and next week.',
      how='Student A reads the week from the card; Student B sums it '
          'up in four lines. Then swap cards.',
      model=[('You', 'Fifty orders this week, two came back.'),
             ('Summary', 'First, the total: fifty orders, two '
              'returned.'),
             ('You', 'The fridge went off on '
              'Wednesday.'),
             ('Summary', 'The main point: the fridge, fixed '
              'Wednesday.'),
             ('You', 'We still have not moved the two bottles.'),
             ('Summary', 'Finally, next week: move the two '
              'bottles apart.')],
      conv=['Tarek Aziz', 'Grace Mensah'],
      conv_lines=[('L', 'Fifty orders, two came back.'),
                  ('R', 'First, the total: fifty, two '
                        'returned.'),
                  ('L', 'The fridge went off Wednesday.'),
                  ('R', 'The main point: fridge, fixed '
                        'Wednesday.')],
      cards=[dict(who='Week card 1', brief='Sixty orders, all '
                  'filled; a complaint about a long wait, sorted '
                  'with a sorry and a faster queue; still to do: '
                  'label the new shelf.'),
             dict(who='Week card 2', brief='Thirty orders, one '
                  'wrong box caught at the second check; the fridge '
                  'stayed cold all week; still to do: order more '
                  'bags before they run out.')],
      fig=F.step_sequence('THE SUMMARY, IN FOUR MOVES',
            ['The total: the numbers, in one line.',
             'The main event: the one thing that happened.',
             'The point: what it means, kept short.',
             'Next week: the one thing to carry forward.'],
            stop_points=[3],
            note='The marked move is next week. A summary that '
                 'forgets it is only a record, not a plan.'),
      fig_cap='Four moves. The last one turns a summary of the past '
              'into a plan for the week ahead.',
      checklist=['the total came first',
                 'the main event was one thing',
                 'the point was kept short',
                 'it ended with next week’s one thing']),
],

reading=[
 dict(title='Why a week is worth one good page',
      genre='textbook extract',
      fig=F.mini_table('THE LONG REPORT AND THE ONE PAGE',
            ['The long report', 'The one page'],
            [['holds everything', 'holds the main point'],
             ['read by no one', 'read by everyone'],
             ['safe for the writer', 'useful to the reader'],
             ['a record of the past', 'a plan for next week'],
             ['the point is buried', 'the point is carried']],
            highlight=[1]),
      fig_cap='The long report and the one page are not the same '
              'tool. Only the short one is read, and only what is '
              'read can help.',
      pre=dict(rubric='Look at the two columns. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What does the one page have that the long '
                      'report does not?',
                      'Who is each one really written for?']),
      text=[
       'At the end of a busy week, there is a choice. You can '
       'write down everything, in order, on many pages. Or you '
       'can fit the whole week onto one page. The first feels '
       'safer. This reading says the second is harder, kinder, '
       'and far more useful.',
       'Start with a simple fact. Almost no one reads long '
       'reports. A ten-page report is written with care, and '
       'opened by nobody. The writer feels safe. But safety for '
       'the writer is not the point. A report that is not read '
       'helps no one. It is a record, and a record alone changes '
       'nothing.',
       'Now the one page. It is read, and that changes '
       'everything. Because it is short, the team reads it on '
       'Monday in a minute. Because they read it, they can use '
       'it. The one thing you carried forward is seen, and done. '
       'The short page is not a smaller report. It is a tool, not '
       'a record.',
       'The hard part is not the writing. The hard part is '
       'choosing. To fit a week onto one page, you must leave '
       'things out. That can feel like lying. It is not. A '
       'summary is not a shorter truth. It is the true shape of '
       'the week. The small things are cleared away, so the main '
       'one can be seen.',
       'One question does all the work. For each thing, ask: will '
       'next week need it? If yes, it goes on the page. If no, it '
       'stays in the book. There it can be found. But it is off '
       'the page, where it would only crowd the point.',
       'This is why the last line matters most. A summary of the '
       'past is only half a tool. The line about next week turns '
       'it into a plan. The best page ends not with what '
       'happened, but with the one thing to do next. That line, '
       'read on Monday, makes the next week better.'],
      source=('Short, action-focused weekly summaries are read and '
              'used where long reports are not.',
              'Common workplace practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the choice at the end of a week?  '
                       '(everything on many pages, or the week on '
                       'one)',
               pairs=[('What is the choice at the end of a week?',
                       'everything on many pages, or the week on '
                       'one'),
                      ('Why do long reports help no one?',
                       'almost no one reads them'),
                      ('Why does the one page change things?',
                       'it is read, so it can be used'),
                      ('Why is leaving things out not lying?',
                       'a summary is the true shape, with small '
                       'things cleared away'),
                      ('What question decides what stays?',
                       'will next week need it?'),
                      ('Why is the last line the most important?',
                       'it turns a record of the past into a plan')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why keep the summary short?  (only what is '
                       'read can help)',
               pairs=[('Why is a read page better than a complete '
                       'one?',
                       'only what is read can be used'),
                      ('Why is choosing the hard part?',
                       'leaving the right things out is harder than '
                       'writing it all'),
                      ('Why keep the small things off the page?',
                       'they crowd and hide the one that mattered'),
                      ('Why end with next week?',
                       'it turns the summary into a plan')])),
 dict(title='One week, summed up two ways', genre='annotated '
            'record',
      fig=F.contrast('THE SAME WEEK, TWO SUMMARIES',
            'THE RAMBLING NOTE', ['Busy week, lots on.',
                                  'Some orders, a few back.',
                                  'A fridge thing happened.',
                                  'Will sort the shelf soon.'],
            'THE WORKING SUMMARY', ['In all, forty orders, none '
                                    'wrong.',
                                    'One near miss, caught and '
                                    'fixed.',
                                    'Main point: the fridge, fixed '
                                    'Tuesday.',
                                    'Next week: move the two boxes '
                                    'apart.'],
            'no numbers, no point, no plan', 'a total, a point, and '
            'a plan'),
      fig_cap='The same week, written two ways. Only one gives a '
              'number, a point, and a thing to do.',
      pre=dict(rubric='Look at the two summaries. Find three '
                      'things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['which one gives a real number',
                      'which one has a clear main point',
                      'which one says what to do next']),
      text=[
       'Here is one week, summed up twice. The week was the same '
       'both times. The difference is in the summing. It is the '
       'difference between a note nobody can use and a page the '
       'whole team uses.',
       'The long note sounds busy and says nothing. “Busy week, '
       'lots on.” How busy? No number. “Some orders, a few back.” '
       'How many? No one can tell. “A fridge thing happened.” '
       'What thing? Fixed, or not? Every line gives a feeling '
       'where a fact should be. A reader learns only that the '
       'writer was busy.',
       'The working summary gives what the note holds back. “In '
       'all, forty orders, none wrong” is a real total. It has a '
       'number, and the key fact. “One near miss, caught and '
       'fixed” is the week’s event in five words. “Main point: '
       'the fridge, fixed Tuesday” names the one thing that '
       'mattered. And “next week: move the two boxes apart” is a '
       'plan.',
       'Notice the cost, and the gift. The summary costs the '
       'writer the harder work of choosing. It buys the reader a '
       'week they can hold in their head. The long note was '
       'easier to write, and is worth nothing. The working '
       'summary was harder, and is worth it.',
       'See where each one points. The long note points backward. '
       'It is about a week that is over. The working summary '
       'points forward. Its last line is a task, not a memory. '
       'One looks back. The other pushes into a better week.',
       'The rule is the skill of the whole unit. Give a number. '
       'Keep one main point. End with one thing to do. A summary '
       'that does this is read in a minute and used the same '
       'morning. A summary that does not is just a busy writer, '
       'saying they were busy.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the long note give instead of '
                       'a number?  (a feeling)',
               pairs=[('What does the long note give instead of '
                       'numbers?', 'a feeling where a fact should '
                       'be'),
                      ('What does “in all, forty orders, none '
                       'wrong” give?', 'a real total and the key '
                       'fact'),
                      ('What does the working summary cost the '
                       'writer?', 'the harder work of choosing'),
                      ('What does it buy the reader?', 'a week they '
                       'can hold and use'),
                      ('Which way does the long note point?',
                       'backward, and unclearly'),
                      ('What is the three-part rule?', 'give a '
                       'number, keep one point, end with one thing '
                       'to do')])},
      post=dict(kind='short', rubric='What is weak? Write the '
                                     'working line.',
               example='“Some orders, a few back.”  (In all, forty '
                       'orders, two returned.)',
               pairs=[('“Busy week, lots on.”',
                       'In all, forty orders this week, none '
                       'wrong.'),
                      ('“A fridge thing happened.”',
                       'Main point: the fridge, fixed Tuesday.'),
                      ('“Will sort the shelf soon.”',
                       'Next week: move the two boxes apart.'),
                      ('“Some came back.”',
                       'Two orders returned, both re-sent same '
                       'day.')])),
 dict(title='Why the last line looks forward', genre='explainer',
      fig=F.step_sequence('A SUMMARY THAT BECOMES A PLAN',
            ['The total: what the week did, in numbers.',
             'The main point: the one thing that mattered.',
             'The lesson: what it taught, kept short.',
             'The carry-forward: one thing to do next week.',
             'Monday: someone reads the last line, and uses.'],
            note='Five steps. The fourth turns a record into a '
                 'plan; the fifth turns a plan into a change.'),
      fig_cap='A summary that ends with a task does not just '
              'describe the week; it improves the next one.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and compare '
                   'with a weekly note or report you know in your '
                   'own country.',
               items=['Why is a summary of the past only half '
                      'useful?',
                      'What does one forward-looking line add?'],),
      text=[
       'Most summaries look backward. They tell you, in order, '
       'what happened in the week that is over. That is useful. '
       'But it is only half of what a weekly page can do. This '
       'reading is about the other half: the one line that looks '
       'forward.',
       'Think about a backward-only summary. The reader finishes '
       'it knowing what happened — the total, the near miss, the '
       'fixed fridge. Then they put it down and carry on exactly '
       'as before. Nothing asked them to do anything. It does not '
       'change next week at all.',
       'Now add one line at the end: next week, move the two '
       'boxes apart. Everything changes. The page is no longer '
       'only a mirror of the past. It is a small hand pointing at '
       'the future. The reader finishes it holding one clear '
       'thing to do. Because it is on the one page, it is seen on '
       'Monday and done on Monday.',
       'This is why the carry-forward line is chosen with care. '
       'It is not everything that could be improved. That would '
       'be a list no one finishes. It is the one thing that '
       'matters most. The fix for the week’s near miss. One '
       'thing, a what, ready for a when.',
       'There is a quiet pattern here. Each week’s carry-forward '
       'line becomes the start of next week’s work. Next week’s '
       'summary can say whether it was done. The pages join into '
       'a line. A near miss becomes a fix, and a fix becomes a '
       'safer shelf. The weekly page is a story moving slowly '
       'forward.',
       'Where your own shop keeps its summary will be different, '
       'and your placement will show you. The habit is the one '
       'this unit has taught. Give the week a number. Keep its '
       'one main point. And never end without the line that '
       'points at the week to come. That last line is small. It '
       'is where a summary starts building forward.'],
      source=('Forward-looking action items are what make a review '
              'improve future performance, not just record the '
              'past.',
              'Common management practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Which way do most summaries look?  '
                       '(backward)',
               pairs=[('Which way do most summaries look?',
                       'backward, at the week that is over'),
                      ('What does a backward-only summary leave the '
                       'reader doing?', 'carrying on exactly as '
                       'before'),
                      ('What does one forward line add?',
                       'one clear thing to do, seen and done on '
                       'Monday'),
                      ('How is the carry-forward line chosen?',
                       'the one thing that matters most, not '
                       'everything'),
                      ('What chain do the weekly pages form?',
                       'a near miss becomes a fix becomes a safer '
                       'shelf'),
                      ('What is the portable habit?',
                       'a number, one main point, and one line '
                       'pointing forward')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the carry-forward rule in your own words.',
          example='A summary should look only backward.  —  false: '
                  'it should end by looking forward',
          bank=['the backward summary', 'the forward line', 'the '
                'one thing', 'the chain'],
          bank_head='The four ideas of the reading',
          pics=['book', 'send', 'tick', 'calendar'],
          pairs=[('A backward-only summary still improves next '
                  'week.',
                  'false — it leaves the reader carrying on as '
                  'before'),
                 ('The forward line gives the reader one thing to '
                  'do.', 'true'),
                 ('The carry-forward line should list everything to '
                  'improve.',
                  'false — it is the one thing that matters most'),
                 ('The weekly pages join into a chain.', 'true'),
                 ('The last line turns a record into a plan.',
                  'true')])),
],

writing=[
 dict(title='The week in one page', genre='summary',
      rubric='Write the weekly summary in four lines: the total, the '
             'main event, the main point, and next week.',
      how='In your own words, give a number in the first line, one '
          'main point, and one thing to carry forward in the last.',
      fig=F.form_annotated('THE WEEKLY PAGE, LINE BY LINE', 'FOUR '
            'LINES',
            [('The total', 'in all, a number, and the key fact'),
             ('The event', 'the week’s one thing, with its '
              'ending'),
             ('The main point', 'what mattered most, kept short'),
             ('Next week', 'one thing to carry forward')],
            callouts=[(0, 'a real number, not “a lot”'),
                      (3, 'a what, ready for a when')]),
      fig_cap='Four lines. The first needs a number; the last needs '
              'a task.',
      model=['In all, forty orders this week, none wrong.',
             'One near miss: a look-alike, caught and fixed.',
             'Main point: the fridge went off, fixed Tuesday.',
             'Next week: move the two look-alike boxes apart.'],
      scaffold=['The total, with a number', 'The event, with its '
                'ending', 'The main point', 'Next week, one thing'],
      checklist=['the first line gave a real number',
                 'the event had its ending',
                 'only one main point was kept',
                 'the last line was one thing to do']),
 dict(title='Cutting a long note to one page', genre='rewrite',
      rubric='A colleague left a long, unclear note of the week. Cut '
             'it to four working lines.',
      how='Find the number, the one main point, and the one thing '
          'to do. Leave the rest out.',
      fig=F.contrast('A LONG NOTE, CUT DOWN',
            'THE LONG NOTE', ['Busy week, lots going on.',
                              'Some orders, a few came back.',
                              'Fridge had a moment.',
                              'Shelf still needs doing.'],
            'THE ONE PAGE', ['In all, forty orders, two '
                             'returned.',
                             'Main point: the fridge, fixed '
                             'Tuesday.',
                             'Near miss: a look-alike, caught.',
                             'Next week: move the two boxes '
                             'apart.'],
            'feelings, no facts', 'a number, a point, a plan'),
      fig_cap='The cut-down version turns four unclear lines into '
              'four a reader can use.',
      model=['In all, forty orders this week, two returned.',
             'Main point: the fridge went off, fixed Tuesday.',
             'One near miss: a look-alike, caught at the check.',
             'Next week: move the two look-alike boxes apart.'],
      scaffold=['The total, with the number found', 'The main '
                'point', 'The near miss, short', 'Next week'],
      checklist=['a real number replaced “a lot”',
                 'one main point was named',
                 'the unclear lines were cut',
                 'the last line was a plan']),
 dict(title='The carry-forward line', genre='action line',
      rubric='Write the single last line of a weekly summary: the '
             'one thing to carry into next week.',
      how='Not a list. One thing, clearly a what, ready for a '
          'when.',
      fig=F.mini_table('THE CARRY-FORWARD LINE',
            ['Weak', 'Working'],
            [['sort the shelf soon', 'move the two boxes apart'],
             ['watch the fridge', 'check the fridge log each '
              'morning'],
             ['do the stock', 'order more bags before Friday'],
             ['be careful', 'read whole names on the look-alike '
              'pair']],
            highlight=[1]),
      fig_cap='The working line names one thing and makes it doable. '
              '“Soon” and “be careful” are not tasks.',
      model=['Next week: move the two look-alike boxes apart — Rosa, '
             'by Monday.'],
      scaffold=['Next week, then the one thing, with a name and a '
                'day'],
      checklist=['it named one thing, not a list',
                 'it was a what, not a feeling',
                 'it carried a name or a day',
                 'a real person could do it']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The summary, rebuilt',
   kind='order', rubric='Put the five lines of a weekly summary in '
                        'order, from the total to next week.',
   how='Then say which line looks forward, and why it matters '
       'most.',
   example='In all, forty orders, none wrong.  —  1',
   bank=['the total', 'the near miss', 'the complaint', 'the main '
         'point', 'next week'],
   bank_head='The five lines these belong to',
   pics=['counttriangle', 'cross', 'flash', 'send'],
   pairs=[('In all, forty orders, none wrong.', '1'),
          ('One near miss, caught and written down.', '2'),
          ('One complaint, put right by four.', '3'),
          ('Main point: the fridge, fixed Tuesday.', '4'),
          ('Next week: move the two boxes apart.', '5')],
   fig=F.step_sequence('THE SUMMARY, IN ORDER',
     ['The total.', 'The near miss.', 'The complaint.', 'The '
      'main point.', 'Next week.'],
     stop_points=[4],
     note='The marked line looks forward. It turns a record into '
          'a plan.'),
   fig_cap='Five lines, once they are in the right order.'),
 dict(skill='listening', title='Four things from 10.3',
   kind='choice', rubric='Listen to 10.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='The near miss in the long report was on   a) page one '
           '  b) page seven   c) the cover.   Answer: b',
   bank=['page seven', 'the one page', 'the last line', 'Monday'],
   bank_head='The four things to listen for this time',
   pics=['book', 'pen', 'tick', 'calendar'],
   pairs=[('In the long report, the near miss was on page   a) '
           'one   b) seven   c) ten', 'b'),
          ('On the one page, the fix was the   a) first   b) last '
           '  c) middle   line', 'b'),
          ('Someone read it and moved the boxes on   a) Friday   '
           'b) Monday   c) never', 'b'),
          ('One page works because it is   a) long   b) short   c) '
           'quiet', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the whole story', 'which page the report buried it on'],
      ['the lesson', 'where the fix went the second time'],
      ['the mood', 'which day the shelf changed']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The colleague who wants ten pages',
   rubric='A colleague thinks the one-page summary leaves too much '
          'out and wants to write it all down. Change their '
          'mind.',
   how='Student B says: “One page is not enough — I want to write '
       'everything down.” Three minutes, then swap.',
   model=[('Partner', 'One page leaves too much out. I want to '
           'write it all.'),
          ('You', 'Ten pages hold more — but no one reads ten '
           'pages.'),
          ('You', 'One page is read every Monday, by everyone.'),
          ('Partner', 'But the small things are lost.'),
          ('You', 'The small things are in the book, if you ever '
           'need them.'),
          ('You', 'The page keeps the main point, where it gets '
           'read.')],
   checklist=['the long report was shown to go unread',
              'the one page was tied to being read',
              'the small things were kept in the book, not '
              'lost',
              'the main point was defended as what gets read'],
   fig=F.conversation('ONE PAGE OR TEN',
     dict(name='You', role='keeping it to one page', skin='3',
          hair='black', style='short', tunic='teal'),
     dict(name='The colleague', role='wanting ten', skin='2',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'One page leaves too much out.'),
      ('L', 'Ten pages hold more — but no one reads them.'),
      ('L', 'One page is read every Monday.'),
      ('R', 'But the small things are lost.'),
      ('L', 'They are in the book. The page keeps the main '
       'point.')],
     note='Ten pages hold everything and help no one; one page '
          'holds the point and gets read.'),
   fig_cap='The one-page rule, defended as the thing that gets a '
           'summary read.'),
 dict(skill='writing', title='The headline line',
   rubric='Write the one-line headline that goes at the very top '
          'of the weekly page.',
   how='Not the whole summary. The week in under ten words, so a '
       'reader knows it at a glance.',
   model=['Forty orders, one near miss caught, no harm — and the '
          'fridge, now fixed.'],
   scaffold=['The total, the one event, and the all-clear, in one '
             'line'],
   checklist=['it held the total',
              'it named the one event',
              'it said no harm, or the all-clear',
              'it read at a glance, under ten words'],
   fig=F.mini_table('THE HEADLINE, AT THE TOP',
     ['Weak', 'Working'],
     [['a busy week', 'forty orders, one near miss, no harm'],
      ['lots happened', 'all filled, the fridge fixed'],
      ['see below', 'the week at a glance']],
     highlight=[1]),
   fig_cap='The headline is the whole week in one line, read '
           'before anything else.'),
 dict(skill='reading', title='Fact, or feeling?',
   kind='sort', rubric='Write F for a summary line that gives a '
                       'fact and G for one that gives only a '
                       'feeling.',
   columns=('F', 'G'),
   how='The test: could someone use it? Then rewrite one G as '
       'an F.',
   example='In all, forty orders, none wrong.  —  F',
   bank=['a number or a fact', 'only a feeling', 'you can use '
         'it', 'you cannot use it'],
   bank_head='What a summary line can give',
   pics=['counttriangle', 'cross', 'tick', 'speech'],
   pairs=[('In all, forty orders, none wrong.', 'F'),
          ('A busy week, lots on.', 'G'),
          ('The fridge, fixed Tuesday.', 'F'),
          ('A fridge thing happened.', 'G'),
          ('Next week: move the two boxes apart.', 'F'),
          ('Will sort the shelf soon.', 'G')],
   fig=F.contrast('THE TWO KINDS OF LINE',
     'A FACT (YOU CAN ACT)', ['Forty orders, none wrong.',
                              'The fridge, fixed Tuesday.',
                              'Move the two boxes apart.'],
     'A FEELING (YOU CANNOT)', ['A busy week.', 'A fridge '
                                'thing.', 'Sort it soon.'],
     'a number, a point, a plan', 'a look back at the week'),
   fig_cap='A fact gives a number, a point, or a plan. A feeling '
           'gives only that the writer was busy.'),
],

fluency=dict(
  title='The week, three times',
  rubric='Sum up a week out loud, to three different partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. Sum up the same week every time. '
      'Nothing new goes in.',
  content=['First, the total: forty orders, all filled.',
           'Then the near miss, caught and written down.',
           'After that, the complaint, put right by four.',
           'The main point was the fridge, fixed Tuesday.',
           'Finally, next week: move the two boxes apart.',
           'In all, a good week — short, and true.'],
  words=['the summary', 'the week', 'the total', 'the main point',
         'to sum up', 'to add up', 'to list', 'to leave out'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can sum up a whole week on one page — a total, a main '
        'point, and one thing to carry forward — short enough to '
        'read in a minute and true enough to use.',
  ask='Which line fell out first when you spoke faster — and which '
      'one, if lost, turns the summary back into a long talk?',
  icons=['counttriangle', 'tick', 'pen', 'send']),

cases_intro='Three short cases from real shops. Each one can be '
            'answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words you '
            'need are under each case.',
cases=[
 dict(tier='B', title='The summary nobody reads',
  situation=['The shop writes a careful ten-page weekly report. It '
             'is complete, put away every Friday, and opened by '
             'nobody. The near misses and fixes are all in there, '
             'on page after page, and the shelves keep repeating '
             'the same problems.',
             'Rosa wants to replace it with one page that people '
             'actually read.'],
  who=['Rosa Almeida'],
  facts=['The ten-page report is complete and unread.',
         'The fixes are buried deep in it.',
         'The same problems keep coming back.',
         'A short page would be read on Monday.'],
  question='What does Rosa suggest, and what goes on the one '
           'page?',
  questions=['Why does a complete report fail if no one reads it?',
             'What four things must the one page keep?',
             'Where do the small things go instead?'],
  words=['the summary', 'the total', 'the main point', 'to sum up',
         'to leave out'],
  language=[('Why one page', ['A report nobody reads changes '
                              'nothing, however complete.',
                              'One page is read Monday, and used '
                              'on by lunch.']),
            ('What goes on it', ['The total, the main point, and '
                                 'one thing for next week.',
                                 'The small things stay in the '
                                 'book, off the page.'])],
  how='In threes. Five minutes. One person writes the four lines '
      'of the new one-page summary.',
  point='You can replace an unread report with a page that works '
        '— not by writing less truly, but by keeping only what '
        'next week needs and leaving the rest in the book.',
  ask='Say the four lines that would go on the new one-page '
      'summary.',
  note='The old report is not wrong; it is just unread, and an '
       'unread fix is the same as no fix. The one page is where '
       'the fix finally gets seen.',
  icons=['book', 'pen', 'tick', 'send'],
  guidance=('Common practice', 'Concise, read weekly summaries '
            'outperform long unread reports',
            'Common workplace practice, 2025–2026.')),
 dict(tier='C', title='The week with no main point',
  situation=['A colleague’s weekly summary lists everything that '
             'happened, each line as important as the next: '
             'twenty small events, no order, no one thing marked '
             'as the main point. The reader finishes it knowing '
             'much and remembering nothing.',
             'Tarek has to help pick the one main point without '
             'calling the rest unimportant.'],
  who=['Tarek Aziz'],
  facts=['The summary lists twenty equal events.',
         'Nothing is marked as the main point.',
         'The reader remembers none of it.',
         'A summary with no main point has no shape.'],
  question='How does Tarek help find the one main point?',
  questions=['Why does a list of equal things leave nothing '
             'behind?',
             'What question finds the main point?',
             'How are the other events kept without crowding '
             'it?'],
  words=['the main point', 'the summary', 'to list', 'to leave '
         'out', 'the total'],
  language=[('Finding the one', ['Ask: if the reader keeps one '
                                 'line, which should it be?',
                                 'The main point is the one next '
                                 'week depends on.']),
            ('Keeping the rest', ['The other events become the '
                                  'total, in one line.',
                                  'Twenty small things add up to '
                                  'one number, not twenty '
                                  'lines.'])],
  how='In threes. Five minutes. Take a list of six events and '
      'pick the one main point, then fold the rest into a total.',
  point='You can give a shapeless list a shape by choosing one '
        'main point — the line next week depends on — and folding '
        'the rest into a single total.',
  ask='Say the question that picks the main point out of a list '
      'of twenty.',
  note='The colleague is being fair, treating every event '
       'equally. But a summary that refuses to choose makes the '
       'reader do the choosing, and the reader will not.',
  icons=['tick', 'counttriangle', 'form', 'pen']),
 dict(tier='C', title='The summary that never looks forward',
  situation=['Every week, the summary describes what happened '
             'perfectly — and stops. There is never a last line '
             'about next week. The same near misses come back, because '
             'the fix is noticed on Friday and forgotten by '
             'Monday.',
             'Grace wants every summary to end with one '
             'carry-forward line, and to mean it.'],
  who=['Grace Mensah'],
  facts=['The summaries describe the past well.',
         'None of them says what to do next.',
         'Fixes are seen Friday and forgotten by Monday.',
         'A carry-forward line would close the gap.'],
  question='How does Grace make every summary end looking '
           'forward?',
  questions=['Why is a backward-only summary only half a tool?',
             'What makes a good carry-forward line?',
             'How does one line, read Monday, change the next '
             'week?'],
  words=['to carry forward', 'the main point', 'to sum up', 'next '
         'week', 'the summary'],
  language=[('The missing half', ['A summary of the past leaves '
                                  'the reader where it found '
                                  'them.',
                                  'One forward line gives them '
                                  'something to do.']),
            ('The good last line', ['One thing, a what, with a '
                                    'name and a day.',
                                    'Read Monday, done Monday — '
                                    'and next week is '
                                    'better.'])],
  how='In threes. Five minutes. Take three past-only summaries '
      'and add a carry-forward line to each.',
  point='You can turn a summary from a record into a plan by '
        'ending it with one carry-forward line — a single next '
        'step a real person can take on Monday.',
  ask='Say a carry-forward line good enough to be done the Monday '
      'after it is read.',
  note='Describing the week is the easy, satisfying part. The one '
       'forward line is the hard part, and it is the only part '
       'that makes next week different.',
  icons=['send', 'calendar', 'tick', 'pen']),
],

end_fig_title='THE WEEK, IN ONE PICTURE',
end_fig_steps=['The total: the week in numbers — in all, forty, '
               'none wrong.',
               'The order: first, then, after that, finally — the '
               'events in line.',
               'The main point: the one thing that mattered most, '
               'kept short.',
               'Leave out: the quiet days, the small things — they '
               'stay in the book.',
               'Next week: the one thing to carry forward, read on '
               'Monday.',
               'In all: a week read in a minute, and true enough to '
               'use.'],
end_fig_note='Six lines. If you remember one, remember the last: a '
             'summary ends by looking forward, or it is only a '
             'record.',
end_fig_cap='The whole of Unit 10 — and the whole book — on one '
            'page.',

p1_recap=['You have met the five lines of a week in one page, and '
          'the idea under them: short, but still true.',
          'You have met the rule that makes a summary a tool: keep '
          'the main point, leave the rest out.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['counttriangle', 'tick', 'pen', 'send'],
p2_recap=['Eight terms you can now use: the summary, the week, the '
          'total, the main point, to sum up, to add up, to list, to '
          'leave out.',
          'Ten sentences that sum up a whole week in order.'],
p2_ask='Which three of the eight terms would you need to sum up '
       'one week?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['counttriangle', 'tick', 'pen', 'send'],
p4_recap=['Linkers carry the order of a summary: first, then, '
          'after that, finally.',
          'The total goes in one line; keep the main point, leave '
          'the small things out; end by looking forward.'],
p4_ask='Sum up your own week in four lines, ending with next '
       'week.',
p10_recap=['You can sum up a week on one page, keep the main '
           'point, and end with one thing to carry forward.',
           'You can cut a long note down, and write a headline and '
           'a carry-forward line.',
           'This is the last unit of the book: a whole week — and '
           'a whole course — said short and true.'],
p10_ask='Sum up the whole book to the person next to you, in four '
        'lines.',
)

for _i, _pt in enumerate([
    'You now know the five lines of a weekly page, and that a '
    'summary is made as much by what you leave out as by what you '
    'keep.',
    'You now know why one page beats ten: only what is read can '
    'help, and only the short page gets read.',
    'You now know what one carried line can do: read on Monday, it '
    'moved a whole shelf for good.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Where does the summary start, and what '\
                           'is carried into next week?'
U['listening'][1]['ask'] = 'Why one page, not ten — and who is it '\
                           'written for?'
U['listening'][2]['ask'] = 'Why did the one-page summary fix the '\
                           'shelf when the long report did not?'

for _i, _pt in enumerate([
    'You can sum up a whole week in four moves, ending on next '
    'week.',
    'You can cut a long long talk down to four lines everyone can use '
    'on.',
    'You can sum up a week from a card, keeping the total, the '
    'point, and next week.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A week is worth one good page: short, read, and used, '
    'where a long report is put away and forgotten.',
    'One week summed up two ways: a long talk of feelings, or a '
    'number, a main point, and a plan.',
    'The last line looks forward: it turns a record of the past '
    'into a plan that makes next week better.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A weekly page gives a number, keeps one main point, and ends '
    'with one thing to do.',
    'A long note becomes a page when you find the number, the '
    'point, and the one next step.',
    'A carry-forward line names one thing, with a name and a day, '
    'that a real person can do.']):
    U['writing'][_i]['point'] = _pt
