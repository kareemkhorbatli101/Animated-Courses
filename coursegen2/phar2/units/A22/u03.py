# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='A2.2',
title='Ordering, and What Arrives Instead',
strap='CEFR A2.2  ·  Grammar: we ordered, it has arrived: the past simple and the '
      'present perfect  ·  The order book against the van',
threads={'domain': ['the order', 'the delivery', 'the shelf'],
         'function': ['reporting', 'comparing lists', 'chasing']},
can_do=['read an order line and say what was ordered, when, and from where',
        'check a delivery against the order and say what has arrived and what has not',
        'report a wrong or missing item to the wholesaler in four sentences',
        'tell a patient what has happened to their item without promising too much',
        'write the three lines that keep an order honest: ordered, arrived, chased'],
recycles='the diary grammar of Units 1 and 2: dates, by Friday, not until — an order '
         'line is a promise with a date on it',
prepares='Unit 4, where the shelf is counted and the numbers do not add up',

warm=['Who sends your pharmacy’s order, and at what time of day?',
      'What do you do first when the van has gone and a box is missing?',
      'Tell the story of one wrong delivery you remember. What arrived instead?'],
warm_fig=F.form_annotated('ONE PAGE OF THE ORDER BOOK', 'ORDER  ·  MONDAY 9 MARCH',
    [('Line 1', 'ordered: 2 boxes — arrived: 2 — done'),
     ('Line 2', 'ordered: 1 box — arrived: 0 — to follow, Thursday'),
     ('Line 3', 'ordered: 3 bottles — arrived: 3, wrong strength — sent back'),
     ('Line 4', 'ordered: 1 box — arrived: 1 — done'),
     ('Chased', 'line 2 chased on Wednesday, 9.15, with the wholesaler')],
    callouts=[(1, 'the line this unit lives on: not here yet, with a day'),
              (2, 'wrong is not the same as missing — each has its own sentence')]),
