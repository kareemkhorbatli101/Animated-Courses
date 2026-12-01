# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=4,
level='A2.2',
allow=['dispensing', 'teaspoon', 'teaspoons', 'rash', 'drowsiness', 'tab'],
title='The Label, and What Each Line Does',
strap='CEFR A2.2  ·  Grammar: the label verbs — tells you, says, '
      'shows, with the question words  ·  The direction becomes the '
      'label, and every line must work alone',
threads={'domain': ['the label', 'the line', 'the warning'],
         'function': ['saying what each line does', 'writing for '
                      'somebody not here', 'leaving no room for '
                      'guessing']},
can_do=['name the lines of a label and say what each one does',
        'turn a prescription direction into a label line',
        'use tells you, says and shows with question words',
        'write a line a patient can follow with nobody to ask',
        'know which label lines are required and which are kind'],
recycles='Unit 3’s direction line. On the prescription it was one '
         'particular among many; now it leaves the paper and becomes '
         'the label the patient keeps.',
prepares='Unit 6, where the whole instruction is written in one '
         'sentence, and Unit 8, where the counting and measuring '
         'behind a quantity is checked.',

warm=['Think of a medicine label you have read at home. What did '
      'it tell you, and what did you still have to guess?',
      'A label is read by one person, alone, often tired, with '
      'nobody to ask. What does that do to how it must be '
      'written?',
      'In your language, what is always printed on a medicine '
      'box? What is sometimes missing?'],
warm_fig=F.mini_table('THE LINES OF A LABEL',
    ['Line', 'What it tells you'],
    [['the patient’s name', 'who this medicine is for'],
     ['the medicine and strength', 'what it is, and how strong'],
     ['the direction', 'how much, how often, and how'],
     ['the warning', 'what to watch, or what to avoid'],
     ['the date and the pharmacy', 'when, and from who']],
    highlight=[2]),
warm_fig_cap='Five lines, read alone. The direction line is the one '
             'the patient acts on, so it must leave nothing to '
             'guess.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE LABEL',
    [('the label','form'),('the line','pen'),
     ('the warning','flash'),('to tell','speech'),
     ('to show','tick')], cols=5,
    note='Five words. You will read and write a whole label with '
         'them by the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table of the five lines of a label and what each '
             'one tells the reader, with the direction line '
             'highlighted.',

