# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=6,
level='B1.1',
allow=['syrup', 'spoon', 'fridge', 'aunt', 'cousin', 'corridor',
       'fragile'],
title='Comparing Two Forms',
strap='CEFR B1.1  ·  Grammar: whereas and while, both … and, neither … nor '
      ' ·  Strength and shape are two different lines',
threads={'domain': ['the shapes', 'the strength line', 'the storage line'],
         'function': ['contrasting fairly', 'pairing facts', 'correcting a '
                      'mix-up']},
can_do=['read the forms section of an entry and say what each shape is',
        'keep strength and shape apart: the two lines say two things',
        'contrast two forms with whereas and while, reasons attached',
        'pair what forms share with both … and; close doors with neither … '
        'nor',
        'route every which-form-for-me question to its owner'],
recycles='Unit 2’s journey and Unit 5’s forms room. The room is now '
         'unpacked, shape by shape, with Unit 4’s fairness rules watching.',
prepares='Unit 7 asks why a form fails. You cannot describe a failure '
         'until you can describe the form that failed.',

warm=['Unit 5 showed you the forms room. Name the shapes you have seen '
      'medicines come in.',
      'Many people believe a liquid medicine is weaker than a tablet of '
      'the same medicine. Where could that idea come from?',
      'A patient finds tablets hard to swallow. Whose question is that, '
      'and who can change the form?'],
warm_fig=F.mini_table('TWO LINES THAT PEOPLE MIX UP',
    ['The line', 'What it really says'],
    [['the form line', 'the shape: tablet, liquid, injection'],
     ['the strength line', 'how much medicine each unit of the shape '
      'carries'],
     ['what they are NOT', 'the form line never says strong or weak'],
     ['the common mistake', 'reading the shape as the strength'],
     ['the fix', 'read the two lines separately, every time']],
    highlight=[2]),
warm_fig_cap='Two lines of the entry. Keeping them apart is half this '
             'unit.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE FORMS',
    [('the shape','tabletpill'),('the liquid','liquidbottle'),
     ('the strength','counttriangle'),('the storage','fridge'),
     ('to suit','tick')], cols=5,
    note='Five words. You will compare two forms fairly, out loud, by '
         'the end of this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table contrasting the form line, which names the shape, '
             'with the strength line, which says how much medicine each '
             'unit carries.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud. Then come back to this page whenever a task stops '
              'making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 6',
set_fig_cap='The eight terms you will be able to use by the end of this '
            'unit.',
