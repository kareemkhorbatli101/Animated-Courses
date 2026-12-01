# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='A2.1',
allow=['allergy', 'allergies', 'evidence', 'bare'],
title='The Three Questions at the Counter',
strap='CEFR A2.1  ·  Grammar: questions with do, does and have — do '
      'you take…? have you had…?  ·  Three small questions, asked for '
      'the pharmacist, every time',
threads={'domain': ['the pharmacist', 'the allergy', 'the note'],
         'function': ['asking the three questions', 'listening to the '
                      'whole answer', 'bringing the pharmacist in']},
can_do=['ask the three counter questions with do, does and have',
        'listen to the whole answer before writing anything',
        'note down answers in the person’s own words',
        'bring the pharmacist in with one warm sentence',
        'never turn an answer into advice at the counter'],
recycles='Unit 2’s polite asking and Unit 3’s honest reading. The '
         'same care now turns to the person’s answers.',
prepares='Unit 5, where the medicine is handed over and the person '
         'says the plan back to you.',

warm=['Somebody buys a simple medicine from a shelf. What could the '
      'counter usefully ask before the money moves?',
      'Who should hear the answers to health questions — the person '
      'who asks them, or somebody else?',
      'Why might a person give a short answer to a big question? '
      'What helps them say more?'],
warm_fig=F.mini_table('THE THREE QUESTIONS, AND WHY',
    ['Question', 'What the answer tells the pharmacist'],
    [['Have you had it before?', 'whether this is old ground or '
      'new'],
     ['Do you take any other medicines?', 'what else is in the '
      'picture'],
     ['Do you have any allergies?', 'what must be kept away from '
      'this person'],
     ['— and every answer goes', 'to the pharmacist, in the '
      'person’s own words'],
     ['— and no answer becomes', 'advice from the counter']],
    highlight=[3]),
warm_fig_cap='Three questions, one destination. The counter asks and '
             'carries; the pharmacist weighs and decides.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE THREE QUESTIONS',
    [('the pharmacist','person'),('the allergy','cross'),
     ('the note','pen'),('to listen','book'),
     ('to bring in','door')], cols=5,
    note='Five words. You will run the whole three-question habit '
         'with them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the three counter questions and where every '
             'answer goes: to the pharmacist, never into advice.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back to this page whenever a '
              'task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 4',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the pharmacist', pos='noun', thread='domain',
      definition='the person in the building who weighs answers and '
                 'decides',
      example='The pharmacist decides; the counter asks and '
              'carries.',
      collocation='bring the pharmacist in  ·  ask the pharmacist', recycle=[5, 7]),
 dict(term='the allergy', pos='noun', thread='domain',
      definition='a thing this person’s body must be kept away from',
      example='An allergy answer goes straight to the pharmacist.',
      collocation='a known allergy  ·  any allergies?', recycle=[5, 9]),
 dict(term='the answer', pos='noun', thread='domain',
      definition='what the person says back, whole and in their own '
                 'words',
      example='The answer belongs to the pharmacist, not to the '
              'counter.',
      collocation='the whole answer  ·  note the answer', recycle=[6, 8]),
 dict(term='the note', pos='noun', thread='domain',
      definition='the person’s answers, written short and true',
      example='The note carries the answers across the room.',
      collocation='a counter note  ·  in their own words', recycle=[6, 8]),
 dict(term='to ask about', pos='verb', thread='function',
      definition='to put one of the three questions, warmly',
      example='Ask about other medicines the same way every time.',
      collocation='ask about allergies  ·  asked about it first', recycle=[5, 10]),
 dict(term='to listen', pos='verb', thread='function',
      definition='to hear the whole answer before doing anything',
      example='Listen to the end; the last words often matter '
              'most.',
      collocation='listen to the whole answer  ·  listened first', recycle=[6, 9]),
 dict(term='to tell', pos='verb', thread='function',
      definition='to give the answers onward, exactly as they were '
                 'said',
      example='Tell the pharmacist what was said, not what you '
              'think.',
      collocation='tell the pharmacist  ·  told in their words', recycle=[7, 10]),
 dict(term='to bring in', pos='verb', thread='function',
      definition='to invite the pharmacist to the counter, warmly',
      example='Bring the pharmacist in before any advice is '
              'needed.',
      collocation='bring her in now  ·  brought in early', recycle=[7, 9]),
],
set_note='Eight terms. Say each one out loud twice before you go '
         'on.',
receptive=[
 dict(term='the three questions', definition='had it before? other '
      'medicines? any allergies?',
      example='The three questions are asked in the same order '
              'every time.'),
 dict(term='the shelf medicine', definition='a medicine sold without '
      'a prescription',
      example='Even a shelf medicine gets the three questions.'),
 dict(term='in their own words', definition='exactly as the person '
      'said it, not improved',
      example='Write the answer in their own words, even when it is '
              'long.'),
 dict(term='the whole answer', definition='everything the person '
      'says, to the end',
      example='The whole answer includes the quiet part at the '
              'end.'),
 dict(term='the counter decision', definition='the decision the '
      'counter never makes',
      example='There is no counter decision about medicines — only '
              'the pharmacist’s.'),
 dict(term='every time', definition='for everyone, on every visit, '
      'without choosing',
      example='The questions are for every time, not for '
              'strangers.'),
 dict(term='the short answer', definition='the quick reply that may '
      'hide a longer one',
      example='A short answer is an invitation to listen, not to '
              'move on.'),
 dict(term='warmly', definition='with a kind voice and real '
      'attention',
      example='Asked warmly, a big question gets a true answer.'),
 dict(term='the regular', definition='a person the counter knows '
      'well',
      example='A regular gets the three questions too — that is the '
              'habit.'),
 dict(term='the counter’s job', definition='ask, listen, note, '
      'tell, bring in',
      example='Five verbs are the counter’s whole job here.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They ask the three questions and carry '
               'the answers to the right person.',
phrases=[
 ('Asking the three',
  ['Have you had this one before?',
   'Do you take any other medicines — anything at all?']),
 ('Asking the third',
  ['Do you have any allergies?',
   'And does the doctor know about this one?']),
 ('Listening and noting',
  ['Thank you — let me note that in your own words.',
   'Anything else, even something small?']),
 ('Bringing the pharmacist in',
  ['One moment, please — our pharmacist will want to hear '
   'this.',
   'This is a good question for her, not for me.']),
],
phrase_note='Do and does open the habit questions; have you had opens '
            'the history question. And the counter’s last line is '
            'always a door: the pharmacist comes in, warmly, '
            'early.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the three-questions table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the pharmacist', 'the person who weighs answers and '
          'decides'),
         ('the allergy', 'a thing this body must be kept away '
          'from'),
         ('the note', 'the answers, written short and true'),
         ('to listen', 'to hear the whole answer first'),
         ('to tell', 'to give the answers onward, as said'),
         ('to bring in', 'to invite the pharmacist to the '
          'counter')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The pharmacist decides; the counter asks and '
              'carries.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ decides; the counter asks and '
              'carries.', 'pharmacist'),
             ('An ____________ answer goes straight to the '
              'pharmacist.', 'allergy'),
             ('The ____________ belongs to the pharmacist, not to '
              'the counter.', 'answer'),
             ('The ____________ carries the answers across the '
              'room.', 'note'),
             ('____________ other medicines the same way every '
              'time.', 'Ask about'),
             ('____________ to the end; the last words often '
              'matter most.', 'Listen'),
             ('____________ the pharmacist what was said, not what '
              'you think.', 'Tell'),
             ('____________ the pharmacist ____________ before any '
              'advice is needed.', 'Bring … in')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one '
             'that does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the pharmacist / the allergy / the note / to listen  '
              '—  to listen is a verb, the others are nouns',
      bank=['a person', 'a thing on paper', 'something the counter '
            'does', 'an answer'],
      bank_head='The four groups these words fall into',
      pics=['person', 'pen', 'book', 'speech'],
      pairs=[('the pharmacist / the allergy / the note / to '
              'listen', 'to listen'),
             ('to ask about / to listen / to tell / the '
              'answer', 'the answer'),
             ('the whole answer / the short answer / in their own '
              'words / the pharmacist', 'the pharmacist'),
             ('the regular / the pharmacist / the person / the '
              'note', 'the note'),
             ('warmly / every time / to bring in / in their own '
              'words', 'to bring in')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='bring the pharmacist in',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('bring the pharmacist ____________', 'in'),
             ('any ____________?', 'allergies'),
             ('the ____________ answer', 'whole'),
             ('in their own ____________', 'words'),
             ('ask ____________ other medicines', 'about'),
             ('____________ the pharmacist what was said', 'tell')]),
 dict(kind='short', rubric='Say these out loud to your partner. '
                           'Then write them.',
      example='Ask the first question.  (Have you had this one '
              'before?)',
      how='Use the sentences from the preview page. Then ask your '
          'partner the three questions, in your own words, in '
          'order.',
      pairs=[('Ask the first question.',
              'Have you had this one before?'),
             ('Ask the second question.',
              'Do you take any other medicines — anything at '
              'all?'),
             ('Ask the third question.',
              'Do you have any allergies?'),
             ('Invite more.',
              'Anything else, even something small?'),
             ('Note it.',
              'Thank you — let me note that in your own words.'),
             ('Bring the pharmacist in.',
              'One moment, please — our pharmacist will want to '
              'hear this.')]),
],