warm_fig_cap='Four order lines, one chase. The book remembers what the morning forgets.',
warm_fig2=F.icon_cards('THE FIVE WORDS OF AN ORDER',
    [('the order','form'),('the delivery','van'),('to arrive','tick'),
     ('missing','cross'),('to chase','phone')], cols=5,
    note='Five words. You will use all five before the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A page of a pharmacy order book with four lines, showing what was '
             'ordered and what arrived, one line to follow on Thursday, one line '
             'sent back for wrong strength, and a note that line two was chased on '
             'Wednesday morning.',

preview_intro='Everything in this unit uses these eight words and these ten sentences. '
              'Read this page first. Say each word out loud. Then come back to this page '
              'whenever a task stops making sense.',
set_fig_title='THE EIGHT WORDS OF UNIT 3',
set_fig_cap='The eight words you will be able to say by the end of this unit.',
set=[
 dict(term='the order', pos='noun', thread='domain',
      definition='the list of what the pharmacy asked the wholesaler to send',
      example='The order went at four o’clock, as always.',
      collocation='send the order  ·  on the order', recycle=[3, 4, 10]),
 dict(term='the delivery', pos='noun', thread='domain',
      definition='the boxes that arrive from the wholesaler',
      example='The delivery has arrived; the boxes are on the bench.',
      collocation='take in the delivery  ·  the morning delivery', recycle=[3, 4, 8]),
 dict(term='to arrive', pos='verb', thread='domain',
      definition='to reach the pharmacy',
      example='Two boxes have arrived; the third has not.',
      collocation='has arrived  ·  arrived this morning', recycle=[3, 5, 9]),
 dict(term='missing', pos='adjective', thread='domain',
      definition='ordered, but not in the delivery',
      example='One bottle is missing from the delivery.',
      collocation='a missing item  ·  missing from the box', recycle=[3, 5, 7]),
 dict(term='to send back', pos='verb', thread='function',
      definition='to return a wrong item to the wholesaler',
      example='We sent the wrong strength back with the driver.',
      collocation='send it back  ·  sent back on Monday', recycle=[3, 6, 9]),
 dict(term='to chase', pos='verb', thread='function',
      definition='to ask again about something that has not arrived',
      example='I chased the missing line on Wednesday morning.',
      collocation='chase an order  ·  chased by telephone', recycle=[3, 6, 10]),
 dict(term='to follow', pos='verb', thread='function',
      definition='to arrive later, in another delivery',
      example='The wholesaler says the item is to follow on Thursday.',
      collocation='to follow on Thursday  ·  marked to follow', recycle=[3, 7, 10]),
 dict(term='the wholesaler', pos='noun', thread='domain',
      definition='the company that sells medicines to the pharmacy',
      example='The wholesaler has answered: it follows tomorrow.',
      collocation='order from the wholesaler  ·  telephone the wholesaler', recycle=[3, 8, 9]),
],
set_note='Eight words. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the order book', definition='where every order line and its story is written',
      example='The order book says: chased Wednesday, follows Thursday.'),
 dict(term='a line', definition='one item on the order, with its amount',
      example='Line two is the one that has not arrived.'),
 dict(term='the note', definition='the paper in the box that lists what the wholesaler sent',
      example='Check the boxes against the note, and the note against the order.'),
 dict(term='the driver', definition='the person who brings the delivery',
      example='The driver waits while we check the cold items.'),
 dict(term='the tote', definition='the plastic box the wholesaler packs medicines in',
      example='Three totes this morning, one of them for the fridge.'),
 dict(term='the wrong strength', definition='the right medicine with the wrong amount '
      'in each tablet',
      example='The wrong strength goes back; it never goes on the shelf.'),
 dict(term='out of stock', definition='the wholesaler has none to send today',
      example='Line two is out of stock until Thursday.'),
 dict(term='an owing', definition='an item the pharmacy owes a patient when it arrives',
      example='Mrs Demir has an owing: one bottle, due Thursday.'),
 dict(term='the cut-off', definition='the time after which an order waits for the next day',
      example='The cut-off is four o’clock; after that it is tomorrow’s order.'),
 dict(term='the invoice', definition='the wholesaler’s bill for what was sent',
      example='The invoice matches the note, not always the order.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry an order from the book to the shelf.',
phrases=[
 ('Reporting what happened',
  ['We ordered three lines on Monday.',
   'The order went at four o’clock, before the cut-off.',
   'We sent the wrong strength back with the driver.']),
 ('Saying where things stand now',
  ['Two boxes have arrived; the third has not.',
   'Line two has not arrived yet.',
   'The wholesaler has answered: it follows on Thursday.']),
 ('Chasing',
  ['I am calling about Monday’s order.',
   'Line two is missing. Has it been sent?',
   'When exactly will it follow?']),
 ('Telling the patient',
  ['Your item has not arrived yet — it follows on Thursday, and we will keep it '
   'for you.']),
],
phrase_note='The past simple tells the story; the present perfect says where we stand '
            'now. Keep each one to its job.',

preview_task=dict(kind='match',
  rubric='Match each word with what it means.',
  how='Use the order book above. Do this before you read anything else in this unit.',
  pairs=[('the order', 'the list of what the pharmacy asked for'),
         ('the delivery', 'the boxes that arrive from the wholesaler'),
         ('missing', 'ordered, but not in the delivery'),
         ('to chase', 'to ask again about something that has not arrived'),
         ('to follow', 'to arrive later, in another delivery'),
         ('the wholesaler', 'the company that sells medicines to the pharmacy')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing word. Each word is used once.',
      example='The order went at four o’clock, as always.',
      how='The eight words are on the preview page.',
      pairs=[('The ____________ went at four o’clock, as always.', 'order'),
             ('The ____________ has arrived; the boxes are on the bench.', 'delivery'),
             ('Two boxes have ____________; the third has not.', 'arrived'),
             ('One bottle is ____________ from the delivery.', 'missing'),
             ('We send the wrong strength ____________ with the driver.', 'back'),
             ('I ____________ the missing line on Wednesday morning.', 'chased'),
             ('The item is to ____________ on Thursday.', 'follow'),
             ('The ____________ has answered: it follows tomorrow.', 'wholesaler')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does not, and say why.',
      how='There is more than one good reason in some lines. Say yours out loud.',
      example='the order / the delivery / the invoice / to chase  —  to chase is an '
              'thing you do, not a paper',
      bank=['a paper or a list', 'a thing you do', 'a person or a company', 'a state'],
      bank_head='The four groups these words fall into',
      pics=['form', 'phone', 'person', 'cross'],
      pairs=[('the order / the note / the invoice / to arrive', 'to arrive'),
             ('the wholesaler / the driver / the order book / the pharmacist', 'the order book'),
             ('to chase / to send back / to follow / missing', 'missing'),
             ('missing / out of stock / the wrong strength / the cut-off', 'the cut-off'),
             ('an owing / a line / a tote / to chase', 'to chase')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='send the order',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('send the ____________', 'order'),
             ('take in the ____________', 'delivery'),
             ('a ____________ item', 'missing'),
             ('____________ it back', 'send'),
             ('____________ an order', 'chase'),
             ('to follow on ____________', 'Thursday')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write them.',
      example='Report Monday’s order.  (We ordered three lines on Monday.)',
      how='Use the sentences from the preview page, then do the last two about a real '
          'delivery in your own pharmacy.',
      pairs=[('Report Monday’s order.', 'We ordered three lines on Monday.'),
             ('Say where the delivery stands now.', 'Two boxes have arrived; the third has not.'),
             ('Say what you did with the wrong item.', 'We sent the wrong strength back with the driver.'),
             ('Chase the missing line.', 'Line two is missing. Has it been sent?'),
             ('Pass on the wholesaler’s answer.', 'It follows on Thursday.'),
             ('Tell the patient, kindly.', 'Your item has not arrived yet — it follows on '
              'Thursday, and we will keep it for you.')]),
],

g_point='we ordered, it has arrived: the past simple and the present perfect',
g_source='the order sentences on the preview page',
g_rule=['The past simple tells the story, with its time: we ordered three lines on '
        'Monday. The order went at four.',
        'The present perfect says where we stand now: two boxes have arrived; line '
        'two has not arrived yet.',
        'Finished and dated: past simple. Still open: present perfect. The order '
        'book needs both.',
        'Yet lives with the present perfect and keeps the door open: it has not '
        'arrived yet means we still expect it.',
        'When the patient asks, answer in the present perfect first — where things '
        'stand — and add the story only if they ask for it.'],
g_mnemonic_title='TWO TENSES, TWO JOBS',
g_mnemonic=[('we ordered … on Monday', 'the story, with its date',
             'We ordered three lines on Monday.', 'calendar'),
            ('it has arrived', 'where we stand now',
             'The delivery has arrived.', 'tick'),
            ('it has not arrived yet', 'still open — we expect it',
             'Line two has not arrived yet.', 'clock'),
            ('has it been sent?', 'the chase question',
             'Line two is missing. Has it been sent?', 'phone')],
g_mnemonic_cap='The story takes a date. The state of now takes the perfect.',
g_mnemonic_note='If you only learn one of the four, learn it has not arrived yet. '
                'It is the sentence the counter says most.',
g_fig=('TWO ANSWERS TO “WHERE IS MY MEDICINE?”', 'ALL STORY',
       ['We ordered it on Monday.', 'The van came at eleven.',
        'The driver left at twelve.', 'Then we were busy.'],
       'STATE FIRST, THEN STORY',
       ['It has not arrived yet.',
        'It follows on Thursday — the wholesaler has confirmed it.',
        'We ordered it on Monday, and we chased it this morning.',
        'We will keep it for you and telephone you when it is in.'],
       'four true sentences that answer nothing',
       'the state, the date, the story, the promise'),
g_fig_cap='The left column is history. The right column is an answer.',
g_tasks=[
 dict(kind='gap', rubric='Write the verb in the past simple or the present perfect.',
      example='We ordered three lines on Monday. (order)',
      pairs=[('We ____________ three lines on Monday. (order)', 'ordered'),
             ('Two boxes ____________. (arrive)', 'have arrived'),
             ('Line two ____________ yet. (not arrive)', 'has not arrived'),
             ('The order ____________ at four o’clock. (go)', 'went'),
             ('The wholesaler ____________: it follows Thursday. (answer)', 'has answered'),
             ('We ____________ the wrong strength back on Monday. (send)', 'sent')]),
 dict(kind='short', rubric='Answer the patient: state first, then the story.',
      example='Where is my medicine?  →  It has not arrived yet. It follows on Thursday.',
      pairs=[('Where is my medicine?',
              'It has not arrived yet. It follows on Thursday.'),
             ('Did you even order it?',
              'We ordered it on Monday, and we chased it this morning.'),
             ('Why did the wrong one come?',
              'The wholesaler sent the wrong strength. We sent it back the same day.'),
             ('Will it really come this time?',
              'The wholesaler has confirmed Thursday. We will telephone you when it is in.'),
             ('Has anybody actually looked?',
              'Yes — I checked the delivery myself this morning.'),
             ('What do I do until then?',
              'If you cannot wait until Thursday, we can ask another pharmacy today.')]),
 dict(kind='short', rubric='Answer from the order book at the start of this unit.',
      example='How many lines did the pharmacy order?  (four)',
      pairs=[('How many lines did the pharmacy order?', 'four'),
             ('Which line has not arrived?', 'line two'),
             ('What was wrong with line three?', 'the wrong strength'),
             ('What happened to the wrong strength?', 'it was sent back'),
             ('When was line two chased?', 'Wednesday, 9.15'),
             ('When does line two follow?', 'Thursday')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the right word.',
      example='We ordered three lines on Monday. — correct',
      pairs=[('We have ordered three lines on Monday.', 'ordered'),
             ('The delivery arrived, so the boxes is on the bench.', 'are'),
             ('Line two has not arrive yet.', 'arrived'),
             ('Did it been sent?', 'Has'),
             ('We sended the wrong strength back.', 'sent'),
             ('The wholesaler has answer this morning.', 'answered')]),
],

listen_intro='Three recordings. Each one is two minutes or less. Do the task before you '
             'listen, then the task while you listen, then the task after. The transcripts '
             'are at the back of this book, but do not read them first.',
listening=[
 dict(title='Checking the delivery against the order', genre='colleague exchange',
      what='a technician and a pharmacist, with the totes open on the bench',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'Three totes this morning. Shall we check them in?'),
                  ('R', 'Note against order, boxes against note. Go.'),
                  ('L', 'Line one: two boxes ordered, two arrived.'),
                  ('R', 'Done. Line two?'),
                  ('L', 'Nothing in the totes. The note says: to follow.'),
                  ('R', 'Then write it in the book, with today’s date.')],
      conv_note='Six turns, three papers: the order, the note, the book.',
      conv_cap='The bench at half past eleven, with the van gone.',
      fig=F.step_sequence('CHECKING IN, IN ORDER',
            ['Count the totes against the driver’s sheet, before the van goes.',
             'Cold items first: fridge lines go straight in, and are written down.',
             'Note against order: has everything we asked for been sent?',
             'Boxes against note: has everything they list actually come?',
             'What is missing or wrong goes in the book, with a date.'],
            stop_points=[2],
            note='The marked step never waits. Everything else can.'),
      fig_cap='Five steps. The fridge beats the paperwork; the paperwork beats memory.',
      script=[('Samir', 'Three totes this morning. The van has gone.'),
              ('Rosa', 'Then let us check them in. Note against order, boxes '
               'against note.'),
              ('Samir', 'Cold box first. One fridge line, one box, straight in.'),
              ('Rosa', 'Written down?'),
              ('Samir', 'Written down, with the time.'),
              ('Rosa', 'Good. Now the order. Line one?'),
              ('Samir', 'Two boxes ordered on Monday. Two boxes in the tote.'),
              ('Rosa', 'Done. Tick it. Line two?'),
              ('Samir', 'One box ordered. Nothing in the totes.'),
              ('Rosa', 'What does the note say?'),
              ('Samir', 'To follow. No date on it.'),
              ('Rosa', 'Then the book says: not arrived, to follow, no date.'),
              ('Rosa', 'And we chase it today.'),
              ('Samir', 'Line three. Three bottles ordered.'),
              ('Rosa', 'And three bottles here. So what is the face for?'),
              ('Samir', 'Wrong strength. The note says one thing; the bottles '
               'say another.'),
              ('Rosa', 'Then they do not touch the shelf.'),
              ('Rosa', 'Back in the tote, label up, for the driver tomorrow.'),
              ('Samir', 'I have written: wrong strength, sent back.'),
              ('Rosa', 'With the date. Line four?'),
              ('Samir', 'One box ordered, one arrived. Done.'),
              ('Rosa', 'So the morning is: two lines done.'),
              ('Rosa', 'One to follow, and one going back.'),
              ('Samir', 'And one telephone call to make.'),
              ('Rosa', 'Make it before twelve. Ask one question first: has it '
               'been sent?'),
              ('Samir', 'And if they say it has?'),
              ('Rosa', 'Then ask for the day.'),
              ('Rosa', 'To follow without a date is not an answer.'),
              ('Samir', 'Book, call, date. The morning in three words.'),
              ('Rosa', 'And the shelf still honest. That is the whole job.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what is checked first.',
          how='You have not heard it yet. Guess from the figure, then listen and find out.',
          example='The first check is   a) the invoice   b) the cold box   c) line one.   Answer: b',
          bank=['the cold box', 'the note', 'the order', 'the book'],
          bank_head='The four things this check runs on',
          pics=['fridge', 'form', 'van', 'tick'],
          pairs=[('The cold box goes in   a) last   b) first   c) never', 'b'),
                 ('The note is checked against   a) the order   b) the shelf   c) the till', 'a'),
                 ('The wrong strength goes   a) on the shelf   b) back in the tote   c) in the bin', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Note against order, boxes against note.',
               pairs=[('Note against ____________, boxes against note.', 'order'),
                      ('One fridge line, one box, straight ____________.', 'in'),
                      ('The note says: to ____________. No date on it.', 'follow'),
                      ('Wrong ____________. The note says one thing; the bottles say another.', 'strength'),
                      ('Back in the tote, label ____________, for the driver tomorrow.', 'up'),
                      ('To follow without a ____________ is not an answer.', 'date')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='How many totes came?  (three)',
               pairs=[('How many totes came?', 'three'),
                      ('What went in first?', 'the fridge line'),
                      ('Which line was missing?', 'line two'),
                      ('What was wrong with line three?', 'the wrong strength'),
                      ('What question opens the chase call?', 'has it been sent?')])),
 dict(title='The chase call', genre='telephone',
      what='a technician chasing a missing line with the wholesaler',
      speakers=['Samir Haddad', 'Castlegate Wholesale'],
      conv_lines=[('L', 'I am calling about Monday’s order. Line two is missing.'),
                  ('R', 'Give me the order number and the line.'),
                  ('L', 'Order 4471, line two. Has it been sent?'),
                  ('R', 'It has not. The item was out of stock on Monday.'),
                  ('L', 'When exactly will it follow?'),
                  ('R', 'Thursday’s van. It has been picked already.')],
      conv_cap='The chase, with the order book open in front of it.',
      fig=F.form_annotated('THE CHASE, AS IT IS WRITTEN', 'ORDER BOOK  ·  LINE 2',
            [('Ordered', 'Monday 9 March, order 4471'),
             ('Arrived', 'no — note said: to follow, no date'),
             ('Chased', 'Wednesday 9.15, by telephone'),
             ('Their answer', 'out of stock Monday; picked now; follows Thursday'),
             ('Patient told', 'Mrs Demir telephoned, Wednesday 9.30'),
             ('By', 'S. Haddad')],
            callouts=[(3, 'the answer with its day — the only kind that counts'),
                      (4, 'the patient hears it the same morning')]),
      fig_cap='Six lines. The chase is not finished until the patient knows too.',
      script=[('Samir', 'Good morning. Millbrook Pharmacy, Samir speaking.'),
              ('Castlegate', 'Good morning, Millbrook. How can I help?'),
              ('Samir', 'I am calling about Monday’s order. One line is missing.'),
              ('Castlegate', 'Give me the order number and the line, please.'),
              ('Samir', 'Order 4471, line two. One box.'),
              ('Castlegate', 'One moment. I am looking at it now.'),
              ('Samir', 'The note that came with the totes said: to follow.'),
              ('Castlegate', 'That is right. It has not been sent yet.'),
              ('Samir', 'Why not, if I may ask?'),
              ('Castlegate', 'The item was out of stock on Monday afternoon.'),
              ('Samir', 'And now?'),
              ('Castlegate', 'Stock came in yesterday. Your box has been picked '
               'already.'),
              ('Samir', 'So when exactly will it follow?'),
              ('Castlegate', 'Thursday’s van. With your normal delivery.'),
              ('Samir', 'Thursday. May I have that as a promise, not a guess?'),
              ('Castlegate', 'It is on the screen in front of me: picked, routed, '
               'Thursday.'),
              ('Samir', 'Then I am writing: out of stock Monday, picked now, '
               'follows Thursday.'),
              ('Castlegate', 'That is exactly what I see.'),
              ('Samir', 'One more thing, from the same order.'),
              ('Samir', 'Line three came at the wrong strength.'),
              ('Castlegate', 'Has it gone back?'),
              ('Samir', 'It goes back with tomorrow’s driver, label up.'),
              ('Castlegate', 'I will raise the credit today.'),
              ('Castlegate', 'The right strength — shall I add it to Thursday?'),
              ('Samir', 'Yes, please. Same order, corrected line.'),
              ('Castlegate', 'Done. Anything else from 4471?'),
              ('Samir', 'Nothing else. Thank you — you have been clear.'),
              ('Samir', 'And I have written it all down.'),
              ('Castlegate', 'Thursday, then. Goodbye.'),
              ('Samir', 'Goodbye.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a good chase call needs.',
          how='Three of these belong to the call. One does not. Decide, then listen.',
          example='A chase starts with   a) a complaint   b) the order number   c) a '
                  'story.   Answer: b',
          bank=['the order number', 'the exact question', 'the day', 'the writing down'],
          bank_head='The four tools of a chase',
          pics=['phone', 'form', 'calendar', 'pen'],
          pairs=[('The first thing given is   a) the order number and line   b) feelings   '
                  'c) the weather', 'a'),
                 ('The key question is   a) why me?   b) has it been sent?   c) who is '
                  'guilty?', 'b'),
                 ('An answer counts when it has   a) a day   b) an apology   c) music', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word or number.',
               example='Order 4471, line two.',
               pairs=[('Order ____________, line two.', '4471'),
                      ('The item was out of ____________ on Monday afternoon.', 'stock'),
                      ('Your box has been ____________ already.', 'picked'),
                      ('May I have that as a ____________, not a guess?', 'promise'),
                      ('I will raise the ____________ today.', 'credit'),
                      ('Shall I add it to ____________?', 'Thursday')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='Why was line two missing?  (out of stock)',
               pairs=[('Why was line two missing?', 'out of stock on Monday'),
                      ('When does it follow?', 'Thursday'),
                      ('What happens to the wrong strength?', 'back with the driver; credit raised'),
                      ('What gets added to Thursday’s van?', 'the right strength'),
                      ('What makes the Thursday answer a promise?', 'picked and routed on their screen')])),
 dict(title='Telling Mrs Demir', genre='patient exchange',
      what='the counter passing the chase’s answer to the patient',
      speakers=['Grace Mensah', 'Mrs Ayse Demir'],
      conv_lines=[('L', 'Good morning, Mrs Demir. About your bottle.'),
                  ('R', 'Has it come?'),
                  ('L', 'It has not arrived yet — and here is what we know.'),
                  ('R', 'Go on.'),
                  ('L', 'We chased it this morning. It follows on Thursday.'),
                  ('R', 'Then I will come on Thursday afternoon.')],
      conv_cap='The counter, passing on exactly what the book says — no more, no less.',
      fig=F.contrast('TWO WAYS TO SAY “NOT YET”',
            'TOO LITTLE', ['It is not here.', 'Try next week.',
                           'These things happen.'],
            'THE WHOLE ANSWER', ['It has not arrived yet.',
                                 'We chased it this morning: it follows on Thursday.',
                                 'We will keep it for you and telephone you when it is in.'],
            'true, and useless', 'the state, the chase, the promise'),
      fig_cap='Both columns are honest. Only one of them sends the patient home calm.',
      script=[('Grace', 'Good morning, Mrs Demir.'),
              ('Mrs Demir', 'Good morning. I have come about my bottle.'),
              ('Grace', 'I thought so. Let me tell you exactly where it stands.'),
              ('Mrs Demir', 'Has it come?'),
              ('Grace', 'It has not arrived yet. And here is what we know.'),
              ('Mrs Demir', 'Go on.'),
              ('Grace', 'We ordered it on Monday, before the cut-off.'),
              ('Grace', 'The wholesaler had none on Monday — it was out of stock.'),
              ('Mrs Demir', 'So nobody has it?'),
              ('Grace', 'They have it now.'),
              ('Grace', 'Samir chased it this morning, at a quarter past nine.'),
              ('Grace', 'Your box has been picked, and it follows on Thursday’s '
               'van.'),
              ('Mrs Demir', 'Thursday. You said that last time, about the other '
               'thing.'),
              ('Grace', 'That is fair. This time it is not a hope.'),
              ('Grace', 'It is on their screen: picked and routed.'),
              ('Mrs Demir', 'And if Thursday comes and it does not?'),
              ('Grace', 'Then I telephone you before eleven.'),
              ('Grace', 'And we ask another pharmacy the same morning.'),
              ('Mrs Demir', 'You will telephone me either way?'),
              ('Grace', 'Either way. The moment the van is checked in.'),
              ('Mrs Demir', 'Then I will not come and stand in the queue for '
               'nothing.'),
              ('Grace', 'Exactly.'),
              ('Grace', 'We will keep it behind the counter, with your name on it.'),
              ('Mrs Demir', 'Thank you for telling me the whole of it.'),
              ('Grace', 'The whole of it is what you should always get.'),
              ('Grace', 'Thursday, then — by telephone first.'),
              ('Mrs Demir', 'Thursday. Goodbye, Grace.'),
              ('Grace', 'Goodbye, Mrs Demir.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the patient needs to hear first.',
          how='Think of Unit 3’s grammar. Decide, then listen.',
          example='The first sentence should be   a) the story   b) the state   c) an '
                  'excuse.   Answer: b',
          bank=['the state', 'the chase', 'the day', 'the promise'],
          bank_head='The four parts of the whole answer',
          pics=['speech', 'phone', 'calendar', 'tick'],
          pairs=[('The answer opens with   a) we ordered it Monday   b) it has not arrived '
                  'yet   c) these things happen', 'b'),
                 ('The Thursday promise rests on   a) hope   b) picked and routed   c) luck', 'b'),
                 ('If Thursday fails, Grace will   a) wait   b) telephone before eleven   '
                  'c) say nothing', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='It has not arrived yet.',
               pairs=[('It has not ____________ yet.', 'arrived'),
                      ('We ordered it on Monday, before the ____________.', 'cut-off'),
                      ('Samir ____________ it this morning.', 'chased'),
                      ('It is on their screen: picked and ____________.', 'routed'),
                      ('Then I telephone you before ____________.', 'eleven'),
                      ('We will keep it behind the counter with your ____________ on it.', 'name')])},
      post=dict(kind='short', rubric='Answer in one or two words.',
               example='What is the state, in three words?  (not arrived yet)',
               pairs=[('What is the state, in three words?', 'not arrived yet'),
                      ('Why is Thursday more than a hope?', 'picked and routed on the screen'),
                      ('What happens if Thursday fails?', 'a call before eleven, another pharmacy asked'),
                      ('Why will Mrs Demir not queue for nothing?', 'Grace telephones either way'),
                      ('What did Mrs Demir thank Grace for?', 'telling the whole of it')])),
],

speaking=[
 dict(title='Reporting the morning', genre='scripted model',
      rubric='Report a four-line delivery to the pharmacist: done, missing, wrong, done.',
      how='Work in pairs. Read the model twice. Then close the book and report a '
          'morning your partner invents. Story in the past simple, state in the '
          'present perfect.',
      model=[('You', 'The delivery came at eleven. Three totes.'),
             ('You', 'Line one: we ordered two boxes, and two have arrived. Done.'),
             ('You', 'Line two has not arrived. The note says: to follow, no date.'),
             ('You', 'Line three arrived at the wrong strength. I have put it back '
              'in the tote.'),
             ('You', 'Line four is done.'),
             ('You', 'So: one call to make, one box going back, and the book is '
              'written up.')],
      conv=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'The delivery came at eleven. Three totes.'),
                  ('R', 'Go line by line.'),
                  ('L', 'Line two has not arrived. The note says: to follow.'),
                  ('R', 'Then chase it before twelve.')],
      frame=[['Change this', 'To this'],
             ['three totes', 'two totes'],
             ['line two', 'another line'],
             ['the wrong strength', 'a damaged box'],
             ['one call to make', 'two calls to make']],
      fig=F.phrase_box('THE REPORT, IN FOUR SHAPES', [
          ('The story', ['The delivery came at … .', 'We ordered … on Monday.']),
          ('The state', ['… have arrived.', '… has not arrived yet.']),
          ('The step taken', ['I have put it back in the tote.',
                                'I have written it in the book.']),
          ('What is left', ['One call to make.', 'One box going back.'])]),
      fig_cap='Story, state, step, what is left. A whole morning in four shapes.',
      checklist=['dated events took the past simple',
                 'the state of now took the present perfect',
                 'the wrong item never touched the shelf in your report',
                 'the report ended with what is left to do']),
 dict(title='The chase, run properly', genre='substitution drill',
      rubric='Chase a missing line: number, question, day, written down.',
      how='Your partner is the wholesaler and answers from the card you cannot see. '
          'Get the four things in order. Do it twice, changing the bold parts, then '
          'swap. The third time, chase the way your own pharmacy does it, with its '
          'own order numbers.',
      model=[('You', 'I am calling about Monday’s order. Order 4471, line two.'),
             ('You', 'One box. It was not in the delivery. Has it been sent?'),
             ('Partner', 'It has not. It was out of stock.'),
             ('You', 'And now? When exactly will it follow?'),
             ('Partner', 'Thursday’s van.'),
             ('You', 'Thursday as a promise? Then I am writing: picked, follows '
              'Thursday.')],
      frame=[['Change this', 'To this'],
             ['order 4471', 'another number'],
             ['line two', 'line five'],
             ['out of stock', 'missed the van'],
             ['Thursday', 'the day they actually give']],
      fig=F.step_sequence('THE CHASE, IN ORDER',
            ['Name the order and the line, before anything else.',
             'Ask the one question: has it been sent?',
             'Turn the answer into a day: when exactly will it follow?',
             'Say what you are writing down, as you write it.'],
            stop_points=[3],
            note='The marked step is the chase’s whole purpose. No day, no answer.'),
      fig_cap='Four steps. A chase without a day at the end has not happened.',
      checklist=['the order number came before the complaint',
                 'has it been sent was asked, in those words',
                 'the answer was pushed until it had a day in it',
                 'you said what you wrote as you wrote it']),
 dict(title='The whole loop: bench, phone, counter', genre='role-play with a task',
      rubric='Run the missing item from delivery to patient: check, chase, tell.',
      how='Groups of three: pharmacist, wholesaler, patient. Run the loop once. '
          'Rotate roles and run it again with the second card. The third time, use '
          'the words your own pharmacy uses for its own order book.',
      model=[('You', 'Line two has not arrived. The note says: to follow.'),
             ('You', 'Order 4471, line two. Has it been sent?'),
             ('You', 'When exactly will it follow? … Thursday. Written down.'),
             ('You', 'Mrs Demir? It has not arrived yet — and here is what we know.'),
             ('You', 'We chased it this morning. It follows on Thursday.'),
             ('You', 'We will keep it for you and telephone you when it is in.')],
      conv=['Grace Mensah', 'Mrs Ayse Demir'],
      conv_lines=[('L', 'It has not arrived yet — and here is what we know.'),
                  ('R', 'Go on.'),
                  ('L', 'We chased it this morning. It follows on Thursday.'),
                  ('R', 'Then I will come on Thursday afternoon.')],
      conv_cap='The loop’s last link: the patient hears the book’s own words.',
      cards=[dict(who='Loop card 1', brief='The wholesaler says: out of stock, picked '
                  'now, follows Thursday. The patient can wait until Thursday.'),
             dict(who='Loop card 2', brief='The wholesaler says: out of stock for two '
                  'weeks, no date. The patient cannot wait — the counter must offer '
                  'to ask another pharmacy today.')],
      fig=F.exchange('THE LOOP', 'THE PHARMACY',
            ['Checks the delivery against the order.', 'Chases with number and line.',
             'Pushes the answer to a day.', 'Tells the patient the state, the chase, '
             'the promise.'],
            'THE OTHERS',
            ['The note says: to follow.', 'The wholesaler answers.',
             'A day — or no date, and the loop changes.', 'The patient decides: wait, '
             'or another pharmacy.'],
            note='One missing box, four conversations. The book holds them together.'),
      fig_cap='What each side does, in order.',
      checklist=['the check found the gap before the patient did',
                 'the chase carried number, question, day',
                 'the patient heard state first, story second',
                 'card 2 ended with another pharmacy offered today',
                 'everything said was also written']),
],

reading=[
 dict(title='The order book, kept honest', genre='notice',
      fig=F.form_annotated('THE BOOK’S OWN RULES', 'ORDER BOOK  ·  INSIDE COVER',
            [('Every line', 'ordered — arrived — and the gap between them'),
             ('Every gap', 'chased, with a date and a name'),
             ('Every answer', 'written with its day: follows Thursday'),
             ('Every wrong item', 'sent back, never on the shelf, credit asked'),
             ('Every owing', 'a patient’s name, and who will telephone them'),
             ('Every evening', 'one look: what is still open tonight?')],
            callouts=[(2, 'an answer without a day is not an answer'),
                      (4, 'an owing is a promise to a person, not a note to a shelf')]),
      fig_cap='Six rules on the inside cover. The book works because they are few.',
      pre=dict(rubric='Look at the rules. Find two things before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What must every answer have?',
                      'What happens every evening?']),
      text=[
       'The order book is the pharmacy’s memory of everything it has asked for '
       'and not yet received. The screen holds the orders; the book holds the '
       'story: what came, what did not, who was told, and what was promised.',
       'One line of the book carries one item. Ordered, with its date. Arrived, '
       'with its date — or the honest little gap where that date should be. The '
       'gap is the whole point. A book with no gaps on a busy week has not '
       'recorded the week; it has painted it.',
       'Each gap must be chased, and the chase written: when, who called, and what '
       'they answered. The rule for answers is strict because it has to be. It '
       'follows soon is weather. It follows Thursday is a promise, and the book '
       'takes only promises.',
       'Wrong items have their own line. The wrong strength, the damaged box, '
       'the thing nobody ordered: none of it touches the shelf. It goes back in '
       'the tote, label up, and the book says so, with the credit asked for. A '
       'wrong item on a shelf is a mistake waiting for its patient.',
       'The owing is the book’s most human line. It ties the missing item to a '
       'person: Mrs Demir, one bottle, follows Thursday, telephone her first. '
       'An owing without a name is just stock. With a name, it is a promise, '
       'and promises are kept by being written down.',
       'Last, the evening look. One minute, before closing: what is still open '
       'tonight? Every open line gets tomorrow’s first attention. That one '
       'minute is why nothing in this book is ever more than a day older than '
       'it should be.'],
      source=('Pharmacies commonly reconcile deliveries against orders and record '
              'what follows.',
              'General professional guidance, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What does the screen hold, and what does the book hold?  '
                       '(the orders; the story)',
               pairs=[('What does the screen hold, and what does the book hold?',
                       'the orders; the story'),
                      ('What is the whole point of a line?', 'the gap between ordered and arrived'),
                      ('What kind of answer does the book take?', 'only promises with a day'),
                      ('Where does a wrong item never go?', 'the shelf'),
                      ('What turns stock into a promise?', 'a patient’s name on the owing'),
                      ('What happens in the last minute of the day?', 'the evening look at open lines')])},
      post=dict(kind='short', rubric='Why is it done this way? Answer in a few words.',
               example='Why is a gap honest?  (it shows what has not arrived)',
               pairs=[('Why is a gap honest?',
                       'it shows what has really not arrived'),
                      ('Why does the book refuse “soon”?',
                       'nobody can plan on weather; a day can be checked'),
                      ('Why does the wrong item never touch the shelf?',
                       'a wrong item on the shelf is a mistake waiting for a patient'),
                      ('Why does the evening look matter?',
                       'open lines get tomorrow’s first attention')])),
 dict(title='An owing, followed through', genre='record',
      fig=F.form_annotated('ONE OWING, START TO FINISH', 'OWING  ·  MRS A. DEMIR',
            [('Item', 'one bottle — the rest of the prescription went home Monday'),
             ('Why', 'line two out of stock at the wholesaler'),
             ('Chased', 'Wednesday 9.15 — picked, follows Thursday'),
             ('Told', 'Wednesday 9.30, by telephone — will collect Thursday pm'),
             ('Arrived', 'Thursday 11.05, checked in'),
             ('Closed', 'telephoned 11.20; collected 15.40; signed off')],
            callouts=[(3, 'told the same morning as chased — always'),
                      (5, 'an owing is closed by a person collecting, not by a van '
                          'arriving')]),
      fig_cap='Six lines, three days, one kept promise.',
      pre=dict(rubric='Look at the owing. Find three things.',
               how='Twenty seconds. You will read about them next.',
               items=['what went home on Monday', 'when the patient was told',
                      'what finally closes the owing']),
      text=[
       'An owing begins when a prescription cannot be filled whole. Mrs '
       'Demir came in on Monday; most of her prescription went home with her, '
       'and one bottle did not, because line two never left the wholesaler. '
       'From that moment the pharmacy has a promise to keep, and the owing line '
       'exists so that it cannot be forgotten.',
       'The first entry says both parts: what went home, what did not. Patients '
       'remember this differently from pharmacies. She remembers the bottle '
       'she did not get, not the boxes she did. So the line names the missing '
       'thing exactly.',
       'Then the cause, in one phrase: out of stock at the wholesaler. Not to '
       'excuse anybody, but because the cause decides the chase. Out of stock '
       'is chased with the wholesaler; ordered too late is chased with '
       'ourselves, and the book is honest about which.',
       'The chase and the telling travel together. Samir chased at a quarter '
       'past nine and had a day by twenty past; Grace telephoned Mrs Demir at '
       'half past. That gap, fifteen minutes between knowing and telling, is '
       'the standard this book argues for. A pharmacy that knows on Wednesday '
       'and tells on Friday has kept a secret, not a promise.',
       'Thursday closes the loop, but notice what actually closes it. Not the '
       'van arriving, and not even the box being checked in. The owing is closed '
       'when Mrs Demir has her bottle in her hand and the line is signed off. '
       'Until then the promise is still open, however near the shelf the '
       'bottle sits.',
       'One habit makes all of this cheap: write each entry when it happens, '
       'not at closing time. Six short entries written in the moment cost a '
       'minute in total. The same six, rebuilt from memory at six o’clock, '
       'cost ten minutes and two mistakes. The owing line is the counter’s '
       'kindness, and kindness survives best when it is cheap.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='When does an owing begin?  (when a prescription cannot be '
                       'filled whole)',
               pairs=[('When does an owing begin?', 'when a prescription cannot be filled whole'),
                      ('What does the first entry record?', 'both parts: what went home, what did not'),
                      ('Why is the cause written?', 'the cause decides the chase'),
                      ('What is the fifteen-minute gap?', 'between knowing and telling'),
                      ('What closes the owing?', 'the patient collecting, signed off'),
                      ('What does rebuilding the entries from memory cost?', 'ten minutes and two mistakes')])},
      post=dict(kind='short', rubric='What is wrong? Write the line correctly.',
               example='Owing: a bottle for somebody.  (Owing: Mrs A. Demir, one '
                       'bottle, named exactly)',
               pairs=[('Owing: a bottle for somebody.',
                       'the owing names the patient and the item exactly'),
                      ('Knew Wednesday, told Friday.',
                       'telling follows knowing — the same morning'),
                      ('Closed: the van came Thursday.',
                       'closed when the patient collects and the line is signed off'),
                      ('Entries written up at closing time.',
                       'each entry written when it happens')])),
 dict(title='Why the shelf must never lie', genre='professional guidance',
      fig=F.step_sequence('ONE WRONG BOX, TWO FUTURES',
            ['The wrong strength arrives, mixed in a tote of right things.',
             'Future one: it is spotted at the bench, sent back, written down. '
             'Cost: two minutes.',
             'Future two: it is put on the shelf in a hurry. It waits, looking right.',
             'Weeks later, a tired hand reaches for the usual place.',
             'The dispensing checks exist for exactly this — and the bench check '
             'is the cheapest of them all.'],
            stop_points=[2],
            note='The marked step is where this unit does its quiet safety work.'),
      fig_cap='The bench check is two minutes. Everything after future two is '
              'expensive.',
      pre=dict(rubric='Answer from what you do now.',
               how='One minute with your partner. Then compare with the checking '
                   'rule in your own pharmacy.',
               items=['Who checks your deliveries in, and against what?',
                      'What happens to a wrong item between the bench and the van '
                      'home?']),
      text=[
       'Checking a delivery looks like small work: boxes, lists, ticks. '
       'This reading is '
       'about why it is more than that. The shelf is the dispensary’s memory of what things are. '
       'Every check at the bench exists to keep that memory true.',
       'Consider what the shelf promises. A hand that reaches for the usual '
       'place trusts that the usual thing is there, at the usual strength. '
       'Almost always it is — because somebody at a bench checked boxes against a note and a note against an order '
       'before anything reached the shelf.',
       'The wrong strength is the one to fear most, because it looks so '
       'right. Same name, same box, same colours, one different number. At '
       'the bench, with the order in front of you, that number is easy to '
       'see. The order says one thing and the bottle says another, and the '
       'difference goes back in the tote. On the shelf, weeks later, the '
       'same difference hides in plain sight.',
       'This is why the rule never bends: what is wrong never touches '
       'the shelf. Not for an hour, and not behind other boxes. Later is exactly when a busy day shelves the box '
       'properly by mistake. The tote by the door, label up, is the wrong '
       'item’s only home.',
       'Dispensing has more checks later on, and they catch '
       'most of what slips through. But every later check than the bench: it stops a dispensing, it touches a '
       'patient’s prescription, it spends attention the counter needs '
       'elsewhere. The bench check costs two minutes while the morning '
       'tea is still warm. It is the cheapest safety of the whole '
       'day.',
       'How deliveries must be checked, and who checks them, is set by each '
       'pharmacy’s own written procedures and by local rules. The habit this '
       'reading argues for travels everywhere. Check at the bench, return '
       'what is wrong at once, and treat the shelf as a promise the whole '
       'day relies on.'],
      source=('Deliveries are reconciled on receipt; incorrect stock is '
              'segregated and returned.',
              'General professional guidance, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What is the shelf?  (the dispensary’s memory of what things are)',
               pairs=[('What is the shelf?', 'the dispensary’s memory of what things are'),
                      ('Why is the wrong strength the one to fear most?', 'it looks so right'),
                      ('Where is the difference easy to see?', 'at the bench, with the order in front of you'),
                      ('What is the wrong item’s only home?', 'the tote by the door, label up'),
                      ('Why do later checks cost more?', 'they stop dispensing and touch patients’ prescriptions'),
                      ('Who sets how deliveries must be checked?', 'each pharmacy’s procedures and local rules')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in six words or '
                 'fewer.',
          how='Then say which of the five your own pharmacy does differently.',
          example='The bench check keeps the shelf true.  —  true',
          bank=['the shelf is a promise', 'wrong items never reach the shelf', 'the bench is '
                'the cheapest check', 'later is the danger', 'local rules decide'],
          bank_head='What the reading said, in five lines',
          pics=['shelfunit', 'cross', 'tick', 'clock'],
          pairs=[('A wrong item may wait on the shelf if it is dealt with today.',
                  'false — it never touches the shelf'),
                 ('The wrong strength is dangerous because it looks right.', 'true'),
                 ('Downstream checks make the bench check unnecessary.',
                  'false — the bench is the cheapest check'),
                 ('“Later” is a safe time to sort the wrong box.',
                  'false — later is when it reaches the shelf'),
                 ('Checking rules are the same everywhere.',
                  'false — local procedures decide')])),
],

writing=[
 dict(title='The order book lines for one morning', genre='record entry',
      rubric='Write the four order book lines from listening 1, as the book would '
             'carry them.',
      how='One line per item: ordered, arrived, and what happened. Dates on '
          'everything.',
      fig=F.form_annotated('FOUR LINES, WRITTEN RIGHT', 'ORDER 4471  ·  MON 9 MARCH',
            [('Line 1', 'ordered 2 — arrived 2, Wed — done'),
             ('Line 2', 'ordered 1 — not arrived — note: to follow — chase today'),
             ('Line 3', 'ordered 3 — arrived 3 wrong strength — back with driver, '
              'credit asked'),
             ('Line 4', 'ordered 1 — arrived 1, Wed — done')],
            callouts=[(1, 'the gap, named — and the chase already planned'),
                      (2, 'wrong is its own story: back, credit, replacement')]),
      fig_cap='Four lines. Tomorrow’s pharmacist reads them in twenty seconds.',
      model=['Line 1: ordered 2 boxes Mon 9/3 — 2 arrived Wed — done.',
             'Line 2: ordered 1 box Mon 9/3 — not arrived — note says to follow, '
             'no date — chase today.',
             'Line 3: ordered 3 bottles Mon 9/3 — 3 arrived at wrong strength — '
             'back with driver Thu, credit asked.',
             'Line 4: ordered 1 box Mon 9/3 — 1 arrived Wed — done.'],
      scaffold=['Line 1, done:', 'Line 2, the gap:', 'Line 3, the wrong item:',
                'Line 4, done:'],
      checklist=['every line has ordered and arrived amounts',
                 'the gap line already plans its chase',
                 'the wrong item’s line has back, credit, and the day',
                 'dates sit on everything that happened']),
 dict(title='The chase note', genre='chase note',
      rubric='Write the chase entry after the telephone call in listening 2.',
      how='Who was called, when, what they answered — with its day — and who will '
          'tell the patient.',
      fig=F.form_annotated('THE CHASE, ON ONE LINE', 'ORDER 4471  ·  LINE 2',
            [('Chased', 'Wed 9.15, Castlegate, by telephone'),
             ('Their answer', 'out of stock Mon; picked now; follows Thu'),
             ('Also', 'line 3 credit raised; right strength added to Thu'),
             ('Next', 'Grace telephones Mrs Demir this morning'),
             ('By', 'S. Haddad')],
            callouts=[(1, 'the answer carries its day, or it is not written'),
                      (3, 'the chase is not done until the telling is planned')]),
      fig_cap='Five lines. The call took four minutes; the note takes forty seconds.',
      model=['Chased: Wed 9.15, Castlegate, by telephone.',
             'Answer: out of stock Monday; box picked; follows Thursday’s van.',
             'Also: line 3 credit raised; right strength added to Thursday.',
             'Next: Grace telephones Mrs Demir this morning. — S. Haddad.'],
      scaffold=['Chased — when, who, how:', 'Their answer, with its day:',
                'Anything else agreed on the call:', 'Who tells the patient, and '
                'when:'],
      checklist=['the answer has a day in it',
                 'the extra things agreed on the call are written too',
                 'the telling is given to a person and a time',
                 'your name closes the entry']),
 dict(title='The note for the patient’s bag', genre='patient note',
      rubric='Write the owing note that waits with Mrs Demir’s bag.',
      how='She collects on Thursday afternoon. The person who hands it over was not '
          'there on Wednesday. The note must carry everything they need.',
      fig=F.form_annotated('THE NOTE WITH THE BAG', 'OWING  ·  MRS A. DEMIR',
            [('Inside', 'one bottle — the rest went home Monday'),
             ('Promised', 'Thursday, after the van'),
             ('Told', 'Wednesday 9.30 by telephone; she collects Thursday pm'),
             ('If she asks why', 'out of stock at the wholesaler; chased Wednesday'),
             ('Close it', 'hand over, sign the owing off')],
            callouts=[(2, 'what she was told, so the counter says the same thing twice'),
                      (4, 'the handover closes the loop, not the van')]),
      fig_cap='Five lines. Thursday’s counter speaks with Wednesday’s voice.',
      model=['One bottle inside — the rest of the prescription went home Monday.',
             'Promised for Thursday, after the van. She was telephoned Wednesday '
             '9.30 and collects this afternoon.',
             'If she asks why: out of stock at the wholesaler; we chased it '
             'Wednesday morning.',
             'On handover: check name and date of birth, then sign the owing off.'],
      scaffold=['What is inside, and what already went home:', 'What was promised, '
                'and what she was told:', 'The why, in one line:', 'What closes it:'],
      checklist=['the note says what she was already told',
                 'the why is one calm line, with no hard words',
                 'the handover still checks name and date of birth',
                 'signing off the owing is the last instruction']),
],

review_intro='Five activities, one for each skill. None of them repeats a task you '
             'have already done: the words are the same, the sentences are new. Do '
             'them in order. They take twenty minutes.',
review=[
 dict(skill='reading', title='The missing box, in order',
   kind='order', rubric='Put the six moments of one missing item in the order they '
                        'happen.',
   how='Then say which moment your own pharmacy does at a different time, and why.',
   example='The order goes before the cut-off.  —  1',
   bank=['the order', 'the check', 'the gap', 'the chase', 'the telling', 'the close'],
   bank_head='The six moments these lines belong to',
   pics=['form', 'van', 'phone', 'tick'],
   pairs=[('The order goes at four, before the cut-off.', '1'),
          ('The delivery is checked: note against order, boxes against note.', '2'),
          ('The gap is found and written: not arrived, to follow.', '3'),
          ('The chase gets an answer with a day in it.', '4'),
          ('The patient is told the state, the chase and the promise.', '5'),
          ('The item arrives, the patient collects, the owing is signed off.', '6')],
   fig=F.step_sequence('THE LOOP, ONCE IT IS IN ORDER',
     ['The order, dated.', 'The check at the bench.', 'The gap, written honestly.',
      'The chase, pushed to a day.', 'The telling, the same morning.',
      'The close: collected and signed off.'],
     stop_points=[4],
     note='The marked step is the one most often skipped — and the one patients '
          'remember.'),
   fig_cap='The six moments, once they are in the right order.'),
 dict(skill='listening', title='Four things from 5.2 that you did not write down',
   kind='choice', rubric='Listen to 5.2 once more and circle a, b or c.',
   how='You do not need the transcript. One listening is enough. These are not the '
       'questions you answered in part 5.',
   example='Samir gives the order number   a) at once   b) at the end   c) never.   '
           'Answer: a',
   bank=['the screen', 'the credit', 'the second line', 'the thanks'],
   bank_head='The four small things to listen for this time',
   pics=['phone', 'screen', 'form', 'tick'],
   pairs=[('The Thursday promise stands on   a) hope   b) picked and routed on the '
           'screen   c) the driver’s word', 'b'),
          ('The credit is raised   a) today   b) next month   c) never', 'a'),
          ('The right strength is added to   a) Friday   b) Thursday   c) next week', 'b'),
          ('Samir ends by saying he has   a) complained   b) written it all down   '
           'c) given up', 'b')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the missing line', 'what makes Thursday a promise'],
      ['the wrong strength', 'when the credit is raised'],
      ['the chase question', 'how the call is closed']]),
   fig_cap='The same recording, listened to for different things.'),
 dict(skill='speaking', title='The patient who has heard “Thursday” before',
   rubric='Make a promise strong enough for somebody who has been let down once.',
   how='Student B is the patient and says, early: “You said Thursday last time '
       'too.” You answer with what makes this Thursday different, and what '
       'happens if it fails. Three minutes, then swap. Use the words of your own '
       'pharmacy for the fallback.',
   model=[('Partner', 'You said Thursday last time too.'),
          ('You', 'That is fair, and I remember.'),
          ('You', 'This time it is not a hope. It has been picked, and it is '
           'routed for Thursday’s van.'),
          ('You', 'And here is the difference: if it is not in by eleven, I '
           'telephone you — you do not come in for nothing.'),
          ('Partner', 'And then what?'),
          ('You', 'Then we ask another pharmacy the same morning, while you are '
           'still at home.')],
   checklist=['the doubt was accepted, not argued with',
              'the promise stood on something checkable: picked, routed',
              'the fallback had a time and a step in it',
              'the patient ended the exchange holding the plan'],
   fig=F.conversation('THE SECOND THURSDAY',
     dict(name='You', role='at the counter', skin='3', hair='brown', style='tied',
          tunic='teal'),
     dict(name='Your partner', role='let down once already', skin='4', hair='black',
          style='short', tunic='plum'),
     [('R', 'You said Thursday last time too.'),
      ('L', 'That is fair, and I remember.'),
      ('L', 'This time it has been picked and routed for Thursday’s van.'),
      ('L', 'If it is not in by eleven, I telephone you first.'),
      ('R', 'And then what?'),
      ('L', 'Then we ask another pharmacy the same morning.')],
     note='A promise to a doubter needs a difference and a fallback. This one has '
          'both.'),
   fig_cap='The promise rebuilt, with its fallback showing.'),
 dict(skill='writing', title='The order book when the chase fails',
   rubric='Write the book’s lines for a chase that got no date at all.',
   how='Not the morning from part 8. This time the wholesaler says: out of stock, '
       'no date, maybe two weeks. The patient cannot wait. Write what the book '
       'must now carry.',
   model=['Line 2: chased Wed 9.15 — out of stock, no date given, “maybe two '
          'weeks”.',
          'Decision: patient cannot wait. Offered: we ask other pharmacies '
          'today.',
          'Rang Highfield Pharmacy 9.40: they hold one box; they will keep it '
          'until noon.',
          'Mrs Demir told 9.45; she collects from Highfield this morning.',
          'Our order stands for stock replacement, not for her. — S. Haddad.'],
   scaffold=['The failed chase, quoted honestly:', 'The decision, with the patient:',
             'What was done instead, with times:', 'What was told, and to which person:',
             'What happens to our own order now:'],
   checklist=['the no-date answer is quoted, not improved',
              'the decision names what the patient could not do: wait',
              'the other pharmacy has a time attached to its promise',
              'the fate of the original order is stated'],
   fig=F.mini_table('THE SAME BOOK, A HARDER DAY',
     ['Line', 'When the chase worked', 'When it failed'],
     [['the answer', 'follows Thursday', 'no date — quoted as said'],
      ['the patient', 'told, and waits', 'cannot wait — another pharmacy found'],
      ['our order', 'closes on arrival', 'stands for stock, not for her']],
     highlight=[1]),
   fig_cap='A failed chase still fills every line — the lines just say harder '
           'things.'),
 dict(skill='reading', title='Promise or weather?',
   kind='sort', rubric='Write P for an answer the book can take, and W for weather.',
   columns=('P', 'W'),
   how='A promise has a day and can be checked. Weather is anything that only '
       'sounds like an answer. Then find one W sentence you have heard from a '
       'real supplier, in your own words.',
   example='It follows on Thursday’s van.  —  P',
   bank=['a day', 'checkable', 'soon-ish', 'hope'],
   bank_head='What an answer can be made of',
   pics=['calendar', 'tick', 'phone', 'speech'],
   pairs=[('It follows on Thursday’s van.', 'P'),
          ('It should not be long now.', 'W'),
          ('Picked and routed; with your normal delivery tomorrow.', 'P'),
          ('These things usually sort themselves out.', 'W'),
          ('Out of stock until the 20th; it is on the first van after.', 'P'),
          ('We are looking into it.', 'W')],
   fig=F.contrast('TWO ANSWERS ON THE SAME TELEPHONE',
     'WEATHER', ['Soon.', 'We are looking into it.', 'Should not be long.'],
     'PROMISES', ['Thursday’s van.', 'Picked and routed.', 'The 20th, first van '
                  'after.'],
     'Nothing here can be checked.', 'Every line here can be checked tomorrow.'),
   fig_cap='The book takes promises. The bin takes weather.'),
],

fluency=dict(
  title='The loop, three times',
  rubric='Run the whole missing-item loop out loud, to three different partners.',
  how='Four minutes with the first partner, three with the second, two with the '
      'third. Say the same loop every time. Nothing new goes in.',
  content=['Report the check: what has arrived, what has not.',
           'Chase with the number and the line, and ask: has it been sent?',
           'Push the answer to a day, and say what you write.',
           'Tell the patient: the state first, then the chase, then the promise.',
           'Give the fallback: if it fails, we telephone first and ask another '
           'pharmacy.',
           'Close the loop: collected, signed off, book shut.'],
  words=['the order', 'the delivery', 'to arrive', 'missing', 'to send back',
         'to chase', 'to follow', 'the wholesaler'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can carry one missing box from the bench to a kept promise without '
        'notes, which is a whole week’s trust earned in one morning.',
  ask='Which link of the loop came out weakest the third time, and what will you '
      'drill?',
  icons=['van', 'phone', 'speech', 'tick']),

cases_intro='Three short cases from one week of deliveries. Each one can be '
            'answered in more than one way. Work in threes. Say what you would do, '
            'and give a reason every time. The words you need are under each case.',
cases=[
 dict(tier='B', title='The gap found at five o’clock',
  situation=['Thursday, five o’clock. Grace finds Monday’s order book open: line '
             'two was marked “to follow” on Wednesday — and nobody chased it. '
             'The wholesaler’s lines close at half past five.',
             'Mrs Demir was promised her bottle “after the van today”. The van '
             'came and went at eleven. Nobody checked line two against it.'],
  who=['Grace Mensah', 'Rosa Almeida'],
  facts=['The chase that should have happened on Wednesday did not.',
         'The wholesaler closes in thirty minutes.',
         'The van came at eleven; nobody checked line two against it.',
         'Mrs Demir expects her bottle today.'],
  question='What is done in the next thirty minutes, and in what order?',
  questions=['What is the very first step, and why that one?',
             'What is said to Mrs Demir if the bottle is truly not in?',
             'What does the book say tonight about the chase that never happened?'],
  words=['to chase', 'missing', 'the order book', 'an owing', 'to follow'],
  language=[('Racing the clock', ['Check the totes first — it may have come.',
                                  'Call before half past: order, line, has it '
                                  'been sent?']),
            ('Owning the gap', ['The chase was missed; the book says so tonight.',
                                'She hears the truth and the new plan in one '
                                'call.'])],
  how='In threes. Five minutes. One person writes the order of steps as a list.',
  point='You can turn a discovered mistake into thirty minutes of right steps, '
        'in the right order.',
  ask='Say your group’s first step and your last one, with their times.',
  note='Check before you chase: the bottle may be sitting in a tote. More than '
       'one order of steps can work — say why yours is best.',
  icons=['clock', 'phone', 'form', 'speech'],
  guidance=('Common practice', 'Missed follow-ups are recorded honestly and '
            'recovered the same day',
            'General professional guidance, 2025–2026.')),
 dict(tier='C', title='The driver at the door with the wrong cold box',
  situation=['The van arrives at eleven with two totes and one cold box. The '
             'cold box is for another pharmacy — the name on it is Highfield, '
             'not Millbrook. The driver is already late and wants to take it '
             'straight on.',
             'Millbrook’s own cold line — insulin for a named patient, due '
             'today — is not on the van at all.'],
  who=['Samir Haddad'],
  facts=['The cold box on the van belongs to another pharmacy.',
         'Millbrook’s own cold line is not on the van.',
         'The driver is late and wants to leave at once.',
         'Cold items cannot wait while paperwork is argued about.'],
  question='What does Samir do before the van leaves, and what can wait?',
  questions=['What must be decided while the driver is still at the door?',
             'What does Samir sign, and what does he refuse to sign?',
             'Who chases the missing insulin, and starting when?'],
  words=['the delivery', 'the driver', 'missing', 'to chase', 'the note'],
  language=[('At the door', ['This cold box is not ours — it goes with you, now.',
                             'Our cold line is not on your van. I am noting '
                             'that on the sheet before you go.']),
            ('The chase', ['A cold item, due today, for a named patient — this '
                           'is chased now, not this afternoon.'])],
  how='In threes. Five minutes. Try the door sentences out loud before you choose.',
  point='You can hold a late driver at the door for ninety seconds and get both '
        'cold-chain problems on paper before the van moves.',
  ask='Say the sentence you write on the driver’s sheet, word for word.',
  note='The wrong cold box must leave with the van — it cannot sit at Millbrook. '
       'Say why.',
  icons=['van', 'fridge', 'form', 'phone']),
 dict(tier='C', title='The invoice that does not match anything',
  situation=['Friday afternoon. The invoice from Castlegate lists five lines for '
             'Monday’s order. The order book shows four. The extra line is three '
             'boxes of something Millbrook never ordered — and never received.',
             'Petra finds it while signing invoices. The amount is small. It '
             'would be very easy to pay it and move on.'],
  who=['Petra Horakova'],
  facts=['The invoice has a line the order book has never seen.',
         'Nothing matching that line ever arrived.',
         'The amount is small and the week is nearly over.',
         'Invoices signed today are paid next week.'],
  question='What does Petra do with the invoice, and what does she write where?',
  questions=['Why does a small wrong line matter at all?',
             'What exactly is said to the wholesaler, with which papers open?',
             'What does the order book gain from a mistake that was never ours?'],
  words=['the invoice', 'the order', 'the note', 'to chase', 'the order book'],
  language=[('Holding the line', ['This line is on no order and came in no tote.',
                                  'The invoice is not signed until the line is '
                                  'gone.']),
            ('Keeping it kind', ['No hard words — just three papers that must agree.',
                                 'Your note, our order, your invoice: one of '
                                 'them is wrong.'])],
  how='In threes. Five minutes. One person is the wholesaler on the telephone.',
  point='You can refuse to sign a small wrong thing without making a small war '
        'of it.',
  ask='Say the one sentence that goes to the wholesaler, at telephone speed.',
  note='Paying small wrong lines teaches a supplier’s system to keep making '
       'them. Say that kindly.',
  icons=['form', 'phone', 'balance', 'tick']),
],

end_fig_title='THE ORDER, IN ORDER',
end_fig_steps=['Send the order before the cut-off, and date it.',
               'Check the delivery: note against order, boxes against note — cold '
               'first.',
               'Write the gaps honestly: not arrived, to follow — with or without '
               'a date.',
               'Chase with the number and the line, and push the answer to a day.',
               'Tell the patient the same morning: the state, the chase, the '
               'promise.',
               'Close the loop: collected, signed off — and look at the book every '
               'evening.'],
end_fig_note='Six steps. If you only remember one, remember: no day, no answer.',
end_fig_cap='The whole of Unit 3 on one page.',

# ---- what closes each part, and the space it has to fill -----------------
p1_recap=['You have told the story of one wrong delivery in English.',
          'You have read an order book page and found the line this whole unit '
          'lives on: not here yet, with a day.'],
p1_ask='Which of the three questions was hardest to answer in English?',
p1_icons=['form', 'van', 'phone', 'tick'],
p2_recap=['Eight words you can now say: the order, the delivery, to arrive, '
          'missing, to send back, to chase, to follow, the wholesaler.',
          'Ten sentences that carry an order from the book to the shelf.',
          'One rule to keep: the story takes a date; the state of now takes the '
          'perfect.'],
p2_ask='Which three of the eight words would you use to chase a missing line?',
p3_recap=['You have gone from knowing a word when you see it to saying it '
          'yourself.',
          'Every word in this part comes back in the listening, so say them out '
          'loud now.'],
p3_ask='Say four of the eight words without looking at the page.',
p3_icons=['form', 'van', 'phone', 'speech'],
p4_recap=['We ordered on Monday: the story, dated. It has not arrived yet: the '
          'state, still open.',
          'The patient hears the state first. The story comes only if they ask.'],
p4_ask='Answer “where is my medicine?” in two sentences, using both tenses.',
p10_recap=['You can check a delivery, chase a gap to a real day, tell a patient '
           'the whole answer, and close an owing properly.',
           'You can write the three records of the loop: the book lines, the '
           'chase note, and the note that waits with the bag.',
           'Unit 4 counts the shelf itself — and the numbers do not add up. The '
           'two tenses keep working underneath.'],
p10_ask='Run the loop from memory: check, chase, tell, close — one sentence each.',
)

for _i, _pt in enumerate([
    'You now know the bench check’s order: cold first, note against order, boxes '
    'against note, and the book before anything else moves.',
    'You now know what a chase sounds like when it works: the number first, the '
    'one question, and an answer pushed until it carries a day.',
    'You now know how a promise is passed to a patient: the state, the chase, '
    'the day — and the fallback that makes it believable.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What went in first, and which line needs the call?'
U['listening'][1]['ask'] = 'What made Thursday a promise instead of a hope?'
U['listening'][2]['ask'] = 'What three things did Mrs Demir hear, in order?'

for _i, _pt in enumerate([
    'You can report a morning so the pharmacist knows the state, the steps taken '
    'and what is left, in under a minute.',
    'You can chase so that every call ends with a day and a written line.',
    'You can run the whole loop — bench, phone, counter — and the patient hears '
    'the book’s own words.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'An order book works because its rules are few: gaps named, answers dated, '
    'wrong items returned, owings owned.',
    'An owing is a promise with a name on it, and it closes when the person '
    'collects — not when the van arrives.',
    'The bench check is the cheapest safety of the day: what is wrong never '
    'touches the shelf.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'Four honest lines a day keep a week of deliveries readable in twenty '
    'seconds.',
    'A chase note turns four minutes of telephone into forty seconds of '
    'memory that lasts.',
    'A bag note lets Thursday’s counter speak with Wednesday’s voice.']):
    U['writing'][_i]['point'] = _pt
