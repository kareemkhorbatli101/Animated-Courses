# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=2,
level='A2.2',
allow=['lozenge', 'puffs', 'greasy', 'rash', 'disc', 'discs', 'gel', 'consonant'],
title='The Dose Forms, and How We Name Them',
strap='CEFR A2.2  ·  Grammar: naming a class — is a …, is called, and '
      'the plurals  ·  One medicine, many shapes, and a name for every '
      'shape',
threads={'domain': ['the tablet', 'the capsule', 'the mixture',
                    'the inhaler'],
         'function': ['naming a form correctly', 'matching the form to '
                      'its route', 'saying what the body does with it']},
can_do=['name the common dose forms, in the singular and the plural',
        'define a form in one sentence: a tablet is a solid dose form',
        'use is called to give and ask for a name',
        'match each form to its route into the body',
        'say why one medicine is made in more than one form'],
recycles='Unit 1’s map of the dispensary. The shelves you walked past '
         'are full of these forms; now each one gets its name.',
prepares='Unit 3, where the prescription asks for one of these forms by '
         'name, and the name must be read exactly.',

warm=['How many shapes of medicine have you met in your life — '
      'swallowed, rubbed in, breathed in, dropped in?',
      'Why does the same medicine often come as a tablet, a mixture '
      'and a cream? Who is each shape for?',
      'In your language, is there one everyday word for all medicines '
      '— like “pills” in English? What does that word hide?'],
warm_fig=F.mini_table('ONE MEDICINE, FOUR SHAPES',
    ['The form', 'Who it is for'],
    [['the tablet', 'the adult who can swallow it whole'],
     ['the mixture', 'the child, or a person who cannot swallow tablets'],
     ['the cream', 'the skin, where the problem sits on the '
      'surface'],
     ['the inhaler', 'the lungs, where the medicine must land '
      'directly']],
    highlight=[1]),
warm_fig_cap='The same medicine, four shapes. The shape is chosen for '
             'the person and the route, never for fun.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE FORM BENCH',
    [('the tablet','tabletpill'),('the capsule','pill'),
     ('the mixture','liquidbottle'),('the inhaler','send'),
     ('the route','door')], cols=5,
    note='Five words. By the end of this unit you will define each one '
         'in a single sentence.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table showing one medicine in four forms — tablet, '
             'mixture, cream and inhaler — and who each form is for.',

preview_intro='Everything in this unit uses these eight terms and these '
              'ten sentences. Read this page first. Say each term out '
              'loud, in the singular and in the plural. Then come back '
              'whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 2',
set_fig_cap='The eight terms you will be able to use by the end of '
            'this unit.',
set=[
 dict(term='the tablet', pos='noun', thread='domain',
      definition='a solid dose form, pressed hard, usually swallowed '
                 'whole',
      example='A tablet is a solid dose form that is swallowed whole.',
      collocation='a white tablet  ·  take two tablets', recycle=[3, 8]),
 dict(term='the capsule', pos='noun', thread='domain',
      definition='a dose form with a shell outside and the medicine '
                 'inside',
      example='A capsule is a shell that carries the medicine inside '
              'it.',
      collocation='a hard capsule  ·  open a capsule — never without '
                  'asking', recycle=[3, 6]),
 dict(term='the mixture', pos='noun', thread='domain',
      definition='a liquid dose form, measured with a spoon or a '
                 'syringe',
      example='A mixture is a liquid that is measured, never guessed.',
      collocation='shake the mixture  ·  five millilitres of mixture', recycle=[5, 8]),
 dict(term='the inhaler', pos='noun', thread='domain',
      definition='a dose form that carries the medicine into the lungs',
      example='An inhaler sends the medicine where it works: the '
              'lungs.',
      collocation='a blue inhaler  ·  two puffs from the inhaler', recycle=[5, 7]),
 dict(term='the route', pos='noun', thread='function',
      definition='the way a medicine enters the body',
      example='The route decides the form: by mouth, on the skin, '
              'into the lungs.',
      collocation='the oral route  ·  the route into the body', recycle=[3, 9]),
 dict(term='to swallow', pos='verb', thread='function',
      definition='to take a medicine down the throat, into the stomach',
      example='Most tablets are swallowed whole, with water.',
      collocation='swallow it whole  ·  hard to swallow', recycle=[6, 8]),
 dict(term='to apply', pos='verb', thread='function',
      definition='to put a medicine on the skin, or another outside '
                 'surface',
      example='A cream is applied to the skin, in a thin layer.',
      collocation='apply the cream  ·  apply twice daily', recycle=[6, 7]),
 dict(term='to name', pos='verb', thread='function',
      definition='to give something its exact word, and no other',
      example='Name the form exactly: a mixture is not “some drops”.',
      collocation='name the form  ·  named and labelled', recycle=[4, 10]),
],
set_note='Eight terms. Say each one twice: once in the singular, once '
         'in the plural.',