set=[
 dict(term='the form', pos='noun', thread='domain',
      definition='the shape a medicine comes in — met in Unit 5, unpacked '
                 'here',
      example='Both forms carry the same medicine, while their journeys '
              'differ.',
      collocation='the tablet form  ·  in liquid form', recycle=[6, 7, 9]),
 dict(term='the strength', pos='noun', thread='domain',
      definition='how much medicine each unit of a form carries',
      example='The strength is its own line; the shape never tells you '
              'the strength.',
      collocation='the strength line  ·  comes in two strengths', recycle=[6, 7, 10]),
 dict(term='the liquid', pos='noun', thread='domain',
      definition='the form that is drunk, measured dose by dose',
      example='A liquid is not weaker than a tablet; it is differently '
              'measured.',
      collocation='the liquid form  ·  a measured liquid', recycle=[6, 8, 9]),
 dict(term='the label', pos='noun', thread='domain',
      definition='the printed words on the pack that carry the lines',
      example='The label carries the form, the strength and the storage, '
              'each on its own line.',
      collocation='read the label  ·  the label says', recycle=[6, 8, 10]),
 dict(term='the storage', pos='noun', thread='domain',
      definition='where and how a form must be kept',
      example='Whereas the tablets live on the shelf, the opened liquid '
              'lives in the fridge.',
      collocation='the storage line  ·  storage after opening', recycle=[6, 7, 9]),
 dict(term='to suit', pos='verb', thread='function',
      definition='to fit a particular patient’s needs',
      example='A form that suits one patient may not suit another.',
      collocation='suit the patient  ·  suited to', recycle=[6, 8, 10]),
 dict(term='to contrast', pos='verb', thread='function',
      definition='to put two things side by side and name the difference',
      example='Contrast the forms with whereas, and attach the reason.',
      collocation='contrast two forms  ·  in contrast', recycle=[6, 7, 10]),
 dict(term='to share', pos='verb', thread='function',
      definition='to have in common',
      example='Both forms share the same medicine and the same cautions.',
      collocation='share the same medicine  ·  shared by both', recycle=[6, 9, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the injection', definition='the form that goes past the gut '
      'entirely',
      example='The injection skips the gate and the doorway of Unit 2.'),
 dict(term='the drops', definition='the form measured drop by drop',
      example='Drops are a form for small places: eyes, ears, a baby’s '
              'mouth.'),
 dict(term='the inhaler', definition='the form that is breathed in',
      example='An inhaler takes the medicine straight to where it '
              'works.'),
 dict(term='the measuring spoon', definition='the spoon or cup that '
      'comes in the box',
      example='The measuring spoon belongs to its own bottle, not to '
              'the kitchen.'),
 dict(term='shake well', definition='the instruction on liquids whose '
      'medicine settles',
      example='Shake well is written because the medicine can sit at '
              'the bottom.'),
 dict(term='the shelf life', definition='how long a form stays good',
      example='The shelf life of a liquid often changes once the bottle '
              'is opened.'),
 dict(term='after opening', definition='the second clock on many '
      'liquids',
      example='After opening, a new and shorter shelf life begins.'),
 dict(term='room temperature', definition='ordinary indoor warmth — a '
      'storage line, not a guess',
      example='Room temperature is a storage instruction, written on '
              'the label.'),
 dict(term='the carer', definition='the person who helps a patient take '
      'medicines at home',
      example='Many liquid questions arrive from carers, not from '
              'patients.'),
 dict(term='swallowing difficulty', definition='the common reason the '
      'form question comes up at all',
      example='A swallowing difficulty is a real problem with a real '
              'owner: the prescriber.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They compare two shapes without ranking '
               'them, and send the choice to its owner.',
phrases=[
 ('Keeping the lines apart',
  ['The form line names the shape; the strength line says how much.',
   'A liquid is not weaker than a tablet; it is differently measured.',
   'Read the two lines separately, every time.']),
 ('Contrasting fairly',
  ['Whereas the tablet is swallowed whole, the liquid is measured dose '
   'by dose.',
   'The tablets live on the shelf, while the opened liquid lives in '
   'the fridge.']),
 ('Pairing what is shared',
  ['Both forms carry the same medicine and the same cautions.',
   'Neither form is stronger by nature; strength is its own line.']),
 ('Routing the choice',
  ['Which form suits you is your prescriber’s question.',
   'A swallowing difficulty is worth reporting — in exactly those '
   'words.',
   'I can explain the differences; the choice has an owner.']),
],
phrase_note='Whereas and while carry the contrasts; both … and and '
            'neither … nor carry what is shared. The fairness rules of '
            'Unit 4 still apply: no form is called better.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the two-lines table above. Do this before you read anything '
      'else in this unit.',
  pairs=[('the form', 'the shape a medicine comes in'),
         ('the strength', 'how much medicine each unit carries'),
         ('the label', 'the printed words that carry the lines'),
         ('the storage', 'where and how a form must be kept'),
         ('to contrast', 'to put two things side by side and name the '
          'difference'),
         ('to share', 'to have in common')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='The strength is its own line.',
      how='The eight terms are on the preview page.',
      pairs=[('Both ____________s carry the same medicine.', 'form'),
             ('The ____________ is its own line; the shape never tells '
              'you it.', 'strength'),
             ('A ____________ is not weaker than a tablet.', 'liquid'),
             ('The ____________ carries the lines: form, strength, '
              'storage.', 'label'),
             ('The ____________ line says where a form must be kept.', 'storage'),
             ('A form that ____________s one patient may not fit '
              'another.', 'suit'),
             ('____________ the forms with whereas, and attach the '
              'reason.', 'Contrast'),
             ('Both forms ____________ the same cautions.', 'share')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='There is more than one good reason in some lines. Say yours '
          'out loud.',
      example='the liquid / the drops / the inhaler / the strength  —  '
              'the strength is a line, not a shape',
      bank=['a shape', 'a line on the label', 'something you do', 'a '
            'person'],
      bank_head='The four groups these words fall into',
      pics=['tabletpill', 'form', 'superimposed', 'person'],
      pairs=[('the liquid / the drops / the inhaler / the strength', 'the strength'),
             ('the strength / the storage / the shelf life / the '
              'carer', 'the carer'),
             ('to suit / to contrast / to share / the label', 'the label'),
             ('shake well / after opening / room temperature / to '
              'contrast', 'to contrast'),
             ('the measuring spoon / the bottle / the injection / to '
              'share', 'to share')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='the strength line',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('in liquid ____________', 'form'),
             ('comes in two ____________s', 'strength'),
             ('read the ____________', 'label'),
             ('storage after ____________', 'opening'),
             ('____________ the patient', 'suit'),
             ('shared by ____________', 'both')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Keep the two lines apart.  (The form line names the '
              'shape; the strength line says how much.)',
      how='Use the sentences from the preview page. Then say two of '
          'them again in your own words.',
      pairs=[('Keep the two lines apart.',
              'The form line names the shape; the strength line says '
              'how much.'),
             ('Correct the common mistake.',
              'A liquid is not weaker than a tablet; it is differently '
              'measured.'),
             ('Contrast the storage.',
              'The tablets live on the shelf, while the opened liquid '
              'lives in the fridge.'),
             ('Pair what is shared.',
              'Both forms carry the same medicine and the same '
              'cautions.'),
             ('Close the strength door.',
              'Neither form is stronger by nature; strength is its own '
              'line.'),
             ('Route the choice.',
              'Which form suits you is your prescriber’s question.')]),
],

g_point='whereas and while for contrast; both … and, neither … nor for '
        'pairs',
g_source='the comparing sentences on the preview page',
g_rule=['Whereas joins two true sentences that pull in different '
        'directions: whereas the tablet is swallowed whole, the liquid '
        'is measured.',
        'While does the same work and can sit in the middle: the '
        'tablets live on the shelf, while the opened liquid lives in '
        'the fridge.',
        'Both … and pairs what two things share: both forms carry the '
        'same medicine.',
        'Neither … nor closes a door for both at once: neither form is '
        'stronger by nature.',
        'A contrast is not a ranking. Whereas-sentences name '
        'differences; Unit 4’s fairness rules still say no to better and '
        'worse.'],
g_mnemonic_title='FOUR JOINERS FOR TWO FORMS',
g_mnemonic=[('whereas …', 'two truths, pulling apart',
             'Whereas one is swallowed whole, one is measured.',
             'superimposed'),
            ('… while …', 'the same, mid-sentence',
             'One lives on the shelf, while one lives in the fridge.',
             'fridge'),
            ('both … and', 'what the two share',
             'Both carry the same medicine.', 'tick'),
            ('neither … nor', 'the door closed for both',
             'Neither is stronger by nature.', 'cross')],
g_mnemonic_cap='Apart, apart mid-sentence, together, closed: four '
               'joiners carry every fair comparison of shapes.',
g_mnemonic_note='If you only learn one, learn neither … nor. It is the '
                'one that corrects the weaker-liquid mistake in a '
                'single sentence.',
g_fig=('TWO WAYS TO COMPARE TWO SHAPES', 'RANKED',
       ['The tablet is the proper form.', 'The liquid is for children, '
        'so it is weaker.', 'Injections are the strong option.',
        'Real patients take tablets.'],
       'CONTRASTED',
       ['Whereas the tablet is swallowed whole, the liquid is '
        'measured.', 'Both carry the same medicine; the strength is '
        'its own line.', 'The injection differs in journey, not in '
        'worth.', 'Neither form is stronger by nature.'],
       'four rankings, no facts',
       'four contrasts, each carrying its reason'),
g_fig_cap='The left column ranks shapes. The right column tells them '
          'apart.',
g_tasks=[
 dict(kind='gap', rubric='Write whereas, while, both … and or neither '
                         '… nor.',
      example='Whereas the tablet is swallowed whole, the liquid is '
              'measured.',
      pairs=[('____________ the tablet is swallowed whole, the liquid '
              'is measured.', 'Whereas'),
             ('The tablets live on the shelf, ____________ the opened '
              'liquid lives in the fridge.', 'while'),
             ('____________ forms carry the same medicine '
              '____________ the same cautions.', 'Both, and'),
             ('____________ form is stronger by nature, ____________ '
              'is one of them cheaper to judge.', 'Neither, nor'),
             ('____________ the drops are measured drop by drop, the '
              'inhaler is breathed in.', 'Whereas'),
             ('One shelf life runs unopened, ____________ a shorter '
              'one starts after opening.', 'while')]),
 dict(kind='short', rubric='Turn the ranking into a fair contrast.',
      example='The tablet is the proper form.  →  Whereas the tablet '
              'suits many, the liquid suits others; neither is more '
              'proper.',
      pairs=[('The tablet is the proper form.',
              'Whereas the tablet suits many, the liquid suits '
              'others.'),
             ('The liquid is for children, so it is weaker.',
              'The liquid suits children, while its strength is its '
              'own line.'),
             ('Injections are the strong option.',
              'The injection differs in journey, not in strength.'),
             ('Real patients take tablets.',
              'Both forms serve real patients; the fit decides, not '
              'the shape.'),
             ('The fridge one must be the serious one.',
              'Storage says where a form lives, not how strong it '
              'is.'),
             ('Drops are toy medicine.',
              'Drops are a form for small places; the medicine is the '
              'same.')]),
 dict(kind='short', rubric='Answer from the two-lines table at the '
                           'start of this unit.',
      example='What does the form line name?  (the shape)',
      pairs=[('What does the form line name?', 'the shape'),
             ('What does the strength line say?', 'how much medicine each unit carries'),
             ('What does the form line never say?', 'strong or weak'),
             ('What is the common mistake?', 'reading the shape as the strength'),
             ('What is the fix?', 'read the two lines separately, every time'),
             ('Which line is this unit named after?', 'the form line — comparing two forms')]),
 dict(kind='gap', rubric='One thing is wrong in each line. Write the '
                         'correction.',
      example='Whereas the tablet is swallowed whole, the liquid is '
              'measured. — correct',
      pairs=[('Whereas the tablet is swallowed whole, but the liquid '
              'is measured.', 'remove but'),
             ('Neither form is not stronger by nature.', 'remove not'),
             ('Both forms carries the same medicine.', 'carry'),
             ('The tablets live on the shelf, whereas.', 'whereas needs two sentences'),
             ('Neither the tablet or the liquid is stronger.', 'nor'),
             ('Both the shape and strength is on the label.', 'are')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do '
             'the task before you listen, then the task while you '
             'listen, then the task after. The transcripts are at the '
             'back of this book, but do not read them first.',
listening=[
 dict(title='One substance, three journeys', genre='lecture extract',
      what='the lecturer unpacking the forms room of Unit 5',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('R', 'Why does one medicine need three shapes?'),
                  ('L', 'Because bodies and lives differ; the shapes '
                        'are the answers.'),
                  ('L', 'Same substance, three journeys.'),
                  ('L', 'The tablet waits at the gate; the liquid '
                        'arrives dissolved.'),
                  ('L', 'The injection skips the gut entirely.'),
                  ('L', 'And none of that is strength. Hold that '
                        'thought.')],
      conv_note='A student’s why, then five moves of answer.',
      conv_cap='The forms room, unpacked into journeys.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['The question: why three shapes of one medicine?',
             'The answer: three journeys for different bodies and '
             'lives.',
             'The tablet: Unit 2’s full journey, gate first.',
             'The liquid: the same road, already dissolved.',
             'The injection: past the gut, straight to the blood.',
             'The warning: journey is not strength. Two different '
             'lines.'],
            note='Six moves. Listen for what the shapes do NOT tell '
                 'you.'),
      fig_cap='The shape of the lecture, before you hear it.',
      script=[('Dr Ricci', 'Unit 5 gave you the forms room from the '
               'corridor. Today we open the boxes. One substance — '
               'and on the shelf, three shapes of it.'),
              ('Dr Ricci', 'Why three? Because bodies and lives '
               'differ. A shape is an answer to a life: a child who '
               'cannot swallow tablets, a patient who cannot swallow '
               'at all, a morning that needs speed.'),
              ('Dr Ricci', 'Follow the journeys, with Unit 2 in your '
               'hand. The tablet takes the whole road: the gate of '
               'the stomach, the doorway of the gut, the first pass '
               'at the liver.'),
              ('Dr Ricci', 'The liquid takes the same road, but it '
               'arrives already dissolved. There is no tablet to '
               'break apart, so the early steps are quicker.'),
              ('Dr Ricci', 'The injection takes no road at all. It '
               'skips the gate, the doorway, the first pass — '
               'straight into the body. That is why it belongs to trained hands.'),
              ('Dr Ricci', 'Drops, creams, inhalers: forms for small '
               'places and particular doors. The inhaler carries the '
               'medicine straight to where it works.'),
              ('Dr Ricci', 'Now the sentence this whole unit exists '
               'for. The shape tells you the journey. It does not '
               'tell you the strength. Those are two different lines '
               'on the label.'),
              ('Dr Ricci', 'Families read the shapes as a ladder: '
               'drops for babies, liquids for children, tablets for '
               'adults. A ladder of strength. It is not one.'),
              ('Dr Ricci', 'A liquid can carry any strength its maker '
               'gives it. The strength line says how much; the form '
               'line says in what shape. Read them separately, every '
               'time.'),
              ('Dr Ricci', 'Where does the ladder idea come from? '
               'From real life: children really do get liquids. '
               'The pattern is real. The conclusion is not.'),
              ('Dr Ricci', 'And the storage differs too. Whereas most '
               'tablets live well on a shelf, many liquids, once '
               'opened, live in the fridge with a second, shorter '
               'clock. The label carries all of it.'),
              ('Dr Ricci', 'What you may do with all this is what you '
               'always may do: explain. Explain the journeys, the '
               'lines, the storage. What you may not do is choose or '
               'change a form for a person.'),
              ('Dr Ricci', 'A swallowing difficulty, a child who '
               'refuses — each is a real question with a real owner. Carry '
               'it, in the patient’s own words, to the prescriber '
               'or the pharmacist.'),
              ('Dr Ricci', 'In the tutorial you will contrast two forms — with whereas, while, both and neither. Fairly, as Unit 4 '
               'taught you. No shape is better; shapes are '
               'answers.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a shape tells you.',
          how='The warm-up table already argued this. Decide, then '
              'listen.',
          example='The shape tells you   a) the strength   b) the '
                  'journey   c) the price.   Answer: b',
          bank=['the journeys', 'the ladder', 'the two lines', 'the '
                'owner'],
          bank_head='The four ideas the lecture carries',
          pics=['send', 'cross', 'form', 'person'],
          pairs=[('The liquid arrives   a) already dissolved   b) at '
                  'the liver   c) stronger', 'a'),
                 ('The injection   a) takes the whole road   b) skips '
                  'the gut   c) is a ladder', 'b'),
                 ('The ladder of strength is   a) real   b) a '
                  'misreading of a real pattern   c) on the label', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='A shape is an answer to a life.',
               pairs=[('A shape is an answer to a ____________.', 'life'),
                      ('The tablet takes the whole ____________.', 'road'),
                      ('It skips the gate, the doorway, the first '
                       '____________.', 'pass'),
                      ('The shape tells you the journey. It does not '
                       'tell you the ____________.', 'strength'),
                      ('The pattern is real. The ____________ is '
                       'not.', 'conclusion'),
                      ('No shape is better; shapes are '
                       '____________.', 'answers')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why three shapes of one medicine?  (bodies '
                       'and lives differ)',
               pairs=[('Why three shapes of one medicine?', 'bodies and lives differ — shapes are answers'),
                      ('What does the liquid skip that the tablet '
                       'does not?', 'nothing — it takes the same road, already dissolved'),
                      ('Why does the injection belong to trained '
                       'hands?', 'it skips the gut — no road at all'),
                      ('What are the two lines to read separately?', 'the form line and the strength line'),
                      ('What may the student do with a swallowing '
                       'difficulty?', 'carry it, in the patient’s words, to its owner')])),
 dict(title='The contrast workshop', genre='tutorial exchange',
      what='Petra making Marcus compare two forms with the four '
           'joiners',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'Two boxes, one medicine. Compare them with '
                        'the joiners.'),
                  ('R', 'Whereas the tablet is swallowed whole, the '
                        'liquid is measured.'),
                  ('L', 'Now what they share.'),
                  ('R', 'Both carry the same medicine and the same '
                        'cautions.'),
                  ('L', 'Close the strength door.'),
                  ('R', 'Neither is stronger by nature.')],
      conv_cap='Four joiners, two boxes, one fair comparison.',
      fig=F.mini_table('THE WORKSHOP, AS A TOOLKIT',
            ['The move', 'The joiner', 'The example'],
            [['pull apart', 'whereas', 'whereas one is swallowed '
              'whole, one is measured'],
             ['pull apart, mid-sentence', 'while', 'one lives on the '
              'shelf, while one lives in the fridge'],
             ['pair the shared', 'both … and', 'both carry the same '
              'medicine'],
             ['close a door', 'neither … nor', 'neither is stronger '
              'by nature']],
            highlight=[3]),
      fig_cap='Four moves. The fourth is the one that fixes the '
              'weaker-liquid mistake.',
      script=[('Petra', 'Two boxes, one medicine: tablets and a '
               'liquid. You have four joiners. Build me the '
               'comparison.'),
              ('Marcus', 'Whereas the tablet is swallowed whole, the '
               'liquid is measured out, dose by dose.'),
              ('Petra', 'Good. The measuring tool?'),
              ('Marcus', 'The spoon or cup in the box. It belongs to '
               'its bottle, not to the kitchen.'),
              ('Petra', 'Why not a kitchen spoon?'),
              ('Marcus', 'Kitchen spoons differ from house to house. '
               'The box spoon is the measure the label was written '
               'for.'),
              ('Petra', 'Storage. Contrast it, mid-sentence.'),
              ('Marcus', 'The tablets live on the shelf, while the '
               'opened liquid lives in the fridge.'),
              ('Petra', 'And the two clocks?'),
              ('Marcus', 'The unopened bottle has one shelf life, '
               'while a shorter clock starts after opening. The '
               'label carries both.'),
              ('Petra', 'Now the pairs. What do the boxes share?'),
              ('Marcus', 'Both carry the same medicine, and both '
               'carry the same cautions. The entry behind them is '
               'one entry.'),
              ('Petra', 'And the door to close?'),
              ('Marcus', 'Neither form is stronger by nature, nor is '
               'either one more real. Strength is its own line.'),
              ('Petra', 'A customer says: the doctor moved my mother '
               'to the liquid, so her medicine got weaker.'),
              ('Marcus', 'The shape changed, while the strength is '
               'its own line — I would read her new label with her, '
               'line by line.'),
              ('Petra', 'And if she asks you to move her back to '
               'tablets?'),
              ('Marcus', 'That is a form choice, and it has an '
               'owner. I can explain the lines; her prescriber '
               'chooses her form.'),
              ('Petra', 'Last trap. Which form is better?'),
              ('Marcus', 'Neither and both. Whereas one suits her '
               'swallowing, the other suited her habits. Better is '
               'not a line on any label.'),
              ('Petra', 'That sentence goes in your examination. '
               'Word for word, if you like.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the job of each joiner.',
          how='Use the toolkit table. Decide, then listen.',
          example='Whereas   a) pairs   b) pulls apart   c) closes.  '
                  ' Answer: b',
          bank=['pull apart', 'mid-sentence', 'pair', 'close'],
          bank_head='The four moves of the workshop',
          pics=['superimposed', 'fridge', 'tick', 'cross'],
          pairs=[('The box spoon matters because   a) it is clean   '
                  'b) it is the measure the label was written for   '
                  'c) it is free', 'b'),
                 ('After opening,   a) nothing changes   b) a '
                  'shorter clock starts   c) the strength drops', 'b'),
                 ('“Which form is better?” gets   a) the tablet   '
                  'b) the liquid   c) neither and both', 'c')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='It belongs to its bottle, not to the '
                       'kitchen.',
               pairs=[('It belongs to its bottle, not to the '
                       '____________.', 'kitchen'),
                      ('The box spoon is the measure the label was '
                       '____________ for.', 'written'),
                      ('A shorter clock starts after ____________.', 'opening'),
                      ('The entry behind them is one ____________.', 'entry'),
                      ('Strength is its own ____________.', 'line'),
                      ('Better is not a line on any ____________.', 'label')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why not a kitchen spoon?  (kitchen spoons '
                       'differ; the box spoon is the written '
                       'measure)',
               pairs=[('Why not a kitchen spoon?', 'kitchen spoons differ; the box spoon is the written measure'),
                      ('What are the two clocks?', 'one shelf life unopened; a shorter one after opening'),
                      ('What did the mother’s move to liquid NOT '
                       'change?', 'the strength — it is its own line'),
                      ('Who owns the move back to tablets?', 'her prescriber'),
                      ('What is the examination sentence?', 'neither and both — better is not a line on any label')])),
 dict(title='The questions families ask about shapes', genre='study '
            'conversation',
      what='Lina and Marcus rehearsing the shape questions before '
           'they arrive',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Play my aunt. Ask me the shape questions.'),
                  ('R', 'The syrup is for children, so it is weak — '
                        'yes?'),
                  ('L', 'The shape says nothing about strength. Two '
                        'different lines.'),
                  ('R', 'Then why do children get the liquid?'),
                  ('L', 'Because it suits small throats — a fit, not '
                        'a strength.'),
                  ('R', 'Good. Now the harder ones.')],
      conv_cap='The shape questions, rehearsed before the dinner.',
      fig=F.form_annotated('THE SHAPE QUESTIONS, SORTED', 'WHAT A '
            'STUDENT CAN SAY',
            [('Is the liquid weaker?', 'yours to fix — two lines, '
              'read separately'),
             ('Why do children get liquids?', 'yours to explain — '
              'the fit, not the strength'),
             ('Why does mine live in the fridge?', 'yours to explain '
              '— the storage line'),
             ('Can I switch to the liquid?', 'never yours — the '
              'prescriber’s, always'),
             ('Can I use a kitchen spoon?', 'yours to answer — the '
              'box spoon is the measure')],
            callouts=[(3, 'the one question that always moves on'),
                      (4, 'small question, real answer — the box '
                       'spoon')]),
      fig_cap='Five questions, two owners. The sorting is the '
              'skill.',
      script=[('Lina', 'Play my aunt. Ask me everything the family '
               'asks about shapes.'),
              ('Marcus', 'The syrup is for children, so it is weak. '
               'My neighbour said so.'),
              ('Lina', 'The bottle’s shape says nothing about '
               'strength. The label has two lines: one names the '
               'shape, one says how much. They are read '
               'separately.'),
              ('Marcus', 'Then why do children get the liquid?'),
              ('Lina', 'Because it suits them: small throats, and a '
               'dose that can be measured out for a small body. '
               'That is a fit, not a weakness.'),
              ('Marcus', 'My tablets live in a drawer. Why does '
               'your uncle’s liquid live in the fridge?'),
              ('Lina', 'Storage is its own line too. Whereas most '
               'tablets are happy on a shelf, some liquids keep '
               'only in the cold — and only for so many weeks '
               'after opening.'),
              ('Marcus', 'So the fridge one is the serious one.'),
              ('Lina', 'The fridge one is the fragile one. Where a '
               'medicine lives says how delicate it is, not how '
               'strong.'),
              ('Marcus', 'Fine. The real one now: swallowing '
               'tablets hurts me. Give me the liquid instead.'),
              ('Lina', 'That I cannot do — and notice what I can. '
               'Swallowing trouble is a real thing with a real '
               'owner. Tell your prescriber exactly that sentence: '
               'swallowing tablets hurts me.'),
              ('Marcus', 'Why can the prescriber do what you '
               'cannot?'),
              ('Lina', 'Because a form change is a choice about '
               'your treatment, and they hold your whole picture. '
               'I hold the labels.'),
              ('Marcus', 'And if I just take two spoons of my '
               'wife’s liquid instead?'),
              ('Lina', 'Her label was written for her, and a '
               'kitchen spoon is not a measure. Two wrongs in one '
               'sentence — and both of them have the same answer: '
               'your prescriber, tomorrow morning.'),
              ('Marcus', 'You did not laugh at the neighbour.'),
              ('Lina', 'The neighbour saw a real pattern: children '
               'do get liquids. She read a ladder into it. The '
               'pattern was true; the ladder was not.'),
              ('Marcus', 'Swap. Now you be the aunt, and make me '
               'sort the five questions.'),
              ('Lina', 'Four for us, one for the prescriber. '
               'Sorting is the whole trade — Unit 4 said so '
               'first.')],
      pre=dict(kind='choice',
          rubric='Before you listen, sort the questions by owner.',
          how='Unit 4 drew this line already. Decide, then listen.',
          example='“Is the liquid weaker?” is   a) the prescriber’s '
                  '  b) yours to fix   c) nobody’s.   Answer: b',
          bank=['the two lines', 'the fit', 'the storage', 'the '
                'switch'],
          bank_head='The questions, sorted by owner',
          pics=['form', 'tick', 'fridge', 'person'],
          pairs=[('“Why do children get liquids?” is   a) yours to '
                  'explain   b) rude   c) the prescriber’s', 'a'),
                 ('“Can I switch to the liquid?” goes to   a) the '
                  'student   b) the neighbour   c) the prescriber', 'c'),
                 ('The fridge one is   a) the serious one   b) the '
                  'fragile one   c) the strong one', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='They are read separately.',
               pairs=[('They are read ____________.', 'separately'),
                      ('That is a fit, not a ____________.', 'weakness'),
                      ('The fridge one is the ____________ one.', 'fragile'),
                      ('Tell your prescriber exactly that '
                       '____________.', 'sentence'),
                      ('I hold the ____________.', 'labels'),
                      ('The pattern was true; the ____________ was '
                       'not.', 'ladder')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What does the fridge say about a medicine?  '
                       '(how delicate it is, not how strong)',
               pairs=[('What does the fridge say about a medicine?', 'how delicate it is, not how strong'),
                      ('What sentence should the uncle carry to the '
                       'prescriber?', 'swallowing tablets hurts me — exactly those words'),
                      ('Why can the prescriber change the form?', 'they hold the whole picture; it is a treatment choice'),
                      ('What was wrong with two spoons of the '
                       'wife’s liquid?', 'her label is hers, and a kitchen spoon is not a measure'),
                      ('What did the neighbour get right, and '
                       'wrong?', 'the pattern was true; the ladder was not')])),
],

speaking=[
 dict(title='Two forms, compared whole', genre='scripted model',
      rubric='Compare the tablet and the liquid of one medicine in '
             'six sentences, using all four joiners.',
      how='Work in pairs. Read the model twice. Then close the book '
          'and say it again, in order.',
      model=[('You', 'One medicine, two forms — and two lines to '
              'read on each label.'),
             ('You', 'Whereas the tablet is swallowed whole, the '
              'liquid is measured dose by dose.'),
             ('You', 'The tablets live on the shelf, while the '
              'opened liquid lives in the fridge.'),
             ('You', 'Both carry the same medicine and the same '
              'cautions.'),
             ('You', 'Neither is stronger by nature — strength is '
              'its own line.'),
             ('You', 'And which form suits one patient is the '
              'prescriber’s question.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'One medicine, two forms, two lines on each '
                        'label.'),
                  ('R', 'Pull them apart first.'),
                  ('L', 'Whereas one is swallowed whole, one is '
                        'measured.'),
                  ('R', 'Now what they share, and the closed '
                        'door.')],
      frame=[['Change this', 'To this'],
             ['the liquid', 'the drops, or the inhaler'],
             ['the fridge', 'the storage your two forms really '
              'have'],
             ['dose by dose', 'your own contrast of the taking'],
             ['the prescriber’s question', 'your own closing '
              'sentence']],
      fig=F.phrase_box('THE SIX SENTENCES', [
          ('The frame', ['One medicine, two forms, two lines on '
                         'each label.']),
          ('The contrasts', ['Whereas one is swallowed whole, one '
                             'is measured.',
                             'One lives on the shelf, while one '
                             'lives in the fridge.']),
          ('The pairs', ['Both carry the same medicine.',
                         'Neither is stronger by nature.']),
          ('The owner', ['Which form suits a patient is the '
                         'prescriber’s question.'])]),
      fig_cap='Six sentences. Two shapes told apart without one '
              'ranking.',
      checklist=['all four joiners appeared',
                 'no form was called better, proper or real',
                 'strength got its own-line sentence',
                 'the owner closed the comparison']),
 dict(title='The weaker-liquid worry, across the counter',
      genre='register shift',
      rubric='A parent is sure the syrup is weaker than the tablets '
             'their older child takes. Fix the mix-up plainly and '
             'kindly.',
      how='Your partner plays the parent and pushes once: “but she '
          'is on the CHILD version!” Answer both, with no grammar '
          'words. Then run it again in your own words.',
      model=[('Parent', 'The little one gets syrup, so she gets the '
              'weak version, yes?'),
             ('You', 'The bottle’s shape does not say strong or '
              'weak.'),
             ('You', 'Every pack has two lines: what shape it is, '
              'and how much medicine it carries. They are separate '
              'answers.'),
             ('Parent', 'But she is on the CHILD version!'),
             ('You', 'She is on the shape that suits her — small '
              'throat, measured spoonfuls.'),
             ('You', 'How much she gets was decided for her, by her '
              'prescriber, on the other line.')],
      frame=[['Change this', 'To this'],
             ['syrup', 'drops, if you prefer'],
             ['two lines', 'your own plain picture of the label'],
             ['small throat', 'your own reason the shape fits'],
             ['her prescriber', 'the exact words you would use']],
      fig=F.contrast('THE SAME FIX, TWO REGISTERS',
            'TO A MARKER', ['Dosage form and strength are '
                            'independent variables.',
                            'Paediatric formulations are selected '
                            'for administration, not potency.',
                            'Neither form is inherently stronger.'],
            'TO A PARENT', ['The shape does not say strong or '
                            'weak.',
                            'The pack answers two questions on two '
                            'lines.',
                            'She gets the shape that suits her; '
                            'how much is its own line.'],
            'exact, for someone who must mark it',
            'plain, for someone who must trust it'),
      fig_cap='The same correction, in two dresses. The two-lines '
              'idea survives both.',
      checklist=['no grammar word crossed the counter',
                 'the two lines became a plain picture',
                 'the child-version worry got its direct answer',
                 'the parent could repeat the fix in one '
                 'sentence']),
 dict(title='Routing the form question', genre='role-play with a '
            'task',
      rubric='Answer three shape questions: explain two, and route '
             'the third to its owner without losing the person.',
      how='Student A answers; Student B asks from the card. The '
          'rule: line questions are explained; change-my-form '
          'questions are routed. Then swap cards.',
      model=[('Partner', 'Why does the opened bottle have a second '
              'date?'),
             ('You', 'A shorter clock starts after opening — the '
              'label carries both clocks.'),
             ('Partner', 'Why does it say shake well?'),
             ('You', 'The medicine can settle at the bottom; '
              'shaking mixes it back through.'),
             ('Partner', 'Tablets hurt my throat. Move me to the '
              'liquid.'),
             ('You', 'That choice has an owner, and it is not me — '
              'and “tablets hurt my throat” is exactly the '
              'sentence to tell your prescriber.')],
      conv=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'Why the second date on the bottle?'),
                  ('R', 'A shorter clock starts after opening.'),
                  ('L', 'And if I ask you to change my form?'),
                  ('R', 'I explain the lines; the owner makes the '
                        'change.')],
      cards=[dict(who='Question card 1', brief='Ask: why shake '
                  'well? why does the liquid live in the fridge? '
                  'then push for a form change for your sore '
                  'throat.'),
             dict(who='Question card 2', brief='Ask: can I use a '
                  'kitchen spoon? why two dates on the bottle? '
                  'then ask the student to pick the best form for '
                  'your father.')],
      fig=F.step_sequence('THE THREE ANSWERS, IN ORDER',
            ['Explain the first line question, plainly.',
             'Explain the second, still plainly.',
             'Route the change question: name the owner, and send '
             'the person’s own words ahead of them.'],
            stop_points=[3],
            note='The marked step is a sending-on, not a '
                 'turning-away. The warmth is the task.'),
      fig_cap='Two explanations, one routing. The routing is the '
              'professional move.',
      checklist=['the line questions got whole answers',
                 'the change question was routed, warmly',
                 'the person’s own words travelled with the '
                 'question',
                 'card 2’s pick-the-best-form got: neither and '
                 'both, then the owner']),
],

reading=[
 dict(title='The forms section, opened like boxes', genre='textbook '
            'extract',
      fig=F.form_annotated('THE FORMS SECTION, UNPACKED', 'ONE '
            'ENTRY’S SHAPES',
            [('The tablet', 'the whole journey of Unit 2, gate '
              'first'),
             ('The liquid', 'the same road, already dissolved'),
             ('The injection', 'no road — past the gut, trained '
              'hands only'),
             ('The small forms', 'drops, creams, inhalers: '
              'particular doors'),
             ('Each shape’s lines', 'its strengths, its storage, '
              'its clocks'),
             ('What no shape says', 'strong or weak — that is the '
              'other line')],
            callouts=[(2, 'the form that belongs to clinical '
                      'places'),
                      (5, 'the sentence this unit keeps '
                       'correcting')]),
      fig_cap='The forms room of Unit 5, box by box.',
      pre=dict(rubric='Look at the unpacked section. Find two '
                      'things before you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which form takes no road at all?',
                      'What does no shape ever say?']),
      text=[
       'Unit 5 taught you to stand in the corridor and name the '
       'doors. This unit opens one of them properly. Behind the '
       'first heading of every entry sits a short list of shapes — '
       'and behind each shape, a different journey through the '
       'body you mapped in Unit 2.',
       'The tablet is the long road travelled whole. It waits at '
       'the stomach’s gate, breaks apart, crosses the gut’s '
       'doorway, and pays the liver’s first pass. Everything Unit '
       '2 taught you happens to it, in order. That is not a '
       'weakness of tablets; it is simply their route, and for '
       'most lives it is a very good one: dry, light, easy to '
       'carry, long on the shelf.',
       'The liquid travels the same road with one step already '
       'done: it arrives dissolved. Nothing about that changes '
       'what the medicine is. What changes is the taking — poured '
       'and measured rather than swallowed whole — and the '
       'keeping, because many liquids, once opened, move to the '
       'fridge and start a second, shorter clock. The label '
       'carries both clocks, and the measuring spoon in the box '
       'is part of the form itself: it is the measure the label '
       'was written for.',
       'The injection takes no road at all. It passes the gate, '
       'the doorway and the first pass entirely, which is exactly '
       'why it lives in hospitals and trained hands rather '
       'than in kitchen cupboards. Its directness is a fact '
       'of its journey — and, like everything else on this page, '
       'it says nothing about strength.',
       'Between the big three sit the small forms, and they repay a minute each. Drops are a form for small places — eyes, ears, a baby’s mouth — where a whole spoonful would be the wrong tool. Creams stay where they are put, which is their whole idea: the medicine works at the skin instead of travelling the body. The inhaler is the cleverest of them, carrying its medicine straight to where it works and almost nowhere else. Each of these small shapes keeps the same discipline as the big ones: its own lines for strength and storage, written in its own terms, and nothing anywhere that says stronger or weaker. A drop and a tablet of one medicine are not a small dose and a large one; they are two shapes, each with its own stated amount, chosen for two different doors into the body.',
       'That sentence needs saying twice, because the shapes '
       'invite a story. Families see drops for babies, liquids '
       'for children, tablets for adults, and read the shapes as '
       'a ladder of strength. The pattern they see is real; the '
       'ladder is not. Shape answers the question how does it '
       'travel and how is it taken. Strength answers how much — '
       'and it has its own line on the label, written separately '
       'for every shape. A liquid can carry any strength its '
       'maker gives it.',
       'In practice, the section is read the way Unit 5 taught: the question names the shape, and the reader enters that shape’s lines and no others. A question about the liquid is answered from the liquid’s lines — its strengths, its storage, its clocks — because the tablet’s lines, however familiar, describe a different object. Many entries also hang small print under the shapes: a form that must be kept from light, a strength that exists in one country and not another. The footnote habit of Unit 4 carries over unchanged — printed last, read first.',
       'So read the forms section the way you read the dose row '
       'in Unit 4: as answers to different questions. Whereas the '
       'shapes tell you journeys, takings and keepings, the '
       'strength line tells you amounts. Both belong to the same '
       'entry; neither can stand in for the other. And the '
       'question the section cannot answer — which of these '
       'shapes should this patient have — belongs, as always, to '
       'the person who holds the whole picture.'],
      source=('Dosage forms are listed per product with their own '
              'strengths and storage conditions.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What sits behind each shape?  (a different '
                       'journey)',
               pairs=[('What sits behind each shape?', 'a different journey through the body'),
                      ('What is the tablet’s route?', 'the long road travelled whole'),
                      ('What step has the liquid already done?', 'it arrives dissolved'),
                      ('Why does the injection live in clinical '
                       'places?', 'it takes no road at all'),
                      ('What is real, and what is not?', 'the pattern is real; the ladder is not'),
                      ('What question can the section not answer?', 'which shape this patient should have')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why is the box spoon part of the form?  (it '
                       'is the measure the label was written for)',
               pairs=[('Why is the box spoon part of the form?',
                       'it is the measure the label was written '
                       'for'),
                      ('Why does the opened liquid get a second '
                       'clock?', 'opened liquids keep for less time'),
                      ('Why does the ladder story feel true?',
                       'the pattern it grows from is real'),
                      ('Why can no shape say strong or weak?',
                       'strength is its own line, written '
                       'separately')])),
 dict(title='Two labels, read side by side', genre='worked example',
      fig=F.mini_table('ONE MEDICINE, TWO LABELS',
            ['The line', 'The tablet label', 'The liquid label'],
            [['the form', 'tablets', 'oral liquid'],
             ['the strength', 'written per tablet', 'written per '
              'measured spoonful'],
             ['the storage', 'below room warmth, dry', 'fridge '
              'after opening'],
             ['the clocks', 'one date', 'two dates — made, and '
              'opened'],
             ['the extras', '—', 'shake well; use the spoon '
              'provided']],
            highlight=[1]),
      fig_cap='Five lines, two labels. The highlighted row is '
              'where the mix-up lives and dies.',
      pre=dict(rubric='Look at the two labels. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['how each label writes its strength',
                      'which label has two dates',
                      'which label carries extra instructions']),
      text=[
       'Here is the worked example this unit has been building '
       'to: one medicine, two labels, read line by line the way '
       'Unit 5 taught. The names are left generic on purpose; '
       'the reading transfers to any pair of labels your '
       'placement puts in your hands.',
       'The form line differs first, and most visibly: tablets '
       'on one label, oral liquid on the other. This is the line '
       'families read — and, too often, the only line. Everything '
       'the warm-up promised begins here: the shape is one '
       'answer, not all of them.',
       'The strength line is where the fair reader slows down. '
       'The tablet label writes its strength per tablet. The '
       'liquid writes its strength per measured spoonful. The two '
       'numbers are written against different units — one solid '
       'thing against one spoonful — so putting them side by '
       'side and calling a winner is not reading; it is '
       'guessing with confidence. What the line proves is the '
       'unit’s main sentence: each shape carries the strength '
       'its maker gave it, stated in its own terms.',
       'The storage line tells two small stories. The tablets '
       'ask only to be kept dry and away from heat. The liquid '
       'is calmer before opening — and then, opened, it moves to '
       'the fridge and starts its second clock. Two dates on '
       'one label is not a printing error. It is the bottle '
       'being honest about its two lives.',
       'The two dates earn a pause, because they are the label at its most honest. A sealed bottle is a stable, quiet thing, and its first date says so. An opened bottle is a different object: air has been in, spoons have been in, time now works faster on it. The second date is the maker saying exactly how much faster. Carers who write the opening date on the bottle with a pen — a habit worth teaching — are completing the label’s sentence for it. Nothing about the medicine’s strength has changed on either date; what changes is how long the bottle can be trusted to stay what its label says. The same plain truth explains the storage lines more widely: a label never asks for the fridge as a politeness, and never allows the shelf as a kindness. Each storage line is the maker reporting what their own testing showed about their own form — one more place where the label knows its product better than any guess does.',
       'And the extras line belongs almost entirely to the '
       'liquid: shake well, because the medicine can settle; '
       'use the spoon provided, because the label’s numbers '
       'were written for that spoon and no other. A kitchen '
       'spoon is a different size in every house, which makes '
       'it a guess, not a measure. The instruction is not '
       'fussiness. It is the label protecting its own '
       'arithmetic.',
       'It is also worth noticing what a marker pays for in a comparison like this one. Unit 4’s frames return with their fairness unchanged: differences named with whereas, shared things held with both, and the strength question answered the only fair way — each label in its own terms, never one number waved against the other. A student who writes the tablet number is bigger has compared two different units and called it reading. A student who writes each strength is stated per unit of its own form has read both labels, and the marker can see it. The same habit serves at the counter, where nobody says whereas: the fair comparison simply becomes two plain sentences, one per label, and the listener hears that neither shape has been sold to them as the better one. The grammar changes its clothes; the fairness underneath does not. And when a comparison must end with advice, both registers end it the same way: the lines explained, the amounts left in their own terms, and the choosing handed to the person whose job it is.',
       'Read whole, the two labels show a division of work. '
       'Whereas the form line and the extras describe the '
       'taking, and the storage line describes the keeping, the '
       'strength line alone says how much — and it says it '
       'separately for each shape, in each shape’s own terms. '
       'Nothing on either label puts one above the other. The ranking question '
       '— which one for this patient — is not printed anywhere, '
       'because paper cannot answer it. A prescriber can.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Which line do families read first?  (the '
                       'form line)',
               pairs=[('Which line do families read first?', 'the form line — too often the only line'),
                      ('How does each label write its strength?', 'per tablet; per measured spoonful'),
                      ('Why is comparing the two numbers directly '
                       'a mistake?', 'they are written against different units'),
                      ('What are the bottle’s two lives?', 'before opening, and after — two dates'),
                      ('What is the kitchen spoon?', 'a guess, not a measure'),
                      ('What question is printed nowhere?', 'which one for this patient')])},
      post=dict(kind='short', rubric='What is wrong? Write the fair '
                                     'reading.',
               example='“The tablet number is bigger, so tablets '
                       'are stronger.”  (the numbers use different '
                       'units; each is stated in its own terms)',
               pairs=[('“The tablet number is bigger, so tablets '
                       'are stronger.”',
                       'the numbers use different units; each is '
                       'stated in its own terms'),
                      ('“Two dates on the bottle must be a printing '
                       'error.”',
                       'the bottle has two lives: before and after '
                       'opening'),
                      ('“Any spoon will do.”',
                       'the label’s numbers were written for the '
                       'box spoon'),
                      ('“The labels say which form is better.”',
                       'no label ranks shapes; that question has an '
                       'owner')])),
 dict(title='Who chooses the shape, and why', genre='professional '
            'guidance',
      fig=F.mini_table('THE FORM QUESTION, SORTED',
            ['The question', 'Who answers it', 'Why'],
            [['what shapes exist?', 'anybody who can read the '
              'entry', 'the forms section is public'],
             ['what does each line mean?', 'any trained student',
              'explaining is the student’s whole kingdom'],
             ['which shape suits this patient?', 'the prescriber',
              'it is a treatment choice, made with the whole '
              'picture'],
             ['how do I take this form well?', 'the pharmacist at '
              'the counter', 'the taking belongs with the '
              'handing-over'],
             ['my form is hard for me', 'carried to the '
              'prescriber, in the patient’s words', 'a real '
              'problem deserves its real owner']],
            highlight=[2]),
      fig_cap='Five questions, three owners. The student’s rows '
              'are wider than they look.',
      pre=dict(rubric='Answer from your own sense of it, before '
                      'the reading argues.',
               how='One minute with your partner, in your own '
                   'words. Then read, and compare with how this '
                   'is handled in your own country.',
               items=['Why might changing a shape be a treatment '
                      'decision and not a shopping choice?',
                      'What CAN a student do for a patient who '
                      'finds their form difficult?'],),
      text=[
       'Every unit of this book ends at the same boundary, and '
       'this unit reaches it by a road worth walking slowly. Why '
       'is the shape of a medicine — which looks like a matter '
       'of taste, like choosing bread — a decision that belongs '
       'to the prescriber?',
       'Begin with what a form change actually changes. The '
       'medicine stays the same; the journey does not. Unit 2 '
       'taught you that the road shapes the level: a form that '
       'arrives dissolved, or skips the gut entirely, climbs '
       'differently from one that waits at the gate. A change '
       'of shape is therefore a change in how the treatment '
       'behaves — quiet, easy to miss from the outside, and real. '
       'Decisions that change how a treatment behaves are '
       'treatment decisions.',
       'Add the parts of the picture a student cannot see. '
       'Whether a liquid suits this patient depends on things '
       'the label does not know: the other medicines, the '
       'swallowing, the memory, the hands, the home. The '
       'prescriber holds that picture; the entry holds only the '
       'shapes. Matching one to the other is the licensed step, '
       'for the same reason Unit 4 gave: the last step uses '
       'information only one person has.',
       'None of this makes the student small. Look at what '
       'remains: every explaining question in the pharmacy. '
       'What shapes exist, what each line means, why the '
       'bottle has two dates, why the spoon matters, why the '
       'fridge one is fragile rather than serious — all of it '
       'is public, and all of it is yours. The counter '
       'questions about taking a form well belong to the '
       'pharmacist beside you, and watching those answers is '
       'an education in itself.',
       'There is also an education standing next to you. The pharmacist at the counter answers taking-questions all day — how to measure this, where to keep that, what the second date means for this bottle — and every answer is a small lesson in plain language. A student who listens to twenty such answers learns more about explaining forms than any page can teach, because the answers are shaped, live, to the person asking. Watching is not waiting. It is the training — and the notebook that collects the pharmacist’s plainest sentences, one a day, becomes the best phrase book this course never printed. Half of this unit’s waiting-room card was first heard, not written.',
       'And the student holds one more key: the carrying. A '
       'patient who finds their form difficult will often say '
       'so to the least official person in the room — the '
       'student, the assistant, the neighbour who studies '
       'pharmacy. That sentence, carried onward in the '
       'patient’s own words — the tablets hurt; the bottle is '
       'too heavy to shake; I forget the spoon — reaches the '
       'prescriber as exactly the information the form '
       'decision needs. Most form problems are never reported '
       'at all. The student who routes one early has done '
       'something no label can.',
       'And the boundary pays the student back, as it did in Unit 4. The classmate who confidently picks forms for relatives is interesting for a term; the one who explains the lines and then says that choice has an owner is the one the family actually listens to, year after year. Holding the boundary does not make what you know smaller. It is the reason people believe the parts that are yours. A routed question also comes back: the prescriber answers it, the patient reports the answer, and the student hears how the story ended — which is how judgement is actually built, one finished story at a time.',
       'Where your own country draws these lines is written in its '
       'law: who may recommend, who may swap one form for another, '
       'what a pharmacist may change alone. Your placement will '
       'teach you the local map. '
       'The portable habit is this unit’s whole argument: '
       'explain every line with both hands, carry every '
       'difficulty to its owner, and leave the choosing to '
       'the person built to choose.'],
      source=('Selection and change of dosage form rest with the '
              'prescriber; pharmacists advise on administration.',
              'General professional principle, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What does a form change change?  (the '
                       'journey — how the treatment behaves)',
               pairs=[('What does a form change change?', 'the journey — how the treatment behaves'),
                      ('What does the prescriber hold that the '
                       'entry does not?', 'the whole picture: medicines, swallowing, hands, home'),
                      ('What remains the student’s?', 'every explaining question in the pharmacy'),
                      ('Who hears form problems first?', 'the least official person in the room'),
                      ('What reaches the prescriber best?', 'the patient’s own words, carried onward'),
                      ('Where is the local map written?', 'each country’s own law')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the boundary sentence once more, in your '
              'own words.',
          example='A form change is like choosing bread.  —  '
                  'false: it changes how the treatment behaves',
          bank=['the journey', 'the picture', 'the carrying',
                'the local map'],
          bank_head='What the reading said, in four ideas',
          pics=['send', 'person', 'speech', 'book'],
          pairs=[('A form change changes how the treatment '
                  'behaves.', 'true'),
                 ('The label knows whether a liquid suits this '
                  'patient.', 'false — the prescriber holds that '
                  'picture'),
                 ('The student’s part is small.',
                  'false — every explaining question is theirs'),
                 ('Form problems usually get reported.',
                  'false — most are never reported at all'),
                 ('The same rules apply in every country.',
                  'false — each country draws its own lines')])),
],

writing=[
 dict(title='The contrast paragraph', genre='examination paragraph',
      rubric='Compare the tablet and the liquid of one medicine in '
             'one paragraph, using whereas, while, both … and and '
             'neither … nor at least once each.',
      how='Use the model’s shape: the frame, the contrasts, the '
          'pairs, the owner. No form may be called better.',
      fig=F.form_annotated('THE PARAGRAPH, AS A MARKER READS IT',
            'FOUR MOVES',
            [('The frame', 'one medicine, two forms, two lines'),
             ('The contrasts', 'whereas and while, reasons '
              'attached'),
             ('The pairs', 'both … and; neither … nor'),
             ('The owner', 'the choice, routed')],
            callouts=[(2, 'the marks live here: the shared, and '
                      'the closed door'),
                      (3, 'the paragraph ends at the boundary, on '
                       'purpose')]),
      fig_cap='Four moves. The joiners carry the fairness.',
      model=['One medicine here takes two forms, and each label '
             'carries two lines: the shape and the strength. '
             'Whereas the tablet is swallowed whole and takes '
             'Unit 2’s full road, the liquid arrives dissolved '
             'and is measured dose by dose with the spoon its '
             'label was written for. The tablets keep on a dry '
             'shelf with a single date, while the opened liquid '
             'moves to the fridge and starts a second, shorter '
             'clock. Both forms carry the same medicine and the '
             'same cautions, and both answer to one entry. '
             'Neither is stronger by nature, nor more real: '
             'strength is its own line, written separately for '
             'each shape in its own terms. Which form suits a '
             'given patient is a treatment choice, and it '
             'belongs to the prescriber.'],
      scaffold=['The frame: two forms, two lines',
                'The contrasts, with whereas and while',
                'The pairs, with both and neither',
                'The owner, closing it'],
      checklist=['all four joiners appeared, each doing its own '
                 'job',
                 'every contrast carried a reason',
                 'no form was put above the other',
                 'the owner closed the paragraph']),
 dict(title='The three-shapes note', genre='reference note',
      rubric='Write a five-line note for a first-week student: the '
             'three common shapes, each with its journey and its '
             'keeping.',
      how='One line per shape, then one line for the two-lines '
          'rule, then one for the owner. The reader has Unit 2 '
          'but not Unit 6.',
      fig=F.form_annotated('THE SHAPES, ON ONE CARD', 'FOR THE '
            'FIRST WEEK',
            [('The tablet', 'the whole road; dry shelf; one '
              'date'),
             ('The liquid', 'arrives dissolved; box spoon; often '
              'fridge after opening, two dates'),
             ('The injection', 'no road; hospitals, trained '
              'hands'),
             ('The rule', 'shape and strength are two lines — '
              'read separately'),
             ('The owner', 'which shape for which patient: the '
              'prescriber')],
            callouts=[(3, 'the line that kills the ladder story'),
                      (4, 'the line that ends every form '
                       'argument')]),
      fig_cap='Five lines for the first week. The fourth is the '
              'one to memorise.',
      model=['The tablet takes the whole road of Unit 2 and asks '
             'only for a dry shelf and one date.',
             'The liquid arrives dissolved, is measured with its '
             'own box spoon, and often moves to the fridge after '
             'opening — two dates, two lives.',
             'The injection takes no road at all, which is why it '
             'belongs to hospitals and trained hands.',
             'Shape and strength are two different lines on every '
             'label; read them separately, every time.',
             'And which shape suits which patient is the '
             'prescriber’s choice — ours is the explaining.'],
      scaffold=['The tablet:', 'The liquid:', 'The injection:',
                'The rule:', 'The owner:'],
      checklist=['each shape got its journey and its keeping',
                 'the two-lines rule stood on its own line',
                 'no shape was put above another',
                 'the owner ended the note']),
 dict(title='The plain page: your medicine’s new shape',
      genre='plain-language explanation',
      rubric='Write five plain sentences for the waiting room, for '
             'patients whose medicine has changed shape.',
      how='No technical terms. No fear. A worried adult reads it '
          'once and stops worrying about the wrong thing.',
      fig=F.contrast('ONE MESSAGE, TWO VOICES',
            'THE LECTURE', ['Formulation changes do not entail '
                            'potency changes.',
                            'Strength is specified independently '
                            'per dosage form.',
                            'Consult the dispensing label for '
                            'storage requirements.'],
            'THE WAITING-ROOM CARD', ['A new shape is not a new '
                                      'strength.',
                                      'Your pack answers the two '
                                      'questions on two lines.',
                                      'The label tells you where '
                                      'it lives and how to '
                                      'measure it.'],
            'true, and unreadable here', 'the same truth, at card '
            'length'),
      fig_cap='Both columns are honest. Only one calms a waiting '
              'room.',
      model=['Sometimes a medicine changes shape: tablets become '
             'a liquid, or the other way round.',
             'A new shape is not a new strength — the shape and '
             'the amount are two different lines on your label.',
             'Read your new label once, slowly: it tells you how '
             'to measure it, where to keep it, and how long it '
             'lasts once opened.',
             'If the new shape is hard for you — hard to '
             'measure, hard to keep, hard to take — tell your '
             'prescriber or pharmacist in your own words.',
             'And if anything about the new pack is unclear to you, '
             'bring it in. Reading labels with you is part of '
             'our job, and we like doing it.'],
      scaffold=['Shapes change', 'Shape is not strength',
                'Read the new label once', 'Say what is hard',
                'Bring the pack in'],
      checklist=['no technical term appears anywhere',
                 'the shape-is-not-strength line is the centre',
                 'the hard-for-you line invites the patient’s own '
                 'words',
                 'the last line opens a door instead of closing '
                 'the page']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are '
             'the same, the sentences are new. Do them in order. '
             'They take twenty-five minutes.',
review=[
 dict(skill='reading', title='The label, rebuilt from memory',
   kind='order', rubric='Put the five lines of a liquid’s label in '
                        'the order a careful reader checks them.',
   how='Then say which line families read first, and which they '
       'skip.',
   example='The form line: what shape is this?  —  1',
   bank=['the form', 'the strength', 'the storage', 'the clocks',
         'the extras'],
   bank_head='The five lines these questions belong to',
   pics=['tabletpill', 'counttriangle', 'fridge', 'calendar'],
   pairs=[('What shape is this?', '1'),
          ('How much does each measured spoonful carry?', '2'),
          ('Where does it live, before and after opening?', '3'),
          ('Which of the two dates applies now?', '4'),
          ('Shake well? Use the spoon provided?', '5'),
          ('And which shape suits the patient? — not on the '
           'label at all.', '6')],
   fig=F.step_sequence('THE LABEL, READ RIGHT',
     ['Form.', 'Strength, in its own terms.', 'Storage.',
      'The two dates.', 'The extras.', 'The owner’s question — '
      'not printed.'],
     stop_points=[1],
     note='The marked line is the one the ladder story skips.'),
   fig_cap='Six questions, five printed answers, one owner.'),
 dict(skill='listening', title='Four small things from 6.1',
   kind='choice', rubric='Listen to 6.1 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='The lecture opens   a) the dose row   b) the forms '
           'room   c) the back pages.   Answer: b',
   bank=['the lives', 'the small forms', 'the ladder’s source',
         'the tutorial'],
   bank_head='The four small things to listen for this time',
   pics=['person', 'drop', 'cross', 'clock'],
   pairs=[('A shape is an answer to   a) a price   b) a life   '
           'c) a test', 'b'),
          ('The inhaler carries the medicine   a) to the liver   '
           'b) straight to where it works   c) to the fridge', 'b'),
          ('The ladder idea comes from   a) nowhere   b) a real '
           'pattern, misread   c) the label', 'b'),
          ('In the tutorial the class will   a) choose forms for '
           'patients   b) contrast two forms fairly   c) memorise '
           'labels', 'b')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the three journeys', 'what a shape is an answer to'],
      ['the two lines', 'where the ladder idea comes from'],
      ['the boundary', 'what exactly the tutorial will '
       'practise']]),
   fig_cap='The same lecture, listened to for different '
           'things.'),
 dict(skill='speaking', title='The friend who wants your shape',
   rubric='A friend on the tablet form wants to swap to your '
          'liquid “because it works faster for you”. Keep the '
          'facts and the friend.',
   how='Student B pushes twice: “same medicine, no?” and “so '
       'yours IS better.” Three minutes, then swap.',
   model=[('Partner', 'We take the same medicine. Swap me some of '
           'your liquid — it works faster for you.'),
          ('You', 'Same medicine, two different journeys — and '
           'two different labels.'),
          ('You', 'Mine was chosen for my life, yours for yours. '
           'The shapes are answers, not ranks.'),
          ('Partner', 'So yours IS better.'),
          ('You', 'Faster to start is not better; it is '
           'different. And a swap is a treatment change.'),
          ('You', 'If the tablets are not working for your life, '
           'that is a real thing — say exactly that to your '
           'prescriber.')],
   checklist=['the journeys were contrasted, not ranked',
              'the swap was named a treatment change',
              'the friend’s real difficulty was respected and '
              'routed',
              'the friendship survived the no'],
   fig=F.conversation('THE SWAP, DECLINED',
     dict(name='You', role='pharmacy student', skin='2',
          hair='black', style='short', tunic='teal'),
     dict(name='The friend', role='wanting the faster shape',
          skin='4', hair='brown', style='tied', tunic='plum'),
     [('R', 'Swap me some of your liquid — it works faster for '
       'you.'),
      ('L', 'Same medicine, two journeys, two labels.'),
      ('L', 'Mine was chosen for my life, yours for yours.'),
      ('R', 'So yours IS better.'),
      ('L', 'Faster is different, not better — and a swap is a '
       'treatment change.'),
      ('L', 'Tell your prescriber the tablets do not fit your '
       'life. In those words.')],
     note='The no is borrowed from the boundary; the help is '
          'your own.'),
   fig_cap='The swap declined, with the real problem sent to its '
           'owner.'),
 dict(skill='writing', title='The same contrast, for one reader '
                             'at home',
   rubric='Rewrite your Part 8 contrast paragraph as four '
          'sentences for a carer whose patient just moved from '
          'tablets to the liquid.',
   how='No joiner words needed — the ideas must survive without '
       'them. The carer reads it on the bus.',
   model=['The medicine itself has not changed — only its '
          'shape has.',
          'The new bottle is measured with its own spoon, and '
          'once opened it lives in the fridge with a second '
          'date.',
          'The strength is written on its own line, for this '
          'shape, so nothing got weaker or stronger in the '
          'move.',
          'If the bottle is hard for you — to shake, to '
          'measure, to keep cold — tell the prescriber in your '
          'own words; that is exactly what they need to '
          'hear.'],
   scaffold=['What changed and what did not', 'The new taking '
             'and keeping', 'The strength line, calmed',
             'The hard-for-you door'],
   checklist=['the fact survived without the grammar',
              'the fridge and the spoon both arrived',
              'the strength worry was answered before it was '
              'asked',
              'the last sentence opened the right door'],
   fig=F.mini_table('ONE CONTRAST, TWO READERS',
     ['The marker reads', 'The carer reads'],
     [['whereas … while …', 'only the shape has changed'],
      ['neither … nor …', 'nothing got weaker or stronger'],
      ['storage conditions', 'the fridge, and the second '
       'date'],
      ['route to prescriber', 'tell them in your own words']],
     highlight=[1]),
   fig_cap='The same truth in two dresses. The second one rides '
           'the bus.'),
 dict(skill='reading', title='Shape fact, or strength fact?',
   kind='sort', rubric='Write SH for a fact about shape and ST '
                       'for a fact about strength.',
   columns=('SH', 'ST'),
   how='The test: could the fact change without the other line '
       'changing? Then rewrite one SH line as a whereas '
       'sentence.',
   example='The liquid arrives dissolved.  —  SH',
   bank=['the journey', 'the amount', 'the keeping', 'the '
         'taking'],
   bank_head='What each kind of fact is about',
   pics=['send', 'counttriangle', 'fridge', 'tabletpill'],
   pairs=[('The liquid arrives dissolved.', 'SH'),
          ('Each tablet carries the amount written on its '
           'line.', 'ST'),
          ('The opened bottle lives in the fridge.', 'SH'),
          ('This medicine comes in two strengths.', 'ST'),
          ('The injection skips the gut.', 'SH'),
          ('The spoonful’s amount is stated per spoonful.', 'ST')],
   fig=F.contrast('THE TWO KINDS OF FACT',
     'SHAPE FACTS', ['How it travels.', 'How it is taken.',
                     'Where it lives.'],
     'STRENGTH FACTS', ['How much, per unit.', 'Stated in its '
                        'own terms.', 'On its own line.'],
     'could all change with the shape', 'could all change '
     'without it'),
   fig_cap='Two kinds of fact, two lines on the label. The sort '
           'is the skill.'),
],

fluency=dict(
  title='The comparison, three times',
  rubric='Compare the tablet and the liquid of one medicine, out '
         'loud, to three different partners.',
  how='Four minutes with the first partner, three with the '
      'second, two with the third. Say the same comparison every '
      'time. Nothing new goes in.',
  content=['Open with the frame: one medicine, two forms, two '
           'lines on every label.',
           'Whereas the tablet is swallowed whole, the liquid is '
           'measured dose by dose.',
           'The tablets live on the shelf, while the opened '
           'liquid lives in the fridge — two dates.',
           'Both carry the same medicine and the same cautions.',
           'Neither is stronger by nature — strength is its own '
           'line, in its own terms.',
           'Close with the owner: which form suits a patient is '
           'the prescriber’s question.'],
  words=['the form', 'the strength', 'the liquid', 'the label',
         'the storage', 'to suit', 'to contrast', 'to share'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can tell two shapes apart completely — journey, '
        'taking, keeping, strength — without ranking them once, '
        'which is what every label, marker and worried parent '
        'actually needs from you.',
  ask='Which joiner disappeared first when you spoke faster, and '
      'what did its sentence lose?',
  icons=['tabletpill', 'liquidbottle', 'counttriangle', 'tick']),

cases_intro='Three short cases from the first term. Each one can '
            'be answered in more than one way. Work in threes. '
            'Say what you would do, and give a reason every time. '
            'The words you need are under each case.',
cases=[
 dict(tier='B', title='The aunt who waters it down',
  situation=['At a family lunch, Lina’s aunt mentions, in '
             'passing, that the new liquid medicine tastes too '
             'strong — “so I add water to the spoon, and it is '
             'gentler.”',
             'Lina knows two things at once: the label’s numbers '
             'were written for the spoon as it comes, and the '
             'aunt is solving a real problem — the taste — in '
             'the wrong place.'],
  who=['Lina Petrova'],
  facts=['The label’s amounts are written for the unwatered '
         'spoonful.',
         'Her real problem is the taste, and it is '
         'solvable.',
         'The aunt is helping herself, not hiding anything.',
         'Taste problems have owners: the pharmacist and the '
         'prescriber.'],
  question='What does Lina say at the lunch table — and what '
           'does she not say?',
  questions=['What is the aunt actually changing when she adds '
             'water to the spoon?',
             'How can Lina respect the real problem while undoing '
             'the fix?',
             'What is the one sentence that travels to the '
             'pharmacy tomorrow?'],
  words=['the measure', 'the label', 'the taste', 'to report',
         'the pharmacist'],
  language=[('Respecting the problem', ['The taste being too '
                                       'strong is real — and '
                                       'worth fixing properly.']),
            ('Undoing the fix', ['The spoon’s numbers were '
                                 'written for the spoonful as it '
                                 'comes.',
                                 'Changing the spoonful changes '
                                 'the measure — quietly.']),
            ('The sentence that travels', ['Tell the pharmacist '
                                           'tomorrow: the liquid '
                                           'tastes too strong '
                                           'for me. They have '
                                           'seen this before, '
                                           'and there are right '
                                           'ways to fix it.'])],
  how='In threes. Five minutes. One person writes the lunch '
      'sentence and the pharmacy sentence, word for word.',
  point='You can undo a quiet fix without shaming the fixer: '
        'respect the problem, name what the fix changes, and '
        'send the problem to its owner.',
  ask='Say the lunch sentence at lunch speed — kind, short, and '
      'with the pharmacy sentence ready behind it.',
  note='The aunt is not careless; she is resourceful in the '
       'wrong place. Protect the resourcefulness; redirect it.',
  icons=['liquidbottle', 'person', 'speech', 'tick'],
  guidance=('Common practice', 'Oral liquids are measured as '
            'dispensed, with taste issues referred to the '
            'pharmacist',
            'Common pharmacy practice, 2025–2026.')),
 dict(tier='C', title='The classmate who writes “better” in every '
                      'contrast',
  situation=['A classmate’s practice paragraph compares two '
             'forms like a product review: the tablet is better '
             'for busy people, the liquid is better for '
             'children, injections are the best because they '
             'are fastest.',
             'Every fact in it is roughly right. Every frame is '
             'wrong — and the practice examiner wrote one line under '
             'it: “contrast, not ranking.”'],
  who=['Marcus Oyelaran'],
  facts=['His facts are mostly sound; his frames pick winners.',
         'The examiner’s comment names the exact fault.',
         'He reads “contrast, not ranking” as empty wording.',
         'The weaker-liquid ladder is one bad frame away.'],
  question='How does Marcus show him the difference between a '
           'contrast and a ranking — fast, and with his own '
           'sentences?',
  questions=['What is genuinely good in the paragraph?',
             'What does “better for busy people” slip in that '
             '“suits busy lives” does not?',
             'Which of his three sentences is one step from the '
             'ladder story — and why does that matter outside '
             'the exam?'],
  words=['to contrast', 'the winner', 'to suit', 'whereas', 'the '
         'frame'],
  language=[('Crediting first', ['Your facts are right — the '
                                 'journeys, the fits, the '
                                 'speed.']),
            ('Showing the slip', ['Better slips a winner '
                                     'into a sentence about '
                                     'fit.',
                                     'Say suits instead, and the '
                                     'same fact becomes a '
                                     'contrast.']),
            ('The one rewrite', ['Whereas the injection starts '
                                 'fastest, the tablet suits '
                                 'most lives — no winner, both '
                                 'true.'])],
  how='In threes. Five minutes. Rewrite his three sentences '
      'together, swapping better for suits and whereas.',
  point='You can fix a whole paragraph with one swap: suits for '
        'better, and the facts stay while the ranking leaves.',
  ask='Read one sentence both ways aloud — better, then suits — '
      'and say what changed.',
  note='The exam comment is not empty: the ranking frame is how '
       'the ladder story gets into families. The grammar is the '
       'fairness, again.',
  icons=['person', 'pen', 'superimposed', 'tick']),
 dict(tier='C', title='The post that says injections are the '
                      'only real medicine',
  situation=['Lina’s cousin shares a post: a photo of a syrup '
             'bottle with the caption “They give children the '
             'watered-down version and save the real medicine '
             'for the rich. Demand the injection.”',
             'The post runs on two mistakes at once: the ladder '
             'story, and the idea that a different journey means '
             'a different worth.'],
  who=['Lina Petrova'],
  facts=['The syrup carries the strength its label states — its '
         'own line.',
         'Injections differ in journey, not in worth.',
         'The post’s heat comes from a real fear: being given '
         'less.',
         'The cousin will read one short answer.'],
  question='What does Lina write back, in three sentences the '
           'cousin will read and believe?',
  questions=['Which fear must be answered before any fact '
             'lands?',
             'Where exactly are the two mistakes?',
             'What is the action line at the end?'],
  words=['the strength', 'the form', 'the journey', 'the label',
         'to check'],
  language=[('Answering the fear', ['Nobody is hiding the real '
                                    'medicine: the amount is '
                                    'printed on every label, on '
                                    'its own line.']),
            ('Fixing the two mistakes', ['The syrup carries '
                                         'exactly the strength '
                                         'its label states.',
                                         'The injection differs '
                                         'in journey, not in '
                                         'worth — and it is not '
                                         'on sale to the '
                                         'lucky.']),
            ('The action line', ['Worried about a child’s '
                                 'medicine? Bring the pack to '
                                 'any pharmacist and read the '
                                 'label together — it takes two '
                                 'minutes.'])],
  how='In threes. Five minutes. Write the three sentences, then '
      'read them at message speed.',
  point='You can meet an angry post by answering its fear '
        'first — the facts only land after the fear is '
        'named.',
  ask='Read your three sentences aloud exactly as the reply '
      'would be sent.',
  note='The post wins if the answer laughs at people. Name the fear, fix '
       'the lines, open the pharmacy door — then stop.',
  icons=['phone', 'liquidbottle', 'speech', 'tick']),
],

end_fig_title='THE TWO FORMS, IN ONE PICTURE',
end_fig_steps=['One medicine, several shapes — and every label '
               'carries two lines.',
               'The form line names the shape and its journey; '
               'the strength line says how much, in its own '
               'terms.',
               'Whereas and while pull the shapes apart, with '
               'reasons; both and neither hold what they share.',
               'The liquid’s extras are part of its form: the '
               'box spoon, shake well, the second date.',
               'No shape is stronger by nature. The pattern is '
               'real; the ladder is not.',
               'Which form suits a patient is the prescriber’s '
               'question — carried there in the patient’s own '
               'words.'],
end_fig_note='Six lines. If you only remember one, remember: '
             'shape is not strength.',
end_fig_cap='The whole of Unit 6 on one page.',

p1_recap=['You have named the shapes and met the two lines that '
          'people mix up.',
          'You have met the question that always moves on: which '
          'form for me?'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['tabletpill', 'liquidbottle', 'counttriangle', 'form'],
p2_recap=['Eight terms you can now use: the form, the strength, '
          'the liquid, the label, the storage, to suit, to '
          'contrast, to share.',
          'Ten sentences that compare two shapes without ranking '
          'them.',
          'One rule to keep: shape is not strength.'],
p2_ask='Which three of the eight terms would you need to fix the '
       'weaker-liquid mistake?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, '
          'so say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the '
       'page.',
p3_icons=['tabletpill', 'fridge', 'tick', 'speech'],
p4_recap=['Whereas and while pull two truths apart; both … and '
          'pairs them; neither … nor closes a door for both.',
          'A contrast names differences with reasons. A ranking '
          'slips a winner. The joiners keep you honest.'],
p4_ask='Contrast your two hands with whereas — and notice there '
       'is no better one.',
p10_recap=['You can read both labels line by line, fix the '
           'weaker-liquid mistake kindly, and route every form '
           'choice to its owner.',
           'You can write the three documents: the contrast '
           'paragraph, the shapes note, and the waiting-room '
           'card.',
           'Unit 7 asks why a form fails — and you now own the '
           'language the failure will be described in.'],
p10_ask='Compare two forms for the person next to you, from '
        'memory, ending with the owner.',
)

for _i, _pt in enumerate([
    'You now know why one medicine has three shapes: bodies and '
    'lives differ, and shapes are answers.',
    'You now know the four joiners and the examination sentence: '
    'neither and both — better is not a line on any label.',
    'You now know the family questions: four are yours to '
    'explain, and the fifth always moves on.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What does a shape tell you, and what '\
                           'does it never tell you?'
U['listening'][1]['ask'] = 'Which joiner closed the strength '\
                           'door, and with which sentence?'
U['listening'][2]['ask'] = 'What was true in the neighbour’s '\
                           'idea, and what was not?'

for _i, _pt in enumerate([
    'You can compare two forms in six sentences, all four '
    'joiners working, no ranking anywhere.',
    'You can fix the weaker-liquid worry across the counter, in '
    'plain words a parent can repeat.',
    'You can route a form change warmly — with the person’s own '
    'words sent ahead of them.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The forms section is a row of journeys, not a ladder of '
    'strength — the pattern is real, the ladder is not.',
    'Two labels read side by side teach the whole unit: each '
    'strength is stated in its own terms, and nothing on either '
    'label puts one above the other.',
    'The form choice is a treatment decision made with the whole '
    'picture — and the student’s carrying is how most form '
    'problems ever reach it.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A contrast paragraph earns its marks with its joiners — and '
    'loses them the moment a winner appears.',
    'A shapes note gives each form its journey and its keeping, '
    'and the two-lines rule its own line.',
    'A waiting-room card can calm the one worry that matters: a '
    'new shape is not a new strength.']):
    U['writing'][_i]['point'] = _pt