g_point='questions with do, does and have: do you take…? have you '
        'had…?',
g_source='the asking sentences on the preview page',
g_rule=['Do opens a question about you or they: do you take any '
        'other medicines?',
        'Does opens a question about he, she or it: does the doctor '
        'know?',
        'Have you had asks about before now: have you had this one '
        'before?',
        'The verb after do and does is bare: do you take, not do '
        'you takes.',
        'Short answers keep the opener: yes, I do; no, she does '
        'not; yes, I have.'],
g_mnemonic_title='FOUR SHAPES OF THE COUNTER QUESTION',
g_mnemonic=[('do you …?', 'a habit, asked about you',
             'Do you take any other medicines?', 'book'),
            ('does she …?', 'a habit, asked about another',
             'Does the doctor know about this one?', 'person'),
            ('have you had …?', 'before now, up to today',
             'Have you had this one before?', 'clock'),
            ('yes, I do / no, I have not', 'the short answer',
             'Yes, I do — two things, actually.', 'tick')],
g_mnemonic_cap='Two habit openers, one history opener, and the short '
               'answers that keep their shape.',
g_mnemonic_note='If you only learn one thing, learn the bare verb: do '
                'you take, does she know — never do you takes.',
g_fig=('TWO WAYS TO ASK THE THREE', 'THE CHECKLIST VOICE',
       ['Other medicines?', 'Allergies?', 'Had it before?',
        'Next, please.'],
       'THE LISTENING VOICE',
       ['Do you take any other medicines — anything at all?',
        'Do you have any allergies?',
        'Have you had this one before?',
        'Anything else, even something small?'],
       'answers shrink to yes and no', 'answers open up and get '
       'true'),
g_fig_cap='The same three questions, asked two ways. Only one way '
          'gets the whole answer.',
