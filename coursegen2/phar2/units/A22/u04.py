# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='A2.2',
allow=['blind', 'damp', 'drift', 'drifts', 'error', 'errors', 'daily', 'odd'],
title='A Stock Count That Does Not Add Up',
strap='CEFR A2.2  ·  Grammar: some, any, much, many, enough, too few — the words '
      'that count a shelf  ·  The number on paper against the number in the hand',
threads={'domain': ['the count', 'the shelf', 'the difference'],
         'function': ['counting', 'comparing numbers', 'reporting a gap']},
can_do=['count a shelf line and say the result with the counting words',
        'compare the paper number with the hand number, and name the difference',
        'ask the counting questions: how many are there? is there enough?',
        'report a count that does not add up, without guessing at the cause',
        'write the three lines of a count record: paper, hand, difference'],
recycles='Unit 3’s order book: what was ordered and what arrived are two of the '
         'numbers this unit counts',
prepares='Unit 5, where the fridge has been off in the night and the numbers '
         'meet the temperatures',

warm=['Who counts stock in your pharmacy, and how often?',
      'What do you do when the computer says twelve and the shelf says ten?',
      'Which lines in your pharmacy are counted most carefully, and why those?'],
warm_fig=F.form_annotated('ONE LINE OF THE COUNT SHEET', 'COUNT  ·  TUESDAY',
    [('Line', 'one tablet, one strength, one shelf place'),
     ('Paper says', 'twelve packs'),
     ('Hand says', 'ten packs'),
     ('Difference', 'two packs short'),
     ('First checks', 'the basket, the bench, the returns box'),
     ('Then', 'the difference is written, dated and reported — never guessed '
      'away')],
    callouts=[(3, 'the line this unit lives on'),
              (5, 'a difference is information, not yet a story')]),
warm_fig_cap='One count line. The difference between paper and hand is where the '
             'work begins.',