receptive=[
 dict(term='the cream', definition='a soft form, applied to the skin',
      example='A cream is applied where the problem sits: on the '
              'surface.'),
 dict(term='the ointment', definition='a greasy form for the skin, '
      'heavier than a cream',
      example='An ointment stays on the skin longer than a cream '
              'does.'),
 dict(term='the drops', definition='a liquid form given drop by drop — '
      'eye, ear or nose',
      example='Drops are counted, one by one, into a small place.'),
 dict(term='the patch', definition='a form that sticks to the skin and '
      'works slowly',
      example='A patch gives its medicine through the skin, hour by '
              'hour.'),
 dict(term='the suppository', definition='a solid form that is not '
      'swallowed, but inserted',
      example='A suppository melts at body temperature.'),
 dict(term='the spray', definition='a liquid form pushed out as a fine '
      'cloud',
      example='A nose spray lands exactly where it is aimed.'),
 dict(term='the shell', definition='the outside of a capsule, which '
      'holds the medicine',
      example='The shell protects the medicine until it dissolves.'),
 dict(term='oral', definition='by mouth — the most common route',
      example='The oral route covers tablets, capsules and '
              'mixtures.'),
 dict(term='the singular and the plural', definition='the word for '
      'one, and the word for more than one',
      example='One tablet, two tablets; one suppository, two '
              'suppositories.'),
 dict(term='whole', definition='in one piece, not broken or opened',
      example='Swallowed whole means not crushed, not chewed, not '
              'opened.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They name any form on the bench and say '
               'what the body does with it.',
phrases=[
 ('Defining a form',
  ['A tablet is a solid dose form.',
   'A mixture is a liquid dose form, measured with a spoon.']),
 ('Giving the name',
  ['This form is called a capsule.',
   'What is this one called? — It is called a patch.']),
 ('Matching the route',
  ['Tablets go by mouth; creams go on the skin.',
   'An inhaler carries the medicine into the lungs.']),
 ('Counting the forms',
  ['One tablet, two tablets; one box, two boxes.',
   'One suppository, two suppositories — the y becomes ies.']),
],
phrase_note='Is a defines; is called names. The definition tells you '
            'what it is; the name tells you what to ask for. A '
            'pharmacy needs both, said exactly.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the four-shapes table above. Do this before you read '
      'anything else in this unit.',
  pairs=[('the tablet', 'a solid dose form, swallowed whole'),
         ('the capsule', 'a shell with the medicine inside'),
         ('the mixture', 'a liquid, measured with a spoon or '
          'syringe'),
         ('the inhaler', 'a form that carries medicine into the '
          'lungs'),
         ('the route', 'the way a medicine enters the body'),
         ('to apply', 'to put a medicine on the skin')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used '
                         'once.',
      example='A tablet is a solid dose form that is swallowed whole.',
      how='The eight terms are on the preview page.',
      pairs=[('A ____________ is a solid dose form, pressed hard.', 'tablet'),
             ('A ____________ is a shell with the medicine '
              'inside.', 'capsule'),
             ('A ____________ is a liquid, measured with a '
              'spoon.', 'mixture'),
             ('An ____________ carries the medicine into the '
              'lungs.', 'inhaler'),
             ('The ____________ is the way a medicine enters the '
              'body.', 'route'),
             ('Most tablets are ____________ed whole, with '
              'water.', 'swallow'),
             ('A cream is ____________ to the skin.', 'applied'),
             ('____________ the form exactly — never “some '
              'drops”.', 'Name')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that '
             'does not, and say why.',
      how='Say your reason out loud. More than one reason can be '
          'right.',
      example='the tablet / the capsule / the mixture / to swallow  —  '
              'to swallow is a verb, the others are forms',
      bank=['a dose form', 'a route', 'a verb', 'a part of a form'],
      bank_head='The four groups these words fall into',
      pics=['tabletpill', 'door', 'tick', 'pill'],
      pairs=[('the tablet / the capsule / the mixture / to '
              'swallow', 'to swallow'),
             ('the cream / the ointment / the patch / the '
              'inhaler', 'the inhaler'),
             ('to swallow / to apply / to name / the shell', 'the shell'),
             ('oral / on the skin / into the lungs / the '
              'spoon', 'the spoon'),
             ('the drops / the spray / the mixture / the '
              'tablet', 'the tablet')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='shake the mixture',
      how='These are the words that live together. Learn them in '
          'pairs.',
      pairs=[('swallow it ____________', 'whole'),
             ('____________ the mixture before you measure it', 'shake'),
             ('two ____________ from the inhaler', 'puffs'),
             ('apply the cream in a thin ____________', 'layer'),
             ('the ____________ route — by mouth', 'oral'),
             ('named and ____________', 'labelled')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then '
                           'write them.',
      example='Define a tablet.  (A tablet is a solid dose form, '
              'swallowed whole.)',
      how='Use the sentences from the preview page. Then, in your own '
          'words, define two more forms for your partner.',
      pairs=[('Define a tablet.',
              'A tablet is a solid dose form, swallowed whole.'),
             ('Define a mixture.',
              'A mixture is a liquid dose form, measured with a '
              'spoon.'),
             ('Give the name of the shell-form.',
              'This form is called a capsule.'),
             ('Ask for a name.',
              'What is this one called? — It is called a patch.'),
             ('Match the inhaler to its route.',
              'An inhaler carries the medicine into the lungs.'),
             ('Count the suppository.',
              'One suppository, two suppositories — the y becomes '
              'ies.')]),
],

g_point='naming a class: is a …, is called, and the plurals',
g_source='the defining sentences on the preview page',
g_rule=['Is a puts a thing into its class: a tablet is a solid dose '
        'form.',
        'Is called gives the exact name: this form is called a '
        'capsule.',
        'The question for a name is what is it called, not how do you '
        'name it.',
        'Most plurals add s: tablet, tablets. After s, x, ch or sh, '
        'add es: box, boxes.',
        'A consonant and then y becomes ies: suppository, suppositories.'],
g_mnemonic_title='FOUR SHAPES OF NAMING',
g_mnemonic=[('is a …', 'putting it in its class',
             'A capsule is a dose form.', 'tick'),
            ('is called …', 'giving the exact name',
             'This one is called an ointment.', 'pen'),
            ('what is it called?', 'asking for the name',
             'What is this form called?', 'book'),
            ('the plural', 'counting more than one',
             'One box, two boxes.', 'counttriangle')],
g_mnemonic_cap='Class, name, question, plural: four shapes that let '
               'you talk about every object in the building.',
g_mnemonic_note='If you only learn one thing, learn the difference: is '
                'a defines the thing; is called gives you the word to '
                'ask for it.',
g_fig=('TWO WAYS TO ANSWER “WHAT IS THIS?”',
       'POINTING AND GUESSING',
       ['Some medicine.', 'A sort of liquid thing.',
        'Those white ones.', 'You know — for the skin.'],
       'NAMING THE CLASS',
       ['It is a mixture — a liquid dose form.',
        'It is called an ointment.',
        'They are tablets; the plural adds s.',
        'It is a cream, and it is applied, not swallowed.'],
       'words that point', 'words that name'),
g_fig_cap='The same objects, described two ways. Only one way can be '
          'written on a label or said over a bench.',
g_tasks=[
 dict(kind='gap', rubric='Write is a, is called, or the right '
                         'plural.',
      example='A tablet ____________ solid dose form.  →  is a',
      pairs=[('A tablet ____________ solid dose form.', 'is a'),
             ('This form ____________ a capsule.', 'is called'),
             ('One box, two ____________.', 'boxes'),
             ('One suppository, two ____________.', 'suppositories'),
             ('A patch ____________ form that sticks to the '
              'skin.', 'is a'),
             ('What ____________ this one ____________?', 'is … '
              'called')]),
 dict(kind='short', rubric='Rewrite the pointing phrase as a naming sentence.',
      example='Some liquid for coughs.  →  It is a mixture — a liquid '
              'dose form.',
      pairs=[('Some liquid for coughs.',
              'It is a mixture — a liquid dose form.'),
             ('Those white ones.',
              'They are tablets — solid dose forms.'),
             ('The thing you breathe in.',
              'It is called an inhaler; it carries medicine into '
              'the lungs.'),
             ('The greasy one for skin.',
              'It is called an ointment, and it is applied to the '
              'skin.'),
             ('The square that sticks to skin.',
              'It is a patch; it works through the skin, '
              'slowly.'),
             ('The tiny bottle for eyes.',
              'They are drops — counted one by one into the '
              'eye.')]),
 dict(kind='short', rubric='Answer from the four-shapes table at the '
                           'start of this unit.',
      example='Who is the mixture for?  (the child, or a person who cannot swallow tablets)',
      pairs=[('Who is the mixture for?', 'the child, or a person who cannot swallow tablets'),
             ('Where must the inhaler’s medicine land?', 'in the '
              'lungs, directly'),
             ('Which form is for a problem on the surface?', 'the '
              'cream'),
             ('Who is the whole tablet for?', 'the adult who can '
              'swallow it'),
             ('What is never the reason for a shape?', 'fun — the '
              'shape follows the person and the route'),
             ('What decides the form, in one word?', 'the route')]),
 dict(kind='gap', rubric='Find what is wrong in each line and write the right word.',
      example='A capsule are a shell with medicine inside.  →  is',
      pairs=[('A capsule are a shell with medicine inside.', 'is'),
             ('This form is call a patch.', 'called'),
             ('One box, two boxs.', 'boxes'),
             ('Two suppositorys melt at body temperature.', 'suppositories'),
             ('A cream is swallowed to the skin.', 'applied'),
             ('What does this form called?', 'is')]),
],

listen_intro='Three recordings. Each one is short. Do the task before '
             'you listen, then the task while you listen, then the '
             'task after. The transcripts are at the back of this '
             'book, but do not read them first.',
listening=[
 dict(title='Every form answers a question', genre='lecture '
            'extract',
      what='Dr Ricci’s lecture: why one medicine is made in many '
           'forms, and what each form answers',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'Why does one medicine come in four '
                        'shapes?'),
                  ('L', 'Because bodies ask four different '
                        'questions.'),
                  ('L', 'A child cannot swallow; the mixture '
                        'answers.'),
                  ('L', 'A lung needs the medicine there; the '
                        'inhaler answers.'),
                  ('L', 'The form is never decoration. It is an '
                        'answer.')],
      conv_note='A lecture, so one voice. The five lines above are '
                'its skeleton.',
      conv_cap='One medicine, many forms — each form is an answer '
               'to a question a body asked.',
      fig=F.mini_table('THE QUESTION BEHIND EACH FORM',
            ['The body asks', 'The form that answers'],
            [['I cannot swallow a tablet', 'the mixture'],
             ['the problem is on my skin', 'the cream or the '
              'ointment'],
             ['the medicine must reach my lungs', 'the inhaler'],
             ['I forget my doses', 'the patch, working hour by '
              'hour'],
             ['the medicine tastes terrible', 'the capsule and '
              'its shell']],
            highlight=[0]),
      fig_cap='Five questions, five answers. Listen for which '
              'question Dr Ricci calls the oldest one.',
      script=[('Dr Ricci', 'Good morning. On the bench in front '
               'of me there is one medicine — and it is here in '
               'four shapes. A tablet, a mixture, a cream and an '
               'inhaler. Same medicine, four forms. Today I want '
               'you to stop seeing shapes and start seeing '
               'answers.'),
              ('Dr Ricci', 'Every dose form answers a question '
               'that a body asked. The oldest question is the '
               'child’s question: I cannot swallow that. For '
               'thousands of years, families crushed and mixed '
               'and hoped. The measured mixture is the '
               'profession’s answer — a liquid, with a spoon '
               'that makes the dose exact.'),
              ('Dr Ricci', 'The skin asks a different question: '
               'the problem is here, on the surface — why send '
               'the medicine through the whole body? The cream '
               'is the answer. It is applied where the problem '
               'sits, and the rest of the body is left in '
               'peace.'),
              ('Dr Ricci', 'The lungs ask the hardest question: '
               'the medicine must land here, deep inside, and '
               'nowhere else. The inhaler is a small machine '
               'built as the answer. Two puffs, and the medicine '
               'is standing exactly where it works.'),
              ('Dr Ricci', 'And the capsule? The capsule answers '
               'a simple question: this medicine tastes '
               'terrible. The shell carries it past the tongue '
               'and dissolves in the stomach, where taste does '
               'not matter.'),
              ('Dr Ricci', 'So when you pick up a form this '
               'week, do not ask what it looks like. Ask what '
               'question it answers. A form is never '
               'decoration. It is an answer with a name — and '
               'next week, the prescription will ask you for '
               'that name exactly.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what a form is, in Dr '
                 'Ricci’s words.',
          how='Use the question-behind-each-form table. Decide, '
              'then listen.',
          example='For Dr Ricci, a form is   a) a decoration   b) an '
                  'answer   c) a price.   Answer: b',
          bank=['the mixture', 'the cream', 'the inhaler',
                'the capsule'],
          bank_head='The four answers in the lecture',
          pics=['liquidbottle', 'drop', 'send', 'pill'],
          pairs=[('The oldest question comes from   a) the lungs   '
                  'b) the child   c) the skin', 'b'),
                 ('The cream answers the question of   a) the '
                  'surface   b) the stomach   c) the taste', 'a'),
                 ('The shell of the capsule answers   a) a terrible '
                  'taste   b) a high price   c) a long name', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing '
                                          'word.',
               example='Same medicine, four forms.',
               pairs=[('Stop seeing shapes and start seeing '
                       '____________.', 'answers'),
                      ('The oldest question is the child’s '
                       'question: I cannot ____________ '
                       'that.', 'swallow'),
                      ('It is applied where the problem '
                       '____________.', 'sits'),
                      ('The medicine must land here, deep inside, '
                       'and ____________ else.', 'nowhere'),
                      ('The shell carries it past the '
                       '____________.', 'tongue'),
                      ('A form is never ____________.', 'decoration')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is on the bench?  (one medicine, in '
                       'four shapes)',
               pairs=[('What is on the bench?',
                       'one medicine, in four forms'),
                      ('What did families do before the measured '
                       'mixture?',
                       'crushed and mixed and hoped'),
                      ('Why is the cream kind to the rest of the '
                       'body?',
                       'it works on the surface and leaves the '
                       'body in peace'),
                      ('What question does the capsule answer?',
                       'this medicine tastes terrible'),
                      ('What will the prescription ask for next '
                       'week?',
                       'the exact name of the form')])),
 dict(title='The tray of unnamed things', genre='bench tutorial',
      what='Petra walking Lina along a tray of forms, asking for '
           'the name of each one',
      speakers=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'What is this one called?'),
                  ('R', 'It is called a capsule — the shell '
                        'carries the medicine.'),
                  ('L', 'And these, counted one by one?'),
                  ('R', 'They are drops. Eye, ear or nose.'),
                  ('L', 'Good. The name first; everything else '
                        'follows the name.')],
      conv_cap='A tray, a question, a name — repeated until the '
               'names arrive without thinking.',
      fig=F.step_sequence('HOW THE NAMING GAME RUNS',
            ['Petra holds up a form from the tray.',
             'Lina gives the class: it is a solid dose form.',
             'Lina gives the name: it is called a tablet.',
             'Lina gives the plural: one tablet, two tablets.',
             'The hard ones come last: suppositories, and the '
             'forms that look alike.'],
            note='Class, name, plural — in that order, for every '
                 'object on the tray.'),
      fig_cap='The naming game, before you hear it played.',
      script=[('Petra', 'The tray game. I hold something up; you '
               'name it. Class first, then name, then plural. '
               'Ready?'),
              ('Lina', 'Ready.'),
              ('Petra', 'This white disc.'),
              ('Lina', 'It is a solid dose form. It is called a '
               'tablet. One tablet, two tablets.'),
              ('Petra', 'This one — a shell in two halves.'),
              ('Lina', 'It is called a capsule. The medicine is '
               'inside the shell. One capsule, two capsules.'),
              ('Petra', 'This bottle, thick and sweet.'),
              ('Lina', 'A mixture — a liquid dose form, measured '
               'with a spoon. We shake it first.'),
              ('Petra', 'Why do we shake it?'),
              ('Lina', 'So the medicine is spread through the '
               'whole liquid, and every spoonful is equal.'),
              ('Petra', 'Good. This small tube?'),
              ('Lina', 'A cream. It is applied to the skin, in a '
               'thin layer.'),
              ('Petra', 'And its heavier brother?'),
              ('Lina', 'The ointment. Greasy, and it stays on '
               'the skin longer.'),
              ('Petra', 'This tiny bottle with the long nose?'),
              ('Lina', 'Drops. Counted one by one — eye, ear or '
               'nose.'),
              ('Petra', 'Now the one everybody fears. This long rounded shape.'),
              ('Lina', 'A suppository. One suppository, two '
               'suppositories — the y becomes ies.'),
              ('Petra', 'Perfect. Last question. Why do I make '
               'you say the plural every time?'),
              ('Lina', 'Because labels count things. Take two '
               'tablets is a plural; the label is wrong if the '
               'word is wrong.'),
              ('Petra', 'The name first. Everything else in this '
               'building follows the name.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose the order of the naming '
                 'game.',
          how='Use the naming-game figure. Decide, then listen.',
          example='The order is   a) plural, name, class   b) class, '
                  'name, plural   c) name only.   Answer: b',
          bank=['the class', 'the name', 'the plural', 'the '
                'route'],
          bank_head='The parts of a full answer',
          pics=['tick', 'pen', 'counttriangle', 'door'],
          pairs=[('The game starts with   a) the plural   b) the '
                  'class   c) the price', 'b'),
                 ('The mixture is shaken so that   a) it looks nice '
                  '  b) every spoonful is equal   c) it opens '
                  'easily', 'b'),
                 ('The plural matters because   a) labels count '
                  'things   b) it sounds polite   c) exams ask '
                  'it', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='Class first, then name, then plural.',
               pairs=[('It is a solid dose form. It is called a '
                       '____________.', 'tablet'),
                      ('The medicine is inside the '
                       '____________.', 'shell'),
                      ('So the medicine is spread through the '
                       'whole liquid, and every spoonful is '
                       '____________.', 'equal'),
                      ('Greasy, and it stays on the skin '
                       '____________.', 'longer'),
                      ('Counted one by one — eye, ear or '
                       '____________.', 'nose'),
                      ('Because labels ____________ things.', 'count')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is the order of the game?  (class, '
                       'name, plural)',
               pairs=[('What is the order of the game?',
                       'class first, then name, then plural'),
                      ('Why is the mixture shaken?',
                       'so every spoonful carries the same '
                       'medicine'),
                      ('How do the cream and the ointment '
                       'differ?',
                       'the ointment is greasy and stays on '
                       'longer'),
                      ('Which plural changes its letters?',
                       'suppository — the y becomes ies'),
                      ('Why does Petra demand the plural?',
                       'labels count things; a wrong word makes '
                       'a wrong label')])),
 dict(title='The word “pills”', genre='student discussion',
      what='Lina and Marcus arguing about the everyday word pills, '
           'and what it hides',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'My grandmother calls everything '
                        '“pills”.'),
                  ('R', 'Mine too — drops, creams, the lot.'),
                  ('L', 'It is a warm word. And it hides '
                        'everything that matters.'),
                  ('R', 'A capsule you must not open. A tablet '
                        'you swallow whole.'),
                  ('L', 'One word, many forms — and the '
                        'differences are the medicine.')],
      conv_cap='An everyday word, held up to the light by two '
               'students.',
      fig=F.contrast('ONE WORD, OR THE RIGHT WORD',
            'EVERYTHING IS “PILLS”', ['Take your pills, Grandma.',
                                      'The drops are pills; the '
                                      'patch is pills.',
                                      'Nobody knows which is '
                                      'which.',
                                      'The instructions melt into one.'],
            'EVERY FORM HAS ITS NAME', ['The tablet is swallowed '
                                        'whole.',
                                        'The drops are counted '
                                        'into the eye.',
                                        'The patch is changed '
                                        'once a day.',
                                        'Each name carries its '
                                        'own instruction.'],
            'one word, one blur', 'one name, one action'),
      fig_cap='The family word and the professional words. Both '
              'have their place — and only one belongs on a '
              'label.',
      script=[('Marcus', 'My grandmother has a box at home. She '
               'calls everything in it her pills.'),
              ('Lina', 'Everything? The drops too?'),
              ('Marcus', 'The drops, the cream, the inhaler. '
               'Pills, pills, pills.'),
              ('Lina', 'Mine says the same word in Bulgarian. I '
               'think every language has that word.'),
              ('Marcus', 'It is a warm word. I like it, at '
               'home.'),
              ('Lina', 'So do I. But look what it hides. Her '
               'capsule must be swallowed whole — the shell is '
               'doing a job. If everything is a pill, who tells '
               'her that?'),
              ('Marcus', 'And her patch is not swallowed at '
               'all. Imagine the instruction take one daily '
               'landing on the wrong thing.'),
              ('Lina', 'That is the point, isn’t it? The name '
               'carries the instruction. Tablet means swallow '
               'whole. Drops means count them into the eye. '
               'Patch means stick it on and change it.'),
              ('Marcus', 'So when we write a label, the form '
               'word is not decoration. It is half the '
               'instruction.'),
              ('Lina', 'And when her doctor says pills, '
               'kindly, at her kitchen table — that is fine. '
               'The warm word belongs at home.'),
              ('Marcus', 'But not on the bench, and not on a '
               'label. On the bench we say the name.'),
              ('Lina', 'One word for love, one word for work. I '
               'am going to teach my grandmother the difference '
               'anyway.'),
              ('Marcus', 'Good luck. Mine has called the '
               'inhaler a pill for twenty years.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what the word “pills” '
                 'does.',
          how='Look at the one-word figure. Decide, then listen.',
          example='The word pills   a) names exactly   b) hides the '
                  'differences   c) is on every label.   Answer: b',
          bank=['the capsule', 'the patch', 'the drops', 'the '
                'label'],
          bank_head='The things the word covers up',
          pics=['pill', 'form', 'drop', 'pen'],
          pairs=[('Marcus’s grandmother calls the inhaler   a) a '
                  'spray   b) a pill   c) a puff', 'b'),
                 ('The shell of her capsule   a) is doing a job   '
                  'b) is decoration   c) tastes sweet', 'a'),
                 ('The students decide the warm word belongs   a) '
                  'on labels   b) at home   c) on the bench', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the '
                                          'missing word.',
               example='She calls everything in it her pills.',
               pairs=[('I think every language has that '
                       '____________.', 'word'),
                      ('The shell is doing a ____________.', 'job'),
                      ('The name carries the '
                       '____________.', 'instruction'),
                      ('The form word is not decoration. It is '
                       'half the ____________.', 'instruction'),
                      ('The warm word belongs at '
                       '____________.', 'home'),
                      ('On the bench we say the '
                       '____________.', 'name')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What is in the grandmother’s box?  (drops, '
                       'cream, inhaler — all called pills)',
               pairs=[('What is in the grandmother’s box?',
                       'drops, a cream, an inhaler — all called '
                       'pills'),
                      ('What does the warm word hide?',
                       'the differences — and the differences '
                       'carry the instructions'),
                      ('What does the name tablet carry with it?',
                       'swallow it whole'),
                      ('Where does the warm word belong?',
                       'at home, at the kitchen table'),
                      ('Where must the exact name be used?',
                       'on the bench and on the label')])),
],

speaking=[
 dict(title='The tray game, played by you', genre='scripted model',
      rubric='Name five forms from the tray: class, name, plural — '
             'in that order, like Lina.',
      how='Work in pairs. One partner points at a form on the '
          'tray figure; the other gives the three-part answer. '
          'Swap after five forms.',
      model=[('Partner', 'This white disc.'),
             ('You', 'It is a solid dose form.'),
             ('You', 'It is called a tablet.'),
             ('You', 'One tablet, two tablets.'),
             ('Partner', 'And this shell in two halves?'),
             ('You', 'A capsule — one capsule, two capsules.')],
      conv=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'This white disc.'),
                  ('R', 'A solid dose form, called a tablet.'),
                  ('L', 'Plural?'),
                  ('R', 'One tablet, two tablets.')],
      frame=[['Change this', 'To this'],
             ['the white disc', 'any form on the tray'],
             ['a tablet', 'its right name'],
             ['two tablets', 'its right plural'],
             ['five forms', 'as many as you can in two minutes']],
      fig=F.phrase_box('THE THREE-PART ANSWER', [
          ('Class', ['It is a solid dose form.']),
          ('Name', ['It is called a tablet.']),
          ('Plural', ['One tablet, two tablets.']),
          ('If unsure', ['What is this one called, exactly?']),
          ('Never', ['“Some medicine.” “Those white ones.”'])]),
      fig_cap='Three parts, one breath. The fourth line is the '
              'honest one: asking for a name is professional; '
              'guessing is not.',
      checklist=['every answer had class, name and plural',
                 'the hard plurals were said, not avoided',
                 'an unknown form got a question, not a guess',
                 'the speed rose without the order breaking']),
 dict(title='Defining without the name', genre='definition game',
      rubric='Define a form without saying its name; your partner '
             'names it.',
      how='Define with is a and the route. Your partner answers with it is called. Three forms each, then swap.',
      model=[('You', 'It is a liquid dose form, measured with a '
              'spoon, and you shake it first.'),
             ('Partner', 'It is called a mixture.'),
             ('You', 'It is a form that sticks to the skin and '
              'works hour by hour.'),
             ('Partner', 'It is called a patch.'),
             ('You', 'It is a solid form that melts at body '
              'temperature.'),
             ('Partner', 'A suppository — two suppositories.')],
      frame=[['Change this', 'To this'],
             ['a liquid dose form', 'the class of your form'],
             ['measured with a spoon', 'what is done with it'],
             ['you shake it first', 'one detail that gives it away'],
             ['three forms', 'harder ones each round']],
      fig=F.contrast('WHAT NAMES, AND WHAT DOES NOT',
            'WEAK WORDS', ['It is white.', 'It is small.',
                          'My uncle takes it.'],
            'STRONG WORDS', ['It is a liquid, measured with a '
                           'spoon.',
                           'It is applied to the skin, in a thin '
                           'layer.',
                           'It carries the medicine into the '
                           'lungs.'],
            'colour and size name nothing', 'class and route name '
            'everything'),
      fig_cap='White and small describe half the bench. Class and '
              'route describe exactly one thing.',
      checklist=['every turn used is a and a class',
                 'colour and size never did the naming',
                 'every answer used is called',
                 'the route appeared in at least three turns']),
 dict(title='Explaining a form to a patient’s family',
      genre='role-play with a task',
      rubric='A family member calls everything “pills”. Explain one '
             'form’s name and what the name asks them to do.',
      how='Student A is the family member, warm and confused. '
          'Student B explains one form — kindly, with its name and '
          'its action. Then swap.',
      model=[('Family', 'So these are the new pills for her '
              'chest.'),
             ('You', 'Nearly — this one is called an inhaler.'),
             ('You', 'It is not swallowed. It carries the '
              'medicine into the lungs.'),
             ('Family', 'So she breathes it in?'),
             ('You', 'Exactly — two puffs, like this. The name '
              'tells you: inhaler, to inhale.'),
             ('Family', 'Inhaler. I will write that on the '
              'box.')],
      conv=['Lina Petrova', 'the patient’s son'],
      conv_lines=[('L', 'This one is called an inhaler.'),
                  ('R', 'Not a pill, then?'),
                  ('L', 'Not a pill. It is breathed in — two '
                        'puffs.'),
                  ('R', 'Inhaler. I will remember.')],
      cards=[dict(who='Family card 1', brief='Your mother has a '
                  'new capsule. You want to open it and mix it '
                  'into her tea, because that is what you do '
                  'with her other medicines. The student must '
                  'explain the shell — and route the opening '
                  'question to the pharmacist, deciding nothing '
                  'alone.'),
             dict(who='Family card 2', brief='Your father calls '
                  'his patch his “sticker pill” and sometimes '
                  'forgets whether he changed it. The student '
                  'must give the real name and the once-a-day '
                  'habit that goes with it.')],
      fig=F.step_sequence('EXPLAINING A NAME, KINDLY',
            ['Keep the warm word warm: never laugh at '
             '“pills”.',
             'Give the real name once, clearly: it is called an '
             'inhaler.',
             'Attach the action to the name: inhaler — breathed '
             'in, two puffs.',
             'Let them say it back once.',
             'Anything about changing a form — opening, '
             'crushing, mixing — goes to the pharmacist, not to '
             'you.'],
            stop_points=[4],
            note='The marked step is the student’s line: naming '
                 'is yours; changing a form is a decision, and '
                 'decisions belong to the pharmacist.'),
      fig_cap='Five moves for one name. The last one is the '
              'boundary this whole book keeps.',
      checklist=['the family word was respected, not laughed at',
                 'the real name was given with is called',
                 'the action travelled with the name',
                 'the opening question went to the pharmacist']),
],

reading=[
 dict(title='Why one medicine has many forms',
      genre='textbook extract',
      fig=F.mini_table('THE SAME MEDICINE, FIVE WAYS',
            ['The form', 'The question it answers'],
            [['the tablet', 'cheap, exact, easy to carry'],
             ['the mixture', 'for the person who cannot '
              'swallow'],
             ['the cream', 'for the problem that sits on the '
              'skin'],
             ['the inhaler', 'for the medicine that must reach '
              'the lungs'],
             ['the patch', 'for the dose that must arrive slowly, '
              'all day']],
            highlight=[1]),
      fig_cap='Five forms of one medicine. Each row is a person, '
              'not a shape.',
      pre=dict(rubric='Look at the table. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which form exists for a person, not for a '
                      'place in the body?',
                      'Which form carries its dose slowly, across '
                      'a whole day?']),
      text=[
       'Walk along any dispensary shelf and the first thing you see is how many kinds there are: discs and shells, bottles and tubes, '
       'sprays and patches. A new student can mistake this for a mess, or for marketing. It is neither. Every form on '
       'the shelf exists because somebody, somewhere, could not '
       'use the form that already existed. The history of dose '
       'forms is a history of problems, each one answered with a '
       'shape.',
       'Begin with the tablet, the king of forms. It is cheap to '
       'make in millions, exact in its dose, dry and stable on a '
       'shelf, and small enough to carry in a pocket. If every '
       'patient were an adult with a good throat, a good memory '
       'and a stomach that medicines do not upset, the tablet '
       'might be the only form we need. But patients are not all '
       'like that — and each way they differ is the start of '
       'another form.',
       'The child is the oldest exception. A three-year-old '
       'cannot swallow a tablet, and cutting a tablet in half with a kitchen knife makes a guess, not a dose. The mixture '
       'answers: the medicine is spread evenly through a liquid, '
       'and a marked spoon or an oral syringe turns the dose '
       'into something a parent can measure exactly. The same '
       'answer serves the older patient with a weak swallow, and people who simply cannot manage a solid form.',
       'The skin asks the next question. If the problem is a '
       'rash on one arm, why send the medicine through the '
       'stomach, the blood and the whole body to reach it? The '
       'cream and the ointment put the medicine where the '
       'problem lives and nowhere else. The choice between them '
       'is itself an answer: the light cream for the wet rash, the greasy ointment for the dry one, staying '
       'longer on the skin.',
       'Some parts of the body cannot be reached from outside at all, and '
       'the stomach route is too slow or too wasteful for them. '
       'The lungs are the great example. An inhaler is a small machine that turns a dose into a fine cloud and carries it down the airways. The medicine lands on the exact tissue that needs it. A tablet for the same problem would wash the whole body in medicine so that a little could arrive at the lungs. The inhaler delivers almost all of it to the target.',
       'And some doses must arrive slowly. A patch holds its '
       'medicine in a layer against the skin and releases it '
       'hour by hour, so the patient who would forget a tablet at lunchtime wears their dose instead. The suppository, which students laugh at and nurses respect, answers the '
       'hardest room of all: the patient whose stomach can keep nothing down by mouth.',
       'So read the shelf as a list of people. The tablet is the healthy adult; the mixture is the child and the weak swallow; the cream is the problem on the surface. The inhaler is the lungs; the patch is the forgetful day; the suppository is the stomach that cannot hold. '
       'When Unit 3 puts a prescription in your hand, the form written on it will be a decision about a person. You will be expected to know what the decision means.'],
      source=('Dose forms exist to serve different patients and '
              'routes; form choice follows the patient and the '
              'target tissue.',
              'Standard pharmaceutics teaching, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What can a new student mistake the shelf '
                       'for?  (chaos, or marketing)',
               pairs=[('What can a new student mistake the shelf '
                       'for?',
                       'chaos, or marketing'),
                      ('Why is the tablet the king of forms?',
                       'cheap, exact, stable and easy to carry'),
                      ('Why is half a tablet from a kitchen knife '
                       'not a dose?',
                       'it is a guess — nothing was measured'),
                      ('What does the inhaler do that a tablet '
                       'cannot?',
                       'it lands the medicine on the lungs '
                       'directly'),
                      ('Who is the patch for?',
                       'the person who would forget a midday '
                       'dose'),
                      ('What is the shelf, read correctly?',
                       'a list of people, not of shapes')])},
      post=dict(kind='short', rubric='Why is it built this way? '
                                     'Answer in a few words.',
               example='Why does variety exist on the shelf?  '
                       '(every form answers somebody’s problem)',
               pairs=[('Why does variety exist on the shelf?',
                       'each form exists because somebody could '
                       'not use the others'),
                      ('Why would the tablet alone not be '
                       'enough?',
                       'patients differ — in swallow, memory, '
                       'stomach and age'),
                      ('Why are the cream and ointment two forms, '
                       'not one?',
                       'light for the weeping rash, greasy for '
                       'the dry one'),
                      ('Why does Unit 3 need this unit first?',
                       'the prescription names a form, and the '
                       'name is a decision about a person')])),
 dict(title='The grammar of the shelf', genre='annotated scene',
      fig=F.contrast('TWO STUDENTS, ONE SHELF',
            'THE POINTING STUDENT', ['Those white ones, next to '
                                     'the boxes.',
                                     'The liquid thing for '
                                     'coughs.',
                                     'You know — the skin '
                                     'stuff.',
                                     'The breathing one.'],
            'THE NAMING STUDENT', ['The tablets, in the '
                                   'blister packs.',
                                   'The cough mixture — shake, '
                                   'then measure.',
                                   'The ointment, for the dry '
                                   'rash.',
                                   'The inhaler — two puffs, '
                                   'into the lungs.'],
            'needs a finger to point', 'works over the phone, on '
            'a label, in the dark'),
      fig_cap='Two students describing one shelf. Only one of them '
              'could do it over the telephone.',
      pre=dict(rubric='Look at the two columns. Find three things.',
               how='Twenty seconds. You will read about each one '
                   'next.',
               items=['what the pointing student needs that the '
                      'naming student does not',
                      'which column could be written on a label',
                      'which column works when the thing is not '
                      'in the room']),
      text=[
       'There is a test for professional language, and it is '
       'simpler than it sounds: can your sentence do its work '
       'over the telephone? A finger pointing at a shelf works '
       'only in the room. A name works anywhere — in the room, '
       'on a label, over the phone to a prescriber, in a record '
       'read by a colleague three years later. This unit’s '
       'grammar, small as it looks, is the machine that makes '
       'language work at a distance.',
       'Watch the two students in the figure. The pointing '
       'student is not stupid; in the room, pointing works, '
       'and we all talk this way at home. Those white ones '
       'finds the tablets when the tablets are in front of '
       'you. But move one step away — to the phone, the label, '
       'the record — and the pointing collapses. Which white '
       'ones? There are forty white things on that shelf. The '
       'words were never carrying the meaning; the finger was.',
       'The naming student carries the meaning in the words. '
       'It is a mixture puts the thing in its class, and the '
       'class brings its instructions with it: liquid, so '
       'shake it; measured, so use the spoon, never a guess. '
       'It is called an ointment picks one thing out of the '
       'world exactly, and the exactness travels. A colleague '
       'who reads the ointment, applied at night does not need '
       'you, your finger, or the room. The sentence works '
       'alone.',
       'This is why your teachers are strict about is a and is '
       'called, and even about plurals. Take two tablets '
       'counts; take two tablet is not just bad grammar, it is '
       'a label that reads wrongly out loud. A plural that changes its letters — one suppository, two suppositories — must be known, not guessed. A written s in the wrong place changes what a tired reader understands at eight in the evening. The strictness is not about examinations. It is about the distance your words must travel: every label is read in a room you are not in, by a person you cannot help, at an hour you cannot choose.',
       'There is also a quieter lesson in the naming column: '
       'the honest question. The naming student is not the '
       'student who knows every name; nobody does, on the '
       'first day. The naming student is the one who refuses '
       'to guess. What is this one called, exactly? is a '
       'professional sentence — more professional than a '
       'confident wrong name, which is the most dangerous '
       'sentence on any bench.',
       'So practise the small machine until it runs without '
       'you thinking about it. Class, with is a. Name, with is '
       'called. Count, with the right plural. Then test '
       'yourself the professional way: describe tonight’s '
       'shelf to somebody who cannot see it, and see how far '
       'your words travel without your finger.'],
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='What is the test for professional '
                       'language?  (does it work over the '
                       'telephone?)',
               pairs=[('What is the test for professional '
                       'language?',
                       'whether the sentence works over the '
                       'telephone'),
                      ('When does pointing work perfectly '
                       'well?',
                       'in the room, with the thing in front of '
                       'you'),
                      ('What was carrying the meaning in those '
                       'white ones?',
                       'the finger, not the words'),
                      ('What does is a bring with the class?',
                       'the class’s instructions — shake it, '
                       'measure it'),
                      ('Why do plurals matter on labels?',
                       'labels count things, and a wrong letter '
                       'misreads out loud'),
                      ('What is the most dangerous sentence on a '
                       'bench?',
                       'a confident wrong name')])},
      post=dict(kind='short', rubric='What is missing? Write what the naming student says instead.',
               example='“Those white ones.”  (the tablets, in the '
                       'blister packs)',
               pairs=[('“Those white ones.”',
                       'the tablets, in the blister packs'),
                      ('“The liquid thing for coughs.”',
                       'the cough mixture — shaken, then '
                       'measured'),
                      ('“You know — the skin stuff.”',
                       'the ointment, for the dry rash'),
                      ('“The breathing one.”',
                       'the inhaler — two puffs, into the '
                       'lungs')])),
 dict(title='The name is half the instruction', genre='explainer',
      fig=F.step_sequence('WHAT A FORM’S NAME CARRIES',
            ['Tablet: swallow it whole, with water.',
             'Capsule: swallow it whole — the shell is doing a '
             'job.',
             'Mixture: shake, then measure; never guess.',
             'Drops: count them, one by one, into the right '
             'place.',
             'Patch: stick it on, and change it on time.'],
            note='Five names, five instructions. The instruction '
                 'rides inside the name, free of charge.'),
      fig_cap='Say the name and you have already said half of '
              'what to do.',
      pre=dict(rubric='Before you read: one minute with your '
                      'partner.',
               how='Answer in your own words. Then read, and '
                   'compare your answers with the text and with '
                   'the everyday words used in your own country.',
               items=['What does your family call medicines at '
                      'home, in your language?',
                      'Which forms would that word describe '
                      'badly, and what could go wrong?']),
      text=[
       'Every family has a word like pills. It is said at '
       'kitchen tables in every language: take your pills, did '
       'you take your pills, where are my pills. The word is '
       'warm, worn smooth by love and habit, and inside a '
       'family it works, because the box is on the table and '
       'everyone knows what is in it. Nothing in this unit asks '
       'you to correct your grandmother.',
       'But carry that word into professional work and watch '
       'what it drops. A capsule, inside the family word, is just another pill. So why not open it and mix the powder into tea, as the family has always done with bitter things? Yet many capsules are built as shells on purpose. The shell can carry the medicine past the tongue, protect it from the stomach, or let it out slowly across the day. Opening one can undo the '
       'building. Whether one particular capsule may ever be opened is a real question. It is a pharmacist’s question, answered from the reference shelf — never a guess at a kitchen table or a counter.',
       'The patch, inside the family word, disappears '
       'entirely. Take one daily sounds like swallowing, and there are true stories of patches swallowed and tablets taped to arms. These are gentle comedies when they are caught, and not comedies at all when they are not. The '
       'drops, the sprays, the suppositories: each one, '
       'flattened into pill, loses the action that makes it '
       'work.',
       'This is the deep reason your course drills is called. '
       'The professional name is not vocabulary for show. Each form’s name carries half its instruction '
       'inside it, free of charge. Tablet says: swallow me '
       'whole. Mixture says: shake me, then measure me. Drops '
       'says: count me, one by one, into the right place. '
       'Patch says: stick me on, and take the old one off. A '
       'person who holds the right name holds half the right '
       'behaviour — before any leaflet is opened.',
       'The skill this asks of you is double. On the bench and '
       'the label, you use the exact name, always: that is the '
       'easy half. The harder half is at the counter and the '
       'kitchen table, where the family word rules. There you respect the warm word, because nobody was ever helped by being corrected about their grandmother’s pills. Then you attach the real name kindly where it matters: this one is called an inhaler; it is breathed in, not swallowed. One sentence, no blame, and the real name begins its work in that family.',
       'So the unit ends where it started, with one medicine '
       'in many shapes. The shapes are answers to people. The names carry hidden instructions. And you now hold both halves of the skill: the exact word for the work, and the kind word for the kitchen. The craft is knowing, each time, which room you are standing in.'],
      source=('Form names encode handling instructions; '
              'confusing form names is a recognised source of '
              'medication error.',
              'Standard medicines-safety teaching, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few '
                                            'words.',
               example='Why does the family word work at home?  '
                       '(the box is on the table; everyone knows '
                       'it)',
               pairs=[('Why does the family word work at home?',
                       'the box is on the table and everyone '
                       'knows what is in it'),
                      ('Why are many capsules built as shells?',
                       'to pass the tongue, protect the '
                       'medicine, or let it out slowly'),
                      ('Who answers whether a capsule may be '
                       'opened?',
                       'the pharmacist, from the reference '
                       'shelf — never a guess'),
                      ('What happens to the patch inside the '
                       'word pills?',
                       'it disappears — take one daily sounds '
                       'like swallowing'),
                      ('What does each form’s name carry?',
                       'half its instruction, free of charge'),
                      ('What is the harder half of the skill?',
                       'respecting the warm word and attaching '
                       'the real name gently')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the '
                 'correction in ten words or fewer.',
          how='Then say the name-is-half-the-instruction idea in '
              'your own words.',
          example='The unit asks you to correct your grandmother.  '
                  '—  false: the warm word is respected at home',
          bank=['the shell', 'the patch', 'the exact name',
                'the kind word'],
          bank_head='The four ideas of the reading',
          pics=['pill', 'form', 'pen', 'person'],
          pairs=[('Opening a capsule can undo what it was built '
                  'to do.', 'true'),
                 ('Whether a capsule may be opened is decided at '
                  'the counter.',
                  'false — the pharmacist answers it, from the '
                  'reference shelf'),
                 ('Patches have really been swallowed because of '
                  'the word pills.', 'true'),
                 ('The professional name is vocabulary for its '
                  'own sake.',
                  'false — the name carries half the '
                  'instruction'),
                 ('The family word should be used on labels, for '
                  'kindness.',
                  'false — labels take the exact name; kindness '
                  'lives at the counter')])),
],

writing=[
 dict(title='The form card', genre='reference card',
      rubric='Write a card for one dose form: class, name, plural, '
             'route, and the action that rides in the name.',
      how='Five lines, one form. Choose a form nobody else at your '
          'table chose.',
      fig=F.form_annotated('THE CARD, LINE BY LINE', 'FIVE LINES',
            [('Class', 'it is a solid dose form'),
             ('Name', 'it is called a tablet'),
             ('Plural', 'one tablet, two tablets'),
             ('Route', 'by mouth — the oral route'),
             ('Action', 'swallowed whole, with water')],
            callouts=[(2, 'the plural is written out, not '
                       'assumed'),
                      (4, 'the action is the name’s own '
                       'instruction')]),
      fig_cap='Five lines that hold everything this unit knows '
              'about one form.',
      model=['It is a solid dose form.',
             'It is called a tablet.',
             'One tablet, two tablets.',
             'The route is by mouth — the oral route.',
             'The action: swallowed whole, with water.'],
      scaffold=['The class, with is a', 'The name, with is '
                'called', 'The plural, written out', 'The route', 'The '
                'action in the name'],
      checklist=['is a and is called both appeared',
                 'the plural was written out in full',
                 'the route was named',
                 'the action matched the name']),
 dict(title='The plural table', genre='table',
      rubric='Build the plural table for eight forms, sorted by '
             'their rule.',
      how='Three columns: add s, add es, y becomes ies. Put each '
          'form in its column and write both words in full.',
      fig=F.mini_table('THE THREE PLURAL RULES',
            ['Rule', 'Example'],
            [['add s', 'tablet → tablets, capsule → capsules'],
             ['after s, x, ch, sh: add es', 'box → boxes, patch '
              '→ patches'],
             ['consonant + y: ies', 'suppository → '
              'suppositories'],
             ['watch the odd ones', 'drops — usually already '
              'plural'],
             ['when unsure', 'say it out loud; the ear catches '
              'most errors']],
            highlight=[2]),
      fig_cap='Three rules carry nearly every form on the shelf. '
              'The highlighted one is the exam favourite.',
      model=['Add s: tablet → tablets; capsule → capsules; cream '
             '→ creams.',
             'Add es: box → boxes; patch → patches.',
             'Y becomes ies: suppository → suppositories.',
             'Already plural, usually: the drops.'],
      scaffold=['The add-s column', 'The add-es column', 'The '
                'ies column', 'The odd ones, noted'],
      checklist=['every form sat in exactly one column',
                 'both singular and plural were written out',
                 'patch and box landed in the es column',
                 'suppositories was spelled right']),
 dict(title='The kitchen-table sentence', genre='one sentence, '
            'twice',
      rubric='Write the same fact twice: once for the label, once '
             'for the kitchen table.',
      how='Take one form. Write the label line with the exact '
          'name. Then, in your own words, write the kind sentence '
          'that gives the family the name without blame.',
      fig=F.contrast('ONE FACT, TWO ROOMS',
            'FOR THE LABEL', ['The inhaler: two puffs, twice '
                              'daily.',
                              'Exact name, exact count.',
                              'No warmth needed; no reader '
                              'blamed.'],
            'FOR THE KITCHEN TABLE', ['This one is called an '
                                      'inhaler — it is breathed '
                                      'in, not swallowed.',
                                      'The warm word stays '
                                      'welcome.',
                                      'The real name arrives '
                                      'without a lecture.'],
            'the exact word for the work', 'the kind word for '
            'the kitchen'),
      fig_cap='The same fact, dressed for two rooms. A '
              'professional owns both sentences.',
      model=['Label: The inhaler — two puffs, twice daily.',
             'Kitchen table: I know the box says pills — this '
             'one is called an inhaler, and it is breathed in, '
             'not swallowed. Two puffs, like this.'],
      scaffold=['The label line, exact', 'The kitchen-table line, '
                'kind, with the name attached'],
      checklist=['the label line used the exact name and count',
                 'the kitchen line kept the warm word welcome',
                 'the real name arrived without blame',
                 'the action travelled with the name in both']),
],

review_intro='Five activities, one for each skill. None of them '
             'repeats a task you have already done: the terms are the '
             'same, the sentences are new. Do them in order. They take '
             'twenty-five minutes.',
review=[
 dict(skill='reading', title='The shelf, sorted',
   kind='sort', rubric='Sort the shelf: write M for a form that goes by mouth and N for one that does not.',
   columns=('M', 'N'),
   how='The test is the route, not the shape. Then name the route '
       'of two N forms out loud.',
   example='the mixture  —  M',
   bank=['by mouth', 'on the skin', 'into the lungs', 'drop by '
         'drop'],
   bank_head='The routes behind the letters',
   pics=['liquidbottle', 'drop', 'send', 'counttriangle'],
   pairs=[('the mixture', 'M'),
          ('the ointment', 'N'),
          ('the capsule', 'M'),
          ('the inhaler', 'N'),
          ('the tablet', 'M'),
          ('the eye drops', 'N')],
   fig=F.mini_table('SORTING BY ROUTE',
     ['Not this', 'But this'],
     [['is it big or small?', 'which way does it enter the '
       'body?'],
      ['is it liquid or solid?', 'where must the medicine '
       'land?'],
      ['what colour is it?', 'what does its name tell you to '
       'do?']]),
   fig_cap='Shape and colour sort nothing. The route sorts '
           'everything.'),
 dict(skill='listening', title='Four small things from 5.2',
   kind='choice', rubric='Listen to 5.2 once more and circle a, b '
                         'or c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions from part 5.',
   example='The tray game starts with   a) the plural   b) the '
           'class   c) the name.   Answer: b',
   bank=['the disc', 'the bottle', 'the tube', 'the long one'],
   bank_head='The four objects to listen for this time',
   pics=['tabletpill', 'liquidbottle', 'drop', 'pill'],
   pairs=[('The white disc is named as   a) a capsule   b) a '
           'tablet   c) a patch', 'b'),
          ('The thick, sweet bottle is   a) a mixture   b) drops  '
           ' c) a spray', 'a'),
          ('The heavier brother of the cream is   a) the patch   b) '
           'the ointment   c) the gel', 'b'),
          ('The long rounded shape is   a) a capsule   b) a '
           'suppository   c) an inhaler', 'b')],
   fig=F.mini_table('LISTENING FOR THE OBJECTS',
     ['Not this', 'But this'],
     [['the rules of the game', 'what each object was called'],
      ['the lesson', 'which object was feared'],
      ['the moral', 'the last line about names']]),
   fig_cap='The same tutorial, listened to for the objects '
           'themselves.'),
 dict(skill='speaking', title='The telephone test',
   rubric='Describe three forms to a partner who sits back to '
          'back with you, as if on the telephone.',
   how='No pointing, no “this one”. Class, name, plural, route. '
       'Your partner writes down what they heard, then you '
       'compare. Swap after three.',
   model=[('You', 'The first one is a liquid dose form.'),
          ('You', 'It is called a mixture. You shake it, then '
           'measure it with a spoon.'),
          ('Partner', 'A mixture. Shaken, then measured. Got '
           'it.'),
          ('You', 'The second is called an ointment — greasy, '
           'for the skin, applied at night.'),
          ('Partner', 'Ointment, skin, at night. Next.'),
          ('You', 'The third: one suppository, two '
           'suppositories. It melts at body temperature.')],
   checklist=['no pointing word survived — no this, no that '
              'one',
              'every form travelled with class and name',
              'the partner’s notes matched the forms',
              'one hard plural was used correctly'],
   fig=F.conversation('BACK TO BACK, LIKE A TELEPHONE',
     dict(name='Lina', role='describing the unseen shelf', skin='1',
          hair='brown', style='tied', tunic='teal'),
     dict(name='Marcus', role='writing what he hears', skin='5',
          hair='black', style='short', tunic='blue'),
     [('L', 'It is a liquid dose form, called a mixture.'),
      ('R', 'Mixture. What do I do with it?'),
      ('L', 'Shake it, then measure it — never guess.'),
      ('R', 'Shaken, measured. Your words arrived whole.')],
     note='If the words arrive whole without the finger, the '
          'naming machine works.'),
   fig_cap='The telephone test: the unit’s grammar, proved at a '
           'distance.'),
 dict(skill='writing', title='The definition pair',
   rubric='Write two one-sentence definitions: one for a form '
          'from this unit, one for a form nobody taught you.',
   how='Use is a, the class and the route. For the untaught form '
       '— a gel or a lozenge — build the sentence the same '
       'way and mark what you would check with the pharmacist.',
   model=['A spray is a liquid dose form, pushed out as a fine '
          'cloud, aimed where it lands.',
          'A lozenge is a solid dose form that is not swallowed '
          'but dissolves slowly in the mouth — route checked '
          'with the pharmacist.'],
   scaffold=['The taught form, defined in one sentence', 'The '
             'untaught form, built the same way, with the check '
             'marked'],
   checklist=['both sentences used is a and a class',
              'both sentences carried a route',
              'the untaught form’s guesswork was marked, not '
              'hidden',
              'neither sentence needed a finger'],
   fig=F.mini_table('BUILDING A DEFINITION',
     ['Part', 'Does what'],
     [['is a + class', 'puts it on the right shelf of the '
       'mind'],
      ['the route', 'says how it enters the body'],
      ['one detail', 'tells it apart from its neighbours'],
      ['the marked check', 'turns a guess into a question']],
     highlight=[3]),
   fig_cap='A definition is a machine with three parts — and an '
           'honest fourth when you are not sure.'),
 dict(skill='reading', title='Name or point?',
   kind='sort', rubric='Sort the phrases: write N for one that names and P for one that only points.',
   columns=('N', 'P'),
   how='The test: would it work on a label, or over the phone? '
       'Then fix two P phrases out loud.',
   example='those white ones  —  B',
   bank=['works on a label', 'needs a finger', 'carries an '
         'instruction', 'could mean forty things'],
   bank_head='What each phrase can and cannot do',
   pics=['pen', 'person', 'tick', 'cross'],
   pairs=[('those white ones', 'P'),
          ('the cough mixture, shaken then measured', 'N'),
          ('the skin stuff', 'P'),
          ('the ointment, applied at night', 'N'),
          ('her breathing thing', 'P'),
          ('the inhaler — two puffs, twice daily', 'N')],
   fig=F.contrast('NAMES AND POINTING WORDS',
     'NAMES', ['the cough mixture',
               'the ointment, at night',
               'the inhaler, two puffs'],
     'POINTING WORDS', ['those white ones',
               'the skin stuff',
               'her breathing thing'],
     'travel alone, anywhere', 'die one step from the shelf'),
   fig_cap='A name travels; a pointing phrase needs the room, the shelf and your finger.'),
],

fluency=dict(
  title='The tray, named whole',
  rubric='Name six forms out loud, with three different partners.',
  how='Three minutes with the first partner, two with the second, '
      'one with the third. Class, name, plural, route — the same '
      'six forms every time. Nothing new goes in.',
  content=['A tablet is a solid dose form — one tablet, two '
           'tablets — swallowed whole.',
           'A capsule is a shell with the medicine inside — '
           'swallowed whole, never opened without asking.',
           'A mixture is a liquid dose form — shaken, then '
           'measured with a spoon.',
           'A cream is applied to the skin, in a thin layer.',
           'An inhaler carries the medicine into the lungs — two '
           'puffs.',
           'One suppository, two suppositories — it melts at body '
           'temperature.'],
  words=['the tablet', 'the capsule', 'the mixture', 'the '
         'inhaler', 'the route', 'to swallow', 'to apply', 'to '
         'name'],
  fig_title='THREE MINUTES, THEN TWO, THEN ONE',
  point='You can put any form in its class with is a, and give its exact name with is called. You can count it with the right plural, and send it down the right route.',
  ask='Which form lost its plural first when you spoke faster — '
      'and which name, said wrongly, would change what a patient '
      'does at home?',
  icons=['tabletpill', 'pill', 'liquidbottle', 'send']),

cases_intro='Three short cases from the school and the teaching '
            'dispensary. Each one can be answered in more than one '
            'way. Work in threes. Say what you would do, and give a '
            'reason every time. The words you need are under each '
            'case.',
cases=[
 dict(tier='B', title='The leaflet that says “pills”',
  situation=['The student society is drafting a one-page leaflet '
             'for a local family event: how to store medicines at '
             'home. The draft says pills eleven times — for '
             'tablets, capsules, drops and one patch.',
             'Marcus says the warm word will reach the families. '
             'Lina says the mix-up will reach them too.'],
  who=['Lina Petrova', 'Marcus Oyelaran'],
  facts=['The leaflet is for families, not professionals.',
         'Pills covers four different forms in the draft.',
         'One instruction — keep them whole — is true for some '
         'forms and wrong for others.',
         'The event is in five days; the draft must be fixed, not thrown away.'],
  question='What do the students change, and what do they keep?',
  questions=['Where does the warm word still belong in the '
             'leaflet?',
             'Which of the four forms is hurt most by the one-word habit?',
             'How do you name forms for families without sounding '
             'like a textbook?'],
  words=['the tablet', 'the patch', 'to name', 'the route',
         'is called'],
  language=[('Keeping it warm', ['Your medicines — the word '
                                    'we all use at home.',
                                    'Each kind has its own name, '
                                    'and the name helps you.']),
            ('Naming without lecturing', ['The one that sticks is called a patch — it '
                                          'is never swallowed.',
                                          'Tablets and capsules '
                                          'are swallowed whole; '
                                          'drops are counted.'])],
  how='In threes. Five minutes. Rewrite two sentences of the '
      'leaflet both ways and read them aloud.',
  point='You can keep a warm word for the readers and still give '
        'each form its real name where the instruction depends on '
        'it.',
  ask='Say the leaflet’s patch sentence so a grandmother smiles '
      'and still never swallows a patch.',
  note='Both students are right: the warm word reaches people, and the mix-up reaches them too. The craft is sending one without the '
       'other.',
  icons=['form', 'pill', 'person', 'tick'],
  guidance=('Common practice', 'Patient-facing materials use '
            'plain language but name dose forms exactly where '
            'handling differs',
            'Common medicines-information practice, 2025–2026.')),
 dict(tier='C', title='The two bottles that look alike',
  situation=['In the teaching dispensary, two bottles stand on '
             'the practice bench: a cough mixture and ear drops, '
             'both brown glass, both with white caps. A '
             'first-year, tidying, has put them side by side on '
             'one shelf.',
             'Lina finds them. Nothing has gone wrong — yet the '
             'arrangement feels wrong, and she must say why in '
             'words, not feelings.'],
  who=['Lina Petrova', 'Samir Haddad'],
  facts=['The two forms share a look but not a route.',
         'One is measured in spoonfuls by mouth; one is counted '
         'in drops into the ear.',
         'The labels are correct; only the placing invites the '
         'mix-up.',
         'The teaching dispensary has a rule: likeness apart.'],
  question='What does Lina say, and where do the bottles go?',
  questions=['Why is “the labels are correct” not the end of the '
             'matter?',
             'What does the route have to do with shelf '
             'placing?',
             'How is this said to the first-year without blame?'],
  words=['the mixture', 'the drops', 'the route', 'to name',
         'the shelf'],
  language=[('Naming the risk', ['Two look-alike bottles, two '
                                 'different routes.',
                                 'A tired hand reaches for a '
                                 'look, not a label.']),
            ('Fixing without blame', ['Nothing went wrong — the '
                                      'shelf just made a wrong '
                                      'day easier.',
                                      'Likeness apart: the '
                                      'look-alikes live on '
                                      'different shelves.'])],
  how='In threes. Five minutes. One person defends the tidy '
      'shelf; the route argument must win kindly.',
  point='You can argue from the route — not from feelings — that '
        'look-alike forms with different routes must live apart.',
  ask='Say the sentence that moves the bottles and keeps the '
      'first-year proud of their tidying.',
  note='The first-year made the shelf neater and the day more dangerous. Both facts are true, and the kind sentence '
       'holds both.',
  icons=['liquidbottle', 'drop', 'shelfunit', 'tick']),
 dict(tier='C', title='The grandmother and the capsule',
  situation=['At a family dinner, Lina’s grandmother shows her a new capsule and a cup of tea. “You are the pharmacy '
             'student — I will just open it and mix it in, like '
             'I did with your uncle’s old powder. Watch.”',
             'Lina is a first-year student at a kitchen table, '
             'not a pharmacist — and the hand is already on the '
             'capsule.'],
  who=['Lina Petrova'],
  facts=['Some capsule shells are built to protect the medicine '
         'or release it slowly; opening can undo that.',
         'Whether this capsule may be opened is a reference '
         'question for a pharmacist.',
         'Lina is family, and a student: she can name, explain '
         'and route — not decide.',
         'The pharmacy that supplied it is open tomorrow '
         'morning.'],
  question='What does Lina say before the shell opens, and what '
           'does she not say?',
  questions=['How does she stop the hand without frightening her grandmother?',
             'What may a student explain, and what may she not '
             'decide?',
             'What is the one sentence for tomorrow morning’s '
             'pharmacy visit?'],
  words=['the capsule', 'the shell', 'to swallow', 'to name',
         'whole'],
  language=[('Stopping the hand, kindly', ['Wait — this shell '
                                           'may be doing a job. '
                                           'Let me explain.',
                                           'Some capsules are '
                                           'built to open '
                                           'slowly, inside '
                                           'you.']),
            ('Routing, not deciding', ['I am a student: I know '
                                       'the question, not the '
                                       'answer.',
                                       'Ask the pharmacist '
                                       'tomorrow: may this one '
                                       'be opened? They can '
                                       'check it properly.'])],
  how='In threes. Five minutes. One person is the grandmother, warm and quick; the explanation must land before the tea does.',
  point='You can use what this unit taught — the shell is part of the medicine — to pause a kitchen-table habit. The real question then goes to the pharmacist who can answer it.',
  ask='Say the two sentences: the one that pauses the hand, and '
      'the one that sends the question to the pharmacy.',
  note='The grandmother is not careless; she is experienced with a '
       'different medicine. The student’s job is a pause and a '
       'question, never a ruling at the table.',
  icons=['pill', 'person', 'book', 'tick']),
],

end_fig_title='THE DOSE FORMS, IN ONE PICTURE',
end_fig_steps=['The shelf is a list of people, not of shapes: each '
               'form answers somebody’s problem.',
               'Is a gives the class; is called gives the exact '
               'name.',
               'The plural is part of the name: labels count '
               'things.',
               'The route decides the form: by mouth, on the skin, '
               'into the lungs.',
               'The name carries half the instruction: tablet says '
               'swallow me whole.',
               'The warm family word is respected at home — and '
               'never written on a label.'],
end_fig_note='Six lines. If you only remember one, remember: the '
             'name carries half the instruction — so the name must '
             'be exact.',
end_fig_cap='The whole of Unit 2 on one page.',

p1_recap=['You have met one medicine in four shapes, and the idea '
          'under the shapes: every form answers a question a body '
          'asked.',
          'You have met the family word pills — and what it hides.'],
p1_ask='Which of the three warm-up questions was hardest to answer '
       'in English?',
p1_icons=['tabletpill', 'liquidbottle', 'send', 'pill'],
p2_recap=['Eight terms you can now use: the tablet, the capsule, the '
          'mixture, the inhaler, the route, to swallow, to apply, to '
          'name.',
          'Ten sentences that define, name and count every form on '
          'the bench.'],
p2_ask='Which three of the eight terms would you need to describe '
       'one form over the telephone?',
p3_recap=['You have gone from knowing a term when you see it to '
          'using it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page — '
       'singular and plural.',
p4_recap=['Is a puts a thing in its class; is called gives its exact '
          'name; the plural counts it.',
          'Three plural rules carry the shelf: add s, add es after '
          's, x, ch and sh, and y becomes ies.'],
p4_ask='Define two forms to the person next to you — one with is a, '
       'one with is called.',
p10_recap=['You can name every common form: class, name, plural, '
           'route.',
           'You can write the form card, the plural table and the '
           'kitchen-table sentence.',
           'Unit 3 puts a prescription in your hand — and it will '
           'ask for these forms by their exact names.'],
p10_ask='Name three forms to the person next to you — class, name, '
        'plural — without looking at the tray.',
)

for _i, _pt in enumerate([
    'You now know what a dose form is: an answer to a question a '
    'body asked, with a name.',
    'You now know the naming game — class, name, plural — and why '
    'the plural belongs to the label.',
    'You now know what the warm word pills hides, and which room '
    'each kind of word belongs in.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'Which question does each of the four '\
                           'forms on the bench answer?'
U['listening'][1]['ask'] = 'What is the order of the tray game, and '\
                           'why does the plural matter?'
U['listening'][2]['ask'] = 'Where does the word pills belong, and '\
                           'where must it never appear?'

for _i, _pt in enumerate([
    'You can name any form on the tray in three parts: class, '
    'name, plural.',
    'You can define a form by class and route — the two facts that name exactly one thing.',
    'You can give a family the real name kindly, and route the '
    'changing of a form to the pharmacist.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The shelf is a list of people: every form exists because '
    'somebody could not use the others.',
    'A name works over the telephone; a pointing phrase dies one '
    'step from the shelf.',
    'A form’s name carries half its instruction — and the warm '
    'family word, kept at home, carries none.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A form card holds class, name, plural, route and action — '
    'five lines, everything this unit knows.',
    'Three plural rules carry the whole shelf, and the written-out '
    'plural is what labels are made of.',
    'One fact wears two dresses: the exact line for the label, '
    'the kind line for the kitchen table.']):
    U['writing'][_i]['point'] = _pt