preview_intro='Everything in this unit uses these eight terms and '
              'these ten sentences. Read this page first. Say each '
              'term out loud. Then come back whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 4',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the label', pos='noun', thread='domain',
      definition='the printed slip on the medicine, read by the '
                 'patient at home',
      example='The label is the only part of the visit the patient '
              'takes home.',
      collocation='print the label  ·  read the label aloud', recycle=[6, 8]),
 dict(term='the direction line', pos='noun', thread='domain',
      definition='the line that says how much, how often and how '
                 'to take it',
      example='The direction line is the one the patient acts on.',
      collocation='the direction line  ·  a clear direction', recycle=[5, 6]),
 dict(term='the warning', pos='noun', thread='domain',
      definition='a line that says what to watch for or what to '
                 'avoid',
      example='A warning tells you what the direction cannot.',
      collocation='the warning line  ·  a drowsiness warning', recycle=[5, 7]),
 dict(term='the quantity', pos='noun', thread='domain',
      definition='how much the label says to take each time',
      example='The quantity answers the question how much?',
      collocation='the quantity per dose  ·  two at a time', recycle=[6, 8]),
 dict(term='to tell', pos='verb', thread='function',
      definition='to give the reader a piece of information',
      example='Each line tells the reader exactly one thing.',
      collocation='the label tells you  ·  tells you how often', recycle=[5, 7]),
 dict(term='to show', pos='verb', thread='function',
      definition='to make something plain by the way it is written',
      example='Bold shows the warning; spacing shows the dose.',
      collocation='shows the dose  ·  clearly shown', recycle=[6, 9]),
 dict(term='to follow', pos='verb', thread='function',
      definition='to do what the label says, without further help',
      example='A good label can be followed by somebody with '
              'nobody to ask.',
      collocation='follow the label  ·  easy to follow', recycle=[7, 10]),
 dict(term='to leave out', pos='verb', thread='function',
      definition='to miss a needed piece, so the reader must guess',
      example='Leave out the how, and the patient invents one.',
      collocation='leave out the time  ·  nothing left out', recycle=[8, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go '
         'on.',
receptive=[
 dict(term='how much', definition='the quantity question a label '
      'must answer',
      example='How much is the first question a direction '
              'answers.'),
 dict(term='how often', definition='the frequency question a '
      'label must answer',
      example='How often decides the gaps between doses.'),
 dict(term='how', definition='the way the medicine is taken — with '
      'food, with water, on the skin',
      example='The how is the line most often left out.'),
 dict(term='the instruction', definition='the whole of what the '
      'patient is told to do',
      example='The instruction is the direction plus any '
              'warning.'),
 dict(term='plain language', definition='everyday words a patient '
      'will understand',
      example='Plain language beats correct Latin on a label.'),
 dict(term='the dose', definition='one amount, taken at one time',
      example='One dose is two tablets; four doses are a day.'),
 dict(term='the pictogram', definition='a small picture that '
      'carries a warning',
      example='A pictogram helps a reader who reads little.'),
 dict(term='ambiguous', definition='able to be read in more than '
      'one way',
      example='“Take as needed” is ambiguous; a good label is '
              'not.'),
 dict(term='the leaflet', definition='the folded paper inside the '
      'box, longer than the label',
      example='The leaflet explains; the label instructs.'),
 dict(term='legible', definition='clear enough to read without '
      'effort',
      example='A legible label is read correctly at night.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They say what each label line does '
               'and turn a direction into words a patient can '
               'follow.',
phrases=[
 ('Saying what a line does',
  ['This line tells you how much to take.',
   'This line shows you how often, and this one how.']),
 ('Asking the label’s questions',
  ['Does the label say how much?',
   'Does it tell you how often, and with food or without?']),
 ('Turning a direction into a label',
  ['“One tablet twice daily” becomes: take one tablet twice a '
   'day.',
   'Add the how: take it with food, morning and evening.']),
 ('Finding what is left out',
  ['The quantity is here, but the how is left out.',
   'A patient would have to guess — so we do not leave it '
   'out.']),
],
phrase_note='Tells you, says and shows are the label verbs, and '
            'they live with the question words: how much, how '
            'often, how. A label answers all three, or it is not '
            'finished.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the lines-of-a-label table above. Do this before you '
      'read anything else in this unit.',
  pairs=[('the label', 'the printed slip the patient takes '
          'home'),
         ('the direction line', 'how much, how often, and how'),
         ('the warning', 'what to watch for or avoid'),
         ('to tell', 'to give the reader one piece of '
          'information'),
         ('to follow', 'to do what the label says, with nobody '
          'to ask'),
         ('to leave out', 'to miss a needed piece, so the '
          'reader guesses')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is '
                         'used once.',
      example='The label is the only part of the visit the patient '
              'takes home.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________ is the only part of the visit the '
              'patient takes home.', 'label'),
             ('The ____________ ____________ is the one the '
              'patient acts on.', 'direction line'),
             ('A ____________ tells you what the direction '
              'cannot.', 'warning'),
             ('The ____________ answers the question how '
              'much?', 'quantity'),
             ('Each line ____________s the reader exactly one '
              'thing.', 'tell'),
             ('Bold ____________s the warning; spacing shows the '
              'dose.', 'show'),
             ('A good label can be ____________ed by somebody '
              'with nobody to ask.', 'follow'),
             ('____________ ____________ the how, and the patient '
              'invents one.', 'Leave out')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one '
             'that does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the label / the direction line / the warning / to '
              'tell  —  to tell is a verb, the others are on the '
              'label',
      bank=['a line on the label', 'a verb', 'a label question',
            'a quality of a line'],
      bank_head='The four groups these words fall into',
      pics=['form', 'tick', 'book', 'flash'],
      pairs=[('the label / the direction line / the warning / to '
              'tell', 'to tell'),
             ('to tell / to show / to follow / the '
              'warning', 'the warning'),
             ('how much / how often / how / the label', 'the '
              'label'),
             ('plain / legible / clear / ambiguous', 'ambiguous'),
             ('the dose / the quantity / the warning / the '
              'leaflet', 'the leaflet')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='read the label aloud',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('read the ____________ aloud', 'label'),
             ('a clear direction ____________', 'line'),
             ('a drowsiness ____________', 'warning'),
             ('two at a ____________', 'time'),
             ('tells you how ____________', 'often'),
             ('nothing ____________ out', 'left')]),
 dict(kind='short', rubric='Say these out loud to your partner. '
                           'Then write them.',
      example='Say what the direction line does.  (It tells you '
              'how much, how often, and how.)',
      how='Use the sentences from the preview page. Then, in your '
          'own words, read a label line to your partner and say '
          'what it does.',
      pairs=[('Say what the direction line does.',
              'It tells you how much, how often, and how.'),
             ('Say what a warning does.',
              'A warning tells you what to watch for or avoid.'),
             ('Turn a direction into a label line.',
              '“One tablet twice daily” becomes: take one '
              'tablet twice a day.'),
             ('Add the how.',
              'Take it with food, morning and evening.'),
             ('Name what is left out.',
              'The quantity is here, but the how is left '
              'out.'),
             ('Say the rule about guessing.',
              'A patient would have to guess, so we do not '
              'leave it out.')]),
],

g_point='the label verbs: tells you, says, shows, with the '
        'question words',
g_source='the saying-what-a-line-does sentences on the preview '
         'page',
g_rule=['Tells you gives information to the reader: this line '
        'tells you how much.',
        'Says reports what is written: the label says twice a '
        'day.',
        'Shows makes it plain by how it looks: bold shows the '
        'warning.',
        'The question words follow: how much, how often, how, '
        'when, with what.',
        'All three verbs are singular here: the line tells, the '
        'label says, bold shows.'],
g_mnemonic_title='FOUR SHAPES OF A LABEL LINE',
g_mnemonic=[('tells you how much', 'the quantity, given plainly',
             'This line tells you how much to take.', 'counttriangle'),
            ('says how often', 'the frequency, reported',
             'The label says twice a day.', 'clock'),
            ('shows how', 'the way, made plain',
             'With food — shown on its own line.', 'tick'),
            ('does the label say …?', 'the checking question',
             'Does the label say how often?', 'book')],
g_mnemonic_cap='How much, how often, how, and the question that '
               'checks them: four shapes read and write any label '
               'line.',
g_mnemonic_note='If you only learn one thing, learn the three '
                'questions a direction must answer: how much, how '
                'often, how.',
g_fig=('TWO WAYS TO WRITE A DIRECTION', 'THE LINE THAT HIDES',
       ['Take as directed.',
        'Use as needed.',
        'The usual dose.',
        'Follow the doctor’s advice.'],
       'THE LINE THAT TELLS',
       ['Take one tablet twice a day.',
        'Take it with food, morning and evening.',
        'Do not take more than four in one day.',
        'Finish the whole course, even if you feel better.'],
       'sends the patient back to guess', 'answers the question '
       'where they stand'),
g_fig_cap='The same direction, written two ways. Only one can be '
          'followed by a tired person at home.',
g_tasks=[
 dict(kind='gap', rubric='Write tells, says, or shows.',
      example='This line ____________ you how much to take.  →  '
              'tells',
      pairs=[('This line ____________ you how much to take.', 'tells'),
             ('The label ____________ twice a day.', 'says'),
             ('Bold ____________ the warning.', 'shows'),
             ('This line ____________ you how often.', 'tells'),
             ('The direction ____________ “with food”.', 'says'),
             ('Spacing ____________ the dose clearly.', 'shows')]),
 dict(kind='short', rubric='Turn the hiding line into a telling '
                           'line.',
      example='Take as directed.  →  Take one tablet twice a '
              'day.',
      pairs=[('Take as directed.',
              'Take one tablet twice a day.'),
             ('Use as needed.',
              'Take one when the pain comes, up to four a '
              'day.'),
             ('The usual dose.',
              'Take two tablets at night.'),
             ('With water.',
              'Swallow whole with a full glass of water.'),
             ('Apply sparingly.',
              'Rub a thin layer on the rash, twice a day.'),
             ('Finish them.',
              'Finish the whole course, even if you feel '
              'better.')]),
 dict(kind='short', rubric='Answer from the lines-of-a-label '
                           'table at the start of this unit.',
      example='Which line does the patient act on?  (the '
              'direction line)',
      pairs=[('Which line does the patient act on?',
              'the direction line'),
             ('What does the warning tell you?',
              'what to watch for, or what to avoid'),
             ('What three questions must the direction answer?',
              'how much, how often, and how'),
             ('Which question is most often left out?',
              'the how'),
             ('What does the top line tell you?',
              'who the medicine is for'),
             ('Who reads the label, and when?',
              'the patient, alone, often with nobody to '
              'ask')]),
 dict(kind='gap', rubric='Find what is wrong in each line and '
                         'write the right word.',
      example='This line tell you how much.  →  tells',
      pairs=[('This line tell you how much.', 'tells'),
             ('The label say twice a day.', 'says'),
             ('Bold show the warning.', 'shows'),
             ('Take as direct.', 'directed'),
             ('A patient would has to guess.', 'have'),
             ('Leave out the how, and the patient invent '
              'one.', 'invents')]),
],

listen_intro='Three recordings. Each one is short. Do the task '
             'before you listen, then the task while you listen, '
             'then the task after. The transcripts are at the back '
             'of this book, but do not read them first.',
listening=[
 dict(title='The label reads itself', genre='lecture extract',
      what='Dr Ricci’s lecture: the label as the one part of the '
           'visit that must work with nobody present',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'Everything in the pharmacy has '
                        'somebody beside it.'),
                  ('L', 'The prescription has the prescriber; '
                        'the bench has you.'),
                  ('L', 'The label has nobody. It goes home '
                        'alone.'),
                  ('L', 'So it must answer, by itself, three '
                        'questions.'),
                  ('L', 'How much, how often, how — with '
                        'nobody to ask.')],
      conv_note='A lecture, so one voice. The five lines above '
                'are its skeleton.',
      conv_cap='The one part of the visit that travels home '
               'alone — and must speak for itself.',
      fig=F.mini_table('WHO IS BESIDE EACH THING',
            ['The thing', 'Who is beside it'],
            [['the prescription', 'the prescriber who wrote '
              'it'],
             ['the bench', 'you, checking as you work'],
             ['the counter', 'the pharmacist, a step away'],
             ['the label at home', 'nobody at all'],
             ['so the label', 'must answer every question '
              'itself']],
            highlight=[3]),
      fig_cap='Everything has a helper beside it — except the '
              'label. Listen for what that one fact demands.',
      script=[('Dr Ricci', 'Walk through a pharmacy in your '
               'mind and notice something. Almost everything '
               'has a person beside it. The prescription has '
               'its prescriber, reachable by telephone. The '
               'bench has you, checking as you go. The counter '
               'has the pharmacist, one step away.'),
              ('Dr Ricci', 'Now follow one thing out of the '
               'door: the label. It leaves with the patient, '
               'and every helper stays behind. At eight in '
               'the evening, in a kitchen, with a headache or '
               'a crying child, the label is alone with the '
               'one person it was written for.'),
              ('Dr Ricci', 'That is the whole design problem of a label. It must '
               'answer, by itself and ahead of time, every '
               'question the patient will have. How much? How '
               'often? With food, or without? Each unanswered '
               'question becomes a guess, and a guess about '
               'medicine is exactly what the whole building '
               'exists to prevent.'),
              ('Dr Ricci', 'This is why we are strict about '
               'three small words — how much, how often, how. '
               'A direction that answers all three can be '
               'followed. A direction that answers two sends '
               'the patient into the third as a guess. And the '
               'one most often missing is the quiet one: how.'),
              ('Dr Ricci', 'So when Unit 4 asks you to write '
               'a label line — and it will — do not write it '
               'for me, here, where you can explain yourself. '
               'Write it for a tired person you will never '
               'meet, who has only your words and no way to '
               'ask you what you meant.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what is special '
                 'about the label.',
          how='Use the who-is-beside table. Decide, then '
              'listen.',
          example='The label is special because it   a) is '
                  'printed   b) goes home alone   c) is '
                  'small.   Answer: b',
          bank=['the prescription', 'the bench', 'the counter',
                'the label'],
          bank_head='The things and their helpers',
          pics=['pen', 'shelfunit', 'person', 'form'],
          pairs=[('The prescription has   a) nobody   b) its '
                  'prescriber   c) the patient', 'b'),
                 ('The label at home has   a) the pharmacist   '
                  'b) the leaflet   c) nobody', 'c'),
                 ('The question most often missing is   a) how '
                  'much   b) how often   c) how', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Almost everything has a person beside '
                       'it.',
               pairs=[('The prescription has its prescriber, '
                       'reachable by ____________.', 'telephone'),
                      ('It leaves with the patient, and every '
                       'helper stays ____________.', 'behind'),
                      ('Each unanswered question becomes a '
                       '____________.', 'guess'),
                      ('The one most often missing is the '
                       'quiet one: ____________.', 'how'),
                      ('Write it for a tired person you will '
                       'never ____________.', 'meet'),
                      ('Who has only your words and no way to '
                       '____________ you.', 'ask')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does everything in the pharmacy '
                       'have?  (a person beside it)',
               pairs=[('What does almost everything in the '
                       'pharmacy have?',
                       'a person beside it — a helper'),
                      ('What leaves with the patient?',
                       'the label, with every helper left '
                       'behind'),
                      ('What does each unanswered question '
                       'become?',
                       'a guess — the thing the building '
                       'exists to prevent'),
                      ('What are the three small words?',
                       'how much, how often, how'),
                      ('Who should you write the label for?',
                       'a tired person you will never meet, '
                       'with no way to ask')])),
 dict(title='A direction, turned into a label', genre='bench '
            'tutorial',
      what='Petra and Lina turning a prescription direction into '
           'a label line a patient can follow',
      speakers=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'The direction says: one tab bd pc. '
                        'Make it a label.'),
                  ('R', 'One tablet twice a day, after '
                        'food.'),
                  ('L', 'Good. What did pc give you?'),
                  ('R', 'The how — after food. Easy to '
                        'leave out.'),
                  ('L', 'And bd?'),
                  ('R', 'How often. Twice a day, in plain '
                        'words.')],
      conv_cap='A short Latin direction, opened into plain '
               'words a patient can act on.',
      fig=F.step_sequence('FROM DIRECTION TO LABEL',
            ['Read the direction, short forms and all.',
             'Find the how much: the quantity per dose.',
             'Find the how often: the frequency, in plain '
             'words.',
             'Find the how: food, water, time of day.',
             'Write all three as one line a patient can '
             'follow.'],
            note='Four questions in, one clear line out. '
                 'Listen for the one Lina nearly leaves out.'),
      fig_cap='The turn from direction to label, before you '
              'hear it.',
      script=[('Petra', 'Here is a direction as the '
               'prescriber wrote it: one tab bd pc. Turn it '
               'into a label.'),
              ('Lina', 'One tablet… twice a day… after '
               'food.'),
              ('Petra', 'Slowly. Build it from the '
               'questions. How much?'),
              ('Lina', 'One tablet. That is the quantity per '
               'dose.'),
              ('Petra', 'How often?'),
              ('Lina', 'bd — twice a day. In plain words, '
               'not the short form.'),
              ('Petra', 'Why not leave bd on the label?'),
              ('Lina', 'Because the patient is not a '
               'pharmacist. bd means nothing in a kitchen.'),
              ('Petra', 'Good. And the how?'),
              ('Lina', 'pc — after food. The one I nearly '
               'skipped.'),
              ('Petra', 'You did skip it, the first time.'),
              ('Lina', 'I did. It felt like a detail.'),
              ('Petra', 'It is the whole point for this '
               'medicine. After food, or it upsets the '
               'stomach.'),
              ('Lina', 'So the how is not a detail. It is '
               'half the safety.'),
              ('Petra', 'Now read me the finished line.'),
              ('Lina', 'Take one tablet twice a day, after '
               'food.'),
              ('Petra', 'Could a tired person follow that '
               'with nobody to ask?'),
              ('Lina', 'Yes. How much, how often, how — all '
               'three answered.'),
              ('Petra', 'That is the test. Three questions, '
               'one line, no short forms.'),
              ('Lina', 'And nothing left out.'),
              ('Petra', 'Nothing left out. The short form '
               'stays on the prescription; the plain words '
               'go home.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a label line '
                 'must answer.',
          how='Use the direction-to-label figure. Decide, then '
              'listen.',
          example='A label line must answer   a) one question   '
                  'b) three questions   c) none.   Answer: b',
          bank=['how much', 'how often', 'how', 'the short '
                'form'],
          bank_head='The questions a direction answers',
          pics=['counttriangle', 'clock', 'tick', 'cross'],
          pairs=[('“bd” means   a) after food   b) twice a day   '
                  'c) one tablet', 'b'),
                 ('“pc” gives the   a) how much   b) how often   '
                  'c) how', 'c'),
                 ('The short form stays on   a) the label   b) '
                  'the prescription   c) the box', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Here is a direction: one tab bd pc.',
               pairs=[('One tablet. That is the quantity per '
                       '____________.', 'dose'),
                      ('bd means nothing in a '
                       '____________.', 'kitchen'),
                      ('pc — after food. The one I nearly '
                       '____________.', 'skipped'),
                      ('After food, or it upsets the '
                       '____________.', 'stomach'),
                      ('How much, how often, how — all three '
                       '____________.', 'answered'),
                      ('The plain words go '
                       '____________.', 'home')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does “bd” become on the label?  '
                       '(twice a day, in plain words)',
               pairs=[('What does “bd” become on the label?',
                       'twice a day, in plain words'),
                      ('Why not leave the short form on the '
                       'label?',
                       'the patient is not a pharmacist; it '
                       'means nothing at home'),
                      ('Which question did Lina nearly leave '
                       'out?',
                       'the how — after food'),
                      ('Why does the how matter here?',
                       'after food, or the medicine upsets '
                       'the stomach'),
                      ('What is the test for a label line?',
                       'a tired person could follow it, with '
                       'nobody to ask')])),
 dict(title='The line that meant two things', genre='student '
            'discussion',
      what='Lina and Marcus arguing about a label line that two '
           'readers understood two different ways',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', '“Take two tablets daily” — simple, '
                        'isn’t it?'),
                  ('R', 'Two at once? Or one, twice?'),
                  ('L', 'Exactly. One line, two readings.'),
                  ('R', 'And both readers thought they were '
                        'sure.'),
                  ('L', 'That is the risk. A guess does '
                        'not feel like a guess.'),
                  ('R', 'So the label must close the second '
                        'door.')],
      conv_cap='One ordinary line, read two ways — and neither '
               'reader knew they were guessing.',
      fig=F.contrast('ONE LINE, TWO READINGS',
            'WHAT IT SAYS', ['“Take two tablets daily.”',
                             'Four words.',
                             'Looks complete.',
                             'Passes a quick glance.'],
            'WHAT IT DOES NOT SAY', ['Two together, or two '
                                     'across the day?',
                                     'Morning and night, or '
                                     'both at breakfast?',
                                     'With food, or '
                                     'without?',
                                     'The reader fills the '
                                     'gaps — differently.'],
            'one tidy line', 'two different medicines '
            'taken'),
      fig_cap='The same four words become two different '
              'treatments, depending who reads them.',
      script=[('Marcus', 'I found a label line that keeps me '
               'up at night. “Take two tablets daily.”'),
              ('Lina', 'That looks fine. Where is the '
               'problem?'),
              ('Marcus', 'Read it again. Two tablets at '
               'once? Or two in a day — one morning, one '
               'night?'),
              ('Lina', 'Oh. Both, honestly.'),
              ('Marcus', 'Both. And for some medicines the '
               'difference is everything.'),
              ('Lina', 'The worst part is how sure each '
               'reader feels.'),
              ('Marcus', 'That is it exactly. A guess does '
               'not feel like a guess.'),
              ('Lina', 'The person who reads “two at once” '
               'is certain. The person who reads “one, '
               'twice” is just as certain.'),
              ('Marcus', 'And the label let them both be '
               'certain, wrongly.'),
              ('Lina', 'So the line’s job is to close the '
               'second door. Leave only one reading '
               'open.'),
              ('Marcus', 'Take two tablets together, each '
               'morning. Now there is one door.'),
              ('Lina', 'Or: take one tablet twice a day, '
               'morning and night. A different door, but '
               'only one.'),
              ('Marcus', 'The fault was not being wrong. It '
               'was being open.'),
              ('Lina', 'An ambiguous label is not a small '
               'fault. It is a trap that springs '
               'politely.'),
              ('Marcus', 'So we read our own lines twice — '
               'once as ourselves, once as a stranger.'),
              ('Lina', 'And if the stranger could read it '
               'the other way, we have not finished.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the problem with '
                 'the line.',
          how='Look at the two-readings figure. Decide, then '
              'listen.',
          example='The line can be read   a) one way   b) two '
                  'ways   c) not at all.   Answer: b',
          bank=['the four words', 'the two readings', 'the '
                'being sure', 'the second door'],
          bank_head='The four pieces of the problem',
          pics=['form', 'superimposed', 'person', 'door'],
          pairs=[('“Take two tablets daily” can mean two at '
                  '  a) night   b) once   c) the weekend', 'b'),
                 ('Each reader feels   a) unsure   b) certain   '
                  'c) confused', 'b'),
                 ('The label’s job is to close   a) the box   '
                  'b) the second door   c) the leaflet', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='“Take two tablets daily.”',
               pairs=[('Two tablets at once? Or two in a '
                       '____________?', 'day'),
                      ('For some medicines the difference is '
                       '____________.', 'everything'),
                      ('A guess does not feel like a '
                       '____________.', 'guess'),
                      ('The line’s job is to close the second '
                       '____________.', 'door'),
                      ('The fault was not being wrong. It was '
                       'being ____________.', 'open'),
                      ('Once as ourselves, once as a '
                       '____________.', 'stranger')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is wrong with the line?  (it can '
                       'be read two ways)',
               pairs=[('What is wrong with the line?',
                       'it can be read two ways, and both '
                       'feel certain'),
                      ('Why is the being sure dangerous?',
                       'a guess does not feel like a guess'),
                      ('What is the line’s real job?',
                       'to close the second door — leave one '
                       'reading'),
                      ('What was the “fault” of the line?',
                       'not being wrong, but being open'),
                      ('How do you test your own line?',
                       'read it as a stranger; if it reads '
                       'two ways, it is not finished')])),
],

speaking=[
 dict(title='Reading the label aloud', genre='scripted model',
      rubric='Read a label line by line and say what each line '
             'does.',
      how='Work in pairs. Read the model twice. Then read your '
          'partner’s label card line by line, saying what each '
          'one tells the reader.',
      model=[('You', 'The top line tells you who it is for.'),
             ('You', 'This line tells you the medicine and '
              'strength.'),
             ('You', 'The direction line tells you how much '
              'and how often.'),
             ('You', 'And this part tells you how — with '
              'food.'),
             ('You', 'The warning shows you what to avoid.'),
             ('You', 'The last line says when, and from '
              'who.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'The direction line tells you how '
                        'much.'),
                  ('R', 'And how often?'),
                  ('L', 'Twice a day — it says so here.'),
                  ('R', 'And the how?')],
      frame=[['Change this', 'To this'],
             ['who it is for', 'your card’s top line'],
             ['with food', 'your card’s how'],
             ['what to avoid', 'your card’s warning'],
             ['when, and from who', 'your card’s last '
              'line']],
      fig=F.phrase_box('WHAT EACH LINE DOES', [
          ('Top', ['tells you who it is for']),
          ('Medicine', ['tells you what, and how strong']),
          ('Direction', ['tells you how much and how often']),
          ('The how', ['shows you with food, or with '
                       'water']),
          ('Warning', ['shows you what to watch or avoid'])]),
      fig_cap='Five lines, five jobs. If a line does no job, '
              'ask why it is there.',
      checklist=['every line was given a job',
                 'tells, says and shows were all used',
                 'the how was named, not skipped',
                 'the warning was read as a warning']),
 dict(title='The hiding line, opened', genre='register shift',
      rubric='A partner reads a hiding direction; you write the '
             'telling version aloud.',
      how='Your partner reads the hiding column from the grammar '
          'figure. You give a telling line that answers how '
          'much, how often and how. Then swap.',
      model=[('Partner', 'Take as directed.'),
             ('You', 'Take one tablet twice a day, with '
              'food.'),
             ('Partner', 'Use as needed.'),
             ('You', 'Take one when the pain comes, up to four '
              'a day.'),
             ('Partner', 'Apply sparingly.'),
             ('You', 'Rub a thin layer on the rash, twice a '
              'day.')],
      frame=[['Change this', 'To this'],
             ['as directed', 'how much, how often, how'],
             ['as needed', 'when, and the daily limit'],
             ['sparingly', 'how much, and where'],
             ['the usual', 'the actual dose and time']],
      fig=F.contrast('HIDING AND TELLING',
            'HIDING', ['take as directed',
                       'use as needed',
                       'apply sparingly'],
            'TELLING', ['take one tablet twice a day, with '
                        'food',
                        'take one when pain comes, up to '
                        'four a day',
                        'rub a thin layer on the rash, twice '
                        'a day'],
            'sends the reader back to guess', 'answers where '
            'they stand'),
      fig_cap='A hiding line is polite and useless. A telling '
              'line does the work.',
      checklist=['every hiding line got a telling version',
                 'how much, how often and how all appeared',
                 'no short forms survived into the label',
                 'the line could be followed with nobody to '
                 'ask']),
 dict(title='Closing the second door', genre='role-play with a '
            'task',
      rubric='Catch an ambiguous line on a card and rewrite it '
             'so only one reading is left.',
      how='Student A reads the ambiguous line and the two '
          'readings; Student B rewrites it to leave one door '
          'open. Then swap.',
      model=[('Partner', '“Take two tablets daily.” Two at '
              'once, or one twice?'),
             ('You', 'Which did the prescriber mean? I check '
              'before I write.'),
             ('Partner', 'The prescriber meant one in the '
              'morning, one at night.'),
             ('You', 'Then: take one tablet twice a day, '
              'morning and night.'),
             ('Partner', 'One door only now.'),
             ('You', 'And if I were not sure, I would not '
              'guess — I would ask.')],
      conv=['Marcus Oyelaran', 'Lina Petrova'],
      conv_lines=[('L', '“Apply to the eye.” Which eye?'),
                  ('R', 'The right one, the prescriber '
                        'says.'),
                  ('L', 'Then: put one drop in the right eye, '
                        'twice a day.'),
                  ('R', 'One door. Good.')],
      cards=[dict(who='Label card 1', brief='“Take two '
                  'tablets daily.” Two readings: two together, '
                  'or one twice. The prescriber meant one '
                  'twice. Rewrite so only that reading is '
                  'left.'),
             dict(who='Label card 2', brief='“Use morning and '
                  'night.” For a cream, but it does not say '
                  'where or how much. Add the where and the '
                  'how much so one reading remains — checking '
                  'with the pharmacist if the card does not '
                  'say.')],
      fig=F.step_sequence('CLOSING THE SECOND DOOR',
            ['Read your own line as a stranger would.',
             'Ask: could this be read another way?',
             'If yes, find out which reading is meant — never '
             'guess.',
             'Rewrite so only the true reading is left.',
             'Read it once more as a stranger, to be sure.'],
            stop_points=[2],
            note='The marked step is the rule: when a line has '
                 'two doors, the counter never picks one — it '
                 'finds out which the prescriber meant.'),
      fig_cap='Five moves to a single-door line. Guessing which '
              'door is not one of them.',
      checklist=['the two readings were both named',
                 'the true reading was found, not guessed',
                 'the rewrite left only one door open',
                 'the new line was re-read as a stranger']),
],

reading=[
 dict(title='Why the label must work alone',
      genre='textbook extract',
      fig=F.mini_table('THE THREE QUESTIONS A DIRECTION '
                       'ANSWERS',
            ['Question', 'What a guess here costs'],
            [['how much?', 'too little to work, or too much to '
              'be safe'],
             ['how often?', 'doses too close, or gaps too '
              'long'],
             ['how?', 'the wrong route, the wrong time, an '
              'upset stomach'],
             ['all three, answered', 'a patient who can act '
              'without asking'],
             ['one left out', 'a guess that feels like '
              'being sure']],
            highlight=[2]),
      fig_cap='Three questions, three guesses waiting. A label '
              'answers all three, or it hands the patient one '
              'to make.',
      pre=dict(rubric='Look at the table. Find two things '
                      'before you read.',
               how='Thirty seconds. Do not read every word '
                   'yet.',
               items=['Which question, left out, upsets the '
                      'stomach?',
                      'What does answering all three give the '
                      'patient?']),
      text=[
       'Of everything that happens in a pharmacy, only one '
       'thing goes home with the patient: the label. The '
       'prescriber stays at the surgery. The pharmacist '
       'stays at the counter. The careful checking of the '
       'bench stays on the bench. All that travels into the patient’s kitchen is a printed slip a few centimetres wide. For the days or weeks of the treatment, that slip is the whole of the pharmacy, standing in for everyone who made it. Think for a moment about how strange that is. A pharmacy is a building full of checks: the prescriber checks, the counter checks, the pharmacist checks, the bench checks again. Then the one object that carries all that care into the patient’s life carries it with no checker beside it.',
       'This changes how the direction line must be written. '
       'At the counter you can explain; at home the patient '
       'cannot ask. So every question the patient will have '
       'must be answered on the label, ahead of time, by '
       'somebody imagining that kitchen. There are three '
       'such questions, and they are small enough to '
       'remember for a career: how much, how often, how.',
       'How much is the quantity of one dose: one tablet, '
       'two, five millilitres, a thin layer. Get it wrong '
       'and the treatment is too weak to work or strong '
       'enough to harm. How often is the spacing: twice a '
       'day, every four hours, once at night. Get it wrong '
       'and doses pile up or fall apart. These two are '
       'usually remembered, because they feel like the '
       'important ones.',
       'The third question is the one that hides, and it is '
       'often the one that matters most: how. With food or '
       'without. With a full glass of water. In the affected '
       'ear, not the good one. Before driving, or never '
       'before driving. The how is easy to leave off because it feels like a detail. And for the particular medicine in front of you, it is often the difference between a medicine that helps and one that harms.',
       'Behind all three sits a single rule: a label must '
       'leave only one reading open. “Take two tablets '
       'daily” is a famous trap, not because it is wrong but '
       'because it is two instructions wearing one coat — '
       'two together, or one twice? The reader chooses, '
       'feels certain, and may be certainly wrong. A '
       'finished label has closed every door but the right '
       'one, so that being sure and correctness point the '
       'same way.',
       'So write every label line for the person who is not '
       'there: tired, alone, at night, with your words and '
       'nothing else. Answer how much, how often, and how. '
       'Leave one door open, not two. Do that, and the label '
       'becomes what it is meant to be — the pharmacy’s voice '
       'in a room the pharmacy will never enter.'],
      source=('Dispensing labels must carry clear, '
              'unambiguous directions covering dose, '
              'frequency and method, in language the patient '
              'understands.',
              'Standard dispensing practice, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What goes home with the patient?  (only '
                       'the label)',
               pairs=[('What goes home with the patient?',
                       'only the label — everyone else stays '
                       'behind'),
                      ('Why must every question be answered '
                       'in time?',
                       'at home the patient cannot ask'),
                      ('What is “how much”?',
                       'the quantity of one dose'),
                      ('What is “how often”?',
                       'the spacing between doses'),
                      ('Why does the “how” hide?',
                       'it feels like a detail, but often '
                       'matters most'),
                      ('What is the single rule behind all '
                       'three?',
                       'leave only one reading open')])},
      post=dict(kind='short', rubric='Why is it built this '
                                     'way? Answer in a few '
                                     'words.',
               example='Why answer every question in time?  '
                       '(the patient cannot ask at home)',
               pairs=[('Why answer every question in '
                       'time?',
                       'the patient is alone and cannot ask'),
                      ('Why is the “how” the dangerous '
                       'omission?',
                       'it feels like a detail but often '
                       'decides help or harm'),
                      ('Why is “take two tablets daily” a '
                       'trap?',
                       'it is two instructions in one coat, '
                       'and the reader chooses'),
                      ('Why must being sure and correctness '
                       'point the same way?',
                       'a confident wrong reading is the most '
                       'dangerous one')])),
 dict(title='The same box, two kitchens', genre='annotated '
            'scene',
      fig=F.contrast('ONE LABEL, TWO READERS AT HOME',
            'THE HIDING LABEL', ['“Take as directed.”',
                                 'The reader does not '
                                 'remember being directed.',
                                 'They invent a dose that '
                                 'seems careful.',
                                 'Two kitchens invent two '
                                 'different doses.'],
            'THE TELLING LABEL', ['“Take one tablet twice a '
                                  'day, with food.”',
                                  'The reader knows exactly '
                                  'what to do.',
                                  'No invention is needed.',
                                  'Two kitchens do the same, '
                                  'correct thing.'],
            'the label sent the work home', 'the label did '
            'the work first'),
      fig_cap='The same medicine in two kitchens. The label '
              'decides whether they match.',
      pre=dict(rubric='Look at the two labels. Find three '
                      'things.',
               how='Twenty seconds. You will read about each '
                   'one next.',
               items=['what the hiding label asks the reader '
                      'to do',
                      'what the telling label has already '
                      'done',
                      'why two kitchens matter']),
      text=[
       'Imagine the same medicine, in the same box, carried '
       'into two different kitchens by two different '
       'patients. The only thing that differs is the label, and we are going to watch what each one does once the pharmacy is far away and the door is shut. Nothing dramatic will happen in either kitchen. That is the point: the whole difference is quiet, and quiet is exactly what makes it dangerous.',
       'The first box carries a hiding label: take as '
       'directed. In the first kitchen, the patient half '
       'remembers a conversation and settles on two tablets '
       'in the morning. In the second kitchen, a different '
       'patient, just as careful, settles on one tablet '
       'three times a day. Neither is being careless. Both '
       'are doing their honest best with a label that handed '
       'them the hardest part of the job and then went '
       'quiet. The hiding label did not save work; it posted '
       'the work to people who could not do it.',
       'The second box carries a telling label: take one '
       'tablet twice a day, with food. In both kitchens, the '
       'reader does the same thing, because the label left '
       'nothing to invent. The quantity is there, the '
       'spacing is there, and the how — with food — is there, '
       'doing its quiet work of keeping the stomach calm. '
       'The two kitchens match, not because the patients are '
       'cleverer, but because the label was finished before '
       'it left the building.',
       'This is the deep reason a label is written for the '
       'reader who is not there. A conversation can repair '
       'itself: a confused look invites another sentence. A '
       'label cannot. It says its piece once, to a room full '
       'of nobody, and then it is read — correctly or '
       'wrongly — in kitchens the writer will never see. '
       'Every ambiguity you leave is not one mistake; it is '
       'as many mistakes as there are readers who read it '
       'the other way.',
       'Think about how a conversation would have gone instead. A confused patient asks, the pharmacist answers, and the misunderstanding dies in ten seconds. The label has no such repair. It cannot see the confused face, so it cannot offer the saving sentence. And the cost falls where it is hardest to see. The '
       'patient who invented the wrong dose does not phone '
       'to complain; they simply get less better, or more '
       'ill, and often blame the medicine rather than the '
       'label. The pharmacy never learns. That silence is exactly why the standard is so strict. The errors a label causes are the quietest in medicine, and quiet errors are the ones that go on happening.',
       'So when you write the line, picture both kitchens at '
       'once. Picture the careful patient who will do '
       'exactly what your words allow — not what you meant, '
       'what you wrote. Give them a line that can only be '
       'done one way, and you have reached into two kitchens '
       'you will never enter and made them agree.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the only difference between the '
                       'two boxes?  (the label)',
               pairs=[('What is the only difference between '
                       'the boxes?',
                       'the label — everything else is the '
                       'same'),
                      ('What did the hiding label do with the '
                       'work?',
                       'posted it to people who could not do '
                       'it'),
                      ('Why do the telling kitchens match?',
                       'the label left nothing to invent'),
                      ('Why can a label not repair itself?',
                       'it says its piece once, to nobody, '
                       'and cannot answer back'),
                      ('Why does the pharmacy never learn?',
                       'the patient blames the medicine, not '
                       'the label'),
                      ('What should you picture when you '
                       'write?',
                       'both kitchens, and the careful '
                       'patient doing what your words allow')])},
      post=dict(kind='short', rubric='What is missing? Write '
                                     'what the telling label '
                                     'does instead.',
               example='“Take as directed.”  (take one tablet '
                       'twice a day, with food)',
               pairs=[('“Take as directed.”',
                       'take one tablet twice a day, with '
                       'food'),
                      ('“The reader invents a dose.”',
                       'the reader does exactly what the '
                       'label says'),
                      ('“Two kitchens, two doses.”',
                       'two kitchens, the same correct '
                       'thing'),
                      ('“The pharmacy never learns.”',
                       'the label was finished before it '
                       'left the building')])),
 dict(title='Plain words beat clever ones', genre='explainer',
      fig=F.step_sequence('WHAT MAKES A LABEL LINE EASY TO '
                          'OBEY',
            ['Everyday words: take, not give out.',
             'One idea a line: how much here, how often '
             'there.',
             'Numbers, not unclear words: two tablets, not some.',
             'The how made visible: with food, on its own '
             'line.',
             'One reading only: close the second door.'],
            note='Five habits that make a label followable. None '
                 'of them is about sounding professional.'),
      fig_cap='A label is judged by whether a tired stranger '
              'can follow it, not by how expert it sounds.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare with the plainest and the most '
                   'confusing labels you have met in your own '
                   'country.',
               items=['When did a clever or official word make '
                      'something harder to understand?',
                      'What everyday word would have worked '
                      'better?']),
      text=[
       'There is a temptation, learning a profession, to '
       'show that you have learned it. The new vocabulary is '
       'satisfying: you can say give out instead of give, '
       'twice daily instead of twice a day, topical instead '
       'of on the skin. On the bench and in the record, that '
       'vocabulary is exactly right, because it is precise '
       'and your readers are trained. On the label, the same '
       'words can quietly fail, because the reader is not '
       'trained and cannot ask what they mean.',
       'The first rule of a label, then, is the simplest: '
       'use the words the patient uses. Take, not give out. '
       'Mouth, not oral route. Twice a day, not bd and not '
       'twice daily if twice a day is plainer. This is not '
       'making it too simple; it is aiming correctly. The label’s '
       'target is understanding in a kitchen, and a word the '
       'reader must work out has already added a step where '
       'the reader was most likely to slip.',
       'The second rule is one idea per line. A line that '
       'carries the quantity, the frequency, the how and a '
       'warning all at once is a line the eye slides off. '
       'Break them apart: the dose on its line, the timing '
       'on its line, the how where it cannot be missed, the '
       'warning marked as a warning. White space is not '
       'wasted paper; it is how the eye finds one thing at a '
       'time.',
       'The third rule is numbers over unclear words. Some, a '
       'little, sparingly, as needed — these feel gentle and '
       'are actually unkind, because they hand the reader a '
       'measurement to invent. Two tablets is kind. A thin '
       'layer the size of your fingertip is kind. Up to four '
       'times a day, but not within four hours is kind. The '
       'kindness of a label is precision, because precision '
       'is what lets the reader stop worrying and simply '
       'act.',
       'The fourth rule brings back the how, because it is '
       'the rule most often broken. The how is where plain language earns its keep. With food protects a stomach; with a full glass of water carries a tablet safely down; in the affected ear stops a patient treating the wrong side. Put the how on the '
       'label as plainly as the dose, and never let it hide '
       'inside a longer sentence where a tired eye will '
       'miss it.',
       'None of this is about writing badly or writing down '
       'to people. It is about remembering who the reader '
       'is. The cleverest label is not the one that uses the most professional words. It is the one a stranger follows correctly at eight in the evening, without once needing to guess. On the bench, be precise and '
       'technical. On the label, be plain — because plain, '
       'for a reader who cannot ask, is the most precise '
       'thing of all.'],
      source=('Patient-facing instructions should use plain, '
              'everyday language and explicit quantities; '
              'readability predicts correct use.',
              'Standard health-literacy practice, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Where is professional vocabulary right?  '
                       '(on the bench and in the record)',
               pairs=[('Where is professional vocabulary '
                       'right?',
                       'on the bench and in the record, for '
                       'trained readers'),
                      ('What is the simplest rule of a '
                       'label?',
                       'use the words the patient uses'),
                      ('Why is one idea per line better?',
                       'a crowded line is one the eye slides '
                       'off'),
                      ('Why are unclear words unkind?',
                       'they hand the reader a measurement to '
                       'invent'),
                      ('Where must the “how” never hide?',
                       'inside a longer sentence a tired eye '
                       'will miss'),
                      ('What is the cleverest label?',
                       'the one a stranger follows correctly '
                       'without guessing')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the plain-is-precise idea in your own '
              'words.',
          example='Professional words are wrong everywhere.  —  '
                  'false: they are right on the bench and in '
                  'records',
          bank=['plain words', 'one idea a line', 'numbers',
                'the how'],
          bank_head='The four rules of the reading',
          pics=['speech', 'pen', 'counttriangle', 'tick'],
          pairs=[('On the label, “take” beats '
                  '“give out”.', 'true'),
                 ('A line should carry dose, timing, how and '
                  'a warning together.',
                  'false — one idea a line'),
                 ('Vague words like “sparingly” are kind to '
                  'the reader.',
                  'false — they hand the reader a '
                  'measurement to invent'),
                 ('The “how” is the rule most often '
                  'broken.', 'true'),
                 ('Plain language is making it too simple.',
                  'false — for a reader who cannot ask, '
                  'plain is most precise')])),
],

writing=[
 dict(title='The direction-to-label card', genre='reference '
            'card',
      rubric='Write the card that turns any direction into a '
             'label line: the four questions in, one line out.',
      how='Four question-lines, then the finished line '
          'underneath.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FOUR '
            'QUESTIONS',
            [('How much?', 'the quantity per dose'),
             ('How often?', 'the spacing, in plain words'),
             ('How?', 'food, water, time, place'),
             ('One reading?', 'close the second door'),
             ('The line', 'all three answered, plainly')],
            callouts=[(2, 'the how is the question most often '
                       'left out'),
                      (3, 'read it as a stranger before you '
                       'finish')]),
      fig_cap='Four questions in, one followable line out. The '
              'how and the second-door check are the two most '
              'skipped.',
      model=['How much? — one tablet.',
             'How often? — twice a day.',
             'How? — with food.',
             'One reading only? — yes.',
             'The line: take one tablet twice a day, with '
             'food.'],
      scaffold=['The how much', 'The how often', 'The how',
                'The second-door check', 'The finished line'],
      checklist=['all three questions were answered',
                 'the how was present, not skipped',
                 'the finished line had one reading only',
                 'no short forms survived into the line']),
 dict(title='The label, rewritten plainly', genre='rewrite',
      rubric='Take three hiding or ambiguous lines and rewrite '
             'each as a telling line.',
      how='For each, write the original, then the plain line '
          'that answers how much, how often and how.',
      fig=F.contrast('THREE LINES, BEFORE AND AFTER',
            'BEFORE', ['Take as directed.',
                       'Use sparingly as needed.',
                       'Two tablets daily.'],
            'AFTER', ['Take one tablet twice a day, with '
                      'food.',
                      'Rub a thin layer on the rash, up to '
                      'twice a day.',
                      'Take one tablet twice a day, morning '
                      'and night.'],
            'polite and unusable', 'plain and followable'),
      fig_cap='Three everyday failures, each repaired by '
              'answering the three questions.',
      model=['“Take as directed” → Take one tablet twice a '
             'day, with food.',
             '“Use sparingly as needed” → Rub a thin layer '
             'on the rash, up to twice a day.',
             '“Two tablets daily” → Take one tablet twice a '
             'day, morning and night.'],
      scaffold=['Line one, before and after', 'Line two, '
                'before and after', 'Line three, before and '
                'after'],
      checklist=['each after-line answered all three '
                 'questions',
                 'no unclear word survived into an after-line',
                 'the ambiguous line was given one reading',
                 'every after-line used plain words']),
 dict(title='The how, on its own line', genre='focused task',
      rubric='Write five “how” lines — the quiet question, '
             'made visible.',
      how='Five medicines, five hows, each as a plain line a '
          'patient could not miss.',
      fig=F.mini_table('FIVE QUIET HOWS',
            ['Medicine type', 'The how, made plain'],
            [['a stomach-upsetting tablet', 'take it with '
              'food'],
             ['a large tablet', 'swallow whole with a full '
              'glass of water'],
             ['ear drops', 'put the drops in the affected '
              'ear only'],
             ['a drowsy medicine', 'do not drive after '
              'taking it'],
             ['a course of tablets', 'finish them all, even '
              'if you feel better']],
            highlight=[2]),
      fig_cap='Five hows that change everything, each worth '
              'its own clear line.',
      model=['Take it with food.',
             'Swallow whole with a full glass of water.',
             'Put the drops in the affected ear only.',
             'Do not drive after taking it.',
             'Finish the whole course, even if you feel '
             'better.'],
      scaffold=['The food how', 'The water how', 'The place '
                'how', 'The warning how', 'The course how'],
      checklist=['each how was a plain, separate line',
                 'the place how named which side',
                 'the warning how told the patient what not '
                 'to do',
                 'none was buried inside a longer sentence']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='What does this line do?',
   kind='sort', rubric='Sort the lines: write D for one that '
                       'belongs to the direction and W for one '
                       'that is a warning.',
   columns=('D', 'W'),
   how='The test: does it tell you what to do, or what to '
       'watch? Then name the missing third question for two D '
       'lines.',
   example='Take one tablet twice a day.  —  D',
   bank=['tells you what to do', 'tells you what to watch',
         'how much or how often', 'what to avoid'],
   bank_head='What each kind of line does',
   pics=['pill', 'flash', 'counttriangle', 'cross'],
   pairs=[('Take one tablet twice a day.', 'D'),
          ('May cause drowsiness.', 'W'),
          ('Swallow whole with water.', 'D'),
          ('Do not drink alcohol with this medicine.', 'W'),
          ('Use morning and night.', 'D'),
          ('Keep out of the reach of children.', 'W')],
   fig=F.mini_table('DIRECTION OR WARNING',
     ['Not this', 'But this'],
     [['is it important?', 'does it say do, or watch?'],
      ['is it long?', 'is it an instruction or a caution?'],
      ['is it first?', 'which job does the line hold?']]),
   fig_cap='Sort by the job the line does, not by where it '
           'sits.'),
 dict(skill='listening', title='Four small things from 5.3',
   kind='choice', rubric='Listen to 5.3 once more and circle a, '
                         'b or c.',
   how='You do not need the transcript. One listening is '
       'enough. These are not the questions from part 5.',
   example='The line they argue about is   a) four words   b) '
           'six words   c) ten words.   Answer: a',
   bank=['the line', 'the readings', 'the being sure', 'the '
         'door'],
   bank_head='The four small things to listen for this time',
   pics=['form', 'superimposed', 'person', 'door'],
   pairs=[('The line is   a) “take as directed”   b) “take two '
           'tablets daily”   c) “use as needed”', 'b'),
          ('Marcus says a guess does not feel like   a) a '
           'mistake   b) a guess   c) a choice', 'b'),
          ('The label’s job is to close the   a) box   b) '
           'second door   c) leaflet', 'b'),
          ('They decide to read their own lines   a) once   b) '
           'twice   c) aloud only', 'b')],
   fig=F.mini_table('LISTENING FOR THE SMALL THINGS',
     ['Not this', 'But this'],
     [['the lesson', 'how many words the line had'],
      ['the rule', 'what a guess does not feel like'],
      ['the moral', 'how many times to read your own '
       'line']]),
   fig_cap='The same discussion, listened to for different '
           'things.'),
 dict(skill='speaking', title='The patient who reads it back '
                              'wrong',
   rubric='A patient reads your label line back — and reads it '
          'the wrong way. Hear the wrong reading and fix the '
          'line, kindly.',
   how='Student B reads the line back with the wrong meaning. '
       'You must notice, not argue, and rewrite. Three '
       'minutes, then swap.',
   model=[('You', 'Take two tablets daily.'),
          ('Patient', 'Right — both at bedtime, then.'),
          ('You', 'Ah — I can see why. Let me make it '
           'clearer.'),
          ('You', 'Take one tablet in the morning and one at '
           'night.'),
          ('Patient', 'Oh, one at a time. That is '
           'different.'),
          ('You', 'It is — and now the line can only mean '
           'that.')],
   checklist=['the wrong reading was heard, not corrected '
              'crossly',
              'the fix changed the line, not the patient',
              'the new line had one reading only',
              'the patient left understanding, not scolded'],
   fig=F.conversation('THE READ-BACK THAT CATCHES IT',
     dict(name='You', role='hearing the wrong door open', skin='1',
          hair='brown', style='tied', tunic='teal'),
     dict(name='The patient', role='reading it honestly', skin='3',
          hair='grey', style='short', tunic='plum'),
     [('L', 'Take two tablets daily.'),
      ('R', 'Both at bedtime, then.'),
      ('L', 'I can see why. Let me make it clearer.'),
      ('L', 'One in the morning, one at night.')],
     note='The read-back is a free test of your line. A wrong '
          'reading is the line’s fault, not the patient’s.'),
   fig_cap='The patient’s read-back is the last and best test '
           'of a label line.'),
 dict(skill='writing', title='The three-question line',
   rubric='Write one label line that answers all three '
          'questions, for a medicine of your choice.',
   how='One line, plain words, how much and how often and how '
       '— and only one reading.',
   model=['Take one 5 ml spoonful three times a day, after '
          'meals.'],
   scaffold=['The how much', 'The how often', 'The how', 'The '
             'one-reading check'],
   checklist=['the line answered all three questions',
              'the how was present and plain',
              'the line had exactly one reading',
              'no short form or unclear word appeared'],
   fig=F.mini_table('THE LINE, CHECKED',
     ['Question', 'In the line?'],
     [['how much', 'one 5 ml spoonful'],
      ['how often', 'three times a day'],
      ['how', 'after meals']],
     highlight=[2]),
   fig_cap='A finished line answers every row. A blank row is '
           'a guess you have left for the patient.'),
 dict(skill='reading', title='Plain or clever?',
   kind='sort', rubric='Sort the words: write P for a plain '
                       'word that belongs on a label and C for '
                       'a clever one that belongs on the bench.',
   columns=('P', 'C'),
   how='The test: would a tired patient understand it without '
       'asking? Then give the plain word for two C words.',
   example='take  —  P',
   bank=['a patient understands it', 'a professional '
         'understands it', 'belongs on the label', 'belongs on '
         'the bench'],
   bank_head='Who each word is for',
   pics=['person', 'book', 'form', 'shelfunit'],
   pairs=[('take', 'P'),
          ('give out', 'C'),
          ('twice a day', 'P'),
          ('topical', 'C'),
          ('with food', 'P'),
          ('oral route', 'C')],
   fig=F.contrast('PLAIN AND CLEVER',
     'PLAIN (LABEL)', ['take', 'twice a day', 'on the skin'],
     'CLEVER (BENCH)', ['give out', 'bd', 'topical'],
     'a patient follows it', 'a professional reads it'),
   fig_cap='Clever words are right on the bench and wrong on '
           'the label. Aim the word at its reader.'),
],

fluency=dict(
  title='Direction into label, three times',
  rubric='Turn a direction into a label line out loud, with '
         'three different partners.',
  how='Three minutes with the first partner, two with the '
      'second, one with the third. The same turn every time. '
      'Nothing new goes in.',
  content=['The direction says: one tablet twice a day, after '
           'food.',
           'How much? One tablet.',
           'How often? Twice a day.',
           'How? After food.',
           'The label line: take one tablet twice a day, after '
           'food.',
           'One reading only — a tired person could follow '
           'it.'],
  words=['the label', 'the direction line', 'the warning', 'the '
         'quantity', 'to tell', 'to show', 'to follow', 'to '
         'leave out'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can turn any direction into a label line that '
        'answers how much, how often and how, in plain words, '
        'with only one reading left open.',
  ask='Which question dropped out of your line first when you '
      'spoke faster — and what would a tired reader invent in '
      'its place?',
  icons=['form', 'counttriangle', 'clock', 'tick']),

cases_intro='Three short cases from the school and the teaching '
            'dispensary. Each one can be answered in more than '
            'one way. Work in threes. Say what you would do, and '
            'give a reason every time. The words you need are '
            'under each case.',
cases=[
 dict(tier='B', title='The label with no “how”',
  situation=['A teaching label reads: take one tablet twice a '
             'day. The quantity is there and the frequency is '
             'there — but the prescription behind it says this '
             'medicine must be taken with food, and the label '
             'does not say so.',
             'Lina must decide whether a label that answers two '
             'questions out of three is finished.'],
  who=['Lina Petrova', 'Marcus Oyelaran'],
  facts=['How much and how often are both present and clear.',
         'The how — with food — is required for this medicine.',
         'The patient at home has no way to know it is '
         'missing.',
         'Adding the how is not a guess: the prescription '
         'states it.'],
  question='Is a two-out-of-three label finished, or sent '
           'back?',
  questions=['Why does the missing how matter more than it '
             'looks?',
             'Where does the how come from — guess, or '
             'prescription?',
             'What would the patient most likely do without '
             'it?'],
  words=['the direction line', 'to leave out', 'to follow',
         'the quantity', 'to tell'],
  language=[('Naming the gap', ['How much and how often are '
                                'here; the how is left out.',
                                'With food is not a detail — '
                                'it is half the safety.']),
            ('Fixing it rightly', ['The prescription states '
                                   'it, so we add it — no '
                                   'guess.',
                                   'Take one tablet twice a '
                                   'day, with food.'])],
  how='In threes. Five minutes. One person argues “it is '
      'mostly fine”; the missing how must win.',
  point='You can see that a label answering two questions out of three is not finished. The how is added from the prescription, never guessed, and never left for the patient to invent.',
  ask='Say the sentence that names the missing how, and the '
      'finished line that includes it.',
  note='Nothing here is wrong on purpose. The case teaches '
       'that “mostly complete” is a dangerous verdict for a '
       'label.',
  icons=['form', 'pill', 'tick', 'flash'],
  guidance=('Common practice', 'Dispensing labels carry the '
            'method of administration where the medicine '
            'requires it',
            'Standard dispensing practice, 2025–2026.')),
 dict(tier='C', title='The line that reads two ways',
  situation=['A teaching label says: take two tablets daily. '
             'Two students read it: one says two together each '
             'morning, the other says one in the morning and '
             'one at night. Both are certain. The prescription '
             'is at the other bench.',
             'Marcus must decide what to do when a finished-'
             'looking line turns out to have two doors.'],
  who=['Marcus Oyelaran', 'Petra Horakova'],
  facts=['The line is in grammar fine and looks complete.',
         'It carries two genuine readings, each reasonable.',
         'The prescriber meant exactly one of them.',
         'Guessing which is exactly what a label must never '
         'make a reader do.'],
  question='What does Marcus do with a line that has two '
           'readings?',
  questions=['Why is “both are certain” the dangerous part?',
             'Who settles which reading is meant — and how?',
             'What does the fixed line look like, for each '
             'possible meaning?'],
  words=['the direction line', 'ambiguous', 'to follow', 'to '
         'show', 'to leave out'],
  language=[('Seeing the two doors', ['Two tablets daily — '
                                      'together, or one '
                                      'twice?',
                                      'It looks finished and '
                                      'it is not.']),
            ('Closing one door', ['Check the prescription; '
                                  'never pick a door by '
                                  'feel.',
                                  'Take one tablet twice a '
                                  'day, morning and '
                                  'night.'])],
  how='In threes. Five minutes. Two people hold the two '
      'certain readings; the third must close one door '
      'without guessing.',
  point='You can treat an ambiguous line as unfinished: find '
        'which reading the prescriber meant, close the other '
        'door, and read the line once more as a stranger.',
  ask='Say the two readings aloud, then the single-door line '
      'for the meaning the prescription gives.',
  note='The line broke no grammar rule, which is the lesson: '
       'correctness is not the same as a single reading.',
  icons=['form', 'superimposed', 'tick', 'door'],
  ),
 dict(tier='C', title='The clever label nobody could follow',
  situation=['Proud of new vocabulary, a classmate writes: '
             'give out two tablets bd per oral route, '
             'topical warnings as per leaflet. Every word is '
             'correct. No patient could follow a line of it.',
             'Lina must keep the classmate’s pride and still '
             'say that a label the reader cannot follow has '
             'failed, however expert it sounds.'],
  who=['Lina Petrova'],
  facts=['The clever words are accurate and well learned.',
         'The reader is a patient, untrained, with nobody to '
         'ask.',
         'Plain language on a label is aiming correctly, not '
         'making it too simple.',
         'The same student’s bench notes should keep the '
         'clever words.'],
  question='How does Lina move the line from clever to '
           'followable without crushing the pride behind it?',
  questions=['Where do the clever words belong, if not on the '
             'label?',
             'What does “aiming correctly” mean for a label’s '
             'words?',
             'What is the plain version of this whole line?'],
  words=['the label', 'plain language', 'to follow', 'to '
         'tell', 'to leave out'],
  language=[('Honouring the learning', ['Those words are '
                                        'right — on the bench '
                                        'and in the record.',
                                        'The label has a '
                                        'different reader, '
                                        'that is all.']),
            ('Aiming at the patient', ['Take two tablets '
                                       'twice a day, by '
                                       'mouth.',
                                       'Plain here is more '
                                       'precise, not '
                                       'less.'])],
  how='In threes. Five minutes. One person is the proud '
      'classmate; the plain version must win without losing '
      'them.',
  point='You can separate the two readers: clever, precise words for the bench and the record; plain, followable words for the patient. That is aiming, not making it too simple.',
  ask='Say the sentence that respects the learning, and the '
      'plain line that a patient could actually follow.',
  note='The classmate is not wrong to know the words; they '
       'are wrong about the reader. The case fixes the aim, '
       'not the knowledge.',
  icons=['form', 'speech', 'person', 'tick'],
  ),
],

end_fig_title='THE LABEL, IN ONE PICTURE',
end_fig_steps=['The label is the one part of the visit that '
               'goes home — and it goes alone.',
               'Each line does one job: tells you, says, '
               'shows.',
               'The direction answers three questions: how '
               'much, how often, how.',
               'The how is the quiet one, and often the one '
               'that matters most.',
               'A finished line leaves only one reading open.',
               'Plain words beat clever ones, because the '
               'reader cannot ask.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'write for a tired stranger with nobody to ask — '
             'answer how much, how often and how.',
end_fig_cap='The whole of Unit 4 on one page.',

p1_recap=['You have met the lines of a label and the job each '
          'one does.',
          'You have met the idea under it all: the label goes '
          'home alone and must speak for itself.'],
p1_ask='Which of the three warm-up questions was hardest to '
       'answer in English?',
p1_icons=['form', 'pen', 'flash', 'tick'],
p2_recap=['Eight terms you can now use: the label, the '
          'direction line, the warning, the quantity, to tell, '
          'to show, to follow, to leave out.',
          'Ten sentences that read a label and turn a direction '
          'into words a patient can follow.'],
p2_ask='Which three of the eight terms would you need to '
       'describe one direction line?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p4_recap=['Tells you, says and shows are the label verbs, and '
          'they live with how much, how often, how.',
          'A direction answers all three questions, or it sends '
          'the patient into one as a guess.'],
p4_ask='Say what each line of the nearest label does, using '
       'tells, says or shows.',
p10_recap=['You can read a label line by line and turn a '
           'direction into one a patient can follow.',
           'You can write the card, the plain rewrite, and the '
           'quiet-how lines.',
           'Unit 6 writes the whole instruction in one '
           'sentence; Unit 8 checks the counting and measuring '
           'behind the quantity.'],
p10_ask='Turn the direction on your partner’s card into a '
        'label line from memory, answering all three '
        'questions.',
)

for _i, _pt in enumerate([
    'You now know what makes the label special: it goes home '
    'alone, and must answer every question in time.',
    'You now know the turn from direction to label — and the '
    'how, the question most easily left out.',
    'You now know the risk of the line that reads two ways, '
    'where both readers feel sure.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What is the one thing with nobody '\
                           'beside it, and what must it do?'
U['listening'][1]['ask'] = 'What three questions must a label '\
                           'line answer, and which is skipped?'
U['listening'][2]['ask'] = 'How can one correct line still be '\
                           'read two ways, and whose fault is it?'

for _i, _pt in enumerate([
    'You can read a label line by line and give each line its '
    'job.',
    'You can open a hiding line into one that answers all '
    'three questions.',
    'You can catch an ambiguous line and close the second '
    'door, without guessing.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The label must work alone: answer how much, how often and '
    'how, and leave one reading open.',
    'The same label in two kitchens matches only if it was '
    'finished before it left the building.',
    'Plain words beat clever ones on a label, because the '
    'reader cannot ask what they mean.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The card turns four questions into one followable line, and '
    'the how is the one most skipped.',
    'A plain rewrite answers all three questions and leaves no '
    'unclear word standing.',
    'The quiet how, given its own line, is where a label is '
    'most often saved or lost.']):
    U['writing'][_i]['point'] = _pt
