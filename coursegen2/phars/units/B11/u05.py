# -*- coding: utf-8 -*-
import figs2 as F

U = dict(
num=5,
level='B1.1',
allow=['comma', 'commas', 'corridor', 'comfort', 'cousin', 'mild',
       'warmth', 'danger'],
title='Reading a Reference Entry',
strap='CEFR B1.1  ·  Grammar: relative clauses — that picks out, which adds, '
      'who and where  ·  The whole entry, read as a map',
threads={'domain': ['the entry', 'the sections', 'the edition'],
         'function': ['finding fast', 'describing structure', 'citing where']},
can_do=['name the sections of a reference entry and say what each one holds',
        'use that-clauses to pick out: the section that lists the cautions',
        'use which-clauses to add: the entry, which is updated every year',
        'find the section that answers a question, fast, without reading '
        'everything',
        'say where an answer came from: the entry, the section, the edition'],
recycles='Unit 4’s dose row, which now takes its place as one row among '
         'many — and the boundary that travels with it.',
prepares='Unit 6 compares two forms of one medicine, and the form section of '
         'this unit is where that comparison starts.',

warm=['A reference entry is one medicine’s whole page. What questions do you '
      'think it must answer?',
      'Nobody reads an entry from top to bottom. How do you think a '
      'professional reads it instead?',
      'Your answer is only as good as where it came from. What three things '
      'say where an answer came from?'],
warm_fig=F.mini_table('ONE ENTRY, SIX ROOMS',
    ['Section', 'The question it answers'],
    [['the name and form', 'what is this, and in what shape?'],
     ['the use', 'what is it for?'],
     ['the dose row', 'Unit 4’s row — how much, for which group?'],
     ['the cautions', 'when must the prescriber think again?'],
     ['the side effects', 'what can it do that nobody wants?'],
     ['the footnotes', 'the small print that changes the rooms above']],
    highlight=[3]),
warm_fig_cap='Six rooms. A question knocks; the right room answers.',
warm_fig2=F.icon_cards('FIVE WORDS OF THE ENTRY',
    [('the entry','book'),('the section','form'),('the heading','pen'),
     ('the form','tabletpill'),('to scan','flash')], cols=5,
    note='Five words. You will give a tour of a whole entry by the end of '
         'this unit.'),
warm_fig2_cap='The same five words, as pictures to point at.',
warm_fig_alt='A table showing the six sections of a reference entry — name '
             'and form, use, dose row, cautions, side effects, footnotes — '
             'each with the question it answers.',

preview_intro='Everything in this unit uses these eight terms and these ten '
              'sentences. Read this page first. Say each term out loud. Then '
              'come back to this page whenever a task stops making sense.',
set_fig_title='THE EIGHT TERMS OF UNIT 5',
set_fig_cap='The eight terms you will be able to use by the end of this unit.',
set=[
 dict(term='the entry', pos='noun', thread='domain',
      definition='one medicine’s whole page in the reference',
      example='The entry, which is updated every year, answers six kinds of '
              'question.',
      collocation='the whole entry  ·  look up the entry', recycle=[5, 6, 10]),
 dict(term='the section', pos='noun', thread='domain',
      definition='one room of the entry, with one job',
      example='The section that lists the cautions is the one professionals '
              'read twice.',
      collocation='the dose section  ·  section by section', recycle=[5, 6, 8]),
 dict(term='the heading', pos='noun', thread='domain',
      definition='the title that names a section',
      example='The headings are the map; read them before you read anything '
              'else.',
      collocation='under the heading  ·  the section heading', recycle=[5, 7, 9]),
 dict(term='the form', pos='noun', thread='domain',
      definition='the shape a medicine comes in: tablet, liquid, injection',
      example='One medicine can have three forms, and each form has its own '
              'lines.',
      collocation='the tablet form  ·  in liquid form', recycle=[5, 6, 9]),
 dict(term='the use', pos='noun', thread='domain',
      definition='what the medicine is for',
      example='The use section says what it treats, not how well.',
      collocation='the licensed use  ·  more than one use', recycle=[5, 7, 10]),
 dict(term='the caution', pos='noun', thread='domain',
      definition='a warning that makes the prescriber think again',
      example='A caution is not a ban; it is a think-again sign.',
      collocation='a caution that applies  ·  read the cautions', recycle=[5, 8, 10]),
 dict(term='the side effect', pos='noun', thread='domain',
      definition='something the medicine can do that nobody wants',
      example='The side effects are listed from common to rare.',
      collocation='a common side effect  ·  report a side effect', recycle=[5, 8, 9]),
 dict(term='to scan', pos='verb', thread='function',
      definition='to read fast for the shape, not the words',
      example='Scan the headings first; read only the section that answers '
              'your question.',
      collocation='scan the headings  ·  scan for the section', recycle=[5, 7, 10]),
],
set_note='Eight terms. Say each one out loud twice before you go on.',
receptive=[
 dict(term='the index', definition='the list at the back that says where '
      'every medicine lives',
      example='The index turns a name into a page number.'),
 dict(term='the edition', definition='the year’s version of the reference',
      example='The current edition is the only one that counts.'),
 dict(term='the current edition', definition='this year’s version, with this '
      'year’s corrections',
      example='An answer from an old edition is an old answer.'),
 dict(term='the leaflet', definition='the patient’s version, inside the box',
      example='The leaflet says in plain words what the entry says in full.'),
 dict(term='the abbreviation', definition='a shortened form the reference '
      'explains at the front',
      example='Every abbreviation is explained once, at the front — not in '
              'the entry.'),
 dict(term='the cross-reference', definition='a note that sends you to '
      'another page',
      example='A cross-reference is the book saying: the rest of this answer '
              'lives elsewhere.'),
 dict(term='the appendix', definition='the extra tables at the back',
      example='The appendix holds the tables too big for any entry.'),
 dict(term='do not give', definition='the strongest line in the cautions — '
      'a ban, not a think-again',
      example='Do not give is rare, and it is never small print.'),
 dict(term='from common to rare', definition='the order the side effects are '
      'listed in',
      example='The first side effects listed are the common ones, not the '
              'worst ones.'),
 dict(term='the source', definition='where an answer came from: entry, '
      'section, edition',
      example='An answer with its source can be checked; one without is '
              'only a memory.'),
],

phrase_fig_title='WHAT YOU SAY, AND WHEN',
phrase_fig_cap='Ten sentences. They carry a question into the entry and an '
               'answer back out, with its source attached.',
phrases=[
 ('Giving the tour',
  ['The entry, which is updated every year, has six sections.',
   'Each heading names the one question its section answers.',
   'The dose row, which you met in Unit 4, is one room of the house.']),
 ('Picking out with that',
  ['The section that lists the cautions is read twice.',
   'The form that the question names is the form whose lines you read.',
   'A caution that applies to your patient group changes the reading.']),
 ('Finding fast',
  ['Scan the headings; read only the section that answers your question.',
   'The index turns the name into a page; the headings do the rest.']),
 ('Citing the source',
  ['The answer comes from the cautions section of the current edition.',
   'I read it in the entry — here is the section, and here is the '
   'edition.']),
],
phrase_note='That picks out one thing from many. Which, after a comma, adds '
            'a fact about a thing already picked. The comma is the meaning.',

preview_task=dict(kind='match',
  rubric='Match each term with what it means.',
  how='Use the six-rooms table above. Do this before you read anything else '
      'in this unit.',
  pairs=[('the entry', 'one medicine’s whole page'),
         ('the section', 'one room of the entry, with one job'),
         ('the heading', 'the title that names a section'),
         ('the form', 'tablet, liquid or injection'),
         ('the caution', 'a think-again sign for the prescriber'),
         ('to scan', 'to read fast for the shape, not the words')]),

vocab_tasks=[
 dict(kind='gap', rubric='Write the missing term. Each term is used once.',
      example='The entry is one medicine’s whole page.',
      how='The eight terms are on the preview page.',
      pairs=[('The ____________, which is updated every year, has six '
              'sections.', 'entry'),
             ('The ____________ that lists the cautions is read twice.', 'section'),
             ('Read the ____________s before you read anything else.', 'heading'),
             ('One medicine can have three ____________s.', 'form'),
             ('The ____________ section says what it treats.', 'use'),
             ('A ____________ is not a ban; it is a think-again sign.', 'caution'),
             ('The ____________s are listed from common to rare.', 'side effect'),
             ('____________ the headings first; then read one section.', 'Scan')]),
 dict(kind='odd',
      rubric='Three of the four belong together. Circle the one that does '
             'not, and say why.',
      how='There is more than one good reason in some lines. Say yours out '
          'loud.',
      example='the section / the heading / the entry / to scan  —  to scan '
              'is something you do, not a part of the book',
      bank=['a part of the book', 'something you do', 'a kind of warning',
            'a version'],
      bank_head='The four groups these words fall into',
      pics=['book', 'flash', 'cross', 'calendar'],
      pairs=[('the section / the heading / the entry / to scan', 'to scan'),
             ('the caution / do not give / the side effect / the index', 'the index'),
             ('the edition / the current edition / the appendix / the use', 'the use'),
             ('to scan / to look up / to find / the leaflet', 'the leaflet'),
             ('the form / the tablet / the liquid / the heading', 'the heading')]),
 dict(kind='gap', rubric='Put the word that goes with it.',
      example='scan the headings',
      how='These are the words that live together. Learn them in pairs.',
      pairs=[('look up the ____________', 'entry'),
             ('under the ____________', 'heading'),
             ('in liquid ____________', 'form'),
             ('a common side ____________', 'effect'),
             ('the current ____________', 'edition'),
             ('____________ the headings', 'scan')]),
 dict(kind='short', rubric='Say these out loud to your partner. Then write '
                           'them.',
      example='Say what the headings are for.  (The headings are the map; '
              'read them first.)',
      how='Use the sentences from the preview page. Then say two of them '
          'again in your own words.',
      pairs=[('Say what the headings are for.',
              'The headings are the map; read them before anything else.'),
             ('Give the first line of the tour.',
              'The entry, which is updated every year, has six sections.'),
             ('Pick out the twice-read section.',
              'The section that lists the cautions is read twice.'),
             ('Say what a caution is and is not.',
              'A caution is not a ban; it is a think-again sign.'),
             ('Say how the side effects are ordered.',
              'The side effects are listed from common to rare.'),
             ('Cite a source properly.',
              'The answer comes from the cautions section of the current '
              'edition.')]),
],

g_point='relative clauses: that picks out, which adds, who and where',
g_source='the tour sentences on the preview page',
g_rule=['A that-clause picks one thing out of many, and takes no commas: '
        'the section that lists the cautions.',
        'A which-clause after a comma adds a fact about something already '
        'picked: the entry, which is updated every year, has six sections.',
        'Who does the same work for people: the pharmacist who checked it '
        'signs it; where does it for places: the page where the forms are '
        'listed.',
        'Take the commas away and the meaning changes: the entries, which '
        'are long, means all of them are; the entries that are long picks '
        'out only some.',
        'In an examination answer, that-clauses do the choosing and '
        'which-clauses do the describing. A reader can hear the commas.'],
g_mnemonic_title='FOUR DOORS INTO A SENTENCE',
g_mnemonic=[('that …', 'picks out, no commas',
             'the section that lists the cautions', 'flash'),
            (', which …', 'adds a fact, with commas',
             'the entry, which is updated every year', 'superimposed'),
            ('who …', 'the same, for people',
             'the pharmacist who checked it', 'person'),
            ('where …', 'the same, for places',
             'the page where the forms live', 'book')],
g_mnemonic_cap='Pick out, add, people, places: four doors, one habit of '
               'saying exactly which.',
g_mnemonic_note='If you only learn one door, learn the comma rule: that '
                'takes none, which takes two.',
g_fig=('THE COMMA CHANGES THE MEANING', 'WITHOUT COMMAS',
       ['The sections that are short get read.',
        'The cautions that apply to children are listed.',
        'The forms that need the fridge are marked.',
        'Each that-clause picks SOME out of many.'],
       'WITH COMMAS',
       ['The sections, which are short, get read.',
        'The cautions, which apply to children, are listed.',
        'The forms, which need the fridge, are marked.',
        'Each which-clause says it about ALL of them.'],
       'some of them — the clause chooses',
       'all of them — the clause describes'),
g_fig_cap='The same words, with and without commas, say different things.',
g_tasks=[
 dict(kind='gap', rubric='Write that, which, who or where.',
      example='The section that lists the cautions is read twice.',
      pairs=[('The section ____________ lists the cautions is read twice.', 'that'),
             ('The entry, ____________ is updated every year, has six '
              'sections.', 'which'),
             ('The pharmacist ____________ checked the entry signs the '
              'note.', 'who'),
             ('The appendix is ____________ the big tables live.', 'where'),
             ('A caution ____________ applies to your group changes the '
              'reading.', 'that'),
             ('The index, ____________ sits at the back, turns names into '
              'pages.', 'which')]),
 dict(kind='short', rubric='Join the two sentences with that or with '
                           'commas and which.',
      example='The section lists the cautions. It is read twice.  →  The '
              'section that lists the cautions is read twice.',
      pairs=[('The section lists the doses. It is the longest.',
              'The section that lists the doses is the longest.'),
             ('The entry is updated every year. It has six sections.',
              'The entry, which is updated every year, has six sections.'),
             ('The form needs the fridge. It is marked.',
              'The form that needs the fridge is marked.'),
             ('The index sits at the back. It turns names into pages.',
              'The index, which sits at the back, turns names into pages.'),
             ('The student found the section. She cited the edition.',
              'The student who found the section cited the edition.'),
             ('The page holds the forms. It is easy to find.',
              'The page where the forms live is easy to find.')]),
 dict(kind='choice', rubric='Commas or no commas? Choose what the sentence '
                            'means.',
      how='Say the sentence aloud both ways before you choose.',
      example='The sections that are short get read.   a) some sections   '
              'b) all sections.   Answer: a',
      bank=['picks some out', 'describes them all'],
      bank_head='What the two shapes do',
      pics=['flash', 'superimposed'],
      pairs=[('The cautions that apply to children are listed.   a) some '
              'cautions   b) all cautions', 'a'),
             ('The cautions, which apply to children, are listed.   '
              'a) some cautions   b) all cautions', 'b'),
             ('The forms that need the fridge are marked.   a) some '
              'forms   b) all forms', 'a'),
             ('The entries, which are updated yearly, can be trusted.   '
              'a) some entries   b) all entries', 'b')]),
 dict(kind='gap', rubric='One thing is wrong in each line. Write the '
                         'correction.',
      example='The section that lists the cautions is read twice. — '
              'correct',
      pairs=[('The entry which is updated every year, has six sections.',
              'entry, which'),
             ('The section, that lists the cautions, is read twice.',
              'section that — no commas'),
             ('The pharmacist which checked it signs the note.', 'who'),
             ('The page who holds the forms is easy to find.', 'where'),
             ('The index, that sits at the back, turns names into pages.',
              'which'),
             ('The caution what applies to children is first.', 'that')]),
],

listen_intro='Three recordings. Each one is under three minutes. Do the '
             'task before you listen, then the task while you listen, then '
             'the task after. The transcripts are at the back of this book, '
             'but do not read them first.',
listening=[
 dict(title='The anatomy of an entry', genre='lecture extract',
      what='the lecturer walking the class through the six sections',
      speakers=['Dr Sofia Ricci', 'Lina Petrova'],
      conv_lines=[('L', 'Nobody reads an entry. You visit it.'),
                  ('L', 'The headings are the corridor; the sections are '
                        'the rooms.'),
                  ('R', 'So a question knocks, and one room answers it?'),
                  ('L', 'The room that answers dose questions you met '
                        'last week.'),
                  ('L', 'Today you get the keys to the other five.'),
                  ('L', 'And the rule of the house: cite the room you '
                        'were in.')],
      conv_note='A lecture with one student echo: a house with six rooms.',
      conv_cap='The lecturer, handing out the keys to the entry.',
      fig=F.step_sequence('THE LECTURE, MOVE BY MOVE',
            ['The claim: you visit an entry; you do not read it.',
             'The map: headings as corridor, sections as rooms.',
             'The rooms: name and form, use, dose, cautions, side '
             'effects.',
             'The small print: footnotes under everything.',
             'The order trick: side effects run from common to rare.',
             'The rule of the house: cite the room and the edition.'],
            note='Six moves. Listen for what a caution is NOT.'),
      fig_cap='The shape of the lecture, before you hear it.',
      script=[('Dr Ricci', 'Last week, the longest row. Today, the page '
               'itself. First lesson: nobody reads an entry. You visit it.'),
              ('Dr Ricci', 'An entry is a house with six rooms, and the '
               'headings are its corridor. You read the doors '
               'and enter the one room that answers your question.'),
              ('Dr Ricci', 'The first room holds the name and the forms. '
               'One medicine, several shapes: a tablet, a liquid, an '
               'injection. Each form gets its own lines, because Unit 2 '
               'taught you that the way in changes the journey.'),
              ('Dr Ricci', 'The second room is the use: what the medicine '
               'is for. It does not '
               'say how well it works, and it does not compare. It names '
               'the jobs the medicine is licensed to do.'),
              ('Dr Ricci', 'The third room you know. The dose row, which '
               'you met last week, is one room of this house — the '
               'biggest.'),
              ('Dr Ricci', 'The fourth room is the cautions, and here is '
               'the sentence of the day: a caution is not a ban. It is a '
               'think-again sign. It asks the prescriber for one '
               'extra thought.'),
              ('Dr Ricci', 'The ban exists, and it has its own words: do '
               'not give. Those words are rare, and they are never small '
               'print. Everything else in the room is a warning, not a '
               'wall.'),
              ('Dr Ricci', 'The fifth room is the side effects, and it '
               'has an order you must know: from common to rare. The '
               'first ones listed are the frequent ones, not the worst '
               'ones. Read the room backwards and you will frighten '
               'yourself for nothing.'),
              ('Dr Ricci', 'And under every room, the footnotes — the '
               'small print that can change the floor above it. Read them first; '
               'the habit holds for the whole house.'),
              ('Dr Ricci', 'Now the rule of the house, and it will follow '
               'you into every examination and every placement: cite the '
               'room you were in. An answer is the thing you found, and '
               'where you found it — the entry, the section, the '
               'edition.'),
              ('Dr Ricci', 'Why the edition? Because the book is '
               'corrected every year. An answer from an old edition is '
               'an old answer.'),
              ('Dr Ricci', 'In the tutorial you will race through the '
               'corridor: question in, right room found, source said '
               'aloud. Speed comes from the '
               'headings, never from guessing.'),
              ('Dr Ricci', 'And the boundary you carry from last week '
               'carries on. The house is public. Anybody may visit, '
               'read, and explain. What one patient should take remains '
               'the prescriber’s question — in this house, as in every '
               'other.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose how a professional reads an '
                 'entry.',
          how='The warm-up already asked this. Decide, then listen.',
          example='An entry is read   a) top to bottom   b) room by room, '
                  'by question   c) never.   Answer: b',
          bank=['the corridor', 'the rooms', 'the small print', 'the '
                'rule'],
          bank_head='The four parts of the house',
          pics=['book', 'form', 'pen', 'tick'],
          pairs=[('The headings are   a) decoration   b) the corridor   '
                  'c) the answer', 'b'),
                 ('A caution is   a) a ban   b) a think-again sign   '
                  'c) a side effect', 'b'),
                 ('The side effects are listed   a) worst first   '
                  'b) common first   c) alphabetically', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Nobody reads an entry. You visit it.',
               pairs=[('Nobody reads an entry. You ____________ it.', 'visit'),
                      ('A caution is not a ban. It is a think-again '
                       '____________.', 'sign'),
                      ('Those words are rare, and they are never small '
                       '____________.', 'print'),
                      ('The first ones listed are the frequent ones, not '
                       'the ____________ ones.', 'worst'),
                      ('Cite the ____________ you were in.', 'room'),
                      ('An answer from an old edition is an old '
                       '____________.', 'answer')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What are the headings?  (the corridor of the '
                       'house)',
               pairs=[('What are the headings?', 'the corridor of the house'),
                      ('What does the use room not say?', 'how well it works; it does not compare'),
                      ('What is a caution, in one phrase?', 'a think-again sign, not a ban'),
                      ('What order do the side effects follow?', 'from common to rare'),
                      ('What three things make a source?', 'the entry, the section, the edition')])),
 dict(title='The look-up race', genre='tutorial exchange',
      what='Petra timing Marcus through the corridor, question by question',
      speakers=['Marcus Oyelaran', 'Petra Horakova'],
      conv_lines=[('L', 'Question in: can this come as a liquid?'),
                  ('R', 'Forms room. First section. Ten seconds.'),
                  ('L', 'And where does the answer’s sentence end?'),
                  ('R', 'With the source: entry, section, edition.'),
                  ('L', 'Then race. The headings are your speed.'),
                  ('R', 'And guessing is my penalty.')],
      conv_cap='The corridor, run at tutorial speed.',
      fig=F.mini_table('FOUR QUESTIONS, FOUR ROOMS',
            ['The question', 'The room that answers it'],
            [['can it come as a liquid?', 'name and forms'],
             ['is it used for this at all?', 'the use'],
             ['does this patient group need extra thought?', 'the '
              'cautions'],
             ['is this common or rare?', 'the side effects']],
            highlight=[2]),
      fig_cap='The skill is the match: question to room, before any '
              'reading.',
      script=[('Petra', 'Rules of the race. I ask; you name the room '
               'before you open the book. Guessing costs you the '
               'round.'),
              ('Marcus', 'Ready.'),
              ('Petra', 'A parent asks whether this medicine comes as a '
               'liquid, because tablets are a fight.'),
              ('Marcus', 'The forms — first room. The section that lists '
               'the shapes it comes in.'),
              ('Petra', 'Open, find, answer.'),
              ('Marcus', 'Yes — tablet and liquid. From the forms section '
               'of the current edition.'),
              ('Petra', 'Good. Hear your own sentence: the answer, then '
               'the source. Next: is this medicine used for sleep?'),
              ('Marcus', 'The use room. It names the licensed jobs. If '
               'sleep is not among them, the answer is: not licensed for '
               'that.'),
              ('Petra', 'And if a customer says their cousin uses it for '
               'sleep anyway?'),
              ('Marcus', 'Then that is a prescriber conversation, not a '
               'corridor question. The room tells me the licensed uses; '
               'it does not judge the cousin.'),
              ('Petra', 'Next. An older patient — anything to think '
               'about?'),
              ('Marcus', 'The cautions. I scan for the caution that names '
               'older patients. If one applies, the prescriber thinks '
               'again — which is the sign’s whole job.'),
              ('Petra', 'And if you find the words do not give?'),
              ('Marcus', 'Then it is not a caution any more; it is a '
               'wall. Rare, never small print, and never mine to climb.'),
              ('Petra', 'Last one. The patient read the leaflet and found '
               'a frightening list.'),
              ('Marcus', 'The side effects room — and the order is the '
               'comfort. The list runs from common to rare, so the '
               'frightening things at the end are the rare ones.'),
              ('Petra', 'Say that to the patient, not to me.'),
              ('Marcus', 'The list starts with the common things, which '
               'are mostly mild. The rare things are listed because the '
               'book is honest, not because they are expected.'),
              ('Petra', 'Time check: four questions, four rooms, no '
               'guessing. What made you fast?'),
              ('Marcus', 'The headings. I never read a section until the '
               'corridor told me it was the right one.'),
              ('Petra', 'And every answer ended the same way.'),
              ('Marcus', 'With the source. The entry, the section, the '
               'edition — so anybody can walk in after me and check.')],
      pre=dict(kind='choice',
          rubric='Before you listen, match the question to the room.',
          how='Use the four-questions table. Decide, then listen.',
          example='“Does it come as a liquid?” goes to   a) the use   '
                  'b) the forms   c) the cautions.   Answer: b',
          bank=['the forms', 'the use', 'the cautions', 'the side '
                'effects'],
          bank_head='The four rooms of the race',
          pics=['tabletpill', 'form', 'cross', 'flash'],
          pairs=[('“Is it used for sleep?” goes to   a) the use   b) the '
                  'index   c) the appendix', 'a'),
                 ('“Anything to think about for older patients?” goes to  '
                  ' a) the forms   b) the cautions   c) the use', 'b'),
                 ('A frightening list is read with   a) the order rule   '
                  'b) the index   c) the appendix', 'a')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Guessing costs you the round.',
               pairs=[('Guessing costs you the ____________.', 'round'),
                      ('The answer, then the ____________.', 'source'),
                      ('It does not judge the ____________.', 'cousin'),
                      ('Then it is not a caution any more; it is a '
                       '____________.', 'wall'),
                      ('The order is the ____________.', 'comfort'),
                      ('I never read a section until the ____________ '
                       'told me it was the right one.', 'corridor')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='What made Marcus fast?  (the headings)',
               pairs=[('What made Marcus fast?', 'the headings — the corridor'),
                      ('What does the use room not do?', 'judge — it names the licensed jobs'),
                      ('What is do not give, if not a caution?', 'a wall — rare and never small print'),
                      ('Why is the order a comfort?', 'the frightening things at the end are the rare ones'),
                      ('How did every answer end?', 'with the source: entry, section, edition')])),
 dict(title='The pocket copy and the library copy', genre='study '
            'conversation',
      what='Lina and Marcus discover their two copies disagree',
      speakers=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'Your entry has a caution mine does not.'),
                  ('R', 'Same book, same page?'),
                  ('L', 'Same page. Different year.'),
                  ('R', 'So one of us is reading the past.'),
                  ('L', 'And the past looks exactly like the present.'),
                  ('R', 'That is what makes it dangerous.')],
      conv_cap='Two copies, one year apart, and a caution that moved.',
      fig=F.contrast('TWO COPIES OF ONE BOOK',
            'THE POCKET COPY', ['Bought in the first week.',
                                'Light, loved, full of pencil notes.',
                                'One year old.',
                                'Missing this year’s corrections.'],
            'THE LIBRARY COPY', ['Heavy and shared.',
                                 'Nobody’s notes in it.',
                                 'The current edition.',
                                 'Carries the caution that was added.'],
            'the copy you love', 'the copy you cite'),
      fig_cap='Love the pocket copy; cite the library copy.',
      script=[('Lina', 'Check something for me. Read the cautions in '
               'your copy — this entry.'),
              ('Marcus', 'Four cautions. Why?'),
              ('Lina', 'The library copy lists five. Yours is missing '
               'the one about kidney function.'),
              ('Marcus', 'Same book, same entry, same page number. How '
               'can it be missing?'),
              ('Lina', 'Look at the year on your title page.'),
              ('Marcus', 'Last year’s. I bought it in the first week '
               'and I have carried it ever since.'),
              ('Lina', 'So your book is a photograph of last year. The '
               'caution was added in this year’s corrections.'),
              ('Marcus', 'And nothing on the page says so. The page '
               'looks finished. It looked finished last year too.'),
              ('Lina', 'That is the trap. An old edition never looks '
               'old. It looks exactly like the truth.'),
              ('Marcus', 'So what do I do — throw away a book I know by '
               'heart?'),
              ('Lina', 'Keep it for learning. The structure has not '
               'changed: the rooms, the headings, the order of the side '
               'effects. All of that is the same house.'),
              ('Marcus', 'But cite the current edition.'),
              ('Lina', 'Always. An answer is checked against this '
               'year’s book, whatever book taught you where to look.'),
              ('Marcus', 'Dr Ricci said that, and I wrote it down and '
               'did not feel it. Now I feel it.'),
              ('Lina', 'Say the sentence, then. Yours, not hers.'),
              ('Marcus', 'My pocket copy, which I love, teaches me the '
               'house. The current edition, which I check, owns the '
               'answers.'),
              ('Lina', 'Two which-clauses. Petra would be proud.'),
              ('Marcus', 'And one more habit from today: when two '
               'sources disagree, the question is always the same — '
               'which one is current?'),
              ('Lina', 'Not which one is mine, and not which one I '
               'found first.'),
              ('Marcus', 'Current beats loved. Write it in the front of '
               'the pocket copy.'),
              ('Lina', 'Where you will see it every day. Done.')],
      pre=dict(kind='choice',
          rubric='Before you listen, choose what can differ between two '
                 'copies of one reference.',
          how='Think about the receptive plate: the edition. Decide, '
              'then listen.',
          example='Two copies can differ because of   a) the printer   '
                  'b) the edition   c) the owner.   Answer: b',
          bank=['the year', 'the caution', 'the structure', 'the '
                'habit'],
          bank_head='The four things the conversation turns on',
          pics=['calendar', 'cross', 'book', 'tick'],
          pairs=[('The missing caution was about   a) children   '
                  'b) kidney function   c) the fridge', 'b'),
                 ('An old edition looks   a) old   b) exactly like the '
                  'truth   c) different', 'b'),
                 ('When two sources disagree, ask   a) which is mine   '
                  'b) which is current   c) which is longer', 'b')]),
      **{'while': dict(kind='gap', rubric='Listen. Write the missing word.',
               example='Look at the year on your title page.',
               pairs=[('So your book is a ____________ of last year.', 'photograph'),
                      ('An old edition never looks ____________.', 'old'),
                      ('Keep it for ____________.', 'learning'),
                      ('The current edition, which I check, owns the '
                       '____________.', 'answers'),
                      ('Current beats ____________.', 'loved'),
                      ('Write it in the front of the pocket ____________.', 'copy')])},
      post=dict(kind='short', rubric='Answer in a few words.',
               example='Why did the two copies disagree?  (one year '
                       'apart — a caution was added)',
               pairs=[('Why did the two copies disagree?', 'one year apart — a caution was added'),
                      ('Why is an old edition dangerous?', 'it looks exactly like the truth'),
                      ('What is the pocket copy still good for?', 'learning the house — the structure'),
                      ('What question settles disagreeing sources?', 'which one is current'),
                      ('What goes in the front of the pocket copy?', 'current beats loved')])),
],

speaking=[
 dict(title='The tour of the entry', genre='scripted model',
      rubric='Give the tour of a reference entry in six sentences: the '
             'house, the corridor, four rooms, and the rule.',
      how='Work in pairs. Read the model twice. Then close the book and '
          'give the tour again, in order.',
      model=[('You', 'An entry is a house with six rooms, and the '
              'headings are the corridor.'),
             ('You', 'The first room holds the name and the forms it '
              'comes in.'),
             ('You', 'The use room names the licensed jobs — and does '
              'not compare.'),
             ('You', 'The dose row, which you met in Unit 4, is the '
              'biggest room.'),
             ('You', 'The cautions are think-again signs; do not give is '
              'the rare wall.'),
             ('You', 'And the rule of the house: cite the room and the '
              'edition.')],
      conv=['Lina Petrova', 'Marcus Oyelaran'],
      conv_lines=[('L', 'An entry is a house with six rooms.'),
                  ('R', 'And what are the headings?'),
                  ('L', 'The corridor. You read the doors, not the '
                        'rooms.'),
                  ('R', 'Go on — four rooms and the rule.')],
      frame=[['Change this', 'To this'],
             ['a house with six rooms', 'your own picture, if you have a '
              'better one'],
             ['the biggest room', 'what Unit 4 taught you about it'],
             ['the rare wall', 'the exact words: do not give'],
             ['the rule of the house', 'your own closing line']],
      fig=F.phrase_box('THE SIX SENTENCES', [
          ('The picture', ['A house with six rooms; the headings are the '
                           'corridor.']),
          ('The rooms', ['Name and forms.', 'The use — jobs, not '
                         'judgements.', 'The dose row, from Unit 4.',
                         'Cautions as signs; do not give as the wall.']),
          ('The rule', ['Cite the room and the edition.'])]),
      fig_cap='Six sentences. A whole book’s structure, in under a '
              'minute.',
      checklist=['the house picture opened the tour',
                 'every room got its one job',
                 'a which-clause added Unit 4 to the dose room',
                 'the rule of the house closed it']),
 dict(title='The frightening leaflet, across the counter', genre='register '
            'shift',
      rubric='A patient has read the leaflet’s side effects and wants to '
             'stop the medicine. Explain the order rule plainly.',
      how='Your partner plays the patient and pushes once: “but blindness '
          'is on the list!” Answer both, with no technical words. Then '
          'run it again in your own words.',
      model=[('Patient', 'I read the leaflet. The list is frightening. I '
              'want to stop.'),
             ('You', 'That list has an order, and the order is good '
              'news.'),
             ('You', 'It starts with the common things, which are mostly '
              'mild.'),
             ('Patient', 'But the terrible one is on the list!'),
             ('You', 'At the end — which is where the rare things live. '
              'It is listed because the leaflet is honest, not because '
              'it is expected.'),
             ('You', 'And stopping is a decision for your prescriber — '
              'tell them what you read and how you feel.')],
      frame=[['Change this', 'To this'],
             ['frightening', 'the patient’s own word'],
             ['mostly mild', 'your own plain phrase'],
             ['the rare things live', 'your own picture of the order'],
             ['tell them what you read', 'the patient’s own next step']],
      fig=F.contrast('THE SAME LIST, TWO READINGS',
            'READ BACKWARDS', ['The worst thing first.',
                               'Every item feels equally likely.',
                               'The medicine looks like a risk.'],
            'READ IN ORDER', ['Common and mostly mild first.',
                              'Rare and serious last, and marked so.',
                              'The honesty looks like honesty.'],
            'how fear reads', 'how the list was written'),
      fig_cap='The list was written in an order. Reading it in order is '
              'the comfort.',
      checklist=['the order rule was said in plain words',
                 'the rare thing was placed, not denied',
                 'no technical term crossed the counter',
                 'the stopping decision went to the prescriber, with the '
                 'patient’s words']),
 dict(title='The look-up relay', genre='role-play with a task',
      rubric='Run the corridor: three questions, three rooms, three '
             'answers with sources.',
      how='Student A asks from the card; Student B names the room before '
          'opening anything, then gives the answer sentence with its '
          'source. Swap cards.',
      model=[('Partner', 'Does this medicine come as a liquid?'),
             ('You', 'Forms room. — Yes: tablet and liquid, from the '
              'forms section of the current edition.'),
             ('Partner', 'Anything to think about for an older patient?'),
             ('You', 'Cautions room. — One caution that names older '
              'patients; it is a think-again sign for the prescriber.'),
             ('Partner', 'And is it used for sleep?'),
             ('You', 'Use room. — Sleep is not among the licensed uses. '
              'What that means for your cousin is a prescriber '
              'question.')],
      conv=['Petra Horakova', 'Lina Petrova'],
      conv_lines=[('L', 'Room first, book second.'),
                  ('R', 'Forms room.'),
                  ('L', 'Now the answer — and do not drop the source.'),
                  ('R', 'From the forms section of the current '
                        'edition.')],
      cards=[dict(who='Question card 1', brief='Ask: liquid form? '
                  'anything for children? is the frightening last item on the '
                  'leaflet list likely?'),
             dict(who='Question card 2', brief='Ask: used for pain at '
                  'all? any caution about kidney function? which copy '
                  'counts — the pocket one or the library one?')],
      fig=F.step_sequence('THE RELAY, IN THREE MOVES',
            ['Name the room before the book opens.',
             'Answer from that room only.',
             'End with the source: entry, section, edition.'],
            stop_points=[2],
            note='The marked move is the one that makes the answer '
                 'checkable.'),
      fig_cap='Room, answer, source. The third move is the professional '
              'one.',
      checklist=['every room was named before any reading',
                 'every answer ended with its source',
                 'the sleep question was routed, warmly',
                 'card 2’s copy question got: current beats loved']),
],

reading=[
 dict(title='The entry as a map', genre='textbook extract',
      fig=F.form_annotated('THE HOUSE, DRAWN', 'ONE ENTRY, SIX ROOMS',
            [('Name and forms', 'what it is, and the shapes it comes '
              'in'),
             ('The use', 'the licensed jobs — never a comparison'),
             ('The dose row', 'Unit 4’s window, written as words'),
             ('The cautions', 'think-again signs; do not give is the '
              'wall'),
             ('The side effects', 'from common to rare, in that order'),
             ('The footnotes', 'small print that changes the rooms '
              'above')],
            callouts=[(3, 'signs, not walls — with one rare exception'),
                      (4, 'the order is the comfort')]),
      fig_cap='The whole house on one card. The corridor is the list of '
              'doors.',
      pre=dict(rubric='Look at the drawn house. Find two things before '
                      'you read.',
               how='Thirty seconds. Do not read every word yet.',
               items=['Which room never compares one medicine with '
                      'another?',
                      'What is the one rare exception among the '
                      'cautions?']),
      text=[
       'Open a reference at any entry and resist, for one minute, the '
       'urge to read it. Look at its shape instead. Six headings, '
       'set in a fixed order, the same order in every entry in the '
       'book. That sameness is no accident. It is the whole design. A '
       'reference is not written to be read; it is written to be '
       'visited, and a visitor needs the rooms to stay where they '
       'were.',
       'Think of what the fixed order buys you. The question “does it '
       'come as a liquid?” lives in the first room of every entry, for '
       'every medicine, on every page. Learn the house once and you '
       'have learned every entry the book will ever hold — including '
       'the ones that are not written yet. The corridor, which never '
       'changes, is the fastest reading skill you will ever own.',
       'Each room keeps to one job, and the discipline matters. The '
       'use section names the licensed jobs and stops. It does not say '
       'which medicine does the job best, because the entry describes '
       'one medicine alone; comparison is the reader’s work, done '
       'across entries, with Unit 4’s fair frames. A room that '
       'answered two kinds of question would slow every visitor who '
       'came for either.',
       'Notice what the design asks of you in return: restraint. The visitor’s skill is not reading faster; it is reading less, on purpose. You enter the one room your question names and you leave the other five shut, trusting the house to hold them for the day you need them. New students feel this as a kind of rudeness to the book, and read everything to be safe. It is the opposite of safe: a reader who takes in six rooms at once remembers none of them well, and the patient at the counter has waited three minutes for an answer that lived behind one door. Restraint is not lazy reading dressed up. It is the method, and the house was built for it.',
       'The cautions room needs the most careful reading, because its '
       'contents are not all the same strength. Most of the room is '
       'think-again signs: a caution that names your patient’s group '
       'does not close the door; it asks the prescriber for one more '
       'thought before opening it. The wall is different, and the book '
       'gives it different words: do not give. Those words are rare, '
       'and the book never hides them in small print. Learn to hear '
       'the difference, because a student who reads every caution as a '
       'wall will frighten patients, and one who reads the wall as a '
       'sign is dangerous.',
       'The side effects room has an order, and the order carries '
       'meaning: from common to rare. The list begins with the '
       'frequent and mostly mild, and ends with the rare and serious. '
       'Read in order, it is an honest picture. Read backwards — and '
       'frightened people read backwards — it becomes a wall of '
       'fears. Part of your work, on placement and at every family '
       'dinner, is lending people the right reading direction.',
       'And the house travels. The pocket copy, the library copy and the screen in a working pharmacy all keep the same rooms in the same order, because the order is the agreement between the book and every reader it has. Learn it once and you can walk into any copy, any year, any country that uses a reference of this kind, and find the cautions where the cautions live. That is why this unit spends its time on structure rather than on any single medicine: medicines change, entries are rewritten, whole pages come and go — and the house stands.',
       'And under everything, the footnotes, which you already know '
       'how to treat: read first, because small print can change the '
       'floor above it. The house rewards the visitor who respects '
       'its design — and the design, once learned, is yours for every '
       'book of this kind, in every pharmacy, for the rest of your '
       'working life.'],
      source=('Reference entries follow a fixed section order to support '
              'rapid consultation.',
              'Standard first-year curriculum, 2025–2026.'),
      source_tier='B',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What is a reference written for?  (to be '
                       'visited, not read)',
               pairs=[('What is a reference written for?', 'to be visited, not read'),
                      ('What does the fixed order buy you?', 'learn the house once, own every entry'),
                      ('Why does the use room never compare?', 'the entry describes one medicine alone'),
                      ('What words mark the wall?', 'do not give'),
                      ('How do frightened people read the list?', 'backwards'),
                      ('What is read first, under everything?', 'the footnotes')])},
      post=dict(kind='short', rubric='Why is it built this way? Answer '
                                     'in a few words.',
               example='Why the same order in every entry?  (so the '
                       'rooms stay where they were)',
               pairs=[('Why the same order in every entry?',
                       'so visitors find the rooms without reading'),
                      ('Why one job per room?',
                       'two jobs would slow every visitor'),
                      ('Why is reading every caution as a wall a '
                       'problem?', 'it frightens patients for nothing'),
                      ('Why is the order of side effects a kindness?',
                       'read in order, the list is an honest picture')])),
 dict(title='One question, walked to its answer', genre='worked example',
      fig=F.step_sequence('THE WALK, STEP BY STEP',
            ['The question arrives: can a child take the liquid form?',
             'The index turns the name into a page.',
             'The corridor: scan the headings, enter the forms room.',
             'The forms room confirms the liquid exists — and points '
             'onward.',
             'The cross-reference lands in the cautions, at the '
             'children’s line.',
             'The answer goes back out, with its source attached.'],
            stop_points=[5],
            note='The marked step is where the walk ends for the '
                 'student — at the source, not at a verdict.'),
      fig_cap='One question, six steps, and a boundary at the end.',
      pre=dict(rubric='Look at the walk. Find three things.',
               how='Twenty seconds. You will read about each one next.',
               items=['what turns a name into a page',
                      'what sends the walker from one room to another',
                      'where the walk ends for the student']),
      text=[
       'Here is one question, followed through the book at walking '
       'speed. A parent at the counter asks: my child cannot swallow '
       'tablets — is there a liquid, and can a child take it? Watch '
       'where the walk goes, and where it stops.',
       'Step one is the index, which turns the medicine’s name into a '
       'page number. No scanning of the whole book, no page-turning; the '
       'index exists so that the search begins at the right page and '
       'nowhere else.',
       'Step two is the corridor. On the entry’s page, the headings '
       'are scanned, not read: name and forms — there. The visitor '
       'enters one room and ignores five, which is not a short cut but '
       'the method. Every ignored room is time given back to the '
       'patient who is waiting.',
       'Step three, the forms room answers its half of the question '
       'at once: a liquid form exists. But the room does more — it '
       'carries a cross-reference, a small note that says: for '
       'children, see the cautions. The book is sending the walker '
       'onward. A cross-reference is never decoration; it is the entry '
       'saying that the rest of this answer lives in another room.',
       'Step four, the cautions room, read with Unit 4’s care. There '
       'is a line that names children. It is a think-again sign, not '
       'a wall: it asks for a prescriber’s thought, and in some books '
       'it points to the appendix, where the children’s tables live. '
       'The walker now holds everything the book will give: the '
       'liquid exists, and a child’s use of it carries a sign that '
       'asks for a professional’s thought.',
       'Pause on what did not happen at step one. The walker knew this medicine well and was nearly sure of the answer — and opened the book anyway. That choice is worth a paragraph, because it is the habit under all the others. Nearly sure is a feeling, not a source; the page is the source. Opening it costs twenty seconds and does two jobs at once: it protects the parent from a wrong memory, and it protects the walker, whose answer can now be checked by anybody who walks the same path. A professional is not somebody who no longer needs the book. A professional is somebody who no longer resents it.',
       'Step five is the sentence that goes back across the counter, '
       'and it is worth writing out in full: “A liquid does exist. '
       'For a child, the book marks a think-again sign, so the right '
       'next step is your prescriber or the pharmacist — and I can '
       'say exactly where it is written: this entry, the cautions '
       'section, the current edition.” The answer carries its source '
       'the way a parcel carries its address.',
       'The same walk, by the way, is what an examiner pays for. A written answer that names the room — the forms section confirms a liquid; the cautions section carries a line that names children — earns marks that a plain correct answer does not, because the named rooms show method, and method is what the paper is buying. Students who practise the walk at the counter find the examination version is already in their hands: the same steps, slowed down and written out, with the source at the end doing its usual quiet work. If the counter and the paper reward the same habit, that is no accident: both are paying for an answer that another person can trust without trusting you, and the named room is what makes that possible.',
       'Notice, finally, everything the walker did not do. No verdict '
       'on whether this child should have the liquid, no reading of '
       'five unneeded rooms, no answer from memory alone — the page '
       'was opened even though the walker was nearly sure. The walk '
       'was fast because the house was known, honest because the '
       'source was named, and safe because it ended at the sign, '
       'where the professionals take over.'],
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What does the index do?  (turns a name into a '
                       'page)',
               pairs=[('What does the index do?', 'turns a name into a page'),
                      ('Why is ignoring five rooms the method?', 'every ignored room is time given back'),
                      ('What is a cross-reference?', 'the entry sending the rest of the answer elsewhere'),
                      ('What does the children’s line ask for?', 'a prescriber’s thought — a think-again sign'),
                      ('What does the answer carry back out?', 'its source, like a parcel’s address'),
                      ('Why was the page opened at all?', 'nearly sure is not a source')])},
      post=dict(kind='short', rubric='What is wrong? Write the walked '
                                     'version.',
               example='“I remember there is a liquid.”  (open the entry; '
                       'nearly sure is not a source)',
               pairs=[('“I remember there is a liquid.”',
                       'open the entry — nearly sure is not a source'),
                      ('“The forms room is enough; answer from there.”',
                       'the cross-reference sends the walk to the '
                       'cautions'),
                      ('“The children’s line means no.”',
                       'it is a think-again sign, not a wall'),
                      ('“Just tell them it is fine.”',
                       'the walk ends at the sign; the prescriber '
                       'decides')])),
 dict(title='Current beats loved: why the edition matters', genre='professional guidance',
      fig=F.mini_table('WHAT CHANGES, WHAT STAYS',
            ['Between editions', 'Example', 'What it means for you'],
            [['the structure stays', 'the six rooms, the fixed order',
              'your reading skill never ages'],
             ['lines are added', 'a new caution appears', 'the old copy '
              'is silent where the new one warns'],
             ['lines are changed', 'a dose row is rewritten', 'the old '
              'copy speaks, and is wrong'],
             ['lines are removed', 'an old use is withdrawn', 'the old '
              'copy offers what no longer exists']],
            highlight=[1, 2]),
      fig_cap='The house stays; the furniture moves. Only the current '
              'edition knows where it is now.',
      pre=dict(rubric='Answer from your own sense of it, before the '
                      'reading argues.',
               how='One minute with your partner, in your own words. '
                   'Then read, and compare with how this is handled in '
                   'your own country.',
               items=['Why might a book that was right become wrong '
                      'without changing its look?',
                      'What do you do when two copies disagree?'],),
      text=[
       'Every profession has a sentence that sounds small and saves '
       'lives. This unit’s is: cite the current edition. To feel why, '
       'you need to see what a reference actually is — not a book, '
       'but this year’s photograph of a moving subject.',
       'Medicines knowledge moves. Reports of side effects arrive '
       'from the whole world, all year; uses are added and withdrawn; '
       'cautions are strengthened and sometimes relaxed; dose rows '
       'are rewritten as evidence grows. The publishers gather the '
       'year’s movement and print it as corrections. The result is '
       'that two copies of one book, one year apart, can disagree — '
       'quietly, on exactly the line that matters.',
       'The danger has a particular shape: an old edition never '
       'looks old. Its pages are as clean, its type as confident, '
       'its structure the same. A missing caution does not leave a '
       'gap on the page; the page simply looks finished, as it did '
       'the day it was printed. Wrong by silence is the hardest '
       'wrong to see.',
       'It is worth knowing, in outline, where the corrections come from, because the story explains the urgency. All year, reports travel from pharmacies and hospitals to the offices of each country that collect them: a side effect seen twice, a caution that proved too weak, a use that stopped earning its place. People whose whole work is weighing such reports decide what the next printing must say. The year between editions is not the book resting; it is the book listening. When the new edition arrives, it carries a year of other people’s careful attention — which is exactly what your answer borrows every time you cite it. None of this work is visible on the page, and it does not need to be. What the reader must carry is only the result: the year matters, because the year is where all that listening went.',
       'This is why the habit of citing — the entry, the section, '
       'the edition — is not school fussiness. An answer that names '
       'its edition can be checked, aged, and corrected by the next '
       'reader. An answer without one floats free of time, and '
       'floating answers are how last year’s silence gets repeated '
       'as this year’s advice.',
       'The same ageing happens, more quietly, to your own notes. The margins of the pocket copy, the cards you made in the first term, the summary a kind older student handed down: each one was true on the day it was written, and each one is undated memory a year later. The habit that saves the book saves the notes too: date them. A note that knows its own year can be checked against the current edition in a minute; an undated note looks exactly like the truth, which by now you know is what the past always looks like. Date the note, name the edition it came from, and your own margins become small, honest sources — readable in a year by the one reader who most needs to trust them, which is you.',
       'What, then, of the loved pocket copy, full of pencil notes '
       'and carried since the first week? Keep it. The structure it '
       'taught you — the rooms, the corridor, the orders — does not '
       'age, and the notes in the margin are your own learning made '
       'visible. But the habit is two-handed: learn from the copy '
       'you love; answer from the copy that is current. Where the '
       'two disagree, the question is never which is mine, or which '
       'I found first, or which I know by heart. It is: which is '
       'current?',
       'In working pharmacies this habit has help: references on '
       'screens that update themselves, and a professional duty, '
       'written into each country’s own rules, to work from current '
       'information. The screens change by country and by decade; '
       'the habit does not. Current beats loved — and the student '
       'who writes that in the front of a loved book has '
       'understood both halves of it.'],
      source=('Professional practice requires reference to current '
              'editions of standard sources.',
              'General professional principle, 2025–2026.'),
      source_tier='A',
      **{'while': dict(kind='short', rubric='Answer with a few words.',
               example='What is a reference, really?  (this year’s '
                       'photograph of a moving subject)',
               pairs=[('What is a reference, really?', 'this year’s photograph of a moving subject'),
                      ('How can two copies of one book disagree?', 'one year of corrections between them'),
                      ('What is the particular shape of the danger?', 'an old edition never looks old'),
                      ('What can a cited answer do that others cannot?', 'be checked, aged and corrected'),
                      ('What is the pocket copy still for?', 'learning the structure; the notes are yours'),
                      ('What question settles disagreeing copies?', 'which is current')])},
      post=dict(kind='tf',
          rubric='True or false? If it is false, write the correction in '
                 'ten words or fewer.',
          how='Then say the two-handed habit in your own words.',
          example='The structure of the book ages quickly.  —  false: '
                  'the structure stays; the lines move',
          bank=['the photograph', 'wrong by silence', 'the cited '
                'answer', 'the two hands'],
          bank_head='What the reading said, in four ideas',
          pics=['book', 'cross', 'pen', 'tick'],
          pairs=[('A reference is finished when it is printed.',
                  'false — it is one year’s photograph of moving '
                  'knowledge'),
                 ('A missing caution leaves a visible gap.',
                  'false — the page simply looks finished'),
                 ('Citing the edition lets the next reader check and '
                  'correct.', 'true'),
                 ('The pocket copy should be thrown away.',
                  'false — learn from it; answer from the current one'),
                 ('“Which is current?” settles disagreeing copies.',
                  'true')])),
],

writing=[
 dict(title='The structure paragraph', genre='examination paragraph',
      rubric='Describe the structure of a reference entry in one '
             'paragraph, using at least two that-clauses and two '
             'which-clauses.',
      how='The commas are part of the marks. Read your paragraph aloud; '
          'a listener should hear which clauses add and which pick '
          'out.',
      fig=F.form_annotated('THE PARAGRAPH, AS A MARKER READS IT', 'FOUR '
            'MOVES',
            [('The claim', 'the fixed order is the design'),
             ('The rooms', 'that-clauses pick each one out'),
             ('The added facts', 'which-clauses add the facts'),
             ('The rule', 'the source closes it')],
            callouts=[(1, 'no commas here — the clause chooses'),
                      (2, 'commas here — the clause describes')]),
      fig_cap='Four moves. The grammar carries the structure.',
      model=['A reference entry, which follows the same order in every '
             'case, is built to be visited rather than read. The '
             'section that opens the entry lists the name and the '
             'forms; the section that follows it names the licensed '
             'uses and never compares. The dose row, which Unit 4 '
             'examined, is the largest section, and the cautions that '
             'follow it are think-again signs rather than walls — '
             'with one rare exception, which the book marks with the '
             'words do not give. The side effects, which are listed '
             'from common to rare, reward the reader who keeps to '
             'the order. An answer drawn from any section is complete '
             'only with its source: the entry, the section, and the '
             'current edition.'],
      scaffold=['The claim: built to be visited', 'The rooms, with '
                'that-clauses', 'The added facts, with which-clauses',
                'The closing rule: the source'],
      checklist=['two that-clauses picked out, without commas',
                 'two which-clauses added, with commas',
                 'the one exception was named with its exact words',
                 'the source closed the paragraph']),
 dict(title='The finding-it-fast note', genre='reference note',
      rubric='Write a five-line note for a first-week student: how to '
             'find any answer in the reference fast.',
      how='Each line is one instruction with its reason. The note '
          'should work for a medicine neither of you has ever heard '
          'of.',
      fig=F.form_annotated('HOW TO FIND IT FAST', 'FOR THE FIRST WEEK',
            [('Start', 'the index — a name becomes a page'),
             ('Then', 'the headings — scan the corridor, enter one '
              'room'),
             ('Then', 'one room only — ignore the other five'),
             ('Watch for', 'cross-references — the answer may live in '
              'two rooms'),
             ('Always', 'say the source — entry, section, edition')],
            callouts=[(2, 'the restraint that makes you fast'),
                      (4, 'the line that makes you checkable')]),
      fig_cap='Five lines for the first week. The third is the hard '
              'one.',
      model=['Start at the index, which turns the name into a page — '
             'never turn pages and hope.',
             'On the page, scan the headings; they are a corridor of '
             'doors.',
             'Enter the one room that answers your question, and '
             'ignore the other five on purpose.',
             'Follow any cross-reference: it means the rest of the '
             'answer lives in another room.',
             'End every answer with its source: the entry, the '
             'section, the current edition.'],
      scaffold=['Start:', 'Then:', 'Then:', 'Watch for:', 'Always:'],
      checklist=['the index came first, with its reason',
                 'the ignoring was an instruction, not an accident',
                 'the cross-reference line explained itself',
                 'the source line ended the note']),
 dict(title='The plain page: how to read your leaflet', genre='plain-language explanation',
      rubric='Write five plain sentences for the waiting room: how to '
             'read the leaflet in the box without frightening '
             'yourself.',
      how='No technical terms. No fear. A worried adult reads it once '
          'and feels better equipped, not talked down to.',
      fig=F.contrast('ONE MESSAGE, TWO VOICES',
            'THE LECTURE', ['Adverse effects are enumerated by '
                            'frequency.',
                            'Precautions do not constitute '
                            'contraindications.',
                            'Consult the prescriber before '
                            'discontinuation.'],
            'THE WAITING-ROOM CARD', ['The list starts with common, '
                                      'mostly mild things.',
                                      'The rare things are at the end — '
                                      'listed to be honest, not because '
                                      'they are expected.',
                                      'Before stopping anything, talk '
                                      'to your prescriber.'],
            'true, and unreadable here', 'the same truth, at card '
            'length'),
      fig_cap='Both columns are honest. Only one helps in a waiting '
              'room.',
      model=['The leaflet in your box is the honest, short version of '
             'a bigger professional page.',
             'Its list of unwanted effects has an order: the common, '
             'mostly mild things come first.',
             'The frightening things near the end are the rare ones — '
             'they are listed to be honest with you, not because they '
             'are expected.',
             'If something on the list happens to you, tell your '
             'pharmacist or prescriber — that is what the list is '
             'for.',
             'And never stop a medicine because of the list alone; '
             'talk to your prescriber first, in your own words.'],
      scaffold=['What the leaflet is', 'The order', 'The rare things, '
                'placed', 'What to do with the list', 'The stopping '
                'rule'],
      checklist=['no technical term appears anywhere',
                 'the order rule was the comfort',
                 'the list was given a use, not just an explanation',
                 'the stopping rule pointed at the prescriber, '
                 'kindly']),
],

review_intro='Five activities, one for each skill. None of them repeats '
             'a task you have already done: the terms are the same, the '
             'sentences are new. Do them in order. They take twenty-five '
             'minutes.',
review=[
 dict(skill='reading', title='The walk, rebuilt',
   kind='order', rubric='Put the six steps of a look-up in the order '
                        'the walker takes them.',
   how='Then say which step new readers skip, and what the skipping '
       'costs.',
   example='The index turns the name into a page.  —  1',
   bank=['the index', 'the corridor', 'one room', 'the '
         'cross-reference', 'the source', 'the boundary'],
   bank_head='The six steps these lines belong to',
   pics=['book', 'form', 'flash', 'tick'],
   pairs=[('The index turns the name into a page.', '1'),
          ('Scan the headings; find the right door.', '2'),
          ('Enter one room; ignore the other five.', '3'),
          ('Follow the cross-reference to the second room.', '4'),
          ('Say the answer with its source.', '5'),
          ('Stop at the sign; the prescriber decides.', '6')],
   fig=F.step_sequence('THE LOOK-UP, IN ORDER',
     ['Index.', 'Corridor.', 'One room.', 'The cross-reference.',
      'The source.', 'The boundary.'],
     stop_points=[4],
     note='The marked step is the one that makes the answer worth '
          'having.'),
   fig_cap='Six steps, once they are in the right order.'),
 dict(skill='listening', title='Four small things from 5.1',
   kind='choice', rubric='Listen to 5.1 once more and circle a, b or '
                         'c.',
   how='You do not need the transcript. One listening is enough. '
       'These are not the questions you answered in part 5.',
   example='An entry is   a) read   b) visited   c) memorised.   '
           'Answer: b',
   bank=['the forms', 'the jobs', 'the backwards read', 'the race'],
   bank_head='The four small things to listen for this time',
   pics=['tabletpill', 'form', 'cross', 'clock'],
   pairs=[('Each form gets its own lines because of   a) Unit 2   '
           'b) Unit 3   c) the index', 'a'),
          ('The use room names   a) the best medicine   b) the '
           'licensed jobs   c) the prices', 'b'),
          ('Reading the side effects backwards   a) saves time   '
           'b) frightens you for nothing   c) is the method', 'b'),
          ('Speed in the tutorial race comes from   a) guessing   '
           'b) the headings   c) memory', 'b')],
   fig=F.mini_table('WHAT YOU ARE LISTENING FOR THIS TIME',
     ['Not this', 'But this'],
     [['the six rooms', 'why the forms have their own lines'],
      ['the caution sentence', 'the exact words of the wall'],
      ['the rule of the house', 'why the edition is part of it']]),
   fig_cap='The same lecture, listened to for different things.'),
 dict(skill='speaking', title='The cousin who uses it for sleep',
   rubric='Answer the off-the-page question without judging anybody '
          'and without leaving the book’s ground.',
   how='Student B says: “My cousin takes this for sleep and is sure of '
       'it — so it works, right?” Answer with the use room, the '
       'boundary, and warmth. Three minutes, then swap.',
   model=[('Partner', 'My cousin takes this for sleep and is sure of '
           'it. So it works, right?'),
          ('You', 'The book can tell me what it is licensed for — and '
           'sleep is not on that list.'),
          ('You', 'That does not call your cousin a liar. It means '
           'the book makes no promise about sleep.'),
          ('You', 'What it would do for YOUR sleep is a different '
           'question — and it belongs to a prescriber, who can see '
           'your whole picture.'),
          ('Partner', 'So the book says no?'),
          ('You', 'The book says nothing about it — which is exactly '
           'why I will not say yes.')],
   checklist=['the use room was quoted for what it does say',
              'the cousin was not judged',
              'the silence of the book was explained, not stretched',
              'the question was routed to the prescriber, warmly'],
   fig=F.conversation('THE BOOK’S SILENCE',
     dict(name='You', role='pharmacy student', skin='2', hair='black',
          style='short', tunic='teal'),
     dict(name='The friend', role='quoting a cousin', skin='4',
          hair='brown', style='tied', tunic='plum'),
     [('R', 'My cousin is sure it works for sleep. So it works, right?'),
      ('L', 'The book lists its licensed jobs — sleep is not one.'),
      ('L', 'That is not a verdict on your cousin.'),
      ('L', 'It means the book makes no promise about sleep.'),
      ('R', 'So the book says no?'),
      ('L', 'The book says nothing — which is why I will not say '
       'yes.')],
     note='The book’s silence is a fact; stretching it either way is '
          'the error.'),
   fig_cap='Answering from the book’s silence without filling it.'),
 dict(skill='writing', title='The same walk, as an answer with its '
                             'source',
   rubric='Write the counter answer from reading 2 as three sentences '
          'a parent would understand — keeping the source.',
   how='Not the worked example’s words. Your own three sentences: the '
       'liquid, the sign, the source.',
   model=['Yes — this medicine does come as a liquid; I checked the '
          'entry while you waited.',
          'For a child, the book marks a think-again sign, so the '
          'right next step is your prescriber or our pharmacist.',
          'And so you know exactly where this comes from: the '
          'medicine’s entry, its cautions section, this year’s '
          'edition.'],
   scaffold=['The liquid, confirmed', 'The sign, and the next step',
             'The source, in plain words'],
   checklist=['three sentences, each with one job',
              'the sign was a next step, not a scare',
              'the source survived translation into plain words',
              'nothing promised what only a prescriber can decide'],
   fig=F.mini_table('ONE ANSWER, TWO DRESSES',
     ['To a marker', 'To a parent'],
     [['liquid form listed', 'yes, there is a liquid — I checked'],
      ['paediatric caution applies', 'the book marks a think-again '
       'sign for children'],
      ['cautions section, current edition', 'I can show you exactly '
       'where it is written']],
     highlight=[2]),
   fig_cap='The source survives in both dresses. That is the test of '
           'it.'),
 dict(skill='reading', title='Sign or wall?',
   kind='sort', rubric='Write S for a think-again sign and W for a '
                       'wall.',
   columns=('S', 'W'),
   how='The wall has its own words, and the book never hides them. '
       'Then say what a student does differently at each.',
   example='A caution that names older patients.  —  S',
   bank=['a think-again sign', 'the wall', 'small print', 'never '
         'small print'],
   bank_head='The two strengths, and where they are printed',
   pics=['flash', 'cross', 'pen', 'book'],
   pairs=[('A caution that names older patients.', 'S'),
          ('The words: do not give.', 'W'),
          ('A caution about taking it with food.', 'S'),
          ('A line the book prints large and plain, with a ban in '
           'it.', 'W'),
          ('A note that asks the prescriber for one more thought.', 'S'),
          ('A caution that names kidney function.', 'S')],
   fig=F.contrast('THE SIGN AND THE WALL',
     'THE SIGN', ['Think again before giving.', 'Most of the room.',
                  'Asks for a professional’s thought.'],
     'THE WALL', ['Do not give.', 'Rare, and never small print.',
                  'Asks for nothing; it is an answer.'],
     'a question for the prescriber', 'an answer from the book'),
   fig_cap='Misreading either one is the unit’s named danger — in '
           'both directions.'),
],

fluency=dict(
  title='The tour, three times',
  rubric='Give the whole tour of a reference entry out loud, to three '
         'different partners.',
  how='Four minutes with the first partner, three with the second, two '
      'with the third. Say the same tour every time. Nothing new goes '
      'in.',
  content=['Open with the picture: a house with six rooms; the '
           'headings are the corridor.',
           'Name and forms: what it is, and the shapes it comes in.',
           'The use: the licensed jobs — never a comparison.',
           'The dose row, which Unit 4 examined: the biggest room.',
           'The cautions as signs, do not give as the wall; the side '
           'effects from common to rare.',
           'Close with the rule of the house: cite the room and the '
           'edition.'],
  words=['the entry', 'the section', 'the heading', 'the form',
         'the use', 'the caution', 'the side effect', 'to scan'],
  fig_title='FOUR MINUTES, THEN THREE, THEN TWO',
  point='You can walk anybody through a professional reference from '
        'memory — and still end every answer with its source, which '
        'is what makes the walk worth trusting.',
  ask='Which room lost its one-job description first when you spoke '
      'faster, and what will you drill?',
  icons=['book', 'form', 'flash', 'tick']),

cases_intro='Three short cases from the first term. Each one can be '
            'answered in more than one way. Work in threes. Say what '
            'you would do, and give a reason every time. The words you '
            'need are under each case.',
cases=[
 dict(tier='B', title='The uncle with last year’s book',
  situation=['Lina’s uncle, proud of her studies, bought himself a '
             'copy of the reference — at a second-hand shop. He now '
             'quotes it at family dinners, and tonight he quotes an '
             'entry at Lina: “No caution for people like me. I '
             'checked, like a professional.”',
             'Lina knows this year’s edition added a caution to that '
             'entry — it is the one Dr Ricci used as an example.'],
  who=['Lina Petrova'],
  facts=['The uncle’s copy is several years old.',
         'This year’s edition added a caution that may name his '
         'group.',
         'He checked properly — in the wrong year’s book.',
         'He is proud, and he did half the habit right.'],
  question='How does Lina correct the book without crushing the '
           'habit?',
  questions=['What did the uncle actually do right?',
             'How can an old page be wrong without looking wrong?',
             'What is the one next step that keeps his pride and '
             'fixes his answer?'],
  words=['the edition', 'the caution', 'current', 'to check', 'the '
         'source'],
  language=[('Crediting first', ['You did the professional half: you '
                                 'looked it up instead of '
                                 'guessing.']),
            ('Fixing the year', ['Books like this are corrected every '
                                 'year, and pages never look old.',
                                 'Let us check the same entry in the '
                                 'current edition together — then '
                                 'your sentence will be completely '
                                 'professional.'])],
  how='In threes. Five minutes. One person writes the two sentences '
      'Lina says, word for word.',
  point='You can correct an edition without correcting a person — '
        'credit the habit, then update the year.',
  ask='Say the crediting sentence and the fixing sentence, back to '
      'back, at dinner speed.',
  note='The uncle is nearly right, which is why this is hard. Protect '
       'the looking-up habit; it is worth more than tonight’s '
       'answer.',
  icons=['book', 'person', 'calendar', 'tick'],
  guidance=('Common practice', 'Professional answers are checked '
            'against current editions of standard references',
            'General professional principle, 2025–2026.')),
 dict(tier='C', title='The classmate who reads only the first line',
  situation=['A classmate has a system: for every entry, he reads the '
             'name, the first use listed, and nothing else. “Ninety '
             'per cent of questions,” he says, “are what-is-it-for. I '
             'am built for speed.”',
             'In last week’s practice counter exercise, he told a patient '
             'a medicine was “for blood pressure” — correct — and '
             'missed the caution two rooms down that named exactly '
             'that patient’s other condition.'],
  who=['Marcus Oyelaran'],
  facts=['His first-line habit really is fast, and often right.',
         'The missed caution was two headings below his stopping '
         'point.',
         'The corridor would have cost him ten more seconds.',
         'He grades himself on speed.'],
  question='What does Marcus say that keeps the speed and adds the '
           'corridor?',
  questions=['What is genuinely good about the system?',
             'Where exactly did it fail — at which heading?',
             'What ten-second habit closes the gap?'],
  words=['the heading', 'the corridor', 'the caution', 'to scan',
         'the cross-reference'],
  language=[('Crediting first', ['Your first line is fast, and fast '
                                 'matters at a counter.']),
            ('Adding the corridor', ['But the entry is six rooms, and '
                                     'you stop in the first.',
                                     'Scan all the headings — ten '
                                     'seconds — and you keep the '
                                     'speed and lose the misses.'])],
  how='In threes. Five minutes. Time each other: how long does '
      'scanning six headings actually take?',
  point='You can keep a fast habit and still close its gap: the '
        'corridor costs ten seconds and catches the caution.',
  ask='Say the crediting line and the ten-second line, back to '
      'back.',
  note='He is not wrong that most questions are what-is-it-for. He '
       'is wrong that his question is the only one on the page.',
  icons=['person', 'flash', 'form', 'clock']),
 dict(tier='C', title='The post that quotes the book against itself',
  situation=['Lina’s sister shares another post. This one is clever: '
             'it photographs a real caution from a real entry and '
             'writes above it: “Even THEIR book admits this medicine '
             'is dangerous. Why is nobody told?”',
             'The caution is real. The reading of it is not: a '
             'think-again sign is being read as the book admitting danger.'],
  who=['Lina Petrova'],
  facts=['The photograph is genuine; the quoted words are really in '
         'the book.',
         'A caution asks the prescriber for a thought; it does not '
         'say the medicine is dangerous.',
         'The same room lists the wall separately: do not give.',
         'The sister will read one short answer.'],
  question='What does Lina write back, in three sentences the sister '
           'will read and act on?',
  questions=['Which half of the post must be agreed with first?',
             'Where exactly is the misreading?',
             'What is the action line at the end?'],
  words=['the caution', 'the sign', 'the wall', 'to think again',
         'the entry'],
  language=[('Agreeing first', ['The photograph is real — that line '
                                'is truly in the book.']),
            ('Fixing the reading', ['But a caution is the book asking '
                                    'the prescriber to think again '
                                    'about some patients — not '
                                    'admitting danger for '
                                    'everyone.',
                                    'When the book means a ban, it '
                                    'uses other words, large and '
                                    'plain: do not give.']),
            ('The action line', ['If that caution names people like '
                                 'you, that is a question for your '
                                 'prescriber — worth asking, by '
                                 'name.'])],
  how='In threes. Five minutes. Write the three sentences, then read '
      'them at message speed.',
  point='You can accept a true photograph and still correct a false '
        'reading — the sign is not an owning-up.',
  ask='Read your three sentences aloud exactly as the reply would be '
      'sent.',
  note='The post’s power is its true photograph. Grant the truth '
       'fast, and the misreading is all that is left to talk '
       'about.',
  icons=['phone', 'cross', 'speech', 'tick']),
],

end_fig_title='THE ENTRY, IN ONE PICTURE',
end_fig_steps=['The house: six rooms in a fixed order, the headings as '
               'the corridor.',
               'Name and forms; the use — jobs, not judgements.',
               'The dose row, which Unit 4 examined, is one room among '
               'six.',
               'Cautions are think-again signs; do not give is the '
               'rare wall.',
               'Side effects run from common to rare — the order is '
               'the comfort.',
               'The rule of the house: every answer ends with its '
               'source — entry, section, current edition.'],
end_fig_note='Six lines. If you only remember one, remember: current '
             'beats loved.',
end_fig_cap='The whole of Unit 5 on one page.',

p1_recap=['You have asked what an entry must answer, and met the idea '
          'that it is visited, not read.',
          'You have met the three parts of a source: the entry, the '
          'section, the edition.'],
p1_ask='Which of the three questions was hardest to answer in '
       'English?',
p1_icons=['book', 'form', 'pen', 'calendar'],
p2_recap=['Eight terms you can now use: the entry, the section, the '
          'heading, the form, the use, the caution, the side effect, '
          'to scan.',
          'Ten sentences that carry a question in and an answer out, '
          'with its source attached.',
          'One comma rule to keep: that picks out, which adds.'],
p2_ask='Which three of the eight terms would you need to give the '
       'tour?',
p3_recap=['You have gone from knowing a term when you see it to using '
          'it yourself.',
          'Every term in this part comes back in the listening, so '
          'say them out loud now.'],
p3_ask='Say four of the eight terms without looking at the page.',
p3_icons=['book', 'tabletpill', 'flash', 'speech'],
p4_recap=['That picks out, with no commas; which adds, with two; who '
          'for people; where for places.',
          'The comma is the meaning: some of them, or all of them.'],
p4_ask='Describe your own bag with one that-clause and one '
       'which-clause.',
p10_recap=['You can give the tour of an entry, run the corridor to any '
           'answer, and end it with its source.',
           'You can read a caution as a sign, the wall as a wall, and '
           'the side effects in their order.',
           'Unit 6 compares two forms of one medicine — and the forms '
           'room is where it starts.'],
p10_ask='Give the person next to you the tour from memory, ending '
        'with the rule of the house.',
)

for _i, _pt in enumerate([
    'You now know the house: six rooms, one corridor, and a rule — '
    'cite the room and the edition.',
    'You now know the race: the headings make you fast, and the '
    'source makes you checkable.',
    'You now know the trap of the loved copy: an old edition never '
    'looks old. Current beats loved.']):
    U['listening'][_i]['point'] = _pt
U['listening'][0]['ask'] = 'What is a caution NOT — and what are the '\
                           'wall’s exact words?'
U['listening'][1]['ask'] = 'Which room answered each of the four '\
                           'questions, and how did every answer end?'
U['listening'][2]['ask'] = 'What is the pocket copy for, and what is '\
                           'it never for?'

for _i, _pt in enumerate([
    'You can give the whole tour in six sentences, ending with the '
    'rule of the house.',
    'You can lend a frightened reader the right direction: the order '
    'is the comfort.',
    'You can run the relay — room, answer, source — and route the '
    'off-the-page question warmly.']):
    U['speaking'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'The fixed order is the design: learn the house once and you own '
    'every entry, including the unwritten ones.',
    'A walked answer is fast because the house is known, honest '
    'because the source is named, and safe because it ends at the '
    'sign.',
    'A reference is this year’s photograph of moving knowledge — '
    'which is why current beats loved.']):
    U['reading'][_i]['point'] = _pt

for _i, _pt in enumerate([
    'A structure paragraph earns its marks with its commas: that '
    'picks out, which adds.',
    'A finding-it-fast note teaches restraint: one room, on purpose, '
    'and the source at the end.',
    'A waiting-room card can turn a frightening list into an honest '
    'one, with the order as the comfort.']):
    U['writing'][_i]['point'] = _pt
