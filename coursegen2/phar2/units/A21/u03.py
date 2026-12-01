# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=3,
level='A2.1',
allow=['strength', 'quantity', 'favour', 'ink', 'arrow', 'author'],
title='What Is Written, and What Is Missing',
strap='CEFR A2.1  ·  Grammar: there is, there are, there is no  ·  The '
      'paper is read line by line, and the empty places are found while '
      'the person is still here',
threads={'domain': ['the line', 'the strength', 'the quantity'],
         'function': ['reading through in order', 'marking what is '
                      'missing', 'passing it on, not fixing it']},
can_do=['read a prescription through, line by line, in one order',
        'say what is there: there is a signature, there are two items',
        'say what is missing: there is no strength on item two',
        'mark the empty place and pass the paper on',
        'never fill in a missing thing yourself'],
recycles='Unit 2’s take-in. The paper is in your hands and the person '
         'is still at the counter; now you read what the paper says.',
prepares='Unit 7, where the missing thing is chased by telephone, and '
         'Unit 8, where the label is checked the same way.',

warm=['A prescription has only a few lines. Which lines could be '
      'empty — and which empty line is the worst?',
      'Who is allowed to fill in a missing thing on a prescription? '
      'Think before you answer.',
      'Why is a missing thing best found now, at the counter, and not '
      'at four o’clock?'],
warm_fig=F.mini_table('THE LINES OF THE PAPER',
    ['Line', 'What should be there'],
    [['the top', 'the person: name, address, date of birth'],
     ['each item line', 'the medicine, the strength, the quantity'],
     ['the directions', 'how to take it, in words'],
     ['the bottom', 'the signature and the date'],
     ['the back', 'sometimes a note from the surgery']],
    highlight=[1]),