warm_fig2=F.icon_cards('THE FIVE WORDS OF A COUNT',
    [('to count','counttriangle'),('the stock','shelfunit'),('enough','tick'),
     ('too few','cross'),('the difference','balance')], cols=5,
    note='Five words. You will count one real shelf with them by the end of '
         'this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A count sheet line showing the paper number twelve, the hand '
             'number ten, a difference of two packs short, the first places to '
             'check, and the rule that a difference is written and reported, '
             'never guessed away.',

preview_intro='Everything in this unit uses these eight words and these ten '
              'sentences. Read this page first. Say each word out loud. Then come '
              'back to this page whenever a task stops making sense.',
set_fig_title='THE EIGHT WORDS OF UNIT 4',
set_fig_cap='The eight words you will be able to say by the end of this unit.',
set=[
 dict(term='the stock', pos='noun', thread='domain',
      definition='everything the pharmacy holds to sell or supply',
      example='The stock is counted line by line, not shelf by shelf.',
      collocation='count the stock  ·  in stock', recycle=[4, 5, 10]),
 dict(term='to count', pos='verb', thread='domain',
      definition='to find the real number, one by one',
      example='Count the packs twice if the numbers disagree.',
      collocation='count the line  ·  counted twice', recycle=[4, 5, 8]),
 dict(term='the count', pos='noun', thread='domain',
      definition='the counting itself, and the number it finds',
      example='Tuesday’s count found two differences.',
      collocation='a stock count  ·  the count sheet', recycle=[4, 6, 9]),
 dict(term='the difference', pos='noun', thread='domain',
      definition='the gap between the paper number and the hand number',
      example='A difference of two packs is written, never guessed away.',
      collocation='a difference of two  ·  name the difference', recycle=[4, 6, 10]),
 dict(term='enough', pos='adjective', thread='function',
      definition='as much as is needed',
      example='Is there enough for the week’s repeats?',
      collocation='enough for the week  ·  not enough left', recycle=[4, 7, 9]),
 dict(term='too few', pos='adjective', thread='function',
      definition='fewer than the paper says, or fewer than are needed',
      example='Ten packs is two too few.',
      collocation='two too few  ·  too few on the shelf', recycle=[4, 7, 8]),
 dict(term='to match', pos='verb', thread='function',
      definition='to be the same number on paper and in the hand',
      example='Eight lines matched; two did not.',
      collocation='the numbers match  ·  does not match', recycle=[4, 8, 10]),
 dict(term='to report', pos='verb', thread='function',
      definition='to pass the difference, in writing, to the person who must '
                 'know',
      example='Every difference is reported the same day.',
      collocation='report the difference  ·  reported and signed', recycle=[4, 9, 10]),
],
set_note='Eight words. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the count sheet', definition='the paper or screen that carries the '
      'paper numbers',
      example='The count sheet is printed before the counting starts.'),
 dict(term='the shelf place', definition='the one home each line has on the '
      'shelves',
      example='One line, one shelf place — that is what makes counting fast.'),
 dict(term='the basket', definition='where part-made prescriptions wait with '
      'their packs',
      example='Two of the missing packs were in the basket all along.'),
 dict(term='the returns box', definition='where medicines wait that came back '
      'and must not be resold',
      example='The returns box is counted separately, and never back in.'),
 dict(term='a part pack', definition='an opened pack with some of its what is inside '
      'gone',
      example='A part pack is counted by what is left inside it.'),
 dict(term='the rolling count', definition='counting a few lines every day '
      'instead of everything once a year',
      example='The rolling count finds differences while they are still small.'),
 dict(term='to adjust', definition='to change the paper number to the hand '
      'number, with a reason',
      example='Only the pharmacist adjusts the number, and the reason is '
              'written.'),
 dict(term='the movement', definition='everything that came in and went out '
      'since the last count',
      example='The movement explains most differences, when it is read '
              'closely.'),
 dict(term='the busy lines', definition='the lines that move most and are '
      'counted most often',
      example='The busy lines are counted weekly; the quiet ones, monthly.'),
 dict(term='to sign off', definition='to close the count with a name and a date',
      example='A count without a name is not finished.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a count from the sheet to the signed '
               'difference.',
phrases=[
 ('Asking the counting questions',
  ['How many packs are there on the shelf?',
   'How much is left in the part pack?',
   'Is there enough for the week’s repeats?']),
 ('Saying what the count found',
  ['There are ten packs; the paper says twelve.',
   'Eight lines matched; two did not.',
   'That is two too few.']),
 ('Before any story',
  ['Are there any packs in the basket?',
   'Count it twice before you call it a difference.']),
 ('Reporting it',
  ['A difference of two, counted twice, checked in three places — reported '
   'today.',
   'We do not guess at the cause; we write what we found.']),
],
phrase_note='Many for things you count one by one; much for what you measure. '
            'The shelf is a many place; the bottle is a much place.',

preview_task=dict(kind='match',
  rubric='Match each word with what it means.',
  how='Use the count sheet above. Do this before you read anything else in '
      'this unit.',
  pairs=[('the stock', 'everything the pharmacy holds to sell or supply'),
         ('the count', 'the counting itself, and the number it finds'),
         ('the difference', 'the gap between the paper number and the hand '
          'number'),
         ('enough', 'as much as is needed'),
         ('to match', 'to be the same number on paper and in the hand'),
         ('to report', 'to pass the difference, in writing, to the person who '
          'must know')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing word. Each word is used once.',
      example='The stock is counted line by line.',
      how='The eight words are on the preview page.',
      pairs=[('The ____________ is counted line by line, not shelf by shelf.', 'stock'),
             ('____________ the packs twice if the numbers disagree.', 'Count'),
             ('Tuesday’s ____________ found two differences.', 'count'),
             ('A ____________ of two packs is written, never guessed away.', 'difference'),
             ('Is there ____________ for the week’s repeats?', 'enough'),
             ('Ten packs is two too ____________.', 'few'),
             ('Eight lines ____________; two did not.', 'matched'),
             ('Every difference is ____________ the same day.', 'reported')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does not, '
             'and say why.',
      how='There is more than one good reason in some lines. Say yours out '
          'loud.',
      example='the stock / the count / the difference / to match  —  to match '
              'is a thing numbers do, not a thing you hold',
      bank=['a number or a gap', 'an action', 'a place to check', 'a paper'],
      bank_head='The four groups these words fall into',
      pics=['counttriangle', 'balance', 'basket', 'form'],
      pairs=[('the stock / the count sheet / the difference / to count', 'to count'),
             ('the basket / the bench / the returns box / enough', 'enough'),
             ('to count / to match / to report / the shelf place', 'the shelf place'),
             ('too few / enough / a difference of two / the rolling count', 'the rolling count'),
             ('the count sheet / the movement / a part pack / to sign off', 'to sign off')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='count the stock',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('count the ____________', 'stock'),
             ('the count ____________', 'sheet'),
             ('a ____________ of two', 'difference'),
             ('____________ for the week', 'enough'),
             ('two too ____________', 'few'),
             ('the numbers ____________', 'match')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write them.',
      example='Ask how many there are.  (How many packs are there on the shelf?)',
      how='Use the sentences from the preview page, then the last two about a '
          'line you really count in your own pharmacy.',
      pairs=[('Ask how many there are.', 'How many packs are there on the shelf?'),
             ('Ask about the part pack.', 'How much is left in the part pack?'),
             ('Say what the count found.', 'There are ten packs; the paper says twelve.'),
             ('Name the difference.', 'That is two too few.'),
             ('Say the before-any-story rule.', 'Count it twice before you call it a difference.'),
             ('Report it.', 'A difference of two, counted twice, checked in three '
              'places — reported today.')]),
],

g_point='some, any, much, many, enough, too few — the words that count a shelf',
g_source='the counting sentences on the preview page',
g_rule=['Many and few go with things you count one by one: many packs, too few '
        'packs. Much and little go with what you measure: much liquid, little '
        'left.',
        'Some says there is an amount, in plain sentences: there are some packs '
        'in the basket.',
        'Any lives in questions and no-sentences: are there any in the basket? '
        'There are not any on the bench.',
        'Enough measures against a need: enough for the week’s repeats. Not '
        'enough is a fact about tomorrow, not about the shelf.',
        'How many for packs; how much for what is inside an open bottle. The '
        'shelf is a many place; the bottle is a much place.'],
g_mnemonic_title='FOUR COUNTING WORDS, FOUR JOBS',
g_mnemonic=[('many / few', 'for things counted one by one',
             'Ten packs — two too few.', 'counttriangle'),
            ('much / little', 'for what is measured',
             'How much is left in the bottle?', 'liquidbottle'),
            ('any', 'for questions and no-sentences',
             'Are there any in the basket?', 'basket'),
            ('enough', 'measured against a need',
             'Enough for the week’s repeats?', 'tick')],
g_mnemonic_cap='Count the countable, measure the rest, question with any, and '
               'judge with enough.',
g_mnemonic_note='If you only learn one of the four, learn enough. It is the '
                'question tomorrow asks.',
g_fig=('TWO REPORTS OF ONE SHELF', 'VAGUE',
       ['There are not many left.', 'We have some, I think.',
        'It is mostly fine.', 'We might need more.'],
       'COUNTED',
       ['There are ten packs; the paper says twelve.',
        'Two lines did not match; eight did.',
        'There is enough for this week’s repeats, not for next.',
        'The difference is written and reported today.'],
       'four feelings about a shelf',
       'four numbers, each with its job'),
g_fig_cap='The left column cannot be checked. The right column can be checked '
          'by anybody.',
g_tasks=[
 dict(kind='gap', rubric='Write many, much, any, some, enough or few.',
      example='How many packs are there on the shelf?',
      pairs=[('How ____________ packs are there on the shelf?', 'many'),
             ('How ____________ is left in the part pack?', 'much'),
             ('Are there ____________ packs in the basket?', 'any'),
             ('There are ____________ packs on the bench — three, in fact.', 'some'),
             ('Is there ____________ for the week’s repeats?', 'enough'),
             ('Ten is two too ____________.', 'few')]),
 dict(kind='short', rubric='Turn the soft line into a counted line.',
      example='There are not many left.  →  There are ten packs; the paper says '
              'twelve.',
      pairs=[('There are not many left.',
              'There are ten packs; the paper says twelve.'),
             ('We have some, I think.',
              'There are three on the bench and none in the basket.'),
             ('It is mostly fine.',
              'Eight lines matched; two did not.'),
             ('We might need more.',
              'There is enough for this week, not for next.'),
             ('The bottle is half-ish.',
              'About two hundred millilitres are left in the bottle.'),
             ('A few went missing, probably.',
              'The difference is two packs, counted twice.')]),
 dict(kind='short', rubric='Answer from the count sheet at the start of this '
                           'unit.',
      example='What does the paper say?  (twelve packs)',
      pairs=[('What does the paper say?', 'twelve packs'),
             ('What does the hand say?', 'ten packs'),
             ('What is the difference?', 'two packs short'),
             ('Where do you check first?', 'the basket, the bench, the returns box'),
             ('What happens to the difference?', 'written, dated and reported'),
             ('What never happens to it?', 'it is never guessed away')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right word.',
      example='How many packs are there? — correct',
      pairs=[('How much packs are there on the shelf?', 'many'),
             ('There are too few liquid in the bottle.', 'little'),
             ('Is there any enough for the week?', 'enough'),
             ('Eight lines matched; two did not matched.', 'match'),
             ('There is ten packs on the shelf.', 'are'),
             ('We have not some packs in the basket.', 'any')]),
],

listen_intro='Three recordings. Each one is two minutes or less. Do the task '
             'before you listen, then the task while you listen, then the task '
             'after. The transcripts are at the back of this book, but do not '
             'read them first.',
listening=[
 dict(title='Tuesday’s rolling count', genre='bench count',
      what='a technician counting, a pharmacist checking the sheet',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Ten lines today. I count; you hold the sheet.'),
                  ('R', 'Line one. Paper says eight.'),
                  ('L', 'Hand says eight. Match.'),
                  ('R', 'Line two. Paper says twelve.'),
                  ('L', 'Ten… and ten again on the second count.'),
                  ('R', 'Then that is a difference of two. Written, not '
                        'explained.')],
      conv_note='Six turns. Paper and hand, line by line.',
      conv_cap='The rolling count: one counts, one holds the sheet.',
      fig=F.step_sequence('THE COUNT, IN ORDER',
            ['Print the sheet first — the paper number before the hand number.',
             'One counts, one holds the sheet. The counter does not see the '
             'paper number.',
             'Any mismatch is counted twice before it is called a difference.',
             'Differences are written and dated — not explained at the shelf.',
             'The sheet is signed off, and the differences go to the '
             'pharmacist.'],
            stop_points=[3],
            note='The marked step keeps counts honest: stories come later, '
                 'numbers come now.'),
      fig_cap='Five steps. The counter counts blind — that is the whole trick.',
      script=[('Samir', 'Ten lines today. I count; you hold the sheet.'),
              ('Rosa', 'And you do not see my numbers. Line one. Count it.'),
              ('Samir', 'Eight packs. All full.'),
              ('Rosa', 'Paper says eight. Match. Line two.'),
              ('Samir', 'Ten packs.'),
              ('Rosa', 'Count it again, please.'),
              ('Samir', 'Ten again. Why — what does the paper say?'),
              ('Rosa', 'Twelve. That is a difference of two.'),
              ('Samir', 'Shall I check the basket?'),
              ('Rosa', 'After the count. First we finish the ten lines.'),
              ('Samir', 'Line three. One part pack — I make it fourteen '
               'tablets left.'),
              ('Rosa', 'Paper says fourteen. Match. Line four.'),
              ('Samir', 'Six packs, and one of them is damp at the corner.'),
              ('Rosa', 'Six matches.'),
              ('Rosa', 'The damp one comes off the shelf. Write it on the sheet.'),
              ('Samir', 'Lines five to nine…'),
              ('Rosa', 'All matched. Last line. Paper says twenty.'),
              ('Samir', 'Twenty-one.'),
              ('Rosa', 'Count it again.'),
              ('Samir', 'Twenty-one again. One too many.'),
              ('Rosa', 'Then we have two differences.'),
              ('Rosa', 'Two too few, one too many. Both written.'),
              ('Samir', 'Now the basket?'),
              ('Rosa', 'Now the basket, the bench and the returns box.'),
              ('Rosa', 'For the short line only.'),
              ('Samir', 'Two packs in the basket, waiting on a prescription.'),
              ('Rosa', 'Then the short line matches after all. I write: '
               'found in basket.'),
              ('Samir', 'And the line with one too many?'),
              ('Rosa', 'No story explains an extra pack today.'),
              ('Rosa', 'It stays a difference, reported to me.'),
              ('Rosa', 'I look at the movement tomorrow.'),
              ('Samir', 'Sheet signed?'),
              ('Rosa', 'Signed and dated. Ten lines, one real difference, '
               'twelve minutes.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose how a good count works.',
          how='You have not heard it yet. Guess from the figure, then listen '
              'and find out.',
          example='The counter   a) sees the paper number   b) counts blind   '
                  'c) guesses.   Answer: b',
          bank=['counting blind', 'counting twice', 'the basket', 'the '
                'signature'],
          bank_head='The four habits this recording shows',
          pics=['counttriangle', 'basket', 'form', 'tick'],
          pairs=[('The counter does not see   a) the shelf   b) the paper '
                  'number   c) the packs', 'b'),
                 ('A mismatch is counted   a) once   b) twice   c) ten times', 'b'),
                 ('The basket is checked   a) before the count   b) after the '
                  'count   c) never', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing number or '
                       'word.',
               example='Paper says twelve.',
               pairs=[('Paper says ____________. That is a difference of two.', 'twelve'),
                      ('One part pack — I make it ____________ tablets left.', 'fourteen'),
                      ('The ____________ one comes off the shelf.', 'damp'),
                      ('Twenty-one. One too ____________.', 'many'),
                      ('Two packs in the ____________, waiting on a '
                       'prescription.', 'basket'),
                      ('Ten lines, one real difference, ____________ minutes.', 'twelve')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='How many lines were counted?  (ten)',
               pairs=[('How many lines were counted?', 'ten'),
                      ('Where were the two missing packs?', 'in the basket'),
                      ('What happened to the damp pack?', 'off the shelf, noted'),
                      ('Which difference stayed real?', 'one too many'),
                      ('Who looks at the movement tomorrow?', 'Rosa')])),
 dict(title='Reading the movement', genre='colleague exchange',
      what='the pharmacist walking the technician through yesterday’s extra '
           'pack',
      speakers=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'Yesterday’s extra pack. Let us read the movement.'),
                  ('R', 'In: the delivery, Tuesday. Twelve packs.'),
                  ('L', 'Out: nine prescriptions this week.'),
                  ('R', 'So the paper should say… ah. The delivery was '
                        'twelve, but the order said ten.'),
                  ('L', 'And nobody changed the paper. The extra pack was '
                        'real.'),
                  ('R', 'So the shelf was right and the paper was wrong.')],
      conv_cap='The movement: everything in, everything out, since the last '
               'count.',
      fig=F.mini_table('THE MOVEMENT, READ ALOUD',
            ['Line', 'In', 'Out', 'Paper should say'],
            [['Monday', 'opening: 18', '—', '18'],
             ['Tuesday', 'delivery: +12 (order said +10)', 'prescriptions: −3',
              '27 — but the paper added 10'],
             ['Wednesday', '—', 'prescriptions: −4', '23 on paper, 25 real'],
             ['Thursday', '—', 'prescriptions: −2', '21 on paper, 23 real — '
              'minus 2 sold: 21… count says 21+? ']],
            highlight=[1]),
      fig_cap='The movement finds the day the paper went wrong: the delivery '
              'that was bigger than its order.',
      script=[('Rosa', 'Yesterday’s extra pack. Before any story, we read '
               'the movement.'),
              ('Samir', 'From the last count?'),
              ('Rosa', 'From the last count. Opening number first.'),
              ('Samir', 'Last Monday we counted eighteen, and it matched.'),
              ('Rosa', 'Good. Now everything in.'),
              ('Samir', 'One delivery, Tuesday. The tote held twelve packs.'),
              ('Rosa', 'And what did the order say?'),
              ('Samir', 'The order said ten. The note said ten as well.'),
              ('Rosa', 'So two more arrived than the papers asked for.'),
              ('Rosa', 'Did anybody change the paper number?'),
              ('Samir', 'No. The screen added ten, because the note said '
               'ten.'),
              ('Rosa', 'There is our extra pack — two of them, in fact.'),
              ('Rosa', 'Now everything out.'),
              ('Samir', 'Nine prescriptions since Monday. All written.'),
              ('Rosa', 'Eighteen, plus twelve real, minus nine — the shelf '
               'should hold twenty-one.'),
              ('Samir', 'And the count said twenty-one. The shelf was right '
               'all along.'),
              ('Rosa', 'The shelf is usually right. Paper is where mistakes '
               'live.'),
              ('Samir', 'So we adjust the paper?'),
              ('Rosa', 'I adjust the paper — plus two.'),
              ('Rosa', 'The reason: delivery bigger than order, note wrong.'),
              ('Samir', 'And tell the wholesaler?'),
              ('Rosa', 'Yes. Two packs arrived that we never ordered.'),
              ('Rosa', 'Their note did not show them.'),
              ('Rosa', 'They will want to know as much as we did.'),
              ('Samir', 'What if the movement had not explained it?'),
              ('Rosa', 'Then the difference would stand in the record.'),
              ('Rosa', 'Unexplained, with my name next to it.'),
              ('Samir', 'You would sign an unexplained difference?'),
              ('Rosa', 'Better an honest question mark than a tidy story.'),
              ('Rosa', 'The next count watches that line more closely.'),
              ('Rosa', 'Most question marks answer themselves within a month.'),
              ('Samir', 'Movement first, story second.'),
              ('Rosa', 'Always. The numbers remember; people only think '
               'they do.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose where the mistake will be.',
          how='The lecture of this unit is hiding in one answer. Decide, then '
              'listen.',
          example='Mistakes usually live   a) on the shelf   b) on paper   '
                  'c) nowhere.   Answer: b',
          bank=['the opening number', 'everything in', 'everything out', 'the '
                'adjustment'],
          bank_head='The four parts of the movement',
          pics=['counttriangle', 'van', 'prescription', 'pen'],
          pairs=[('The movement starts from   a) today   b) the last count   '
                  'c) January', 'b'),
                 ('The extra packs came from   a) theft   b) a delivery bigger '
                  'than its order   c) the basket', 'b'),
                 ('Who adjusts the paper?   a) anyone   b) the pharmacist, with '
                  'a reason   c) the driver', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing number or '
                       'word.',
               example='Last Monday we counted eighteen.',
               pairs=[('Last Monday we counted ____________, and it matched.', 'eighteen'),
                      ('The tote held ____________ packs.', 'twelve'),
                      ('The order said ____________. The note said the same.', 'ten'),
                      ('____________ prescriptions since Monday.', 'Nine'),
                      ('I adjust the paper — plus two, with the ____________.', 'reason'),
                      ('Better an honest question mark than a tidy ____________.', 'story')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='Where did the mistake live?  (on paper)',
               pairs=[('Where did the mistake live?', 'on paper'),
                      ('What hid the two extra packs?', 'the note that said ten'),
                      ('What should the shelf hold?', 'twenty-one'),
                      ('Who adjusts, and with what?', 'the pharmacist, with a reason'),
                      ('What happens to an unexplained difference?', 'it stands, signed, and is watched')])),
 dict(title='Reporting the difference that stays', genre='colleague handover',
      what='the pharmacist reporting an unexplained difference to the manager',
      speakers=['Rosa Almeida', 'Petra Horakova'],
      conv_lines=[('L', 'One difference from this week will not close.'),
                  ('R', 'Tell it to me as numbers first.'),
                  ('L', 'Paper eleven, hand nine, counted twice, three places '
                        'checked.'),
                  ('R', 'Movement?'),
                  ('L', 'Read twice. It explains nothing.'),
                  ('R', 'Then it goes in the book as it is — and we watch the '
                        'line.')],
      conv_cap='An unexplained difference, reported without a story.',
      fig=F.form_annotated('THE REPORT OF A DIFFERENCE', 'DIFFERENCE  ·  LINE 7',
            [('Numbers', 'paper 11, hand 9 — two too few'),
             ('Checked', 'counted twice; basket, bench, returns box — nothing'),
             ('Movement', 'read twice; in and out both match the papers'),
             ('Story', 'none offered — and none invented'),
             ('Next', 'the line joins the weekly count; recount Friday'),
             ('Signed', 'R. Almeida, Thursday')],
            callouts=[(3, 'the hardest line to leave empty — and the most '
                          'honest'),
                      (4, 'watching is an action; guessing is not')]),
      fig_cap='Six lines. The empty story line is the discipline of the whole '
              'unit.',
      script=[('Rosa', 'One difference from this week will not close.'),
              ('Rosa', 'You should hear it before Friday.'),
              ('Petra', 'Tell it to me as numbers first. Stories after, if at '
               'all.'),
              ('Rosa', 'Line seven. Paper says eleven; the hand says nine.'),
              ('Petra', 'Counted how?'),
              ('Rosa', 'Twice, by Samir, blind. Then once by me. Nine every '
               'time.'),
              ('Petra', 'Places checked?'),
              ('Rosa', 'Basket, bench, returns box. Nothing of that line '
               'anywhere.'),
              ('Petra', 'The movement?'),
              ('Rosa', 'Read twice. Everything in matches the orders; '
               'everything out matches the prescriptions.'),
              ('Petra', 'So the papers agree with each other.'),
              ('Petra', 'And the shelf disagrees with all of them.'),
              ('Rosa', 'By two packs. And I have no story.'),
              ('Petra', 'Good.'),
              ('Rosa', 'Good?'),
              ('Petra', 'A difference with no story is a fact.'),
              ('Petra', 'A guessed story buries the fact under a guess.'),
              ('Petra', 'Which one do you want to find next year?'),
              ('Rosa', 'The fact.'),
              ('Petra', 'So it goes in the book exactly as you said it.'),
              ('Petra', 'Numbers, checks, movement, no story. What is next?'),
              ('Rosa', 'The line joins the weekly count.'),
              ('Rosa', 'Recount on Friday, and the Friday after.'),
              ('Petra', 'And if two more go missing by then?'),
              ('Rosa', 'Then the watching has told us something.'),
              ('Rosa', 'The book shows a pattern — dates, numbers, no guesses.'),
              ('Petra', 'And if nothing more moves?'),
              ('Rosa', 'Then an old mistake most likely showed itself once.'),
              ('Rosa', 'And the line goes back to its month.'),
              ('Petra', 'Either way the book carries it.'),
              ('Petra', 'Sign it, date it, and thank Samir for counting blind.'),
              ('Rosa', 'He counts; I hold the sheet. That part we never '
               'swap.'),
              ('Petra', 'The best counting rule we have.'),
              ('Petra', 'Friday, then — with the same line first.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what makes a report strong.',
          how='Think about what Petra will ask for. Decide, then listen.',
          example='A difference is reported as   a) a story   b) numbers '
                  'first   c) a feeling.   Answer: b',
          bank=['numbers first', 'the checks', 'the movement', 'no story'],
          bank_head='The four parts Petra asks for',
          pics=['counttriangle', 'basket', 'form', 'speech'],
          pairs=[('Petra wants to hear   a) who is to blame   b) the numbers '
                  'first   c) a guess', 'b'),
                 ('A difference with a guessed story is   a) tidier   b) a fact '
                  'buried under a guess   c) closed', 'b'),
                 ('The next step for the line is   a) forgetting it   '
                  'b) joining the weekly count   c) hiding it', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Tell it to me as numbers first.',
               pairs=[('Tell it to me as ____________ first.', 'numbers'),
                      ('Twice, by Samir, ____________.', 'blind'),
                      ('Everything in matches the ____________.', 'orders'),
                      ('A difference with no story is a ____________.', 'fact'),
                      ('The line joins the ____________ count.', 'weekly'),
                      ('He counts; I hold the ____________.', 'sheet')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='What are the numbers?  (paper 11, hand 9)',
               pairs=[('What are the numbers?', 'paper 11, hand 9'),
                      ('How many times was it counted?', 'three times in all'),
                      ('What did the movement explain?', 'nothing'),
                      ('Why is no story good?', 'a fact beats a buried guess'),
                      ('What happens on Friday?', 'the line is recounted first')])),
],

speaking=[
 dict(title='Counting one line out loud', genre='scripted model',
      rubric='Run one count line: the question, the hand number, the match or '
             'the difference.',
      how='Work in pairs: one holds the sheet, one counts blind. Run the model, '
          'then three invented lines. Swap roles for three more.',
      model=[('Sheet', 'Line two. Count it, please.'),
             ('You', 'Ten packs. All full.'),
             ('Sheet', 'Count it again, please.'),
             ('You', 'Ten again.'),
             ('Sheet', 'Paper says twelve. That is a difference of two.'),
             ('You', 'Written, not explained. Next line.')],
      conv=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Line two. Count it, please.'),
                  ('R', 'Ten packs. All full.'),
                  ('L', 'Count it again, please.'),
                  ('R', 'Ten again.')],
      frame=[['Change this', 'To this'],
             ['ten packs', 'another number'],
             ['twelve', 'another paper number'],
             ['a difference of two', 'a match'],
             ['next line', 'last line — sign the sheet']],
      fig=F.phrase_box('THE COUNT LINE, SPOKEN', [
          ('The ask', ['Line two. Count it, please.']),
          ('The hand number', ['Ten packs. All full.']),
          ('The second count', ['Count it again, please. — Ten again.']),
          ('The result', ['Match.', 'That is a difference of two — written, '
                           'not explained.'])]),
      fig_cap='Four moves per line. The counter never hears the paper number '
              'first.',
      checklist=['the counter counted blind',
                 'every mismatch was counted twice',
                 'the difference was named as a number: two too few',
                 'no story was told at the shelf']),
 dict(title='The counting questions', genre='substitution drill',
      rubric='Ask and answer the four counting questions about one real line.',
      how='Your partner answers from an invented shelf. Use how many, how much, '
          'any and enough — all four. Then swap. The third time, ask them '
          'about a line in your own pharmacy.',
      model=[('You', 'How many packs are there on the shelf?'),
             ('Partner', 'Nine full packs and one part pack.'),
             ('You', 'How much is left in the part pack?'),
             ('Partner', 'Fourteen tablets.'),
             ('You', 'Are there any in the basket or the returns box?'),
             ('Partner', 'None in either. — And yes: enough for the week’s '
              'repeats.')],
      frame=[['Change this', 'To this'],
             ['packs', 'bottles'],
             ['fourteen tablets', 'another amount'],
             ['the basket', 'the bench'],
             ['the week’s repeats', 'the weekend']],
      fig=F.step_sequence('THE FOUR QUESTIONS, IN ORDER',
            ['How many — the shelf’s own number.',
             'How much — inside any open pack.',
             'Any — the other places: basket, bench, returns.',
             'Enough — the only question about tomorrow.'],
            stop_points=[4],
            note='The marked question is the one patients feel: enough, or '
                 'not.'),
      fig_cap='Four questions. Three count today; the fourth protects '
              'tomorrow.',
      checklist=['how many went with packs, how much with what is inside',
                 'any appeared in the question about other places',
                 'enough was measured against a real need',
                 'every answer was a number, not a feeling']),
 dict(title='Reporting a difference, whole', genre='role-play with a task',
      rubric='Report one difference to the pharmacist: numbers, checks, '
             'movement, no story.',
      how='Student A reports, Student B is the pharmacist and asks for each '
          'missing part. Run card 1, swap, run card 2. The third time, invent '
          'a difference from your own pharmacy’s busiest line.',
      model=[('You', 'Line seven. Paper says eleven; the hand says nine.'),
             ('You', 'Counted twice, blind, and once more by me.'),
             ('You', 'Basket, bench and returns box checked — nothing.'),
             ('You', 'The movement is read twice and explains nothing.'),
             ('You', 'I have no story, and I am not inventing one.'),
             ('You', 'The line joins the weekly count; recount Friday.')],
      conv=['Rosa Almeida', 'Petra Horakova'],
      conv_lines=[('L', 'Paper eleven, hand nine, counted twice.'),
                  ('R', 'Movement?'),
                  ('L', 'Read twice. It explains nothing.'),
                  ('R', 'Then it goes in the book as it is.')],
      conv_cap='The report: facts standing on their own feet.',
      cards=[dict(who='Difference card 1', brief='Paper 11, hand 9. Checks '
                  'empty, movement explains nothing. An honest unexplained '
                  'difference.'),
             dict(who='Difference card 2', brief='Paper 20, hand 21 — one too '
                  'many. The movement shows a delivery of twelve against an '
                  'order of ten: the paper is wrong, not the shelf.')],
      fig=F.exchange('THE REPORT', 'THE REPORTER',
            ['Numbers first: paper, hand, difference.',
             'The checks: twice, blind, three places.',
             'The movement: read, and what it says.',
             'The next step: watch, or adjust with a reason.'],
            'THE PHARMACIST',
            ['Hears numbers before stories.', 'Asks for any missing check.',
             'Decides: adjust, or let the difference stand.',
             'Signs — and thanks the blind counter.'],
            note='A difference crosses the room as numbers, or it does not '
                 'cross at all.'),
      fig_cap='What each side does, in order.',
      checklist=['numbers came before everything',
                 'the three checks were named',
                 'the movement was read, not imagined',
                 'card 2 ended with an adjustment and its reason',
                 'no story was invented anywhere']),
],

reading=[
 dict(title='Why the counter counts blind', genre='notice',
      fig=F.form_annotated('THE COUNTING RULES, ON THE WALL', 'STOCK COUNT  ·  '
            'HOUSE RULES',
            [('Two people', 'one counts, one holds the sheet'),
             ('Blind', 'the counter never hears the paper number first'),
             ('Twice', 'every mismatch is counted again before it is a '
              'difference'),
             ('Three places', 'basket, bench, returns box — after the count, '
              'not during'),
             ('No stories', 'differences are written and dated, never '
              'explained at the shelf'),
             ('Signed', 'a count without a name is not a count')],
            callouts=[(1, 'the rule everything else stands on'),
                      (4, 'the shelf is for numbers; the office is for '
                          'stories')]),
      fig_cap='Six rules on the wall. The first one does most of the work.',
      pre=dict(rubric='Look at the rules. Find two things before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What does the counter never hear first?',
                      'When are the three places checked?']),
      text=[
       'Every pharmacy counts its stock. In most places one person holds the '
       'sheet, reads the paper number, and then looks at the shelf to check '
       'it. The rules on this wall exist because that easy way has a quiet '
       'problem. The number you wait for is the number you find.',
       'A counter who knows the paper says twelve will often see twelve. Not '
       'because they are lazy — because they are human. The eye counts to '
       'ten, something stops it, and the count starts again kindly. The hand '
       'finds twelve because the head expects twelve. The sheet matches all '
       'year. Then one day a line is suddenly, seriously short.',
       'So the first rule buys honest numbers cheaply: two people, and the '
       'one who counts does not see the sheet. Now the hand number stands on '
       'its own. When it matches the paper, the match means something. When '
       'it does not, you count it twice — that is the second rule, because '
       'fingers slip and boxes hide behind boxes.',
       'The three places — the basket, the bench, the returns box — wait '
       'until the count is finished. If you check them during the count, '
       'they become a way to make numbers match. If you check them after, '
       'they are what they should be: the first honest answers. Two packs '
       'in the basket, waiting on a half-made prescription, close most '
       'short lines in thirty seconds.',
       'The no-stories rule is the hardest and the most important. A '
       'difference found at the shelf invites a guess — the new assistant, '
       'the busy Saturday. A guess told at the shelf becomes, by Friday, a '
       'fact that nobody checked. So: numbers and dates at the shelf. The '
       'explaining happens later, in the office.',
       'And the name, always. A count with a name on it can be asked a '
       'question next month. A count without one is only talk about the '
       'shelf.'],
      source=('Stock counting commonly uses independent counts and documented '
              'discrepancies.',
              'General professional guidance, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What is the natural method’s fault?  (you find the '
                       'number you expect)',
               pairs=[('What is the natural method’s fault?', 'you find the number you expect'),
                      ('What does blind counting make?', 'the hand number an independent fact'),
                      ('Why count a mismatch twice?', 'fingers slip and boxes hide'),
                      ('When are the three places checked?', 'after the count'),
                      ('What happens to shelf guesses by Friday?', 'they become facts nobody checked'),
                      ('What is a count without a name?', 'a rumour about the shelf')])},
      post=dict(kind='short', rubric='Why is it done this way? Answer in a few '
                                     'words.',
               example='Why blind?  (the expected number is the found number)',
               pairs=[('Why blind?',
                       'expecting a number makes you find it'),
                      ('Why are the three places left until after?',
                       'during the count they become a way to force matches'),
                      ('Why no stories at the shelf?',
                       'an unchecked guess hardens into a fact'),
                      ('Why sign it?',
                       'a named count can be questioned later')])),
 dict(title='One difference, followed to its end', genre='record',
      fig=F.mini_table('THE LIFE OF ONE DIFFERENCE',
            ['Day', 'What happened', 'What was written'],
            [['Tuesday', 'count: paper 11, hand 9', 'difference of two; checks '
              'empty'],
             ['Tuesday', 'movement read twice', 'explains nothing; no story'],
             ['Thursday', 'reported to the manager', 'numbers, checks, '
              'movement, signed'],
             ['Friday', 'recount: hand 9', 'unchanged; watching continues'],
             ['next Friday', 'recount: hand 9', 'unchanged two weeks'],
             ['month end', 'an old return surfaces, two packs, wrongly '
              'shelved in January', 'difference closed, with its real story']],
            highlight=[5]),
      fig_cap='Six rows, four weeks. The real story arrived on its own — '
              'because nobody invented one earlier.',
      pre=dict(rubric='Look at the table. Find three things.',
               how='Twenty seconds. You will read about them next.',
               items=['what the movement explained', 'how often the line was '
                      'recounted', 'where the real story came from']),
      text=[
       'This is the story of one small difference: two packs, missing on a '
       'Tuesday, explained a month later. It ended well because of what was '
       'NOT done on the first day.',
       'Tuesday found the gap. Paper eleven, hand nine, counted blind and '
       'counted twice. The three places had nothing. The movement was read '
       'twice, and it explained nothing: orders in and prescriptions out all '
       'matched their papers. The team had facts and no story.',
       'Writing nothing but the facts was hard. There were easy guesses '
       'near at hand — a new assistant had started; a Saturday had been '
       'wild. Each guess was cheap, and nobody had checked any of them. '
       'Each one would have sat in the book looking like information. The '
       'empty story line kept the book honest. And it kept the watching '
       'going, because a difference with a story feels closed, and a '
       'closed difference stops being looked at.',
       'The Friday recounts were quiet work. The same line, counted first '
       'each week, and the hand said nine every time. Two weeks of still '
       'numbers told their own small story: nothing was going missing now. '
       'Whatever happened was old news by the first count.',
       'Then the month-end tidy reached the old returns box, and there they '
       'were: two packs of the right line. They came back in January and '
       'went onto the shelf by mistake for a week. The paper counted them '
       'in. Then they moved to returns, and nobody told the paper. A small, '
       'human, two-step mistake, nearly a year old. The difference closed '
       'with its real story, dated and signed.',
       'Now think of the other road. Tuesday writes “probably the busy '
       'Saturday”, and the book looks tidy. The watching stops. The January '
       'mistake stays unseen, and the weak step in the returns steps '
       'stays free to happen again. The empty line was not a weakness. It '
       'was the only road to the real answer.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What did Tuesday’s team have?  (facts and no story)',
               pairs=[('What did Tuesday’s team have?', 'facts and no story'),
                      ('Why were the guesses dangerous?', 'cheap, and nobody had checked them'),
                      ('What did the Friday recounts show?', 'nothing was leaking now'),
                      ('Where were the packs?', 'the returns box archive, since January'),
                      ('How old was the mistake?', 'eleven months'),
                      ('What did the empty line protect?', 'the watching, and the real story')])},
      post=dict(kind='short', rubric='What is wrong? Write the honest version.',
               example='“Probably the busy Saturday.”  (No story — the checks '
                       'and the movement, written as found.)',
               pairs=[('“Probably the busy Saturday.”',
                       'no story: the checks and the movement, as found'),
                      ('“Closed: new assistant error.”',
                       'unchecked guesses do not close differences'),
                      ('“Stopped recounting — it was explained.”',
                       'watching continues until the real story arrives'),
                      ('“Found the packs; no need to write how.”',
                       'the real story is written, dated and signed — it fixes '
                       'the routine')])),
 dict(title='Why some lines are counted more often', genre='professional '
            'guidance',
      fig=F.step_sequence('WHICH LINES GET COUNTED MOST',
            ['The busy lines: they move daily, so their paper drifts fastest.',
             'The expensive lines: a small difference is a large number.',
             'The lines with rules of their own: counted on their own book, '
             'on their own clock.',
             'The lines that have differed before: watching is an action.',
             'Everything else: the rolling count reaches it in its month.'],
            stop_points=[3],
            note='The marked row points at Unit 6, where the register has its '
                 'own law.'),
      fig_cap='Five groups, five rhythms. Counting effort follows risk.',
      pre=dict(rubric='Answer from what you do now.',
               how='One minute with your partner. Then compare with the '
                   'counting timing in your own pharmacy.',
               items=['Which lines does your pharmacy count most often?',
                      'Who decides the counting timing — and is it written '
                      'down?']),
      text=[
       'A pharmacy that counted every line every day would do nothing else. '
       'One that counted everything once a year would learn about its '
       'differences a year late. Between the two sits the rolling count: a '
       'few lines every day, so that every line is counted in its month. '
       'And inside the rolling count sits a question: which lines should be '
       'counted most often?',
       'First, the busy lines. A line that moves ten times a day gives the '
       'paper ten chances a day to drift away from the shelf. A missed '
       'scan here, a double scan there. Busy lines are counted weekly, and '
       'their differences are usually small, young and easy to explain. A '
       'difference of one, three days old, takes minutes to find in the '
       'movement. The same line, left for a year, is past explaining.',
       'Second, the costly lines. Two packs of something cheap is a small '
       'thing. Two packs of the dearest line in the fridge is serious '
       'money. Where the money is big, the counting is often.',
       'Third — and this unit only points at them — the lines with their '
       'own law. Some medicines are counted in their own register, on '
       'their own clock, and a difference there is a far more serious '
       'thing. Unit 6 is their own unit.',
       'Fourth, the recently wrong. A line that gave an unexplained '
       'difference joins the weekly count. Not as punishment — as method. '
       'Watching is how an honest counter looks for answers. Two quiet '
       'weeks usually send the line back to its month; a second difference '
       'turns a question mark into a pattern, with dates.',
       'Who sets this timing is written in each pharmacy’s own rules. The '
       'idea travels everywhere: counting follows risk. '
       'How much a line moves, what it costs, what law sits on it, and '
       'what it did last month.'],
      source=('Cyclical stock counting prioritises high-movement and '
              'high-risk lines.',
              'General professional guidance, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='Why are busy lines counted weekly?  (their paper '
                       'drifts fastest)',
               pairs=[('Why are busy lines counted weekly?', 'their paper drifts fastest'),
                      ('Why are costly lines counted often?', 'where the money is big, the counting is often'),
                      ('Which lines have their own register?', 'the ones with their own law — Unit 6'),
                      ('Why does a wrong line join the weekly count?', 'watching is the honest investigation'),
                      ('What four reasons set the timing?', 'movement, value, law, recent history'),
                      ('What is wrong with “we always count Tuesdays”?', 'habit explains and protects nothing')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the fix in six '
                 'words or fewer.',
          how='Then say which of the five groups your own pharmacy counts '
              'most carefully.',
          example='Counting effort follows risk.  —  true',
          bank=['busy lines weekly', 'value earns frequency', 'some lines '
                'have their own law', 'wrong lines are watched', 'habit is '
                'not a reason'],
          bank_head='What the reading said, in five lines',
          pics=['counttriangle', 'balance', 'form', 'tick'],
          pairs=[('Every line deserves the same counting timing.',
                  'false — effort follows risk'),
                 ('Busy lines drift fastest, so they are counted most.', 'true'),
                 ('The register lines follow the ordinary count.',
                  'false — their own book, their own law'),
                 ('A recently wrong line is left alone to recover.',
                  'false — it joins the weekly count'),
                 ('“We have always done Tuesdays” is a good reason.',
                  'false — habit explains nothing')])),
],

writing=[
 dict(title='The count record for Tuesday', genre='count record',
      rubric='Write the record of Tuesday’s rolling count from listening 1.',
      how='Ten lines counted; one difference closed by the basket; one that '
          'stayed. Numbers, checks, no stories.',
      fig=F.form_annotated('THE COUNT RECORD', 'ROLLING COUNT  ·  TUESDAY',
            [('Counted', 'ten lines, blind, by S. Haddad; sheet held by R. '
              'Almeida'),
             ('Matched', 'eight lines first time'),
             ('Closed', 'line 2: short by two — found in basket, half-made '
              'prescription'),
             ('Standing', 'line 10: one too many, counted twice — movement to '
              'be read'),
             ('Also', 'one damp pack off the shelf, noted'),
             ('Signed', 'R. Almeida, Tuesday, 12 minutes')],
            callouts=[(3, 'a standing difference is a fact, and that is fine'),
                      (5, 'the time taken is part of the record — twelve '
                          'minutes, honestly spent')]),
      fig_cap='Six lines for ten minutes of counting. Next Tuesday reads it in '
              'twenty seconds.',
      model=['Counted: ten lines, blind, by S. Haddad; sheet held by R. '
             'Almeida.',
             'Matched: eight lines first time.',
             'Closed: line 2 short by two — found in basket with a half-made '
             'prescription.',
             'Standing: line 10 one too many, counted twice; movement to be '
             'read Wednesday.',
             'Also: one damp pack removed from the shelf and noted.',
             'Signed: R. Almeida, Tuesday. Twelve minutes.'],
      scaffold=['Counted — who, how many lines, blind or not:', 'Matched:',
                'Closed, with where it was found:', 'Standing, with the next '
                'step:', 'Also:', 'Signed:'],
      checklist=['the blind method is stated',
                 'the closed difference carries its finding place',
                 'the standing difference carries its next step, not a story',
                 'the signature and the time close it']),
 dict(title='The adjustment, with its reason', genre='record entry',
      rubric='Write the adjustment entry for the extra packs from listening 2.',
      how='The paper moves to the shelf’s number. The reason is the whole '
          'entry.',
      fig=F.form_annotated('THE ADJUSTMENT', 'ADJUSTMENT  ·  LINE 10',
            [('Paper was', '19'), ('Hand is', '21'),
             ('Adjusted', 'paper set to 21, plus two'),
             ('Reason', 'Tuesday delivery held 12 against an order and note of '
              '10; screen added 10'),
             ('Told', 'the wholesaler, Wednesday — two unordered packs on '
              'their note'),
             ('By', 'R. Almeida — adjustments are the pharmacist’s pen only')],
            callouts=[(3, 'the reason is checkable: order, note, tote'),
                      (5, 'who may adjust is a rule, not a habit')]),
      fig_cap='Six lines. An adjustment without a reason is just a number '
              'painted over.',
      model=['Paper was 19; the hand count is 21, twice confirmed.',
             'Adjusted: paper set to 21 (plus two).',
             'Reason: Tuesday’s delivery held twelve packs against an order '
             'and note of ten; the screen added ten.',
             'Told: the wholesaler, Wednesday morning — two unordered packs '
             'arrived under their note.',
             'By R. Almeida. Adjustments are made by the pharmacist only.'],
      scaffold=['Paper was / hand is:', 'Adjusted to, and by how much:',
                'Reason, checkable:', 'Who was told, and when:', 'By — and the '
                'rule:'],
      checklist=['the adjustment moves paper to shelf, never the other way',
                 'the reason can be checked against order, note and tote',
                 'the wholesaler is told about their own note’s error',
                 'the pharmacist’s-pen rule is stated']),
 dict(title='The note that keeps the next count honest', genre='notice',
      rubric='Write the four-line note for the counting folder: how we count '
             'here.',
      how='A new colleague counts next Tuesday. Your four lines are all they '
          'get.',
      fig=F.form_annotated('HOW WE COUNT HERE', 'FOR THE COUNTING FOLDER',
            [('Two people', 'one counts blind; one holds the sheet'),
             ('Twice', 'every mismatch is recounted before it is a difference'),
             ('After', 'then the basket, the bench, the returns box'),
             ('Never', 'no stories at the shelf — numbers, dates, names')],
            callouts=[(0, 'blind is the rule everything stands on'),
                      (3, 'the office is for stories; the shelf is for '
                          'numbers')]),
      fig_cap='Four lines for a new counter. The method survives the handover.',
      model=['Two people: one counts and never sees the sheet; one holds the '
             'sheet and never touches the packs.',
             'Every mismatch is counted twice before anybody calls it a '
             'difference.',
             'Only after the count: the basket, the bench, the returns box.',
             'No stories at the shelf. Numbers, dates and names — the '
             'explaining happens later, in the office, with the movement '
             'open.'],
      scaffold=['Two people:', 'Twice:', 'After:', 'Never:'],
      checklist=['the blind rule is first and plain',
                 'the recount rule is there',
                 'the three places wait until after',
                 'the no-stories rule ends it']),
],

review_intro='Five activities, one for each skill. None of them repeats a task '
             'you have already done: the words are the same, the sentences are '
             'new. Do them in order. They take twenty minutes.',
review=[
 dict(skill='reading', title='The difference, in order',
   kind='order', rubric='Put the six moments of one difference in the order '
                        'they happen.',
   how='Then say which moment is most often done too early in real life, and '
       'what that costs.',
   example='The line is counted blind, and counted twice.  —  1',
   bank=['the count', 'the places', 'the movement', 'the report', 'the '
         'watching', 'the close'],
   bank_head='The six moments these lines belong to',
   pics=['counttriangle', 'basket', 'form', 'tick'],
   pairs=[('The line is counted blind, and counted twice.', '1'),
          ('The basket, the bench and the returns box are checked.', '2'),
          ('The movement is read in the office.', '3'),
          ('The difference is reported: numbers, checks, no story.', '4'),
          ('The line joins the weekly count and is watched.', '5'),
          ('The real story surfaces and the difference closes, signed.', '6')],
   fig=F.step_sequence('ONE DIFFERENCE, SIX MOMENTS',
     ['Counted, blind, twice.', 'The three places, after.', 'The movement, '
      'read.', 'Reported as numbers.', 'Watched weekly.', 'Closed by its '
      'real story.'],
     stop_points=[4],
     note='The marked step is where patience lives — and where guessing '
          'usually wins instead.'),
   fig_cap='The six moments, once they are in the right order.'),
 dict(skill='listening', title='Four things from 5.2 that you did not write '
                               'down',
   kind='choice', rubric='Listen to 5.2 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These are '
       'not the questions you answered in part 5.',
   example='The movement starts from   a) today   b) the last count   c) '
           'Monday.   Answer: b',
   bank=['the opening number', 'the screen', 'the question mark', 'the thanks'],
   bank_head='The four small things to listen for this time',
   pics=['counttriangle', 'screen', 'form', 'speech'],
   pairs=[('The last count’s opening number was   a) eighteen   b) twelve   '
           'c) twenty-one', 'a'),
          ('The screen added ten because   a) the note said ten   b) it '
           'guessed   c) Samir typed it', 'a'),
          ('Rosa would sign   a) only tidy stories   b) an honest question '
           'mark   c) nothing', 'b'),
          ('Most question marks   a) stay forever   b) answer themselves '
           'within a month   c) are lost', 'b')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the extra packs', 'what the screen trusted'],
      ['the adjustment', 'what Rosa would sign'],
      ['the wholesaler call', 'what happens to question marks']]),
   fig_cap='The same recording, listened to for different things.'),
 dict(skill='speaking', title='The colleague who wants a story',
   rubric='Hold the no-story line against a colleague who wants the book to '
          'look tidy.',
   how='Student B says: “Just write ‘probably the busy Saturday’ — it looks '
       'better than a question mark.” You hold the line: why the empty story '
       'line protects the book, the watching and the real answer. Three '
       'minutes, then swap.',
   model=[('Partner', 'Just write “probably the busy Saturday”. It looks '
           'better than a question mark.'),
          ('You', 'It looks better and it checks worse.'),
          ('You', 'A guessed story sits in the book dressed as information.'),
          ('You', 'And a difference with a story feels closed — so the '
           'watching stops.'),
          ('You', 'The question mark keeps the line on the weekly count '
           'until the real story surfaces.'),
          ('Partner', 'And if it never surfaces?'),
          ('You', 'Then the book says exactly that — and says it honestly.')],
   checklist=['the tidy story was named as unchecked, not as wrong',
              'the closed-feeling danger was explained',
              'the watching was defended as the honest investigation',
              'the colleague was answered, not defeated'],
   fig=F.conversation('THE QUESTION MARK, DEFENDED',
     dict(name='You', role='holding the record honest', skin='3', hair='brown',
          style='tied', tunic='teal'),
     dict(name='Your partner', role='wanting a tidy book', skin='4',
          hair='black', style='short', tunic='plum'),
     [('R', 'Just write “probably the busy Saturday”. It looks better.'),
      ('L', 'It looks better and it checks worse.'),
      ('L', 'A guessed story sits in the book dressed as information.'),
      ('L', 'And a closed-feeling difference stops being watched.'),
      ('R', 'And if the real story never surfaces?'),
      ('L', 'Then the book says exactly that — honestly.')],
     note='Tidy and true are different ambitions. The record chooses true.'),
   fig_cap='The defence of the empty line.'),
 dict(skill='writing', title='The count record when everything matched',
   rubric='Write the record for a count where all ten lines matched.',
   how='Not Tuesday’s record. A clean count still gets its record — say why '
       'in your last line.',
   model=['Counted: ten lines, blind, by G. Mensah; sheet held by R. '
          'Almeida.',
          'Matched: all ten lines, first count.',
          'Checks: none needed; no differences to pursue.',
          'Also: nothing removed, nothing damp, nothing damaged.',
          'Signed: R. Almeida, Friday. Nine minutes.',
          'A clean count is still a count: next month compares itself to '
          'this line.'],
   scaffold=['Counted:', 'Matched:', 'Checks:', 'Also:', 'Signed:', 'Why a '
             'clean count is written at all:'],
   checklist=['the clean result is stated as numbers, not as “all fine”',
              'the blind method is still named',
              'the signature and time are there',
              'the last line says what a clean record is for'],
   fig=F.mini_table('TWO RECORDS, ONE METHOD',
     ['Line', 'Tuesday (differences)', 'Friday (clean)'],
     [['matched', 'eight of ten', 'ten of ten'],
      ['standing', 'one too many, watched', 'none'],
      ['why written', 'to carry the facts', 'to be the baseline next month']],
     highlight=[2]),
   fig_cap='A clean count is tomorrow’s baseline. That is why it is written.'),
 dict(skill='reading', title='Number or feeling?',
   kind='sort', rubric='Write N for a sentence a count can use, and F for a '
                       'feeling about a shelf.',
   columns=('N', 'F'),
   how='A count sentence carries a number or a checkable fact. Then find one '
       'F sentence you have heard during a real count, in your own words.',
   example='There are ten packs; the paper says twelve.  —  N',
   bank=['a number', 'a checkable fact', 'an impression', 'a guess'],
   bank_head='What a count sentence can be made of',
   pics=['counttriangle', 'form', 'speech', 'person'],
   pairs=[('There are ten packs; the paper says twelve.', 'N'),
          ('That shelf always looks a bit short.', 'F'),
          ('Fourteen tablets are left in the part pack.', 'N'),
          ('Nobody would take anything here.', 'F'),
          ('Two packs were in the basket with a half-made prescription.', 'N'),
          ('It was probably the busy Saturday.', 'F')],
   fig=F.contrast('TWO SENTENCES ABOUT ONE SHELF',
     'FEELINGS', ['It always looks a bit short.', 'Nobody would take '
                  'anything.', 'Probably the Saturday.'],
     'NUMBERS', ['Ten packs; paper says twelve.', 'Fourteen left in the part '
                 'pack.', 'Two found in the basket.'],
     'Nothing here can be checked.', 'Everything here can be checked.'),
   fig_cap='The count speaks in numbers. Feelings are for the coffee break.'),
],

fluency=dict(
  title='The count, three times',
  rubric='Run one whole count line — ask, count, result, record — to three '
         'different partners.',
  how='Four minutes with the first partner, three with the second, two with '
      'the third. Say the same count every time. Nothing new goes in.',
  content=['Ask the counting questions: how many, how much, any, enough.',
           'Count blind, and count the mismatch twice.',
           'Name the result: match, or a difference of two.',
           'Check the three places — after, not during.',
           'Report as numbers: paper, hand, checks, movement.',
           'Close it: written, dated, signed — and no stories at the shelf.'],
  words=['the stock', 'to count', 'the count', 'the difference', 'enough',
         'too few', 'to match', 'to report'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can run a count line from question to signature without a '
        'single guess, which is what keeps a shelf worth trusting.',
  ask='Which counting word still hesitated on the third run — many, much, '
      'any or enough?',
  icons=['counttriangle', 'balance', 'form', 'tick']),

cases_intro='Three short cases from one month of counting. Each one can be '
            'answered in more than one way. Work in threes. Say what you would '
            'do, and give a reason every time. The words you need are under '
            'each case.',
cases=[
 dict(tier='B', title='The difference found at closing time',
  situation=['Friday, ten to six. Grace finds line twelve short by three — '
             'counted twice, blind. The basket and bench are empty; the '
             'returns box is locked and Petra, who has the key, left at five.',
             'The weekend starts in ten minutes. Monday’s pharmacist is a '
             'locum who has never seen this pharmacy’s counting folder.'],
  who=['Grace Mensah', 'Rosa Almeida'],
  facts=['Three short, counted twice, blind, at ten to six on Friday.',
         'The returns box cannot be checked until Monday.',
         'Monday belongs to a locum who does not know the folder.',
         'A weekend sits between the count and the finish.'],
  question='What is written tonight, and what is left — honestly — for '
           'Monday?',
  questions=['What can be finished tonight, and what truly cannot?',
             'What does the note for the locum need to carry?',
             'Why is “I will remember on Monday” the wrong plan?'],
  words=['the difference', 'the returns box', 'to report', 'to sign off',
         'the count sheet'],
  language=[('Tonight', ['Counted twice, blind: three short.',
                         'Returns box locked — not yet checked. That is a '
                         'fact, and that is fine.']),
            ('For Monday', ['One check remains: the returns box, key with '
                            'Petra.',
                            'Please recount line twelve after that check.'])],
  how='In threes. Five minutes. One person writes the locum’s note, word for '
      'word.',
  point='You can leave an unfinished count honestly, so that a stranger can '
        'finish it without you.',
  ask='Read your locum note out loud. Could someone who has never met you '
      'finish the job from it?',
  note='An unfinished check, named as unfinished, is good record-keeping — '
       'not weakness.',
  icons=['clock', 'form', 'person', 'tick'],
  guidance=('Common practice', 'Incomplete checks are recorded as incomplete, '
            'with what remains',
            'General professional guidance, 2025–2026.')),
 dict(tier='C', title='The tidy assistant',
  situation=['Rosa reviews the month’s count sheets and notices something '
             'odd: every count signed by one assistant matches perfectly. '
             'Every single line, every single week — while everyone else '
             'finds the usual small differences.',
             'The assistant is hard-working and proud of the clean sheets. '
             'There is no sign of anything worse than wanting to look good.'],
  who=['Rosa Almeida'],
  facts=['One counter’s sheets never show a difference, for a whole month.',
         'Everyone else’s sheets show normal small differences.',
         'The assistant is proud of the clean record.',
         'A perfect month is itself the strange thing.'],
  question='What does Rosa check first, and what does she say to the '
           'assistant?',
  questions=['Why is a perfect month a warning, not good news?',
             'What would a quiet test of the method look like?',
             'What sentence thanks the effort while fixing the method?'],
  words=['to count', 'blind', 'to match', 'the difference', 'the count sheet'],
  language=[('The quiet check', ['Count one of his matched lines yourself, '
                                 'blind, today.',
                                 'Watch one count: does the counter see the '
                                 'sheet?']),
            ('To the assistant', ['Your speed is real, and I want it.',
                                  'A found difference is good counting, not '
                                  'bad work. The sheet is not a school '
                                  'test.'])],
  how='In threes. Five minutes. One person is the assistant and says how '
      'each sentence lands.',
  point='You can fix a method without breaking a person: the thanks is '
        'true, and so is the fix.',
  ask='Say the one sentence that makes finding differences feel like good '
      'work.',
  note='The most likely story is a simple one: he sees the sheet first and counts '
       'toward it. The fix is the blind rule, kindly restored.',
  icons=['person', 'counttriangle', 'speech', 'tick']),
 dict(tier='C', title='The number that brings in a colleague',
  situation=['The watching has done its work: line seven, twice recounted, '
             'has lost two more packs in two weeks — always on days when '
             'the same part-timer works alone. The movement explains '
             'nothing. The pattern is now real, dated and signed.',
             'Rosa likes the part-timer. What she has is a pattern, not a sure '
             'thing, and saying it wrong could be both unjust and, if '
             'something is truly wrong, warning enough to hide it.'],
  who=['Rosa Almeida', 'Petra Horakova'],
  facts=['A watched line has a real, dated pattern of loss.',
         'The pattern follows the days when one colleague works alone.',
         'A pattern is not a sure answer.',
         'Saying it wrong is unjust; saying nothing lets the record down.'],
  question='What does Rosa do with a pattern that points at a person?',
  questions=['Why does this stop being a counting question here?',
             'What belongs in the record now, and what must not be written?',
             'Who does Rosa speak to first — and why not the part-timer?'],
  words=['the difference', 'the movement', 'to report', 'the record',
         'to watch'],
  language=[('Keeping the record clean', ['The book carries dates and '
                                          'numbers — no names, no guesses.',
                                          'A pattern is written as a '
                                          'pattern, nothing more.']),
            ('Passing it up', ['This is now too big for the counting folder.',
                               'It goes to the manager and the responsible '
                               'pharmacist, today, in private.'])],
  how='In threes. Five minutes. Decide exactly what is written and exactly '
      'what is spoken, and to which person.',
  point='You can recognise the moment a stock question becomes a people '
        'question — and move it, whole, to the right room.',
  ask='Say what the record holds after this meeting, in one sentence.',
  note='This case ends at a door, on purpose. What happens after it '
       'belongs to managers and, where needed, to procedures this book '
       'does not teach. The record’s cleanliness is what you own.',
  icons=['form', 'balance', 'person', 'speech']),
],

end_fig_title='THE COUNT, IN ORDER',
end_fig_steps=['Print the sheet; the counter counts blind.',
               'Count every mismatch twice before calling it a difference.',
               'Then — and only then — the basket, the bench, the returns '
               'box.',
               'Read the movement in the office; adjust only with a '
               'checkable reason.',
               'Report differences as numbers; let question marks stand '
               'honestly.',
               'Sign, date, and watch the wrong lines weekly until their '
               'story surfaces.'],
end_fig_note='Six steps. If you only remember one, remember: no stories at '
             'the shelf.',
end_fig_cap='The whole of Unit 4 on one page.',

# ---- what closes each part, and the space it has to fill -----------------
p1_recap=['You have said what your own pharmacy does when paper and hand '
          'disagree.',
          'You have met the count sheet’s main line: paper, hand, '
          'difference — and the rule that differences are never guessed '
          'away.'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['counttriangle', 'shelfunit', 'balance', 'form'],
p2_recap=['Eight words you can now say: the stock, to count, the count, the '
          'difference, enough, too few, to match, to report.',
          'Ten sentences that carry a count from the sheet to the signed '
          'difference.',
          'One rule to keep: the shelf is a many place; the bottle is a much '
          'place.'],
p2_ask='Which three of the eight words would you use to report two missing '
       'packs?',
p3_recap=['You have gone from knowing a word when you see it to saying it '
          'yourself.',
          'Every word in this part comes back in the listening, so say them '
          'out loud now.'],
p3_ask='Say four of the eight words without looking at the page.',
p3_icons=['counttriangle', 'basket', 'form', 'speech'],
p4_recap=['Many counts the countable; much measures the rest; any asks and '
          'says no; enough judges against a need.',
          'A counted sentence can be checked by anybody. That is the whole '
          'difference.'],
p4_ask='Ask the four counting questions about the nearest shelf, from '
       'memory.',
p10_recap=['You can count blind, name a difference as a number, read the '
           'movement, and report without a story.',
           'You can write the three records: the count, the adjustment with '
           'its reason, and the how-we-count note.',
           'Unit 5 opens the fridge after a bad night — and the numbers '
           'meet the temperatures. The counting words keep working '
           'underneath.'],
p10_ask='Run one count line from memory: ask, count, result, record.',
)

for _i, _pt in enumerate([
    'You now know how a rolling count sounds: blind, twice, the three '
    'places after — and twelve honest minutes for ten lines.',
    'You now know how the movement is read: opening number, everything in, '
    'everything out — and why paper, not the shelf, is where mistakes '
    'live.',
    'You now know how a difference is reported: numbers first, checks '
    'named, movement read, and the strength to leave the story line empty.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which difference closed, and which one stayed?'
U['listening'][1]['ask'] = 'What did the screen trust, and what was really in '\
                           'the tote?'
U['listening'][2]['ask'] = 'Why did Petra say “good” to a missing story?'

for _i, _pt in enumerate([
    'You can run a count line with a partner, blind, at working speed.',
    'You can ask the four counting questions and get numbers back, not '
    'feelings.',
    'You can report a difference so that it crosses the room as facts and '
    'arrives still honest.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Blind counting exists because the expected number is the found '
    'number. The method is cheap; the honest numbers come from the method itself.',
    'A difference’s best friend is an empty story line: it keeps the '
    'watching going until the real story surfaces.',
    'Counting effort follows risk: movement, value, law, and recent '
    'history set the timing.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A count record carries method, numbers and a signature — and a '
    'standing difference is a fact in it, not a weakness.',
    'An adjustment is the paper giving in to the shelf, with a reason '
    'that anybody can check.',
    'Four lines in a folder let a stranger count your shelf your way, '
    'next Tuesday, without you.']):
    U['writing'][_i]['point'] = _pt
