# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=9,
level='A2.2',
allow=['overnight', 'barcode', 'scanner', 'continuous'],
title='A Near Miss, Written Down',
strap='CEFR A2.2  ·  Grammar: past continuous and past simple — I was '
      'checking when I saw  ·  The mistake that nearly happened, and the '
      'note that stops the next one',
threads={'domain': ['the near miss', 'the catch', 'the note'],
         'function': ['telling what you were doing', 'telling what '
                      'stopped it', 'writing it so it helps']},
can_do=['tell a near miss: what you were doing when you caught it',
        'use the past continuous for the background and the past simple '
        'for the catch',
        'say what nearly went wrong, plainly and without blame',
        'write a near-miss note that changes how the shop works',
        'see a near miss as a free lesson, not a thing to hide'],
recycles='Unit 6’s honest register and Unit 8’s complaints book. A near '
         'miss is a complaint that never had to happen.',
prepares='Unit 10, the week in one page, where near misses become one '
         'line of a bigger story.',

warm=['A near miss is a mistake you caught before it reached a patient. '
      'Why is it worth writing down, if nothing actually went wrong?',
      'Think of a near miss in your own life — you nearly did something, '
      'then stopped. What made you stop?',
      'In a shop where near misses are quiet, what happens to the real '
      'mistakes?'],
warm_fig=F.mini_table('A NEAR MISS, STEP BY STEP',
    ['Step', 'What happens'],
    [['the background', 'what you were doing at the time'],
     ['the catch', 'the moment you noticed'],
     ['the stop', 'what you did instead'],
     ['the why', 'what nearly let it through'],
     ['the note', 'written, so it cannot happen twice']],
    highlight=[1]),