warm_fig_cap='Five places to read, in order. Each item line carries '
             'three things — and any of the three can be missing.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE READ-THROUGH',
    [('the line','form'),('the strength','counttriangle'),
     ('the quantity','balance'),('to mark','pen'),
     ('to pass on','send')], cols=5,
    note='Five words. You will read a whole prescription with them by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five places to read on a prescription: '
             'the top, the item lines, the directions, the bottom and '
             'the back.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back to this page whenever a '
              'task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 3',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the line', pos='noun', thread='domain',
      definition='one written row on the prescription',
      example='Read the paper line by line, top to bottom.',
      collocation='the item line  ·  line by line', recycle=[4, 8]),
 dict(term='the strength', pos='noun', thread='domain',
      definition='how strong the medicine is, written as a number',
      example='There is no strength on the second item.',
      collocation='the strength is missing  ·  check the strength', recycle=[4, 7]),
 dict(term='the quantity', pos='noun', thread='domain',
      definition='how much to supply, written as a number',
      example='The quantity says how much we give.',
      collocation='the quantity line  ·  no quantity written', recycle=[4, 6]),
 dict(term='the date', pos='noun', thread='domain',
      definition='the day the prescriber signed the paper',
      example='An old date is a question for the pharmacist.',
      collocation='signed and dated  ·  the date at the bottom', recycle=[5, 7]),
 dict(term='to read through', pos='verb', thread='function',
      definition='to read the whole paper, in one order, every time',
      example='Read through before the person leaves.',
      collocation='read it through  ·  a full read-through', recycle=[5, 8]),
 dict(term='to find', pos='verb', thread='function',
      definition='to see the thing that is missing or strange',
      example='The counter finds; the pharmacist decides.',
      collocation='find the gap  ·  found at the counter', recycle=[5, 9]),
 dict(term='to mark', pos='verb', thread='function',
      definition='to show the empty place with a light pencil note',
      example='Mark the gap; never write in the gap.',
      collocation='mark it in pencil  ·  a marked paper', recycle=[6, 8]),
 dict(term='to pass on', pos='verb', thread='function',
      definition='to carry the marked paper to the pharmacist',
      example='Pass it on with the person still here.',
      collocation='pass it on now  ·  passed on, not fixed', recycle=[6, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the gap', definition='the empty place where something '
      'should be written',
      example='A gap on an item line stops the supply.'),
 dict(term='the directions', definition='the words that say how to '
      'take the medicine',
      example='The directions become the label in Unit 8.'),
 dict(term='the item line', definition='the row that carries one '
      'medicine',
      example='Each item line carries three things.'),
 dict(term='readable', definition='clear enough to read without '
      'guessing',
      example='If a line is not readable, ask now.'),
 dict(term='in pencil', definition='with a pencil, so nothing is '
      'changed for ever',
      example='The counter marks in pencil, at the edge.'),
 dict(term='the edge of the paper', definition='the empty border, '
      'outside the lines',
      example='Marks live at the edge, never in the gap.'),
 dict(term='the order', definition='the same path through the paper '
      'every time',
      example='Top, items, directions, bottom, back — that order.'),
 dict(term='complete', definition='with nothing missing',
      example='Only a complete paper goes to the bench.'),
 dict(term='the prescriber', definition='the person who wrote and '
      'signed the paper',
      example='Only the prescriber can fill a gap, or the '
              'pharmacist after a call.'),
 dict(term='the query', definition='the question that travels with '
      'the marked paper',
      example='The query says what is missing and where.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They read a prescription out loud and '
               'hand its gaps to the right person.',
phrases=[
 ('Saying what is there',
  ['There is a signature, and there is a date.',
   'There are two items on this prescription.']),
 ('Saying what is missing',
  ['There is no strength on the second item.',
   'There is no quantity here — the line is empty.']),
 ('Marking and passing on',
  ['I will mark it in pencil, at the edge.',
   'This goes to the pharmacist now, with a query.']),
 ('Keeping the person',
  ['One moment, please — one line needs a check.',
   'Thank you for waiting; it is quicker while you are here.']),
],
phrase_note='There is for one thing; there are for more than one; '
            'there is no for the gap. The counter says what it sees — '
            'it never writes what it hopes.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the lines-of-the-paper table above. Do this before you '
      'read anything else in this unit.',
  pairs=[('the line', 'one written row on the prescription'),
         ('the strength', 'how strong, written as a number'),
         ('the quantity', 'how much to supply'),
         ('to read through', 'to read the whole paper, in one '
          'order'),
         ('to mark', 'to show the empty place in pencil'),
         ('to pass on', 'to carry the marked paper to the '
          'pharmacist')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='Read the paper line by line, top to bottom.',
      how='The eight terms are on the preview page.',
      pairs=[('Read the paper ____________ by ____________.', 'line … line'),
             ('There is no ____________ on the second item.', 'strength'),
             ('The ____________ says how much we give.', 'quantity'),
             ('Signed and ____________d, at the bottom.', 'date'),
             ('____________ it ____________ before the person '
              'leaves.', 'Read … through'),
             ('The counter ____________s; the pharmacist '
              'decides.', 'find'),
             ('____________ the gap; never write in the gap.', 'Mark'),
             ('____________ it ____________ with the person still '
              'here.', 'Pass … on')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the line / the strength / the quantity / to mark  —  '
              'to mark is a verb, the others are on the paper',
      bank=['a thing on the paper', 'something the counter does',
            'a person', 'an empty place'],
      bank_head='The four groups these words fall into',
      pics=['form', 'pen', 'person', 'cross'],
      pairs=[('the line / the strength / the quantity / to mark', 'to mark'),
             ('to read through / to find / to pass on / the '
              'date', 'the date'),
             ('the gap / the empty line / the missing strength / '
              'the prescriber', 'the prescriber'),
             ('the top / the bottom / the back / the query', 'the query'),
             ('readable / complete / in pencil / the item '
              'line', 'the item line')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='line by line',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('line by ____________', 'line'),
             ('check the ____________', 'strength'),
             ('no ____________ written', 'quantity'),
             ('signed and ____________', 'dated'),
             ('a full ____________-through', 'read'),
             ('mark it in ____________', 'pencil')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Say what is there.  (There is a signature, and there '
              'is a date.)',
      how='Use the sentences from the preview page. Then, in your '
          'own words, tell your partner what you would say about a '
          'paper with one empty line.',
      pairs=[('Say what is there.',
              'There is a signature, and there is a date.'),
             ('Count the items.',
              'There are two items on this prescription.'),
             ('Say the gap.',
              'There is no strength on the second item.'),
             ('Mark it.',
              'I will mark it in pencil, at the edge.'),
             ('Pass it on.',
              'This goes to the pharmacist now, with a query.'),
             ('Keep the person.',
              'One moment, please — one line needs a '
              'check.')]),
],

g_point='there is, there are, and there is no',
g_source='the saying-what-is-there sentences on the preview page',
g_rule=['There is says one thing exists: there is a signature.',
        'There are counts more than one: there are two items.',
        'There is no says the gap: there is no strength here.',
        'The question turns it round: is there a date? are there '
        'two items?',
        'Short answers keep the shape: yes, there is; no, there is '
        'not.'],
g_mnemonic_title='FOUR SHAPES OF READING OUT LOUD',
g_mnemonic=[('there is …', 'one thing is on the paper',
             'There is a date at the bottom.', 'tick'),
            ('there are …', 'more than one thing',
             'There are two items.', 'counttriangle'),
            ('there is no …', 'the gap, said plainly',
             'There is no quantity on item two.', 'cross'),
            ('is there …?', 'the checking question',
             'Is there a signature? — Yes, there is.', 'book')],
g_mnemonic_cap='One, many, the gap, and the question: four shapes '
               'read every paper in the building.',
g_mnemonic_note='If you only learn one thing, learn there is no — the '
                'counter’s most important sentence is about an empty '
                'place.',
g_fig=('TWO WAYS TO READ A PAPER', 'READING WITH HOPE',
       ['It is probably all there.',
        'The strength will be the usual one.',
        'The doctor knows what they meant.',
        'It can be sorted at the bench.'],
       'READING WHAT IS THERE',
       ['There is a signature; there is a date.',
        'There are two items.',
        'There is no strength on item two.',
        'Marked, and passed on — now.'],
       'hope fills gaps with guesses',
       'reading says only what it sees'),
g_fig_cap='The same paper, read two ways. Hope is the counter’s '
          'enemy; there is no is its friend.',
g_tasks=[
 dict(kind='gap', rubric='Write there is, there are, or there is '
                         'no.',
      example='____________ a signature at the bottom.  →  There is',
      pairs=[('____________ a signature at the bottom.', 'There is'),
             ('____________ two items on this paper.', 'There are'),
             ('____________ strength on the second item.', 'There is no'),
             ('____________ a date next to the signature.', 'There is'),
             ('____________ three medicines this time.', 'There are'),
             ('____________ quantity — the line is empty.', 'There is no')]),
 dict(kind='short', rubric='Rewrite the hoping sentence as a reading '
                           'sentence.',
      example='It is probably all there.  →  There is a signature; '
              'there is a date; there are two items.',
      pairs=[('It is probably all there.',
              'There is a signature, there is a date, and there '
              'are two items.'),
             ('The strength will be the usual one.',
              'There is no strength written — that is a gap.'),
             ('The doctor knows what they meant.',
              'There is no quantity on the line — the paper must '
              'say it.'),
             ('It can be sorted at the bench.',
              'There is a gap, so it is marked and passed on '
              'now.'),
             ('Someone will notice later.',
              'There is a missing date — I am saying it now.'),
             ('It looks fine to me.',
              'There is a signature, and there is a readable '
              'strength on each item.')]),
 dict(kind='short', rubric='Answer from the lines-of-the-paper table '
                           'at the start of this unit.',
      example='What is at the top?  (the person: name, address, date '
              'of birth)',
      pairs=[('What is at the top?', 'the person: name, address, '
              'date of birth'),
             ('What does each item line carry?', 'the medicine, '
              'the strength, the quantity'),
             ('What do the directions say?', 'how to take it, in '
              'words'),
             ('What is at the bottom?', 'the signature and the '
              'date'),
             ('What is sometimes on the back?', 'a note from the '
              'surgery'),
             ('Which line carries three things?', 'each item '
              'line')]),
 dict(kind='gap', rubric='Find what is wrong in each line and write '
                         'the right word.',
      example='There is two items on the paper.  →  are',
      pairs=[('There is two items on the paper.', 'are'),
             ('There are a date at the bottom.', 'is'),
             ('There is not strength on item two.', 'no'),
             ('Is there two medicines this time?', 'Are'),
             ('Mark the gap and write in the gap.', 'never'),
             ('The counter finds; the counter decides.', 'pharmacist')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the '
             'task after. The transcripts are at the back of this '
             'book, but do not read them first.',
listening=[
 dict(title='A paper read out loud, whole', genre='counter '
            'reading',
      what='Rosa reading a complete prescription through, line by '
           'line, with Samir listening',
      speakers=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'Top first. There is a name, an address, '
                        'a date of birth.'),
                  ('R', 'Good. The items?'),
                  ('L', 'There are two. Each has a strength and '
                        'a quantity.'),
                  ('R', 'Bottom?'),
                  ('L', 'There is a signature, and there is a '
                        'date.'),
                  ('R', 'Then this paper is complete.')],
      conv_note='Six turns: the whole read-through, said out '
                'loud.',
      conv_cap='A complete paper, read in the fixed order: top, '
               'items, directions, bottom, back.',
      fig=F.step_sequence('THE READ-THROUGH, IN ORDER',
            ['The top: the person’s three details.',
             'Each item line: medicine, strength, quantity.',
             'The directions: how to take it.',
             'The bottom: signature and date.',
             'The back: one turn, in case of a note.'],
            note='Five stops, same order every time. Listen for '
                 'what Rosa says at each stop.'),
      fig_cap='The read-through, before you hear it.',
      script=[('Samir', 'Read me this one out loud. Every '
               'line.'),
              ('Rosa', 'Top first. There is a name: Mariam '
               'Abadi.'),
              ('Rosa', 'There is an address, and a date of '
               'birth.'),
              ('Samir', 'So the top is complete. The items?'),
              ('Rosa', 'There are two items.'),
              ('Rosa', 'Item one: there is a strength, and a '
               'quantity.'),
              ('Rosa', 'Item two: strength and quantity '
               'again. Both readable.'),
              ('Samir', 'Directions?'),
              ('Rosa', 'There are directions for both. In words, not signs.'),
              ('Samir', 'Why do the words matter?'),
              ('Rosa', 'Signs can be read two ways. Words cannot.'),
              ('Samir', 'Now the bottom. The part people '
               'forget.'),
              ('Rosa', 'There is a signature. And there is a '
               'date — last Tuesday.'),
              ('Samir', 'And the back?'),
              ('Rosa', 'One turn. Nothing on the back.'),
              ('Samir', 'Why turn it at all?'),
              ('Rosa', 'For the one day when something is there.'),
              ('Samir', 'So what do you say about this '
               'paper?'),
              ('Rosa', 'It is complete. Nothing is missing.'),
              ('Samir', 'Say it the long way. The way that shows it is true.'),
              ('Rosa', 'There is a person, there are two full '
               'items, there are directions.'),
              ('Rosa', 'There is a signature, and there is a '
               'date.'),
              ('Samir', 'That sentence is the whole job.'),
              ('Rosa', 'And it took twenty seconds.'),
              ('Samir', 'Twenty seconds, every paper, same order. That is the work.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the order of the '
                 'read-through.',
          how='Use the five-stops figure. Decide, then listen.',
          example='The read-through starts at   a) the bottom   b) '
                  'the top   c) the back.   Answer: b',
          bank=['the top', 'the items', 'the bottom', 'the back'],
          bank_head='The stops of the read-through',
          pics=['person', 'pill', 'pen', 'form'],
          pairs=[('After the top come   a) the items   b) the back '
                  '  c) the signature', 'a'),
                 ('Each item line should carry   a) one thing   b) '
                  'two things   c) three things', 'c'),
                 ('The back gets   a) nothing   b) one turn   c) a '
                  'pencil mark', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Top first. There is a name: Mariam Abadi.',
               pairs=[('There is an address, and a date of '
                       '____________.', 'birth'),
                      ('There are two ____________.', 'items'),
                      ('Both ____________.', 'readable'),
                      ('There are directions for both. In '
                       '____________, not signs.', 'words'),
                      ('And there is a date — last '
                       '____________.', 'Tuesday'),
                      ('Twenty seconds, every paper, same '
                       '____________.', 'order')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Where does the read-through start?  (at the '
                       'top, with the person)',
               pairs=[('Where does the read-through start?',
                       'at the top, with the person'),
                      ('What does each item line carry here?',
                       'a strength and a quantity, both '
                       'readable'),
                      ('What is on the back?',
                       'nothing — but it still gets one turn'),
                      ('What is the long sentence that shows the paper is complete?',
                       'there is a person, two full items, '
                       'directions, a signature and a date'),
                      ('How long did the whole read take?',
                       'about twenty seconds')])),
 dict(title='The short list of missing things', genre='colleague '
            'coaching',
      what='Petra teaching Rosa the gaps that matter most, and the '
           'two rules of marking',
      speakers=['Petra Horakova', 'Rosa Almeida'],
      conv_lines=[('L', 'Four gaps stop a paper: signature, '
                        'date, strength, quantity.'),
                  ('R', 'And when I find one?'),
                  ('L', 'Mark it in pencil, at the edge. Rule '
                        'one.'),
                  ('R', 'And rule two?'),
                  ('L', 'Never write in the gap. Not one '
                        'letter.'),
                  ('R', 'The counter finds; the pharmacist '
                        'decides.')],
      conv_cap='The short list, and the two rules that keep the '
               'counter honest.',
      fig=F.mini_table('THE GAPS THAT STOP A PAPER',
            ['The gap', 'Why it stops everything'],
            [['no signature', 'the paper is not real without it'],
             ['no date', 'nobody knows if it is still good'],
             ['no strength', 'which one of three bottles?'],
             ['no quantity', 'how much is “some”?'],
             ['unreadable line', 'a guess is not a reading']],
            highlight=[2]),
      fig_cap='Five gaps, one rule: found at the counter, marked '
              'at the edge, passed on whole.',
      script=[('Rosa', 'You said there is a short list. The '
               'gaps that matter most.'),
              ('Petra', 'Four of them. Signature, date, '
               'strength, quantity.'),
              ('Rosa', 'Why those four?'),
              ('Petra', 'No signature — the paper is not real.'),
              ('Petra', 'No date — nobody knows if it is '
               'still good.'),
              ('Rosa', 'And the strength?'),
              ('Petra', 'One medicine can come in three '
               'strengths.'),
              ('Petra', 'No strength means: which of three '
               'bottles? A guess.'),
              ('Rosa', 'And we never guess.'),
              ('Petra', 'Never. The quantity is the same '
               'story. “Some” is not a number.'),
              ('Rosa', 'So I find a gap. What exactly do I '
               'do?'),
              ('Petra', 'Rule one: mark it. Pencil, at the '
               'edge, a small arrow.'),
              ('Rosa', 'Why pencil?'),
              ('Petra', 'Because the paper is not ours. '
               'Pencil can leave again.'),
              ('Petra', 'Rule two: never write in the gap '
               'itself. Not one letter.'),
              ('Rosa', 'Even if I am sure?'),
              ('Petra', 'Sure is a feeling. The gap belongs '
               'to the prescriber.'),
              ('Petra', 'Our pharmacist can phone the '
               'surgery. That is Unit 7.'),
              ('Rosa', 'So: find, mark, pass on. With the '
               'person still here.'),
              ('Petra', 'Say it kindly: one moment, please — one line needs a check.'),
              ('Rosa', 'The counter finds; the pharmacist '
               'decides.'),
              ('Petra', 'Write that over the till. It is the '
               'whole unit.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the counter does '
                 'with a gap.',
          how='Use the gaps table. Decide, then listen.',
          example='The counter   a) fills the gap   b) marks the gap '
                  '  c) hides the gap.   Answer: b',
          bank=['the signature', 'the date', 'the strength',
                'the quantity'],
          bank_head='The four gaps of the short list',
          pics=['pen', 'calendar', 'counttriangle', 'balance'],
          pairs=[('The short list has   a) three gaps   b) four '
                  'gaps   c) ten gaps', 'b'),
                 ('The mark is made in   a) ink   b) pencil   c) '
                  'red', 'b'),
                 ('The gap belongs to   a) the counter   b) the '
                  'prescriber   c) the queue', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Four of them. Signature, date, strength, '
                       'quantity.',
               pairs=[('No signature — the paper is not '
                       '____________.', 'real'),
                      ('One medicine can come in three '
                       '____________.', 'strengths'),
                      ('“Some” is not a ____________.', 'number'),
                      ('Pencil, at the edge, a small '
                       '____________.', 'arrow'),
                      ('Because the paper is not '
                       '____________.', 'ours'),
                      ('Sure is a ____________.', 'feeling')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What are the four gaps?  (signature, date, '
                       'strength, quantity)',
               pairs=[('What are the four gaps?',
                       'signature, date, strength, quantity'),
                      ('Why pencil and not ink?',
                       'the paper is not ours — pencil can leave '
                       'again'),
                      ('What is rule two?',
                       'never write in the gap itself'),
                      ('Why is “sure” not enough?',
                       'sure is a feeling; the gap belongs to '
                       'the prescriber'),
                      ('What is the sentence for over the till?',
                       'the counter finds; the pharmacist '
                       'decides')])),
 dict(title='The paper with no strength', genre='told experience',
      what='Samir telling the story of a two-strength medicine, an '
           'empty line, and a bus that waited',
      speakers=['Samir Haddad', 'Grace Mensah'],
      conv_lines=[('L', 'The item line said the medicine — and '
                        'no strength.'),
                  ('R', 'And it comes in two strengths.'),
                  ('L', 'Two. The gap could have been either '
                        'bottle.'),
                  ('R', 'Who filled it in the end?'),
                  ('L', 'The surgery, by phone, in four '
                        'minutes.'),
                  ('R', 'Because you found it while she was '
                        'still here.')],
      conv_cap='An empty line, found in time, filled by the only '
               'people allowed to fill it.',
      fig=F.contrast('ONE EMPTY LINE, TWO ENDINGS',
            'FOUND AT THE BENCH, LATER', ['The person is gone.',
                                          'The surgery phone is '
                                          'busy.',
                                          'The bag misses four '
                                          'o’clock.',
                                          'Somebody is tempted '
                                          'to guess.'],
            'FOUND AT THE COUNTER, NOW', ['The person waits two '
                                          'minutes.',
                                          'The pharmacist '
                                          'phones at once.',
                                          'The surgery answers: '
                                          'the lower one.',
                                          'The bag is ready at '
                                          'four.'],
            'late means guessing pressure', 'early means a '
            'small, boring fix'),
      fig_cap='The same gap, found at two moments. Early gaps are '
              'boring; late gaps are dangerous.',
      script=[('Grace', 'Tell Rosa the no-strength story. She '
               'should hear it this week.'),
              ('Samir', 'Last spring. A Tuesday afternoon, '
               'not even busy.'),
              ('Samir', 'A prescription for Mrs Vane. Two '
               'items.'),
              ('Grace', 'And you read it through at the '
               'counter.'),
              ('Samir', 'Same order as always. Top: '
               'complete. Item one: complete.'),
              ('Samir', 'Item two: the medicine, the '
               'quantity — and no strength.'),
              ('Grace', 'And that medicine comes in two '
               'strengths.'),
              ('Samir', 'Two. A low one and a high one.'),
              ('Samir', 'The empty line could have been '
               'either bottle.'),
              ('Grace', 'What did you say to Mrs Vane?'),
              ('Samir', 'One moment, please. One line needs '
               'a check.'),
              ('Samir', 'She had a bus in twenty minutes. '
               'She told me so.'),
              ('Grace', 'And you still did not hurry the '
               'gap.'),
              ('Samir', 'I marked it in pencil and passed '
               'it on.'),
              ('Samir', 'Petra phoned the surgery. Four '
               'minutes.'),
              ('Grace', 'And the answer?'),
              ('Samir', 'The lower strength. The doctor '
               'said thank you for asking.'),
              ('Grace', 'And Mrs Vane?'),
              ('Samir', 'Caught her bus. Bag ready at '
               'four.'),
              ('Grace', 'Now say the other ending. The '
               'bench ending.'),
              ('Samir', 'Found at five, person gone, phone '
               'busy, no bag at four.'),
              ('Samir', 'And a tired hand near the wrong '
               'bottle.'),
              ('Grace', 'Early gaps are boring.'),
              ('Samir', 'That is the goal. Boring, every '
               'time.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose who filled the empty '
                 'line.',
          how='Look at the two-endings figure. Decide, then '
              'listen.',
          example='The gap was filled by   a) Samir   b) the surgery '
                  '  c) nobody.   Answer: b',
          bank=['the empty line', 'the two strengths', 'the '
                'pencil mark', 'the phone call'],
          bank_head='The four pieces of the story',
          pics=['cross', 'counttriangle', 'pen', 'phone'],
          pairs=[('The medicine came in   a) one strength   b) two '
                  'strengths   c) five strengths', 'b'),
                 ('Mrs Vane had   a) a taxi   b) a bus   c) all '
                  'day', 'b'),
                 ('The surgery answered in   a) four minutes   b) '
                  'four hours   c) four days', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Same order as always. Top: complete.',
               pairs=[('Item two: the medicine, the quantity — '
                       'and no ____________.', 'strength'),
                      ('A low one and a ____________ one.', 'high'),
                      ('The empty line could have been either '
                       '____________.', 'bottle'),
                      ('I marked it in ____________ and passed '
                       'it on.', 'pencil'),
                      ('The doctor said thank you for '
                       '____________.', 'asking'),
                      ('Early gaps are ____________.', 'boring')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What was missing on item two?  (the '
                       'strength)',
               pairs=[('What was missing on item two?',
                       'the strength — and the medicine comes in '
                       'two'),
                      ('Why was the gap dangerous?',
                       'the empty line could have meant either '
                       'bottle'),
                      ('What did Samir do with the gap?',
                       'marked it in pencil and passed it on'),
                      ('Who gave the missing strength?',
                       'the surgery, by phone, through the '
                       'pharmacist'),
                      ('What is the goal for every gap?',
                       'boring — found early, fixed small')])),
],

speaking=[
 dict(title='The read-through, said out loud', genre='scripted '
            'model',
      rubric='Read a prescription through out loud: top, items, '
             'directions, bottom, back.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and, in your own words, read your partner’s paper card '
          'through in the same order.',
      model=[('You', 'Top first. There is a name, an address, a '
              'date of birth.'),
             ('You', 'There are two items.'),
             ('You', 'Item one: strength and quantity, both '
              'there.'),
             ('You', 'Item two: there is no strength. That is a '
              'gap.'),
             ('You', 'Bottom: there is a signature, and there is '
              'a date.'),
             ('You', 'One gap. Marked, and passed on.')],
      conv=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'Item two: there is no strength.'),
                  ('R', 'So what happens now?'),
                  ('L', 'Pencil at the edge, and the pharmacist '
                        'has it.'),
                  ('R', 'With the person still here. Good.')],
      frame=[['Change this', 'To this'],
             ['two items', 'the number on your card'],
             ['no strength', 'the gap on your card'],
             ['a signature', 'what your card really shows'],
             ['passed on', 'your closing line']],
      fig=F.phrase_box('THE READ-THROUGH, IN FIVE LINES', [
          ('Top', ['There is a name, an address, a date of '
                   'birth.']),
          ('Items', ['There are two items; item one is '
                     'complete.']),
          ('The gap', ['There is no strength on item two.']),
          ('Bottom', ['There is a signature, and there is a '
                      'date.']),
          ('Close', ['One gap — marked, and passed on now.'])]),
      fig_cap='A whole read-through in five spoken lines.',
      checklist=['the order never changed: top, items, '
                 'directions, bottom, back',
                 'every there is / there are / there is no was '
                 'right',
                 'the gap was said plainly, not hoped away',
                 'the close said marked and passed on']),
 dict(title='Hope against reading', genre='register shift',
      rubric='A partner reads with hope; you read what is there.',
      how='Your partner reads the hoping column from the grammar '
          'figure. You answer each hope with a there-is sentence '
          'about the same line. Then swap.',
      model=[('Partner', 'It is probably all there.'),
             ('You', 'There is a signature; there is no date.'),
             ('Partner', 'The strength will be the usual one.'),
             ('You', 'There is no strength written. The paper '
              'must say it.'),
             ('Partner', 'It can be sorted at the bench.'),
             ('You', 'It is sorted now — marked, and passed '
              'on.')],
      frame=[['Change this', 'To this'],
             ['probably all there', 'what the card really '
              'shows'],
             ['the usual one', 'there is no strength written'],
             ['at the bench', 'now, at the counter'],
             ['someone later', 'me, with a pencil']],
      fig=F.contrast('THE SAME LINE, TWO VOICES',
            'THE HOPE', ['It is probably fine.',
                         'The doctor knows what they meant.',
                         'Later will do.'],
            'THE READING', ['There is no date on this paper.',
                            'There is no strength on item two.',
                            'Marked, and passed on — now.'],
            'hope speaks about the future', 'reading speaks about '
            'the paper'),
      fig_cap='Hope and reading sound alike in the queue. Only one '
              'of them can be checked.',
      checklist=['every hope got a there-is answer',
                 'there is no was used at least twice',
                 'nothing was written into any gap',
                 'the voice stayed kind while the reading stayed '
                 'hard']),
 dict(title='Gaps from the cards', genre='role-play with a task',
      rubric='Read a paper card out loud, find its gap, and keep '
             'the person at the counter kindly.',
      how='Student A plays the person in a hurry; Student B reads '
          'through, finds the gap, marks it and says the kind '
          'keeping line. Then swap.',
      model=[('You', 'One moment, please — I will read it '
              'through now.'),
             ('You', 'There is no quantity on this item.'),
             ('Person', 'I have a bus in fifteen minutes.'),
             ('You', 'It is quicker while you are here.'),
             ('You', 'Two minutes — the pharmacist may phone '
              'the surgery.'),
             ('Person', 'All right. Two minutes.')],
      conv=['Grace Mensah', 'Mr Price'],
      conv_lines=[('L', 'There is no quantity on this item.'),
                  ('R', 'Can you not just put the usual?'),
                  ('L', 'The paper must say it. We never write '
                        'in the gap.'),
                  ('R', 'Then I will wait the two minutes.')],
      cards=[dict(who='Paper card 1', brief='Two items; item one '
                  'complete; item two has medicine and strength '
                  'but no quantity. Signature and date present. '
                  'The person asks you to “just put the '
                  'usual”.'),
             dict(who='Paper card 2', brief='One item, complete; '
                  'but there is no date at the bottom. The '
                  'person says the doctor “only wrote it '
                  'yesterday”. The paper still must carry the '
                  'date itself.')],
      fig=F.step_sequence('WHEN THE PERSON ASKS YOU TO FILL THE '
                          'GAP',
            ['Hear the wish kindly. It sounds sensible.',
             'Say the rule as a fact: the paper must say it.',
             'Never write in the gap — not one letter.',
             'Offer the fast road: the pharmacist can phone '
             'now.',
             'Thank them for the two minutes.'],
            stop_points=[2],
            note='The marked step is the line the whole '
                 'profession stands on: the gap is filled by the '
                 'prescriber or the pharmacist after a call — '
                 'never by the counter.'),
      fig_cap='Five moves when a kind person asks for a small '
              'wrong thing.',
      checklist=['the gap was found by reading, not by luck',
                 'the rule was said as a fact, kindly',
                 'nothing was written into the gap',
                 'the fast road was offered and the wait was '
                 'thanked']),
],

reading=[
 dict(title='Why the counter reads but never writes',
      genre='textbook extract',
      fig=F.mini_table('WHO MAY DO WHAT, ON ONE PAPER',
            ['Person', 'May do'],
            [['the counter', 'read, find, mark at the edge, pass '
              'on'],
             ['the pharmacist', 'decide, phone the surgery, '
              'endorse'],
             ['the prescriber', 'write and sign every line'],
             ['the person collecting', 'answer questions, '
              'confirm details'],
             ['nobody at all', 'write inside a gap on a guess']],
            highlight=[4]),
      fig_cap='One paper, four people, and one thing nobody may '
              'do.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which row belongs to the counter?',
                      'What may nobody do, ever?']),
      text=[
       'A prescription looks like one piece of paper, but it is '
       'really a shared machine. Four people touch it: the '
       'prescriber who writes it, the person who carries it, '
       'the counter that reads it, and the pharmacist who '
       'decides on it. The machine works because each pair of '
       'hands does its own part — and only its own part.',
       'The counter’s part is reading. A full read-through, in the same order every time. The order matters more than cleverness. A clever reader looks where trouble usually is; an ordered reader looks everywhere, so no gap can hide.',
       'The counter’s second part is saying what it sees. There is a signature. '
       'There are two items. There is no strength on item two. '
       'These sentences sound simple, and they are the whole job: they contain no hope, no guess, and no future. '
       'They say only what the paper says.',
       'And then the line that this book will repeat until you '
       'dream it: the counter never writes. Not the missing '
       'strength, however sure you feel. Not the quantity the '
       'person “always gets”. Not even the date. The gap '
       'belongs to the prescriber. The pharmacist may fill it '
       'after a phone call that is written down — that is Unit '
       '7. The counter marks the edge in pencil and passes the '
       'paper on, whole.',
       'Why so hard a line for so small a mark? Because a prescription is trusted everywhere it goes, since everybody knows who wrote every word on it. One helpful number, added at a counter, breaks that for every paper after it. It is about what the paper has to stay: a paper where every line has one known author.',
       'So read in order, say what is there, mark the edge, '
       'pass it on. Four small verbs, with the person still at the counter. The pharmacist, the surgery and Mrs Vane’s bus all depend on them.'],
      source=('At the point of receipt, prescriptions are '
              'checked for completeness; missing particulars '
              'are referred, and are never added by counter '
              'staff.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is a prescription, really?  (a shared '
                       'machine, touched by four people)',
               pairs=[('What is a prescription, really?',
                       'a shared machine — four people, each '
                       'with their own part'),
                      ('Why does the order beat cleverness?',
                       'an ordered reader looks everywhere, so '
                       'no gap can hide'),
                      ('What do the there-is sentences contain?',
                       'no hope, no guess, no future — only the '
                       'paper'),
                      ('Who may fill a gap, and how?',
                       'the prescriber; or the pharmacist after '
                       'a written-down call'),
                      ('Why does one helpful number break so '
                       'much?',
                       'the paper must keep one known author '
                       'for every line'),
                      ('What are the counter’s four verbs?',
                       'read, find, mark, pass on')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why the same order every time?  (so the '
                       'strange paper cannot hide its gap)',
               pairs=[('Why the same order every time?',
                       'so the one strange paper cannot hide its '
                       'gap'),
                      ('Why may the counter not add the date?',
                       'every line must have one known author'),
                      ('Why pencil at the edge?',
                       'the paper is not ours; the mark can '
                       'leave again'),
                      ('Why keep the person at the counter?',
                       'gaps are cheap to fix while they are '
                       'still here')])),
 dict(title='One gap, two afternoons', genre='annotated scene',
      fig=F.contrast('THE SAME EMPTY LINE, TWICE',
            'AFTERNOON ONE', ['The gap rides to the bench '
                              'unseen.',
                              'It is found at five o’clock.',
                              'The person is gone; the surgery '
                              'is closed.',
                              'The bag waits until tomorrow — '
                              'or a guess waits for a tired '
                              'hand.'],
            'AFTERNOON TWO', ['The gap is found in the twenty-'
                              'second read.',
                              'Marked in pencil, passed on '
                              'whole.',
                              'The pharmacist phones; four '
                              'minutes.',
                              'The bag is ready at four, and '
                              'nobody remembers the gap.'],
            'a gap found late grows teeth', 'a gap found early '
            'stays boring'),
      fig_cap='The same paper, two afternoons apart. The only '
              'difference is when somebody read it.',
      pre=dict(rubric='Look at the two afternoons. Find three '
                      'things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['when each afternoon finds the gap',
                      'who is available in each afternoon',
                      'which afternoon ends with a guess close by']),
      text=[
       'Here is one prescription with one empty line, lived '
       'through twice. Nothing else changes — the same paper, the same pharmacy, the same people. Only the '
       'moment of reading moves — and with it, everything '
       'else.',
       'In afternoon one, the take-in is quick and warm, and the paper rides to the bench unread. At five o’clock somebody picks it up and sees the empty strength line. Now count what left with the person: the chance to ask, the chance to phone in time, the chance to keep the four o’clock promise. The person is on a bus. '
       'The surgery is closing. The bag is due.',
       'And something worse has arrived: pressure on a tired mind. It is probably the low strength; the doctor can be phoned tomorrow. Every word of that is hope wearing a work '
       'coat. Most days, hope guesses right. The counter rule '
       'exists for the day it guesses wrong.',
       'Afternoon two costs twenty seconds at the counter. The '
       'read-through runs its fixed order, and the empty line '
       'is found while its owner is still standing there. '
       'What follows is small and boring. A pencil arrow at the edge. A pharmacist, a phone, a surgery that '
       'answers in four minutes, a strength written in by the '
       'right hands. The person catches the bus. Nobody '
       'remembers the afternoon, because nothing happened in '
       'it.',
       'That is the strange deal of this unit: the '
       'twenty seconds do not make the day bigger; they make it smaller and quieter. An early gap is a small boring fix; a late one is a story people tell. Pharmacies should be places with as few stories as possible.',
       'So when the queue is long and the voice says read it '
       'at the bench, remember afternoon one. The empty line, the closed surgery, and hope reaching for a bottle. Then read the paper now, in order — and let today be boring.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What changes between the two afternoons?  '
                       '(only the moment of reading)',
               pairs=[('What changes between the two '
                       'afternoons?',
                       'only the moment of reading'),
                      ('What goes missing with the person?',
                       'the chance to ask, to phone in time, '
                       'to keep the promise'),
                      ('What is hope in a work coat?',
                       'pressure on a tired mind'),
                      ('What follows the early find?',
                       'a pencil arrow, a kind sentence, a '
                       'four-minute phone call'),
                      ('Why should pharmacies have few '
                       'stories?',
                       'stories mean something went wrong; '
                       'boring means it did not'),
                      ('What is the unit’s strange arithmetic?',
                       'twenty seconds make the day less '
                       'dramatic, not more')])},
      post=dict(kind='short', rubric='What is missing? Write what '
                                     'afternoon two does instead.',
               example='“The paper rides to the bench unread.”  '
                       '(the twenty-second read at the counter)',
               pairs=[('“The paper rides to the bench unread.”',
                       'the read-through happens at the '
                       'counter, in order'),
                      ('“It is found at five o’clock.”',
                       'it is found in twenty seconds, with the '
                       'person there'),
                      ('“The surgery is closing.”',
                       'the pharmacist phones while the surgery '
                       'answers'),
                      ('“A guess waits for a tired hand.”',
                       'the right hands write the strength in, '
                       'after the call')])),
 dict(title='Saying no to a small favour', genre='explainer',
      fig=F.step_sequence('THE FAVOUR, AND WHAT IT REALLY ASKS',
            ['“Just put the usual” sounds like service.',
             'It asks the counter to become the author of a '
             'line.',
             'The paper would carry a word nobody signed.',
             'Every later reader would trust that word.',
             'So the no protects the person who asked for the '
             'yes.'],
            note='Five steps from a kind wish to the reason it '
                 'must be refused — kindly.'),
      fig_cap='The favour is small. What it asks the paper to '
              'become is not.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with how small favours are asked in '
                   'shops in your own country.',
               items=['When did a “small favour” at work turn out '
                      'to be bigger than it looked?',
                      'How do you say no and stay warm?']),
      text=[
       'Sooner or later, a kind person in a hurry will ask you '
       'for a small wrong thing. Just put the usual quantity — you can see what I always get. The person means well. They are being practical. This reading is about why the answer is no, and how to say it warmly.',
       'Start with what the favour really asks. A prescription is trusted because every word on it has a known author. The prescriber wrote and signed it, or the pharmacist added a note after a written-down call. The favour asks the counter to slip '
       'one unsigned word into that system. Nobody would ever '
       'know — which is exactly the problem. Every later reader would trust a word that nobody had the right to write.',
       'The favour is also dangerous for the asker. If the usual has changed, the friendly counter has just handed over the old amount without a question. The no protects the person from a shortcut they cannot see the end of.',
       'The no can be said three ways. Coldly: we are not allowed. True, and it sounds like a wall. With three sorries. False, and the queue learns the rule is silly. Or plainly and warmly: the paper has to say it — and the fast way to fix it is right here. The pharmacist can phone the surgery now, while you wait. The no and the help arrive in the '
       'same breath.',
       'That pairing is the whole skill. A no without a road leaves '
       'the person stuck, and stuck people argue. A no with a road gives them something better: a correct paper, supplied today, with nobody’s trust spent.',
       'And if the person is still cross? Let them be cross at a system with one known author per line, not at a pharmacy that guesses. The first costs two minutes. The second can cost a career.'],
      source=('Counter staff do not amend prescriptions; '
              'missing particulars are resolved by the '
              'prescriber or by the pharmacist under recorded '
              'professional procedures.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Is the person asking the favour cheating?  '
                       '(no — being practical, in a hurry)',
               pairs=[('Is the person asking the favour '
                       'cheating?',
                       'no — they are being practical, in a '
                       'hurry'),
                      ('Why is “nobody would know” the '
                       'problem?',
                       'later readers would trust a word nobody '
                       'signed'),
                      ('How is the favour a trap for the '
                       'asker?',
                       'the “usual” may have changed, and the '
                       'old amount arrives confidently'),
                      ('What is wrong with the apologetic no?',
                       'it teaches the queue that the rule is '
                       'silly'),
                      ('What must travel with every no?',
                       'a road — the pharmacist can phone now, '
                       'while you wait'),
                      ('What does the person get instead of the '
                       'favour?',
                       'a correct paper, supplied today, with '
                       'no trust spent')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the no-with-a-road idea in your own words.',
          example='The favour would really save the person time.  —  '
                  'true',
          bank=['the known author', 'the trap', 'the three nos',
                'the road'],
          bank_head='The four ideas of the reading',
          pics=['pen', 'cross', 'speech', 'send'],
          pairs=[('Every word on a prescription has a known '
                  'author.', 'true'),
                 ('The no protects only the pharmacy.',
                  'false — it protects the asker from the '
                  'shortcut'),
                 ('“We are not allowed” is the warmest no.',
                  'false — plain and warm, with the road, beats '
                  'it'),
                 ('A no without a road makes people argue.',
                  'true'),
                 ('The favour gives the person something better '
                  'than the rule does.',
                  'false — the rule gives a correct paper '
                  'today')])),
],

writing=[
 dict(title='The read-through card', genre='script card',
      rubric='Write the five stops of the read-through on a card '
             'for a new starter.',
      how='One line per stop, in order, each starting with there '
          'is, there are or check.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE STOPS',
            [('Top', 'there is a name, an address, a date of '
              'birth'),
             ('Items', 'each line: medicine, strength, '
              'quantity'),
             ('Directions', 'there are words, not guesses'),
             ('Bottom', 'there is a signature and a date'),
             ('Back', 'one turn — sometimes a note')],
            callouts=[(1, 'three things per item line — any can '
                       'be missing'),
                      (3, 'no signature, no supply — ever')]),
      fig_cap='Five stops on one card. The item lines are where '
              'most gaps hide.',
      model=['Top: there is a name, an address, a date of '
             'birth.',
             'Items: each line has medicine, strength, '
             'quantity.',
             'Directions: there are words for every item.',
             'Bottom: there is a signature, and there is a '
             'date.',
             'Back: one turn. Then: complete, or marked and '
             'passed on.'],
      scaffold=['The top', 'The item lines', 'The directions',
                'The bottom and the back', 'The closing line'],
      checklist=['the five stops came in the fixed order',
                 'there is / there are appeared on every line',
                 'the item line named its three things',
                 'the close offered both endings: complete, or '
                 'passed on']),
 dict(title='The query that travels with the paper', genre='note',
      rubric='Write the three-line query for a paper with one '
             'gap.',
      how='What is missing, where it is missing, and where the '
          'person is now. Nothing filled in, nothing guessed.',
      fig=F.contrast('TWO QUERIES TO THE PHARMACIST',
            'THE GUESSING QUERY', ['Strength missing on item 2 — '
                                   'probably the low one.',
                                   'I wrote it in to save '
                                   'time.',
                                   'All sorted.'],
            'THE WORKING QUERY', ['There is no strength on item '
                                  '2.',
                                  'Nothing written in; gap '
                                  'marked in pencil.',
                                  'Person waiting at the counter '
                                  '— bus in 15 minutes.'],
            'the counter became an author', 'the counter stayed '
            'a reader'),
      fig_cap='The working query adds no words to the paper — '
              'only facts beside it.',
      model=['There is no strength on item 2 (two strengths '
             'exist).',
             'Nothing written in; the gap is marked in pencil at '
             'the edge.',
             'The person is waiting at the counter — bus in '
             'fifteen minutes.'],
      scaffold=['The gap, named with there is no', 'What was not '
                'done', 'Where the person is, and their time'],
      checklist=['the gap was named exactly, with its line',
                 'the note said what was not written',
                 'the person’s wait and hurry were given',
                 'the decision was left where it belongs']),
 dict(title='The sentence over the till', genre='pocket lines',
      rubric='Write the three sentences you will actually say over '
             'a gap, plus the rule for the wall.',
      how='Your own words, short and warm — the keeping line, the '
          'no-with-a-road, and the thank-you.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['keeping the person', 'one moment, please — one '
              'line needs a check'],
             ['the no with a road', 'the paper has to say it — '
              'the pharmacist can phone now'],
             ['the thank-you', 'thank you for the two minutes — '
              'it is ready at four'],
             ['the wall', 'the counter finds; the pharmacist '
              'decides']],
            highlight=[3]),
      fig_cap='Three spoken lines and one wall line. The wall line '
              'is the whole unit in six words.',
      model=['One moment, please — one line needs a check.',
             'The paper has to say it — and the pharmacist can '
             'phone the surgery now, while you wait.',
             'Thank you for the two minutes. It will be ready at '
             'four.',
             'For the wall: THE COUNTER FINDS; THE PHARMACIST '
             'DECIDES.'],
      scaffold=['The keeping line', 'The no with a road', 'The '
                'thank-you with a time', 'The wall line'],
      checklist=['the keeping line came before any explanation',
                 'the no travelled with its road',
                 'the thank-you carried a time',
                 'the wall line had six words or fewer']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are the '
             'same, the sentences are new. Do them in order. They '
             'take twenty-five minutes.',
review=[
 dict(skill='reading', title='The read-through, rebuilt',
   kind='order', rubric='Put the five stops of the read-through in '
                        'order.',
   how='Then say why the order itself — not cleverness — is what keeps the paper safe.',
   example='The top: the person’s three details.  —  1',
   bank=['the top', 'the items', 'the directions', 'the bottom',
         'the back'],
   bank_head='The five stops these lines belong to',
   pics=['person', 'pill', 'speech', 'pen'],
   pairs=[('The person’s three details.', '1'),
          ('Medicine, strength, quantity — per line.', '2'),
          ('The words that say how to take it.', '3'),
          ('The signature and the date.', '4'),
          ('One turn, in case of a note.', '5')],
   fig=F.step_sequence('THE READ-THROUGH, IN ORDER',
     ['Top.', 'Items.', 'Directions.', 'Bottom.', 'Back.'],
     stop_points=[1],
     note='The marked stop is the items — three things per line, '
          'and most gaps hide there.'),
   fig_cap='Five stops, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='The story happened on   a) a Monday   b) a Tuesday   c) '
           'a Friday.   Answer: b',
   bank=['the day', 'the items', 'the doctor', 'the ending'],
   bank_head='The four small things to listen for this time',
   pics=['calendar', 'pill', 'person', 'tick'],
   pairs=[('The prescription was for   a) Mr Price   b) Mrs Vane   '
           'c) Mrs Abadi', 'b'),
          ('The gap was on   a) item one   b) item two   c) the '
           'directions', 'b'),
          ('The doctor’s answer was   a) the higher strength   b) '
           'the lower strength   c) neither', 'b'),
          ('Samir calls the goal   a) speed   b) boring   c) luck', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'which item carried the gap'],
      ['the rule', 'what the doctor said'],
      ['the moral', 'the last word of the story']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The favour, refused warmly',
   rubric='A person in a hurry asks you to “just put the usual”. '
          'Refuse, keep them warm, and give the road.',
   how='Student B plays the person, kind and pressed for time. '
       'Three minutes, then swap.',
   model=[('Person', 'Just put the usual quantity — you can see '
           'what I always get.'),
          ('You', 'I wish I could — the paper has to say it.'),
          ('You', 'Here is the fast way: the pharmacist can '
           'phone the surgery now.'),
          ('Person', 'How long?'),
          ('You', 'Two minutes, usually. You are first in the '
           'queue for it.'),
          ('Person', 'Go on then. Two minutes.')],
   checklist=['the no came without saying sorry three times',
              'the road arrived in the same breath',
              'nothing was written into the gap',
              'the person stayed warm to the end'],
   fig=F.conversation('THE NO WITH A ROAD',
     dict(name='You', role='reader, not author', skin='3',
          hair='black', style='short', tunic='teal'),
     dict(name='The person', role='kind, and in a hurry', skin='2',
          hair='brown', style='short', tunic='plum'),
     [('R', 'Just put the usual — you can see it.'),
      ('L', 'The paper has to say it.'),
      ('L', 'The pharmacist can phone the surgery now.'),
      ('R', 'Two minutes? All right.')],
     note='The no and the help arrive in the same breath — that pairing does the work.'),
   fig_cap='The hardest sentence of the unit, said warmly.'),
 dict(skill='writing', title='The complete-paper sentence',
   rubric='Write the one long sentence that shows a paper is complete.',
   how='One sentence, using there is and there are, covering all '
       'five stops.',
   model=['There is a person, there are two items with strengths and quantities, there are directions, there is a signature, and there is a date.'],
   scaffold=['The top', 'The items, counted and full', 'The '
             'directions', 'The signature and the date'],
   checklist=['all five stops appeared in one sentence',
              'there is and there are were both used',
              'the items carried strengths and quantities',
              'the sentence could be read to a pharmacist as '
              'proof'],
   fig=F.mini_table('THE PROOF SENTENCE',
     ['Stop', 'Its clause'],
     [['the top', 'there is a person'],
      ['the items', 'there are two full items'],
      ['the bottom', 'there is a signature and a date']],
     highlight=[1]),
   fig_cap='One sentence that walks the whole paper. If a clause '
           'will not come, you have found your gap.'),
 dict(skill='reading', title='Edge or gap?',
   kind='sort', rubric='Sort the moves: write E for one that '
                       'belongs at the edge and G for one that goes into the gap, and so is never done.',
   columns=('E', 'G'),
   how='The test: does the move add a word to the paper itself? '
       'Then say the rule for the G column in one line.',
   example='a small pencil arrow  —  E',
   bank=['adds a word to the paper', 'adds a mark beside it',
         'done every day', 'never done at all'],
   bank_head='What each move really does',
   pics=['pen', 'cross', 'tick', 'form'],
   pairs=[('a small pencil arrow', 'E'),
          ('the “usual” quantity, written in', 'G'),
          ('a query note on a separate slip', 'E'),
          ('the missing strength, added in ink', 'G'),
          ('a circle round the empty line, in pencil', 'E'),
          ('yesterday’s date, helpfully supplied', 'G')],
   fig=F.contrast('THE EDGE AND THE GAP',
     'AT THE EDGE', ['a pencil arrow',
                     'a circle round the empty line',
                     'a query on its own slip'],
     'IN THE GAP', ['a strength', 'a quantity', 'a date'],
     'the counter may mark here', 'only the prescriber — or the '
     'pharmacist after a call — writes here'),
   fig_cap='Everything the counter does lives at the edge. The '
           'gap itself belongs to other hands.'),
],

fluency=dict(
  title='The read-through, three times',
  rubric='Read a paper card through out loud, with three different '
         'partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. The same read-through every time. '
      'Nothing new goes in.',
  content=['Top: there is a name, an address, a date of birth.',
           'There are two items.',
           'Item one: strength and quantity, both there.',
           'Item two: there is no strength — that is a gap.',
           'Bottom: there is a signature, and there is a date.',
           'One gap: marked in pencil, and passed on now.'],
  words=['the line', 'the strength', 'the quantity', 'the date',
         'to read through', 'to find', 'to mark', 'to pass on'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can read a whole prescription out loud in the fixed '
        'order, say its gaps with there is no, and close with '
        'marked and passed on.',
  ask='Which stop fell out first when you spoke faster — and what '
      'could hide in that stop tomorrow?',
  icons=['form', 'counttriangle', 'pen', 'send']),

cases_intro='Three short cases from real counters. Each one can be '
            'answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words '
            'you need are under each case.',
cases=[
 dict(tier='B', title='The line nobody can read',
  situation=['Item one is clear. Item two is a line of letters '
             'that three people have now looked at, turning the paper under the lamp. The person is at the counter '
             'and remembers only “something for my knees”.',
             'Grace must treat a line nobody can read exactly '
             'like a line that is not there.'],
  who=['Grace Mensah'],
  facts=['An unreadable line gives the same choice as an empty '
         'one: ask, or guess.',
         'The person’s memory — “for my knees” — is a help, not '
         'an answer.',
         'The surgery can read its own writing in ten seconds.',
         'The person is here now and gone in five minutes.'],
  question='What does Grace do with a line that is there and not '
           'there at once?',
  questions=['Why is “for my knees” not enough to choose a bottle?',
             'What exactly goes in the query to the pharmacist?',
             'What does Grace say so the person feels helped, '
             'not doubted?'],
  words=['readable', 'to find', 'to mark', 'to pass on', 'the '
         'query'],
  language=[('Naming it honestly', ['There is a line here that I '
                                    'cannot read.',
                                    'A guess is not a reading — '
                                    'we ask instead.']),
            ('Keeping the person', ['Your memory helps us ask '
                                    'the right question.',
                                    'One moment, please — the '
                                    'surgery can read its own '
                                    'writing.'])],
  how='In threes. Five minutes. One person is the lamp-tilting '
      'colleague who says “it is probably…” — the honest naming '
      'must survive them.',
  point='You can treat an unreadable line as a gap: name it '
        'honestly, mark it, pass it on. The person’s memory helps the question, never replaces the answer.',
  ask='Say the sentence that names the unreadable line without saying the handwriting is bad.',
  note='Three people round a lamp is the pharmacy saying '
       '“we do not know” slowly. The case teaches saying it '
       'quickly.',
  icons=['form', 'cross', 'person', 'send'],
  guidance=('Common practice', 'Illegible prescription items are '
            'confirmed with the prescriber, not interpreted at '
            'the counter',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The paper with two dates',
  situation=['The bottom of the paper carries a signature and a date. The top corner carries a different date, printed by the surgery’s computer, nine days '
             'earlier.',
             'Rosa has found a paper that does not agree with itself, and nothing on it is missing — a new kind of find.'],
  who=['Rosa Almeida', 'Petra Horakova'],
  facts=['Nothing is empty: both dates are clearly written.',
         'The two dates disagree by nine days.',
         'Which date counts is a pharmacist’s question, not a '
         'counter guess.',
         'The person says: “I only saw the doctor on Friday.”'],
  question='Is a paper that disagrees with itself complete? What '
           'happens next?',
  questions=['Why is this a find, even though no line is empty?',
             'What does the pencil mark look like here?',
             'What may Rosa say about which date is right?'],
  words=['the date', 'to find', 'to mark', 'the query', 'to '
         'pass on'],
  language=[('Naming the disagreement', ['There are two dates on '
                                         'this paper, nine days '
                                         'apart.',
                                         'Nothing is missing — '
                                         'and something does '
                                         'not agree.']),
            ('Staying a reader', ['I cannot say which date is '
                                  'right.',
                                  'The pharmacist will decide, '
                                  'and may phone the '
                                  'surgery.'])],
  how='In threes. Five minutes. Play it twice: once where the '
      'person pushes for Friday, once where they do not care at '
      'all.',
  point='You can treat “wrong-looking” like “missing”: a paper '
        'that disagrees with itself is found, marked and passed on exactly like a gap. The counter still decides nothing.',
  ask='Say the two-dates sentence, and then the sentence that '
      'refuses to pick one.',
  note='The person’s Friday is probably right — and probably is '
       'the word this whole book is built against.',
  icons=['calendar', 'cross', 'form', 'tick'],
  ),
 dict(tier='C', title='The gap at five to six',
  situation=['Ten minutes before closing, the read-through finds '
             'a missing quantity on the only item. The surgery '
             'switchboard closed at five-thirty. The person '
             'needs the medicine tonight, and says so quietly.',
             'Grace can neither fill the gap nor phone the surgery — '
             'and cannot pretend the gap is not there.'],
  who=['Grace Mensah', 'Petra Horakova'],
  facts=['The gap is real and the counter may not fill it.',
         'The surgery cannot be reached until morning.',
         'Whether anything can be supplied tonight is purely '
         'the pharmacist’s decision.',
         'The person’s need is real, and it is said quietly.'],
  question='What can the counter honestly offer, and what must '
           'it honestly not?',
  questions=['Why does the closed switchboard change nothing '
             'about the gap rule?',
             'What belongs in tonight’s query so morning starts '
             'fast?',
             'What does Grace say that is true, kind and '
             'promise-free?'],
  words=['the quantity', 'the gap', 'to pass on', 'the query',
         'complete'],
  language=[('Being honest about tonight', ['There is no '
                                            'quantity on this '
                                            'item, and the '
                                            'surgery is closed.',
                                            'I cannot fill it, '
                                            'and I will not '
                                            'guess it.']),
            ('Handing it upward', ['The pharmacist is the one '
                                   'person who can decide '
                                   'tonight.',
                                   'Let me bring her now — '
                                   'please sit one moment.'])],
  how='In threes. Five minutes. One person is the clock. The '
      'kind sentences must survive it, and no promise may be '
      'made that the counter cannot keep.',
  point='You can hold the gap rule even when the fix is out of reach. Pass the person — not just the paper — to the '
        'pharmacist, and write the query that makes tomorrow '
        'fast.',
  ask='Say the true, kind, promise-free sentence — and then '
      'bring the pharmacist in.',
  note='The case does not tell you what the pharmacist decides; '
       'that is the point. The counter’s job ends exactly where '
       'it always ends, even at five to six.',
  icons=['clock', 'cross', 'person', 'send'],
  ),
],

end_fig_title='THE READ-THROUGH, IN ONE PICTURE',
end_fig_steps=['The order: top, items, directions, bottom, back — '
               'the same every time.',
               'The saying: there is, there are, there is no — only '
               'what the paper says.',
               'The short list: signature, date, strength, quantity '
               '— the gaps that stop everything.',
               'The marking: pencil, at the edge — never a word in '
               'the gap.',
               'The passing on: to the pharmacist, with the person '
               'still here.',
               'The wall line: the counter finds; the pharmacist '
               'decides.'],
end_fig_note='Six lines. If you only remember one, remember: never '
             'write in the gap — not one letter, however sure you '
             'feel.',
end_fig_cap='The whole of Unit 3 on one page.',

p1_recap=['You have met the five stops of the read-through, and the '
          'short list of gaps that stop a paper.',
          'You have met the idea under it all: the counter reads; '
          'it never writes.'],
p1_ask='Which of the three warm-up questions was hardest to answer '
       'in English?',
p1_icons=['form', 'counttriangle', 'pen', 'send'],
p2_recap=['Eight terms you can now use: the line, the strength, the '
          'quantity, the date, to read through, to find, to mark, '
          'to pass on.',
          'Ten sentences that read a paper out loud and hand its '
          'gaps to the right person.'],
p2_ask='Which three of the eight terms would you need for one '
       'found gap?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p4_recap=['There is for one thing; there are for the count; there '
          'is no for the gap.',
          'The question turns it round — is there a date? — and '
          'the short answer keeps the shape.'],
p4_ask='Read the nearest piece of paper out loud to your partner, '
       'with there is and there are.',
p10_recap=['You can read a prescription through in the fixed order '
           'and say its gaps plainly.',
           'You can write the card, the query, and the pocket '
           'lines — and the wall line in six words.',
           'Unit 4 turns to the three questions the counter asks '
           'every person; Unit 7 will follow today’s gaps by telephone.'],
p10_ask='Read your partner’s paper card through from memory, '
        'ending with complete — or marked and passed on.',
)

for _i, _pt in enumerate([
    'You now know the fixed order of the read-through — and the long sentence that shows a paper complete.',
    'You now know the short list of gaps and the two rules: mark '
    'the edge; never write in the gap.',
    'You now know what an early find costs — twenty seconds — and '
    'what a late one risks.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What does Rosa say at each of the five '\
                           'stops, and how long does it take?'
U['listening'][1]['ask'] = 'What are the four gaps, and what are '\
                           'the two rules of marking?'
U['listening'][2]['ask'] = 'What made the no-strength gap boring '\
                           'instead of dangerous?'

for _i, _pt in enumerate([
    'You can read a paper out loud in the fixed order and close '
    'with its true ending.',
    'You can answer hope with reading — there is, there are, '
    'there is no.',
    'You can find a gap, refuse to fill it, and keep the person '
    'warm while the right hands fix it.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The counter reads and never writes, because every line of a '
    'prescription must keep one known author.',
    'The same gap is boring at the counter and dangerous at the '
    'bench — only the moment of reading moves.',
    'A no without a road makes people argue; a no with a road '
    'gives them something better than the favour.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The read-through card holds five stops in a fixed order, '
    'and the item lines hide most gaps.',
    'The query names the gap, adds nothing to the paper, and '
    'says where the person is.',
    'Three pocket lines carry the counter through any gap — and '
    'the wall line holds the whole unit.']):
    U['writing'][_i]['point'] = _pt