g_tasks=[
 dict(kind='gap', rubric='Write do, does, or have.',
      example='____________ you take any other medicines?  →  Do',
      pairs=[('____________ you take any other medicines?', 'Do'),
             ('____________ you had this one before?', 'Have'),
             ('____________ the doctor know about this one?', 'Does'),
             ('____________ you have any allergies?', 'Do'),
             ('____________ she take it every day?', 'Does'),
             ('____________ you had it as a child?', 'Have')]),
 dict(kind='short', rubric='Rewrite the checklist question as a '
                           'listening question.',
      example='Other medicines?  →  Do you take any other medicines '
              '— anything at all?',
      pairs=[('Other medicines?',
              'Do you take any other medicines — anything at '
              'all?'),
             ('Allergies?',
              'Do you have any allergies?'),
             ('Had it before?',
              'Have you had this one before?'),
             ('Doctor knows?',
              'Does the doctor know about this one?'),
             ('Anything else?',
              'Anything else, even something small?'),
             ('Sure?',
              'Take a moment — anything at all, even from long '
              'ago?')]),
 dict(kind='short', rubric='Answer from the three-questions table at '
                           'the start of this unit.',
      example='What does the first question tell the pharmacist?  '
              '(whether this is old ground or new)',
      pairs=[('What does the first question tell the pharmacist?',
              'whether this is old ground or new'),
             ('What does the second question tell her?',
              'what else is in the picture'),
             ('What does the third question tell her?',
              'what must be kept away from this person'),
             ('Where does every answer go?',
              'to the pharmacist, in the person’s own words'),
             ('What does no answer ever become?',
              'advice from the counter'),
             ('Who weighs and decides?',
              'the pharmacist')]),
 dict(kind='gap', rubric='Find what is wrong in each line and write '
                         'the right word.',
      example='Do you takes any other medicines?  →  take',
      pairs=[('Do you takes any other medicines?', 'take'),
             ('Does you have any allergies?', 'Do'),
             ('Have you have it before?', 'had'),
             ('Yes, I does.', 'do'),
             ('The counter decides; the pharmacist asks.', 'asks; '
              'the pharmacist decides'),
             ('Tell the pharmacist what you think was said.', 'what '
              'was said')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you listen, '
             'then the task after. The transcripts are at the back '
             'of this book, but do not read them first.',
listening=[
 dict(title='The three questions, asked whole', genre='counter '
            'exchange',
      what='Rosa asking Mr Novak the three questions about a '
           'shelf medicine, and bringing the pharmacist in',
      speakers=['Rosa Almeida', 'Mr Novak'],
      conv_lines=[('L', 'Have you had this one before?'),
                  ('R', 'Never. It is for my shoulder.'),
                  ('L', 'Do you take any other medicines?'),
                  ('R', 'Two, every morning.'),
                  ('L', 'Thank you. One moment, please.'),
                  ('R', 'You are getting the pharmacist? '
                        'Good.')],
      conv_note='Six turns: two questions, one true answer, and '
                'the door opening.',
      conv_cap='A shelf medicine, three questions, and a '
               'pharmacist brought in early.',
      fig=F.step_sequence('THE HABIT, MOVE BY MOVE',
            ['Question one: have you had it before?',
             'Question two: do you take any other medicines?',
             'Question three: do you have any allergies?',
             'The note: answers in their own words.',
             'The door: the pharmacist, brought in warmly.'],
            note='Five moves. Listen for which answer opens the '
                 'door.'),
      fig_cap='The shape of the habit, before you hear it.',
      script=[('Mr Novak', 'Just this one, please. For my '
               'shoulder.'),
              ('Rosa', 'Of course. Three quick questions '
               'first.'),
              ('Rosa', 'Have you had this one before?'),
              ('Mr Novak', 'Never. My neighbour said it is '
               'good.'),
              ('Rosa', 'Thank you. Do you take any other '
               'medicines?'),
              ('Mr Novak', 'Two, every morning. For my '
               'heart.'),
              ('Rosa', 'Two every morning — I will note that '
               'down.'),
              ('Rosa', 'And do you have any allergies?'),
              ('Mr Novak', 'Not that I know of.'),
              ('Rosa', 'Nothing from plasters, or creams, or foods?'),
              ('Mr Novak', 'Nothing. My skin never minds anything.'),
              ('Rosa', 'Thank you. One moment, please.'),
              ('Mr Novak', 'Is something wrong?'),
              ('Rosa', 'Nothing is wrong. New medicine, two '
               'others in the picture.'),
              ('Rosa', 'Our pharmacist will want to say '
               'hello. She is just here.'),
              ('Mr Novak', 'That is good service, actually.'),
              ('Rosa', 'She is quick, too. Half a minute, most days.'),
              ('Mr Novak', 'Then the wait is fine with me.'),
              ('Rosa', 'Thank you. It is the safest minute we sell.'),
              ('Rosa', 'It is the habit. Every new one, the '
               'same three questions.'),
              ('Mr Novak', 'And the questions go to her?'),
              ('Rosa', 'In your own words. “Two every '
               'morning, for my heart.”'),
              ('Mr Novak', 'Word for word, then.'),
              ('Mr Novak', 'My neighbour never mentioned questions.'),
              ('Rosa', 'Different shop, maybe. Here it is every new one.'),
              ('Rosa', 'Word for word. That is the whole job.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose where the answers '
                 'go.',
          how='Use the habit figure. Decide, then listen.',
          example='The answers go to   a) the till   b) the '
                  'pharmacist   c) nobody.   Answer: b',
          bank=['question one', 'question two', 'question '
                'three', 'the door'],
          bank_head='The moves of the habit',
          pics=['clock', 'pill', 'cross', 'door'],
          pairs=[('Mr Novak’s medicine is   a) a prescription   '
                  'b) from the shelf   c) for a child', 'b'),
                 ('He has had it   a) never   b) once   c) for '
                  'years', 'a'),
                 ('He takes   a) nothing else   b) two other '
                  'medicines   c) one other', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Of course. Three quick questions first.',
               pairs=[('Never. My ____________ said it is '
                       'good.', 'neighbour'),
                      ('Two, every morning. For my '
                       '____________.', 'heart'),
                      ('Two every morning — I will note that '
                       '____________.', 'down'),
                      ('New medicine, two others in the '
                       '____________.', 'picture'),
                      ('It is the ____________.', 'habit'),
                      ('Word for ____________.', 'word')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why does Rosa bring the pharmacist in?  '
                       '(a new medicine, with two others in the '
                       'picture)',
               pairs=[('Why does Rosa bring the pharmacist '
                       'in?',
                       'a new medicine, with two other '
                       'medicines in the picture'),
                      ('What does Rosa note down?',
                       'the answers, in Mr Novak’s own words'),
                      ('What does she say when he worries?',
                       'nothing is wrong — the pharmacist will '
                       'want to say hello'),
                      ('How do the answers travel?',
                       'word for word, to the pharmacist'),
                      ('What is “the whole job” at the '
                       'counter?',
                       'ask, listen, note, tell — and bring '
                       'her in')])),
 dict(title='Why three, and why everyone', genre='colleague '
            'coaching',
      what='Petra explaining to Rosa what each question is for, '
           'and why the counter never weighs the answers',
      speakers=['Petra Horakova', 'Rosa Almeida'],
      conv_lines=[('L', 'Each question opens one drawer for '
                        'the pharmacist.'),
                  ('R', 'Before, other medicines, '
                        'allergies.'),
                  ('L', 'And the counter never looks inside '
                        'the drawers.'),
                  ('R', 'We just carry them to her desk.'),
                  ('L', 'Whole, and in the person’s own '
                        'words.'),
                  ('R', 'Ask, listen, note, tell, bring '
                        'in.')],
      conv_cap='Three drawers, carried whole to the one person '
               'who may open them.',
      fig=F.mini_table('WHAT EACH QUESTION IS FOR',
            ['The question', 'The drawer it opens'],
            [['had it before?', 'the person’s history with this '
              'medicine'],
             ['other medicines?', 'the rest of the picture'],
             ['any allergies?', 'the things to keep away'],
             ['the counter’s part', 'open nothing — carry '
              'everything'],
             ['the pharmacist’s part', 'weigh it all, and '
              'decide']],
            highlight=[3]),
      fig_cap='Three drawers, two jobs. The counter carries; the '
              'pharmacist weighs.',
      script=[('Rosa', 'Why these three questions? Why not '
               'five, or one?'),
              ('Petra', 'Each one opens a drawer the '
               'pharmacist needs.'),
              ('Petra', 'Had it before — the person’s history '
               'with it.'),
              ('Rosa', 'Other medicines — the rest of the '
               'picture.'),
              ('Petra', 'And allergies — the things to keep '
               'away.'),
              ('Rosa', 'And we ask them for every new '
               'medicine. Even the small ones.'),
              ('Petra', 'Even the small ones. Shelf medicines are still medicines.'),
              ('Rosa', 'Nobody taught me that before.'),
              ('Petra', 'Most shops never learn it.'),
              ('Rosa', 'What do I do with the answers?'),
              ('Petra', 'Nothing. That is the hard part.'),
              ('Petra', 'You do not weigh them. You carry '
               'them.'),
              ('Rosa', 'Whole, and in their own words.'),
              ('Petra', 'Word for word. “Two every morning, '
               'for my heart” — exactly that.'),
              ('Rosa', 'Not “he takes heart tablets”?'),
              ('Petra', 'No. Your words are one step away '
               'from the person.'),
              ('Petra', 'Her decision should stand on their '
               'words, not yours.'),
              ('Rosa', 'And if an answer sounds important to '
               'me?'),
              ('Petra', 'Then the door opens sooner. That is '
               'all it changes.'),
              ('Rosa', 'The counter never decides what '
               'matters.'),
              ('Petra', 'It decides one thing: when to bring her in.'),
              ('Petra', 'And the answer is early.'),
              ('Rosa', 'Ask, listen, note, tell, bring in.'),
              ('Petra', 'Five verbs. Write them over the '
               'counter.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the counter’s part.',
          how='Use the drawers table. Decide, then listen.',
          example='The counter   a) weighs the answers   b) carries '
                  'the answers   c) hides the answers.   Answer: b',
          bank=['the history', 'the picture', 'the things to '
                'keep away', 'the decision'],
          bank_head='The three drawers and the one desk',
          pics=['clock', 'pill', 'cross', 'person'],
          pairs=[('The questions are for   a) strangers only   b) '
                  'every new medicine   c) big medicines '
                  'only', 'b'),
                 ('The answers travel   a) in your words   b) in '
                  'their words   c) from memory', 'b'),
                 ('An important-sounding answer changes   a) the '
                  'advice   b) when the door opens   c) '
                  'nothing', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Each one opens a drawer the pharmacist '
                       'needs.',
               pairs=[('Shelf medicines are still '
                       '____________.', 'medicines'),
                      ('You do not weigh them. You '
                       '____________ them.', 'carry'),
                      ('Your words are one step away from the '
                       '____________.', 'person'),
                      ('Her decision should stand on their '
                       '____________, not yours.', 'words'),
                      ('Then the door opens '
                       '____________.', 'sooner'),
                      ('Five ____________.', 'verbs')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does each question open?  (a drawer '
                       'the pharmacist needs)',
               pairs=[('What does each question open?',
                       'a drawer the pharmacist needs'),
                      ('Why answers in their own words?',
                       'your words are one step away from the '
                       'person'),
                      ('What is the hard part of the counter’s '
                       'job?',
                       'doing nothing with the answers except '
                       'carrying them'),
                      ('What does the counter decide?',
                       'only when to bring the pharmacist in — '
                       'and the answer is early'),
                      ('What are the five verbs?',
                       'ask, listen, note, tell, bring in')])),
 dict(title='The quiet second answer', genre='told experience',
      what='Grace telling the story of a short answer, a pause, '
           'and the question that waited for it',
      speakers=['Grace Mensah', 'Samir Haddad'],
      conv_lines=[('L', 'He said “nothing else” — and then he '
                        'paused.'),
                  ('R', 'And you waited.'),
                  ('L', 'I said: anything at all, even '
                        'something small?'),
                  ('R', 'And the pause answered.'),
                  ('L', '“Well — only the ones from the other '
                        'pharmacy.”'),
                  ('R', 'The whole picture, in the second '
                        'answer.')],
      conv_cap='A short answer, a kind pause, and the second '
               'answer that mattered.',
      fig=F.contrast('TWO WAYS TO HEAR “NOTHING ELSE”',
            'MOVING ON', ['“Nothing else.” — Fine.',
                          'The question is ticked.',
                          'The second answer stays inside.',
                          'The picture reaches the pharmacist '
                          'half-drawn.'],
            'WAITING ONE BREATH', ['“Nothing else.” — a small '
                                   'pause.',
                                   '“Anything at all, even '
                                   'something small?”',
                                   '“Well — only the ones '
                                   'from the other '
                                   'pharmacy.”',
                                   'The picture reaches her '
                                   'whole.'],
            'the tick ends the question', 'the pause finishes '
            'it'),
      fig_cap='The same question, finished two ways. The second '
              'way costs one breath.',
      script=[('Samir', 'Tell Rosa about the quiet second '
               'answer. The one from the spring.'),
              ('Grace', 'A gentleman, new medicine, the three '
               'questions.'),
              ('Grace', 'Had it before? No. Allergies? '
               'None.'),
              ('Samir', 'And other medicines?'),
              ('Grace', '“Nothing else.” Quick, like closing '
               'a door.'),
              ('Samir', 'But you heard something.'),
              ('Grace', 'A pause. The smallest one. So I did '
               'not move on.'),
              ('Grace', 'I said: anything at all, even '
               'something small?'),
              ('Samir', 'And he thought about it.'),
              ('Grace', 'He said: well — only the ones from '
               'the other pharmacy.'),
              ('Samir', 'Only. My favourite word.'),
              ('Grace', 'Three medicines, from a pharmacy in '
               'his old town.'),
              ('Samir', 'Which our pharmacist knew nothing '
               'about.'),
              ('Grace', 'Nobody here did. They were not in '
               'any drawer of ours.'),
              ('Samir', 'So what did you do with it?'),
              ('Grace', 'Noted it in his words. Brought her in. Told her exactly.'),
              ('Samir', 'And the man? Was he cross about the extra minute?'),
              ('Grace', 'He was pleased. Somebody had finally asked properly.'),
              ('Samir', 'And she took it from there.'),
              ('Grace', 'That part is her part. Mine ended '
               'at the telling.'),
              ('Samir', 'What would moving on have cost?'),
              ('Grace', 'The picture. She would have decided '
               'on half of it.'),
              ('Samir', 'One breath of waiting.'),
              ('Grace', 'The cheapest thing I did all '
               'year.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the pause did.',
          how='Look at the two-ways figure. Decide, then listen.',
          example='The pause   a) wasted time   b) finished the '
                  'question   c) upset the man.   Answer: b',
          bank=['the short answer', 'the pause', 'the second '
                'answer', 'the telling'],
          bank_head='The four pieces of the story',
          pics=['speech', 'clock', 'book', 'send'],
          pairs=[('The man’s first answer was   a) a long list   '
                  'b) “nothing else”   c) silence', 'b'),
                 ('The extra medicines came from   a) a cupboard '
                  '  b) another pharmacy   c) a neighbour', 'b'),
                 ('Grace’s part ended at   a) the advice   b) '
                  'the telling   c) the till', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='A gentleman, new medicine, the three '
                       'questions.',
               pairs=[('Quick, like closing a '
                       '____________.', 'door'),
                      ('A pause. The ____________ one.', 'smallest'),
                      ('Only. My favourite ____________.', 'word'),
                      ('They were not in any ____________ of '
                       'ours.', 'drawer'),
                      ('That part is her part. Mine ended at '
                       'the ____________.', 'telling'),
                      ('The ____________ thing I did all '
                       'year.', 'cheapest')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What came after “nothing else”?  (the '
                       'smallest pause)',
               pairs=[('What came after “nothing else”?',
                       'the smallest pause'),
                      ('What question finished the pause?',
                       'anything at all, even something '
                       'small?'),
                      ('What did the second answer hold?',
                       'three medicines from another '
                       'pharmacy'),
                      ('Where did Grace’s part end?',
                       'at the telling — the rest was the '
                       'pharmacist’s'),
                      ('What would moving on have cost?',
                       'the whole picture — a decision made on '
                       'half of it')])),
],

speaking=[
 dict(title='The three questions, run whole', genre='scripted '
            'model',
      rubric='Ask the three questions, note one answer, and bring '
             'the pharmacist in.',
      how='Work in pairs. Read the model twice. Then close the '
          'book and run the habit on your partner’s card in your '
          'own words.',
      model=[('You', 'Three quick questions first.'),
             ('You', 'Have you had this one before?'),
             ('Person', 'Never.'),
             ('You', 'Do you take any other medicines?'),
             ('Person', 'Two, every morning.'),
             ('You', 'Thank you — one moment, please. Our '
              'pharmacist will want to hear this.')],
      conv=['Rosa Almeida', 'Mr Novak'],
      conv_lines=[('L', 'Do you take any other medicines?'),
                  ('R', 'Two, every morning.'),
                  ('L', 'Two every morning — noted in your '
                        'words.'),
                  ('R', 'And now the pharmacist?')],
      frame=[['Change this', 'To this'],
             ['never', 'your card’s first answer'],
             ['two, every morning', 'your card’s second answer'],
             ['the shoulder medicine', 'your card’s medicine'],
             ['one moment, please', 'your own door line']],
      fig=F.phrase_box('THE HABIT, IN FIVE LINES', [
          ('Open', ['Three quick questions first.']),
          ('History', ['Have you had this one before?']),
          ('Picture', ['Do you take any other medicines?']),
          ('Keep-away', ['Do you have any allergies?']),
          ('Door', ['One moment, please — our pharmacist will '
                    'want to hear this.'])]),
      fig_cap='The whole habit in five spoken lines, ending at the '
              'door.',
      checklist=['the three questions came in order',
                 'do, does and have opened them correctly',
                 'one answer was noted in the person’s words',
                 'the door line was warm, not worrying']),
 dict(title='The checklist voice, warmed up', genre='register '
            'shift',
      rubric='A partner asks the three questions coldly, like a '
             'form. Ask the same three so the answers open up.',
      how='Your partner reads the checklist column from the '
          'grammar figure. You give the listening version, with '
          'the invitation line added. Then swap.',
      model=[('Partner', 'Other medicines?'),
             ('You', 'Do you take any other medicines — anything '
              'at all?'),
             ('Partner', 'Allergies?'),
             ('You', 'Do you have any allergies?'),
             ('Partner', 'Had it before?'),
             ('You', 'Have you had this one before — even long '
              'ago?')],
      frame=[['Change this', 'To this'],
             ['Other medicines?', 'do you take, with anything at '
              'all'],
             ['Allergies?', 'do you have, warmly'],
             ['Had it before?', 'have you had, with even long '
              'ago'],
             ['Next, please.', 'anything else, even something '
              'small?']],
      fig=F.contrast('THE SAME THREE, TWO VOICES',
            'THE FORM', ['Other medicines?', 'Allergies?',
                         'Had it before?'],
            'THE PERSON', ['Do you take any other medicines — '
                           'anything at all?',
                           'Do you have any allergies?',
                           'Have you had this one before — '
                           'even long ago?'],
            'answers shrink', 'answers open'),
      fig_cap='Grammar does half the warming; the added '
              'invitation does the rest.',
      checklist=['every cold question got a full opener',
                 'the bare verb stayed bare: do you take',
                 'one invitation line was added',
                 'the voice stayed warm at speed']),
 dict(title='Answers from the cards', genre='role-play with a '
            'task',
      rubric='Run the three questions on a card — and catch the '
             'short answer that hides a second one.',
      how='Student A plays the person from the card, with a pause '
          'built in; Student B asks, waits one breath, and '
          'invites the rest. Then swap.',
      model=[('You', 'Do you take any other medicines?'),
             ('Person', 'Nothing else.'),
             ('You', '(one breath) Anything at all, even '
              'something small?'),
             ('Person', 'Well — only my morning tablets.'),
             ('You', 'Thank you. “Only my morning tablets” — '
              'noted.'),
             ('You', 'One moment, please — our pharmacist will '
              'want to hear this.')],
      conv=['Grace Mensah', 'a visitor'],
      conv_lines=[('L', 'Anything at all, even something '
                        'small?'),
                  ('R', 'Well — only the ones from the other '
                        'pharmacy.'),
                  ('L', 'Thank you — in your words, exactly '
                        'that.'),
                  ('R', 'You write what I say? Good.')],
      cards=[dict(who='Person card 1', brief='New shelf medicine for a cold. First answer: “nothing else”. '
                  'After the invitation: “only my morning '
                  'tablets, two kinds”. The answers go onward in '
                  'these words.'),
             dict(who='Person card 2', brief='New medicine for '
                  'dry skin. First answer about allergies: “not '
                  'really”. After the invitation: “plasters make '
                  'my skin angry, if that counts”. It counts — '
                  'it goes to the pharmacist, as said.')],
      fig=F.step_sequence('WHEN THE ANSWER IS SHORT',
            ['Hear the short answer without ticking it.',
             'Wait one breath. Pauses carry second answers.',
             'Invite: anything at all, even something small?',
             'Note what comes, in their words — “if that '
             'counts” included.',
             'Let the pharmacist decide what counts.'],
            stop_points=[4],
            note='The marked step is the rule: the counter never '
                 'decides what counts. “If that counts” goes to '
                 'the pharmacist exactly as it was said.'),
      fig_cap='Five moves for a short answer. Deciding what '
              'counts is not one of them.',
      checklist=['the short answer was not ticked and passed',
                 'one breath of waiting happened',
                 'the invitation was warm and did not push',
                 'the second answer travelled word for word']),
],

reading=[
 dict(title='Why the counter asks but never gives advice',
      genre='textbook extract',
      fig=F.mini_table('TWO JOBS, CLEANLY CUT',
            ['The counter', 'The pharmacist'],
            [['asks the three questions', 'hears the answers, '
              'whole'],
             ['listens to the end', 'weighs them together'],
             ['notes the words as said', 'asks the deeper '
              'questions'],
             ['brings her in early', 'decides, and gives the advice'],
             ['never gives advice', 'answers for the decision']],
            highlight=[4]),
      fig_cap='Two jobs on one floor. The cut between them is the '
              'safest line in the building.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which job notes the words as said?',
                      'Who answers for the decision?']),
      text=[
       'Every day, at every counter, people ask the assistant '
       'for advice. Which one is better? Can I take this with '
       'my tablets?  The questions are natural, and the assistant often has an opinion. '
       'This reading is about why the opinion stays inside, '
       'and what the counter gives instead.',
       'Start with what the counter does give: the three '
       'questions, asked warmly, every time. Each question opens a drawer the '
       'pharmacist needs. None of the answers means anything '
       'at the counter — and that is not a weakness. The counter gathers; it does not judge. It carries the picture whole, word for word, to the one person trained to weigh it.',
       'Why so strict about the weighing? Because answers work together. One medicine is one fact; two medicines are '
       'three facts — each one, and the pair. The pharmacist '
       'has spent years learning what pairs mean. The counter '
       'has not, and a half-trained weighing is more dangerous '
       'than none, because it sounds like knowledge and '
       'travels like it too.',
       'The second rule follows from the first: answers move '
       'in the person’s own words. “Two every morning, for my '
       'heart” is evidence. “He takes heart tablets” is already an opinion about evidence. The counter '
       'that writes the words as said gives the pharmacist '
       'the ground floor of the truth.',
       'And the opinion the assistant keeps inside? It is not '
       'wasted. It has exactly one lawful use: timing. An '
       'answer that sounds important does not change what the '
       'counter says — it changes when the pharmacist is brought in: sooner. The door is the '
       'counter’s one decision, and the safe answer is always '
       'early.',
       'So the person who asked for advice gets something better. Three good questions, a listener, a true note, and the right expert, early. '
       'That is not less than advice. It is how advice is '
       'made safe.'],
      source=('Counter staff gather information using structured '
              'questions and refer to the pharmacist; advice on '
              'medicines is given by the pharmacist.',
              'Common pharmacy practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What do people ask the assistant for?  '
                       '(advice — which one is better?)',
               pairs=[('What do people ask the assistant '
                       'for?',
                       'advice — which is better, can I take '
                       'this'),
                      ('What does the counter do, if not judge?',
                       'it gathers — the whole picture, word for word'),
                      ('Why do answers need trained '
                       'weighing?',
                       'answers work together — two medicines are three facts'),
                      ('Why move answers in their own words?',
                       '“he takes heart tablets” is already an '
                       'opinion'),
                      ('What is the opinion’s one lawful use?',
                       'timing — the door opens sooner'),
                      ('What does the asker get instead of an '
                       'opinion?',
                       'three questions, a true note, and the '
                       'right expert, early')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why is half-trained weighing worse than '
                       'none?  (it sounds like knowledge and '
                       'travels like it)',
               pairs=[('Why is half-trained weighing worse '
                       'than none?',
                       'it sounds like knowledge and travels '
                       'like it'),
                      ('Why is the counter’s collecting not a '
                       'weakness?',
                       'the whole picture, carried word for '
                       'word, is what the expert needs'),
                      ('Why is the door the counter’s one '
                       'decision?',
                       'timing is the only thing an opinion '
                       'may change'),
                      ('Why is this better than quick '
                       'advice?',
                       'it is how advice is made safe')])),
 dict(title='One “nothing else”, two counters', genre='annotated '
            'scene',
      fig=F.contrast('THE SAME SHORT ANSWER, TWICE',
            'COUNTER ONE', ['“Nothing else.” — ticked.',
                            'The questions finish in twenty '
                            'seconds.',
                            'The picture travels half-drawn.',
                            'The pharmacist weighs half a '
                            'person.'],
            'COUNTER TWO', ['“Nothing else.” — one breath.',
                            '“Anything at all, even something '
                            'small?”',
                            '“Only the ones from the other '
                            'pharmacy.”',
                            'The pharmacist weighs the whole '
                            'person.'],
            'fast, and half', 'one breath slower, and whole'),
      fig_cap='The same words at two counters. One breath is the '
              'whole difference.',
      pre=dict(rubric='Look at the two counters. Find three '
                      'things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['what each counter does with the short '
                      'answer',
                      'what travels to each pharmacist',
                      'what the one breath costs and buys']),
      text=[
       'Here is one short answer — nothing else — heard at two '
       'counters. The person is the same, the medicines in his '
       'coat pocket are the same, and both assistants are '
       'kind. The difference is one breath, and what each '
       'counter believes a question is for.',
       'Counter one believes a question is a box. Ask it, '
       'hear something, tick it, move on. “Nothing else” fits the box perfectly; the queue moves. Notice what the tick does: it closes the question at the '
       'first answer, and first answers are famously short. '
       'People answer quickly to be helpful, and to save your time. And the medicines from the other pharmacy, old and ordinary and hardly counted, stay in the coat pocket.',
       'Counter two believes a question is a door, and that '
       'doors take a moment to walk through. The assistant '
       'hears “nothing else”, hears the small pause after '
       'it, and does not tick. One breath. Then the '
       'invitation, kind and small: anything at all, even '
       'something small? The word that comes back — well, or '
       'only, or actually — is the sound of the door '
       'opening. Only the ones from the other pharmacy.',
       'What happens next is Unit 4 in one line each. The '
       'answer is noted in his words. The pharmacist is brought in early, warmly. And the weighing happens at the right desk, on the whole picture instead of half of it.',
       'The cost of the breath is almost nothing: a second, maybe two, and being a little brave when moving on was easy. The price of the tick cannot be seen on the day it is paid — which is what '
       'makes it expensive. Counter one will never know what stayed in the pocket.',
       'So when a big question gets a small answer, wait one breath. Invite once. And '
       'let the only person trained for it decide what the '
       'second answer means.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does counter one believe a question '
                       'is?  (a box to tick)',
               pairs=[('What does counter one believe a '
                       'question is?',
                       'a box — ask, tick, move on'),
                      ('Why are first answers famously '
                       'short?',
                       'people answer quickly to be helpful '
                       'and save time'),
                      ('What does counter two believe a '
                       'question is?',
                       'a door that takes a moment to walk '
                       'through'),
                      ('What is the sound of the door '
                       'opening?',
                       'well, only, actually'),
                      ('What does the breath cost?',
                       'a second, and being a little brave'),
                      ('Why is the tick expensive?',
                       'its price is invisible on the day it '
                       'is paid')])},
      post=dict(kind='short', rubric='What is missing? Write what '
                                     'counter two does instead.',
               example='“Ticked, and moved on.”  (one breath, '
                       'then the invitation)',
               pairs=[('“Ticked, and moved on.”',
                       'one breath, then: anything at all, '
                       'even something small?'),
                      ('“The picture travels half-drawn.”',
                       'the second answer joins it, in his own '
                       'words'),
                      ('“The pharmacist weighs half a '
                       'person.”',
                       'she weighs the whole picture, at the '
                       'right desk'),
                      ('“Nobody knows what stayed in the '
                       'pocket.”',
                       'the coat-pocket medicines reach the '
                       'counter')])),
 dict(title='Asking big questions kindly', genre='explainer',
      fig=F.step_sequence('WHAT MAKES A BIG QUESTION EASY TO '
                          'ANSWER',
            ['Said the same to everyone: nobody feels picked '
             'out.',
             'Opened wide: anything at all beats a narrow '
             'list.',
             'Asked without hurry: the voice leaves room for '
             'thinking.',
             'Met without surprise: every answer is received '
             'the same way.',
             'Sent onward respectfully: your words will reach '
             'her exactly.'],
            note='Five habits that make true answers easy. None '
                 'of them is about the words alone.'),
      fig_cap='Big questions get true answers where answering is '
              'easy. The counter builds that easy feeling.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with how personal questions are '
                   'asked in shops and clinics in your own '
                   'country.',
               items=['When is it easy to answer a personal '
                      'question honestly?',
                      'What makes it hard, even when nobody is '
                      'unkind?']),
      text=[
       'The three questions are small to ask and big to '
       'answer. Have you had it before sounds like small '
       'talk; do you take any other medicines asks a person to open a cupboard of their days. This reading is about the '
       'gap between the asking and the answering — and how '
       'the counter closes it.',
       'The first tool is sameness. The questions are asked of everyone, the same way. Sameness is kindness here: when everybody is asked, nobody is singled out. The person with the long answer is protected, because the person before them was asked exactly the same way.',
       'The second tool is the wide-open door. Do you take any other medicines invites a list. Anything at all, even something small invites the things people do not count — the old, the ordinary, the ones from the other pharmacy. People are not hiding '
       'these. They are sorting, helpfully, and sorting '
       'wrongly. The wide door tells them: bring everything; the sorting is our job.',
       'The third tool is the unsurprised face. The moment '
       'an answer is met with a surprised face, the counter '
       'has taught the whole queue a lesson: interesting '
       'answers are expensive here. Every answer is received in the same boring way: thank you; noted; in your words. A boring welcome for every answer is what makes honest answering cheap.',
       'And the fourth tool is the promise of exactness. '
       'People find it easier to tell the truth when they trust '
       'what will happen to it. Your words will reach the '
       'pharmacist exactly — not a shorter version. The note in their own words is not just good evidence. It is also a reason to speak.',
       'None of these tools is grammar, and all of them need it: the same do-you shapes, every time. Grammar is the floor; the easy feeling is the room. Build both, and the big questions become three small doors a person walks through willingly.'],
      source=('Consistent, open, non-judgemental questioning '
              'improves the completeness of medication '
              'histories.',
              'Common practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the gap this reading is about?  '
                       '(between small asking and big '
                       'answering)',
               pairs=[('What is the gap this reading is '
                       'about?',
                       'between the small asking and the big '
                       'answering'),
                      ('Why is sameness kindness?',
                       'when everybody is asked, nobody is '
                       'singled out'),
                      ('What does the wide door invite?',
                       'the things people do not count — old, '
                       'ordinary, elsewhere'),
                      ('What does a surprised face teach the '
                       'queue?',
                       'that interesting answers are expensive '
                       'here'),
                      ('What is the promise of exactness?',
                       'your words will reach the pharmacist '
                       'exactly'),
                      ('What is grammar, in the last image?',
                       'the floor — and the ease is the '
                       'room')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the sameness-is-kindness idea in your own '
              'words.',
          example='People hide their old medicines on purpose.  —  '
                  'false: they sort helpfully, and sort wrongly',
          bank=['sameness', 'the wide door', 'the unsurprised '
                'face', 'exactness'],
          bank_head='The four tools of the reading',
          pics=['balance', 'door', 'person', 'pen'],
          pairs=[('Asking everyone the same way protects the long answer.', 'true'),
                 ('People hide their ordinary medicines on '
                  'purpose.',
                  'false — they sort helpfully, and sort '
                  'wrongly'),
                 ('Interesting answers should be met with '
                  'interest.',
                  'false — warm, boring reception keeps honesty '
                  'cheap'),
                 ('The exact note is also a reason to speak.',
                  'true'),
                 ('Grammar alone builds the ease.',
                  'false — grammar is the floor; the ease is '
                  'the room')])),
],

writing=[
 dict(title='The three-questions card', genre='script card',
      rubric='Write the five lines of the habit on a card for a '
             'new starter.',
      how='One line per move: open, history, picture, keep-away, '
          'door.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE '
            'LINES',
            [('Open', 'three quick questions first'),
             ('History', 'have you had this one before?'),
             ('Picture', 'do you take any other medicines — '
              'anything at all?'),
             ('Keep-away', 'do you have any allergies?'),
             ('Door', 'one moment, please — our pharmacist will '
              'want to hear this')],
            callouts=[(2, 'anything at all — the wide-open '
                       'door'),
                      (4, 'the door line is warm, and it comes '
                       'early')]),
      fig_cap='Five lines on one card. The wide-open door is the '
              'line new starters trim first — and must not.',
      model=['Three quick questions first.',
             'Have you had this one before?',
             'Do you take any other medicines — anything at '
             'all?',
             'Do you have any allergies?',
             'One moment, please — our pharmacist will want to '
             'hear this.'],
      scaffold=['The opener', 'The history question', 'The '
                'picture question, wide open', 'The keep-away '
                'question', 'The door line'],
      checklist=['do, does and have sat in the right openers',
                 'anything at all survived onto the card',
                 'the door line was warm and worried nobody',
                 'the card fits on one small page']),
 dict(title='The counter note', genre='note',
      rubric='Write the note that carries three answers to the '
             'pharmacist.',
      how='Three lines, each in the person’s own words, plus one '
          'line saying where the person is.',
      fig=F.contrast('TWO NOTES TO THE PHARMACIST',
            'THE SUMMARY NOTE', ['Takes heart tablets.',
                                 'No allergies, probably.',
                                 'Seems fine to me.'],
            'THE OWN-WORDS NOTE', ['“Two every morning, for my '
                                   'heart.”',
                                   '“Not that I know of.”',
                                   '“Never had it — my '
                                   'neighbour said it is '
                                   'good.”'],
            'opinions about evidence', 'the evidence itself'),
      fig_cap='The own-words note gives the pharmacist the ground '
              'floor of the truth.',
      model=['“Never had it — my neighbour said it is good.”',
             '“Two every morning, for my heart.”',
             '“Not that I know of.” (allergies)',
             'He is at the counter now, happy to wait two '
             'minutes.'],
      scaffold=['Answer one, as said', 'Answer two, as said',
                'Answer three, as said', 'Where the person is'],
      checklist=['every answer kept the person’s own words',
                 'speech marks showed what was said',
                 'no line weighed or improved an answer',
                 'the last line placed the person']),
 dict(title='The door lines, in your pocket', genre='pocket '
            'lines',
      rubric='Write the three door lines you will actually say, '
             'for three temperatures of moment.',
      how='Your own words: the everyday door, the '
          'sounds-important door, and the person-asks-for-advice '
          'door.',
      fig=F.mini_table('THE POCKET LINES',
            ['Moment', 'The line'],
            [['everyday', 'one moment, please — our pharmacist '
              'likes to say hello with a new one'],
             ['sounds important', 'thank you for telling me — '
              'she will want to hear this now'],
             ['asked for advice', 'that is a good question for '
              'her, not for me — one moment'],
             ['the rule under all three', 'the door opens '
              'early, and it opens warmly']],
            highlight=[3]),
      fig_cap='Three doors and one rule. The advice question gets '
              'a door, never an answer.',
      model=['One moment, please — our pharmacist likes to say '
             'hello with a new one.',
             'Thank you for telling me — she will want to hear '
             'this now.',
             'That is a good question for her, not for me. One '
             'moment, please.'],
      scaffold=['The everyday door', 'The sounds-important '
                'door', 'The advice door'],
      checklist=['each line opened a door instead of giving an '
                 'answer',
                 'the important-sounding line stayed calm',
                 'the advice line was kind to the asker',
                 'every line sounded like you']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The habit, rebuilt',
   kind='order', rubric='Put the five moves of the habit in '
                        'order.',
   how='Then say why the door comes last in the order and matters most.',
   example='Three quick questions first.  —  1',
   bank=['the opener', 'the history', 'the picture', 'the '
         'keep-away', 'the door'],
   bank_head='The five moves these lines belong to',
   pics=['speech', 'clock', 'pill', 'door'],
   pairs=[('Three quick questions first.', '1'),
          ('Have you had this one before?', '2'),
          ('Do you take any other medicines?', '3'),
          ('Do you have any allergies?', '4'),
          ('One moment, please — she will want to hear '
           'this.', '5')],
   fig=F.step_sequence('THE HABIT, IN ORDER',
     ['Open.', 'History.', 'Picture.', 'Keep-away.', 'Door.'],
     stop_points=[4],
     note='The marked move is the door — last in the order, the biggest in weight, and always early.'),
   fig_cap='Five moves, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The story happened in   a) the spring   b) the winter '
           '  c) the summer.   Answer: a',
   bank=['the season', 'the word', 'the count', 'the ending'],
   bank_head='The four small things to listen for this time',
   pics=['calendar', 'speech', 'counttriangle', 'tick'],
   pairs=[('Samir’s favourite word is   a) well   b) only   c) '
           'actually', 'b'),
          ('The other pharmacy was in   a) his old town   b) the '
           'next street   c) another country', 'a'),
          ('The extra medicines numbered   a) two   b) three   '
           'c) five', 'b'),
          ('Grace calls the breath   a) the hardest thing   b) '
           'the cheapest thing   c) the slowest thing', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'the word that opened the door'],
      ['the rule', 'where the other pharmacy was'],
      ['the moral', 'what Grace called the breath']]),
   fig_cap='The same story, listened to for different things.'),
 dict(skill='speaking', title='The advice question, turned into '
                              'a door',
   rubric='A person asks you directly: “Which of these two is '
          'better?” Turn the advice question into a warm door, '
          'twice.',
   how='Student B plays the person, friendly and direct. You may '
       'not answer the question and may not be cold. Three '
       'minutes, then swap.',
   model=[('Person', 'Which of these two is better, do you '
           'think?'),
          ('You', 'That is a good question for our pharmacist, '
           'not for me.'),
          ('You', 'She compares them all day. One moment, '
           'please.'),
          ('Person', 'You must have an opinion, though.'),
          ('You', 'I have a pharmacist — much more useful.'),
          ('Person', 'Fair enough. Bring her over.')],
   checklist=['no opinion escaped, even a hinted one',
              'the refusal praised the question',
              'the door opened in the same breath',
              'the person stayed warm to the end'],
   fig=F.conversation('THE ADVICE QUESTION',
     dict(name='You', role='opening the door, not answering', skin='4',
          hair='black', style='short', tunic='teal'),
     dict(name='The person', role='friendly, and direct', skin='1',
          hair='brown', style='short', tunic='plum'),
     [('R', 'Which of these two is better?'),
      ('L', 'That is a good question for our pharmacist.'),
      ('L', 'She compares them all day. One moment.'),
      ('R', 'Go on then — bring her over.')],
     note='The question is praised, the door opens, and no '
          'opinion escapes. All three at once.'),
   fig_cap='The hardest discipline of the unit: having an '
           'opinion and opening a door instead.'),
 dict(skill='writing', title='The second-answer line',
   rubric='Write the two lines around a pause: the invitation, '
          'and the note of what came after it.',
   how='The first answer was “nothing else”. Write your '
       'invitation, then the second answer as noted words, in speech marks.',
   model=['Invitation: anything at all, even something small?',
          'Noted: “Well — only my eye drops, but they are '
          'nothing.” (his words; to the pharmacist as '
          'said)'],
   scaffold=['The invitation, after one breath', 'The second '
             'answer, quoted and sent onward'],
   checklist=['the invitation was small and warm',
              'the second answer kept “but they are nothing”',
              'nothing was weighed at the counter',
              'the note said where the words were going'],
   fig=F.mini_table('AROUND THE PAUSE',
     ['Moment', 'The line'],
     [['the short answer', '“nothing else” — not ticked'],
      ['one breath', 'the pause does its work'],
      ['the invitation', 'anything at all, even something '
       'small?'],
      ['the note', 'the second answer, word for word']],
     highlight=[1]),
   fig_cap='The breath is a line with no words in it — and it is '
           'still the counter’s best line.'),
 dict(skill='reading', title='Carry or weigh?',
   kind='sort', rubric='Sort the sentences: write C for one the '
                       'counter may say and W for one that '
                       'weighs — and so belongs to the '
                       'pharmacist.',
   columns=('C', 'W'),
   how='The test: does the sentence carry words, or judge them? '
       'Then fix one W sentence into a C sentence out loud.',
   example='“Two every morning, for my heart” — noted.  —  C',
   bank=['carries the words', 'judges the words', 'opens the '
         'door', 'gives advice'],
   bank_head='What each sentence really does',
   pics=['pen', 'balance', 'door', 'cross'],
   pairs=[('“Two every morning, for my heart” — noted.', 'C'),
          ('Those two will be fine together.', 'W'),
          ('Our pharmacist will want to hear this.', 'C'),
          ('That allergy is probably nothing.', 'W'),
          ('Anything at all, even something small?', 'C'),
          ('You can take this one safely.', 'W')],
   fig=F.contrast('CARRYING AND WEIGHING',
     'THE COUNTER CARRIES', ['the words, as said',
                             'the note, exact',
                             'the person, to the door'],
     'THE PHARMACIST WEIGHS', ['what the answers mean',
                               'what goes with what',
                               'what to advise'],
     'every carrying sentence is allowed', 'every weighing '
     'sentence waits for her'),
   fig_cap='Carry or weigh: the fastest test for any sentence '
           'said over a counter.'),
],

fluency=dict(
  title='The three questions, three times',
  rubric='Run the whole habit out loud, with three different '
         'partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same habit every time. '
      'Nothing new goes in.',
  content=['Three quick questions first.',
           'Have you had this one before?',
           'Do you take any other medicines — anything at all?',
           'Do you have any allergies?',
           'Thank you — noted in your own words.',
           'One moment, please — our pharmacist will want to '
           'hear this.'],
  words=['the pharmacist', 'the allergy', 'the answer', 'the '
         'note', 'to ask about', 'to listen', 'to tell', 'to '
         'bring in'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can run the three-question habit whole: ask with do, does and have, and listen past the short answer. Note the words as said, and open the door early.',
  ask='Which question lost its wide-open ending first when you '
      'spoke faster — and what hides when that ending goes?',
  icons=['clock', 'pill', 'cross', 'door']),

cases_intro='Three short cases from real counters. Each one can be '
            'answered in more than one way. Work in threes. Say '
            'what you would do, and give a reason every time. The '
            'words you need are under each case.',
cases=[
 dict(tier='B', title='The regular with last month’s answers',
  situation=['Mrs Abadi waves the questions away kindly: “You have all my answers from last month, dear.” It is true. And last month is not today, and the questions are for every time.',
             'Grace must ask all three anyway, warmly, without making the kind wave feel wrong.'],
  who=['Grace Mensah'],
  facts=['The old answers exist and were true last month.',
         'Medicines and bodies change between visits.',
         'The habit is for everyone, every time — that is what '
         'makes it kind.',
         'Mrs Abadi is being helpful, not difficult.'],
  question='How does Grace keep the habit without hurting the friendship?',
  questions=['What might have changed since last month?',
             'How is “we ask every time” said to a friend of '
             'the counter?',
             'Which of the three questions matters most after a '
             'month, and why might you not know?'],
  words=['to ask about', 'every time', 'the answer', 'the '
         'regular', 'warmly'],
  language=[('Keeping the habit warm', ['Last month’s answers '
                                        'were perfect — and '
                                        'today gets its own.',
                                        'It is thirty seconds, and it keeps what we know about you true.']),
            ('Honouring the wave', ['You are right that we '
                                    'know you — that is why it '
                                    'is quick.',
                                    'The questions are the '
                                    'same for everyone; that '
                                    'is the kindness of '
                                    'them.'])],
  how='In threes. Five minutes. One person is Mrs Abadi, warm '
      'and waving; the questions must land anyway.',
  point='You can re-ask known questions warmly by making time '
        'the reason: last month was true then; today gets its '
        'own answers.',
  ask='Say the sentence that is kind to the wave and still asks '
      'the first question.',
  note='Nothing here is a fight. The case is about keeping a habit strong inside a friendship.',
  icons=['person', 'calendar', 'tick', 'speech'],
  guidance=('Common practice', 'Medication and allergy questions '
            'are revisited at each supply, including for known '
            'patients',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The person in a hurry who waves the '
                      'questions off',
  situation=['A man puts a shelf medicine and the exact money '
             'on the counter: “No questions, thanks — I know '
             'what I am doing. I am parked on the line.” He is polite, sure of himself, and already half-turned to go.',
             'Rosa can neither push questions at him nor hand '
             'the medicine over as if the habit did not '
             'exist.'],
  who=['Rosa Almeida', 'Petra Horakova'],
  facts=['He has the right to say no to a conversation.',
         'The counter still has its own duties before a sale.',
         'The pharmacist can be brought in faster than an '
         'argument can finish.',
         'His hurry is real, and so is the habit.'],
  question='What can Rosa do in fifteen seconds that respects '
           'both?',
  questions=['Which single question would you keep if you could '
             'keep only one — and would you decide that '
             'yourself?',
             'How does the pharmacist get brought in without a '
             'fight?',
             'What does the counter never do, even under “I '
             'know what I am doing”?'],
  words=['to bring in', 'the pharmacist', 'to ask about', 'the '
         'answer', 'warmly'],
  language=[('Respecting the hurry', ['Fifteen seconds — I will '
                                      'be quick, I promise.',
                                      'Two questions while I '
                                      'bag it; we can do both '
                                      'at once.']),
            ('Holding the floor', ['The quick questions are '
                                   'how we sell it safely.',
                                   'One moment — the '
                                   'pharmacist can walk with '
                                   'you to the door.'])],
  how='In threes. Five minutes. One person is the car on the '
      'line; the habit must survive in fifteen seconds or go '
      'upward.',
  point='You can meet a real hurry with speed instead of giving up: ask while bagging, and keep the questions short. When even that fails, the pharmacist — not the counter — decides what happens to the sale.',
  ask='Say the two-questions-while-I-bag-it line, and the line '
      'that brings the pharmacist in without a fight.',
  note='He is not a bad man; he is a person with a parking problem. The case is about speed as a form of respect — '
       'and about where the decision goes when speed is not '
       'enough.',
  icons=['clock', 'person', 'door', 'tick'],
  ),
 dict(tier='C', title='The parent asking for a child',
  situation=['A mother asks for a shelf medicine “for my '
             'daughter, she is seven”. The three questions now '
             'have a new shape: the person answering is not the '
             'person who will take the medicine.',
             'Grace must ask the questions about the child, '
             'note who said the words — and bring the '
             'pharmacist in, because a child changes the '
             'picture.'],
  who=['Grace Mensah'],
  facts=['The answers come from the mother, about the '
         'daughter.',
         'A child’s age changes what the pharmacist needs to '
         'know.',
         'The note must say who answered: “mother says…”.',
         'Children’s questions go to the pharmacist earlier, '
         'not later.'],
  question='How do the three questions change when the taker is '
           'seven?',
  questions=['Whose name do the questions ask about now?',
             'Why does the note say “mother says” instead of '
             'just the answer?',
             'Why does the door open earlier for a child?'],
  words=['to ask about', 'the note', 'to tell', 'to bring in',
         'the answer'],
  language=[('Asking through a parent', ['Has she had this one '
                                         'before?',
                                         'Does she take '
                                         'anything else — '
                                         'anything at all?']),
            ('Noting it honestly', ['Mother says: “nothing '
                                    'else, just vitamins.”',
                                    'She is seven — our '
                                    'pharmacist sees all the '
                                    'children’s ones. One '
                                    'moment.'])],
  how='In threes. Five minutes. Play it twice: once where the '
      'answers are simple, once where the mother is unsure of '
      'one.',
  point='You can run the habit through a parent: does she, has she, and the note marked “mother says”. The door opens earlier, because the taker is seven.',
  ask='Say the three questions in their does-she shape, and the '
      'door line for a child.',
  note='Nothing is wrong in this case. A child moves every threshold earlier. That part is the pharmacist’s, and the handing over is the counter’s.',
  icons=['person', 'pill', 'pen', 'door'],
  ),
],

end_fig_title='THE THREE QUESTIONS, IN ONE PICTURE',
end_fig_steps=['The three: had it before? other medicines? any '
               'allergies?',
               'The openers: do you, does she, have you had — '
               'with the bare verb.',
               'The listening: one breath past the short answer; '
               'anything at all.',
               'The note: their words, exactly, with quotation '
               'marks.',
               'The telling: word for word, to the pharmacist.',
               'The rule under it all: the counter carries; the '
               'pharmacist weighs.'],
end_fig_note='Six lines. If you only remember one, remember: no '
             'answer ever becomes advice at the counter — it '
             'becomes a door, opened early.',
end_fig_cap='The whole of Unit 4 on one page.',

p1_recap=['You have met the three questions and the drawer each '
          'one opens for the pharmacist.',
          'You have met the cut between the two jobs: the counter '
          'carries; the pharmacist weighs.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['clock', 'pill', 'cross', 'door'],
p2_recap=['Eight terms you can now use: the pharmacist, the '
          'allergy, the answer, the note, to ask about, to '
          'listen, to tell, to bring in.',
          'Ten sentences that ask the three questions and carry '
          'the answers to the right desk.'],
p2_ask='Which three of the eight terms would you need for one short answer that kept a longer one inside?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['Do and does open habit questions; have you had opens '
          'the history one.',
          'The verb after do and does stays bare, and the short '
          'answer keeps the opener.'],
p4_ask='Ask the person next to you three do/does/have questions '
       'about their week.',
p10_recap=['You can run the whole habit: ask, listen, note, '
           'tell, bring in.',
           'You can write the card, the own-words note, and the '
           'three door lines.',
           'Unit 5 hands the medicine over — and the person says '
           'the plan back to you.'],
p10_ask='Run the three questions on the person next to you, '
        'ending with a warm door line.',
)

for _i, _pt in enumerate([
    'You now know the whole habit at a real counter — and the '
    'door that opens before advice is needed.',
    'You now know what each question is for, and the hard part: '
    'carrying answers without weighing them.',
    'You now know what one breath of waiting can carry: the half '
    'of the picture that almost stayed in a coat pocket.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which answer opened the door, and how '\
                           'did Rosa keep Mr Novak calm?'
U['listening'][1]['ask'] = 'What are the three drawers, and who '\
                           'may open them?'
U['listening'][2]['ask'] = 'What did the pause carry, and where '\
                           'did Grace’s part end?'

for _i, _pt in enumerate([
    'You can run the three questions in order, with the right '
    'openers, ending at the door.',
    'You can warm the checklist voice until answers open instead of getting smaller.',
    'You can wait one breath, invite the second answer, and '
    'send it onward untouched.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The counter gathers and never judges — and that is what makes its work valuable.',
    'A question is a door, not a box: one breath of waiting '
    'brings the whole picture.',
    'Sameness, the wide door, the unsurprised face and '
    'exactness make big questions easy to answer.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The card holds the habit in five lines, and the wide-open '
    'ending must survive on it.',
    'The counter note carries the person’s words, not your retelling — the ground floor of the truth.',
    'Three door lines cover three temperatures, and none of '
    'them is an answer.']):
    U['writing'][_i]['point'] = _pt