warm_fig_cap='Five steps. The catch is the lucky part; the note is the '
             'part that lasts.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE NEAR MISS',
    [('the near miss','cross'),('to catch','tick'),('to notice','flash'),
     ('the note','pen'),('to prevent','shelfunit')], cols=5,
    note='Five words. You will tell and write a whole near miss with '
         'them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five steps of a near miss: the background, '
             'the catch, the stop, the why, and the note.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 9',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the near miss', pos='noun', thread='domain',
      definition='a mistake caught before it reached a patient',
      example='A near miss is a free lesson with no one hurt.',
      collocation='a near miss  ·  catch a near miss', recycle=[9, 10]),
 dict(term='the catch', pos='noun', thread='domain',
      definition='the moment you noticed, just in time',
      example='The catch was luck; the note is skill.',
      collocation='a good catch  ·  the catch came late', recycle=[9, 10]),
 dict(term='the mix-up', pos='noun', thread='domain',
      definition='two things that looked alike and nearly swapped',
      example='The mix-up was two boxes with almost the same name. In Unit 8 '
              'the mix-up had already happened; here it was caught before it '
              'left the counter.',
      collocation='a mix-up  ·  a look-alike mix-up', recycle=[9, 10]),
 dict(term='the note', pos='noun', thread='domain',
      definition='the written near miss, so it helps the next person',
      example='The note turns one lucky catch into a rule.',
      collocation='the near-miss note  ·  write the note', recycle=[9, 10]),
 dict(term='to catch', pos='verb', thread='function',
      definition='to notice a mistake before it goes out',
      example='I caught it because I was checking the name twice.',
      collocation='catch it in time  ·  caught the mix-up', recycle=[9, 10]),
 dict(term='to notice', pos='verb', thread='function',
      definition='to see the thing that is wrong',
      example='I noticed the box felt too light.',
      collocation='notice something wrong  ·  nearly did not notice', recycle=[9, 10]),
 dict(term='to prevent', pos='verb', thread='function',
      definition='to stop it happening again, for everyone',
      example='The note prevents the next mix-up, not just this one.',
      collocation='prevent the next one  ·  prevent a mistake', recycle=[9, 10]),
 dict(term='to report', pos='verb', thread='function',
      definition='to write the near miss down and pass it on',
      example='We report near misses the same way we report mistakes. In Unit '
              '4 you reported a difference in the stock; here you report your '
              'own near miss, which is harder and matters more.',
      collocation='report a near miss  ·  report it, no blame', recycle=[9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the look-alike', definition='two medicines with names or '
      'boxes that are easy to confuse',
      example='Look-alikes are the commonest near miss of all.'),
 dict(term='the sound-alike', definition='two names that sound the same '
      'when spoken',
      example='A sound-alike slips through on the phone, not the page.'),
 dict(term='the double-check', definition='the second look that catches '
      'the first slip',
      example='The double-check is cheap; the mistake is not.'),
 dict(term='the barcode', definition='the scanned barcode that checks the '
      'box against the label',
      example='The barcode catches what the tired eye misses.'),
 dict(term='the near-miss book', definition='where near misses are '
      'written, read, and learned from',
      example='The near-miss book is the quiet side of the complaints book.'),
 dict(term='no blame', definition='the rule that makes near misses safe '
      'to report',
      example='No blame is why the book fills up — and a full book is a '
              'safe shop.'),
 dict(term='the system fix', definition='the change that stops the '
      'whole class of mistake',
      example='The system fix beats “be more careful” every time.'),
 dict(term='the trap', definition='the thing in the shop that made the '
      'mistake easy',
      example='Find the trap, and you stop ten near misses, not one.'),
 dict(term='to shelve apart', definition='to keep look-alikes in '
      'different places',
      example='Shelving look-alikes apart is the oldest system fix '
              'there is.'),
 dict(term='the just-in-time catch', definition='the catch that came at '
      'the very last moment',
      example='A just-in-time catch is a warning, not a success — fix '
              'the trap.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They tell a near miss and turn it into a '
               'note that lasts.',
phrases=[
 ('Telling the background',
  ['I was checking the bag against the label.',
   'I was reaching for the box when I stopped.']),
 ('Telling the catch',
  ['Then I noticed the two names were almost the same.',
   'I caught it because I read the name twice, not once.']),
 ('Saying what nearly happened',
  ['The wrong box nearly went out.',
   'It was a look-alike — the boxes were almost the same colour.']),
 ('Turning it into a note',
  ['No one was hurt, and that is exactly why we write it down.',
   'The note asks one thing: what made this easy, and how do we fix '
   'it?']),
],
phrase_note='The past continuous sets the scene — I was checking. The '
            'past simple is the catch — I noticed. No blame: write the '
            'trap, not the person.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the near-miss table above. Do this before you read anything '
      'else in this unit.',
  pairs=[('the near miss', 'a mistake caught before it reached a patient'),
         ('the catch', 'the moment you noticed, just in time'),
         ('the mix-up', 'two things that looked alike and nearly '
          'swapped'),
         ('to notice', 'to see the thing that is wrong'),
         ('to prevent', 'to stop it happening again, for everyone'),
         ('to report', 'to write it down and pass it on')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='A near miss is a free lesson with no one hurt.',
      how='The eight terms are on the preview page.',
      pairs=[('A ____________ is a free lesson with no one hurt.', 'near miss'),
             ('The ____________ was luck; the note is skill.', 'catch'),
             ('The ____________ was two boxes with almost the same '
              'name.', 'mix-up'),
             ('The ____________ turns one lucky catch into a rule.', 'note'),
             ('I ____________ it because I was checking the name twice.', 'catch'),
             ('I ____________d the box felt too light.', 'notice'),
             ('The note ____________s the next mix-up.', 'prevent'),
             ('We ____________ near misses the same way as mistakes.', 'report')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='to catch / to notice / to report / the note  —  the '
              'note is a thing, not something you do',
      bank=['something you do', 'a thing that went wrong', 'a thing '
            'that helps', 'a kind of look-alike'],
      bank_head='The four groups these words fall into',
      pics=['tick', 'cross', 'pen', 'superimposed'],
      pairs=[('to catch / to notice / to report / the note', 'the note'),
             ('the near miss / the mix-up / the trap / to prevent', 'to prevent'),
             ('the note / the double-check / the barcode / the catch', 'the catch'),
             ('the look-alike / the sound-alike / the mix-up / no '
              'blame', 'no blame'),
             ('catch / notice / report / the near-miss book', 'the near-miss book')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='a good catch',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('a good ____________', 'catch'),
             ('catch it in ____________', 'time'),
             ('the near-miss ____________', 'note'),
             ('report it, no ____________', 'blame'),
             ('prevent the next ____________', 'one'),
             ('a look-alike ____________', 'mix-up')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Tell the background.  (I was checking the bag against '
              'the label.)',
      how='Use the sentences from the preview page. Then say two of '
          'them about a near miss in your own life.',
      pairs=[('Tell the background.',
              'I was checking the bag against the label.'),
             ('Tell the catch.',
              'Then I noticed the two names were almost the same.'),
             ('Say why you caught it.',
              'I caught it because I read the name twice, not once.'),
             ('Say what nearly happened.',
              'The wrong box nearly went out.'),
             ('Say why you write it down.',
              'No one was hurt, and that is exactly why we write it '
              'down.'),
             ('Say what the note asks.',
              'What made this easy, and how do we fix it?')]),
],

g_point='past continuous and past simple: I was checking when I saw',
g_source='the background-and-catch sentences on the preview page',
g_rule=['The past continuous is the background: I was checking; I was '
        'reaching.',
        'It is made with was or were plus the -ing verb: was checking, '
        'were counting.',
        'The past simple is the thing that happened in the middle: I '
        'noticed; I stopped.',
        'When joins the two: I was checking the bag when I noticed the '
        'name.',
        'The long thing takes was -ing; the quick thing that cuts in '
        'takes the simple past.'],
g_mnemonic_title='TWO PASTS, ONE STORY',
g_mnemonic=[('was / were + -ing', 'the background, going on',
             'I was checking the bag.', 'clock'),
            ('the past simple', 'the catch, cutting in',
             'I noticed the name.', 'flash'),
            ('when', 'the join',
             'I was checking when I noticed.', 'tick'),
            ('nearly / almost', 'what did not happen',
             'The wrong box nearly went out.', 'cross')],
g_mnemonic_cap='Background, catch, join, and the thing that nearly '
               'happened: four shapes tell any near miss.',
g_mnemonic_note='If you only learn one thing, learn the join: the long '
                'thing was happening when the quick thing cut in.',
g_fig=('TWO WAYS TO TELL A NEAR MISS', 'NO SHAPE',
       ['Something nearly went wrong.', 'I don’t know, it was busy.',
        'Lucky I saw it.', 'Anyway, it was fine.'],
       'WITH THE TWO PASTS',
       ['I was checking the bag against the label.',
        'Then I noticed the two names were almost the same.',
        'The wrong box nearly went out.',
        'I caught it because I read the name twice.'],
       'a story nobody can learn from',
       'a story that stops the next one'),
g_fig_cap='The left column is luck with no lesson. The right column is '
          'a note waiting to be written.',
g_tasks=[
 dict(kind='gap', rubric='Write the past continuous (was/were + -ing) '
                         'or the past simple.',
      example='I ____________ (check) the bag when I ____________ '
              '(notice) the name.  →  was checking / noticed',
      pairs=[('I ____________ (check) the bag when I noticed the '
              'name.', 'was checking'),
             ('I was reaching for the box when I ____________ '
              '(stop).', 'stopped'),
             ('We ____________ (count) the shelf when the phone '
              'went.', 'were counting'),
             ('She ____________ (read) the label when she saw the '
              'mix-up.', 'was reading'),
             ('I was scanning the barcode when it ____________ '
              '(show) red.', 'showed'),
             ('They ____________ (work) fast when the near miss '
              'happened.', 'were working')]),
 dict(kind='short', rubric='Join the two sentences with when.',
      example='I was checking the bag. I noticed the name.  →  I was '
              'checking the bag when I noticed the name.',
      pairs=[('I was checking the bag. I noticed the name.',
              'I was checking the bag when I noticed the name.'),
             ('I was reaching for the box. I stopped.',
              'I was reaching for the box when I stopped.'),
             ('We were counting the shelf. The scanner showed.',
              'We were counting the shelf when the scanner showed.'),
             ('She was reading the label. She saw the swap.',
              'She was reading the label when she saw the swap.'),
             ('I was closing up. I found the wrong box in the bag.',
              'I was closing up when I found the wrong box in the '
              'bag.'),
             ('He was scanning fast. The barcode came up red.',
              'He was scanning fast when the barcode came up red.')]),
 dict(kind='short', rubric='Answer from the near-miss table at the '
                           'start of this unit.',
      example='What is the background?  (what you were doing at the '
              'time)',
      pairs=[('What is the background?', 'what you were doing at the time'),
             ('What is the catch?', 'the moment you noticed'),
             ('What is the stop?', 'what you did instead'),
             ('What is the why?', 'what nearly let it through'),
             ('What is the note for?', 'so it cannot happen twice'),
             ('Which step lasts the longest?', 'the note')]),
 dict(kind='gap', rubric='One word is wrong in each line. Write the '
                         'right word.',
      example='I was checking the bag when I noticed the name. — '
              'correct',
      pairs=[('I was check the bag when I noticed the name.', 'checking'),
             ('I was reaching for the box when I stopping.', 'stopped'),
             ('We was counting the shelf when the phone went.', 'were'),
             ('She was read the label when she saw the mix-up.', 'reading'),
             ('I noticed the name when I was check twice.', 'checking'),
             ('The wrong box nearly go out.', 'went')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the task '
             'after. The transcripts are at the back of this book, but '
             'do not read them first.',
listening=[
 dict(title='The catch, told afterwards', genre='debrief dialogue',
      what='Rosa telling Samir about a near miss she caught that '
           'morning',
      speakers=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'I nearly sent the wrong box this morning.'),
                  ('R', 'Tell me. What were you doing?'),
                  ('L', 'I was checking the bag against the label.'),
                  ('R', 'And then?'),
                  ('L', 'I noticed the two names were almost the '
                        'same.'),
                  ('R', 'A look-alike. Good catch. Now we write '
                        'it.')],
      conv_note='Six turns: the background, the catch, and the '
                'decision to write it.',
      conv_cap='A near miss, told calmly, on its way to the book.',
      fig=F.step_sequence('THE NEAR MISS, MOVE BY MOVE',
            ['The background: what she was doing.',
             'The catch: the moment she noticed.',
             'What nearly happened: the wrong box out.',
             'The why: two names almost the same.',
             'The note: written, no blame, with a fix.'],
            note='Five moves. Listen for what made the mistake '
                 'easy.'),
      fig_cap='The shape of the near miss, before you hear it.',
      script=[('Samir', 'You look worried. What happened?'),
              ('Rosa', 'I nearly sent the wrong box this morning. I caught it,'),
              ('Rosa', 'but only just.'),
              ('Samir', 'Tell me the whole thing. What were you '
               'doing?'),
              ('Rosa', 'I was checking the bag against the label, '
               'like always.'),
              ('Samir', 'Good. And then?'),
              ('Rosa', 'I was about to shut it.'),
              ('Rosa', 'Then I saw the two names were alike.'),
              ('Samir', 'Almost the same how?'),
              ('Rosa', 'Same first six letters. Different medicine. '
               'A look-alike.'),
              ('Samir', 'So the wrong box was in the bag.'),
              ('Rosa', 'In the bag, nearly out the door.'),
              ('Rosa', 'One more second and it would have gone.'),
              ('Samir', 'But it did not. You caught it. Why did '
               'you?'),
              ('Rosa', 'Because I read the whole name, not just the start.'),
              ('Rosa', 'I was slow today, and slow saved it.'),
              ('Samir', 'How do you feel?'),
              ('Rosa', 'Honestly? Like I did something wrong.'),
              ('Samir', 'You did the opposite.'),
              ('Samir', 'You caught a mistake the shop set up for you.'),
              ('Rosa', 'The shop set it up?'),
              ('Samir', 'Two look-alikes sitting next to each other on the shelf.'),
              ('Samir', 'That is a trap. You walked into it and climbed out.'),
              ('Rosa', 'So it is not my fault.'),
              ('Samir', 'It is nobody’s fault, and it is everybody’s lesson.'),
              ('Samir', 'That is why we write near misses down.'),
              ('Rosa', 'Even though nothing went out?'),
              ('Samir', 'Especially then. A near miss is a free lesson.'),
              ('Samir', 'A real mistake is the same lesson with a patient in it.'),
              ('Rosa', 'So what do we write?'),
              ('Samir', 'What you were doing, what you caught, and the trap.'),
              ('Samir', 'Two look-alikes, shelved together. Then Friday we move one of them.'),
              ('Rosa', 'And the next person never walks into it.'),
              ('Samir', 'Your bad moment becomes their safe shelf.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose why a near miss is '
                 'written down.',
          how='Think of the warm-up. Decide, then listen.',
          example='A near miss is written down   a) to blame   b) '
                  'to learn   c) never.   Answer: b',
          bank=['the background', 'the catch', 'the trap', 'the '
                'note'],
          bank_head='The four parts of the near miss',
          pics=['clock', 'flash', 'superimposed', 'pen'],
          pairs=[('The two names were   a) the same   b) almost the '
                  'same   c) different', 'b'),
                 ('The trap was   a) Rosa being slow   b) two '
                  'look-alikes shelved together   c) the phone', 'b'),
                 ('A near miss is written   a) never   b) especially '
                  'when nothing went out   c) only if someone is '
                  'hurt', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='I nearly sent the wrong box.',
               pairs=[('I was about to shut it when I ____________ '
                       'the two names.', 'noticed'),
                      ('Same first six ____________.', 'letters'),
                      ('I was slow today, and slow ____________ '
                       'it.', 'saved'),
                      ('You caught a mistake the shop ____________ '
                       'up for you.', 'set'),
                      ('That is a ____________.', 'trap'),
                      ('Your bad moment becomes their safe '
                       '____________.', 'shelf')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What was Rosa doing?  (checking the bag '
                       'against the label)',
               pairs=[('What was Rosa doing?',
                       'checking the bag against the label'),
                      ('What did she notice?',
                       'the two names were almost the same'),
                      ('Why did she catch it?',
                       'she read the whole name, not just the '
                       'start'),
                      ('What was the trap?',
                       'two look-alikes shelved together'),
                      ('Why write it even though nothing went '
                       'out?', 'a near miss is a free lesson')])),
 dict(title='The book that fills up on purpose', genre='explaining '
            'dialogue',
      what='Grace showing Tarek the near-miss book and the no-blame '
           'rule',
      speakers=['Grace Mensah', 'Tarek Aziz'],
      conv_lines=[('L', 'A full near-miss book is a good sign, not '
                        'a bad one.'),
                  ('R', 'A full book of mistakes is good?'),
                  ('L', 'Near misses, not mistakes. And yes.'),
                  ('R', 'Why?'),
                  ('L', 'An empty book means people are hiding, not '
                        'that nothing happens.'),
                  ('R', 'So writing it is the brave thing.')],
      conv_cap='The near-miss book, explained as a measure of '
               'honesty, not of failure.',
      fig=F.mini_table('ONE LINE OF THE NEAR-MISS BOOK',
            ['Part', 'What it holds'],
            [['what was happening', 'the background — I was …'],
             ['the catch', 'what was noticed, and how'],
             ['what nearly happened', 'the mistake that did not go '
              'out'],
             ['the trap', 'what made it easy'],
             ['the fix', 'the change that stops the next one']],
            highlight=[3]),
      fig_cap='Five parts of one line. The trap and the fix are '
              'the ones that matter.',
      script=[('Grace', 'This is the near-miss book.'),
              ('Grace', 'It is the quiet side of the complaints book.'),
              ('Tarek', 'It is nearly full.'),
              ('Grace', 'Good. A full near-miss book is one of the best signs.'),
              ('Tarek', 'A full book of near misses is good? That '
               'sounds backwards.'),
              ('Grace', 'Think about the empty one.'),
              ('Grace', 'Does an empty book mean nothing nearly goes wrong?'),
              ('Tarek', 'No shop is that perfect.'),
              ('Grace', 'Right.'),
              ('Grace', 'So an empty book means near misses happen and nobody writes them.'),
              ('Grace', 'They are hiding.'),
              ('Tarek', 'Why would people hide a near miss? Nothing '
               'went wrong.'),
              ('Grace', 'In a blaming shop, it feels like saying you did wrong.'),
              ('Grace', 'So they stay silent, and the trap stays set.'),
              ('Tarek', 'And the next person walks into it.'),
              ('Grace', 'And maybe that person does not catch it.'),
              ('Grace', 'The quiet near miss becomes a real mistake.'),
              ('Tarek', 'So the no-blame rule is the whole thing.'),
              ('Grace', 'It is the engine. We never write a name as the cause.'),
              ('Grace', 'We write the trap as the cause.'),
              ('Tarek', 'Not “Rosa was careless” but—'),
              ('Grace', 'But “two look-alikes were shelved together”. One blames a person.'),
              ('Grace', 'The other can be fixed.'),
              ('Tarek', 'You cannot fix “be more careful”.'),
              ('Grace', 'Exactly. “Be more careful” means the shop stopped looking for the trap.'),
              ('Tarek', 'So every line ends with a fix.'),
              ('Grace', 'Every line. No fix, no finished line.'),
              ('Grace', 'A near miss without a fix is just a story.'),
              ('Tarek', 'And who reads it?'),
              ('Grace', 'Samir, every Friday, same as the complaints book.'),
              ('Grace', 'Two books, one habit: turn bad moments into better shelves.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a full near-miss '
                 'book means.',
          how='Use the one-line table. Decide, then listen.',
          example='A full near-miss book means   a) a bad shop   '
                  'b) an honest shop   c) a busy shop.   Answer: b',
          bank=['the empty book', 'the no-blame rule', 'the trap',
                'the fix'],
          bank_head='The four ideas of the book',
          pics=['book', 'tick', 'superimposed', 'shelfunit'],
          pairs=[('An empty book means   a) nothing happens   b) '
                  'people are hiding   c) a new book', 'b'),
                 ('The cause written down is   a) a name   b) the '
                  'trap   c) the weather', 'b'),
                 ('Every line ends with   a) a name   b) a fix   '
                  'c) a date', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='This is the near-miss book.',
               pairs=[('A full near-miss book is one of the best '
                       '____________ a shop has.', 'signs'),
                      ('So an empty book means near misses happen '
                       'and nobody ____________ them.', 'writes'),
                      ('The ____________ stays set.', 'trap'),
                      ('We write the ____________ as the cause.', 'trap'),
                      ('“Be more careful” means the shop stopped '
                       'looking for the ____________.', 'trap'),
                      ('No fix, no finished ____________.', 'line')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why is a full book good?  (people are '
                       'writing, not hiding)',
               pairs=[('Why is a full book good?',
                       'people are writing, not hiding'),
                      ('What does an empty book really mean?',
                       'near misses happen and nobody writes them'),
                      ('What is written as the cause?',
                       'the trap, never a name'),
                      ('Why not write “be more careful”?',
                       'you cannot fix it'),
                      ('What must every line end with?',
                       'a fix')])),
 dict(title='The near miss that became a system fix', genre='told '
            'experience',
      what='Samir telling how one written near miss changed the '
           'whole shop',
      speakers=['Samir Haddad', 'Rosa Almeida'],
      conv_lines=[('L', 'One near miss, years ago, changed how we '
                        'shelve everything.'),
                  ('R', 'One?'),
                  ('L', 'A student wrote it down. Two look-alikes, '
                        'side by side.'),
                  ('R', 'Like mine this morning.'),
                  ('L', 'Exactly like yours. And we never fixed it '
                        'then.'),
                  ('R', 'What happened?')],
      conv_cap='One written near miss, and the shelf rule it '
               'finally built.',
      fig=F.contrast('TWO SHOPS, ONE NEAR MISS',
            'THE SHOP THAT HID IT', ['The catch was lucky.',
                                     'Nobody wrote it down.',
                                     'The trap stayed set.',
                                     'A month later, it went '
                                     'out.'],
            'THE SHOP THAT WROTE IT', ['The catch was lucky.',
                                       'Somebody wrote it down.',
                                       'Friday, the shelf '
                                       'changed.',
                                       'It never happened '
                                       'again.'],
            'luck runs out', 'a note lasts'),
      fig_cap='Same catch, two shops. The only difference is the '
              'pen.',
      script=[('Rosa', 'You said one near miss changed everything. '
               'Tell me.'),
              ('Samir', 'Years ago, before the shelf rule. A student nearly sent a look-alike.'),
              ('Samir', 'Caught it, same as you.'),
              ('Rosa', 'And wrote it down.'),
              ('Samir', 'She wrote it. But back then, we read these books less.'),
              ('Samir', 'The note sat there. The two boxes stayed side by side.'),
              ('Rosa', 'So the trap was still set.'),
              ('Samir', 'Set and waiting. A month later, a different person, a busy afternoon.'),
              ('Samir', 'The same two boxes.'),
              ('Rosa', 'And that time?'),
              ('Samir', 'That time it went out. Wrong box, real '
               'patient.'),
              ('Rosa', 'What happened to the patient?'),
              ('Samir', 'They were lucky. They saw the wrong colour and came back.'),
              ('Samir', 'No harm. But it was luck, not us.'),
              ('Rosa', 'The second catch was the patient’s, not '
               'the shop’s.'),
              ('Samir', 'Yes. And that is the day we changed.'),
              ('Samir', 'We went back and found the student’s note, a month old.'),
              ('Rosa', 'The note that was right all along.'),
              ('Samir', 'Right all along, and ignored. So we made two rules.'),
              ('Samir', 'Look-alikes never share a shelf.'),
              ('Rosa', 'And the second rule?'),
              ('Samir', 'Every near miss gets read on Friday.'),
              ('Samir', 'Every one gets a fix, or a reason why not.'),
              ('Samir', 'No note sits for a month again.'),
              ('Rosa', 'So my catch this morning—'),
              ('Samir', 'Is already safer than that student’s.'),
              ('Samir', 'Because this time, the shelf changes this Friday. Not next month.'),
              ('Samir', 'This one.'),
              ('Rosa', 'From one old near miss.'),
              ('Samir', 'From one old near miss that we finally listened to.'),
              ('Samir', 'The lesson was always there. We just had to read the book.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what made the two '
                 'shops different.',
          how='Look at the two-shops figure. Decide, then '
              'listen.',
          example='The difference was   a) luck   b) whether they '
                  'acted on the note   c) the staff.   Answer: b',
          bank=['the catch', 'the note', 'the trap', 'the fix'],
          bank_head='The four turns of the story',
          pics=['tick', 'pen', 'superimposed', 'shelfunit'],
          pairs=[('The student’s note was   a) wrong   b) right '
                  'but ignored   c) lost', 'b'),
                 ('A month later the box   a) stayed in   b) went '
                  'out   c) was moved', 'b'),
                 ('The second catch was made by   a) the shop   b) '
                  'the patient   c) Samir', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='One near miss changed everything.',
               pairs=[('The note sat ____________.', 'there'),
                      ('Set and ____________.', 'waiting'),
                      ('That time it went ____________.', 'out'),
                      ('But it was ____________, not us.', 'luck'),
                      ('Look-alikes never share a ____________.', 'shelf'),
                      ('One old near miss that we finally '
                       '____________ to.', 'listened')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why did the box go out a month later?  '
                       '(the trap was never fixed)',
               pairs=[('Why did the box go out a month later?',
                       'the trap was never fixed'),
                      ('Who made the second catch?',
                       'the patient, not the shop'),
                      ('What two rules did the shop make?',
                       'look-alikes apart; near misses read every '
                       'Friday'),
                      ('Why is Rosa’s catch safer than the '
                       'student’s?',
                       'the shelf changes this Friday, not next '
                       'month'),
                      ('What was there all along?',
                       'the lesson — they just had to read the '
                       'book')])),
],

speaking=[
 dict(title='The near miss, told whole', genre='scripted model',
      rubric='Tell a near miss in five steps: the background, the '
             'catch, what nearly happened, the trap, the note.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and tell a near miss of your own.',
      model=[('You', 'I was checking the bag against the label, '
              'like always.'),
             ('You', 'I was about to shut it when I noticed the two '
              'names.'),
             ('You', 'They were almost the same — a look-alike.'),
             ('You', 'The wrong box nearly went out the door.'),
             ('You', 'The trap was two look-alikes on the same '
              'shelf.'),
             ('You', 'We wrote it down, and Friday we move one '
              'box.')],
      conv=['Rosa Almeida', 'Samir Haddad'],
      conv_lines=[('L', 'I was checking the bag when I noticed the '
                        'names.'),
                  ('R', 'Almost the same?'),
                  ('L', 'A look-alike. The wrong box nearly went '
                        'out.'),
                  ('R', 'Good catch. Now the trap.')],
      frame=[['Change this', 'To this'],
             ['the two names', 'the thing in your own near miss'],
             ['a look-alike', 'the kind of trap it was'],
             ['two look-alikes on the same shelf', 'the trap in your '
              'own story'],
             ['move one box', 'the fix your shop would make']],
      fig=F.phrase_box('THE FIVE STEPS, AS WORDS', [
          ('The background', ['I was checking the bag against the '
                              'label.']),
          ('The catch', ['I was about to shut it when I noticed '
                         'the names.']),
          ('What nearly happened', ['The wrong box nearly went '
                                    'out.']),
          ('The trap', ['Two look-alikes on the same shelf.']),
          ('The note', ['We wrote it down; Friday we move one '
                        'box.'])]),
      fig_cap='A whole near miss in five spoken steps.',
      checklist=['the background used was + -ing',
                 'the catch used the past simple',
                 'the trap was a thing, not a person',
                 'the note ended with a fix']),
 dict(title='No blame, out loud', genre='register shift',
      rubric='A colleague who caught a near miss is calling '
             'themselves careless. Turn the blame into a trap, '
             'kindly.',
      how='Your partner plays the colleague and says once: “I '
          'should have been more careful.” Answer both, with no '
          'big words. Then swap.',
      model=[('Colleague', 'I nearly sent the wrong box. I am so '
              'careless.'),
             ('You', 'You caught it. That is the opposite of '
              'careless.'),
             ('You', 'And it was not really you — the two boxes '
              'sit side by side.'),
             ('Colleague', 'I should have been more careful.'),
             ('You', 'We cannot fix “more careful.” We can move '
              'one box.'),
             ('You', 'Write it down, and your bad moment makes the next '
              'person safe.')],
      frame=[['Change this', 'To this'],
             ['the wrong box', 'the thing they nearly did'],
             ['side by side', 'the trap in your own shop'],
             ['move one box', 'the real fix'],
             ['the next person', 'who the note protects']],
      fig=F.contrast('TWO WAYS TO ANSWER A CATCH',
            'THE BLAME', ['You should be more careful.',
                          'Do not let it happen again.',
                          'Lucky you noticed.'],
            'THE TRAP', ['You caught a trap the shop set.',
                         'We fix the shelf, not you.',
                         'Write it down; it protects the next '
                         'person.'],
            'nothing changes', 'the shelf changes'),
      fig_cap='Blame ends with the person. The trap ends with a '
              'fix.',
      checklist=['the catch was named as good, not lucky',
                 'the blame became a trap',
                 '“more careful” was replaced with a real fix',
                 'the colleague was pointed to the note']),
 dict(title='Writing the near miss, with cards', genre='role-play '
            'with a task',
      rubric='Turn a told near miss into a written line: background, '
             'catch, nearly, trap, fix.',
      how='Student A tells the near miss from the card; Student B '
          'writes the five-part line and reads it back. Then swap '
          'cards.',
      model=[('You', 'I was scanning the delivery when the scanner '
              'showed red.'),
             ('Writer', 'Background: scanning the delivery. Catch: '
              'the scanner showed red.'),
             ('You', 'The box did not match the order — nearly '
              'shelved wrong.'),
             ('Writer', 'Nearly: wrong box almost shelved.'),
             ('You', 'The trap was two orders open on the bench at '
              'once.'),
             ('Writer', 'Trap: two orders open together. Fix: one '
              'order on the bench at a time.')],
      conv=['Tarek Aziz', 'Rosa Almeida'],
      conv_lines=[('L', 'I was scanning when the scanner showed '
                        'red.'),
                  ('R', 'Background and catch — got it.'),
                  ('L', 'Two orders open at once was the trap.'),
                  ('R', 'And the fix: one at a time.')],
      cards=[dict(who='Near-miss card 1', brief='You were counting '
                  'the shelf when you found a box in the wrong '
                  'place; a sound-alike; the trap was taking the '
                  'order by phone with no read-back.'),
             dict(who='Near-miss card 2', brief='You were shutting a '
                  'bag when you saw the date had passed; the trap '
                  'was old stock shelved in front of new.')],
      fig=F.step_sequence('THE WRITTEN LINE, IN FIVE PARTS',
            ['Background: what you were doing.',
             'Catch: what you noticed.',
             'Nearly: what did not go out.',
             'Trap: what made it easy.',
             'Fix: the change for Friday.'],
            stop_points=[3],
            note='The marked part is the one that must never be a '
                 'name. Write the trap, not the person.'),
      fig_cap='Five parts. The fix is what turns a bad moment into a '
              'safer shop.',
      checklist=['the background used was + -ing',
                 'the catch was the past simple',
                 'the trap named a thing, not a person',
                 'the line ended with a fix for Friday']),
],

reading=[
 dict(title='Why a near miss is worth more than a quiet day',
      genre='textbook extract',
      fig=F.mini_table('TWO ENDINGS, ONE SLIP',
            ['The near miss', 'The real mistake'],
            [['caught in time', 'caught too late'],
             ['no one hurt', 'a patient involved'],
             ['a free lesson', 'the same lesson, paid for'],
             ['written in the quiet book', 'written in the serious '
              'one'],
             ['fixes the trap for everyone', 'fixes it too late '
              'for one']],
            highlight=[2]),
      fig_cap='The near miss and the real mistake are the same '
              'slip — one caught, one not.',
      pre=dict(rubric='Look at the two endings. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['What does the near miss have that the real '
                      'mistake does not?',
                      'What is the same in both columns?']),
      text=[
       'A near miss feels like nothing. The wrong box went back on '
       'the shelf. The right one went out. The patient never knew. '
       'By lunchtime it is easy to forget. This reading says that '
       'forgetting it is the one real mistake in the whole story.',
       'Start with what a near miss really is. It is a real '
       'mistake that was caught in time. The slip was the same. '
       'The same two look-alike boxes. The same tired afternoon. '
       'The only difference is a pair of eyes that read with care. '
       'That is a thin difference, and it is mostly luck.',
       'Here is the hard part. The shop that catches a near miss '
       'and the shop that sends the wrong box out are often the '
       'same shop, on two days. The trap sat on the shelf both '
       'times. On the good day, someone read the whole name. On '
       'the bad day, someone was busy. The trap did not change. '
       'Only the luck did.',
       'So a near miss is a gift with a short life. For a few '
       'hours, you know where a trap is, and no one has been hurt. '
       'You will never get a cheaper lesson. Write it down in that '
       'window, and the trap can go for good. Let the window '
       'close, and you just wait for the same slip on a busier '
       'day.',
       'This is why the writing matters more than the catching. '
       'The catch was luck, and luck cannot be stored. The note '
       'can be. A written near miss turns one lucky morning into a '
       'shelf that is safer for everyone. An unwritten one turns '
       'the same morning into nothing.',
       'And this is why the best shops are proud of a '
       'full near-miss book. It does not mean they are careless. '
       'It means they are honest and awake. A quiet day teaches '
       'you nothing. A near miss, written down, shows you where to '
       'build the next wall.'],
      source=('Near-miss reporting is a leading indicator of '
              'safety and a chance to fix latent errors.',
              'Common safety practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is a near miss, really?  (a real '
                       'mistake caught in time)',
               pairs=[('What is a near miss, really?',
                       'a real mistake caught in time'),
                      ('What is the thin difference from a real '
                       'mistake?', 'a pair of eyes reading '
                       'carefully — mostly luck'),
                      ('What is the same on the good and bad '
                       'days?', 'the trap on the shelf'),
                      ('Why is a near miss a gift with a short '
                       'life?', 'you know where a trap is, and no '
                       'one was hurt'),
                      ('Why does writing beat catching?',
                       'luck cannot be stored; the note can'),
                      ('Why are the best shops proud of a full '
                       'book?', 'it means honest and awake')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why forget nothing about a near miss?  '
                       '(forgetting it is the real mistake)',
               pairs=[('Why is forgetting it the real mistake?',
                       'it leaves the trap set for a busier day'),
                      ('Why is the catch mostly luck?',
                       'the trap was the same; only the day '
                       'changed'),
                      ('Why write it in the short window?',
                       'that is when the lesson is cheapest'),
                      ('Why is a full book a good sign?',
                       'honest, awake, turning luck into '
                       'safety')])),
 dict(title='One near miss, written two ways', genre='annotated '
            'record',
      fig=F.contrast('THE SAME NEAR MISS, TWO NOTES',
            'THE STORY NOTE', ['Rosa nearly sent the wrong box '
                               'today.',
                               'She was careless but caught it.',
                               'Told her to double-check.',
                               'All fine now.'],
            'THE WORKING NOTE', ['Background: checking a bag '
                                 'against its label.',
                                 'Catch: two names, same first '
                                 'six letters.',
                                 'Trap: the two look-alikes share '
                                 'a shelf.',
                                 'Fix: move one; read whole names '
                                 'on this pair.'],
            'blames a person, fixes nothing', 'blames a trap, '
            'builds a fix'),
      fig_cap='The same morning, written two ways. Only one '
              'protects the next person.',
      pre=dict(rubric='Look at the two notes. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['which note names a person',
                      'which note names a trap',
                      'which note ends with a fix']),
      text=[
       'Here is one near miss, written twice. The morning was the '
       'same both times. The difference is everything.',
       'The story note reads like talk. “Rosa nearly sent the '
       'wrong box. She was careless but caught it.” Every word is '
       'about Rosa. A month later, a reader learns one thing: Rosa '
       'had a bad day once. The shelf is not named. The trap is '
       'still set. And Rosa, who spoke up, is written down as the '
       'problem. That teaches everyone else to stay quiet.',
       'The working note never names Rosa. It starts with what was '
       'happening: a bag checked against its label. It records the '
       'catch: two names that share their first six letters. Then '
       'it names the real cause. Not a person, but the way the '
       'shelf was set. The two boxes share a shelf. That is a fact '
       'about the room, and facts about the room can be changed.',
       'And it ends where every good note ends: with a fix. Move '
       'one box. Read whole names on this pair. These are small, '
       'clear, and doable by Friday. A reader a month later does '
       'not learn that Rosa had a bad day. They learn that this '
       'pair of boxes is dangerous, and what the shop did.',
       'Notice what the working note protects. It protects the '
       'next person, who will never meet the trap. It protects the '
       'shop, which now has one less way to harm someone. And it '
       'protects Rosa — her name is nowhere, so the next person '
       'who catches a near miss writes it down without fear.',
       'The rule behind both notes is simple: write the trap, not '
       'the person. A note that names a person can only ask that '
       'person to try harder. No one can do that forever. A note '
       'that names a trap can ask the shop to change. That is the '
       'difference: a complaint, or a repair.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the story note about?  (Rosa — a '
                       'person)',
               pairs=[('What is the story note about?',
                       'Rosa — a person'),
                      ('What does a reader learn from it a month '
                       'later?', 'that Rosa had a bad moment once'),
                      ('What does the working note start with?',
                       'what was happening — the background'),
                      ('What does it name as the cause?',
                       'the shared shelf — the way it was set'),
                      ('Where does the working note end?',
                       'with a fix'),
                      ('What does writing the trap protect?',
                       'the next person, the shop, and Rosa')])},
      post=dict(kind='short', rubric='What is wrong? Write the '
                                     'working version.',
               example='“Rosa was careless.”  (Background: a bag '
                       'was being checked against its label.)',
               pairs=[('“Rosa was careless but caught it.”',
                       'background: checking a bag against its '
                       'label; catch: two names very much alike'),
                      ('“Told her to double-check.”',
                       'fix: move one box; read whole names on '
                       'this pair'),
                      ('“All fine now.”',
                       'trap: the two look-alikes share a shelf — '
                       'still to fix'),
                      ('“She should be more careful.”',
                       'the trap can be changed; “more careful” '
                       'cannot be kept')])),
 dict(title='Why no blame makes a safer shop', genre='explainer',
      fig=F.step_sequence('HOW BLAME HIDES TRAPS',
            ['A near miss happens; the trap is now seen.',
             'The shop blames the person who was there.',
             'That person, and everyone watching, learns to stay '
             'quiet.',
             'The next near miss is never written.',
             'The trap stays set until it catches someone for '
             'real.'],
            note='Five steps downhill. No-blame cuts the chain at '
                 'step two.'),
      fig_cap='Blame does not remove traps. It hides them.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with workplaces you know in your own '
                   'country.',
               items=['Why would blaming a careful person make a '
                      'shop less safe?',
                      'What has to be true before people report '
                      'their own near misses?'],),
      text=[
       'The whole near-miss habit rests on one weak thing: people '
       'must be willing to write down a mistake they nearly made. '
       'That willingness is easy to break and slow to build. This '
       'reading is about how to keep it.',
       'Imagine a shop that answers every near miss with blame. '
       'Someone catches a look-alike, speaks up, and is told to be '
       'more careful. But they were careful enough to catch it. '
       'What they really learn is this: catching a near miss gets '
       'you told off. So the easy way out is to say nothing. The '
       'blame removed no trap. It removed a reporter.',
       'Now the trap cannot be seen again, and it is worse than '
       'before. The one person who knew has been taught to keep '
       'quiet. The shelf still holds two look-alikes. The phone '
       'orders still have no read-back. Every trap that was seen '
       'for a moment slides back into the dark.',
       'The no-blame rule is not just about being kind. It is the '
       'only way to keep traps seen long enough to fix them. Write '
       'the near miss as a trap, not a person. Then three good '
       'things happen. The cause can be fixed. The reporter is '
       'safe and reports again. And everyone learns that speaking '
       'up makes the shop safer.',
       'This does not mean nobody is ever responsible. It means '
       'the first question is never “who?” but “what?” What made '
       'this easy? What would stop it? A shop that asks “what” '
       'builds walls. A shop that asks “who” builds silence. And '
       'silence is where real mistakes grow.',
       'Where your own workplace draws the exact lines is in its '
       'rules, and your placement will teach you them. But the '
       'habit you carry is the one this unit has taught. When '
       'something nearly goes wrong, write the trap. Thank the '
       'catcher. Fix the shelf. Never punish the person who told '
       'you where the trouble was.'],
      source=('Just-culture and no-blame reporting are the '
              'foundation of error prevention.',
              'Common safety practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does the whole habit rest on?  '
                       '(people willing to write down near '
                       'misses)',
               pairs=[('What does the whole habit rest on?',
                       'people willing to write down near misses'),
                      ('What does a blamed catcher learn?',
                       'to say nothing next time'),
                      ('What did the blame remove?',
                       'a reporter, not a trap'),
                      ('What three good things does no-blame do?',
                       'the cause is fixable, the reporter is '
                       'safe, watchers learn'),
                      ('What is the first question after a near '
                       'miss?', '“what”, never “who”'),
                      ('Where do real mistakes grow?',
                       'in silence')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the write-the-trap rule in your own '
              'words.',
          example='Blame removes traps.  —  false: it hides '
                  'them by silencing reporters',
          bank=['the weak thing', 'the removed reporter', 'the '
                'three good things', 'what, not who'],
          bank_head='The four ideas of the reading',
          pics=['pen', 'cross', 'tick', 'speech'],
          pairs=[('The habit rests on people willing to report.',
                  'true'),
                 ('Blaming a catcher makes them more careful.',
                  'false — it teaches them to stay quiet'),
                 ('No-blame is only about being kind.',
                  'false — it keeps traps seen to fix them'),
                 ('The first question should be “who?”',
                  'false — it should be “what?”'),
                 ('Real mistakes grow in silence.', 'true')])),
],

writing=[
 dict(title='The near-miss line', genre='record line',
      rubric='Write the five-part near-miss line for Rosa’s '
             'morning: background, catch, nearly, trap, fix.',
      how='The past continuous for the background, the past simple '
          'for the catch. No name as the cause.',
      fig=F.form_annotated('THE LINE, PART BY PART', 'FIVE PARTS',
            [('Background', 'was + -ing: what was happening'),
             ('Catch', 'the past simple: what was noticed'),
             ('Nearly', 'what did not go out'),
             ('Trap', 'the thing that made it easy — not a '
              'person'),
             ('Fix', 'the change, doable by Friday')],
            callouts=[(3, 'never a name — always a thing'),
                      (4, 'no fix, no finished line')]),
      fig_cap='Five parts. The trap is a thing; the fix has a '
              'day.',
      model=['Background: a bag was being checked against its '
             'label.',
             'Catch: two names shared their first six letters.',
             'Nearly: the wrong box almost went out.',
             'Trap: the two look-alikes share a shelf.',
             'Fix: move one box; read whole names on this pair '
             '(by Friday).'],
      scaffold=['Background, with was + -ing', 'Catch, past '
                'simple', 'Nearly', 'Trap, a thing', 'Fix, with a '
                'day'],
      checklist=['the background used was + -ing',
                 'the catch used the past simple',
                 'the trap named a thing, not a person',
                 'the fix carried a day']),
 dict(title='The shelf note for the look-alikes', genre='notice',
      rubric='Write the small note that goes on the shelf where '
             'two look-alikes used to sit together.',
      how='A tired colleague reads it in three seconds and does '
          'not re-shelve the trap.',
      fig=F.contrast('TWO SHELF NOTES',
            'THE VAGUE NOTE', ['Careful with these.',
                               'Easy to mix up.',
                               'Pay attention.'],
            'THE WORKING NOTE', ['LOOK-ALIKES — kept apart on '
                                 'purpose.',
                                 'Do not shelve these two '
                                 'together.',
                                 'Read the WHOLE name, not the '
                                 'first word.'],
            'asks for care nobody can keep', 'gives a rule '
            'anybody can follow'),
      fig_cap='The working shelf note holds the fix in place when '
              'the near miss is forgotten.',
      model=['LOOK-ALIKES — these two are kept apart on purpose.',
             'Do not shelve them next to each other again.',
             'Read the WHOLE name before you pick — not just the '
             'first word.',
             'Why: a near miss, [date]. See the near-miss book.'],
      scaffold=['What they are', 'The do-not rule', 'The '
                'whole-name rule', 'The why, pointing to the '
                'book'],
      checklist=['the look-alike warning came first',
                 'the do-not rule was plain',
                 'the whole-name rule was there',
                 'it pointed to the book for the story']),
 dict(title='The Friday line for the team', genre='summary line',
      rubric='Write the one line the pharmacist reads out on '
             'Friday about this near miss and its fix.',
      how='The near miss, the trap, and the change — in one '
          'sentence the team works on from Monday.',
      fig=F.mini_table('THE FRIDAY LINE',
            ['Part', 'What it holds'],
            [['the near miss', 'what nearly happened, in a few '
              'words'],
             ['the trap', 'the thing that made it easy'],
             ['the fix', 'the change, and who does it'],
             ['the when', 'done by when']],
            highlight=[2]),
      fig_cap='One line. The fix and the when are what make it '
              'more than a story.',
      model=['Near miss: a look-alike box nearly went out. Trap: '
             'the two sat on one shelf. Fix: Rosa moves one and '
             'labels the gap, by Monday.'],
      scaffold=['The near miss, briefly', 'The trap', 'The fix, '
                'with a name', 'The when'],
      checklist=['the near miss was one short phrase',
                 'the trap was named',
                 'the fix had a name on it',
                 'the line gave a when']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The near miss, rebuilt',
   kind='order', rubric='Put the five steps of a near miss in '
                        'order, then add the sixth that happens '
                        'on Friday.',
   how='Then say which step people miss, and what it costs.',
   example='I was checking the bag.  —  1',
   bank=['the background', 'the catch', 'the nearly', 'the trap',
         'the note', 'the Friday fix'],
   bank_head='The six steps these lines belong to',
   pics=['clock', 'flash', 'cross', 'pen'],
   pairs=[('I was checking the bag against the label.', '1'),
          ('I noticed the two names were almost the same.', '2'),
          ('The wrong box nearly went out.', '3'),
          ('The trap was two look-alikes on one shelf.', '4'),
          ('We wrote it down, no blame.', '5'),
          ('Friday, one box moved — the trap gone.', '6')],
   fig=F.step_sequence('THE NEAR MISS, IN ORDER',
     ['Background.', 'Catch.', 'Nearly.', 'Trap.', 'Note.',
      'Friday fix.'],
     stop_points=[3],
     note='The marked step is the one people miss — and without '
          'it the note is just a story.'),
   fig_cap='Six steps, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 9.3',
   kind='choice', rubric='Listen to 9.3 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='The student’s note was   a) wrong   b) right but '
           'ignored   c) lost.   Answer: b',
   bank=['the month', 'the patient', 'the two rules', 'this '
         'Friday'],
   bank_head='The four small things to listen for this time',
   pics=['clock', 'person', 'tick', 'shelfunit'],
   pairs=[('The note sat ignored for   a) a day   b) a month   '
           'c) a year', 'b'),
          ('The second catch was made by   a) the shop   b) the '
           'patient   c) Samir', 'b'),
          ('The first new rule was   a) read-back   b) '
           'look-alikes never share a shelf   c) scan twice', 'b'),
          ('Rosa’s shelf changes   a) next month   b) this '
           'Friday   c) never', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the two shops', 'how long the note sat'],
      ['the lesson', 'who made the second catch'],
      ['the moral', 'the two rules the shop built']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The colleague who wants to hush '
                              'it up',
   rubric='A colleague caught a near miss and wants to just fix '
          'it quietly, not write it down. Change their mind, '
          'kindly.',
   how='Student B says: “Nothing went out, I moved the box, '
       'let’s not make a thing of it.” Three minutes, then '
       'swap.',
   model=[('Partner', 'Nothing went out. I moved the box. Let’s '
           'not make a thing of it.'),
          ('You', 'You moved one box. The trap is still on every '
           'other shelf like it.'),
          ('You', 'Written down, it fixes the whole pattern, not '
           'just today.'),
          ('Partner', 'But it feels like admitting a mistake.'),
          ('You', 'It is admitting a trap — and catching it is '
           'the opposite of a mistake.'),
          ('You', 'Your note is the only thing that reaches next '
           'Tuesday’s tired version of you.')],
   checklist=['the quiet fix was shown to be partial',
              'writing it was framed as fixing the pattern',
              '“admitting a mistake” became “naming a trap”',
              'the note was tied to protecting the future'],
   fig=F.conversation('WHY WRITE IT DOWN',
     dict(name='You', role='keeping the book honest', skin='2',
          hair='black', style='short', tunic='teal'),
     dict(name='The colleague', role='wanting it quiet', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'Nothing went out. Let’s not make a thing of it.'),
      ('L', 'You moved one box. The trap is on every shelf like '
       'it.'),
      ('L', 'Written down, it fixes the whole pattern.'),
      ('R', 'It feels like admitting a mistake.'),
      ('L', 'It is naming a trap — and catching it is the '
       'opposite of a mistake.')],
     note='The quiet fix helps today; the written note helps '
          'every day after.'),
   fig_cap='The near miss, talked out of the dark.'),
 dict(skill='writing', title='The same near miss, as a line for '
                             'the barcode team',
   rubric='Write the two lines that ask the team to add a '
          'barcode check for this look-alike pair.',
   how='Not the near-miss note. This is a request to the people '
       'who set up the scanners: the pair, and what the scan '
       'would catch.',
   model=['Look-alike pair [A/B]: names share first six '
          'letters; nearly swapped [date] — see near-miss '
          'book.',
          'Request: flag this pair at the scan, so the barcode '
          'catches what the eye nearly missed.'],
   scaffold=['The pair, and the near miss that found it',
             'The request: a scan flag, and what it catches'],
   checklist=['the look-alike pair is named clearly',
              'the near miss is referenced, not retold',
              'the request is one clear change',
              'it says what the scan would catch'],
   fig=F.mini_table('THREE NOTES, ONE NEAR MISS',
     ['For the shelf', 'For the barcode team'],
     [['keep them apart', 'flag them at the scan'],
      ['read the whole name', 'the barcode reads it for you'],
      ['a human rule', 'a system rule'],
      ['works when remembered', 'works when forgotten']],
     highlight=[3]),
   fig_cap='The shelf note asks a human; the barcode flag asks '
           'a machine. Both close the trap.'),
 dict(skill='reading', title='Trap, or person?',
   kind='sort', rubric='Write T for a cause that names a trap and '
                       'P for one that blames a person.',
   columns=('T', 'P'),
   how='The test: can the shop fix it, or can it only ask '
       'someone to try harder? Then rewrite one P as a T.',
   example='The two look-alikes share a shelf.  —  T',
   bank=['names a thing', 'names a person', 'can be fixed',
         'asks for more care'],
   bank_head='What a cause can name',
   pics=['superimposed', 'person', 'tick', 'cross'],
   pairs=[('The two look-alikes share a shelf.', 'T'),
          ('Rosa was careless.', 'P'),
          ('The phone order had no read-back.', 'T'),
          ('He should pay more attention.', 'P'),
          ('Old stock was shelved in front of new.', 'T'),
          ('She rushed and did not look.', 'P')],
   fig=F.contrast('THE TWO KINDS OF CAUSE',
     'A TRAP (FIXABLE)', ['Two boxes share a shelf.',
                          'No read-back on phone orders.',
                          'Old stock in front of new.'],
     'A PERSON (NOT FIXABLE)', ['She was careless.', 'He '
                                'rushed.', 'They did not look.'],
     'change the shop', 'blame a human'),
   fig_cap='A trap can be removed. A person can only be asked to '
           'try harder — which no one can do forever.'),
],

fluency=dict(
  title='The near miss, three times',
  rubric='Tell a near miss out loud, to three different '
         'partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. Tell the same near miss every '
      'time. Nothing new goes in.',
  content=['I was checking the bag against the label.',
           'I was about to shut it when I noticed the two names.',
           'They were almost the same — a look-alike.',
           'The wrong box nearly went out the door.',
           'The trap was two look-alikes on one shelf.',
           'We wrote it down, and Friday we move one box.'],
  words=['the near miss', 'the catch', 'the mix-up', 'the note',
         'to catch', 'to notice', 'to prevent', 'to report'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can turn a frightening morning into a note that '
        'makes the shop safer — the past continuous for the '
        'scene, the past simple for the catch, and a trap, never '
        'a person, as the cause.',
  ask='Which step fell out first when you spoke faster — and '
      'which one, if lost, turns the note back into a story?',
  icons=['cross', 'tick', 'pen', 'shelfunit']),

cases_intro='Three short cases from real shops. Each one can be '
            'answered in more than one way. Work in threes. Say '
            'what you would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The near miss nobody wrote',
  situation=['A colleague tells you, over coffee, that she '
             'nearly gave out a wrong box last week — same '
             'story as a dozen others, two look-alikes on one '
             'shelf. She laughed it off; she did not write it '
             'down.',
             'Rosa knows the trap is still there, and that the '
             'next person may not be as lucky.'],
  who=['Rosa Almeida'],
  facts=['The near miss was real; nothing went out.',
         'It was never written in the book.',
         'The trap — two look-alikes together — is still set.',
         'The colleague thinks it is not worth it.'],
  question='What does Rosa say, and what gets written — a week '
           'late?',
  questions=['Why is a week-late note still worth writing?',
             'Which name goes in it, and which does not?',
             'What is the one change it should ask for?'],
  words=['the near miss', 'the note', 'the trap', 'to report',
         'no blame'],
  language=[('Why write it now', ['Late is better than never — '
                                  'the trap is still on that '
                                  'shelf today.',
                                  'Your name does not go in it. '
                                  'The shelf does.']),
            ('What it asks', ['One line: the two look-alikes, '
                              'the near miss, move one box.',
                              'Then the next person meets a safe '
                              'shelf, not your luck.'])],
  how='In threes. Five minutes. One person writes the '
      'week-late line, word for word.',
  point='You can rescue an unwritten near miss any time the '
        'trap is still set — which is exactly until someone '
        'fixes it.',
  ask='Say the line that goes in the book, a week late, with no '
      'name in it.',
  note='The colleague is not lazy; she thinks catching it was '
       'the end of the job. The note is the rest of the job.',
  icons=['pen', 'superimposed', 'shelfunit', 'tick'],
  guidance=('Common practice', 'Near misses are reported and '
            'reviewed regardless of outcome',
            'Common safety practice, 2025–2026.')),
 dict(tier='C', title='The manager who wants a name',
  situation=['A near miss is written up well: background, catch, '
             'trap, fix. A visiting manager reads it and asks, '
             '“But who did this? Who nearly sent it?” — wanting '
             'someone to speak to.',
             'Grace knows that answering that question, even '
             'once, can empty the book for a year.'],
  who=['Grace Mensah'],
  facts=['The note names a trap, not a person.',
         'The manager wants the person.',
         'Naming the catcher punishes the brave thing of '
         'reporting.',
         'An emptied book is a shop full of quiet traps.'],
  question='How does Grace protect the no-blame rule without '
           'going against the manager?',
  questions=['Why does “who” empty the book?',
             'What does Grace offer instead of a name?',
             'How does she make the manager an friend of the '
             'book?'],
  words=['no blame', 'the trap', 'the note', 'to report', 'the '
         'fix'],
  language=[('Holding the line', ['The person caught it and '
                                  'reported it — that is who we '
                                  'want more of, not less.',
                                  'If we name them, the next '
                                  'ten near misses are never '
                                  'written.']),
            ('Redirecting', ['What you want is the trap, and it '
                             'is right here: two look-alikes, '
                             'one shelf.',
                             'Speak to the shelf. We are fixing '
                             'it Friday.'])],
  how='In threes. Five minutes. Run the exchange once, with one '
      'person as the manager who keeps asking.',
  point='You can refuse to name the catcher without refusing '
        'the manager — hand them the trap instead, which is '
        'what they actually need.',
  ask='Say the sentence that turns “who did it?” into “what '
      'caused it?” at a manager’s speed.',
  note='The manager is not unkind; they are used to a world '
       'where problems have people to blame. Teach them that traps '
       'have fixes instead.',
  icons=['person', 'cross', 'shelfunit', 'speech']),
 dict(tier='C', title='The near miss that keeps coming back',
  situation=['The same near miss appears in the book three '
             'times in a month: a sound-alike medicine, '
             'misheard on the phone. Each time it was caught, '
             'written, and “fixed” with “be more careful on the '
             'phone”.',
             'Tarek notices that the fix has not worked — '
             'because it was never a real fix.'],
  who=['Tarek Aziz'],
  facts=['Three near misses, same cause, in one month.',
         'Each “fix” was “be more careful”.',
         '“Be more careful” is not a system fix.',
         'A repeating near miss is a fix that failed.'],
  question='What does Tarek suggest that actually closes the '
           'trap?',
  questions=['Why did “be more careful” fail three times?',
             'What is a real fix for a sound-alike on the '
             'phone?',
             'How does the repeating line in the book help him '
             'make the case?'],
  words=['the sound-alike', 'the fix', 'the trap', 'to prevent',
         'the pattern'],
  language=[('Naming the failed fix', ['Three times, same cause, '
                                       'same “be more careful”. '
                                       'That is not a fix.',
                                       'A fix you have to repeat '
                                       'every day is a wish, not '
                                       'a wall.']),
            ('A real fix', ['Read the name back, letter by '
                            'letter, on every phone order.',
                            'Or take the order in writing, not '
                            'by ear. Close the trap, do not '
                            'guard it.'])],
  how='In threes. Five minutes. Write the real fix as one rule '
      'the team starts Monday.',
  point='You can tell a real fix from a wish: a real fix works '
        'when nobody is trying; a wish needs everybody trying, '
        'forever.',
  ask='Say the difference between “be more careful” and '
      '“read the name back” — and which one is a wall.',
  note='Three of the same lines in the book are not three near '
       'misses. They are one trap, reported three times, and '
       'never closed.',
  icons=['phone', 'superimposed', 'tick', 'shelfunit']),
],

end_fig_title='THE NEAR MISS, IN ONE PICTURE',
end_fig_steps=['The background: what you were doing — I was '
               'checking.',
               'The catch: the moment you noticed — I saw the '
               'names.',
               'What nearly happened: the wrong box, almost out '
               'the door.',
               'The trap: the thing that made it easy — two '
               'look-alikes, one shelf.',
               'The note: no blame, written in the window while '
               'the lesson is cheap.',
               'The fix: the trap removed by Friday, so the next '
               'person is safe.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'write the trap, not the person.',
end_fig_cap='The whole of Unit 9 on one page.',

p1_recap=['You have met the five steps of a near miss, and the '
          'idea under them: a near miss is a free lesson.',
          'You have met the rule that makes the book fill up: no '
          'blame.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['cross', 'tick', 'pen', 'shelfunit'],
p2_recap=['Eight terms you can now use: the near miss, the '
          'catch, the mix-up, the note, to catch, to notice, to '
          'prevent, to report.',
          'Ten sentences that tell a near miss and turn it into '
          'a note.',
          'One rule to keep: write the trap, not the person.'],
p2_ask='Which three of the eight terms would you need to write '
       'one near-miss line?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p3_icons=['cross', 'flash', 'pen', 'tick'],
p4_recap=['The past continuous is the background — was checking. '
          'The past simple is the catch — I noticed.',
          'When joins them; nearly and almost carry the thing '
          'that did not happen.'],
p4_ask='Tell one real near miss from your week with was + -ing '
       'and the past simple.',
p10_recap=['You can tell a near miss with the two pasts, turn '
           'blame into a trap, and write a note that fixes a '
           'shelf.',
           'You can write the near-miss line, the shelf note, '
           'and the Friday line.',
           'Unit 10 gathers the whole week — complaints, near '
           'misses, fixes — into one page.'],
p10_ask='Tell a near miss to the person next to you, from '
        'memory, ending with the Friday fix.',
)

for _i, _pt in enumerate([
    'You now know the five steps told live — and that the trap, '
    'not the person, is what the shop sets and the note names.',
    'You now know why a full near-miss book is a good sign, and '
    'why every line ends with a fix.',
    'You now know what a note is worth: one old near miss, '
    'finally read, built the shelf rule that protects you '
    'today.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What was the trap, and who was to blame?'
U['listening'][1]['ask'] = 'Why is a full book good, and what '\
                           'must every line end with?'
U['listening'][2]['ask'] = 'Why did the box go out a month '\
                           'later, and who made the second '\
                           'catch?'

for _i, _pt in enumerate([
    'You can tell a whole near miss in five steps, the two '
    'pasts doing their jobs.',
    'You can turn a colleague’s blame into a trap, and point '
    'them at the fix.',
    'You can take a told near miss and write the five-part '
    'line, with a trap and a fix.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A near miss is a real mistake caught in time — a free '
    'lesson with a short life.',
    'One near miss written two ways: name the person and fix '
    'nothing, or name the trap and build a fix.',
    'No-blame is not just about being kind — it is the '
    'only way to keep traps seen long enough to fix '
    'them.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A near-miss line uses the two pasts and names a trap, '
    'never a person.',
    'A shelf note holds the fix in place when the near miss is '
    'forgotten.',
    'A Friday line carries the fix and the when, not just the '
    'story.']):
    U['writing'][_i]['point'] = _pt
